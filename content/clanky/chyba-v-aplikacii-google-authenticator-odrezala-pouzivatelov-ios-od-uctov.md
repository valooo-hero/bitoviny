---
title: Chyba v aplikácii Google Authenticator odrezala používateľov iOS od účtov
perex: Nová aktualizácia aplikácie Google Authenticator spôsobovala okamžité pádanie na zariadeniach s operačným systémom iOS 27. Spoločnosť Google už problém odstránila.
sekcia: softver
tagy:
  - Google
  - iOS
  - bezpečnosť
  - aplikácie
publikovane: 2026-12-02T08:28:47Z
obrazok:
  src: /obrazky/chyba-v-aplikacii-google-authenticator-odrezala-pouzivatelov-ios-od-uctov.webp
  alt: "Ilustrácia k článku: Chyba v aplikácii Google Authenticator odrezala používateľov iOS od účtov"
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
  - nazov: "BleepingComputer: New Google Authenticator update locks iOS 27 users out of accounts"
    url: https://www.bleepingcomputer.com/news/security/google-authenticator-app-crashes-on-ios-blocks-access-to-2fa-codes/
  - nazov: "TechCrunch: Google fixes Authenticator bug that locked iPhone users out of their accounts"
    url: https://techcrunch.com/2026/12/01/google-fixes-authenticator-bug-that-locked-iphone-users-out-of-their-accounts/
  - nazov: "9to5Mac: If you use Google Authenticator on iPhone or iPad, skip the latest update [U: Fixed]"
    url: https://9to5mac.com/2026/11/30/if-you-use-google-authenticator-on-iphone-or-ipad-skip-the-latest-update/
---

Nová aktualizácia aplikácie Google Authenticator s označením 5.2.2 spôsobila vážne problémy používateľom iPhonov a iPadov. Aplikácia po spustení okamžite zlyhala a vypla sa, pričom na obrazovke krátko zobrazila svoje logo a následne spadla späť na domovskú obrazovku. To mnohým používateľom znemožnilo prístup k dvojfaktorovým overovacím kódom (2FA). Bez týchto kódov sa dotknuté osoby nemohli prihlásiť do svojich online účtov, bankových služieb či pracovných aplikácií.

## Problémy s iOS 27 a reakcie používateľov

Podľa zistení portálu BleepingComputer a správ z komunitných fór sa chyba týkala zariadení s operačným systémom iOS 27, vrátane verzií iOS 27.0, iOS 27.0.1, iOS 27.1.1, iOS 27.2.1 či beta verzií iOS 27.3. Portál 9to5Mac potvrdil problémy aj na zariadení iPhone 17 Pro Max a používatelia hlásili ťažkosti tiež na tabletoch iPad Pro a M4 iPad Air. Bežné pokusy o nápravu, ako reštartovanie zariadenia, spustenie v offline režime alebo opätovná inštalácia, nefungovali. Na podporných fórach Googlu sa s týmto problémom ozvalo viac ako 300 používateľov, ktorí upozorňovali na vážne komplikácie v podnikaní aj pri prístupe k vládnym službám.

Jeden z podnikateľov v podpore napísal, že už nemá prístup k dôležitým firemným účtom a serverom, čo vážne ovplyvňuje jeho podnikanie. Ďalší používateľ poznamenal, že ľudia sa na aplikáciu spoliehajú pri 2FA pre banky, vládne služby a pracovné účty, pričom mnohí z nich ostali zablokovaní. Analýza jedného zo zlyhaní naznačovala možný problém kompatibility s požiadavkami životného cyklu UIScene od Apple, hoci Google oficiálnu príčinu nepotvrdil. Situácia bola kritická najmä pre tých, ktorí ukladali kódy lokálne namiesto synchronizácie. Jeden z používateľov uviedol, že stratil prístup k približne 50 nesynchronizovaným kódom. Odborníci a používatelia varovali, že vymazanie aplikácie mohlo viesť k trvalej strate lokálne uložených a nesynchronizovaných overovacích kódov. Analytické dáta spoločnosti Telemetrydeck pritom ukazujú, že iOS 27 je v súčasnosti najpoužívanejšou verziou tohto systému a tvorí zhruba 60,67 percenta zariadení. Podľa TechCrunch incident opäť poukázal na riziká unáhlených softvérových aktualizácií, na, ktoré sú vývojári tlačení pre narastajúci počet bezpečnostných zraniteľností.

## Rýchla náprava od Googlu

Spoločnosť Google zareagovala na kritickú situáciu zastavením distribúcie chybnej verzie a vydaním opravy. Vo vyhlásení pre BleepingComputer spoločnosť uviedla, že išlo o chybu v aktualizácii v5.2.2, ktorá zasiahla malú množinu používateľov systému iOS 27.

„Toto by malo byť veľmi skoro vyriešené. V najnovšej aktualizácii aplikácie Google Authenticator (v5.2.2) bola chyba, ktorá ovplyvnila malú skupinu používateľov iOS a obmedzila sa na iOS 27,“ uviedol Google. Firma dodala, že šírenie opravy bolo pozastavené a nová verzia 5.2.3 sa už šíri prostredníctvom obchodu Apple App Store. Spoločnosť zároveň ubezpečila, že overovacie kódy zostanú po aktualizácii na novú verziu v poriadku a nebudú vymazané. Používatelia, ktorí ešte aktualizáciu nemali, ju mali preskočiť, a tí, ktorých sa to týkalo, mali v prípade potreby využiť záložné kódy.
