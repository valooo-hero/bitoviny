---
title: Anthropic zverejnil kryptografický výskum, špekulácie o konci RSA sa nepotvrdili
perex: Týždne šírenia fám o prelomení internetového šifrovania vyvrcholili zverejnením výskumu spoločnosti Anthropic. Ukázalo sa, že dnešné systémy sú v bezpečí.
sekcia: bezpecnost
tagy:
- Anthropic
- kryptografia
- bezpecnost
- AI
- kvantove-pocitace
publikovane: '2026-12-02T08:03:23+00:00'
obrazok:
  src: /obrazky/anthropic-zverejnil-kryptograficky-vyskum-spekulacie-o-konci-rsa-sa-nepotvrdili.webp
  alt: 'Ilustrácia k článku: Anthropic zverejnil kryptografický výskum, špekulácie o konci RSA sa nepotvrdili'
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
- nazov: 'The Verge: Anthropic seemed poised to end privacy — then its research dropped'
  url: https://www.theverge.com/ai-artificial-intelligence/1048360/anthropic-seemed-poised-to-end-privacy-then-its-research-dropped
- nazov: 'MIT Technology Review: The Download: AI’s impacts on cryptography and medicine'
  url: https://www.technologyreview.com/2026/12/01/1150269/the-download-anthropic-cryptography-ai-medicine/
- nazov: 'The Register: Phew! AI hasn’t broken encryption and thrown the world into chaos'
  url: https://www.theregister.com/security/2026/12/01/phew-ai-hasnt-broken-encryption-and-thrown-the-world-into-chaos/5313561
- nazov: 'MIT Technology Review: Anthropic’s bombshell cryptography breakthrough is kind of fine, actually'
  url: https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/
- nazov: 'BleepingComputer: Anthropic cryptography disclosure draws backlash after RSA panic'
  url: https://www.bleepingcomputer.com/news/security/anthropic-cryptography-disclosure-draws-backlash-after-rsa-panic/
---

Počas uplynulých týždňov kolovali v technologickom svete intenzívne špekulácie a fámy o tom, že popredná spoločnosť zaoberajúca sa umelou inteligenciou stojí pred odhalením technológie, ktorá by mohla ohroziť globálnu bezpečnosť. Ako uviedol portál The Verge, komentátori a zdroje vrátane Elona Muska sa obávali, že interný model umelej inteligencie dokázal prelomiť 2048-bitový štandard RSA, ktorý chráni finančnú infraštruktúru, kryptomeny a internetové platformy. Britská banka v správe taktiež varovala pred rizikami využitia umelej inteligencie pri útokoch na šifrovanie.

Tieto obavy ešte zosilneli, keď sa na internete objavila webová stránka novovzniknutej skupiny s názvom Cryptography Incident Review Group (CIRG), ktorá avizovala blížiace sa vyhlásenie bez bližších podrobností. Situácia vyvolala paniku, pričom niektorí ľudia na sociálnych sieťach špekulovali o núdzových zmenách infraštruktúry a nemecký úrad BSI začal správu preverovať.

## Zverejnenie výskumu a post-kvantová kryptografia

V pondelok spoločnosť Anthropic zverejnila súbor štyroch teoretických výskumných prác týkajúcich sa mriežkovej kryptografie. Výskum, ktorý realizovali prostredníctvom nezverejnených modelov Claude, priniesol teoretický algoritmus schopný riešiť matematické problémy dvoch post-kvantových štandardov (ML-KEM a ML-DSA) rýchlejšie ako doterajšie metódy, avšak iba pre extrémne veľké kľúče.

Spoločnosť vo vyhlásení zdôraznila, že výsledky nemajú žiadne praktické, reálne dôsledky pre dnešné zabezpečenie. Pre reálne veľkosti kľúčov je táto metóda omnoho pomalšia ako tie existujúce a systémy ako RSA alebo blockchainové siete zostávajú nedotknuté.

## Hodnotenie odborníkov a kritika komunikácie

Skupina CIRG, ktorú tvorí 21 odborníkov vrátane profesora Christophera Peikerta z Michiganskej univerzity, označila výpočtové nároky potrebné na takýto teoretický útok za „galaktické“. Podľa Peikerta by si to vyžiadalo kvantové počítače a obrovské množstvo energie, aké v súčasnosti neexistujú a je ťažké si ich predstaviť.

Odborníci vrátane Nadima Kobeissiho zo Symbolic Software či predstaviteľov spoločnosti Coinbase sa zhodli, že hoci ide o zaujímavý teoretický matematický posun, nejde o žiadnu núdzovú situáciu. Odborná verejnosť a spoločnosť Anthropic však čelili ostrej kritike za to, že nechali špekulácie týždne bez riadneho vysvetlenia, čo viedlo k zbytočnej panike.

## Budúcnosť a odporúčania

Napriek novým zisteniam odborníci odporúčajú organizáciám pokračovať v prechode na post-kvantové štandardy. Zdržiavanie tohto procesu by totiž predĺžilo závislosť na starších systémoch, ktoré sú zraniteľnejšie. Podľa vyjadrení CIRG by sa prechod nemal odkladať, pretože by to predĺžilo závislosť na starších systémoch; reálne a okamžité riziko naďalej predstavujú staré šifrovacie schémy ako RSA a eliptické krivky, ktoré sa dodnes bežne využívajú, uvádza Ali El Kaafarani zo spoločnosti PQShield.
