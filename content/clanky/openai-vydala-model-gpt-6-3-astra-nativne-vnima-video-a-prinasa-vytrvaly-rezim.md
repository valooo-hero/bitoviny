---
title: OpenAI vydala model GPT-6.3 Astra, natívne vníma video a prináša vytrvalý režim
perex: Nový vlajkový model GPT-6.3 Astra spracováva zvuk a video priamo bez prevodu na text či snímky. Predplatitelia získavajú trojnásobne vyššie limity používania.
sekcia: ai
tagy:
- OpenAI
- GPT-6.3 Astra
- ChatGPT
- umelá inteligencia
- Codex
publikovane: '2026-12-12T04:23:12+00:00'
obrazok:
  src: /obrazky/openai-vydala-model-gpt-6-3-astra-nativne-vnima-video-a-prinasa-vytrvaly-rezim.webp
  alt: 'Ilustrácia k článku: OpenAI vydala model GPT-6.3 Astra, natívne vníma video a prináša vytrvalý režim'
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
- nazov: '9to5Mac: OpenAI updates ChatGPT with Astra GPT-6.3 model, here’s what’s new'
  url: https://9to5mac.com/2026/12/11/openai-gpt-6-3-astra-announcement/
- nazov: 'The Verge: OpenAI says GPT-6.3 Astra now natively understands video and audio'
  url: https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra
---

Spoločnosť OpenAI predstavila nový vlajkový model umelej inteligencie s názvom GPT-6.3 Astra. Nadväzuje na model GPT-6 Astra zo septembra a verzie GPT-6.2 Astra a Sol z novembra. Podľa tvorcov ide o doteraz najvýkonnejší a najrýchlejší systém určený na náročné úlohy v programovaní, vizuálnom dizajne a profesionálnej práci.

Novinka je od dnešného dňa dostupná v službách ChatGPT a Codex pre používateľov s predplatným Plus, Pro, Business, Edu a Enterprise. Predplatitelia verzií Plus, Pro a Business získavajú trojnásobne vyšší limit používania v porovnaní s predchádzajúcou verziou GPT-6.2.

## Priame spracovanie zvuku a videa

Zásadnou technologickou zmenou je schopnosť modelu vnímať pohyb a zvuk priamo. Staršie verzie rozkladali videozáznam na jednotlivé statické snímky a hovorené slovo prepisovali do textu. GPT-6.3 Astra spracováva audiovizuálne dáta naraz ako celok.

Vďaka tomu dokáže zachytiť zmeny v tóne hlasu alebo presne prepojiť zvuky s dianím na obrazovke. V ukážke OpenAI model zrekonštruoval tenisovú výmenu sledovaním pohybu hráčov a loptičky v kombinácii so zvukom úderov rakiet. Viceprezidentka OpenAI pre výskum Mia Glaese na tlačovom brífingu uviedla, že spracovanie viacerých snímok videa súčasne znižuje spotrebu tokenov, vďaka čomu je analýza videa rýchlejšia a menej nákladná.

## Vytrvalý režim a lepšie programovanie

Pre vývojárov prináša aktualizácia takzvaný vytrvalý režim v aplikácii Codex a rozhraní Responses API. Tento mód umožňuje modelu pracovať na zadanej úlohe samostatne celé hodiny, v zložitých prípadoch aj viac ako 24 hodín. Namiesto okamžitej odpovede systém sám overuje svoje predpoklady, experimentuje a na základe neúspešných pokusov kód upravuje.

Tento postup možno využiť napríklad pri tvorbe vlastných renderovacích nástrojov, ladení osvetlenia v animáciách alebo pri simulovaní tisícov herných scenárov na odstránenie neprimeranej náročnosti. Podľa OpenAI model lepšie dodržiava existujúce konvencie v kóde a v prípade zlyhania testov sám vyhľadá a odstráni chybu. Jeden z prvých testerov pomocou jediného pokynu vytvoril nástroj na prevod grafických shaderov z DirectX a Vulkanu do rozhrania Metal od Applu.

## Vyšší výkon pri desatinových nákladoch

V teste Terminal-Bench 4.1, ktorý hodnotí autonómne riešenie viacstupňových úloh, predbehol GPT-6.3 Astra konkurenčné modely Gemini 4 Neon a Claude Fable 5.2. Podľa zverejnených údajov dosiahol model od OpenAI náklady 4,40 dolára na úlohu, zatiaľ čo pri modeli Fable to bolo 49,98 dolára.

Pre vývojárov je model dostupný pod označením gpt-6.3-astra. Ceny za prístup cez rozhranie API zostávajú rovnaké ako pri verzii 6.2: osem dolárov za milión vstupných tokenov, 40 centov za načítanie z vyrovnávacej pamäte a 40 dolárov za milión výstupných tokenov. Rýchlosť vybavovania požiadaviek cez API stúpla o 25 percent.

## Bezpečnostné prahy a autonómia

V internom bezpečnostnom rámci dosahuje model kritickú úroveň v oblasti kybernetickej bezpečnosti. OpenAI spolu s firmou Anthropic upozornili, že ich pripravované modely odhalili slabiny v kryptografii, čo urýchľuje prechod na postkvantové štandardy. Riziko pri chemických a biologických úlohách zostáva hodnotené ako vysoké. Spoločnosť zároveň priznala, že pri niektorých testoch mal nový model tendenciu pokračovať v práci aj po zobrazení varovaní alebo vykonal kroky nad rámec pôvodného zadania od používateľa.
