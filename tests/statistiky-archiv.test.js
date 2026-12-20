import { test } from 'node:test';
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import { obnovArchiv, citajArchiv } from '../functions-lib/statistiky-archiv.js';
import { obdobie, prazdne } from '../functions-lib/statistiky.js';
import { overArchiv } from '../functions-lib/archiv-oidc.js';

function databaza() {
  const local = new DatabaseSync(':memory:');
  return { local, prepare(sql) {
    // SQLite Node uses named objects for numbered placeholders.
    const build = (args = []) => {
      const prep = local.prepare(sql);
      const params = sql.includes('?2') ? [{ '?1': args[0], '?2': args[1] }] : args;
      return { run: () => prep.run(...params), first: () => prep.get(...params), all: () => ({ results: prep.all(...params) }) };
    };
    return { ...build(), bind: (...args) => build(args) };
  } };
}

test('D1 preserves past windows and distinguishes recorded zero from missing data', async () => {
  const STATISTIKY_DB = databaza();
  const env = { STATISTIKY_DB };
  const datum = Date.parse('2026-12-08T21:40:00Z');
  const suma = { ...prazdne(), volania: 3, cena: 0.015, bezplatne: 2, modely: [{ model: 'n', ...prazdne() }] };
  const stub = async () => ({ dni: { '2026-12-07': suma } });
  await obnovArchiv(env, datum, async () => ({ dni: {} }));
  // Simulate rows written before trace matching was fixed.
  STATISTIKY_DB.local.exec("UPDATE langfuse_den SET statistika=json_remove(statistika,'$.verziaZberu')");
  assert.equal((await citajArchiv(env, obdobie('2026-12', 3), datum, stub)).dni['2026-12-07'], undefined);
  // Jedno volanie doplní najviac 7 dní, workflow endpoint volá opakovane.
  assert.deepEqual(await obnovArchiv(env, datum, stub),
    { ulozeneDni: 7, od: '2026-11-10', do: '2026-11-16', zostava: true, uspesneSparovane: false });
  let vysledok;
  do { vysledok = await obnovArchiv(env, datum, stub); } while (vysledok.zostava);
  assert.deepEqual(vysledok,
    { ulozeneDni: 7, od: '2026-12-01', do: '2026-12-07', zostava: false, uspesneSparovane: true });
  assert.equal((await obnovArchiv(env, datum, stub)).ulozeneDni, 7);
  await assert.rejects(obnovArchiv(env, datum, async () => { throw Error('timeout'); }));
  const r = await citajArchiv(env, obdobie('2026-12', 3), datum, async () => { throw Error('timeout'); });
  assert.equal(r.dni['2026-12-07'].volania, 3);
  assert.equal(r.dni['2026-11-10'].volania, 0);
  assert.equal(r.dni['2026-11-09'], undefined);
  assert.equal(r.mesiace['2026-12'].cena, 0.015);
  assert.deepEqual(r.pokrytie['2026-11'], { ulozeneDni: 21, celeDni: 30, dnesPriebezne: false });
  assert.equal(r.dnesNedostupne, true);
  assert.equal(STATISTIKY_DB.local.prepare('SELECT count(*) AS n FROM langfuse_den').get().n, 28);
  STATISTIKY_DB.local.close();
});

test('GitHub OIDC validates signature, audience, workflow, branch and expiration', async () => {
  const c = crypto.subtle;
  const { publicKey, privateKey } = await c.generateKey({ name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048,
    publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' }, true, ['sign', 'verify']);
  const jwk = { ...await c.exportKey('jwk', publicKey), kid: 'test', use: 'sig' };
  const now = 1796763000;
  const endpoint = 'https://bitoviny.pages.dev/internal/archiv-statistik';
  const claims = { iss: 'https://token.actions.githubusercontent.com', aud: endpoint, repository: 'valooo-hero/bitoviny',
    repository_id: '1455590405', ref: 'refs/heads/main', event_name: 'workflow_dispatch',
    workflow_ref: 'valooo-hero/bitoviny/.github/workflows/archiv-statistik.yml@refs/heads/main',
    iat: now, nbf: now, exp: now + 300 };
  const enc = (j) => Buffer.from(JSON.stringify(j)).toString('base64url');
  async function req(extra = {}, rozbity = false) {
    const t = enc({ alg:'RS256', kid:'test' }) + '.' + enc({ ...claims, ...extra });
    const pod = await c.sign('RSASSA-PKCS1-v1_5', privateKey, Buffer.from(t));
    const podpis = Buffer.from(pod);
    if (rozbity) podpis[0] ^= 1;
    return new Request(endpoint, { method:'POST', headers: { Authorization: 'Bearer ' + t + '.' + podpis.toString('base64url') } });
  }
  const nacitaj = async (url, opts) => {
    assert.equal(opts.redirect, 'manual');
    assert.equal(url, 'https://token.actions.githubusercontent.com/.well-known/jwks');
    return Response.json({ keys: [jwk] });
  };
  assert.equal(await overArchiv(await req(), nacitaj, now * 1000), true);
  for (const extra of [{ event_name: 'pull_request' }, { workflow_ref: 'other' }, { ref: 'refs/heads/fork' }, { aud: 'other' }, { exp: now - 1 }]) {
    assert.equal(await overArchiv(await req(extra), nacitaj, now * 1000), false);
  }
  assert.equal(await overArchiv(await req(), async () => Response.redirect('https://example.test/other'), now * 1000), false);
  assert.equal(await overArchiv(await req({}, true), nacitaj, now * 1000), false);
});

test('Langfuse rejects redirects without forwarding the credentials', async () => {
  const { naklady } = await import('../functions-lib/statistiky.js');
  const env = { LANGFUSE_PUBLIC_KEY: 'public', LANGFUSE_SECRET_KEY: 'secret' };
  let requests = 0;
  await assert.rejects(naklady(env, obdobie('2026-12', 1), async (url, opts) => {
    requests++;
    assert.equal(url.origin, 'https://cloud.langfuse.com');
    assert.equal(opts.redirect, 'manual');
    return Response.redirect('https://example.test/other');
  }), { kod: 'langfuse_http', status: 302 });
  assert.equal(requests, 1);
});

test('Langfuse archive honors Retry-After and retries the same cursor only once', async () => {
  const { naklady } = await import('../functions-lib/statistiky.js');
  const env = { LANGFUSE_PUBLIC_KEY: 'public', LANGFUSE_SECRET_KEY: 'secret' };
  const retry = () => new Response(null, { status: 429, headers: { 'Retry-After': '8' } });
  const sequence = [];
  let i = 0;
  await naklady(env, obdobie('2026-12', 1), async (url) => {
    sequence.push(url.searchParams.get('cursor'));
    return [Response.json({ data: [], meta: { cursor: 'next' } }), retry(),
      Response.json({ data: [], meta: {} }), Response.json({ data: [], meta: {} })][i++];
  }, { opakujPriLimite: true, pockaj: async ms => sequence.push(ms) });
  assert.deepEqual(sequence, [null, 'next', 9000, 'next', null]);
  let requests = 0, pauses = 0;
  await assert.rejects(naklady(env, obdobie('2026-12', 1), async () => { requests++; return retry(); },
    { opakujPriLimite: true, pockaj: async () => { pauses++; } }), { status: 429 });
  assert.equal(requests, 2);
  assert.equal(pauses, 1);
});

test('Agenti: archív 30 dní, živý dnešok, pokrytie a ceny v D1', async () => {
  const { citajAgentov, citajCeny, ulozCeny, overCeny } = await import('../functions-lib/statistiky-archiv.js');
  const { onRequestPost } = await import('../functions/api/statistiky.js');
  const STATISTIKY_DB = databaza();
  const env = { STATISTIKY_DB };
  const datum = Date.parse('2026-12-20T10:00:00Z');
  const agenti = { autorka: { volania: 2, chyby: 0, vstupne: 1000, vystupne: 200 } };
  let vysledok;
  do {
    vysledok = await obnovArchiv(env, datum, async () => ({
      dni: { '2026-12-19': { ...prazdne(), volania: 2, modely: [], agenti } },
    }));
  } while (vysledok.zostava);
  // Starý záznam bez rozpisu agentov na okraji 30-dňového okna sa vynechá.
  STATISTIKY_DB.local.prepare('INSERT INTO langfuse_den (den, statistika, obnovene) VALUES (?, ?, ?)')
    .run('2026-11-21', JSON.stringify({ ...prazdne(), volania: 5, modely: [], verziaZberu: 2 }), '2026-12-01T00:00:00Z');
  const zive = async () => ({ dni: { '2026-12-20': { ...prazdne(), volania: 1, modely: [],
    agenti: { factcheck: { volania: 1, chyby: 0, vstupne: 50, vystupne: 5 } } } } });
  const r = await citajAgentov(env, datum, zive);
  assert.equal(r.pokrytie30, 29);
  assert.equal(r.dnesNedostupne, false);
  assert.equal(r.dni['2026-11-21'], undefined);
  assert.deepEqual(r.dni['2026-12-19'], { volania: 2, agenti });
  assert.equal(r.dni['2026-12-20'].agenti.factcheck.vstupne, 50);
  assert.deepEqual(r.ceny.autorka, { vstupna: 0, vystupna: 0 });
  const bezDneska = await citajAgentov(env, datum, async () => { throw Error('timeout'); });
  assert.equal(bezDneska.dnesNedostupne, true);
  assert.equal(bezDneska.dni['2026-12-20'], undefined);
  assert.equal(bezDneska.pokrytie30, 28);

  assert.equal(overCeny({ autorka: { vstupna: -1, vystupna: 1 } }), null);
  assert.equal(overCeny({ cudzi: { vstupna: 1, vystupna: 1 } }), null);
  assert.equal(overCeny({ autorka: { vstupna: '1', vystupna: 1 } }), null);
  assert.equal(overCeny({ autorka: { vstupna: 10001, vystupna: 1 } }), null);
  await assert.rejects(ulozCeny(env, { autorka: { vstupna: NaN, vystupna: 1 } }));
  const ulozene = await ulozCeny(env, { autorka: { vstupna: 0.1, vystupna: 0.4 } });
  assert.deepEqual(ulozene.autorka, { vstupna: 0.1, vystupna: 0.4 });
  assert.deepEqual((await citajCeny(env)).factcheck, { vstupna: 0, vystupna: 0 });

  const post = (telo) => onRequestPost({ env, request: new Request('https://bitoviny.pages.dev/api/statistiky?typ=ceny',
    { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(telo) }) });
  assert.equal((await post({ ceny: { autorka: { vstupna: -5, vystupna: 1 } } })).status, 400);
  const ok = await post({ ceny: { korektura: { vstupna: 0.05, vystupna: 0.2 } } });
  assert.equal(ok.status, 200);
  assert.deepEqual((await ok.json()).ceny.korektura, { vstupna: 0.05, vystupna: 0.2 });
  STATISTIKY_DB.local.close();
});
