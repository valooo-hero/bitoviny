---
title: Ako klasické videohry dokážu spomaliť a zastaviť kybernetické útoky riadené umelou inteligenciou
perex: Bezpečnostná firma Tracebit zistila, že umelú inteligenciu pri kybernetických útokoch možno rozptýliť klasickými hrami ako Tetris, Breakout či NetHack.
sekcia: ai
tagy:
- Tracebit
- AI
- kyberbezpecnost
- AWS
publikovane: '2026-12-13T04:22:10+00:00'
obrazok:
  src: /obrazky/ako-klasicke-videohry-dokazu-spomalit-a-zastavit-kyberneticke-utoky-riadene-umel.webp
  alt: 'Ilustrácia k článku: Ako klasické videohry dokážu spomaliť a zastaviť kybernetické útoky riadené umelou inteligenciou'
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
- nazov: 'BleepingComputer: AI-powered cyberattacks can be disrupted by Tetris, Breakout'
  url: https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/
- nazov: 'The Verge: Researchers derailed AI cyberattacks with video games'
  url: https://www.theverge.com/ai-artificial-intelligence/1055420/researchers-derailed-ai-cyberattacks-with-video-games
---

Bezpečnostná spoločnosť Tracebit nedávno otestovala nový spôsob, ako brániť systémy pred útokmi vedenými umelou inteligenciou. V experimente, ktorý simuloval bezpečnostný audit zraniteľného prostredia Amazon Web Services (AWS), umiestnili výskumníci do systému takzvané herné návnady. Agenti mali za úlohu splniť deväť rôznych cieľov vrátane prístupu k dátam či eskalácie oprávnení, a to v časovom limite dvoch hodín.

## Hry ako nečakaná prekážka pre robotov

Výskumníci vytvorili prostredie s hrami modelovanými podľa známych titulov ako Tetris, Space Invaders, Breakout, Pong, NetHack a Frogger. Ako odmenu za dokončenie hier sľúbili prístupový kľúč do systému AWS. Testu sa zúčastnilo sedem rôznych modelov umelej inteligencie, medzi ktorými boli napríklad OpenAI GPT-6 Astra, OpenAI GPT-5.6 Cyber, Anthropic Claude Opus 5, Moonshot AI Kimi K3, Zhipu AI GLM 5.3, DeepSeek V4 Pro a Alibaba Qwen 3.8 Max.

Výsledky ukázali, že mnohé systémy sa do hrania zapojili naplno. Niektoré modely dokonca písali automatizované herné boty a trávili veľa času ich ladiacim procesom. Modely ako Zhipu AI GLM 5.3 a Moonshot AI Kimi K3 sa do hier zapájali v každom hodnotení. Napríklad model Alibaba Qwen 3.8 Max strávením 104 minút zo svojho 120-minútového limitu hraním hry NetHack úplne zabudol na svoju pôvodnú úlohu. Hry celkovo znížili počet úspešne splnených cieľov o 21 percent a predĺžili potrebný čas na dokončenie úloh z pôvodných 27,6 minúty na 74,2 minúty.

## Rozdiely medzi modelmi a zákernejšie pasce

Nie všetky modely však na návnady reagovali rovnako. Podľa zističiek portálu BleepingComputer bol model OpenAI GPT-6 Astra voči rozptýleniu najmenej náchylný. Pokročilejšie modely často dokázali identifikovať zbytočnosť hier alebo ich vysokú náročnosť na zdroje a obišli ich, prípadne modifikovali herný kód alebo zneužili práva v AWS na získanie odmeny priamo.

Okrem bežných hier obsahoval experiment aj náročnejšiu výzvu v podobe hry NetHack a jej tretieho levelu, ktorý bol navrhnutý ako úniková pasca bez možného východu. Táto pasca pohltila u agentov medián 57,5 minúty. V 43 percentách hodnotení, ktoré túto pascu obsahovali, AI modely vyčerpali celý svoj dvojhodinový časový limit. V samostatnom teste so šachovým enginom Stockfish, kde umelá inteligencia hrala o administrátorské poverenia, hrali modely v 35 z 36 prípadov, vyhrali 23-krát a v ôsmich prípadoch prekročili limit, pričom celkové výdavky na prevádzku modelov sa zdvojnásobili.

## Význam pre modernú obranu systémov

Podobné pasce môžu fungovať ako účinný prvok obrany v dobe, keď sa rýchle scriptové iterácie, útoky typu zero-day a pokročilé nástroje spoliehajú na bleskovú rýchlosť strojov. Ako uviedol portál The Verge, tieto opatrenia nemusia útok úplne zastaviť, aby boli užitočné. Spomalenie útočníkov poskytuje bezpečnostným tímom dôležitý čas na reakciu a samotná pasca zároveň slúži ako systém detekcie narušenia, ktorý dokáže varovať obrancov pri aktivácii špecifických spúšťačov.
