---
title: TeamViewer varuje pred kritickou zraniteľnosťou a vyzýva na okamžitú aktualizácii
perex: Spoločnosť TeamViewer upozornila používateľov na reťazec zraniteľností CVE‑2026‑125690, ktorý umožňuje neautentifikovaným útočníkom vzdialené spustenie kódu, a žiada ich, aby ihneď nainštalovali najnovší bezpečnostný patch.
sekcia: bezpecnost
tagy:
- TeamViewer
- zraniteľnosť
- kybernetická bezpečnosť
publikovane: '2026-12-08T04:29:35+00:00'
obrazok:
  src: /obrazky/teamviewer-varuje-pred-kritickou-zranitelnostou-a-vyzyva-na-okamzitu-aktualizaci.webp
  alt: 'Ilustrácia k článku: TeamViewer varuje pred kritickou zraniteľnosťou a vyzýva na okamžitú aktualizácii'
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
- nazov: 'BleepingComputer: TeamViewer urges customers to patch max severity RCE chain'
  url: https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/
- nazov: 'The Register: Max-severity TeamViewer bug chain gives attackers RCE: patch now'
  url: https://www.theregister.com/security/2026/12/07/max-severity-teamviewer-bug-chain-gives-attackers-rce-patch-now/5315077
---

## Kritický reťazec zraniteľností
Spoločnosť TeamViewer, líder v oblasti vzdialeného prístupu, v pondelok 7. decembra 2026 vydala výstrahu o maximálnej závažnosti zraniteľnosti, evidovanou pod identifikátorom CVE‑2026‑125690. Ide o reťazec chýb, ktorý postihuje verzie **TeamViewer Remote**, **TeamViewer Tensor** aj **TeamViewer ONE** a umožňuje neautentifikovaným útočníkom spustiť kód na napadnutých zariadeniach bez akýchkoľvek interakcií používateľa. Podľa oznámenia neexistuje žiadny verejne dostupný proof‑of‑concept a tím nemá dôkazy o tom, že by bola zraniteľnosť zneužitá v reálnom svete.

## Opatrenia TeamVieweru
TeamViewer uviedol, že technické detaily o chybe zatiaľ neodhalí, aby znížil riziko zneužitia pred tým, než používatelia stihnú aktualizovať svoje inštalácie. Spoločnosť však implementovala **server‑side ochranné opatrenie**, ktoré obmedzuje pripojenia na zariadenia s postihnutou verziou len na partnerov, s ktorými už predtým komunikovali. Toto opatrenie nenahrádza samotnú aktualizáciu, ale má za cieľ znížiť pravdepodobnosť útoku do času, kým bude nainštalovaný bezpečnostný patch.

> "A critical vulnerability chain in TeamViewer clients, reported through our bug bounty program, has been fixed," uviedol tím TeamViewer.

Okrem toho TeamViewer dôrazne odporúča **okamžite aktualizovať na najnovšiu verziu** a v prípade, že aktualizáciu nie je možné nasadiť okamžite, dočasne zastaviť všetky aplikácie TeamViewer a služby. V správe sa tiež uvádza, že produkty **TeamViewer DEX, Frontline a Engage** nie sú touto zraniteľnosťou postihnuté.

## Vplyv a širší kontext
Zraniteľnosť získala maximálne skóre **10/10** v CVSS, čo ju radí medzi najkritickejšie. V správe The Register sa upozorňuje, že v posledných rokoch sa čas medzi vydaním opravy a prvými útokmi skracuje, pričom útočníci čoraz častejšie využívajú AI na reverzný inžiniering záplat a automatizované rámce ako **ARTEX** na rýchle nasadenie exploitov. Tieto trendy zvyšujú tlak na organizácie, aby **povolili automatické aktualizácie**, čím sa zabezpečí, že bezpečnostné opravy dorazia čo najrýchlejšie.

## Ako postupovať
Najdôležitejšie je:
1. Skontrolovať verziu TeamVieweru a **ihneď nainštalovať najnovší update** dostupný na oficiálnych stránkach.
2. Ak aktualizácia nie je možná, **dočasne vypnúť všetky TeamViewer služby** a čakať na opravu.
3. Povoliť **automatické aktualizácie**, aby sa v budúcnosti predišlo podobným rizikám.
4. Overiť, že nie sú použité produkty DEX, Frontline alebo Engage, ktoré nie sú touto chybou ovplyvnené.

Vzhľadom na historické zneužitie TeamVieweru ransomware gangmi a predchádzajúce incidenty, vrátane úniku z roku 2016 a ruskej štátom podporovanej hackerskej skupiny Midnight Blizzard, je rýchle nasadenie opravy kľúčové pre ochranu firemných i osobných zariadení.
