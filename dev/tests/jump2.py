import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
LONG=['Константинопольс','ШШШШШШШШШШШШШШШШ','Длинноеимяигрок_','WWWWWWWWWWWWWWWW','Александр Петров','Ёжжжжжжжжжжжжжжж','Мммммммммммммммм']
R="e=>{var r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]}"
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for (w,h) in ((320,568),(375,667),(390,844),(1280,900)):
        for names in (None,LONG):
            c,pg,log=mk(b,w,h,w<900); pg.evaluate(LIB); pg.evaluate("n=>{QN(3,{names:n||undefined});S.boost=S.names.map(()=>({}));save();S.stage='boost';render()}",names); pg.wait_for_timeout(400); out=[]
            for t in range(3):
                e=pg.query_selector(f"[data-a=boostUp][data-t='{t}']:not([disabled])")
                if not e: continue
                v=e.get_attribute('data-v'); a=e.evaluate(R); e.click(); pg.wait_for_timeout(150); d=pg.query_selector(f"[data-a=boostUp][data-t='{t}'][data-v='{v}']").evaluate(R); e2=pg.query_selector(f"[data-a=boostUp][data-t='{t}'][data-v='{v}']"); 
                if not e2.is_disabled(): e2.click(); pg.wait_for_timeout(100)
                f=pg.query_selector(f"[data-a=boostUp][data-t='{t}'][data-v='{v}']").evaluate(R); out.append((a[:2],d[:2],f[:2]))
            sw=pg.evaluate("document.documentElement.scrollWidth"); pg.evaluate("()=>{S.stage='captain';S.captain=S.captain.map(()=>null);render()}"); pg.wait_for_timeout(400)
            k=pg.query_selector_all('[data-a=cap]'); a=[x.evaluate(R) for x in k]; pg.click('[data-a=cap]:not([disabled])>>nth=2'); pg.wait_for_timeout(150); d=[x.evaluate(R) for x in pg.query_selector_all('[data-a=cap]')]; mv=[(i,x,y) for i,(x,y) in enumerate(zip(a,d)) if x!=y][:2]
            print(w,'длинные' if names else 'короткие','«+» до/после1/после2:',out,'| sw',sw,'| капитан сдвиг',mv); c.close()
    # переполнение на 320 у длинных футболистов
    c,pg,log=mk(b,320,568,True); pg.evaluate(LIB); r=pg.evaluate("()=>{var bad={};for(var z=0;z<25;z++){QN(3);S.coins=30;S.boost=S.names.map((_,t)=>{var o={};if(wallet(t)>0)teamIds(t).forEach(id=>{if(PLAYERS[id].ovr<98)o[id]=1});return o});S.stage='boost';render();document.querySelectorAll('.brow').forEach(e=>{var x=e.querySelector('.bctl').getBoundingClientRect();if(x.right>320){bad[e.firstChild.textContent]=Math.round(x.right)}})}return bad}"); print('320: строки прокачки за краем',len(r),list(r.items())[:8]); 
    pg.evaluate("()=>{var id=PLAYERS.filter(p=>/Дзамбротта/.test(p.n))[0].id;}"); pg.screenshot(path='boost320.png'); c.close()
    # второе добавление
    for u in (V32,'file:///tmp/fd/v31.html'):
        c,pg,log=mk(b,390,844,True,url=u); pg.click('#btnLb'); o=[]
        for x in ('Раз','Два','Три'): pg.fill('#newp',x); pg.click('[data-a=lbAdd]'); pg.wait_for_timeout(150); o.append(pg.input_value('#newp'))
        print('поле после кнопки «Добавить» x3',o); c.close()
    # двойное добавление подряд и рейтинг после матча
    c,pg,log=mk(b,320,568,True); pg.evaluate(LIB); pg.evaluate("n=>{QN(7,{names:n});save();S.stage='draft';render()}",LONG); pg.wait_for_timeout(400); pg.screenshot(path='d320.png'); c.close()
    b.close()
