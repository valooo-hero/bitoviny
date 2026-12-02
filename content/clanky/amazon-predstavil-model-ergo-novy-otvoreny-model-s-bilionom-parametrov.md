---
title: Amazon predstavil model Ergo, nový otvorený model s biliónom parametrov
perex: Spoločnosť Amazon uviedla na trh nový model umelej inteligencie Ergo s otvorenými váhami a 1,1 bilióna parametrov. Má pomôcť firmám s kódovaním a ochranou dát pred poskytovateľmi uzavretých systémov.
sekcia: ai
tagy:
  - Amazon
  - Ergo
  - AI
  - Open-weight
  - AWS
publikovane: 2026-12-02T08:31:23Z
obrazok:
  src: /obrazky/amazon-predstavil-model-ergo-novy-otvoreny-model-s-bilionom-parametrov.webp
  alt: "Ilustrácia k článku: Amazon predstavil model Ergo, nový otvorený model s biliónom parametrov"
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
  - nazov: "Wired: Amazon Says Its Open-Weight Ergo AI Model Is the ‘Most Capable’ to Date"
    url: https://www.wired.com/story/amazon-says-its-open-weight-ergo-ai-model-is-the-most-capable-to-date/
  - nazov: "TechCrunch: Amazon releases its first open-weight model, Ergo, to protect enterprise ‘exhaust’"
    url: https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/
---

Spoločnosť Amazon predstavila model umelej inteligencie s názvom Ergo. Ide o nový model s otvorenými váhami, ktorý je navrhnutý na zvládanie náročných viacrovinatých úloh a komplexného kódovania pre autonómnych agentov. Podľa vyjadrenia predstaviteľov firmy ide o jeden z najschopnejších modelov svojho druhu na trhu.

## Výkon a technické parametre

Model Ergo disponuje 1,1 bilióna parametrov. Využíva architektúru typu „mixture-of-experts“, čo znamená, že pri spracovaní promptov sa aktivujú len vybrané subsiete. V prípade modelu Ergo sa pri bežnej prevádzke aktivuje 55 miliárd parametrov kvôli lepšej efektivite. 

Zástupcovia Amazonu tvrdia, že model nebol vytvorený takzvaným „distilovaním“ z iných existujúcich modelov. Na verejných benchmarkoch zameraných na tvorbu kódu sa Ergo umiestňuje na popredných miestach, pričom podľa interných meraní Amazonu je jeho prevádzka lacnejšia a rýchlejšia ako v prípade konkurenčných uzavretých modelov. Peter DeSantis, výkonný riaditeľ pre umelú inteligenciu v Amazone, uviedol, že ide o mimoriadne schopný otvorený model už od prvého dňa.

## Prepojenie s vlastným hardvérom

Nová umelá inteligencia je úzko naviazaná na vlastné čipy spoločnosti Amazon. Spolu s modelom bol predstavený aj systém Trainium3SR, ktorý kombinuje čip Trainium 3 so špeciálnym čipom na generovanie výstupov. Pri použití tohto hardvéru na platforme Amazon Bedrock dokáže model generovať viac ako 400 výstupných tokenov za sekundu. V špeciálnom turbo režime dosahuje rýchlosť až 2 200 výstupných tokenov za sekundu.

Ron Diamant, viceprezident pre čipy v AWS, ozrejmil, že vývojový tím modelov a tím hardvéru spolupracovali na tom, aby tvar modelu čo najlepšie vyhovoval vlastným čipom. Okrem prevádzky na cloude AWS si firmy môžu model stiahnuť a spustiť na vlastnej infraštruktúre prostredníctvom nástrojov SGLang a vLLM.

## Kontext a bezpečnosť

Vydanie modelu prichádza v čase, keď sa v USA diskutuje o závislosti od čínskych otvorených modelov, ktoré doteraz tento segment trhu do veľkej miery ovládali. Americká vláda zároveň upozorňuje na možné riziká spojené s využívaním modelov zo zahraničia. Spoločnosti ako Meta predtým uprednostnili uzavreté systémy, zatiaľ čo Nvidia sa angažuje v podpore otvorených projektov.

Amazon deklaruje, že model Ergo pomôže podnikom ochrániť takzvaný kontextový odpad, teda dáta a prompty, ktoré firmy zadávajú do modelov. Mnoho podnikov totiž vyjadruje obavy, že prevádzkovatelia uzavretých modelov by mohli tieto citlivé údaje využiť vo svoj vlastný neprospech alebo na vývoj konkurenčných produktov. Predstavitelia Amazonu tiež uviedli, že systém bol navrhnutý tak, aby automaticky blokoval zneužitie na škodlivé účely vrátane útočných kybernetických úloh.
