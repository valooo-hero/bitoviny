---
title: Utečie celá umelá inteligencia do jediného QR kódu?
perex: Výskumníci z Nepálu úspešne vtlačili celý model na prevod textu na reč do štandardného QR kódu. Celá technológia má veľkosť 2 795 bajtov.
sekcia: ai
tagy:
  - AI
  - QR kód
  - text-to-speech
  - Ampixa Labs
publikovane: 2026-12-26T12:41:08Z
obrazok:
  src: /obrazky/utecie-cela-umela-inteligencia-do-jedineho-qr-kodu.webp
  alt: "Ilustrácia k článku: Utečie celá umelá inteligencia do jediného QR kódu?"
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
  - nazov: "Tom's Hardware: AI lab crams an entire text-to-speech AI into a 2,795-byte QR code"
    url: https://www.tomshardware.com/tech-industry/artificial-intelligence/nepal-based-ai-lab-squeezes-a-text-to-speech-model-into-a-single-qr-code-all-2-795-bytes-load-from-the-square-itself-with-no-model-download
---

Tím výskumníkov s názvom Ampixa Labs pôsobiaci v Nepáli dokázal umiestniť kompletný model umelej inteligencie určený na prevod textu na reč do jediného QR kódu. Ako uviedol portál Tom's Hardware, tento netradičný projekt nesie názov sanoTTS, pričom slovo „sano“ znamená v nepálčine „malý“. Celý model zaberá iba 2 795 bajtov a obsahuje 8 979 parametrov.

## Ako funguje model v kóde

Samotný QR kód v tomto prípade neslúži len ako bežný odkaz, ale priamo obsahuje dáta modelu. Funguje to tak, že kód predstavuje dlhú internetovú adresu, za ktorej mriežkovým symbolom sa nachádza zabalený model. Prehliadače túto časť adresy zvyčajne neodosielajú na server. Tvorcovia dosiahli takúto extrémnu úsporu miesta najmä vďaka tomu, že každučké číslo stlačili zo štandardných 16 bitov na priemerne 2,5 bitu. Zmenšený hlas tak klesol z pôvodných 18,3 kilobajtu na menej než 2,8 kilobajtu.

Model pritom nevytvára zvuk priamo. Namiesto toho určuje trvanie jednotlivých zvukov reči, ich výšku a tón, pričom výsledný hlas dokáže preložiť zvukový kód. Vývojár označil tento prístup za „čistú hračku“ alebo gimmick. Hlavnou motiváciou nie je ukladanie modelov do QR kódov, ale ich dostatočné zmenšenie pre malé zariadenia, napríklad pre lacné mikročipy.

## Výzva s výslovnosťou a testovanie

Model rozumie zvukom reči, avšak nerozumie samotnému pravopisu. Na prevod konkrétneho anglického slova na zvuky, ktoré človek vysloví, preto vývojári využili open-source program eSpeak NG s veľkosťou 11,6 megabajtu. O niečo neskôr pribudol dokonca druhý QR kód s veľkosťou ďalších 2 795 bajtov, ktorý obsahoval pravidlá anglickej výslovnosti. Spolu tak oba kódy zaberajú 5 590 bajtov.

Pri testovaní čítalo hlasové zariadenie dvesto anglických viet, pričom softvér na rozpoznávanie reči zaznamenával chyby. Verzia s jedným kódom a programom eSpeak NG dosiahla chybovosť 11,04 percenta. Použitie druhého QR kódu na čítanie textu túto chybovosť zvýšilo na 19,26 percenta. Na porovnanie, väčšia verzia modelu so zhruba 110 000 parametrami dosiahla chybovosť na úrovni 3,89 percenta a prirodzenejšie hodnotenia.

## Budúcnosť a reálne využitie

Aj keď ukladanie modelov do QR kódov slúži primárne na demonštráciu možností, reálnym cieľom tímu je nasadenie technológie na drobné čipy, ako je napríklad lacný mikroprocesor ESP32-S3. Ten stojí približne tri doláre a model na ňom dokáže bežať dokonca rýchlejšie než v reálnom čase. Novšie vydania projektu od Ampixa Labs medzitým pokrývajú už 30 jazykov a využívajú väčšie a kvalitnejšie hlasy.
