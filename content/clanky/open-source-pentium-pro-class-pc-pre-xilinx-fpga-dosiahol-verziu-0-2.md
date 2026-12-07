---
title: Open-source Pentium Pro-class PC pre Xilinx FPGA dosiahol verziu 0.2
perex: Vývojár nand2mario spustil z86_pc – úplne otvorenú platformu, ktorá na Xilinx UltraScale+ doskách emuluje 32-bitový Pentium Pro vrátane Windows 95, NT 4 a Quake.
sekcia: hardver
tagy:
  - FPGA
  - Retro
  - Open Source
  - Hardvér
publikovane: 2026-12-07T17:07:26Z
obrazok:
  src: /obrazky/open-source-pentium-pro-class-pc-pre-xilinx-fpga-dosiahol-verziu-0-2.webp
  alt: "Ilustrácia k článku: Open-source Pentium Pro-class PC pre Xilinx FPGA dosiahol verziu 0.2"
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
  - nazov: "Tom's Hardware: Homemade Pentium Pro-class PC released for Xilinx FPGA users"
    url: https://www.tomshardware.com/video-games/retro-gaming/homemade-pentium-pro-class-pc-released-for-xilinx-fpga-users-z86-pc-platform-demonstrated-running-windows-95-nt-4-and-quake
---

## Kompletná retro-počítačová platforma na FPGA

Z86 je prezentovaný ako prvé open-source superskalárne out-of-order x86 CPU jadro pre FPGA. Projekt z86_pc je postavený okolo tohto superskalárneho 32-bitového x86 jadra a je distribuovaný pod licenciou Apache. Vďaka tomu môžu majitelia dosiek ako Kria KV260 (cena okolo 250 USD) alebo drahšia ZCU104 realizovať plnohodnotné Pentium Pro-class PC.

## Hardvérové komponenty a výkon

Podľa nástroja SpeedSys, ktorý z86_pc používa na zisťovanie hardvéru, FPGA vidí procesor ekvivalent Intelu Pentium Pro 150 MHz, grafickú kartu Tseng Labs ET4000 VESA, 16 MB RAM, zvukový čip Sound Blaster 16 / OPL3, IDE pevný disk, PS/2 klávesnicu a myš. Na ZCU104 bola demonštrovaná hra Quake, ktorá dosahuje 37,8 FPS (verzia 0.2) – viac oproti predchádzajúcej verzii 0.1, kde to bolo 35,2 FPS. Demo Doom už beží s viac ako 90 FPS. Platforma taktiež podporuje Windows 95, Windows NT 4.0, Linux 6.18 a staré DOS aplikácie.

## Softvérová podpora a kompatibilita

Z86_pc 0.2 prináša vylepšenia v IPC (instructions per cycle) a v reakcii vstupných periférií. Projekt poskytuje kompletný balík – od zdrojového kódu na GitHub, cez návod na syntézu v Xilinx Vivado, až po programovanie FPGA. Súčasťou platformy je aj integrovaný hardvérový debugger, ktorý uľahčuje ladenie a vývoj.

## Inštalácia a vývojové prostredie

Používatelia najprv stiahnu kód z GitHubu, kde je k dispozícii pod licenciou Apache. Následne pomocou Xilinx Vivado syntetizujú dizajn pre svoju konkrétnu dosku a naprogramujú FPGA. Po nahratí obrazu je možné spustiť operačné systémy a aplikácie priamo na FPGA, pričom k dispozícii je aj integrovaný hardvérový debugger.

## Licencia a komunitná podpora

Projekt je úplne otvorený a distribuovaný pod Apache licenciou, čo umožňuje slobodné používanie, úpravy a redistribúciu. Vývojár nand2mario aktívne komunikuje s komunitou prostredníctvom blogu a GitHubu, kde zverejňuje aktualizácie a podrobnosti o implementácii z86 CPU. Po vydaní verzie 0.1 na začiatku týždňa už nasledovala verzia 0.2 s lepším výkonom a odozvou periférií, pričom projekt zostáva voľne dostupný a podporovaný komunitou.

## Pre nadšencov retro hardvéru

Pre používateľov, ktorých zaujíma retro hardvér a majú prístup k Xilinx doskám, je z86_pc zaujímavou možnosťou, ako si vybudovať retro-PC bez nutnosti drahých originálnych komponentov. Projekt je open-source, takže si ho môžete stiahnuť, upraviť a prispieť k ďalšiemu vývoju.
