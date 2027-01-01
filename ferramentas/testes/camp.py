import sys
from r1 import *; from bot import BOT
DUELO="""()=>{window.RS=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(7);window.duelo=(alvos,chance,m=15000)=>{const P=J.P,I=J.I;let t=0,u=new Map(),dano=0,ant=P.hp,fer={};const viv=()=>alvos().filter(e=>e.vivo);I.fonte='controle';
 for(;t<m&&viv().length&&P.hp>0;t++){const V=viv().sort((a,b)=>a.pos.distanceTo(P.pos)-b.pos.distanceTo(P.pos)),e=V[0],dx=e.pos.x-P.pos.x,dz=e.pos.z-P.pos.z,d=Math.hypot(dx,dz);I.h={};I.p={};I.x=0;I.y=0;J.cam.yaw=Math.atan2(dx,dz);J.cam.pitch=0;
  let fuga=0;for(const q of V){const k=q.est+'|'+q.gol;if(u.get(q)?.k!==k)u.set(q,{k,r:RS()<chance});if(u.get(q).r&&(q.est==='prep'&&q.te>(q.tp||.5)*.72||q.est==='golpe'&&q.te<.1)&&q.pos.distanceTo(P.pos)<9)fuga=1}
  if(J.G.chefe?.L[0]?.arena||1){const c=window.CC;if(c&&J.hyp(P.pos.x-c.x,P.pos.z-c.z)>20)u.longe=1;else u.longe=0}
  if(P.est==='mar'||P.est==='morta'){}
  if(e.t==='casco'&&e.est==='quebrado'&&d<8&&P.est==='chao'&&P.s===1){I.p.virar=true}
  else if(e.t==='casco'&&P.s===-1&&!P.tVira&&t%40===0)I.p.virar=true;
  else if(e.s!==P.s&&!P.tVira&&d<30&&P.est==='chao'&&t%120===0)I.p.virar=true;
  if(u.longe&&!fuga){const c=window.CC;J.cam.yaw=Math.atan2(c.x-P.pos.x,c.z-P.pos.z);I.y=1;I.h.correr=true}
  else if(fuga&&!P.rol){I.p.rolar=true;I.y=-.6;I.x=.8}
  else if(P.hp<P.hpM*.42&&P.soro>0&&d>3&&t%30===0)I.p.cura=true;
  else if(P.hp<P.hpM*.42&&P.soro>0&&!P.cura){I.y=-1;I.h.correr=true}
  else if(d>e.r+1.9){I.y=1;I.h.correr=d>7}else if(!P.atk&&P.est==='chao')I.p.atacar=true;
  J.passoJogo(.016);if(P.hp<ant-1){dano+=ant-P.hp;const k=e.t+':'+(e.gol||e.est);fer[k]=(fer[k]||0)+Math.round(ant-P.hp)}ant=P.hp}
 I.h={};I.p={};I.x=I.y=0;return {venceu:!viv().length,seg:+(t*.016).toFixed(0),hp:Math.round(P.hp),hpM:P.hpM,soro:P.soro,dano:Math.round(dano),fer}}}"""
if __name__=='__main__':
  CH=float(sys.argv[1]); 
  with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate
    prep(g); ev(BOT); ev(DUELO); ev("()=>{J.I.fonte='controle';['pulmao','vigilia','salina'].forEach(k=>J.F(k).fim=1);J.P.etapa=0;J.P.hp=J.P.hpM=100;J.VL&&(J.VL.prox=1e9);window.fala=()=>{let k=0;while(J.UI.aberta==='fala'&&k++<60)J.UI.fprox();go(5)}}")
    print('npcs',ev("J.npcs.map(n=>[n.n||n.nome,Math.round(n.x),Math.round(n.z)])"))
    r=ev("()=>{const n=J.npcs.find(n=>(n.n||n.nome||'').includes('Baltazar'));J.poePlayer(n.x+1.5,J.H(n.x+1.5,n.z+1.5),n.z+1.5,0);go(10);const t=J.prompt&&J.prompt.t;J.prompt&&J.prompt.f();fala();go(30);if(J.UI.aberta==='pausa')J.UI.zera();return [t,J.P.etapa]}"); print('Baltazar',r)
    for i in (0,1,2):
        T=[]
        for tent in range(4):
            ev(f"()=>{{const a=window.CC=J.ancObj[{i}],an=Math.atan2(-a.x,350-a.z),x=a.x+Math.sin(an)*24,z=a.z+Math.cos(an)*24;if(J.UI.aberta)J.UI.zera();J.P.hp=J.P.hpM;J.P.soro=J.P.soroM;J.poePlayer(x,J.H(x,z),z,an+Math.PI);go(40)}}")
            r=ev(f"duelo(()=>J.G.chefe?J.G.chefe.L:[],{CH})"); T.append([r[k] for k in ('venceu','seg','hp','hpM','soro','dano','fer')])
            if r['venceu']: break
            g.wait_for_timeout(3000); ev("()=>{go(500)}"); ev("()=>{J.reiniciaLuta();J.P.hp=J.P.hpM;J.P.est='chao'}")
        print('âncora',i,T); ev("()=>{let n=0;while((J.G.cena||n<200)&&n++<3000){go(1);if(J.UI.aberta==='fala')fala()}}"); print('  ',ev("[J.P.anc,J.P.etapa,J.UI.aberta,J.BL.tem]"))
        if ev("J.P.anc.length")<i+1: ev(f"()=>{{J.P.hp=100;J.P.est='chao';const a=J.ancObj[{i}];a.mon=a.mon||[];a.vence();go(900)}}")
    for tent in range(4):
        ev("()=>{if(J.UI.aberta)J.UI.zera();J.P.hp=J.P.hpM;J.P.soro=J.P.soroM;window.CC={x:0,z:-20};J.cenaMare();let n=0;while(J.G.cena&&n++<4000)go(1)}"); r=ev(f"(()=>{{const m=J.mare;return duelo(()=>m.est==='quebrado'&&m.te>=0&&m.hp<=1?[]:[m],{CH},20000)}})()"); print('Maré',r)
        if r['venceu']: break
        g.wait_for_timeout(3000); ev("()=>{go(300);J.reiniciaLuta();J.P.est='chao';J.P.s=1}")
    print(ev("(()=>{let n=0;while(J.UI.aberta!=='escolha'&&n++<6000)go(1);return [J.UI.aberta,J.P.etapa]})()"),er)
