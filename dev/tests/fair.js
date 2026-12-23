// Честность расчёта: пункт рейтинга весит одинаково на всех позициях, схемы равны, место за столом ничего не даёт,
// сильный состав выигрывает чаще, но не всегда. Составы настоящие: случайные драфты по всем темам. Около 40 секунд.
const {mk}=require('./h.js');const w=mk(process.argv[2]);const P=w.PLAYERS,bad=[],F=w.FORMS.map(f=>f.k),R=a=>a[Math.floor(Math.random()*a.length)];
w.C('[data-a=setN][data-v="4"]');w.C('[data-a=jump][data-v="sim"]');w.render=()=>{}; // отрисовка здесь не нужна
w.rf=Math.random; // crypto в jsdom в сотни раз медленнее, а нужны большие выборки
function draft(n,forms){for(;;){w.sheet=null;w.S=w.newGame({theme:R(w.THEMES).id,names:'АБВГДЕЖ'.slice(0,n).split(''),forms:forms||Array.from({length:n},()=>R(F)),coins:n>4?50:30,boxes:3});if(!w.S.err)break}
 w.act('jump',{v:'sim'});w.S.boost=w.S.names.map(()=>({}));w.S.extraOn=true;w.fixNeeds();w.S.names.forEach((_,t)=>[0,1,2].forEach(k=>w.S.extra[t][k]=w.drawExtra(t,k)))}
const pw=x=>x.att+x.def,until=(s,f)=>{const t=Date.now();let n=0;while(Date.now()-t<s*1000){f();n++}return n};
// 1. +10 рейтинга любому футболисту на своей позиции
{const g={8:{},11:{}};for(let k=0;k<12;k++){draft(4);for(const md of [8,11]){const g0=pw(w.buildTeams(md===11).T[0]);w.squadIds(0,md===11).forEach(id=>{w.S.boost[0]={[id]:10};(g[md][P[id].r]=g[md][P[id].r]||[]).push(pw(w.buildTeams(md===11).T[0])-g0)});w.S.boost[0]={}}}
 for(const md of [8,11]){const v=Object.values(g[md]).flat(),a=Math.min(...v),b=Math.max(...v);console.log(md+'×'+md+' +10 рейтинга = +'+a.toFixed(2)+'…'+b.toFixed(2)+' силы');if(b-a>.05)bad.push('позиции весят по-разному')}}
// 2. схемы: средняя сила случайных составов
{const A={};F.forEach(f=>A[f]=[]);const n=until(9,()=>{draft(4);w.buildTeams(false).T.forEach(x=>A[w.S.forms[x.t]].push(pw(x)))});const m=F.map(f=>A[f].reduce((a,b)=>a+b,0)/A[f].length),d=Math.max(...m)-Math.min(...m);
 console.log('схемы 8×8, драфтов '+n+':',F.map((f,i)=>f+' '+m[i].toFixed(1)).join('  '),'размах',d.toFixed(2));if(d>3)bad.push('схемы не равны')}
// 3. одинаковые составы: титулы поровну. Порог 4 сигмы
{const bt=w.buildTeams;for(const n of [2,4,5]){draft(n,Array(n).fill('3-3-1'));w.buildTeams=b=>{const E=bt(b),z=E.T[0];E.T=E.T.map((x,t)=>Object.assign({},z,{t}));return E};const W={8:Array(n).fill(0),11:Array(n).fill(0)};
  const N=until(4,()=>{for(const md of [8,11])W[md][w.placesOf(w.runTournament(md))[0]]++});w.buildTeams=bt;
  for(const md of [8,11]){console.log(n+' одинаковых, '+md+'×'+md+', титулы:',W[md].map(x=>(x/N*100).toFixed(1)+'%').join(' '));const s=Math.sqrt(N*(1/n)*(1-1/n));if(W[md].some(x=>Math.abs(x-N/n)>4*s))bad.push('место за столом влияет: '+n+' '+md)}}}
// 4. сила против удачи
{const st={8:[0,0,0,0],11:[0,0,0,0]};let N=0;until(14,()=>{draft(4);for(const md of [8,11]){const T=w.buildTeams(md===11).T,v=T.map(x=>pw(x)+2*x.chem),k=v.map((_,i)=>i).sort((a,b)=>v[b]-v[a]);for(let r=0;r<10;r++)st[md][k.indexOf(w.placesOf(w.runTournament(md))[0])]++}N+=10});
 for(const md of [8,11]){const p=st[md].map(x=>x/N*100);console.log('4 игрока, '+md+'×'+md+', чемпион от сильнейшего к слабейшему:',p.map(x=>x.toFixed(0)+'%').join(' '));if(p[0]<38||p[0]>65||p[3]<3||!(p[0]>p[1]&&p[1]>p[3]))bad.push('сила и удача '+md)}}
// 5. полное равенство в таблице: личные встречи, потом жребий
{draft(4);const M=(h,a,x,y)=>({h,a,gh:x,ga:y,ev:[]}),pos=(m,tb)=>w.tableOf({mode:8,h2h:1,tb,matches:m},m.length).map(r=>r.t);
 const a=pos([M(0,1,0,1),M(0,2,1,0),M(1,3,0,1),M(2,3,0,0)],[.9,.1,.5,.4]);if(a.indexOf(1)>a.indexOf(0))bad.push('личные встречи не учтены');
 if(pos([M(0,1,0,1),M(0,2,1,0),M(2,1,1,0)],[.9,.1,.5,.4])[0]!==0)bad.push('при равных личных встречах должен решать жребий')}
console.log(bad.length||w.ERRS.length?'НЕЧЕСТНО '+bad.join('; ')+' '+w.ERRS.slice(0,3):'ЧЕСТНО');process.exit()
