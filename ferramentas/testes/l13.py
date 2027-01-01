from camp import *
import subprocess,sys
Q=int(sys.argv[1])
with abre(960,540,Q) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT); ev("()=>{J.I.fonte='controle';J.P.etapa=1;document.querySelector('#faixa').style.display='none'}"); n=0
    for id,V in (('q_mob',[(0,13,2.9,.12),(-6,-4,.9,-.05)]),('q_tam',[(3,13,2.8,.05),(4,-4,-.5,0)]),('q_bol',[(-7,14,2.6,0),(-4,-10,.6,0)]),('q_som',[(6,13.5,3.5,.02),(3,-7,-.4,0)])):
        entra(g,id)
        for x,z,a,p in V: ev(f"()=>{{if(J.UI.aberta)J.UI.zera();J.poePlayer({x},.02,{z},{a});J.cam.yaw={a};J.cam.pitch={p};go(40);J.cam.pitch={p};go(2)}}"); foto(g,f'u_{n}'); n+=1
        print(id,ev("[J.renderer.info.render.calls,Math.round(J.renderer.info.render.triangles/1000)]"))
        ev("async()=>{const t=setInterval(()=>J.passoJogo(.016),16);J.saiDe();await new Promise(r=>setTimeout(r,2300));clearInterval(t)}")
    print(er)
subprocess.run("montage u_[0-7].jpg -tile 2x -geometry 800x450+2+2 f.jpg",shell=True)
