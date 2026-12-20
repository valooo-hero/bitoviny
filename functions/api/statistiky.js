import { GitHub } from '../../functions-lib/github.js';
import { chyba } from '../../functions-lib/pristup.js';
import { mesiac, obdobie, redakcnePocty } from '../../functions-lib/statistiky.js';
import { citajAgentov, citajArchiv, overCeny, ulozCeny } from '../../functions-lib/statistiky-archiv.js';

export async function onRequestGet({ env, data, request }) {
  const params = new URL(request.url).searchParams;
  const typ = params.get('typ');
  if (typ === 'agenti') {
    if (!env.LANGFUSE_PUBLIC_KEY || !env.LANGFUSE_SECRET_KEY) {
      return chyba(503, 'Chýba pripojenie k Langfuse. Správca musí nastaviť kľúče v Cloudflare Pages.');
    }
    if (!env.STATISTIKY_DB) return chyba(503, 'Archív nákladov nie je pripojený.');
    try {
      return Response.json(await citajAgentov(env));
    } catch {
      return chyba(502, 'Nepodarilo sa načítať tokeny agentov z archívu.');
    }
  }
  const rozsah = obdobie(params.get('mesiac') ?? mesiac(Date.now()), typ === 'mesiace' ? 3 : 1);
  if (!rozsah || !['clanky', 'naklady', 'mesiace'].includes(typ)) return chyba(400, 'Neplatný mesiac alebo prehľad.');
  if (typ === 'clanky') {
    try {
      return Response.json({ dni: await redakcnePocty(new GitHub(env, data.token), rozsah) });
    } catch {
      return chyba(502, 'Nepodarilo sa načítať úplnú históriu článkov z GitHubu.');
    }
  }
  if (!env.LANGFUSE_PUBLIC_KEY || !env.LANGFUSE_SECRET_KEY) {
    return chyba(503, 'Chýba pripojenie k Langfuse. Správca musí nastaviť kľúče v Cloudflare Pages.');
  }
  if (!env.STATISTIKY_DB) return chyba(503, 'Archív nákladov nie je pripojený.');
  try {
    const { dni, mesiace, pokrytie, dnesNedostupne } = await citajArchiv(env, rozsah);
    return Response.json(typ === 'mesiace' ? { mesiace, pokrytie, dnesNedostupne } : { dni, dnesNedostupne });
  } catch {
    return chyba(502, 'Langfuse neposkytol úplné údaje. Skúste načítať jeden mesiac alebo overte pripojenie.');
  }
}

export async function onRequestPost({ env, request }) {
  const typ = new URL(request.url).searchParams.get('typ');
  if (typ !== 'ceny') return chyba(400, 'Neplatný prehľad.');
  if (!env.STATISTIKY_DB) return chyba(503, 'Archív nákladov nie je pripojený.');
  const telo = await request.json().catch(() => null);
  const ceny = overCeny(telo?.ceny);
  if (!ceny) {
    return chyba(400, 'Neplatné ceny agentov. Ceny musia byť čísla od 0 do 10 000 USD za milión tokenov.');
  }
  try {
    return Response.json({ ceny: await ulozCeny(env, ceny) });
  } catch {
    return chyba(502, 'Ceny agentov sa nepodarilo uložiť.');
  }
}
