from c3 import *
RZ="""()=>{const v=window.go;window.go=(n,d)=>{if(J.UI.aberta==='pausa')J.UI.zera();return v(n,d)};window.B=id=>J.DENTRO.coisas.find(c=>c.bal&&c.id===id);window.ab=()=>JSON.stringify(J.DENTRO.st.ab);window.fl=()=>{J.I.p={virar:true};J.passoJogo(.016);J.I.p={};go(110);return [...J.P.pos.toArray().map(v=>+v.toFixed(1)),J.P.est,J.P.s]};
window.emp=(id,dx,dz)=>{const e=J.DENTRO.coisas.find(c=>c.blc&&c.id===id);const r=J.poePlayer(e.a.x-dx*1.6,.02,e.a.z-dz*1.6,0);go(4);const p=J.prompt;if(!p||!/Empurrar/.test(p.t))return ['sem prompt',r];p.f();go(70);return [e.a.x,e.a.z]};
window.sub=(x,z,y,m=1500)=>{let n=0;const P=J.P;while(n++<m&&Math.abs(P.pos.y-y)>.35){P.hp=P.hpM;const dx=x-P.pos.x,dz=z-P.pos.z,d=Math.hypot(dx,dz);J.cam.yaw=Math.atan2(dx,dz);J.I.y=d>.4?.4:0;J.passoJogo(.016)}J.I.y=0;return [...P.pos.toArray().map(v=>+v.toFixed(1)),n]}}"""
if __name__=='__main__':
  with abre(960,540,0) as g:
    prep(g); g.evaluate(BOT); g.evaluate(RZ); ev=g.evaluate; ev("()=>{J.I.fonte='controle';J.P.hpM=J.P.hp=400}"); print(entra(g,'raizes'))
    def P(n,s): print(n,ev(s)); g.wait_for_timeout(30); ev("(J.UI.aberta&&J.UI.zera(),J.G.cena&&J.pulaCena())")
    P('alçapão leve',"(vai(-3.5,28.5),go(120),J.P.pos.y)"); P('cunha',"(vai(0,27.4),J.P.yaw=Math.PI,bate(),go(150),[ab(),B('E0').t])"); P('hub','vai(0,17)'); P('sala','J.DENTRO.sala.id'); P('mata','mata()')
    P('oficina','(vai(-13,15),vai(-19,15))'); P('sala','J.DENTRO.sala.id'); P('mata','mata()'); P('b2',"[emp(2,0,-1),emp(2,0,-1),emp(2,0,-1)]"); P('errado',"(vai(-28,11),[usa('Soltar'),(go(80),[B('O').t,B('O').carga(0),B('O').carga(1)]),(go(150),ab())])")
    P('b1',"[emp(1,-1,0),emp(1,-1,0),emp(1,0,-1),emp(1,0,-1)]"); P('certo',"(vai(-28,11),[usa('Soltar'),(go(80),[B('O').t,B('O').carga(0),B('O').carga(1)]),(go(150),ab())])")
    P('grade',"(vai(-20,8),vai(-20,0),vai(-28,0),vai(-28,-1.4),usa('baú'))"); P('p1',"(vai(-33,0),vai(-36.4,1),vai(-36.4,-2.4),J.P.yaw=3.14,bate(),go(60),ab())"); P('tem','J.BL.tem')
    P('volta','(vai(-36.4,1),vai(-20,0),vai(-19,14.8),vai(-13,15),vai(0,12),vai(14,5.6),vai(19,5.6))'); P('sala','J.DENTRO.sala.id'); P('mata','mata()')
    P('elev',"[vai(19,5.6),vai(20.6,13.8),B('E1').t,J.P.pos.y,usa('contrapeso'),sub(21.6,13.6,7)]"); P('ledge',"vai(25.6,14,{pula:p=>p.x>22.6})"); P('mata','mata()'); P('sob o prato',"(vai(27.4,13.5),fl())"); P('empurra',"(go(160),[B('E2').t,J.P.pos.y,ab()])"); P('desce',"fl()"); P('passa',"vai(33.4,13.5,{m:400})"); P('p2',"(J.P.yaw=1.57,bate(),go(90),ab())"); P('sai','[vai(28,13.5),vai(26,7,{m:300})]'); P('bau',"(vai(33,1),usa('baú'))")
    P('hub','(vai(19,5.6),vai(13,5.6),vai(0,9))'); P('prumo',"(go(400),[B('P').t,ab()])"); P('ped','(vai(0,0),vai(0,-10.6))'); P('sala','J.DENTRO.sala.id'); P('desc',"(vai(-4.2,-11.4),usa('Descansar'))"); P('atalho',"(vai(6.6,-13.4),go(4),J.prompt&&J.prompt.t)"); ev("J.prompt&&J.prompt.f()"); g.wait_for_timeout(1300); ev("go(20)"); P('ent','[J.DENTRO.sala.id,J.P.pos.toArray()]')
    P('alçapão pesado',"[vai(0,30),vai(-3.5,28.5),sub(-3.5,28.5,-5.2),vai(-9,28.5),J.DENTRO.sala.id]"); P('bau',"(vai(-13,30),usa('baú'))"); P('sobe',"(vai(-8.6,26.4),usa('Subir'),J.P.pos.toArray())"); P('tem','J.BL.tem')
    P('volta',"(vai(4.6,24),go(4),J.prompt&&J.prompt.t)"); ev("J.prompt&&J.prompt.f()"); g.wait_for_timeout(1300); ev("go(20)"); P('chefe','(vai(0,-17),vai(0,-26))'); P('boss','[J.G.cena,!!J.DENTRO.boss]')
