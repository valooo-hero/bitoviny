---
title: Cloudflare v Belgicku vypne službu DNS 1.1.1.1. Nechce robiť policajta pre vysielateľov
perex: Poskytovateľ internetovej infraštruktúry Cloudflare od januára 2027 prestane v Belgicku prevádzkovať svoj verejný DNS resolver 1.1.1.1. Reaguje tým na súdny príkaz, ktorý pod hrozbou vysokej pokuty nariaďuje blokovanie pirátskych webov.
sekcia: slovensko-eu
tagy:
  - Cloudflare
  - DNS
  - Belgicko
  - autorské práva
publikovane: 2026-12-11T12:16:09Z
obrazok:
  src: /obrazky/cloudflare-v-belgicku-vypne-sluzbu-dns-1-1-1-1-nechce-robit-policajta-pre-vysiel.webp
  alt: "Ilustrácia k článku: Cloudflare v Belgicku vypne službu DNS 1.1.1.1. Nechce robiť policajta pre vysielateľov"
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
  - nazov: "The Register: Cloudflare to ditch Belgian DNS service rather than play copyright cop"
    url: https://www.theregister.com/networks/2026/12/10/cloudflare-to-ditch-belgian-dns-service-rather-than-play-copyright-cop/5315913
  - nazov: "Tom's Hardware: Cloudflare set to remove 1.1.1.1 DNS resolver from Belgium following complaints from soccer streaming firms"
    url: https://www.tomshardware.com/networking/cloudflare-set-to-remove-1-1-1-1-dns-resolver-from-belgium-following-complaints-from-soccer-streaming-firms-threat-of-daily-100-000-eur-fine-results-in-devices-suddenly-not-working-and-further-internet-balkanization
---

Spoločnosť Cloudflare oznámila, že od 2. januára 2027 ukončí prevádzku svojho verejného DNS resolvera 1.1.1.1 na území Belgicka. Reaguje tak na rozhodnutie súdu, ktorý jej nariadil filtrovať prístup k webom porušujúcim autorské práva. Prevádzkovateľ infraštruktúry sa síce odvolal, konanie sa však neuskutoční včas, aby zabránilo uloženiu sankcií. Cloudflare preto radšej službu stiahne, než by platil pokutu 100 000 eur za každý deň neuposlúchnutia príkazu.

## Pokuta stotisíc eur denne a jednostranný rozkaz

Koreňom sporu je súdny príkaz Obchodného súdu v Bruseli z marca 2025. Ten vydal nariadenie na žiadosť držiteľov vysielacích práv na športové prenosy, spoločností DAZN a The 12th Player, ktoré sa usilujú obmedziť neoprávnený prístup k svojmu obsahu. Ako upozornil portál Tom's Hardware, rozhodnutie padlo formou takzvaného ex parte konania, kde súd vypočul iba sťažovateľov a rozhodol bez predchádzajúcej konzultácie so žalovanou stranou.

Firma nariadenie napadla, no pred hrozbou likvidačných denných sankcií sa rozhodla pre ústup z belgického trhu. Vytvorenie špecifických zoznamov blokovaných stránok pre konkrétnu krajinu označil Cloudflare za technicky zložité, nákladné a problematické pre službu, ktorá je od základu navrhnutá ako verejná a nefiltrovaná.

## Zasiahnuté budú aj inštitúcie Európskej únie

Vypnutie resolvera 1.1.1.1 sa dotkne každého používateľa, ktorého systém geolokačne zaradí do Belgicka. Používatelia náhle stratia možnosť prekladať doménové adresy na IP adresy, pričom zariadenia zostanú bez pripojenia k webom. Služba totiž nezaznamenáva používateľské dáta, takže Cloudflare nemá možnosť zákazníkov na výpadok vopred upozorniť.

Podľa interných štatistík Cloudflare túto službu v Belgicku bežne využívajú nielen domáci používatelia všetkých kľúčových operátorov, ale aj nemocnice, univerzity, železnice, energetické podniky, banky a inštitúcie Európskej únie. „V dlhodobom horizonte vytláčanie spoľahlivých a bezpečných DNS resolverov z trhu poškodzuje používateľov internetu, pričom v boji proti pirátstvu nič podstatné nerieši,“ uviedli viceprezidenti Cloudflare Patrick Nemeroff a Steve Goldsmith.

## Rôzne reakcie veľkých hráčov

Belgický príkaz na blokovanie sa netýka iba Cloudflare. Rovnakej požiadavke čelia aj spoločnosti Google a Cisco. Google sa rozhodol príkazu podriadiť a sporné domény v rámci služby Google Public DNS blokuje, vďaka čomu zostáva v Belgicku dostupný. Cisco naopak svoju službu OpenDNS z krajiny stiahlo, neskôr ju vrátilo a v septembri súdu naznačilo, že zrejme opäť odíde.

Zástupcovia organizácie Electronic Frontier Foundation (EFF) označili nútené stiahnutie Cloudflare za nešťastný krok pre používateľov. Podľa riaditeľa EFF Mitcha Stoltza snaha premeniť infraštruktúrne služby na „autorskú políciu“ ohrozuje stabilitu a bezpečnosť celej siete.

## Tlak na internetovú infraštruktúru v celej Európe

Prípad v Belgicku nie je ojedinelý. Tlak športových vysielateľov a držiteľov práv na základné stavebné prvky internetu silnie naprieč celou Európou. Švajčiarska bezplatná služba Quad9 v novembri ukončila prevádzku vo Francúzsku po požiadavkách spoločnosti BeIN, hoci v Nemecku podobný spor na odvolacom súde vyhrala. V Portugalsku OpenDNS skončilo už v roku 2024. Cloudflare zároveň bojuje proti talianskemu systému Piracy Shield, ktorý vyžaduje blokovanie do 30 minút, a v Španielsku musel ProtonVPN na žiadosť LaLigy riešiť požiadavku na zablokovanie 217 080 stránok s lehotou iba 14 minút.
