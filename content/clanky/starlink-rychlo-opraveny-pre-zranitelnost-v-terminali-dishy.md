---
title: Starlink rýchlo opravený pre zraniteľnosť v termináli Dishy
perex: Výskumníci z Viedenskej univerzity technológie odhalili vzdialený exploit pre terminál Starlink, na čo spoločnosť reagovala vydaním záplaty v marci.
sekcia: bezpecnost
tagy:
  - Starlink
  - SpaceX
  - bezpecnost
  - zranitelnost
publikovane: 2026-12-29T12:42:13Z
obrazok:
  src: /obrazky/starlink-rychlo-opraveny-pre-zranitelnost-v-terminali-dishy.webp
  alt: "Ilustrácia k článku: Starlink rýchlo opravený pre zraniteľnosť v termináli Dishy"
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
  - nazov: "The Register: Starlink praised for quick patch of RCE vuln in Dishy terminal"
    url: https://www.theregister.com/security/2026/12/28/starlink-praised-for-quick-patch-of-rce-vuln-in-dishy-terminal/5318495
---

## Odhalenie a technické detaily

Na Chaos Communication Congress v Hamburgu predstavili dvaja výskumníci z Viedenskej univerzity technológie, Georg Felber a Johannes Berndorfer, vzdialený full-chain exploit, ktorý im umožnil získať plnú kontrolu nad používateľským terminálom Starlink, známejším pod prezývkou „Dishy“.

Výskumníci najprv fyzicky rozobrali terminály a extrahovali ich firmware. Potom upravili emulačnú platformu QEMU, aby dokázala spúšťať jadro firmware – proces, ktorý trval mesiace. V jadre objavili sieťovú službu sxtftpd, ktorá slúži na doručovanie aktualizácií firmware pre APSU (advanced power supply unit), teda špeciálny PoE injektor.

Imitáciou klienta tohto súborového servera spustili stack overflow, ktorý poškodil pamäť terminálu a umožnil remote code execution. Kľúčové je, že exploit nevyžadoval fyzický prístup k Dishy – stačilo mať priamy sieťový prístup cez Ethernet alebo cez router Starlink v režime bypass. Bežné pripojenie k Wi-Fi sieti by nestačilo.

## Rozsah a strategický význam

Pôvodne bol exploit testovaný na dvoch prvých generáciách Dishy, ale neskôr sa ukázalo, že funguje na celej rade modelov terminálov Starlink. Vzhľadom na to, že ruské a čínske ozbrojené sily označili sieť Starlink za strategicky dôležitú a, že americká aj ukrajinská armáda ju využívajú na určité komunikačné funkcie, predstavuje takáto zraniteľnosť dôležitý bezpečnostný aspekt.

## Rýchla reakcia SpaceX

Po tom, čo Felber a Berndorfer informovali spoločnosť SpaceX o nájdení chyby predtým, než ju zverejnili, firma takmer okamžite vydala opravu, ktorá uzavrela túto medzeru. Výskumníci v univerzitnom blogu chválili reakciu spoločnosti slovami: „That’s not normal. Colleagues of ours have reported flaws to other companies and those flaws stayed open for months“, uviedol Berndorfer.

SpaceX následne pozvala výskumníkov na diskusiu s vlastnými inžiniermi, vyplatila im značnú finančnú odmenu v rámci bug bounty programu a poskytla im bezpečnostný hardvér a výskumný prístup.
