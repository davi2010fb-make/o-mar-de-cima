from camp import *
import random
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT)
    ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;J.P.hp=J.P.hpM=300;const t=J.F('tona');t.on=t.barco=t.viu=1}")
    P=[(18,282),(-46,316),(-230,60),(205,62),(-130,-226),(84,-66),(188,-272),(-330,205),(-306,-206),(0,0),(-90,190),(250,-100),(420,200),(181,62)]
    for x,z in P:
        ev(f"()=>{{J.P.hp=300;J.P.est='mar';J.P.pos.set({x},J.MAR+41.9,{z});J.P.vel.set(0,0,0);J.P.ar=100;J.G.horaFixa=18;J.emerge()}}"); ok=0
        for i in range(30):
            g.wait_for_timeout(200)
            if ev("(go(4),!!J.DENTRO&&!J.G.trans)"): ok=1; break
        r=ev("""()=>{if(!J.DENTRO)return 'NAO';let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647,I=J.I;let nan=0,min=99;for(let i=0;i<2600&&J.DENTRO&&!J.G.trans;i++){if(i%30===0){I.x=R()*2-1;I.y=R()*2-.6;I.h={correr:R()<.4,pular:R()<.3}}I.p={};if(R()<.03)I.p.pular=true;if(R()<.03)I.p.atacar=true;if(R()<.02)I.p.rolar=true;if(R()<.03)I.p.usar=true;J.cam.pitch=-.1;J.cam.yaw+=.004;if(J.UI.aberta==='fala')J.UI.fprox();else if(J.UI.aberta)J.UI.zera();J.passoJogo(.016);if(!isFinite(J.P.pos.x+J.P.pos.y+J.NAV.x))nan++;min=Math.min(min,J.P.pos.y)}I.x=I.y=0;I.h={};I.p={};return [J.DENTRO&&J.DENTRO.id,J.P.est,J.P.pos.toArray().map(v=>+v.toFixed(1)),nan,+min.toFixed(1),J.NAV.on,Math.round(J.P.hp)]}""")
        print((x,z),ok,r,flush=True)
        ev("async()=>{if(!J.DENTRO)return;J.UI.aberta&&J.UI.zera();J.NAV.on&&J.desceBarco();J.G.cena=0;const t=setInterval(()=>J.passoJogo(.016),16);J.desceTona();await new Promise(r=>setTimeout(r,2200));clearInterval(t)}"); 
        if ev("!!J.DENTRO"): print('  não desceu',ev("[J.DENTRO.id,J.G.trans,J.G.cena,J.UI.aberta]")); break
    print(er[:4])
