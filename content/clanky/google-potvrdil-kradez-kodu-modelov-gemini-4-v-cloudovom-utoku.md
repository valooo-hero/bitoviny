---
title: Google potvrdil krádež kódu modelov Gemini 4 v cloudovom útoku
perex: Google uviedol, že počas Vianoc došlo k narušeniu cloudového testovacieho prostredia, kde útočník ukradol časť kódu modelov Gemini 4 Hydrogen a Carbon. Spoločnosť tvrdí, že neboli zaznamenané žiadne známky manipulácie modelov ani úniky zákazníckych dát.
sekcia: bezpecnost
tagy:
  - Google
  - Gemini
  - kyberneticka-bezpecnost
  - hackeri
  - SEC
publikovane: 2026-12-31T10:48:14Z
obrazok:
  src: /obrazky/google-potvrdil-kradez-kodu-modelov-gemini-4-v-cloudovom-utoku.webp
  alt: "Ilustrácia k článku: Google potvrdil krádež kódu modelov Gemini 4 v cloudovom útoku"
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
  - nazov: "BleepingComputer: Google confirms hackers stole Gemini 4 AI model code in breach"
    url: https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/
  - nazov: "Engadget: Google says a hacker stole code from two of its Gemini AI models"
    url: https://www.engadget.com/2358887/google-says-a-hacker-stole-code-from-two-of-its-gemini-ai-models/
---

Google v utorok prostredníctvom formulára 8-K pre U.S. Securities and Exchange Commission (SEC) zverejnil informáciu o kybernetickom incidente, ktorý sa odohral počas vianočných sviatkov 24. a 25. decembra 2026. Útočník využil zraniteľnosť spojenú so zamestnaneckými povereniami a prenikol do samostatného cloudového testovacieho prostredia. V tomto prostredí boli uložené zdrojové kódy dvoch verejne dostupných modelov umelej inteligencie Gemini 4 Hydrogen a Gemini 4 Carbon. Útočník si odcudzil časť tohto kódu, pričom Google nezverejnil presné detaily o tom, aké veľké množstvo kódu bolo stiahnuté alebo či útočník získal prístup k základnej architektúre modelov.

## Opatrenia a vyjadrenia Googlu

Google okamžite zablokoval prístup útočníka do testovacieho prostredia a začal vyšetrovanie v spolupráci s orgánmi činnými v trestnom konaní. V stručnom blogovom príspevku spoločnosť uviedla, že nie sú žiadne známky manipulácie modelov, zapojenia insiderov ani neoprávneného prístupu k zákazníckym, používateľským alebo tréningovým dátam. Spoločnosť tiež zdôraznila, že neexistuje žiaden dôkaz o tom, že by páchateľ získal prístup k iným modelom, vrátane nepublikovaných ponúk novej generácie. Produkty a operácie Googlu naďalej fungujú normálne. Skutočnosť, že terčom útoku bol model Gemini 4 Carbon, je významná, keďže Google cez víkend oznámil, že do modelov Carbon a Neon pridá silnejšie ochranné prvky, ktoré majú zabrániť ich použitiu pri prelamovaní bežných kryptografických schém.

## Širší kontext AI-poháňaných hrozieb

Incident zapadá do väčšieho rámca udalostí, keďže Google v utorok uviedol, že v poslednom období zaznamenal viacero pokusov o získanie prístupu k modelom umelej inteligencie, ich replikáciu prostredníctvom distillácie alebo krádež kódu v spoločnostiach zaoberajúcich sa AI. Tento vývoj prichádza v čase nárastu kybernetických útokov v záverečných mesiacoch roku 2026, ktoré využívajú AI-poháňané ofenzívne rámce ako ARTEX a Cairn. Tieto nástroje automatizujú objavovanie zraniteľností, ich zneužívanie a získavanie počiatočného prístupu. Začiatkom decembra americká agentúra CISA varovala pred využívaním takýchto nástrojov útočníkmi cielenými na vládne agentúry a organizácie kritickej infraštruktúry. Nedávne AI-poháňané útoky zasiahli aj Americké ministerstvo spravodlivosti, výrobcov polovodičov a technologické spoločnosti, hoci Google nepotvrdil, či boli pri jeho napadnutí použité práve takéto nástroje.

## Reakcia a budúce kroky

Google uviedol, že sa snaží tieto kampane blokovať prostredníctvom automatizovanej detekcie, anti-distillation vzoriek, rýchleho vymáhania účtov a bezpečnostných kontrol implementovaných v rámci svojho programu Secure AI Framework (SAIF). Spoločnosť súčasne zdôraznila potrebu kolektívnej obrany a spolupráce medzi AI laboratóriami, vrátane zdieľania informácií o hrozbách, koordinácie s partnermi, obmedzovania zneužívania a posilňovania obrany na celoštandardnej úrovni.

## Čo to znamená pre používateľov a priemysel

Pre používateľov Googlu a pre širší technologický sektor incident podčiarkuje, že aj najväčšie AI platformy čelia sofistikovaným hrozbám v oblasti vývojových prostredí. Zatiaľ neboli zaznamenané žiadne dopady na koncové služby, no odcudzenie kódu modelov otvára otázky o ochrane duševného vlastníctva v odvetví. Google preto apeluje na spoločnú obranu celého odvetvia a zvyšovanie latky kybernetickej bezpečnosti.
