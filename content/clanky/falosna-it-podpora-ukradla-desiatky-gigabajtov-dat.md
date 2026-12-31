---
title: Falošná IT podpora ukradla desiatky gigabajtov dát
perex: Útočníci zneužili techniky sociálneho inžinierstva a nástroj SynkLoader, pričom z firmy exfiltrovali obrovský objem dát do cloudu.
sekcia: bezpecnost
tagy:
- kyberbezpecnost
- SynkLoader
- socialne inzinierstvo
- Unit 42
- Azure
publikovane: '2026-12-31T04:28:04+00:00'
obrazok:
  src: /obrazky/falosna-it-podpora-ukradla-desiatky-gigabajtov-dat.webp
  alt: 'Ilustrácia k článku: Falošná IT podpora ukradla desiatky gigabajtov dát'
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
- nazov: 'BleepingComputer: Fake IT support hackers moved 44 GB of data to the cloud in 80 minutes'
  url: https://www.bleepingcomputer.com/news/security/fake-it-support-hackers-moved-44-gb-of-data-to-the-cloud-in-80-minutes/
---

Skupina kybernetických útočníkov využívajúca varianty škodlivého softvéru SynkLoader v kampaniach maskovaných ako falošná IT podpora dokázala z jedinej organizácie exfiltrovať viac ako 43 gigabajtov dát za približne 80 minút. Na incident upozornili výskumníci z divízie Unit 42 spoločnosti Palo Alto Networks, ktorí sledovali túto aktivitu medzi 20. novembrom a 10. decembrom.

## Priebeh útokov a sociálne inžinierstvo

Tendencia útočníkov spočívala v cielenom oslovovaní zamestnancov prostredníctvom externých četov a hlasových hovorov. Obete boli oklamané tak, že spustili nástroje na vzdialenú podporu, rôzne škodlivé payloady a shell príkazy. V jednom z narušení dňa 20. novembra stiahol shell príkaz zo úložiska Azure skript s názvom DefenderUpdate.bat. Tento skript rozbalil prenosnú kópiu jazyka Python do deväťmiestneho priečinka s náhodným názvom v adresári %LOCALAPPDATA%.

Po inštalácii viacerých balíkov skript potichu spustil zadné dvierka SynkLoader pod menom nn.py, pričom využil oficiálny spúšťací súbor systému Windows pythonw.exe. Útočník následne pridal naplánované úlohy s náhodnými názvami a použité boli aj skryté shelly na zoznamovanie adresárov. Pri ďalšom incidente 10. decembra výskumníci zistili, že po relácii vzdialenej podpory bol použitý nástroj msiexec.exe na spustenie škodlivého inštalátora označovaného ako FactAuth, ktorý taktiež spustil SynkLoader.

## Využitie verejnej siete Ethereum

Verzia spojená s inštalátorom FactAuth obsahovala zaujímavý prvok. Podľa zistení Unit 42 dopytovala verejnú testovaciu sieť Ethereum s názvom Sepolia prostredníctvom legálnej služby. Meno FactAuth bolo pritom zdokumentované už v predchádzajúcej kampani. V októbri správca spravovaných služieb Tuxxin uviedol, že toto označenie sa spája s inštalátorom netpatch.msi, ktorý využíval podobný inštalačný reťazec vrátane rovnakého deväťmiestneho priečinka, rovnakých piatich balíkov Pythonu a súboru s adresou príkazového servera stiahnutého zo smart kontraktu v sieti Sepolia.

V súvislosti s počtom zasiahnutých organizácií výskumníci potvrdili tri prieniky v jednej firme, zatiaľ čo systémy v dvoch ďalších sa pripájali na staging hostiteľov a infraštruktúru velenia a riadenia útočníka. Celkový rozsah kampane však zostáva nejasný.

## Exfiltrácia cez nástroj od Microsoftu

Počas dvoch incidentov koncom novembra a v decembri spustil útočník identický príkaz pomocou nástroja AzCopy, čo je oficiálna utilita spoločnosti Microsoft určená na presun dát do a z úložiska Azure. Hoci to správa Unit 42 priamo neuvádza, nástroje tohto druhu v minulosti zneužívali aj gangy zamerané na ransomvér a vydieranie dát.

Samotný proces zberu údajov sa zameral na súbory modifikované od 1. januára 2019 naprieč 28 príponami súborov. Tie zahŕňali poštové schránky Outlooku, dokumenty Office, databázové zálohy, súbory QuickBooks a výkresy programu AutoCAD. Za zhruba 80 minút tak útočník nahral približne 43,8 GB údajov do cloudového úložiska Azure.

Samotný malvér SynkLoader bol prvýkrát zdokumentovaný v auguste kyberbezpečnostnou spoločnosťou Expel, keď útočník použil Microsoft Teams na vydávanie inštalátora za čistič pre PowerShell. Bezpečnostné spoločnosti prisudzujú tento nástroj s nízkou až strednou istotou ransomvérovej skupine alebo brokerovi, ktorý predáva prístup do sietí.
