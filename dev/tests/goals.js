// Кто на поле бьёт, тот и автор гола; кто отдал последний пас, тот и ассистент. node goals.js [секунд] [файл]
const {mk}=require('./h.js');const sec=+process.argv[2]||40;const w=mk(process.argv[3]);const nop=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k==='width'?10:nop,apply:()=>nop,set:()=>true});
w.HTMLCanvasElement.prototype.getContext=()=>nop;w.requestAnimationFrame=()=>0;w.matchMedia=()=>({matches:false});w.render=()=>{};w.rf=Math.random;
const st={goals:0,wrong:0,far:0,pen:0,penWrong:0,og:0,as:0,asWrong:0,noPin:0,long:0,score:0,n:0,ex:[],T:[]};let seq=[],shot=null;
const H=w.hold;w.hold=p=>{if(p&&seq[seq.length-1]!==p)seq.push(p);return H(p)};
const G=w.goalShot;w.goalShot=s=>{const A=w.ANIM;const r=G(s);if(A.F&&A.F.shot)shot={h:seq[seq.length-1],b:[A.ball.x,A.ball.y],og:s.og,bt:A.bt};return r};
const Q=w.goal;w.goal=q=>{const A=w.ANIM,e=q.e,sp=w.pinOf(e.p);
 if(e.og)st.og++;else if(e.pen){st.pen++;if(!A.pen||A.pen.k!==sp)st.penWrong++}
 else{st.goals++;if(!sp)st.noPin++;else if(!shot||shot.h!==sp){st.wrong++;st.ex.length<6&&st.ex.push([A.m.h===e.t?'дома':'гости','мяч',shot&&shot.b.map(Math.round),'автор',Math.round(sp.x),Math.round(sp.y),'bt',shot&&+(shot.bt||0).toFixed(1)])}
  else{const u=A.m.h===e.t?shot.b[0]:105-shot.b[0];if(u<80)st.long++;if(e.as!==undefined){st.as++;const pr=seq[seq.length-2];if(!pr||pr.id!==e.as)st.asWrong++}}}
 shot=null;seq=[];return Q(q)};
const T0=Date.now();let r=0;
while(Date.now()-T0<sec*1000){const nm='абвгде'.split('').slice(0,[2,4,6][r%3]);w.S=w.newGame({theme:'grandy',names:nm,forms:nm.map(()=>w.FORMS[Math.floor(Math.random()*w.FORMS.length)].k),coins:30,boxes:5});if(w.S.err)continue;w.autoFill('sim');const md=r++%2?11:8;w.S.simTab=md;if(md===11){w.S.extraOn=true;w.fixNeeds();w.S.names.forEach((_,t)=>[0,1,2].forEach(k=>w.S.extra[t][k]=w.drawExtra(t,k)))}
 const sim=w.S['sim'+md]=w.runTournament(md);
 for(let i=0;i<sim.matches.length&&Date.now()-T0<sec*1000;i++){const m=sim.matches[i];if(!m.ev.length)continue;sim.shown=i;seq=[];shot=null;w.startAnim(i);const A=w.ANIM;A.md=4.5;let t=0;while(w.ANIM===A&&t<200&&A.qi<A.q.length){w.animTick(1/60);t+=1/60}st.n++;if(A.gh!==m.gh||A.ga!==m.ga)st.score++}}
const pc=(a,b)=>(b?a/b*100:0).toFixed(1)+'%';
console.log('матчей',st.n,'| голов с игры',st.goals,'бил не автор',st.wrong,pc(st.wrong,st.goals),'автора нет на поле',st.noPin,'| пасов',st.as,'пас не от того',st.asWrong,pc(st.asWrong,st.as),'| издалека',pc(st.long,st.goals),'| пенальти',st.pen,'не тот',st.penWrong,'| автоголы',st.og,'| счёт не сошёлся',st.score);
if(st.ex.length)console.log(JSON.stringify(st.ex));
console.log(st.wrong+st.penWrong+st.score+st.noPin+st.asWrong?'НЕ СХОДИТСЯ':'авторы голов сходятся');process.exit()
