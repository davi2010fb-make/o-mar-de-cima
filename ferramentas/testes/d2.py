from c3 import *
SAL="""()=>{window.esp=(x,z)=>{vai(x,z,{tol:.4});const P=J.P;J.I.p={virar:true};J.passoJogo(.016);J.I.p={};go(40);return [P.s,+P.pos.y.toFixed(2)]};
window.emp=(id,dx,dz)=>{const e=J.DENTRO.coisas.find(c=>c.est&&c.id===id);const r=vai(e.a.x-dx*1.75,e.a.z-dz*1.75,{tol:.35,m:400});go(4);const p=J.prompt;if(!p||!/Empurrar/.test(p.t))return ['sem prompt',r];p.f();go(70);if(J.UI.aberta==='fala')J.UI.zera();return [e.a.x,e.a.z]};
window.ab=()=>JSON.stringify(J.DENTRO.st.ab)}"""
if __name__=='__main__':
  with abre(960,540,0) as g:
    prep(g); g.evaluate(BOT); g.evaluate(COR); g.evaluate(SAL); ev=g.evaluate; ev("()=>{J.I.fonte='controle';J.P.hpM=J.P.hp=400}"); print(entra(g,'salina'))
    def P(n,s): print(n,ev(s)); g.wait_for_timeout(30); ev("(J.UI.aberta&&J.UI.zera(),J.G.cena&&J.pulaCena())")
    P('espelho','esp(0,25)'); P('passagem','vai(0,17)'); P('sala','J.DENTRO.sala.id'); P('estatua',"[emp('s0',1,0),emp('s0',1,0)]"); P('volta','esp(0,14)'); P('mata','mata()'); P('oeste','vai(-12.2,5.6)'); P('mer','vai(-19,5.6)'); P('sala','J.DENTRO.sala.id')
    P('espelho','esp(-19.6,14)'); P('boneco',"(()=>{const e=J.inimigos.find(e=>e.t==='boneco');const h=e.hp;const a=e.casca;e.fere(20,1,0,{});return [a,h,e.hp,e.pos.y]})()"); P('mata','mata()')
    P('s2',"[emp('s2',1,0),emp('s2',1,0),emp('s2',1,0)]"); P('ab','ab()'); P('s1',"[emp('s1',0,1),emp('s1',0,1)]"); P('s1 o',"(vai(-20,14),vai(-20,12),[1,2,3,4].map(()=>emp('s1',-1,0)))"); P('s1 n',"(vai(-34,14),[emp('s1',0,-1),emp('s1',0,-1)])"); P('ab','ab()')
    P('volta',"(vai(-26,12),esp(-19.6,14))"); P('retrato',"(vai(-28,11),vai(-38,8.4),vai(-38,2),usa('Virar'))"); P('bau',"(vai(-37,8),vai(-37.6,11.4),usa('baú'))"); P('ab','ab()')
    P('leste','(vai(-30,11.6),vai(-19,11),vai(-19,5.6),vai(-12.2,5.6),vai(0,8),vai(14,5.6),vai(19,5.6))'); P('sala','J.DENTRO.sala.id')
    P('desce','vai(27,-1,{pula:p=>p.x>23})'); P('mata','mata()')
    for i,(x,z) in {1:(26,10),2:(29.6,6.4),3:(33,3)}.items(): P('toco',f"(vai({x},{z-2.6}),J.P.yaw=0,bate(),go(90),ab())")
    P('pos','J.P.pos.toArray()'); P('sobe',"(vai(28,-2),J.I.p={virar:true},J.passoJogo(.016),J.I.p={},go(120),J.P.pos.toArray())"); P('teto','(vai(21,2),J.I.p={virar:true},J.passoJogo(.016),J.I.p={},go(120),J.P.pos.toArray())')
    P('pilares','[vai(23.4,10.4),vai(26,10,{pula:p=>p.x>23.2&&p.x<24.4}),vai(29.6,6.4,{pula:p=>p.x>26.6&&p.x<27.6}),vai(33,3,{pula:p=>p.x>30.4&&p.x<31.2}),vai(38,4,{pula:p=>p.x>33.9&&p.x<34.6})]'); P('retrato',"(vai(41,6),usa('Virar'))"); P('bau',"(vai(38.6,13.4),usa('baú'))"); P('ab','(go(90),ab())')
    P('volta',"[vai(36,3),vai(33,3,{pula:p=>p.x<35.4&&p.x>34.6}),vai(29.6,6.4,{pula:p=>p.x<32.2&&p.x>31.4}),vai(26,10,{pula:p=>p.x<28.6&&p.x>27.8}),vai(21,9,{pula:p=>p.x<25&&p.x>24.2})]")
    P('gal','(vai(19,5.6),vai(14,5.6),vai(3,-1),vai(0,-4),vai(0,-9))'); P('sala','J.DENTRO.sala.id'); P('fogo',"(vai(-3.4,-10),usa('Descansar'))"); P('atalho',"(vai(5.6,-14),go(4),J.prompt&&J.prompt.t)"); P('secreta',"[esp(3.4,-12),vai(-5,-13.4),esp(-10.4,-13.4),vai(-13.6,-12.2),usa('baú'),J.BL.tem]"); P('volta',"[esp(-10.4,-13.4),vai(-5,-13.4),esp(3.4,-12)]")
    P('chefe',"(vai(0,-15),vai(0,-25))"); P('boss','[J.G.cena,!!J.DENTRO.boss]')
