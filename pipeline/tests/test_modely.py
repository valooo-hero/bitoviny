"""Pôvod modelov pri koncepte: ktorý model urobil ktorý krok.

Záznam patrí do redakčnej správy (karta Modely v /admin/), nikdy do článku
pre web. Zaznamenáva sa skutočne úspešný model po zálohách, nie primárny
z konfigurácie.
"""

import json
import math
from datetime import date, datetime, timezone

import yaml
from langchain_core.runnables import RunnableLambda

from bitoviny.redakcia.__main__ import koncept_na_markdown, modely_do_spravy
from bitoviny.redakcia.duplicity import KontrolaTem, PosudenieTemy, Zaznam
from bitoviny.redakcia.factcheck import Factcheck, Tvrdenie
from bitoviny.redakcia.graf import vyber_temy, zostav_graf
from bitoviny.redakcia.korektura import Korektura
from bitoviny.redakcia.modely import Koncept, VybranaTema, VyberTem, zaznam_modelu
from bitoviny.redakcia.obrazky import Dopyty
from bitoviny.redakcia.publikacia import clanok_pre_web, redakcna_sprava

ZDROJ = "AMD says MEXT runs on 145 servers today."


def _tema() -> dict:
    return {
        "titulok": "AMD MEXT", "pocet_zdrojov": 2, "signal_hn": 0,
        "spravy": [
            {"zdroj": "a", "zdroj_nazov": "Zdroj A", "titulok": "AMD MEXT",
             "url": "https://a.example/1", "publikovane": "2026-11-11T10:00:00+00:00",
             "zhrnutie": "", "text": ZDROJ, "obrazky": []},
            {"zdroj": "b", "zdroj_nazov": "Zdroj B", "titulok": "AMD memory",
             "url": "https://b.example/1", "publikovane": "2026-11-11T11:00:00+00:00",
             "zhrnutie": "", "text": "AMD acquired MEXT in June.", "obrazky": []},
        ],
    }


def _koncept(telo: str, prompt: str = "A memory chip.") -> Koncept:
    return Koncept(
        titulok="AMD udrží výkon s polovicou pamäte",
        perex="Technológia MEXT beží na 145 serveroch a firma ju chce rozšíriť.",
        sekcia="hardver", tagy=["AMD", "MEXT"], telo=telo,
        pouzite_zdroje=["https://a.example/1", "https://b.example/1"],
        prompt_ilustracie=prompt, poznamky_pre_editora="",
    )


def _so_zdrojom(hodnota, provider: str, model: str):
    return hodnota, {"provider": provider, "model": model}


def test_zdroj_patri_uspesnej_zalohe(monkeypatch):
    from bitoviny import llm

    monkeypatch.setattr(llm, "konfiguracia", lambda: {"autorka": {"modely": [
        {"provider": "google", "model": "prvy"},
        {"provider": "groq", "model": "uspesna-zaloha"},
    ]}})

    def vytvor(spec, teplota):
        def odpoved(_):
            if spec["model"] == "prvy":
                raise RuntimeError("výpadok primárneho modelu")
            return _koncept("slovo " * 400)

        class FalosnyModel(RunnableLambda):
            def with_structured_output(self, schema, **kwargs):
                return self

        return FalosnyModel(odpoved)

    monkeypatch.setattr(llm, "_vytvor", vytvor)
    koncept, zdroj = llm.model_pre("autorka", Koncept, so_zdrojom=True).invoke([])
    assert koncept.titulok.startswith("AMD")
    assert zdroj == {"provider": "groq", "model": "uspesna-zaloha"}


def test_vyber_temy_zaznamena_model():
    model = RunnableLambda(lambda _: _so_zdrojom(
        VyberTem(vybrane=[VybranaTema(cislo=1, sekcia="hardver", dovod="d")]),
        "groq", "openai/gpt-oss-120b"))
    stavy = vyber_temy([_tema()], pocet=1, model=model)
    assert stavy[0]["modely"] == [{
        "krok": "vyber_temy", "nazov": "Výber témy", "rola": "vyber_tem",
        "provider": "groq", "model": "openai/gpt-oss-120b",
    }]


def test_graf_zaznamena_kroky_a_autora_po_oprave_inym_modelom():
    def autorka(spravy):
        if "<nalezy>" in spravy[-1].content:  # oprava po factchecke, iný model
            return _so_zdrojom(
                _koncept("MEXT beží na 145 serveroch. " + "slovo " * 400, "A repaired chip."),
                "openrouter", "baidu/ernie-5.5-flash-preview:free")
        return _so_zdrojom(
            _koncept("MEXT beží na 450 serveroch. " + "slovo " * 400),
            "google", "gemini-3.8-flash")

    volania_factchecku = {"n": 0}

    def factcheck(spravy):
        volania_factchecku["n"] += 1
        if "450" in spravy[-1].content:
            return _so_zdrojom(Factcheck(
                tvrdenia=[Tvrdenie(text="MEXT beží na 450 serveroch", typ="cislo",
                                   verdikt="v_rozpore", zdroj="Zdroj A",
                                   dokaz="MEXT runs on 145 servers today",
                                   navrh_opravy="145 serveroch")],
                celkove_hodnotenie="Chyba."), "google", "gemini-3.5-flash-lite")
        return _so_zdrojom(Factcheck(
            tvrdenia=[Tvrdenie(text="MEXT beží na 145 serveroch", typ="cislo",
                               verdikt="potvrdene", zdroj="Zdroj A",
                               dokaz="MEXT runs on 145 servers today")],
            celkove_hodnotenie="V poriadku."), "groq", "openai/gpt-oss-120b")

    def fotoeditor(_):
        raise RuntimeError("limit")

    graf = zostav_graf(
        model_autorky=RunnableLambda(autorka),
        model_factchecku=RunnableLambda(factcheck),
        model_korektury=RunnableLambda(
            lambda _: _so_zdrojom(Korektura(upravy=[]), "google", "gemini-3.5-flash-lite")),
        model_fotoeditora=RunnableLambda(fotoeditor),
        hladac_obrazkov=lambda dopyty: [],
        jazykova_sluzba=None,
    )
    zaciatok = [
        zaznam_modelu("vyber_temy", "Výber témy", "vyber_tem",
                      {"provider": "groq", "model": "openai/gpt-oss-120b"}),
        zaznam_modelu("kontrola_duplicit", "Kontrola duplicít", "kontrola_duplicit",
                      {"provider": "google", "model": "gemini-3.5-flash-lite"}),
    ]
    v = graf.invoke({"tema": _tema(), "modely": zaciatok})

    kroky = v["modely"]
    assert [z["krok"] for z in kroky] == [
        "vyber_temy", "kontrola_duplicit", "autorka", "factcheck",
        "oprava", "factcheck", "korektura", "fotoeditor",
    ]
    assert [z["kolo"] for z in kroky if z["krok"] == "factcheck"] == [1, 2]
    assert [z["model"] for z in kroky if z["krok"] == "factcheck"] == [
        "gemini-3.5-flash-lite", "openai/gpt-oss-120b"]
    oprava = next(z for z in kroky if z["krok"] == "oprava")
    assert oprava["kolo"] == 1 and oprava["provider"] == "openrouter"
    # Autor článku aj promptu je model opravy, lebo vytvoril finálny Koncept.
    zaloha = {"provider": "openrouter", "model": "baidu/ernie-5.5-flash-preview:free"}
    assert v["model_autora_clanku"] == zaloha
    assert v["model_autora_promptu"] == zaloha
    assert v["koncept"].prompt_ilustracie == "A repaired chip."
    # Fotoeditor zlyhal: model chýba a poznámka hovorí, že sa hľadalo podľa tagov.
    foto = kroky[-1]
    assert foto["model"] is None and "tagy" in foto["poznamka"]
    assert v["obrazky"]["dopyty"] == ["AMD", "MEXT"]


def test_zahodene_rozsirenie_nemeni_autora():
    dlzky = iter([300, 120])

    def autorka(_):
        return _so_zdrojom(_koncept("slovo " * next(dlzky)), "google", "gemini-3.8-flash")

    graf = zostav_graf(
        model_autorky=RunnableLambda(autorka),
        model_factchecku=RunnableLambda(
            lambda _: _so_zdrojom(Factcheck(tvrdenia=[], celkove_hodnotenie="Ok."),
                                  "google", "gemini-3.5-flash-lite")),
        model_korektury=RunnableLambda(lambda _: Korektura(upravy=[])),
        model_fotoeditora=RunnableLambda(lambda _: Dopyty(dopyty=["server"])),
        hladac_obrazkov=lambda dopyty: [],
        jazykova_sluzba=None,
    )
    v = graf.invoke({"tema": _tema()})
    rozsirenie = next(z for z in v["modely"] if z["krok"] == "rozsirenie")
    assert "zahodil" in rozsirenie["poznamka"]
    assert v["model_autora_clanku"] == {"provider": "google", "model": "gemini-3.8-flash"}
    # Falošné modely bez zdroja sa zaznamenajú ako nezaznamenané, nie odhadom.
    korektura = next(z for z in v["modely"] if z["krok"] == "korektura")
    assert korektura["model"] is None and korektura["poznamka"] == "model nezaznamenaný"


def test_zlyhana_korektura_sa_zaznaci():
    def spadne(_):
        raise RuntimeError("limit")

    graf = zostav_graf(
        model_autorky=RunnableLambda(
            lambda _: _so_zdrojom(_koncept("slovo " * 400), "google", "gemini-3.8-flash")),
        model_factchecku=RunnableLambda(
            lambda _: Factcheck(tvrdenia=[], celkove_hodnotenie="Ok.")),
        model_korektury=RunnableLambda(spadne),
        model_fotoeditora=RunnableLambda(
            lambda _: _so_zdrojom(Dopyty(dopyty=["server"]), "groq", "openai/gpt-oss-120b")),
        hladac_obrazkov=lambda dopyty: [],
        jazykova_sluzba=None,
    )
    v = graf.invoke({"tema": _tema()})
    korektura = next(z for z in v["modely"] if z["krok"] == "korektura")
    assert korektura["model"] is None and "zlyhala" in korektura["poznamka"]


def _embedder(podobnost: float):
    def embed(texty):
        vektory = []
        for text in texty:
            if "Nová téma" in text:
                vektory.append([1.0] + [0.0] * 15)
            else:
                vektory.append([podobnost, math.sqrt(1 - podobnost ** 2)] + [0.0] * 14)
        return vektory

    return embed


def test_duplicity_zaznamena_llm_modely_davok_unikatne():
    volania = {"n": 0}

    def model(_):
        volania["n"] += 1
        zdroj = ("google", "gemini-3.5-flash-lite") if volania["n"] == 1 else ("groq", "openai/gpt-oss-120b")
        return _so_zdrojom(
            PosudenieTemy(verdikt="nova", odkaz_id="", dovod="Bez zhody."), *zdroj)

    archiv = [Zaznam(str(i), f"Starší článok {i}") for i in range(10)]  # dve dávky
    vysledok = KontrolaTem(
        RunnableLambda(model), embedder=_embedder(0.3), rezim="pozorovaci",
    ).over(Zaznam("t", "Nová téma"), archiv)
    assert vysledok.postupuje
    llm = [z for z in vysledok.modely if z["krok"] == "kontrola_duplicit"]
    assert [z["model"] for z in llm] == ["gemini-3.5-flash-lite", "openai/gpt-oss-120b"]
    embeddingy = next(z for z in vysledok.modely if z["krok"] == "kontrola_duplicit_embeddingy")
    assert "pozorovací režim" in embeddingy["poznamka"]


def test_duplicity_bez_llm_sa_zaznaci():
    vysledok = KontrolaTem(
        RunnableLambda(lambda _: (_ for _ in ()).throw(AssertionError("LLM sa nesmie volať"))),
        embedder=_embedder(0.3), rezim="plny",
    ).over(Zaznam("t", "Nová téma"), [Zaznam("a", "Starší článok")])
    assert vysledok.verdikt == "nova"
    zaznamy = [z for z in vysledok.modely if z["krok"] == "kontrola_duplicit"]
    assert len(zaznamy) == 1 and zaznamy[0]["model"] is None
    assert "LLM neprebehol" in zaznamy[0]["poznamka"]


def test_modely_idu_do_spravy_nie_do_clanku():
    stav = {
        "tema": _tema(), "dovod_vyberu": "Dôvod.", "upozornenia": [],
        "modely": [zaznam_modelu("autorka", "Autorka – prvý koncept", "autorka",
                                 {"provider": "google", "model": "gemini-3.8-flash"})],
        "model_autora_clanku": {"provider": "google", "model": "gemini-3.8-flash"},
        "model_autora_promptu": {"provider": "google", "model": "gemini-3.8-flash"},
    }
    md = koncept_na_markdown(_koncept("slovo " * 400), stav, date(2026, 11, 11), None)
    _, fm_text, telo = md.split("---\n", 2)
    fm = yaml.safe_load(fm_text)
    assert fm["koncept"]["modely"]["autor_clanku"]["model"] == "gemini-3.8-flash"
    assert fm["koncept"]["modely"]["kroky"][0]["krok"] == "autorka"

    sprava = redakcna_sprava(fm, "amd-mext", telo)
    assert sprava["modely"] == fm["koncept"]["modely"]
    json.dumps(sprava)  # správa musí byť serializovateľná do JSON

    web = clanok_pre_web(fm, telo, datetime(2026, 11, 12, tzinfo=timezone.utc))
    assert "gemini-3.8-flash" not in web and "modely" not in web
    _, web_fm, _ = web.split("---\n", 2)
    assert set(yaml.safe_load(web_fm)) == {
        "title", "perex", "sekcia", "tagy", "publikovane", "obrazok", "redaktori", "zdroje"}


def test_modely_do_spravy_bez_zaznamu_je_neznamy_autor():
    sprava = modely_do_spravy({"tema": _tema()})
    assert sprava["kroky"] == []
    assert sprava["autor_clanku"] == {
        "provider": None, "model": None, "poznamka": "model nezaznamenaný"}
    assert sprava["autor_promptu_ilustracie"] == sprava["autor_clanku"]
