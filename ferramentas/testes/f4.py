from f2 import *; import sys
LUTA="""()=>{window.luta=(m)=>{const P=J.P,I=J.I,b=J.DENTRO.boss,L=window.LG??=[];for(let i=0;i<m&&b.vivo&&P.hp>0;i++){window.T=(window.T||0)+.016;const bx=0,bz=-39.5,dx=bx-P.pos.x,dz=bz-P.pos.z,d=Math.hypot(dx,dz);I.h={};I.p={};I.x=0;I.y=0;if(b.est!==window.ue){window.ue=b.est;L.push([+T.toFixed(1),b.est,Math.round(b.hp),Math.round(P.hp),b.fz])}
 const ir=(x,z,run)=>{const ex=x-P.pos.x,ez=z-P.pos.z;J.cam.yaw=Math.atan2(ex,ez);I.y=Math.min(1,Math.hypot(ex,ez));I.h.correr=!!run;return Math.hypot(ex,ez)};const K=b.K||[];
 if(b.est==='icado'){if(P.s>0){const q=d<9?0:ir(bx,bz,1);if(d<9&&P.tVira<=0&&P.est==='chao')I.p.virar=true}else if(P.est==='chao'){ir(bx,bz,d>5);if(d<4.4){I.y=.1;if(!P.atk)I.p.atacar=true}}}
 else if(P.s<0){if(P.est==='chao'&&P.tVira<=0)I.p.virar=true}
 else{const nu=K.filter(k=>!k.capa&&!k.sol).sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];
  if(nu&&b.est!=='marreta'){const q=ir(nu.x*.9,nu.z+(nu.z>bz?-1:1),1);if(q<1.6){const a=Math.atan2(nu.x-P.pos.x,nu.z-P.pos.z);J.cam.yaw=a;I.y=.05;I.h={};if(!P.atk)I.p.atacar=true}}
  else{const k=K.filter(k=>k.capa).sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];if(k){const a=Math.atan2(k.x-bx,k.z-bz),tx=bx+Math.sin(a)*12.6,tz=bz+Math.cos(a)*12.6;if(b.est==='raizes'&&b.te>.72){ir(bx,bz);I.y=0;I.x=1;if(!P.rol)I.p.rolar=true}else ir(tx,tz,1)}
   if(b.est==='chuva'&&b.te>.5&&b.te<1.15){const n=b.A.find(a=>Math.hypot(a[0]-P.pos.x,a[1]-P.pos.z)<1.9);if(n){ir(n[0],n[1]);I.y=-1;I.h.correr=true}}}}
 if(P.hp<50&&P.soro>0)I.p.curar=true;J.passoJogo(.016)}I.h={};I.p={};I.y=I.x=0;return [+(window.T||0).toFixed(1),Math.round(b.hp),Math.round(P.hp),P.soro,b.vivo,b.est,P.s]}}"""
if __name__=='__main__':
  Q=int(sys.argv[1]) if len(sys.argv)>1 else 0
  with abre(960,540,Q) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); prep(g); g.evaluate(BOT); g.evaluate(RZ); ev=g.evaluate; ev("()=>{J.I.fonte='controle';J.P.hpM=J.P.hp=160;J.P.soro=5;J.poeItem('cinto',1)}"); print(entra(g,'raizes'))
    ev("()=>{J.DENTRO.st.ab={w0:1,ofi:1,p1:1,p2:1,e2:1,boss:1};J.poePlayer(0,.02,-22,Math.PI);go(10);vai(0,-26)}")
    for k in range(5): ev("go(55)"); foto(g,f'h_c{k}')
    ev("()=>{let n=0;while(J.G.cena&&n++<900)go(1)}"); ev(LUTA); N=130 if Q else 250
    for i in range(90):
        r=ev(f"luta({N})")
        if Q: foto(g,f'h_{i}')
        if not r[4] or r[2]<=0: break
    print(r,i); print(ev("LG")); ev("go(560)"); print(ev("[J.DENTRO.st.fim,J.P.hp,J.G.cena,J.P.s,J.P.pos.toArray()]")); foto(g,'h_fim'); print(ev("[vai(3.4,-38.4),usa('baú'),J.BL.tem,vai(-3.4,-38.4),(go(4),J.prompt&&J.prompt.t)]")); print(er)
