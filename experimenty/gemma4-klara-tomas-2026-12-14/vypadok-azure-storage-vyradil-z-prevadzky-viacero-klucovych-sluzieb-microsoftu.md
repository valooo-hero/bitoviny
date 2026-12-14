# Výpadok Azure v decembri 2026 spôsobil chaos: Problém v jednom systéme zastavil služby na 11 hodín

*Nezávadný softvér pri správe serverov spôsobil masívny výpadok v cloude Microsoft Azure. Porucha Host Agentu postihla viaceré regióny a zasiahla až do kritickej infraštruktúry, vrátane databáz a virtuálnych strojov.*

Masívny výpadok cloudových služieb Microsoft Azure, ktorý nastal v nedeľu 13. decembra 2026, spôsobil globálne komplikácie v priebehu viac ako jedenásť hodín. Podľa dostupných informácií začala porucha približne o 17:20 UTC a úplná obnova stavu nastala až v pondelok 14. decembra o 04:30 UTC. 

## Príčinou bola chyba v systéme Host Agent

Na rozdiel od mnohých predchádzajúcich incidentov, ktoré boli spôsobené kybernetickými útokmi alebo chybami tretích strán, tento výpadok mal vnútrofiremný pôvod. Microsoft potvrdil, že za problém zodpovedal tzv. Host Agent (známy aj ako RDAgent), ktorý slúži na správu serverov za úlohou Azure Storage. 

Inžinieri pri vyšetrovaní zistili známky korupcie pamäte v rámci tohto agenta. To spôsobilo, že sa agent buď neštartoval alebo nečakane ukončoval svoju činnosť. Keďže Host Agent spravuje zdravie serverov, jeho výpadok spôsobil, že systémy boli označené ako „nezdravé“, čo následne zablokovalo prístup k úlohám (storage). Bez funkčného úložiska sa však nemohli spustiť ani ďalšie služby, ako sú virtuálne stroje alebo databázy.

Microsoft momentálne vyšetruje presný mechanizmus, ktorý k poškodeniu pamäte v agente viedol. Portál Architecto uvádza, že silným náznakom môže byť nedávna zmena v softvéri alebo konfigurácii, keďže Microsoft o 19:20 UTC pozastavil nasadzovanie nových systémov a miera porúch sa následne stabilizovala.

## Postihnuté služby a regióny

Hoci Microsoft v oficiálnych správach neuviedol konkrétne názvy postihnutých regiónov, uviedol, že incident zasiahol „viaceré regióny“ a dotknúť sa mohlo desiatok lokalít takmer po celom svete. Výpadok nebol lokálny, ale zasiahol hlboko do infraštruktúry.

Zoznam postihnutých služieb je rozsiahly. Medzi tie najkritickejšie, ktoré uvádza napríklad portál The Register, patria:
- Výpočtové kapacity: Virtuálne stroje (VM), Web Apps a VM Scale Sets.
- Dáta: SQL Database, Cosmos DB a Data Explorer.
- Správa správ a integrácia: Service Bus, Event Hubs a Logic Apps.
- Platforma: Key Vault, Container Registry a Azure Backup.

Tento rozsah ukazuje, že hoci sa služby na prvý pohľad zdali ako nezávislé, v podstate zdieľali spoločný základný pilier v podobe Azure Storage.

## Dopad na reálnu ekonomiku

Výpadok mal okamžité následky v reálnom svete. Najlepšie zdokumentovanou obeťou sa stala indická letecká spoločnosť IndiGo. Kvôli výpadku služieb Microsoftu musela spoločnosť zrušiť viac ako 250 letov, čo predstavovalo približne 12 % všetkých plánovaných letov danej spoločnosti.

Tento prípad ilustruje riziká, ktorým čelia firmy pri využívaní cloudu. Aj keď zákazník nevidí Host Agent na svojom diagramme architektúry, jeho biznis je na ňom priamo závislý. Ak vypadne vrstva, ktorú nikto „nevidí“, môže to zastaviť celé dodávateľské reťazce – od letových spojení až po bankové transakcie. 

Microsoft sľúbil predbežnú správu o priebehu incidentu (Post Incident Review) do 72 hodín od úplného odstránenia následkov.

---

- Pôvodný koncept: PR #228
- Zdroj: https://architecto.dev/en/blog/azure-outage-december-2026
- Sekcia: biznis; tagy: Microsoft Azure, výpadok, cloud, Host Agent
- Slov: 421
- Factcheck kôl: 2; otvorených nálezov: 1
- Hodnotenie Tomáša: Koncept je veľmi spoľahlivý a fakticky správny, všetky kľúčové údaje o čase, príčinách a dopadech majú oporu v zdroji. Jediným drobným nepresným detailom je atribúcia zoznamu služieb portálu The Register, keďže zdroj uvádza, že tento zoznam uviedol The Register, ale v koncepte je to formulované ako "uvádza napríklad portál The Register".
- Poznámky Kláry pre editora: Článok je spracovaný na základe informácií z jedného zdroja, ktorý uvádza dátum decembra 2026 (ide o futuristický/hypotetický scenár v rámci zdroja alebo chybu v zdroji, v texte som to uviedol presne podľa zdroja). V texte som oddelil potvrdené fakty od špekulácií o príčine (memory corruption je potvrdená, presný spúšťač je stále vyšetrovaný). Čísla o letoch IndiGo pochádzajú zo zdroja.

Upozornenia:
- Téma má len jeden zdroj. Redakčné zásady žiadajú aspoň dva, zvážte doplnenie alebo zahodenie.
