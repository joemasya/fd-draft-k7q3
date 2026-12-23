import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
# Экран матча: ничего не вылезает, кнопки от 40 px, карточка гола и повтор появляются и уходят, повтор пропускается касанием, итог открывается и закрывается
bad=[]
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for w,h,n,md in ((390,844,4,8),(320,568,4,11),(844,390,3,8),(1280,800,4,11)):
        c,pg,log=mk(b,w,h,w<900); pg.evaluate(LIB); tag='%dx%d %dx%d'%(w,h,md,md)
        def need(ok,what): bad.append(tag+': '+what) if not ok else None
        def wait(js,s=20):
            t=time.time()
            while time.time()-t<s:
                if pg.evaluate(js): return True
                pg.wait_for_timeout(40)
            return False
        def fit():
            r=pg.evaluate("()=>{const L=document.querySelector('.live');if(!L)return 'нет экрана матча';const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('горизонтальная прокрутка');L.querySelectorAll('button,#animHost,.asb,.amsg,.gpop,.gpt,.lres').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.left<-1||q.right>innerWidth+1||e.closest('.lscroll')===null&&(q.top<-1||q.bottom>innerHeight+1)))o.push('за краем '+e.className);if(e.nodeName=='BUTTON'&&q.height<40)o.push('низкая кнопка '+e.textContent)});return o.join(', ')}"); need(not r,r)
        pg.evaluate("a=>{QN(a[0],{names:['Аня','Константинопольс','ШШШШШШШШШШШШШШШШ','Гена'].slice(0,a[0])});S.simTab=a[1];for(let k=0;k<60;k++){S['sim'+a[1]]=runTournament(a[1]);const s=S['sim'+a[1]],i=s.matches.findIndex((m,i)=>m.ev.length>1&&m.ev[0].m<20&&m.ev[1].m>m.ev[0].m+8&&!m.ev[0].pen&&i<decisiveIx(s));if(i>=0){s.shown=i;break}}act('simNext',{})}",[n,md])
        pg.wait_for_timeout(300); fit(); need(pg.evaluate("document.querySelector('.pitch').clientHeight")>h*.4,'поле маленькое')
        need(wait("!!document.querySelector('.gpop')"),'нет карточки гола'); pg.wait_for_timeout(400); fit()
        need(wait("!!(ANIM&&ANIM.rep)",6),'нет повтора'); need(pg.evaluate("!document.querySelector('.gpop')"),'карточка гола мешает повтору'); mn=pg.inner_text('#animMin'); pg.wait_for_timeout(300)
        need(pg.inner_text('#animMin')==mn,'минута идёт во время повтора'); pg.click('#animHost'); need(pg.evaluate("!ANIM.rep"),'повтор не пропускается'); pg.wait_for_timeout(500); d=pg.evaluate("ANIM?parseInt(document.querySelector('#animMin').textContent):0")-int(mn[:-1]); need(d<=6,'часы прыгнули после повтора на %d'%d)
        need(wait("!!(ANIM&&ANIM.gh+ANIM.ga>1&&ANIM.rep)",25),'нет второго повтора'); need(wait("!!(ANIM&&!ANIM.rep)",6),'повтор не кончился'); need(wait("!ANIM||ANIM.phase!='play'||ANIM.restart<=0",3),'после повтора игра не пошла')
        if pg.query_selector('[data-a=animSkip]'): pg.click('[data-a=animSkip]')
        pg.wait_for_timeout(550); fit(); r=pg.evaluate("a=>{const s=S['sim'+a],m=s.matches[s.shown-1];return [document.querySelector('#animScore').textContent,m.gh+' : '+m.ga,document.querySelectorAll('.lfeed .big1').length,m.ev.length]}",md)
        need(r[0]==r[1] and r[2]==r[3],'итог не сходится %s'%r); pg.click('[data-a=liveClose]'); pg.wait_for_timeout(450); need(pg.evaluate("!document.querySelector('.live')&&!document.body.classList.contains('live-open')"),'итог не закрылся')
        need(not log['err'] and not pg.evaluate("window.ANIM_ERR"),'ошибки %s %s'%(log['err'],pg.evaluate("window.ANIM_ERR"))); c.close()
    # касания: конец матча сам по себе, двойное касание «Сыграть», ответный матч плей-офф, конец турнира
    c,pg,log=mk(b,844,390,True); pg.evaluate(LIB)
    def ck(ok,what): bad.append(what) if not ok else None
    END="()=>{let n=0;while(ANIM&&n++<60000)animTick(1/60)}"
    pg.evaluate("()=>{QN(4);S.simTab=11;act('simRun',{});S.sim11.shown=0;act('simNext',{})}"); pg.wait_for_timeout(600)
    r=pg.evaluate("()=>{const q=document.querySelector('[data-a=animSkip]').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]}"); pg.evaluate(END); pg.mouse.click(*r); ck(pg.evaluate("S.sim11.shown")==1,'касание в момент свистка пропустило матчи')
    pg.wait_for_timeout(800); q=pg.query_selector('.live [data-a=simNext]').bounding_box(); [pg.mouse.click(q['x']+q['width']/2,q['y']+q['height']/2) for _ in (1,2)]; ck(pg.evaluate("!!ANIM&&S.sim11.shown===1"),'двойное касание пропустило матч'); pg.wait_for_timeout(550)
    pg.evaluate("()=>{act('animSkip',{});act('liveClose',{});const s=S.sim11;s.shown=s.matches.length-1;act('simNext',{});act('animSkip',{})}"); pg.wait_for_timeout(500)
    ck(pg.inner_text('.live .simctl').strip().endswith('К чемпиону'),'нет итога последнего матча'); pg.click('[data-a=liveClose]'); pg.wait_for_timeout(450); ck(pg.evaluate("!document.querySelector('.live')&&!!document.querySelector('.champ')"),'после финала нет чемпиона')
    pg.evaluate("()=>{QN(6);S.simTab=11;for(let k=0;k<400;k++){S.sim11=runTournament(11);const i=S.sim11.matches.findIndex(m=>m.adv!==undefined&&m.pen&&m.gh!==m.ga&&winnerOf(m)!==m.adv);if(i>=0){S.sim11.shown=i;break}}act('simNext',{})}")
    t=pg.evaluate("()=>{let n=0,x='';while(ANIM&&n++<60000){if(/По пенальти/.test(ANIM.msg))x=ANIM.msg;animTick(1/60)}const m=S.sim11.matches[S.sim11.shown-1];return [x,document.querySelector('.lres').textContent,S.names[m.adv]]}"); ck(t[0].endswith(' '+t[2]) and t[1].startswith('Дальше: '+t[2]),'ответный матч: %s'%t)
    ck(not log['err'] and not pg.evaluate("window.ANIM_ERR"),'касания: ошибки %s'%log['err']); c.close()
    b.close()
print('экран матча:','ПЛОХО '+'; '.join(bad) if bad else 'всё ok')
