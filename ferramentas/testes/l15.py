from camp import *
import subprocess
with abre(960,540,2) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(BOT)
    ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.fm().feira=1;const t=J.F('tona');t.on=t.barco=t.viu=1;J.F('ventos').fim=1;document.querySelector('#faixa').style.display='none';J.P.est='mar';J.P.pos.set(0,J.MAR+41.9,100);J.P.ar=100;J.emerge()}")
    for i in range(20): g.wait_for_timeout(120); ev("go(3)")
    ev("()=>{J.G.horaFixa=9;J.T.hora=9;J.poePlayer(18,.43,284,0);go(30);J.camera.position.set(18,8,282);}"); print(ev("[J.DENTRO.gv.count,J.VT.G.slice(0,5).map(o=>[+o.ux.toFixed(0),+o.uz.toFixed(0)])]"))
    ev("()=>{const o=J.VT.G[0];J.cam.yaw=Math.atan2(o.ux-18,o.uz-284);J.cam.pitch=.42;go(2)}"); foto(g,'w_0')
    ev("()=>{J.I.y=1;J.NAV.x=40;J.NAV.z=250;J.NAV.yaw=2.6;J.sobeBarco();go(900);J.cam.yaw=J.NAV.yaw+2.6;J.cam.pitch=.1;go(2)}"); foto(g,'w_1')
    print('peixe',ev("(()=>{let p=0;for(let i=0;i<9000;i++){const a=Math.atan2(-J.NAV.x,-J.NAV.z),R=Math.hypot(J.NAV.x,J.NAV.z);J.I.x=R>150?-Math.sin(a-J.NAV.yaw):0;J.I.y=1;go(1);if(J.UI.aberta)J.UI.zera()}return [J.conta('px_nuvem'),J.NAV.v]})()"))
    ev("()=>{J.I.x=J.I.y=0;J.G.horaFixa=22;J.T.hora=22;J.NAV.v=0;J.NAV.x=40;J.NAV.z=262;go(200);J.BG.x=100;J.BG.z=230;J.NAV.x=84;J.NAV.z=250;J.BG.yw=1.5;J.cam.yaw=Math.atan2(16,-20);J.NAV.yaw=J.cam.yaw+.6;J.cam.pitch=0;go(3)}"); foto(g,'w_2')
    ev("()=>{J.G.horaFixa=17.8;J.T.hora=17.8;const n=J.npcs.find(n=>n.rt);J.NAV.x=n.x+9;J.NAV.z=n.z-7;go(60);J.cam.yaw=Math.atan2(n.x-J.NAV.x,n.z-J.NAV.z);J.NAV.yaw=J.cam.yaw+1;go(3)}"); foto(g,'w_3'); print(er)
subprocess.run("montage w_[0-3].jpg -tile 2x -geometry 800x450+2+2 f.jpg",shell=True)
