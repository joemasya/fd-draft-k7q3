import asyncio,sys
from playwright.async_api import async_playwright
U='file://'+(sys.argv[1] if len(sys.argv)>1 else '/tmp/fd/test/index.html')
SNAP="""()=>{const o={};let n={};document.querySelectorAll('#stage .card,#stage .panel,#stage .row-label,#stage h2,#stage h3,#stage .grid2,#stage .cards,#stage button,.animbox,.top,#hud,.roster,.team').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width)return;const k=(e.dataset.a?e.dataset.a+JSON.stringify([e.dataset.ci,e.dataset.i,e.dataset.t,e.dataset.k,e.dataset.v,e.dataset.p]):e.className.split(' ')[0]||e.tagName);n[k]=(n[k]||0)+1;o[k+'#'+n[k]]=[Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]});o.__y=scrollY;return o}"""
CARDS="()=>[...document.querySelectorAll('#stage .card')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]})"
async def tap(pg,q): # защита от двойного касания: ждём, как подождал бы человек
    await pg.wait_for_function("Date.now()>=clickLock"); await pg.click(q)
async def main():
    async with async_playwright() as p:
        b=await getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
        for w,h,m in [(390,844,True),(1280,800,False)]:
            c=await b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m,reduced_motion='reduce');pg=await c.new_page()
            await pg.goto(U);await tap(pg,'[data-a=setN][data-v="3"]')
            async def step(name,js,wait=60):
                a=await pg.evaluate(CARDS);ph=await pg.evaluate("[scrollY,document.documentElement.scrollHeight]");await pg.evaluate(js) if js!='0' else None;await pg.wait_for_timeout(wait)
                z=await pg.evaluate(CARDS);qh=await pg.evaluate("[scrollY,document.documentElement.scrollHeight]")
                d=[(i,x,y) for i,(x,y) in enumerate(zip(a,z)) if x!=y] if len(a)==len(z) else [('count',len(a),len(z))]
                print(w,name,'JUMP' if d else 'ok',d[:4],'page',ph,qh)
            J=lambda s:f"document.querySelector('{s}').click()"
            await tap(pg,'[data-a=jump][data-v="draft"]');await pg.wait_for_timeout(50)
            for i in range(3): await step('draft flip',J('#stage [data-a=flip]'))
            await step('draft open price',J('#stage [data-a=pick]:not([disabled])'));await step('draft assign',J('[data-a=assign]:not([disabled])'))
            await pg.wait_for_timeout(500)
            await tap(pg,'[data-a=jump][data-v="coach"]');await pg.wait_for_timeout(50);await step('coach open','0')
            n=await pg.evaluate("document.querySelectorAll('#stage [data-a=coachFlip]').length")
            for i in range(n): await step('coach flip',J('#stage [data-a=coachFlip]'))
            await tap(pg,'[data-a=coachPick]');await step('coach assign',J('[data-a=coachAssign]'));await pg.wait_for_timeout(500);await pg.screenshot(path=f'/tmp/fd/shots/coach{w}.jpg',type='jpeg',quality=55)
            await tap(pg,'[data-a=jump][data-v="captain"]');await step('captain',J('#stage button[data-a]:not([disabled])'))
            for st,a in (('boxes','boxOpen'),('bonus','bonusOpen')):
                await tap(pg,f'[data-a=jump][data-v="{st}"]');await pg.wait_for_timeout(50)
                for i in range(3):
                    q=await pg.evaluate("[...document.querySelectorAll('#stage .card.down')].map(e=>e.dataset.a)");
                    if not q:break
                    await step(st,f"document.querySelector('#stage .card.down').click();while(FX)document.querySelector('[data-a=fxClose]').click()")
            await tap(pg,'[data-a=jump][data-v="boost"]')
            for i in range(2): await step('boost',"(document.querySelector('#stage [data-a^=boost]:not([disabled])')||document.querySelector('#stage button:not([disabled])')).click()")
            await tap(pg,'[data-a=jump][data-v="sim"]');await tap(pg,'[data-a=simTab][data-v="11"]');await tap(pg,'[data-a=extraOn]');await pg.wait_for_timeout(600)
            for i in range(3): await step('extra',"document.querySelector('#stage .card.down').click();while(FX)document.querySelector('[data-a=fxClose]').click()")
            await c.close()
        await b.close()
asyncio.run(main())
