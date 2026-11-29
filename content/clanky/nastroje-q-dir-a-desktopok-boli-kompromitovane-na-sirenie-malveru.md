---
title: Nástroje Q-Dir a DesktopOK boli kompromitované na šírenie malvéru
perex: Pozmenené inštalátory nástrojov Q-Dir a DesktopOK šírili malvér pre vzdialený prístup. Podľa AhnLab boli ohrozené aj aktualizácie už nainštalovaných nástrojov.
sekcia: bezpecnost
tagy:
- Q-Dir
- DesktopOK
- SoftwareOK
- Python RAT
- AhnLab ASEC
publikovane: '2026-11-29T08:21:52Z'
obrazok:
  src: /obrazky/nastroje-q-dir-a-desktopok-boli-kompromitovane-na-sirenie-malveru.webp
  alt: Počítač so symbolickým varovaním pri aktualizácii softvéru.
  popisok: Ilustračný obrázok. Počítač so symbolickým varovaním pri aktualizácii softvéru.
  kredit: Bitoviny / OpenAI ImageGen
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
  schvalil: sefredaktor
zdroje:
- nazov: 'BleepingComputer: Q-Dir and DesktopOK Windows utilities compromised to push Python RAT'
  url: https://www.bleepingcomputer.com/news/security/q-dir-and-desktopok-windows-utilities-compromised-to-push-python-rat/
- nazov: 'AhnLab ASEC: Tampering with Q-Dir and DesktopOK Installation Files'
  url: https://asec.ahnlab.com/en/96827/
---

Bezpečnostní experti odhalili závažný bezpečnostný incident, ktorý zasiahol populárne utility určené pre operačný systém Windows. Podľa zistení spoločnosti AhnLab ASEC boli inštalačné súbory a aktualizácie nástrojov Q-Dir a DesktopOK neoprávnene pozmenené. Útočníci takýmto spôsobom dokázali ohroziť používateľov, ktorí si softvér sťahovali priamo z oficiálnych zdrojov, konkrétne z internetovej stránky SoftwareOK. Ide o sofistikovaný útok na dodávateľský reťazec softvéru, ktorý sa spolieha na dôveru používateľov v overené a dlhodobo používané nástroje.

## Kompromitácia oficiálnych inštalátorov

Analýza, ktorú zverejnila spoločnosť AhnLab ASEC, ukázala, že na oficiálnom webe projektu sa objavili pozmenené inštalátory. Ohrozené boli priame sťahovania inštalátorov, ako aj proces aktualizácie už existujúcich inštalácií v počítačoch používateľov. Softvér, ktorý si ľudia bežne inštalujú na efektívnu správu súborov alebo organizáciu pracovnej plochy, sa tak stal neúmyselným nosičom škodlivého kódu. Bezpečnostní analytici v tejto súvislosti jednoznačne potvrdili, že upravené inštalátory viedli k nasadeniu nebezpečného nástroja typu RAT, ktorý bol napísaný v populárnom programovacom jazyku Python.

Po úspešnom spustení kompromitovaného inštalátora sa do operačného systému dostal vzdialený prístupový trójsky kôň, označovaný ako Python RAT. Tento typ malvéru poskytuje útočníkom veľmi široké možnosti kontroly nad napadnutým počítačom. Umožňuje vzdialený prístup, sledovanie používateľskej aktivity a potenciálne krádeže citlivých údajov či prihlasovacích údajov. Keďže škodlivý kód prichádzal prostredníctvom inštalátorov, ktoré pôsobili úplne dôveryhodne a pochádzali z legitímnych zdrojov, bežný používateľ si hrozbu nemusel vôbec všimnúť. Útočníci tak využili dôveru v overenú platformu SoftwareOK na šírenie škodlivého softvéru.

## Odporúčania pre postihnutých používateľov

Výskumníci z AhnLab ASEC dôrazne odporúčajú všade tam, kde v poslednom období prebehla inštalácia alebo automatická či manuálna aktualizácia dotknutých utilít Q-Dir a DesktopOK, vykonať dôkladnú a okamžitú kontrolu celého systému. Používatelia by si mali dôsledne overiť kontrolné súčty sťahovaných súborov a preveriť svoje zariadenia pomocou spoľahlivého bezpečnostného softvéru. Odborníci pripomínajú, že opatrnosť je na mieste aj pri overovaní integritných znakov softvéru pred jeho samotným spustením v produkčnom prostredí.
