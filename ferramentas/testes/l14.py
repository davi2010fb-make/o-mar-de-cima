from camp import *
import subprocess,sys
with abre(960,540,int(sys.argv[1]) if len(sys.argv)>1 else 1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT); n=[0]
    ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;const t=J.F('tona');t.on=t.barco=t.viu=1;J.F('ventos').fim=1;window.fala=()=>{let k=0;while(J.UI.aberta==='fala'&&k++<60)J.UI.fprox();go(3)};const f=J.passoJogo;window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){if(J.UI.aberta==='pausa')J.UI.zera();f(dt);for(const k in J.I.p)J.I.p[k]=false}};document.querySelector('#faixa').style.display='none';J.P.est='mar';J.P.pos.set(0,J.MAR+41.9,100);J.P.ar=100;J.emerge()}")
    for i in range(20): g.wait_for_timeout(120); ev("go(3)")
    P=lambda n,s:print(n,'|',str(ev(s))[:500],flush=True)
    def f(nome): foto(g,f't_{n[0]:02d}'); n[0]+=1
    ev("()=>{J.G.horaFixa=10;J.T.hora=10;J.poePlayer(18,.43,284,0);J.cam.yaw=.3;J.cam.pitch=.18;go(30)}"); f('porto'); 
    ev("()=>{const n=J.npcs.find(n=>n.rt);J.NAV.x=n.x+16;J.NAV.z=n.z+6;J.NAV.yaw=-2;J.sobeBarco();go(10)}")
    P('marujo',"(()=>{const n=J.npcs.find(n=>n.rt);let k=0;for(;k<900;k++){const a=Math.atan2(n.x-J.NAV.x,n.z-J.NAV.z),e=Math.atan2(Math.sin(a-J.NAV.yaw),Math.cos(a-J.NAV.yaw));const d=Math.hypot(n.x-J.NAV.x,n.z-J.NAV.z);J.I.y=d>8?1:-1;J.I.x=-Math.max(-1,Math.min(1,e*2));go(1);if(J.prompt&&J.prompt.t==='Conversar')break}J.I.x=J.I.y=0;return [k,J.prompt&&J.prompt.t,n.n]})()"); ev("go(30)"); f('marujo'); ev("()=>{J.prompt&&J.prompt.f();go(20)}"); f('fala'); ev("fala()")
    ev("()=>{J.NAV.x=60;J.NAV.z=250;J.NAV.yaw=2.6;J.cam.yaw=1.9;J.I.y=1;for(let i=0;i<1500;i++){go(1);J.cam.yaw=J.NAV.yaw-.9;if(J.VT.F.filter(o=>o.w&&o.t>.45&&o.t<.9).length>2)break}}"); P('peixes',"[J.VT.F.map(o=>+o.t.toFixed(1)),J.NAV.v]"); f('peixes'); P('pulos',"(go(3000),J.conta('px_nuvem'))")
    ev("()=>{J.I.y=0;J.G.horaFixa=22;J.T.hora=22;J.NAV.x=40;J.NAV.z=262;J.NAV.yaw=1.9;J.NAV.v=0;go(120)}"); P('luz',"[J.BG.al,J.BG.x,J.BG.z,J.BG.on,J.F('guia')]")
    R=ev("""alvo=>{const N=J.NAV,B=J.BG,I=J.I;let t=0,som=0,c=0;for(;t<16000&&J.F('guia').k!==1;t++){if(J.UI.aberta==='fala')fala();const d=Math.hypot(B.x-N.x,B.z-N.z),a=Math.atan2(B.x-N.x,B.z-N.z),e=Math.atan2(Math.sin(a-N.yaw),Math.cos(a-N.yaw));if(B.some){som+=c?0:1;c=1}else c=0;I.y=d>alvo?1:d<alvo-9?-1:0;I.x=-Math.max(-1,Math.min(1,e*2));go(1);if(t===700)window.ft=1}I.x=I.y=0;return [+(t*.016).toFixed(1),'sumiu',som,J.F('guia'),B.i]}""",36); print('segue',R)
    ev("()=>{let n=0;const N=J.NAV;while(n++<4000){const dx=J.fimBG[0]-N.x,dz=J.fimBG[1]-N.z;if(Math.hypot(dx,dz)<7)break;const a=Math.atan2(dx,dz),e=Math.atan2(Math.sin(a-N.yaw),Math.cos(a-N.yaw));J.I.y=1;J.I.x=-Math.max(-1,Math.min(1,e*2));go(1)}J.I.x=J.I.y=0;go(3)}"); P('no barco',"[J.prompt&&J.prompt.t,J.NAV.x,J.NAV.z]"); ev("go(20)"); f('vazio'); ev("()=>{J.prompt&&J.prompt.f();fala();go(30)}"); P('fim',"[J.F('guia'),J.BL.tem.slice(-2)]")
    # foto da luz
    ev("()=>{const q=J.F('guia');q.fim=0;q.k=0;J.BG.some=0;J.BG.i=2;J.BG.x=150;J.BG.z=96;J.BG.on=1;J.NAV.x=163;J.NAV.z=124;J.NAV.yaw=3.5;J.cam.yaw=3.5;J.cam.pitch=.02;go(160);J.cam.yaw=Math.atan2(J.BG.x-J.NAV.x,J.BG.z-J.NAV.z);go(2)}"); f('guia')
    P('custo',"(J.G.horaFixa=10,J.T.hora=10,J.NAV.x=40,J.NAV.z=310,J.NAV.yaw=-2.6,go(60),J.cam.yaw=-2.6,go(2),J.renderTudo(),[J.renderer.info.render.calls,Math.round(J.renderer.info.render.triangles/1000)])"); print(er[:5])
subprocess.run("montage t_0[0-6].jpg -tile 2x -geometry 800x450+2+2 f.jpg",shell=True)
