from camp import *; from h7 import ANDA
with abre(960,540,2) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate; prep(g); ev(ANDA); ev("""()=>{J.I.fonte='controle';J.P.etapa=1;J.P.anc=[0,1];J.G.semSalvar=0;const f=J.fm();f.feira=f.feira2=f.cai=1;f.v1=1;J.P.hp=J.P.hpM=100;['gota','pulmao','vigilia','salina','ninho','respiros','fotos','ceu','povo'].forEach(k=>Object.assign(J.F(k),{on:1,fim:1}));J.RESP.forEach(r=>r.ok=1);const g0=J.passoJogo;window.go=n=>{for(let i=0;i<n;i++){if(J.UI.aberta==='pausa')J.UI.zera();g0(.016);for(const k in J.I.p)J.I.p[k]=false}};
      window.usa=()=>{J.UI.zera();go(3);const t=J.prompt&&J.prompt.t;if(!t)return 'SEM PROMPT';J.prompt.f();let n=0;while(J.UI.aberta==='fala'&&n++<30)J.UI.fprox();if(J.UI.aberta)J.UI.zera();go(70);return t};
      window.la=(x,z,d=1.6)=>{J.P.est='chao';J.P.s=1;J.poePlayer(x+d,J.H(x+d,z)+.05,z,-1.57);J.cam.alvo.copy(J.P.pos);go(4)};window.mar=(x,y,z,a=0)=>{J.P.est='mar';J.P.s=1;J.P.rio=null;J.MC.cdR=9;J.P.ar=100;J.P.pos.set(x,y,z);J.P.vel.set(0,0,0);J.cam.yaw=a;J.cam.pitch=0;J.cam.alvo.copy(J.P.pos);go(2)}}""")
    P=lambda n,s:print(n,'|',ev(s),flush=True)
    P('rumores',"(go(200),J.MISSOES.filter(m=>m.tipo==='rumor'&&!m.oculta()).map(m=>m.id+':'+m.alvos().length))")
    for m in ('ceu2','povo2'):
        ev(f"()=>{{const o=J.ACHA.find(o=>o.m==='{m}');la(o.x,o.z,4);J.cam.yaw=-1.57;go(30)}}"); foto(g,'m_'+m)
        P(m,f"J.ACHA.filter(o=>o.m==='{m}').map(o=>(la(o.x,o.z),[usa(),Math.round(o.x),Math.round(o.z)]))"); 
    P('obs',"(()=>{const o=J.PORTAS.find(p=>p.id==='obs');J.poePlayer(o.x+Math.sin(o.ry)*2,J.H(o.x+Math.sin(o.ry)*2,o.z+Math.cos(o.ry)*2)+.05,o.z+Math.cos(o.ry)*2,0);return [usa(),J.F('ceu2'),J.F('povo2'),J.P.hpM,J.BL.tem]})()")
    P('ninho',"(()=>{go(200);const o=J.PORTAS.find(p=>p.id==='nin');J.poePlayer(o.x+Math.sin(o.ry)*2,J.H(o.x+Math.sin(o.ry)*2,o.z+Math.cos(o.ry)*2)+.05,o.z+Math.cos(o.ry)*2,0);return [usa(),J.F('ninho2')]})()"); ev("J.cam.pitch=.15;J.cam.yaw+=.6;go(60)"); foto(g,'m_ninho'); ev("mar(J.BOSQUE.x+50,J.MAR+14,J.BOSQUE.z)"); ev("go(60)"); ev("mar(J.BOSQUE.x+20,J.MAR+14,J.BOSQUE.z,-1.57)"); ev("go(5)"); foto(g,'m_bosque'); P('bosque',"(()=>{let n=0;go(80);while(J.UI.aberta==='fala'&&n++<9)J.UI.fprox();return [J.F('ninho2'),J.conta('lumar')]})()")
    P('respiros errado',"(()=>{J.P.est='chao';const r=J.RESP[2];la(r.x,r.z,3.4);return [usa(),J.F('respiros2').s]})()"); P('respiros',"[1,0,2].map(i=>{const r=J.RESP[i];la(r.x,r.z,3.4);return [usa(),J.F('respiros2').s]}).concat([J.F('respiros2').fim])")
    P('Jandira',"(()=>{const o=J.MC.jan;mar(o.x,o.y+1,o.z+2);return [usa(),J.F('fotos2')]})()"); P('caixa',"(()=>{J.P.est='chao';const o=J.ACHA.find(o=>o.k==='cx');la(o.x,o.z);return [usa(),J.F('fotos2')]})()"); P('casa',"(()=>{const o=J.PORTAS.find(p=>p.id==='foto');J.poePlayer(o.x+Math.sin(o.ry)*2,J.H(o.x+Math.sin(o.ry)*2,o.z+Math.cos(o.ry)*2)+.05,o.z+Math.cos(o.ry)*2,0);return [usa(),J.F('fotos2').fim]})()")
    for i in range(3):
        ev(f"()=>{{const o=J.ACHA.filter(o=>o.m==='fregues')[{i}];mar(o.x+9,o.Y+2,o.z,-1.57);go(10)}}"); 
        if i==0: foto(g,'m_freg')
        P('freguês',f"(()=>{{const o=J.ACHA.filter(o=>o.m==='fregues')[{i}];mar(o.x+2.6,o.Y+1.2,o.z,-1.57);return usa()}})()")
    P('fregues',"[J.F('fregues'),J.DP.fr.map(r=>r.visible)]")
    for i in range(3):
        if i==0: ev("()=>{const b=J.baleias[0].pos;mar(b.x+14,b.y+7,b.z+4,-1.7);go(3)}"); foto(g,'m_baleia')
        P('baleia',f"(()=>{{const b=J.baleias[{i}].pos;mar(b.x,b.y+5,b.z);return usa()}})()")
    P('fim',"[J.F('baleia2'),J.conta('lumar'),(()=>{const b=J.baleias[0].pos;J.P.pos.copy(b);return J.baleiaAmiga()})()]")
    ev("()=>{const o=J.MC.jan;mar(o.x,o.y+1,o.z+2);go(3);J.lembra().nj=0;J.prompt&&J.prompt.f()}"); P('loja',"[...document.querySelectorAll('#p-escolhe button')].map(b=>b.innerText.replace('\\n',': '))")
    # salvar e voltar
    ev("()=>{J.UI.zera();J.P.est='chao';la(0,420);J.salvar();J.poeSalvo(0);J.UI.zera();go(60)}"); P('recarregado',"['ninho2','respiros2','fotos2','ceu2','povo2','fregues','baleia2'].map(k=>J.F(k).fim)"); print(er)
