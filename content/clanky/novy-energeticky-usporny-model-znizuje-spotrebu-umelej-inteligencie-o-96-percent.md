---
title: Nový energeticky úsporný model znižuje spotrebu umelej inteligencie o 96 percent
perex: Inžinierom sa podarilo vyvinúť jazykový model, ktorý nahradil tradičné náročné výpočty jednoduchšou aritmetikou. Na generovanie textu spotrebuje len minimum energie.
sekcia: veda
tagy:
- umelá inteligencia
- hardvér
- energetická úspora
- Intel
publikovane: '2026-12-21T04:28:36+00:00'
obrazok:
  src: /obrazky/novy-energeticky-usporny-model-znizuje-spotrebu-umelej-inteligencie-o-96-percent.webp
  alt: 'Ilustrácia k článku: Nový energeticky úsporný model znižuje spotrebu umelej inteligencie o 96 percent'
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
- nazov: 'Tom''s Hardware: Researchers develop an energy-efficient LLM that cuts energy use 96% and uses only2.5 watts to produce 100 words per second'
  url: https://www.tomshardware.com/tech-industry/artificial-intelligence/researchers-develop-energy-efficient-llm-that-cuts-energy-use-96-percent-and-uses-only-2-5-watts-to-produce-100-words-per-second-approach-ditches-matrix-multiplication-for-simpler-arithmetic-without-ai-gpus
---

Prevádzka a inferencia umelej inteligencie si vyžadujú značné množstvo elektrickej energie, čo vedie vývojárov k hľadaniu nových spôsobov, ako znížiť energetickú náročnosť týchto systémov. Hoci tréning modelov je náročnejší, samotná prevádzka pri veľkom rozsahu predstavuje obrovskú záťaž. Inžinieri z University of California v Santa Cruz teraz predstavili novú technológiu, ktorá dokáže výrazne znížiť spotrebu energie pri inferencii a sprístupniť pokročilé modely aj pre menšie prenosné zariadenia.

## Náhrada maticového násobenia

Tradičné jazykové modely sa spoliehajú na maticové násobenie, ktoré je mimoriadne náročné na zdroje. Napríklad model s 2,7 miliardy parametrov musí pri generovaní jediného tokenu vykonať približne 2,7 miliardy násobení. Výskumný tím tento prístup nahradil metódou nazývanou jazykové modelovanie bez maticového násobenia alebo skrátene MatMul-free LM.

V novom modeli sú jednotlivé váhy obmedzené na tri možné hodnoty: mínus jeden, nula a plus jeden. To znamená, že systém namiesto zložitých operácií iba odčítava, preskakuje alebo pripočítava vstup. Tieto zmeny zjednodušujú aritmetickú zložitosť a presúvajú hlavnú záťaž na sčítavanie, odčítavanie a základné násobenie.

## Využitie neuromorfných čipov

Okrem samotných výpočtov vedci nahradili aj tradičný mechanizmus pozornosti. Namiesto neho použili rekurzívny mechanizmus s názvom MatMul-free Linear Gated Recurrent Unit, teda MLGRU. Tento systém vytvára priebežný súhrn doteraz spracovaných informácií a aktualizuje ho pri príchode nových údajov. Vďaka týmto inováciám dokázali model spustiť na mozgom inšpirovaných čipoch, konkrétne na neuromorfných čipoch Intel Loihi 2.

„Naše mozgy nepotrebujú datacentrá na vytváranie jazyka, takže čo nám bráni používať jazykové modely, ktoré by vám pomáhali celý deň na jediné nabitie batérie?“ uviedol vedúci tímu a odborný asistent elektrotechniky a počítačového inžinierstva Jason Eshraghian. Podľa jeho slov model dosiahol viac ako 96-percentnú úsporu energie v porovnaní s bežnými transformátorovými modelmi na grafických kartách.

## Presnosť a budúcnosť technológie

Tím úspešne vytvoril tri rôzne verzie modelu s počtom parametrov 370 miliónov, 1,3 miliardy a 2,7 miliardy. Testovania ukázali, že nová architektúra dosahuje takmer rovnakú presnosť ako tradičné jazykové modely. Priemerne dosiahli presnosť 49,9 percenta naprieč šiestimi benchmarkmi, zatiaľ čo bežné modely dosiahli 50,7 percenta. V niektorých testoch, ako napríklad ARC-Challenge a OpenBookQA, dokonca novinka skórovala vyššie.

Okrem nižšej spotreby energie vyžaduje nová architektúra aj menej pamäte, čo uľahčuje kompresiu informácií do kompaktnejšieho priestoru. Takéto modely by v budúcnosti mohli bežať lokálne na smartfónoch a nositeľných zariadeniach bez nutnosti spoliehať sa na cloudové služby. V gigawattových dátových centrách by zase mohli pomôcť spracovávať viac úloh naraz a znížiť tlak na dodávky energie aj pamäťových čipov.
