---
title: Anthropic obmedzuje Claude pre obavy zo slabín v šifrovaní
perex: Anthropic sprísnil pravidlá používania Claude, aby modely nepomáhali vyvíjať nové metódy na prekonanie široko používanej kryptografie. Spoločnosť odhaduje dosah opatrení na menej než 0,006 % relácií modelu Opus.
sekcia: ai
tagy:
  - Anthropic
  - kryptografia
  - bezpecnost
  - umelá inteligencia
publikovane: 2026-12-09T08:26:59Z
aktualizovane: 2026-12-09T10:31:00Z
obrazok:
  src: /obrazky/anthropic-obmedzuje-claude-pre-obavy-zo-slabin-v-sifrovani.webp
  alt: "Ilustrácia k článku: Anthropic obmedzuje Claude pre obavy zo slabín v šifrovaní"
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
  - nazov: "Anthropic: Aktualizácia pravidiel a opatrení pre kryptoanalýzu"
    url: https://claude.com/changelog/cyber-safeguards-cryptanalysis
  - nazov: "Anthropic a OpenAI: Spoločné vyhlásenie o kryptografii"
    url: https://www.anthropic.com/news/joint-statement-cryptography
opravy:
  - datum: 2026-12-09T10:31:00Z
    text: "Spresnili sme, že údaj 0,006 % je odhad celkového dosahu opatrení na relácie Opusu, nie odhad omylom zablokovaného výskumu. Doplnili sme primárne zdroje."
---

Spoločnosť Anthropic 8. decembra aktualizovala pravidlá používania Claude. Zakázala využívať modely na vývoj nových alebo účinnejších metód na prekonanie široko používanej kryptografie alebo na riešenie matematických problémov, od ktorých závisí jej bezpečnosť.

## Nové obmedzenia v praxi

Rozšírené opatrenia sú aktívne v modeloch Claude Opus 5.5, Fable 5.2 a Mythos 5.2. Vzťahujú sa na všetkých zákazníkov vrátane účastníkov programu Cyber Verification Program. Anthropic odhaduje, že opatrenia ovplyvnia menej než 0,006 % všetkých relácií modelu Opus. Nejde o odhad podielu omylom zablokovaného legitímneho výskumu; spoločnosť tento podiel nezverejnila.

Opatrenia nemajú brániť bežnému pridávaniu šifrovania do aplikácií ani opravám chýb v kryptografickom kóde. Anthropic však pripúšťa, že môžu zasiahnuť aj povolenú prácu, napríklad niektoré úlohy z teórie čísel alebo návrh nových kryptografických metód.

## Čo firmy potvrdili o zistených slabinách

Anthropic a OpenAI 5. decembra uviedli, že pri testovaní nezávisle odhalili slabiny v matematických základoch časti dnes používanej kryptografie. Podľa spoločného vyhlásenia nejde o bezprostrednú hrozbu pre verejnosť a zistenia sa netýkajú postkvantových štandardov NIST. Firmy nemenovali konkrétny algoritmus, nezverejnili presný čas objavov a neuviedli súvislosť so samostatnou zmenou dôveryhodnosti certifikačných autorít v Chrome.
