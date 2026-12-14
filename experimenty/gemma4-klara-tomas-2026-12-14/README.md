# Test Gemma 4: Klára a Tomáš

Koncepty z nočného behu 14. 12. 2026 (témy z 13. 12. 2026), znova vygenerované modelom `@cf/google/gemma-4-26b-a4b-it` z Cloudflare Workers AI.

- Klára aj Tomáš: výhradne Gemma 4, bez záloh na iné modely, s vypnutým thinking (`enable_thinking: false`); inak model minie výstupný rozpočet na reasoning a štruktúrovaný výstup nedokončí.
- Korektúra Čiarka: produkčná konfigurácia.
- Zberač, kontrola duplicít a Fotoeditor sa nespúšťali.
- Zdrojové stránky sa stiahli znova z pôvodných URL; pôvodné zdrojové texty sa v repozitári neukladajú, takže nejde o bitovo totožné opakovanie nočného behu.
- Produkčné články ani `config/modely.yaml` sa nemenili.

| PR | Pôvodný titulok | Nový titulok | Slov pôv. → nové | Factcheck kôl pôv. → nové | Otvorené nálezy pôv. → nové | Stav |
|---|---|---|---:|---:|---:|---|
| #228 | Výpadok Azure Storage vyradil z prevádzky viacero kľúčových služieb Microsoftu | [Výpadok Azure v decembri 2026 spôsobil chaos: Problém v jednom systéme zastavil služby na 11 hodín](vypadok-azure-storage-vyradil-z-prevadzky-viacero-klucovych-sluzieb-microsoftu.md) | 341 → 421 | 3 → 2 | 0 → 1 | ok |
| #229 | Čína ukázala simuláciu boja dronov: 610 stíhačov zneškodnilo roj 400 útočníkov | [Čína demonštruje obranný systém proti rojom dronov počas Airshow China 2026](cina-ukazala-simulaciu-boja-dronov-610-stihacov-zneskodnilo-roj-400-utocnikov.md) | 319 → 365 | 2 → 3 | 0 → 0 | ok |
| #230 | Čína zaostáva vo výrobe čipov za TSMC o päť až šesť rokov, tvrdí spoluzakladateľ SMIC | [Spoluzakladateľ SMIC: Čína je v čipoch o päť až šesť rokov za TSMC](cina-zaostava-vo-vyrobe-cipov-za-tsmc-o-pat-az-sest-rokov-tvrdi-spoluzakladatel.md) | 479 → 448 | 2 → 2 | 0 → 0 | ok |
| #231 | Ukrajinský vývojár vytvoril hru na obranu Kyjeva za 25 dní. Pomohol mu nástroj Claude Code | [Ukrajinský vývojár vytvoril hru o obrane Kyjeva vďaka AI za menej než 25 dní](ukrajinsky-vyvojar-vytvoril-hru-na-obranu-kyjeva-za-25-dni-pomohol-mu-nastroj-cl.md) | 413 → 353 | 1 → 4 | 0 → 0 | ok |
| #232 | Boox uviedol vreckovú čítačku Picco, vsádza na prémiové spracovanie a jednoduchý softvér | [Boox Picco prichádza ako prémiová alternatíva k malým e-čítačom](boox-uviedol-vreckovu-citacku-picco-vsadza-na-premiove-spracovanie-a-jednoduchy.md) | 520 → 435 | 1 → 3 | 1 → 2 | ok |
| #233 | Vývojár vyrobil vlastný SSD disk pre retro minipočítač od Sony, plány zverejnil zadarmo | [Fanúšik si vyrobil vlastné SSD pre retro počítač Sony Vaio](vyvojar-vyrobil-vlastny-ssd-disk-pre-retro-minipocitac-od-sony-plany-zverejnil-z.md) | 406 → 376 | 2 → 2 | 1 → 1 | ok |

Volaní Gemmy vrátane smoke testu: 30. Tokeny podľa odpovedí API: 96761 vstupných, 59198 výstupných; odhad 2494 neurónov.

Podrobnosti vrátane tvrdení factchecku, nálezov, korektúry a jednotlivých volaní sú v `vysledky.json` a v JSON súbore pri každom koncepte.
