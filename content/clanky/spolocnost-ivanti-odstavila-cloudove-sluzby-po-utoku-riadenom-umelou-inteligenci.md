---
title: Spoločnosť Ivanti odstavila cloudové služby po útoku riadenom umelou inteligenciou
perex: Spoločnosť Ivanti musela preventívne vypnúť celú cloudovú platformu ITSM po rozsiahlom kybernetickom útoku, pri ktorom útočníci využili útočné nástroje umelej inteligencie.
sekcia: bezpecnost
tagy:
- Ivanti
- kyberbezpecnost
- umela inteligencia
- Microsoft
- cloud
publikovane: '2026-12-23T04:24:22+00:00'
obrazok:
  src: /obrazky/spolocnost-ivanti-odstavila-cloudove-sluzby-po-utoku-riadenom-umelou-inteligenci.webp
  alt: 'Ilustrácia k článku: Spoločnosť Ivanti odstavila cloudové služby po útoku riadenom umelou inteligenciou'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
zdroje:
- nazov: 'BleepingComputer: Ivanti shuts down ITSM cloud services after AI-driven cyberattack'
  url: https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/
- nazov: 'The Register: Ivanti down and out: Pulls IT service management cloud offline after AI-powered attack'
  url: https://www.theregister.com/security/2026/12/22/ivanti-down-and-out-pulls-it-service-management-cloud-offline-after-ai-powered-attack/5318108
---

Spoločnosť Ivanti sa rozhodla preventívne odstaviť všetky svoje cloudové prostredia pre správu IT služieb (ITSM). Dôvodom je kybernetický útok, pri ktorom útočníci zneužili nástroje umelej inteligencie a automatizované ofenzívne rámce na prelomenie a zneužitie legitímnej funkcionality. Problémy sa začali prejavovať v polovici decembra a postupne si vynútili kompletné prerušenie prevádzky.

## Priebeh a rozšírenie incidentu

Podľa bezpečnostného oznámenia spoločnosti Ivanti bola podozrivá aktivita najskôr zaznamenaná 17. decembra v dátovom centre Washington (WAZ). Hoci spoločnosť bezprostredne zaviedla reštriktívne opatrenia vrátane uzamknutia vybraných služieb a sietí VPN, útočníci svoje pôsobenie rozšírili. Okolo 20. decembra firma zaznamenala podozrivé prihlásenia, ktoré pôvodne prichádzali z Hongkongu, pevninskej Číny a Singapuru. Vzhľadom na ďalšie šírenie aktivity pristúpila Ivanti 21. decembra k úplnej odstávke celej cloudovej infraštruktúry ITSM.

Firma potvrdila, že útočníci využili nástroje umelej inteligencie vrátane penetračného frameworku ARTEX. Incident je podľa vyjadrenia spoločnosti izolovaný iba na službu ITSM, ktorá beží vo vlastnom cloudovom prostredí. Kódová báza nie je zdieľaná s inými produktmi a izolované sú aj vývojové CI/CD prostredia. Hoci Ivanti vylučuje použitie doposiaľ neznámej zranlivosti typu zero-day, začiatkom mesiaca opravovala kritickú chybu v ITSM umožňujúcu vzdialené spustenie kódu.

## Ohrozené údaje a útoky na Microsoft Entra ID

Počas incidentu získali útočníci prístup k databáze obsahujúcej prihlasovacie údaje a tajomstvá, ktoré zákazníci zverili platforme ITSM. Tieto poverenia následne použili na neoprávnený prístup do firemných tenantov v systéme Microsoft Entra ID. Spoločnosť Microsoft identifikovala aktivity pod označením Storm-3429 a potvrdila, že skupina nasadila takzvaný agentic offensive framework (AOF).

Ukradnuté aplikačné poverenia umožnili útočníkom pristupovať k rozhraniu Microsoft Graph, prehľadávať e-mailové schránky obetí, získavať informácie o zariadeniach a adresároch v Microsoft Entra ID a Intune a vytvárať si trvalý prístup. Automatizácia s využitím umelej inteligencie útočníkom umožnila zrýchliť prieskum sietí bez potreby interaktívneho prihlasovania používateľov. Ivanti kontaktovalo menší počet zákazníkov, ktorých dáta boli zasiahnuté, no presné číslo neuviedlo.

## Širší kontext a odporúčania pre zákazníkov

Nástroj ARTEX nie je bezpečnostným zložkám neznámy. Americká FBI pred ním varovala v novembrovom varovaní FLASH a incidenty spojené s týmto AI frameworkom nedávno zaznamenali aj CIA, Úrad riaditeľa národného spravodajstva (ODNI) či ministerstvo spravodlivosti USA. Pred nárastom útokov poháňaných AI varovali aj britské NCSC a kanadské centrum Cyber Centre.

Ivanti v súčasnosti koncentruje všetky kapacity na vyšetrovanie a obnovu, no termín opätovného spustenia služieb zatiaľ neoznámila. Kvôli povahe útoku nebolo možné zákazníkov prepnúť na záložnú infraštruktúru a nie sú dostupné ani zálohy otvorených požiadaviek podpory. Spoločnosť odporúča okamžite zmeniť všetky poverenia prepojené s e-mailovými a identitnými systémami, zakázať anonymný prístup v ITSM a preveriť podozrivé prihlásenia v Entra ID. Zavedené geoblokácie navyše dočasne obmedzili fungovanie agentov Ivanti Neurons v Singapure, Pekingu, Hongkongu a Šanghaji.
