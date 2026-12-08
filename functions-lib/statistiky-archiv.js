import { den, naklady, posunDen, posunMesiac, prazdne, rozsahDni } from './statistiky.js';

const VERZIA_ZBERU = 2;
const TABULKA = `CREATE TABLE IF NOT EXISTS langfuse_den (
  den TEXT PRIMARY KEY NOT NULL,
  statistika TEXT NOT NULL CHECK (json_valid(statistika)),
  obnovene TEXT NOT NULL
) WITHOUT ROWID`;

export async function obnovArchiv(env, teraz = Date.now(), nacitaj = naklady) {
  const db = env.STATISTIKY_DB;
  const dnes = den(teraz);
  // Zostávame v 30-dňovom okne Hobby aj pri prechode letného času.
  const najstarsi = posunDen(dnes, -28);
  await db.prepare(TABULKA).run();
  const posledny = (await db.prepare(
    "SELECT max(den) AS den FROM langfuse_den WHERE den < ?1 AND json_extract(statistika, '$.verziaZberu') = ?2")
    .bind(dnes, VERZIA_ZBERU).first())?.den;
  const od = posledny ? [najstarsi, posunDen(posledny, -6)].sort().at(-1) : najstarsi;
  // Pri chybe Langfuse sa nič neprepíše. Ukladáme len uzavreté celé dni.
  const { dni } = await nacitaj(env, rozsahDni(od, dnes), undefined, { opakujPriLimite: true });
  const hodnoty = [];
  for (let d = od; d < dnes; d = posunDen(d, 1)) {
    hodnoty.push([d, { ...(dni[d] ?? { ...prazdne(), modely: [] }), verziaZberu: VERZIA_ZBERU }]);
  }
  await db.prepare(`INSERT INTO langfuse_den (den, statistika, obnovene)
    SELECT json_extract(value,'$[0]'), json_extract(value,'$[1]'), ?2 FROM json_each(?1) WHERE true
    ON CONFLICT(den) DO UPDATE SET statistika=excluded.statistika, obnovene=excluded.obnovene
    WHERE excluded.obnovene >= langfuse_den.obnovene`)
    .bind(JSON.stringify(hodnoty), new Date(teraz).toISOString()).run();
  return { ulozeneDni: hodnoty.length, od, do: posunDen(dnes, -1), uspesneSparovane: hodnoty.some(([, x]) => x.volania > 0) };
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
      pridaj(dnes, zive.dni[dnes] ?? { ...prazdne(), modely: [] }, false);
    } catch { dnesNedostupne = true; }
  }
  return { dni, mesiace, pokrytie, dnesNedostupne };
}
