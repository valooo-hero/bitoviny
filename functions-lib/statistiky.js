const zona = 'Europe/Bratislava';
const datum = new Intl.DateTimeFormat('sv-SE', { timeZone: zona, year: 'numeric', month: '2-digit', day: '2-digit' });
const hodiny = new Intl.DateTimeFormat('sv-SE', { timeZone: zona, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' });
const produkcia = new Set(['vyber-tem', 'clanok', 'factcheck-po-korekture', 'kontrola-duplicit']);
export const ROLY_AGENTOV = ['vyber_tem', 'kontrola_duplicit', 'autorka', 'factcheck', 'korektura', 'fotoeditor', 'nezname'];
const znameRoly = new Set(ROLY_AGENTOV);
// Trace jedného agenta; trace 'clanok' obsahuje viac rolí, preto tu chýba.
const rolaPodlaTrasy = { 'vyber-tem': 'vyber_tem', 'kontrola-duplicit': 'kontrola_duplicit', 'factcheck-po-korekture': 'factcheck' };
export const den = (cas) => datum.format(new Date(cas));
export const mesiac = (cas) => den(cas).slice(0, 7);

export function posunMesiac(m, posun) {
  const [rok, cislo] = m.split('-').map(Number);
  return new Date(Date.UTC(rok, cislo - 1 + posun, 1)).toISOString().slice(0, 7);
}

function polnoc(m) {
  const utc = Date.parse(m + (m.length === 7 ? '-01' : '') + 'T00:00:00Z');
  const [h, min] = hodiny.format(new Date(utc)).split(':').map(Number);
  return new Date(utc - (h * 60 + min) * 60_000).toISOString();
}

export function obdobie(m, pocet = 1) {
  if (!/^20\d\d-(0[1-9]|1[0-2])$/.test(m ?? '') || m > mesiac(Date.now())) return null;
  const od = posunMesiac(m, 1 - pocet);
  const doM = posunMesiac(m, 1);
  return { od, doM, odUtc: polnoc(od), doUtc: polnoc(doM) };
}

export async function redakcnePocty(gh, rozsah) {
  const dni = new Map();
  const cisla = new Set();
  const od = Date.parse(rozsah.odUtc), doUtc = Date.parse(rozsah.doUtc);
  for (let strana = 1; strana <= 30; strana++) {
    const { data: prs, link } = await gh.api('GET',
      '/pulls?state=all&base=main&sort=created&direction=desc&per_page=100&page=' + strana, undefined, true);
    for (const pr of prs) {
      if (cisla.has(pr.number)) continue;
      cisla.add(pr.number);
      const vytvorene = Date.parse(pr.created_at);
      if (!(vytvorene >= od && vytvorene < doUtc)) continue;
      if (!pr.head?.ref?.startsWith('koncept/')) continue;
      if (pr.head.repo?.full_name ? pr.head.repo.full_name !== gh.repo :
        pr.head.label?.split(':')[0]?.toLowerCase() !== gh.repo.split('/')[0].toLowerCase()) continue;
      const kluc = den(pr.created_at);
      const d = dni.get(kluc) ?? { vytvorene: 0, zahodene: 0, zverejnene: 0, koncepty: 0 };
      d.vytvorene++;
      if (pr.merged_at) d.zverejnene++;
      else if (pr.state === 'closed') d.zahodene++;
      else d.koncepty++;
      dni.set(kluc, d);
    }
    if (!link?.includes('rel="next"') || Date.parse(prs.at(-1)?.created_at) < od) {
      return Object.fromEntries(dni);
    }
  }
  throw new Error('GitHub nevrátil úplné údaje pre vybraný mesiac.');
}

export function rozsahDni(odDen, doDen) {
  const koniec = doDen.slice(0, 7);
  return { odDen, doDen, od: odDen.slice(0, 7),
    doM: doDen.endsWith('-01') ? koniec : posunMesiac(koniec, 1),
    odUtc: polnoc(odDen), doUtc: polnoc(doDen) };
}

export function posunDen(d, posun) {
  return new Date(Date.parse(d + 'T00:00:00Z') + posun * 86400000).toISOString().slice(0, 10);
}

export const prazdne = () => ({ volania: 0, chyby: 0, bezplatne: 0, bezCeny: 0, cena: 0 });
const jeCena = (n) => typeof n === 'number' && Number.isFinite(n) && n >= 0;
const pocetTokenov = (n) => (typeof n === 'number' && Number.isFinite(n) && n > 0 ? n : 0);

// Buckety v usageDetails sa neprekrývajú: cache patrí k vstupu, reasoning
// k výstupu. Kľúč 'total' je súčet, preto sa vynecháva.
function tokeny(o) {
  const detaily = o.usageDetails && typeof o.usageDetails === 'object' ? o.usageDetails : null;
  if (detaily) {
    let vstupne = 0, vystupne = 0;
    for (const [kluc, hodnota] of Object.entries(detaily)) {
      const k = kluc.toLowerCase();
      if (k.includes('total')) continue;
      if (k.includes('input') || k.includes('cache') || k.includes('cached')) vstupne += pocetTokenov(hodnota);
      else if (k.includes('output') || k.includes('reasoning')) vystupne += pocetTokenov(hodnota);
    }
    if (vstupne || vystupne) return { vstupne, vystupne };
  }
  const usage = o.usage && typeof o.usage === 'object' ? o.usage : {};
  return {
    vstupne: pocetTokenov(usage.input ?? usage.promptTokens ?? o.inputTokens),
    vystupne: pocetTokenov(usage.output ?? usage.completionTokens ?? o.outputTokens),
  };
}

export function zaznamenaj(pozorovanie, rozsah, dni, mesiace, redakcneTrasy = new Map()) {
  const o = pozorovanie;
  const nazovTrasy = produkcia.has(o.traceName) ? o.traceName
    : redakcneTrasy instanceof Map ? redakcneTrasy.get(o.traceId) : undefined;
  if (o.type !== 'GENERATION' || (!nazovTrasy && !redakcneTrasy.has(o.traceId)) || !Number.isFinite(Date.parse(o.startTime))) return;
  const d = den(o.startTime);
  const m = d.slice(0, 7);
  if (m < rozsah.od || m >= rozsah.doM || d < (rozsah.odDen ?? "") || d >= (rozsah.doDen ?? "9999")) return;
  let meta = o.metadata;
  if (typeof meta === 'string') {
    try { meta = JSON.parse(meta); } catch { meta = null; }
  }
  meta = meta && typeof meta === 'object' ? meta : {};
  const provider = meta.bitoviny_provider || meta.ls_provider || '';
  const model = meta.bitoviny_model || o.model || o.providedModelName || meta.ls_model_name || 'Neznámy model';
  const chyba = o.level === 'ERROR';
  const zadarmoPodlaTarify = model.endsWith(':free') || meta.bitoviny_free === '1';
  const cena = zadarmoPodlaTarify ? 0 : jeCena(o.costDetails?.total) ? o.costDetails.total :
    (jeCena(o.totalCost) && o.totalCost > 0) ? o.totalCost : null;
  const zadarmo = cena === 0;
  const sucty = mesiace[m] ??= prazdne();
  const denny = dni[d] ??= { ...prazdne(), modely: Object.create(null), agenti: Object.create(null) };
  denny.agenti ??= Object.create(null);
  const key = JSON.stringify([provider, model]);
  const riadok = denny.modely[key] ??= { provider, model, ...prazdne() };
  for (const x of [sucty, denny, riadok]) {
    x.volania++;
    x.chyby += Number(chyba);
    x.bezplatne += Number(zadarmo);
    x.bezCeny += Number(cena === null && !zadarmo);
    x.cena += cena ?? 0;
  }
  // Historické záznamy nemajú bitoviny_rola; vnútri trace 'clanok' rolu
  // určuje langgraph_node (oprava a rozšírenie používajú model autorky),
  // samostatné traces patria jedinému agentovi podľa názvu.
  const uzol = { oprava: 'autorka', rozsirenie: 'autorka' }[meta.langgraph_node] ?? meta.langgraph_node;
  const rola = znameRoly.has(meta.bitoviny_rola) ? meta.bitoviny_rola
    : znameRoly.has(uzol) ? uzol
    : znameRoly.has(o.name) ? o.name
    : rolaPodlaTrasy[nazovTrasy] ?? 'nezname';
  const agent = denny.agenti[rola] ??= { volania: 0, chyby: 0, vstupne: 0, vystupne: 0 };
  const { vstupne, vystupne } = tokeny(o);
  agent.volania++;
  agent.chyby += Number(chyba);
  agent.vstupne += vstupne;
  agent.vystupne += vystupne;
}

export class ChybaLangfuse extends Error {
  constructor(kod, status) {
    super(kod === 'langfuse_http' ? 'Langfuse nevrátil údaje (HTTP ' + status + ').' : 'Langfuse: ' + kod);
    this.kod = kod;
    this.status = status;
  }
}

export async function naklady(env, rozsah, nacitaj = fetch, {
  opakujPriLimite = false,
  pockaj = ms => new Promise(resolve => setTimeout(resolve, ms)),
} = {}) {
  const url = new URL('/api/public/v2/observations', env.LANGFUSE_HOST || 'https://cloud.langfuse.com');
  if (url.protocol !== 'https:' || url.username || url.password) throw new Error('Neplatná adresa Langfuse.');
  const auth = btoa(env.LANGFUSE_PUBLIC_KEY + ':' + env.LANGFUSE_SECRET_KEY);
  const dni = Object.create(null), mesiace = Object.create(null);
  for (let m = rozsah.od; m < rozsah.doM; m = posunMesiac(m, 1)) mesiace[m] = prazdne();
  const limit = '1000';
  // Jeden spoločný rozpočet: Hobby Worker má limit podpožiadaviek.
  let zvysneDopyty = 42;
  let opakovane = false;
  async function strankuj(parametre, spracuj) {
    const cursory = new Set(), ids = new Set();
    let cursor;
    while (zvysneDopyty-- > 0) {
      url.search = new URLSearchParams(cursor ? { cursor } : parametre).toString();
      const signal = AbortSignal.timeout(30_000);
      let r, data;
      try {
        r = await nacitaj(url, {
          headers: { Authorization: 'Basic ' + auth, Accept: 'application/json' },
          redirect: 'manual', signal,
        });
        if (r.ok) data = await r.json();
      } catch {
        throw new ChybaLangfuse(signal.aborted ? 'langfuse_timeout' : r ? 'langfuse_odpoved' : 'langfuse_spojenie');
      }
      if (r.status === 429 && opakujPriLimite && !opakovane) {
        const hlavicka = r.headers.get('Retry-After');
        const sekundy = hlavicka === null ? 60 : /^\d+$/.test(hlavicka) ? Number(hlavicka) :
          Math.ceil((Date.parse(hlavicka) - Date.now()) / 1000);
        if (Number.isFinite(sekundy) && sekundy <= 60) {
          opakovane = true;
          await pockaj((Math.max(1, sekundy) + 1) * 1000);
          continue;
        }
      }
      if (!r.ok) throw new ChybaLangfuse('langfuse_http', r.status);
      if (!Array.isArray(data?.data) || !data.meta) throw new ChybaLangfuse('langfuse_odpoved');
      for (const o of data.data) {
        if (ids.has(o.id)) continue;
        ids.add(o.id);
        spracuj(o);
      }
      cursor = data.meta.cursor ?? data.meta.nextCursor;
      if (!cursor) return;
      if (cursory.has(cursor)) break;
      cursory.add(cursor);
    }
    throw new ChybaLangfuse('langfuse_strankovanie');
  }

  // Názov redakčnej úlohy je na koreňovom pozorovaní. Pole traceName
  // v zázname vnoreného GENERATION je v tomto projekte prázdne.
  const redakcneTrasy = new Map();
  await strankuj({
    fromStartTime: new Date(Date.parse(rozsah.odUtc) - 86400_000).toISOString(),
    toStartTime: rozsah.doUtc, isRootObservation: 'true', fields: 'core,basic', limit,
  }, o => { if (typeof o.traceId === 'string' && produkcia.has(o.name)) redakcneTrasy.set(o.traceId, o.name); });

  await strankuj({
    fromStartTime: rozsah.odUtc, toStartTime: rozsah.doUtc, type: 'GENERATION',
    fields: 'core,basic,model,usage,metadata,trace_context', limit,
  }, o => zaznamenaj(o, rozsah, dni, mesiace, redakcneTrasy));
  for (const d of Object.values(dni)) d.modely = Object.values(d.modely)
    .sort((a, b) => b.cena - a.cena || b.volania - a.volania || a.model.localeCompare(b.model));
  return { dni, mesiace };
}
