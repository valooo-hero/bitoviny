---
title: Cloudflare reaguje na hrozby a urýchľuje prechod na kvantovo odolné šifrovanie
perex: Spoločnosť Cloudflare posúva termín plného prechodu na nové certifikáty odolné voči kvantovým počítačom na rok 2027. Reaguje tak na obavy spojené s vývojom umelej inteligencie.
sekcia: bezpecnost
tagy:
- Cloudflare
- kvantova kryptografia
- bezpecnost
- TLS
- NSA
publikovane: '2026-12-04T13:59:41+00:00'
obrazok:
  src: /obrazky/cloudflare-reaguje-na-hrozby-a-urychluje-prechod-na-kvantovo-odolne-sifrovanie.webp
  alt: 'Ilustrácia k článku: Cloudflare reaguje na hrozby a urýchľuje prechod na kvantovo odolné šifrovanie'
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
- nazov: 'Tom''s Hardware: Cloudflare accelerates full shift to post-quantum encryption amid AI-driven cracking fears — TLS certificates to be replaced with quantum-safe Merkle Tree Certificates in 2027'
  url: https://www.tomshardware.com/tech-industry/cyber-security/cloudflare-accelerates-full-shift-to-post-quantum-encryption-amid-ai-driven-cracking-fears-tls-certificates-to-be-replaced-with-quantum-safe-merkle-tree-certificates-in-2027
- nazov: 'Ars Technica: The NSA''s six steps to prepare for post-quantum cryptography'
  url: https://arstechnica.com/gadgets/2026/12/the-nsas-six-steps-to-prepare-for-post-quantum-cryptography/
---

Spoločnosť Cloudflare sa rozhodla výrazne urýchliť prechod na postkvantovú kryptografiu (PQC). Ako uviedol portál Tom's Hardware, pôvodné plány počítali s dokončením druhej fázy prechodu okolo roku 2029, no nový termín je stanovený už na rok 2027. Dôvodom sú obavy z rýchleho vývoja umelej inteligencie a odporúčania americkej Národnej bezpečnostnej agentúry (NSA). Nedávne výskumy spoločnosti Anthropic, o ktorých sa šírili fámy, že dokazujú prelomenie bežne používanej RSA encyptácie sa síce ukázali ako falošný poplach, no jasne ilustrovali potrebu prechodu na postkvantovú kryptografiu odolnú voči budúcim kvantovým počítačom.

## Prechod na certifikáty typu Merkle Tree

Súčasťou bezpečného pripojenia cez protokol TLS je nielen samotné šifrovanie dát, ale aj výmena kľúčov a overenie totožnosti servera pomocou digitálnych certifikátov, ktoré používatelia poznajú pod ikonou visiaceho zámku v prehliadači. Ak tento proces prebehne úspešne, zariadenia začnú so samotnou komunikáciou. Overenie totožnosti je pritom rovnako dôležité ako samotné šifrovanie, keďže zabraňuje podvodným webom presvedčiť prehliadač, že používateľ komunikuje napríklad so svojou bankou. Cloudflare už síce štandardne využíva postkvantové šifrovanie pre prenášané dáta, avšak samotná výmena certifikátov a overovanie totožnosti servera prebiehali starým spôsobom kvôli spätnej kompatibilite.

Nové riešenie prinesie takzvané certifikáty Merkle Tree (MTC). Súčasné využitie postkvantových algoritmov pri klasických TLS výmenách vyžaduje výmenu približne 15 kilobajtov dát, čo prináša dodatočnú latenciu a zaťažuje sieťové pripojenia. Nové certifikáty MTC majú túto výmenu spraviť nielen bezpečnejšou, ale aj menšou, vďaka čomu by malo byť kompletné postkvantové pripojenie rovnako rýchle alebo dokonca rýchlejšie ako doterajšie protokoly.

## Súvislosti a odporúčania NSA

Tento krok prichádza v čase, keď NSA vydala memorandum s názvom Immediate Actions to Push Toward Post-Quantum. Úrad v ňom naliehavo vyzýva prevádzkovateľov národných bezpečnostných systémov k okamžitej akcii a predkladá šesť usmernení na prípravu na postkvantovú éru v súlade s exekutívnym príkazom 14412.

Prvým krokom podľa pokynov NSA je vytvorenie podrobného inventára systémov, ktoré používajú zraniteľné kryptografické algoritmy vyžadujúce aktualizáciu. Organizácie by mali následne identifikovať a zabezpečiť systémy závislé od protokolov TLS, IPsec, SSH, infraštruktúry verejných kľúčov PKI, sietí Wi-Fi, poverení či podpisu kódu. Druhým dôležitým krokom sú aktualizácie TLS serverov a nástrojov na vyrovnávanie záťaže, ktoré ponúkajú rýchle a málo rušivé riešenia. Zariadenia by mali prejsť na protokol TLS 1.3 s povolenými PQC nastaveniami, kde je to možné.

## Pripravenosť firiem a ďalší vývoj

Podľa údajov Cloudflare bolo približne 73 % ľudských pripojení cez prehliadače už pred týmto oznámením chránených postkvantovým šifrovaním prenášaných dát. Zostávajúcich 27 % však stále môže predstavovať milióny zariadení. Spotrebiteľský softvér síce nové štandardy prijíma oveľa skôr, no podnikové prostredie v mimoriadne konzervatívnych odvetviach ako letectvo, zdravotníctvo či priemyselné riadenie reaguje oveľa pomalšie. Na druhej strane spektra bankový sektor prechod na nové štandardy zvažoval už predtým a teraz sa snaží svoje kroky ešte viac urýchliť. Súčasné štatistiky pritom ukazujú, že iba 18 % pôvodných serverov aktuálne podporuje PQC.
