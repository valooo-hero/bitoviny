---
title: Americké úrady potvrdili slabiny v kryptografii odhalené umelou inteligenciou
perex: NSA, CISA a NIST varujú pred zraniteľnosťami v súčasnej verejnej kryptografii a žiadajú rýchlejší prechod na nové postkvantové štandardy.
sekcia: bezpecnost
tagy:
- kryptografia
- nsa
- ai
- bezpecnost
publikovane: '2027-01-01T04:27:28+00:00'
obrazok:
  src: /obrazky/americke-urady-potvrdili-slabiny-v-kryptografii-odhalene-umelou-inteligenciou.webp
  alt: 'Ilustrácia k článku: Americké úrady potvrdili slabiny v kryptografii odhalené umelou inteligenciou'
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
- nazov: 'Tom''s Hardware: NSA, CISA, and NIST confirm AI discovered weaknesses in public-key cryptography'
  url: https://www.tomshardware.com/tech-industry/cyber-security/nsa-cisa-and-nist-confirm-ai-discovered-weaknesses-in-public-key-cryptography-us-government-urges-immediate-mitigation-as-chrome-and-firefox-prepare-to-drop-p-256-certificates-by-march-2027
---

Americké federálne úrady vydali varovanie týkajúce sa bezpečnosti súčasných šifrovacích metód. Podľa spoločného vyhlásenia, ktoré 30. decembra zverejnilo päť popredných inštitúcií vrátane úradov ODNI, ONCD, NSA, CISA a NIST v nadväznosti na skoršie vyhlásenie z 2. decembra, pokročilá umelá inteligencia odhalila doteraz nezverejnené slabiny v systémoch verejnej kryptografie. Úrady preto vyzvali súkromný sektor na výrazné urýchlenie prechodu na postkvantovú kryptografiu, hoci zároveň udržiavajú stanovisko, že hrozba pre tradičné metódy šifrovania nie je bezprostredná a rozšírená.

## Ohrozené algoritmy a štandardy

Nové varovanie presne špecifikuje oblasti, ktoré vyžadujú okamžitú pozornosť a mitigáciu. Medzi ohrozené kategórie patrí štandard DSA, zastarané skupiny Diffie-Hellman, kryptografia založená na párovaní eliptických kriviek a algoritmy využívajúce eliptické krivky nad prvočíselnými poľami s výnimkou kriviek P-384 alebo P-521. Samotná RSA kryptografia, ktorá sa stále používa v službách ako Cloudflare Privacy Pass či iCloud Private Relay, sa v najnovšej správe nenachádzala, pričom nedávno objavené zraniteľnosti v RSA sa javili ako príliš nepraktické na uskutočnenie reálneho útoku.

Zahrnutie algoritmu P-256 predstavuje významný zlom v doterajšom vývoji. Tento štandard tvorí základ modernej bezpečnosti na internete, nachádza sa v hardvéri smartfónov či notebookov a chráni aj menšie zariadenia, akými sú Bluetooth slúchadlá alebo digitálne kľúče od automobilov, ktoré ľudia s kryptografiou málokedy spájajú. Pôvodné plány v roadmape NIST pritom počítali s vyradením P-256 a iných verejných kľúčových algoritmov až okolo roku 2035. Aktuálny postoj vládnych orgánov však naznačuje obavy, ktoré si vyžadujú podstatne rýchlejší, hoci neformálny harmonogram prechodu.

## Reakcia technologického priemyslu

Niektoré veľké technologické spoločnosti vrátane firiem Cloudflare, Google a Mozilla zareagovali na situáciu s predstihom a už začiatkom decembra ohlásili skoršie termíny prechodu na kvantovo bezpečné riešenia. Hlavné internetové prehliadače ako Chrome, Edge a Firefox plánujú prestať dôverovať certifikačným autoritám využívajúcim P-256 už 15. marca 2027, čím prinútia celý web k rýchlej adaptácii. O slabinách v public-key kryptografii mali údajne informovať spoločnosti ako Anthropic či OpenAI, avšak americká vláda nezverejnila, či tieto zraniteľnosti predstavujú formálne prelomenie alebo či ich útočníci vedia prakticky zneužiť. Menšie organizácie budú počas prechodného obdobia pravdepodobne potrebovať ďalšiu metodickú pomoc od Národného inštitútu pre štandardy a technológie a ďalších federálnych inštitúcií.
