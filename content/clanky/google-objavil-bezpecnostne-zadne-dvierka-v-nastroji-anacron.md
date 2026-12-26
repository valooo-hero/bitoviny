---
title: Google objavil bezpečnostné zadné dvierka v nástroji Anacron
perex: Bezpečnostní experti zo spoločnosti Google našli v softvéri Anacron pre Linux skrytý kód, ktorý útočníkom umožňuje získať najvyššie oprávnenia. Ohrozené sú aj distribúcie Debian či Ubuntu.
sekcia: bezpecnost
tagy:
- Google
- Debian
- Ubuntu
- Kali Linux
- Linux
publikovane: '2026-12-26T04:26:06+00:00'
obrazok:
  src: /obrazky/google-objavil-bezpecnostne-zadne-dvierka-v-nastroji-anacron.webp
  alt: 'Ilustrácia k článku: Google objavil bezpečnostné zadné dvierka v nástroji Anacron'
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
- nazov: 'BleepingComputer: Google finds year-old Anacron backdoor affecting Debian, Ubuntu, Kali Linux'
  url: https://www.bleepingcomputer.com/news/security/google-finds-year-old-anacron-backdoor-affecting-debian-ubuntu-kali-linux/
---

Bezpečnostní výskumníci zo spoločnosti Google objavili nebezpečný bezpečnostný problém v nástroji Anacron, ktorý slúži na spúšťanie naplánovaných úloh na počítačoch so systémom Linux. Podľa zistení spoločnosti Google boli do zdrojového kódu skryté zadné dvierka, ktoré môžu útočníkom s obmedzeným prístupom k systému pomôcť povýšiť ich oprávnenia až na úroveň správcu root. Problém, ktorý dostal označenie CVE-2026-159651, sa týka verzií Anacron 2.3-46 až 2.3-53. 

Tieto zraniteľné verzie sa šírili prostredníctvom nestabilných, testovacích a experimentálnych vetiev distribúcie Debian. Súčasná stabilná verzia systému s názvom Debian 13 alebo Trixie obsahuje staršiu verziu 2.3-43, ktorá vyšla ešte pred pridaním škodlivého kódu, a preto zostáva nedotknutá. Ohrozený balík sa však dostal aj do stabilnej distribúcie Ubuntu 26.10 a taktiež do systému Kali Linux, ktorý príslušný balík prevzal z Debianu koncom decembra. 

## Ako zadné dvierka fungovali

Škodlivý kód pridal do projektu jednotlivec vystupujúci pod menom Henri P. Urobil tak prostredníctvom príspevku, ktorý formálne slúžil na opravu nahlásenej chyby. Popis zmeny vtedy uvádzal pridanie možnosti generovať haš skriptov na kontrolu pred spustením úloh a úpravu možností protokolovania. V skutočnosti však zmeny obsahovali skrytý kód rozložený vo viacerých častiach vrátane funkcií na spracovanie konfigurácií, overovanie hašov a odosielanie e-mailových upozornení. 

Podľa výskumníka Charlieho Schaezleina zo spoločnosti Google systém kontroloval prítomnosť špecifického 4-kilobajtového súboru v adresári /tmp s názvom odvodeným od systémového času. Ak tento súbor systém našiel, zadné dvierka dekódovali reťazec v kódovaní Base64 a porovnali jeho haš SHA256 s očakávanou hodnotou. V prípade zhody sa obsah súboru vykonal ako príkaz s oprávneniami používateľa root, pričom sa využila funkcia e-mailových upozornení aplikácie Anacron. Keďže adresár /tmp býva bežne prístupný pre bežných používateľov, útočník s nízkym oprávnením mohol túto zraniteľnosť zneužiť. 

## Rýchla reakcia a opravy

Google zverejnil svoje zistenia v správe pre mailingovú listinu OpenWall. O svojom objave informoval Debian Security Team súkromne, pričom člen tohto tímu Sébastien Delafond už na druhý deň vydal novú verziu Anacron 2.3-53.1. Táto aktualizácia pôvodný škodlivý kód odstránila a vrátila kód do stavu pred problematickým príspevkom. Distribúcia Kali Linux následne importovala opravený balík. 

Zatiaľ nie je úplne jasné, či sa toto zlyhanie bezprostredne premietlo do reálnych útokov v praxi, alebo či ho stihli prevziať aj ďalšie nadväzujúce linuxové distribúcie. Google počas testovania overil funkčnosť zadných dvierok úpravou zraniteľného binárneho súboru, pričom sa mu podarilo úspešne spustiť príkaz s oprávneniami root bez potreby nastavovania akýchkoľvek legitímnych naplánovaných úloh. Používateľom, ktorí používajú ovplyvnené verzie softvéru, sa odporúča čo najskôr prejsť na opravenú verziu a skontrolovať svoje systémy.
