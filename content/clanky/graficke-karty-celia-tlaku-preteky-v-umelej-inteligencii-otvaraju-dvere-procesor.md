---
title: Grafické karty čelia tlaku. Preteky v umelej inteligencii otvárajú dvere procesorom a špeciálnym čipom
perex: Dominancia Nvidie v dátových centrách naráža na limity spotreby a prenosu dát. Konkurenti preto stavajú na výkonné procesory, celooblátkové čipy aj vlastné čínske systémy.
sekcia: biznis
tagy:
  - Nvidia
  - umelej inteligencie
  - procesory
  - čipy
  - akcelerátory
publikovane: 2026-12-23T19:10:48Z
obrazok:
  src: /obrazky/graficke-karty-celia-tlaku-preteky-v-umelej-inteligencii-otvaraju-dvere-procesor.webp
  alt: "Ilustrácia k článku: Grafické karty čelia tlaku. Preteky v umelej inteligencii otvárajú dvere procesorom a špeciálnym čipom"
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
  - nazov: "Tom's Hardware: Beyond GPUs in the Zettascale Era — AI-assisted software, CPUs, and specialized accelerators challenge Nvidia's dominance"
    url: https://www.tomshardware.com/pc-components/gpus/beyond-gpus-in-the-zettascale-era-ai-assisted-software-cpus-and-specialized-accelerators-challenge-nvidias-dominance
  - nazov: "Wired: I Saw the Wacky Huawei AI Machine Taking on Nvidia. It Just Might (Eventually) Work"
    url: https://www.wired.com/story/huaweis-plan-to-beat-nvidia-atlas-950/
  - nazov: "Wired: Congress Just Took the AI Chip War Against China Into Its Own Hands"
    url: https://www.wired.com/story/congress-just-took-the-ai-chip-war-against-china-into-its-own-hands/
---

Dlhoročná dominancia grafických procesorov (GPU) v oblasti umelej inteligencie a superpočítačov čelí rastúcemu tlaku. Narastajúca zložitosť výpočtových úloh, energetické limity a prekážky pri prenose dát nútia technologický sektor hľadať nové prístupy. Na odbornej konferencii SC26 sa výskumníci aj zástupcovia popredných technologických firiem zhodli, že éra bezvýhradnej nadvlády akcelerátorov od trhového lídra Nvidia sa postupne mení.

## Z akých stavebných prvkov vzniká akcelerátor

Podľa profesora Torstena Hoeflera zo švajčiarskej univerzity ETH Zürich a výskumníka v Microsofte spočíva úspech moderných AI akcelerátorov v troch základných prvkoch: maticových jednotkách, vektorových jadrách a pamätiach s vysokou priepustnosťou (HBM). Všetky tieto súčasti je pritom možné integrovať priamo do bežných centrálnych procesorov (CPU), čo odstraňuje réžiu spojenú s presunom dát medzi samostatnými komponentmi a zjednodušuje návrh celého systému.

Príkladom tohto prístupu je čínsky superpočítač LineShine postavený na architektúre Arm. Satoši Macuoka z japonského výskumného inštitútu RIKEN uviedol, že procesory triedy LineShine dokážu pri niektorých úlohách odvodzovania (inferencie) dosahovať 60 až 70 percent výkonu akcelerátorov Nvidia B200. Pri trénovaní modelov však pre zameranie na vedecké výpočty s plnou presnosťou FP64 zaostávajú za GPU 4,5- až 8,5-násobne. Macuoka načrtol aj teoretický koncept procesora AI-One, kde by zostava 22 016 čipov poskytla výkon 264 exaflops pri spotrebe 85 megawattov.

## Procesory získavajú špecializované inštrukcie

Posilňovanie procesorov očakáva aj Steve Scott zo spoločnosti AMD. Poukázal na pripravované čipy AMD Venice s podporou dátových formátov FP16 a BF16 aj na novú inštrukčnú sadu AI Compute Extensions (ACE), ktorú AMD vyvíja v spolupráci s Intelom. Tieto rozšírenia umožnia procesorom x86 spracovávať úlohy strojového učenia priamo. Scott však pripomenul, že jednoúčelové grafické akcelerátory si udržia výhodu pri trénovaní masívnych modelov, pretože na jeden socket dokážu vtesnať oveľa viac maticových jednotiek bez réžie bežných jadier.

Úplne odlišný prístup reprezentuje spoločnosť Cerebras so svojimi procesormi vyrábanými na úrovni celej kremíkovej dosky (wafer-scale). Zástupca firmy Rob Schreiber vysvetlil, že umiestnenie výpočtových jednotiek a pamäte SRAM na jediný kus kremíka radikálne znižuje spotrebu energie pri presune dát – na približne 0,1 pikodžaulu na bit oproti 4 až 7 pikodžaulom pri pamätiach HBM. Tento systém obchádza zbernice PCIe aj operačný systém priamo na úrovni inštrukcií.

## Tlak sankcií posilňuje alternatívy v Číne

Významnú úlohu v narúšaní monopolu Nvidie zohráva aj geopolitika. Čínska spoločnosť Huawei vyvíja systémy Atlas 950 s čipmi Ascend. Hoci americké sankcie obmedzujú prístup čínskych firiem k najmodernejším litografickým linkám, Huawei podľa výskumnej firmy Bernstein ovláda už 50 percent čínskeho trhu s AI čipmi, pričom v roku 2025 to bolo 40 percent.

Na hardvéri od Huawei už trénujú svoje modely čínske laboratóriá ako DeepSeek či Z.ai. Firma zároveň buduje softvérovú platformu CANN, ktorá tvorí priamu alternatívu k ekosystému CUDA od Nvidie. Kým americký Kongres reaguje sprísňovaním exportných kontrol a požiadavkami na sledovanie predaných čipov, čínske snahy o sebestačnosť urýchľujú vývoj alternatívnych architektúr.
