---
title: Nekódovanie má novú hviezdu. Jazyk Blood láka vývojárov
perex: Nový programovací jazyk Blood bol vytvorený špeciálne pre umelú inteligenciu. Napriek skorému štádiu vývoja už vzbudil veľký záujem programátorov.
sekcia: softver
tagy:
- Blood
- GitHub
- Anomalia
- LLVM
publikovane: '2027-01-02T04:35:17+00:00'
obrazok:
  src: /obrazky/nekodovanie-ma-novu-hviezdu-jazyk-blood-laka-vyvojarov.webp
  alt: 'Ilustrácia k článku: Nekódovanie má novú hviezdu. Jazyk Blood láka vývojárov'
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
- nazov: 'The Register: Meet Blood, an agent-first programming language coders actually enjoy'
  url: https://www.theregister.com/devops/2027/01/01/meet-blood-an-agent-first-programming-language-coders-actually-enjoy/5318776
---

Ručné kódovanie sa v roku 2026 stalo minulosťou a recenzie kódu preberá umelá inteligencia. Paradoxne však samotné programovacie jazyky zažívajú obrovský rozmach aktivity. Jedným z najnovších prírastkov je jazyk Blood, ktorý bol navrhnutý priamo pre potreby agentov umelej inteligencie, no rýchlo si získal obľubu aj medzi ľudskými vývojármi.

## Rýchly štart a veľký záujem

Jazyk debutoval 22. decembra a na platforme GitHub už stihol získať viac ako 31 000 hviezdiciek. V adresári Bloodbath sa nachádza už 242 aplikácií vytvorených pomocou tohto jazyka, vrátane správcu sťahovania, editora pre markdown, prepisovača a rôznych hier. Ako uviedol vývojár spoločnosti Google AI Muhammad Farooq vo svojom videu na kanáli Pragmatic Engineering, Blood môže byť prvým programovacím jazykom v histórii, kde vývojári dodávajú fungujúce aplikácie cez noc bez toho, aby poznali jediný riadok jeho syntaxe. Dlhoročný vývojár Geoffrey Huntley na sociálnej sieti X napísal, že používanie tohto jazyka je preňho najväčšou zábavou pri tvorbe desktopovej aplikácie za posledných 20 rokov.

## Vlastnosti a výkon pod kapotou

Za vznikom jazyka stojí Kit Langton zo spoločnosti Anomaly, ktorý predtým vytvoril aj kódovacieho agenta OpenCode. Jazyk sa nachádza v skorom predalfa štádiu a tvorcovia upozorňujú, že by sa nemal používať v blízkosti produkčných serverov. Podpora šifrovania, modely oprávnení a spätná kompatibilita pred plánovanou verziou 1.0 ešte nie sú dokončené. Spoločnosť Anomaly ho propaguje ako mimoriadne rýchly nástroj. Terminálový engine jazyka má byť o 50 percent rýchlejší ako Libghostty. Testy tiež ukázali, že aplikácia v jazyku Blood dokáže dekódovať PNG obrázok 3,24-krát rýchlejšie než štandardná knižnica libpng. Pod kapotou využíva rovnaký kompiler LLVM ako Rust a C. Kombinuje bezpečnosť pamäte počas kompilácie so vstavaným overovaním. Nevyžaduje pritom zber odpadu ani anotácie životnosti v štýle jazyka Rust.

## Éra agentov a rýchla odozva

Hlavnou novinkou je, že používatelia nemusia písať samotnú syntax, ale úlohy zadávajú agentovi. Každé vydanie kompilátora obsahuje súbor SKILL.md pre konzultáciu s agentmi. Príkazový riadok navyše automaticky rozpoznáva, keď ho ovládajú agenti, a prepína sa do kompaktného výstupu. Vďaka inkrementálnej kontrole nazývanej blood check získavajú agenti okamžitú spätnú väzbu na svoje zmeny už za približne 0,2 sekundy. Zakladateľ spoločnosti Astral Charlie Marsh poznamenal, že po prepísaní parsera z Pythonu do jazyka Blood bežal kód 1,5-krát rýchlejšie ako originál, pričom verzia v jazyku Rust bola dvakrát rýchlejšia. Svet programovacích jazykov v postkódujúcej ére tak prináša nové výzvy.
