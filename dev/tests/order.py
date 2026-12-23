import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
H="[...document.querySelectorAll('#stage>*')].map(e=>(e.dataset.key?'#'+e.dataset.key:'')+(e.className||e.tagName)+':'+e.textContent.trim().slice(0,22)).filter(x=>!x.startsWith('panel'))"
CMP=r'''()=>{var a=[...document.querySelectorAll('#stage>*')].map(e=>e.className+e.textContent.length);var html=null;var o=put;var got=null;put=function(el,h){if(el.id==='stage'){got=h}o(el,h)};var c=document.querySelector('#stage').cloneNode(true);renderSim();put=o;var t=document.createElement('div');t.innerHTML=got;var f=r=>[...r.children].map(e=>(e.className||e.tagName)+':'+e.textContent.trim().slice(0,30));var A=f(c),B=f(t);return A.join('|')===B.join('|')?null:[A.filter((x,i)=>x!==B[i]).slice(0,4),B.filter((x,i)=>x!==A[i]).slice(0,4)]}'''
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for n in (2,3,5,7):
        for tab in (8,11):
            c,pg,log=mk(b,390,844,True); pg.evaluate(LIB); pg.evaluate("n=>{QN(n);save();render()}",n)
            if tab==11: pg.click("[data-a=simTab][data-v='11']")
            pg.click('[data-a=simRun]'); bad=[]; shot=False
            for k in range(6):
                if not pg.query_selector('[data-a=simNext]'): break
                pg.click('[data-a=simNext]'); pg.wait_for_timeout(120); 
                # сравнить с чистой отрисовкой ДО повторного рендера
                r=pg.evaluate("()=>{var g=null,o=put;return null}")
                st1=pg.evaluate(H)
                d=pg.evaluate(CMP)
                if d: bad.append((k,'после старта',d))
                pg.click('[data-a=animSkip]'); pg.wait_for_timeout(120)
                st2=pg.evaluate(H); d=pg.evaluate(CMP)
                if d:
                    bad.append((k,'после матча',d))
                pg.wait_for_timeout(420)
            print(n,tab,'расхождений',len(bad),json.dumps(bad[:2],ensure_ascii=False)[:900],log['err'][:1]); c.close()
    b.close()
