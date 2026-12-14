---
title: Vývojár vyrobil vlastný SSD disk pre retro minipočítač od Sony, plány zverejnil zadarmo
perex: Hardvérový nadšenec Dosdude1 oživil vreckový počítač Sony Vaio P vlastným úložiskom. Keďže originálne disky už nezoženie, navrhol novú dosku a plány dal na GitHub.
sekcia: hardver
tagy:
  - Sony Vaio
  - SSD
  - retro
  - open-source
  - DIY
publikovane: 2026-12-14T15:31:39Z
obrazok:
  src: /obrazky/vyvojar-vyrobil-vlastny-ssd-disk-pre-retro-minipocitac-od-sony-plany-zverejnil-z.webp
  alt: "Ilustrácia k článku: Vývojár vyrobil vlastný SSD disk pre retro minipočítač od Sony, plány zverejnil zadarmo"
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
  - nazov: "Tom's Hardware: Electronics whiz stranded by proprietary Sony SSD, so they built their own"
    url: https://www.tomshardware.com/pc-components/ssds/electronics-whiz-stranded-by-proprietary-sony-ssd-built-their-own-open-source-replacement-drive-design-shared-on-github-sony-vaio-p-series-umpc-lives-again
---

Prevádzka retro hardvéru v súčasnosti naráža na limity starnúcich komponentov, čo sa ukázalo aj pri vreckovom minipočítači Sony Vaio P (UMPC). Známy hardvérový kutil vystupujúci pod prezývkou Dosdude1 narazil na vážny problém, keď v jeho retro zariadení zlyhal pôvodný SSD disk. Ako informoval technologický portál Tom's Hardware, namiesto zháňania ťažko dostupného originálu sa rozhodol navrhnúť a vyrobiť vlastnú plnohodnotnú náhradu.

## Patentované rozmery a chýbajúce náhradné diely

Problém nastal konkrétne pri modeli VPCP11S1R. Neskoršie verzie počítačov Sony Vaio P totiž využívali úložiská s proprietárnym vyhotovením. Hoci samotný pokazený disk niesol značku SanDisk a navonok nepôsobil nijako nezvyčajne, svojím tvarom a veľkosťou sa vymykal bežným priemyselným štandardom tej doby.

Zohnať dnes nepoužitý náhradný kus zo starých skladových zásob je prakticky nemožné. Kúpa použitého komponentu z iného vyradeného zariadenia je zasa riskantná, keďže aj ten môže byť na pokraji životnosti. Dosdude1 preto zavrhol aj možnosť bežnej opravy výmenou pamäťových čipov NAND či radiča na pôvodnej doske. Namiesto toho sa pustil do vytvorenia celkom nového disku od základov.

## Výroba dosky na mieru a otvorený dizajn

Autor projektu nezačínal úplne od nuly, keďže už v minulosti navrhol niekoľko dosiek pre staršie disky typu IDE. Vzal svoj existujúci návrh, ktorý mal k disku od Sony najbližšie, a upravil ho do kompaktnejších rozmerov. Základnú dosku plošných spojov navrhol v programe KiCad tak, aby presne zapadla do útrob drobného počítača Vaio.

Podklady následne odoslal výrobnej službe PCBWay, ktorá zabezpečila produkciu dosiek a predinštalovanie drobných elektronických súčiastok. Pamäťové čipy NAND, radič a samotný konektor si však autor nechal neosadené. Tento postup mu umožnil voľbu rôznych kapacít úložiska. Zároveň upozornil na komplikáciu, že konkrétny typ použitého konektora sa už dnes nevyrába.

Veľkým prínosom pre celú komunitu retro nadšencov je skutočnosť, že kompletné zdrojové súbory projektu vaio-ide-ssd zverejnil ako open-source na platforme GitHub.

## Dvojnásobná kapacita a drobná komplikácia pri montáži

Po doručení a premeraní vyrobenej dosky prišlo na rad oživenie úložiska. Dosdude1 na konfiguráciu nového disku použil špecializovaný nástroj Silicon Motion SM2236 MPTool a podarilo sa mu vytvoriť disk s dvojnásobnou kapacitou oproti pôvodnému riešeniu.

Projekt sa však nezaobišiel bez nečakanej chyby. Až na poslednú chvíľu sa ukázalo, že konektor bol na doske neúmyselne zapojený opačne oproti originálnemu rozloženiu od Sony. Aby bolo možné disk k zariadeniu pripojiť, musel ho tvorca mechanicky otočiť a použiť kaptonovú pásku. Tá zabránila nežiaducemu elektrickému kontaktu a skratu s kovovým šasi minipočítača. Po tejto úprave vlastnoručne vyrobený disk fungoval podľa očakávania a miniatúrny počítač sa podarilo úspešne oživiť.
