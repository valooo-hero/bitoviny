---
title: Microsoft varuje pred problémami so systémom Windows 11 bez čipu TPM
perex: Používatelia systému Windows 11 hlásia zamŕzanie a vysoké zaťaženie procesora po nainštalovaní novembrových aktualizácií na zariadeniach bez čipu TPM.
sekcia: bezpecnost
tagy:
- Microsoft
- Windows 11
- TPM 2.0
- bezpečnosť
publikovane: '2026-12-16T04:43:02+00:00'
obrazok:
  src: /obrazky/microsoft-varuje-pred-problemami-so-systemom-windows-11-bez-cipu-tpm.webp
  alt: 'Ilustrácia k článku: Microsoft varuje pred problémami so systémom Windows 11 bez čipu TPM'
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
- nazov: 'BleepingComputer: Microsoft warns of freezes, performance issues on PCs without TPM'
  url: https://www.bleepingcomputer.com/news/microsoft/microsoft-warns-of-performance-issues-after-november-windows-updates/
- nazov: 'The Register: Windows 11 throws a TPM tantrum after November update'
  url: https://www.theregister.com/os-platforms/2026/12/15/windows-11-throws-a-tpm-tantrum-after-november-update/5316678
---

Spoločnosť Microsoft vydala varovanie pre používateľov, ktorých zariadenia neobsahujú čip Trusted Platform Module, známy ako TPM 2.0. Po inštalácii novembrových bezpečnostných aktualizácií sa na takýchto počítačoch môžu objaviť problémy s výkonom, pomalé spúšťanie a zamŕzanie celého systému.

## Problémy s výkonom a chybové hlásenia

Podľa informácií, ktoré zverejnil portál BleepingComputer, sa ťažkosti prejavujú najmä v prostrediach virtuálnej desktopovej infraštruktúry, kde zariadenia bez TPM trpia vysokým vyťažením procesora a oneskorením pri prihlasovaní. Portál The Register doplnil, že Správca úloh môže ukazovať vysoké využitie procesora procesom svchost.exe, pričom pozadie služieb vykazuje nezrovnalosti. V prehliadači udalostí sa zase objavujú opakujúce sa zlyhania úlohy KeyPreGenTask s chybovými kódmi 0x80090010 alebo 0x80090030.

Tieto komplikácie sa týkajú zariadení úplne bez fyzického čipu, ako aj niektorých konfigurácií virtuálneho čipu od tretích strán, hoci Microsoft zatiaľ presne nešpecifikoval, ktoré konkrétne tretie strany sú zasiahnuté. Systém Windows 11 pritom vyžaduje TPM 2.0 ako povinnú požiadavku už od júna 2021, keď výrobca deklaroval, že tento prvok zvyšuje odolnosť voči útokom a manipuláciám. Pred dvoma rokmi spoločnosť opätovne zdôraznila, že prítomnosť tohto hardvéru je pre budúcnosť platformy nepriepustným štandardom, hoci používatelia v minulosti vytvorili rôzne nástroje, skripty a techniky, aby túto požiadavku obišli a nainštalovali systém na starší hardvér.

## Odporúčané riešenia a dočasné opravy

Kým spoločnosť situáciu ďalej prešetruje a hľadá hlbšiu príčinu, postihnutým používateľom odporúča zapnúť TPM 2.0 priamo v nastaveniach zariadenia, ak to hardvér podporuje. Pre administrátorov, ktorí nemôžu čip aktivovať okamžite, pripravila dočasnú nápravu prostredníctvom funkcie Known Issue Rollback, čo je špeciálna funkcia Windows na vrátenie aktualizácií dodaných cez Windows Update.

Správcovia IT musia stiahnuť a nastaviť príslušnú politiku skupín pre konkrétnu verziu systému a nastaviť ju ako zakázanú. Podporované sú rôzne zostavy vrátane verzií pre Windows 11 a Windows Server 2025. Na uplatnenie tejto politiky je nutné zariadenie reštartovať. Ak bolo na zariadení nainštalované takzvané hotpatch predelenie, je nutné ho najprv odinštalovať a nahradiť štandardnou kumulatívnou aktualizáciou systému Windows, aby bolo možné opravu aplikovať. Podrobné pokyny pre nasadenie sú dostupné na oficiálnych stránkach podpory Microsoftu.

Tento technický incident pripomína, že obídenie oficiálnych hardvérových požiadaviek môže viesť k nestabilite pri dlhodobom používaní operačného systému a prijímaní ďalších záplat. Okrem toho Microsoft v rovnakom období čelil hláseniam o zlyhaniach inštalácie decembrových bezpečnostných aktualizácií, ktoré súviseli s predchádzajúcimi balíkmi vydanými od októbra.
