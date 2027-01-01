from cenas import *; import shutil
L=sys.argv[1].split(',') if len(sys.argv)>1 else list(C)
g0=time.time()
with abre(1280,536,2) as g:
    sobe(g)
    for n in L:
        if os.path.exists(f'f/{n}/ok'): continue
        shutil.rmtree(f'f/{n}',1); os.makedirs(f'f/{n}'); d=prepara(g,n); N=round(d*FPS)
        for f in range(N):
            g.evaluate("qd();J.renderTudo()"); g.screenshot(path=f'f/{n}/{f:04d}.jpg',type='jpeg',quality=93)
        open(f'f/{n}/ok','w').write(str(N)); print(n,N,round(time.time()-g0),flush=True)
