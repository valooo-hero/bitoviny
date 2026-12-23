---
title: Apple vydal vianočnú aktualizáciu pre iPhony a opravil nebezpečnú zraniteľnosť
perex: Spoločnosť Apple vydala núdzové aktualizácie systémov iOS a iPadOS, ktoré riešia závažnú chybu zneužívanú v cielených útokoch.
sekcia: bezpecnost
tagy:
- Apple
- iOS
- bezpecnost
- zero-day
publikovane: '2026-12-23T04:28:40+00:00'
obrazok:
  src: /obrazky/apple-vydal-vianocnu-aktualizaciu-pre-iphony-a-opravil-nebezpecnu-zranitelnost.webp
  alt: 'Ilustrácia k článku: Apple vydal vianočnú aktualizáciu pre iPhony a opravil nebezpečnú zraniteľnosť'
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
- nazov: 'The Register: Apple wraps up another iPhone zero-day just in time for Christmas'
  url: https://www.theregister.com/security/2026/12/22/apple-wraps-up-another-iphone-zero-day-just-in-time-for-christmas/5318126
- nazov: 'BleepingComputer: Apple patches MobileBackup zero-day flaw exploited in attacks'
  url: https://www.bleepingcomputer.com/news/security/apple-patches-mobilebackup-zero-day-flaw-exploited-in-attacks/
---

Spoločnosť Apple uverejnila pred vianočnými sviatkami novú sériu bezpečnostných opráv pre svoje zariadenia. Aktualizácie s označením iOS a iPadOS 27.3.1 reagujú na tri rôzne bezpečnostné nedostatky vrátane kritickej chyby typu zero-day, ktorá už bola aktívne zneužívaná v praxi.

## Nebezpečná chyba v zálohovacom systéme

Najzávažnejším problémom, ktorý nová aktualizácia rieši, je chyba v komponente MobileBackup. Tento interný systémový rámec slúži na vytváranie, správu a obnovu záloh zariadení. Zraniteľnosť, ktorú Apple eviduje pod označením CVE-2026-145459, súvisí so spôsobom, akým softvér spracováva databázy SQLite počas procesu zálohovania. Portál BleepingComputer informoval, že ide o slabosť v dôsledku SQL injekcie.

Útočníci mohli túto medzeru využiť pomocou špeciálne pripravenej databázy, čo mohlo viesť k spusteniu ľubovoľného kódu, čítaniu a úprave údajov aplikácií, obchádzaniu ochrán alebo k eskalácii oprávnení. Spoločnosť Apple varovala, že táto chyba mohla byť zneužitá v extrémne sofistikovaných útokoch zameraných na konkrétne vybrané osoby, ktoré používali verzie systému iOS staršie ako 27.3. Portál The Register doplnil, že objavenie tohto nedostatku majú na svedomí Maddie Stone z firmy OpenAI a Bill Marczak z výskumného laboratória Citizen Lab, ktoré pôsobí na Univerzite v Toronte.

Zoznam dotknutých zariadení je pomerne široký a zahŕňa novšie aj staršie modely. Patrí medzi ne napríklad iPhone 11 a novšie verzie, ako aj viaceré generácie tabletov iPad Pro, iPad Air, štandardného iPadu a iPadu mini. Apple problém vyriešil zavedením prísnejších obmedzení pre priečinky, v ktorých sa databázy SQLite počas zálohovania spracúvajú.

## Ďalšie opravené problémy v systéme

Mimo hlavnej zraniteľnosti zero-day prináša pondelková aktualizácia riešenia aj pre ďalšie dve slabé miesta. Prvým je chyba v komponente WebKit s označením CVE-2026-145443, ktorá oslabovala funkciu súkromia Private Relay. Tento nedostatok umožňoval webovým stránkam zistiť skutočnú IP adresu používateľa aj vtedy, keď bola služba zapnutá. Problém, ktorý identifikovali bezpečnostní výskumníci Talal Haj Bakry a Tommy Mysk, sa objavil v systéme opätovne po minulotýždňovom vydaní verzie iOS 27.3.

Tretou opravenou chybou je problém s overovaním certifikátov v knižnici BoringSSL, ktorý dostal označenie CVE-2026-114015. Táto zraniteľnosť mohla útočníkovi nachádzajúcemu sa v privilegovanej pozícii na sieti umožniť zachytávanie sieťovej prevádzky. Na tento problém upozornili výskumníci spájaní so spoločnosťami OpenAI a Anthropic.

## Celková bilancia a chýbajúce opravy

Podľa dostupných štatistík ide v tomto roku už o tretiu zraniteľnosť typu zero-day, ktorú Apple úspešne opravil po jej predchádzajúcom zneužití v reálnych útokoch. Predchádzajúce prípady zahŕňali februárovú chybu v module dyld a septembrovú zraniteľnosť v grafickom frameworku CoreGraphics.

Napriek vydaniu opráv sa v najnovšom bezpečnostnom hlásení spoločnosti Apple nenachádza zmienka o verejne publikovanej chybe typu sandbox escape s názvom hotd0g. Tú zverejnil začiatkom mesiaca sklamaný výskumník vystupujúci pod prezývkou lostfnm, pretože firma údajne dlho nereagovala na jeho hlásenie. Zverejnením detailov však dotknutý výskumník stratil nárok na finančnú odmenu v rámci programu bug bounty.
