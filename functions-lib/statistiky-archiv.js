import { den, naklady, posunDen, posunMesiac, prazdne, ROLY_AGENTOV, rozsahDni } from './statistiky.js';

// Verzia 3 pridáva tokeny podľa agentov; ďalší beh archívu preto spätne
// načíta celých 28 dní, aby aj historické dni mali rozpis agentov.
const VERZIA_ZBERU = 3;
const TABULKA = `CREATE TABLE IF NOT EXISTS langfuse_den (
  den TEXT PRIMARY KEY NOT NULL,
  statistika TEXT NOT NULL CHECK (json_valid(statistika)),
  obnovene TEXT NOT NULL
) WITHOUT ROWID`;
const TABULKA_CIEN = `CREATE TABLE IF NOT EXISTS agent_ceny (
  rola TEXT PRIMARY KEY NOT NULL,
  vstupna REAL NOT NULL,
  vystupna REAL NOT NULL,
  obnovene TEXT NOT NULL
) WITHOUT ROWID`;

export async function obnovArchiv(env, teraz = Date.now(), nacitaj = naklady) {
  const db = env.STATISTIKY_DB;
  const dnes = den(teraz);
  // Zostávame v 30-dňovom okne Hobby aj pri prechode letného času.
  const najstarsi = posunDen(dnes, -28);
  await db.prepare(TABULKA).run();
  const { results } = await db.prepare(
    "SELECT den FROM langfuse_den WHERE den >= ? AND den < ? AND json_extract(statistika, '$.verziaZberu') = ?")
    .bind(najstarsi, dnes, VERZIA_ZBERU).all();
  const hotove = new Set(results.map((r) => r.den));
  const chybajuce = [];
  for (let d = najstarsi; d < dnes; d = posunDen(d, 1)) {
    if (!hotove.has(d)) chybajuce.push(d);
  }
  // Jedno volanie spracuje najviac 7 dní: načítanie celých 28 dní z Langfuse
  // prekročilo rozpočet stránkovania (langfuse_strankovanie). Workflow volá
  // endpoint opakovane, kým zostava nie je false; bez chýbajúcich dní sa
  // ako doteraz opakovane overí posledný týždeň.
  const od = chybajuce[0] ?? [najstarsi, posunDen(dnes, -7)].sort().at(-1);
  const koniec = [dnes, posunDen(od, 7)].sort()[0];
  // Pri chybe Langfuse sa nič neprepíše. Ukladáme len uzavreté celé dni.
  const { dni } = await nacitaj(env, rozsahDni(od, koniec), undefined, { opakujPriLimite: true });
  const hodnoty = [];
  for (let d = od; d < koniec; d = posunDen(d, 1)) {
    hodnoty.push([d, { ...(dni[d] ?? { ...prazdne(), modely: [], agenti: {} }), verziaZberu: VERZIA_ZBERU }]);
  }
  await db.prepare(`INSERT INTO langfuse_den (den, statistika, obnovene)
    SELECT json_extract(value,'$[0]'), json_extract(value,'$[1]'), ?2 FROM json_each(?1) WHERE true
    ON CONFLICT(den) DO UPDATE SET statistika=excluded.statistika, obnovene=excluded.obnovene
    WHERE excluded.obnovene >= langfuse_den.obnovene`)
    .bind(JSON.stringify(hodnoty), new Date(teraz).toISOString()).run();
  return {
    ulozeneDni: hodnoty.length, od, do: posunDen(koniec, -1),
    zostava: chybajuce.some((d) => d >= koniec),
    uspesneSparovane: hodnoty.some(([, x]) => x.volania > 0),
  };
}

export async function citajArchiv(env, rozsah, teraz = Date.now(), nacitaj = naklady) {
  const dnes = den(teraz);
  const dni = Object.create(null);
  const mesiace = Object.create(null);
  const pokrytie = Object.create(null);
  for (let m = rozsah.od; m < rozsah.doM; m = posunMesiac(m, 1)) {
    mesiace[m] = prazdne();
    pokrytie[m] = { ulozeneDni: 0, celeDni: 0, dnesPriebezne: false };
    const koniec = posunMesiac(m, 1) + '-01';
    for (let d = m + '-01'; d < koniec && d < dnes; d = posunDen(d, 1)) pokrytie[m].celeDni++;
  }
  const pridaj = (d, x, cele = true) => {
    dni[d] = x;
    const m = d.slice(0, 7);
    for (const k of Object.keys(mesiace[m])) mesiace[m][k] += x[k];
    if (cele) pokrytie[m].ulozeneDni++;
    else pokrytie[m].dnesPriebezne = true;
  };
  const db = env.STATISTIKY_DB;
  const existuje = await db.prepare("SELECT name FROM sqlite_master WHERE type='table' AND name='langfuse_den'").first();
  if (existuje) {
    const { results } = await db.prepare('SELECT den, statistika FROM langfuse_den WHERE den >= ? AND den < ? ORDER BY den')
      .bind(rozsah.od + '-01', rozsah.doM + '-01').all();
    for (const r of results) {
      const zapis = JSON.parse(r.statistika);
      // Staré nulové riadky nedokazujú, že neprebehli volania.
      if (zapis.verziaZberu === VERZIA_ZBERU || zapis.volania > 0) pridaj(r.den, zapis);
    }
  }
  let dnesNedostupne = false;
  if (mesiace[dnes.slice(0, 7)]) {
    try {
      const zive = await nacitaj(env, rozsahDni(dnes, posunDen(dnes, 1)));
      pridaj(dnes, zive.dni[dnes] ?? { ...prazdne(), modely: [], agenti: {} }, false);
    } catch { dnesNedostupne = true; }
  }
  return { dni, mesiace, pokrytie, dnesNedostupne };
}

// Ceny tokenov agentov v USD za 1 milión tokenov, nastavuje editor.
export function overCeny(vstup) {
  if (!vstup || typeof vstup !== 'object' || Array.isArray(vstup)) return null;
  const polozky = Object.entries(vstup);
  if (!polozky.length) return null;
  const ceny = {};
  for (const [rola, hodnota] of polozky) {
    if (!ROLY_AGENTOV.includes(rola) || !hodnota || typeof hodnota !== 'object') return null;
    const { vstupna, vystupna } = hodnota;
    const platna = (n) => typeof n === 'number' && Number.isFinite(n) && n >= 0 && n <= 10000;
    if (!platna(vstupna) || !platna(vystupna)) return null;
    ceny[rola] = { vstupna, vystupna };
  }
  return ceny;
}

export async function citajCeny(env) {
  const db = env.STATISTIKY_DB;
  await db.prepare(TABULKA_CIEN).run();
  const ceny = Object.fromEntries(ROLY_AGENTOV.map((rola) => [rola, { vstupna: 0, vystupna: 0 }]));
  const { results } = await db.prepare('SELECT rola, vstupna, vystupna FROM agent_ceny').all();
  for (const r of results) {
    if (ceny[r.rola] && Number.isFinite(r.vstupna) && Number.isFinite(r.vystupna)) {
      ceny[r.rola] = { vstupna: r.vstupna, vystupna: r.vystupna };
    }
  }
  return ceny;
}

export async function ulozCeny(env, vstup, teraz = Date.now()) {
  const ceny = overCeny(vstup);
  if (!ceny) throw new Error('Neplatné ceny agentov.');
  const db = env.STATISTIKY_DB;
  await db.prepare(TABULKA_CIEN).run();
  const obnovene = new Date(teraz).toISOString();
  for (const [rola, { vstupna, vystupna }] of Object.entries(ceny)) {
    await db.prepare(`INSERT INTO agent_ceny (rola, vstupna, vystupna, obnovene) VALUES (?, ?, ?, ?)
      ON CONFLICT(rola) DO UPDATE SET vstupna=excluded.vstupna, vystupna=excluded.vystupna, obnovene=excluded.obnovene`)
      .bind(rola, vstupna, vystupna, obnovene).run();
  }
  return citajCeny(env);
}

// Tokeny podľa agentov za posledných 30 kalendárnych dní vrátane dneška:
// uzavreté dni z archívu, dnešok živo z Langfuse. Staré záznamy bez rozpisu
// agentov sa vynechávajú, ich absencia sa ukáže v pokrytí.
export async function citajAgentov(env, teraz = Date.now(), nacitaj = naklady) {
  const dnes = den(teraz);
  const od = posunDen(dnes, -29);
  const dni = Object.create(null);
  const db = env.STATISTIKY_DB;
  const existuje = await db.prepare("SELECT name FROM sqlite_master WHERE type='table' AND name='langfuse_den'").first();
  if (existuje) {
    const { results } = await db.prepare('SELECT den, statistika FROM langfuse_den WHERE den >= ? AND den < ? ORDER BY den')
      .bind(od, dnes).all();
    for (const r of results) {
      let zapis;
      try { zapis = JSON.parse(r.statistika); } catch { continue; }
      if (zapis.verziaZberu === VERZIA_ZBERU || (zapis.agenti && typeof zapis.agenti === 'object')) {
        dni[r.den] = { volania: zapis.volania || 0, agenti: zapis.agenti ?? {} };
      }
    }
  }
  let dnesNedostupne = false;
  try {
    const zive = await nacitaj(env, rozsahDni(dnes, posunDen(dnes, 1)));
    const zaznam = zive.dni[dnes];
    dni[dnes] = { volania: zaznam?.volania || 0, agenti: zaznam?.agenti ?? {} };
  } catch { dnesNedostupne = true; }
  return { dni, ceny: await citajCeny(env), dnesNedostupne, pokrytie30: Object.keys(dni).length };
}
