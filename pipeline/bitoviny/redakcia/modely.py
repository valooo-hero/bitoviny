"""Štruktúrované výstupy agentov a stav grafu."""

from __future__ import annotations

from typing import Any, Literal, TypedDict

from pydantic import BaseModel, Field

Sekcia = Literal["ai", "bezpecnost", "hardver", "mobil", "softver", "veda", "biznis", "slovensko-eu"]


class VybranaTema(BaseModel):
    cislo: int = Field(description="Číslo témy zo zoznamu")
    sekcia: Sekcia
    dovod: str = Field(description="Jedna veta po slovensky, prečo tému vybrať")


class VyberTem(BaseModel):
    vybrane: list[VybranaTema] = Field(description="Vybrané témy od najdôležitejšej")


class Koncept(BaseModel):
    titulok: str = Field(description="Titulok po slovensky, najviac 100 znakov")
    perex: str = Field(description="Jedna až dve vety, 80 až 300 znakov")
    sekcia: Sekcia
    tagy: list[str] = Field(description="Dva až päť tagov")
    telo: str = Field(description="Telo článku v Markdowne, 350 až 600 slov, medzititulky ##")
    pouzite_zdroje: list[str] = Field(description="URL zdrojov, z ktorých článok čerpá")
    prompt_ilustracie: str = Field(description="Anglický prompt na symbolickú ilustráciu, jedna veta")
    poznamky_pre_editora: str = Field(description="Po slovensky: čo overiť, kde si zdroje odporovali")


def rozbal_zdroj(odpoved: Any) -> tuple[Any, dict | None]:
    """Rozbalí (výstup, zdroj) z modelu so zdrojom; bez zdroja vráti (výstup, None).

    Zdroj je slovník {"provider": ..., "model": ...} skutočne úspešného modelu
    po zálohách. Starší textový tvar „model (provider)“ sa tiež prijme, aby
    falošné modely v testoch nemuseli poznať nový tvar.
    """
    if isinstance(odpoved, tuple) and len(odpoved) == 2:
        hodnota, zdroj = odpoved
        if isinstance(zdroj, dict) and zdroj.get("model"):
            return hodnota, {"provider": zdroj.get("provider"), "model": zdroj["model"]}
        if isinstance(zdroj, str) and zdroj.endswith(")") and " (" in zdroj:
            model, provider = zdroj.rsplit(" (", 1)
            return hodnota, {"provider": provider[:-1], "model": model}
        if zdroj is None:
            return hodnota, None
    return odpoved, None


def zaznam_modelu(
    krok: str, nazov: str, rola: str, zdroj: dict | None,
    *, kolo: int | None = None, poznamka: str | None = None,
) -> dict:
    """Jeden chronologický záznam o modeli pre redakčnú správu.

    Bez zdroja (falošný model v testoch alebo krok bez LLM) ostanú provider
    aj model prázdne a poznámka vysvetlí prečo; meno modelu sa neodhaduje.
    """
    zaznam = {
        "krok": krok,
        "nazov": nazov,
        "rola": rola,
        "provider": (zdroj or {}).get("provider"),
        "model": (zdroj or {}).get("model"),
    }
    if kolo is not None:
        zaznam["kolo"] = kolo
    if poznamka:
        zaznam["poznamka"] = poznamka
    elif not zaznam["model"]:
        zaznam["poznamka"] = "model nezaznamenaný"
    return zaznam


def autor_modelu(zdroj: dict | None) -> dict:
    """Súhrnný údaj „autor článku / autor promptu“ pre kartu Modely."""
    if zdroj and zdroj.get("model"):
        return {"provider": zdroj.get("provider"), "model": zdroj["model"]}
    return {"provider": None, "model": None, "poznamka": "model nezaznamenaný"}


class StavClanku(TypedDict, total=False):
    tema: dict  # téma zo Zberača: titulok, spravy[], zdroje[]
    sekcia_navrh: str
    dovod_vyberu: str
    koncept: Koncept
    modely: list[dict]  # chronologické záznamy o modeloch jednotlivých krokov
    model_autora_clanku: dict  # zdroj volania, ktoré vytvorilo finálny Koncept
    model_autora_promptu: dict  # zdroj volania, ktoré vytvorilo prompt_ilustracie
    upozornenia: list[str]
    factcheck: Any  # Factcheck z posledného kola
    nalezy: list  # list[Nalez] z posledného kola
    overeny_text: tuple[str, str, str]  # titulok, perex a telo z posledného factchecku
    kolo: int  # počet dokončených kôl factchecku
    historia: list[dict]  # súhrn každého kola pre redakčnú správu
    rozsirene: bool  # krátky koncept už dostal pokus o rozšírenie
    slov_pred_rozsirenim: int
    korektura: dict  # vykonané a zamietnuté úpravy, diff
    obrazky: dict  # posúdené obrázky zo zdrojov, voľné náhrady, odporúčanie
