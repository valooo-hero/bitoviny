import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import assert from 'node:assert/strict';
import test from 'node:test';
import { klucVyluceniaMerania, nastavPrepinacMerania } from '../src/lib/meranie.js';

const layout = readFileSync(new URL('../src/layouts/Base.astro', import.meta.url), 'utf8');
const kod = layout.match(/<script define:vars=\{\{ klucVyluceniaMerania \}\}>([\s\S]*?)<\/script>/)[1];
const produkcia = 'https://bitoviny.pages.dev';
function vlozene(ulozisko, origin = produkcia, pathname = '/clanok/test/') {
  const skripty = [];
  runInNewContext(kod, {
    klucVyluceniaMerania,
    location: { origin, pathname },
    get localStorage() { return ulozisko(); },
    document: { createElement: () => ({ dataset: {} }), body: { append: s => skripty.push(s) } },
  });
  return skripty.map(s => s.src);
}
function ovladanie(ulozisko) {
  let zmena;
  const prepinac = { checked: false, disabled: true, addEventListener: (_, f) => { zmena = f; } };
  const stav = { textContent: '' };
  nastavPrepinacMerania(prepinac, stav, ulozisko);
  return { prepinac, stav, klik(checked) { prepinac.checked = checked; zmena(); } };
}

test('prepínač vypne beacon iba pre svoje úložisko a dá sa vrátiť', () => {
  const data = new Map();
  const ulozisko = () => ({ getItem: k => data.get(k) ?? null, setItem: (k, v) => data.set(k, v), removeItem: k => data.delete(k) });
  const a = ovladanie(ulozisko);
  assert.equal(a.prepinac.disabled, false);
  assert.deepEqual(vlozene(ulozisko), ['https://static.cloudflareinsights.com/beacon.min.js']);
  a.klik(true);
  assert.deepEqual([...data], [[klucVyluceniaMerania, '1']]);
  assert.equal(ovladanie(ulozisko).prepinac.checked, true);
  assert.deepEqual(vlozene(ulozisko), []);
  assert.equal(vlozene(() => ({ getItem: () => null })).length, 1);
  a.klik(false);
  assert.equal(data.size, 0);
  assert.equal(vlozene(ulozisko).length, 1);
});

test('preview a interné stránky zostávajú vylúčené', () => {
  const prazdne = () => ({ getItem: () => null });
  assert.deepEqual(vlozene(prazdne, 'https://preview.bitoviny.pages.dev'), []);
  for (const cesta of ['/admin/', '/api/navstevnost', '/internal/archiv-navstevnosti']) {
    assert.deepEqual(vlozene(prazdne, produkcia, cesta), []);
  }
});

test('nedostupné úložisko nerozbije web ani nepotvrdí neuloženú voľbu', () => {
  const chyba = () => { throw Error('Storage disabled'); };
  assert.equal(vlozene(chyba).length, 1);
  const a = ovladanie(chyba);
  assert.equal(a.prepinac.disabled, true);
  assert.match(a.stav.textContent, /neumožňuje/);
  const b = ovladanie(() => ({ getItem: () => null, setItem: chyba }));
  b.klik(true);
  assert.equal(b.prepinac.checked, false);
  assert.match(b.stav.textContent, /nepodarilo/);
});
