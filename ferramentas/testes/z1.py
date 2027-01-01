# macaco: aperta tudo ao acaso em muitos lugares e confere invariantes
import sys
from camp import *
SEM=int(sys.argv[1])
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate; prep(g)
    ev("""(sem)=>{let s=sem;window.R=()=>(s=(s*16807)%2147483647)/2147483647;J.G.semSalvar=1;J.P.etapa=1;J.P.anc=[0,1];const f=J.fm();f.feira=f.feira2=f.feira3=f.cai=1;J.I.fonte='controle';
     ['gota','pulmao','vigilia','salina','ninho','respiros','fotos','ceu','povo'].forEach(k=>Object.assign(J.F(k),{on:1,fim:1}));J.RESP.forEach(r=>r.ok=1);
     window.AC=['atacar','pular','pular','rolar','virar','arpao','guarda','cura','usar','forte'];
     window.mac=(n,onde)=>{const P=J.P,I=J.I,bad=[];let tx=0,pr=0,ux=0,uz=0,dur={};const nota=(k,x)=>{dur[k]=(dur[k]||0)+1;if(dur[k]===1||dur[k]===200)bad.push([onde,k,dur[k],P.est,P.s,P.pos.toArray().map(v=>+v.toFixed(1)),x])};
      for(let i=0;i<n;i++){if(i%25===0){I.y=R()*2-.6;I.x=R()*2-1;I.h={correr:R()<.5,guarda:R()<.1};J.cam.yaw+=R()*1.6-.8;J.cam.pitch=R()*1.2-.5}
       I.p={};if(R()<.12){const k=AC[Math.floor(R()*AC.length)];I.p[k]=true}
       if(J.G.cena){if(R()<.02)J.pulaCena()}else if(J.UI.aberta){if(R()<.15){if(J.UI.aberta==='fala')J.UI.fprox();else J.UI.zera()}}
       else if(J.prompt&&R()<.04){pr++;try{J.prompt.f()}catch(e){nota('ERRO '+J.prompt?.t,String(e).slice(0,160))}}
       if(P.hp<20)P.hp=P.hpM;
       try{J.passoJogo(.016)}catch(e){nota('EXC',String(e.stack).slice(0,300));}
       const q=P.pos;if(!isFinite(q.x+q.y+q.z)||!isFinite(P.vel.x+P.vel.y)){nota('NaN');break}
       const c=J.camera.position;if(!isFinite(c.x+c.y+c.z))nota('camNaN');
       if(!J.DENTRO&&P.est!=='mar'&&P.s>0&&q.y<J.H(q.x,q.z)-1.2)!J.G.cena&&nota('abaixo do chão',J.H(q.x,q.z));
       if(!J.DENTRO&&P.est!=='mar'&&c.y<J.H(c.x,c.z)-.1&&c.y<100)nota('câmera no chão',[c.x,c.y,c.z].map(Math.round));
       if(J.DENTRO&&(q.y<-60||q.y>90))nota('fora da sala',J.DENTRO.id);
       if(Math.abs(q.x)>760||Math.abs(q.z)>760)nota('fora do mundo');
       if(P.ar<0)nota('ar negativo',P.ar)}
      I.h={};I.x=I.y=0;return {bad,pr}};
     }""",SEM)
    tot=0
    pts=ev("""()=>[...J.LUGARES.map(l=>[l[2],l[0],l[1],'chao']),...J.LUGARES.slice(0,14).map(l=>['mar '+l[2],l[0],l[1],'mar'])]""")
    for n,x,z,t in pts[SEM%2::2]:
        ev("""([x,z,t])=>{J.UI.zera();if(J.DENTRO)J.saiDe()}""",[x,z,t]); g.wait_for_timeout(50)
        if ev("!!J.DENTRO||!!J.G.cena"): g.wait_for_timeout(1500); ev("()=>{J.pulaCena&&J.G.cena&&J.pulaCena();for(let i=0;i<200;i++)J.passoJogo(.016)}")
        ev("""([x,z,t])=>{J.P.s=1;J.P.rio=null;if(t==='mar'){J.P.est='mar';J.P.ar=100;J.P.pos.set(x,J.MAR+14,z)}else{J.P.est='chao';J.poePlayer(x+3,J.H(x+3,z+3)+.1,z+3,0)}J.P.vel.set(0,0,0);J.cam.alvo.copy(J.P.pos)}""",[x,z,t])
        r=ev("([n,o])=>mac(n,o)",[1500,n]); tot+=r['pr']
        for b in r['bad']: print(b,flush=True)
    print('prompts usados',tot,'erros',sorted(set(er)))
