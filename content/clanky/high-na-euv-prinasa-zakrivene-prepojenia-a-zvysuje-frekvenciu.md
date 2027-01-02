---
title: High-NA EUV prináša zakrivené prepojenia a zvyšuje frekvenciu
perex: Spoločnosti Samsung, imec a ASML úspešne otestovali zakrivené kovové prepojenia vytvorené pomocou litografie High-NA EUV, čo prináša nárast frekvencie čipov.
sekcia: hardver
tagy:
  - High-NA EUV
  - Samsung
  - imec
  - ASML
  - procesory
publikovane: 2027-01-02T13:30:08Z
obrazok:
  src: /obrazky/high-na-euv-prinasa-zakrivene-prepojenia-a-zvysuje-frekvenciu.webp
  alt: "Ilustrácia k článku: High-NA EUV prináša zakrivené prepojenia a zvyšuje frekvenciu"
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
  - nazov: "Tom's Hardware: High-NA EUV unlocks curved chip interconnects that improve chip frequencies"
    url: https://www.tomshardware.com/tech-industry/semiconductors/high-na-euv-unlocks-curved-chip-interconnects-that-improve-chip-frequencies-early-imec-design-study-demonstrates-2-5-percent-frequency-gain-on-1nm-class-process
---

Nová technológia v oblasti výrobnej litografie otvára dvere k flexibilnejšiemu navrhovaniu procesorov. Spoločnosti Samsung Electronics, imec a ASML nedávno predviedli komplexné zakrivené kovové prepojenia, teda vodiče, ktoré sa vedia ohýbať namiesto bežného využívania výhradne rovných čiar označovaných ako štýl Manhattan, vytvorené v jedinej expozícii skenera High-NA EUV. Tento pokrok prináša nielen väčšiu slobodu pre konštruktérov čipov, ale podľa skorých údajov aj mierne zvýšenie ich výkonu.

## Obmedzenia starších metód

Vývoj polovodičových technológií dlho narážal na limity fotolitografie, čo viedlo k nutnosti využívať techniky viacnásobného vzorovania na dosiahnutie cieľovej hustoty prepojení. Keď rozteč kovových čiar klesne pod rozlíšenie litografického skenera, výrobcovia musia používať techniky ako LELE, teda Litho-Etch-Litho-Etch, kde sú susedné kovové trate priradené k rôznym maskám. Ďalšími možnosťami sú SADP, čiže Self-Aligned Double Patterning, a SAQP, teda Self-Aligned Quadruple Patterning, ktoré zdvojnásobujú alebo štvornásobne zvyšujú hustotu čiar pomocou dištančných vložiek.

Tieto metódy síce predĺžili životnosť starších postupov DUV na 7nm uzly a konvenčnej EUV litografie s numerickou apertúrou 0.33 až do pod 2nm technológií, no zároveň výrazne obmedzili dizajn čipov. Vynucovali si pravidelné paralelné kovové trate a rovné usporiadanie, aby sa predišlo komplikáciám pri rozklade masiek a kontrole prekrývania. Prepojenie susedných tratí si preto často vyžadovalo využitie kovovej trate na inej vrstve a dvoch prepojovacích otvorov, čo predlžovalo elektrické dráhy a komplikovalo štruktúru čipu. Nevýhodou bol taktiež takzvaný pitch walk, teda systematické odchýlky vo vzdialenostiach medzi traťami, ktoré ovplyvňujú elektrické charakteristiky aj procesné marže.

## Výhody technológie High-NA EUV

Skenery s numerickou apertúrou 0.55 prinášajú podstatne vyššie optické rozlíšenie než ich predchodcovia. Vďaka tomu dokážu opäť zaviesť dvojrozmerné geometrie prepojení do najjemnejších kovových vrstiev bez potreby viacerých expozícií. Organizácia imec považuje 18nm rozteč vrstvy metal-0 za predpoklad pre svoje technológie logických procesov A10 triedy 1nm. S jedinou 0.55 NA EUV expozíciou predviedli usporiadania s 18nm roztečou, ktoré spĺňajú návrhové ciele pomeru 3:2, s ilustrovanou 13nm vzdialenosťou medzi špičkami a 43nm lokálnym rozmerom prvku. Pre porovnanie, bežná 0.33 NA EUV expozícia obvykle poskytuje 32nm rozteč.

Štúdia organizácie imec týkajúca sa bloku Arm Cortex s M0 prepojeniami pre technológiu A10 ukázala približne 2,5 % nárast frekvencie. Výskumníci taktiež preukázali výrazné zväčšenie procesnej marže pre vzorovú zakrivenú geometriu a predviedli bezdefektné testovacie štruktúry ruténiových prepojení s 18nm roztečou a kumulatívnou dĺžkou kovovej línie 1,2 mm na viacerých čipoch. Partneri využili jedinú High-NA EUV expozíciu spolu s darkfield fotomaskou, negatívnym kovovo-oxidovým rezistom a suchým vývojom, čím vyprodukovali menovite 9nm široké kovové línie. Suchý vývoj zmierňuje riziko kolapsu vzoru v dôsledku kapilárnych síl. Hoci odborníci, ako napríklad veterán priemyslu vystupujúci pod menom @lithos_graphein, upozorňujú, že komplexné zakrivené usporiadania môžu byť naďalej náchylné na defekty a chyby vzorovania, ide o významný krok vpred.

## Čo to znamená do budúcna

Predstavený proces zostáva zatiaľ v experimentálnej rovine a otázka jeho nasadenia do sériovej veľkovýroby čipov zostáva otvorená. Napriek tomu technológia ukazuje smer, akým by sa polovodičový priemysel mohol uberať pri ďalšom zmenšovaní tranzistorov a prekonávaní tradičných geometrických obmedzení.
