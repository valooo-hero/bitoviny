---
title: Hackeri zneužívajú kritickú zraniteľnosť FortiWeb a zakladajú backdoor administrátorské účty
perex: Od 15. decembra 2026 bezpečnostní výskumníci Lava Security zaznamenali aktívne útoky na Fortinet FortiWeb, kde útočníci pomocou CVE‑2026‑142383 obchádzajú autentifikáciu, vytvárajú podvrhnuté admin účty a kradnú konfigurácie aj TLS kľúče.
sekcia: bezpecnost
tagy:
- Fortinet
- FortiWeb
- kybernetická bezpečnosť
- zraniteľnosť
publikovane: '2026-12-17T04:35:22+00:00'
obrazok:
  src: /obrazky/hackeri-zneuzivaju-kriticku-zranitelnost-fortiweb-a-zakladaju-backdoor-administr.webp
  alt: 'Ilustrácia k článku: Hackeri zneužívajú kritickú zraniteľnosť FortiWeb a zakladajú backdoor administrátorské účty'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
zdroje:
- nazov: 'BleepingComputer: Hackers exploit critical FortiWeb flaw to create rogue admin accounts'
  url: https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/
- nazov: 'The Register: Critical Fortinet authentication bypass flaw under attack'
  url: https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115
---

## Kritická zraniteľnosť a jej odhalenie

Fortinet FortiWeb, webová aplikačná brána a produkt na ochranu API, obsahuje vážnu chybu v grafickom rozhraní, ktorú Fortinet označil ako chybu zámeny ciest („path confusion“) spadajúcu pod CWE‑22 (path traversal). Táto zraniteľnosť, evidovaná pod CVE‑2026‑142383, umožňuje neautentizovanému útočníkovi obísť prihlásenie a vykonávať požiadavky ako administrátor. CVSS skóre je 9,8 z 10. Vnútorný výskumník Fortinetu Gwendal Guegniaud, pri práci s modelom Claude Mythos, zraniteľnosť objavil a Fortinet ju verejne oznámil a opravil 9. decembra 2026.

## Aktívne využívanie a podrobnosti útokov

Podľa Lava Security, ktorá prevádzkuje honeypot, sa prvé pokusy o zneužitie objavili 15. decembra, teda šesť dní po zverejnení bezpečnostného upozornenia. V priebehu dvoch hodín od spustenia honeypotu zaznamenali osem zdrojov pokusov, pričom výskumníci Michael Katchinskiy a Shaul Rachmani identifikovali aspoň päť odlišných útočníkov na základe rôznych nástrojov, user‑agentov, pomenovania podvrhnutých účtov a vzorov hesiel.

Útočníci využívajú špeciálne upravené HTTP požiadavky na obídenie autentifikácie a následne vytvárajú „rogue“ administrátorské účty. Tieto účty im umožňujú udržať prístup aj po nainštalovaní bezpečnostných aktualizácií. V jednom z pozorovaných incidentov, 16. decembra, útočník využil takýto účet na prihlásenie cez SSH a strávil viac ako dve a pol hodiny na zariadení. Počas tohto času získal kompletnú zálohu konfigurácie, ktorá obsahovala hash hesiel administrátorov, poverenia pre ďalšie služby a súkromné TLS kľúče pre webové stránky chránené WAF‑om.

Na základe ukradnutých údajov útočník upravil nastavenia FortiWeb tak, aby sprístupnil predtým nedostupné interné webové aplikácie a následne sa do jednej z nich prihlásil pomocou ukradnutých poverení už do dvoch hodín po získaní prístupu. Pokus o kompromitáciu interného aplikačného servera nebol úspešný.

## Dopady a odporúčania pre správcov

Lava Security upozorňuje, že inštalácia opravy neodstraňuje už vytvorené podvrhnuté administrátorské účty, čím útočníci môžu na zariadení zotrvať. Odporúča preto po nasadení aktualizácií obmedziť prístup k manažérskym rozhraniam FortiWeb, skontrolovať existenciu neautorizovaných admin účtov a v prípade ich nájdenia predpokladať, že konfigurácia bola odcudzená. Následne je nutné rotovať všetky uložené poverenia a vydávať nové certifikáty s novými súkromnými kľúčmi.

Fortinetové zariadenia už boli terčom podobných útokov – v januári útočníci prelomili FortiGate firewally a v júni 2026 bol odhalený únik „FortiBleed“, ktorý viedol k úniku VPN poverení z takmer 74 000 firewallov. Podľa Lava Security je na internete aspoň 200 verejne prístupných FortiWeb inštancií, hoci nie je jasné, koľko z nich je skutočne zraniteľných.

## Potenciálna úloha AI pri útokoch

V niektorých prípadoch výskumníci zaznamenali veľmi rýchle sekvenčné príkazy (približne 1,5 sekundy medzi nimi), ktoré sa prispôsobovali výstupom predchádzajúcich príkazov. Toto naznačuje možnú automatizáciu, prípadne použitie AI‑generovaných nástrojov, hoci nie je možné definitívne potvrdiť, že útočníci využívali konkrétny AI model.
