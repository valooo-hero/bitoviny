---
title: AMD vydala ovládač Adrenalin 26.12.1, ktorý spôsobuje zamŕzanie videa na RX 7000 a niektorých RX 6000
perex: Nový ovládač Radeon Adrenalin 26.12.1 spôsobuje pri hardvérovej akcelerácii videa výpadky a opakovanie snímok, čo postihuje hlavne karty RX 7000 a niekoľko modelov z radu RX 6000.
sekcia: hardver
tagy:
  - AMD
  - Radeon
  - GPU
  - ovladače
  - hardvér
publikovane: 2026-12-23T19:10:34Z
obrazok:
  src: /obrazky/amd-vydala-ovladac-adrenalin-26-12-1-ktory-sposobuje-zamrzanie-videa-na-rx-7000.webp
  alt: "Ilustrácia k článku: AMD vydala ovládač Adrenalin 26.12.1, ktorý spôsobuje zamŕzanie videa na RX 7000 a niektorých RX 6000"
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
  - nazov: "Tom's Hardware: AMD’s latest Radeon driver reportedly breaks video playback on RX 7000 and some RX 6000 GPUs"
    url: https://www.tomshardware.com/pc-components/gpu-drivers/amds-latest-radeon-driver-reportedly-breaks-video-playback-on-rx-7000-and-some-rx-6000-gpus-a-forum-user-found-the-looping-bug-in-a-test-build-days-before-launch
  - nazov: "The Verge: Linux 7.4 launches with HDMI 2.1 support for AMD graphics cards"
    url: https://www.theverge.com/tech/1060564/linux-7-4-amd-hdmi-2-1
---

## Problém s najnovším ovládačom
V stredu AMD uviedla do verejnosti ovládač Radeon Adrenalin verzie **26.12.1**. Už po niekoľkých hodinách sa objavili správy používateľov, že videoprehrávanie v prehliadačoch a multimediálnych aplikáciách začína trhať, zamŕzať alebo sa slučkovať. Najčastejšie sa to prejavuje pri sledovaní videí z YouTube, pričom zvuk pokračuje normálne.

##, Ktoré karty sú postihnuté
Podľa zhromaždených hlásení ide hlavne o grafické karty z radu **RX 7000** – od RX 7600 po najvyšší model RX 7900 XTX. Niektorí vlastníci kariet **RX 6000** (RX 6600, RX 6600 XT, RX 6700 XT a RX 6750 XT) taktiež hlásia podobné problémy, pričom u niektorých z nich sa zdá, že ide o starší problém, ktorý sa vyskytuje od verzie 26.1.1 vydanej v januári.

## Ako sa chyba prejavuje
Typickým spúšťačom je prehrávanie dvoch alebo viacerých videí súčasne – napríklad otvorenie dvoch YouTube kariet alebo prepínanie medzi nimi. Niekoľko používateľov uviedlo, že po vypnutí **hardvérovej akcelerácie** v nastaveniach aplikácie sa problém zastaví, čo naznačuje, že chyba je v ovládači, nie v konkrétnej aplikácii.

## Reakcia AMD a dostupné riešenia
Zatiaľ AMD chybu oficiálne nepotvrdila a nie je zahrnutá v zozname šiestich známych problémov v poznámkach k verzii. Na fóre r/Amd sa používateľ pokúsil kontaktovať zástupcu AMD (AMD_Vik), ktorý uviedol, že tím pre video/DAL a multimédiá situáciu skúma, ale zatiaľ nepozná presný spúšťač.

Pre používateľov, ktorí sú postihnutí, sú najúčinnejšie dočasné riešenia:
- **Rollback** na predchádzajúcu verziu ovládača 26.11.2, ktorá je stále dostupná na stránke AMD – niektorí používatelia uviedli, že po návrate k tejto verzii problém zmizol, hoci jeden vlastník RX 7800 XT tvrdí, že ťažkosti pretrvávajú.
- **Vypnutie hardvérovej akcelerácie** v jednotlivých aplikáciách (Chrome, Firefox, VLC a ďalšie). Toto presunie dekódovanie videa na CPU a zvýši jeho zaťaženie.
- **Zakázanie HAGS (Hardware‑Accelerated GPU Scheduling)** v nastaveniach Windows 11 – funguje na sérii RX 7000, ale nie je dostupné pre RX 6000. Toto riešenie zastavilo slučkovanie, ale nie všetky zamŕzania.

## Čo očakávať ďalej
AMD zatiaľ neoznámilo termín opravy. V minulosti podobné problémy riešilo o niečo dlhšie (napríklad bug spôsobujúci nadmerné zápisy na SSD v novembri si vyžiadal opravu trvajúcu viac ako tri týždne). Používatelia, ktorí potrebujú stabilné prehrávanie videa, by mali zvážiť buď návrat k verzii 26.11.2, alebo vypnutie hardvérovej akcelerácie, kým AMD nevydá oficiálny hotfix.
