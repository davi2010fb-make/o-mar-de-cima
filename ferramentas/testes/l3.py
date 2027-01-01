from camp import *
import sys
with abre(960,540,1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); g.on('console',lambda m:m.type=='error' and er.append(m.text[:500])); ev=g.evaluate; prep(g); ev(BOT); ev(DUELO)
    ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;J.P.hp=J.P.hpM=100;Object.assign(J.F('tona'),{on:1,barco:1,viu:1,torre:1,no_jardim:1,no_boias:1,no_estrelas:1,b:[188,-250,0]});window.fala=()=>{let k=0;while(J.UI.aberta==='fala'&&k++<60)J.UI.fprox();go(5)};const f=J.passoJogo;window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){if(J.UI.aberta==='pausa')J.UI.zera();f(dt);for(const k in J.I.p)J.I.p[k]=false}};window.usa=()=>{go(3);const t=J.prompt&&J.prompt.t;J.prompt&&J.prompt.f();go(3);return t}}")
    P=lambda n,s:print(n,'|',ev(s),flush=True)
    print(entra(g,'tona')); ev("go(30)"); P('porta',"(J.P.est='chao',J.poePlayer(188,.5,-262.5,3.14),go(10),usa())"); g.wait_for_timeout(4000); ev("go(40)"); P('torre',"[J.DENTRO&&J.DENTRO.id,J.P.pos.toArray()]"); foto(g,'u_00')
    if ev("!J.DENTRO||J.DENTRO.id!=='ventos'"): print(er); sys.exit()
    P('até o sopro',"vai(0,12)"); foto(g,'u_01')
    P('sopro',"(()=>{const S=J.DENTRO.coisas.find(c=>c.zona&&c.ativo),W=[[[-3.6,5.7]],[[-1,4],[3.4,-1.9]],[[.3,-4],[-3.6,-9.8]],[[-.6,-12],[3.2,-17.4]],[[.2,-19],[0,-31]]];const R=[];for(const L of W){let w=0;while(!S.ativo()&&w++<400)go(1);w=0;while(S.ativo()&&w++<400)go(1);let u;for(const [x,z] of L)u=vai(x,z,{m:220});R.push(u[u.length-1]+' '+J.P.pos.z.toFixed(1))}return [R,J.DENTRO.sala.id]})()"); foto(g,'u_02')
    print('pandorgas',ev("(()=>{let n=0;const t=()=>J.inimigos.filter(e=>e.vivo&&e.pos.x>16);J.P.hp=J.P.hpM;const r=duelo(t,1,2500);t().forEach(e=>{e.fere(300,0,1,{});e.vivo&&e.morre()});go(60);return [r,J.DENTRO.st.mt]})()"))
    P('baú',"(vai(26,-48),usa())"); ev("go(120)"); P('tem',"J.BL.tem"); 
    ev("()=>{window.sopra=()=>{let i=0;J.I.y=0;while(i++<220){J.I.p={};J.I.h={};if(J.P.est==='chao'&&i<4)J.I.p.pular=true;else if(J.P.est==='ar'&&J.P.vel.y<2&&J.P.pulos<3)J.I.p.pular=true;J.passoJogo(.016);if(i>20&&J.P.est==='chao')break}J.I.p={};go(50)}}")
    P('terceiro pulo',"(()=>{let mx=0,t=0;for(;t<12&&J.P.pos.y<5;t++){vai(31.4,-43.6);let i=0;J.cam.yaw=Math.atan2(31.8-J.P.pos.x,-48-J.P.pos.z);J.P.hp=J.P.hpM;while(i++<200){J.I.p={};J.I.h={pular:true};J.I.y=J.P.pos.y>3.4?1:0;if(J.P.est==='chao'&&i<4)J.I.p.pular=true;else if(J.P.est==='ar'&&J.P.vel.y<1&&J.P.pulos<3)J.I.p.pular=true;J.passoJogo(.016);mx=Math.max(mx,J.P.pos.y);if(i>20&&J.P.est==='chao')break}J.I.h={};J.I.y=0;go(70)}const y=J.P.pos.y;sopra();return [t,mx,y,J.DENTRO.st.ab.cLes]})()"); foto(g,'u_03')

    P('sai',"[vai(28,-44),vai(20,-42.5),vai(0,-42.5),vai(-12,-42.5),vai(-19.5,-42.5),J.DENTRO.sala.id]"); ev("J.inimigos.filter(e=>e.vivo&&e.pos.x<-16).forEach(e=>{e.fere(300,0,1,{});e.vivo&&e.morre()})"); foto(g,'u_04')
    P('quatro',"(()=>{const Q=[[-19.6,-41],[-25,-37],[-32,-41.5],[-27,-48]];const R=[];for(const [x,z] of Q){vai(x,z);sopra();R.push(J.DENTRO.st.fl.qv)}return [R,J.DENTRO.st.ab.cOes]})()"); ev("go(150)"); P('porta',"[J.DENTRO.st.ab.gCat,vai(-20,-42.5),vai(0,-42.5),vai(0,-54),vai(0,-58),vai(0,-63)]"); ev("go(120)"); foto(g,'u_05'); ev("go(150)"); foto(g,'u_06'); ev("()=>{let n=0;while(J.G.cena&&n++<900)go(1)}"); P('chefe',"[J.G.chefe&&J.G.chefe.n,J.DENTRO.boss&&J.DENTRO.boss.hp]")
    ev("""()=>{window.T=0;window.DN=0;window.FR={};window.lutaG=m=>{const P=J.P,I=J.I,b=J.DENTRO.boss;let an=P.hp;for(let i=0;i<m&&b.vivo&&P.hp>0;i++){T+=.016;I.h={};I.p={};I.x=I.y=0;const dx=b.pos.x-P.pos.x,dz=b.pos.z-P.pos.z,d=Math.hypot(dx,dz);const ir=(x,z,c)=>{J.cam.yaw=Math.atan2(x-P.pos.x,z-P.pos.z);const q=Math.hypot(x-P.pos.x,z-P.pos.z);I.y=q>.3?1:0;I.h.correr=!!c;return q};
      if(b.preso>.3){const bx=b.pos.x-Math.sin(b.yaw)*3,bz=b.pos.z-Math.cos(b.yaw)*3,q=Math.hypot(bx-P.pos.x,bz-P.pos.z);if(q>1.1&&!b.costas()){const a=Math.atan2(P.pos.x-b.pos.x,P.pos.z-b.pos.z)+.7;ir(b.pos.x+Math.sin(a)*4,b.pos.z+Math.cos(a)*4,1)}else if(d>3.1)ir(b.pos.x,b.pos.z,1);else{J.cam.yaw=Math.atan2(dx,dz);I.y=.1;if(!P.atk)I.p.atacar=true}}
      else{const C=J.DENTRO.coisas.filter(c=>c.cata&&c.tempo).sort((a,c)=>Math.hypot(a.x-P.pos.x,a.z-P.pos.z)-Math.hypot(c.x-P.pos.x,c.z-P.pos.z))[0];if(P.est==='ar'){if(P.vel.y<1&&P.pulos<3)I.p.pular=true}else if((b.est==='bica'&&b.te>b.tp*.7&&b.te<b.tp+.3||b.est==='asas'&&b.te>b.tp*.9&&b.te<b.tp+.3)&&!P.rol&&d<11){ir(b.pos.x,b.pos.z);I.y=0;I.x=1;I.p.rolar=true}else if(b.est==='canto'&&b.te>b.tp+(d/12)-.15&&b.te<b.tp+d/12+.1)I.p.pular=true;else if(P.hp<50&&P.soro>0&&d>6&&!P.cura)I.p.cura=true;else if(Math.hypot(C.x-P.pos.x,C.z-P.pos.z)>3)ir(C.x,C.z,1);else if(!P.cura)I.p.pular=true}
      J.passoJogo(.016);if(P.hp<an-1){DN+=an-P.hp;const k=b.est;FR[k]=(FR[k]||0)+Math.round(an-P.hp)}an=P.hp}I.h={};I.p={};I.x=I.y=0;return [T.toFixed(0),Math.round(b.hp),Math.round(P.hp),P.soro,b.vivo,b.est,Math.round(DN),FR]}}""")
    for t in range(5):
        ev("J.P.hp=J.P.hpM,J.P.soro=3,T=0,DN=0")
        for k in range(40):
            r=ev("lutaG(300)")
            if t==0 and k in(1,3,6): foto(g,f'u_1{k}')
            if not r[4] or r[2]<=0: break
        print('luta',r,flush=True)
        if not r[4]: break
        g.wait_for_timeout(2500); ev("()=>{go(200);J.renasceDentro();J.P.est='chao';go(40);vai(0,-63);let n=0;go(30);while(J.G.cena&&n++<900)go(1)}")
    ev("go(420)"); P('fim',"[J.DENTRO.st.fim,J.F('ventos'),J.P.prM]"); P('baú',"(vai(0,-81.6),usa())"); ev("go(120)"); P('sair',"(vai(2.4,-84),vai(0,-88.4),usa())"); g.wait_for_timeout(5000); ev("go(60)"); P('fora',"[J.DENTRO&&J.DENTRO.id,J.P.pos.toArray(),J.P.est]"); foto(g,'u_20')
    P('Ofélia',"(J.poePlayer(19.6,.43,287,3.14),go(5),usa(),fala(),[J.F('tona').fim,J.BL.tem,J.P.soroM])"); print(er[:6])
import subprocess; subprocess.run("montage u_*.jpg -tile 3x -geometry 640x360+2+2 f.jpg",shell=True)
