---
title: Palo Alto Networks varuje pred útokmi na kritickú chybu vo firewalloch PAN-OS
perex: Zraniteľnosť v overovaní cez protokol SAML už aktívne zneužívajú útočníci. Zariadenia môžu vyradiť z prevádzky alebo ich prinútiť odosielať neoprávnené požiadavky.
sekcia: bezpecnost
tagy:
- Palo Alto Networks
- PAN-OS
- SAML
- zranitelnost
- kyberbezpecnost
publikovane: '2026-12-11T04:29:01+00:00'
obrazok:
  src: /obrazky/palo-alto-networks-varuje-pred-utokmi-na-kriticku-chybu-vo-firewalloch-pan-os.webp
  alt: 'Ilustrácia k článku: Palo Alto Networks varuje pred útokmi na kritickú chybu vo firewalloch PAN-OS'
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
- nazov: 'BleepingComputer: New Palo Alto Networks PAN-OS flaw actively targeted in attacks'
  url: https://www.bleepingcomputer.com/news/security/new-palo-alto-networks-pan-os-flaw-actively-targeted-in-attacks/
---

Spoločnosť Palo Alto Networks vydala bezpečnostné varovanie pred aktívnymi pokusmi o zneužitie vysoko závažnej zraniteľnosti vo svojom operačnom systéme PAN-OS, ktorý poháňa podnikové firewally. Bezpečnostná trhlina dostala označenie CVE-2026-0342 a útočníkom umožňuje vyradiť sieťové zariadenia z prevádzky alebo ich prinútiť komunikovať s internými systémami bez oprávnenia.

Podľa výrobcu už boli zaznamenané pokusy o útoky na neaktualizované zariadenia, ktoré nemali nasadené odporúčané ochranné opatrenia. Problém sa dotýka hardvérových aj virtuálnych sieťových prvkov.

## Ako zraniteľnosť funguje a čo hrozí

Podstatou problému je nesprávne overovanie kryptografického podpisu v rámci autentifikačného mechanizmu SAML (Security Assertion Markup Language). Na chybu upozornil interný výskumník Rotem Bar v spolupráci s bezpečnostnou firmou Hadrian a organizáciou OpenAI.

Útočník môže bezpečnostnú slabinu zneužiť tak, že na zraniteľné zariadenie odošle špeciálne upravenú odpoveď SAML. Tým získa schopnosť prinútiť firewall vykonávať neoprávnené požiadavky smerujúce na interné služby. Vážnym rizikom je aj odoprenie služby. Ako uvádza priamo Palo Alto Networks vo svojom bezpečnostnom bulletine, opakované pokusy o vyvolanie tohto stavu spôsobia reštart firewallu a jeho prepnutie do režimu údržby, čím sa preruší sieťová prevádzka. Zneužitie nevyžaduje žiadne predchádzajúce prístupové práva ani interakciu používateľa a jeho zložitosť je hodnotená ako nízka.

## Zasiahnuté zariadenia a rizikové služby

Zraniteľnosť sa týka hardvérových firewallov radu PA-Series, virtuálnych riešení VM-Series a správcovských zariadení Panorama v ich virtuálnej verzii aj v rade M-Series. Podmienkou zraniteľnosti je prevádzka dotknutých verzií systémov PAN-OS 10.2, 11.1, 11.2, 12.1 a 12.2.

Systém je náchylný na útok vtedy, ak má vytvorený autentifikačný profil SAML, ktorý je aktívne využívaný aspoň jednou z kľúčových sieťových služieb. Medzi ne patria portály GlobalProtect vrátane bezklientskej VPN, brány GlobalProtect, používateľský autentifikačný Captive Portal, pravidlá autentifikačných politík a samotné rozhrania pre správu firewallov a nástroja Panorama.

## Vydané opravy a dočasné riešenia

Palo Alto Networks už sprístupnila bezpečnostné záplaty v novších verziách PAN-OS 12.2.4-h5, 12.1.11-h1, 11.2.16-h4, 11.1.16-h8 a 10.2.18-h16. Ďalšie opravné balíčky pre staršie udržiavané verzie plánuje výrobca zverejniť 16. decembra.

Správcom sietí, ktorí nemôžu aktualizáciu aplikovať okamžite, výrobca dôrazne odporúča nahradiť autentifikáciu SAML inou metódou overovania na všetkých zasiahnutých službách. Zákazníci s predplatným balíka Threat Prevention môžu ako ochranu aktivovať pravidlá Threat ID 510056, 510059 a 510060, ktoré však vyžadujú zapnuté dešifrovanie prevádzky SSL. Ako čiastočné zmiernenie rizika výrobca odporúča obmedziť prístup ku Captive Portalu a správcovským rozhraniam výhradne na dôveryhodné interné IP adresy.
