---
title: Zraniteľnosť NemesIIS zneužívajú vydierači, útokom pomáha umelá inteligencia
perex: Kritická chyba vo webovom serveri IIS od Microsoftu čelí masívnej vlne útokov. Hackeri cez ňu šíria ransomvér a prenikajú do vládnych systémov, pričom k rýchlemu postupu zrejme využívajú autonómne AI nástroje.
sekcia: bezpecnost
tagy:
- kyberbezpecnost
- ransomver
- microsoft
- ai
- nemesiis
publikovane: '2026-12-15T04:25:40+00:00'
obrazok:
  src: /obrazky/zranitelnost-nemesiis-zneuzivaju-vydieraci-utokom-pomaha-umela-inteligencia.webp
  alt: 'Ilustrácia k článku: Zraniteľnosť NemesIIS zneužívajú vydierači, útokom pomáha umelá inteligencia'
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
- nazov: 'The Register: Microsoft''s NemesIIS nightmare deepens as ransomware crews pile in'
  url: https://www.theregister.com/cyber-crime/2026/12/14/microsofts-nemesiis-nightmare-deepens-as-ransomware-crews-pile-in/5316408
- nazov: 'Ars Technica: One of the most critical Windows vulnerabilities ever keeps getting hammered'
  url: https://arstechnica.com/security/2026/12/one-of-the-most-critical-windows-vulnerabilities-ever-keeps-getting-hammered/
---

Bezpečnostní experti varujú pred rozsiahlou vlnou útokov, ktorá cieli na kritickú zraniteľnosť v produktoch spoločnosti Microsoft. Chyba označovaná ako NemesIIS dostala identifikátor CVE-2026-142748 a takmer maximálne skóre závažnosti 9,8 z desiatich. Neoverenému útočníkovi umožňuje na diaľku spustiť škodlivý kód na serveroch s webovou službou IIS a technológiou ASP.NET.

Spoločnosť Microsoft chybu zaplátala v rámci pravidelných utorkových aktualizácií po tom, čo ju 2. decembra spoločne nahlásili organizácie Searchlight Cyber a OpenAI. Hneď po zverejnení funkčného kódu na zneužitie sa však spustila globálna vlna útokov.

## Nastupuje ransomvér a ťažba kryptomien

Podľa výskumníkov z tímu Unit 42 spoločnosti Palo Alto Networks zraniteľnosť začali aktívne využívať kyberzločinecké skupiny na šírenie vydieračského softvéru. Na nezaplátanom poštovom serveri Microsoft Exchange zaznamenali nasadenie ransomvéru Sorry, ktorý sa objavil začiatkom tohto roka. Šifrovanie súborov môže začať už niekoľko sekúnd po úspešnom prieniku.

Škodlivý kód beží priamo v operačnej pamäti a maskuje sa za legitímne procesy Windows, čo sťažuje jeho odhalenie bežnými antivírusovými nástrojmi. Zločinci okrem vydierania zneužívajú servery aj na neoprávnenú ťažbu kryptomien a vytváranie trvalých prístupov do napadnutých sietí.

## Terčom sú desiatky vládnych inštitúcií

Rozsah útokov sa rýchlo stupňuje. Kým bezpečnostná firma Huntress spočiatku evidovala 1 579 napadnutých serverov naprieč 1 437 organizáciami, neskôr hlásila zásah viac ako troch tisícok systémov v 2 724 organizáciách. Bezpečnostná spoločnosť SOCRadar navyše odhalila záznamy útočníka, ktorý nechal svoj riadiaci server nechránený na internete.

Podľa týchto údajov získal útočník prístup do desiatok amerických vládnych inštitúcií na federálnej, štátnej aj lokálnej úrovni vrátane federálnych súdov či ministerstiev energetiky a vnútra. Zasiahnuté bolo aj jedno nemenované ministerstvo zahraničných vecí. Na desiatkach strojov útočník získal najvyššie oprávnenia úrovne SYSTEM. V záznamoch figurovali aj vojenské ciele, no tam sa úspešný prienik nepotvrdil.

## Zapojenie umelej inteligencie a kradnutie kľúčov

Výskumníci upozorňujú na mimoriadnu rýchlosť útokov. Ako uviedol portál Ars Technica, zanechané stopy naznačujú, že útočníci hovoria zjednodušenou čínštinou a zrejme využili útočný rámec Artex, ktorý využíva autonómnych agentov umelej inteligencie. Táto automatizácia vysvetľuje, ako dokázali v priebehu hodín napadnúť stovky serverov naprieč verejným, vzdelávacím i zdravotníckym sektorom.

Americká agentúra CISA nariadila federálnym úradom zraniteľnosť bezodkladne vyriešiť a britské centrum NCSC odporučilo odpojenie dotknutých serverov zo siete. Samotná inštalácia záplaty od Microsoftu však správcom nemusí stačiť. Analytici zistili, že hackeri kradnú takzvané ASP.NET machine keys. Tieto šifrovacie kľúče im môžu umožniť opätovný vstup do systému aj po aplikovaní bezpečnostnej záplaty. Odborníci preto správcom dôrazne odporúčajú tieto kľúče vygenerovať nanovo a dôkladne preveriť, či systém už nebol kompromitovaný.
