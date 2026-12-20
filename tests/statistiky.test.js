import { test } from 'node:test';
import assert from 'node:assert/strict';
import { naklady, obdobie, redakcnePocty } from '../functions-lib/statistiky.js';
import { vytvorRelaciu, COOKIE_RELACIE } from '../functions-lib/pristup.js';
import { onRequest as stranka } from '../functions/admin/_middleware.js';
import { onRequest as apiGuard } from '../functions/api/_middleware.js';
import { onRequestGet as api } from '../functions/api/statistiky.js';

const env = { GITHUB_CLIENT_ID: 'test', GITHUB_CLIENT_SECRET: 'fake', ADMIN_GITHUB_LOGIN: 'editor' };
const host = 'https://bitoviny.pages.dev';
const s = (x) => [x.odUtc, x.doUtc];

test('mesačné hranice cez letný a zimný čas', () => {
  assert.deepEqual(s(obdobie('2026-03')), ['2026-02-28T23:00:00.000Z', '2026-03-31T22:00:00.000Z']);
  assert.deepEqual(s(obdobie('2026-11', 3)), ['2026-08-31T22:00:00.000Z', '2026-11-30T23:00:00.000Z']);
  assert.equal(obdobie('2026-13'), null);
});

test('PR redakcie sa zoskupujú podľa vytvorenia a dnešného stavu', async () => {
  const repo = 'v/bitoviny';
  const pr = (number, state, merged_at, ref = 'koncept/tema') => ({
    number, created_at: '2026-11-30T23:05:00Z', head: { ref, repo: { full_name: repo } }, state, merged_at,
  });
  const a = pr(1, 'closed', '2026-12-03T11:00:00Z');
  const b = pr(2, 'closed', null);
  const c = pr(3, 'open', null);
  c.head = { ref: 'koncept/stara', label: 'v:koncept/stara', repo: null };
  let strany = 0;
  const pocty = await redakcnePocty({ repo, api: async () => (++strany === 1
    ? { data: [a, b, pr(4, 'open', null, 'oprava/tema')], link: '<url>; rel="next"' }
    : { data: [a, c], link: null }) }, obdobie('2026-12'));
  assert.deepEqual(pocty, { '2026-12-01': { vytvorene: 3, zahodene: 1, zverejnene: 1, koncepty: 1 } });
});

test('Langfuse: stránkovanie, chyby, nulové a neznáme ceny, bez dvojitého započítania', async () => {
  const gen = (id, model, zmeny = {}) => ({ id, type: 'GENERATION', traceName: 'clanok',
    startTime: '2026-11-30T23:05:00Z', providedModelName: model, ...zmeny });
  const platene = gen('a', undefined, { traceName: null, traceId: 'editorial', model: 'gemini', totalCost: 0.015, metadata: '{"bitoviny_provider":"google"}' });
  const nula = gen('b', 'bezplatny', { costDetails: { total: 0 } });
  const neznama = gen('c', 'deepseek', { totalCost: 0, costDetails: {} });
  const chyba = gen('d', undefined, { level: 'ERROR', metadata: { bitoviny_model: 'baidu/model:free', bitoviny_provider: 'openrouter' } });
  const november = gen('n', 'm', { startTime: '2026-11-30T22:59:59Z', totalCost: 0.05 });
  const vynechat = gen('x', 'm', { traceId: 'test', traceName: null, totalCost: 50 });
  let strany = 0;
  const { dni, mesiace } = await naklady({ LANGFUSE_PUBLIC_KEY: 'test', LANGFUSE_SECRET_KEY: 'test' },
    obdobie('2026-12', 3), async (url, opts) => {
      assert.equal(opts.redirect, 'manual');
      assert.ok(opts.headers.Authorization.startsWith('Basic '));
      if (url.searchParams.get('isRootObservation') === 'true') {
        return Response.json({ data: [
          { id: 'root', traceId: 'editorial', name: 'clanok' },
          { id: 'eval', traceId: 'test', name: 'eval-factcheck-chyby' },
        ], meta: {} });
      }
      if (++strany === 1) {
        assert.equal(url.searchParams.get('type'), 'GENERATION');
        assert.ok(!url.searchParams.get('fields').includes('io'));
        return Response.json({ data: [platene, nula, neznama, november, vynechat], meta: { cursor: 'dalsi' } });
      }
      assert.equal(url.searchParams.get('cursor'), 'dalsi');
      return Response.json({ data: [platene, chyba], meta: { cursor: null } });
    });
  assert.equal(mesiace['2026-11'].cena, 0.05);
  assert.equal(mesiace['2026-10'].volania, 0);
  assert.deepEqual(mesiace['2026-12'], { cena: 0.015, volania: 4, bezplatne: 2, bezCeny: 1, chyby: 1 });
  assert.equal(dni['2026-12-01'].modely.find(m => m.provider === 'google').model, 'gemini');
  assert.equal(dni['2026-12-01'].modely.find((m) => m.provider === 'openrouter').bezplatne, 1);
});

test('neprihlásený používateľ nemá stránku ani údaje; editor dostane neskladovanú stránku', async () => {
  let volane = 0;
  const next = () => { volane++; return new Response('stránka'); };
  const page = host + '/admin/statistiky/';
  const data = {};
  const request = new Request(host + '/api/statistiky?typ=naklady&mesiac=2026-12');
  const a = await stranka({ env, request: new Request(page), next });
  assert.equal(a.status, 302);
  assert.equal(a.headers.get('Location'), '/admin/');
  assert.equal(a.headers.get('Cache-Control'), 'no-store');
  assert.equal((await apiGuard({ request, env, data, next })).status, 401);
  assert.equal(volane, 0);

  const relacia = await vytvorRelaciu(env, 'test', 'editor');
  const headers = { Cookie: COOKIE_RELACIE + '=' + relacia };
  const b = await stranka({ env, request: new Request(page, { headers }), next });
  assert.equal(b.status, 200);
  assert.equal(b.headers.get('Cache-Control'), 'private, no-store');
  const result = await apiGuard({ env, request: new Request(request.url, { headers }), data,
    next: () => api({ request, env, data }) });
  assert.equal(result.status, 503);
  assert.match((await result.json()).chyba, /Chýba pripojenie k Langfuse/);
});

test('Langfuse: tokeny podľa agentov z metadát, langgraph_node aj názvu trace', async () => {
  const gen = (id, zmeny = {}) => ({ id, type: 'GENERATION', traceName: null, traceId: 'clanok-1',
    name: 'ChatGoogleGenerativeAI', startTime: '2026-12-20T04:20:00Z', providedModelName: 'gemini', ...zmeny });
  const generacie = [
    // Nový záznam: rola v metadátach; cache je podmnožina hrubého vstupu,
    // súčet bucketov input + cache dá vstup ako v Langfuse UI.
    gen('a', { metadata: { bitoviny_rola: 'autorka' },
      usageDetails: { input: 100, input_cache_read: 20, output: 30, reasoning: 5, total: 155 } }),
    // Historický záznam v trace clanok: rolu určuje langgraph_node.
    gen('b', { metadata: { langgraph_node: 'korektura' }, usage: { input: 10, output: 2 } }),
    gen('c', { metadata: { langgraph_node: 'oprava' }, usageDetails: { input: 7, output: 3 } }),
    gen('d', { metadata: { langgraph_node: 'rozsirenie' }, inputTokens: 4, outputTokens: 1 }),
    gen('e', { metadata: { langgraph_node: 'fotoeditor' }, usageDetails: { cached_input: 6, output: 2 } }),
    // Samostatné traces bez langgraph_node: rola podľa názvu koreňovej trace.
    gen('f', { traceId: 'vyber-1', usageDetails: { input: 50, output: 5 } }),
    gen('g', { traceId: 'duplicity-1', usageDetails: { input: 40, output: 4 } }),
    gen('h', { traceId: 'factcheck-1', usageDetails: { input: 9, output: 9, total: 18 } }),
    // Bez roly aj uzla v trace clanok: nezaradené, neplatné tokeny ako 0.
    gen('i', { level: 'ERROR', usageDetails: { input: 'x', output: -1 } }),
  ];
  const { dni } = await naklady({ LANGFUSE_PUBLIC_KEY: 'test', LANGFUSE_SECRET_KEY: 'test' },
    obdobie('2026-12'), async (url) => {
      if (url.searchParams.get('isRootObservation') === 'true') {
        return Response.json({ data: [
          { id: 'r1', traceId: 'clanok-1', name: 'clanok' },
          { id: 'r2', traceId: 'vyber-1', name: 'vyber-tem' },
          { id: 'r3', traceId: 'duplicity-1', name: 'kontrola-duplicit' },
          { id: 'r4', traceId: 'factcheck-1', name: 'factcheck-po-korekture' },
        ], meta: {} });
      }
      return Response.json({ data: generacie, meta: {} });
    });
  assert.deepEqual({ ...dni['2026-12-20'].agenti }, {
    autorka: { volania: 3, chyby: 0, vstupne: 131, vystupne: 39 },
    korektura: { volania: 1, chyby: 0, vstupne: 10, vystupne: 2 },
    fotoeditor: { volania: 1, chyby: 0, vstupne: 6, vystupne: 2 },
    vyber_tem: { volania: 1, chyby: 0, vstupne: 50, vystupne: 5 },
    kontrola_duplicit: { volania: 1, chyby: 0, vstupne: 40, vystupne: 4 },
    factcheck: { volania: 1, chyby: 0, vstupne: 9, vystupne: 9 },
    nezname: { volania: 1, chyby: 1, vstupne: 0, vystupne: 0 },
  });
});
