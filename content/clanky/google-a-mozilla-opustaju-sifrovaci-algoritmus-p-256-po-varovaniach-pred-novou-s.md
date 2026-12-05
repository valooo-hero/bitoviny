---
title: Google a Mozilla opúšťajú šifrovací algoritmus P-256 po varovaniach pred novou slabinou
perex: Prehliadač Chrome prestane v marci 2027 uznávať certifikáty podpísané kľúčmi P-256. K vyradeniu široko používaného algoritmu sa pridáva aj Mozilla po správach o pokroku v kryptoanalýze.
sekcia: bezpecnost
tagy:
  - Google
  - Mozilla
  - kryptografia
  - bezpecnost
publikovane: 2026-12-05T21:29:12Z
obrazok:
  src: /obrazky/google-a-mozilla-opustaju-sifrovaci-algoritmus-p-256-po-varovaniach-pred-novou-s.webp
  alt: "Ilustrácia k článku: Google a Mozilla opúšťajú šifrovací algoritmus P-256 po varovaniach pred novou slabinou"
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
  - nazov: "The Register: Google, Mozilla kicking out P-256 in wake of mystery cryptographic algo weakness"
    url: https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707
  - nazov: "BleepingComputer: Google Chrome to block ECDSA P-256 CA certs amid cryptography warnings"
    url: https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/
  - nazov: "Ars Technica: Chrome will stop trusting popular HTTPS certificates in March"
    url: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/
---

Spoločnosti Google a Mozilla oznámili zásadný odklon od jedného z najrozšírenejších kryptografických algoritmov na internete, známeho ako ECDSA P-256 (alebo secp256r1). Algoritmus založený na kryptografii eliptických kriviek sa dlhé roky stará o zabezpečenie digitálnych podpisov a overovanie totožnosti webových stránok. Výrazná zmena prichádza v čase špekulácií o doteraz nezverejnenom matematickom objave, na, ktorý bezpečnostné zložky upozornili laboratóriá umelej inteligencie.

## Google stanovil nekompromisný marcový termín

Ako uviedol portál BleepingComputer, Google plánuje od 15. marca 2027 v prehliadači Chrome úplne prestať dôverovať certifikačným reťazcom, ktoré obsahujú koreňové alebo sprostredkovateľské kľúče certifikačných autorít využívajúce P-256. Ak používateľ po tomto dátume navštívi stránku s takýmto certifikátom, prehliadač mu zobrazí celoobrazovkové bezpečnostné varovanie.

Podľa odhadov, ktoré citoval portál Ars Technica, bolo ešte v novembri 2026 približne 27,5 percenta novo vydaných TLS certifikátov priamo podpísaných kľúčmi P-256. Medzi subjekty, ktorých certifikačné reťazce tento algoritmus využívajú, patria napríklad servery spoločností Google, Cloudflare, OpenAI, Anthropic či americkej FBI.

Google preto odporúča certifikačným autoritám a prevádzkovateľom webov prejsť na štandardy vyhovujúce špecifikácii CNSA 1.0, čo zahŕňa prechod na silnejšie varianty ako P-384 alebo RSA-3072. Prevádzkovateľom zároveň radí nasadiť hybridné mechanizmy výmeny kľúčov kombinujúce klasickú a postkvantovú kryptografiu, konkrétne schému X25519MLKEM768. Do budúcna chce Google podporovať takzvané Merkle Tree Certifikáty.

## Tajomný objav spojený s umelou inteligenciou

Krokom technologických gigantov predchádzalo vyhlásenie americkej Národnej bezpečnostnej agentúry (NSA) a ďalších vládnych zložiek, ktoré vyzvali prevádzkovateľov systémov národnej bezpečnosti na zrýchlenie prechodu k postkvantovej kryptografii. Agentúry uviedli, že firmy vyvíjajúce umelú inteligenciu nahlásili nový pokrok v kryptoanalýze, no odmietli konkretizovať, o aké algoritmy presne ide.

Britské Národné centrum kybernetickej bezpečnosti (NCSC) prostredníctvom svojho technického riaditeľa Ollieho Whitehousa potvrdilo, že informácie dostalo utajovanou cestou z USA a podľa jeho slov zatiaľ nehrozí bezprostredné riziko zneužitia bežnými kyberzločincami. Známy kryptograf Bruce Schneier však neskôr uviedol, že podľa jeho dôveryhodného zdroja bol prelomený práve algoritmus ECC P-256, hoci upozornil, že v kryptografickej komunite sa pojem prelomenie môže interpretovať rôzne.

## Mozilla volí opatrnejší prístup

Mozilla síce nestanovila pevný dátum odstrihnutia webových certifikátov ako Google, no urýchľuje nasadzovanie postkvantových mechanizmov vo Firefoxe. Inžinieri Mozilly Dennis Jackson a John Schanck uviedli, že ich tím predpokladá, že „najmenej jeden široko nasadený asymetrický kryptosystém by mohol byť v dosahu dobre vybavených štátnych aktérov“.

Mozilla sa snaží nahradiť P-256 najmä pri výmene kľúčov v protokole TLS a zvažuje, či zdroje investuje do dočasných silnejších klasických algoritmov, alebo rovno prejde na plnú postkvantovú ochranu. Správcom odporúča podporu automatizovaného protokolu ACME. Pre správcov webov a IT infraštruktúry z týchto oznámení vyplýva nutnosť okamžite skontrolovať používané TLS certifikáty a zabezpečiť ich obnovu u autorít ešte pred marcom 2027.
