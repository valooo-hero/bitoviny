---
title: Spoločnosť Fortra zrušila všetky licencie nástroja Cobalt Strike na kybernetický útok
perex: Bezpečnostná firma Fortra odpojila svoje servery a zneplatnila všetky licenčné kľúče nástroja Cobalt Strike. Incident označila za kybernetický útok poháňaný umelou inteligenciou.
sekcia: bezpecnost
tagy:
- Fortra
- Cobalt Strike
- cyberattack
- artificial intelligence
- CISA
publikovane: '2026-12-09T04:40:20+00:00'
obrazok:
  src: /obrazky/spolocnost-fortra-zrusila-vsetky-licencie-nastroja-cobalt-strike-na-kyberneticky.webp
  alt: 'Ilustrácia k článku: Spoločnosť Fortra zrušila všetky licencie nástroja Cobalt Strike na kybernetický útok'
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
- nazov: 'BleepingComputer: Fortra revokes all Cobalt Strike license keys after cyberattack'
  url: https://www.bleepingcomputer.com/news/security/fortra-revokes-all-cobalt-strike-license-keys-after-cyberattack/
---

Americká bezpečnostná spoločnosť Fortra musela pristúpiť k drastickému kroku a zneplatnila všetky existujúce licenčné kľúče pre známy nástroj Cobalt Strike. Stalo sa tak po tom, čo firma zaznamenala kybernetický incident, ktorý označila za útok poháňaný umelou inteligenciou. Podľa portálu BleepingComputer odpojila spoločnosť sťahovací server Cobalt Strike ešte 30. novembra 2026 o 15:38 UTC. Hovorca spoločnosti Fortra nebol ihneď k dispozícii pre komentár, keď ho BleepingComputer oslovil so žiadosťou o ďalšie podrobnosti o incidente vrátane toho, kedy bol prvýkrát zistený, ako útočníci použili umelú inteligenciu, ako získali prístup do systémov Fortry a či ukradli dáta. The Register informoval, že hoci Fortra charakterizovala incident ako riadený umelou inteligenciou, neuviedla, či útočníci použili AI na nájdenie cesty do systémov, automatizáciu častí útoku alebo na uskutočnenie prieniku s minimálnou ľudskou účasťou.

## Výpadok služieb a vyšetrovanie

Bezpečnostný incident sa netýka iba samotného nástroja Cobalt Strike. Ako uvádza denník The Register, spoločnosť Fortra preventívne vypla aj ďalšie internetové služby spojené s produktmi Brand Protection, Suspicious Email Analysis (SEA) a Cloud Email Protection (CEP) po tom, čo odhalila nezvyčajnú aktivitu na svojich systémoch. Firma si na pomoc prizvala externú spoločnosť zaoberajúcu sa reakciou na incidenty. Podľa doterajších zistení neexistujú žiadne dôkazy o tom, že by došlo k ohrozeniu zákazníckych dát alebo samotných inštalačných balíkov určených na stiahnutie. Podobne sa vyjadrila aj samotná spoločnosť, ktorá zdôraznila, že podniká proaktívne opatrenia z dôvodu maximálnej opatrnosti.

## Nová verzia softvéru a nové licencie

Tím stojaci za vývojom Cobalt Strike potvrdil, že zrušenie všetkých kľúčov si vyžiadalo vydanie aktualizovanej verzie softvéru s označením 4.13.1. Táto nová verzia bude odmietať staré licencie verzie 4.13. Samotná funkcionalita programu sa však nemení. Spoločnosť uviedla, že zákazníci, ktorí práve realizujú penetračné testovanie s verziou 4.13, môžu vo svojej práci pokračovať až do vypršania platnosti ich pôvodnej licencie. Fortra už začala s distribúciou náhradných kľúčov a novú verziu chce dodať všetkým zákazníkom do konca týždňa. Tím Cobalt Strike zároveň pracuje na čo najskoršom obnovení sťahovacej služby a odporúča zákazníkom prechod na verziu 4.13.1 hneď, ako to bude možné.

## Širšie súvislosti a varovania úradov

Nástroj Cobalt Strike pôvodne v roku 2012 vytvoril Raphael Mudge a spoločnosť Fortra (vtedy pôsobiaca pod názvom HelpSystems) ho kúpila v roku 2020. Hoci softvér slúži bezpečnostným profesionálom na simuláciu útokov v podnikových sieťach, často ho zneužívajú aj ransomvérové skupiny či štátom sponzorovaní hackeri, pričom mnohí z nich používajú pirátske kópie. Vyhlásenie spoločnosti Fortra o útoku riadenom umelou inteligenciou prichádza v čase, keď národné bezpečnostné agentúry vydávajú varovania pred nárastom takýchto útokov. Len týždeň pred zverejnením informácií zo strany Fortry varovala americká CISA, že útočníci využívajú ofenzívne frameworky s agentovou AI (AOFs) ako ARTEX, Cairn, PentAGI, HexStrike a Cyber Strike AI na automatizáciu kybernetických útokov na súkromný sektor a vládne agentúry. FBI v novembrovom varovaní FLASH a v následných víkendových aktualizáciách upozornila na používanie nástroja ARTEX a vyzvala obrancov sietí na automatizáciu procesov reakcie na incidenty. Podobné správy zverejnili aj britské NCSC-UK, kanadské Cyber Center, Microsoft a Google Threat Intelligence Group.
