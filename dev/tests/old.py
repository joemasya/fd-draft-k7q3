import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
v31=open('/tmp/fd/v31.html',encoding='utf8').read(); v32=open('/tmp/fd/test/index.html',encoding='utf8').read(); cur={'h':v31}
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    def ctx():
        c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); er=[]
        c.route('**/*',lambda r:r.fulfill(body=cur['h'],content_type='text/html; charset=utf-8') if r.request.url=='http://g.test/' else r.abort()); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:200])); return c,pg,er
    def fx(pg): pg.evaluate("fxEnd()")
    P={'draft':"()=>{act('start',{});for(var k=0;k<9;k++){for(var i=0;i<S.deck.length;i++){S.flipped[i]=true;if(takenBy(i)<0&&!canTake(nextTeam(),i)){S.log.push([i,nextTeam(),2]);break}}}S.rounds=5;save()}",
     'sheet':"()=>{act('start',{});S.flipped[0]=true;save()}",
     'coach':"()=>{act('jump',{v:'coach'});S.coachShown=true;S.coachFlip={0:true,1:true};S.coachLog=[[S.coachPack[0],0]];save()}",'coachHidden':"()=>{act('jump',{v:'coach'});S.coachShown=false;save()}",
     'captain':"()=>{act('jump',{v:'captain'});act('cap',document.querySelector('[data-a=cap]:not([disabled])').dataset)}",
     'boxes':"()=>{act('jump',{v:'boxes'});act('boxOpen',{i:'1'});fxEnd()}",'bonus':"()=>{act('jump',{v:'bonus'});act('bonusOpen',{t:'1'});fxEnd()}",
     'boost':"()=>{act('jump',{v:'boost'});for(var i=0;i<3;i++){var e=document.querySelector('[data-a=boostUp]:not([disabled])');if(e)act('boostUp',e.dataset)}}",
     'sim8part':"()=>{act('jump',{v:'sim'});act('simRun',{});S.sim8.shown=1;save()}",'sim8pen':None,'sim8full':"()=>{act('jump',{v:'sim'});act('simRun',{});act('simAll',{})}",
     'extra':"()=>{act('jump',{v:'sim'});act('simTab',{v:'11'});act('extraOn',{});act('extraOpen',{t:'0',k:'1'});fxEnd()}",
     'sim11part':"()=>{act('jump',{v:'sim'});act('simTab',{v:'11'});act('extraOn',{});act('extraAll',{});fxEnd();act('simRun',{});S.sim11.shown=2;save()}",
     'sim11full':"()=>{act('jump',{v:'sim'});act('simTab',{v:'11'});act('extraOn',{});act('extraAll',{});fxEnd();act('simRun',{});act('simAll',{})}"}
    PEN="()=>{act('jump',{v:'sim'});var T=0;do{S.sim8=null;act('simRun',{});var i=S.sim8.matches.findIndex(m=>m.pen)}while(i<0&&T++<300);S.sim8.shown=i;save();return i}"
    for n in (2,4,7):
        for k,js in P.items():
            if k=='sim8pen' and n!=2: continue
            cur['h']=v31; c,pg,er=ctx(); pg.goto('http://g.test/'); pg.wait_for_timeout(120); pg.click(f"[data-a=setN][data-v='{n}']"); pg.evaluate("n=>{for(var i=0;i<n;i++)setup.names[i]='Имя'+i}",n); r=pg.evaluate(js or PEN); fx(pg)
            s0=pg.evaluate("JSON.parse(localStorage.getItem(K))"); r0=pg.evaluate("LB.records.length"); cur['h']=v32; pg.reload(); pg.wait_for_timeout(200); pr=[]
            if pg.evaluate("sheet&&sheet.type")!='news': pr.append('нет «Что нового»')
            pg.evaluate("act('closeSheet',{})"); s1=pg.evaluate("S")
            for z in ('names','log','coachLog','captain','bonus','extra','boost','rec','stage','simTab'):
                if s0.get(z)!=s1.get(z): pr.append('изменилось '+z)
            for z in ('sim8','sim11'):
                if (s0.get(z) or {}).get('matches')!=(s1.get(z) or {}).get('matches'): pr.append(z)
            if pg.evaluate("LB.records.length")!=r0: pr.append('рейтинг')
            note=''
            if k=='sim8pen':
                (pg.wait_for_function('Date.now()>=clickLock'),pg.click('[data-a=simNext]')); pg.wait_for_timeout(150); m=pg.evaluate("ANIM.m.pen"); msg=pg.evaluate("()=>{var a=[],n=0,l='';while(ANIM&&n++<30000){animTick(1/60);if(ANIM&&ANIM.msg!==l&&ANIM.msgT>0){l=ANIM.msg;a.push(l)}}return a.slice(-2)}"); pg.wait_for_timeout(200); note='пен %s, сообщения %s, итог: %s'%(m,msg,pg.evaluate("(document.querySelector('.amsg')||{}).textContent"))
            if pg.query_selector('#liveHost [data-a=liveClose]'): pg.evaluate("act('liveClose',{})") # итог матча открыт поверх турнира
            # доиграть кликами по интерфейсу
            try:
                g=0
                while g<60 and not pg.evaluate("S.sim8&&S.sim8.shown>=S.sim8.matches.length&&S.rec[8]"):
                    g+=1; st=pg.evaluate("S.stage")
                    if st!='sim': pg.evaluate("act('jump',{v:'sim'})"); fx(pg); continue
                    if pg.evaluate("S.simTab")!=8: pg.evaluate("act('simTab',{v:'8'})")
                    x=next((a for a in ('simRun','simAll','simDec','simEnd','simNext') if pg.query_selector('#stage [data-a=%s]'%a)),None)
                    if not x: pr.append('тупик'); break
                    pg.evaluate("a=>act(a,{})",x)
                pg.evaluate("act('simTab',{v:'11'})"); g=0
                while g<40 and not pg.evaluate("S.sim11&&S.sim11.shown>=S.sim11.matches.length&&S.rec[11]"):
                    g+=1; x=next((a for a in ('extraOn','extraOpen','simRun','simAll','simEnd') if pg.query_selector('#stage [data-a=%s]'%a)),None)
                    if not x: pr.append('тупик 11'); break
                    pg.evaluate("a=>act(a,document.querySelector('#stage [data-a='+a+']').dataset)",x); fx(pg)
                rc=pg.evaluate("LB.records.map(r=>r.mode)")
                if sorted(rc)!=[8,11]: pr.append('записи %s'%rc)
                pg.evaluate("act('cerOpen',{})"); 
                for z in range(6): pg.evaluate("act('cerNext',{})")
            except Exception as e: pr.append('EXC '+str(e)[:200])
            print(n,k,'OK' if not pr and not er else pr,er[:2],note); c.close()
    b.close()
