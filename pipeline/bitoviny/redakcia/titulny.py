"""Titulná ilustrácia z Workers AI alebo DeepInfra vo formáte používanom na webe."""
from __future__ import annotations

import base64
import logging
import os
import re
from io import BytesIO

import httpx
from PIL import Image, ImageOps

MODEL = "@cf/black-forest-labs/flux-1-schnell"
DEEPINFRA_MODEL = "black-forest-labs/FLUX-1-schnell"
MAX_BAJTOV = 6 * 1024 * 1024
log = logging.getLogger(__name__)


def vygeneruj_titulny(prompt: str, *, klient: httpx.Client | None = None) -> tuple[bytes, dict]:
    """Vráti (WebP obrázok, zdroj) – zdroj je skutočný provider a model po zálohe."""
    prompt = prompt.strip()
    if not prompt:
        raise RuntimeError("Koncept nemá zadanie na titulnú ilustráciu.")

    if klient is None:
        with httpx.Client(timeout=85) as http:
            return vygeneruj_titulny(prompt, klient=http)

    prompt = prompt[:2048]
    try:
        return _workers_ai(klient, prompt), {"provider": "cloudflare", "model": MODEL}
    except (RuntimeError, httpx.RequestError) as chyba:
        token = os.getenv("DEEPINFRA_API_KEY", "").strip()
        if not token:
            raise

        log.warning("Workers AI zlyhal (%s). Používam DeepInfra %s.", chyba, DEEPINFRA_MODEL)
        try:
            return _deepinfra(klient, prompt, token), {"provider": "deepinfra", "model": DEEPINFRA_MODEL}
        except (RuntimeError, httpx.RequestError) as zaloha:
            raise RuntimeError(f"Workers AI: {chyba} Záložný generátor: {zaloha}") from zaloha


def _workers_ai(klient: httpx.Client, prompt: str) -> bytes:
    ucet = os.getenv("CLOUDFLARE_ACCOUNT_ID", "")
    token = os.getenv("CLOUDFLARE_API_TOKEN", "")
    if not re.fullmatch(r"[0-9a-fA-F]{32}", ucet) or not token:
        raise RuntimeError("Chýba platné CLOUDFLARE_ACCOUNT_ID alebo CLOUDFLARE_API_TOKEN.")

    url = f"https://api.cloudflare.com/client/v4/accounts/{ucet}/ai/run/{MODEL}"
    odpoved = klient.post(
        url, headers={"Authorization": f"Bearer {token}"}, json={"prompt": prompt, "steps": 4},
    )
    if not odpoved.is_success:
        raise RuntimeError(f"Workers AI pri generovaní obrázka vrátil HTTP {odpoved.status_code}.")
    try:
        data = odpoved.json()
        obrazok = (data.get("result") or {}).get("image")
        if data.get("success") is not True:
            raise ValueError("Workers AI nenahlásil úspech.")
        return _webp(obrazok)
    except (AttributeError, TypeError, ValueError, OSError, Image.DecompressionBombError) as e:
        raise RuntimeError("Workers AI nevrátil platný titulný obrázok.") from e


def _deepinfra(klient: httpx.Client, prompt: str, token: str) -> bytes:
    odpoved = klient.post(
        "https://api.deepinfra.com/v1/openai/images/generations",
        headers={"Authorization": f"Bearer {token}"},
        json={"model": DEEPINFRA_MODEL, "prompt": prompt, "size": "1024x1024", "n": 1},
    )
    if not odpoved.is_success:
        raise RuntimeError(f"DeepInfra pri generovaní obrázka vrátil HTTP {odpoved.status_code}.")
    try:
        return _webp(odpoved.json()["data"][0]["b64_json"])
    except (IndexError, KeyError, TypeError, ValueError, OSError, Image.DecompressionBombError) as e:
        raise RuntimeError("DeepInfra nevrátil platný titulný obrázok.") from e


def _webp(obrazok: str) -> bytes:
    if not isinstance(obrazok, str) or not obrazok or len(obrazok) > MAX_BAJTOV * 4 // 3 + 4:
        raise ValueError("Chýbajúce alebo príliš veľké obrazové dáta.")
    bajty = base64.b64decode(obrazok, validate=True)
    if len(bajty) > MAX_BAJTOV:
        raise ValueError("Príliš veľký obrázok.")
    with Image.open(BytesIO(bajty)) as original:
        if not (256 <= original.width <= 2048 and 256 <= original.height <= 2048):
            raise ValueError("Neočakávané rozmery obrázka.")
        titulny = ImageOps.fit(original.convert("RGB"), (1200, 675), Image.Resampling.LANCZOS)
        vystup = BytesIO()
        titulny.save(vystup, "WEBP", quality=75)
        return vystup.getvalue()
