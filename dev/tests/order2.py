import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'order.py')).read(); CMP=src.split("CMP=r'''")[1].split("'''")[0]
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch(); tot={}
    for n in (2,3,4,5,7):
        for tab in (8,11):
            c,pg,log=mk(b,390,844,True); pg.evaluate(LIB); pg.evaluate("n=>{QN(n);save();render()}",n)
            if tab==11: pg.click("[data-a=simTab][data-v='11']")
            res=[]
            def ck(tag):
                d=pg.evaluate(CMP)
                res.append(tag+(' BAD нет: %s'%d[1][:2] if d else ' ok'))
                if d and n==4 and tab==8: pg.screenshot(path='/tmp/fd/shots/mk_%s.png'%tag.replace(' ','_'),full_page=True)
                return d
            pg.click('[data-a=simRun]'); pg.wait_for_timeout(500)
            pg.click('[data-a=simNext]'); pg.wait_for_timeout(80); ck('старт м1'); pg.wait_for_timeout(500); pg.click('[data-a=animSkip]'); pg.wait_for_timeout(520); ck('конец м1'); pg.click('[data-a=liveClose]'); pg.wait_for_timeout(450); ck('закрыл итог')
            pg.click('[data-a=strToggle]'); ck('силы'); pg.click('[data-a=strToggle]'); ck('силы обратно')
            if pg.query_selector('[data-a=simAll]'): pg.wait_for_timeout(100); pg.click('[data-a=simAll]'); ck('к решающему')
            pg.wait_for_timeout(450)
            pg.click('[data-a=simNext]'); pg.wait_for_timeout(80); ck('старт решающего'); pg.wait_for_timeout(500); pg.click('[data-a=animSkip]'); pg.wait_for_timeout(520); ck('конец решающего')
            if pg.query_selector('[data-a=liveClose]'): pg.click('[data-a=liveClose]'); pg.wait_for_timeout(450)
            if pg.query_selector('[data-a=simEnd]'): pg.click('[data-a=simEnd]'); pg.wait_for_timeout(500); ck('показать остальные')
            pg.wait_for_timeout(450); pg.click('[data-a=strToggle]'); ck('силы после'); pg.click('[data-a=strToggle]'); ck('силы после2')
            pg.click("[data-a=simTab][data-v='%d']"%(19-tab)); pg.click("[data-a=simTab][data-v='%d']"%tab); ck('вкладки')
            pg.click('[data-a=cerOpen]'); ck('церемония'); pg.evaluate("act('closeSheet',{})"); ck('закрыл')
            pg.evaluate("act('simAgainAsk',{})"); ck('пересыграть?'); print(n,tab,'; '.join(x for x in res if 'BAD' in x)[:700] or 'всё ok',log['err'][:1]); c.close()
    b.close()
