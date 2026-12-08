---
title: Uhol pohľadu v AI sa mení, dôraz sa presúva na efektívny inferencing
perex: Éra náročného trénovania modelov ustupuje prevádzke a hľadaniu maximálnej energetickej efektivity v dátových centrách. Firmy preto čoraz častejšie využívajú procesory.
sekcia: veda
tagy:
- Fujitsu
- Arm
- AI
- Hardvér
publikovane: '2026-12-08T04:34:36+00:00'
obrazok:
  src: /obrazky/uhol-pohladu-v-ai-sa-meni-doraz-sa-presuva-na-efektivny-inferencing.webp
  alt: 'Ilustrácia k článku: Uhol pohľadu v AI sa mení, dôraz sa presúva na efektívny inferencing'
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
- nazov: 'The Register: Power isn''t enough — the shift to AI inference means enterprises need to focus on maximum efficiency'
  url: https://www.theregister.com/on-prem/2026/12/07/sponsored-power-isnt-enough-the-shift-to-ai-inference-means-enterprises-need-to-focus-on-maximum-efficiency/5314579
---

Posledné dva roky sa rozhovory o umelej inteligencii v podnikovom sektore točili najmä okolo toho, koľko grafických akcelerátorov sa zmestí do jedného racku. Táto etapa definovaná trénovaním a obrovskou spotrebou energie bola pomerne krátka. Súčasný vývoj však ukazuje, že ťažisko sa presúva inam. Podľa spoločnosti McKinsey sa inferencing stane dominantnou úlohou v dátových centrách do roku 2030 a bude tvoriť viac ako polovicu všetkých výpočtov pre umelú inteligenciu. Na rozdiel od trénovania modelov bežia inferenčné úlohy nepretržite a vyžadujú energiu pri každej jednej požiadavke.

## Náklady a energetické obmedzenia

Finančný vplyv tejto zmeny je značný, pretože náklady na inferenciu prichádzajú každý mesiac ako prevádzkový výdavok. Spoločnosť Gartner prognózuje, že až 55 percent výdavkov na infraštruktúru Infrastructure-as-a-Service optimalizovanú pre AI bude tento rok založených práve na inferencii. Každý plytvaný watt tak neustále ukrajuje zo ziskov firmy. Okrem financií narážajú prevádzkovatelia centier aj na limity elektrickej siete. Medzinárodná agentúra pre energiu predpokladá, že inštalovaná kapacita dátových centier v Európe vzrastie do roku 2030 zhruba o 70 percent oproti úrovni v roku 2024. Úsilie firiem navyše regulujú európske predpisy, ako napríklad delegované nariadenie EÚ 2024/1364, ktoré vyžaduje vykazovanie kľúčových ukazovateľov výkonnosti pre centrá s inštalovaným výkonom nad 500 kilowattov.

## Návrat procesorov do datacentier

Spoločnosti hľadajú cesty, ako znížiť energetické náklady, a jednou z možností je obmedzenie výlučnej závislosti od obrovských fariem s grafickými kartami. Zatiaľ čo trénovanie a veľké modely naďalej vyžadujú akcelerátory, menšie a stredné modely s približne 70 miliardami parametrov dokážu podľa spoločnosti Fujitsu efektívne fungovať na samotných procesoroch. Tento trend podporuje aj nástup takzvanej agentickej umelej inteligencie, kde časti systému ako spracovanie úloh či riadenie cyklu bežia nezávisle od akcelerátorov. Spoločnosť Arm poukázala na príklad projektu Arcee.ai, ktorý spustil model s 32 miliardami parametrov na procesore Arm.

## Konštrukcia pre maximálny výkon

Nové čipy sú navrhované s dôrazom na výkon na jeden watt. Napríklad server Fujitsu MONAKA využíva procesory založené na architektúre Armv9, ktoré boli navrhnuté priamo spoločnosťou Fujitsu. Čip kombinuje vysoký počet jadier a pokročilú technológiu nízkeho napätia, čo podľa odhadov výrobcu vedie k výraznej úspore energie. Zariadenie spracováva AI inštrukcie pomocou špecializovaných vektorových jednotiek, čím dokáže poskytnúť potrebný výkon pre moderné podnikové aplikácie priamo na procesoroch.
