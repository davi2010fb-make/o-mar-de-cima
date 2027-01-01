from camp import *
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g)
    ev("()=>{J.Som.on();J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;const t=J.F('tona');t.on=t.barco=t.viu=1;J.P.est='mar';J.P.pos.set(0,J.MAR+41.9,100);J.P.ar=100;J.emerge()}")
    for i in range(20): g.wait_for_timeout(120); ev("go(3)")
    for n,x,y,z in (('porto',18,.45,284),('ilhota',-330,.9,211),('vovo',-306,1.9,-198),('pedra',-130,2.7,-226),('jardim',-222,3.2,68)):
        for k in range(3): ev(f"()=>{{J.G.horaFixa=18;J.T.hora=18;J.VV.y=-.5;J.VV.t=0;{'J.poePlayer(%s,%s,%s,0);'%(x,y,z) if k==0 else ''}J.I.y=.7;J.cam.yaw+=1.2;for(let i=0;i<40;i++)J.passoJogo(.016);J.I.y=0}}"); g.wait_for_timeout(200)
        print(n,ev("[J.Som.conta.piso,J.P.est,J.P.pos.toArray().map(v=>+v.toFixed(1))]"))
    print(er)
