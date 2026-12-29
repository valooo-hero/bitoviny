---
title: Spoločnosť Anthropic odstránila systémový skener z aplikácie Claude
perex: Po vlne kritiky za narušenie súkromia vypla spoločnosť Anthropic skrytý nástroj na kontrolu zariadení v aplikácii Claude Desktop. Modul s názvom Umber Finch zbieral rozsiahle údaje o systéme.
sekcia: ai
tagy:
- Anthropic
- Claude
- bezpecnost
- sukromie
publikovane: '2026-12-29T04:35:20+00:00'
obrazok:
  src: /obrazky/spolocnost-anthropic-odstranila-systemovy-skener-z-aplikacie-claude.webp
  alt: 'Ilustrácia k článku: Spoločnosť Anthropic odstránila systémový skener z aplikácie Claude'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
  schvalil: redakcia
zdroje:
- nazov: 'BleepingComputer: Anthropic removes Claude app system scanner after privacy backlash'
  url: https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/
- nazov: 'Tom''s Hardware: Anthropic disables hidden Claude Desktop device-inspection test following ''spyware'' accusations'
  url: https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse
---

Spoločnosť Anthropic musela reagovať na ostrú kritiku zo strany používateľov a bezpečnostných výskumníkov. V desktopovej aplikácii Claude pre operačné systémy Windows a macOS totiž deaktivovala a následne odstránila nedokumentovaný modul na zber údajov s názvom Umber Finch.

## Odhalenie a rozsah zberu dát

Prítomnosť skrytého skenera vyšla najavo vďaka čínskemu softvérovému vývojárovi vystupujúcemu pod menom Wild Variable a aktivitám okolo projektu LiteLoaderCC na platforme GitHub. Reverzným inžinierom sa podarilo zistiť, že verzia 20.3155.1 aplikácie Claude Desktop pre Windows obsahovala komponent schopný vykonať 153 natívnych systémových dopytov a vygenerovať správu obsahujúcu 136 rôznych dátových polí.

Zber údajov zachádzal ďaleko za hranice bežnej aplikácirovej telemetrie. Nástroj dokázal zaznamenávať unikátne identifikátory zariadení, verejné kľúče TPM, špecifikácie hardvéru, stav šifrovania diskov, informácie o sieti vrátane adries IP, serverov DNS či nastavení serverov proxy. Zisťoval tiež informácie o aktívnych procesoch, prihlásenom používateľovi, bezpečnostnom softvéri a dokonca aj počítadlá aktivity klávesnice a myši, hoci sa nepotvrdilo zaznamenávanie samotného textu alebo kliknutí.

## Účel testu a reakcia Anthropicu

Na sociálnych sieťach vyvolali tieto zistenia obavy a obvinenia z používania špionážneho softvéru, takzvaného spyware. K situácii sa vyjadril Addy Osmani z technického tímu spoločnosti Anthropic, ktorý potvrdil, že modul bol prítomný len u vybraných účtov. Podľa jeho slov išiel o test, ktorého cieľom bolo odhaliť takzvané farmy účtov a ľudí, ktorí neoprávnene predávajú prístup k službe Claude, čo je v rozpore s podmienkami používania.

Addy Osmani taktiež zdôraznil, že testovací mechanizmus nečítal konverzácie používateľov a samotné testovanie bolo ukončené. Spoločnosť predtým používala skryté kódy aj na detekciu používateľov v Číne, kde sa ukradnuté prihlasovacie údaje predávajú so zľavou a využívajú ich konkurenčné modely.

## Aktuálny stav a odstránenie

V reakcii na negatívnu spätnú väzbu vydala spoločnosť Anthropic aktualizáciu aplikácie. V novej verzii s označením 20.3155.2 pre Windows a macOS, prípadne prostredníctvom staršej schémy verzie 19.39161.8, už modul Umber Finch nebol prítomný. Projekt LiteLoaderCC potvrdil, že spomínaný nástroj sa v novom softvéri nenachádza.
