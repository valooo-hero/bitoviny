---
title: Útočníci napadli zdravotnícky systém OpenEMR len deň po zverejnení zraniteľností
perex: Bezpečnostní experti zaznamenali masívne pokusy o krádež prihlasovacích údajov a nasadenie zadných vrátok do populárneho open source systému OpenEMR. Útoky prišli okamžite po odhalení chýb.
sekcia: softver
tagy:
- OpenEMR
- bezpečnosť
- zraniteľnosť
- zdravotníctvo
- open source
publikovane: '2026-12-05T12:59:22+00:00'
obrazok:
  src: /obrazky/utocnici-napadli-zdravotnicky-system-openemr-len-den-po-zverejneni-zranitelnosti.webp
  alt: 'Ilustrácia k článku: Útočníci napadli zdravotnícky systém OpenEMR len deň po zverejnení zraniteľností'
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
- nazov: 'The Register: Attackers batter open source medical record system a day after bugs disclosed'
  url: https://www.theregister.com/security/2026/12/04/attackers-batter-open-source-medical-record-system-a-day-after-bugs-disclosed/5314810
- nazov: 'BleepingComputer: OpenEMR healthcare software bugs exploited for credential theft'
  url: https://www.bleepingcomputer.com/news/security/openemr-healthcare-software-bugs-exploited-for-credential-theft/
---

V novembri prišla vlna odhalení bezpečnostných chýb v populárnom open source softvéri OpenEMR, ktorý slúži na správu elektronických zdravotných záznamov. Kybernetickí útočníci však na nič nečakali. Už do 24 hodín od zverejnenia prvých podrobností začali zraniteľné inštalácie masívne napádať. Upozornila na to bezpečnostná spoločnosť VulnCheck, ktorá škodlivú aktivitu sledovala prostredníctvom siete pascí, takzvaných honeypotov.

OpenEMR celosvetovo využíva približne 100-tisíc poskytovateľov zdravotnej starostlivosti. V údajoch o počte pacientov sa zdroje mierne rozchádzajú: kým britský portál The Register uvádza vyše 120 miliónov ľudí, web BleepingComputer hovorí až o 200 miliónoch. Platforma uchováva mimoriadne citlivé osobné a zdravotné údaje, rozvrhy vyšetrení, predpisy aj finančné a poistné záznamy.

## Zadné vrátka v systéme za menej ako štyri minúty

Analytici z VulnChecku nasadili do svojich záchytných systémov zraniteľné kontajnery, aby zistili, ako rýchlo a akým spôsobom začnú útočníci chyby zneužívať. Prvé útoky zaznamenali už 9. novembra, teda jediný deň po vydaní prvej série bezpečnostných identifikátorov CVE.

V nasledujúcich týždňoch experti zaznamenali vyše tisíc útokov. BleepingComputer uvádza presne 1 053 incidentov zo 14 IP adries v siedmich krajinách, zatiaľ čo The Register píše o viac ako tisícke útokov z 12 adries. Cieľom bolo celkovo osem zraniteľností, pričom najčastejšie bola zneužívaná chyba typu SQL injection s označením CVE-2026-124469, na ktorú pripadla viac než polovica pokusov.

Technologický riaditeľ VulnChecku Jacob Baines uviedol, že malá skupina útočníkov pravdepodobne využila nástroje vytvorené pomocou umelej inteligencie. Útočníkom netrvalo ani štyri minúty, kým od krádeže prístupových údajov k databáze prešli k nasadeniu webového rozhrania pre vzdialenú správu (webshell) a overeniu prístupu. Vďaka tomu dokázali na serveri čítať aj zapisovať ľubovoľné súbory. V jednom prípade sa útočník pokúsil vytvoriť aj trvalé zadné vrátka prostredníctvom protokolu SSH.

## Neoprávnený prístup k menám aj zmenám v záznamoch

Medzi ôsmimi aktívne zneužívanými chybami figuruje viacero kritických zraniteľností vrátane vstrekovania systémových príkazov či neoprávneného prechádzania adresármi. Zraniteľnosť CVE-2026-126443 napríklad umožňovala prihláseným používateľom bez osobitných oprávnení prehľadávať databázu a získať mená, dátumy narodenia, kontaktné údaje aj rodné čísla pacientov.

Ďalší nedostatok, CVE-2026-124488, dovoľoval obísť kontrolu oprávnení a meniť klinické záznamy. Zraniteľnosti zatiaľ neboli zaradené do katalógu známych zneužívaných chýb KEV, ktorý spravuje americká vládna agentúra CISA.

## Dôležitá aktualizácia aj odporúčania pre prax

Vývojári projektu OpenEMR pripravili opravnú verziu 8.5.0, ktorá rieši všetkých osem aktívne napádaných nedostatkov a zároveň stovky ďalších hlásených problémov. Časť chýb bola odstránená už vo verzii 8.3.0.

Správcom zdravotníckych systémov experti odporúčajú bezodkladne prejsť na najnovšie vydanie. Pokiaľ okamžitá aktualizácia nie je možná, administrátori by mali podľa Bainesa v prvom rade prehodnotiť priame sprístupnenie inštalácie do verejného internetu. V prípade systémov, ktoré boli v zraniteľnom stave vystavené útokom zvonku, je potrebné dôkladne skontrolovať prítomnosť podozrivých webshellov a neznámych kľúčov SSH.
