"""Porovnanie nových tém s publikovanými článkami a konceptmi.

Poradie kontroly:
1. Mechanická zhoda zdrojových URL -> duplicita.
2. Vektorová podobnosť obsahu spočítaná v Pythone. Embeddingy robí
   BGE-M3 cez DeepInfra API (témy sú z anglických zdrojov, články po
   slovensky; lokálny model sa nesťahuje). Téma má viac vektorov
   (titulok + zhrnutie a titulky jednotlivých zdrojov), záznam archívu
   jeden (titulok + perex + titulky zdrojov); podobnosť záznamu je
   maximum cez vektory témy. Na API sa posielajú len články publikované
   za posledných 14 dní (Petrovo rozhodnutie z 24. 12. 2026), otvorené
   koncepty a témy z aktuálneho behu; staršie články sa neporovnávajú.
   - podobnosť >= PRAH_VYSOKY, alebo >= PRAH_DUPLICITA a zároveň
     o PRAH_ODSTUP vyššia než druhá najvyššia: duplicita rovno
     v Pythone, bez LLM,
   - PRAH_HRANICNY <= podobnosť pod priamym vyradením: LLM posúdi len
     najpodobnejšie záznamy (najviac DAVKA), aby mohol uznať nový vývoj,
   - podobnosť < PRAH_HRANICNY voči všetkým: nova, bez LLM.
3. Ak DeepInfra API zlyhá alebo chýba kľúč, kontrola nespadne na
   „neoverena“, ale vráti sa k LLM posúdeniu archívu po dávkach; až keď
   zlyhá aj to, je verdikt neoverena a téma nepostupuje.

Kalibrácia na 118 publikovaných článkoch s aspoň dvoma zdrojmi
(anglické titulky zdrojov ako vektory témy voči slovenskému titulku
a perexu vlastného článku bez jeho zdrojov, cudzí archív celý):
priame vyradenie zachytilo 75,4 % skutočných duplicít pri 6,8 %
falošných vyradení; ďalších asi 20 % duplicít padne do LLM pásma
a asi 5 % prejde ako nova. V produkcii je archív len 14-dňový
a téma má navyše zhrnutie, takže falošné vyradenia budú nižšie.
MiniLM z pôvodného PR #310 mal pri rovnakom pravidle 82,2 % recall,
ale 13,6 % falošných vyradení, a vyžadoval sťahovanie lokálneho modelu.
"""
from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Literal, Sequence
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import httpx
import numpy as np
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from ..llm import model_pre

log = logging.getLogger("duplicity")

CLANKY = "content/clanky/"
DAVKA = 8
OKNO = timedelta(days=14)
# BGE-M3 cez DeepInfra API; zoskupovanie RSS správ (zber/zoskupenie.py)
# zostáva na lokálnom anglickom bge-small s vlastnými prahmi.
MODEL_ARCHIVU = "BAAI/bge-m3"
DEEPINFRA_URL = "https://api.deepinfra.com/v1/openai/embeddings"
PRAH_VYSOKY = 0.72
PRAH_DUPLICITA = 0.62
PRAH_ODSTUP = 0.08
PRAH_HRANICNY = 0.55
SLEDOVACIE_PARAMETRE = {"fbclid", "gclid", "dclid", "msclkid", "mc_cid", "mc_eid", "igshid"}
PROMPT = Path(__file__).parent / "prompty" / "kontrola_duplicit.md"

Embedder = Callable[[Sequence[str]], Any]


def normalizuj_url(url: str) -> str:
    try:
        u = urlsplit(url)
        if u.scheme not in {"https", "http"} or not u.hostname or u.username or u.password:
            return ""
        host = u.hostname.removeprefix("www.")
        if ":" in host:
            host = f"[{host}]"
        if u.port and (u.scheme, u.port) not in {("http", 80), ("https", 443)}:
            host += f":{u.port}"
    except ValueError:
        return ""
    query = [
        (k, v) for k, v in parse_qsl(u.query, keep_blank_values=True)
        if not (k.lower().startswith("utm_") or k.lower() in SLEDOVACIE_PARAMETRE)
    ]
    return urlunsplit(("", host, u.path.rstrip("/"), urlencode(sorted(query)), ""))


@dataclass(frozen=True)
class Zaznam:
    id: str
    titulok: str
    perex: str = ""
    zdroje: tuple[tuple[str, str], ...] = ()
    odkaz: str = ""

    def pre_model(self) -> dict:
        return {
            "id": self.id,
            "titulok": self.titulok[:160],
            "perex": self.perex[:250],
            "zdroje": [{"titulok": nazov[:110], "url": url[:140]} for nazov, url in self.zdroje[:3]],
        }

    def text_na_embedding(self) -> str:
        """Jeden vektor záznamu archívu: titulok + perex + titulky zdrojov.

        Titulky zdrojov v hlavičke článku majú tvar „Zdroj: titulok“;
        názov zdroja sa odreže, anglický titulok pomáha porovnaniu
        anglickej témy so slovenským článkom.
        """
        casti = [self.titulok, self.perex[:400]]
        casti += [nazov.split(": ", 1)[-1] for nazov, _ in self.zdroje if nazov]
        return ". ".join(c for c in casti if c)

    def texty_temy_na_embedding(self) -> list[str]:
        """Viac vektorov témy: titulok + zhrnutie a titulky zdrojov."""
        texty = [". ".join(c for c in [self.titulok, self.perex[:400]] if c)]
        texty += [nazov for nazov, _ in self.zdroje if nazov]
        return list(dict.fromkeys(texty))


def z_temy(tema: dict, cislo: int) -> Zaznam:
    spravy = tema["spravy"]
    perex = next((s.get("zhrnutie") or s.get("text") for s in spravy if s.get("zhrnutie") or s.get("text")), "")
    return Zaznam(
        f"tema:{cislo}", tema["titulok"], perex,
        tuple((s["titulok"], s["url"]) for s in spravy),
    )


def z_hlavicky(id: str, hlavicka: dict, odkaz: str = "") -> Zaznam:
    return Zaznam(
        id, hlavicka["title"], hlavicka.get("perex", ""),
        tuple((s.get("nazov", ""), s["url"]) for s in hlavicka.get("zdroje", [])), odkaz,
    )


def publikovane_v_okne(hlavicka: dict, zaciatok_behu: datetime, kontrolovane_do: datetime) -> bool:
    """Článok patrí do kontroly, ak bol publikovaný za posledných 14 dní.

    Peter 24. 12. 2026 rozhodol, že na DeepInfra API sa neposiela celý
    archív, len posledných 14 dní; staršie články sa voči témam
    neporovnávajú. Horná hranica zostáva, aby článok publikovaný až počas
    behu zachytila až druhá kontrola pred zápisom (prekazka_zapisu).
    """
    # Aj stiahnutý článok už vyšiel a patrí do kontroly.
    if (hlavicka.get("obrazok") or {}).get("src") in {"/obrazky/zastupny.svg", "/obrazky/zastupny.jpg"}:
        return False
    redaktori = hlavicka.get("redaktori")
    if redaktori is not None and not redaktori.get("schvalil"):
        return False
    datum = hlavicka["publikovane"]
    if not isinstance(datum, datetime):
        datum = datetime.fromisoformat(str(datum))
    if datum.tzinfo is None:
        datum = datum.replace(tzinfo=timezone.utc)
    return zaciatok_behu - OKNO <= datum <= kontrolovane_do


def tie_iste_zdroje(tema: Zaznam, existujuci: Zaznam) -> bool:
    nove = {normalizuj_url(url) for _, url in tema.zdroje} - {""}
    stare = {normalizuj_url(url) for _, url in existujuci.zdroje} - {""}
    return bool(nove and nove <= stare)


class PosudenieTemy(BaseModel):
    verdikt: Literal["nova", "duplicita", "novy_vyvoj", "nejasna"]
    odkaz_id: str = Field(description="Presné ID položky zo zoznamu, prázdne pri verdikte nova")
    dovod: str


@dataclass(frozen=True)
class Vysledok:
    verdikt: str
    dovod: str
    zhoda: Zaznam | None = None

    @property
    def postupuje(self) -> bool:
        return self.verdikt in {"nova", "novy_vyvoj"}


def deepinfra_embedder(transport: httpx.BaseTransport | None = None) -> Embedder:
    """Embeddingy cez DeepInfra API (OpenAI-kompatibilné), model BGE-M3."""
    kluc = os.getenv("DEEPINFRA_API_KEY", "").strip()
    if not kluc:
        raise RuntimeError("Chýba DEEPINFRA_API_KEY pre embeddingy BGE-M3.")

    def embed(texty: Sequence[str]) -> list[list[float]]:
        with httpx.Client(transport=transport, timeout=120) as klient:
            odpoved = klient.post(
                DEEPINFRA_URL,
                headers={"Authorization": f"Bearer {kluc}"},
                json={"model": MODEL_ARCHIVU, "input": list(texty)},
            )
        if odpoved.status_code != 200:
            raise RuntimeError(f"DeepInfra embeddingy vrátili HTTP {odpoved.status_code}.")
        data = odpoved.json().get("data") or []
        vektory = [d["embedding"] for d in sorted(data, key=lambda d: d.get("index", 0))]
        if len(vektory) != len(texty):
            raise RuntimeError("DeepInfra nevrátil embedding pre každý text.")
        return vektory

    return embed


class KontrolaTem:
    def __init__(self, model: Any = None, embedder: Embedder | None = None):
        self.model = model
        self.embedder = embedder
        self.prompt = PROMPT.read_text(encoding="utf-8")
        self._vektory: dict[str, np.ndarray] = {}

    def over(self, tema: Zaznam, archiv: list[Zaznam], *, config: dict | None = None) -> Vysledok:
        for zaznam in archiv:
            if tie_iste_zdroje(tema, zaznam):
                return Vysledok("duplicita", "Všetky zdrojové URL už boli použité.", zaznam)
        if not archiv:
            return Vysledok("nova", "Archív je prázdny.")

        try:
            podobnosti = self._podobnosti(tema, archiv)
        except Exception as e:
            # Embedding nesmie ticho prepustiť duplicity: návrat k LLM
            # posúdeniu celého archívu po dávkach ako pred vektorovou kontrolou.
            log.warning("Vektorová kontrola duplicít zlyhala (%s), posudzuje LLM archív po dávkach.", e)
            return self._over_llm(tema, archiv, config)

        zoradene = sorted(zip(podobnosti, archiv), key=lambda p: p[0], reverse=True)
        najvyssia, najpodobnejsi = zoradene[0]
        druha = zoradene[1][0] if len(zoradene) > 1 else 0.0
        if najvyssia >= PRAH_VYSOKY or (
            najvyssia >= PRAH_DUPLICITA and najvyssia - druha >= PRAH_ODSTUP
        ):
            return Vysledok(
                "duplicita",
                f"Vektorová podobnosť {najvyssia:.2f} s existujúcim záznamom "
                f"(druhá najvyššia {druha:.2f}), vyradené v Pythone bez LLM.",
                najpodobnejsi,
            )
        kandidati = [z for p, z in zoradene if p >= PRAH_HRANICNY][:DAVKA]
        if not kandidati:
            return Vysledok(
                "nova",
                f"Najvyššia vektorová podobnosť {najvyssia:.2f} je pod hraničným "
                f"prahom {PRAH_HRANICNY:.2f}.",
            )
        return self._over_llm(tema, kandidati, config)

    def _podobnosti(self, tema: Zaznam, archiv: list[Zaznam]) -> list[float]:
        texty_temy = tema.texty_temy_na_embedding()
        texty = texty_temy + [z.text_na_embedding() for z in archiv]
        chybajuce = [t for t in dict.fromkeys(texty) if t not in self._vektory]
        if chybajuce:
            if self.embedder is None:
                self.embedder = deepinfra_embedder()
            vektory = np.array(self.embedder(chybajuce), dtype=np.float32)
            if vektory.shape[0] != len(chybajuce) or vektory.ndim != 2:
                raise ValueError("Embedder nevrátil vektor pre každý text.")
            normy = np.linalg.norm(vektory, axis=1, keepdims=True)
            if not np.all(np.isfinite(vektory)) or np.any(normy == 0):
                raise ValueError("Embedder vrátil neplatné vektory.")
            for text, vektor in zip(chybajuce, vektory / normy):
                self._vektory[text] = vektor
        vektory_temy = np.array([self._vektory[t] for t in texty_temy])
        return [
            float((vektory_temy @ self._vektory[z.text_na_embedding()]).max())
            for z in archiv
        ]

    def _over_llm(self, tema: Zaznam, zaznamy: list[Zaznam], config: dict | None) -> Vysledok:
        vysledok = Vysledok("nova", "V skontrolovaných záznamoch sa nenašla zhoda.")
        for zaciatok in range(0, len(zaznamy), DAVKA):
            davka = zaznamy[zaciatok:zaciatok + DAVKA]
            vstup = {"tema": tema.pre_model(), "existujuce": [z.pre_model() for z in davka]}
            spravy = [SystemMessage(self.prompt), HumanMessage(json.dumps(vstup, ensure_ascii=False))]
            try:
                if self.model is None:
                    self.model = model_pre("kontrola_duplicit", PosudenieTemy, over_vystup=self._over_odkaz)
                odpoved = self.model.invoke(spravy, **({"config": config} if config else {}))
            except Exception:
                return Vysledok(
                    "neoverena", "Kontrola duplicít nedostupná. Téma vyžaduje ručné posúdenie.",
                )
            self._over_odkaz(odpoved, spravy)
            zhoda = next((z for z in davka if z.id == odpoved.odkaz_id), None)
            if odpoved.verdikt == "duplicita":
                return Vysledok(odpoved.verdikt, odpoved.dovod, zhoda)
            if odpoved.verdikt == "nejasna" or (odpoved.verdikt == "novy_vyvoj" and vysledok.verdikt == "nova"):
                vysledok = Vysledok(odpoved.verdikt, odpoved.dovod, zhoda)
        return vysledok

    @staticmethod
    def _over_odkaz(vystup: PosudenieTemy, spravy: list) -> None:
        if not isinstance(vystup, PosudenieTemy) or not (0 < len(vystup.dovod.strip()) <= 400):
            raise ValueError("Model nevrátil platné posúdenie témy.")
        ids = {z["id"] for z in json.loads(spravy[-1].content)["existujuce"]}
        if vystup.odkaz_id not in ({""} if vystup.verdikt == "nova" else ids):
            raise ValueError("Verdikt Róberta odkazuje na neplatný záznam.")


def popis_vysledku(vysledok: Vysledok) -> str:
    zhoda = vysledok.zhoda
    return f"{vysledok.verdikt} – {vysledok.dovod}" + (
        f" [{zhoda.titulok}] {zhoda.odkaz or zhoda.id}" if zhoda else ""
    )
