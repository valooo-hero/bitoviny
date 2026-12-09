import { den, posunDen, rozsahDni } from './statistiky.js';

const host = 'bitoviny.pages.dev';
const konto = 'a7982c4d9c28957a82c59bde71b52884';
const googleSite = 'https://bitoviny.pages.dev/';
const tabulka = 'CREATE TABLE IF NOT EXISTS navstevnost_den (zdroj TEXT NOT NULL, den TEXT NOT NULL, udaje TEXT NOT NULL CHECK(json_valid(udaje)), PRIMARY KEY(zdroj, den)) WITHOUT ROWID';
export const hladania = ['web', 'googleNews', 'discover'];
const gsc = t => 'google:' + t;
const cele = n => typeof n === 'number' && Number.isFinite(n) && n >= 0;
const vysledky = r => r.meta?.changes ?? 0;
const timeout = () => ({ redirect: 'manual', signal: AbortSignal.timeout(15000) });
const GoogleDen = new Intl.DateTimeFormat('en-CA', {timeZone:'America/Los_Angeles', year:'numeric', month:'2-digit', day:'2-digit'});

export async function cloudflareDen(token, d, nacitaj = fetch) {
  const { odUtc, doUtc } = rozsahDni(d,posunDen(d,1));
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) throw Error('cloudflare_neuplne');
  const query = `query {
    viewer { accounts(filter: {accountTag: "${konto}"}) {
      celkom: rumPageloadEventsAdaptiveGroups(limit: 1, filter: {requestHost: "bitoviny.pages.dev", datetime_geq: "${odUtc}", datetime_lt: "${doUtc}"}) { count sum { visits } }
      clanky: rumPageloadEventsAdaptiveGroups(limit: 400, orderBy: [count_DESC], filter: {requestHost: "bitoviny.pages.dev", requestPath_like: "/clanok/%", datetime_geq: "${odUtc}", datetime_lt: "${doUtc}"}) { count dimensions { requestPath } }
      zdroje: rumPageloadEventsAdaptiveGroups(limit: 300, orderBy: [sum_visits_DESC], filter: {requestHost: "bitoviny.pages.dev", datetime_geq: "${odUtc}", datetime_lt: "${doUtc}"}) { sum { visits } dimensions { refererHost } }
    }}
  }`;
  const r = await nacitaj('https://api.cloudflare.com/client/v4/graphql', {
    ...timeout(), method:'POST', headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},
    body:JSON.stringify({query}),
  });
  if (!r.ok) throw Error('cloudflare_http_' + r.status);
  const x = await r.json();
  if (x.errors?.length) throw Error('cloudflare_graphql');
  const a = x.data?.viewer?.accounts?.[0];
  if (!Array.isArray(a?.celkom) || !Array.isArray(a?.clanky) || !Array.isArray(a?.zdroje)) throw Error('cloudflare_neuplne');
  const zobrazenia = a.celkom[0]?.count ?? 0, navstevy = a.celkom[0]?.sum?.visits ?? 0;
  if (!cele(zobrazenia) || !cele(navstevy)) throw Error('cloudflare_neuplne');
  const clanky = Object.create(null), zdroje = Object.create(null);
  for (const x of a.clanky) {
    const p = x.dimensions?.requestPath;
    if (typeof p !== 'string' || !/^\/clanok\/[a-z0-9-]{1,150}\/?$/.test(p) || !cele(x.count)) continue;
    const k = p.replace(/\/$/, '') + '/';
    clanky[k] = (clanky[k] ?? 0) + x.count;
  }
  for (const x of a.zdroje) {
    const p = x.dimensions?.refererHost ?? '', n = x.sum?.visits;
    if (typeof p !== 'string' || p === host || p.length > 200 || !/^[a-z0-9.-]*$/i.test(p) || !cele(n) || !n) continue;
    const k = p.toLowerCase() || 'Priamy alebo neznámy';
    zdroje[k] = (zdroje[k] ?? 0) + n;
  }
  return {zobrazenia,navstevy,clanky,zdroje,obmedzene:a.clanky.length===400 || a.zdroje.length===300};
}

const kod64 = s => btoa(String.fromCharCode(...s)).replace(/=/g,'').replace(/\+/g,'-').replace(/\//g,'_');
const enc = new TextEncoder();
async function googleToken(credentials, nacitaj) {
  const { client_email, private_key } = JSON.parse(credentials);
  if (typeof client_email !== 'string' || !/^[^@\s]+@[^@\s]+\.gserviceaccount\.com$/.test(client_email) ||
      typeof private_key !== 'string' || !private_key.includes('-----BEGIN PRIVATE KEY-----')) throw Error('google_konfiguracia');
  const key = await crypto.subtle.importKey('pkcs8', Uint8Array.from(atob(private_key
    .replace(/-----BEGIN PRIVATE KEY-----|-----END PRIVATE KEY-----|\s/g,'')), c=>c.charCodeAt(0)),
    {name:'RSASSA-PKCS1-v1_5',hash:'SHA-256'},false,['sign']);
  const now = Math.floor(Date.now()/1000);
  const jwt = [
    {alg:'RS256',typ:'JWT'},
    {iss:client_email, scope:'https://www.googleapis.com/auth/webmasters.readonly', aud:'https://oauth2.googleapis.com/token', iat:now, exp:now+900},
  ].map(p=>kod64(enc.encode(JSON.stringify(p)))).join('.');
  const sig=await crypto.subtle.sign('RSASSA-PKCS1-v1_5',key,enc.encode(jwt));
  const r=await nacitaj('https://oauth2.googleapis.com/token',{...timeout(),method:'POST',
    body:new URLSearchParams({grant_type:'urn:ietf:params:oauth:grant-type:jwt-bearer',assertion:jwt+'.'+kod64(new Uint8Array(sig))})});
  if (!r.ok) throw Error('google_oauth_' + r.status);
  const token=(await r.json()).access_token;
  if (typeof token !== 'string' || !token) throw Error('google_oauth');
  return token;
}

async function googlePrehlad(token, typ, startDate, endDate, nacitaj) {
  const r=await nacitaj('https://www.googleapis.com/webmasters/v3/sites/'+encodeURIComponent(googleSite)+'/searchAnalytics/query',
    {...timeout(),method:'POST',headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},
      body:JSON.stringify({type:typ,startDate,endDate,dimensions:['date'],dataState:'final',rowLimit:25000})});
  if (!r.ok) throw Error('google_http_'+r.status);
  const t=(await r.json()).rows ?? [];
  if (!Array.isArray(t)) throw Error('google_neuplne');
  return t.filter(x=>/^\d{4}-\d{2}-\d{2}$/.test(x.keys?.[0]) && x.keys[0]>=startDate && x.keys[0]<=endDate && cele(x.clicks) && cele(x.impressions))
    .map(x=>[x.keys[0],{kliknutia:x.clicks,zobrazenia:x.impressions}]);
}

async function zapis(db, zdroj, dni) {
  if (!dni.length) return 0;
  if (zdroj.startsWith('google:')) {
    const r=await db.prepare(`INSERT INTO navstevnost_den (zdroj, den, udaje)
      SELECT ?1, json_extract(value,'$[0]'), json_extract(value,'$[1]') FROM json_each(?2) WHERE true
      ON CONFLICT(zdroj,den) DO UPDATE SET udaje=excluded.udaje`).bind(zdroj,JSON.stringify(dni)).run();
    return vysledky(r);
  }
  const r=await db.batch(dni.map(([d,x])=>db.prepare(
    'INSERT INTO navstevnost_den (zdroj, den, udaje) VALUES (?1,?2,?3) ON CONFLICT(zdroj,den) DO UPDATE SET udaje=excluded.udaje'
  ).bind(zdroj,d,JSON.stringify(x))));
  return r.reduce((n,x)=>n+vysledky(x),0);
}

export async function obnovNavstevnost(env, cas=Date.now(), nacitaj=fetch) {
  const stats={cloudflare:'nenastavene',google:'nenastavene'};
  const db=env.STATISTIKY_DB;
  await db.prepare(tabulka).run();
  if (env.CF_WEB_ANALYTICS_READ_TOKEN) {
    const dnes=den(cas), start='2026-12-10', doDna=[start,posunDen(dnes,-7)].sort().at(-1);
    // Deň zapnutia je neúplný; prvé súhrny sú až za nasledujúci celý deň.
    const dni=[];
    try {
      for (let d=doDna;d<dnes;d=posunDen(d,1)) dni.push([d,await cloudflareDen(env.CF_WEB_ANALYTICS_READ_TOKEN,d,nacitaj)]);
      await zapis(db,'cloudflare',dni);
      stats.cloudflare=dni.length ? 'ulozene' : 'caka_na_prvy_cely_den';
    } catch (e) { stats.cloudflare=/^cloudflare_(?:http_\d{3}|graphql|neuplne)$/.test(e?.message) ? e.message : 'cloudflare_nedostupne'; }
  }
  if (env.GSC_SERVICE_ACCOUNT) {
    try {
      const token=await googleToken(env.GSC_SERVICE_ACCOUNT,nacitaj);
      const dnes=GoogleDen.format(new Date(cas));
      const prvy=!(await db.prepare("SELECT 1 AS ano FROM navstevnost_den WHERE zdroj LIKE 'google:%' LIMIT 1").first());
      const koniec=posunDen(dnes,-3), zaciatok=posunDen(koniec,prvy?-27:-9);
      const typy=await Promise.all(hladania.map(async t=>{
        const r=await googlePrehlad(token,t,zaciatok,koniec,nacitaj);
        await zapis(db,gsc(t),r);
        return r.length;
      }));
      stats.google=typy.some(Boolean) ? 'ulozene' : 'bez_reportu';
    } catch (e) { stats.google=/^google_(?:http_\d{3}|oauth_\d{3}|konfiguracia|neuplne)$/.test(e?.message) ? e.message : 'google_nedostupne'; }
  }
  return stats;
}

export function zhrnNavstevnost(riadky, dnes) {
  const vys={aktualne:{navstevy:0,zobrazenia:0,dni:0},predtym:{navstevy:0,zobrazenia:0,dni:0},mesiace:{},clanky:[],zdroje:[],google:{}};
  const cl=new Map(), zd=new Map(), pred7=posunDen(dnes,-7), pred14=posunDen(dnes,-14);
  const plus=(map,obj)=>{for(const [k,v] of Object.entries(obj ?? {})) map.set(k,(map.get(k)??0)+v);};
  const top=m=>[...m].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0])).slice(0,10);
  const obdobie=(k,up)=>k[up]??={navstevy:0,zobrazenia:0,dni:0};
  const cfPridaj=(k,x)=>{k.navstevy+=x.navstevy;k.zobrazenia+=x.zobrazenia;k.dni++;};
  for (const r of riadky) {
    const x=JSON.parse(r.udaje), mesiac=r.den.slice(0,7);
    if (r.zdroj==='cloudflare' && r.den<dnes) {
      cfPridaj(obdobie(vys.mesiace,mesiac),x);
      if (r.den>=pred7) {
        cfPridaj(vys.aktualne,x);plus(cl,x.clanky);plus(zd,x.zdroje);
        if (x.obmedzene) vys.obmedzene=true;
      } else if (r.den>=pred14) cfPridaj(vys.predtym,x);
    } else if (hladania.some(t=>gsc(t)===r.zdroj)) {
      const mes=(vys.google[r.zdroj]??={});
      const t=mes[mesiac]??={kliknutia:0,zobrazenia:0,dni:0};
      t.kliknutia+=x.kliknutia;t.zobrazenia+=x.zobrazenia;t.dni++;
    }
  }
  vys.clanky=top(cl);vys.zdroje=top(zd);
  return vys;
}

export async function citajNavstevnost(env, cas=Date.now()) {
  const db=env.STATISTIKY_DB;
  const conf={cloudflare:!!env.CF_WEB_ANALYTICS_READ_TOKEN,google:!!env.GSC_SERVICE_ACCOUNT};
  const t=await db.prepare("SELECT 1 AS ano FROM sqlite_master WHERE type='table' AND name='navstevnost_den'").first();
  const dnes=den(cas), start=posunDen(dnes.slice(0,7)+'-01',-370).slice(0,7)+'-01';
  const r=t ? await db.prepare('SELECT zdroj, den, udaje FROM navstevnost_den WHERE den >= ? ORDER BY den DESC').bind(start).all() : {results:[]};
  return {...zhrnNavstevnost(r.results,dnes),conf};
}
