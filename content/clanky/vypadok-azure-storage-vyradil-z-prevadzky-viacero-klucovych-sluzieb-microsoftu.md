---
title: Výpadok Azure Storage vyradil z prevádzky viacero kľúčových služieb Microsoftu
perex: Chybná softvérová aktualizácia spôsobila celosvetové zlyhanie úložnej infraštruktúry Microsoft Azure s výnimkou Číny. Incident dočasne zasiahol vyše tucet nadväzujúcich služieb vrátane databáz.
sekcia: biznis
tagy:
- Microsoft
- Azure
- cloud
- výpadok
- IT infraštruktúra
publikovane: '2026-12-14T04:24:59+00:00'
obrazok:
  src: /obrazky/vypadok-azure-storage-vyradil-z-prevadzky-viacero-klucovych-sluzieb-microsoftu.webp
  alt: 'Ilustrácia k článku: Výpadok Azure Storage vyradil z prevádzky viacero kľúčových služieb Microsoftu'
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
- nazov: 'The Register: Microsoft has broken its own cloud again – this time Azure storage, and a dozen downstream services'
  url: https://www.theregister.com/off-prem/2026/12/13/microsoft-has-broken-its-own-cloud-again-this-time-azure-storage-and-a-dozen-downstream-services/5316267
---

Približne o 17:30 UTC zaznamenala spoločnosť Microsoft rozsiahly výpadok svojej cloudovej platformy Azure. Problém vznikol priamo v infraštruktúre Azure Storage a zasiahol viacero svetových regiónov. Výpadok sa dotkol všetkých lokalít s výnimkou Číny.

## Reťazová reakcia zasiahla dvanásť služieb

Pretože úložisko tvorí základný stavebný kameň mnohých ďalších systémov, zlyhanie Azure Storage vyvolalo kaskádovú reakciu. Podľa oficiálnej stavovej stránky Microsoftu sa nedostupnými stali najmenej dvanásť nadväzujúcich služieb.

Medzi zasiahnutými nástrojmi boli napríklad Azure SQL Database, virtuálne počítače (Virtual Machines), Azure Cosmos DB či zálohovacia služba Azure Backup. Problémy zaznamenali aj používatelia platforiem Azure Container Registry, Azure Data Explorer, EventHubs, KeyVault, Logic Apps, Service Bus, Virtual Machine Scale Sets a Web Apps. Ako upozornil portál The Register, zákazníci tak stratili prístup k dátam aj bežiacim výpočtovým kapacitám.

## Zlyhanie spôsobil hostiteľský agent

Podľa vyjadrenia Microsoftu bola príčinou zlyhania chyba v softvérovom komponente RDAgent, ktorý funguje ako hostiteľský agent a riadi servery zabezpečujúce prevádzku Azure Storage. Tento nástroj neočakávane ukončoval svoju činnosť alebo sa nedokázal spustiť. Dotknuté servery následne prešli do chybového stavu a prestali spracovávať požiadavky na ukladanie údajov.

Analýza odhalila príznaky poškodenia pamäte vnútri hostiteľského agenta. Problém zrejme vyvolala nedávna softvérová alebo konfiguračná zmena obsahujúca chybu. Po tom, ako inžinieri pozastavili nasadzovanie aktualizácií, sa miera zlyhaní serverov stabilizovala. Microsoft zdôraznil, že incident nebol spôsobený kybernetickým útokom a používateľské dáta nie sú v ohrození.

## Priebeh obnovy a opakujúce sa výpadky

Technické tímy Microsoftu pripravili a otestovali postup obnovy, ktorý agenta opravuje bez nutnosti reštartovania celých serverov. Tento proces začala spoločnosť automatizovať a aplikovať paralelne naprieč celou zasiahnutou infraštruktúrou, aby skrátila čas nedostupnosti.

Predbežný odhad úplnej obnovy pre všetkých zákazníkov stanovil Microsoft na minimálne tri hodiny, pričom regióny North Central US a West Central US sa podarilo plne sfunkčniť pred 23:40 UTC. „Vieme, aké je to rušivé, a naliehavo pracujeme na vyriešení,“ uviedol hovorca Microsoftu pre The Register.

Tento incident nadväzuje na sériu nedávnych prevádzkových zlyhaní. Mesiac pred touto udalosťou vyradila chybná aktualizácia platformu Office 365, v októbri spôsobil zmenený kód nefunkčnosť Exchange Admin Center a v septembri narušila aktualizácia hybridné cloudy Microsoftu.
