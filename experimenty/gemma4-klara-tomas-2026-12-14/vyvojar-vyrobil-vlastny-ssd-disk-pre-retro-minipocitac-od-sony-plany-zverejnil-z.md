# Fanúšik si vyrobil vlastné SSD pre retro počítač Sony Vaio

*Fanúšik retro technológií vytvoril vlastný náhradný SSD disk pre populárny, no dnes už zastaraný ultrakompaktný počítač Sony Vaio P-Series.*

# Fanúšik si vyrobil vlastné SSD pre retro počítač Sony Vaio

Používateľ známy pod prezývkou Dosdude1 sa rozhodol oživiť legendárny ultrakompaktný počítač (UMPC) Sony Vaio P-Series. Dôvodom nebol nedostatok výkonu, ale porucha pôvodného úložiska, ktoré je pre tento model nevyhnutné na prevádzku.

## Problém s vlastným formátom Sony

Sony Vaio P-Series využíva v novších modeloch, ako je napríklad vzor VPCP11S1R, vlastný, neštandardný dizajn SSD modulu. Tento modul má špecifický tvar a rozmery, ktoré nezodpovedajú žiadnemu priemyselnému štandardu. Podľa informácií portálu Tom's Hardware sa v dôsledku toho, že Sony nepoužívalo bežné komponenty, stalo opraviť tieto zariadenia takmer nemožným.

Na trhu už nie sú dostupné ani nové, ani staré zásoby (new-old-stock) náhradných SSD diskov. Dokonca aj použité komponenty sú vzácne a nákup iného, použitého zariadenia s cieľom vybrať z neho disk predstavuje riziko, pretože aj to môže mať podobnú poruchu. Dosdude1 sa preto rozhodol namiesto pokusu o opravu starého modulu s novými čipmi NAND alebo kontrolérom vyrobiť úplne nový, vlastný SSD disk.

## Od návrhu až po výrobu

Pri tvorbe nového disku využil Dosdude1 softvér KiCad na vytvorenie vlastnej základnej dosky (PCB). Cieľom bolo zabezpečiť, aby dizajn a rozloženie komponentov presne zapadli do kompaktného priestoru Vaio. Hotové súbory následne odoslal do spoločnosti PCBWay na výrobu.

Po návrate dosky si autor overil fyzické rozmery oproti originálu. Hoci výroba v PCBWay zahŕňala aj inštaláciu mnohých malých elektronických komponentov, samotné čipy NAND, kontrolér a konektor musel Dosdude1 osadiť manuálne. To mu zároveň umožnilo konfigurovať kapacitu disku podľa potreby. Autor pri tom spomínal, že model konektora, ktorý v dizajne použil, už nie je vo výrobe.

## Nečakané komplikácie pri teste

Proces nebol úplne bez prekážok. Pri finálnej konfigurácii nového disku s dvojnásobnou kapacitou pomocou nástroja Silicon Motion SM2236 MPTool sa pri poslednom kroku odhalila chyba. Dosdude1 si totiž nevedomky navrhol smer konektora opačne oproti originálnemu riešeniu od Sony.

Kvôli tejto chyte musel disk pri osadení otočiť. Aby sa predišlo skratu, musel použiť Kaptonovú pásku na izoláciu disku od kovového šasi počítača. Napriek tejto komplikácii sa finálna verzia podarila a nový disk funguje presne tak, ako mal.

Dobrou správou pre komunitu retro nadšencov je, že Dosdude1 nezachováva svoj projekt len pre seba. Zdrojové súbory pre tento vlastný návrh „vaio-ide-ssd“ sú teraz verejne dostupné na platforme GitHub, čo umožní ďalším opravárom zachrániť svoje zariadenia.

---

- Pôvodný koncept: PR #233
- Zdroj: https://www.tomshardware.com/pc-components/ssds/electronics-whiz-stranded-by-proprietary-sony-ssd-built-their-own-open-source-replacement-drive-design-shared-on-github-sony-vaio-p-series-umpc-lives-again
- Sekcia: hardver; tagy: Sony, SSD, Vaio, retro technológie
- Slov: 376
- Factcheck kôl: 2; otvorených nálezov: 1
- Hodnotenie Tomáša: Koncept je veľmi spoľahlivý a väčšina tvrdení je presne podložená zdrojom. Jediným problémom je subjektívna interpretácia o tom, že opravy sú 'takmer nemožné', čo v texte nie je priamo uvedené.
- Poznámky Kláry pre editora: V texte je uvedené, že konektor už nie je v výrobe, čo je dôležitý detail pre opravárov. Článok vychádza výhradne z jedného zdroja.

Upozornenia:
- Téma má len jeden zdroj. Redakčné zásady žiadajú aspoň dva, zvážte doplnenie alebo zahodenie.
- Telo obsahuje nadpis prvej úrovne.
