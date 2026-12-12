# Návštevnosť Bitovín
- Cloudflare Web Analytics: manuálny verejný beacon pre `bitoviny.pages.dev`. Statické náhľady, administrácia a serverové API neposielajú beacon. Automatické vkladanie Pages nezapínať súčasne.
- Dashboard je v `/admin/navstevnost/`. Používa existujúce overenie administrátora, na odpovede sa neukladá cache.
- Denný archív v existujúcej D1 databáze `bitoviny-statistiky`, samostatná tabuľka `navstevnost_den`. Ukladá denné agregáty, nie IP, celé referrer URL ani query parametre. Chýbajúce dáta sa nepovažujú za nuly.
- Cloudflare súhrny: production secret `CF_WEB_ANALYTICS_READ_TOKEN` pre čítanie account analytics účtu Bitovín. Bez zápisových oprávnení. Nastavuje sa výhradne v Pages ako Secret, nie do GitHubu ani do verejného buildu. Prvé meranie archívu od 10. decembra 2026, prvého celého dňa po spustení. Pozor na rozdiel medzi zobrazeniami, návštevami a unikátnymi ľuďmi.
- Google: v Google Cloud povoľ Search Console API, vytvor servisný účet bez projektových rolí, v Search Console pridaj jeho e-mail ako používateľa s obmedzeným prístupom k existujúcej URL-prefix property `https://bitoviny.pages.dev/`. JSON kľúč tohto účtu iba ako production secret `GSC_SERVICE_ACCOUNT`, nikdy v repozitári ani chate. OAuth žiada iba `webmasters.readonly`. Search, Google News a Discover sa archivujú zvlášť, po dňoch v časovom pásme Google, len finalizované výsledky. Nepoužíva sa Google tracking skript.
- Workflow `Archív štatistík` → `navstevnost` obnovuje uzavreté dni; po aktivácii možno použiť Run workflow. Chyba zdroja neprepíše jeho posledné uložené súhrny. Oba zdroje sa môžu nakonfigurovať samostatne.

## Vlastné návštevy

V administrácii návštevnosti prepínač uloží iba príznak do localStorage daného prehliadača. Pred načítaním Cloudflare skriptu ho kontrolujú verejné stránky produkčného webu. Voľba sa neprenáša medzi zariadeniami, nevytvára cookie a nemení historické agregáty. Search Console je samostatný zdroj a táto voľba ho neovplyvní.

## Aktivácia Search Console (12. december 2026)
- Property `https://bitoviny.pages.dev/` bola vytvorená a vlastníctvo overené HTML súborom `public/google3900a2639be23829.html` (PR #219); súbor neodstraňovať.
- Servisný účet `bitoviny-gsc@bitoviny.iam.gserviceaccount.com` (samostatný Google Cloud projekt `bitoviny`, bez projektových rolí), Search Console API povolené, JSON kľúč uložený ako production secret `GSC_SERVICE_ACCOUNT` v Pages projekte `bitoviny`.
