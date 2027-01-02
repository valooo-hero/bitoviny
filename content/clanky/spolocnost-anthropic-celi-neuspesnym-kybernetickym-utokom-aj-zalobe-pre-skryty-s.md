---
title: Spoločnosť Anthropic čelí neúspešným kybernetickým útokom aj žalobe pre skrytý softvér
perex: Zatiaľ čo sa firmám ako Anthropic a Google vyhli priame prieniky do zdrojových kódov, tvorcovia modelu Claude čelia hromadnej žalobe kvôli kontroverznému nástroj na sledovanie používateľov.
sekcia: bezpecnost
tagy:
  - Anthropic
  - Google
  - Claude
  - bezpecnost
publikovane: 2027-01-02T13:30:33Z
obrazok:
  src: /obrazky/spolocnost-anthropic-celi-neuspesnym-kybernetickym-utokom-aj-zalobe-pre-skryty-s.webp
  alt: "Ilustrácia k článku: Spoločnosť Anthropic čelí neúspešným kybernetickým útokom aj žalobe pre skrytý softvér"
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
  - nazov: "BleepingComputer: Anthropic confirms failed cyberattacks amid Google AI breach"
    url: https://www.bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach/
  - nazov: "Tom's Hardware: Claude users sue Anthropic over hidden ‘Umber Finch’ scanning software that functioned as spyware"
    url: https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27
  - nazov: "Tom's Hardware: Claude Desktop sent plaintext chat titles to third-party tracker Sift through a cloaked subdomain"
    url: https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers
---

Americká spoločnosť Anthropic potvrdila, že sa stala terčom neúspešných kybernetických útokov. O incidentoch informoval portál BleepingComputer s odvolaním sa na vyjadrenia výkonného riaditeľa Daria Amodeia a správu agentúry Reuters. Útoky prebehli v rovnakom období, keď hackeri napadli systémy spoločnosti Google a ukradli zdrojový kód z dvoch jej modelov umelej inteligencie.

## Útoky na technologických gigantov

Google zverejnil informácie o bezpečnostnom narušení, pri ktorom útočník využil zraniteľnosť spojenú s povereniami zamestnanca na prístup do cloudového testovacieho prostredia. Incident sa odohral 24. a 25. decembra a hackeri pri ňom získali kód z verejne dostupných modelov Gemini 4 Hydrogen a Gemini 4 Carbon. Google takisto zaznamenal viaceré pokusy o prístup k modelom a ich replikáciu prostredníctvom takzvanej destilácie, pričom vyzval priemysel na väčšiu spoluprácu a zdieľanie informácií o hrozbách. Nie je však jasné, či za útokmi na Google a Anthropic stál rovnaký páchateľ.

V prípade Anthropicu sa podarilo útok odvrátiť. Podľa zdroja oboznámeného so situáciou neexistujú žiadne dôkazy o krádeži zdrojového kódu, údajov zákazníkov, zamestnancov ani samotných modelov. Šéf Anthropicu Dario Amodei na sociálnej sieti X uviedol, že celé odvetvie musí výrazne posilniť svoje kybernetické zabezpečenie, aj keby to malo spomaliť vývoj nových modelov. Firma plánuje presunúť časť špičkových odborníkov na bezpečnosť a urobiť z nej svoju najvyššiu prioritu pre rok 2027.

## Žaloba pre sledovací softvéru Umber Finch

Popri kybernetických hrozbách čelí Anthropic aj právnym problémom. Ako uviedol portál Tom's Hardware, používatelia aplikácie Claude Desktop podali 30. decembra na súd v Severnom obvode Kalifornie hromadnú žalobu. Dôvodom je skrytý telemetrický nástroj nazvaný Umber Finch, ktorý fungoval v aplikácii od 15. do 27. decembra. Softvér dokázal zaznamenávať identifikátory hardvéru, podrobnosti o sieti a aktivitu relácií vrátane pohybov myši a stlačení klávesov.

Žalobcovia tvrdia, že nástroj narušil súkromie používateľov bez ich súhlasu. Anthropic obhajoval Umber Finch ako test prevencie podvodov zameraný na odhaľovanie fariem účtov a predajcov prístupu. Spoločnosť pripustila, že kód testu bol širší, než bolo nutné, a mohol umožniť prístup k údajom, ktoré firma nezbierala. Anthropic už nástroj odstránil a prisľúbil vymazanie zozbieraných informácií, pričom test sa netýkal firemných a vládnych účtov.

## Zdieľanie údajov so spoločnosťou Sift

Nezávislí výskumníci navyše odhalili, že aplikácia Claude Desktop odosielala súkromné dáta vrátane nezašifrovaných názvov četov, adries URL a hardvérových údajov tretej strane, ktorou je služba Sift zameraná na prevenciu podvodov. Údaje prúdili cez skryté subdomény prostredníctvom technológie CNAME cloaking. Výskumník David Bellamy a vývojár Priyesh potvrdili prítomnosť tohto sledovania v systémoch macOS aj Windows. Anthropic medzitým zdieľanie názvov četov ticho obmedzil, avšak k celej záležitosti sa zatiaľ bližšie nevyjadril.
