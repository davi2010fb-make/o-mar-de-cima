from camp import *
import subprocess
with abre(960,540,1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate; prep(g); ev("()=>{document.querySelector('#faixa').style.display='none';J.I.fonte='controle';J.P.etapa=3}")
    for nome in('antes','solta'):
        if nome=='solta': ev("()=>{J.P.etapa=4;J.P.fim='solta';J.FT.y=-26;}"); 
        N=ev("J.MAR+J.FT.y"); print(nome,N,ev("[J.FT.y,J.P.fim]"))
        ev(f"()=>{{J.P.est='mar';J.P.pos.set(60,{N}+.6,150);J.P.vel.set(0,0,0);J.P.ar=100;J.cam.yaw=.6;J.cam.pitch=-.32;go(30)}}"); i=0
        for k in range(8):
            r=ev("()=>{J.I.y=1;J.cam.pitch=-.32;for(let i=0;i<14;i++)J.passoJogo(.016);return [J.P.est,+J.P.pos.y.toFixed(1),+J.camera.position.y.toFixed(1),+J.T.sub.toFixed(2)]}"); print(r); foto(g,f'n_{nome}_{k}')
        ev("J.I.y=0")
        subprocess.run(f"montage n_{nome}_*.jpg -tile 4x -geometry 480x270+2+2 f_{nome}.jpg",shell=True)
    print(er)
subprocess.run("montage f_antes.jpg f_solta.jpg -tile 1x -geometry +0+8 f.jpg",shell=True)
