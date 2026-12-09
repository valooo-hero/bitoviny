import { overPoziadavku } from '../../functions-lib/pristup.js';

// Ochrana samotnej stránky, nie iba údajov pod /api.
export async function onRequest({ request, env, next }) {
  const path = new URL(request.url).pathname;
  if (!/^\/admin\/(?:statistiky|navstevnost)(?:\/|\.html|\/index(?:\.html)?)?$/.test(path)) return next();
  if (!['GET', 'HEAD'].includes(request.method)) return new Response(null, {
    status: 405, headers: { Allow: 'GET, HEAD', 'Cache-Control': 'no-store' },
  });
  const { odmietnutie } = await overPoziadavku(
    request.method === 'HEAD' ? new Request(request.url, { headers: request.headers }) : request, env,
  );
  if (odmietnutie?.status === 401) {
    return new Response(null, { status: 302, headers: { Location: '/admin/', 'Cache-Control': 'no-store' } });
  }
  const r = odmietnutie || await next();
  const headers = new Headers(r.headers);
  headers.set('Cache-Control', 'private, no-store');
  headers.set('X-Robots-Tag', 'noindex');
  return new Response(request.method === 'HEAD' ? null : r.body, { status: r.status, headers });
}

