# Test Gemma 4: Klára a Tomáš

Koncepty z nočného behu 14. 12. 2026 (témy z 13. 12. 2026), znova vygenerované modelom `@cf/google/gemma-4-26b-a4b-it` z Cloudflare Workers AI.

- Klára aj Tomáš: výhradne Gemma 4, bez záloh na iné modely.
- Korektúra Čiarka: produkčná konfigurácia.
- Zberač, kontrola duplicít a Fotoeditor sa nespúšťali.
- Zdrojové stránky sa stiahli znova z pôvodných URL; pôvodné zdrojové texty sa v repozitári neukladajú, takže nejde o bitovo totožné opakovanie nočného behu.
- Produkčné články ani `config/modely.yaml` sa nemenili.

| PR | Pôvodný titulok | Nový titulok | Slov pôv. → nové | Factcheck kôl pôv. → nové | Otvorené nálezy pôv. → nové | Stav |
|---|---|---|---:|---:|---:|---|
| #228 | Výpadok Azure Storage vyradil z prevádzky viacero kľúčových služieb Microsoftu | — | 341 → — | 3 → — | 0 → — | chyba: RuntimeError: Zdrojový text sa nepodarilo stiahnuť v použiteľnej dĺžke (0 znakov): https://www.theregister.com/off-prem/ |
| #229 | Čína ukázala simuláciu boja dronov: 610 stíhačov zneškodnilo roj 400 útočníkov | — | 319 → — | 2 → — | 0 → — | chyba: RuntimeError: Povinný factcheck zlyhal: Gemma nevrátila platný štruktúrovaný výstup pre Factcheck: None |
| #230 | Čína zaostáva vo výrobe čipov za TSMC o päť až šesť rokov, tvrdí spoluzakladateľ SMIC | — | 479 → — | 2 → — | 0 → — | chyba: RuntimeError: Povinný factcheck zlyhal: Request timed out. |
| #231 | Ukrajinský vývojár vytvoril hru na obranu Kyjeva za 25 dní. Pomohol mu nástroj Claude Code | — | 413 → — | 1 → — | 0 → — | chyba: RuntimeError: Povinný factcheck zlyhal: Request timed out. |
| #232 | Boox uviedol vreckovú čítačku Picco, vsádza na prémiové spracovanie a jednoduchý softvér | — | 520 → — | 1 → — | 1 → — | chyba: RuntimeError: Povinný factcheck zlyhal: Request timed out. |
| #233 | Vývojár vyrobil vlastný SSD disk pre retro minipočítač od Sony, plány zverejnil zadarmo | — | 406 → — | 2 → — | 1 → — | chyba: RuntimeError: Povinný factcheck zlyhal: Gemma nevrátila platný štruktúrovaný výstup pre Factcheck: None |

Volaní Gemmy vrátane smoke testu: 13. Tokeny podľa odpovedí API: 27559 vstupných, 46861 výstupných; odhad 1529 neurónov (pri 3 volaniach API tokeny nevrátilo).

Podrobnosti vrátane tvrdení factchecku, nálezov, korektúry a jednotlivých volaní sú v `vysledky.json` a v JSON súbore pri každom koncepte.
