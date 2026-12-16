---
title: Microsoft nasadzuje núdzovú opravu po problémoch so štartom Windowsu
perex: Decembrová aktualizácia hotpatch spôsobila na obmedzenom počte podnikových zariadení chybu pri reštarte. Microsoft teraz dotknutým systémom automaticky distribuuje ďalšiu opravu, ktorá nevyžaduje reštart.
sekcia: bezpecnost
tagy:
- Microsoft
- Windows
- hotpatch
- Windows Server 2025
publikovane: '2026-12-16T04:45:29+00:00'
obrazok:
  src: /obrazky/microsoft-nasadzuje-nudzovu-opravu-po-problemoch-so-startom-windowsu.webp
  alt: 'Ilustrácia k článku: Microsoft nasadzuje núdzovú opravu po problémoch so štartom Windowsu'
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
- nazov: 'BleepingComputer: Microsoft pushes emergency hotpatch for Windows startup issues'
  url: https://www.bleepingcomputer.com/news/microsoft/microsoft-releases-out-of-band-hotpatch-to-fix-windows-startup-issues/
- nazov: 'The Register: Microsoft hotpatches a hotpatch again'
  url: https://www.theregister.com/os-platforms/2026/12/15/microsoft-hotpatches-a-hotpatch-again/5316625
---

Microsoft začal automaticky distribuovať núdzové hotpatch aktualizácie po tom, čo niektoré podnikové zariadenia po decembrovej aktualizácii nedokázali naštartovať. Pri reštarte sa na nich zobrazila chyba 0xC0000428. Podľa spoločnosti sa problém týkal len obmedzeného počtu zariadení v jej vlastnom prostredí a neevidovala hlásenia od zákazníkov mimo neho.

Oprava je určená pre zariadenia zapojené do programu hotpatching, ktoré používajú Windows 11 vo verzii 24H2 alebo novšej, prípadne Windows Server 2025. Microsoft uvádza, že ju nasadzuje automaticky ako preventívne opatrenie. Jej inštalácia nevyžaduje ďalší reštart.

## Chyba sa prejavila až pri reštarte

Problém sa týkal zariadení s nainštalovanou niektorou z decembrových hotpatch aktualizácií KB5135659, KB5143587 alebo KB5143900. Ako vysvetlil Microsoft v správe pre zákazníkov, Windows pri štarte nedokázal overiť podpisy niektorých ovládačov upravených hotpatchom. Výsledkom bola chyba 0xC0000428 a zlyhanie štartu systému.

Nešlo teda o chybu, ktorá by sa musela prejaviť bezprostredne pri inštalovaní aktualizácie. The Register upozorňuje, že problém nastal až pri následnom reštarte zariadenia. To je podstatný rozdiel pri hotpatchingu, ktorého cieľom je nasadzovať bezpečnostné opravy bez okamžitého reštartovania systému.

## Opravy pre Windows 11 aj Server

Pre Windows 11 vo verziách 24H2, 25H2 a 26H2 Microsoft vydal hotpatch KB5144098. Windows Server 2025 dostáva samostatnú opravu KB5143994. Podľa BleepingComputer sa aktualizácie distribuujú zariadeniam zapojeným do hotpatchingu; nejde o všeobecnú opravu pre všetky počítače s Windowsom.

Hotpatch umožňuje meniť kód bežiacich procesov bez toho, aby bolo treba systém hneď reštartovať. The Register však pripomína, že tento spôsob aktualizovania neruší všetky reštarty: takzvané základné aktualizácie ich naďalej vyžadujú. V tomto prípade sa chyba prejavila práve pri reštarte po inštalácii decembrovej opravy.

## Ďalší problém po predchádzajúcich opravách

Núdzový hotpatch prichádza po ďalších problémoch s aktualizáciami. BleepingComputer uvádza, že Microsoft v novembri vydal mimoriadnu opravu pre pády Windows Servera 2025 spôsobené novembrovým bezpečnostným hotpatchom KB5131077. The Register spresňuje, že príslušný hotpatch vyšiel 25. novembra. BleepingComputer zároveň píše o skoršom decembrovom riešení problémov so štartom na systémoch so zastaraným ovládačom PxHlpa64.sys po aktualizáciách Windowsu 11 vydaných od októbra.

Hotpatching je určený podnikovým zákazníkom. Microsoft ho pre Windows Server 2025 testoval vo verejnej ukážke a hotpatch aktualizácie pre Windows 11 Enterprise 24H2 na počítačoch s procesormi AMD alebo Intel sprístupnil firemným zákazníkom. Pre používateľov na Slovensku je dôležité najmä to, že opísané zlyhanie sa podľa dostupných správ týka podnikových zariadení zapojených do hotpatchingu, nie bežných domácich počítačov.
