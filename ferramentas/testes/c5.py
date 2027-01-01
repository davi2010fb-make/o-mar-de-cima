from c3 import *
import sys
Q=int(sys.argv[1]) if len(sys.argv)>1 else 0
with abre(960,540,Q) as g:
    prep(g); g.evaluate(BOT); g.evaluate(COR); print(entra(g,'pul')); ev=g.evaluate
    ev("()=>{J.I.fonte='controle';J.poeItem('veu',1,1);J.comecaMis('pulmao');const s=J.DENTRO.st;s.ab={no1:1,no2:1,gv:1};['gar','bro','alv','cav','vel','nov','ant'].forEach(i=>s.vis.push(i));J.P.hp=J.P.hpM=160;J.P.soro=5}")
    ev("(J.poePlayer(29,-6.98,-2,Math.PI),go(5),vai(29,-3.4),J.P.yaw=Math.PI,J.cam.yaw=Math.PI,go(2),J.ataca(J.GOLPES[3]),go(60),0)"); print('tab',ev("[J.DENTRO.st.ab,vai(29,-7),vai(27.4,-9.2),usa('baú'),J.BL.tem.slice(-3)]"))
    ev("(J.poePlayer(0,4.02,-23,Math.PI),go(10),0)"); print(ev("vai(0,-27)"),ev("[J.G.cena,!!J.DENTRO.boss]"))
    for k in range(5): ev("go(55)"); foto(g,f'b_c{k}')
    ev("()=>{let n=0;while(J.G.cena&&n++<900)go(1)}"); print(ev("[J.G.cena,J.G.chefe&&J.G.chefe.n]"))
    r=ev("""()=>{window.luta=(m)=>{const P=J.P,I=J.I,b=J.DENTRO.boss,L=window.LG??=[];let u='';for(let i=0;i<m&&b.vivo&&P.hp>0;i++){window.T=(window.T||0)+.016;const dx=b.pos.x-P.pos.x,dz=b.pos.z-P.pos.z,d=Math.hypot(dx,dz);I.h={};I.p={};I.x=0;I.y=0;if(b.est!==u){u=b.est;L.push([+T.toFixed(1),u,Math.round(b.hp),Math.round(P.hp),b.fz])}
      const chao=b.T.filter(t=>t.est==='chao'),mira=b.T.filter(t=>t.est==='mira'),va=b.T.some(t=>t.est==='varre'),R=J.DENTRO.resp.filter(r=>/^R/.test(r.id));const ir=(x,z,f=1)=>{const ex=x-P.pos.x,ez=z-P.pos.z;J.cam.yaw=Math.atan2(ex,ez);I.y=Math.min(1,Math.hypot(ex,ez)*f)};
      if(b.est==='puxa'){const r=R.sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];ir(r.x,r.z);I.h.correr=true}
      else if(b.est==='tosse'){if(P.est==='ar'&&P.pos.y>5.6){ir(b.pos.x,b.pos.z);if(P.vel.y<0)I.h.pular=true;if(d<2){I.h.pular=false;I.p.forte=true}}else if(P.est==='ar'&&P.pos.y>1){const r=R.sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];ir(r.x,r.z)}else{const r=R.sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];ir(r.x,r.z);I.h.correr=Math.hypot(r.x-P.pos.x,r.z-P.pos.z)>2}}
      else if(b.est==='quebrado'){ir(b.pos.x,b.pos.z);if(d<4){I.y=.2;if(!P.atk)I.p.atacar=true}}
      else if(mira.some(t=>t.t>t.td-.42)&&!P.rol&&P.est==='chao'){ir(b.pos.x,b.pos.z);I.y=0;I.x=1;I.p.rolar=true}
      else if(va&&P.est==='chao'){const t=b.T.find(t=>t.est==='varre');const pa=Math.atan2(-dx,-dz),dd=Math.atan2(Math.sin(pa-t.a),Math.cos(pa-t.a));if(Math.abs(dd)<.8)I.p.pular=true}
      else if(chao.length){const t=chao[0],q=Math.max(5,Math.min(11,d)),x=b.pos.x+Math.sin(t.a)*q,z=b.pos.z+Math.cos(t.a)*q;ir(x,z);if(Math.hypot(x-P.pos.x,z-P.pos.z)<2.4){I.y=.3;if(!P.atk)I.p.atacar=true}}
      else if(d>9)ir(b.pos.x,b.pos.z);else if(d<6){ir(b.pos.x,b.pos.z);I.y=-1}
      if(P.hp<50&&P.soro>0){I.p.curar=true}
      J.passoJogo(.016)}I.h={};I.p={};I.x=I.y=0;return [+T.toFixed(1),Math.round(b.hp),Math.round(P.hp),P.soro,b.vivo,b.est]};return luta(1200)}"""); print(r); foto(g,'b_1')
    for i in range(2,40):
        r=ev("luta(260)"); print(r); foto(g,f'b_{i}')
        if not r[4] or r[2]<=0: break
    print(ev("LG"))
    ev("go(500)"); print(ev("[J.DENTRO.st.fim,J.P.hp,J.G.cena,J.F('pulmao')]")); foto(g,'b_fim'); ev("vai(0,-38.6)"); foto(g,'b_bau'); print(ev("usa('baú')")); ev("go(300)"); print(ev("[J.BL.tem,vai(4,-41),vai(0,-49.6),(go(4),J.prompt&&J.prompt.t)]"))
