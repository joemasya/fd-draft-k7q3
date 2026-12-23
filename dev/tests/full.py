import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
n,w,h=map(int,sys.argv[1:4]); NM=['Аня','Константинопольс','ШШШШШШШШШШШШШШШШ','Вика','Олег','Ёж','Мммммммммммммммм'][:n]
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch(); c,pg,log=mk(b,w,h,w<900); t0=time.time()
    def fx():
        k=0
        while pg.evaluate("!!FX") and k<120:
            k+=1; pg.mouse.click(w/2,30); pg.wait_for_timeout(90)
            if pg.evaluate("!!FX&&FX.stage>=3"): pg.evaluate("document.querySelector('#fxHost [data-a=fxClose]').click()")
    ck=lambda s:(pg.wait_for_function('Date.now()>=clickLock'),pg.click(s,timeout=8000)) # защита от двойного касания: человек так быстро не нажимает
    ck(f"[data-a=setN][data-v='{n}']"); [pg.fill(f'#nm{i}',x) for i,x in enumerate(NM)]; ck('[data-a=start]'); pg.wait_for_timeout(300)
    while not pg.evaluate("draftDone()"):
        ci=pg.evaluate("(function(){var nt=nextTeam(),sh=Math.min(S.deck.length,S.rounds*3);for(var ci=0;ci<sh;ci++){if(takenBy(ci)<0&&!canTake(nt,ci))return [ci,nt,!!S.flipped[ci]]}return null})()")
        if not ci: ck('[data-a=nextRound]'); continue
        if not ci[2]: ck(f"[data-a=flip][data-ci='{ci[0]}']")
        ck(f"[data-a=pick][data-ci='{ci[0]}']"); ck(f".opt[data-t='{ci[1]}']"); pg.wait_for_timeout(410)
    ck('[data-a=toCoach]'); pg.wait_for_timeout(200)
    while pg.query_selector('[data-a=coachFlip]'): ck('[data-a=coachFlip]>>nth=0')
    for t in range(n): ck("[data-a=coachPick]:not([disabled])>>nth=0"); ck(f".opt[data-t='{t}']"); pg.wait_for_timeout(410)
    ck('[data-a=toCaptain]'); [ck(f"[data-a=cap][data-t='{t}']:not([disabled])>>nth=0") for t in range(n)]; ck('[data-a=toBoxes]'); ck('[data-a=boxAll]'); fx(); ck('[data-a=toBonus]'); ck('[data-a=bonusAll]'); fx(); ck('[data-a=toBoost]'); ck('[data-a=boostUp]:not([disabled])>>nth=0'); ck('[data-a=toSim]')
    def tour(md):
        r={}; ck('[data-a=simRun]'); pg.wait_for_timeout(200)
        ck('[data-a=simNext]'); t=time.time(); 
        while pg.evaluate("!!ANIM") and time.time()-t<130: pg.wait_for_timeout(500)
        r['матч1 смотрели']=round(time.time()-t); pg.wait_for_timeout(750); r['итог поля']=pg.evaluate("[document.querySelector('#animScore')&&document.querySelector('#animScore').textContent,(document.querySelector('.amsg')||{}).textContent,S.sim%d.matches[0].gh+':'+S.sim%d.matches[0].ga]"%(md,md)); r['записей до конца']=pg.evaluate("LB.records.length")
        if pg.query_selector('[data-a=simAll]'): ck('[data-a=simAll]'); pg.wait_for_timeout(450)
        r['перед решающим']=pg.inner_text('.decn') if pg.query_selector('.decn') else None
        if pg.query_selector('[data-a=simNext]') and not pg.evaluate("S.sim%d.shown>=S.sim%d.matches.length"%(md,md)):
            ck('[data-a=simNext]'); pg.wait_for_timeout(1500); r['кнопка']=pg.inner_text('[data-a=animSkip]'); ck('[data-a=animSkip]'); pg.wait_for_timeout(600)
            if pg.query_selector('[data-a=simEnd]') is None and pg.query_selector('[data-a=liveClose]'): ck('[data-a=liveClose]'); pg.wait_for_timeout(450)
        r['осталось после решающего']=pg.evaluate("S.sim%d.matches.length-S.sim%d.shown"%(md,md)); r['записей']=pg.evaluate("LB.records.length")
        if pg.query_selector('[data-a=simEnd]'): ck('[data-a=simEnd]')
        pg.wait_for_timeout(1000); r['чемпион']=pg.inner_text('.champ').replace('\n',' '); r['записей в конце']=pg.evaluate("LB.records.length")
        ck('[data-a=cerOpen]'); s=[]
        for i in range(8):
            s.append(pg.inner_text('.cer h2')); 
            if not pg.query_selector('.cer [data-a=cerNext]'): break
            ck('.cer [data-a=cerNext]'); pg.wait_for_timeout(120)
        r['церемония']=len(s); ck('.cer [data-a=shareOpen]'); pg.wait_for_function("!SHARE.busy&&!!document.querySelector('.shareimg')",timeout=20000); r['картинка']=pg.evaluate("document.querySelector('.shareimg').naturalWidth+'x'+document.querySelector('.shareimg').naturalHeight"); ck('.sharesheet [data-a=closeSheet]'); return r
    R8=tour(8); ck("[data-a=simTab][data-v='11']"); pg.wait_for_timeout(200); ck('[data-a=extraOn]'); pg.wait_for_timeout(550); ck('[data-a=extraAll]'); fx(); R11=tour(11)
    ck('#btnLb'); pg.wait_for_timeout(200); rt=pg.evaluate("[...document.querySelectorAll('table.lbt tbody tr')].map(r=>r.innerText.replace(/\\t/g,' '))"); ck('table.lbt .plink>>nth=0'); pg.wait_for_timeout(200); pr=pg.inner_text('.sheet.profile').replace('\n',' | ')[:160]
    print(f'ПАРТИЯ {n} на {w}\n 8×8 {R8}\n 11×11 {R11}\n рейтинг {rt}\n профиль {pr}\n ошибки {log} время {time.time()-t0:.0f}'); b.close()
