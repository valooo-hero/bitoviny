---
title: Inžinier Nvidie odmietol open-source ovládač na zdieľanie GPU
perex: Návrh na pridanie bezplatného ovládača Open-IOV do jadra Linuxu narazil na ostrý odpor. Inžinier Nvidie ho označil za nesmyselný výtvor umelej inteligencie.
sekcia: softver
tagy:
- Nvidia
- Linux
- GPU
- Open-IOV
publikovane: '2026-12-27T04:27:55+00:00'
obrazok:
  src: /obrazky/inzinier-nvidie-odmietol-open-source-ovladac-na-zdielanie-gpu.webp
  alt: 'Ilustrácia k článku: Inžinier Nvidie odmietol open-source ovládač na zdieľanie GPU'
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
- nazov: 'Tom''s Hardware: Nvidia engineer rejects free GeForce GPU-sharing driver for the Linux kernel, calls its developer’s email ‘nonsensical LLM word salad’'
  url: https://www.tomshardware.com/pc-components/gpu-drivers/nvidia-engineer-rejects-free-geforce-gpu-sharing-driver-for-the-linux-kernel-calls-its-developers-email-nonsensical-llm-word-salad-open-iov-dev-alleges-conflict-of-interest-is-told-to-stop-harassing-this-project
---

## Odmietnutie v linuxovom jadre

Alexandre Courbot, inžinier spoločnosti Nvidia a spolusprievodca nového ovládača Nova pre jadro Linuxu, odmietol návrh na pridanie projektu Open-IOV do linuxového jadra. Ovládač, ktorý vytvoril Arthur Rasmusson, má za cieľ umožniť viacerým virtuálnym strojom zdieľať jedinú grafickú kartu GeForce. Táto funkcia je inak bežne dostupná len na drahších podnikových kartách. Courbot označil Rasmussonov e-mail za nesmyselný slovný šalát vytvorený umelou inteligenciou. Na to Rasmusson reagoval obvinením zo stretu záujmov, keďže ide o platenú funkciu, pričom ďalší zamestnanec Nvidie John Hubbard ho vyzval, aby projekt Nova prestal obťažovať.

Moderné grafické karty Nvidia od série RTX 20 sa spoliehajú na malý procesor priamo v GPU, známy ako GPU System Processor alebo GSP. Open-IOV poskytuje každému virtuálnemu stroju falošný GSP, vďaka čomu štandardný ovládač Nvidie funguje bez potreby platenej licencie. Ak by bol projekt prijatý do jadra, bol by udržiavaný priamo s ním a používatelia by ho nemuseli opätovne zostavovať pri každej aktualizácii. Nova sa však spolieha na tradičnú metódu SR-IOV, ktorú bežné maloobchodné karty GeForce nepodporujú.

## Technické výhrady a diskusia

Prvé odmietnutie prišlo od Danila Krummricha zo spoločnosti Red Hat, ktorý je tiež správcom ovládača Nova. Uviedol, že pre tento hardvér je vybraná cesta práve Nova a na duplicitné snahy nie je priestor. Rasmusson sa však nevzdal a ponúkol prepísanie ovládača v jazyku Rust priamo nad Novou. Práve na túto správu reagoval Courbot spomínanými ostrými slovami.

Technická výhrada voči projektu spočíva v tom, že falšovanie GSP v jadre vyžaduje sledovanie nedokumentovaných a premenlivých firmvérových rozhraní pre rastúci zoznam proprietárnych hostovaných ovládačov. Podľa Courbota takáto práca patrí do používateľského priestoru mimo jadra. Rasmusson odmietol, že by išlo o generovaný šum z umelej inteligencie, a poprel, že by rozhrania boli úplne nedokumentované. John Hubbard označil Open-IOV za AI projekt pre hobby a dodal, že projekt Nova nemá povinnosť zlúčiť výsledný zmätok.

## Alternatíva a ďalší vývoj

Ako alternatívu Courbot spomenul projekt Caraxes, ktorý vytvoril Silas Müller z Univerzity v Stuttgarte. Tento projekt taktiež falšuje GSP, ale funguje ako bežný program v hostiteľskom systéme a Müller ho označuje za prototyp vytvorený pomocou AI. Caraxes dokáže spúšťať virtuálne stroje so systémami Windows 11 a Linux s vysokým výkonom, no zatiaľ sa odporúča maximálne pre jeden virtuálny stroj kvôli obmedzeniam pamäte karty. Open-IOV naproti tomu hlási podporu až štyroch strojov naraz.

Projekt Open-IOV zostáva dostupný pre používateľov, ktorí si ho môžu nainštalovať sami. Verzia 1.0.9 vyšla koncom decembra a autor hlási výsledky testov pre karty RTX 3090 a 5090. Údržba a aktualizácie však zostávajú v rukách samotného tvorcu, ktorý vyhlásil, že projekt plánuje dlhodobo podporovať pre nadšencov pracujúcich s virtuálnymi strojmi na existujúcich kartách RTX.
