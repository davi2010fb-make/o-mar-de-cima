from camp import *
with abre(960,540,1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate; prep(g); ev(BOT); ev("()=>{document.querySelector('#faixa').style.display='none';J.I.fonte='controle';J.P.etapa=3;const f=J.fm();f.feira=f.feira3=1;f.lz=7;f.e1=f.e2=f.e3=1;J.P.hp=J.P.hpM=100;window.fala=()=>{let k=0;while(J.UI.aberta==='fala'&&k++<60)J.UI.fprox();go(3)}}")
    print(ev("()=>{const F=J.FAROLV;J.P.est='mar';J.P.pos.set(F.x+40,J.MAR+14,F.z+10);J.P.vel.set(0,0,0);J.P.ar=100;go(30);return [J.P.est,J.F('olhos').on,J.SB.est]}"))
    print('sinal',ev("()=>{const y=J.P.pos.y;J.cam.pitch=.5;J.I.y=1;for(let i=0;i<40;i++)J.passoJogo(.016);J.I.y=0;window.SG=J.P.pos.y>y?1:-1;return [y,J.P.pos.y,SG]}"))
    R=ev("""()=>{const P=J.P,S=J.SB,I=J.I,L=[];let t=0,e0=S.est,mar=100,dan=0,hp=P.hp,des=0;for(;t<14000&&!J.F('olhos').fim&&P.hp>1;t++){if(J.UI.aberta==='fala')fala();if(P.est!=='mar'){L.push(['saiu',P.est,t]);break}
      const d=S.p.distanceTo(P.pos);I.h={};I.p={};I.x=I.y=0;const mira=(v,s)=>{const dx=v.x-P.pos.x,dy=v.y-P.pos.y-.8,dz=v.z-P.pos.z;J.cam.yaw=Math.atan2(dx,dz);J.cam.pitch=window.SG*Math.atan2(dy,Math.hypot(dx,dz));I.y=s};
      if(S.est==='zonzo'){mira(S.p,1);I.h.correr=d>6;if(J.prompt&&/olho/.test(J.prompt.t))J.prompt.f()}
      else if(S.est==='bote'&&S.t>.12&&d<9&&P.inv<=0){J.cam.yaw=Math.atan2(S.v.z,-S.v.x);J.cam.pitch=0;I.y=1;I.p.rolar=true;des++}
      else if(S.est==='ronda'){mira(S.p,d>14?1:0);I.h.correr=d<46}
      J.passoJogo(.016);if(S.est!==e0){e0=S.est;L.push([+(t*.016).toFixed(1),e0,+d.toFixed(1),J.olhosF(),Math.round(P.ar),Math.round(P.hp)])}mar=Math.min(mar,P.ar)}I.h={};I.p={};I.x=I.y=0;return [t*.016,mar,des,J.F('olhos'),L.length,L.slice(9)]}"""); print(R)
    ev("go(200)"); print(ev("[J.BL.tem,J.P.est,J.SB.p.toArray()]"))
    ev("()=>{const s=J.SB.p;J.P.pos.set(s.x+6,s.y+1,s.z+9);J.P.vel.set(0,0,0);J.cam.yaw=Math.atan2(-6,-9);J.cam.pitch=.05;go(60)}"); foto(g,'s_dorme')
    ev("()=>{const f=J.F('olhos');f.fim=0;f.n=2;J.SB.est='ronda';J.SB.p.set(J.FAROLV.x+30,J.MAR+14,J.FAROLV.z+4);J.P.pos.set(J.FAROLV.x+31,J.MAR+14,J.FAROLV.z+13);J.P.vel.set(0,0,0);J.zonzaSb();J.cam.yaw=3.14;J.cam.pitch=0;go(40)}"); foto(g,'s_zonzo'); print(er)
