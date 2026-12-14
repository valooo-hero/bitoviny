"""Izolovaný test: koncepty z nočného behu 14. 12. 2026 cez Gemma 4.

Klára (autorka vrátane rozšírenia a opráv) a Tomáš (factcheck) používajú
výhradne Cloudflare Workers AI model @cf/google/gemma-4-26b-a4b-it.
Korektúra beží na produkčnej konfigurácii. Zberač, kontrola duplicít a
Fotoeditor sa nespúšťajú. Výstupy idú do experimentálneho priečinka a
produkčné články ani config/modely.yaml sa nemenia.

Pôvodné zdrojové texty sa v repozitári neukladajú, preto sa stránky znova
stiahnu z URL uložených v pôvodných konceptoch. Samotný zdrojový text sa
do výstupov nezapisuje, len jeho dĺžka a hash.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import re
import subprocess
import time
import traceback
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import httpx
import yaml
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph

from ..llm import KOREN
from ..zber.modely import USER_AGENT, Sprava, nacitaj_zdroje
from ..zber.rss import spravy_z_kanala, stiahni_kanal
from ..zber.stranka import Stahovac, dopln_zo_stranky
from .factcheck import Factcheck, cisty_factcheck
from .graf import (
    po_autorke,
    po_factchecku,
    uzol_autorka,
    uzol_factcheck,
    uzol_korektura,
    uzol_oprava,
    uzol_rozsirenie,
)
from .modely import Koncept, StavClanku

log = logging.getLogger("gemma-test")

MODEL = "@cf/google/gemma-4-26b-a4b-it"
TESTOVACIA_VETVA = "test/gemma4-klara-tomas-2026-12-14"
VYCHODZI_VYSTUP = KOREN / "experimenty" / "gemma4-klara-tomas-2026-12-14"
# Neuronové ceny Gemma 4 26B A4B podľa cenníka Cloudflare Workers AI.
NEURONY_VSTUP_M = 9091
NEURONY_VYSTUP_M = 27273

# Šesť konceptov z nočného behu 14. 12. 2026 (témy z 13. 12. 2026).
# Boox (PR #232) nebol zlúčený do main, preto sa pôvodné súbory čítajú
# z head commitu jeho PR.
KONCEPTY = [
    (228, "vypadok-azure-storage-vyradil-z-prevadzky-viacero-klucovych-sluzieb-microsoftu", "main"),
    (229, "cina-ukazala-simulaciu-boja-dronov-610-stihacov-zneskodnilo-roj-400-utocnikov", "main"),
    (230, "cina-zaostava-vo-vyrobe-cipov-za-tsmc-o-pat-az-sest-rokov-tvrdi-spoluzakladatel", "main"),
    (231, "ukrajinsky-vyvojar-vytvoril-hru-na-obranu-kyjeva-za-25-dni-pomohol-mu-nastroj-cl", "main"),
    (232, "boox-uviedol-vreckovu-citacku-picco-vsadza-na-premiove-spracovanie-a-jednoduchy",
     "4c115cafa564ba9d1ef9266accb3a3ef3f263d88"),
    (233, "vyvojar-vyrobil-vlastny-ssd-disk-pre-retro-minipocitac-od-sony-plany-zverejnil-z", "main"),
]


# Keď pôvodný zdroj nemožno znova stiahnuť (robots.txt, rotácia RSS),
# použije sa náhradný zdroj o tej istej udalosti a v správe sa to uvedie.
NAHRADNE_ZDROJE = {
    "vypadok-azure-storage-vyradil-z-prevadzky-viacero-klucovych-sluzieb-microsoftu": (
        "Neowin",
        "Major Microsoft Azure outage takes down services worldwide",
        "https://www.neowin.net/news/major-microsoft-azure-outage-takes-down-services-worldwide/",
    ),
}


def factcheck_do_spravy(stav: StavClanku) -> dict | None:
    """Rovnaký súhrn factchecku ako produkčná redakcia, bez cyklického importu."""
    fc = stav.get("factcheck")
    if fc is None:
        return None
    return {
        "hodnotenie": fc.celkove_hodnotenie,
        "kola": stav.get("historia", []),
        "otvorene_nalezy": [n.model_dump() for n in stav.get("nalezy", [])],
        "tvrdenia": [t.model_dump() for t in fc.tvrdenia],
    }


def overeny_obsah(stav: StavClanku) -> bool:
    koncept = stav["koncept"]
    return stav.get("overeny_text") == (koncept.titulok, koncept.perex, koncept.telo)


class _GemmaNativeParser:
    """Parser natívneho formátu volania nástroja modelu Gemma.

    Cloudflare ho občas vráti v texte odpovede namiesto OpenAI poľa
    tool_calls, napríklad:
    <|tool_call>call:Koncept{titulok:<|"|>Text<|"|>,tagy:[<|"|>ai<|"|>]}<tool_call|>
    """

    ODD = '<|"|>'

    def __init__(self, text: str):
        self.text = text
        self.i = 0

    def _medzery(self) -> None:
        while self.i < len(self.text) and self.text[self.i] in " \t\r\n":
            self.i += 1

    def _ocakavaj(self, znak: str) -> None:
        self._medzery()
        if self.i >= len(self.text) or self.text[self.i] != znak:
            raise ValueError(f"Očakával sa znak {znak!r} na pozícii {self.i}.")
        self.i += 1

    def hodnota(self):
        self._medzery()
        if self.text.startswith(self.ODD, self.i):
            self.i += len(self.ODD)
            koniec = self.text.find(self.ODD, self.i)
            if koniec < 0:
                raise ValueError("Neukončený reťazec v natívnom volaní Gemmy.")
            hodnota = self.text[self.i:koniec]
            self.i = koniec + len(self.ODD)
            return hodnota
        if self.i >= len(self.text):
            raise ValueError("Neočakávaný koniec natívneho volania Gemmy.")
        znak = self.text[self.i]
        if znak == "{":
            return self.objekt()
        if znak == "[":
            return self.zoznam()
        if znak == '"':
            # JSON reťazec vrátane escape sekvencií.
            j = self.i + 1
            while j < len(self.text):
                if self.text[j] == "\\":
                    j += 2
                    continue
                if self.text[j] == '"':
                    break
                j += 1
            hodnota = json.loads(self.text[self.i:j + 1])
            self.i = j + 1
            return hodnota
        zhoda = re.match(r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null", self.text[self.i:])
        if zhoda:
            token = zhoda.group(0)
            self.i += len(token)
            if token == "true":
                return True
            if token == "false":
                return False
            if token == "null":
                return None
            return float(token) if any(c in token for c in ".eE") else int(token)
        zhoda = re.match(r"[^,\]}:]+", self.text[self.i:])
        if not zhoda:
            raise ValueError(f"Nepodarilo sa prečítať hodnotu na pozícii {self.i}.")
        self.i += len(zhoda.group(0))
        return zhoda.group(0).strip()

    def objekt(self) -> dict:
        self._ocakavaj("{")
        vysledok = {}
        self._medzery()
        if self.i < len(self.text) and self.text[self.i] == "}":
            self.i += 1
            return vysledok
        while True:
            self._medzery()
            if self.text.startswith(self.ODD, self.i) or (
                self.i < len(self.text) and self.text[self.i] == '"'
            ):
                kluc = self.hodnota()
            else:
                zhoda = re.match(r"[\w-]+", self.text[self.i:])
                if not zhoda:
                    raise ValueError(f"Nepodarilo sa prečítať kľúč na pozícii {self.i}.")
                kluc = zhoda.group(0)
                self.i += len(kluc)
            self._ocakavaj(":")
            vysledok[str(kluc)] = self.hodnota()
            self._medzery()
            if self.i < len(self.text) and self.text[self.i] == ",":
                self.i += 1
                continue
            self._ocakavaj("}")
            return vysledok

    def zoznam(self) -> list:
        self._ocakavaj("[")
        vysledok = []
        self._medzery()
        if self.i < len(self.text) and self.text[self.i] == "]":
            self.i += 1
            return vysledok
        while True:
            vysledok.append(self.hodnota())
            self._medzery()
            if self.i < len(self.text) and self.text[self.i] == ",":
                self.i += 1
                continue
            self._ocakavaj("]")
            return vysledok


def _obsah_ako_text(obsah) -> str:
    if isinstance(obsah, str):
        return obsah
    if isinstance(obsah, list):
        casti = []
        for cast in obsah:
            if isinstance(cast, dict):
                casti.append(str(cast.get("text") or cast.get("content") or ""))
            else:
                casti.append(str(cast))
        return "\n".join(casti)
    return "" if obsah is None else str(obsah)


def _nahradny_parser(schema, raw):
    """Skúsi JSON v texte a natívny formát Gemmy, ak LangChain neuspel."""
    text = _obsah_ako_text(getattr(raw, "content", ""))
    if not text:
        return None, None
    zaciatok, koniec = text.find("{"), text.rfind("}")
    if zaciatok >= 0 and koniec > zaciatok:
        try:
            return schema.model_validate(json.loads(text[zaciatok:koniec + 1])), "json"
        except Exception:
            pass
    zhoda = re.search(r"call:[\w-]+\s*(\{.*\})\s*<tool_call\|>", text, flags=re.DOTALL)
    if zhoda:
        try:
            data = _GemmaNativeParser(zhoda.group(1)).objekt()
            return schema.model_validate(data), "gemma-native"
        except Exception:
            pass
    return None, None


class GemmaModel:
    """Štruktúrovaný výstup z Gemmy cez OpenAI-kompatibilný endpoint.

    Zaznamenáva každé volanie vrátane tokenov, ak ich Cloudflare vráti.
    Žiadne zálohy na iné modely: test má merať samotnú Gemmu.
    """

    def __init__(self, rola: str, schema: Any, teplota: float, zaznamy: list[dict]):
        account = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip()
        token = os.getenv("CLOUDFLARE_API_TOKEN", "").strip()
        if not account or not token:
            raise RuntimeError("Chýba CLOUDFLARE_ACCOUNT_ID alebo CLOUDFLARE_API_TOKEN.")
        from langchain_openai import ChatOpenAI

        zaklad = ChatOpenAI(
            model=MODEL,
            api_key=token,
            base_url=f"https://api.cloudflare.com/client/v4/accounts/{account}/ai/v1",
            temperature=teplota,
            max_tokens=8192,
            timeout=180,
            max_retries=0,
            # Bez vypnutia thinking Gemma minie celý max_tokens rozpočet na
            # reasoning a štruktúrovaný výstup nedokončí (overené prvým behom).
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        self.rola = rola
        self.schema = schema
        self.zaznamy = zaznamy
        self.model = zaklad.with_structured_output(
            schema, method="function_calling", include_raw=True
        )

    def invoke(self, spravy, config=None):
        zaciatok = time.monotonic()
        zaznam: dict[str, Any] = {"rola": self.rola, "schema": self.schema.__name__}
        try:
            vysledok = self.model.invoke(spravy, config=config)
        except Exception as chyba:
            zaznam.update(
                trvanie_s=round(time.monotonic() - zaciatok, 2),
                chyba=f"{type(chyba).__name__}: {str(chyba)[:500]}",
            )
            self.zaznamy.append(zaznam)
            raise
        zaznam["trvanie_s"] = round(time.monotonic() - zaciatok, 2)
        if isinstance(vysledok, dict):
            raw = vysledok.get("raw")
            parsed = vysledok.get("parsed")
            chyba_parsovania = vysledok.get("parsing_error")
            usage = getattr(raw, "usage_metadata", None) or {}
            if usage:
                zaznam["tokeny"] = {
                    "vstup": usage.get("input_tokens"),
                    "vystup": usage.get("output_tokens"),
                    "celkom": usage.get("total_tokens"),
                }
            metadata = getattr(raw, "response_metadata", None) or {}
            if metadata:
                zaznam["response_metadata"] = {
                    k: v for k, v in metadata.items()
                    if k in ("model_name", "finish_reason", "id") and isinstance(v, (str, int))
                }
            if chyba_parsovania is not None or parsed is None:
                parsed, parser = _nahradny_parser(self.schema, raw)
                if parsed is None:
                    zaznam["parser"] = "neuspesny"
                    zaznam["obsah_zaciatok"] = _obsah_ako_text(
                        getattr(raw, "content", "")
                    )[:500]
                    self.zaznamy.append(zaznam)
                    raise ValueError(
                        f"Gemma nevrátila platný štruktúrovaný výstup pre "
                        f"{self.schema.__name__}: {chyba_parsovania}"
                    )
                zaznam["parser"] = parser
            else:
                zaznam["parser"] = "langchain"
            self.zaznamy.append(zaznam)
            return parsed
        self.zaznamy.append(zaznam)
        if vysledok is None:
            raise ValueError(f"Gemma nevrátila štruktúrovaný výstup pre {self.schema.__name__}.")
        return vysledok


def nacitaj_subor(cesta: str, ref: str) -> str:
    lokalny = KOREN / cesta
    if ref == "main" and lokalny.exists():
        return lokalny.read_text(encoding="utf-8")
    token = os.getenv("GITHUB_TOKEN", "").strip()
    hlavicky = {"Authorization": f"Bearer {token}"} if token else {}
    url = f"https://raw.githubusercontent.com/valooo-hero/bitoviny/{ref}/{cesta}"
    odpoved = httpx.get(url, headers=hlavicky, timeout=30, follow_redirects=True)
    odpoved.raise_for_status()
    return odpoved.text


def povodny_koncept(slug: str, ref: str) -> tuple[dict, dict]:
    markdown = nacitaj_subor(f"content/clanky/{slug}.md", ref)
    frontmatter = yaml.safe_load(markdown.split("---", 2)[1])
    sprava = json.loads(nacitaj_subor(f"redakcia/spravy/{slug}.json", ref))
    return frontmatter, sprava


def metrika_povodneho(frontmatter: dict, sprava: dict) -> dict:
    text = sprava.get("text_agentov") or {}
    factcheck = sprava.get("factcheck") or {}
    korektura = sprava.get("korektura") or {}
    return {
        "titulok": text.get("titulok") or frontmatter.get("title", ""),
        "perex": text.get("perex") or frontmatter.get("perex", ""),
        "slov": len((text.get("telo") or "").split()),
        "factcheck_kola": factcheck.get("kola", []),
        "otvorene_nalezy": len(factcheck.get("otvorene_nalezy", [])),
        "korektura_uprav": len(korektura.get("upravy", [])),
    }


def dopln_z_rss(zprava: Sprava, klient: httpx.Client) -> None:
    """Náhrada, keď stránku nemožno stiahnuť: text z RSS kanála zdroja.

    Takto pôvodne vznikol aj koncept z The Register (fetch_page: false),
    ktorého stránku robots.txt pre nášho bota zakazuje.
    """
    def norm(url: str) -> str:
        return url.strip().lower().rstrip("/")

    for zdroj in nacitaj_zdroje():
        if zdroj.name != zprava.zdroj_nazov:
            continue
        surovy = stiahni_kanal(klient, zdroj)
        if surovy is None:
            return
        for polozka in spravy_z_kanala(zdroj, surovy, None):
            if norm(polozka.url) == norm(zprava.url) or polozka.titulok == zprava.titulok:
                if len(polozka.text) > len(zprava.text):
                    zprava.text = polozka.text
                    zprava.text_povod = "rss"
                zprava.zhrnutie = zprava.zhrnutie or polozka.zhrnutie
                zprava.publikovane = polozka.publikovane
                return


def zostav_stav(slug: str, frontmatter: dict, sprava: dict, stahovac: Stahovac, klient: httpx.Client) -> tuple[StavClanku, dict]:
    zdroje = frontmatter.get("zdroje") or []
    if len(zdroje) != 1:
        raise ValueError(f"Očakával sa jeden zdroj, našlo sa {len(zdroje)}.")
    nazov = zdroje[0].get("nazov", "")
    zdroj_nazov, _, zdroj_titulok = nazov.partition(": ")
    if not zdroj_titulok:
        zdroj_nazov, zdroj_titulok = "Zdroj", nazov
    den = date.fromisoformat(sprava["datum_sprav"])
    zprava = Sprava(
        zdroj="test",
        zdroj_nazov=zdroj_nazov,
        titulok=zdroj_titulok,
        url=zdroje[0]["url"],
        publikovane=datetime(den.year, den.month, den.day, tzinfo=timezone.utc),
    )
    dopln_zo_stranky(zprava, stahovac)
    if len(zprava.text) < 500:
        dopln_z_rss(zprava, klient)
    nahradny = False
    if len(zprava.text) < 500 and slug in NAHRADNE_ZDROJE:
        zdroj_nazov, zdroj_titulok, url = NAHRADNE_ZDROJE[slug]
        zprava.zdroj_nazov = zdroj_nazov
        zprava.titulok = zdroj_titulok
        zprava.url = url
        zprava.text = ""
        zprava.zhrnutie = ""
        dopln_zo_stranky(zprava, stahovac)
        nahradny = True
    if len(zprava.text) < 500:
        raise RuntimeError(
            f"Zdrojový text sa nepodarilo stiahnuť v použiteľnej dĺžke "
            f"({len(zprava.text)} znakov): {zprava.url} {zprava.poznamka}"
        )
    tema = {
        "titulok": zdroj_titulok,
        "spravy": [zprava.na_dict()],
        "zdroje": [zdroj_nazov],
        "pocet_zdrojov": 1,
    }
    stav = StavClanku(
        tema=tema,
        sekcia_navrh=frontmatter.get("sekcia", "podľa vlastného úsudku"),
        dovod_vyberu=sprava.get("dovod_vyberu", ""),
    )
    metadata_zdroja = {
        "url": zprava.url,
        "zdroj": zdroj_nazov,
        "titulok_zdroja": zdroj_titulok,
        "znakov_stiahnuteho_textu": len(zprava.text),
        "sha256_textu": hashlib.sha256(zprava.text.encode("utf-8")).hexdigest(),
        "text_povod": zprava.text_povod,
        "nahradny_zdroj": nahradny,
    }
    return stav, metadata_zdroja


def zostav_testovaci_graf(model_autorky, model_factchecku):
    """Produkčný graf bez Fotoeditora: po korektúre sa končí."""
    graf = StateGraph(StavClanku)
    graf.add_node("autorka", uzol_autorka(model_autorky))
    graf.add_node("rozsirenie", uzol_rozsirenie(model_autorky))
    graf.add_node("factcheck", uzol_factcheck(model_factchecku))
    graf.add_node("oprava", uzol_oprava(model_autorky))
    graf.add_node("korektura", uzol_korektura())
    graf.add_edge(START, "autorka")
    graf.add_conditional_edges(
        "autorka", po_autorke, {"rozsirenie": "rozsirenie", "factcheck": "factcheck"}
    )
    graf.add_edge("rozsirenie", "factcheck")
    graf.add_conditional_edges(
        "factcheck", po_factchecku, {"oprava": "oprava", "koniec": "korektura"}
    )
    graf.add_edge("oprava", "factcheck")
    graf.add_edge("korektura", END)
    return graf.compile()


def smoke_test(zaznamy: list[dict]) -> None:
    """Overí token a štruktúrovaný výstup oboch schém pred ostrým behom."""
    autorka = GemmaModel("smoke-autorka", Koncept, 0.0, zaznamy)
    koncept = autorka.invoke([
        SystemMessage("Vráť presne požadovanú štruktúru. Obsah je len testovací."),
        HumanMessage(
            "Titulok: Test. Perex: Testovací perex pre overenie štruktúry. "
            "Sekcia: softver. Tagy: test, gemma. Telo: Krátky testovací text. "
            "Použité zdroje: https://example.com/test. Prompt ilustrácie: "
            "Simple test illustration. Poznámky pre editora: Len smoke test."
        ),
    ])
    if not isinstance(koncept, Koncept):
        raise RuntimeError("Smoke test autorky nevrátil Koncept.")
    tomas = GemmaModel("smoke-factcheck", Factcheck, 0.0, zaznamy)
    factcheck = tomas.invoke([
        SystemMessage("Vráť presne požadovanú štruktúru. Obsah je len testovací."),
        HumanMessage(
            "Over jedno tvrdenie: Testovací článok má jeden odsek. "
            "Zdroj: Testovací článok má jeden odsek."
        ),
    ])
    if not isinstance(factcheck, Factcheck) or not factcheck.tvrdenia:
        raise RuntimeError("Smoke test factchecku nevrátil tvrdenia.")


def odhad_neuron(koncepty: list[dict], smoke: list[dict]) -> dict:
    vstup = vystup = 0
    chybajuce = 0
    for zaznam in smoke + [v for k in koncepty for v in k.get("volania_gemmy", [])]:
        tokeny = zaznam.get("tokeny") or {}
        if tokeny.get("vstup") is None or tokeny.get("vystup") is None:
            chybajuce += 1
            continue
        vstup += tokeny["vstup"]
        vystup += tokeny["vystup"]
    return {
        "vstupne_tokeny": vstup,
        "vystupne_tokeny": vystup,
        "odhad_neuron": round(vstup / 1_000_000 * NEURONY_VSTUP_M
                              + vystup / 1_000_000 * NEURONY_VYSTUP_M),
        "volani_bez_tokenov": chybajuce,
    }


def zapis_koncept(cesta: Path, vysledok: dict) -> None:
    koncept = vysledok["koncept"]
    factcheck = vysledok.get("factcheck") or {}
    riadky = [
        f"# {koncept['titulok']}",
        "",
        f"*{koncept['perex']}*",
        "",
        koncept["telo"].strip(),
        "",
        "---",
        "",
        f"- Pôvodný koncept: PR #{vysledok['pr']}",
        f"- Zdroj: {vysledok['zdroj']['url']}",
        f"- Sekcia: {koncept['sekcia']}; tagy: {', '.join(koncept['tagy'])}",
        f"- Slov: {vysledok['metriky']['slov']}",
        f"- Factcheck kôl: {len(factcheck.get('kola', []))}; "
        f"otvorených nálezov: {len(factcheck.get('otvorene_nalezy', []))}",
        f"- Hodnotenie Tomáša: {factcheck.get('hodnotenie', '')}",
        f"- Poznámky Kláry pre editora: {koncept['poznamky_pre_editora']}",
    ]
    if vysledok.get("upozornenia"):
        riadky += ["", "Upozornenia:", *[f"- {u}" for u in vysledok["upozornenia"]]]
    cesta.write_text("\n".join(riadky) + "\n", encoding="utf-8")


def zapis_readme(cesta: Path, suhrn: dict) -> None:
    riadky = [
        "# Test Gemma 4: Klára a Tomáš",
        "",
        "Koncepty z nočného behu 14. 12. 2026 (témy z 13. 12. 2026), "
        "znova vygenerované modelom `@cf/google/gemma-4-26b-a4b-it` "
        "z Cloudflare Workers AI.",
        "",
        "- Klára aj Tomáš: výhradne Gemma 4, bez záloh na iné modely, s vypnutým thinking (`enable_thinking: false`); inak model minie výstupný rozpočet na reasoning a štruktúrovaný výstup nedokončí.",
        "- Korektúra Čiarka: produkčná konfigurácia.",
        "- Zberač, kontrola duplicít a Fotoeditor sa nespúšťali.",
        "- Zdrojové stránky sa stiahli znova z pôvodných URL; pôvodné "
        "zdrojové texty sa v repozitári neukladajú, takže nejde o bitovo "
        "totožné opakovanie nočného behu.",
        "- Produkčné články ani `config/modely.yaml` sa nemenili.",
        "",
        "| PR | Pôvodný titulok | Nový titulok | Slov pôv. → nové | "
        "Factcheck kôl pôv. → nové | Otvorené nálezy pôv. → nové | Stav |",
        "|---|---|---|---:|---:|---:|---|",
    ]
    for k in suhrn["koncepty"]:
        povodny = k["povodny"]
        if k["stav"] == "ok":
            novy = k["koncept"]["titulok"]
            metriky = k["metriky"]
            riadky.append(
                f"| #{k['pr']} | {povodny['titulok']} | [{novy}]({k['slug']}.md) | "
                f"{povodny['slov']} → {metriky['slov']} | "
                f"{len(povodny['factcheck_kola'])} → {len(k['factcheck'].get('kola', []))} | "
                f"{povodny['otvorene_nalezy']} → {len(k['factcheck'].get('otvorene_nalezy', []))} | ok |"
            )
        else:
            riadky.append(
                f"| #{k['pr']} | {povodny['titulok']} | — | {povodny['slov']} → — | "
                f"{len(povodny['factcheck_kola'])} → — | {povodny['otvorene_nalezy']} → — | "
                f"chyba: {k['chyba'][:120]} |"
            )
    spotreba = suhrn["spotreba"]
    riadky += [
        "",
        f"Volaní Gemmy vrátane smoke testu: {suhrn['volani_gemmy']}. "
        f"Tokeny podľa odpovedí API: {spotreba['vstupne_tokeny']} vstupných, "
        f"{spotreba['vystupne_tokeny']} výstupných; odhad "
        f"{spotreba['odhad_neuron']} neurónov"
        + (f" (pri {spotreba['volani_bez_tokenov']} volaniach API tokeny nevrátilo)."
           if spotreba["volani_bez_tokenov"] else "."),
        "",
        "Podrobnosti vrátane tvrdení factchecku, nálezov, korektúry a "
        "jednotlivých volaní sú v `vysledky.json` a v JSON súbore pri "
        "každom koncepte.",
        "",
    ]
    cesta.write_text("\n".join(riadky), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vystup", type=Path, default=VYCHODZI_VYSTUP)
    parser.add_argument("--znova", action="store_true",
                        help="generovať aj koncepty, ktoré už v predchádzajúcom behu vyšli")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")

    vystup: Path = args.vystup
    vystup.mkdir(parents=True, exist_ok=True)
    smoke_zaznamy: list[dict] = []
    koncepty: list[dict] = []
    chyby = 0
    hotove_predtym: dict[str, dict] = {}
    predchadzajuce = vystup / "vysledky.json"
    if predchadzajuce.exists() and not args.znova:
        try:
            for k in json.loads(predchadzajuce.read_text(encoding="utf-8")).get("koncepty", []):
                if k.get("stav") == "ok":
                    hotove_predtym[k["slug"]] = k
        except (ValueError, KeyError):
            hotove_predtym = {}
    if hotove_predtym:
        log.info("Preskakujem %s hotových konceptov z predchádzajúceho behu.",
                 len(hotove_predtym))

    try:
        log.info("Smoke test Gemmy pre schémy Koncept a Factcheck")
        smoke_test(smoke_zaznamy)
    except Exception as chyba:
        suhrn = {
            "model": MODEL,
            "vytvorene": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "smoke_test": {"stav": "chyba", "chyba": f"{type(chyba).__name__}: {chyba}",
                           "volania": smoke_zaznamy},
            "koncepty": [],
            "volani_gemmy": len(smoke_zaznamy),
            "spotreba": odhad_neuron([], smoke_zaznamy),
        }
        (vystup / "vysledky.json").write_text(
            json.dumps(suhrn, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (vystup / "README.md").write_text(
            "# Test Gemma 4: Klára a Tomáš\n\nSmoke test zlyhal, koncepty sa "
            f"negenerovali.\n\n`{type(chyba).__name__}: {chyba}`\n",
            encoding="utf-8",
        )
        log.error("Smoke test zlyhal: %s", chyba)
        return 1

    with httpx.Client(http2=False) as klient:
        stahovac = Stahovac(klient)
        for pr, slug, ref in KONCEPTY:
            if slug in hotove_predtym:
                koncepty.append(hotove_predtym[slug])
                continue
            zaznamy: list[dict] = []
            zaciatok = time.monotonic()
            frontmatter, sprava = povodny_koncept(slug, ref)
            vysledok: dict[str, Any] = {
                "pr": pr,
                "slug": slug,
                "povodny": metrika_povodneho(frontmatter, sprava),
            }
            try:
                log.info("PR #%s %s", pr, slug)
                stav, metadata_zdroja = zostav_stav(slug, frontmatter, sprava, stahovac, klient)
                vysledok["zdroj"] = metadata_zdroja
                model_autorky = GemmaModel("autorka", Koncept, 0.6, zaznamy)
                model_factchecku = GemmaModel("factcheck", Factcheck, 0.0, zaznamy)
                graf = zostav_testovaci_graf(model_autorky, model_factchecku)
                beh = graf.invoke(stav)
                uplny_stav = {**stav, **beh}

                # Ako produkčný automatický beh: ak korektúra zmenila text,
                # ktorý Tomáš overil, Tomáš ho skontroluje ešte raz.
                factcheck_po_korekture = None
                if cisty_factcheck(factcheck_do_spravy(uplny_stav)) and not overeny_obsah(uplny_stav):
                    novy = uzol_factcheck(model_factchecku)(uplny_stav)
                    uplny_stav.update(novy)
                    factcheck_po_korekture = factcheck_do_spravy(uplny_stav)

                koncept: Koncept = uplny_stav["koncept"]
                factcheck = factcheck_do_spravy(uplny_stav)
                vysledok.update(
                    stav="ok",
                    koncept=koncept.model_dump(),
                    metriky={
                        "slov": len(koncept.telo.split()),
                        "titulok_znakov": len(koncept.titulok),
                        "perex_znakov": len(koncept.perex),
                    },
                    factcheck=factcheck,
                    factcheck_po_korekture=factcheck_po_korekture,
                    korektura=uplny_stav.get("korektura"),
                    upozornenia=uplny_stav.get("upozornenia", []),
                )
                zapis_koncept(vystup / f"{slug}.md", vysledok)
            except Exception as chyba:
                chyby += 1
                vysledok.update(
                    stav="chyba",
                    chyba=f"{type(chyba).__name__}: {str(chyba)[:1000]}",
                    traceback=traceback.format_exc(limit=8),
                )
                log.error("PR #%s zlyhal: %s", pr, chyba)
            vysledok["volania_gemmy"] = zaznamy
            vysledok["trvanie_s"] = round(time.monotonic() - zaciatok, 2)
            koncepty.append(vysledok)
            (vystup / f"{slug}.json").write_text(
                json.dumps(vysledok, ensure_ascii=False, indent=2, default=str),
                encoding="utf-8",
            )

    suhrn = {
        "model": MODEL,
        "vytvorene": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "smoke_test": {"stav": "ok", "volania": smoke_zaznamy},
        "koncepty": koncepty,
        "volani_gemmy": len(smoke_zaznamy)
        + sum(len(k["volania_gemmy"]) for k in koncepty),
        "spotreba": odhad_neuron(koncepty, smoke_zaznamy),
    }
    (vystup / "vysledky.json").write_text(
        json.dumps(suhrn, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    zapis_readme(vystup / "README.md", suhrn)
    log.info("Hotovo: %s/%s konceptov, chýb %s", len(koncepty) - chyby, len(koncepty), chyby)
    return 1 if chyby else 0


def commitni_vysledky(vystup: Path = VYCHODZI_VYSTUP) -> None:
    """V GitHub Actions uloží výsledky späť do testovacej vetvy."""
    if os.getenv("GITHUB_ACTIONS") != "true":
        return
    if os.getenv("GITHUB_REF_NAME") != TESTOVACIA_VETVA:
        return
    relativny = vystup.resolve().relative_to(KOREN.resolve())
    prikazy = [
        ["git", "config", "user.name", "github-actions[bot]"],
        ["git", "config", "user.email",
         "41898282+github-actions[bot]@users.noreply.github.com"],
        ["git", "add", str(relativny)],
    ]
    for prikaz in prikazy:
        subprocess.run(prikaz, cwd=KOREN, check=True)
    zmena = subprocess.run(
        ["git", "diff", "--cached", "--quiet"], cwd=KOREN, check=False
    )
    if zmena.returncode == 0:
        log.info("Žiadne nové výsledky na commit.")
        return
    subprocess.run(
        ["git", "commit", "-m", "Výsledky testu Gemma 4 pre Kláru a Tomáša"],
        cwd=KOREN, check=True,
    )
    subprocess.run(
        ["git", "push", "origin", f"HEAD:{TESTOVACIA_VETVA}"],
        cwd=KOREN, check=True,
    )


def main_a_commit() -> int:
    """Spustí test a aj pri chybe sa pokúsi commitnúť zapísanú správu."""
    try:
        return main([])
    finally:
        try:
            commitni_vysledky()
        except Exception as chyba:
            log.error("Výsledky sa nepodarilo commitnúť: %s", chyba)
            raise


if __name__ == "__main__":
    raise SystemExit(main())
