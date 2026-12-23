import sys
from playwright.sync_api import sync_playwright
eng=sys.argv[1]
JS=r"""()=>{const T=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(e.closest('details:not([open])')&&!e.closest('summary'))continue;if(e.closest('script,style,svg,option,textarea,.bar,.dock,.sheet-hidden'))continue;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0)continue;
 let op=1;for(let q=e;q;q=q.parentElement)op*=+getComputedStyle(q).opacity;if(op<.05)continue;
 const r=document.createRange();r.selectNodeContents(n);let fixed=false;for(let q=e;q;q=q.parentElement)if(/fixed|sticky/.test(getComputedStyle(q).position))fixed=true;
 let C={left:-1e9,right:1e9,top:-1e9,bottom:1e9};for(let q=e;q&&q!==document.body;q=q.parentElement)if(getComputedStyle(q).overflowX!=='visible'){const z=q.getBoundingClientRect();C={left:Math.max(C.left,z.left),right:Math.min(C.right,z.right),top:Math.max(C.top,z.top),bottom:Math.min(C.bottom,z.bottom)}}
 for(const g of r.getClientRects()){const b={left:Math.max(g.left,C.left),right:Math.min(g.right,C.right),top:Math.max(g.top,C.top),bottom:Math.min(g.bottom,C.bottom)};b.width=b.right-b.left;b.height=b.bottom-b.top;if(b.width>2&&b.height>4)T.push({b,e,s:n.textContent.trim().slice(0,24),n,fixed})}}
const bad=new Set();
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const A=T[i],B=T[j];if(A.fixed!==B.fixed||A.n===B.n)continue;const x=Math.min(A.b.right,B.b.right)-Math.max(A.b.left,B.b.left),y=Math.min(A.b.bottom,B.b.bottom)-Math.max(A.b.top,B.b.top);
 if(x>2&&y>Math.min(A.b.height,B.b.height)*.42)bad.add('OVER '+A.s+' × '+B.s+' '+Math.round(y))}
document.querySelectorAll('button,.nm,.ps,.by,.tier,.needl,small,.row-label,h1,h2,h3,td,th').forEach(e=>{const cs=getComputedStyle(e);if(!e.offsetWidth||e.closest('details:not([open])'))return;if(e.scrollWidth>e.clientWidth+2&&cs.overflowX!=='visible'&&e.clientWidth>4)bad.add('CUT '+(e.className||e.tagName)+': '+e.textContent.trim().slice(0,30)+' '+e.scrollWidth+'>'+e.clientWidth)});
document.querySelectorAll('.needl,.cdw').forEach(e=>{const c=e.closest('.card').getBoundingClientRect(),L=[];[...e.childNodes].forEach(k=>{const r=document.createRange();r.selectNodeContents(k.nodeType===3?k:k.firstChild||k);L.push(...r.getClientRects())});for(const b of L)if(b.left<c.left+3||b.right>c.right-3||b.top<c.top||b.bottom>c.bottom)bad.add('OUT '+e.textContent)});
if(document.documentElement.scrollWidth>innerWidth+1)bad.add('HSCROLL '+document.documentElement.scrollWidth);
return [...bad]}"""
tot=0
with sync_playwright() as p:
    b=getattr(p,eng).launch()
    for w,h in((320,568),(375,667),(390,844),(430,932),(820,1180),(1280,800)):
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900,has_touch=w<900);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.goto('file:///tmp/fd/test/index.html');pg.wait_for_timeout(200)
        def ck(tag):
            global tot
            pg.wait_for_timeout(650);r=pg.evaluate(JS)
            if r:tot+=len(r);print(w,tag,r[:12],len(r))
        ck('setup')
        nm=['Бургер','Худой','Пушкин','Бока','Марат']
        pg.click('[data-a=setN][data-v="5"]')
        for i,x in enumerate(nm):pg.fill(f'#nm{i}',x)
        pg.click('[data-a=start]');ck('draft');pg.evaluate("()=>{for(let i=0;i<S.deck.length;i++)S.flipped[i]=true;render()}");ck('draft open')
        for st in('coach','captain','boxes','bonus','boost','sim'):
            try:pg.evaluate("s=>act('jump',{v:s})",st)
            except Exception as e:print('jump',st,str(e)[:80]);continue
            ck(st)
            a={'coach':'coachAll','boxes':'boxAll','bonus':'bonusAll'}.get(st)
            if st=='coach':pg.evaluate("()=>{document.querySelectorAll('[data-a=coachFlip]').forEach(()=>{const q=document.querySelector('[data-a=coachFlip]');q&&act('coachFlip',q.dataset)})}");ck('coach open')
            elif a:pg.evaluate("a=>{act(a,{});for(let i=0;i<40&&FX;i++)fxEnd()}",a);pg.wait_for_timeout(300);pg.evaluate("fxEnd()");ck(st+' open')
        pg.evaluate("act('simTab',{v:'11'})");ck('11 form');pg.wait_for_timeout(500);pg.evaluate("act('extraOn',{})");ck('extra closed')
        # все возможные названия позиций
        r=pg.evaluate("()=>{const c=[...document.querySelectorAll('.card.down .cdw')],k=Object.keys(SLOT_RU);c.forEach((e,i)=>{const n=k[i%k.length];e.innerHTML=n+'<span class=\"needl\">'+SLOT_RU[n]+'</span>'});return [k.length,c.length]}");ck('all slots %s'%r)
        if w in(320,390):pg.query_selector('.card.down').scroll_into_view_if_needed();pg.wait_for_timeout(200);pg.screenshot(path=f'/tmp/fd/shots/slots_{eng}_{w}.png')
        pg.evaluate("render();act('extraAll',{});fxEnd()");pg.wait_for_timeout(400);pg.evaluate("fxEnd()");ck('extra open')
        pg.wait_for_timeout(500);pg.evaluate("act('simRun',{})");ck('sim run');pg.wait_for_timeout(500);pg.evaluate("act('simNext',{})");ck('match');pg.evaluate("act('animSkip',{})");ck('after match');pg.wait_for_timeout(500);pg.evaluate("act('simAll',{})");ck('to final');pg.wait_for_timeout(500);pg.evaluate("act('simDec',{})");ck('done')
        pg.evaluate("act('simEnd',{})");ck('end');pg.evaluate("act('cerOpen',{})")
        for i in range(6):
            pg.wait_for_timeout(900);ck('ceremony %d'%i)
            if pg.query_selector('.cer [data-a=cerNext]'):pg.click('.cer [data-a=cerNext]')
        pg.evaluate("act('closeSheet',{})");pg.click('#btnLb');ck('rating');q=pg.query_selector('table.lbt .plink')
        if q:q.click();ck('profile');pg.evaluate("act('closeSheet',{})")
        pg.evaluate("document.querySelector('.ver').click()");ck('whatsnew');print(w,'errors',er);c.close()
    b.close()
print(eng,'TOTAL',tot)
