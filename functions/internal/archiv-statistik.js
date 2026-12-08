import { overArchiv } from '../../functions-lib/archiv-oidc.js';
import { obnovArchiv } from '../../functions-lib/statistiky-archiv.js';

const odpoved = (x, status) => Response.json(x, { status, headers: { 'Cache-Control': 'no-store' } });
export async function onRequestPost({ env, request }) {
  if (new URL(request.url).origin !== 'https://bitoviny.pages.dev' || !await overArchiv(request)) {
    return odpoved({ chyba: 'Neoprávnený prístup.' }, 401);
  }
  if (!(env.STATISTIKY_DB && env.LANGFUSE_PUBLIC_KEY && env.LANGFUSE_SECRET_KEY)) {
    return odpoved({ chyba: 'Archív nemá nastavené úložisko alebo pripojenie k Langfuse.' }, 503);
  }
  try {
    return odpoved(await obnovArchiv(env), 200);
  } catch {
    return odpoved({ chyba: 'Obnova archívu zlyhala; ukladanie sa nedokončilo.' }, 502);
  }
}
