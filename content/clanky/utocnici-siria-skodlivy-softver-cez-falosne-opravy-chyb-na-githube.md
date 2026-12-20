---
title: Útočníci šíria škodlivý softvér cez falošné opravy chýb na GitHube
perex: Kyberzločinci reagujú na hlásenia chýb v populárnych repozitároch vrátane OpenAI Codex či Claude Code a ponúkajú škodlivé príkazy.
sekcia: bezpecnost
tagy:
- GitHub
- OpenAI
- Anthropic
- Malware
- PowerShell
publikovane: '2026-12-20T04:24:28+00:00'
obrazok:
  src: /obrazky/utocnici-siria-skodlivy-softver-cez-falosne-opravy-chyb-na-githube.webp
  alt: 'Ilustrácia k článku: Útočníci šíria škodlivý softvér cez falošné opravy chýb na GitHube'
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
- nazov: 'BleepingComputer: Fake fixes in OpenAI Codex, Claude Code GitHub Issues push malware'
  url: https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/
---

Neznámi útočníci zneužívajú platformu GitHub na distribúciu škodlivého softvéru prostredníctvom komentárov k chybám. Podľa informácií, ktoré zverejnil portál BleepingComputer, hackeri odpovedajú na oficiálne hlásenia chýb v softvérových repozitároch a ponúkajú užívateľom pripravené falošné riešenia. Tieto komentáre sa objavili v známych projektoch, ako sú OpenAI Codex, Anthropic Claude Code, Bambu Studio či proxy klient v2rayN. Bezpečnostní výskumníci zatiaľ identifikovali päťdesiat škodlivých komentárov pochádzajúcich z 36 rôznych účtov, ktoré boli zverejnené v 45 repozitároch.

## Personalizované odpovede a nebezpečné príkazy

Každá z odpovedí je šitá na mieru konkrétnemu problému. Útočníci v texte tvrdia, že narazili na rovnakú chybu, pričom vo svojej odpovedi opätovne využívajú reťazce chýb a čísla verzií z pôvodného hlásenia. Niektoré komentáre prichádzajú v priebehu niekoľkých minút od nahlásenia problému. V prípade projektu v2rayN bola napríklad pôvodná chyba napísaná v čínštine, zatiaľ čo falošná oprava bola v angličtine a presne odkazovala na podrobnosti z čínskeho textu aj so záznamami. Podľa výskumníkov to naznačuje, že komentáre môžu byť generované umelou inteligenciou, hoci toto tvrdenie zostáva zatiaľ nepotvrdené. Každý komentár nabáda používateľa, aby otvoril PowerShell a vložil jednoriadkový príkaz. Tento príkaz poskladá škodlivú doménu zo zlomkov tak, aby sa nezobrazovala ako čistý text, a následne v pamäti stiahne a spustí jej obsah.

## Dopad na vývojárov a reakcia správcov

Škodlivá kampaň už zaznamenala minimálne jeden úspešný prípad, keď vývojár pôvodnej chyby príkaz skutočne spustil. Vlákno k nástroju Claude Code ukazuje, že autor hlásenia odpovedal po spustení príkazu slovami, že teraz vidí zoznamy úloh a pýta sa, prečo to funguje. Škodlivý komentár totiž používateľom prikazoval, aby po spustení príkazu úplne zatvorili a reštartovali aplikáciu Claude Desktop, čo mohlo vyvolať dojem, že problém úspešne zmizol. Správcovia rôznych projektov reagujú na incidenty odlišne. Zatiaľ čo v prípade Audacity správcovia komentár vymazali zhruba do hodiny od nahlásenia, inde zostali komentáre viditeľné alebo ich označili ako zneužitie a vlákna uzamkli.

## Predchádzajúce kampane a odporúčania

Táto taktika sa neobmedzuje len na nástroje umelej inteligencie, keďže útočníci napadli aj 3D tlačový softvér Bambu Studio či audio editor Audacity. Podobné praktiky boli zaznamenané aj v minulosti, keď kyberzločinci zneužili komentáre na GitHube na šírenie malvéru prostredníctvom repozitárov spoločnosti Microsoft alebo v rámci kampane využívajúcej falošný skener na šírenie kradnúceho softvéru Lumma Stealer. Bezpečnostní experti odporúčajú každému, kto spustil príkaz z takýchto komentárov, považovať svoje zariadenie za kompromitované a z čistého počítača vykonať zmenu prístupových údajov a tokenov. Portál BleepingComputer oslovil so žiadosťou o vyjadrenie spoločnosti GitHub, Anthropic aj OpenAI.
