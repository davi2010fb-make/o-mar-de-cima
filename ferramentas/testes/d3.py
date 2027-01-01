from d2 import *; import sys
LUTA="""()=>{window.luta=(m)=>{const P=J.P,I=J.I,b=J.DENTRO.boss,L=window.LG??=[];for(let i=0;i<m&&b.vivo&&P.hp>0;i++){window.T=(window.T||0)+.016;const dx=b.pos.x-P.pos.x,dz=b.pos.z-P.pos.z,d=Math.hypot(dx,dz);I.h={};I.p={};I.x=0;I.y=0;if(b.est!==window.ue){window.ue=b.est;L.push([+T.toFixed(1),b.est,Math.round(b.hp),Math.round(P.hp),b.fz,Math.round(b.po)])}
 const ir=(x,z,run)=>{const ex=x-P.pos.x,ez=z-P.pos.z;J.cam.yaw=Math.atan2(ex,ez);I.y=Math.min(1,Math.hypot(ex,ez));I.h.correr=!!run;return Math.hypot(ex,ez)};
 const E=J.DENTRO.coisas.filter(c=>c.esp&&c.z<-25&&c.qb<=0).sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z));
 if(b.est==='quebrado'){ir(b.pos.x,b.pos.z,d>5);if(d<4.6){I.y=.1;if(!P.atk)I.p.atacar=true}}
 else if(b.est==='cravada'){if(P.s===b.la){const q=ir(b.al[0],b.al[1],1);if(q<2){I.y=.1;I.h={};if(!P.atk)I.p.atacar=true}}else if(E[0]){const q=ir(E[0].x,E[0].z,1);if(q<1)I.p.virar=true}}
 else if(b.est==='garra'){if(b.te>.8&&b.te<1.2){if(!P.rol){ir(b.al[0],b.al[1]);I.y=-1;I.p.rolar=true}}}
 else if(b.est==='varre'){ir(b.pos.x,b.pos.z);I.y=d<8?-1:0;I.h.correr=true;if(b.te>.85&&b.te<.95&&P.est==='chao')I.p.pular=true}
 else if(b.est==='chuva'&&b.te>.4&&b.te<1.1){const n=b.A.find(a=>Math.hypot(a[0]-P.pos.x,a[1]-P.pos.z)<1.8);if(n){ir(n[0],n[1]);I.y=-1;I.h.correr=true}}
 else if(E[0]&&d<11&&d>5)I.y=0;else if(d<5){ir(b.pos.x,b.pos.z);I.y=-1}else ir(b.pos.x,b.pos.z);
 if(P.hp<50&&P.soro>0)I.p.curar=true;J.passoJogo(.016)}I.h={};I.p={};I.y=0;return [+(window.T||0).toFixed(1),Math.round(b.hp),Math.round(P.hp),P.soro,b.vivo,b.est]}}"""
if __name__=='__main__':
  Q=int(sys.argv[1]) if len(sys.argv)>1 else 0
  with abre(960,540,Q) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); prep(g); g.evaluate(BOT); g.evaluate(SAL); ev=g.evaluate; ev("()=>{J.I.fonte='controle';J.P.hpM=J.P.hp=160;J.P.soro=5}"); print(entra(g,'salina'))
    ev("()=>{J.DENTRO.st.ab={p1:1,p2:1,boss:1};J.poePlayer(0,.42,-21,Math.PI);go(10);vai(0,-25)}")
    for k in range(5): ev("go(55)"); foto(g,f'c_c{k}')
    ev("()=>{let n=0;while(J.G.cena&&n++<900)go(1)}"); ev(LUTA)
    for i in range(70):
        r=ev("luta(130)"); 
        if Q: foto(g,f'c_{i}')
        if not r[4] or r[2]<=0: break
    print(r,i); print(ev("LG")); ev("go(520)"); print(ev("[J.DENTRO.st.fim,J.P.hp,J.G.cena,J.P.s]")); foto(g,'c_fim'); print(ev("[vai(0,-39.2),usa('baú'),J.BL.tem,(go(300),vai(4,-41)),vai(0,-51.4),(go(4),J.prompt&&J.prompt.t)]")); print(er)
