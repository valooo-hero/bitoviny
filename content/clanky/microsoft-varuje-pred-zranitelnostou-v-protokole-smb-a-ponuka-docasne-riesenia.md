---
title: Microsoft varuje pred zraniteľnosťou v protokole SMB a ponúka dočasné riešenia
perex: Nezáplatovaná chyba v protokole SMB 3.1.1 umožňuje útočníkom čítať, meniť alebo mazať zdieľané súbory bez platného účtu. Microsoft zatiaľ vydal odporúčané postupy na zmiernenie rizika.
sekcia: bezpecnost
tagy:
- Microsoft
- Windows
- SMB
- CVE-2026-126983
- Samba
publikovane: '2026-12-25T04:26:41+00:00'
obrazok:
  src: /obrazky/microsoft-varuje-pred-zranitelnostou-v-protokole-smb-a-ponuka-docasne-riesenia.webp
  alt: 'Ilustrácia k článku: Microsoft varuje pred zraniteľnosťou v protokole SMB a ponúka dočasné riešenia'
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
- nazov: 'BleepingComputer: Microsoft shares mitigations for unpatched Windows SMB flaw'
  url: https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/
---

Spoločnosť Microsoft vydala varovanie pred závažnou nezáplatovanou chybou v sieťovom protokole Server Message Block (SMB). Zraniteľnosť, ktorá dostala označenie CVE-2026-126983, sa týka implementácie protokolu SMB 3.1.1 a vystavuje riziku viaceré vydania systému Windows 11 od verzie 23H2 vyššie, ako aj servery Windows Server 2022 a 2025. Problém pôvodne nahlásil tím projektu Samba a bezpečnostný tím Samba už začiatkom decembra uverejnil opravy pre systémy Linux.

## Podstatou problému je opätovné použitie nonce

Podľa oficiálneho vyhlásenia Microsoftu vyplýva táto chyba vysokej závažnosti z opätovného použitia takzvaného nonce pri väzbách relácií. Útočník, ktorý dokáže úspešne zachytiť sieťovú premávku obete na relácii využívajúcej podpisový algoritmus AES-GMAC, môže vytvoriť falošné, avšak platne podpísané požiadavky a odpovede SMB. Na tento útok pritom útočník nepotrebuje žiadny účet na napadnutom serveri.

„Útočník by potom mohol čítať, upravovať alebo mazať akékoľvek súbory, ku ktorým má prihlásený používateľ prístup,“ varoval Microsoft v stredu vo svojom bezpečnostnom oznámení. Systémy, ktoré nevyužívajú podpisový algoritmus AES-GMAC, týmto problémom nie sú ohrozené. Microsoft zároveň eviduje túto zraniteľnosť ako verejne zverejnenú, pričom zneužitie v praxi zatiaľ nebolo zaznamenané a samotná pravdepodobnosť zneužitia je hodnotená ako menej pravdepodobná.

## Dočasné opatrenia a ich obmedzenia

Kým Microsoft pracuje na oficiálnych bezpečnostných aktualizáciách pre dotknuté klientske a serverové platformy, správcovia IT si môžu pomôcť dočasnými zmierňujúcimi opatreniami. Spoločnosť upozorňuje, že každé z riešení prináša určitý kompromis medzi výkonom, funkcionalitou a ochranou, preto je nutné vybrať možnosť vhodnú pre dané prostredie.

Prvou možnosťou je vynútenie šifrovania SMB, čo chráni prenášané dáta, ale znemožní prístup starším klientom bez podpory SMB 3.0 alebo novšej verzie. Druhou možnosťou je odstránenie algoritmu AES-GMAC zo zoznamu podpisových algoritmov, čím sa prejde na bezpejší algoritmus AES-CMAC. Toto nastavenie sa však nesmie použiť na systémoch využívajúcich technológiu RDMA, pretože inak hrozí pád systému a takzvaná modrá obrazovka. Tretou možnosťou je úplné vypnutie funkcie SMB Multichannel, čo eliminuje cestu útoku, ale výrazne zníži výkon vo vícejadrových sieťových a RDMA prostrediach.

## Odporúčania pre správcov sietí

Ako dodatočné opatrenie na zníženie rizika odporúča Microsoft obmedziť sieťovú premávku na porte TCP 445 iba na dôveryhodné sieťové segmenty. Toto obmedzenie znižuje expozíciu voči útokom, aj keď samotnú zraniteľnosť úplne neodstráni. Po budúcom vydaní oficiálnej záplaty by mali správcovia opätovne prehodnotiť, či je nutné ponechať dočasné reštrikcie v platnosti. Na vývoji opráv okrem Microsoftu spolupracovali aj experti vrátane Stefana Metzmachera z tímu Samba a Dava Aitela, kybernetického CTO spoločnosti OpenAI Global Government.
