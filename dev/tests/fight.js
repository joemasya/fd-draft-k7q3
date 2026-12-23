// Живая ли защита: сколько за матч отборов, перехватов, блоков, сорванных атак; длина матча. node fight.js [секунд] [файл]
const {mk}=require('./h.js');const sec=+process.argv[2]||35;const w=mk(process.argv[3]);const nop=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k==='width'?10:nop,apply:()=>nop,set:()=>true});
w.HTMLCanvasElement.prototype.getContext=()=>nop;w.requestAnimationFrame=()=>0;w.matchMedia=()=>({matches:false});w.render=()=>{};w.rf=Math.random;
const C={},R=[['отбор',/^Отбор/],['подкат',/^Подкат/],['выбил/вынос',/^(Выбивает|Вынос)/],['перехват',/^Перехват/],['блок',/^(Блок|Заблок)/],['сейв',/^Сейв/],['мимо',/^Мимо$/],['обыграл',/обыграл|Мимо мяча/],['фол',/^Фол:/],['угловой',/^Угловой/]];let n=0,D={},fk=0,near=[],shots=0,open=0,own=0,bt=0;
const sy=w.say;w.say=(t,b,s)=>{R.forEach(([k,x])=>{if(x.test(t))C[k]=(C[k]||0)+1});return sy(t,b,s)};
if(w.fakeAttack){const f=w.fakeAttack;w.fakeAttack=()=>{fk++;return f()}}
const G=w.goalShot;w.goalShot=s=>{const A=w.ANIM,pl=A.plan,h=A.holder;const r=G(s);if(h&&A.F&&A.F.shot&&!s.og&&pl&&!pl.q.fk){shots++;const o=w.nearest(w.teamPins(w.rival(h.t),true),h.x,h.y);const d=w.dst(o,h);near.push(d);if(d>8)open++}return r};
const T0=Date.now();let r=0;const q=(a,p)=>{a=a.slice().sort((x,y)=>x-y);return +(a[Math.floor(a.length*p)]||0).toFixed(1)};
while(Date.now()-T0<sec*1000){const nm='абвг'.split('');w.S=w.newGame({theme:'grandy',names:nm,forms:nm.map(()=>w.FORMS[Math.floor(Math.random()*w.FORMS.length)].k),coins:30,boxes:5});w.autoFill('sim');const md=r++%2?11:8;w.S.simTab=md;if(md===11){w.S.extraOn=true;w.fixNeeds();w.S.names.forEach((_,t)=>[0,1,2].forEach(k=>w.S.extra[t][k]=w.drawExtra(t,k)))}
 const sim=w.S['sim'+md]=w.runTournament(md);
 for(let i=0;i<sim.matches.length&&Date.now()-T0<sec*1000;i++){const m=sim.matches[i];if(m.pk||m.et||(m.pm||[]).length||m.ev.some(e=>e.pen))continue;sim.shown=i;w.startAnim(i);const A=w.ANIM;A.md=4.5;let t=0;while(w.ANIM===A&&t<400){w.animTick(1/60);t+=1/60}n++;const g=Math.min(7,m.ev.length);(D[g]=D[g]||[]).push(t)}}
console.log('матчей',n,'| за матч:',R.map(([k])=>k+' '+((C[k]||0)/n).toFixed(1)).join(', '),'| опасных атак без гола',(fk/n).toFixed(1));
console.log('длина по числу голов:',Object.entries(D).map(([k,v])=>k+': '+q(v,.5)+' с').join(', '),'| до защитника при голе',q(near,.5),'м, никого ближе 8 м:',(open/shots*100).toFixed(0)+'%');
const won=['отбор','подкат','выбил/вынос','перехват','блок'].reduce((a,k)=>a+(C[k]||0)/n,0),L=[0,1,2,3,4].map(g=>q(D[g]||[55],.5));
console.log(won>5&&fk/n>1.2&&open/shots<.1&&Math.min(...L)>45&&Math.max(...L)<70?'защита живо играет':'ВЯЛО или длина матча не около минуты: '+won.toFixed(1)+' '+L);process.exit()
