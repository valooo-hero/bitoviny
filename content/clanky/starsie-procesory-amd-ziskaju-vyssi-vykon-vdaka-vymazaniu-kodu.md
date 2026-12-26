---
title: Staršie procesory AMD získajú vyšší výkon vďaka vymazaniu kódu
perex: Už čoskoro prichádzajúca verzia jadra Linux prináša zaujímavú optimalizáciu pre procesory AMD architektúr Zen 1 až Zen 4. Odstránením prebytočných kontrol sa zrýchlia niektoré operácie s pamäťou.
sekcia: softver
tagy:
- AMD
- Linux
- Procesory
- Softvér
publikovane: '2026-12-26T04:28:05+00:00'
obrazok:
  src: /obrazky/starsie-procesory-amd-ziskaju-vyssi-vykon-vdaka-vymazaniu-kodu.webp
  alt: 'Ilustrácia k článku: Staršie procesory AMD získajú vyšší výkon vďaka vymazaniu kódu'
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
- nazov: 'Tom''s Hardware: AMD Zen 1 to Zen 4 CPUs to get performance boost after 67 lines of Linux code deleted'
  url: https://www.tomshardware.com/software/linux/amd-zen-1-to-zen-4-cpus-to-get-performance-boost-after-67-lines-of-linux-code-deleted-certain-memory-operations-up-to-8-percent-faster-with-no-new-code-added
---

Budúca verzia operačného systému Linux s označením 7.5 prinesie zaujímavé vylepšenie pre majiteľov procesorov od spoločnosti AMD. Vďaka novej úprave, ktorá vychádza zo zmeny v zdrojovom kóde, dôjde k zrýchleniu určitých operácií správy pamäte až o osem percent. Na novinku upozornil portál Tom's Hardware, pričom celá optimalizácia spočíva v jednoduchom odstránení prebytočných riadkov.

## Menej kódu znamená rýchlejšiu prácu

Za touto zmenou stojí inžinier spoločnosti Meta Kiryl Shutsemau, ktorý pripravil špeciálnu opravu. Tá nesie názov x86/mm: Remove the zapped-entry checks a jej hlavnou úlohou je odstránenie 67 riadkov kódu. Tieto riadky obsahovali nadbytočné kontroly, ktoré priamo zaťažovali procesory s aktívnym bezpečnostným opatrením SafeRET.

Ako vysvetlil autor patchu, samotné kontroly by v bežných konfiguráciách bez ladiacich nástrojov mali byť prázdne, no volania funkcií v kóde naďalej zostávali. Pri zapnutej mitigarčnej technológii SRSO tak dochádzalo k nesprávnym predikciám vetvenia pri každom takomto volaní, čo zbytočne spomaľovalo systém. Odstránením týchto zbytočných krokov sa správa pamäte na procesoroch s architektúrami Zen 1, Zen 2, Zen 3 a Zen 4 výrazne zefektívnila bez toho, aby bolo nutné pridávať akýkoľvek nový kód.

## Výsledky testovania a bezpečnostný kontext

Kiryl Shutsemau testoval novú opravu vo virtuálnom prostredí KVM na systéme založenom na architektúre Zen 4 so zapnutou ochranou SafeRET. Po aplikovaní zmeny zaznamenal osempercentný nárast rýchlosti pri operácii MADV_DONTNEED na zdieľanej pamäti. Operácie s anonymnou pamäťou boli rýchlejšie o šesť percent a funkcia munmap() zrýchlila o päť percent. Na transparentné obrovské stránky pamäte však táto zmena nemala žiadny vplyv.

Server Phoronix vo svojej správe pripomína, že tieto čísla nepredstavujú celkový nárast výkonu procesora alebo operačnej pamäte a reálny dopad na bežné používanie sa ešte len ukáže. Bezpečnostná zraniteľnosť Inception od AMD v minulosti vzbudila veľký rozruch, pričom oficiálna bezpečnostná záplata pre Linux priniesla v extrémnych testoch, ako bol napríklad MariaDB, prepad výkonu až o 54 percent. Nový patch pritom túto bezpečnostnú ochranu neodstraňuje, ale eliminuje chyby predikcie vetvenia, ktoré vznikajú pri spracovaní veľkého množstva pamäte.

## Čo to znamená pre používateľov

Zlepšenie výkonu pocítia iba tie systémy, ktoré už majú bezpečnostné opatrenia aktívne zapnuté. Zariadenia, ktoré fungujú s vypnutými mitigačnými opatreniami, žiadnu zmenu nezaznamenajú. Oprava bola úspešne začlenená do vývojového stromu verzie Linux 7.5. Pre bežných používateľov Linuxu to znamená, že po aktualizácii systému na novú verziu jadra získajú efektívnejšiu správu pamäte na starších generáciách procesorov AMD postavených na architektúrach Zen až Zen 4.
