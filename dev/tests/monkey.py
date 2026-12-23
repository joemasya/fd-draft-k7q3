import sys,random,time
from playwright.sync_api import sync_playwright
eng,sec,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);random.seed(seed)
CHK="""()=>{const e=[];if(window.ANIM_ERR)e.push('ANIM_ERR '+ANIM_ERR.join('|'));if(!S)return e;['8','11'].forEach(k=>{const s=S['sim'+k];if(!s)return;if(s.shown>s.matches.length||s.shown<0)e.push('shown '+s.shown);});
 if(ANIM){const A=ANIM;A.pins.forEach(p=>{if(isNaN(p.x)||p.x<-4||p.x>109||p.y<-5||p.y>73)e.push('pin out')});if(isNaN(A.ball.x))e.push('ball NaN');if(A.gh>A.m.gh||A.ga>A.m.ga)e.push('score over')}
 S.names.forEach((n,t)=>{if(wallet(t)<0)e.push('wallet<0');if(boostLeft(t)<0)e.push('boost<0')});
 if(document.documentElement.scrollWidth>innerWidth+1)e.push('hscroll');const ids=[];S.log.forEach(l=>ids.push(S.deck[l[0]]));if(new Set(ids).size!==ids.length)e.push('dup');return e}"""
n=0;hang=0;games=0;acts={}
with sync_playwright() as p:
    b=getattr(p,eng).launch();c=b.new_context(viewport={'width':random.choice([375,390,430]),'height':800},is_mobile=True,has_touch=True);c.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>r(ts=>{const x=Math.random();f(x<.02?ts-40:x<.04?ts-3:x<.045?ts+900:ts)})})()");pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.on('dialog',lambda d:d.accept());pg.goto('file:///tmp/fd/test/index.html');t0=time.time();last=None;lt=0;bad=set()
    while time.time()-t0<sec:
        st=pg.evaluate("S?S.stage:'setup'")
        r=random.random()
        if r<.02:pg.reload();pg.wait_for_timeout(150);act='reload'
        elif r<.05:
            act='hide';pg.evaluate("()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}");pg.wait_for_timeout(200);pg.evaluate("()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});Object.defineProperty(document,'visibilityState',{value:'visible',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}")
        elif r<.07:act='rotate';pg.set_viewport_size(random.choice([{'width':844,'height':390},{'width':390,'height':844},{'width':375,'height':667}]))
        else:
            act=pg.evaluate("""r=>{let q=[...document.querySelectorAll('[data-a]:not([disabled])')].filter(e=>e.offsetWidth&&!/resetDo|simAgain$|share|lbDel|exportAll|jump/.test(e.dataset.a));const sh=document.querySelector('.sheet');if(sh){const z=q.filter(e=>sh.contains(e)||e.closest('.sheet'));if(z.length)q=z}
             if(!q.length)return null;const main=q.filter(e=>/^(to[A-Z]|start|flip|pick|nextRound|simRun|simNext|simAll|simDec|simEnd|extra|cap$|coachPick|boxAll|bonusAll|boostUp|setN)/.test(e.dataset.a));if(main.length&&r[0]<.6)q=main;const e=q[Math.floor(r[1]*q.length)];e.click();return e.dataset.a}""",[random.random(),random.random()])
            if act is None:pg.evaluate("()=>{const o=document.querySelector('.opt:not([disabled])');o&&o.click();window.fxEnd&&fxEnd();const s=document.querySelector('[data-a=closeSheet]');s&&s.click()}")
            else:
                if random.random()<.25:pg.evaluate("()=>{const o=document.querySelector('.opt:not([disabled])');o&&o.click()}")
        acts[act]=acts.get(act,0)+1;n+=1;pg.wait_for_timeout(random.choice([20,60,150,470,470]))
        if random.random()<.3:pg.evaluate("()=>{if(typeof FX!=='undefined'&&FX)fxEnd()}")
        for x in pg.evaluate(CHK):bad.add(x+' after '+str(act)+' @'+st)
        if n%60==1 or (pg.evaluate("!!S&&['8','11'].every(k=>S['sim'+k]&&S['sim'+k].shown>=S['sim'+k].matches.length)")): # застрявших состояний нет: доигрываем и начинаем заново
            pg.evaluate("()=>{const q=document.querySelector('[data-a=closeSheet]');q&&q.click()}");games+=1;pg.evaluate("s=>{try{S=null;setup.n=s;render();act('start',{});act('jump',{v:'sim'});S.simTab=Math.random()<.5?8:11;S.extraOn=true;fixNeeds();S.names.forEach((_,t)=>[0,1,2].forEach(k=>S.extra[t][k]=drawExtra(t,k)));clickLock=0;act('simRun',{});clickLock=0;act('simNext',{});save();render()}catch(e){window.ME=String(e)}}",random.choice([2,3,4,5,6,7]))
            me=pg.evaluate("window.ME");
            if me:bad.add('setup '+me)
        if er:break
    print(eng,seed,'actions',n,'tournaments',games,'kinds',len(acts),'errors',er[:3],'bad',list(bad)[:8]);print({k:v for k,v in acts.items() if k and(k.startswith('sim')or k.startswith('anim')or k in('reload','hide','rotate'))});b.close()
