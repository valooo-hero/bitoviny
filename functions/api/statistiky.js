import { GitHub } from '../../functions-lib/github.js';
import { chyba } from '../../functions-lib/pristup.js';
import { mesiac, naklady, obdobie, redakcnePocty } from '../../functions-lib/statistiky.js';

export async function onRequestGet({ env, data, request }) {
  const params = new URL(request.url).searchParams;
  const typ = params.get('typ');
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
  try {
    const vysledok = await naklady(env, rozsah);
    return Response.json(typ === 'mesiace' ? { mesiace: vysledok.mesiace } : { dni: vysledok.dni });
  } catch {
    return chyba(502, 'Langfuse neposkytol úplné údaje. Skúste načítať jeden mesiac alebo overte pripojenie.');
  }
}
