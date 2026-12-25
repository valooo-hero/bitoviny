---
title: Samsung a SK Hynix predstavili dva prístupy k prekonaniu limitov DRAM
perex: Na konferencii IEDM Samsung ukázal 16‑vrstvový DRAM s kapacitátorom, zatiaľ čo SK Hynix predstavil kapacitátor‑bez bunku, ktorá udrží bit 170 sekúnd pri 85 °C. Obe technológie riešia rastúce problémy so zmenšovaním buniek a môžu ovplyvniť budúcnosť pamäťových riešení pre AI.
sekcia: hardver
tagy:
- Samsung
- SK Hynix
- DRAM
- IEDM
- hardver
publikovane: '2026-12-25T04:31:05+00:00'
obrazok:
  src: /obrazky/samsung-a-sk-hynix-predstavili-dva-pristupy-k-prekonaniu-limitov-dram.webp
  alt: 'Ilustrácia k článku: Samsung a SK Hynix predstavili dva prístupy k prekonaniu limitov DRAM'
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
- nazov: 'Tom''s Hardware: Samsung and SK hynix show two routes beyond today’s DRAM limitations'
  url: https://www.tomshardware.com/pc-components/dram/samsung-and-sk-hynix-show-two-routes-beyond-todays-dram-limitations-at-iedm-2026-16-stacked-cells-from-one-a-capacitor-less-cell-from-the-other
- nazov: 'The Register: South Korean memory giant SK Hynix earmarks $10B for AI expansion'
  url: https://www.theregister.com/systems/2026/12/24/south-korean-memory-giant-sk-hynix-earmarks-10b-for-ai-expansion/5318424
---

## 16‑vrstvová zásobná bunka Samsungu

Samsung predstavil novú architektúru, kde sa jednotlivé DRAM bunky navzájom prekryjú až 16‑krát vo výške jedného čipu. Na rozdiel od tradičného HBM, kde sa vrstvia celé čipy, Samsung zachováva kapacitátor v každej bunke a využíva tenkú plochú tranzistorovú vrstvu s obalom okolo dvierok. SK Hynix však označuje práve kapacitátor za najväčšiu prekážku pri zmenšovaní DRAM, keďže táto súčiastka má šírku pod 20 nm a výšku viac ako 60-násobok. Samsung tento problém rieši pridaním vrstiev namiesto spoliehania sa na jednoduché zmenšovanie.

## Kapacitátor‑bez bunka SK Hynix

SK Hynix sa rozhodol problém obísť úplným odstránením kapacitátora. V ich koncepte je informácia uložená ako „diery“ v menej ako 10 nm širokom vertikálnom pilierku, pričom prítomnosť dier predstavuje logickú jedničku a ich neprítomnosť nulu. Dvierka sú obklopené tromi stranami hlavného dvierka a štvrtou stranou – spätným dvierkom nastaveným na -1,5 V –, ktoré udržuje diery na mieste. Testy ukázali, že takáto bunka dokáže udržať bit 170 sekúnd pri 85 °C, čo je podľa spoločnosti rekord pre floating‑body bunky.

## Technické výzvy a riešenia

Obe technológie čelia významným problémom. V Samsungovej verzii úniky náboja z dvierok spôsobujú stratu bitov, najmä pri uložení logickej nuly s napätím na bit‑linii. Spoločnosť navrhuje tri hlavné opravy: prepracovanie koncových spojov dvierok, vodíkové ošetrenie na opravu defektov a úpravu štruktúry bunky tak, aby sa náboj hromadil pri vyššom napätí. Ďalšie vylepšenia zahŕňajú použitie selektora pre zdieľanie kontaktov medzi vrstvami a špeciálne štíty medzi susednými bit‑linkami, ktoré znižujú rušenie.

SK Hynix čelí úniku dier, ktoré postupne menia logickú nulu na jedničku. Príčinou sú pravdepodobne defekty na rozhraní izolačnej vrstvy spätného dvierka so silikónom. Riešením je silnejší spätný dvierkový potenciál, hoci aj ten má svoje limity. Samsung tiež upozorňuje na komplikácie spojené s presným zarovnaním vrstvových waferov – ak sa kontaktné body nezhodujú, klesá výťažnosť.

## Význam pre AI a budúcnosť pamäťových technológií

Rozvoj týchto technológií prichádza v čase, keď SK Hynix oznámil investíciu 10 miliárd USD do fondu zameraného na AI a polovodiče. Ako najväčší výrobca vysokorýchlostnej pamäte (HBM) je spoločnosť kľúčovým hráčom v ekosystéme AI, kde je dopyt po rýchlej pamäti neustále rastúci. Ak sa podarí prekonať technické prekážky, 16‑vrstvové DRAM alebo kapacitátor‑bez bunky môžu výrazne zvýšiť hustotu pamäťových modulov, čo by mohlo zmierniť rastúce ceny pamäte, ktoré sa po roku 2025 výrazne zvýšili.
