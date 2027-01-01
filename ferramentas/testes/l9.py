from camp import *
import sys
for Q in (0,2):
  with abre(960,540,Q) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT); 
    ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;J.P.hp=J.P.hpM=100;const t=J.F('tona');t.on=t.barco=t.viu=1;t.b=[-262,178,-1];J.comecaMis('tona');J.P.est='mar';J.P.pos.set(-262,J.MAR+41,170);J.P.vel.set(0,0,0);J.P.ar=100;J.I.h={pular:true};for(let i=0;i<40&&!J.G.trans;i++){J.I.h.pular=true;J.passoJogo(.016)}J.I.h={}}"); g.wait_for_timeout(2500); ev("go(60)")
    C=lambda n: print(Q,n,ev("(J.renderTudo(),[J.DENTRO.id,J.renderer.info.render.calls,Math.round(J.renderer.info.render.triangles/1000)])"),flush=True)
    C('água'); ev("()=>{J.NAV.x=-262;J.NAV.z=178;J.NAV.yaw=-1.2;J.sobeBarco();go(90)}"); C('temporal'); ev("()=>{J.NAV.x=-306;J.NAV.z=-185;J.G.horaFixa=18;J.T.hora=18;go(200)}"); C('vovo'); ev("()=>{J.NAV.x=40;J.NAV.z=300;J.NAV.yaw=-2;go(30);J.cam.yaw=-2;go(5)}"); C('porto')
    print(er)
  if Q==2:
    with abre(960,540,1) as g:
      er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT); ev("()=>{J.P.etapa=1;J.fm().feira=1;const t=J.F('tona');t.on=t.barco=t.viu=1}")
      ev("async()=>{const t=setInterval(()=>J.passoJogo(.016),16);J.P.est='mar';J.P.pos.set(0,J.MAR+41,100);J.P.ar=100;J.emerge();await new Promise(r=>setTimeout(r,2500));await J.trocaInterior('ventos',[0,.02,-80],3.14);clearInterval(t)}"); g.wait_for_timeout(1500)
      print(ev("()=>{const d=J.DENTRO;d.st.fim=1;J.pulaCena();go(20);J.poePlayer(0,.02,-82.4,3.14);go(20);return [d.id,d.sala.id,J.P.pos.toArray(),J.prompt&&J.prompt.t,J.inimigos.map(e=>[e.t,e.est]),d.coisas.filter(c=>c.itens).map(c=>[c.id,c.x,c.y,c.z])]}"),er)
