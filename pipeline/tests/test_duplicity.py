import base64
import json
import math
from datetime import date, datetime, timedelta, timezone

import httpx
import pytest
import yaml
from langchain_core.runnables import RunnableLambda

from bitoviny.redakcia import __main__ as redakcia
from bitoviny.redakcia.archiv import ArchivGitHub, prekazka_zapisu
from bitoviny.redakcia.duplicity import DAVKA, KontrolaTem, PosudenieTemy, Zaznam, deepinfra_embedder, normalizuj_url


def falosny_embedder(podobnosti, tema_znak):
    """Embedder bez modelu: téma má vektor [1, 0], záznam podľa značky v texte
    vektor s danou kosínusovou podobnosťou voči téme (inak 0)."""
    def embed(texty):
        vektory = []
        for text in texty:
            if tema_znak in text:
                vektory.append([1.0] + [0.0] * 63)
                continue
            p = next((v for znak, v in podobnosti.items() if znak in text), None)
            if p is None:
                # Bez značky: nulová podobnosť voči téme aj ostatným textom
                # (vlastný bázový vektor podľa hashu textu).
                vektor = [0.0] * 64
                vektor[2 + hash(text) % 62] = 1.0
                vektory.append(vektor)
            else:
                vektory.append([p, math.sqrt(max(0.0, 1 - p * p))] + [0.0] * 62)
        return vektory
    return embed

from bitoviny.redakcia.publikacia import GitHub

TERAZ = datetime(2026, 11, 17, 12, tzinfo=timezone.utc)
REPO = "test/bitoviny"


def markdown(titulok, url, publikovane=TERAZ, **polia):
    fm = {"title": titulok, "publikovane": publikovane, "zdroje": [{"url": url}], **polia}
    return "---\n" + yaml.safe_dump(fm) + "---\nText."


def test_kanonicke_url_zachova_vyznam_parametrov():
    assert normalizuj_url("https://www.example.org/sprava/?utm_source=RSS&id=4#obsah") == "//example.org/sprava?id=4"
    assert normalizuj_url("http://example.org/sprava?id=8&fbclid=xyz") == "//example.org/sprava?id=8"


def test_hranicne_pasmo_posle_llm_len_najpodobnejsie_zaznamy():
    archiv = [Zaznam(str(i), f"Iný článok {i}") for i in range(DAVKA + 4)]
    archiv.append(Zaznam("pr:1", "Starý otvorený koncept", odkaz="https://example.org/pull/1"))
    volania = []

    def odpoved(spravy):
        ids = [z["id"] for z in json.loads(spravy[-1].content)["existujuce"]]
        volania.append(ids)
        return PosudenieTemy(verdikt="duplicita", odkaz_id="pr:1", dovod="Rovnaká udalosť.")

    embedder = falosny_embedder({"Iný článok": 0.58, "Starý otvorený koncept": 0.62}, "Parafráza")
    kontrola = KontrolaTem(RunnableLambda(odpoved), embedder=embedder, rezim="plny")
    vysledok = kontrola.over(Zaznam("t", "Parafráza konceptu v angličtine"), archiv)
    assert len(volania) == 1
    assert volania[0][0] == "pr:1" and len(volania[0]) == DAVKA
    assert not vysledok.postupuje and vysledok.zhoda == archiv[-1]


def test_vysoka_podobnost_vyradi_temu_v_pythone_bez_llm():
    existujuci = Zaznam("clanok", "Výpadok služby v Bratislave")
    embedder = falosny_embedder({"Výpadok služby": 0.85}, "Service outage")
    kontrola = KontrolaTem(RunnableLambda(lambda _: pytest.fail("LLM sa nesmie volať.")), embedder=embedder, rezim="plny")
    vysledok = kontrola.over(Zaznam("t", "Service outage in Bratislava"), [existujuci])
    assert vysledok.verdikt == "duplicita" and not vysledok.postupuje
    assert vysledok.zhoda == existujuci and "0.85" in vysledok.dovod


def test_nizka_podobnost_je_nova_bez_llm():
    embedder = falosny_embedder({"Výpadok služby": 0.3}, "Nová téma")
    kontrola = KontrolaTem(RunnableLambda(lambda _: pytest.fail("LLM sa nesmie volať.")), embedder=embedder, rezim="plny")
    vysledok = kontrola.over(Zaznam("t", "Nová téma"), [Zaznam("a", "Výpadok služby")])
    assert vysledok.verdikt == "nova" and vysledok.postupuje and "0.30" in vysledok.dovod


def test_odstup_pod_prahom_080_temu_v_pythone_nevyradi():
    # Od 31. 12. 2026 je prah priameho vyradenia 0,80 a pravidlo odstupu
    # pod ním je vypnuté: aj veľký odstup pri podobnosti 0,79 rozhoduje LLM.
    archiv = [Zaznam("a", "Výpadok služby"), Zaznam("b", "Iný článok")]
    embedder = falosny_embedder({"Výpadok služby": 0.79, "Iný článok": 0.55}, "Service outage")
    model = RunnableLambda(lambda _: PosudenieTemy(verdikt="novy_vyvoj", odkaz_id="a", dovod="Nový fakt."))
    vysledok = KontrolaTem(model, embedder=embedder, rezim="plny").over(Zaznam("t", "Service outage"), archiv)
    assert vysledok.verdikt == "novy_vyvoj" and vysledok.postupuje


def test_bez_odstupu_rozhoduje_llm():
    archiv = [Zaznam("a", "Výpadok služby"), Zaznam("b", "Iný článok")]
    embedder = falosny_embedder({"Výpadok služby": 0.65, "Iný článok": 0.62}, "Service outage")
    model = RunnableLambda(lambda _: PosudenieTemy(verdikt="novy_vyvoj", odkaz_id="a", dovod="Nový fakt."))
    vysledok = KontrolaTem(model, embedder=embedder, rezim="plny").over(Zaznam("t", "Service outage"), archiv)
    assert vysledok.verdikt == "novy_vyvoj" and vysledok.postupuje


def test_deepinfra_embedder_vola_api_a_radi_podla_indexu(monkeypatch):
    monkeypatch.setenv("DEEPINFRA_API_KEY", "test-kluc")
    poziadavky = []

    def odpoved(request):
        poziadavky.append(request)
        telo = json.loads(request.content)
        assert telo["model"] == "BAAI/bge-m3" and telo["input"] == ["prvý", "druhý"]
        return httpx.Response(200, json={"data": [
            {"index": 1, "embedding": [0.0, 1.0]},
            {"index": 0, "embedding": [1.0, 0.0]},
        ]})

    embedder = deepinfra_embedder(transport=httpx.MockTransport(odpoved))
    assert embedder(["prvý", "druhý"]) == [[1.0, 0.0], [0.0, 1.0]]
    assert poziadavky[0].url == "https://api.deepinfra.com/v1/openai/embeddings"
    assert poziadavky[0].headers["Authorization"] == "Bearer test-kluc"


def test_deepinfra_embedder_bez_kluca_zlyha(monkeypatch):
    monkeypatch.delenv("DEEPINFRA_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="DEEPINFRA_API_KEY"):
        deepinfra_embedder()


def test_zlyhanie_embeddera_sa_vrati_k_llm_davkam():
    archiv = [Zaznam(str(i), "Iný článok") for i in range(DAVKA)]
    archiv.append(Zaznam("pr:1", "Starý otvorený koncept"))
    volania = []

    def embedder(_):
        raise RuntimeError("Model sa nedá stiahnuť.")

    def odpoved(spravy):
        ids = [z["id"] for z in json.loads(spravy[-1].content)["existujuce"]]
        volania.append(ids)
        if "pr:1" in ids:
            return PosudenieTemy(verdikt="duplicita", odkaz_id="pr:1", dovod="Rovnaká udalosť.")
        return PosudenieTemy(verdikt="nova", odkaz_id="", dovod="Bez zhody.")

    kontrola = KontrolaTem(RunnableLambda(odpoved), embedder=embedder)
    vysledok = kontrola.over(Zaznam("t", "Parafráza konceptu"), archiv)
    assert len(volania) == 2
    assert not vysledok.postupuje and vysledok.zhoda == archiv[-1]


@pytest.mark.parametrize(("verdikt", "postupuje"), [("novy_vyvoj", True), ("nejasna", False)])
def test_novy_vyvoj_a_nejasna_zhoda(verdikt, postupuje):
    existujuci = Zaznam("clanok", "Výpadok služby")
    model = RunnableLambda(
        lambda _: PosudenieTemy(verdikt=verdikt, odkaz_id=existujuci.id, dovod="Prevádzkovateľ zverejnil príčinu.")
    )
    embedder = falosny_embedder({"Výpadok služby": 0.58}, "Príčina výpadku")
    assert KontrolaTem(model, embedder=embedder).over(
        Zaznam("tema", "Príčina výpadku"), [existujuci]).postupuje is postupuje


def test_model_nemoze_odkazat_na_neexistujuci_clanok():
    odpoved = PosudenieTemy(verdikt="duplicita", odkaz_id="vymyslene", dovod="Zhoda.")
    with pytest.raises(ValueError, match="neplatný záznam"):
        embedder = falosny_embedder({"Článok": 0.58}, "Téma")
        KontrolaTem(RunnableLambda(lambda _: odpoved), embedder=embedder).over(
            Zaznam("tema", "Téma"), [Zaznam("id", "Článok")])


def github_fixture(*, chyba_strany=False):
    volania = []
    pr = {"number": 42, "html_url": "https://github.com/test/bitoviny/pull/42", "created_at": "2025-09-03T00:00:00Z",
          "head": {"ref": "koncept/2025-09-03-stary", "sha": "head", "repo": {"full_name": REPO}}}
    podklady = {
        "na-hranici": markdown("Na hranici", "https://priklad.sk/hranica", TERAZ - timedelta(days=14), stiahnute=True),
        "prilis-stary": markdown("Mimo okna", "https://priklad.sk/mimo", TERAZ - timedelta(days=14, seconds=1)),
        "buducnost": markdown("Budúci", "https://priklad.sk/buduci", TERAZ + timedelta(seconds=1)),
        "bez-schvalenia": markdown("Neschválený", "https://priklad.sk/pokus", redaktori={"autor": "klara"}),
        "koncept": markdown("Starý koncept", "https://priklad.sk/koncept"),
    }
    prefix = f"/repos/{REPO}"

    def odpoved(request):
        cesta = request.url.path.removeprefix(prefix)
        volania.append((cesta, request.url.query))
        if cesta == "/pulls":
            return httpx.Response(200, json=[], headers={"link": '<https://api.github.com/repositories/7/pulls?page=2>; rel="next"'})
        if cesta == "/repositories/7/pulls":
            return httpx.Response(403 if chyba_strany else 200, json=[pr])
        if cesta == "/pulls/42/files":
            return httpx.Response(200, json=[{"filename": "content/clanky/stary.md", "sha": "koncept", "status": "added"}])
        odpovede = {
            "/pulls/42": pr,
            "/git/ref/heads/main": {"object": {"sha": "main-commit"}},
            "/git/commits/main-commit": {"tree": {"sha": "koren"}},
            "/git/trees/koren": {"truncated": False, "tree": [{"path": "content", "type": "tree", "sha": "obsah"}]},
            "/git/trees/obsah": {"truncated": False, "tree": [{"path": "clanky", "type": "tree", "sha": "clanky"}]},
            "/git/trees/clanky": {"truncated": False, "tree": [
                {"path": sha + ".md", "type": "blob", "sha": sha} for sha in podklady if sha != "koncept"
            ]},
        }
        if cesta.startswith("/git/blobs/"):
            sha = cesta.rsplit("/", 1)[-1]
            data = {"encoding": "base64", "content": base64.b64encode(podklady[sha].encode()).decode()}
        else:
            data = odpovede[cesta]
        return httpx.Response(200, json=data)

    return GitHub("test-token", REPO, transport=httpx.MockTransport(odpoved)), volania


def test_archiv_berie_vsetky_pr_a_presny_cas_zverejnenia():
    gh, volania = github_fixture()
    with gh:
        archiv = ArchivGitHub(gh, TERAZ)
        pred = archiv.nacitaj()
        # Len posledných 14 dní; starší, budúci a neschválený článok chýbajú,
        # otvorený koncept zostáva bez ohľadu na vek.
        assert [z.titulok for z in pred.zaznamy] == ["Na hranici", "Starý koncept"]
        assert prekazka_zapisu(archiv, KontrolaTem(), "prilis-stary", Zaznam("tema", "Téma"), pred.zaznamy)
        pocet_blobov = sum(cesta.startswith("/git/blobs/") for cesta, _ in volania)
        assert pocet_blobov == 5
        assert any(cesta == "/repositories/7/pulls" for cesta, _ in volania)


def test_neuplne_strankovanie_zastavi_kontrolu():
    gh, _ = github_fixture(chyba_strany=True)
    with gh, pytest.raises(RuntimeError, match="403"):
        ArchivGitHub(gh, TERAZ).nacitaj()


def test_zmeny_medzi_vyberom_a_zapisom_su_predmetom_novej_kontroly():
    gh, _ = github_fixture()
    with gh:
        archiv = ArchivGitHub(gh, TERAZ)
        tema = Zaznam("t", "Nový titulok", zdroje=(("", "https://priklad.sk/koncept?utm_campaign=test"),))
        vysledok = prekazka_zapisu(archiv, KontrolaTem(), "novy-titulok", tema)
        assert "pull/42" in vysledok


def test_pred_zapisom_sa_zohladni_clanok_zverejneny_pocas_behu():
    gh, _ = github_fixture()
    with gh:
        archiv = ArchivGitHub(gh, TERAZ)
        povodne = archiv.nacitaj()
        tema = Zaznam("t", "Správa z tohto behu", zdroje=(("", "https://priklad.sk/buduci"),))
        vysledok = prekazka_zapisu(
            archiv, KontrolaTem(), "iny-slug", tema, povodne.zaznamy,
            teraz=TERAZ + timedelta(seconds=2),
        )
        assert "buducnost.md" in vysledok


def test_beh_nahradi_duplicitu_rezervnou_temou_a_dry_run_nezapisuje(tmp_path, monkeypatch, caplog):
    den = date(2026, 11, 12)
    raw = tmp_path / "data" / "raw"
    raw.mkdir(parents=True)

    def kandidat(titulok, url):
        return {"titulok": titulok, "spravy": [{"titulok": titulok, "url": url}]}

    vstup = [
        kandidat("Neoverená téma", "https://priklad.sk/neoverena"),
        kandidat("Nadpis starého konceptu v inom jazyku", "https://priklad.sk/koncept?utm_source=zdroj"),
        kandidat("Prvá nová", "https://priklad.sk/nova"),
        kandidat("Prvá nová premenovaná", "https://priklad.sk/nova?utm_medium=RSS"),
        kandidat("Druhá nová", "https://priklad.sk/druha"),
    ]
    (raw / f"temy-{den}.json").write_text(json.dumps({"temy": vstup}), encoding="utf-8")

    def vyber(kandidati, pocet, *, config, s_rezervou):
        assert s_rezervou and pocet == 2
        return [{"tema": tema} for tema in kandidati]

    def posudenie(spravy):
        if json.loads(spravy[-1].content)["tema"]["titulok"] == "Neoverená téma":
            raise RuntimeError("Všetky modely zlyhali.")
        return PosudenieTemy(verdikt="nova", odkaz_id="", dovod="Bez zhody.")

    falosny_model = RunnableLambda(posudenie)
    monkeypatch.setattr(redakcia, "KOREN", tmp_path)
    monkeypatch.setattr(redakcia, "langfuse_klient", lambda: None)
    monkeypatch.setattr(redakcia, "vyber_temy", vyber)
    embedder = falosny_embedder({"Na hranici": 0.58, "Mimo okna": 0.58, "Starý koncept": 0.58}, "Neoverená")
    monkeypatch.setattr(redakcia, "KontrolaTem", lambda: KontrolaTem(falosny_model, embedder=embedder))
    monkeypatch.setattr(redakcia, "zostav_graf", lambda: pytest.fail("Dry run nesmie spustiť písanie."))
    gh, _ = github_fixture()
    with gh, caplog.at_level("INFO"):
        assert redakcia.spusti(den, 2, gh=gh, iba_kontrola=True, teraz=TERAZ) == []
    assert caplog.text.count("duplicita –") == 2
    assert "Róbert | Neoverená téma | neoverena" in caplog.text
    assert "Róbert | Druhá nová | nova" in caplog.text
    assert "Róbert schválil tém: 2" in caplog.text
    assert not (tmp_path / "data" / "koncepty").exists()


def test_neplatny_odkaz_spusti_zalozny_model(monkeypatch):
    from bitoviny import llm

    class Provider:
        def __init__(self, id):
            self.id = id

        def with_structured_output(self, schema, **kwargs):
            return RunnableLambda(
                lambda _: schema(verdikt="duplicita", odkaz_id=self.id, dovod="Rovnaká udalosť.")
            )

    config = {"kontrola_duplicit": {"modely": [
        {"provider": "test", "model": "mimo-vstupu"},
        {"provider": "test", "model": "clanok"},
    ]}}
    monkeypatch.setattr(llm, "konfiguracia", lambda: config)
    monkeypatch.setattr(llm, "_vytvor", lambda spec, _: Provider(spec["model"]))
    embedder = falosny_embedder({"Starší článok": 0.58}, "Nová téma")
    vysledok = KontrolaTem(embedder=embedder).over(Zaznam("tema", "Nová téma"), [Zaznam("clanok", "Starší článok")])
    assert vysledok.zhoda.id == "clanok"


def test_limit_gemini_pocka_a_zaloguje_zlyhania_zaloh(monkeypatch, caplog):
    from bitoviny import llm

    volania = []
    pauzy = []

    def gemini(_):
        volania.append("gemini")
        raise RuntimeError("429 RESOURCE_EXHAUSTED: requests per minute. Please retry in 38.99s.")

    def groq(_):
        volania.append("groq")
        raise ValueError("Chýba verdikt.")

    def deepseek(_):
        volania.append("deepseek")
        return "nova"

    modely = {"google": gemini, "groq": groq, "deepinfra": deepseek}
    monkeypatch.setattr(llm, "_vytvor", lambda spec, _: (
        RunnableLambda(modely[spec["provider"]]) if spec["provider"] in modely else None
    ))
    monkeypatch.setattr(llm.time, "sleep", pauzy.append)
    assert llm.model_pre("kontrola_duplicit").invoke([]) == "nova"
    assert volania == ["gemini", "gemini", "groq", "deepseek"]
    assert pauzy == [39.99]
    assert "google:gemini-3.5-flash-lite" in caplog.text
    assert "groq:openai/gpt-oss-120b | Chýba verdikt." in caplog.text


def test_deepseek_vrati_validovany_verdikt_cez_json_schemu(monkeypatch):
    from bitoviny import llm
    from langchain_openai import ChatOpenAI

    def odpoved(req):
        payload = json.loads(req.content)
        assert req.url.host == "api.deepinfra.com"
        assert payload["model"] == "deepseek-ai/DeepSeek-V4-Flash-0731"
        assert payload["response_format"]["type"] == "json_schema"
        verdikt = {"verdikt": "nova", "odkaz_id": "", "dovod": "Bez zhody."}
        return httpx.Response(200, json={
            "id": "test", "model": payload["model"],
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": json.dumps(verdikt)}}],
        })

    with httpx.Client(transport=httpx.MockTransport(odpoved)) as klient:
        monkeypatch.setattr("langchain_openai.ChatOpenAI", lambda **kw: ChatOpenAI(http_client=klient, **kw))
        for kluc in ("GOOGLE_API_KEY", "GROQ_API_KEY", "OPENROUTER_API_KEY"):
            monkeypatch.setenv(kluc, "")
        monkeypatch.setenv("DEEPINFRA_API_KEY", "test")
        model = llm.model_pre("kontrola_duplicit", PosudenieTemy, over_vystup=KontrolaTem._over_odkaz)
        embedder = falosny_embedder({"Archív": 0.58}, "Téma")
        verdikt = KontrolaTem(model, embedder=embedder).over(Zaznam("t", "Téma"), [Zaznam("a", "Archív")])
        assert verdikt.verdikt == "nova"


def test_nedostupna_kontrola_nepovoli_neoverenu_temu():
    def chyba(_):
        raise RuntimeError("Všetky modely zlyhali.")

    kontrola = KontrolaTem(RunnableLambda(chyba), embedder=falosny_embedder({"Archív": 0.58}, "Téma"))
    vysledok = kontrola.over(Zaznam("t", "Téma"), [Zaznam("a", "Archív")])
    assert vysledok.verdikt == "neoverena"
    assert not vysledok.postupuje


def _pozorovaci_zaznam(caplog):
    riadky = [r.getMessage() for r in caplog.records
              if r.getMessage().startswith("POZOROVACIA_KONTROLA_DUPLICIT ")]
    assert len(riadky) == 1
    return json.loads(riadky[0].split(" ", 1)[1])


def test_pozorovaci_rezim_je_predvoleny_a_rozhoduje_llm(caplog, monkeypatch):
    monkeypatch.delenv("BITOVINY_KONTROLA_DUPLICIT_REZIM", raising=False)
    existujuci = Zaznam("clanok", "Výpadok služby v Bratislave")
    embedder = falosny_embedder({"Výpadok služby": 0.85}, "Service outage")
    model = RunnableLambda(lambda _: PosudenieTemy(
        verdikt="novy_vyvoj", odkaz_id="clanok", dovod="Nový doložený fakt."))
    kontrola = KontrolaTem(model, embedder=embedder)
    assert kontrola.rezim == "pozorovaci"
    with caplog.at_level("INFO", logger="duplicity"):
        vysledok = kontrola.over(Zaznam("tema:1", "Service outage in Bratislava"), [existujuci])
    # Python by vyradil, ale v pozorovacom režime rozhoduje LLM a téma postupuje.
    assert vysledok.verdikt == "novy_vyvoj" and vysledok.postupuje
    zaznam = _pozorovaci_zaznam(caplog)
    assert zaznam["rezim"] == "pozorovaci"
    assert zaznam["python_verdikt"] == "duplicita" and zaznam["python_vyradil"] is True
    assert zaznam["llm_verdikt"] == "novy_vyvoj" and zaznam["llm_vyradil"] is False
    assert zaznam["porovnanie"] == "python_vyradil_llm_pustil"
    assert zaznam["najpodobnejsi_id"] == "clanok"
    assert zaznam["podobnost"] == pytest.approx(0.85, abs=0.01)
    assert zaznam["odstup"] == pytest.approx(0.85, abs=0.01)
    assert zaznam["rozhodnutie"] == "novy_vyvoj" and zaznam["postupuje"] is True


def test_pozorovaci_rezim_zaloguje_aj_opacny_nesuhlas(caplog):
    existujuci = Zaznam("clanok", "Výpadok služby")
    embedder = falosny_embedder({"Výpadok služby": 0.3}, "Nová téma")
    model = RunnableLambda(lambda _: PosudenieTemy(
        verdikt="duplicita", odkaz_id="clanok", dovod="Rovnaká udalosť."))
    kontrola = KontrolaTem(model, embedder=embedder, rezim="pozorovaci")
    with caplog.at_level("INFO", logger="duplicity"):
        vysledok = kontrola.over(Zaznam("tema:2", "Nová téma"), [existujuci])
    assert vysledok.verdikt == "duplicita" and not vysledok.postupuje
    zaznam = _pozorovaci_zaznam(caplog)
    assert zaznam["python_verdikt"] == "nova" and zaznam["python_vyradil"] is False
    assert zaznam["porovnanie"] == "python_pustil_llm_vyradil"


def test_pozorovaci_rezim_pri_vypadku_api_rozhoduje_llm_a_loguje_chybu(caplog):
    def embedder(_):
        raise RuntimeError("DeepInfra nedostupná.")

    model = RunnableLambda(lambda _: PosudenieTemy(
        verdikt="nova", odkaz_id="", dovod="Bez zhody."))
    kontrola = KontrolaTem(model, embedder=embedder, rezim="pozorovaci")
    with caplog.at_level("INFO", logger="duplicity"):
        vysledok = kontrola.over(Zaznam("tema:3", "Téma"), [Zaznam("a", "Archív")])
    assert vysledok.verdikt == "nova" and vysledok.postupuje
    zaznam = _pozorovaci_zaznam(caplog)
    assert zaznam["python_verdikt"] == "chyba"
    assert "DeepInfra" in zaznam["chyba"]
    assert zaznam["llm_verdikt"] == "nova"


def test_plny_rezim_sa_zapne_premennou_prostredia(monkeypatch):
    monkeypatch.setenv("BITOVINY_KONTROLA_DUPLICIT_REZIM", "plny")
    assert KontrolaTem().rezim == "plny"
    monkeypatch.setenv("BITOVINY_KONTROLA_DUPLICIT_REZIM", "neplatny")
    assert KontrolaTem().rezim == "pozorovaci"
