import { AUD_NAVSTEVNOST, overArchiv } from '../../functions-lib/archiv-oidc.js';
import { obnovNavstevnost } from '../../functions-lib/navstevnost.js';

const odpoved=(x,status)=>Response.json(x,{status,headers:{'Cache-Control':'no-store'}});
export async function onRequestPost({env,request}) {
  if (new URL(request.url).origin !== new URL(AUD_NAVSTEVNOST).origin ||
      !await overArchiv(request,undefined,undefined,AUD_NAVSTEVNOST)) return odpoved({chyba:'Neoprávnený prístup.'},401);
  if (!env.STATISTIKY_DB) return odpoved({chyba:'Archív návštevnosti nie je pripojený.'},503);
  try {
    const r=await obnovNavstevnost(env);
    return odpoved(r,Object.values(r).some(x=>!/^(nenastavene|ulozene|caka_na_prvy_cely_den|bez_reportu)$/.test(x))?502:200);
  } catch { return odpoved({chyba:'Zápis súhrnov zlyhal.'},502); }
}
