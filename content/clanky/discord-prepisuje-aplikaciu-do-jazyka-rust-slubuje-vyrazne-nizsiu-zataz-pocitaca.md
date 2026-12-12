---
title: Discord prepisuje aplikáciu do jazyka Rust, sľubuje výrazne nižšiu záťaž počítača
perex: Komunikačná platforma testuje projekt Phoenix, ktorý nahrádza pôvodný rámec Electron. Nová verzia spotrebuje podstatne menej operačnej pamäte a spúšťa sa za zlomok sekundy.
sekcia: softver
tagy:
- Discord
- Rust
- Electron
- optimalizácia
- aplikácie
publikovane: '2026-12-12T04:26:09+00:00'
obrazok:
  src: /obrazky/discord-prepisuje-aplikaciu-do-jazyka-rust-slubuje-vyrazne-nizsiu-zataz-pocitaca.webp
  alt: 'Ilustrácia k článku: Discord prepisuje aplikáciu do jazyka Rust, sľubuje výrazne nižšiu záťaž počítača'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
zdroje:
- nazov: 'Tom''s Hardware: Discord rebuilt using Rust to reduce impact on PC resources and gaming performance'
  url: https://www.tomshardware.com/software/applications/discord-rebuilt-using-rust-to-reduce-impact-on-pc-resources-and-gaming-performance-early-access-program-up-to-10x-less-resource-intensive-using-less-ram-and-cpu
- nazov: 'Ars Technica: Discord is ditching Electron for a new Rust-based client'
  url: https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client/
---

Komunikačná služba Discord začala s postupným testovaním kompletne prepracovanej aplikácie s kódovým označením Project Phoenix. Vývojári sa rozhodli opustiť dlhoročnú platformu Electron a celý klientsky softvér prepísali od základov do programovacieho jazyka Rust. Cieľom je zásadne znížiť nároky na procesor a operačnú pamäť, čo ocenia najmä hráči na menej výkonných počítačoch, ktorým doterajší klient znižoval snímkovú frekvenciu v hrách.

## Rozlúčka s Electronom v prospech rýchlosti

Doterajšia aplikácia fungovala na báze otvoreného rámca Electron. Ten umožňuje vytvárať multiplatformové programy pre Windows, macOS aj Linux pomocou bežných webových technológií, ako sú JavaScript, HTML a CSS. Vývojárom to výrazne zjednodušovalo zdieľanie kódu medzi desktopovou a webovou verziou. Electron však so sebou nesie vysokú daň v podobe integrovaných balíkov Chromium a Node.js, ktoré so zväčšujúcim sa rozsahom a zložitosťou serverov neúmerne zaťažovali systémové prostriedky.

Prechod na programovací jazyk Rust prináša diametrálne odlišnú architektúru. Na rozdiel od iných prostredí Rust nevyužíva takzvaný garbage collector, teda proces na pozadí, ktorý vyhľadáva a uvoľňuje nepoužívanú pamäť, no zároveň spotrebováva výkon procesora. Namiesto toho stavia na prísnom systéme vlastníctva pamäte a kompiluje sa priamo do natívneho strojového kódu bez nutnosti interpretácie. Pre Discord nejde o neznámy nástroj. Ako pripomenul portál Ars Technica, spoločnosť už v roku 2020 prepísala do Rustu časť backendových služieb, pretože pôvodný jazyk Go spôsoboval kvôli správe pamäte výkyvy v latencii. Rust neskôr nasadila aj pri technológii prenosu videa Go Live.

## Masívny pokles spotreby RAM a bleskový štart

Podľa prvých ukazovateľov môže byť nová architektúra až desaťnásobne menej náročná na hardvér. Kým pôvodná aplikácia bežne zaberala stovky megabajtov, Discord tvrdí, že verzii Phoenix postačí približne 200 megabajtov operačnej pamäte. Nezávislý test používateľa s prezývkou SynezOS na sieti X dokonca ukázal pokles využitia RAM z pôvodných 607 megabajtov na 58 megabajtov.

Výrazné rozdiely sa prejavili aj pri rýchlosti štartu. Na základe demonštračných videí Discordu trvalo otvorenie pôvodnej aplikácie na notebooku ThinkPad 5,55 sekundy, kým Project Phoenix nabehol za 33 milisekúnd. Mobilná verzia zaznamenala podobný posun, keď sa čas spustenia skrátil zo 4,22 sekundy na 49 milisekúnd.

## Skorý prístup zatiaľ pre vybraných predplatiteľov

Novú verziu si v súčasnosti môžu vyskúšať predplatitelia programu Nitro na systémoch Windows, macOS, Linux, iOS aj Android. Používatelia lacnejšieho balíka Nitro Basic do testovania zaradení nie sú, no firma plánuje zapojiť malé percento neplatiacich používateľov formou A/B testovania. Testujúci môžu kedykoľvek voľne prepínať medzi starou a novou verziou bez straty správ či nastavení.

Presný termín vydania pre širokú verejnosť zatiaľ stanovený nebol a Discord hovorí len o sprístupnení v momente, „keď bude hotový“. Novinku v budúcnosti bezplatne dostanú všetci používatelia.
