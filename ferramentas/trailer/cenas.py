import sys,os,time; sys.path.insert(0,'/home/claude/teste')
from camp import *; from d2 import SAL; from f2 import RZ
FPS=24
LIB="""()=>{J.I.fonte='teclado';const st=document.createElement('style');st.textContent='body *{visibility:hidden!important}canvas.tela{visibility:visible!important}';document.head.append(st);J.canvas.classList.add('tela');
 const V=(x,y,z)=>new J.V3(x,y,z);window.lp=(a,b,k)=>a+(b-a)*k;window.sm=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
 window.ol=(px,py,pz,ax,ay,az,fov=45,rol=0)=>{const c=J.camera;c.up.set(Math.sin(rol),Math.cos(rol),0);c.position.set(px,py,pz);c.lookAt(ax,ay,az);if(c.fov!==fov){c.fov=fov;c.updateProjectionMatrix()}c.updateMatrixWorld()};
 window.S=null;window.cru=()=>{if(J.UI.aberta&&!['fala'].includes(J.UI.aberta))J.UI.zera();J.P.hp=J.P.hpM;J.P.soro=J.P.soroM;J.P.ar=100;J.P.dano=0;J.P.pr=3};
 window.qd=(dt=1/24)=>{for(let i=0;i<2;i++){if(S.ctl)S.ctl(S.t);if(!S.cena)cru();J.passoJogo(dt/2);for(const k in J.I.p)J.I.p[k]=false;S.t+=dt/2}if(S.cam){S.cam(Math.min(1,S.t/S.d),S.t);if(!J.DENTRO)J.atualizaVeg(J.camera,true)}else if(S.zoom){J.camera.translateZ(-S.zoom);J.camera.updateMatrixWorld()}};
 window.ini=(d,o)=>{J.I.h={};J.I.p={};J.I.x=J.I.y=0;S=Object.assign({t:0,d},o);S.pre&&S.pre();for(let i=0;i<(S.aq??24);i++){if(S.ctl&&S.aqc)S.ctl(-1);if(!S.cena)cru();J.passoJogo(1/48);if(S.cam){S.cam(0,0);if(!J.DENTRO)J.atualizaVeg(J.camera,true)}}S.t=0};
 window.hora=h=>{J.T.hora=h;J.G.horaFixa=h;J.T.prox=9999;J.T.chuva=J.T.alvo=0};
 window.mar=(x,y,z,a)=>{J.P.est='mar';J.P.s=1;J.P.rio=null;J.P.pos.set(x,J.MAR+y,z);J.P.vel.set(0,0,0);J.P.yaw=a;J.cam.yaw=a;J.cam.pitch=0;J.cam.alvo.copy(J.P.pos)};
 window.chao=(x,z,a)=>{J.poePlayer(x,J.H(x,z)+.02,z,a)};window.longe=()=>{J.P.est='chao';chao(-6,470,3)};
 Object.assign(J.F('mar'),{feira:1,feira3:1,jaRio:1,jaLume:1,e1:1,v1:1});J.P.anc=[];J.lembra().caique=1;J.G.semSalvar=1}"""
# nome: (duração s, entrada em interior, js de ini)
C={}
C['ceu']=(5.1,None,"{aq:40,pre(){hora(7.2);longe();J.P.est='chao';chao(70,330,0)},cam(k){ol(lp(96,58,k),lp(104,92,k),lp(452,410,k),lp(-10,-30,k),lp(96,74,k),lp(210,210,k),46)}}")
C['vila']=(5.8,None,"{aq:60,pre(){hora(18.55);chao(-40,420,0)},cam(k){ol(lp(31,15,k),J.H(0,370)+lp(4.2,6.6,k),lp(411,401,k),lp(-2,-5,k),J.H(0,350)+lp(8.2,9.6,k),lp(350,344,k),42)}}")
C['corrente']=(3.9,None,"{aq:50,pre(){hora(9.2);chao(349,66,0)},cam(k){const a=J.ancObj[1];ol(a.x-lp(17,13,k),a.y+lp(2.2,7,k),a.z+lp(19,15,k),a.x,a.y+lp(14,40,sm(k)),a.z,58)}}")
C['iuna']=(3.9,None,"{aq:60,pre(){hora(17.2);chao(12,438,2.6)},cam(k){const P=J.P.pos,a=2.6+lp(.52,.3,k),d=lp(1.75,1.25,k);ol(P.x+Math.sin(a)*d,P.y+lp(1.5,1.56,k),P.z+Math.cos(a)*d,P.x+Math.sin(2.6+1.57)*.12,P.y+1.6,P.z+Math.cos(2.6+1.57)*.12,30)}}")
C['vira']=(2.6,None,"{pre(){hora(16.6);chao(120,120,2.4);J.G.semVirar=false},ctl(t){if(t>.12&&!this.v){this.v=1;J.P.pr=3;J.viraGravidade()}},cam(k,t){const P=J.P.pos,g=J.H(125,124);this.c=this.c===undefined||t===0?P.y+1:lp(this.c,P.y+1,.42);ol(120+lp(3.6,5.2,k),Math.max(g+.6,this.c+lp(-.5,-3.2,sm(k))),120+lp(3.4,4.6,k),P.x,this.c+.1,P.z,52,lp(.05,-.4,sm(k)))}}")
C['corre']=(2.6,None,"{aq:50,aqc:1,pre(){hora(17.2);chao(12,436,2.6)},ctl(t){J.cam.yaw=2.6;J.I.y=1;J.I.h.correr=true},cam(k){const P=J.P.pos,a=2.6+lp(.35,.85,k),d=lp(3.8,3.2,k);ol(P.x+Math.sin(a)*d,P.y+lp(.45,.8,k),P.z+Math.cos(a)*d,P.x,P.y+1.05,P.z,48)}}")
C['sobe']=(2.6,None,"{aq:8,pre(){hora(8.4);chao(30,330,0);J.P.pos.y=72;J.P.est='ar';J.P.semCor=0;J.P.vel.y=20;J.P.yaw=.6;J.cam.alvo.copy(J.P.pos)},ctl(){J.I.h.pular=true},cam(k){const P=J.P.pos;ol(30+lp(3.4,5,k),P.y+lp(-3,-3.6,k),330+lp(3.6,5,k),30,P.y+1.4,330,58,lp(-.1,.12,k))}}")
C['rio']=(2.6,None,"{aq:46,pre(){hora(10);mar(-10,15.5,290,-1.6);J.MC.cdR=0;J.MC.rx=null},cam(k){const r=J.P.rio,P=J.P.pos;if(!r)return ol(P.x-7,P.y+1,P.z+3,P.x,P.y,P.z,58);const v=J.P.vel.clone().normalize();ol(P.x+v.x*lp(4.6,2.9,k)-v.z*1.1,P.y+lp(-.8,.9,k),P.z+v.z*lp(4.6,2.9,k)+v.x*1.1,P.x,P.y+.5,P.z,62,lp(-.2,.14,k))}}")
C['feira']=(2.6,None,"{aq:60,pre(){hora(23.4);mar(24,13.4,270,0)},cam(k){const a=lp(.5,.95,k),d=lp(34,27,k);ol(18+Math.cos(a)*d,J.MAR+lp(19,15,k),282+Math.sin(a)*d,18,J.MAR+15,282,44)}}")
C['luta1']=(1.35,None,"{pre(){hora(17);chao(-30,310,1.2);J.inimigos.length=0;this.e=J.novoInimigo('afogado',-28.2,310.7,{est:'alerta'});J.P.yaw=1.2;J.cam.yaw=1.2},aq:14,ctl(t){const e=this.e,P=J.P.pos;J.cam.yaw=Math.atan2(e.pos.x-P.x,e.pos.z-P.z);e.hp=Math.max(e.hp,40);if(t>=0&&!J.P.atk)J.I.p.atacar=true;else if(t>.15&&(t*10|0)%2)J.I.p.atacar=true},cam(k){const P=J.P.pos,e=this.e.pos,mx=(P.x+e.x)/2,mz=(P.z+e.z)/2;ol(mx+lp(-1.2,-.3,k)+.4,P.y+.75,mz+lp(3.2,2.8,k),mx,P.y+1.05,mz,46,-.07)}}")
C['luta2']=(1.35,None,"{pre(){hora(17);chao(-30,310,1.2);J.inimigos.length=0;this.e=J.novoInimigo('capitao',-26.8,311.4,{est:'alerta'});J.cam.yaw=1.2;J.P.yaw=1.2},aq:20,ctl(t){const e=this.e,P=J.P.pos;J.cam.yaw=Math.atan2(e.pos.x-P.x,e.pos.z-P.z);if(t>=0&&!this.a){this.a=1;J.ataca(J.GOLPES[3])}if(t>.55&&!J.P.atk)J.I.p.atacar=true},cam(k){const P=J.P.pos,e=this.e.pos,a=Math.atan2(e.x-P.x,e.z-P.z);ol(P.x-Math.sin(a+.55)*2.9,P.y+lp(.5,.8,k),P.z-Math.cos(a+.55)*2.9,e.x,e.y+1.35,e.z,50,.08)}}")
C['vortice']=(1.35,None,"{aq:40,pre(){hora(10);mar(330,31,72,0);J.cam.pitch=-1.2},ctl(){J.P.pos.y-=.06},cam(k){const y=J.P.pos.y;ol(330+lp(5,3,k),y+lp(9,7,k),72+lp(7,4,k),330,y-7,72,62,lp(-.3,.35,k))}}")
C['casco']=(2.6,None,"{pre(){hora(17.6);J.P.etapa=1;J.P.anc=[];J.F('pulmao').fim=1;const a=J.ancObj[0];a.ok=false;a.luta=0;a.vis();chao(a.x+22,a.z+4,-1.57);for(let i=0;i<30;i++){cru();J.passoJogo(1/48)}this.b=a.mon&&a.mon[0];J.cam.yaw=-1.57},aq:40,aqc:1,ctl(t){const b=this.b,P=J.P.pos;if(!b)return;b.pos.x=P.x-7.2;b.pos.z=P.z+1.4;J.P.inv=9;if(t<0)b.cd=3;else b.cd=Math.min(b.cd,0);J.P.yaw=J.cam.yaw=Math.atan2(b.pos.x-P.x,b.pos.z-P.z)},cam(k){const P=J.P.pos,b=this.b?this.b.pos:P,a=Math.atan2(b.x-P.x,b.z-P.z);ol(P.x-Math.sin(a+.5)*lp(2.9,3.7,k),P.y+lp(.35,.6,k),P.z-Math.cos(a+.5)*lp(2.9,3.7,k),lp(P.x,b.x,.8),b.y+lp(3.3,2.9,k),lp(P.z,b.z,.8),58,-.06)}}")
C['moreia']=(1.35,('vig',"J.DENTRO.st.mare=0;J.poePlayer(0,8.02,-71,Math.PI)"),"{cena:1,aq:190,zoom:9}")
C['cidade']=(1.35,('salina',"J.DENTRO.st.ab={p1:1,p2:1,boss:1};J.poePlayer(0,.42,-25,Math.PI)"),"{cena:1,aq:70}")
C['cepa']=(1.35,('raizes',"J.DENTRO.st.ab={w0:1,ofi:1,p1:1,p2:1,e2:1,boss:1};J.poePlayer(0,.02,-26,Math.PI)"),"{cena:1,aq:62}")
C['engasgo']=(1.35,('pul',"J.DENTRO.st.ab={tab:1};J.poePlayer(0,4.02,-27,Math.PI)"),"{cena:1,aq:50}")
C['sombrio']=(1.35,None,"{aq:30,pre(){hora(23.2);mar(50,15,-284,0);J.F('mar').lz=0;J.F('mar').e3=0;J.SB.est='caca';J.SB.t=0;J.SB.p.set(50,J.MAR+14,-306)},ctl(t){J.P.pos.set(50,J.MAR+15,-284);J.P.vel.set(0,0,0);if(t<0){J.SB.p.set(50,J.MAR+14.5,-302);J.SB.v.set(0,0,9)}else{J.SB.est='bote';J.SB.t=Math.min(J.SB.t,.2);J.P.inv=9;J.SB.v.set(0,0,11)}},cam(k){ol(50.9+lp(.6,.2,k),J.MAR+lp(15.8,15.3,k),-280.6,50,J.MAR+15.1,-300,58)}}")
C_M0="{cena:1,aq:2,pre(){J.P.etapa=2;J.P.anc=[0,1,2];J.ancObj.forEach(a=>{a.ok=true;a.luta=0;a.vis()});J.inimigos.length=0;J.G.chefe=null;J.F('mar').conf=1;chao(0,16,Math.PI);J.cenaMare()}}"
C['mare']=(2.6,None,C_M0.replace('aq:2','aq:185'))
C['mluta']=(1.35,None,"{aqc:1,pre(){let n=0;while(J.G.cena&&n++<4000)J.passoJogo(.02);this.m=J.mare;hora(18.6);chao(0,2,Math.PI)},aq:100,ctl(t){const m=this.m,P=J.P.pos;if(!m)return;m.cd=Math.min(m.cd,.1);J.cam.yaw=Math.atan2(m.pos.x-P.x,m.pos.z-P.z);J.P.yaw=J.cam.yaw;J.P.inv=9;if(1&&!J.P.atk&&J.P.pos.distanceTo(m.pos)<4)J.I.p.atacar=true;else if(1)J.I.y=1,J.I.h.correr=true},cam(k){const P=J.P.pos,m=this.m.pos,a=Math.atan2(m.x-P.x,m.z-P.z);ol(P.x-Math.sin(a+.5)*4.2,P.y+.7,P.z-Math.cos(a+.5)*4.2,m.x,m.y+2.6,m.z,56,.06)}}")
C['mluta2']=(.7,None,C['mluta'][2].replace('aq:100','aq:215'))
C['quebra']=(1.35,None,"{cena:1,aq:122,pre(){hora(17.8);J.P.etapa=1;J.P.anc=[];const a=J.ancObj[1];a.ok=false;a.cai=0;a.mon=[];a.vis();J.inimigos.length=0;chao(a.x+10,a.z+8,0);a.vence()}}")
C['bosque']=(1.35,None,"{aq:40,aqc:1,pre(){hora(9.5);mar(-262,13,186,-2.3)},ctl(){J.cam.yaw=-2.3;J.cam.pitch=0;J.I.y=1},cam(k){const P=J.P.pos,a=-2.3+lp(.8,1.1,k);ol(P.x+Math.sin(a)*2.9,P.y+lp(-.4,.6,k),P.z+Math.cos(a)*2.9,P.x,P.y+.4,P.z,56)}}")
C['rei']=(1.35,None,"{cena:1,aq:135,pre(){hora(22);J.P.etapa=1;const o=J.PESQ[1];chao(o.x+1.6,o.z,-1.57);J.chamaRei(o)}}")
C['casco2']=(.7,None,C['casco'][2].replace('aq:40','aq:78').replace('if(t<0)b.cd=3;else b.cd','b.cd').replace('a+.5)*lp(2.9,3.7,k)','a-.6)*lp(3.2,3.0,k)'))
C['luta3']=(.7,None,C['luta2'][2].replace("a+.55)*2.9","a-.75)*2.3").replace('a+.55)*2.9','a-.75)*2.3').replace('J.GOLPES[3]','J.GOLPES[2]').replace('hora(17)','hora(20.4)').replace('P.y+lp(.5,.8,k)','P.y+lp(1,1.2,k)'))
C['olho']=(.7,None,"{aq:60,pre(){hora(17.2);chao(12,438,2.6)},cam(k){const h=J.corpo().j.cabeca.getWorldPosition(new J.V3()),a=2.6+.3,d=lp(.66,.54,k);ol(h.x+Math.sin(a)*d,h.y+.07,h.z+Math.cos(a)*d,h.x,h.y+.075,h.z,24)}}")
C['fundo']=(6.3,None,"{aq:40,pre(){hora(6.4);longe()},cam(k){ol(lp(40,20,k),82,lp(300,285,k),lp(-10,-20,k),lp(128,124,k),lp(180,170,k),50)}}")
def prepara(g,n):
    d,i,js=C[n]; ev=g.evaluate
    ev("()=>{J.agLimpa&&J.agLimpa();if(J.G.cena&&!J.DENTRO){let n=0;while(J.G.cena&&n++<5000)J.passoJogo(.05)}if(J.P.s<0)J.P.s=1}")
    if ev("!!J.DENTRO"): ev("J.saiDe()"); g.wait_for_timeout(1500)
    if i: entra(g,i[0]); ev("()=>{"+i[1]+"}")
    ev(f"ini({d},{js})"); return d
def sobe(g): prep(g); g.evaluate(BOT); g.evaluate(LIB)
