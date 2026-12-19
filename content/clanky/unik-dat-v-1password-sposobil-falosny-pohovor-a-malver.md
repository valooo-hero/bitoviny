---
title: Únik dát v 1Password spôsobil falošný pohovor a malvér
perex: Populárny správca hesiel 1Password zverejnil podrobnosti o novembrovom bezpečnostnom incidente, kde útočníci získali časť zákazníckych údajov cez infikovaný počítač vývojára.
sekcia: bezpecnost
tagy:
- 1Password
- bezpecnost
- data breach
- malware
- phishing
publikovane: '2026-12-19T04:29:34+00:00'
obrazok:
  src: /obrazky/unik-dat-v-1password-sposobil-falosny-pohovor-a-malver.webp
  alt: 'Ilustrácia k článku: Únik dát v 1Password spôsobil falošný pohovor a malvér'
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
- nazov: 'BleepingComputer: 1Password links November security breach to fake job interview'
  url: https://www.bleepingcomputer.com/news/security/1password-links-november-security-breach-to-fake-job-interview/
- nazov: 'The Register: 1Password to ditch corporate Linux devices after bogus job interview led to breach'
  url: https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662
---

## Priebeh infiltrácie cez falošnú ponuku

Spoločnosť 1Password zverejnila výsledky hĺbkovej analýzy incidentu, ktorý v závere novembra viedol k narušeniu jej systémov. Celý útok sa začal začiatkom novembra, keď sa na vývojára tejto firmy obrátil falošný náborár prostredníctvom sociálnej siete LinkedIn. Útočník ponúkal pozíciu backendového inžiniera v známej európskej fintechovej spoločnosti. Vývojár súhlasil s účasťou v procese a absolvovaním technickej výzvy na písanie kódu.

Dňa 14. novembra si vývojár stiahol repozitár do svojho osobného počítača, aby splnil zadanú úlohu. Súčasťou tohto sťahovania bol aj skrytý škodlivý kód útočníkov. Hoci k samotnej infekcii došlo na osobnom zariadení, vyšetrovanie ukázalo, že útočníci využili existujúce pripojenie cez protokol SSH na prienik do pracovného linuxového zariadenia daného vývojára. Toto firemné zariadenie malo nasadené iba čiastočné bezpečnostné nástroje.

## Zneužitie prístupov a produkčného prostredia

V ďalšej fáze útočníci odcudzili autentifikačný token GitHub CLI pre internú organizáciu firmy 1Password. Následne s ním začali 17. novembra sťahovať súkromné repozitáre zdrojového kódu vrátane tajných kľúčov. Útočníci upravili pravidlá pre značky a presadili vlastný kód do produkčného prostredia, kde bol aktívny celkovo 24 minút, kým tímy spoločnosti zasiahli a službu vrátili do pôvodného stavu.

Škodlivý kód upravil cestu API, pridal export databázy a zapisoval riadky databázy priamo do úložiska pre súbory zákazníkov. Týmto spôsobom páchatelia získali mená zákazníkov, e‑mailové adresy, identifikačné údaje účtov, parametre protokolu Secure Remote Password a rôzne tokeny určené na obnovu účtov či pozvánky. Spoločnosť potvrdila, že uniknuté záznamy pochádzajú výhradne z amerického prostredia 1Password.com, pričom kanadská a európska infraštruktúra zostali nedotknuté.

## Ochrana trezorov a reakcia spoločnosti

Zástupcovia 1Password zdôraznili, že šifrované používateľské trezory zostali v úplnom bezpečí a útočníci k nim nezískali prístup. Vďaka architektúre s nulovou znalosťou si používatelia šifrujú obsah trezorov lokálne na svojich zariadeniach a spoločnosť nedisponuje kľúčmi na ich dešifrovanie. Samotné uniknuté údaje navyše nestačia na prevzatie cudzieho účtu. Firma však upozorňuje, že dáta môžu podvodníci zneužiť na cielené phishingové kampane.

V reakcii na incident 1Password plánuje vyradiť linuxové počítače zo svojej internej flotily zariadení. Predtým, ako k tomu dôjde, musia všetky linuxové stroje povinne využívať kompletný balík bezpečnostných nástrojov. Prichádzajúce vzdialené pripojenia na firemné zariadenia sú technicky zablokované, sprísnili sa kontroly uvoľňovania kódu a dĺžka potvrdzovacích kódov pre obnovu bola zvýšená zo šiestich číslic na desať alfanumerických znakov. Na overenie účinnosti nápravných opatrení bola dodatočne prizvaná bezpečnostná firma CrowdStrike.
