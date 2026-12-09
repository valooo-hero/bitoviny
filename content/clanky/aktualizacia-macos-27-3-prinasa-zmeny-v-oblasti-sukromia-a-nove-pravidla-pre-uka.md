---
title: Aktualizácia macOS 27.3 prináša zmeny v oblasti súkromia a nové pravidlá pre ukazovatele
perex: Nová verzia systému macOS upravuje funkciu Live Activity pre ochranu systému a aplikácií. Súčasne bezpečnostní experti varujú pred novým malvérom LawfulRAT.
sekcia: bezpecnost
tagy:
- macOS
- Apple
- bezpecnost
- malver
publikovane: '2026-12-09T04:38:08+00:00'
obrazok:
  src: /obrazky/aktualizacia-macos-27-3-prinasa-zmeny-v-oblasti-sukromia-a-nove-pravidla-pre-uka.webp
  alt: 'Ilustrácia k článku: Aktualizácia macOS 27.3 prináša zmeny v oblasti súkromia a nové pravidlá pre ukazovatele'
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
- nazov: '9to5Mac: macOS 27.3 RC makes more changes to the new privacy Live Activity'
  url: https://9to5mac.com/2026/12/08/macos-27-3-rc-makes-more-changes-to-the-new-privacy-live-activity/
- nazov: 'BleepingComputer: New macOS malware hides remote access behind virtual display'
  url: https://www.bleepingcomputer.com/news/security/new-macos-malware-hides-remote-access-behind-virtual-display/
---

## Zmeny v správaní systému macOS 27.3 RC

Pripravovaná aktualizácia macOS 27.3 Release Candidate prináša dodatočné úpravy pre nové kontroly súkromia, ktoré sa týkajú prístupu k celému disku a prepisu ochrany systému a aplikácií. Súčasťou týchto noviniek je aj špeciálny indikátor, ktorý sa zobrazuje v situáciách, keď jedna aplikácia ovláda inú aplikáciu. 

Na nových modeloch notebookov MacBook Pro s funkciou Dynamic Island sa tento indikátor zobrazuje vo forme funkcie Live Activity. V praxi to znamená, že zaberá popredné miesto, zatiaľ čo ostatné spustené aktivity sú zatlačené do menšieho krúžku druhej úrovne. Počas testovacej fázy to medzi používateľmi vyvolalo vlnu kritiky pre svoju prílišnú agresivitu.

## Možnosti vypnutia a komplikované nastavenia

V tejto verzii RC spoločnosť Apple zablokovala pôvodné obchádzania cez Terminál, ktorými sa dal indikátor vypnúť. Namiesto toho však pridal novú priamu možnosť v Systémových nastaveniach. Používatelia môžu prejsť do sekcie Súkromie a bezpečnosť, následne do položky Prepisu ochrany systému a aplikácií a po kliknutí na ikonu „i“ vedľa jednotlivých aplikácií nájdu prepínač na vypnutie tejto aktivity. 

Podľa odborných vyjadrení portálu Daring Fireball je však správanie tohto nastavenia pomerne mätúce. Ak je funkcia zapnutá hoci aj pre jedinú aplikáciu, Live Activity sa opäť zobrazí a zobrazí číselný súhrn všetkých zapojených nástrojov bez jasného rozlíšenia, ktorá konkrétna aplikácia danú aktivitu spustila. Apple navyše uvádza, že samotný odznak aktivity v panelovom menu zostane viditeľný vždy.

## Hrozba menom LawfulRAT

Kým používatelia riešia novinky v nastaveniach systému, výskumníci zo spoločnosti Jamf Threat Labs upozornili na nový info-stealing malvér s názvom LawfulRAT. Tento nástroj napísaný v jazyku Rust napodobňuje systémové súčasti, aby útočníkom umožnil vzdialené ovládanie napadnutého počítača a manipuláciu s nainštalovanými prehliadačmi.

Malvér sa šíri v podobe 3,2-megabajtového obrazu disku DMG prevlečeného za nástroj TradingView. Aplikácia podporuje počítače s procesormi Intel aj Apple Silicon, avšak nie je digitálne podpísaná ani notarizovaná. Obete tak musia jej spustenie výslovne povoliť, čím obchádzajú bezpečnostný systém Gatekeeper. Po spustení sa malvér skryje v priečinku pre úložisko aplikácií a vytvorí viacero mechanizmov pre trvalú prítomnosť v systéme vrátane skriptov spúšťaných pri prihlásení.

## Neviditeľný virtuálny displej a odber dát

Najvýraznejšou vlastnosťou malvéru LawfulRAT je schopnosť vytvárať neviditeľný virtuálny displej. Útočník tak môže interagovať s aplikáciami, zatiaľ čo celá aktivita zostáva pred zrakom používateľa skrytá. V prípade zlyhania tohto postupu systém presunie okná aplikácií mimo viditeľnú oblasť obrazovky.

Softvér dokáže kradnúť prihlasovacie údaje, súbory cookie, dáta z kľúčenky, kryptomenové peňaženky či dokumenty. Okrem toho podporuje zaznamenávanie úderov klávesnice, monitorovanie schránky na výmenu adries peňaženiek a zachytávanie obrazovky či webkamery. Bezpečnostné tímy odporúčajú používateľom sťahovať softvér len z overených zdrojov, dbať na bezpečnostné varovania systému a udržiavať softvér neustále aktualizovaný.
