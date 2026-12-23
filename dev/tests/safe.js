// Рейтинг с поддельной базой в памяти (настоящая не участвует), испорченные сохранения, настройки, очередь, награды
const {mk}=require('./h.js');const {JSDOM,VirtualConsole}=require('jsdom');const fs=require('fs'),path=require('path');
const sleep=ms=>new Promise(r=>setTimeout(r,ms)),bad=[],ok=(c,t)=>{if(!c)bad.push(t)};
function env(){const w=mk(),R={},P={},net={delay:5,mode:'ok'};w.CFG={url:'https://fake.invalid',key:'k'};w.lbOn=()=>true;w.setPin('1234');
 w.fetch=(u,o)=>new Promise((res,rej)=>{const b=o.body?JSON.parse(o.body):null,mode=net.mode,p=u.split('/rest/v1/')[1];setTimeout(()=>{
  if(mode==='off')return rej(new Error('Failed to fetch'));if(mode==='pin'&&u.includes('rpc'))return res({ok:false,status:400,text:()=>Promise.resolve('bad pin')});
  let r=null;if(p.startsWith('records'))r=Object.values(R).map(d=>({data:JSON.parse(JSON.stringify(d))}));else if(p.startsWith('players'))r=Object.values(P).map(d=>({data:{...d}}));
  else if(p==='rpc/add_record')R[b.rid]=b.rdata;else if(p==='rpc/del_record')delete R[b.rid];else if(p==='rpc/add_player')P[b.pid]=b.pdata;else delete P[b.pid];
  if(mode==='lost')return rej(new Error('timeout'));res({ok:true,status:r===null?204:200,json:()=>Promise.resolve(r),text:()=>Promise.resolve('')})},net.delay)});
 w.setup.n=3;w.act('start',{});return {w,R,net}}
const play=w=>{w.autoFill('sim');w.S.simTab=8;w.act('simRun',{});w.act('simEnd',{});return w.S.rec[8]};
const has=(w,id)=>w.LB.records.some(r=>r.id===id);
function open(ls){const vc=new VirtualConsole(),html=fs.readFileSync(path.join(__dirname,'../../index.html'),'utf8').replace(/<script src="config\.js[^>]*><\/script>/,()=>'<script>window.FD_CONFIG={test:true};</script>');
 return new JSDOM(html,{runScripts:'dangerously',url:'https://x.test/',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.scrollTo=()=>{};w.Element.prototype.scrollIntoView=()=>{};for(const k in ls)w.localStorage.setItem(k,ls[k])}}).window}
(async()=>{
 let e=env(),w=e.w;await sleep(80);e.net.delay=60;let a=play(w);await sleep(25);w.act('simAgainDo',{});w.act('simEnd',{});let b=w.S.rec[8];await sleep(900);
 ok(!e.R[a]&&e.R[b]&&!has(w,a)&&has(w,b)&&!w.LB.pending.length,'пересыгровка во время отправки');
 e=env();w=e.w;await sleep(80);e.net.mode='lost';a=play(w);await sleep(60);w.act('lbDelDo',{v:a});await sleep(60);e.net.mode='ok';w.lbSync();await sleep(250);ok(!e.R[a]&&!has(w,a)&&!w.LB.pending.length,'ответ потерян, запись удалили: '+JSON.stringify(w.LB.pending.map(o=>o.op)));
 e=env();w=e.w;await sleep(80);e.net.mode='off';a=play(w);await sleep(60);ok(/ещё не отправлена/.test(w.document.querySelector('.champ small').textContent),'без сети обещает запись в рейтинг');e.net.mode='ok';w.lbSync();await sleep(150);ok(e.R[a]&&/записана/.test(w.document.querySelector('.champ small').textContent),'досылка после сети');
 e=env();w=e.w;await sleep(80);e.net.mode='pin';a=play(w);await sleep(120);ok(/PIN/.test(w.LB.err)&&w.LB.pending.length,'ошибка PIN не видна');
 w=open({});const K=w.K,LK=w.LK;w.setup.n=3;w.act('start',{});w.autoFill('boost');const g=()=>JSON.parse(good),good=JSON.stringify(w.S);
 const T={обрыв:good.slice(0,500),пусто:'{"v":5}',тема:JSON.stringify({...g(),theme:'zzz'}),этап:JSON.stringify({...g(),stage:'zzz'}),extra:JSON.stringify({...g(),extra:undefined}),колода:JSON.stringify({...g(),deck:[{k:'p',id:99999}]})};
 for(const k in T){const x=open({[K]:T[k]});ok(x.document.querySelector('#stage').textContent.length>50,'пустой экран: '+k)}ok(!!open({[K]:good}).S,'целое сохранение не открылось');
 for(const l of ['{"records":{},"players":[]}','{"records":[null,{"id":"r"}],"players":[{"id":"p"}]}']){const x=open({[LK]:l});x.act('lbToggle',{});ok(x.document.querySelector('#stage').textContent.length>50,'испорченный рейтинг')}
 let x=open({});x.act('setN',{v:5});ok(x.setup.coins===50,'5 игроков: 50 монет');x.act('setN',{v:4});ok(x.setup.coins===30,'4 игрока: 30 монет');x.act('setC',{v:40});x.act('setN',{v:6});ok(x.setup.coins===40,'ручной выбор монет сбросился');
 x=open(Object.fromEntries(Object.keys(x.localStorage).map(k=>[k,x.localStorage.getItem(k)])));ok(x.setup.n===6&&x.setup.coins===40,'настройки не пережили перезагрузку');
 for(const n of [2,4,7]){x.S=null;x.act('setN',{v:n});x.setup.names='АБВГДЕЖ'.split('');x.act('start',{});for(let q=0;q<60;q++){x.S.log=[];const cnt=Array(n).fill(0),seen=[];while(x.S.log.length<7*n){seen.push(x.nextTeam());const c=cnt.map((_,t)=>t).filter(t=>cnt[t]<7),t=c[Math.floor(Math.random()*c.length)];
   if(cnt[seen[seen.length-1]]>=7)ok(false,'выставляет тот, кто уже собрал состав');if(c.length>2){const l=seen.slice(-3);if(l.length===3&&l[0]===l[1]&&l[1]===l[2])ok(false,'один выставляет трижды подряд')}cnt[t]++;x.S.log.push([x.S.log.length,t,1])}}}
 // редкость на аукционе: поровну во всех темах, где футболистов хватает; нехватка только там, где взяты все
 x.rf=Math.random;for(const id in x.THEME_BY)for(const n of [2,4,7]){const nm='абвгдеж'.split('').slice(0,n),g=x.newGame({theme:id,names:nm,forms:nm.map((_,i)=>x.FORMS[i%x.FORMS.length].k),coins:30,boxes:5});if(g.err)continue;
  const P=x.PLAYERS,c=[0,0,0,0,0],left={},ps={},ids=g.deck.filter(q=>q.k==='p').map(q=>q.id);ids.forEach(i=>{c[P[i].t]++;(ps[P[i].pos]=ps[P[i].pos]||[0,0,0,0,0])[P[i].t]++});
  ok(new Set(ids.concat(g.boxes.map(b=>b.pid))).size===g.deck.length,'повтор футболиста в колоде '+id);
  for(const p in g.reserve)g.reserve[p].forEach(i=>{(left[p]=left[p]||[0,0,0,0,0])[P[i].t]++});
  for(const p in ps)for(let a=0;a<5;a++)for(let b=0;b<5;b++)ok(!(ps[p][a]&&left[p]&&left[p][b]&&c[a]-c[b]>=2),'редкость не поровну: '+id+' '+n+' '+c);
  if(['grandy','ucl','epl','europe','chaos'].includes(id))ok(Math.max(...c)-Math.min(...c)<=1,'не по 20%: '+id+' '+n+' '+c)}
 console.log(bad.length?'ПЛОХО '+[...new Set(bad)].join('; '):'надёжность: всё ок');process.exit()})();
