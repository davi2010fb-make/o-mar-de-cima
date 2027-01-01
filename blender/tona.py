# 4.0: A Tona. Barco à vela, balsas, gente, torre dos ventos, masmorra e o Galo de Ferro
from lib import *
import gente as G
CASCA='#6b4c33'; CLARO='#a88456'; OURO='#d8a24a'; FERRO='#4a4e54'; LAT='#b98a48'; VELA='#e6d8b8'; VERM='#c8553a'; AZUL='#3f7f92'
S=math.sin; C=math.cos
def lant(m,p,e=1): m.torno([(.05*e,-.16*e),(.12*e,-.12*e),(.13*e,.1*e),(.04*e,.2*e)],LAT,BRONZE,pos=p,seg=9); m.eli((.085*e,.1*e,.085*e),p,'#ffc070',GLOW(1.3),sub=2)
def casco(m,L=3.4,W=1.25,H=.95,cor=CASCA,f=AZUL):
    N=13; A=[]
    for i in range(N):
        t=-1+2*i/(N-1); w=W*(1-abs(t)**2.6)**.6 if t>0 else W*(1-.5*abs(t)**3); A.append((t*L,w,.16*t*t+(.34*max(0,t)**3)))
    for k in range(6):
        u=k/5; m.tubo([(w*S(u*1.45),y+H*(1-C(u*1.45))*1.05-.35,z) for z,w,y in A],[.1]*N,(f if k>=4 else cor),MAD,5); m.tubo([(-w*S(u*1.45),y+H*(1-C(u*1.45))*1.05-.35,z) for z,w,y in A],[.1]*N,(f if k>=4 else cor),MAD,5)
    for z in(-2.2,-1.2,-.2,.8,1.8): m.box((W*1.55*(1-.12*abs(z/2)),.07,.94),(0,-.02,z),CLARO,MAD,bev=.015)
    m.box((W*1.5,.1,.42),(0,.38,-1.9),CLARO,MAD); m.box((W*1.5,.1,.36),(0,.38,.9),CLARO,MAD); m.box((W*1.05,.95,.1),(0,.22,-L+.06),cor,MAD,bev=.03)
def tudo():
    Q=random.Random(40)
    m=Modelo('veleiro',1.2,.5); casco(m); m.tubo([(0,-.2,.75),(0,2.6,.72),(0,5.3,.66)],[.11,.09,.05],CLARO,MAD,8); m.tubo([(0,.5,3.1),(0,.9,4.3)],[.07,.04],CLARO,MAD,6); m.tubo([(0,5.2,.66),(0,2.9,2.5),(0,.85,4.2)],.012,'#b9a27a',PALHA,4); m.tubo([(0,5.2,.66),(0,2.6,-1.5),(0,.7,-3.3)],.012,'#b9a27a',PALHA,4); lant(m,(0,1.05,-3.25),1.3); m.tubo([(0,.5,-3.3),(0,.85,-3.3)],.03,FERRO,ACO,5)
    m.torno([(.2,0),(.22,.2),(.2,.42),(0,.43)],CASCA,MAD,pos=(.55,.02,2.0),seg=12); m.tubo([(-.5+.22*C(a),.08+.02*a,2.1+.22*S(a)) for a in[i*.6 for i in range(24)]],.03,'#b9a27a',PALHA,5)
    m.p('vela',(0,1.2,.7)); m.tubo([(0,1.2,.6),(0,1.25,-2.6)],.05,CLARO,MAD,6)
    import bmesh as _b; bm=_b.new(); NX,NY=14,16; gr=[]
    for a in range(NY+1):
        v=a/NY; y=1.34+v*3.72; w=3.15*(1-v*.955)**.86; gr.append([bm.verts.new((.62*S(min(1,(i_/NX)*1.06)**.8*math.pi)*(1-abs(v-.34)*1.05)*(1-v*.35)+.02*S(i_*1.9+a),y+.05*S(i_/NX*math.pi)*(1-v),.55-i_/NX*w)) for i_ in range(NX+1)])
    for a in range(NY):
        for i_ in range(NX): bm.faces.new([gr[a][i_],gr[a][i_+1],gr[a+1][i_+1],gr[a+1][i_]])
    m.add(finaliza(bm,lambda P,N:np.where(((P[:,1:2]>2.0)&(P[:,1:2]<3.1)),lin(VERM),lin(VELA))*(.86+.14*np.sin(P[:,1:2]*20)),PANO,60,[('SOLIDIFY',dict(thickness=.035))]))
    for v in(.25,.5,.75): y=1.34+v*3.72; w=3.15*(1-v*.955)**.86; m.tubo([(.62*S(min(1,t*1.06)**.8*math.pi)*(1-abs(v-.34)*1.05)*(1-v*.35)+.03,y,.55-t*w) for t in(0,.25,.5,.75,1)],.022,'#a8895c',MAD,5)
    m.p('leme',(0,.3,-3.45)); m.box((.07,1.1,.5),(0,-.1,-3.72),CASCA,MAD); m.tubo([(0,.62,-3.5),(0,.68,-2.5)],[.045,.03],CLARO,MAD,6); exporta(m)
    for k in(0,1):
        m=Modelo('balsa_t%d'%k,2.5,.5); w,d=(11,8) if k==0 else (7,7); n=int(d/.62)
        for i in range(n): z=-d/2+.31+i*d/n; m.box((w-Q.uniform(0,.5),.12,d/n-.05),(Q.uniform(-.12,.12),.0+Q.uniform(-.015,.015),z),Q.choice((CLARO,'#8f6c46','#9c7a50')),MAD,bev=.02)
        for x in(-w*.38,0,w*.38): m.tubo([(x,-.2,-d/2),(x,-.2,d/2)],.14,CASCA,MAD,7)
        for x in(-w*.4,w*.4):
            for z in(-d*.34,0,d*.34): m.torno([(.3,-.55),(.38,0),(.3,.55)],'#5f8f9a' if Q.random()<.5 else '#8a5a3a',MAD,pos=(x,-.5,z),rot=(90,0,0),seg=12)
        for x in(-w/2+.2,w/2-.2):
            for z in(-d/2+.2,d/2-.2): m.tubo([(x,-.5,z),(x,1.0,z)],[.1,.08],CASCA,MAD,7); m.tubo([(x-.1,.8,z),(x+.1,.86,z)],.05,'#b9a27a',PALHA,5)
        m.c('b',0,0,w/2,d/2,0,-.9,.06); exporta(m)
    m=Modelo('casa_t',2.5,.5); m.box((3.6,2.3,2.9),(0,1.15,0),AZUL,MAD,bev=.04); [m.box((3.66,.06,2.96),(0,.35+i*.42,0),CASCA,MAD,bev=.01) for i in range(5)]
    for i in range(9): x=-2.1+i*.525; m.tubo([(x,2.25,1.9),(x,2.95,.9),(x,3.3,0),(x,2.95,-.9),(x,2.25,-1.9)],[.27]*5,(VELA,VERM)[i%2],PANO,4)
    m.box((.95,1.8,.1),(-.7,.9,1.48),CLARO,MAD,bev=.03); m.box((.8,.7,.08),(.85,1.35,1.48),'#ffc778',GLOW(.9),bev=.02); m.box((.06,.75,.1),(.85,1.35,1.5),CASCA,MAD); m.box((.85,.06,.1),(.85,1.35,1.5),CASCA,MAD); lant(m,(-1.5,1.9,1.62),1.1); m.c('b',0,0,1.85,1.5,0,0,3.1); exporta(m)
    m=Modelo('mastros_t',3,.5)
    for i,(x,z,h) in enumerate(((0,0,17),(3.4,1.2,11),(-2.6,3.0,6.4))):
        m.tubo([(x,-3,z),(x+.2,h*.5,z),(x,h,z)],[.34,.27,.14],CASCA,MAD,9); m.c('c',x,z,.3,-3,h)
        for y,r in(((3.2,1.5),(9.2,1.4),(15,1.5)) if i==0 else ((6.2,1.5),) if i==1 else ((2.0,1.5),)): m.torno([(r,0),(r,.14),(.1,.16)],CLARO,MAD,pos=(x,y,z),seg=14); m.torno([(.3,-.6),(r*.95,0)],CASCA,MAD,pos=(x,y,z),seg=10,fecha=False); m.c('c',x,z,r,y-.3,y+.16)
    m.tubo([(0,16.5,0),(3.4,10.8,1.2)],.03,'#b9a27a',PALHA,4); m.tubo([(0,12,0),(-2.6,6.2,3)],.03,'#b9a27a',PALHA,4)
    for i in range(6): m.tubo([(-1.9+.1*i,7.2+i*.7,0),(1.9-.1*i,7.2+i*.7,0)],.25,(VELA,'#cbb890')[i%2],PANO,4)
    lant(m,(1.1,16,0),1.6); m.tubo([(0,16.4,0),(1.1,16.3,0)],.05,CASCA,MAD,5); exporta(m)
    m=Modelo('boia_t',1,.5); m.torno([(.1,-.9),(1.0,-.5),(1.15,.05),(.9,.4),(.3,.5)],VERM,(.5,.4,0,.4),seg=20); [m.tubo([(C(a)*.75,.35,S(a)*.75),(C(a)*.3,2.6,S(a)*.3)],.05,FERRO,ACO,5) for a in(0,1.57,3.14,4.71)]; m.torno([(.36,2.55),(.3,2.7),(.05,2.95)],FERRO,ACO,seg=10); m.eli((.16,.2,.16),(0,3.1,0),'#7df0ff',GLOW(1.2),sub=2)
    m.p('sino',(0,2.5,0)); m.torno([(.44,1.72),(.34,1.95),(.24,2.25),(.1,2.42),(0,2.45)],LAT,BRONZE,seg=16,esp=.03); m.eli((.09,.12,.09),(0,1.72,0),FERRO,ACO,sub=2); exporta(m)
    m=Modelo('cantora_t',4,.5); c=grad('#142630','#3c5a68',-2,4); m.funde([m.eli((6.2,3.9,15),(0,-.9,0),c,(.5,0,.02,.5),sub=4),m.eli((5,3.0,8),(0,-1,-11),c,(.5,0,.02,.5),sub=3),m.eli((4.6,3.3,7),(0,-.7,11),c,(.5,0,.02,.5),sub=3)],.5,5200,2)
    for s in(-1,1): m.eli((.28,.34,.2),(s*4.2,.5,14.6),'#101820',OLHO,sub=2); m.poli([(0,0),(s*6.5,-2.5),(s*8,-5),(s*2,-4)][::s],.3,'#1d3a4c',(.5,0,0,.4),pos=(s*4.6,-.4,5),rot=(70,0,0))
    m.torno([(4.6,2.62),(4.2,3.02),(0,3.3)],'#7a6a44',(.9,0,0,.8),seg=26,ell=1.9)
    for i in range(46): a=Q.uniform(0,TAU); r=Q.uniform(.4,1)**.5; x,z=C(a)*4*r,S(a)*7.6*r; h=Q.uniform(.3,.9); m.tubo([(x,2.9,z),(x+Q.uniform(-.2,.2),3.0+h,z+Q.uniform(-.2,.2))],[.06,.01],Q.choice(('#6fae5a','#8fc070','#4f8a50')),PALHA,4); Q.random()<.4 and m.eli((.11,.09,.11),(x,3.05+h,z),Q.choice(('#ffb0c8','#ffd890','#e8f0ff')),PANO,sub=1)
    for x,z,h in((2.2,-4,3.6),(-2,3.6,4.4)): m.tubo([(x,2.8,z),(x+.3,3+h*.5,z),(x-.1,3+h,z+.2)],[.24,.16,.08],CASCA,MAD,7); [m.eli((Q.uniform(.8,1.2),Q.uniform(.5,.8),Q.uniform(.8,1.2)),(x+Q.uniform(-.9,.9),3+h+Q.uniform(-.3,.6),z+Q.uniform(-.9,.9)),Q.choice(('#5f9a58','#7ab068')),PALHA,sub=2) for _ in range(5)]
    m.torno([(.9,2.9),(.75,3.35),(.45,3.4),(.4,3.1)],'#2a4a5c',(.5,0,0,.5),pos=(0,0,9.2),seg=14); [m.c('c',0,z,r,-3,t) for z,r,t in((0,4.3,3.12),(4.6,3.7,3.06),(-4.6,3.7,3.06),(8.6,3.4,2.7),(-8.6,3.2,1.9),(12.6,2.6,2.0),(-12.8,2.2,1.0))]; exporta(m)
    m=Modelo('torre_v',5,.5)
    for i in range(7): r=6.4-i*.55; m.torno([(r,i*5-3),(r-.3,i*5+1.6),(r-.45,i*5+2)],('#cfc6b4','#7f9aa4')[i%2],PEDRA,seg=22,fecha=False); m.torno([(r+.15,i*5+1.7),(r+.2,i*5+2),(r-.5,i*5+2.1)],CASCA,MAD,seg=22)
    for i in range(10): a=i*TAU/10; m.tubo([(C(a)*6.6,-3,S(a)*6.6),(C(a)*3.1,31,S(a)*3.1)],[.3,.16],CASCA,MAD,6)
    m.torno([(3.6,31),(3.9,31.6),(0,35.5)],VERM,MAD,seg=18); m.box((3,4,1.4),(0,1.8,6.4),'#cfc6b4',PEDRA,bev=.08); m.box((4.6,.3,3.6),(0,-.1,8.2),CLARO,MAD); m.c('c',0,0,6.5,-3,36); m.c('b',0,9,3.4,2.4,0,-1,.06); m.box((6.8,.16,4.8),(0,-.02,9),CLARO,MAD); [lant(m,(s*1.9,3,7.3),1.6) for s in(-1,1)]
    for i in range(12): a=i*2.1; y=6+i*2; r=6.1-y*.11; m.box((.7,1.1,.3),(C(a)*r,y,S(a)*r),'#ffcf80',GLOW(.9),rot=(0,90-math.degrees(a),0))
    m.p('pas',(0,26,5.2)); m.eli((.9,.9,.7),(0,26,5.6),LAT,BRONZE,sub=3)
    for k in range(6):
        a=k*TAU/6; m.tubo([(0,26,5.5),(C(a)*9.5,26+S(a)*9.5,5.6)],[.2,.08],CASCA,MAD,6)
        for j in range(5): r=2.6+j*1.5; m.tubo([(C(a)*r,26+S(a)*r,5.6),(C(a)*r-S(a)*(1.9+j*.16),26+S(a)*r+C(a)*(1.9+j*.16),5.95)],.5,(VELA,VERM)[k%2],PANO,4)
    exporta(m)
    m=Modelo('pedra_t',2,.5); m.funde([m.eli((Q.uniform(1.6,2.8),Q.uniform(1.8,4.4),Q.uniform(1.6,2.6)),(Q.uniform(-2.4,2.4),Q.uniform(-.6,.4),Q.uniform(-2.2,2.2)),grad('#2c363e','#8f9c9e',-1,4),PEDRA,sub=3) for _ in range(6)],.34,1500,1); [m.torno([(.12,0),(.02,.3)],'#e8e0d0',BARRO,pos=(Q.uniform(-3,3),.2,Q.uniform(-3,3)),seg=6) for _ in range(14)]; m.c('c',0,0,3.6,-3,2.6); exporta(m)
    m=Modelo('pedra_p',2,.5); m.funde([m.torno([(4.4,-3),(4.1,0),(3.7,1.9),(3.5,2.5),(0,2.6)],grad('#2c363e','#9aa6a6',-1,2.8),PEDRA,seg=26,ond=.16,nond=7)]+[m.eli((1.5,1.3,1.4),(C(a)*3.7,-.2,S(a)*3.7),grad('#2c363e','#9aa6a6',-1,2.8),PEDRA,sub=3) for a in(.4,1.9,3.6,5.1)],.3,1700,0); m.c('c',0,0,3.5,-3,2.6); exporta(m)
    m=Modelo('mesa_e',.8,.5); m.torno([(1.0,0),(.5,.2),(.4,.8),(1.3,1.0),(1.35,1.12),(0,1.14)],'#cfd6d8',PEDRA,seg=24); [m.eli((.05,.03,.05),(C(a)*1.15,1.15,S(a)*1.15),'#b8d8ff',GLOW(1),sub=1) for a in[i*TAU/8 for i in range(8)]]; m.p('seta',(0,1.15,0)); m.poli([(-.1,-.5),(-.1,.5),(-.25,.5),(0,1.0),(.25,.5),(.1,.5),(.1,-.5)],.07,LAT,BRONZE,pos=(0,1.2,0),rot=(90,0,0)); m.eli((.12,.12,.12),(0,1.26,0),'#dff0ff',GLOW(1.1),sub=2); m.c('c',0,0,1.2,0,1.1); exporta(m)
    # masmorra
    m=Modelo('cata_i',.8,.5); m.torno([(.7,0),(.3,.2),(.16,.5)],FERRO,ACO,seg=14); m.tubo([(0,.3,0),(0,2.3,0)],[.1,.08],FERRO,ACO,7); m.p('giro',(0,2.3,0)); m.eli((.2,.2,.2),(0,2.3,0),LAT,BRONZE,sub=2)
    for k in range(4): a=k*TAU/4; m.tubo([(0,2.3,0),(C(a)*1.1,2.3,S(a)*1.1)],.045,FERRO,ACO,5); m.torno([(.05,-.3),(.3,-.1),(.34,.12)],(VERM,VELA)[k%2],(.5,.3,0,.3),pos=(C(a)*1.15,2.3,S(a)*1.15),rot=(0,-math.degrees(a),90),seg=10,esp=.02)
    m.p('luz',(0,2.3,0)); m.eli((.13,.13,.13),(0,2.62,0),'#7df0ff',GLOW(1.4),sub=2); exporta(m)
    m=Modelo('boca_v',1,.5); m.torno([(1.5,0),(1.25,.3),(1.2,.9),(.9,1.0)],LAT,BRONZE,seg=22,fecha=False,esp=.1,rot=(90,0,0)); [m.box((.16,2.1,.06),(0,0,.5),FERRO,ACO,rot=(0,0,a)) for a in(0,45,90,135)]; exporta(m)
    m=Modelo('ponte_v',1,.5); [m.box((3.2,.14,.56),(0,-.08,-.5+i*-1+Q.uniform(-.02,.02)) if 0 else (Q.uniform(-.04,.04),-.08,-3.72+i*.62),Q.choice((CLARO,'#8f6c46')),MAD,bev=.02) for i in range(13)]; [m.tubo([(x,-.05,-4),(x,-.05,4)],.1,LAT,BRONZE,6) for x in(-1.5,1.5)]; exporta(m)
    m=Modelo('engre_i',1,.6)
    for r,x,y,t in((2.6,0,0,20),(1.5,3.9,1.0,12),(1.1,-3.4,-1.2,9)): m.torno([(r,-.16),(r,.16),(r*.72,.18),(r*.72,-.18)],LAT,(.45,.8,0,.5),pos=(x,y,.2),rot=(90,0,0),seg=28); [m.box((.34,.34,.3),(x+C(a)*(r+.1),y+S(a)*(r+.1),.2),LAT,(.45,.8,0,.5),rot=(0,0,math.degrees(a))) for a in[i*TAU/t for i in range(t)]]; [m.box((r*1.5,.2,.14),(x,y,.2),FERRO,ACO,rot=(0,0,a)) for a in(20,80,140)]; m.eli((r*.16,)*3,(x,y,.3),LAT,BRONZE,sub=2)
    exporta(m)
    # o Galo de Ferro
    F=(.42,.85,0,.55); m=Modelo('galo_f',1.6,.6); c=grad('#2a2e34','#6a5a48',0,3.4)
    m.funde([m.eli((1.0,1.05,1.5),(0,2.3,0),c,F,sub=4),m.eli((.62,.95,.7),(0,3.2,1.1),c,F,sub=3),m.eli((.7,.7,.8),(0,2.6,-1.1),c,F,sub=3)],.14,2600,1)
    for s in(-1,1):
        m.tubo([(s*.45,1.6,.1),(s*.55,.9,-.25),(s*.5,.12,.1)],[.2,.13,.1],FERRO,ACO,7); [m.tubo([(s*.5,.1,.1),(s*.5+x,.05,.1+z)],[.09,.03],LAT,BRONZE,5) for x,z in((-.3,.7),(0,.85),(.3,.7),(0,-.5))]
    for i in range(6): m.torno([(.9-.06*i,-.05),(.95-.06*i,.05)],LAT,F,pos=(0,2.3+.02*i,-.9+i*.4),rot=(90,0,0),seg=20,fecha=False,ell=1.05)
    m.p('cab',(0,3.7,1.4)); m.eli((.42,.46,.52),(0,4.05,1.55),c,F,sub=3); m.torno([(.26,0),(.14,.4),(0,.95)],LAT,BRONZE,pos=(0,4.0,1.9),rot=(100,0,0),seg=10); [m.eli((.1,.1,.06),(s*.33,4.2,1.82),'#ff6a3a',GLOW(1.4),sub=2) for s in(-1,1)]; [m.poli([(-.16,0),(0,.75-abs(i-1.5)*.16),(.16,0)],.07,VERM,(.5,.6,0,.4),pos=(0,4.4-.05*abs(i-1),1.85-i*.28),rot=(0,90,0)) for i in range(4)]; m.eli((.12,.34,.1),(0,3.62,1.95),VERM,(.5,.6,0,.4),sub=2)
    for s,n in((-1,'asE'),(1,'asD')):
        m.p(n,(s*.85,2.8,.3))
        for i in range(6): m.poli([(0,-.17),(0,.17),(s*(2.9-i*.3),.12),(s*(3.05-i*.3),-.02)][::s],.06,(LAT,'#7a6a50')[i%2],F,pos=(s*.8,2.95-i*.22,.5-i*.28),rot=(8*i,0,-s*(6+i*7)))
    m.p('cau',(0,2.9,-1.6))
    for i in range(7): a=-.9+i*.3; m.tubo([(0,2.8,-1.6),(S(a)*1.1,4.1+C(a)*.5,-2.6),(S(a)*2.0,4.0+C(a)*.7,-3.6),(S(a)*2.3,3.2+C(a)*.4,-4.1)],[.16,.2,.15,.03],(LAT,VERM,'#3a4a50')[i%3],F,6)
    m.p('eng',(0,2.35,-1.75)); m.torno([(.62,-.12),(.62,.12),(.3,.14),(.3,-.14)],LAT,BRONZE,pos=(0,2.35,-1.8),rot=(90,0,0),seg=20); [m.box((.18,.2,.2),(C(a)*.68,2.35+S(a)*.68,-1.8),LAT,BRONZE,rot=(0,0,math.degrees(a))) for a in[i*TAU/10 for i in range(10)]]; m.eli((.27,.27,.2),(0,2.35,-1.84),'#7df0ff',GLOW(1.5),sub=3); exporta(m)
    m=Modelo('pandorga',.5,.5); m.poli([(0,1.1),(.85,.1),(0,-1.2),(-.85,.1)],.04,VERM,PANO); m.poli([(0,1.0),(.4,.1),(0,-1.1),(-.4,.1)],.06,VELA,PANO); m.tubo([(0,1.1,0),(0,-1.2,0)],.03,CLARO,MAD,5); m.tubo([(-.85,.1,0),(.85,.1,0)],.03,CLARO,MAD,5); [m.eli((.11,.14,.05),(s*.22,.28,.05),'#ffb040',GLOW(1.3),sub=2) for s in(-1,1)]; m.poli([(-.26,-.14),(0,-.3),(.26,-.14),(0,-.2)],.03,'#2a1a14',PANO,pos=(0,0,.05)); m.p('rabo',(0,-1.2,0)); m.tubo([(0,-1.2,0),(.2,-1.8,0),(-.15,-2.4,0),(.1,-3.0,0)],.025,'#b9a27a',PALHA,4); [m.poli([(-.22,.1),(.22,-.1),(.22,.1),(-.22,-.1)],.03,(AZUL,VELA,VERM)[i%3],PANO,pos=((.15,-.05,-.05)[i],-1.7-i*.55,0)) for i in range(3)]; exporta(m)
    # itens
    m=Modelo('olho_s',.2,.45); m.eli((.17,.17,.17),(0,0,0),'#ff9a5a',GLOW(.9),sub=3); m.eli((.2,.17,.2),(0,.05,-.02),'#16262c',(.3,.1,0,.4),sub=3); m.eli((.2,.12,.2),(0,-.1,-.02),'#22383f',(.3,.1,0,.4),sub=3); m.torno([(.05,.2),(.07,.235),(.05,.27)],LAT,BRONZE,seg=12); exporta(m)
    # segunda parte da Tona: ilhota do temporal, para-raios, Vovó Casco e as cracas dela
    m=Modelo('ilhota_r',3,.5); g1=grad('#20282f','#7f8b90',-1,2.4)
    m.funde([m.torno([(11.6,-3),(11.0,-.4),(10.4,.5),(9.9,.82),(0,.86)],g1,PEDRA,seg=34,ond=.12,nond=9)]+[m.eli((Q.uniform(1.4,2.4),Q.uniform(.9,1.9),Q.uniform(1.4,2.2)),(C(a)*10.3,-.3,S(a)*10.3),g1,PEDRA,sub=3) for a in(.5,1.4,2.7,3.5,4.6,5.7)]+[m.torno([(3.2,.5),(2.7,1.7),(2.3,1.95),(0,2.0)],g1,PEDRA,seg=18,ond=.16,nond=5)],.34,3600,0)
    for k in range(9): a=k*.7; m.tubo([(C(a)*(3+k*.72),.84,S(a)*(3+k*.72)),(C(a+.1)*(4+k*.72),.87,S(a+.1)*(4+k*.72)),(C(a+.3)*(4.7+k*.7),.85,S(a+.3)*(4.7+k*.7))],[.05,.09,.02],'#9fd8ff',GLOW(.35),4)
    m.c('c',0,0,10.1,-3,.84); m.c('c',0,0,2.6,-1,1.98); exporta(m)
    m=Modelo('pararaio',1,.5); m.torno([(.62,0),(.66,.1),(.5,.24),(.3,.34),(.26,1.5),(.3,1.55),(.16,1.6)],FERRO,ACO,seg=18); m.torno([(.33,.7),(.38,.76),(.33,.82)],LAT,BRONZE,seg=18); m.tubo([(.26,.95,0),(.52,.95,0),(.56,1.0,0)],[.04,.04,.09],LAT,BRONZE,6); m.p('haste',(0,0,0)); m.torno([(.1,.3),(.09,3.4),(.02,4.3)],LAT,BRONZE,seg=10)
    for k in range(3): m.torno([(.2-.03*k,2.2+k*.42),(.25-.03*k,2.26+k*.42),(.2-.03*k,2.32+k*.42)],'#5a3a8a' if k==1 else LAT,BRONZE,seg=12)
    [m.tubo([(0,3.5,0),(C(a)*.34,3.8,S(a)*.34),(C(a)*.4,4.1,S(a)*.4)],[.035,.03,.01],LAT,BRONZE,5) for a in(0,2.09,4.19)]; m.c('c',0,0,.5,0,1.5); exporta(m)
    m=Modelo('jabota',5,.5); cs=grad('#2a3a2c','#7f8f58',-1,4.4); pe=grad('#1e3236','#4f7a78',-2.5,1.6)
    m.funde([m.torno([(12.2,-1.2),(12.4,.1),(11.4,.95),(8.9,1.15),(8.5,2.1),(6.2,2.45),(5.7,3.35),(3.6,3.75),(0,3.9)],cs,PEDRA,seg=44,ond=.06,nond=13,ell=1)],.36,5200,0)
    for (n,r,y,e) in((13,10.2,1.02,1.5),(9,7.2,2.3,1.35),(6,4.5,3.55,1.2)):
        for k in range(n): a=k/n*math.tau; m.eli((e,.2,e*.9),(C(a)*r,y,S(a)*r),['#5f7a48','#8a9a5c','#4a6a50'][k%3],(.8,0,.02,.1),sub=3)
    for k in range(26): a=Q.uniform(0,6.28); r=Q.choice([6.6,7.8,9.3,10.8]); y=2.35 if r<8.3 else 1.1; m.poli([(-.05,0),(.05,0),(.16,Q.uniform(.4,.8)),(0,Q.uniform(.9,1.3))],.02,Q.choice(['#7fa84c','#a8c060','#5f9a6a']),PANO,pos=(C(a)*r,y,S(a)*r),rot=(0,Q.uniform(0,180),0))
    m.tubo([(0,3.8,0),(.2,5.2,.1),(-.1,6.6,.3),(.3,7.6,.2)],[.42,.3,.22,.1],'#5a4030',MAD,8); m.funde([m.eli((Q.uniform(1,1.7),Q.uniform(.6,1),Q.uniform(1,1.7)),(Q.uniform(-1.6,1.8),7.6+Q.uniform(-.5,.9),Q.uniform(-1.4,1.6)),grad('#3f6a44','#9ec06a',6.6,9),PANO,sub=2) for _ in range(7)],.34,900,1)
    m.p('cab',(0,-.3,11)); m.funde([m.tubo([(0,-1,10),(0,.1,13),(0,1.2,15.4)],[2.1,1.6,1.3],pe,PELE,14),m.eli((1.75,1.45,2.3),(0,1.75,17),pe,PELE,sub=4),m.eli((1.2,.8,1.3),(0,1.25,18.5),pe,PELE,sub=3)],.26,2600,2)
    for s_ in(-1,1): m.eli((.3,.34,.3),(s_*1.45,2.1,17.7),'#0c1012',(.1,.2,0,.6),sub=3); m.eli((.1,.1,.1),(s_*1.68,2.24,17.84),'#ffe6b0',GLOW(.8),sub=2); m.eli((.5,.16,.5),(s_*1.36,2.46,17.6),'#35555a',(.6,0,0,.2),sub=2)
    for (nm,s_,z,L_) in(('nE',-1,7,1),('nD',1,7,1),('pE',-1,-8,.7),('pD',1,-8,.7)): m.p(nm,(s_*9,-.8,z)); m.poli([(0,-1.8*L_),(0,1.9*L_),(s_*4.6*L_,1.3*L_),(s_*9.5*L_,-2.6*L_),(s_*5*L_,-2.4*L_)][::s_],.5,'#3f6664',(.5,0,.04,.25),pos=(s_*9,-.9,z),rot=(90,0,0))
    exporta(m)
    m=Modelo('craca_t',1,.5); m.torno([(.95,-.2),(.8,.3),(.56,.85),(.46,.98),(.38,.9),(.3,.3),(0,.2)],grad('#8a7a70','#e8dccc',-.1,1),BARRO,seg=14,ond=.14,nond=7); [m.torno([(.3,-.1),(.2,.3),(.12,.34),(.08,.1)],'#d8c8b8',BARRO,pos=(C(a)*.95,0,S(a)*.95),seg=8) for a in(.3,1.5,2.4,3.9,5.2)]; m.eli((.3,.2,.3),(0,.52,0),'#ff7a8a',GLOW(.8),sub=3); m.p('tampa',(0,.9,0)); m.torno([(.44,.86),(.3,1.08),(0,1.2)],'#a89888',BARRO,seg=7); exporta(m)
    m=Modelo('garrafa_t',.25,.45); m.torno([(0,-.24),(.13,-.23),(.15,-.05),(.13,.06),(.05,.14),(.05,.24),(.065,.25),(.05,.27)],'#5a8fa8',(.1,.1,0,.6),seg=18); m.torno([(.045,.24),(.05,.32),(0,.33)],'#a88456',MAD,seg=10); m.tubo([(0,-.2,.155),(.05,-.12,.158),(-.03,-.05,.16),(.04,.04,.14)],[.012]*4,'#dff2ff',GLOW(1.6),4); m.tubo([(.0,-.2,-.155),(-.05,-.12,-.158),(.03,-.05,-.16),(-.04,.04,-.14)],[.012]*4,'#dff2ff',GLOW(1.6),4); exporta(m)
    # Quartos de Ninar: a caixa de brinquedo enterrada, o móbile, o tambor, o tabuleiro e os quatro brinquedos
    m=Modelo('quarto_b',3,.5); cA,cB,cC='#9a5a48','#c8a46a','#4f7f86'
    m.box((6.4,4.9,.34),(0,2.0,-2.3),cA,MAD,bev=.06); [m.box((.34,4.9,4.4),(s_*3.05,2.0,-.1),cA,MAD,bev=.06) for s_ in(-1,1)]; [m.box((1.5,4.9,.34),(s_*2.42,2.0,2.1),cA,MAD,bev=.06) for s_ in(-1,1)]; m.box((3.4,1.15,.34),(0,3.95,2.1),cA,MAD,bev=.06)
    for x in(-3.1,3.1):
        for z in(-2.35,2.15): m.box((.5,5.1,.5),(x,2.05,z),cB,MAD,bev=.08)
    for y in(4.5,): [m.box((6.7,.42,.46),(0,y,z),cB,MAD,bev=.08) for z in(-2.35,2.15)]; [m.box((.46,.42,4.7),(x,y,-.1),cB,MAD,bev=.08) for x in(-3.1,3.1)]
    m.box((6.9,.3,5.2),(.0,5.15,-.75),cC,MAD,rot=(-14,0,4),bev=.08); m.box((7.1,.16,.5),(0,5.9,1.75),cB,MAD,rot=(-14,0,4),bev=.05)
    m.eli((1.05,.95,1.05),(1.5,5.1,.9),'#c9a27a',(.9,0,0,.05),sub=3); [m.eli((.34,.34,.2),(1.5+s_*.72,5.92,.9),'#b08a64',(.9,0,0,.05),sub=2) for s_ in(-1,1)]; [m.eli((.1,.1,.08),(1.5+s_*.34,5.3,1.88),'#1a1412',(.2,.1,0,.5),sub=2) for s_ in(-1,1)]; m.eli((.3,.22,.2),(1.5,4.98,1.95),'#e0c8a4',(.9,0,0,.05),sub=2)
    m.p('corda',(3.3,2.3,-.2)); m.tubo([(3.2,2.3,-.2),(4.1,2.3,-.2)],[.16,.16],LAT,BRONZE,10); [m.torno([(.3,0),(.62,.0),(.7,.1),(.62,.2),(.3,.2)],LAT,BRONZE,pos=(4.2,2.3+s_*.62,-.2),rot=(0,0,90),seg=18,fecha=False) for s_ in(-1,1)]; m.box((.2,.5,.3),(4.15,2.3,-.2),LAT,BRONZE,bev=.05)
    m.c('b',0,-2.3,3.3,.3,0,-2,5); m.c('b',-3.05,-.1,.3,2.4,0,-2,5); m.c('b',3.05,-.1,.3,2.4,0,-2,5); m.c('b',-2.4,2.1,.9,.3,0,-2,5); m.c('b',2.4,2.1,.9,.3,0,-2,5); exporta(m)
    def corda_(m): m.tubo([(0,0,0),(0,9,0)],.03,'#c8b48a',PALHA,4); [m.tubo([(C(a)*1.25,0,S(a)*1.25),(0,2.6,0)],.022,'#c8b48a',PALHA,4) for a in(.4,2.5,4.6)]
    m=Modelo('mob_a',.6,.45); st=[(1.9*(1 if k%2==0 else .62)*S(k*math.pi/5),1.9*(1 if k%2==0 else .62)*C(k*math.pi/5)) for k in range(10)]; m.poli(st[::-1],.34,'#e8b64a',MAD,pos=(0,-.17,0),rot=(90,0,0),bev=.06); m.torno([(.7,0),(.7,.03),(0,.03)],'#fff0c0',MAD,seg=18); corda_(m); exporta(m)
    m=Modelo('mob_b',.6,.45); m.torno([(0,-.34),(1.55,-.34),(1.68,-.2),(1.68,-.1),(1.55,0),(0,0)],'#c9d4de',MAD,seg=28); [m.torno([(r,0),(r,.02),(0,.02)],'#9aa8b8',MAD,pos=(x,0,z),seg=12) for x,z,r in((.7,.5,.34),(-.6,-.4,.5),(-.2,.9,.2),(.5,-.9,.24))]; corda_(m); exporta(m)
    m=Modelo('mob_c',.6,.45); m.poli([(-1.7,-.1),(-1.2,-.85),(0,-1.15),(1.1,-.7),(1.5,-.2),(2.3,-.9),(2.2,.9),(1.5,.25),(1.1,.75),(0,1.15),(-1.2,.8)][::-1],.34,'#4f9aa8',MAD,pos=(0,-.17,0),rot=(90,0,0),bev=.06); m.torno([(.16,0),(.16,.04),(0,.04)],'#101418',MAD,pos=(-1.05,0,-.3),seg=10); [m.box((.1,.03,1.1),(x,0,0),'#2f6f80',MAD,bev=.01) for x in(-.2,.3,.8)]; corda_(m); exporta(m)
    m=Modelo('tambor_m',1,.5); m.box((1.1,4.4,3.2),(-8.3,2.2,0),'#6a4636',MAD,bev=.1); m.box((1.1,4.4,3.2),(8.3,2.2,0),'#6a4636',MAD,bev=.1); m.p('rolo',(0,2.9,0)); m.torno([(0,-7.6),(1.9,-7.6),(2.0,-7.4),(2.0,7.4),(1.9,7.6),(0,7.6)],LAT,BRONZE,pos=(0,2.9,0),rot=(0,0,90),seg=40); [m.eli((.13,.24,.13),(Q.uniform(-7,7),2.9+2.06*C(a),2.06*S(a)),'#f0d890',BRONZE,rot=(math.degrees(a),0,0),sub=1) for a in[Q.uniform(0,6.28) for _ in range(90)]]; exporta(m)
    m=Modelo('tabul_m',1,.5); m.box((12.4,.3,12.4),(0,-.15,0),'#8a6a4a',MAD,bev=.05); m.box((12.0,.06,12.0),(0,.0,0),'#3f6a5c',PANO,bev=.01)
    for (x,z,w,d) in((0,6.1,12.6,.3),(0,-6.1,12.6,.3),(6.1,0,.3,12.6),(-6.1,0,.3,12.6),(-1.75,3,8.5,.3),(1.75,0,8.5,.3),(-1.75,-3,8.5,.3)): m.box((w,.8,d),(x,.4,z),CLARO,MAD,bev=.05)
    for (x,z) in((-1,5.2),(1.6,3.9),(0,1.0),(-2.4,2.2),(-1,-.8),(1.9,-2.2),(1.5,-5.2),(-2,-3.9)): m.torno([(.62,.032),(.62,.05),(.5,.05),(.48,.036),(0,.036)],'#0a0c0e',(.9,0,0,.05),pos=(x,0,z),seg=20); m.torno([(.64,.03),(.7,.07),(.58,.07)],LAT,BRONZE,pos=(x,0,z),seg=20,fecha=False)
    m.torno([(.95,.032),(.95,.045),(0,.045)],'#ffc060',GLOW(.7),pos=(-5,0,-4.7),seg=24); m.torno([(.97,.03),(1.05,.09),(.92,.09)],LAT,BRONZE,pos=(-5,0,-4.7),seg=24,fecha=False); exporta(m)
    m=Modelo('bola_m',.4,.4); m.eli((.42,.42,.42),(0,0,0),lambda P,N:lin('#2f8fa8')+(lin('#ffe6b0')-lin('#2f8fa8'))*(np.sin(P[:,0:1]*14+P[:,1:2]*9)>.55),(.06,.1,0,.8),sub=4); exporta(m)
    m=Modelo('prato_m',1,.5); m.torno([(0,-.3),(1.9,-.3),(2.2,-.16),(2.2,0),(0,0)],'#a87858',MAD,seg=32); [m.box((.14,.03,1.0),(C(a)*1.4,.0,S(a)*1.4),'#f0dcae',MAD,rot=(0,90-math.degrees(a),0),bev=.01) for a in(0,1.571,3.1416,4.712)]; m.torno([(.5,-1.6),(.4,-.9),(.2,-.3)],FERRO,ACO,seg=14); exporta(m)
    m=Modelo('brinq0',.3,.4); m.poli([(.34*(1 if k%2==0 else .5)*S(k*math.pi/5),.34*(1 if k%2==0 else .5)*C(k*math.pi/5)) for k in range(10)][::-1],.12,'#e8b64a',PANO,bev=.03); m.eli((.04,.04,.03),(-.08,.05,.07),'#1a1412',(.3,0,0,.5),sub=1); m.eli((.04,.04,.03),(.08,.05,.07),'#1a1412',(.3,0,0,.5),sub=1); exporta(m)
    m=Modelo('brinq1',.3,.4); m.torno([(.02,-.34),(.06,-.24),(.3,0),(.33,.08),(.22,.16),(.06,.2),(.045,.42),(.07,.46),(0,.48)],listras('#c8553a','#e8d8b0','#3f7f92',passo=.07),MAD,seg=26); exporta(m)
    m=Modelo('brinq2',.3,.4); [m.eli((r,r,r),p,c_,(.06,.1,0,.8),sub=3) for r,p,c_ in((.17,(0,-.08,0),'#3fa0b8'),(.13,(.22,-.12,.1),'#d8704a'),(.12,(-.2,-.13,.08),'#e8c860'),(.1,(.03,.14,.02),'#7ab87a'))]; exporta(m)
    m=Modelo('brinq3',.3,.4); m.poli([(-.34,0),(-.24,-.18),(.24,-.18),(.36,.02)],.2,'#b0452f',MAD,pos=(0,-.08,0),bev=.04); m.tubo([(0,-.05,0),(0,.42,0)],.02,CLARO,MAD,6); m.poli([(.03,.0),(.28,.04),(.03,.38)],.02,VELA,PANO); exporta(m)
    # móveis dos quartos, do tamanho que uma criança lembra
    def letra(m,L,cor,z,rot):
        for (x,y,w,h) in L: m.box((w,h,.05),(x,y,z),cor,MAD,rot=rot,bev=.01)
    m=Modelo('cubo_g',1,.5); m.box((1.8,1.8,1.8),(0,.9,0),'#c8a874',MAD,bev=.12)
    for (ry,cor,L) in((0,'#b0452f',[(-.3,.9,.16,1),(.3,.9,.16,1),(0,1.34,.5,.16),(0,.9,.5,.14)]),(90,'#3f7f92',[(-.3,.9,.16,1),(0,1.34,.5,.16),(0,.9,.44,.14),(0,.46,.5,.16),(.3,1.12,.16,.3),(.3,.68,.16,.3)]),(180,'#d8a24a',[(-.28,.9,.16,1),(0,1.34,.56,.16),(0,.46,.56,.16)]),(270,'#5f8a4a',[(0,.9,.18,1),(0,1.34,.6,.16),(0,.46,.6,.16)])):
        c_,s_=C(math.radians(ry)),S(math.radians(ry))
        for (x,y,w,h) in L: m.box((w,h,.06),(x*c_+.9*s_,y,-x*s_+.9*c_),cor,MAD,rot=(0,ry,0),bev=.015)
        for (x,y,w,h) in((0,1.7,1.5,.06),(0,.1,1.5,.06),(-.74,.9,.06,1.6),(.74,.9,.06,1.6)): m.box((w,h,.05),(x*c_+.9*s_,y,-x*s_+.9*c_),cor,MAD,rot=(0,ry,0),bev=.01)
    m.c('b',0,0,.9,.9,0,0,1.8); exporta(m)
    m=Modelo('giz_g',.8,.5); m.tubo([(-1.6,.24,0),(1.3,.24,0)],[.24,.24],'#c8553a',MAD,14); m.tubo([(1.3,.24,0),(1.75,.24,0),(1.95,.24,0)],[.24,.11,.04],'#d8704a',MAD,14); m.tubo([(-1.1,.24,0),(.7,.24,0)],[.25,.25],'#e8d8b8',PANO,14); m.tubo([(-1.75,.22,.9),(.9,.22,1.3)],[.22,.22],'#3f7f92',MAD,14); m.tubo([(.9,.22,1.3),(1.5,.22,1.39)],[.22,.05],'#4f93a8',MAD,14); m.c('b',0,.4,1.7,.7,0,0,.45); exporta(m)
    m=Modelo('bloco_l',.8,.5); m.torno([(.7,0),(.7,.9),(0,.9)],'#5f8a4a',MAD,seg=24); m.poli([(-.75,0),(.75,0),(0,1.1)],.7,'#d8a24a',MAD,pos=(0,.9,0),bev=.04); m.c('c',0,0,.7,0,1.5); exporta(m)
    m=Modelo('urso_g',2,.5); pu=(.95,0,0,.05); cu='#a07a52'
    m.funde([m.eli((1.15,1.3,1.0),(0,1.3,0),cu,pu,sub=3),m.eli((.92,.85,.82),(0,2.95,.1),cu,pu,sub=3)]+[m.eli((.32,.34,.2),(s_*.68,3.62,.05),cu,pu,sub=2) for s_ in(-1,1)]+[m.tubo([(s_*.9,1.9,.2),(s_*1.5,1.35,.5),(s_*1.55,.85,.9)],[.38,.36,.34],cu,pu,10) for s_ in(-1,1)]+[m.tubo([(s_*.6,.5,.4),(s_*.85,.42,1.3),(s_*.95,.46,1.95)],[.5,.44,.42],cu,pu,10) for s_ in(-1,1)],.12,5200,2)
    m.eli((.42,.32,.3),(0,2.75,.82),'#d8c09a',pu,sub=3); m.eli((.13,.09,.08),(0,2.9,1.1),'#2a1c18',(.3,0,0,.4),sub=2); m.eli((.12,.12,.06),(-.34,3.12,.84),'#1a1412',(.15,.1,0,.6),sub=2); m.box((.24,.05,.04),(.34,3.12,.88),'#1a1412',PANO,rot=(0,0,45),bev=.01); m.box((.24,.05,.04),(.34,3.12,.88),'#1a1412',PANO,rot=(0,0,-45),bev=.01)
    [m.eli((.3,.3,.08),(s_*.96,.48,2.32),'#d8c09a',pu,sub=2) for s_ in(-1,1)]; [m.box((.2,.03,.03),(.05*S(k),.9+k*.16,1.0-.02*abs(k-3)),'#5a3a2a',PANO,bev=.005) for k in range(7)]; m.torno([(.62,2.2),(.72,2.28),(.62,2.38)],VERM,PANO,seg=22); m.poli([(0,0),(.5,.24),(.5,-.24)],.1,VERM,PANO,pos=(0,2.25,.78)); m.poli([(0,0),(-.5,-.24),(-.5,.24)],.1,VERM,PANO,pos=(0,2.25,.78))
    m.c('c',0,.3,1.5,0,3); m.c('c',0,1.5,1.1,0,.9); exporta(m)
    # bichos da Tona e o barco sem dono
    m=Modelo('gaivota_t',.4,.3); m.funde([m.eli((.13,.12,.34),(0,0,0),grad('#c8d0d4','#f6f4ec',-.1,.1),PELE,sub=3),m.eli((.085,.085,.1),(0,.07,.34),'#f6f4ec',PELE,sub=2)],.03,420,1); m.eli((.03,.025,.08),(0,.05,.46),'#e0973a',MAD,sub=1); m.poli([(-.1,0),(.1,0),(.14,-.3),(-.14,-.3)],.02,'#e6e8e4',PELE,pos=(0,.0,-.26),rot=(90,0,0))
    for s_ in(-1,1): m.poli([(s_*.08,.12),(s_*.62,.17),(s_*1.18,-.06),(s_*.6,-.1),(s_*.08,-.12)][::s_],.022,'#aeb8be',PELE,pos=(0,.05,.04),rot=(90,0,0)); m.poli([(s_*.92,.07),(s_*1.2,-.07),(s_*.88,-.02)][::s_],.026,'#20262a',PELE,pos=(0,.052,.04),rot=(90,0,0))
    exporta(m)
    m=Modelo('voador',.3,.3); m.funde([m.eli((.09,.11,.34),(0,0,0),grad('#dfeef2','#2f7fa8',-.06,.07),(.15,.5,0,.5),sub=3)],.025,300,1); m.poli([(0,0),(.16,.2),(.1,0),(.2,-.22)][::-1],.02,'#3f8fb0',(.2,.3,0,.4),pos=(0,0,-.3),rot=(0,90,0))
    for s_ in(-1,1): m.poli([(s_*.06,.05),(s_*.5,.16),(s_*.56,-.06),(s_*.3,-.16),(s_*.06,-.08)][::s_],.014,'#9fd8e8',(.15,.2,0,.5),pos=(0,.03,.08),rot=(90,0,0)); m.eli((.02,.02,.02),(s_*.07,.03,.25),'#0c1012',(.1,0,0,.6),sub=1)
    exporta(m)
    m=Modelo('bote_g',1.2,.5); casco(m,2.9,1.1,.85,'#3a4a4c','#55706e'); m.tubo([(0,0,-1.9),(.12,1.1,-2.0),(.1,2.0,-1.9)],[.05,.045,.03],'#3a2c22',MAD,6); m.tubo([(.1,2.0,-1.9),(.1,2.12,-1.6),(.1,2.0,-1.45)],.022,FERRO,ACO,5); m.torno([(.04,-.2),(.16,-.15),(.17,.1),(.05,.2)],LAT,BRONZE,pos=(.1,1.74,-1.45),seg=12); m.eli((.12,.14,.12),(.1,1.72,-1.45),'#ffd890',GLOW(1.6),sub=2); m.tubo([(-.5,.45,.9),(1.4,.3,1.3)],[.035,.035],CLARO,MAD,6); exporta(m)
    m=Modelo('pingente_a',.2,.45); m.torno([(.05,.3),(.08,.34),(.05,.38)],LAT,BRONZE,seg=12); m.tubo([(0,.3,0),(0,-.22,0)],[.03,.03],LAT,BRONZE,8); m.tubo([(-.15,.2,0),(.15,.2,0)],.022,LAT,BRONZE,6); m.tubo([(-.24,-.04,0),(-.18,-.2,0),(0,-.27,0),(.18,-.2,0),(.24,-.04,0)],[.01,.035,.045,.035,.01],LAT,BRONZE,8); exporta(m)
    m=Modelo('buzio_t',.2,.45); m.torno([(.02,-.26),(.1,-.14),(.19,.0),(.17,.09),(.11,.16),(.12,.19),(.07,.25),(.02,.3)],lambda P,N:lin('#ffd8c0')+(lin('#d8785a')-lin('#ffd8c0'))*(.5+.5*np.sin(P[:,1:2]*46)),(.35,0,.04,.3),seg=20,ell=.86); m.torno([(.05,-.2),(.07,-.17),(.05,-.14)],LAT,BRONZE,seg=12); exporta(m)
    m=Modelo('luneta_t',.25,.45); m.torno([(.075,-.42),(.085,-.4),(.085,-.1)],LAT,BRONZE,seg=14,rot=(0,0,62)); m.torno([(.07,-.12),(.07,.18)],CASCA,COURO,seg=14,rot=(0,0,62)); m.torno([(.055,.16),(.055,.42),(.065,.43),(.065,.47),(0,.47)],LAT,BRONZE,seg=14,rot=(0,0,62)); exporta(m)
    m=Modelo('leque_t',.3,.45)
    for i in range(7): a=-1.05+i*.35; m.poli([(-.02,0),(.02,0),(.085,.46),(-.085,.46)],.012,(VERM,VELA)[i%2],PANO,rot=(0,0,-math.degrees(a)),pos=(0,-.16,i*.006)); m.tubo([(0,-.16,i*.006),(S(a)*.5,-.16+C(a)*.5,i*.006)],.012,LAT,BRONZE,5)
    m.eli((.045,.045,.045),(0,-.16,.03),'#7df0ff',GLOW(.9),sub=2); exporta(m)
    m=Modelo('pena_f',.2,.45); m.tubo([(-.16,-.3,0),(0,0,0),(.06,.36,0)],[.02,.02,.008],LAT,BRONZE,5); m.poli([(-.14,-.16),(-.2,.1),(-.02,.38),(.08,.36),(.14,.08),(.02,-.12)],.02,'#6a7a80',F,rot=(0,0,0)); exporta(m)
    # gente
    def pess(n,pele,cab,t,c2,bota,tam,cabelo,det):
        m=G.Corpo(n,.18,.6); m.ossos=G.OSS(); G.corpo_base(m,dict(traje=t,traje2=t,calca=c2,bota=bota,manga=t,ante=pele,mt=(.6,0,.02,.18),metal=0,det=det),1.0,.2,4500,vox=.015); G.rosto(m,pele,cab,'#4a5a3a',.6); G.maos(m,pele); cabelo(m,cab); G.ajusta(m); exporta(m)
    def c1(m,cab): m.fx('cabeca',m.funde([m.eli((.09,.072,.1),(0,1.7,-.02),cab,PANO,sub=3),m.eli((.06,.06,.055),(0,1.77,-.09),cab,PANO,sub=2)]+[m.eli((.03,.03,.03),(Q.uniform(-.08,.08),1.72+Q.uniform(-.04,.05),-.06),cab,PANO,sub=1) for _ in range(10)],.0095,1200,1,ang=55)); m.fx('cabeca',m.torno([(.17,1.735),(.16,1.75),(.1,1.765),(.09,1.83),(0,1.845)],'#b99a62',PALHA,seg=24)); m.fx('quadril',m.torno([(.165,1.05),(.18,1.07),(.165,1.095)],LAT,BRONZE,seg=24,ell=.82)); m.fx(('quadril','coE','coD','barriga'),m.torno([(.17,1.07),(.21,.9),(.27,.66),(.26,.42)],listras(AZUL,VELA,passo=.09),PANO,seg=30,ell=.85,ond=.05,esp=.012))
    def c2(m,cab): m.fx('cabeca',m.funde([m.eli((.088,.07,.096),(0,1.695,-.02),cab,PANO,sub=3)]+[m.eli((.026,.03,.026),(Q.uniform(-.085,.085),1.74+Q.uniform(-.05,.05),Q.uniform(-.08,.05)),cab,PANO,sub=1) for _ in range(26)],.0095,1300,1,ang=55)); m.fx(('tronco','pescoco'),m.torno([(.076,1.42),(.1,1.44),(.09,1.48)],VERM,PANO,seg=20,esp=.012)); m.fx('quadril',m.torno([(.165,1.05),(.18,1.07),(.165,1.095)],'#4a3a2c',COURO,seg=24,ell=.82))
    pess('ofelia','#8a5a40','#d8d4cc','#8a3f34','#3a3430','#3a2a20',1,c1,'#ffcf8a'); pess('bento','#a06a48','#3a2418','#4f93a8','#5a4a38','#4a3a2c',1,c2,'#ffe0a0'); pess('marujo1','#7a4a34','#1e1814','#c8a04a','#3a4650','#2a2420',1.02,c2,'#ffd08a'); pess('marujo2','#c89070','#7a3a24','#5a7a58','#4a3f38','#33281f',.96,c1,'#ffe0b0')
