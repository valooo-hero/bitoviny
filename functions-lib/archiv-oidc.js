// Jediný zapisovač je konkrétny workflow z main. Nepotrebujeme spoločné tajomstvo.
const ISS = 'https://token.actions.githubusercontent.com';
const AUD = 'https://bitoviny.pages.dev/internal/archiv-statistik';
export const AUD_NAVSTEVNOST = 'https://bitoviny.pages.dev/internal/archiv-navstevnosti';
const REPO = 'valooo-hero/bitoviny';

export function povoleneTvrdenia(p, now, audience = AUD) {
  return p?.iss === ISS && (audience === AUD || audience === AUD_NAVSTEVNOST) && p.aud === audience && p.repository === REPO &&
    p.repository_id === '1455590405' && p.ref === 'refs/heads/main' &&
    p.workflow_ref === REPO + '/.github/workflows/archiv-statistik.yml@refs/heads/main' &&
    ['schedule', 'workflow_dispatch'].includes(p.event_name) &&
    Number.isInteger(p.exp) && p.exp > now && p.exp <= now + 600 &&
    Number.isInteger(p.nbf) && p.nbf <= now + 15 &&
    Number.isInteger(p.iat) && p.iat >= now - 600 && p.iat <= now + 15;
}

function dekoduj(s) {
  if (!/^[\w-]+$/.test(s)) throw Error('Neplatné kódovanie tokenu');
  return Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
}
const json = s => JSON.parse(new TextDecoder().decode(dekoduj(s)));

export async function overArchiv(request, nacitaj = fetch, teraz = Date.now(), audience = AUD) {
  const hlavicka = request.headers.get('Authorization') ?? '';
  if (hlavicka.length > 12_000 || !hlavicka.startsWith('Bearer ')) return false;
  const token = hlavicka.slice(7).split('.');
  if (token.length !== 3) return false;
  try {
    const [h, p, podpis] = token;
    const hlav = json(h), tvrdenia = json(p);
    if (hlav.alg !== 'RS256' || typeof hlav.kid !== 'string' ||
      !povoleneTvrdenia(tvrdenia, Math.floor(teraz / 1000), audience)) return false;
    const r = await nacitaj(ISS + '/.well-known/jwks', { redirect: 'manual', signal: AbortSignal.timeout(6000) });
    if (!r.ok) return false;
    const { keys } = await r.json();
    const jwk = keys.find(k => k.kid === hlav.kid && k.kty === 'RSA' && k.use === 'sig');
    if (!jwk) return false;
    const k = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    return await crypto.subtle.verify('RSASSA-PKCS1-v1_5', k, dekoduj(podpis), new TextEncoder().encode(h + '.' + p));
  } catch { return false; }
}
