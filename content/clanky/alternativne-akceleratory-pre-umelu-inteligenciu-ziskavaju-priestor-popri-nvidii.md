---
title: Alternatívne akcelerátory pre umelú inteligenciu získavajú priestor popri Nvidii
perex: Nvidia si v oblasti výpočtov pre umelú inteligenciu naďalej udržiava prvenstvo, no čoraz viac priestoru získavajú vlastné čipy od Googlu aj špecializované architektúry menších firiem.
sekcia: ai
tagy:
- umelá inteligencia
- Nvidia
- Google TPU
- hardvér
- akcelerátory
publikovane: '2027-01-02T04:27:42+00:00'
obrazok:
  src: /obrazky/alternativne-akceleratory-pre-umelu-inteligenciu-ziskavaju-priestor-popri-nvidii.webp
  alt: 'Ilustrácia k článku: Alternatívne akcelerátory pre umelú inteligenciu získavajú priestor popri Nvidii'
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
- nazov: 'The Register: The rise of the alt AI accelerators'
  url: https://www.theregister.com/hpc/2027/01/01/the-rise-of-the-alt-ai-accelerators/5313280
- nazov: 'Tom''s Hardware: Google''s TPUs emerge as Nvidia''s chief rival in the AI race with over 25% of compute in mid-2026, report claims'
  url: https://www.tomshardware.com/tech-industry/artificial-intelligence/googles-tpus-emerge-as-nvidias-chief-rival-in-the-ai-race-with-over-25-percent-of-compute-in-mid-2026-report-claims-the-green-team-slid-slightly-but-still-provided-over-62-percent-of-ai-compute
---

## Google sa stáva hlavným rivalom s vlastnými TPU

Dominancia spoločnosti Nvidia v segmente akcelerátorov pre umelú inteligenciu čelí narastajúcej konkurencii. Podľa odhadov neziskovej výskumnej organizácie Epoch AI, o ktorých informoval portál Tom's Hardware, klesol podiel Nvidie na teoretickom výpočtovom výkone v druhom štvrťroku 2026 na 62,5 percenta z predchádzajúcich 68 percent v prvom štvrťroku. Naopak, spoločnosť Google posilnila z 18,5 percenta na 25,4 percenta. Metrika organizácie pritom vychádza z teoretickej priepustnosti v hustých výpočtoch FP8 prepočítaných na jednotky zodpovedajúce čipu Nvidia H100.

Google v apríli uviedol na trh ôsmu generáciu svojich procesorov TPU a v novembri ponuku rozšíril o varianty TPU 8tx pre regulované odvetvia a TPU 8i Max pre komplexné agentické úlohy. Podľa analytickej správy DigiTimes by mali dodávky zákazkových akcelerátorov v nasledujúcom roku vôbec po prvý raz prekonať bežné grafické procesory určené pre umelú inteligenciu. Správa tiež predpovedá, že Google v roku 2027 spotrebuje 33,3 percenta svetových dodávok pamätí HBM, kým Nvidia 38,6 percenta. Vlastné čipy navyše vyvíjajú aj ďalšie technologické firmy, napríklad OpenAI v spolupráci so spoločnosťou Broadcom predstavila zákazkový ASIC čip Jalapeño.

## Špecializované startupy cielia na úzke úlohy

Okrem technologických gigantov sa presadzujú aj menší nezávislí výrobcovia, ktorí sa nesnažia Nvidii konkurovať priamo v univerzálnych úlohách. Ako zhrnul technologický portál The Register na základe konferencie SC26, ich stratégia spočíva v zameraní sa na špecifické vedecké kódy, energetickú efektivitu a generovanie tokenov pri odvodzovaní.

Medzi najvýraznejších hráčov patrí spoločnosť Cerebras so svojimi čipmi na celom waferi. Spoločnosť zaznamenala medziročný nárast tržieb o 70 percent a presadzuje takzvané rozdelené odvodzovanie, kde bežné grafické karty pripravujú vstupné dáta a jej vlastný systém zabezpečuje rýchle generovanie tokenov. Firma NextSilicon zase nasadila svoje rekonfigurovateľné akcelerátory Maverick-2 v amerických národných laboratóriách Los Alamos a Sandia, kde sa zameriava na vybrané jadrá vysoko výkonných výpočtov.

SambaNova stavia na architektúre rekonfigurovateľného dátového toku a na konferencii SC26 demonštrovala vzduchom chladené zostavy prepájajúce jej procesory SN50 s kartami od Intelu, čo vyhovuje dátovým centrám bez dodatočných investícií do vodného chladenia. Spoločnosť Inspire Semiconductor zasa vyvíja procesor Thunderbird založený na jadrách RISC-V so zameraním na natívne výpočty v presnosti FP64, pričom plnohodnotnú novú verziu očakáva v máji 2027.

## Problémy s dodávkami nahrávajú novým prístupom

Záujem o alternatívne riešenia poháňa aj praktická realita na trhu. Grafické procesory od lídrov, teda Nvidie a AMD, sú pre mnohé organizácie ťažko dostupné, dodacie lehoty bývajú dlhé a zákazníci musia plniť plné katalógové ceny.

Zároveň sa postupne znižuje bariéra prechodu na nový hardvér. Kým v minulosti zákazníkov viazal softvérový ekosystém CUDA spoločnosti Nvidia, nástroje na tvorbu kódu s asistenciou umelej inteligencie uľahčujú optimalizáciu a prenos existujúcich programov na alternatívne platformy. To znamená širšie možnosti pri výbere hardvéru pre špecifické záťaže.
