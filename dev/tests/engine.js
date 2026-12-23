const {mk}=require('./h.js');
const seed=+process.argv[2]||200;const w=mk();const nop=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k==='width'?10:nop,apply:()=>nop,set:()=>true});
w.HTMLCanvasElement.prototype.getContext=()=>nop;w.requestAnimationFrame=()=>0;w.matchMedia=()=>({matches:false});
const st={n:0,dur:[],bad:[],sp:[],over:0,ovn:0,out:0,acc:0,pen:0,miss:0,so:0,penT:[],soT:[],box:0};
const T0=Date.now();
for(const n of [2,4,6]){w.C(`[data-a=setN][data-v="${n}"]`);w.C('[data-a=jump][data-v="sim"]');w.S.extraOn=true;w.fixNeeds();w.S.names.forEach((_,t)=>[0,1,2].forEach(k=>w.S.extra[t][k]=w.drawExtra(t,k)));
 for(let r=0;r<seed;r++){const md=r%2?11:8;w.S.simTab=md;w.S['sim'+md]=w.runTournament(md);const sim=w.S['sim'+md];
  for(let i=0;i<sim.matches.length;i++){const m=sim.matches[i];if(Date.now()-T0>90000)break;
   if(sim.matches.length>4&&!m.pm&&!m.pk&&!m.ev.some(e=>e.pen)&&Math.random()<.4){continue}
   sim.shown=i;w.startAnim(i);const A=w.ANIM;if(!A){st.bad.push('no anim');continue}A.md=4.5;let t=0,k=0,prev=null,pt=0,pt0=0;const dt=1/60;let lastS='0:0';
   while(w.ANIM===A&&t<200){w.animTick(dt);t+=dt;k++;if(w.ANIM!==A)break;
    if(A.phase==='pen'){pt+=dt;if(A.pen&&A.pen.st==='ready'){const dir=A.pen.T===m.h?1:-1;A.pins.forEach(p=>{if(p===A.pen.k||p.gk)return;const u=dir>0?p.x:105-p.x;if(A.pen.t<.03&&((u>105-16.5&&Math.abs(p.y-34)<20.2)||Math.hypot(u-94,p.y-34)<9.1)){st.box++;st.bx=st.bx||[];st.bx.length<8&&st.bx.push([p.r,p.t===A.pen.T,+u.toFixed(1),+p.y.toFixed(1),p.go&&[+(dir>0?p.go.x:105-p.go.x).toFixed(1),+p.go.y.toFixed(1)]])}})}}else if(pt){st.penT.push(pt);pt=0;st.pen++}
    if(A.phase==='so'){pt0+=dt;if(A.so.st==='run'&&A.so.t<.02){st.kk=(st.kk||0)+1;const g=A.pins.find(p=>p.t===A.so.O&&p.gk);if(Math.hypot(A.so.k.x-89,A.so.k.y-34)>3.8)st.farK=(st.farK||0)+1;if(Math.abs(g.x-104.4)+Math.abs(g.y-34)>2)st.nogk=(st.nogk||0)+1}}
    if(k%6===0){A.pins.forEach(p=>{st.sp.push(Math.hypot(p.vx,p.vy));if(p.x<-3||p.x>108||p.y<-3||p.y>71||isNaN(p.x)){st.out++;st.oe=st.oe||{};const kk=[A.phase,p.gk,A.pen&&A.pen.st,p.go?'go':'',p.x<-3?'x-':p.x>108?'x+':p.y<-3?'y-':p.y>71?'y+':'nan'].join('|');st.oe[kk]=(st.oe[kk]||0)+1}});
     if(A.phase==='play')for(let a=0;a<A.pins.length;a++)for(let b=a+1;b<A.pins.length;b++){st.ovn++;if(Math.hypot(A.pins[a].x-A.pins[b].x,A.pins[a].y-A.pins[b].y)<3)st.over++}}
    if(A.lb){const j=Math.hypot(A.ball.x-A.lb[0],A.ball.y-A.lb[1]);if(j>2.2&&!A.F){st.kj=(st.kj||0)+1;st.kja=st.kja||{};const kk=A.phase+(A.restart>0?'R':'');st.kja[kk]=(st.kja[kk]||0)+1}}A.lb=[A.ball.x,A.ball.y];
    if(A.pendOff.length)st.po=Math.max(st.po||0,(A.poT=(A.poT||0)+dt));else A.poT=0;if(A.phase==='goal'&&A.lastQ&&Math.floor(w.animMinute())!==A.lastQ.e.m)st.mm=(st.mm||0)+1;
    if(prev)A.pins.forEach(p=>{const q=prev.get(p);if(q){const j=Math.hypot(p.x-q[0],p.y-q[1])/dt;if(j>26)st.acc++}});
    if(k%2===0){prev=new Map(A.pins.map(p=>[p,[p.x,p.y]]))}else prev=null;
   }
   st.n++;st.dur.push(t);const kk=m.pk?'so':(m.pm||m.ev.some(e=>e.pen))?'pen':'plain';st.by=st.by||{};(st.by[kk]=st.by[kk]||[]).push(t);if(kk==='plain'){const g=Math.min(8,m.ev.length)+(m.et?'et':'');st.g=st.g||{};(st.g[g]=st.g[g]||[]).push(t)}if(t>=200)st.bad.push(['hang',m.pk&&m.pk.length,A.so&&A.so.i,A.phase,A.plan&&A.plan.i,A.pen&&A.pen.st,A.so&&A.so.st]);if(A.gh!==m.gh||A.ga!==m.ga)st.bad.push(['score',A.gh,A.ga,m.gh,m.ga]);if(A.qi!==A.q.length)st.bad.push('queue');
   if(m.pk){st.so++;st.soT.push(pt0);if(A.so&&A.so.res.length!==m.pk.length)st.bad.push('pk')}
   if(m.pm)st.miss+=m.pm.length}
 }
 w.S=null;w.sheet=null;w.view='game';w.render()}
const q=(a,p)=>{a=a.slice().sort((x,y)=>x-y);return +(a[Math.floor(a.length*p)]||0).toFixed(1)};
console.log('matches',st.n,'dur med/p90/max',q(st.dur,.5),q(st.dur,.9),Math.max(...st.dur).toFixed(1),'speed med/95/99.9',q(st.sp,.5),q(st.sp,.95),q(st.sp,.999),'overlap',(st.over/st.ovn*100).toFixed(2)+'%','out',st.out,'jumps',st.acc);
console.log('pens',st.pen,'penT',q(st.penT,.5),q(st.penT,1-1e-9),'in box at kick',st.box,'missed',st.miss,'so',st.so,'soT',q(st.soT,.5),q(st.soT,.95));for(const k in st.by)console.log(k,st.by[k].length,q(st.by[k],.1),q(st.by[k],.5),q(st.by[k],.9));console.log(Object.entries(st.g).map(([k,v])=>k+':'+q(v,.5)).join(' '),st.oe);console.log('ball jumps',st.kj||0,st.kja,'max wait to leave',(st.po||0).toFixed(1),'minute mismatch',st.mm||0);console.log('so kicks',st.kk,'keeper late',st.nogk||0,'kicker far',st.farK||0);console.log('box',JSON.stringify(st.bx));console.log('BAD',st.bad.length,JSON.stringify(st.bad.slice(0,6)),w.ERRS.slice(0,4));process.exit()
