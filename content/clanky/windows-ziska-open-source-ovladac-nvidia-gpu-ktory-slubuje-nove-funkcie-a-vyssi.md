---
title: Windows získa open-source ovládač Nvidia GPU, ktorý sľubuje nové funkcie a vyšší výkon
perex: Nové úsilie prináša open-source ovládač Nvidia z prostredia Linuxu aj na operačný systém Windows. Cieľom projektu je prekonať softvérové obmedzenia a priniesť pokročilé funkcie pre stolné počítače a hranie.
sekcia: softver
tagy:
- Nvidia
- Windows
- Linux
- ovladace
- GPU
publikovane: '2026-12-07T14:43:52+00:00'
obrazok:
  src: /obrazky/windows-ziska-open-source-ovladac-nvidia-gpu-ktory-slubuje-nove-funkcie-a-vyssi.webp
  alt: 'Ilustrácia k článku: Windows získa open-source ovládač Nvidia GPU, ktorý sľubuje nové funkcie a vyšší výkon'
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
- nazov: 'Tom''s Hardware: Windows is getting the open-source Nvidia GPU driver that unlocks huge performance gains and locked features in Linux'
  url: https://www.tomshardware.com/pc-components/gpu-drivers/windows-is-getting-the-open-source-nvidia-gpu-driver-that-unlocks-huge-performance-gains-and-locked-features-in-linux-targets-desktop-and-gaming-use-while-unlocking-software-limitations
---

Otvorený grafický ovládač pre grafické karty Nvidia, ktorý bol pôvodne vytvorený pre operačný systém Linux, smeruje na platformu Windows. Projekt s názvom nvdriver prináša na Linuxe viaceré vylepšenia, pričom verzia určená pre Windows sa zameriava priamo na bežné používanie pracovnej plochy a hry. Zdroje uvádzajú, že ide o čistý open-source ovládač jadra napísaný v jazyku Rust, ktorý prekonáva pôvodné obmedzenia.

## Nové ciele pre systém Windows

Zatiaľ čo linuxová verzia tohto ovládača sa sústredí najmä na úlohy spojené s umelou inteligenciou a výpočtami na grafických kartách, port pre Windows má iné ambície. Podľa dostupných informácií z úložiska GitHub je hlavným zámerom zabezpečiť plynulú kompozíciu okien v systéme, podporu pre viacero monitorov, vysoké obnovovacie frekvencie, technológie HDR a VRR či G-Sync.

Dokumentácia projektu uvádza podporu pre architektúry od generácie Maxwell 1 až po pripravovanú architektúru Rubin, pričom zoznam zatiaľ neobsahuje priradené statusy pre jednotlivé čipy. Keďže projekt vznikol len nedávno a nemá za sebou žiadne oficiálne vydanie, vývojári aj používatelia si na reálne výsledky musia počkať.

## Čo ovládač prináša

Pôvodný ovládač pre Linux funguje ako čistý open-source ovládač pre jadro napísaný v jazyku Rust, ako ho opisujú jeho tvorcovia. Na starších podnikových kartách, ako bola napríklad Tesla V100, dokázal odomknúť dodatočnú šírku pásma videopamäte, pričom zvýšil taktovaciu frekvenciu VRAM z 877,5 MHz na 1 107 MHz, čo predstavuje nárast o 26 percent. Okrem toho odstraňuje obmedzenia pre NVENC, umožňuje komunikáciu typu Peer-to-Peer cez zbernicu PCIe a sprístupňuje ďalšie funkcie, ktoré boli doteraz blokované.

Zatiaľ čo umelá inteligencia a výpočtové úlohy zaznamenali na Linuxe veľké prínosy, hranie na Windows nemusí dosiahnuť rovnaké výsledky automaticky. Prechod na operačný systém Windows prináša výzvy v podobe nízkej latencie pri odosielaní príkazov a hardvérovej akcelerácie rozhraní Direct3D 11 a 12, Vulkan a OpenGL prostredníctvom čistých vrstiev používateľského režimu.

## Výzvy a ďalší vývoj

Aj keď sa open-source projekt spolieha na čistú implementáciu, čím sa vyhýba právnym problémom so spoločnosťou Nvidia, prináša to riziko problémov s kompatibilitou. Väčšina hier a desktopových aplikácií je totiž optimalizovaná a testovaná výhradne pre oficiálne ovládače.

Na dosiahnutie dobrého výkonu v hrách a aplikáciách bude nutné vykonať špecifické optimalizácie. Súčasné nástroje a rýchly vývoj podporovaný umelou inteligenciou však môžu napomôcť tomu, aby sa kompatibilita zlepšovala. Používatelia si tak budú musieť počkať na ďalší vývoj, kým sa najpopulárnejšie hry a aplikácie spustia na ovládači pre Windows aspoň v slušnej kvalite.
