---
title: Nový AI model Neutrino-2 sľubuje vysoký výkon aj na slabších počítačoch
perex: Startup Fermion Research uviedol model Neutrino-2, ktorý stlačil 26,4 miliardy parametrov do súboru s veľkosťou len 4,8 GB. Vďaka tomu ho možno spustiť na bežných notebookoch a grafických kartách.
sekcia: ai
tagy:
- Fermion Research
- Neutrino-2
- Apple
- Nvidia
- Umělá inteligencia
publikovane: '2026-12-27T04:25:27+00:00'
obrazok:
  src: /obrazky/novy-ai-model-neutrino-2-slubuje-vysoky-vykon-aj-na-slabsich-pocitacoch.webp
  alt: 'Ilustrácia k článku: Nový AI model Neutrino-2 sľubuje vysoký výkon aj na slabších počítačoch'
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
- nazov: 'Tom''s Hardware: AI startup crams 26.4B reasoning model into 4.8GB file for fanless MacBook Air and 8GB Nvidia GPUs'
  url: https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-startup-crams-26-4b-reasoning-model-into-4-8gb-file-for-fanless-macbook-air-and-8gb-nvidia-gpus-neutrino-2-hits-102-tokens-per-second-but-early-testers-report-endless-loops
---

Slovenský technologický portál Bitoviny prináša prehľad o novom pokroku v oblasti kompresie umelej inteligencie. Startup Fermion Research predstavil model s názvom Neutrino-2, ktorý obsahuje 26,4 miliardy parametrov, no podarilo sa ho zmenšiť do súboru s veľkosťou iba 4,8 GB. Táto úprava umožňuje spustiť pokročilý systém aj na menej výkonných zariadeniach, ako sú pasívne chladené laptopy s menšou pamäťou či grafické karty so zníženou videopamäťou.

## Pôvod a technické detaily

Zverejnený model nie je úplnou novinkou, ale predstavuje silne komprimovanú verziu populárneho základu Inkling 2 Mini, ktorý minulý mesiac vydalo laboratórium Thinking Machines Lab. Pôvodný základný model zaberá zhruba 19,5 GB a vyžaduje si aspoň 32 GB operačnej pamäte. Novinka od Fermion Research zmenšila súbor na približne štvrtinu pôvodnej veľkosti, čo sprístupňuje technológiu širšiemu okruhu používateľov.

Startup vo svojich testoch uvádza, že presnosť modelu dosahuje v priemere 98,8 percenta pôvodnej verzie. Výraznejší pokles však zaznamenali v náročnom teste GPQA-Diamond, ktorý obsahuje vedecké otázky na úrovni vysokoškolského štúdia, kde úspešnosť klesla z 85,6 na 78,8 percenta. Na dosiahnutie vysokej rýchlosti využíva systém takzvaný pomocný model, ktorý vopred navrhuje časti textu pre hlavný model. Vďaka tomu dokáže model na novom zariadení M5 MacBook Air generovať rýchlosťou až 102 tokenov za sekundu.

## Problémy s cyklami a reakcie používateľov

Zatiaľ čo interné testy startupu nezaznamenali nekonečné opakovanie príkazov, viacerí skorí používatelia hlásia problémy. Podľa príspevkov na platformách Reddit a Hugging Face sa model občas zasekne v takzvaných slučkách pri volaní nástrojov alebo ladení kódu. Tieto ťažkosti však pravdepodobne dedí po materskom modeli Inkling 2 Mini, ktorého tvorcovia taktiež upozorňovali na sklon k dlhým uvažovacím slučkám. Spoločnosť Fermion Research už reagovala vydaním aktualizácií, ktoré majú tieto chyby odstrániť.

Kompresia modelu funguje na princípe ukladania parametrov s menším počtom bitov a nižšou presnosťou, čo je bežný spôsob, ako zmestiť veľké dáta do obmedzenej pamäte. Okrem samotného modelu startup stlačil aj vyrovnávaciu pamäť konverzácie, čím znížil celkové nároky na pamäť. Na testovanom zariadení Mac zaberá model aj s kontextom veľkosti 131 072 tokenov približne 6,3 GB.

## Dostupnosť pre grafické karty a licencie

Novinka cieli aj na bežné používateľské grafické karty s 8 GB pamäte VRAM, pričom funguje na kartách Nvidia radu RTX 20 a novších v operačných systémoch Windows alebo Linux. Oficiálna podpora pre grafické karty od spoločnosti AMD zatiaľ chýba, hoci nezávislí vývojári už hlásia neoficiálne porty na čipy Radeon. Podľa dostupných štatistík je osemgigabajtová pamäť najbežnejšou kategóriou medzi hráčmi a používateľmi.

Pokiaľ ide o licencovanie, Neutrino-2 je bezplatný na osobné účely, výskum a vzdelávanie, pričom firmy ho môžu zadarmo hodnotiť po dobu 30 dní. Komerčné využitie bez poplatkov je povolené iba pre firmy s ročnými príjmami pod jeden milión dolárov a rovnakým limitom na získané financovanie. Pôvodný model Inkling 2 Mini pritom využíva otvorenú licenciu Apache 2.0. Spoločnosť Fermion Research plánuje v budúcnosti vylepšiť výkon na starších procesoroch Apple a sprístupniť kompresiu pamäte ako otvorený zdrojový kód.
