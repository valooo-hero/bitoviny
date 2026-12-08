import { citajNavstevnost } from '../../functions-lib/navstevnost.js';
export async function onRequestGet({env}) {
  if (!env.STATISTIKY_DB) return Response.json({chyba:'Archív návštevnosti nie je pripojený.'},{status:503});
  try {return Response.json(await citajNavstevnost(env),{headers:{'Cache-Control':'private, no-store'}});}
  catch {return Response.json({chyba:'Archív návštevnosti nie je dostupný.'},{status:502});}
}
