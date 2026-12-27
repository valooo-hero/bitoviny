---
title: Operačný systém macOS 27 beží na minipočítači Raspberry Pi 5
perex: Nové open-source nástroje umožňujú spustiť operačný systém od Apple priamo na hardvéri Raspberry Pi bez nutnosti emulácie či virtualizácie.
sekcia: softver
tagy:
- macOS
- Raspberry Pi
- Apple
- Open Source
publikovane: '2026-12-27T04:29:44+00:00'
obrazok:
  src: /obrazky/operacny-system-macos-27-bezi-na-minipocitaci-raspberry-pi-5.webp
  alt: 'Ilustrácia k článku: Operačný systém macOS 27 beží na minipočítači Raspberry Pi 5'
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
- nazov: 'Tom''s Hardware: macOS 27 runs natively on a Raspberry Pi 5 with a single command'
  url: https://www.tomshardware.com/raspberry-pi/macos-27-runs-natively-on-a-raspberry-pi-5-with-a-single-command-open-source-project-malum-and-pectin-tools-use-custom-metal-drivers-and-kernelcache-translation-no-emulation-required
---

Budúcnosť alternatívnych inštalácií systémov od Apple prináša zaujímavý posun. Dvojica otvorených nástrojov s názvami Project Malum a Pectin dokáže nainštalovať a spustiť systém macOS vo verzii 27.2.1 priamo na jednodoskových počítačoch Raspberry Pi 5, výpočtovom module Compute Module 5 na doske CM5 IO alebo na zariadení Pi 500+. Ako uviedol portál Tom's Hardware, celá inštalácia prebieha pomocou jediného príkazu v termináli a nevyužíva žiadnu emuláciu ani virtualizáciu.

## Ako funguje beh systému bez emulácie

Základom pre fungovanie systému na odlišnej hardvérovej architektúre je využitie špeciálnych grafických ovládačov s podporou rozhrania Metal a preklad samotnej vyrovnávacej pamäte jadra kernelcache. Vďaka tomuto prístupu získavajú používatelia prekvapivo funkčnú pracovnú plochu macOS Golden Gate priamo na minipočítači. Celý projekt odštartoval autor Cameron Payne v novembri 2026 a neskôr naň nadviazal sesterský nástroj Pectin, za ktorým stojí Devran Cosmo Uenal. Svojimi skúsenosťami prispel aj známy hardvérový nadšenec Jeff Geerling.

Systém pritom nebeží iba v základnom núdzovom režime. Desktopová plocha disponuje hardvérovou akceleráciou grafickej karty a poradí si aj s pripojením dvoch monitorov naraz, a to v konfigurácii s rozlíšením 4K pri 60 hertzoch a 1440p pri 144 hertzoch. Okrem toho fungujú aj fyzické porty vrátane USB konektorov, čítačky microSD kariet, ako aj bezdrôtové moduly pre Wi-Fi a Bluetooth.

## Obmedzenia a podmienky na inštaláciu

Hoci ide o pôsobivý technologický úspech, riešenie má stále viacero nedostatkov. Vlastný grafický ovládač pre rozhranie Metal zatiaľ nepodporuje každú aplikáciu, internetový prehliadač Safari vykazuje drobné chyby a funkcie viazané na špecifický hardvér od Apple, ako sú bezpečnostný čip Secure Enclave alebo neurónový koprocesor Neural Engine, nefungujú vôbec. 

Záujemcovia o vyskúšanie taktiež potrebujú splniť jednu dôležitú podmienku. Na vytvorenie inštalačného média pre USB disk, pamäťovú kartu alebo NVMe úložisko je nutné mať k dispozícii počítač Mac vybavený čipom Apple Silicon a vyhradiť mu 100 gigabajtov voľného miesta. Samotný systém potom spustíte na modeloch Raspberry Pi 5 s ôsmimi gigabajtmi operačnej pamäte, výpočtovom module Compute Module 5 so štyrmi gigabajtmi alebo na zariadení Pi 500+ so šestnástimi gigabajtmi RAM.

## Význam pre vývojárov

Nové nástroje otvárajú dvere vývojárom, ktorí by si radi vyskúšali vývoj aplikácií pre zariadenia iPhone či počítače Mac prostredníctvom nástroja Xcode bez nutnosti kupovať drahý prenosný počítač MacBook. Súčasťou funkčnej výbavy na Raspberry Pi je totiž aj podpora pre ladenie v prostredí SwiftUI a simulátor iPhonu. Zatiaľ čo Project Malum vyhovuje používateľom, ktorí sa radi ponoria do technických detailov, nástroj Pectin je prispôsobený pre širšiu komunitu nadšencov, ktorí preferujú priamu a jednoduchšiu cestu k výsledku.
