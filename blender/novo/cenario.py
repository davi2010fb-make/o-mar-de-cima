"""Casa, árvore e objetos montados peça por peça com a folha pintada (atlas). Chanfro em toda borda; nada de cubo liso."""
import os; SAIDA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'saida',''); AQUI=os.path.join(os.path.dirname(os.path.abspath(__file__)),''); os.makedirs(SAIDA,exist_ok=True)
import json,sys; from mostra import *
from mathutils.bvhtree import BVHTree
FX=json.load(open(SAIDA+'atlas.json')) if __import__('os').path.exists(SAIDA+'atlas.json') else {}; PXM=512. # pixels por metro da folha
rn=np.random.default_rng(4); U3=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9); A3=lambda *a:np.array(a,float)
class Obra:
    def __init__(s,nome): s.nome=nome; s.partes={}; s.ordem=[]; s.col=[]; s.p('corpo')
    def p(s,n,pivo=(0,0,0),pai=None,folha=False):
        if n not in s.partes: s.partes[n]=dict(pv=pivo,pai=pai,folha=folha,P=[],N=[],UV=[],C=[],F=[],n=0); s.ordem.append(n)
        s.c=s.partes[n]; return s
    def add(s,P,N,UV,F,tom=(1,1,1)):
        P=np.asarray(P,float); c=s.c; c['P'].append(P); c['N'].append(np.asarray(N,float)); c['UV'].append(np.asarray(UV,float)); c['C'].append(np.broadcast_to(np.asarray(tom,float),(len(P),3)).copy()); c['F'].append(np.asarray(F,int)+c['n']); c['n']+=len(P)
def faixa(nome): x,y,w,h=FX[nome]; return x/2048,y/2048,w/2048,h/2048
def tom(v=.12,q=.04): b=1+rn.uniform(-v,v); return (b*(1+rn.uniform(-q,q)),b,b*(1-rn.uniform(-q,q)))
def barra(o,p0,p1,larg,esp,fx='tab0',cima=(0,1,0),cor=None,seg=3,ch=None,empeno=.0,ponta=(1,1),serra=.0,vira=0): # tábua/viga com perfil de 8 lados
    p0=np.array(p0,float);p1=np.array(p1,float); T=U3(p1-p0); L=np.linalg.norm(p1-p0); c=np.array(cima,float); c=U3(c-T*(c@T)); B=np.cross(T,c); ch=ch if ch is not None else min(larg,esp)*.16; a=larg/2;b=esp/2; pr=[(-a+ch,b),(a-ch,b),(a,b-ch),(a,-b+ch),(a-ch,-b),(-a+ch,-b),(-a,-b+ch),(-a,b-ch)]; nn=[c,c,B,B,-c,-c,-B,-B]
    x0,y0,_,h=faixa(fx); u0=rn.uniform(0,1); marg=.06*h; cv=[0,1,1,1,1,0,0,0]; vv=[0,1,.93,.80,0,1,.07,.20]; k=L*PXM/2048; P=[];N=[];UV=[]; e1=rn.uniform(-empeno,empeno,2); s1=rn.uniform(-serra,serra,4)
    for i in range(seg+1):
        t=i/seg; q=p0+(p1-p0)*t; w=ponta[0]+(ponta[1]-ponta[0])*t; q=q+c*math.sin(t*math.pi)*e1[0]+B*math.sin(t*math.pi)*e1[1]
        for j,(x,y) in enumerate(pr): ex=T*((s1[0]*x/a*L if i==0 else s1[1]*x/a*L if i==seg else 0)); P.append(q+B*x*w+c*y*w+ex); N.append(nn[j]); UV.append((u0+t*k,y0+marg+(h-2*marg)*(1-vv[j] if vira else vv[j])))
    F=[]
    for i in range(seg):
        for j in range(8): a_=i*8+j;b_=i*8+(j+1)%8; F.append((a_,b_,b_+8,a_+8))
    co=cor or tom(); o.add(P,N,UV,F,co); x,y,w,h2=faixa('topo') # cabeças com anéis
    for i,s in((0,-1),(seg,1)): R=np.array(P[i*8:i*8+8]); m=R.mean(0); d=np.array(pr); d=d/np.abs(d).max(0); uv=[(x+w*(.5+.42*q[0]),y+h2*(.5+.42*q[1])) for q in d]; idx=list(range(8)); f=[(0,1,2,7),(7,2,3,6),(6,3,4,5)]; o.add(R,[T*s]*8,uv,f if s<0 else [q[::-1] for q in f],np.array(co)*.92)
def cano(o,pts,rs,fx='casca',lados=10,n=5,cor=None,volta=False,vezes=1,tampa=True,up=(0,1,0),am=0.,umet=5.,inv=1): # tubo curvo com faixa em volta
    p,r=suaviza(pts,rs,n) if n>1 else (np.array(pts,float),np.array(rs if np.ndim(rs) else [rs]*len(pts),float)); T,N,B=quadros(p,up); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x0,y0,_,h=faixa(fx); m=.04*h; u0=rn.uniform(0,1); P=[];Nn=[];UV=[];F=[]; 
    for i in range(len(p)):
        for j in range(lados+1):
            a=j/lados*2*math.pi; d=N[i]*math.cos(a)+B[i]*math.sin(a); rr=r[i]*(1+am*math.sin(a*3+s[i]*2.3)+am*.6*math.sin(a*5-s[i]*4.1)); P.append(p[i]+d*rr); Nn.append(d); v=(j/lados*vezes); v=abs((v%2)-1) if vezes>1 else v; UV.append((u0+s[i]*inv/umet,y0+m+(h-2*m)*v))
    for i in range(len(p)-1):
        for j in range(lados): a=i*(lados+1)+j; b=a+1; c=b+lados+1; d=a+lados+1; F.append((a,b,c,d))
    co=cor or tom(); o.add(P,Nn,UV,F,co)
    if tampa and not volta:
        x,y,w,h2=faixa('topo') if fx.startswith(('tab','casca')) else faixa(fx)
        for i,sg in((0,-1),(len(p)-1,1)):
            R=[P[i*(lados+1)+j] for j in range(lados)]; uv=[((x+w*(.5+.42*math.cos(j/lados*2*math.pi)),y+h2*(.5+.42*math.sin(j/lados*2*math.pi))) if w<.2 else (x+.02+.01*math.cos(j),y+h2*(.5+.3*math.sin(j/lados*2*math.pi)))) for j in range(lados)]; f=[(0,j,j+1) for j in range(1,lados-1)]; o.add(R,[T[i]*sg]*lados,uv,[q[::-1] for q in f] if sg>0 else f,np.array(co)*.9) if 0 else o.add(R,[T[i]*sg]*lados,uv,[(0,j+1,j,j) for j in range(1,lados-1)] if sg<0 else [(0,j,j+1,j+1) for j in range(1,lados-1)],np.array(co)*.92)
def torno(o,perfil,pos=(0,0,0),fx='barro',lados=20,M=None,cor=None,rep=1.,vfix=None,a0=0,a1=2*math.pi): # perfil [(r,y)]
    M=np.eye(3) if M is None else np.asarray(M,float); pf=np.array(perfil,float); x0,y0,_,h=faixa(fx); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pf,axis=0),axis=1))]; s/=s[-1]; d=np.gradient(pf,axis=0); nr=np.c_[d[:,1],-d[:,0]]; nr/=np.maximum(np.linalg.norm(nr,axis=1),1e-9)[:,None]; P=[];N=[];UV=[];F=[]
    for i in range(len(pf)):
        for j in range(lados+1): a=a0+(a1-a0)*j/lados; c,q=math.cos(a),math.sin(a); P.append(np.array(pos)+M@A3(c*pf[i,0],pf[i,1],q*pf[i,0])); N.append(M@A3(c*nr[i,0],nr[i,1],q*nr[i,0])); v=s[i] if vfix is None else vfix[i]; UV.append((rep*(a-a0)/(2*math.pi),y0+h*(.05+.9*v)))
    for i in range(len(pf)-1):
        for j in range(lados): a=i*(lados+1)+j; F.append((a,a+lados+1,a+lados+2,a+1))
    o.add(P,N,UV,F,cor or tom(.05))
def cartao(o,c,ux,uy,nome,cor=(1,1,1),nor=None,rot=0,dob=0.,seg=1,topo_=False): # plano 2D (decalque, folha, franja)
    c=np.array(c,float);ux=np.array(ux,float);uy=np.array(uy,float); n=U3(np.cross(ux,uy)); x,y,w,h=faixa(nome); P=[];N=[];UV=[];F=[]; e=.004
    for i in range(seg+1):
        t=i/seg
        for s in(-1,1): P.append(c+ux*s+uy*(1-2*t)+n*dob*(t*t)); N.append(n if nor is None else nor); UV.append((x+e*w+(1-2*e)*w*(.5+.5*s),y+e*h+(1-2*e)*h*t))
    for i in range(seg): a=i*2; F.append((a,a+2,a+3,a+1))
    o.add(P,N,UV,F,cor)
def prego(o,p,n,r=.016,fx='ferro'): n=U3(n); t=U3(np.cross(n,(.3,.9,.2))); torno(o,[(r,0),(r*.85,r*.45),(0.001,r*.6)],p,fx,6,np.stack([t,n,np.cross(t,n)],1),(.7,.7,.72),rep=.05)
def argola(o,p,M,R=.05,r=.009,fx='bronze',lados=14): a=np.linspace(0,2*np.pi,lados+1); cano(o,[np.array(p)+M@A3(math.cos(t)*R,0,math.sin(t)*R) for t in a],r,fx,6,1,(.95,.95,.95),True,umet=3)
def cracas3(o,p,n,q=5,r=.03,esp=.10):
    n=U3(n); t=U3(np.cross(n,(.31,.2,.9))); b=np.cross(n,t)
    for i in range(q): a=rn.uniform(0,6.28); d=esp*math.sqrt(rn.random()); k=r*rn.uniform(.55,1.15); w=U3(n+rn.normal(size=3)*.18); u=U3(np.cross(w,t)); torno(o,[(k*1.15,-.01),(k*.95,k*.5),(k*.55,k*1.05),(k*.42,k*1.0),(k*.30,k*.55)],np.array(p)+t*math.cos(a)*d+b*math.sin(a)*d,'tab7',8,np.stack([u,w,np.cross(u,w)],1),(1.05,1.0,.92),rep=.12)
def lampadinha(o,p,r=.055,cor=(1,.85,.55)): # boia de vidro acesa numa redinha de corda
    x,y,w,h=faixa('janela'); P=[];N=[];UV=[];F=[]; L=10
    for i in range(7):
        t=i/6*math.pi
        for j in range(L+1): a=j/L*2*math.pi; d=A3(math.sin(t)*math.cos(a),math.cos(t),math.sin(t)*math.sin(a)); P.append(np.array(p)+d*r); N.append(d); UV.append((x+w*(.62+.10*math.cos(a)*math.sin(t)),y+h*(.34+.10*math.cos(t))))
    for i in range(6):
        for j in range(L): a=i*(L+1)+j; F.append((a,a+1,a+L+2,a+L+1))
    o.add(P,N,UV,F,cor)
    for a in(0,math.pi/2): cano(o,[np.array(p)+A3(math.sin(t)*math.cos(a),math.cos(t),math.sin(t)*math.sin(a))*r*1.06 for t in np.linspace(0,2*np.pi,9)],.0055,'corda',4,1,(.8,.8,.8),True,umet=3)
# ================= casa do casco virado =================
def casa():
    o=Obra('casa0'); ZF=5.0; ZT=-4.75
    # vigas de base, postes tortos e assoalho
    for s in(1,-1):
        barra(o,(s*1.62,.12,ZT-.15),(s*1.62,.10,ZF+.2),.30,.26,'tab2',seg=5,empeno=.02)
        for z in(ZT,-2.4,.1,2.6,ZF-.05): cano(o,[(s*1.66,-.5,z),(s*(1.68+rn.uniform(-.02,.03)),1.1,z+rn.uniform(-.05,.05)),(s*1.60,2.62,z+rn.uniform(-.04,.04))],[.17,.145,.125],'casca',9,3,am=.05,cor=(.92,.9,.86)); torno(o,[(.19,-.1),(.21,.05),(.18,.16),(.16,.18)],(s*1.67,.0,z),'corda',10,rep=.45)
        z=ZT+.12; i=0
        while z<ZF-.1: # paredes de tábuas em pé, com alturas e tons diferentes
            w=rn.uniform(.17,.25); f=rn.choice(['tab0','tab1','tab2','tab1','tab3','tab7','tab6'],p=[.24,.22,.16,.12,.10,.06,.10]); barra(o,(s*(1.60+rn.uniform(-.012,.02)),.14+rn.uniform(-.05,.03),z+w/2),(s*(1.56+rn.uniform(-.012,.02)),2.55+rn.uniform(-.06,.08),z+w/2+rn.uniform(-.02,.02)),w,.045,f,(s,0,0),seg=2,empeno=.012,serra=.004); 
            if i%2==0: prego(o,(s*1.64,.24,z+w/2),(s,0,0)); prego(o,(s*1.605,2.35,z+w/2),(s,0,0))
            z+=w+rn.uniform(.004,.018); i+=1
        for y in(.62,1.95): barra(o,(s*1.665,y,ZT),(s*1.66,y+rn.uniform(-.04,.04),ZF),.13,.07,'tab2',(s,0,0),seg=4,empeno=.01)
    o.add([(-1.5,.1,ZT+.1),(1.5,.1,ZT+.1),(1.5,2.9,ZT+.1),(-1.5,2.9,ZT+.1)],[(0,0,-1)]*4,[(0,.09),(.7,.09),(.7,.11),(0,.11)],[(0,3,2,1)],(.12,.1,.1))
    for s in(1,-1): o.add([(s*1.5,.1,ZT+.1),(s*1.5,.1,ZF-.1),(s*1.5,2.9,ZF-.1),(s*1.5,2.9,ZT+.1)],[(s,0,0)]*4,[(0,.09),(1,.09),(1,.11),(0,.11)],[(0,3,2,1) if s<0 else (0,1,2,3)],(.12,.10,.1))
    # frente e fundo: tábuas deitadas, porta redonda em cima, vigia
    for zz,sg in((ZF,1),(ZT,-1)):
        y=.16; k=0
        while y<3.0:
            h=rn.uniform(.17,.23); hw=1.56 if y<2.5 else 1.56-(y-2.5)*1.1; f=rn.choice(['tab1','tab0','tab2','tab7'],p=[.4,.3,.2,.1]); 
            seg_=[(-hw,hw)]
            if sg>0 and y<2.12: seg_=[(-hw,-1.10),(-.10,hw)]
            for a,b in seg_: barra(o,(a,y+h/2,zz+rn.uniform(-.01,.012)),(b,y+h/2+rn.uniform(-.012,.012),zz+rn.uniform(-.01,.012)),h,.05,f,(0,0,sg),seg=3,empeno=.008); [prego(o,(x,y+h/2,zz+sg*.03),(0,0,sg)) for x in(a+.07,b-.07)]
            y+=h+.006; k+=1
    px,pw=-.60,.94; zp=ZF+.045
    for i in range(5): # porta de cinco tábuas vermelhas com topo em arco
        x=px-pw/2+pw*(i+.5)/5; t=(x-px)/(pw/2); barra(o,(x,.20,zp),(x+rn.uniform(-.004,.004),1.86+.22*math.sqrt(max(0,1-t*t*.92)),zp+rn.uniform(-.005,.005)),pw/5-.006,.055,'tab4',(0,0,1),seg=2,serra=.0)
    ar=[(px+math.cos(a)*(pw/2+.075),1.82+math.sin(a)*.36,zp+.01) for a in np.linspace(math.pi,0,9)]; cano(o,[(px-pw/2-.075,.12,zp+.01),(px-pw/2-.075,1.0,zp+.01)]+ar+[(px+pw/2+.075,1.0,zp+.01),(px+pw/2+.075,.12,zp+.01)],.068,'tab2',8,2,(.95,.9,.85),umet=4,up=(0,0,1))
    for y in(.55,1.55): # dobradiças em gancho
        barra(o,(px-pw/2+.0,y,zp+.036),(px+pw*.26,y+.015,zp+.036),.075,.016,'ferro',(0,0,1),(.9,.9,.95),seg=2,ponta=(1,.45)); torno(o,[(.028,-.06),(.032,-.055),(.032,.055),(.028,.06)],(px-pw/2-.012,y,zp+.045),'ferro',8,rep=.1); [prego(o,(px-pw/2+.08+.17*j,y+.004*j,zp+.045),(0,0,1),.013) for j in range(4)]; cano(o,[(px+pw*.26,y+.015,zp+.036),(px+pw*.34,y+.05,zp+.038),(px+pw*.30,y+.09,zp+.038),(px+pw*.255,y+.065,zp+.038)],[.012,.011,.008,.005],'ferro',5,3,(.9,.9,.95),umet=3)
    argola(o,(px+pw*.36,1.02,zp+.055),rotm((80,0,0)).astype(float),.062,.010); torno(o,[(.05,0),(.055,.012),(.03,.022),(.001,.03)],(px+pw*.36,1.085,zp+.03),'bronze',12,rotm((90,0,0)),rep=.12)
    x,y,w,h=faixa('simbolo'); cartao(o,(px,1.58,zp+.0335),(.20,0,0),(0,.20,0),'simbolo')
    vx,vy=.78,1.52 # vigia grande com moldura de bronze
    a=np.linspace(0,2*np.pi,25); cano(o,[(vx+math.cos(t)*.40,vy+math.sin(t)*.40,ZF+.05) for t in a],.062,'bronze',8,1,(1,1,1),True,umet=3,up=(0,0,1)); cano(o,[(vx+math.cos(t)*.335,vy+math.sin(t)*.335,ZF+.075) for t in a],.022,'bronze',6,1,(.8,.8,.8),True,umet=3,up=(0,0,1)); cartao(o,(vx,vy,ZF+.055),(.345,0,0),(0,.345,0),'janela',(1.,.95,.85)); [prego(o,(vx+math.cos(t)*.40,vy+math.sin(t)*.40,ZF+.108),(0,0,1),.022,'bronze') for t in np.arange(10)/10*6.283]
    for s in(1,-1): # janelinhas laterais
        for z in(-1.2,2.0): cano(o,[(s*1.66,1.42+math.cos(t)*.26,z+math.sin(t)*.26) for t in np.linspace(0,2*np.pi,17)],.042,'bronze',6,1,(.9,.9,.9),True,umet=3,up=(1,0,0)); cartao(o,(s*1.668,1.42,z),(0,0,-s*.235),(0,.235,0),'janela',(1.,.92,.8))
    # batente, degraus, tapete de corda
    for i,(z,y,w) in enumerate(((ZF+.32,.10,.42),(ZF+.70,-.02,.36))): barra(o,(px-.72,y,z),(px+.74,y+.01,z+.02),w,.09,'tab1',seg=3,empeno=.008); [cano(o,[(px+sx*.6,-.4,z),(px+sx*.6,y-.03,z)],.055,'casca',7,1) for sx in(1,-1)]
    # ---- telhado: casco virado, tábuas trincadas (uma sobre a outra) ----
    Z=np.array([-5.5,-5.2,-3.6,-1.8,0,1.8,3.6,4.9,5.9,6.6,7.0]); W=np.array([1.62,1.74,2.02,2.14,2.18,2.14,2.0,1.68,1.12,.52,.12]); E=np.array([2.52,2.46,2.38,2.34,2.33,2.36,2.44,2.60,2.92,3.38,3.86]); K=np.array([3.98,4.10,4.32,4.40,4.42,4.42,4.44,4.52,4.72,5.02,5.40]); zs=np.linspace(-5.5,7.0,24); wi=lambda z:np.interp(z,Z,W); ei=lambda z:np.interp(z,Z,E); ki=lambda z:np.interp(z,Z,K); sm=lambda f,z:(f(z-.5)+2*f(z)+f(z+.5))/4
    def casco(z,t,off=0.): # t 0 = beiral, 1 = quilha
        a=t*math.pi/2; w,e,k=sm(wi,z),sm(ei,z),sm(ki,z); x=w*math.cos(a)**.82; y=e+(k-e)*math.sin(a)**.92; n=U3(A3(math.cos(a)*(k-e),math.sin(a)*w,0)); return A3(x,y,z)+n*off,n
    NS=9
    for s in(1,-1):
        for q in range(NS):
            t0,t1=q/NS-.02,(q+1)/NS+.035; f=['tab6','tab2','tab0','tab2','tab3','tab0','telha','telha','telha'][q]; tel=f=='telha'; f2=f; cor=np.array(tom(.10)); x0,y0,_,h=faixa(f); u0=rn.random(); P=[];N=[];UV=[];F=[]; tel_r=[(0,.36),(.33,.70),(.66,1.0)][q-6] if tel else None; prof=[(t0,.045+.0),(t0,.085),(t0+.006,.092),((t0+t1)/2,.075),(t1,.045)]; vs=[0,.05,.10,.52,1.]
            for i,z in enumerate(zs):
                for j,(tt,of) in enumerate(prof): p,n=casco(z,min(max(tt,0),1),of); 
                for j,(tt,of) in enumerate(prof):
                    p,n=casco(z,min(max(tt,0),1),of+.006*math.sin(z*1.7+q)); nn=n if j>=2 else U3(n*.4+A3(.5,-1,0)); P.append(A3(s*p[0],p[1],p[2])); N.append(A3(s*nn[0],nn[1],nn[2])); v=vs[j]; UV.append((u0+z*PXM/2048*(1 if not tel else .82),y0+h*(.05+.9*(1-v) if not tel else 1-(tel_r[0]+(tel_r[1]-tel_r[0])*v)*.98-.01)))
            m=len(prof)
            for i in range(len(zs)-1):
                for j in range(m-1): a=i*m+j; g=(a,a+1,a+m+1,a+m); F.append(g if s>0 else g[::-1])
            o.add(P,N,UV,F,cor)
            if q<6:
                for z in np.arange(-5.1,6.0,.92)+rn.uniform(-.1,.1): p,n=casco(z,t0+.045,.082); prego(o,(s*p[0],p[1],p[2]),(s*n[0],n[1],n[2]),.02)
        # forro escuro por dentro e beiral de madeira com cavernas aparecendo
        P=[];N=[];UV=[];F=[]
        for z in zs:
            for tt in(0,.35,.7,1.): p,n=casco(z,tt,.0); P.append((s*p[0],p[1],p[2])); N.append((-s*n[0],-n[1],0)); UV.append((z*.2,.09+tt*.03))
        for i in range(len(zs)-1):
            for j in range(3): a=i*4+j; g=(a,a+4,a+5,a+1); F.append(g if s>0 else g[::-1])
        o.add(P,N,UV,F,(.32,.27,.24))
        cano(o,[A3(s*casco(z,0,.06)[0][0],casco(z,0,.06)[0][1]-.03,z) for z in zs],.082,'tab3',8,1,(.95,.92,.88),umet=4)
        for z in np.arange(-4.9,5.6,1.02): p,_=casco(z,.0,0); barra(o,(s*(p[0]-.55),p[1]+.16,z),(s*(p[0]+.17),p[1]-.10+rn.uniform(-.02,.02),z),.10,.12,'tab2',seg=1,ponta=(1,.85))
    # quilha que sobe na proa em voluta, com lampião pendurado
    kq=[(0,ki(z)+.10,z) for z in np.linspace(-5.65,5.6,9)]+[(0,5.02,6.45),(0,5.62,7.10),(0,6.30,7.40),(0,6.86,7.22),(0,7.0,6.80),(0,6.80,6.52),(0,6.56,6.62),(0,6.58,6.82)]; cano(o,kq,[.12]*9+[.15,.16,.145,.12,.095,.075,.06,.045],'tab2',9,3,(1,.95,.9),umet=4); 
    for yy,zz in((5.55,7.05),(6.1,7.37)): cano(o,[(math.cos(t)*.175,yy+.05*math.sin(t),zz+math.sin(t)*.17) for t in np.linspace(0,2*np.pi,13)],.028,'bronze',6,1,(1,1,1),True,umet=3)
    cano(o,[(0,6.52,6.80),(.01,6.2,6.82),(0,5.98,6.80)],.014,'corda',5,2); torno(o,[(.03,.30),(.07,.27),(.12,.20),(.10,.18)],(0,5.70,6.80),'bronze',10,rep=.2); torno(o,[(.12,-.02),(.13,.02),(.10,.05)],(0,5.66,6.80),'bronze',10,rep=.2); lampadinha(o,(0,5.80,6.80),.095); [cano(o,[(math.cos(a)*.115,5.66,6.80+math.sin(a)*.115),(math.cos(a)*.115,5.9,6.80+math.sin(a)*.115)],.009,'ferro',4,1,umet=3) for a in(.4,2.0,3.5,5.1)]
    # popa: espelho de tábuas
    for i in range(7): x=-1.35+.45*i; h=casco(-5.45,math.acos(min(1,abs(x)/1.70))/(math.pi/2)*.98)[0][1]; barra(o,(x,2.42,-5.42),(x,max(2.62,h),-5.42),.44,.06,rn.choice(['tab4','tab7','tab0']),(0,0,-1),seg=1)
    # empena da frente, sob a proa: tábuas em pé, respiro de bronze e a marca do faroleiro
    for i in range(9): x=-1.42+.355*i; h=casco(4.98,math.acos(min(1,abs(x)/1.62))/(math.pi/2)*.985)[0][1]; barra(o,(x,2.60,ZF+.03),(x,max(2.75,h+.02),ZF+.03),.345,.05,['tab1','tab7','tab0','tab3'][(i*3)%4],(0,0,1),seg=1); prego(o,(x,2.70,ZF+.057),(0,0,1))
    barra(o,(-1.62,2.62,ZF+.08),(1.62,2.62,ZF+.08),.16,.10,'tab2',(0,0,1),seg=2); cano(o,[(math.cos(t)*.21,3.45+math.sin(t)*.21,ZF+.07) for t in np.linspace(0,2*np.pi,17)],.036,'bronze',6,1,(1,1,1),True,umet=3,up=(0,0,1)); cartao(o,(0,3.45,ZF+.075),(.185,0,0),(0,.185,0),'janela',(1,.95,.85),(0,0,1))
    # chaminé de cobre com remendo, chapéu e tirantes
    cano(o,[(1.05,3.6,-2.0),(1.05,4.9,-2.0),(1.10,5.35,-2.02),(1.32,5.72,-2.05),(1.40,6.05,-2.05)],[.17,.165,.17,.16,.16],'bronze',12,4,(.85,.95,.9),umet=3); [cano(o,[(cx+math.cos(t)*rr,cy,-2.0+dz+math.sin(t)*rr) for t in np.linspace(0,2*np.pi,15)],.030,'ferro',6,1,(1,1,1),True,umet=3) for cx,cy,dz,rr in((1.05,4.25,0,.18),(1.05,4.86,0,.178),(1.38,5.95,-.05,.17))]; torno(o,[(.30,.0),(.31,.02),(.16,.16),(.001,.22)],(1.41,6.20,-2.05),'bronze',12,rep=.6,cor=(.8,.95,.88)); [barra(o,(1.41+dx,6.02,-2.05+dz),(1.41+dx*1.3,6.24,-2.05+dz*1.3),.03,.014,'ferro',seg=1) for dx,dz in((.14,0),(-.14,0),(0,.14))]
    # fiada de boias acesas na frente, rede com cortiças numa lateral, remos, boia salva-vidas e rolo de corda
    pf=[(-1.75+.5*i,2.62-.20*math.sin(i/7*math.pi)-.02*(i%2),ZF+.42) for i in range(8)]; cano(o,pf,.011,'corda',5,4,umet=3); [ (cano(o,[pf[i],(pf[i][0],pf[i][1]-.09,pf[i][2])],.007,'corda',4,1,umet=3),lampadinha(o,(pf[i][0],pf[i][1]-.15,pf[i][2]),.062,(1,.85,.55) if i%2 else (.55,1,.95))) for i in range(1,7)]
    for i in range(9): # rede em losangos
        for sg in(1,-1): z0=-4.2+.24*i; cano(o,[(1.78,2.22-.0,z0+(0 if sg>0 else .0)),(1.80,1.55,z0+sg*.32),(1.83,.85,z0+sg*.10),(1.86,.38+.06*math.sin(i*2),z0+sg*.36)],.008,'corda',4,3,(.8,.85,.8),umet=3,tampa=False)
    cano(o,[(1.78,2.24,-4.35),(1.79,2.16,-3.2),(1.78,2.25,-2.0)],.018,'corda',5,4,umet=3); [torno(o,[(.02,-.045),(.05,-.035),(.055,0),(.05,.035),(.02,.045)],(1.80,2.19+.03*math.cos(i),-4.2+.36*i),rn.choice(['tab4','tab7','tab5']),9,rotm((90,0,0)),rep=.15) for i in range(7)]
    for i,(z,a) in enumerate(((3.55,.10),(3.95,-.07))): b=A3(-1.92,.02,z);t=A3(-1.74,2.45,z+a*2.2); cano(o,[b+(t-b)*.24,t],[.032,.028],'tab0',7,2,umet=4); barra(o,b,b+(t-b)*.30,.18,.030,['tab3','tab4'][i],(-1,0,0),seg=3,ponta=(.75,1)); 
    cb=A3(-1.72,1.35,.45); cano(o,[cb+A3(0,math.cos(t)*.29,math.sin(t)*.29) for t in np.linspace(0,2*np.pi,21)],.072,'lona',9,1,(1,1,1),True,umet=1.7,up=(1,0,0)); cano(o,[cb+A3(-.03,math.cos(t)*(.375+.02*math.cos(t*4)),math.sin(t)*(.375+.02*math.cos(t*4))) for t in np.linspace(0,2*np.pi,25)],.012,'corda',5,1,(1,1,1),True,umet=3,up=(1,0,0))
    for k in range(4): cano(o,[(1.95+math.cos(t)*(.24-.02*k),.06+.05*k,1.2+math.sin(t)*(.24-.02*k)) for t in np.linspace(0,2*np.pi,15)],.030,'corda',6,1,None,True,umet=3)
    # musgo, cracas, algas penduradas e capim no pé: a natureza tomando conta
    for i in range(26): s=rn.choice([1,-1]); z=rn.uniform(-5,5.6); t=rn.uniform(.05,.92); p,n=casco(z,t,.10); n=A3(s*n[0],n[1],0); u=U3(np.cross((0,0,1),n)); r=rn.uniform(.18,.42); an=rn.uniform(0,6.28); a_=u*math.cos(an)+A3(0,0,1)*math.sin(an); cartao(o,(s*p[0],p[1],z),a_*r,np.cross(n,a_)*r,'musgo' if i%3 else 'cracas',tom(.15),n)
    for i in range(11): s=rn.choice([1,-1]); z=rn.uniform(-5,5.2); p,n=casco(z,rn.uniform(.45,.95),.09); cracas3(o,(s*p[0],p[1],z),(s*n[0],n[1],0),6,.040,.20)
    for s in(1,-1):
        for z in np.arange(-5.0,5.6,.62): w=rn.uniform(.26,.42); h=rn.uniform(.18,.40); p,_=casco(z+w,0,.13); cartao(o,(s*p[0],p[1]-.06-h,z+w),(0,0,-s*w),(0,h,0),'franja3' if rn.random()<.75 else 'franja4',tom(.18),(s,.2,0))
    for i in range(16): s=rn.choice([1,-1]); cartao(o,(s*1.695,rn.uniform(.18,.40),rn.uniform(-4.5,4.6)),(0,0,-s*rn.uniform(.16,.34)),(0,rn.uniform(.12,.26),0),'musgo' if i%2 else 'cracas',tom(.15),(s,0,0))
    o.col=[['b',0,0,1.9,5.2,0,-1,4.3]]; return o
# ================= mangue-lanterna =================
def arvore():
    o=Obra('mangue'); rr=np.random.default_rng(8); C=(1.0,.98,.95)
    # tronco: três fustes torcidos que viram um; raízes escoras arqueadas
    top=A3(.25,6.2,-.1)
    for k in range(3):
        a0=k*2.094+.4; pts=[]; rs=[]
        for i in range(9): t=i/8; a=a0+t*3.3; w=.34*(1-t)**1.2+.10; pts.append(A3(math.cos(a)*w+.25*t*t,1.0+5.3*t,math.sin(a)*w-.1*t)); rs.append(.40-.20*t+.04*math.sin(t*9+k))
        pts=[pts[0]*A3(.35,0,.35)+A3(0,.48,0)]+pts; rs=[.05]+rs; cano(o,pts,rs,'casca',14,3,C,am=.075,vezes=2)
    for k in range(11):
        a=k/11*2*math.pi+rr.uniform(-.16,.16); R=rr.uniform(1.7,2.9); h=rr.uniform(1.35,2.6); d=A3(math.cos(a),0,math.sin(a)); t=A3(-d[2],0,d[0]); b=rr.uniform(-.35,.35); r0=rr.uniform(.13,.22); fim=d*R+t*b
        cano(o,[d*.16+A3(0,h+.55,0),d*.62+A3(0,h+.12,0),d*R*.62+t*b*.4+A3(0,h*.62,0),d*R*.90+t*b*.8+A3(0,.30,0),fim+A3(0,-.55,0)],[r0*1.25,r0,r0*.82,r0*.78,r0*.62],'casca',9,4,C,am=.07)
        if k%2==0: q=d*R*.62+t*b*.4+A3(0,h*.62,0); e=q+d*rr.uniform(.35,.7)+t*rr.choice([-1,1])*rr.uniform(.4,.8); cano(o,[q,(q+e)/2+A3(0,.10,0),A3(e[0],.18,e[2]),A3(e[0]*1.02,-.4,e[2]*1.02)],[r0*.62,r0*.55,r0*.46,r0*.34],'casca',7,3,C,am=.07)
        for y in(.35,.7,1.05): 
            if rr.random()<.75: q=d*(R*(.90-.28*(y-.3)))+t*b*.7+A3(0,y,0); cracas3(o,q+d*r0*.7,d+A3(0,.3,0),5,.045,.12)
    # galhos principais, secundários e um quebrado
    pont=[]; copa=[]
    for k in range(8):
        a=k*2.4+.3; y0=4.4+.28*k; d=A3(math.cos(a),0,math.sin(a)); L=rr.uniform(2.3,3.5)*(1-.04*k); b0=A3(.1,y0,0)+d*.12; m1=b0+d*L*.42+A3(0,.75,0); m2=b0+d*L*.78+A3(0,1.0,0)+A3(-d[2],0,d[0])*rr.uniform(-.5,.5); e=b0+d*L+A3(0,1.55,0)+A3(-d[2],0,d[0])*rr.uniform(-.7,.7); r0=.19-.010*k
        cano(o,[b0,m1,m2,e],[r0,r0*.72,r0*.46,r0*.16],'casca',8,4,C,am=.06); copa+=[(e,1.15),(m2+A3(0,.35,0),.95)]; pont+=[m1,m2]
        for s in(1,-1): t=A3(-d[2],0,d[0])*s; q=m1*.45+m2*.55; e2=q+t*rr.uniform(.8,1.3)+d*.5+A3(0,rr.uniform(.3,.8),0); cano(o,[q,(q+e2)/2+A3(0,.16,0),e2],[r0*.42,r0*.30,r0*.08],'casca',6,3,C); copa.append((e2,.85)); pont.append((q+e2)/2)
    cano(o,[(.2,3.55,.1),(.75,3.95,.75),(1.02,4.02,1.02)],[.17,.135,.12],'casca',8,3,C,am=.06); 
    for i in range(5): a=i*1.25; cano(o,[(1.0+.04*math.cos(a),4.02+.05*math.sin(a),1.0),(1.10+.06*math.cos(a),4.06+.08*math.sin(a)+.03*(i%2),1.12+.03*i)],[.035,.004],'tab0',4,1,umet=4) # lascas
    cano(o,[(.25,6.1,-.1),(.45,7.1,.1),(.35,7.9,-.1)],[.20,.13,.03],'casca',8,4,C); copa+=[(A3(.35,8.1,-.1),1.1),(A3(.4,7.3,.1),1.1)]
    for i,(y,a,r) in enumerate(((2.15,.7,.24),(2.42,.95,.19),(2.7,.62,.15),(3.3,3.4,.2),(3.55,3.7,.14))): # fungos-prateleira
        d=A3(math.cos(a),0,math.sin(a)); t=A3(-d[2],0,d[0]); torno(o,[(r*.05,-.05),(r*.6,-.035),(r,.0),(r*.92,.025),(r*.4,.045),(.001,.05)],d*(.44-.03*i*.5)+A3(.06,y,0),'telha',9,np.stack([d,A3(0,1,0),-t],1),(1.25,1.0,.8),rep=.18,a0=-1.7,a1=1.7)
    for y,r in((1.62,.56),(1.70,.55)): cano(o,[(math.cos(t)*r+.03,y+.03*math.sin(t*2),math.sin(t)*r) for t in np.linspace(0,2*np.pi,19)],.030,'corda',6,1,None,True,umet=3) # a vila amarra uma corda e um lampião em cada mangue
    cano(o,[(.55,1.62,.12),(.60,1.45,.14),(.60,1.36,.14)],.013,'corda',5,1,umet=3); lampadinha(o,(.62,1.24,.14),.105); 
    for i in range(9): a=rr.uniform(0,6.28); y=rr.uniform(1.2,4.2); d=A3(math.cos(a),0,math.sin(a)); r=rr.uniform(.18,.34); cartao(o,d*(.50-.03*y)+A3(.05,y,0),A3(d[2],0,-d[0])*r,(0,r*1.2,0),'musgo',tom(.15),d)
    # copa: ramos de folhas em planos 2D com normal arredondada, e algas penduradas
    o.p('copa',folha=True); cen=A3(.2,6.6,0)
    for c,R in copa:
        for i in range(int(13*R)):
            u=rr.uniform(-.35,1); a=rr.uniform(0,6.28); q=math.sqrt(1-min(1,u*u)); d=A3(q*math.cos(a),u*.75,q*math.sin(a)); p=np.array(c)+d*R*rr.uniform(.35,.95); cai=U3(d*1.0+A3(0,-.55,0)+rr.normal(size=3)*.25); la=U3(np.cross(cai,A3(rr.normal(),1.2,rr.normal()))); s=rr.uniform(.50,.78); nor=U3((p-cen)*A3(1,1.3,1)); cartao(o,p,la*s*.5*1.0,-cai*s,'folha1' if rr.random()<.5 else 'folha2',tom(.16,.07),nor,dob=.12*s,seg=2)
    for p in pont:
        for _ in range(2): a=rr.uniform(0,3.14); w=rr.uniform(.22,.40); h=rr.uniform(.40,.85); q=p+A3(rr.uniform(-.2,.2),0,rr.uniform(-.2,.2)); cartao(o,(q[0],q[1]-h+.05,q[2]),(math.cos(a)*w,0,math.sin(a)*w),(0,h,0),'franja3' if rr.random()<.8 else 'franja4',tom(.15),U3((p-cen)+A3(0,1.5,0)),seg=2)
    o.col=[['c',0,0,.62,-1,6.0]]; return o
# ================= cinco objetos =================
def caixote():
    o=Obra('caixote'); a=.40; f=['tab1','tab0','tab3','tab0','tab4','tab1']
    for ei in range(3): # seis faces de quatro tábuas
        for s in(1,-1):
            n=np.zeros(3);n[ei]=s; u=np.zeros(3);u[(ei+1)%3]=1; v=np.zeros(3);v[(ei+2)%3]=1
            if ei==0: u,v=A3(0,0,1),A3(0,1,0)
            if ei==2: u,v=A3(1,0,0),A3(0,1,0)
            for i in range(4): w=2*(a-.02)/4; c=n*(a-.035)+v*(-(a-.02)+w*(i+.5)); barra(o,c-u*(a-.03),c+u*(a-.03),w-.007,.034,rn.choice(['tab1','tab0','tab1','tab3','tab7']) if ei!=1 else 'tab0',n,seg=2,empeno=.004)
            if ei!=1: barra(o,n*(a-.008)-u*(a-.10)-v*(a-.10),n*(a-.008)+u*(a-.10)+v*(a-.10),.085,.028,'tab2',n,seg=2)
    q=a-.028
    for x in(1,-1):
        for z in(1,-1): barra(o,(x*q,-a,z*q),(x*q,a,z*q),.095,.095,'tab2',(1,0,0),seg=2,ch=.014)
        for y in(1,-1): barra(o,(x*q,y*q,-a+.07),(x*q,y*q,a-.07),.086,.086,'tab2',seg=2,ch=.012); barra(o,(-a+.07,y*q,x*q),(a-.07,y*q,x*q),.086,.086,'tab2',seg=2,ch=.012)
    for x in(1,-1):
        for y in(1,-1):
            for z in(1,-1): # cantoneiras com rebites
                for n in(A3(x,0,0),A3(0,0,z)): p=A3(x*q,y*(a-.055),z*q)+n*.051; barra(o,p-A3(0,.05,0),p+A3(0,.05,0),.088,.007,'ferro',n,(.85,.85,.9),seg=1,ch=.002); prego(o,p+n*.004+A3(0,.026,0),n,.010); prego(o,p+n*.004-A3(0,.026,0),n,.010)
    for x in(1,-1): cano(o,[(x*(a+.012),.10,-.13),(x*(a+.050),.03,-.10),(x*(a+.062),-.03,0),(x*(a+.050),.03,.10),(x*(a+.012),.10,.13)],.0165,'corda',6,4,umet=3); [torno(o,[(.026,-.02),(.034,0),(.026,.02)],(x*(a+.016),.10,zz),'corda',8,rotm((0,0,90)),rep=.2) for zz in(-.13,.13)]
    cartao(o,(-.12,.08,a+.010),(.13,0,0),(0,.13,0),'simbolo',(.9,.9,.9),(0,0,1)); cartao(o,(.2,-.27,a+.015),(.11,0,0),(0,.09,0),'cracas',(1,1,1),(0,0,1)); cartao(o,(-.24,a-.012,-.16),(.13,0,0),(0,0,-.13),'musgo',(1,1,1),(0,1,0)); cracas3(o,(.30,-.31,a+.02),(0,0,1),5,.018,.05); return o
def barril():
    o=Obra('barril'); H=.92; n=15; raio=lambda y:.292+.072*math.cos((y/H*2)*math.pi/2*.93)
    for k in range(n): # aduelas curvas separadas
        a=k/n*2*math.pi; w=2*math.pi/n; f=rn.choice(['tab0','tab2','tab0','tab1']); x0,y0,_,h=faixa(f); u0=rn.random(); P=[];N=[];UV=[];F=[]; dr=rn.uniform(-.003,.004); m=7
        for i in range(m):
            y=-H/2+H*i/(m-1); r=raio(y)+dr
            for j,(t,e) in enumerate(((-.5,-.020),(-.485,-.004),(-.40,.0),(0,.0025),(.40,.0),(.485,-.004),(.5,-.020))): b=a+t*w; d=A3(math.cos(b),0,math.sin(b)); P.append(d*(r+e)+A3(0,y,0)); nb=a+t*w*1.15; N.append(U3(A3(math.cos(nb),.5*(y/H),math.sin(nb)))); UV.append((u0+y*PXM/2048,y0+h*(.05+.9*(t+.5))))
        for i in range(m-1):
            for j in range(6): b=i*7+j; F.append((b,b+7,b+8,b+1))
        o.add(P,N,UV,F,tom(.12))
    for y,w in((-.36,.055),(-.17,.05),(.17,.05),(.36,.055)): r=raio(y)+.006; r1=raio(y-w/2)+.006;r2=raio(y+w/2)+.006; torno(o,[(r1-.004,y-w/2),(r1+.004,y-w/2+.004),(r+.0045,y),(r2+.004,y+w/2-.004),(r2-.004,y+w/2)],(0,0,0),'ferro',26,rep=.75,cor=(.95,.92,.95)); prego(o,(r+.004,y,0),(1,0,0),.014)
    for s in(1,-1): # tampas de tábuas rebaixadas e borda
        torno(o,[(raio(H/2)-.02,s*H/2),(raio(H/2)-.036,s*H/2),(raio(H/2)-.04,s*(H/2-.045))][::s],(0,0,0),'tab2',22,rep=.6)
        for i in range(5): x=-.205+.1025*i; l=math.sqrt(max(.01,.272**2-x*x)); barra(o,(x,s*(H/2-.045),-l),(x,s*(H/2-.045),l),.099,.022,rn.choice(['tab0','tab1']),(0,s,0),seg=1)
    torno(o,[(.036,0),(.040,.018),(.028,.034),(.001,.038)],(0,.02,raio(0)-.002),'tab7',10,rotm((90,0,0)),rep=.1); cartao(o,(0,-.02,-raio(0)-.008),(-.12,0,0),(0,.12,0),'simbolo',(.95,.95,.95),(0,0,-1)); a=2.2; cracas3(o,A3(math.cos(a)*.315,-.33,math.sin(a)*.315),A3(math.cos(a),0,math.sin(a)),7,.020,.07)
    cano(o,[(math.cos(t)*(raio(.27)+.012),.27+.006*math.sin(t*3),math.sin(t)*(raio(.27)+.012)) for t in np.linspace(0,2*np.pi,21)],.012,'corda',5,1,None,True,umet=3); return o
PV=[(.001,-.34),(.13,-.34),(.145,-.325),(.20,-.20),(.245,-.04),(.235,.10),(.175,.21),(.105,.265),(.088,.30),(.098,.345),(.128,.375),(.120,.382),(.082,.35),(.072,.30),(.09,.25),(.15,.18),(.21,.08),(.22,-.04),(.175,-.19),(.12,-.31),(.001,-.315)]
VV=[.97,.97,1.,0.,1.,0.,1.,.94,.97,1.,.94,.97]+[.03]*9 # vai e volta na faixa pintada: cada trecho do bojo mostra uma fileira inteira de losangos
def anfora():
    o=Obra('anfora'); torno(o,PV,(0,0,0),'barro',24,rep=.5,vfix=VV)
    for s in(1,-1): cano(o,[(s*.095,.325,0),(s*.175,.335,0),(s*.225,.25,0),(s*.215,.135,0)],[.019,.020,.019,.022],'barro',7,4,(.9,.88,.85),umet=3)
    cano(o,[(math.cos(t)*.098,.285,math.sin(t)*.098) for t in np.linspace(0,2*np.pi,15)],.013,'corda',5,1,None,True,umet=3); cano(o,[(.0,.285,.105),(.01,.22,.165),(-.005,.16,.205)],[.010,.010,.006],'corda',5,2,umet=3); cartao(o,(.0,-.27,.190),(.08,0,0),(0,.07,.035),'cracas',(1,1,1),(0,-.3,1)); cracas3(o,(.12,-.25,.11),(.7,-.3,.6),5,.016,.05); return o
def cacos(): # a ânfora já quebrada: 9 pedaços com espessura para voarem quando ela estoura
    o=Obra('cacos'); rg=np.random.default_rng(2); fo=np.array(PV[:12]); 
    faixas=[(0,4),(3,6),(5,9),(8,11)]; k=0
    for (i0,i1),n in zip(faixas,(2,3,3,1)):
        for j in range(n):
            a0=j/n*2*math.pi+i0*.5; a1=a0+2*math.pi/n; pf=[(r,y) for r,y in fo[i0:i1+1]]; c=np.mean([(math.cos((a0+a1)/2)*r*(.8 if n>1 else 0),y,math.sin((a0+a1)/2)*r*(.8 if n>1 else 0)) for r,y in pf],0); o.p('caco%d'%k,tuple(float(x) for x in c)); torno(o,pf,(0,0,0),'barro',max(6,24//n),vfix=VV[i0:i1+1],a0=a0,a1=a1,rep=.5); torno(o,[(max(.001,r-.022),y+.004) for r,y in pf][::-1],(0,0,0),'barro',max(6,24//n),vfix=[.3]*len(pf),a0=a0,a1=a1,cor=(.8,.75,.7))
            for a in((a0,a1) if n>1 else ()): d=A3(math.cos(a),0,math.sin(a)); P=[]; [P.extend([d*r+A3(0,y,0),d*max(.001,r-.022)+A3(0,y+.004,0)]) for r,y in pf]; t=A3(-d[2],0,d[0])*(1 if a==a1 else -1); F=[(2*i,2*i+1,2*i+3,2*i+2) if a==a0 else (2*i+1,2*i,2*i+2,2*i+3) for i in range(len(pf)-1)]; o.add(P,[t]*len(P),[(.3+p[1],FX['barro'][1]/2048+.004+.002*(i%2)) for i,p in enumerate(P)],F,(1.05,.85,.7))
            k+=1
    return o
def lampiao():
    o=Obra('poste_lampiao'); cano(o,[(0,-.5,0),(.03,.9,.01),(-.02,1.9,0),(.02,2.72,0)],[.115,.095,.085,.075],'casca',10,4,am=.06); cano(o,[(-.02,2.42,0),(.35,2.72,0),(.78,2.74,0),(.95,2.62,0),(.93,2.52,0),(.86,2.55,0)],[.055,.05,.045,.038,.030,.018],'casca',7,4,am=.05); 
    for y,r in((2.36,.10),(2.42,.10),(2.48,.10),(.34,.115),(.40,.115)): cano(o,[(math.cos(t)*r+.0,y,math.sin(t)*r) for t in np.linspace(0,2*np.pi,13)],.019,'corda',5,1,None,True,umet=3)
    barra(o,(0,1.52,.10),(.0,1.88,.10),.26,.03,'tab4',(0,0,1),seg=1); cartao(o,(0,1.70,.120),(.10,0,0),(0,.10,0),'simbolo',nor=(0,0,1)); [prego(o,(sx*.09,y,.118),(0,0,1),.011) for sx in(1,-1) for y in(1.56,1.84)]
    for i in range(6): a=i*1.05; d=A3(math.cos(a),0,math.sin(a)); r=rn.uniform(.10,.17); torno(o,[(r*1.1,-.12),(r,.02),(r*.7,.08+.05*rn.random()),(.001,.11)],d*.19,'tab1',7,rotm((rn.uniform(-15,15),a*57,rn.uniform(-15,15))),(.7,.75,.75),rep=.3)
    cracas3(o,(.08,.3,.05),(.8,.1,.5),7,.022,.09); cartao(o,(-.03,.55,.105),(.12,0,0),(0,.20,0),'musgo',nor=(0,0,1)); cartao(o,(.55,2.52,0),(.20,0,0),(0,.20,0),'franja3',nor=(0,0,1))
    o.p('pend',(.93,2.56,0)); cano(o,[(.93,2.56,0),(.93,2.44,0),(.93,2.36,0)],.012,'corda',5,1,umet=3); argola(o,(.93,2.33,0),rotm((90,0,0)).astype(float),.035,.008); torno(o,[(.02,.30),(.05,.285),(.11,.22),(.165,.195),(.17,.18),(.12,.18)],(.93,2.0,0),'bronze',14,rep=.35,cor=(.95,1,.95)); torno(o,[(.10,-.13),(.15,-.13),(.155,-.10),(.13,-.085),(.11,-.08)],(.93,2.0,0),'bronze',14,rep=.35); torno(o,[(.001,-.17),(.05,-.16),(.10,-.13)],(.93,2.0,0),'bronze',12,rep=.3); lampadinha(o,(.93,2.045,0),.108)
    for i in range(6): a=i/6*2*math.pi; cano(o,[(.93+math.cos(a)*.128,1.905,math.sin(a)*.128),(.93+math.cos(a)*.148,2.04,math.sin(a)*.148),(.93+math.cos(a)*.125,2.185,math.sin(a)*.125)],.0085,'bronze',5,2,umet=3)
    for i in range(3): cano(o,[(.93+.03*(i-1),1.835,0),(.93+.035*(i-1),1.74,.004),(.93+.04*(i-1),1.66-.03*(i%2),0)],[.011,.010,.004],'corda',4,1,umet=3)
    o.col=[['c',0,0,.16,-1,2.6]]; return o
def bau():
    o=Obra('bau'); L,A,Pf=.46,.44,.30 # meia largura, altura da caixa, meia profundidade
    for s in(1,-1):
        for i in range(3): h=A/3; y=h*(i+.5)+.03; barra(o,(-L+.02,y,s*(Pf-.02)),(L-.02,y,s*(Pf-.02)),h-.007,.038,rn.choice(['tab0','tab3','tab2']),(0,0,s),seg=2,empeno=.004); barra(o,(s*(L-.02),y,-Pf+.03),(s*(L-.02),y,Pf-.03),h-.007,.038,rn.choice(['tab0','tab2']),(s,0,0),seg=2)
    for i in range(3): barra(o,(-L+.03,.035,-Pf+.12+.18*i),(L-.03,.035,-Pf+.12+.18*i),.17,.03,'tab2',seg=1)
    for x in(1,-1):
        for z in(1,-1): barra(o,(x*(L-.02),0,z*(Pf-.02)),(x*(L-.02),A+.03,z*(Pf-.02)),.085,.085,'tab2',seg=1,ch=.012); torno(o,[(.035,-.05),(.055,-.03),(.05,.0),(.03,.012)],(x*(L-.03),.0,z*(Pf-.03)),'bronze',10,rep=.2)
        for zz in(1,): barra(o,(x*.24,.04,Pf+.005),(x*.24,A+.03,Pf+.005),.062,.010,'ferro',(0,0,1),seg=1,ch=.003); [prego(o,(x*.24,y,Pf+.011),(0,0,1),.012) for y in(.09,.24,.40)]
        cano(o,[(x*(L+.012),.27,-.10),(x*(L+.05),.22,-.075),(x*(L+.058),.19,0),(x*(L+.05),.22,.075),(x*(L+.012),.27,.10)],.0145,'corda',6,3,umet=3)
    # forro de lona com moedas de concha e um rolo de mapa
    o.add([(-L+.05,.16,-Pf+.05),(L-.05,.16,-Pf+.05),(L-.05,.16,Pf-.05),(-L+.05,.16,Pf-.05)],[(0,1,0)]*4,[(.1,FX['lona'][1]/2048+.004),(.4,FX['lona'][1]/2048+.004),(.4,FX['lona'][1]/2048+.028),(.1,FX['lona'][1]/2048+.028)],[(0,3,2,1)],(.8,.75,.7))
    for i in range(26): p=A3(rn.uniform(-.32,.32),.165+.05*rn.random()*max(0,1-abs(i-13)/14),rn.uniform(-.18,.18)); torno(o,[(.001,.0),(.034,.002),(.036,.007),(.02,.013),(.001,.014)],p,'bronze' if i%3 else 'tab7',10,rotm((rn.uniform(-28,28),rn.uniform(0,360),rn.uniform(-28,28))),(1.2,1.1,.9),rep=.2)
    cano(o,[(-.26,.24,-.10),(.20,.27,.07)],.036,'lona',9,1,umet=1.7); cano(o,[(-.05,.24+.0,-.055),(-.02,.29,-.035),(.015,.262,-.0)],.012,'corda',5,2,umet=3)
    o.p('tampa',(0,A+.045,-Pf+.01)); hb=A+.045; n=7
    for i in range(n): # tampa abaulada de tábuas
        a=math.pi*(i+.5)/n; d=A3(0,math.sin(a),math.cos(a)); c=A3(0,hb,0)+d*A3(0,.19,Pf-.0); nn=U3(d*A3(0,1/.19,1/Pf)); barra(o,c+A3(-L+.0,0,0),c+A3(L-.0,0,0),(.147 if 1<i<5 else .115),.036,rn.choice(['tab0','tab3','tab2']),nn,seg=2)
    for x in(-L+.03,-.24,.24,L-.03): # cintas de ferro
        for i in range(12): a=math.pi*i/12;b=math.pi*(i+1)/12; p=lambda t:A3(x,hb+math.sin(t)*.215,math.cos(t)*(Pf+.026)); barra(o,p(a),p(b),.058,.009,'ferro',U3(A3(0,math.sin((a+b)/2)/.2,math.cos((a+b)/2)/Pf)),(.92,.92,.95),seg=1,ch=.002)
        for a in(.45,1.1,2.0,2.7): q=A3(x,hb+math.sin(a)*.221,math.cos(a)*(Pf+.031)); prego(o,q,A3(0,math.sin(a)/.2,math.cos(a)/Pf),.012)
    for s in(1,-1):
        P=[A3(s*(L-.02),hb,0)]+[A3(s*(L-.02),hb+math.sin(a)*.185,math.cos(a)*(Pf-.01)) for a in np.linspace(0,math.pi,11)]; y0=FX['tab2'][1]/2048; o.add(P,[(s,0,0)]*12,[(.2+p[2]*.25,y0+.004+.03*min(1,max(0,(p[1]-hb)/.2))) for p in P],[((0,i+1,i+2,i+2) if s<0 else (0,i+2,i+1,i+1)) for i in range(10)],(.9,.9,.9))
    torno(o,[(.001,.030),(.03,.026),(.055,.012),(.062,.0)][::-1],(0,hb-.005,Pf+.034),'bronze',14,rotm((90,0,0)),rep=.25); torno(o,[(.012,.0),(.012,.012),(.001,.014)],(0,hb-.012,Pf+.062),'ferro',8,rotm((90,0,0)),(.25,.22,.2),rep=.1); cracas3(o,(.33,hb+.15,.17),(.1,.7,.5),6,.022,.08); cartao(o,(-.30,hb+.196,.03),(.12,0,0),(0,.01,-.10),'musgo',nor=(0,1,.1)); o.col=[['b',0,0,.46,.30,0,-.2,.62]]; return o
TODOS=dict(casa0=casa,mangue=arvore,caixote=caixote,barril=barril,anfora=anfora,cacos=cacos,poste_lampiao=lampiao,bau=bau)
def ao_vertices(o,dist=.9,forca=.62,n=16): # luz assada por vértice: escurece frestas e encontros
    PP=[];FF=[];k=0
    for q in o.partes.values():
        if q['P'] and not q['folha']: P=np.concatenate(q['P']); f=np.concatenate(q['F']); PP.append(P); FF.append(f+k); k+=len(P)
    P=np.concatenate(PP); F_=np.concatenate(FF); fl=[tuple(dict.fromkeys(map(int,f))) for f in F_]; bv=BVHTree.FromPolygons(P.tolist(),[f for f in fl if len(f)>2]); dirs=[]
    for i in range(n): z=1-(i+.5)/n; a=i*2.399963; r=math.sqrt(1-z*z); dirs.append((r*math.cos(a),r*math.sin(a),z))
    for q in o.partes.values():
        if not q['P']: continue
        P=np.concatenate(q['P']); N=np.concatenate(q['N']); C=np.concatenate(q['C'])
        if not q['folha']:
            for i in range(len(P)):
                no=Vector(N[i]).normalized(); t=no.orthogonal().normalized(); b=no.cross(t); o0=Vector(P[i])+no*dist*.012; oc=0
                for x,y,z in dirs:
                    h=bv.ray_cast(o0,t*x+b*y+no*z,dist)
                    if h[0] is not None: oc+=1-h[3]/dist*.75
                C[i]*=1-forca*min(1,oc/n*1.3)
        q['Cf']=C
def junta_parte(q): return np.concatenate(q['P']),np.concatenate(q['N']),np.concatenate(q['UV']),q['Cf'],np.concatenate(q['F'])
if __name__=='__main__':
    nomes=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='todos' else list(TODOS); at=np.load(SAIDA+'atlas.npz'); import pickle
    for nm in nomes:
        o=TODOS[nm](); ao_vertices(o,{'casa0':.9,'mangue':1.1}.get(nm,.22)); pickle.dump(o,open(SAIDA+f'{nm}.pkl','wb')); limpa(); f=lambda k:at[k].astype(F)/255; m=material('atlas',f('cor'),f('nor'),f('orm'),alfa=True,tinta=True); obs=[]; tt=0
        for n in o.ordem:
            q=o.partes[n]
            if not q['P']: continue
            P,N,UV,C,Fc=junta_parte(q); fl=[tuple(dict.fromkeys(map(int,x))) for x in Fc]; fl=[x for x in fl if len(x)>2]; tt+=sum(len(x)-2 for x in fl); ob=objeto(nm+'_'+n,P,fl,np.concatenate([np.c_[UV[list(x),0],1-UV[list(x),1]*0-(1-UV[list(x),1])*0-UV[list(x),1]] for x in fl]) if 0 else np.concatenate([UV[list(x)] for x in fl]),m,nor=N,tinta=C); obs.append(ob)
        print(nm,tt,'triângulos',flush=True); alt={'casa0':6.5,'mangue':9.5,'poste_lampiao':2.9}.get(nm,.95); dy={'caixote':.41,'barril':.46,'anfora':.35,'cacos':.35}.get(nm,0)
        for ob in obs: ob.location.z=dy
        co=cena(alt,640,20); w={'casa0':2.3,'mangue':1.55,'poste_lampiao':1.75}.get(nm,2.35); bpy.ops.wm.save_as_mainfile(filepath=AQUI+f'{nm}.blend',compress=True)
        I=[foto(co,(0,alt*.47,0),alt*w,a,e,SAIDA+'y.jpg',50) for a,e in((0,6),(90,6),(180,8),(38,12))]; I.append(foto(co,(0,alt*.55,0),alt*w*.42,24,10,SAIDA+'y.jpg',50)); arame(obs); I.append(foto(co,(0,alt*.47,0),alt*w,38,12,SAIDA+'y.jpg',50)); cv2.imwrite(SAIDA+f'{nm}.jpg',np.hstack(I))
