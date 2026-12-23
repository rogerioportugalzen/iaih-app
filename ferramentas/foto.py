import sys
from playwright.sync_api import sync_playwright
import base64
F='/home/claude/sitev/fontes/';u=lambda n:'data:font/woff2;base64,'+base64.b64encode(open(F+n,'rb').read()).decode()
CSS="@font-face{font-family:'Bagel Fat One';src:url(%s)}@font-face{font-family:'Bricolage Grotesque';font-weight:200 800;src:url(%s)}@font-face{font-family:'Gochi Hand';src:url(%s)}"%(u('bagel-fat-one-latin-400-normal.woff2'),u('bricolage-grotesque-latin-standard-normal.woff2'),u('gochi-hand-latin-400-normal.woff2'))
d,saida=sys.argv[1],sys.argv[2]
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--allow-file-access-from-files'])
    for n,w,h in(('pc',1440,900),('cel',390,844)):
        p=b.new_page(viewport={'width':w,'height':h});p.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(content_type='text/css',body=CSS));p.add_init_script("try{localStorage.setItem('iaih_ck','0')}catch(e){}");p.on('pageerror',lambda e:print('ERRO',e));p.goto(f'file://{d}/index.html');p.wait_for_timeout(1500)
        H=p.evaluate('document.documentElement.scrollHeight');
        for y in range(0,H,500): p.evaluate('y=>scrollTo(0,y)',y);p.wait_for_timeout(120)
        p.evaluate('scrollTo(0,0)');p.wait_for_timeout(700);p.screenshot(path=f'{saida}_{n}.png',full_page=True);p.screenshot(path=f'{saida}_{n}_topo.png');print(n,H,'largura',p.evaluate('document.documentElement.scrollWidth'))
