---
title: Haiku OS zostáva bez LLM, ale LLM‑forky rozkvietli
perex: Projekt Haiku odmieta príspevky generované veľkými jazykovými modelmi, no v posledných mesiacoch sa objavilo niekoľko forkov, ktoré LLM využívajú na rozšírenie funkcií a podporu nových platforiem.
sekcia: softver
tagy:
  - Haiku OS
  - LLM
  - BeOS
  - Open Source
  - Operačné systémy
publikovane: 2026-12-31T10:47:21Z
obrazok:
  src: /obrazky/haiku-os-zostava-bez-llm-ale-llm-forky-rozkvietli.webp
  alt: "Ilustrácia k článku: Haiku OS zostáva bez LLM, ale LLM‑forky rozkvietli"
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
  - nazov: "The Register: AI-free Haiku OS seeing lots of AI-related activity"
    url: https://www.theregister.com/os-platforms/2026/12/29/ai-free-haiku-os-seeing-lots-of-ai-related-activity/5318553
---

Projekt Haiku, ktorý sa snaží znovu oživiť duch BeOS v open‑source operačnom systéme, v novembri zverejnil správu o množstve drobných vylepšení a o pripravovaných portoch pre Arm64, RISC‑V a SPARC. Zvlášť sľubná je podpora Raspberry Pi 4 – jadro sa už dokáže spustiť, hoci zatiaľ nedokáže pripojiť boot zariadenie. Projekt zároveň zaznamenal nárast chýb, ktoré boli objavené botmi. Napriek prísnemu zákazu LLM‑generovaného kódu v hlavnom projekte sa objavilo niekoľko forkov, ktoré tieto technológie využívajú. **air/os** rozširuje Haiku pomocou LLM asistencie, podporuje x86‑64 aj Arm64 a cieľové zariadenia od osobných počítačov s AMD alebo Nvidia GPU po Apple Silicon M1 (testované na M1 iMac). Súčasťou je LLM‑reverzne inžinovaný kancelársky balík ArtCraft, prehliadač Summit, podpora Android aplikácií a hardvérová GPU akcelerácia. **Sente** funguje ako alternatívny app store pre air/os a Haiku, prináša natívne aplikácie ako Bento (app store), Flit (prehliadač) a multimediálne prehrávače, pričom mnohé aplikácie sú napísané v OCaml. **Beacon** sa označuje ako „daily‑drivable“ distribúcia a momentálne sa sústreďuje na RISC‑V. Verzia 0.7.1 podporuje šesť SBC – Orange Pi RV a RV2, VisionFive 2 a 2 Lite, Milk‑V Mars a Jupiter – vrátane SoC SpacemiT K1 a GPU akcelerácie. Má vlastný prehliadač Webscape Netfarer, odnož Firefoxu. **Renku OS** kladie dôraz na LLM‑integráciu aj do vývojových nástrojov. Ponúka edície pre x86‑32, x86‑64 a dva Arm64 varianty (QEMU a UEFI VM, napr. Apple Silicon). Štandardný kancelársky balík je Gobe Productive, app store Spritz Depot obsahuje napríklad tabuľkový program Atomo123 a prehliadač Ladybird. Screenshoty ukazujú video prehrávač, emuláciu herných konzol a mailový klient EmailViews. **R5 Operating System** je najvizuálnejší z forkov. Alfa verzia z decembra beží na x86‑64 a prináša témy, plávajúce panely, zaoblené rohy a priehľadnosť. GPU akcelerácia je dostupná pre vybrané AMD čipy, podpora Intel je plánovaná v ďalšej alfe. Podporuje viac používateľských účtov, čo je vo svete BeOS novinka, ďalej dual-head displeje, dotykové obrazovky a gestá, vylepšený Bluetooth a herné ovládače, lepší zvuk, siete a bezovládačovú sieťovú tlač. **Vitruvian OS (V\OS)** nie je priamym forkom Haiku kódu, ale spúšťa Haikuho display server a desktop na Linuxovom jadre. Verzia 0.7.0, vydaná v polovici decembra, sa úspešne nainštalovala v UTM hypervisore a rýchlo bootovala, hoci zatiaľ nebola schopná nadviazať sieťové pripojenie. Hoci Haiku ostáva verný svojmu anti‑LLM prístupu, vývojári forkov vidia v LLM asistencii spôsob, ako urýchliť vývoj a rozšíriť podporu moderného hardvéru.
