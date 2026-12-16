---
title: Trend Micro hlási únik dát po zneužití kritickej chyby v Microsoft IIS
perex: Kybernetická spoločnosť Trend Micro potvrdila únik údajov z partnerského portálu po masívnom zneužití nebezpečnej zraniteľnosti v platforme Microsoft IIS.
sekcia: bezpecnost
tagy:
- Trend Micro
- NemesIIS
- kyberbezpecnost
- zranitelnost
publikovane: '2026-12-16T04:42:02+00:00'
obrazok:
  src: /obrazky/trend-micro-hlasi-unik-dat-po-zneuziti-kritickej-chyby-v-microsoft-iis.webp
  alt: 'Ilustrácia k článku: Trend Micro hlási únik dát po zneužití kritickej chyby v Microsoft IIS'
  popisok: Ilustračný obrázok.
  kredit: Bitoviny / FLUX.1-schnell
  licencia: vygenerované AI
  ai: true
redaktori:
  autor: klara
  factcheck: tomas
  korektura: ciarka
zdroje:
- nazov: 'BleepingComputer: Trend Micro discloses data breach after NemesIIS attacks'
  url: https://www.bleepingcomputer.com/news/security/trend-micro-discloses-data-breach-after-nemesiis-attacks/
- nazov: 'BleepingComputer: Hackers automate NemesIIS exploitation with self-spreading malware'
  url: https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/
- nazov: 'The Register: NemesIIS worm comes alive, hunts and infects unpatched Microsoft IIS servers'
  url: https://www.theregister.com/security/2026/12/15/nemesiis-worm-comes-alive-hunts-and-infects-unpatched-microsoft-iis-servers/5316807
---

Spoločnosť Trend Micro varuje pred únikom dát po tom, čo útočníci zneužili široko cielenú zraniteľnosť v rozhraní Microsoft IIS známu ako NemesIIS. Kritická chyba má označenie CVE-2026-142748 a od svojho zverejnenia 8. decembra čelí masívnemu zneužívaniu v útokoch, ktoré ohrozujú tisíce serverov po celom svete.

## Útok na Trend Micro a uniknuté údaje

V bezpečnostnom oznámení zverejnenom na japonskom webe Trend Micro potvrdila, že patrila medzi zasiahnuté organizácie. Firma identifikovala viac ako 50-tisíc aktív v rámci svojej korporátnej skupiny, ktoré boli zraniteľnosťou potenciálne dotknuté, a prijala obranné opatrenia. Hoci spoločnosť útoky v počiatočnej fáze zachytila, útočníkom sa podarilo ukradnúť informácie zákazníkov z jedného z ovplyvnených serverov.

Kompromitovaný server slúžil ako zdrojový server pre Japonsko a incident odhalili počas snáh o záplatovanie. Medzi exponované dáta patrili mená, priezviská, názvy spoločností, e-mailové adresy, používateľské mená a prihlasovacie heslá do partnerského portálu firmy. Portál slúži partnerom na prístup k predajným nástrojom, školeniam či licenčným informáciám. Trend Micro resetovala všetky dotknuté heslá a zatiaľ nezaznamenala neoprávnené prihlásenia.

## Celosvetová hrozba a červ NemesIIS Autohunt

Zraniteľnosť NemesIIS predstavuje chybu vzdialeného spúšťania kódu s maximálnym skóre závažnosti 9,8, pričom ovplyvňuje webové servery Microsoft IIS a framework ASP.NET. Objavil ju bezpečnostný výskumník Adam Kues zo spoločnosti Searchlight Cyber za pomoci modelov umelej inteligencie Daybreak od OpenAI. Ako uviedol Marcus Hutchins, ide o jednu z najzávažnejších chýb za posledné roky, pretože spúšťanie kódu v dôveryhodnom procese je pre bezpečnostné produkty ťažko detegovateľné.

Bezpečnostná firma ESET upozornila na šírenie škodlivého softvéru s názvom NemesIIS Autohunt, ktorý automaticky skenuje a infikuje nezáplatované systémy. Červ využíva službu Ipdeny na získavanie rozsahov IP adries a náhodne vyberá zoznamy krajín, pričom prioritne cieli na 34 štátov vrátane USA, Číny, Ruska či európskych krajín. Podľa Antona Čerepanova z ESET-u zaznamenali niekoľko desiatok inštancií tohto červa spolu s desiatkami webových shellov. Útočníci cez ne nasadzujú rôzne užitočné zaťaženia vrátane ťažiarov kryptomien Monero či ransomvéru.

## Reakcia úradov a odporúčania pre správcov

Správcovia systémov čelia silnému tlaku zo strany úradov, medzi, ktoré patrí americká CISA či britské NCSC. CISA zaradila zraniteľnosť do katalógu zneužitých chýb a nariadila federálnym úradom aktualizovať systémy. K útokom sa vyjadril aj generálny riaditeľ spoločnosti ThreatLocker Danny Jenkins, ktorý pre portál The Register uviedol, že podľa informácií z FBI sú ohrozené milióny firiem.

Experti dôrazne odporúčajú okamžitú inštaláciu bezpečnostných aktualizácií pre framework .net z 8. decembra a núdzové záplaty pre IIS z 10. decembra, po ktorých nasleduje reštart serverov. Bezpečnostné spoločnosti taktiež upozorňujú, že samotné záplatovanie nestačí, ak už bol server predtým kompromitovaný, preto je nutné skontrolovať príznaky prieniku a vykonať rotáciu kľúčov ASP.NET machine keys.
