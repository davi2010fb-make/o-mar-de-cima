# a campanha inteira num save só: do começo à despedida, com as quatro masmorras e os chefes de verdade
import re,sys,textwrap,json
from r1 import *; from bot import BOT; from c3 import COR; from d2 import SAL; from f2 import RZ; from camp import DUELO
import d3,f4
def corpo(f,de=None,ate=None):
    s=open(f+'.py').read(); i=s.index('with abre'); i=s.index('\n',i)+1; L=textwrap.dedent(s[i:]) 
    return L
def limpa(s):
    s=re.sub(r"prep\(g\);?",'',s); s=re.sub(r"print\(entra\(g,'\w+'\)\)",'pass',s); return s
JS="""()=>{J.I.fonte='controle';J.VL&&(J.VL.prox=1e9);const f=J.passoJogo;window.PJ=dt=>{if(J.UI.aberta==='pausa')J.UI.zera();f(dt)};window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){PJ(dt);for(const k in J.I.p)J.I.p[k]=false}};
window.fala=()=>{let k=0;while(k++<90&&(J.UI.aberta==='fala'||J.UI.aberta==='escolhe')){if(J.UI.aberta==='fala')J.UI.fprox();else{const b=[...document.querySelectorAll('#p-escolhe button')].find(b=>!b.disabled&&!/Nada por hoje|Ainda não|Depois/.test(b.innerText));window.ESC.push(b&&b.innerText.slice(0,40));b?b.click():J.UI.zera()}}go(5)};window.ESC=[];
window.camp=()=>{const m=J.MISSOES[0];return [m.curto,m.passo(),m.tem().join('/')]};window.alvo=()=>{const a=J.MISSOES[0].alvos()[0];return a?[a.x,a.z]:null};
window.chega=(x,z)=>{/* na terra: procura o botão em volta do alvo, como um jogador */const R=[];J.UI.zera();for(const r of [1.5,2.6,4,6,9])for(let k=0;k<10;k++){const a=k/10*6.283,X=x+Math.sin(a)*r,Z=z+Math.cos(a)*r;J.P.est='chao';J.P.s=1;J.poePlayer(X,J.H(X,Z)+.05,Z,a+Math.PI);J.cam.alvo.copy(J.P.pos);go(3);if(J.G.chefe)return ['CHEFE'];if(J.prompt){R.push(J.prompt.t);if(!window.nao?.includes(J.prompt.t))return [J.prompt.t]}}return ['NADA',[...new Set(R)]]}}"""
def main():
  with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:400])); ev=g.evaluate
    ev("()=>{window.go=(n,dt=.016)=>{for(let i=0;i<n;i++){J.passoJogo(dt);for(const k in J.I.p)J.I.p[k]=false}};J.comeca(false)}"); ev("(J.pulaCena(),go(5),0)"); ev("()=>{document.querySelectorAll('#mare,#hud,#bts').forEach(e=>e.style.display='none')}")
    for s in (BOT,COR,SAL,DUELO): ev(s)
    ev(JS); BOTS={}
    print('início',ev("[camp(),J.P.etapa,J.P.hpM,J.G.teste,J.G.semSalvar]"),flush=True)
    feitos=set(); ult=None; rep=0
    def cenas(): ev("()=>{let n=0;while(J.G.cena&&n++<5000)go(1);fala();go(30)}")
    def chefe_fora():
        for t in range(6):
            ev("()=>{const L=J.G.chefe.L,c=L[0].arena||L[0].pos;window.CC={x:c.x,z:c.z};J.P.hp=J.P.hpM;J.P.soro=J.P.soroM}"); r=ev("duelo(()=>J.G.chefe?J.G.chefe.L:[],.75)"); print('   luta',r,flush=True)
            if r['venceu']: break
            g.wait_for_timeout(2500); ev("()=>{go(400);J.reiniciaLuta();J.P.hp=J.P.hpM;J.P.est='chao'}"); return False
        ev("()=>{let n=0;while((J.G.cena||n<220)&&n++<4000){go(1);if(J.UI.aberta==='fala')fala()}}"); return True
    def salva_e_volta(n):
        ev("()=>{J.salvar();J.poeSalvo(0);J.UI.zera()}"); ev("()=>{go(60);J.I.fonte='controle'}"); print('   save',n,ev("camp()"),flush=True)
    def masmorra(id):
        print('  MASMORRA',id,ev(f"[J.portaLivre('{id}'),J.P.hpM,J.P.prM]"),entra(g,id),flush=True); hp=ev("J.P.hpM"); ev("go(30)")
        if id=='raizes': ev(RZ)
        ev("J.P.hpM=J.P.hp=400"); n={'vig':'bot','pul':'c3','salina':'d2','raizes':'f2'}[id]; out=[]
        amb={'g':g,'ev':ev,'foto':lambda *a:None,'entra':lambda *a:0,'prep':lambda *a:0,'print':lambda *a,**k:out.append(a),'BOT':BOT,'COR':COR,'SAL':SAL,'RZ':RZ,'__name__':'x'}
        src=limpa(corpo(n)); src=src.replace("g.evaluate(BOT);","").replace("g.evaluate(COR);","").replace("g.evaluate(SAL);","").replace("g.evaluate(RZ);","").replace("J.P.hpM=400","0"); src=re.sub(r'(?m)^ +(?=ev=|pass|;)','',src.split('\nprint(er)')[0]); src=re.sub(r'(?m)^(;\s*)+','',src); src=src.lstrip().replace("P('volta balcão'","[(ev('vai(L.p.x,-5,{m:300,tol:.15})'),P('de novo','vai(L.p.x,3.5,{m:900})')) for _ in range(3) if ev('L.p.z')<4]; P('volta balcão'",1); compile(src,'x','exec')
        if id in CURTO: ev({'vig':"()=>{Object.assign(J.DENTRO.st.ab,{tano:1,tab:1,armario:1,alta:1,serv:1,chefe:1});Object.assign(J.DENTRO.st.fl,{cavilha:1,tanoF:1,tanoG:1});J.DENTRO.st.bau.push('cav','badalo');J.poeItem('badalo',1,1)}",'pul':"()=>{J.poeItem('veu',1,1);J.DENTRO.st.ab={no1:1,no2:1,gv:1};J.poePlayer(0,4.02,-23,Math.PI);go(10)}",'salina':"()=>{J.DENTRO.st.ab={p1:1,p2:1,boss:1};J.poePlayer(0,.42,-21,Math.PI);go(10)}",'raizes':"()=>{J.poeItem('cinto',1);J.DENTRO.st.ab={w0:1,ofi:1,p1:1,p2:1,e2:1,boss:1};J.poePlayer(0,.02,-22,Math.PI);go(10)}"}[id]); src='pass'
        try: exec(src,amb)
        except Exception as e: print('   QUEBROU',str(e)[:300])
        open(f'/tmp/c_{id}.log','w').write('\n'.join(' '.join(str(x)[:200] for x in o) for o in out)); print('   fim do caminho',[str(o)[:160] for o in out[-2:]],ev("[J.DENTRO&&J.DENTRO.sala&&J.DENTRO.sala.id,!!(J.DENTRO&&J.DENTRO.boss),J.DENTRO&&JSON.stringify(J.DENTRO.st.ab)]"),flush=True)
        ev(f"J.P.hpM={hp}")
        for t in range(8):
            if not ev("!!J.DENTRO.boss"): ev({'vig':"(J.poePlayer(0,8.1,-75,Math.PI),go(20))",'pul':"(vai(0,-27),0)",'salina':"(vai(0,-25),0)",'raizes':"(vai(0,-26),0)"}[id])
            ev("()=>{let n=0;while(J.G.cena&&n++<900)go(1);J.P.hp=J.P.hpM;J.P.soro=5;window.T=0;window.LG=[]}")
            if id=='vig': r=ev(MOR)
            else:
                if id=='pul': ev(PUL)
                else: ev(d3.LUTA if id=='salina' else f4.LUTA)
                for i in range(60):
                    r=ev("luta(260)")
                    if not r[4] or r[2]<=0: break
            print('   chefe',r[:7],flush=True)
            if not ev("!J.DENTRO.boss||J.DENTRO.boss.vivo"): break
            if r[4] is False: break
            g.wait_for_timeout(2500); ev("()=>{go(300)}"); ev("()=>{const b=document.querySelector('#p-morte button');J.UI.aberta==='morte'&&b?b.click():J.renasceDentro();J.UI.zera();J.P.est='chao';J.P.hp=J.P.hpM;go(60)}"); print('   renasceu',ev("[J.UI.aberta,J.P.hp,J.P.est,J.P.pos.toArray().map(Math.round),J.DENTRO&&!!J.DENTRO.boss]"))
        ev("go(560)"); print('   venceu',ev("[J.DENTRO.st.fim,J.BL.tem.length]"),flush=True)
        ev({'vig':"(vai(0,-87),0)",'pul':"(vai(0,-38.6),0)",'salina':"(vai(0,-39.2),0)",'raizes':"(vai(3.4,-38.4),0)"}[id]); print('   baú',ev("(go(4),J.prompt&&J.prompt.t)")); ev("()=>{J.prompt&&J.prompt.f();go(200);fala()}")
        ev({'vig':"(vai(0,-79),0)",'pul':"(vai(4,-41),vai(0,-49.6),0)",'salina':"(vai(4,-41),vai(0,-51.4),0)",'raizes':"(vai(-3.4,-38.4),0)"}[id]); t=ev("(go(4),J.prompt&&J.prompt.t)"); print('   saída',t); ev("()=>{J.prompt&&J.prompt.f();go(5);fala()}"); g.wait_for_timeout(1600); ev("()=>{go(60);fala()}")
        if ev("!!J.DENTRO"): print('   ainda dentro, saio pela porta'); ev("J.saiDe()"); g.wait_for_timeout(1500); ev("go(60)")
    def mar(x,y,z): ev("([x,y,z])=>{J.UI.zera();J.P.est='mar';J.P.s=1;J.P.rio=null;J.P.ar=100;J.P.pos.set(x,J.MAR+y,z);J.P.vel.set(0,0,0);J.cam.alvo.copy(J.P.pos);go(4)}",[x,y,z])
    def usa(): 
        t=ev("J.prompt&&J.prompt.t"); ev("()=>{J.prompt&&J.prompt.f();fala()}"); return t
    for m in PRONTAS: ev("m=>{Object.assign(J.F(m),{on:1,fim:1})}",m)
    for volta in range(90):
        c=ev("camp()"); a=ev("alvo()")
        if c[1]==ult: rep+=1
        else: rep=0; print(c,a,flush=True); ev("window.nao=[]")
        ult=c[1]
        if c[1]=='Explore à vontade': break
        if rep>7: print('TRAVOU EM',c,a,ev("[J.F('pulmao'),J.F('vigilia'),J.F('salina'),J.F('raizes'),J.F('gota'),window.nao]")); break
        s=c[1]
        if ev("J.F('gota').on&&!J.F('gota').fim&&J.F('gota').aro&&!J.F('gota').agua"): mar(30,6,330); ev('go(60)'); ev("()=>{J.P.est='chao';J.poePlayer(30,J.H(30,340),340,0);go(20)}"); continue
        if 'mar de cima' in s or 'Feira' in s: o=ev("[J.MC.jan.x,J.MC.jan.y-J.MAR,J.MC.jan.z]"); mar(o[0],o[1]+1,o[2]+2); print('   ',usa()); cenas(); continue
        if 'berço' in s:
            b=ev("[J.BOSQUE.x,J.BOSQUE.z]"); mar(b[0],14,b[1]+3); usa()
            for i in range(9):
                o=ev("J.MC.nota&&[J.NOTB[J.MC.nota.i].x,J.NOTB[J.MC.nota.i].y-J.MAR,J.NOTB[J.MC.nota.i].z]")
                if not o: break
                ev("([x,y,z])=>{J.P.pos.set(x,J.MAR+y-.8,z);go(3)}",o)
            ev("fala()"); continue
        if 'remo' in s: o=ev("[J.VORT.x,J.VORT.y,J.VORT.z]"); mar(o[0],o[1],o[2]); print('   ',usa()); continue
        if 'Farol Virado' in s:
            for i in range(3): o=ev(f"[J.LAV[{i}].x,J.LAV[{i}].y-J.MAR,J.LAV[{i}].z]"); mar(o[0]+1.5,o[1]-.8,o[2]); usa(); ev("go(100)")
            o=ev("[J.FAROLV.x,J.FAROLV.y,J.FAROLV.z]"); mar(o[0]+3,o[1]-2,o[2]); print('   ',usa()); continue
        if 'Barco das Seis' in s:
            p=ev("(()=>{const p=J.PORTAS.find(p=>p.id==='barco');return [p.x,p.y-J.MAR,p.z]})()"); mar(p[0],p[1]+.3,p[2]-2); print('   ',usa()); g.wait_for_timeout(2500); ev("go(60)")
            ev("(()=>{for(let i=0;i<3;i++){const o=J.DENTRO.coisas.find(c=>c.id==='rl'+i);vai(o.x,o.z+1.6);let n=0;while((J.DENTRO.st.fl['h'+i]??-1)!==[0,10,20][i]&&n++<8){go(3);if(!J.prompt)break;J.prompt.f();go(3)}}go(80);vai(2.4,-8);vai(0,-9);go(4);J.prompt&&J.prompt.f();fala()})()"); ev("J.saiDe()"); g.wait_for_timeout(1500); ev("go(60)"); salva_e_volta('barco'); continue
        if 'Trono' in s:
            ev("()=>{J.P.est='chao';J.P.s=1;J.P.hp=J.P.hpM;J.poePlayer(6,J.H(6,0),0,3);go(60)}"); print('    Maré',ev("[!!J.mare,J.G.cena]"))
            for t in range(6):
                ev("()=>{let n=0;while(J.G.cena&&n++<5000)go(1);window.CC={x:0,z:-20};J.P.hp=J.P.hpM;J.P.soro=J.P.soroM}"); r=ev("(()=>{const m=J.mare;return duelo(()=>m.est==='quebrado'&&m.te>=0&&m.hp<=1?[]:[m],.75,20000)})()"); print('   ',r)
                if r['venceu']: break
                g.wait_for_timeout(2500); ev("()=>{go(300);J.reiniciaLuta();J.P.est='chao';J.P.s=1}")
            print('    ',ev("(()=>{let n=0;while(J.UI.aberta!=='escolha'&&n++<6000)go(1);return [J.UI.aberta,[...document.querySelectorAll('#p-escolha button')].map(b=>b.innerText)]})()"))
            ev("""k=>{const b=document.querySelector('#p-escolha [data-k="'+k+'"]');window.CL=!!b;b?b.click():J.cenaFinal(k);let n=0;while(J.UI.aberta!=='fim'&&n++<12000)go(1)}""",FINAL); print('    ',ev("[CL,J.UI.aberta,J.P.etapa,J.P.final]")); ev("()=>{const b=[...document.querySelectorAll('#p-fim button')];window.FB=b.map(b=>b.innerText);J.UI.zera();go(60)}"); print('    botões do fim',ev("FB")); salva_e_volta('final'); continue
        if a is None: print('   sem alvo'); continue
        t=ev("([x,z])=>chega(x,z)",a); print('   ',t,flush=True)
        if t[0]=='CHEFE': cenas(); ok=chefe_fora(); ok and salva_e_volta('âncora'); continue
        if t[0]=='NADA':
            t=ev("([x,z])=>{J.P.est='chao';J.P.s=1;J.poePlayer(x,J.H(x,z)+.05,z,0);go(60);J.I.p={virar:true};PJ(.016);J.I.p={};go(260);const t=J.prompt&&J.prompt.t;const r=[t,J.P.est,J.P.s,J.P.pos.toArray().map(Math.round)];if(J.prompt){J.prompt.f();go(5);fala()}return r}",a); print('    virando',t,flush=True); ev("()=>{if(J.P.s<0){J.P.est='chao';J.P.s=1;J.poePlayer(0,J.H(0,372),372,0)}go(200)}"); continue
        if t[0]=='Entrar':
            id=ev("([x,z])=>J.PORTAS.slice().sort((a,b)=>Math.hypot(a.x-x,a.z-z)-Math.hypot(b.x-x,b.z-z))[0].id",a)
            if id in('vig','pul','salina','raizes') and id not in feitos: feitos.add(id); masmorra(id); salva_e_volta(id); continue
            print('    interior',id,entra(g,id)); ev("go(40)")
            for k in range(14):
                r=ev("(()=>{const d=J.DENTRO;if(!d)return null;const R=d.def.rumo?d.def.rumo(d):null;if(!R||!R.length)return ['sem rumo'];const q=R[R.length-1];for(const p of R)vai(p[0],p[1],{m:500,tol:1.2});go(4);const t=J.prompt&&J.prompt.t;if(J.prompt&&!/Sair|Voltar/.test(t)){J.prompt.f();go(5);fala()}return [t,q,J.sala]})()"); print('      ',r)
                if not r or r[0] in('sem rumo','Sair',None): break
            if ev("!!J.DENTRO"): ev("J.saiDe()"); g.wait_for_timeout(1500); ev("go(60)")
            continue
        ev("()=>{J.prompt.f();go(5);fala()}"); cenas()
        if ev("camp()")[1]==s and rep>2: ev("t=>{window.nao.push(t)}",t[0])
    print('FIM',ev("[camp(),J.P.final,J.P.hpM,J.BL.tem.length,ESC]"),'erros',er)
PUL=re.search(r'r=ev\("""(\(\)=>\{window\.luta=.*?)return luta\(1200\)\}"""',open('c5.py').read(),re.S).group(1)+'}'
MOR="""()=>{const b=J.DENTRO.boss,P=J.P,I=J.I;let t=0,an=P.hp,dano=0,sin=0,ab=0;const ir=(x,z,c)=>{J.cam.yaw=Math.atan2(x-P.pos.x,z-P.pos.z);const d=Math.hypot(x-P.pos.x,z-P.pos.z);I.y=d>.3?1:0;I.h.correr=!!c;return d};
 for(;t<26000&&b.vivo&&P.hp>0;t++){I.h={};I.p={};I.x=I.y=0;J.cam.pitch=0;const d=Math.hypot(b.pos.x-P.pos.x,b.pos.z-P.pos.z);
  const B=[[8.4,-74],[-8.4,-74],[-8.4,-92],[8.4,-92]].sort((a,c)=>Math.hypot(a[0]-P.pos.x,a[1]-P.pos.z)-Math.hypot(c[0]-P.pos.x,c[1]-P.pos.z))[0],bx=B[0]-Math.sign(B[0])*1.7;
  if(b.aberta){ab++;const q=ir(b.pos.x,b.pos.z,d>5);if(q<3.2){I.y=.1;if(!P.atk)I.p.atacar=true}}
  else if(P.est==='mar'){ir(0,-83);I.h.pular=true}
  else if(b.est==='inala'&&b.te>.5&&d<12&&J.BL.tem.includes('badalo')){P.cdB=0;J.tocaBadalo();sin++}
  else if(b.est==='golpe'&&d<8&&!P.rol&&t%2){ir(b.pos.x,b.pos.z);I.y=0;I.x=1;I.p.rolar=true}
  else if(P.hp<P.hpM*.55&&P.soro>0&&['nada','recolhe'].includes(b.est)&&t%8===0&&!P.cura)I.p.cura=true;
  else if(Math.hypot(P.pos.x,P.pos.z+80)>3&&!P.cura)ir(0,-80);
  PJ(.016);if(P.hp<an-1)dano+=an-P.hp;an=P.hp}
 I.h={};I.p={};I.x=I.y=0;return [Math.round(t*.016),Math.round(b.hp),Math.round(P.hp),P.soro,b.vivo,b.est,['dano',Math.round(dano),'sinos',sin,'aberta',Math.round(ab*.016)]]}"""
CURTO=sys.argv[3].split(',') if len(sys.argv)>3 else []
PRONTAS=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else []
FINAL=sys.argv[1] if len(sys.argv)>1 else 'solta'
if __name__=='__main__': main()
