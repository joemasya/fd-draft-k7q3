import asyncio
from playwright.async_api import async_playwright
async def tap(pg,q): # защита от двойного касания: ждём, как подождал бы человек
    await pg.wait_for_function("Date.now()>=clickLock"); await pg.click(q)
async def main():
    async with async_playwright() as p:
        b=await getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch();c=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
        await pg.goto('file:///tmp/fd/test/index.html');await tap(pg,'[data-a=setN][data-v="4"]');await tap(pg,'[data-a=jump][data-v="sim"]');await tap(pg,'[data-a=simTab][data-v="11"]');await pg.evaluate("act('extraOn',{});act('extraAll',{});fxEnd();render()");await pg.wait_for_timeout(700);await tap(pg,'[data-a=simRun]')
        R="(()=>{const e=document.querySelector('.animbox'),c=document.querySelector('.pitch');if(!e)return null;const r=e.getBoundingClientRect(),q=c&&c.getBoundingClientRect();return [Math.round(r.top),Math.round(r.height),q&&Math.round(q.top),q&&Math.round(q.height),scrollY|0,document.querySelectorAll('.pitch').length]})()"
        await tap(pg,'[data-a=simNext]');await pg.wait_for_timeout(1500);print('match1',await pg.evaluate(R))
        await tap(pg,'[data-a=animSpd]');await pg.wait_for_timeout(300);print('x2',await pg.evaluate(R),await pg.evaluate("ANIM.spd"))
        hs=set()
        for i in range(400):
            v=await pg.evaluate("ANIM?document.querySelector('.animbox').offsetHeight:0")
            if not v: break
            hs.add(v);await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(750)
        print('heights during match',hs,'ended',await pg.evaluate(R));await pg.screenshot(path='/tmp/fd/shots/ended.png')
        await tap(pg,'.animbox [data-a=simNext]');await pg.wait_for_timeout(1200);print('match2',await pg.evaluate(R));await pg.screenshot(path='/tmp/fd/shots/m2.png')
        await tap(pg,'.animbox [data-a=simAll]');await pg.wait_for_timeout(700);print('to final',await pg.evaluate("[S.sim11.shown,S.sim11.matches.length,scrollY]"),await pg.evaluate(R));await pg.screenshot(path='/tmp/fd/shots/fin.png')
        await tap(pg,'[data-a=simNext]');await pg.wait_for_timeout(1500);print('final',await pg.evaluate(R),await pg.evaluate("[...document.querySelectorAll('.abtns button')].map(x=>x.textContent)"))
        await tap(pg,'[data-a=animSkip]');await pg.wait_for_timeout(900);print('done',await pg.evaluate("[S.sim11.shown,!!document.querySelector('.champ'),LB.records.length]"));await pg.screenshot(path='/tmp/fd/shots/champ.png');print(er);await b.close()
asyncio.run(main())
