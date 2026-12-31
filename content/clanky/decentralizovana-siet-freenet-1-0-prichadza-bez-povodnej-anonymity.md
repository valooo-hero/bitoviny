---
title: Decentralizovaná sieť Freenet 1.0 prichádza bez pôvodnej anonymity
perex: Po dvadsiatich siedmich rokoch od začiatku vývoja bola vydaná stabilná verzia systému Freenet 1.0, ktorá prináša radikálnu zmenu v prístupe k súkromiu a real-time aplikáciám.
sekcia: slovensko-eu
tagy:
  - Freenet
  - Hyphanet
  - decentralizácia
  - anonymita
  - Rust
publikovane: 2026-12-31T10:46:29Z
obrazok:
  src: /obrazky/decentralizovana-siet-freenet-1-0-prichadza-bez-povodnej-anonymity.webp
  alt: "Ilustrácia k článku: Decentralizovaná sieť Freenet 1.0 prichádza bez pôvodnej anonymity"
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
  - nazov: "The Register: Freenet, a decentralized web alternative, goes 1.0 without flagship privacy guarantee"
    url: https://www.theregister.com/networks/2026/12/30/freenet-a-decentralized-web-alternative-goes-10-without-flagship-privacy-guarantee/5318588
---

Po dvadsiatich siedmich rokoch od začiatku vývoja bola na Vianoce oficiálne vydaná verzia Freenet 1.0. Ako uviedol portál The Register, táto udalosť prichádza po roku testovania naživo a pre používateľov znamená predovšetkým milník spätnej kompatibility. Freenet funguje ako alternatíva ku klasickému internetu, pričom ide o decentralizovanú peer-to-peer sieť, kde počítač každého používateľa slúži ako uzol prenosu prevádzky bez potreby tradičných webových serverov.

Nový systém sa však výrazne líši od pôvodnej vízie. Zakladateľ projektu Ian Clarke začal vývoj v roku 1999 na University of Edinburgh. Zakladatelia vydali v roku 2001 významný dokument, ktorý opisoval architektúru ako adaptívnu sieť umožňujúcu publikovanie, replikáciu a získavanie údajov so súčasnou ochranou anonymity autorov aj čitateľov. Kým pôvodná sieť sa sústredila na publikovanie a vyhľadávanie súborov, verzia 1.0 zameranie mení. Pôvodný javovský kód, ktorý sa stále udržiava a zachováva pôvodný dizajn zameraný na anonymitu, bol premenovaný na Hyphanet. Najnovšia verzia Hyphanetu 0.7.5 build 1507 vyšla v septembri a záujemcovia o silné súkromie by mali skôr zvážiť túto staršiu vetvu kódu.

Súčasná podoba Freenetu je kompletným prepísaním pôvodného softvéru v jazyku Rust, pričom vývojári tento krok realizovali od roku 2019. Projekt sa pôvodne volal Locutus a názov Freenet opätovne prijal v roku 2023. Zásadnou zmenou je, že verzia 1.0 neposkytuje vstavanú anonyzitu pre svojich používateľov. Podľa slov Iana Clarkea sú silné záruky anonymity spojené s výraznými obmedzeniami latencie a šírky pásma, čo prekáža real-time aplikáciám, ktoré nový systém podporuje. Okamžitá interakcia v aplikáciách, akými sú kolaboratívny softvér či skupinové chaty, totiž uľahčuje útočníkom analýzu časovania aktivít naprieč uzlami pomocou takzvanej „traffic correlation attack“.

## Aplikácie a adresár Atlas

Namiesto sieťovej anonymity presunul Freenet túto ochranu na aplikačnú vrstvu, čo umožňuje koexistenciu rôznych systémov ochrany a dáva používateľom slobodu výberu. Zatiaľ čo sieť smeruje požiadavky cez reťazce peerov, kde žiadny jednotlivý uzol nevidí celú cestu, explicitné záruky anonymity chýbajú. Spustenie vlastného uzla vyžaduje inštaláciu aplikácie, ktorá prepája stroj s ostatnými uzlami cez internet, pričom na jednoduché testovanie slúži napríklad chatovacia aplikácia River priamo v prehliadači bez nutnosti registrácie alebo inštalácie. Vydanie verzie 1.0 zároveň znamená, že sieť je pripravená na širšie využitie a vývojári môžu počítať so spätnou kompatibilitou.

V rámci tohto alternatívneho virtuálneho vesmíru už vznikol špeciálny adresár s názvom Atlas, ktorý obsahuje viac než 180 aplikácií a webových stránok. Ľudia doň doteraz nahrali rôzne chatovacie aplikácie, hry, blogovacie platformy či vyhľadávacie konzoly. Dokumentácia projektu vysvetľuje, že Freenet je v podstate globálnym decentralizovaným úložiskom kľúč-hodnota, kde kľúčmi sú WebAssembly kódy nazývané Kontrakty. Tieto kontrakty tvoria samotné aplikácie, zatiaľ čo lokálni delegáti uchovávajú používateľské tajomstvá vrátane privátnych kľúčov.
