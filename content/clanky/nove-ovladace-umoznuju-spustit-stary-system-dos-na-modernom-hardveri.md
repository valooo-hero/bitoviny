---
title: Nové ovládače umožňujú spustiť starý systém DOS na modernom hardvéri
perex: Vývojár vydal balík ovládačov WINDRV, ktorý prináša podporu pre moderné USB, NVMe disky a HD audio do historických systémov MS-DOS, Windows 3.1 a Windows 9x.
sekcia: softver
tagy:
  - DOS
  - Windows 3.1
  - ovládače
  - retro gaming
publikovane: 2026-12-06T19:23:06Z
obrazok:
  src: /obrazky/nove-ovladace-umoznuju-spustit-stary-system-dos-na-modernom-hardveri.webp
  alt: "Ilustrácia k článku: Nové ovládače umožňujú spustiť starý systém DOS na modernom hardvéri"
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
  schvalil: sefredaktor
zdroje:
  - nazov: "Tom's Hardware: Dev revamps 45-year-old DOS and Windows 3.1 with drivers that support modern audio, disks, and USB"
    url: https://www.tomshardware.com/video-games/retro-gaming/dev-revamps-45-year-old-dos-and-windows-3-1-with-drivers-that-support-modern-audio-disks-and-usb-on-new-systems-adds-nvme-usb4-thunderbolt-intel-hd-audio-and-blu-ray-udf-support
---

Súčasné procesory x86 si zachovávajú spätnú kompatibilitu siahajúcu až po procesor Intel 8086 z roku 1978. Spúšťanie starého softvéru na moderných počítačoch však naráža na zásadné prekážky, najmä pre absenciu vhodných ovládačov pre novšie komponenty. Tento problém sa rozhodol vyriešiť vývojár vystupujúci pod prezývkou ages2001. Uverejnil balík s názvom WINDRV, ktorý obsahuje štvoricu samostatných ovládačov a sprístupňuje plnohodnotné audio, prácu s diskami a USB pripojenie v prostredí DOS, Windows 3.1 a Windows 9x.

## Podpora moderného hardvéru

Nové ovládače dokážu fungovať aj na súčasných zostavách, ako je napríklad platforma Socket AM5. Súčasťou balíka je ovládač WINAUDIO, ktorý zabezpečuje prehrávanie a záznam zvuku, MIDI syntetizátor, ovládanie hlasitosti a emuláciu Sound Blaster 16 na ľubovoľnom x86 alebo x86-64 systéme s integrovaným zvukom siahajúcim až do roku 1997. Podmienkou je kompatibilita so štandardom Intel HD Audio alebo AC'97, pričom ovládač podporuje aj karty Ensoniq AudioPCI a Sound Blaster Live!

Ďalšou súčasťou je WINDISK, ktorý obsluhuje úložiská typu IDE, SATA, AHCI a NVMe, optické mechaniky, čítačky kariet SD či pamäte eMMC. Ovládač WINUSB zase spravuje hostiteľské radiče a zariadenia až do štandardu USB4 a Thunderbolt, pričom poskytuje podporu aj pre staršie periférie PS/2 a moderné touchpady. Okrem toho WINUDF pridáva funkciu čítania a zápisu pre súborový systém UDF, ktorý využívajú disky DVD, Blu-ray a ďalšie úložiská.

## Vizuálny zážitok a ďalší vývojári

Na plynulom chode systému sa podieľali aj ďalší vývojári. Programátor PluMGMK vytvoril ovládač „ahcifix.386“, ktorý obchádza firmvérové chyby v Intel AHCI radičoch spôsobujúce pády v 386 Enhanced Mode. Taktiež je autorom moderného grafického ovládača „vbesvga.drv“ pre Windows 3.1, ktorý sprístupňuje všetky dostupné grafické režimy prostredia VESA BIOS extensions. Vlastný ovládač založený na rozhraní VBE s názvom WINVBE vyvinul aj samotný ages2001.

Známy rumunský technologický tvorca Omores tieto novinky otestoval vo svojom videu na zostave s procesorom AMD Ryzen 9 9900X, pričom v iných testoch použil aj platformy Socket AM4 a AM5 či procesory Intel Core trinástej generácie. Hoci prevádzkovať staré operačné systémy na modernom železe prináša obmedzenia, ako je využitie iba jedného procesorového jadra či obmedzená bezpečnosť pripojenia na internet, podobné projekty umožňujú používateľom spúšťať staršie aplikácie alebo hry priamo na natívnom hardvéri.

Využitie týchto riešení sa netýka len zábavy pre nadšencov, ale potenciálne aj starších vstavaných systémov v priemysle, ktoré dodnes fungujú na pôvodnom softvéri. Vzhľadom na to, že mnohé kombinácie hardvéru zatiaľ neprešli reálnym testovaním, komunita okolo projektu privíta akékoľvek poznatky od používateľov ochotných nové ovládače vyskúšať v praxi.
