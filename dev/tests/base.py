import json,sys,time
from playwright.sync_api import sync_playwright
V32='file:///tmp/fd/test/index.html'
def mk(b,w=1280,h=900,m=False,init=None,url=V32,**kw):
    c=b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m,**kw); log={'err':[],'supa':0}
    def rt(r): log['supa']+=1; r.abort()
    c.route(lambda u:'supabase' in u,rt)
    if init:c.add_init_script(init)
    pg=c.new_page(); pg.on('pageerror',lambda e:log['err'].append(str(e)[:300])); pg.on('console',lambda x:log['err'].append('C:'+x.text[:200]) if x.type=='error' and 'net::' not in x.text else None)
    pg.goto(url); pg.wait_for_timeout(300)
    # Linux-сборка WebKit падает (ThreadedCompositor) на перевороте карточки; на айфоне этой части нет. Сам переворот проверяется в Chromium.
    if b.browser_type.name=='webkit': pg.add_style_tag(content='.flipin{animation:none!important}')
    return c,pg,log
LIB=r'''()=>{window.QN=(n,o)=>{o=o||{};var F8=FORMS.map(f=>f.k);S=newGame({n:n,names:(o.names||['Аня','Боря','Вика','Гена','Даша','Ева','Жора']).slice(0,n),forms:Array.from({length:n},()=>o.form||F8[Math.floor(Math.random()*F8.length)]),coins:30,boxes:4,theme:o.theme||'europe',inc:o.inc!==false});if(S.err)throw new Error(S.err);S.stage='draft';autoFill('sim');S.extraOn=true;fixNeeds();S.names.forEach((_,t)=>[0,1,2].forEach(k=>S.extra[t][k]=drawExtra(t,k)));lbInit;return S}}'''
