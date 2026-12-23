import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from base import *
from base import V32
v31='/tmp/fd/v31.html'
with sync_playwright() as p:
    b=getattr(p,__import__('os').environ.get('FD_ENGINE','webkit')).launch()
    for nm,u in (('v3.2',V32),('v3.1','file://'+v31)):
        c,pg,log=mk(b,390,844,True,url=u); pg.click('#btnLb'); pg.wait_for_timeout(200)
        pg.fill('#newp','Марат'); pg.click('[data-a=lbAdd]'); pg.wait_for_timeout(200); a=pg.input_value('#newp'); pg.fill('#newp','Второй'); pg.press('#newp','Enter'); pg.wait_for_timeout(200); e=pg.input_value('#newp'); print(nm,'поле после «Добавить»: %r, после Enter: %r'%(a,e),pg.evaluate("LB.players.map(x=>x.name)"))
        pg.click('#btnLb'); pg.wait_for_timeout(200)
        # имена
        pg.click('#nm1'); pg.fill('#nm1','Вася'); pg.click('[data-a=useName]>>nth=0'); pg.wait_for_timeout(100); print('  чип мышью: поле %r модель %r'%(pg.input_value('#nm1'),pg.evaluate("setup.names[1]")))
        pg.fill('#nm2','Петя'); pg.focus('#nm2'); pg.evaluate("document.querySelectorAll('[data-a=useName]')[1].click()"); pg.wait_for_timeout(60); v=(pg.input_value('#nm2'),pg.evaluate("setup.names[2]")); pg.evaluate("document.activeElement.blur()"); pg.click("[data-a=setC][data-v='40']"); print('  чип при фокусе в поле (как на iPhone): поле %r модель %r, потом %r'%(v+(pg.input_value('#nm2'),)))
        # Enter/фокус сохраняются
        pg.focus('#nm0'); pg.keyboard.press('End'); pg.keyboard.type('Я'); print('  фокус после ввода',pg.evaluate("document.activeElement.id"),pg.input_value('#nm0'),pg.evaluate("setup.names[0]"))
        pg.click('[data-a=start]'); pg.wait_for_timeout(300); print('  в игре имена',pg.evaluate("S.names"))
        pg.click("[data-a=flip][data-ci='0']"); pg.wait_for_timeout(200); pg.click("[data-a=pick]"); pg.fill('#price','7'); pg.click("[data-a=priceAdj][data-v='1']"); x=pg.input_value('#price'); pg.keyboard.press('Escape'); pg.wait_for_timeout(100); pg.click("[data-a=pick]"); print('  цена +1 после 7:',x,'| повторно открыл:',pg.input_value('#price')); pg.click(".opt:not([disabled])>>nth=0"); pg.wait_for_timeout(500)
        pg.click('#btnReset'); pg.wait_for_timeout(150); print('  новая игра: шторка',pg.evaluate("!!document.querySelector('[data-a=resetDo]')"),'партия цела',pg.evaluate("!!S"),log['err'][:2])
        if nm=='v3.2':
            pg.click('.sheet [data-a=closeSheet]'); pg.wait_for_timeout(100); pg.evaluate("act('jump',{v:'boost'})"); pg.click('details summary'); pg.click('[data-a=boostUp]:not([disabled])>>nth=0'); pg.wait_for_timeout(100); print('  details открыт после +койна',pg.evaluate("document.querySelector('#stage details').open"),'текст экспорта обновлён',pg.evaluate("document.querySelector('#out').value===exportText()"))
        c.close()
    # PIN: боевая сборка с заглушкой CFG
    c=b.new_context(viewport={'width':390,'height':844}); n=[0]; c.route(lambda u:'supabase' in u,lambda r:(n.__setitem__(0,n[0]+1),r.abort())); import re
    s=re.sub(r'<script src="config\.js[^>]*></script>',lambda m:"<script>window.FD_CONFIG={url:'https://blocked.supabase.co',key:'x'};</script>",open(require('path').join(__dirname,'../../index.html'),encoding='utf8').read()); c.route('http://g.test/',lambda r:r.fulfill(body=s,content_type='text/html; charset=utf-8')); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.goto('http://g.test/'); pg.wait_for_timeout(300); pg.click('#btnLb'); pg.wait_for_timeout(200)
    pg.click('#pin'); pg.keyboard.type('12'); pg.evaluate("render()"); pg.keyboard.type('34'); print('PIN при фоновой перерисовке',pg.input_value('#pin'),pg.evaluate("document.activeElement.id")); pg.click('[data-a=pinSave]'); pg.wait_for_timeout(200); print('  сохранён',pg.evaluate("getPin()"),pg.input_value('#pin'),er[:2],'заблокировано запросов',n[0])
    pg.click('#newp'); pg.keyboard.type('Ку'); pg.evaluate("render()"); pg.keyboard.type('ка'); print('  имя при фоновой перерисовке:',pg.input_value('#newp')); pg.evaluate("document.activeElement.blur();render()"); print('  после потери фокуса и перерисовки:',pg.input_value('#newp'))
    b.close()
