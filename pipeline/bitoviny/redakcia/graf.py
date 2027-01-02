"""Redakčný graf v LangGraphe.

    START -> autorka -(krátky? rozšírenie)-> factcheck -+-> korektura -> fotoeditor -> END
                           ^       |
                           +- oprava (najviac MAX_OPRAV kôl)
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Callable

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import END, START, StateGraph

from ..llm import KOREN, model_pre
from .factcheck import Factcheck, treba_opravit, zostav_nalezy
from .korektura import Korektura, languagetool, pevne_pravidla, rozdiel, vykonaj
from .obrazky import Dopyty, hladaj_alternativy, odporucanie, posud_obrazky
from .modely import Koncept, StavClanku, VyberTem, autor_modelu, rozbal_zdroj, zaznam_modelu

PROMPTY = Path(__file__).parent / "prompty"
ZASADY = KOREN / "docs" / "REDAKCNE-ZASADY.md"

MAX_ZNAKOV_ZDROJA = 7000
MAX_ZDROJOV = 5
MAX_OPRAV = 2  # koľkokrát smie factchecker vrátiť článok autorke
MIN_SLOV = 350  # kratší koncept dostane jeden pokus o rozšírenie zo zdrojov


def _prompt(nazov: str) -> str:
    return (PROMPTY / f"{nazov}.md").read_text(encoding="utf-8")


def _bez_znaciek(text: str) -> str:
    """Zdrojový text nesmie vedieť predčasne ukončiť svoj obal."""
    return re.sub(r"</?\s*zdroj[^>]*>", "", text, flags=re.IGNORECASE)


# ---------- výber tém ----------


def sprava_vyberu(kandidati: list[dict], pocet: int) -> str:
    riadky = []
    for i, t in enumerate(kandidati, 1):
        titulky = "; ".join(_bez_znaciek(s["titulok"])[:140] for s in t["spravy"][:3])
        riadky.append(f"{i}. [{t['pocet_zdrojov']} zdroje, HN {t['signal_hn']}] {titulky}")
    return f"Vyber najviac {pocet} vhodných tém a zoraď ich od najdôležitejšej.\n\n<temy>\n" + "\n".join(riadky) + "\n</temy>"


def vyber_temy(
    kandidati: list[dict], pocet: int, model: Any | None = None, config: dict | None = None,
    *, s_rezervou: bool = False,
) -> list[StavClanku]:
    # Článok má stáť na aspoň dvoch nezávislých zdrojoch. Jednozdrojové témy sa
    # modelu ponúknu len vtedy, keď viaczdrojových nie je dosť.
    viac = [t for t in kandidati if t.get("pocet_zdrojov", 0) >= 2]
    if len(viac) >= pocet:
        kandidati = viac
    limit = len(kandidati) if s_rezervou else pocet
    model = model or model_pre("vyber_tem", VyberTem, so_zdrojom=True)
    vyber, zdroj = rozbal_zdroj(model.invoke(
        [SystemMessage(_prompt("vyber_tem")), HumanMessage(sprava_vyberu(kandidati, limit))], config=config
    ))
    stavy, pouzite = [], set()
    for v in vyber.vybrane:
        # Model môže vrátiť číslo mimo rozsahu alebo duplicitu: také položky zahodíme.
        if not (1 <= v.cislo <= len(kandidati)) or v.cislo in pouzite:
            continue
        pouzite.add(v.cislo)
        stavy.append(StavClanku(
            tema=kandidati[v.cislo - 1], sekcia_navrh=v.sekcia, dovod_vyberu=v.dovod,
            modely=[zaznam_modelu("vyber_temy", "Výber témy", "vyber_tem", zdroj)],
        ))
    return stavy[:limit]


# ---------- autorka ----------


def sprava_autorky(stav: StavClanku) -> str:
    tema = stav["tema"]
    spravy = sorted(tema["spravy"], key=lambda s: len(s.get("text", "")), reverse=True)[:MAX_ZDROJOV]
    casti = [
        f"Téma: {_bez_znaciek(tema['titulok'])}",
        f"Navrhovaná sekcia: {stav.get('sekcia_navrh', 'podľa vlastného úsudku')}",
        "",
    ]
    for s in spravy:
        text = _bez_znaciek(s.get("text") or s.get("zhrnutie") or "")[:MAX_ZNAKOV_ZDROJA]
        casti.append(
            f'<zdroj nazov="{s["zdroj_nazov"]}" url="{s["url"]}" publikovane="{s["publikovane"]}">\n'
            f"Titulok: {_bez_znaciek(s['titulok'])}\n\n{text}\n</zdroj>\n"
        )
    return "\n".join(casti)


def skontroluj_koncept(k: Koncept, tema: dict) -> tuple[Koncept, list[str]]:
    """Mechanické kontroly, ktoré nepotrebujú jazykový model."""
    upozornenia: list[str] = []
    # Modely pri prepise adresy menia veľkosť písmen alebo koncové lomítko, preto
    # porovnávame normalizovane a do článku dávame pôvodnú adresu zo Zberača.
    def norm(u: str) -> str:
        return u.strip().lower().rstrip("/")

    zname = {norm(s["url"]): s["url"] for s in tema["spravy"]}

    nezname = [u for u in k.pouzite_zdroje if norm(u) not in zname]
    if nezname:
        upozornenia.append(f"Autorka uviedla zdroje, ktoré nedostala: {nezname}. Boli odstránené.")
    zdroje = list(dict.fromkeys(zname[norm(u)] for u in k.pouzite_zdroje if norm(u) in zname)) or sorted(zname.values())
    if len(zdroje) < 2 and len(zname) >= 2:
        upozornenia.append("Článok čerpá len z jedného zdroja, hoci ich bolo viac.")
    if len(zname) < 2:
        upozornenia.append("Téma má len jeden zdroj. Redakčné zásady žiadajú aspoň dva, zvážte doplnenie alebo zahodenie.")

    if len(k.titulok) > 110:
        upozornenia.append(f"Titulok má {len(k.titulok)} znakov, limit webu je 110.")
    if not (40 <= len(k.perex) <= 320):
        upozornenia.append(f"Perex má {len(k.perex)} znakov, web vyžaduje 40 až 320.")
    slov = len(k.telo.split())
    if not (250 <= slov <= 800):
        upozornenia.append(f"Telo má {slov} slov, cieľ je 400 až 600.")
    if re.search(r"^#\s", k.telo, flags=re.MULTILINE):
        upozornenia.append("Telo obsahuje nadpis prvej úrovne.")

    k = k.model_copy(update={"pouzite_zdroje": zdroje, "tagy": [t.strip() for t in k.tagy if t.strip()][:5]})
    return k, upozornenia


def _zaznam_konceptu(stav: StavClanku, krok: str, nazov: str, zdroj: dict | None,
                     *, kolo: int | None = None, poznamka: str | None = None) -> dict:
    """Záznam kroku, ktorý vytvoril finálny Koncept, aj so súhrnnými autormi.

    Článok aj prompt ilustrácie vznikajú v tom istom volaní (pole
    prompt_ilustracie schémy Koncept), preto majú rovnaký zdroj; ukladajú sa
    však zvlášť, aby karta Modely nemusela nič odhadovať.
    """
    autor = autor_modelu(zdroj)
    return {
        "modely": [*stav.get("modely", []),
                   zaznam_modelu(krok, nazov, "autorka", zdroj, kolo=kolo, poznamka=poznamka)],
        "model_autora_clanku": autor,
        "model_autora_promptu": dict(autor),
    }


def uzol_autorka(model: Any | None = None) -> Callable[[StavClanku], dict]:
    def autorka(stav: StavClanku) -> dict:
        m = model or model_pre("autorka", Koncept, so_zdrojom=True)
        system = _prompt("autorka").replace("{zasady}", ZASADY.read_text(encoding="utf-8"))
        koncept, zdroj = rozbal_zdroj(m.invoke([SystemMessage(system), HumanMessage(sprava_autorky(stav))]))
        koncept, upozornenia = skontroluj_koncept(koncept, stav["tema"])
        return {"koncept": koncept, "upozornenia": upozornenia,
                **_zaznam_konceptu(stav, "autorka", "Autorka – prvý koncept", zdroj)}

    return autorka


def pocet_slov(k: Koncept) -> int:
    return len(k.telo.split())


def po_autorke(stav: StavClanku) -> str:
    """Krátky koncept sa raz vráti autorke na rozšírenie, ešte pred factcheckom,
    aby factchecker overoval aj doplnené fakty."""
    if pocet_slov(stav["koncept"]) < MIN_SLOV and not stav.get("rozsirene"):
        return "rozsirenie"
    return "factcheck"


def uzol_rozsirenie(model: Any | None = None) -> Callable[[StavClanku], dict]:
    def rozsirenie(stav: StavClanku) -> dict:
        pred = stav["koncept"]
        slov_pred = pocet_slov(pred)
        try:
            m = model or model_pre("autorka", Koncept, so_zdrojom=True)
            system = _prompt("rozsirenie").replace("{zasady}", ZASADY.read_text(encoding="utf-8"))
            sprava = "\n".join([sprava_autorky(stav), koncept_ako_text(pred), f"Koncept má teraz {slov_pred} slov."])
            koncept, zdroj = rozbal_zdroj(m.invoke([SystemMessage(system), HumanMessage(sprava)]))
        except Exception as e:  # rozšírenie je bonus, jeho zlyhanie článok nezastaví
            return {"rozsirene": True,
                    "upozornenia": [*stav.get("upozornenia", []), f"Rozšírenie krátkeho konceptu zlyhalo: {str(e)[:150]}"],
                    "modely": [*stav.get("modely", []), zaznam_modelu(
                        "rozsirenie", "Rozšírenie konceptu", "autorka", None,
                        poznamka=f"rozšírenie zlyhalo: {str(e)[:150]}")]}
        # Model občas text skráti alebo prepíše na niečo iné: také rozšírenie sa zahodí
        # a autorom článku aj promptu ostáva predchádzajúce volanie.
        if pocet_slov(koncept) <= slov_pred:
            return {"rozsirene": True,
                    "modely": [*stav.get("modely", []), zaznam_modelu(
                        "rozsirenie", "Rozšírenie konceptu", "autorka", zdroj,
                        poznamka="výsledok sa zahodil, nebol dlhší než pôvodný koncept")]}
        koncept, upozornenia = skontroluj_koncept(koncept, stav["tema"])
        return {"koncept": koncept, "upozornenia": upozornenia, "rozsirene": True,
                "slov_pred_rozsirenim": slov_pred,
                **_zaznam_konceptu(stav, "rozsirenie", "Rozšírenie konceptu", zdroj)}

    return rozsirenie


# ---------- factcheck a oprava ----------


def zdrojove_texty(tema: dict) -> list[str]:
    # Adresa je súčasť toho, čo model vidí, a jej slug býva plný titulok s číslami.
    return ["\n".join([s["titulok"], s["url"], s.get("zhrnutie", ""), s.get("text", "")]) for s in tema["spravy"]]


def koncept_ako_text(k: Koncept) -> str:
    return "\n".join(["<koncept>", f"Titulok: {k.titulok}", "", f"Perex: {k.perex}", "", k.telo, "</koncept>"])


def uzol_factcheck(model: Any | None = None, *, po_korekture: bool = False) -> Callable[[StavClanku], dict]:
    def factcheck(stav: StavClanku, llm_config: RunnableConfig | None = None) -> dict:
        m = model or model_pre("factcheck", Factcheck, so_zdrojom=True)
        k = stav["koncept"]
        sprava = "\n".join([sprava_autorky(stav), koncept_ako_text(k)])
        try:
            fc, zdroj = rozbal_zdroj(m.invoke(
                [SystemMessage(_prompt("factcheck")), HumanMessage(sprava)],
                **({"config": llm_config} if llm_config else {}),
            ))
        except Exception as e:
            raise RuntimeError(f"Povinný factcheck zlyhal: {e}") from e
        nalezy = zostav_nalezy(fc, k, zdrojove_texty(stav["tema"]))
        kolo = stav.get("kolo", 0) + 1
        zaznam = {
            "kolo": kolo,
            "tvrdeni": len(fc.tvrdenia),
            "potvrdenych": sum(t.verdikt == "potvrdene" for t in fc.tvrdenia),
            "chyb": sum(n.zavaznost == "chyba" for n in nalezy),
            "upozorneni": sum(n.zavaznost == "upozornenie" for n in nalezy),
        }
        krok, nazov = ("factcheck_po_korekture", "Factcheck po korektúre") if po_korekture else ("factcheck", "Factcheck")
        return {
            "factcheck": fc,
            "nalezy": nalezy,
            "overeny_text": (k.titulok, k.perex, k.telo),
            "kolo": kolo,
            "historia": stav.get("historia", []) + [zaznam],
            "modely": [*stav.get("modely", []),
                       zaznam_modelu(krok, nazov, "factcheck", zdroj,
                                     kolo=None if po_korekture else kolo)],
        }

    return factcheck


def po_factchecku(stav: StavClanku) -> str:
    if treba_opravit(stav["nalezy"]) and stav["kolo"] <= MAX_OPRAV:
        return "oprava"
    return "koniec"


def sprava_opravy(stav: StavClanku) -> str:
    riadky = []
    for i, n in enumerate((n for n in stav["nalezy"] if n.zavaznost == "chyba"), 1):
        riadky += [
            f"{i}. {n.text}",
            f"   Problém: {n.komentar}",
            f"   Návrh: {n.navrh_opravy or 'opraviť podľa zdroja'}",
        ]
    return "\n".join([sprava_autorky(stav), koncept_ako_text(stav["koncept"]), "<nalezy>", *riadky, "</nalezy>"])


def uzol_oprava(model: Any | None = None) -> Callable[[StavClanku], dict]:
    def oprava(stav: StavClanku) -> dict:
        m = model or model_pre("autorka", Koncept, so_zdrojom=True)
        system = _prompt("oprava").replace("{zasady}", ZASADY.read_text(encoding="utf-8"))
        koncept, zdroj = rozbal_zdroj(m.invoke([SystemMessage(system), HumanMessage(sprava_opravy(stav))]))
        koncept, upozornenia = skontroluj_koncept(koncept, stav["tema"])
        poradie = 1 + sum(1 for z in stav.get("modely", []) if z.get("krok") == "oprava")
        return {"koncept": koncept, "upozornenia": upozornenia,
                **_zaznam_konceptu(stav, "oprava", "Oprava po factchecke", zdroj, kolo=poradie)}

    return oprava


# ---------- korektúra ----------


def clanok_ako_text(k: Koncept) -> str:
    return "\n".join(["<clanok>", f"[titulok] {k.titulok}", "", f"[perex] {k.perex}", "", "[telo]", k.telo, "</clanok>"])


def uzol_korektura(model: Any | None = None, jazykova_sluzba: Callable | None = languagetool) -> Callable[[StavClanku], dict]:
    """Tri vrstvy: jazykový model, pevné pravidlá a LanguageTool. Každá úprava prejde
    tou istou kontrolou (čísla, mená, rozsah) a vykoná sa nad textom po predošlej vrstve."""

    def korektura(stav: StavClanku) -> dict:
        pred = stav["koncept"]
        aktualny, vysledky, chyba = pred, [], ""
        zdroj_modelu = None
        try:
            m = model or model_pre("korektura", Korektura, so_zdrojom=True)
            navrh, zdroj_modelu = rozbal_zdroj(
                m.invoke([SystemMessage(_prompt("korektura")), HumanMessage(clanok_ako_text(pred))]))
            zdroj = (f"{zdroj_modelu['model']} ({zdroj_modelu['provider']})"
                     if zdroj_modelu else "LLM – model nezaznamenaný")
            aktualny, vysledky = vykonaj(aktualny, navrh, zdroj=zdroj)
        except Exception as e:  # výpadok korektorky nesmie zahodiť overený článok
            chyba = f"Jazykový model neprebehol: {str(e)[:200]}"

        aktualny, z_pravidiel = vykonaj(aktualny, Korektura(upravy=pevne_pravidla(aktualny)), zdroj="Pevné pravidlá")
        z_lt, podozrive = [], []
        if jazykova_sluzba is not None:
            upravy_lt, podozrive = jazykova_sluzba(aktualny)
            aktualny, z_lt = vykonaj(aktualny, Korektura(upravy=upravy_lt), zdroj="LanguageTool")

        vysledok = {
            "upravy": [v.model_dump() for v in [*vysledky, *z_pravidiel, *z_lt]],
            "podozrive": podozrive,
            "diff": rozdiel(pred, aktualny),
        }
        if chyba:
            vysledok["chyba"] = chyba
        zaznam = zaznam_modelu(
            "korektura", "Korektúra (LLM)", "korektura", zdroj_modelu,
            poznamka=(f"LLM korektúra zlyhala, bežali len pevné pravidlá a LanguageTool: {chyba}"
                      if chyba else None),
        )
        return {"koncept": aktualny, "korektura": vysledok,
                "modely": [*stav.get("modely", []), zaznam]}

    return korektura


# ---------- fotoeditor ----------


def uzol_fotoeditor(model: Any | None = None, hladac: Callable[[list[str]], list] | None = None) -> Callable[[StavClanku], dict]:
    def fotoeditor(stav: StavClanku) -> dict:
        k = stav["koncept"]
        povodne = posud_obrazky(stav["tema"], firmy=set(k.tagy))
        zdroj, poznamka = None, None
        try:
            m = model or model_pre("fotoeditor", Dopyty, so_zdrojom=True)
            vstup = f"Titulok: {k.titulok}\nPerex: {k.perex}\nTagy: {', '.join(k.tagy)}"
            odpoved, zdroj = rozbal_zdroj(m.invoke([SystemMessage(_prompt("fotoeditor")), HumanMessage(vstup)]))
            dopyty = [d.strip() for d in odpoved.dopyty if d.strip()]
        except Exception:
            dopyty = k.tagy[:2]  # bez modelu hľadáme aspoň podľa tagov
            poznamka = "model zlyhal, vyhľadávacie výrazy sú tagy článku"
        alternativy = (hladac or hladaj_alternativy)(dopyty)
        return {
            "modely": [*stav.get("modely", []), zaznam_modelu(
                "fotoeditor", "Fotoeditor – výrazy do fotobánk", "fotoeditor", zdroj,
                poznamka=poznamka)],
            "obrazky": {
                "odporucanie": odporucanie(povodne, alternativy),
                "povodne": [p.model_dump() for p in povodne],
                "dopyty": dopyty,
                "alternativy": [a.model_dump() for a in alternativy],
                "prompt_ilustracie": k.prompt_ilustracie,
            }
        }

    return fotoeditor


def zostav_graf(
    model_autorky: Any | None = None,
    jazykova_sluzba: Callable | None = languagetool,
    model_factchecku: Any | None = None,
    model_korektury: Any | None = None,
    model_fotoeditora: Any | None = None,
    hladac_obrazkov: Callable[[list[str]], list] | None = None,
):
    g = StateGraph(StavClanku)
    g.add_node("autorka", uzol_autorka(model_autorky))
    g.add_node("rozsirenie", uzol_rozsirenie(model_autorky))
    g.add_node("factcheck", uzol_factcheck(model_factchecku))
    g.add_node("oprava", uzol_oprava(model_autorky))
    g.add_node("korektura", uzol_korektura(model_korektury, jazykova_sluzba))
    g.add_node("fotoeditor", uzol_fotoeditor(model_fotoeditora, hladac_obrazkov))
    g.add_edge(START, "autorka")
    g.add_conditional_edges("autorka", po_autorke, {"rozsirenie": "rozsirenie", "factcheck": "factcheck"})
    g.add_edge("rozsirenie", "factcheck")
    g.add_conditional_edges("factcheck", po_factchecku, {"oprava": "oprava", "koniec": "korektura"})
    g.add_edge("oprava", "factcheck")
    g.add_edge("korektura", "fotoeditor")
    g.add_edge("fotoeditor", END)
    return g.compile()
