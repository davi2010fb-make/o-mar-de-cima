# O mar de cima: Feira Parada, sinos de ar, bosque de algas, arraia, Sombrio, farol virado, ecos e o Barco das Seis e Dez
from lib import *
import gente as G
CASCA='#6b4c33'; CLARO='#a88456'; ESC='#2c2420'; OURO='#d8a24a'; FERRO='#4a4e54'; AZUL='#5fb8c8'; VIVO='#49d9cf'; CORAL_='#e8705a'
def lanterna(m,p,s=1,c='#ffc27a'):
    x,y,z=p; m.eli((.16*s,.2*s,.16*s),p,c,GLOW(.9),sub=2); m.torno([(.17*s,.16*s),(.1*s,.26*s),(0,.3*s)],ESC,BRONZE,pos=p,seg=8); m.tubo([(x,y+.28*s,z),(x,y+.6*s,z)],.014*s,ESC,PALHA,4)
def feira():
    Q=random.Random(5); m=Modelo('feira_m',2,.6); L=listras('#7d5a3a','#8a6644','#6f5034',passo=.55,eixo=0)
    m.torno([(6.4,0),(6.6,.18),(6.4,.34),(2.0,.36),(1.9,0)],L,MAD,seg=24,fecha=False); m.torno([(2.0,-.1),(2.2,.2),(2.0,.5),(1.8,.2),(2.0,-.1)],OURO,BRONZE,seg=24,fecha=False)
    m.tubo([(0,-7,0),(0,0,0),(0,9.5,0)],[.12,.34,.16],CASCA,MAD,9); m.torno([(.9,9.2),(1.5,10.2),(1.2,10.9),(0,11.2)],grad('#3c6a78','#8fd6d8',9.2,11),PANO,seg=14)
    for i in range(6):
        a=i*TAU/6+.3; x,z=math.cos(a),math.sin(a); m.tubo([(x*6.3,.2,z*6.3),(x*6.5,3.4,z*6.5)],[.11,.07],CASCA,MAD,6); m.tubo([(x*6.5,3.3,z*6.5),(x*3.6,5.6,z*3.6),(0,8.6,0)],.03,CLARO,PALHA,4)
        for k in(.25,.5,.75): lanterna(m,(x*6.5*(1-k),3.0+k*5.4-.5*math.sin(k*3.1),z*6.5*(1-k)),.9,[ '#ffc27a','#7fe8dc','#ff9a8a'][int(k*4)%3])
    for a,c in((.9,'#b0452f'),(3.0,'#3c6a78'),(5.1,'#c8963c')):
        x,z=math.cos(a)*5.0,math.sin(a)*5.0; ry=-math.degrees(a)+90
        m.box((2.2,.9,.9),(x,.8,z),CASCA,MAD,rot=(0,ry,0),bev=.05); m.box((2.4,.1,1.1),(x,1.3,z),CLARO,MAD,rot=(0,ry,0)); m.poli([(-1.4,0),(1.4,0),(1.2,.9),(-1.2,.9)],.06,c,PANO,pos=(x*1.08,2.5,z*1.08),rot=(-50,ry,0))
        for _ in range(7): m.eli((Q.uniform(.07,.14),)*3,(x+Q.uniform(-.7,.7),1.45,z+Q.uniform(-.4,.4)),Q.choice([CORAL_,VIVO,'#f0e0b0','#8a6ac0']),(.4,.1,.15,.2),sub=1)
    m.c('c',0,1,6.4,0,.34); exporta(m)
def alga():
    m=Modelo('alga_g',1.5,.4); Q=random.Random(9); P=[(math.sin(i*.7)*.5,i*2.4,math.cos(i*.9)*.45) for i in range(11)]; C=grad('#16403a','#6fae5a',0,24); m.tubo(P,[.16]*9+[.1,.03],C,(.6,0,.02,.3),6)
    for i in range(2,40):
        t=i/40*10; k=int(t); f=t-k; p=[P[k][j]*(1-f)+P[min(k+1,10)][j]*f for j in range(3)]; a=i*2.4; l=Q.uniform(1.5,2.6); m.poli([(0,-.05),(l*.4,.26),(l,0.05),(l*.45,-.24)],.03,grad('#2c6a4a','#b8d86a',0,24) if 0 else ['#2f7a52','#4f9a58','#86b85a'][i%3],(.5,0,.05,.2),pos=tuple(p),rot=(Q.uniform(-25,10),math.degrees(a),Q.uniform(10,40)))
        if i%3==0: m.eli((.13,.17,.13),(p[0]+math.cos(a)*.28,p[1],p[2]-math.sin(a)*.28),'#d8e07a',(.3,0,.35,.1),sub=1)
    exporta(m)
def bichos():
    m=Modelo('arraia',1.4,.5); C=lambda P,N:np.where(N[:,1:2]>.1,lin('#24506a')+(lin('#7fe8dc')-lin('#24506a'))*((np.sin(P[:,0:1]*5)*np.sin(P[:,2:3]*5)>.72)*.8),lin('#e6ece4')); m.eli((1.1,.34,1.7),(0,0,0),C,(.35,0,.06,.2),sub=4)
    for s in(-1,1): m.eli((.16,.1,.5),(s*.42,-.04,1.75),'#24506a',(.35,0,0,.2),sub=2); m.eli((.07,.07,.07),(s*.7,.12,1.15),'#101820',OLHO,sub=2)
    for s,n in((-1,'aE'),(1,'aD')):
        m.p(n,(s*.8,0,0)); m.poli([(s*.5,-1.5),(s*.5,1.5),(s*2.2,.7),(s*4.0,-.9),(s*2.0,-.9)][::-s],.16,C,(.35,0,.06,.2),rot=(90,0,0)) 
    m.p('cau',(0,0,-1.5)); m.tubo([(0,0,-1.4),(0,.05,-3),(0,0,-5.6)],[.14,.06,.015],'#24506a',(.4,0,0,.2),6); exporta(m)
    m=Modelo('sombrio',2,.6); C=grad('#0c1418','#33525a',-1.2,1.5); m.funde([m.eli((1.5,1.35,3.2),(0,0,0),C,(.3,.1,0,.4),sub=4),m.eli((1.05,.9,2.2),(0,.1,2.6),C,(.3,.1,0,.4),sub=3)],.22,3200,2)
    for s in(-1,1):
        for k in range(3): m.eli((.16-.03*k,)*3,(s*(.98-.06*k),.34+.06*k,3.2-k*.55),'#ff5a3a',GLOW(1.1),sub=2)
        m.poli([(0,-.4),(s*2.2,-1.5),(s*1.6,-.2),(0,.5)][::s],.1,'#1c2e34',(.35,0,0,.3),pos=(s*1.1,-.5,.6),rot=(75,0,0))
    for i in range(14): a=-1.1+i*.17; m.torno([(.07,0),(0,.42)],'#e6e0c8',(.3,0,0,0),pos=(math.sin(a)*.92,-.1,2.9+math.cos(a)*1.6),rot=(180,0,0),seg=5)
    for i in range(10): m.tubo([(0,1.1-abs(i-4)*.06,2-i*.5),(0,2.1-abs(i-4)*.12,1.5-i*.5)],[.09,.01],'#5a2a24',(.4,0,.1,.2),5)
    m.p('boca',(0,-.35,1.6)); m.eli((.9,.34,1.9),(0,-.62,2.5),C,(.3,.1,0,.4),sub=3); [m.torno([(.07,0),(0,.46)],'#e6e0c8',(.3,0,0,0),pos=(math.sin(-1+i*.17)*.78,-.45,2.7+math.cos(-1+i*.17)*1.5),seg=5) for i in range(12)]
    m.p('c1',(0,0,-2.6)); m.tubo([(0,0,-2.2),(0,.05,-4.2),(0,0,-6.2)],[1.15,.75,.42],C,(.3,.1,0,.4),12); m.p('c2',(0,0,-6),'c1'); m.tubo([(0,0,-5.8),(0,0,-8.4),(0,0,-10.5)],[.45,.25,.06],C,(.3,.1,0,.4),10); m.poli([(-.2,0),(-1.8,1.7),(-3.4,.4),(-1.8,-1.4)],.08,'#5a2a24',(.4,0,.06,.2),pos=(0,0,-8.2),rot=(0,-90,0)); exporta(m)
def lugares():
    m=Modelo('farol_v',2.5,.7); [m.torno([(3.2-i*.18,-i*3),(3.02-i*.18,-i*3-3)],['#b0452f','#e0d8c8'][i%2],MAD,seg=18,fecha=False) for i in range(6)]; m.torno([(2.1,-18),(2.3,-18.4),(2.3,-19)],ESC,ACO,seg=18,fecha=False); m.torno([(3.1,-19),(3.2,-19.3),(2.2,-19.4)],ESC,ACO,seg=18); m.torno([(1.7,-19.4),(1.7,-22),(0,-23.4)],'#6a7468',(.15,.1,0,.1),seg=12); m.torno([(2.2,-22),(1.2,-23.6),(0,-24.4)],ESC,BRONZE,seg=12)
    Q=random.Random(2); m.funde([m.eli((Q.uniform(4,7),Q.uniform(2.5,4),Q.uniform(4,7)),(Q.uniform(-4,4),2.2+Q.uniform(-.5,1.5),Q.uniform(-4,4)),'#4a5a58',PEDRA,sub=3) for _ in range(6)],.5,2600,2); m.box((1.6,2.4,.3),(0,-2.2,3.05),ESC,MAD); exporta(m)
    m=Modelo('lamp_v',.8,.5); m.tubo([(0,3,0),(0,.9,0)],.05,FERRO,ACO,5); m.torno([(.2,1.0),(.6,.75),(.55,.68)],FERRO,ACO,seg=10); m.torno([(.5,-.5),(.3,-.66),(0,-.7)],FERRO,ACO,seg=10); [m.tubo([(math.cos(a)*.56,.7,math.sin(a)*.56),(math.cos(a)*.6,.1,math.sin(a)*.6),(math.cos(a)*.48,-.52,math.sin(a)*.48)],.035,FERRO,ACO,5) for a in(0,TAU/6,TAU/3,TAU/2,TAU*2/3,TAU*5/6)]; m.p('luz'); m.eli((.42,.55,.42),(0,.2,0),'#ffd080',GLOW(1.2),sub=3); exporta(m)
    m=Modelo('berco',.9,.5); [m.tubo([(s*.9,-.6,z),(s*1.0,0,z),(s*.9,.7,z)],.06,CLARO,MAD,6) for s in(-1,1) for z in(-.7,0,.7)]; m.torno([(.2,-.5),(.95,-.3),(1.05,.1)],CLARO,MAD,seg=16,ell=1.35,fecha=False); m.eli((.85,.2,1.1),(0,-.1,0),'#e8d8b8',PANO,sub=3); m.eli((.3,.14,.2),(0,.12,-.75),'#f4ecd8',PANO,sub=2); m.eli((.8,.16,.7),(0,.04,.35),'#d8705a',PANO,sub=3); exporta(m)
    m=Modelo('remo_e',.9,.5); m.tubo([(0,-2.2,0),(0,1.6,0)],.07,CLARO,MAD,7); m.poli([(-.22,0),(.22,0),(.3,1.2),(0,1.5),(-.3,1.2)],.06,CASCA,MAD,pos=(0,1.5,0)); [m.box((.5,.06,2.2),(x,-1.6+x*.2,.2),'#3f6a66',MAD,rot=(8,x*20,6)) for x in(-.6,.1,.7)]; m.tubo([(-.08,.2,0),(.3,-.4,.2),(.1,-1.2,.1)],.03,'#c8b078',PALHA,5); exporta(m)
    m=Modelo('barco610',1.8,.6); import cena; cena.casco_navio(m,(0,2.2,0),(0,0,180),.8,'#5f9a90',0); m.box((2.5,2.5,.3),(0,.35,-7.0),ESC,MAD); [m.box((.3,2.9,.5),(s*1.45,.3,-7.2),CLARO,MAD) for s in(-1,1)]; m.box((3.4,.35,.55),(0,1.75,-7.2),CLARO,MAD); m.poli([(-1.1,.25),(1.1,.25),(1.1,-.25),(-1.1,-.25)],.06,'#e6dcc4',PALHA,pos=(0,2.25,-7.3)); lanterna(m,(1.7,1.3,-7.5),1.2); lanterna(m,(-1.7,1.3,-7.5),1.2); m.tubo([(0,1.9,-6),(0,2.3,0),(0,1.9,6)],.12,CLARO,MAD,7); m.tubo([(-3.4,-1.2,1.5),(3.6,-1.4,-1.2)],.06,CLARO,MAD,6); exporta(m)
def dentro_():
    m=Modelo('relogio_g',.8,.5); m.torno([(0,-.14),(1.0,-.12),(1.1,0),(1.0,.12)],CASCA,MAD,pos=(0,2.1,0),rot=(90,0,0),seg=24); m.torno([(.9,.13),(0,.14)],'#efe6d0',PALHA,pos=(0,2.1,0),rot=(90,0,0),seg=24); [m.box((.05,.16,.03),(math.sin(i*TAU/12)*.78,2.1+math.cos(i*TAU/12)*.78,.15),ESC,ACO,rot=(0,0,-i*30)) for i in range(12)]; m.box((.5,1.3,.4),(0,.5,-.1),CASCA,MAD); m.box((1.2,.14,.8),(0,.07,0),CLARO,MAD)
    m.p('hora',(0,2.1,.17)); m.box((.09,.46,.03),(0,2.31,.18),'#8a2a20',ACO); m.p('min',(0,2.1,.2)); m.box((.05,.7,.03),(0,2.42,.21),ESC,ACO); exporta(m)
    m=Modelo('lume_m',.15,.4); m.eli((.07,.09,.07),(0,0,0),'#bffcf0',GLOW(1.3),sub=2); [m.poli([(0,-.1),(.05,.02),(0,.17),(-.05,.02)],.008,VIVO,(.2,0,.4,.1),pos=(math.sin(a)*.075,0,math.cos(a)*.075),rot=(-14,math.degrees(a),0)) for a in(0,TAU/5,TAU*2/5,TAU*3/5,TAU*4/5)]; exporta(m)
    m=Modelo('cobertor',.15,.4); [m.box((.3-.02*k,.045,.22-.01*k),(0,-.05+k*.045,0),['#d8705a','#e8d8b8','#d8705a'][k],PANO,bev=.02) for k in range(3)]; m.eli((.05,.012,.026),(-.02,.066,.03),AZUL,PANO,sub=2); m.poli([(0,0),(.035,.025),(.035,-.025)],.01,AZUL,PANO,pos=(.025,.066,.03),rot=(90,0,0)); m.tubo([(-.16,-.06,.0),(-.16,.07,.0),(0,.078,.0),(.16,.07,.0),(.16,-.06,0)],.008,OURO,PALHA,5); exporta(m)
def jandira():
    n,pele,cab,t,c2='jandira','#7a4c34','#1c2a2c','#2f7f86','#24414a'
    m=G.Corpo(n,.18,.6); m.ossos=G.OSS(); G.corpo_base(m,dict(traje=t,traje2=t,calca=c2,bota='#4a3a2c',manga=t,ante=pele,mt=(.6,0,.02,.18),metal=0,det='#ffcf8a'),1.0,.2,4500,vox=.015); G.rosto(m,pele,cab,'#2f6a5a',.6); G.maos(m,pele)
    a=[m.eli((.086,.066,.094),(0,1.69,-.02),cab,PANO,sub=3)]+[m.eli(R.uniform(.03,.042),(R.uniform(-.09,.09),1.74+R.uniform(-.12,.06),-.08+R.uniform(-.09,.02)),cab,PANO,sub=1) for _ in range(30)]; m.fx('cabeca',m.funde(a,.0095,1500,1,ang=55)); [m.fx('cabeca',m.eli((.018,.018,.018),(s*.085,1.74-.03*k,-.03-.03*k),c,GLOW(.5),sub=1)) for s in(-1,1) for k,c in((0,'#ff9a8a'),(1,'#ffd890'),(2,'#7fe8dc'))]
    m.fx(('quadril','coE','coD','barriga'),m.torno([(.17,1.08),(.2,.95),(.25,.74),(.235,.56)],listras('#c8963c','#b0452f',passo=.07),PANO,seg=30,ell=.85,ond=.05,esp=.012)); m.fx('quadril',m.torno([(.168,1.05),(.18,1.07),(.168,1.095)],'#4a3a2c',COURO,seg=24,ell=.82)); m.fx(('tronco','pescoco'),m.torno([(.074,1.43),(.098,1.445),(.088,1.48)],CORAL_,PANO,seg=20,esp=.012))
    G.ajusta(m); exporta(m)
def tudo(): feira(); alga(); bichos(); lugares(); dentro_(); jandira()
