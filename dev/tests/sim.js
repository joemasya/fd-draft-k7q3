const {mk}=require('./h.js');
function go(file){const w=mk(file);const R={m:0,g:0,pen:0,pm:0,save:0,so:0,kicks:0,bad:0,soHome:0,dec:{},conv:[0,0]};const T0=Date.now();
for(const n of [2,3,4,5,7]){w.C(`[data-a=setN][data-v="${n}"]`);w.C('[data-a=jump][data-v="sim"]');w.S.extraOn=true;w.fixNeeds();w.S.names.forEach((_,t)=>[0,1,2].forEach(k=>w.S.extra[t][k]=w.drawExtra(t,k)));
 for(let i=0;i<(n===2?500:120);i++)for(const md of [8,11]){const s=w.runTournament(md);
  if(w.decisiveIx){const d=w.decisiveIx(s),k=n+'/'+md;R.dec[k]=R.dec[k]||{};const b=s.matches.length-1-d;R.dec[k][b]=(R.dec[k][b]||0)+1;
   if(w.simFmt(s)==='league'){// независимая проверка: до матча d титул ещё открыт
    const ch=w.champion(s);const after=w.tableOf(s,d+1);const left=t=>s.matches.slice(d+1).filter(m=>m.h===t||m.a===t).length;
    after.forEach(r=>{if(r.t!==ch){const c=after.find(x=>x.t===ch);if(!(r.pts+3*left(r.t)<c.pts||(left(r.t)===0&&left(ch)===0)))R.bad++}})}}
  s.matches.forEach(m=>{R.m++;R.g+=m.ev.length;if(m.ev.filter(e=>(e.og?(e.t===m.h):(e.t===m.h))).length!==m.gh)R.bad++;R.pen+=m.ev.filter(e=>e.pen).length;(m.pm||[]).forEach(c=>{R.pm++;if(c.k==='save')R.save++;const off=(m.inc||[]).filter(x=>x.p===c.p&&x.k!=='y'&&x.m<=c.m&&!c.et);if(off.length)R.bad++});
   if(m.pen){R.so++;if(m.pen[0]>m.pen[1])R.soHome++;if(m.pen[0]===m.pen[1])R.bad++;if(m.pk){R.kicks+=m.pk.length;const a=[0,0];m.pk.forEach(k=>{R.conv[1]++;if(k[2]===1){a[k[0]]++;R.conv[0]++}});if(a[0]!==m.pen[0]||a[1]!==m.pen[1])R.bad++}}})}
 w.S=null;w.sheet=null;w.view='game';w.render()}
console.log(file||'new',JSON.stringify(R),'g/m',(R.g/R.m).toFixed(3),'pen/m',(R.pen/R.m).toFixed(3),'miss/m',(R.pm/R.m).toFixed(3),w.ERRS);w.close()}
go('/tmp/fd/v31.html');go(null);process.exit()
