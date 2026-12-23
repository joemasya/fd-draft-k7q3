import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for (w,h) in ((320,568),(375,667),(390,844)):
        res={'тот же':0,'другой':0,'мимо':0}; ex=[]
        for z in range(12):
            c,pg,log=mk(b,w,h,True); pg.evaluate(LIB); pg.evaluate("()=>{QN(3);S.boost=S.names.map(()=>({}));save();S.stage='boost';render()}"); pg.wait_for_timeout(350)
            t=z%3; es=pg.query_selector_all(f"[data-a=boostUp][data-t='{t}']:not([disabled])")
            if len(es)<4 or pg.evaluate("t=>boostLeft(t)",t)<2: c.close(); continue
            e=es[2]; e.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(150); q=e.bounding_box(); v=e.get_attribute('data-v'); x,y=q['x']+q['width']/2,q['y']+q['height']/2
            pg.touchscreen.tap(x,y); pg.wait_for_timeout(180); pg.touchscreen.tap(x,y); pg.wait_for_timeout(150); B=pg.evaluate("t=>S.boost[t]",t)
            k='тот же' if B=={v:2} else 'другой' if len(B)>1 else 'мимо'; res[k]+=1; c.close()
        print('два касания «+» подряд',w,res)
    # прыжок строки хода, короткие имена
    for w,h in ((375,667),(390,844),(320,568)):
        c,pg,log=mk(b,w,h,True); pg.click("[data-a=setN][data-v='4']"); [pg.fill(f'#nm{i}',x) for i,x in enumerate(['Бургер','Худой','Пушкин','Бока'])]; pg.click('[data-a=start]'); pg.wait_for_timeout(400); ys=[]
        pg.evaluate("()=>{for(var i=0;i<S.deck.length;i++)S.flipped[i]=true;S.rounds=Math.ceil(S.deck.length/3);render()}")
        for k in range(28):
            ys.append(pg.evaluate("Math.round(document.querySelector('.pack').getBoundingClientRect().top+scrollY)"))
            pg.evaluate("()=>{var t=nextTeam();for(var i=0;i<S.deck.length;i++)if(takenBy(i)<0&&!canTake(t,i)){S.log.push([i,t,1]);break}render()}")
        print('короткие имена',w,'верх первого раунда по ходам:',ys[:28]); c.close()
    b.close()
