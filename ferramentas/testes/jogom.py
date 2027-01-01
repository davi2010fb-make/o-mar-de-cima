import sys,base64,json,time
from playwright.sync_api import sync_playwright
import contextlib
@contextlib.contextmanager
def abre(w=960,h=540,qual=1,toque=False):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=b.new_context(viewport={'width':w,'height':h},has_touch=toque,is_mobile=toque); g=c.new_page()
        g.on('console',lambda m:(m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_' not in m.text) and print('LOG',m.text[:900])); g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
        g.route('**/three.module.min.js',lambda r:r.fulfill(path='/home/claude/teste/node_modules/three/build/three.module.min.js',content_type='text/javascript'))
        g.route('**/fonts.g*/**',lambda r:r.abort())
        g.add_init_script(f'window.TESTE=1;window.SEM_LACO=1;window.FORCA_Q={qual}')
        t=time.time(); g.goto('http://127.0.0.1:8123/mar'); 
        try: g.wait_for_function('window.PRONTO',timeout=120000)
        except Exception as e: print('NAO PRONTO',g.evaluate("document.getElementById('cmsg')?.textContent"))
        print('carregou em',round(time.time()-t,1)); yield g; b.close()
def foto(g,n,hud=True):
    g.evaluate('J.renderTudo()'); g.screenshot(path=f'/home/claude/teste/{n}.jpg',type='jpeg',quality=80)
