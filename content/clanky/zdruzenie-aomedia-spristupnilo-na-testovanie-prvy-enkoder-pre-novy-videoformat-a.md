---
title: Združenie AOMedia sprístupnilo na testovanie prvý enkodér pre nový videoformát AV2
perex: Open-source projekt SVT-AV2, na ktorom spolupracuje aj Intel, prináša prvý softvér na kódovanie formátu AV2. Podľa tvorcov má ponúknuť o 30 % vyššiu efektivitu než AV1.
sekcia: softver
tagy:
- AV2
- Intel
- AOMedia
- video kompresia
- streaming
publikovane: '2026-12-21T04:33:15+00:00'
obrazok:
  src: /obrazky/zdruzenie-aomedia-spristupnilo-na-testovanie-prvy-enkoder-pre-novy-videoformat-a.webp
  alt: 'Ilustrácia k článku: Združenie AOMedia sprístupnilo na testovanie prvý enkodér pre nový videoformát AV2'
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
- nazov: 'Tom''s Hardware: Intel-backed open-source AV2 encoder is now available for testing'
  url: https://www.tomshardware.com/service-providers/streaming/intel-backed-open-source-av2-encoder-is-now-available-for-testing-aomedia-claims-av2-is-typically-30-percent-more-efficient-than-av1
---

Konzorcium Alliance for Open Media (AOMedia) vydalo prvú predbežnú verziu open-source enkodéra SVT-AV2, ktorý je určený na verejné testovanie a overovanie novej generácie kompresie videa v praxi. O vydaní softvéru informoval portál Phoronix, na, ktorý sa odvoláva Tom's Hardware. Projekt vyvíjaný s podporou spoločnosti Intel a ďalších prispievateľov predstavuje významný krok smerom k budúcemu komerčnému nasadeniu formátu AV2.

## Vyššia efektivita bez licenčných poplatkov

Formát AV2 nadväzuje na svojho predchodcu AV1. Podobne ako on vzniká ako bezplatná alternatíva k proprietárnym štandardom, ktoré vyžadujú licenčné poplatky, akými sú HEVC (H.265) alebo novší VVC (H.266). Špecifikáciu verzie AV2 1.0 predstavilo konzorcium AOMedia už skôr v tomto roku.

Nový štandard prináša pokročilejšie kompresné mechanizmy zamerané na zníženie dátového toku pri zachovaní rovnakej vizuálnej kvality. Združenie AOMedia uvádza, že AV2 dosahuje zvyčajne o 30 % vyššiu efektivitu v porovnaní s formátom AV1. Pre veľkých prevádzkovateľov streamovacích služieb, ako je Netflix, či cloudové platformy typu AWS by takéto zlepšenie v budúcnosti znamenalo citeľné zníženie nárokov na šírku sieťového pásma a objem úložného priestoru.

## Experimentálny softvér s mnohými obmedzeniami

Samotný enkodér nesie názov SVT-AV2 (Scalable Video Technology for AV2) a je oficiálnym projektom konzorcia AOMedia. K dispozícii je pod licenciou BSD-3-Clause-Clear vo verzii 0.1-rc2. Záujemcovia o experimentovanie s novou technológiou už majú k dispozícii aj nástroj s príkazovým riadkom nazvaný svtav2.

Cieľom vývojárov je vyvážiť kompresnú efektivitu, výpočtové nároky a schopnosť škálovania naprieč viacerými procesorovými jadrami. Softvér má v budúcnosti obsluhovať streamovacie služby, živé televízne vysielanie, komunikáciu v reálnom čase aj kompresiu statických fotografií. Do produkčného nasadenia však softvér ešte čaká dlhá cesta. Súčasné vydanie totiž postráda množstvo zásadných funkcií. Chýba syntéza filmového zrna, podpora metadát pre HDR, signalizácia farebných profilov, bezstratová kompresia, zmena veľkosti snímok či referenčné škálovanie. Pre tieto obmedzenia nie je softvér zatiaľ vhodný pre komerčnú distribúciu ani profesionálnu video produkciu.

## Hardvérová podpora potrvá roky

Dostupnosť prvotného softvéru neznamená okamžitý prechod trhu na nový formát. Veľkí poskytovatelia videa musia najskôr overiť ekonomickú stránku veci a zistiť, či vyššie kompresné zisky vyvážia výpočtové náklady pri kódovaní. Zatiaľ nie je jasné, aké nároky na hardvér bude mať plne odladený enkodér AV2 v porovnaní s vyspelými nástrojmi pre AV1.

Rozhodujúcim faktorom pre masové rozšírenie medzi spotrebiteľov bude dostupnosť hardvérovo akcelerovaných dekodérov. Kým sa podpora nového štandardu objaví v bežných počítačových procesoroch, samostatných grafických kartách, mobilných čipoch a televízoroch, môže to trvať niekoľko rokov.
