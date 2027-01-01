from camp import *
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT); ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.P.hp=J.P.hpM=300}")
    for id in ('q_mob','q_tam','q_bol','q_som'):
        print(id,entra(g,id),ev("""()=>{let s=11;const R=()=>(s=(s*16807)%2147483647)/2147483647,I=J.I;let nan=0,fora=0;const S=J.DENTRO.def.salas[0];for(let i=0;i<9000&&J.DENTRO&&!J.G.trans;i++){if(i%30===0){I.x=R()*2-1;I.y=R()*2-.6;I.h={correr:R()<.4,pular:R()<.3};J.cam.yaw+=R()-.5}I.p={};if(R()<.03)I.p.pular=true;if(R()<.03)I.p.atacar=true;if(R()<.02)I.p.rolar=true;if(R()<.02)I.p.usar=true;if(R()<.01)I.p.virar=true;if(J.UI.aberta==='fala')J.UI.fprox();else if(J.UI.aberta)J.UI.zera();J.passoJogo(.016);const p=J.P.pos;if(!isFinite(p.x+p.y))nan++;if(p.x<S.x0-.5||p.x>S.x1+.5||p.z<S.z0-.5||p.z>S.z1+.5||p.y<-1||p.y>S.y1+1)fora++}I.x=I.y=0;I.h={};I.p={};return [J.DENTRO&&J.DENTRO.id,J.P.est,nan,fora]}"""),ev("(J.renderTudo(),[J.renderer.info.render.calls,Math.round(J.renderer.info.render.triangles/1000)])"))
        ev("async()=>{const t=setInterval(()=>J.passoJogo(.016),16);J.G.cena=0;if(J.UI.aberta)J.UI.zera();if(J.DENTRO)J.saiDe();await new Promise(r=>setTimeout(r,2600));clearInterval(t)}")
    print(er)
