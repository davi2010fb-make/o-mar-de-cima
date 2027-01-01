# Prado das Quilhas: As Raizes, Moinho, Estabulo e suas criaturas
from lib import *
CASCA='#5a4230'; CLARO='#9a7a52'; ESC='#2c2018'; TERRA='#4a3524'; FERRO='#4a4e54'; OURO='#d8a24a'; MUSGO='#6f8a3c'; SEIVA='#ffb04a'; VERDE='#8fd06a'
LEN=(.85,0,0,.9); MOL=(.45,0,0,.4)
def lenha(a=CASCA,b=CLARO,f=1.):
    A,B=lin(a),lin(b)
    def g(P,N):
        an=np.arctan2(P[:,0],P[:,2]); v=np.sin(an*9+np.sin(P[:,1]*1.3*f)*1.8+P[:,0]*2.2*f)*.5+.5; w=np.sin(P[:,1]*2.4*f+an*3)*.5+.5; m=np.clip(N[:,1]-.45,0,1)*1.3
        c=A+(B-A)*(v**2*.75)[:,None]; c=c*(.7+.4*w)[:,None]; return c+(lin(MUSGO)-c)*np.clip(m*(.4+.6*w),0,.8)[:,None]
    return g
def raiz(m,p,d,L,r,Q,n=8,cai=.12,cor=None):
    q=[Vector(p)]; dd=Vector(d).normalized()
    for i in range(n): dd=(dd+Vector((Q.uniform(-.3,.3),Q.uniform(-.2,.2)-cai,Q.uniform(-.3,.3)))).normalized(); q.append(q[-1]+dd*L/n)
    m.tubo(q,[r*(1-i/n*.86) for i in range(n+1)],cor or lenha(),LEN,8); return q
def cogu(m,x,y,z,e,Q,cor=SEIVA):
    m.tubo([(x,y,z),(x+Q.uniform(-.05,.05)*e,y+.5*e,z)],[.07*e,.05*e],'#e8d8b8',MOL,6); m.torno([(.3*e,.44*e),(.26*e,.6*e),(.12*e,.72*e),(0,.74*e)],cor,GLOW(.35),pos=(x,y,z),seg=12)
def fora():
    m=Modelo('raizes_fora',3,.6); Q=random.Random(2)
    m.torno([(6.2,-1),(5.0,.6),(4.2,2.6),(3.9,5.6),(4.2,7.8),(4.0,8.4),(2.8,8.1),(1.2,7.2),(0,7.0)],lenha('#7d5c40','#c09a68'),LEN,seg=34,ond=.1,nond=9)
    for i in range(16):
        a=i/16*TAU+Q.uniform(-.12,.12)
        if math.sin(a)>.86: continue
        raiz(m,(math.cos(a)*3.8,Q.uniform(1.4,3.2),math.sin(a)*3.8),(math.cos(a),.05,math.sin(a)),Q.uniform(7,11),Q.uniform(.6,1.0),Q,9,.16)
    for i in range(7): a=i/7*TAU; raiz(m,(math.cos(a)*3.4,7.6,math.sin(a)*3.4),(math.cos(a)*.5,1.4,math.sin(a)*.5),Q.uniform(2,5),Q.uniform(.4,.7),Q,6,-.03)
    for s in(-1,1): m.tubo([(s*3.6,6.4,1),(s*7,3.4,4),(s*10.5,-.2,6.4)],.17,FERRO,ACO,7); [m.eli((.34,.2,.34),(s*(3.6+6.9*t),6.4-6.6*t+.35*math.sin(t*3),1+5.4*t),FERRO,ACO,sub=1) for t in(.15,.3,.45,.6,.75,.9)]; m.torno([(.7,-.4),(.6,.5),(.75,.62),(.6,.8)],FERRO,ACO,pos=(s*10.5,0,6.4),seg=12)
    m.tubo([(-1.9,-.2,4.3),(-2.0,2.6,4.6),(-1.2,4.4,4.4),(0,4.8,4.3),(1.2,4.4,4.4),(2.0,2.6,4.6),(1.9,-.2,4.3)],[.6,.5,.44,.42,.44,.5,.6],lenha('#7d5c40','#c09a68'),LEN,9); m.box((3.4,.4,1.8),(0,0,4.8),CLARO,MAD); m.box((3.2,4.0,.5),(0,2,3.9),ESC,MAD)
    for i in range(22): a=Q.uniform(0,TAU); d=Q.uniform(4.6,7); cogu(m,math.cos(a)*d,.0,math.sin(a)*d,Q.uniform(.7,1.7),Q) if not(math.sin(a)>.7) else None
    m.c('c',0,0,4.4,-1,8); exporta(m)
    m=Modelo('moinho_fora',1.8,.6); Q=random.Random(4); m.torno([(3.7,-.6),(3.4,.6),(2.7,5.6),(2.5,7.6)],lambda P,N:lin('#d8cbb0')*(.76+.3*(np.sin(P[:,1:2]*5+np.floor(np.arctan2(P[:,0:1],P[:,2:3])*5)*2)*.5+.5)),PEDRA,seg=22); m.torno([(3.0,7.4),(2.8,7.9),(1.4,9.6),(0,10.5)],'#7a4a34',PALHA,seg=20)
    m.tubo([(0,7.0,1.8),(0,7.2,3.6)],.26,CASCA,MAD,8); m.eli((.5,.5,.3),(0,7.2,3.6),OURO,BRONZE,sub=2)
    for i in range(4):
        a=i/4*TAU+.5; c,s=math.cos(a),math.sin(a); m.tubo([(0,7.2,3.62),(c*5.2,7.2+s*5.2,3.62)],[.13,.07],CASCA,MAD,6); m.box((3.5,1.2,.05),(c*3.2-s*.6,7.2+s*3.2+c*.6,3.66),'#e6dcc4',PANO,rot=(0,0,math.degrees(a)),bev=0); [m.box((.05,1.25,.08),(c*t-s*.6,7.2+s*t+c*.6,3.7),CASCA,MAD,rot=(0,0,math.degrees(a))) for t in(1.6,2.4,3.2,4.0,4.8)]
    for y,a in((3.4,.9),(5.4,-.8)): m.box((.8,1.0,.3),(math.sin(a)*3.0,y,math.cos(a)*3.0),'#ffd08a',GLOW(.4),rot=(0,math.degrees(a),0))
    [m.eli((.5,.4,.42),(3.4+Q.uniform(-.3,.3)*i,.3+.55*(i==2),2.2+i*.7),'#c8b48a',PANO,sub=2) for i in range(3)]; m.c('c',0,0,3.4,-1,8); exporta(m)
    m=Modelo('estab_fora',1.8,.6); Q=random.Random(6); W=lenha(CASCA,CLARO,.6)
    m.torno([(5.4,0),(5.2,2.0),(4.0,3.9),(2.0,5.0),(0,5.3)],listras('#6b4c33','#8a6a44',passo=.4,eixo=1),MAD,seg=9,ell=.8,ang=25); m.tubo([(0,5.2,-4.6),(0,5.6,0),(0,5.2,4.6)],.24,CASCA,MAD,8)
    for s in(-1,1): m.tubo([(s*1.7,0,4.0),(s*1.7,3.6,4.1)],.22,CLARO,MAD,8); m.tubo([(s*6.6,0,5.0),(s*6.6,1.3,5.0)],.14,CLARO,MAD,6); m.tubo([(s*6.6,1.1,5),(s*4.6,1.0,3.4)],.08,CLARO,MAD,6); m.torno([(.9,0),(.95,.7),(.8,.72),(.76,.3),(0,.3)],'#7a5a3c',MAD,pos=(s*4.6,0,5.4),seg=14); m.torno([(.78,.56),(0,.57)],'#4fb8b0',(.1,0,.1,0),pos=(s*4.6,0,5.4),seg=14)
    m.box((4.0,.5,.5),(0,3.7,4.1),CLARO,MAD); m.box((3.2,3.5,.4),(0,1.75,3.7),ESC,MAD); m.torno([(.0,0),(.5,.02)],OURO,BRONZE,pos=(0,3.72,4.4),rot=(90,0,0),seg=18); [raiz(m,(Q.uniform(-3,3),.2,-3.6),(Q.uniform(-1,1),.2,-1),3,.3,Q) for _ in range(4)]; m.c('b',0,0,4.6,3.6,-1,5); exporta(m)
    m=Modelo('marco_c',.5,.4); m.tubo([(0,-.3,0),(0,2.6,0)],.09,CLARO,MAD,7); m.box((.05,.7,1.0),(0,2.2,.55),'#d9583a',PANO); m.eli((.16,.16,.16),(0,2.7,0),SEIVA,GLOW(.7),sub=2); exporta(m)
    m=Modelo('placar_c',.5,.4); [m.tubo([(s*.8,-.2,0),(s*.8,2.0,0)],.1,CLARO,MAD,7) for s in(-1,1)]; m.box((2.0,1.0,.12),(0,1.5,0),CASCA,MAD); m.box((1.7,.12,.14),(0,1.75,.02),'#e8dcc0',PALHA); m.box((1.2,.12,.14),(-.2,1.45,.02),'#e8dcc0',PALHA); m.box((.5,.4,.05),(.5,1.3,.1),'#d9583a',PANO,rot=(0,0,8)); m.c('c',0,0,.8,-.2,2); exporta(m)
def dentro_():
    m=Modelo('prato_i',.5,.45); m.torno([(1.6,-.16),(1.7,-.1),(1.7,.0),(0,.0)],lambda P,N:lin('#7a5a3c')*(.75+.35*(np.sin(P[:,0:1]*7)>.0)),MAD,seg=24); m.torno([(1.62,-.17),(1.8,-.12),(1.8,.03),(1.68,.06)],FERRO,ACO,seg=24,fecha=False); [m.tubo([(math.cos(a)*1.62,0,math.sin(a)*1.62),(math.cos(a)*.1,2.9,math.sin(a)*.1)],.035,FERRO,ACO,5) for a in(.78,2.35,3.92,5.5)]; m.torno([(.12,2.86),(.16,2.95),(.1,3.05)],OURO,BRONZE,seg=10); exporta(m)
    m=Modelo('elo_l',.3,.4); [m.torno([(.07,-.02),(.095,0),(.07,.02)],FERRO,ACO,pos=(0,.08+i*.14,0),rot=(90,90*(i%2),0),seg=8,fecha=False) for i in range(7)]; exporta(m)
    m=Modelo('polia_i',.5,.4); m.torno([(.5,-.12),(.42,-.05),(.42,.05),(.5,.12)],CLARO,MAD,rot=(90,0,0),seg=22); m.eli((.14,.14,.18),(0,0,0),OURO,BRONZE,sub=2); [m.box((.1,.9,.08),(0,.35,z),FERRO,ACO) for z in(-.2,.2)]; exporta(m)
    m=Modelo('peso_i',.4,.5); m.torno([(.62,0),(.72,.12),(.66,.95),(.4,1.15),(.16,1.2)],'#6a6660',PEDRA,seg=16); m.torno([(.12,1.2),(.2,1.32),(.12,1.46)],FERRO,ACO,seg=10); m.torno([(.73,.4),(.76,.46),(.72,.52)],OURO,BRONZE,seg=16,fecha=False); exporta(m)
    m=Modelo('pino_i',.4,.45); m.box((.9,1.1,.5),(0,.55,0),CASCA,MAD,bev=.05); m.torno([(.3,0),(.34,.06),(.3,.12)],FERRO,ACO,pos=(0,.8,.22),rot=(90,0,0),seg=14); m.p('cunha',(0,1.1,0)); m.tubo([(0,.9,0),(0,1.6,0)],[.1,.16],SEIVA,(.5,0,.25,.4),8); m.tubo([(-.3,1.45,0),(.3,1.45,0)],.06,CLARO,MAD,6); exporta(m)
    for k in(1,2,3):
        m=Modelo('pedra%d'%k,.5,.55); e=.95+.14*k; m.box((1.36,e,1.36),(0,e/2,0),lambda P,N:lin('#8a8274')*(.75+.3*(np.sin(P[:,0:1]*5+P[:,1:2]*7)*.5+.5)),PEDRA,bev=.1); 
        for f in range(4):
            a=f*math.pi/2; [m.eli((.1,.1,.05),(math.sin(a)*.69+math.cos(a)*(i-(k-1)/2)*.32,e*.55,math.cos(a)*.69-math.sin(a)*(i-(k-1)/2)*.32),SEIVA,GLOW(.6),sub=1) for i in range(k)]
        m.tubo([(-.3,e,0),(0,e+.3,0),(.3,e,0)],.06,FERRO,ACO,6); exporta(m)
    m=Modelo('alav_i',.4,.4); m.box((.7,.4,.7),(0,.2,0),CASCA,MAD,bev=.04); m.p('braco',(0,.35,0)); m.tubo([(0,.35,0),(0,1.4,0)],.06,CLARO,MAD,7); m.eli((.13,.13,.13),(0,1.45,0),'#d9583a',(.4,0,.1,0),sub=2); exporta(m)
    m=Modelo('raiz_i',.7,.5); Q=random.Random(3); [raiz(m,(Q.uniform(-.3,.3),-.1,Q.uniform(-.3,.3)),(Q.uniform(-1,1),Q.uniform(.8,1.6),Q.uniform(-1,1)),Q.uniform(1.8,3.2),Q.uniform(.12,.24),Q,8,.13) for _ in range(6)]; cogu(m,.6,0,.4,.8,Q); cogu(m,-.5,0,.6,.5,Q); exporta(m)
    m=Modelo('arco_i',.7,.5); Q=random.Random(5); m.tubo([(-2.2,-.2,0),(-1.9,2.2,.2),(-.6,3.8,0),(1.0,3.6,-.2),(2.0,1.8,0),(2.3,-.2,.1)],[.5,.36,.3,.3,.36,.5],lenha(),LEN,9); [raiz(m,(x,3.5,0),(Q.uniform(-.4,.4),-1,Q.uniform(-.4,.4)),1.3,.09,Q,5) for x in(-.8,0,.7,1.1)]; exporta(m)
    m=Modelo('cogu_i',.4,.4); Q=random.Random(7); [cogu(m,Q.uniform(-.6,.6),0,Q.uniform(-.6,.6),Q.uniform(.5,1.4),Q) for _ in range(6)]; exporta(m)
    m=Modelo('feno_i',.5,.5); m.eli((.9,.6,.8),(0,.45,0),grad('#a88a44','#e0c878',0,1),PALHA,sub=3,am=.12,fr=5); exporta(m)
    m=Modelo('roda_i',.8,.45); m.p('giro',(0,0,0)); m.torno([(3.6,-.12),(3.75,0),(3.6,.12),(3.45,0)],CASCA,MAD,rot=(90,0,0),seg=40,fecha=False); [m.tubo([(0,0,0),(math.cos(a)*3.6,math.sin(a)*3.6,0)],.1,CLARO,MAD,6) for a in(i/8*TAU for i in range(8))]; m.eli((.4,.4,.3),(0,0,0),OURO,BRONZE,sub=2); exporta(m)
    m=Modelo('tabua_i',.4,.45); m.box((1.7,.18,2.0),(0,-.09,0),lambda P,N:lin('#8a6a44')*(.75+.35*(np.sin(P[:,2:3]*8)>0)),MAD,bev=.03); [m.box((.12,.24,2.04),(x,-.1,0),FERRO,ACO) for x in(-.7,.7)]; exporta(m)
    m=Modelo('mo_i',.6,.5); m.torno([(1.6,0),(1.6,.5),(0,.5)],'#9a9080',PEDRA,seg=26); m.p('giro',(0,.5,0)); m.torno([(1.4,.52),(1.45,1.0),(.3,1.05),(.2,.9)],'#b0a694',PEDRA,seg=26); m.tubo([(0,.9,0),(0,3.4,0)],.12,CASCA,MAD,8); m.tubo([(0,1.3,0),(1.5,1.3,0)],.08,CLARO,MAD,6); exporta(m)
    m=Modelo('saco_i',.4,.45); [m.eli((.4,.5,.34),(x,.42,z),'#c8b48a',PANO,sub=2) for x,z in((0,0),(.7,.1),(.3,.6))]; [m.torno([(.12,0),(.18,.14)],'#c8b48a',PANO,pos=(x,.86,z),seg=9) for x,z in((0,0),(.7,.1),(.3,.6))]; exporta(m)
    m=Modelo('pedra_b',.4,.5); m.box((.9,1.3,.26),(0,.62,0),'#b4aa98',PEDRA,bev=.09); m.box((.3,.05,.05),(.2,.06,.3),FERRO,ACO,rot=(0,30,0)); exporta(m)
    m=Modelo('pedra_n',.4,.5); m.box((.9,1.3,.26),(0,.62,0),'#a09684',PEDRA,bev=.09); m.box((.6,.09,.05),(0,.9,.13),ESC,PEDRA); m.box((.44,.07,.05),(0,.7,.13),ESC,PEDRA); exporta(m)
def cavalo():
    m=Modelo('cavalo',.8,.5); C=grad('#2f7a7a','#f0b46a',.3,2.6); q=[(0,2.1,.1),(0,1.9,-.15),(0,1.45,-.3),(0,1.0,-.1),(0,.65,.2)]
    m.tubo([(0,2.3,.25),*q],[.24,.3,.42,.5,.36,.24],C,(.45,0,0,.4),12,estria=0); [m.torno([(.4-.05*abs(i-3),-.02),(.46-.05*abs(i-3),.02),(.4-.05*abs(i-3),.06)],'#f0c88a',(.4,0,0,.3),pos=(0,1.9-i*.18,-.18-.12*math.sin(i*.6)),seg=14,fecha=False) for i in range(6)]
    m.p('cab',(0,2.35,.2)); m.eli((.24,.26,.32),(0,2.5,.32),C,(.45,0,0,.4),sub=3); m.tubo([(0,2.45,.55),(0,2.36,.95),(0,2.33,1.12)],[.13,.09,.12],C,(.45,0,0,.4),9); [m.eli((.06,.07,.06),(s*.2,2.56,.42),ESC,OLHO,sub=2) for s in(-1,1)]; [m.tubo([(0,2.7-i*.09,.2-i*.1),(0,3.0-i*.12,.0-i*.16)],[.05,.012],'#ff9a5a',(.3,0,.12,.2),5) for i in range(5)]
    m.p('asa',(0,1.5,-.6)); m.poli([(0,-.35),(-.5,-.3),(-.7,.05),(-.5,.4),(0,.3)],.03,'#ffc890',(.2,0,.1,.1),pos=(0,1.45,-.62),rot=(0,90,0))
    m.p('rabo',(0,.65,.2)); m.tubo([(0,.7,.2),(0,.35,.42),(0,.1,.3),(0,.12,.02),(0,.3,-.02),(0,.34,.16)],[.24,.18,.14,.1,.07,.03],C,(.45,0,0,.4),9); exporta(m)
def bichos():
    m=Modelo('toupeira',.8,.5); Q=random.Random(8); m.eli((.62,.6,.95),(0,.7,-.1),lenha('#4a3626','#8a6a48',2),LEN,sub=3,am=.06,fr=2); m.p('broca',(0,.7,.75)); m.torno([(.46,0),(.4,.3),(.24,.7),(0,1.15)],lambda P,N:lin(CLARO)+(lin(SEIVA)-lin(CLARO))*(np.sin(np.arctan2(P[:,0:1],P[:,1:2])*2+P[:,2:3]*11)>.5),(.4,0,.05,.3),pos=(0,.7,.75),rot=(90,0,0),seg=14,ond=.08,nond=4)
    m.p('corpo'); [m.eli((.07,.07,.07),(s*.3,1.02,.55),SEIVA,GLOW(1),sub=1) for s in(-1,1)]
    for s,n in((-1,'pE'),(1,'pD')): m.p(n,(s*.5,.5,.4)); m.eli((.24,.14,.3),(s*.72,.34,.5),CASCA,LEN,sub=2); [m.torno([(.05,0),(0,.34)],'#e8d8b8',(.4,0,0,0),pos=(s*.72+x,.32,.72),rot=(100,0,0),seg=5) for x in(-.13,0,.13)]
    m.p('corpo'); [raiz(m,(Q.uniform(-.3,.3),1.1,-.3-i*.1),(Q.uniform(-.5,.5),.7,-1),.8,.07,Q,5) for i in range(5)]; exporta(m)
    m=Modelo('besouro',.9,.55); m.eli((.85,.5,1.0),(0,.55,0),'#3a2c24',(.35,0,0,.3),sub=3); m.p('casca',(0,.7,-.2)); m.eli((1.0,.75,1.1),(0,.85,-.15),lambda P,N:lin('#7f7868')*(.7+.4*(np.sin(P[:,0:1]*4)*np.sin(P[:,2:3]*4)*.5+.5)),PEDRA,sub=3,am=.08,fr=2); [m.eli((.24,.16,.24),p,MUSGO,PALHA,sub=2) for p in((.3,1.5,-.2),(-.4,1.42,.2),(.05,1.5,-.6))]; m.p('corpo'); m.eli((.42,.32,.36),(0,.55,1.0),'#2c221c',(.3,0,0,.2),sub=2); m.tubo([(0,.6,1.2),(0,.75,1.7),(0,1.25,1.95)],[.14,.11,.03],'#c8a878',(.35,0,0,.2),8); [m.eli((.06,.06,.06),(s*.24,.7,1.26),'#ff7a4a',GLOW(1),sub=1) for s in(-1,1)]
    for s,n in((-1,'pE'),(1,'pD')): m.p(n,(s*.6,.45,0)); [m.tubo([(s*.6,.5,z),(s*1.15,.7,z*1.2),(s*1.35,.0,z*1.4)],[.1,.08,.03],'#2c221c',(.3,0,0,.2),6) for z in(.6,0,-.6)]
    m.p('ventre',(0,.4,0)); m.eli((.62,.24,.8),(0,.26,0),SEIVA,GLOW(.35),sub=2); exporta(m)
    m=Modelo('mariposa',.7,.45); m.eli((.17,.17,.42),(0,0,-.05),'#8a6a48',PALHA,sub=2,am=.06,fr=6); m.eli((.16,.15,.16),(0,.05,.38),'#a88a5a',PALHA,sub=2); [m.eli((.06,.06,.05),(s*.1,.08,.5),SEIVA,GLOW(1),sub=1) for s in(-1,1)]; [m.tubo([(s*.05,.16,.46),(s*.2,.4,.66),(s*.3,.42,.8)],[.02,.016,.006],'#e8d8b8',PALHA,4) for s in(-1,1)]; m.eli((.1,.1,.16),(0,-.02,-.45),SEIVA,GLOW(.8),sub=2)
    for s,n in((-1,'aE'),(1,'aD')):
        m.p(n,(s*.12,.06,0)); f=lambda P,N:np.where(np.hypot(np.abs(P[:,0:1])-.75,P[:,2:3]-.2)<.17,lin(SEIVA),np.where(np.sin(np.abs(P[:,0:1])*16)>.5,lin('#5a4230'),lin('#c0a070')))
        m.poli([(0,-.2),(s*.5,-.55),(s*1.05,-.4),(s*1.3,.25),(s*.9,.6),(0,.25)][::s],.02,f,PALHA,pos=(0,.06,0),rot=(90,0,0))
    exporta(m)
def cepa():
    m=Modelo('cepa',2,.6); Q=random.Random(17); m.torno([(2.7,-.4),(2.3,.6),(1.8,2.2),(1.9,4.0),(2.4,5.2),(2.0,6.2),(.9,6.8),(0,6.9)],lenha(),LEN,seg=26,ond=.1,nond=7); [raiz(m,(math.cos(a)*1.9,.8,math.sin(a)*1.9),(math.cos(a),.15,math.sin(a)),Q.uniform(2.4,3.6),.5,Q,7,.2) for a in(i/9*TAU for i in range(9))]
    [m.eli((.26,.16,.12),(s*.6,4.9,2.12),SEIVA,GLOW(1),rot=(0,s*16,s*-14),sub=2) for s in(-1,1)]; m.tubo([(-.7,3.9,2.0),(0,3.6,2.14),(.7,3.9,2.0)],.13,ESC,LEN,6); [m.torno([(.09,0),(0,.36)],'#e8d8b8',(.5,0,0,.2),pos=(x,3.74+abs(x)*.3,2.14),rot=(180,0,0),seg=6) for x in(-.4,-.13,.13,.4)]
    m.p('copa',(0,6.4,0)); 
    for i in range(9): a=i/9*TAU; q=raiz(m,(math.cos(a)*1.2,6.3,math.sin(a)*1.2),(math.cos(a)*.9,1.1,math.sin(a)*.9),Q.uniform(2,3.4),.34,Q,6,-.02); cogu(m,q[3][0],q[3][1],q[3][2],.8,Q)
    for s,n in((-1,'bE'),(1,'bD')):
        m.p(n,(s*2.0,4.6,.4)); m.tubo([(s*1.8,4.6,.4),(s*3.4,4.2,1.4),(s*3.9,2.8,3.2),(s*3.4,1.5,4.8)],[.7,.6,.62,.8],lenha(),LEN,10); m.torno([(1.0,-.5),(1.15,0),(1.0,.6),(.5,.9)],'#8a8274',PEDRA,pos=(s*3.3,1.3,5.4),rot=(70,0,0),seg=12); m.torno([(1.12,-.2),(1.2,0),(1.12,.2)],FERRO,ACO,pos=(s*3.3,1.3,5.4),rot=(70,0,0),seg=16,fecha=False); [raiz(m,(s*3.4,3.2,3),(s*.6,-.6,.4),1.6,.14,Q,5) for _ in range(3)]
    m.p('nucleo',(0,1.6,1.7)); m.eli((.8,1.0,.6),(0,1.7,1.5),grad('#c8602a','#ffd08a',.8,2.6),GLOW(.6),sub=3,am=.1,fr=2.4); m.p('tampa',(0,2.7,1.9)); [m.tubo([(x,2.9,1.9),(x*.7,1.9,2.3),(x*1.1,.7,2.3)],[.2,.24,.16],lenha(),LEN,7) for x in(-.8,-.4,0,.4,.8)]; exporta(m)
    m=Modelo('capa_r',.6,.5); Q=random.Random(5); [raiz(m,(math.cos(a)*.9,-.1,math.sin(a)*.9),(-math.cos(a)*.6,1.6,-math.sin(a)*.6),2.4,.2,Q,7,.03) for a in(i/8*TAU for i in range(8))]; m.eli((.8,.6,.8),(0,.4,0),lenha(),LEN,sub=3,am=.16,fr=2); exporta(m)
    m=Modelo('lamraiz',.4,.45); Q=random.Random(6); [m.tubo([(Q.uniform(-.3,.3),-.2,Q.uniform(-.3,.3)),(Q.uniform(-.2,.2),.8,Q.uniform(-.2,.2)),(Q.uniform(-.3,.3),Q.uniform(1.5,2.2),Q.uniform(-.3,.3))],[.2,.15,.02],lenha(),LEN,6) for _ in range(5)]; exporta(m)
def itens_():
    m=Modelo('cinto_l',.15,.4); m.torno([(.15,-.035),(.165,0),(.15,.035)],'#5a3a24',COURO,seg=24,ell=.75,fecha=False); [m.box((.07,.09,.05),(math.cos(a)*.17,0,math.sin(a)*.13),FERRO,ACO,rot=(0,-math.degrees(a),0)) for a in(.5,1.57,2.6,3.9,5.5)]; m.box((.08,.08,.03),(0,0,.14),OURO,BRONZE); exporta(m)
    m=Modelo('marreta',.25,.5); m.tubo([(0,-.5,0),(0,.62,0)],.026,CLARO,MAD,8); m.torno([(.12,-.24),(.14,-.18),(.13,.18),(.12,.24)],'#8a8274',PEDRA,pos=(0,.66,0),rot=(90,0,0),seg=12); [m.torno([(.142,-.02),(.152,0),(.142,.02)],OURO,BRONZE,pos=(0,.66,z),rot=(90,0,0),seg=14,fecha=False) for z in(-.14,.14)]; m.tubo([(0,-.5,0),(0,-.3,0)],.034,'#5a3a24',COURO,8); exporta(m)
    m=Modelo('pedrinha',.12,.4); m.box((.12,.17,.035),(0,0,0),'#a09684',PEDRA,bev=.02); m.box((.07,.012,.04),(0,.03,0),SEIVA,GLOW(.5)); m.torno([(.03,0),(.04,.006),(.03,.012)],OURO,BRONZE,pos=(0,.1,0),rot=(90,0,0),seg=10,fecha=False); exporta(m)
    m=Modelo('pao',.12,.4); m.eli((.13,.08,.09),(0,0,0),grad('#a8642c','#e8b468',-.05,.07),(.8,0,0,.3),sub=3); [m.box((.012,.02,.1),(x,.07,0),'#f0d8a8',PALHA,rot=(0,25,0)) for x in(-.05,0,.05)]; exporta(m)
    m=Modelo('seiva',.12,.4); m.eli((.075,.1,.075),(0,-.01,0),'#e88a2a',GLOW(.4),sub=3); m.eli((.03,.05,.03),(0,.09,0),'#ffc870',GLOW(.6),sub=2); exporta(m)
    m=Modelo('lamparina',.15,.4); m.torno([(.07,-.12),(.09,-.1),(.05,-.06),(.08,-.02),(.08,.06),(.04,.1)],OURO,BRONZE,seg=14); m.eli((.06,.07,.06),(0,.02,0),SEIVA,GLOW(1),sub=2); m.torno([(.05,0),(.058,.01),(.05,.02)],FERRO,ACO,pos=(0,.15,0),rot=(90,0,0),seg=12,fecha=False); exporta(m)
def tudo(): fora(); dentro_(); cavalo(); bichos(); cepa(); itens_()
