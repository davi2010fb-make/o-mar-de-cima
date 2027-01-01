from c1 import *; from bot import BOT
COR="""()=>{const P=J.P,I=J.I;
window.sopro=(id,ate,x,z,y,m=1600)=>{const d=J.DENTRO,r=d.coisas.find(c=>c.id===id&&c.f);let n=0,su=0;P.hp=P.hpM;vai(r.x,r.z,{tol:.4,pula:p=>P.pos.y>r.y+3});let my=-99;while(n++<m){I.h={};I.p={};I.y=0;P.hp=P.hpM;if(!su){const dx=r.x-P.pos.x,dz=r.z-P.pos.z,q=Math.hypot(dx,dz);J.cam.yaw=Math.atan2(dx,dz);I.y=q>.4?Math.min(1,q):0;if(P.pos.y>ate)su=1}else{const dx=x-P.pos.x,dz=z-P.pos.z,q=Math.hypot(dx,dz);J.cam.yaw=Math.atan2(dx,dz);I.y=Math.min(1,q);if(P.vel.y<0)I.h.pular=true;if(P.est==='chao'&&su++>6)break}J.passoJogo(.016);my=Math.max(my,P.pos.y)}I.h={};I.y=0;go(10);return [id,'topo',+my.toFixed(1),'fim',...P.pos.toArray().map(v=>+v.toFixed(1)),P.est,Math.abs(P.pos.y-y)<.6?'ok':'FALHOU',+(n*.016).toFixed(1)+'s']};
window.passaM=(x,z)=>{let r;for(let k=0;k<6;k++){r=vai(x,z,{m:260});if(r[r.length-1]==='ok')break}return r}}"""
if __name__=='__main__':
  with abre(960,540,0) as g:
    prep(g); g.evaluate(BOT); g.evaluate(COR); g.evaluate("J.I.fonte='controle'"); ev=lambda s:g.evaluate(s); print(entra(g,'pul')); ev("J.P.hpM=400")
    def P(n,s): print(n,ev(s)); g.wait_for_timeout(40); ev("(J.UI.aberta==='pausa'&&J.UI.zera(),J.G.cena&&J.pulaCena())")
    P('missão',"J.F('pulmao')"); P('garganta','passaM(0,18.6)'); P('sala','J.DENTRO.sala.id'); P('tenta o vão sem ar','vai(0,-4,{pula:p=>p.z<12.6})'); P('sai do poço','vai(12,7.4)')
    P('deg','vai(12,10.6,{pula:p=>1})'); P('deg2','vai(12,15,{pula:p=>1})')
    P('oeste','passaM(-17,15.6)'); P('mata','mata()'); P('B sem peso',"sopro('B',7.3,-31,.6,7,1300)"); P('V',"J.DENTRO.coisas.find(c=>c.lastro).p.toArray()")
    P('atras','vai(-26.4,15.2)'); P('empurra x','vai(-21.25,15,{m:260,tol:.05})'); P('V',"J.DENTRO.coisas.find(c=>c.lastro).p.toArray()"); P('norte',"(vai(J.DENTRO.coisas.find(c=>c.lastro).p.x+2,18),vai(J.DENTRO.coisas.find(c=>c.lastro).p.x,18))"); P('empurra z',"vai(J.DENTRO.coisas.find(c=>c.lastro).p.x,10.4,{m:400,tol:.05})"); P('V',"[J.DENTRO.coisas.find(c=>c.lastro).p.toArray(),J.DENTRO.coisas.find(c=>c.id==='A').tapado]")
    P('B',"sopro('B',7.4,-31.4,1.6,7)"); P('bau véu','vai(-30,1.6)'); P('abre',"usa('baú')"); P('tem',"J.tem?J.tem('veu'):J.BL.tem"); 
    P('cavidade','vai(-34.6,-5)'); P('sala','J.DENTRO.sala.id'); P('desce','vai(-28,-10)'); P('mata','mata()'); P('C',"sopro('C',12.6,-34.6,-13,12)"); P('D',"sopro('D',18.4,-23,-18,17.6)"); P('mata','mata()'); P('E',"sopro('E',21.6,-34,-24.5,21)"); P('mata','mata()'); P('nó1','vai(-34,-25.6)'); ev('bate();bate();bate();bate()'); ev('go(200)'); P('ab','J.DENTRO.st.ab')
    P('desce','vai(-24,-12)'); P('volta1','vai(-28,-10)'); P('C2',"sopro('C',7.6,-34.6,-5,7)"); P('alv','vai(-34.6,1)'); P('chão','vai(-24,12)'); P('bronq','passaM(-12,15.6)'); P('leste','passaM(17,15.6)'); P('sala','J.DENTRO.sala.id'); P('mata','mata()')
    P('estado',"[J.DENTRO.w,J.DENTRO.coisas.filter(c=>c.id<4&&c.k!==undefined&&'certa' in c).map(v=>[v.id,v.k,v.certa])]")
    ev("()=>{window.vela=i=>J.DENTRO.coisas.find(c=>c.id===i&&'certa' in c)}")
    for i in (1,):
        P('vela',f'vai(vela({i}).x-1.3,vela({i}).z)')
        for k in range(4):
            if ev(f'vela({i}).certa'): break
            P(' gira',"usa('')")
    P('F',"sopro('F',5,38.6,9,0)" ) if 0 else None
    ev("""()=>{window.cruza=(x0,X,sg)=>{const P=J.P,I=J.I;let n=0;vai(x0-sg*3,9);const w=()=>J.DENTRO.w*sg;while(w()>.05&&n++<900)go(1);while(w()<.1&&n++<1800)go(1);let est=0;for(let i=0;i<700;i++){P.hp=P.hpM;J.cam.yaw=sg*Math.PI/2;I.y=1;I.h={correr:true,pular:est>1};I.p={};if((P.pos.x-x0)*sg>0&&est===0){I.p.pular=true;est=1}else if(est===1&&P.vel.y<0){I.p.pular=true;est=2}J.passoJogo(.016);if(est===2&&P.est==='chao')break}I.h={};I.p={};I.y=0;go(5);return [P.pos.toArray().map(v=>+v.toFixed(1)),P.est]}}""")
    P('atravessa','cruza(20.3,37,1)')
    if ev("J.P.pos.y")<-1: P('F',"sopro('F',1.5,18,16.6,0)")
    P('mata','mata()')
    for i in (2,3):
        P('vela',f'vai(vela({i}).x-1.3,vela({i}).z)')
        for k in range(4):
            if ev(f'vela({i}).certa'): break
            P(' gira',"usa('')")
    ev('go(700)'); P('grade','[J.DENTRO.st.ab.gv,[1,2,3].map(i=>vela(i).certa)]'); P('no2','(vai(39.5,-2),vai(39.5,-8.7))'); ev('bate();bate();bate();bate()'); ev('go(200)'); P('ab','J.DENTRO.st.ab')
    P('fundo','(vai(39.5,-3),vai(39,1),vai(33,3),vai(29,1))'); P('tábuas','vai(29,-3)'); ev("J.ataca(J.GOLPES[3]);go(60)"); P('nicho','vai(27.4,-9.4)'); P('bau',"usa('baú')")
    P('sai do nicho','(vai(29,-6),vai(29,1),vai(29,6))'); P('sai',"sopro('F',1.5,18,16.6,0)"); P('bronq','passaM(12,15.6)'); P('P1',"sopro('P1',4.6,0,-4,4)"); P('mata','mata()'); P('porta','vai(0,-11)'); P('sala','J.DENTRO.sala.id'); P('fogo','vai(-3.4,-12.6)'); P('desc',"usa('Descansar')"); P('atalho',"(vai(5.6,-16),go(4),J.prompt&&J.prompt.t)"); P('ler',"(vai(3.4,-18),usa('Ler'))"); P('chefe','passaM(0,-22.6)'); P('desce','vai(0,-27)'); P('boss','[J.G.cena,!!J.DENTRO.boss,J.DENTRO.arena]'); P('itens','J.BL.tem')
