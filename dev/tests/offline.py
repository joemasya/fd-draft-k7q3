import threading,time,http.server,functools,tempfile,shutil,os,subprocess
from playwright.sync_api import sync_playwright
# Офлайн-режим на локальном сервере: без сети, сеть висит, сервер отвечает ошибкой, чужие кэши целы. Настоящая база не участвует
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')); D=tempfile.mkdtemp(); ST={'m':'ok'}; bad=[]
for f in ('index.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'): shutil.copy(os.path.join(R,f),D)
for d in ('faces','snd'): shutil.copytree(os.path.join(R,d),os.path.join(D,d))
open(D+'/config.js','w').write('window.FD_CONFIG={test:true};')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        if ST['m']=='hang': time.sleep(9)
        if ST['m']=='down': s.connection.close(); return
        if ST['m']=='500': s.send_error(503); return
        try: super().do_GET()
        except (BrokenPipeError,ConnectionResetError): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=D)); srv.daemon_threads=True; threading.Thread(target=srv.serve_forever,daemon=True).start(); U='http://127.0.0.1:%d/'%srv.server_port
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context().new_page(); pg.goto(U)
    pg.evaluate("caches.open('chuzhoy').then(c=>c.put('/x',new Response('1')))"); pg.evaluate("navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready)"); pg.wait_for_timeout(1500)
    if 'chuzhoy' not in pg.evaluate("caches.keys()"): bad.append('удалён чужой кэш')
    pg.reload(); pg.wait_for_timeout(400); pg.evaluate("act('start',{})")
    for m,lim in (('down',3),('500',3),('hang',6)):
        ST['m']=m; t=time.time()
        try: pg.goto(U,wait_until='domcontentloaded',timeout=25000); g=pg.evaluate("typeof S!=='undefined'&&!!S")
        except Exception as e: g=str(e)[:80]
        t=time.time()-t; print(m,g,round(t,1),'с')
        if g is not True or (m!='hang' and t>lim) or (m=='hang' and t>8.5+4): bad.append('%s: %s за %.1f с'%(m,g,t))
    b.close()
shutil.rmtree(D,ignore_errors=True)
print('офлайн:','ПЛОХО '+'; '.join(bad) if bad else 'всё ок')
