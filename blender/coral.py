# Floresta de Coral: O Pulmao, Ninho das Medusas, Estufa de Lia e suas criaturas
from lib import *
from cena import pedra
OURO='#d8a24a'; LAT='#8d6a34'; AZ=(.42,.85,0,.7); PALH='#c9a868'
CAR='#8f3d42'; CARE='#5a2530'; ROSA='#d9707a'; LARJ='#ef8a5c'; CREM='#f0d9b8'; ROXO='#6d4a8a'; CIANO='#59e0d2'
VIVO=(.55,0,0,.55); MOLE=(.35,0,0,.3)
def carne(a,b,f=1.6):
    A,B=lin(a),lin(b)
    def g(P,N):
        v=np.sin(P[:,0]*f*2.3+np.sin(P[:,1]*f*1.9)*1.4+P[:,2]*f*1.7)*.5+.5; w=np.sin(P[:,1]*f*5+P[:,0]*f*2)*np.sin(P[:,2]*f*4.3)*.5+.5
        return (A+(B-A)*(v**2)[:,None]*.8)*(.72+.4*w)[:,None]
    return g
def galho(m,p,d,L,r,n,Q,mat=VIVO):
    q=[Vector(p)]; dd=Vector(d).normalized()
    for i in range(5): dd=(dd+Vector((Q.uniform(-.25,.25),Q.uniform(-.05,.25),Q.uniform(-.25,.25)))).normalized(); q.append(q[-1]+dd*L/5)
    m.tubo(q,[r*(1-.12*i) for i in range(6)],carne(LARJ,ROSA),mat,7); m.eli((r*.62,)*3,q[-1],CREM,GLOW(.12),sub=1)
    if n>0:
        for k in (2,3): galho(m,q[k],dd+Vector((Q.uniform(-1,1),Q.uniform(0,.6),Q.uniform(-1,1))),L*.55,r*.62,n-1,Q)
def pulm(P,N): # dobras como as de um pulmao: sulcos escuros, dorso claro, veias
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2]; w=np.sin(y*.9+np.sin(z*.55+x*.3)*1.6+np.sin(x*.8)*.8); su=np.clip(1-np.abs(w)*3.2,0,1); v=np.clip(1-np.abs(np.sin(z*1.1+np.sin(y*.8)*1.7+x*.5))*9,0,1); po=(np.sin(x*3.7+z*1.3)*np.sin(y*3.9)*np.sin(z*3.4)>.42)*1.
    c=lin(CAR)+(lin('#e58a86')-lin(CAR))*np.clip((y/15)*.7+.25+.25*w,0,1)[:,None]; c=c*(1-.62*su)[:,None]; c=c+(lin('#5a2a55')-c)*(v*.75)[:,None]; return c+(lin(CREM)-c)*(po*.55)[:,None]
def pulmao():
    m=Modelo('pulmao_fora',3,.6); Q=random.Random(5)
    # traqueia: arco de entrada com porta de navio encaixada
    m.torno([(3.1,-1.2),(3.0,.6),(2.7,2.8),(2.9,4.6),(2.4,6.0),(1.2,7.0),(0,7.3)],carne(CARE,CAR),VIVO,pos=(0,0,8.6),seg=26,ell=1.25,ond=.05,nond=9)
    for i in range(5):
        a0=[(2.9*math.cos(t),max(.0,2.2+2.6*math.sin(t)),12.4-i*.05+i*.0) for t in np.linspace(-.5,math.pi+.5,13)]
        m.tubo([(x*(1+.07*i),y*(1+.07*i),12.3-i*.9) for x,y,_ in a0],.42-.03*i,carne(ROSA,LARJ),VIVO,8)
    m.box((3.4,.5,1.2),(0,.0,12.5),'#6d5238',MAD)
    for s,n in ((1,'loboE'),(-1,'loboD')):
        m.p(n,(s*3,2,-1)); C=pulm
        m.funde([m.eli((6.6,8.6,9),(s*8.4,6.4,-1),C,VIVO,sub=4,am=.1,fr=.35),m.eli((5.4,5,6),(s*7.6,3.2,5.5),C,VIVO,sub=3,am=.1,fr=.4),m.eli((5.2,4.4,5),(s*7.4,2.6,-8),C,VIVO,sub=3,am=.1,fr=.4),m.eli((3,3.4,4),(s*3.4,5.2,3),C,VIVO,sub=3)],.55,10000,2)
        for i,z in enumerate((-7.2,-5,-2.7,-.4,1.9,4.2)): # pregas grossas que abracam o lobo
            e=math.sqrt(max(.05,1-((z)/9.2)**2)); m.tubo([(s*(8.4+(6.75+.25*math.sin(t*5+i))*e*math.cos(t)),6.4+8.75*e*math.sin(t),-1+z+.7*math.sin(t*2.3+i)) for t in np.linspace(-.55,2.55,15)],[.12+.34*math.sin(k/14*math.pi) for k in range(15)],carne(CARE,ROXO if i%2 else CAR),VIVO,7)
        for i in range(15): # bronquios que cresceram para fora
            a=Q.uniform(-.5,1.2)*s; z=Q.uniform(-7,5); b=Q.uniform(.35,1.35); p=(s*(8.4+6.2*math.cos(b)*1.0),6.4+8.2*math.sin(b),-1+z*math.cos(b*.6)); galho(m,p,(s*math.cos(b),math.sin(b)+.2,z*.06),Q.uniform(2.2,4.2),Q.uniform(.24,.42),1,Q)
        for i in range(26): b=Q.uniform(.1,1.5); z=Q.uniform(-8,6); m.eli((Q.uniform(.16,.34),)*3,(s*(8.4+6.7*math.cos(b)),6.4+8.7*math.sin(b),-1+z*(1-.35*b)),CIANO if i%3 else CREM,GLOW(.55),sub=1)
    m.p('corpo'); m.c('c',8.2,1,6.4,-2,13); m.c('c',-8.2,1,6.4,-2,13); m.c('c',7.4,-5.6,4.2,-2,7); m.c('c',-7.4,-5.6,4.2,-2,7); m.c('c',7.6,8.4,4,-2,7); m.c('c',-7.6,8.4,4,-2,7); m.c('b',0,2,3.4,10,-1,6); exporta(m)
def dentro_():
    m=Modelo('respiro_i',.5,.5); m.torno([(1.9,-.25),(1.85,.05),(1.62,.2),(1.42,.16),(1.3,-.02),(1.1,-.2),(0,-.24)],carne(CREM,ROSA),MOLE,seg=22,ond=.05,nond=11,fecha=False); [m.eli((.11,.07,.11),(1.66*math.cos(a),.2,1.66*math.sin(a)),CIANO,GLOW(.6),sub=1) for a in(i/11*TAU for i in range(11))]; exporta(m)
    m=Modelo('membrana_i',.5,.5)
    for s,n in((1,'mE'),(-1,'mD')):
        m.p(n,(s*1.62,0,0)); f=lambda P,N,s=s:lin(ROSA)+(lin(CARE)-lin(ROSA))*np.clip(1-np.abs(P[:,0:1])*1.1,0,1)
        pts=[(s*1.75,-.1),(s*1.75,3.5),(s*.9,3.5),(s*.05,3.45),(s*-.06,2.6),(s*.08,1.8),(s*-.05,.9),(s*.05,-.1)]
        if s<0: pts=pts[::-1]
        m.poli(pts,.16,f,MOLE,bev=.05)
        for k in range(6): m.tubo([(s*1.6,.3+k*.55,.09),(s*.9,.42+k*.55,.15),(s*.14,.36+k*.55,.1)],[.075,.05,.02],CREM if k%2 else LARJ,MOLE,5)
    m.p('corpo'); m.tubo([(-1.7,0,0),(-1.8,1.8,0),(-1.5,3.4,0),(0,3.8,0),(1.5,3.4,0),(1.8,1.8,0),(1.7,0,0)],.26,carne(CAR,LARJ),VIVO,8); exporta(m)
    m=Modelo('polipo_i',.3,.4); m.tubo([(0,-.3,-.3),(0,-.16,-.06),(0,0,.04)],[.09,.07,.1],carne(CAR,ROSA),MOLE,8); m.eli((.15,.17,.15),(0,.12,.05),CIANO,GLOW(.95),sub=2); [m.tubo([(math.cos(a)*.1,.02,.05+math.sin(a)*.1),(math.cos(a)*.24,.14,.05+math.sin(a)*.24),(math.cos(a)*.27,.27,.05+math.sin(a)*.27)],[.03,.022,.012],ROSA,MOLE,5) for a in(i/8*TAU for i in range(8))]; exporta(m)
    m=Modelo('vela_i',.5,.5); m.torno([(.6,0),(.55,.16),(.2,.24),(.16,.5)],LAT,AZ,seg=14); m.tubo([(0,.2,0),(0,3.4,0)],.075,'#6d5238',MAD,8); m.p('vela',(0,1.2,0)); P2=[(-.95,.1),(-.8,1.0),(-.55,1.95),(.55,1.95),(.8,1.0),(.95,.1)]
    m.poli([(x,y+1.2) for x,y in P2][::-1],.05,listras('#c9b894','#a8483a',passo=.32),PANO,pos=(0,0,.12)); [m.tubo([(-.98,1.25+k*.62,.1),(.98,1.25+k*.62,.1)],.035,'#8a6a45',MAD,6) for k in range(4)]; m.eli((.1,.1,.1),(0,3.25,.1),OURO,BRONZE,sub=1)
    m.p('cata',(0,3.7,0)); [m.poli([(0,0),(.16,.24),(.62,.3),(.56,.02)],.03,'#49d9cf' if k%2 else '#ffc46b',PANO,pos=(0,3.7,0),rot=(0,0,k*60)) for k in range(6)]; m.eli((.09,.09,.09),(0,3.7,.04),OURO,BRONZE,sub=1); m.c('c',0,0,.5,0,3.2); exporta(m)
    m=Modelo('laco_i',.5,.55); Q=random.Random(3); q=[(math.cos(t)*(.62+.2*math.sin(3*t)),1.5+.5*math.sin(2*t),math.sin(t)*(.5+.2*math.cos(2*t))) for t in np.linspace(0,TAU*1.02,26)]; m.tubo(q,.17,'#4a4038',COURO,8,caps=False); m.tubo([(0,-.1,0),(.1,.6,.1),(.3,1.1,.2)],[.2,.18,.17],'#3a3432',COURO,8); m.tubo([(-.2,1.9,0),(-.1,2.7,-.2),(.1,3.6,-.5)],[.17,.17,.16],'#3a3432',COURO,8); [m.torno([(.2,-.05),(.235,0),(.2,.05)],OURO,BRONZE,pos=p,seg=12) for p in((.08,.5,.08),(-.12,2.5,-.15))]; [m.eli((Q.uniform(.1,.2),)*3,(Q.uniform(-.6,.6),1.5+Q.uniform(-.5,.5),Q.uniform(-.5,.5)),ROSA,VIVO,sub=1) for _ in range(9)]; m.eli((.2,.2,.2),(0,1.5,0),'#ff8a5c',GLOW(.8),sub=2); exporta(m)
    m=Modelo('tufo_i',.7,.55); Q=random.Random(9)
    for i in range(6): a=i/6*TAU+.3; galho(m,(math.cos(a)*.25,-.1,math.sin(a)*.25),(math.cos(a)*.5,1,math.sin(a)*.5),Q.uniform(.9,1.9),.13,1,Q)
    exporta(m)
    m=Modelo('leque_i',.7,.55); Q=random.Random(21)
    for i in range(9): a=-1.1+i*.275; m.tubo([(0,0,0),(math.sin(a)*.7,math.cos(a)*.7,.05*(-1)**i),(math.sin(a)*1.5,math.cos(a)*1.5+.1,.1*(-1)**i)],[.1,.065,.03],carne(ROXO,ROSA),VIVO,6)
    for r in(.6,.95,1.25): m.tubo([(math.sin(a)*r,math.cos(a)*r,0) for a in np.linspace(-1.05,1.05,9)],.035,ROSA,VIVO,5)
    exporta(m)
def engasgo():
    m=Modelo('engasgo',1.2,.6); m.torno([(3.0,-.4),(2.9,.1),(2.3,.7),(2.05,1.8),(2.2,2.9),(2.5,3.7),(2.3,4.1),(1.5,4.25)],carne(CARE,ROSA,1.1),MOLE,seg=30,ond=.045,nond=13,fecha=False)
    for i in range(13): a=i/13*TAU; m.eli((.42,.3,.42),(math.cos(a)*2.95,.05,math.sin(a)*2.95),carne(CAR,LARJ),MOLE,sub=2)
    # o escafandro de Ciro, meio engolido
    m.eli((.62,.66,.6),(0,2.25,2.15),'#b0762c',BRONZE,sub=3); m.torno([(.3,-.05),(.36,0),(.3,.09),(.26,.05)],OURO,BRONZE,pos=(0,2.27,2.72),rot=(90,0,0),seg=18,fecha=False); m.eli((.27,.27,.07),(0,2.27,2.72),'#ffcf8a',GLOW(.45),sub=2); m.torno([(.72,1.6),(.8,1.72),(.6,1.84)],'#8a5a24',BRONZE,pos=(0,0,2.05),seg=18); m.tubo([(.5+2.0*t+.35*math.sin(t*9),2.5-2.3*t+.5*math.sin(t*7),1.95-.5*t+.3*math.cos(t*8)) for t in np.linspace(0,1,16)],.14,'#4a4038',COURO,8)
    m.p('nucleo',(0,3.6,0)); m.eli((1.05,.7,1.05),(0,3.7,0),'#ffb070',GLOW(.75),sub=3)
    for i in range(9):
        a=i/9*TAU; c,s=math.cos(a),math.sin(a); m.p('p%d'%i,(c*1.75,4.0,s*1.75)); col=lambda P,N:lin(CARE)+(lin(LARJ)-lin(CARE))*np.clip((P[:,1:2]-4.0)/2.1,0,1)
        q=[(c*(1.9+.35*math.sin(t*3)),4.0+2.2*t,s*(1.9+.35*math.sin(t*3))) for t in np.linspace(0,1,6)]; m.tubo(q,[.5,.55,.46,.32,.18,.06],col,MOLE,8); m.eli((.12,.14,.12),q[-1],CIANO,GLOW(.7),sub=1)
    exporta(m)
    m=Modelo('tent_seg',.4,.5); m.tubo([(0,0,-.78),(0,0,0),(0,0,.78)],[.42,.46,.42],carne(CAR,ROSA,2.2),MOLE,10); [m.torno([(.13,0),(.17,.05),(.1,.09),(.05,.03)],CREM,MOLE,pos=(0,-.42,z),rot=(180,0,0),seg=9) for z in(-.45,0,.45)]; exporta(m)
    m=Modelo('tent_pon',.4,.5); m.tubo([(0,0,-.78),(0,.02,0),(0,.1,.6),(0,.3,1.05)],[.42,.36,.24,.06],carne(CAR,LARJ,2.2),MOLE,10); m.eli((.3,.24,.42),(0,.02,.35),CIANO,GLOW(.35),sub=2); exporta(m)
def bichos():
    m=Modelo('bufo',.4,.55); m.torno([(.62,-.05),(.5,.12),(.34,.5),(.38,.85)],carne(CARE,CAR,3),VIVO,seg=16,ond=.05,nond=7); [m.tubo([(math.cos(a)*.45,.02,math.sin(a)*.45),(math.cos(a)*.8,.05,math.sin(a)*.8),(math.cos(a)*1.0,.2,math.sin(a)*1.0)],[.09,.06,.02],CAR,VIVO,5) for a in(i/5*TAU for i in range(5))]
    m.p('saco',(0,.85,0)); m.torno([(.36,.8),(.56,1.05),(.62,1.35),(.5,1.65),(.3,1.82),(.2,1.86)],carne('#8a7a3c','#d8c25a',3),MOLE,seg=18,ond=.04,nond=9); m.torno([(.24,1.8),(.36,1.92),(.3,2.0),(.18,1.9)],LARJ,MOLE,seg=16,ond=.08,nond=6,fecha=False); [m.eli((.06,.06,.06),(.6*math.cos(a),1.35+.12*math.sin(a*3),.6*math.sin(a)),'#ffe07a',GLOW(.6),sub=1) for a in(i/7*TAU for i in range(7))]; exporta(m)
    m=Modelo('ourico',.4,.5); m.p('bola',(0,.62,0)); m.eli((.52,.44,.52),(0,.62,0),carne('#3b2a52','#6d4a8a',3),VIVO,sub=3); Q=random.Random(8); n=64
    for i in range(n):
        y=1-2*(i+.5)/n; f=i*2.39996; r=math.sqrt(1-y*y); d=Vector((r*math.cos(f),y*.86,r*math.sin(f))); 
        if y<-.72: continue
        L=Q.uniform(.34,.52); p=Vector((0,.62,0))+d*.42; m.tubo([p,p+d*L*.6,p+d*L],[.045,.03,.006],lambda P,N,p=p:lin('#241833')+(lin('#e58ab0')-lin('#241833'))*np.clip(np.linalg.norm(P-np.array(p),axis=1)[:,None]*1.9,0,1),(.3,0,0,.2),5)
    m.p('ventre',(0,.62,0)); m.eli((.36,.12,.36),(0,.24,0),'#ff9a8a',GLOW(.18),sub=2); [m.eli((.055,.07,.055),(x,.42,.47),'#fff0c0',GLOW(.7),sub=1) for x in(-.13,.13)]; exporta(m)
    m=Modelo('falsa',.4,.5); f=lambda P,N:lin('#5f4a5e')+(lin('#b79aa6')-lin('#5f4a5e'))*(np.sin(np.arctan2(P[:,0:1],P[:,2:3]+.5)*22)*.5+.5)
    prof=[(0,.0),(.5,.02),(.8,.12),(.86,.2),(.8,.2),(.5,.1),(0,.07)]
    m.torno(prof,f,VIVO,pos=(0,0,0),seg=24,ell=.86,ond=.05,nond=11,fecha=False); [m.poli([(-.05,0),(.05,0),(0,.16)],.05,CREM,VIVO,pos=(.74*math.sin(a),.16,.66*math.cos(a)),rot=(0,math.degrees(a),0)) for a in np.linspace(-1.3,1.3,9)]
    m.p('tampa',(0,.18,-.62)); m.torno([(r,.42-y) for r,y in prof],f,VIVO,seg=24,ell=.86,ond=.05,nond=11,fecha=False); [m.poli([(-.05,0),(.05,0),(0,-.16)][::-1],.05,CREM,VIVO,pos=(.74*math.sin(a),.26,.66*math.cos(a)),rot=(0,math.degrees(a),0)) for a in np.linspace(-1.2,1.2,8)]
    m.p('perola',(0,.3,0)); m.eli((.2,.2,.2),(0,.3,.05),'#d8fff6',GLOW(.6),sub=2); exporta(m)
    m=Modelo('medusinha',.3,.4); m.torno([(0,.36),(.16,.33),(.27,.22),(.3,.06),(.24,.02),(.12,.1),(0,.12)],lambda P,N:lin('#ff7ac0')+(lin('#ffe0b0')-lin('#ff7ac0'))*np.clip(P[:,1:2]*2.6,0,1),GLOW(.085),seg=24,ond=.04,nond=8,fecha=False); [m.tubo([(math.cos(a)*.18,.06,math.sin(a)*.18),(math.cos(a)*.2,-.16,math.sin(a)*.2),(math.cos(a)*.13,-.42,math.sin(a)*.13)],[.028,.018,.006],'#ffc0e0',GLOW(.07),5) for a in(i/7*TAU for i in range(7))]; exporta(m)
    m=Modelo('medusa_mae',.9,.6); cor=lambda P,N:(lin('#b83a86')+(lin('#ffb8dc')-lin('#b83a86'))*np.clip((P[:,1:2]+.1)*.55,0,1))*(.78+.3*(np.sin(np.arctan2(P[:,0:1],P[:,2:3])*16)*.5+.5)**2)
    m.torno([(0,1.55),(.55,1.5),(1.1,1.28),(1.6,.88),(1.9,.4),(1.98,.02),(1.86,-.16),(1.7,-.02),(1.5,.3),(1.0,.7),(.45,.86),(0,.9)],cor,GLOW(.055),seg=48,ond=.035,nond=16,fecha=False)
    for i in range(16): a=i/16*TAU; m.eli((.1,.1,.1),(math.cos(a)*1.93,-.06,math.sin(a)*1.93),'#ffe6a8',GLOW(.4),sub=1)
    for i in range(6):
        a=i/6*TAU+.2; q=[(math.cos(a+.25*math.sin(t*5+i))*(.5-.16*t),.8-3.3*t,math.sin(a+.25*math.sin(t*5+i))*(.5-.16*t)) for t in np.linspace(0,1,9)]
        for w in(-1,0,1): m.tubo([(x+w*.13*math.sin(k*1.7+i),y,z+w*.13*math.cos(k*1.7+i)) for k,(x,y,z) in enumerate(q)],[.15-.012*k for k in range(9)],lambda P,N:lin('#ff9ac8')+(lin('#fff0d8')-lin('#ff9ac8'))*(np.sin(P[:,1:2]*9)*.5+.5),GLOW(.05),6)
    for i in range(16):
        a=i/16*TAU+.1; h=2.6+.9*math.sin(i*2.3); m.tubo([(math.cos(a+.1*math.sin(t*6+i))*(1.86-.35*t),-.1-h*t,math.sin(a+.1*math.sin(t*6+i))*(1.86-.35*t)) for t in np.linspace(0,1,8)],[.045-.004*k for k in range(8)],'#e87ab8',GLOW(.06),5)
    exporta(m)
def casas():
    m=Modelo('ninho_fora',1.6,.6); Q=random.Random(12); m.torno([(5.2,-1),(5.0,.6),(4.4,2.4),(3.6,4.0),(2.2,5.2),(1.0,5.7),(.7,5.5),(0,5.2)],carne(ROXO,ROSA,.7),VIVO,seg=30,ond=.05,nond=8)
    for i in range(34):
        a=Q.uniform(0,TAU); b=Q.uniform(.15,1.3); 
        if math.sin(a)>.75 and b<.9: continue
        p=(5.0*math.cos(b)*math.cos(a),5.4*math.sin(b),5.0*math.cos(b)*math.sin(a)); d=Vector((p[0],p[1]*.8+1,p[2])).normalized(); L=Q.uniform(1.0,2.2); m.tubo([p,Vector(p)+d*L*.5+Vector((0,.2,0)),Vector(p)+d*L+Vector((0,.5,0))],[.17,.13,.05],lambda P,N,p=p:lin(ROXO)+(lin('#ffc0e0')-lin(ROXO))*np.clip(np.linalg.norm(P-np.array(p),axis=1)[:,None]*.6,0,1),MOLE,6); m.eli((.12,)*3,Vector(p)+d*L+Vector((0,.5,0)),'#ff9ad0',GLOW(.6),sub=1)
    m.tubo([(-1.9,-.2,5.0),(-2.0,2,5.0),(-1.5,3.7,4.7),(0,4.2,4.5),(1.5,3.7,4.7),(2.0,2,5.0),(1.9,-.2,5.0)],.42,carne(CAR,LARJ),VIVO,8); m.c('c',0,0,4.7,-2,5); exporta(m)
    m=Modelo('estufa_fora',1.2,.6); MD='#7d5a3a' # casco de vidro e costela, com coral crescendo pelo lado
    m.box((9.6,.5,13),(0,-.05,0),'#6d5238',MAD); [m.tubo([(s*4.6,0,z),(s*4.5,2.4,z),(s*3.0,4.6,z),(0,5.6,z)],[.16,.15,.13,.12],'#d9cdb0',(.6,0,0,.6),7) for z in np.linspace(-6,6,7) for s in(-1,1)]; m.tubo([(0,5.6,-6.4),(0,5.8,0),(0,5.6,6.4)],.16,MD,MAD,8)
    vid=lambda P,N:lin('#7fc4b4')*(.75+.35*(np.sin(P[:,2:3]*3.1)*.5+.5))
    for s in(-1,1):
        for z in np.linspace(-5,5,6):
            for p0,p1 in(((4.62,.9),(4.55,2.36)),((4.5,2.5),(3.1,4.6)),((2.95,4.75),(.15,5.65))): m.box((math.hypot(p0[0]-p1[0],p0[1]-p1[1]),.05,1.7),(s*(p0[0]+p1[0])/2,(p0[1]+p1[1])/2,z),vid,(.1,.1,.1,.05),(0,0,math.degrees(math.atan2(p1[1]-p0[1],s*(p1[0]-p0[0])))),bev=0)
        m.box((.3,1,12.6),(s*4.65,.45,0),MD,MAD)
    for z in(-6.3,6.3):
        m.poli([(-4.6,0),(4.6,0),(4.58,1.1),(-4.58,1.1)],.18,listras(MD,'#6a4a30',passo=.5,eixo=0),MAD,pos=(0,0,z)); m.poli([(-4.55,1.1),(4.55,1.1),(4.45,2.4),(2.95,4.55),(0,5.5),(-2.95,4.55),(-4.45,2.4)],.05,vid,(.1,.1,.1,.05),pos=(0,0,z))
        for x,h in((-3.2,4.4),(-1.9,4.9),(0,5.5),(1.9,4.9),(3.2,4.4)): m.box((.12,h-.6,.2),(x,.6+(h-.6)/2,z),'#d9cdb0',(.6,0,0,.6))
        for y,w in((1.1,9.1),(2.45,8.9),(3.6,7.2),(4.55,5.8)): m.box((w,.12,.2),(0,y,z),'#d9cdb0',(.6,0,0,.6))
        m.tubo([(-4.55,1,z),(-4.45,2.4,z),(-2.95,4.6,z),(0,5.55,z),(2.95,4.6,z),(4.45,2.4,z),(4.55,1,z)],.15,'#d9cdb0',(.6,0,0,.6),7)
    Q=random.Random(31); [galho(m,(4.8*s,.2,Q.uniform(-5,3)),(s*.6,1,0),Q.uniform(1.5,3),.26,2,Q) for s in(1,1,-1)]; m.c('b',0,0,4.8,6.5,-1,5); exporta(m)
def pecas():
    LATN=LAT
    for n,pts in(('cano_c',[(0,.35,-.9),(0,.35,-.3),(.1,.35,-.1),(.3,.35,0),(.9,.35,0)]),('cano_r',[(0,.35,-.9),(0,.35,.9)])):
        m=Modelo(n,.4,.5); m.torno([(.98,0),(.95,.1),(.6,.13),(0,.13)],'#4c5458',ACO,seg=20); m.p('giro',(0,.3,0)); m.tubo(pts,.2,LATN,AZ,10); [m.torno([(.2,-.07),(.27,0),(.2,.07)],OURO,BRONZE,pos=p,rot=(90,0,0) if abs(p[0])<.1 else (0,0,90),seg=12) for p in(pts[0],pts[-1])]; exporta(m)
    m=Modelo('bica_i',.4,.5); m.torno([(.7,0),(.66,.2),(.3,.3),(.26,1.5),(.34,1.6),(.2,1.7)],LATN,AZ,seg=14); m.tubo([(0,.35,0),(0,.35,.9)],.2,LATN,AZ,10); m.torno([(.42,-.03),(.46,0),(.42,.03)],'#c9402c',ACO,pos=(0,1.75,0),seg=16,fecha=False); m.c('c',0,0,.6,0,1.8); exporta(m)
    m=Modelo('leira_i',.5,.5); m.box((3,.6,1.5),(0,.3,0),'#6d5238',MAD); m.box((2.7,.1,1.2),(0,.58,0),'#3a2a1c',BARRO); m.c('b',0,0,1.5,.75,0,.6); m.p('verde',(0,.6,0),folha=False); Q=random.Random(4)
    for i in range(16): x=Q.uniform(-1.2,1.2); z=Q.uniform(-.5,.5); h=Q.uniform(.5,1.3); m.tubo([(x,.58,z),(x+Q.uniform(-.1,.1),.58+h*.5,z),(x+Q.uniform(-.3,.3),.58+h,z+Q.uniform(-.2,.2))],[.045,.08,.015],grad('#2c5a3a','#8fd06a',.6,1.8),MOLE,5)
    for i in range(5): m.eli((.13,.15,.13),(Q.uniform(-1.1,1.1),.58+Q.uniform(.5,1.1),Q.uniform(-.4,.5)),'#ff9a4a',GLOW(.25),sub=2)
    exporta(m)
    m=Modelo('leira_s',.5,.5); m.box((3,.6,1.5),(0,.3,0),'#6d5238',MAD); m.box((2.7,.1,1.2),(0,.58,0),'#5a4632',BARRO); m.c('b',0,0,1.5,.75,0,.6); Q=random.Random(6)
    for i in range(12): x=Q.uniform(-1.2,1.2); z=Q.uniform(-.5,.5); h=Q.uniform(.3,.8); m.tubo([(x,.58,z),(x+Q.uniform(-.1,.1),.58+h*.6,z),(x+Q.uniform(-.4,.4),.58+h*.8,z+Q.uniform(-.3,.3))],[.03,.024,.008],Q.choice(('#7a6238','#8a7348','#5f4c30')),MOLE,4)
    exporta(m)
    m=Modelo('vidro_i',1,.5); FE='#c8c2a8'
    for x in(-1.5,-.5,.5,1.5): m.box((.09,4.3,.14),(x,2.15,0),FE,MAD)
    for y in(.55,1.75,2.95,4.25): m.box((3.08,.09,.12),(0,y,.02),FE,MAD)
    m.box((3.0,.55,.2),(0,.27,0),'#8a4a34',PEDRA if 'PEDRA' in globals() else BARRO)
    Q=random.Random(31)
    for i in range(3):
        for j in range(3): m.box((.9,1.1,.03),(-1+i,1.15+j*1.2,-.03),['#6fae96','#8cc4a6','#5b9a8c','#a6cfa4'][Q.randrange(4)],GLOW(Q.choice((.05,.07,.10))))
    for i in range(5):
        x=Q.uniform(-1.4,1.4); q=[(x,.5,.09)]; 
        for k in range(6): q.append((q[-1][0]+Q.uniform(-.22,.22),q[-1][1]+Q.uniform(.3,.6),.09))
        m.tubo(q,[.035-.004*k for k in range(7)],'#5a6a34',MOLE,5)
        for p in q[2:]: m.eli((.13,.09,.03),(p[0]+.08,p[1],.13),Q.choice(('#7a8a3e','#8a7a3a','#5f7c3c')),MOLE,sub=1)
    exporta(m)
    m=Modelo('vaso_i',.6,.5); Q=random.Random(8); m.torno([(0,0),(.26,.02),(.38,.42),(.42,.46),(.34,.44),(0,.4)],'#a8583a',BARRO,seg=16)
    for i in range(3): a=i/3*TAU; m.tubo([(math.cos(a)*.38,.44,math.sin(a)*.38),(0,1.5,0)],.012,'#2a2a2a',COURO,4)
    m.tubo([(0,1.5,0),(0,3,0)],.014,'#2a2a2a',COURO,4)
    for i in range(9): a=i/9*TAU; h=Q.uniform(.5,1.3); m.tubo([(math.cos(a)*.2,.44,math.sin(a)*.2),(math.cos(a)*.46,.6,math.sin(a)*.46),(math.cos(a)*.52,.4-h*.5,math.sin(a)*.52),(math.cos(a)*.5,.4-h,math.sin(a)*.5)],[.03,.05,.04,.012],Q.choice(('#7a8a3e','#6a7a3a','#8f7f40')),MOLE,5)
    exporta(m)
def itens_():
    m=Modelo('veu',.3,.4); m.torno([(0,.62),(.4,.56),(.82,.36),(1.0,.1),(.96,.02),(.7,.2),(.3,.36),(0,.4)],lambda P,N:lin('#7de8dc')+(lin('#f6fff8')-lin('#7de8dc'))*(np.sin(np.arctan2(P[:,0:1],P[:,2:3])*8)*.5+.5),GLOW(.16),seg=32,ond=.05,nond=8,fecha=False); [m.tubo([(math.cos(a)*.93,.06,math.sin(a)*.93),(math.cos(a)*.55,-.35,math.sin(a)*.3),(math.copysign(.2,math.cos(a)),-.72,0)],[.02,.016,.014],'#dcf5f0',GLOW(.2),5) for a in(i/8*TAU+.2 for i in range(8))]; exporta(m)
    m=Modelo('elmo_ciro',.3,.5); m.eli((.2,.21,.2),(0,.2,0),'#b0762c',BRONZE,sub=3); m.torno([(.22,-.02),(.25,.03),(.19,.08)],'#8a5a24',BRONZE,seg=18); m.torno([(.09,-.02),(.115,0),(.09,.03)],OURO,BRONZE,pos=(0,.2,.19),rot=(90,0,0),seg=14,fecha=False); m.eli((.085,.085,.03),(0,.2,.185),'#ffcf8a',GLOW(.4),sub=2); Q=random.Random(2); [m.eli((Q.uniform(.03,.06),)*3,(Q.uniform(-.17,.17),.3+Q.uniform(0,.08),Q.uniform(-.15,.02)),ROSA,VIVO,sub=1) for _ in range(7)]; exporta(m)
    m=Modelo('esporo',.1,.4); Q=random.Random(6); [m.eli((Q.uniform(.03,.055),)*3,(Q.uniform(-.07,.07),Q.uniform(-.06,.08),Q.uniform(-.07,.07)),'#d8c25a' if i%3 else '#ffe07a',GLOW(.2) if i%4==0 else MOLE,sub=2) for i in range(13)]; exporta(m)
    m=Modelo('agulha_o',.1,.4); [m.tubo([(x,-.14,0),(x*1.5,.02,.01),(x*2.6,.2,.02*k)],[.018,.014,.003],grad('#241833','#e58ab0',-.1,.2),(.3,0,0,.2),6) for k,x in enumerate((-.03,0,.035))]; m.torno([(.05,-.1),(.056,-.08),(.05,-.06)],PALH,PALHA,seg=10); exporta(m)
    for n,cor,li in(('nevoa','#8a7a3c','#ffe07a'),('tonico','#6d4a8a','#ff9ad0')):
        m=Modelo(n,.15,.4); m.torno([(0,-.13),(.075,-.125),(.09,-.03),(.07,.05),(.032,.085),(.032,.12)],cor,(.1,.1,.12,.05),seg=16); m.eli((.05,.045,.05),(0,-.05,0),li,GLOW(.5),sub=2); m.torno([(.036,.11),(.04,.15),(.02,.16)],'#b08d5a',PALHA,seg=10); exporta(m)
    m=Modelo('fruto',.12,.4); m.eli((.1,.11,.1),(0,0,0),grad('#ff7a4a','#ffd08a',-.1,.1),(.3,0,.06,.2),sub=3); m.tubo([(0,.1,0),(.02,.15,0)],.012,'#3c5a34',MOLE,5); m.eli((.05,.008,.025),(.05,.15,0),'#5f9a4a',MOLE,(0,20,25),sub=1); exporta(m)
    m=Modelo('linha_m',.1,.3); m.torno([(.09,-.012),(.1,0),(.09,.012)],'#ffc0e0',GLOW(.3),rot=(90,0,0),seg=28,fecha=False); [m.eli((.022,.026,.022),(math.sin(a)*.095,math.cos(a)*.095,.01),'#ff9ad0',GLOW(.6),sub=1) for a in(2.6,3.14,3.7)]; exporta(m)
    m=Modelo('sopro',.15,.4); m.torno([(.0,-.12),(.07,-.1),(.1,0),(.07,.1),(0,.12)],carne(CAR,ROSA,9),MOLE,seg=18,ond=.08,nond=6); m.eli((.05,.06,.05),(0,0,.06),CIANO,GLOW(.8),sub=2); exporta(m)
    m=Modelo('lanca_o',.2,.5); m.tubo([(0,-.75,0),(0,.75,0)],.022,'#5b4632',MAD,8); m.tubo([(0,.72,0),(0,1.0,.0),(0,1.42,0)],[.04,.034,.004],grad('#241833','#e58ab0',.8,1.4),(.3,0,0,.2),7); [m.tubo([(0,.78,0),(math.cos(a)*.1,.9,math.sin(a)*.1),(math.cos(a)*.13,1.05,math.sin(a)*.13)],[.02,.014,.003],grad('#241833','#e58ab0',.8,1.1),(.3,0,0,.2),5) for a in(i/5*TAU for i in range(5))]; m.torno([(.03,.66),(.042,.7),(.03,.74)],OURO,BRONZE,seg=10); exporta(m)
def tudo(): pulmao(); dentro_(); engasgo(); bichos(); casas(); pecas(); itens_()
