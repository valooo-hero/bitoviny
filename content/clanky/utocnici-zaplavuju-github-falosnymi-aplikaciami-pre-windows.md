---
title: Útočníci zaplavujú GitHub falošnými aplikáciami pre Windows
perex: Bezpečnostní experti upozorňujú na rozsiahlu kampaň útočníkov, ktorí zneužívajú platformu GitHub na distribúciu škodlivého softvéru a krádež citlivých údajov.
sekcia: bezpecnost
tagy:
- GitHub
- malware
- Windows
- HashiCorp
- bezpecnost
publikovane: '2026-12-08T04:30:59+00:00'
obrazok:
  src: /obrazky/utocnici-zaplavuju-github-falosnymi-aplikaciami-pre-windows.webp
  alt: 'Ilustrácia k článku: Útočníci zaplavujú GitHub falošnými aplikáciami pre Windows'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
zdroje:
- nazov: 'BleepingComputer: Hackers flood GitHub with fake Windows apps to spread infostealers'
  url: https://www.bleepingcomputer.com/news/security/hackers-flood-github-with-fake-windows-apps-in-clickfix-attacks/
- nazov: 'BleepingComputer: HashiCorp GitHub breach exposes keys used to publish software'
  url: https://www.bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software/
- nazov: 'The Register: HashiCorp''s keys to the kingdom allegedly nicked in GitHub raid'
  url: https://www.theregister.com/security/2026/12/07/hashicorps-keys-to-the-kingdom-allegedly-nicked-in-github-raid/5314969
---

Platforma GitHub sa stala terorom pre bežných používateľov aj vývojárov. Bezpečnostní výskumníci odhalili dve vážne hrozby, ktoré ukazujú na rastúci trend zneužívania legitímnych vývojárskych nástrojov na šírenie malvéru a krádež prihlasovacích údajov.

## Falošné aplikácie a útoky typu ClickFix

Podľa zistení MATa Armela, ktorý prevádzkuje webstránku Upstar sledujúcu rýchlo rastúce repozitáre na GitHube, zaplavujú útočníci túto platformu stovkami falošných repozitárov. Predstierajú populárne aplikácie pre systém Windows a používajú umelo navýšené počty hviezdičiek. Cieľom je nalákať návštevníkov na podvodné stránky sťahovania softvéru a prinútiť ich k spusteniu škodlivých príkazov v prostredí PowerShell.

Kampaň využíva techniku známu ako ClickFix. Obete sú presmerované na stránky hosťované na službe GitHub Pages, kde dostanú inštrukcie na otvorenie dialógového okna Spustiť alebo terminálu PowerShell a vloženie skopírovaného príkazu. Ako uviedol portál BleepingComputer, skript po spustení stiahne a spustí spustiteľný súbor, ktorý je detekovaný ako malvér na krádež informácií.

Medzi napodobňovanými aplikáciami sa nachádzajú známe nástroje ako ChatGPT, Zoom, WhatsApp Business, AutoCAD, Docker Desktop, ale aj bezpečnostné produkty vrátane Bitdefender, Avast či Kaspersky. Útočníci navyše používajú filtrovanie používateľského agenta HTTP, aby škodlivé skripty ukryli pred výskumníkmi a bežnými návštevníkmi prehliadačov.

## Ohrozenie infraštruktúry HashiCorp

V súvislosti s bezpečnosťou na GitHube zarezonoval aj incident spoločnosti HashiCorp, ktorú vo februári 2025 získala firma IBM za 6,4 miliardy dolárov. Bezpečnostní výskumníci zo spoločnosti Aikido informovali, že útočníci kompromitovali dva bot účty tejto firmy a spustili pracovné postupy na krádež poverení v 12 repozitároch vrátane nástroja Vault a hlavných poskytovateľov Terraformu.

Podľa správy spoločnosti Aikido útočníci úspešne exfiltrirali poverenia z najmenej šiestich repozitárov. Medzi ukradnutými tajomstvami sú produkčné vydavateľské kľúče, prihlasovacie údaje k podpisovej službe, tokeny pre službu Artifactory, synchronizačný token pre Terraform Registry a viaceré tokeny pre GitHub. Oliver Smith zo spoločnosti Aikido uviedol: „Na predvolenej vetve, vetve vydania, vo vydaní alebo v produkčnom nasadení developerského webu sme nenašli žiadny škodlivý kód.“

## Odporúčania pre používateľov

Zneužitie podpisových a vydavateľských kľúčov znamená, že budúce softvérové vydania nemusia byť automaticky dôveryhodné. Obe spomínané udalosti zdôrazňujú riziká spojené s dôverou v softvér stiahnutý z neoverených zdrojov alebo prostredníctvom kompromitovaných distribučných kanálov.

Bezpečnostní experti odporúčajú používateľom Terraformu a Vaultu pozastaviť automatické aktualizácie, fixovať existujúce verzie softvéru a vyhnúť sa inštalácii novších vydaní, kým spoločnosť HashiCorp nepotvrdí rotáciu vystavených poverení a vyriešenie incidentu. Každý, kto spustil podozrivé príkazy z falošných repozitárov na GitHube, by mal predpokladať kompromitáciu zariadenia, vykonať úplnú kontrolu proti malvéru a zmeniť všetky heslá z čistého zariadenia.
