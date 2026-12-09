---
title: Anthropic obmedzuje Claude pre obavy zo slabín v šifrovaní
perex: Spoločnosť Anthropic aktualizovala pravidlá používania modelu Claude a zaviedla nové bezpečnostné opatrenia. Reaguje tak na zistenia, že umelá inteligencia dokáže odhaliť slabiny v súčasných šifrovacích algoritmoch.
sekcia: ai
tagy:
  - Anthropic
  - kryptografia
  - bezpecnost
  - umelej inteligencie
  - ECC
publikovane: 2026-12-09T08:26:59Z
obrazok:
  src: /obrazky/anthropic-obmedzuje-claude-pre-obavy-zo-slabin-v-sifrovani.webp
  alt: "Ilustrácia k článku: Anthropic obmedzuje Claude pre obavy zo slabín v šifrovaní"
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
  - nazov: "BleepingComputer: Anthropic blocks AI-assisted cryptanalysis amid fears of ECC weakness"
    url: https://www.bleepingcomputer.com/news/security/anthropic-blocks-ai-assisted-cryptanalysis-amid-fears-of-ecc-weakness/
  - nazov: "TechCrunch: Anthropic bans use of Claude to research vulnerabilities in widely used encryption"
    url: https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/
  - nazov: "Engadget: Anthropic bans using Claude to break widely used cryptography"
    url: https://www.engadget.com/2340314/anthropic-bans-using-claude-to-break-widely-used-cryptography/
  - nazov: "The Verge: Anthropic blocks Claude from cybersecurity research that could crack encryption"
    url: https://www.theverge.com/ai-artificial-intelligence/1052360/anthropic-claude-cryptography-encryption-research
---

Spoločnosť Anthropic sprísnila pravidlá pre svojich používateľov a zakázala využívať modely Claude na vývoj nových metód na prelomenie šifrovania. Nové opatrenia prichádzajú v čase rastúcich obáv z možných slabín v eliptickej krivkovej kryptografii (ECC). Podľa informácií portálu BleepingComputer sa obmedzenia týkajú vývoja útokov na súčasné šifrovacie algoritmy, ich postkvantové náhrady a zabezpečené komunikačné protokoly.

## Nové obmedzenia v praxi

Nové bezpečnostné prvky sú už aktívne v modeloch Claude Opus 5.5, Fable 5.2 a Mythos 5.2. Vzťahujú sa na všetkých zákazníkov vrátane bezpečnostných expertov zapojených do programu Cyber Verification Program od spoločnosti Anthropic. Ako uvádza portál TechCrunch, spoločnosť priznala, že nové pravidlá môžu omylom zablokovať aj legitímny matematický výskum, ktorý sa prekrýva s kryptografiou. Anthropic však odhaduje, že takýto zásah postihne menej ako 0,006 percenta relácií modelu Opus. Zákaz nemá brániť bežnému pridávaniu šifrovania do aplikácií ani oprave nezabezpečených konfigurácií.

Začiatkom decembra vydali spoločnosti Anthropic a OpenAI spoločné vyhlásenie, v ktorom potvrdili nezávislý objav matematických slabín v šifrovaní. Podľa zistení denníka The New York Times sa tieto objavy týkajú eliptickej krivkovej kryptografie (ECC), ktorú využíva webové prehliadanie, bankové transakcie či kryptomeny. Anthropic mal slabinu objaviť v októbri a OpenAI svoje zistenia replikovalo v novembri. Americká Národná bezpečnostná agentúra (NSA) zároveň vyzvala operátorov systémov národnej bezpečnosti na zrýchlenie prechodu na postkvantovú kryptografiu, pričom varovala pred technikou zberu zašifrovaných dát na neskoršie dešifrovanie.

Súčasný vývoj ovplyvňuje aj ďalšie spoločnosti na trhu. Portál BleepingComputer informoval, že spoločnosť Google oznámila ukončenie dôvery v certifikačné autority využívajúce kľúče ECDSA P-256 od 15. marca 2027 a Microsoft vyzval na vytvorenie nových bezpečnostných regulácií pre súkromné subjekty vyvíjajúce AI na prelomenie šifrovania. Zástupcovia americkej vlády, OpenAI aj Anthropic však uviedli, že momentálne neexistuje bezprostredná plošná hrozba pre súčasne používané šifrovanie a objavené slabiny sa netýkajú nových postkvantových štandardov od NIST. Technológia ECC sa opiera o matematické problémy, ktoré sú v jednom smere jednoduché, no ich obrátenie je veľmi náročné, čo teraz pokroky v AI-asistovanej kryptoanalýze menia.
