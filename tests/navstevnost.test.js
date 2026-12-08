import { test } from 'node:test';
import assert from 'node:assert/strict';
import { cloudflareDen, zhrnNavstevnost } from '../functions-lib/navstevnost.js';
import { AUD_NAVSTEVNOST, povoleneTvrdenia } from '../functions-lib/archiv-oidc.js';

test('traffic archive keeps only aggregates and distinguishes rolling weeks and Google', async () => {
  const d=await cloudflareDen('test','2026-12-10',async (u,o)=>{
    assert.match(JSON.parse(o.body).query,/2026-12-09T23:00:00/);
    assert.match(JSON.parse(o.body).query,/2026-12-10T23:00:00/);
    assert.equal(o.redirect,'manual');
    return Response.json({data:{viewer:{accounts:[{
      celkom:[{count:17,sum:{visits:9}}],
      clanky:[{count:4,dimensions:{requestPath:'/clanok/abc/'}},{count:3,dimensions:{requestPath:'/clanok/abc'}},
        {count:7,dimensions:{requestPath:'/clanok/abc?secret=1'}},{count:1,dimensions:{requestPath:'/admin/'}}],
      zdroje:[{sum:{visits:4},dimensions:{refererHost:'Search.Example'}},{sum:{visits:3},dimensions:{refererHost:''}},
        {sum:{visits:2},dimensions:{refererHost:'bitoviny.pages.dev'}}],
    }]}}});
  });
  assert.deepEqual(Object.entries(d.clanky),[['/clanok/abc/',7]]);
  assert.deepEqual(Object.entries(d.zdroje),[['search.example',4],['Priamy alebo neznámy',3]]);
  const row=(zdroj,den,x)=>({zdroj,den,udaje:JSON.stringify(x)});
  const x=zhrnNavstevnost([row('cloudflare','2026-12-10',d),row('cloudflare','2026-12-04',d),
    row('google:web','2026-12-10',{kliknutia:3,zobrazenia:99})],'2026-12-16');
  assert.equal(x.mesiace['2026-12'].zobrazenia,34);
  assert.equal(x.aktualne.navstevy,9);
  assert.equal(x.predtym.navstevy,9);
  assert.equal(x.google['google:web']['2026-12'].kliknutia,3);
  assert.deepEqual(x.clanky,[['/clanok/abc/',7]]);
});

test('traffic and Langfuse have different OIDC audiences',()=>{
  const now=11000;
  const claims={iss:'https://token.actions.githubusercontent.com',aud:AUD_NAVSTEVNOST,
    repository:'valooo-hero/bitoviny',repository_id:'1455590405',ref:'refs/heads/main',
    workflow_ref:'valooo-hero/bitoviny/.github/workflows/archiv-statistik.yml@refs/heads/main',
    event_name:'schedule',exp:now+300,nbf:now,iat:now};
  assert.equal(povoleneTvrdenia(claims,now),false);
  assert.equal(povoleneTvrdenia(claims,now,AUD_NAVSTEVNOST),true);
  assert.equal(povoleneTvrdenia({...claims,workflow_ref:'other'},now,AUD_NAVSTEVNOST),false);
});
