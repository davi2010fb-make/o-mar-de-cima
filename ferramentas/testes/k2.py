from camp import *
with abre(960,540,1) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate; ev("()=>{window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){if(J.UI.aberta==='pausa')J.UI.zera();J.passoJogo(dt);for(const k in J.I.p)J.I.p[k]=false}};J.comeca(false)}"); ev("(J.pulaCena(),go(60),0)")
    ev("()=>{J.I.fonte='controle';window.usa=()=>{go(3);const t=J.prompt&&J.prompt.t;J.prompt&&J.prompt.f();let n=0;while(J.UI.aberta==='fala'&&n++<20)J.UI.fprox();go(90);n=0;while(J.UI.aberta==='fala'&&n++<20)J.UI.fprox();go(20);return t}}")
    P=lambda n,s:print(n,'|',ev(s),flush=True)
    P('início',"[J.P.etapa,J.P.pos.toArray().map(Math.round),J.MISSOES.find(m=>m.id==='carga').tipo,J.MISSOES.find(m=>m.id==='carga').alvos().length]"); foto(g,'q0')
    for k in('bule','rede','lata'):
        o=ev(f"(()=>{{const o=J.ACHA.find(o=>o.k==='{k}');return [o.x,o.z,J.H(o.x,o.z)]}})()"); print(o); ev(f"()=>{{J.poePlayer({o[0]}+3.2,J.H({o[0]}+3.2,{o[1]}),{o[1]},-1.57);J.cam.alvo.copy(J.P.pos);J.cam.yaw=-1.57;J.cam.pitch=-.1;go(30)}}"); foto(g,'q_'+k); P(k,f"(J.poePlayer({o[0]}+1.3,J.H({o[0]}+1.3,{o[1]}),{o[1]},-1.57),usa())")
    P('abrigo',"(J.poePlayer(34,J.H(34,486),486,0),go(5),usa())"); ev("go(200)"); ev("()=>{let n=0;while(J.UI.aberta==='fala'&&n++<9)J.UI.fprox();go(60)}"); foto(g,'q1'); P('feita',"[J.F('carga'),J.BL.tem,J.P.etapa]")
    P('dormir',"(J.poePlayer(34,J.H(34,486),486,0),go(5),J.prompt&&J.prompt.t)"); ev("J.prompt.f()"); g.wait_for_timeout(300); foto(g,'q2'); ev("()=>{document.querySelectorAll('#p-escolhe button')[2].click();go(80)}"); foto(g,'q3'); P('hora',"[J.T.hora,J.T.noite,J.UI.aberta]")
    ev("()=>{J.salvar();J.poeSalvo(0);J.UI.zera();go(60)}"); P('recarregado',"[J.F('carga').fim,J.DP.abr.raiz.visible]"); print(er)
