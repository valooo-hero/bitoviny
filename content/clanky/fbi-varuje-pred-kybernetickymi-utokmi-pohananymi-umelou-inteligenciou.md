---
title: FBI varuje pred kybernetickými útokmi poháňanými umelou inteligenciou
perex: Federálny úrad pre vyšetrovanie vyzýva na nasadenie automatizovaných obranných systémov, ktoré dokážu reagovať na rýchle hrozby využívajúce umelú inteligenciu.
sekcia: bezpecnost
tagy:
- AI
- cybersecurity
- FBI
- ARTEX
publikovane: '2026-12-07T14:40:13+00:00'
obrazok:
  src: /obrazky/fbi-varuje-pred-kybernetickymi-utokmi-pohananymi-umelou-inteligenciou.webp
  alt: 'Ilustrácia k článku: FBI varuje pred kybernetickými útokmi poháňanými umelou inteligenciou'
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
- nazov: 'BleepingComputer: FBI urges automated defenses against AI-powered cyberattacks'
  url: https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/
---

## Hrozba menom ARTEX

V nedávno vydanom verejnom oznámení úrad poukázal na framework ARTEX, čo je open-source nástroj na penetračné testovanie. Tento systém využíva autonómne agenty umelej inteligencie na vedenie kybernetických útokov s minimálnou nutnosťou ľudského zásahu. Podľa dostupných informácií stojí tento rámec za viacerými bezpečnostnými incidentmi vrátane útokov na dodávateľský reťazec ConnectWise Cloud Backup či únikov dát v juhokórejských finančných inštitúciách. Útočníci tieto metódy systematicky využívajú minimálne od októbra 2026.

Útoky dosahujú vysokú rýchlosť a sofistikovanosť, na čo musia správcovia sietí reagovať automatizovanou odozvou. Medzi hlavné varovné signály, takzvané indikátory kompromitácie, patria špecifické reťazce v HTTP hlavičkách. Útočníci môžu v prehliadači alebo nástrojoch zanechávať stopy ako „artex-auth-pentest“. FBI však upozorňuje, že tieto reťazce nemusia byť spoľahlivé, pretože ich páchatelia môžu po skončení prieskumnej fázy zmeniť. Autonómne agenty vedia navyše imitovať legitímne bezpečnostné skenery alebo využívať doménové meno napadnutej organizácie na zakrytie svojich stôp.

Medzi ďalšie podozrivé aktivity patrí náhly nárast sieťovej premávky, rýchle API požiadavky, overovacie testovanie, hádanie hesiel a pokusy o použitie nedávno objavených poverení. Útoky môžu kombinovať zdanlivo menšie nesprávne konfigurácie na získanie administrátorského prístupu. Organizácie by preto mali prioritne riešiť slabé miesta vedúce k citlivým dátam a kritickým systémom.

## Odporúčania pre obranu

Keďže útoky prebiehajú vysokým tempom, tradičné manuálne reakcie už nestačia. FBI preto nalieha na organizácie, aby implementovali automatizovanú obranu. Medzi kľúčové kroky patrí okamžité odvolanie kompromitovaných poverení a automatická izolácia postihnutých systémov. Úrad taktiež odporúča nahradiť dlhodobé strojové poverenia krátkodobými tokenmi s úzko vymedzenými oprávneniami.

Spoločnosti by mali zaviesť rýchle limity pre API požiadavky, monitorovať identitné logy pre nečakané poverenia, zmeny oprávnení či priradenie privilegovaných rolí, a zmenšiť počet služieb vystavených priamo do verejného internetu. V prípade interných nástrojov umelej inteligencie, ktoré pracujú s externým obsahom ako sú faktúry, e-maily či lístky podpory, úrad odporúča vyžadovať ľudské schválenie pred vykonaním akýchkoľvek citlivých operácií.

## Zoznam podozrivých adries

Súčasťou publikovaného materiálu je zoznam 102 IP adries, ktoré úrad spája s aktivitami umelej inteligencie zneužívanou na útoky. Zistenia obsahujú aj sieťové a behaviorálne vzorce, ktoré pomôžu pri forenznom vyšetrovaní. Organizácie, ktoré u seba zaznamenajú podozrivú aktivitu, by mali uchovať všetky záznamy a nahlásiť incident miestnym pobočkám FBI alebo Centru pre sťažnosti na internetovú kriminalitu.
