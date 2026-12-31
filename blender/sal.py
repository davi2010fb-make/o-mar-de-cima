# Espelho de Sal: A Salina do Avesso, Observatorio, Casa da Fotografa e suas criaturas
from lib import *
SAL='#e6e0d0'; SOM='#8f97a4'; ROSA='#d9a79a'; OURO='#d8a24a'; AZUL='#8fd6e6'; MAD1='#7a5a3c'; ESC='#3c3230'
SALM=(.5,0,0,.55); VIDRO=(.12,0,.05,.05)
def crosta(P,N):
    v=np.sin(P[:,0]*2.7+np.sin(P[:,2]*1.9)*1.3)*np.sin(P[:,1]*2.1+P[:,2]*1.1)*.5+.5; f=np.clip(P[:,1]*.09,0,1)
    c=lin(SOM)+(lin(SAL)-lin(SOM))*np.clip(.35+.7*v+f*.3,0,1)[:,None]; return c+(lin(ROSA)-c)*(np.clip(np.sin(P[:,1]*3.3+v*2)-.55,0,1)*.9)[:,None]
def cristais(m,n,r,h,Q,y=0,cor=SAL,mat=SALM,x0=0,z0=0):
    for i in range(n):
        a=Q.uniform(0,TAU); d=r*Q.uniform(.2,1); H=h*Q.uniform(.4,1)*(1.2-d/r*.6); w=H*Q.uniform(.14,.22); m.torno([(w,-.1),(w*.95,H*.72),(0,H)],cor,mat,pos=(x0+math.cos(a)*d,y,z0+math.sin(a)*d),rot=(math.sin(a)*d/r*24,Q.uniform(0,60),-math.cos(a)*d/r*24),seg=6,ang=20)
def casinha(m,x,z,w,h,d,Q,y=0,tel='#a8604a',luz=1):
    m.box((w,h,d),(x,y+h/2,z),crosta,SALM,bev=.04); m.poli([(-w*.62,0),(w*.62,0),(0,h*.55)],d*1.12,tel,BARRO,pos=(x,y+h,z))
    if luz: m.box((w*.24,h*.26,.05),(x-w*.2,y+h*.6,z+d/2),'#ffd08a',GLOW(.5),bev=0); m.box((w*.26,h*.5,.05),(x+w*.2,y+h*.26,z+d/2),MAD1,MAD,bev=0)
def fora():
    # portal: arco de sal com uma moldura de retrato gigante, e a cidade crescendo atras
    m=Modelo('salina_fora',3,.6); Q=random.Random(3)
    m.funde([m.eli((9,3.4,7),(0,.6,-5),crosta,SALM,sub=4,am=.12,fr=.4),m.eli((5,5.6,4.6),(-3,2.6,-6),crosta,SALM,sub=3,am=.12,fr=.5),m.eli((4,4.4,4),(4,2.2,-5.4),crosta,SALM,sub=3,am=.12,fr=.5),m.eli((3.4,3.6,3),(0,2,-.6),crosta,SALM,sub=3)],.5,6000,2)
    for i in range(30):
        a=i/30*TAU+Q.uniform(-.1,.1)
        if abs(math.cos(a)*8.6)<3.2 and math.sin(a)>0: continue
        d=Q.uniform(.95,1.12); cristais(m,3,.9,Q.uniform(1.4,3.6),Q,.2,x0=math.cos(a)*9*d,z0=-5+math.sin(a)*7*d)
    for s in(-1,1): m.box((.5,5.2,.6),(s*2.35,2.5,2.3),OURO,BRONZE,bev=.08); m.box((.22,5.0,.7),(s*2.0,2.4,2.3),'#8d6a34',BRONZE)
    m.box((5.4,.55,.6),(0,5.0,2.3),OURO,BRONZE,bev=.08); m.eli((.55,.55,.3),(0,5.35,2.4),OURO,BRONZE,sub=3); m.eli((.34,.34,.12),(0,5.35,2.66),AZUL,GLOW(.5),sub=2); m.box((5.4,.3,1.6),(0,0,2.5),SAL,SALM)
    for x,z,w,h in((-4.4,-4,1.5,1.9),(-2.6,-6,1.7,2.4),(-.4,-5,1.5,1.8),(1.9,-6.4,1.8,2.7),(4,-4.6,1.5,1.8)): casinha(m,x,z,w,h,1.5,Q,4.6+Q.uniform(-.6,1.2))
    m.torno([(.9,0),(.75,3.4),(1.0,3.6),(.7,4.6),(0,5.8)],crosta,SALM,pos=(.4,6.2,-6.6),seg=10); m.eli((.3,.3,.3),(.4,10.2,-5.8),'#ffd08a',GLOW(.9),sub=2)
    m.c('c',0,-5,8.4,-2,5); m.c('b',0,0,3.6,1.9,-1,6); exporta(m)
    m=Modelo('obs_fora',1.6,.6); Q=random.Random(5); m.torno([(3.6,-.6),(3.4,.3),(3.1,3.4),(3.35,3.6),(3.3,3.9)],crosta,SALM,seg=24); m.torno([(3.3,3.9),(3.1,5.2),(2.4,6.5),(1.2,7.3),(0,7.6)],lambda P,N:lin('#5a7a86')*(.8+.35*(np.sin(np.arctan2(P[:,0:1],P[:,2:3])*12)>.86)),(.35,.8,0,.3),seg=36)
    m.box((1.1,3.6,.3),(0,6.0,1.9),ESC,(.4,0,0,.1),rot=(-42,0,0)); m.tubo([(0,5.2,1.2),(0,7.2,3.9)],[.5,.42],OURO,BRONZE,14); m.torno([(.5,0),(.56,.1),(.5,.2)],'#8d6a34',BRONZE,pos=(0,7.2,3.9),rot=(37,0,0),seg=16); m.eli((.4,.4,.12),(0,7.24,3.96),AZUL,GLOW(.6),rot=(-53,0,0),sub=2)
    cristais(m,16,4.2,1.6,Q,0,z0=-1.4); m.box((2.6,3.9,.6),(0,1.8,3.2),SAL,SALM); m.c('c',0,0,3.5,-1,7); exporta(m)
    m=Modelo('foto_fora',1.2,.6); Q=random.Random(9); casinha(m,0,0,6.4,3.6,5.6,Q,0,'#7a4a4a',0); m.tubo([(-2,4.2,-1),(-2,6.4,-1)],.32,'#8a5a4a',PEDRA,8)
    for x in(-2.2,2.2): m.box((1.1,1.2,.1),(x,1.9,2.82),'#ffd08a',GLOW(.45)); m.box((1.35,.12,.2),(x,1.25,2.86),MAD1,MAD); m.box((1.35,.12,.2),(x,2.55,2.86),MAD1,MAD)
    m.tubo([(-3.2,3.3,3.0),(0,2.95,3.5),(3.2,3.3,3.0)],.02,ESC,COURO,4); 
    for i in range(7): x=-2.7+i*.9; m.box((.42,.55,.02),(x,2.75+.04*abs(i-3),3.36),['#d8c8a8','#c0b0a0','#e0d4bc'][i%3],PALHA,rot=(0,0,Q.uniform(-8,8))); m.box((.32,.36,.03),(x,2.8+.04*abs(i-3),3.36),['#5a7a86','#8a6a5a','#4a5a6a'][i%3],PALHA,rot=(0,0,0))
    cristais(m,20,4.4,1.3,Q,0); m.c('b',0,0,3.4,3.0,-1,5); exporta(m)
    for k in range(3): # gente que virou sal, olhando
        m=Modelo('povo%d'%k,.6,.5); Q=random.Random(20+k); h=[1.0,1.12,.8][k]; m.torno([(.5,0),(.42,.25),(.3,.9),(.34,1.2),(.16,1.42)],crosta,SALM,seg=14,ond=.07,nond=7,pos=(0,0,0)); m.eli((.17,.21,.18),(0,1.6,.02),SAL,SALM,sub=3); m.eli((.2,.13,.2),(0,1.72,-.03),SOM,SALM,sub=2)
        [m.tubo([(s*.26,1.3,0),(s*.4,.98,.12),(s*(.16 if k else .3),1.0+(.45 if k==1 else 0),.4)],[.09,.075,.06],SAL,SALM,7) for s in(-1,1)]; m.box((.5,.36,.06),(0,.32,.52),SOM,SALM); cristais(m,7,.55,.5,Q); m.torno([(.7,-.1),(.66,.12),(0,.14)],SOM,SALM,seg=8); m.c('c',0,0,.5,-.2,1.8*h); exporta(m)
def dentro_():
    m=Modelo('sino_mesa',.4,.4); m.torno([(.34,0),(.28,.1),(.2,.7),(.34,.78),(.3,.84)],SAL,SALM,seg=12); m.torno([(.2,.86),(.17,1.0),(.08,1.1),(0,1.12)],OURO,BRONZE,seg=20); m.tubo([(0,1.1,0),(0,1.26,0)],.03,MAD1,MAD,8); exporta(m)
    m=Modelo('casa_sal',.6,.5); casinha(m,0,0,2.6,2.6,2.4,random.Random(1),0); exporta(m)
    m=Modelo('espelho_c',.5,.4); m.torno([(1.72,-.02),(1.7,.07),(1.52,.09),(1.46,.03)],OURO,BRONZE,seg=40,fecha=False); m.torno([(1.48,.035),(0,.036)],lambda P,N:lin('#bfeef6')*(.62+.38*(np.sin(np.hypot(P[:,0:1],P[:,2:3])*11)*.5+.5)),(.06,.0,.16,0),seg=40,fecha=False)
    [m.eli((.09,.06,.09),(math.cos(a)*1.61,.09,math.sin(a)*1.61),'#dff8ff',GLOW(.6),sub=1) for a in(i/8*TAU for i in range(8))]; exporta(m)
    m=Modelo('estatua_i',.6,.55); Q=random.Random(2); m.box((1.5,.5,1.5),(0,.25,0),crosta,SALM,bev=.06); m.torno([(.62,.5),(.5,.8),(.34,1.6),(.4,2.0),(.2,2.3)],crosta,SALM,seg=14,ond=.06,nond=7); m.eli((.2,.25,.21),(0,2.5,.02),SAL,SALM,sub=3); [m.tubo([(s*.3,2.1,0),(s*.44,1.7,.2),(s*.1,1.62,.46)],[.1,.085,.07],SAL,SALM,7) for s in(-1,1)]; m.box((.6,.44,.12),(0,1.66,.52),OURO,BRONZE); m.box((.46,.3,.14),(0,1.66,.53),AZUL,GLOW(.2)); exporta(m)
    m=Modelo('toco_i',.4,.5); Q=random.Random(4); m.torno([(.7,-.05),(.6,.2),(.2,.34),(0,.3)],SOM,SALM,seg=9); cristais(m,9,.45,.9,Q,.1,AZUL,(.2,0,.12,.2)); exporta(m)
    m=Modelo('pilar_i',.6,.5); m.torno([(1.5,0),(1.42,-.25),(1.2,-1.2),(1.05,-4),(1.25,-7)],crosta,SALM,seg=9,ond=.05,nond=4,ang=25); m.torno([(1.5,0),(0,.02)],SAL,SALM,seg=9); exporta(m)
    m=Modelo('retrato_i',.4,.4); m.box((1.5,1.9,.1),(0,1.5,0),'#5a4a44',MAD); 
    for s in(-1,1): m.box((.16,2.1,.18),(s*.78,1.5,.03),OURO,BRONZE,bev=.04); m.box((1.7,.16,.18),(0,1.5+s*1.0,.03),OURO,BRONZE,bev=.04)
    m.box((1.36,1.76,.04),(0,1.5,.06),lambda P,N:np.where(P[:,1:2]>1.45+.06*np.sin(P[:,0:1]*9),lin('#8fb6c0'),lin('#c8a878'))*(.8+.3*np.sin(P[:,0:1]*6+P[:,1:2]*4)),PALHA,bev=0); casinha(m,-.3,.07,.34,.36,.06,random.Random(1),1.1); casinha(m,.25,.07,.4,.5,.06,random.Random(1),1.0); exporta(m)
    m=Modelo('cama_i',.4,.4); m.box((1.3,.4,2.2),(0,.25,0),MAD1,MAD); m.box((1.2,.22,2.1),(0,.52,0),'#c8b8a0',PANO,bev=.08); m.box((1.2,.1,1.3),(0,.66,.35),'#6a8a94',PANO,bev=.05); m.box((.9,.18,.4),(0,.7,-.8),'#efe6d4',PANO,bev=.08); exporta(m)
    m=Modelo('camera_i',.4,.5); [m.tubo([(0,1.2,0),(math.cos(a)*.5,0,math.sin(a)*.5)],.035,MAD1,MAD,6) for a in(.5,2.6,4.7)]; m.box((.5,.46,.5),(0,1.42,0),MAD1,MAD,bev=.04); m.torno([(.15,0),(.17,.1),(.14,.3)],OURO,BRONZE,pos=(0,1.42,.25),rot=(90,0,0),seg=16); m.eli((.12,.12,.05),(0,1.42,.53),AZUL,GLOW(.3),sub=2); m.box((.6,.5,.04),(0,1.44,-.3),ESC,PANO); exporta(m)
    m=Modelo('cadeira_i',.4,.4); [m.box((.07,.5 if z>0 else 1.15,.07),(x,.25 if z>0 else .57,z),MAD1,MAD) for x in(-.25,.25) for z in(-.25,.25)]; m.box((.6,.07,.6),(0,.52,0),MAD1,MAD); m.box((.5,.3,.05),(0,.95,-.25),MAD1,MAD); exporta(m)
    m=Modelo('vaso_f',.3,.4); m.torno([(.2,0),(.26,.3),(.16,.5),(.2,.56)],'#4a7a8a',(.25,0,0,.1),seg=16); Q=random.Random(5); [m.tubo([(0,.5,0),(Q.uniform(-.2,.2),.9,Q.uniform(-.2,.2)),(Q.uniform(-.35,.35),1.2,Q.uniform(-.35,.35))],[.02,.016,.01],'#5a7a4a',MOL,4) for _ in range(6)]; [m.eli((.08,.05,.08),(Q.uniform(-.3,.3),1.2+Q.uniform(-.1,.1),Q.uniform(-.3,.3)),'#e86a5a',PANO,sub=1) for _ in range(6)]; exporta(m)
    m=Modelo('relogio_i',.4,.4); m.box((.7,2.2,.4),(0,1.1,0),MAD1,MAD,bev=.05); m.torno([(.26,0),(.28,.05),(0,.06)],'#efe6d4',PALHA,pos=(0,1.75,.2),rot=(90,0,0),seg=24); m.box((.03,.2,.03),(0,1.83,.28),ESC,ACO); m.box((.14,.03,.03),(.06,1.75,.28),ESC,ACO); m.box((.36,.8,.04),(0,.9,.2),ESC,COURO); m.eli((.1,.1,.04),(0,.7,.24),OURO,BRONZE,sub=2); exporta(m)
    m=Modelo('anel_i',.6,.4); m.p('giro',(0,0,0)); m.torno([(1.0,-.06),(1.0,.08),(.86,.08),(.86,-.06)],OURO,BRONZE,seg=48,fecha=False); [m.eli((.055 if i else .11,)*3,(math.sin(i/6*TAU)*.93,.1,math.cos(i/6*TAU)*.93),AZUL if i else '#ff8a5a',GLOW(.9 if i==0 else .3),sub=1) for i in range(6)]; exporta(m)
    m=Modelo('teles_i',.6,.5); m.torno([(1.1,0),(1.0,.3),(.4,.5),(.3,1.6)],MAD1,MAD,seg=16); m.tubo([(0,1.5,-1.2),(0,3.6,2.0)],[.34,.5],OURO,BRONZE,18); m.eli((.44,.44,.1),(0,3.62,2.04),AZUL,GLOW(.4),rot=(-57,0,0),sub=2); m.c('c',0,0,1.0,0,2.4); exporta(m)
MOL=(.35,0,0,.3)
def bichos():
    # Garca de vidro: pernas altas, bico de lanca
    m=Modelo('garca',.7,.5); VD=grad('#6fa8b8','#e8f4f2',.6,2.2)
    m.eli((.36,.34,.62),(0,1.35,-.05),VD,(.14,0,.03,.1),sub=3); [m.eli((.07,.03,.3),(s*.22,1.42+.05*i,-.35-.14*i),'#cfeef2',(.1,0,.06,0),(18,s*10,0),sub=2) for s in(-1,1) for i in range(3)]
    for s,n in((-1,'pE'),(1,'pD')): m.p(n,(s*.16,1.2,0)); m.tubo([(s*.16,1.2,0),(s*.18,.62,-.12),(s*.18,.04,.02)],[.05,.035,.03],'#4a6a78',(.2,0,0,.1),6); [m.tubo([(s*.18,.03,.02),(s*.18+x,.0,.24)],[.025,.01],'#4a6a78',(.2,0,0,.1),5) for x in(-.09,0,.09)]
    m.p('pesc',(0,1.5,.36)); m.tubo([(0,1.48,.36),(0,1.85,.56),(0,2.2,.4),(0,2.42,.5)],[.13,.09,.075,.085],VD,(.14,0,.03,.1),8); m.eli((.12,.11,.17),(0,2.46,.56),'#e8f4f2',(.14,0,.03,.1),sub=2); m.tubo([(0,2.45,.68),(0,2.42,1.0),(0,2.38,1.5)],[.055,.035,.004],'#ff9a6a',(.15,0,.12,0),7); [m.eli((.03,.03,.03),(s*.1,2.5,.62),'#ff6a3a',GLOW(1),sub=1) for s in(-1,1)]; [m.tubo([(0,2.52,.44),(s*.05,2.62,.2),(s*.1,2.6,-.02)],[.02,.015,.004],'#cfeef2',(.1,0,.1,0),4) for s in(-1,0,1)]; exporta(m)
    # Estalo: moita de sal que dorme
    m=Modelo('estalo',.7,.55); Q=random.Random(7); m.eli((.7,.42,.7),(0,.24,0),crosta,SALM,sub=3,am=.1,fr=2); [m.eli((.09,.07,.05),(s*.2,.4,.56),'#ffb06a',GLOW(1),sub=1) for s in(-1,1)]; m.p('esp',(0,.2,0)); cristais(m,16,.7,1.5,Q,.15,AZUL,(.2,0,.08,.2)); exporta(m)
    m=Modelo('lamsal',.4,.4); Q=random.Random(8); cristais(m,6,.45,1.9,Q,-.2,AZUL,(.2,0,.12,.2)); exporta(m)
    # Boneco de sal: a casca aqui, o miolo no reflexo
    for n,c,mt,ol in(('boneco',crosta,SALM,'#e8f0f4'),('miolo',grad('#b8543a','#ffb06a',0,2),(.4,0,.16,.2),'#fff0c0')):
        m=Modelo(n,.7,.5); m.torno([(.44,0),(.4,.3),(.26,.95),(.4,1.35),(.3,1.6),(.12,1.7)],c,mt,seg=12,ond=.07,nond=5); m.p('cab',(0,1.7,0)); m.box((.62,.62,.36),(0,2.0,0),OURO,BRONZE,bev=.05); m.box((.46,.46,.38),(0,2.0,.02),ESC,COURO); [m.eli((.06,.06,.04),(s*.12,2.04,.22),ol,GLOW(1),sub=1) for s in(-1,1)]
        for s,k in((-1,'bE'),(1,'bD')): m.p(k,(s*.38,1.45,0)); m.tubo([(s*.38,1.45,0),(s*.62,1.05,.1),(s*.56,.55,.34)],[.13,.12,.16],c,mt,8); [m.torno([(.05,0),(.045,.2),(0,.34)],SAL,SALM,pos=(s*.56+x,.5,.36),rot=(150,0,0),seg=6) for x in(-.09,0,.09)]
        exporta(m)
def carrega():
    # O Carrega-Cidade: ermitao de sal com a cidade nas costas
    m=Modelo('carrega',1.6,.6); Q=random.Random(14); m.funde([m.eli((2.5,1.3,2.2),(0,1.6,.2),crosta,SALM,sub=3,am=.12,fr=.6),m.eli((1.5,.9,1.2),(0,1.5,1.9),crosta,SALM,sub=3)],.22,2600,2)
    for s in(-1,1): m.tubo([(s*.5,2.0,2.5),(s*.62,2.9,2.9)],[.12,.08],SOM,SALM,7); m.eli((.2,.2,.2),(s*.62,2.98,2.95),'#ffb06a',GLOW(1),sub=2); [m.tubo([(s*(.3+.2*i),1.2,2.7),(s*(.3+.26*i),.6,3.1)],[.1,.02],ROSA,SALM,6) for i in range(3)]
    for s,n in((-1,'pE'),(1,'pD')):
        m.p(n,(s*2,1.5,0)); 
        for i,z in enumerate((1.0,0,-1.0)): m.tubo([(s*2,1.5,z),(s*3.5,2.4,z*1.4),(s*4.3,.1,z*1.8)],[.32,.26,.06],crosta,SALM,7)
    for s,n in((-1,'gE'),(1,'gD')):
        m.p(n,(s*1.7,1.8,1.5)); m.tubo([(s*1.7,1.8,1.5),(s*3.0,2.3,2.4),(s*2.7,1.9,3.8)],[.4,.42,.5],crosta,SALM,9); m.funde([m.eli((.75,.62,1.1),(s*2.6,1.7,4.6),crosta,SALM,sub=3),m.eli((.42,.4,1.1),(s*2.3,1.35,5.5),crosta,SALM,sub=2)],.14,700,2); m.tubo([(s*3.0,1.9,5.0),(s*3.1,1.7,5.9),(s*2.6,1.3,6.6)],[.34,.26,.05],SAL,SALM,7); cristais(m,5,.5,.7,Q,2.1,x0=s*2.6,z0=4.4)
    m.p('casco',(0,2.2,-.6)); m.torno([(2.3,2.0),(2.6,2.6),(2.2,3.5),(1.3,4.0),(0,4.1)],crosta,SALM,pos=(0,0,-.6),seg=18,ond=.05,nond=7)
    for x,z,w,h,y in((-1.5,.5,1,1.2,3.0),(-.4,.9,.9,1.0,3.5),(.8,.7,1,1.3,3.3),(1.6,-.4,.9,1.1,3.0),(-1.7,-1,1,1.3,3.0),(-.6,-.6,1.1,1.6,3.9),(.6,-.8,1,1.4,3.9),(.2,-2.2,1.1,1.1,3.0),(-1,-2,.9,.9,3.0)): casinha(m,x,z,w,h,w*.9,Q,y)
    m.torno([(.42,0),(.34,1.8),(.5,1.9),(.34,2.4),(0,3.0)],crosta,SALM,pos=(0,4.4,-.4),seg=8); m.eli((.2,.2,.2),(0,6.5,.0),'#ffd08a',GLOW(1),sub=2)
    m.p('nucleo',(0,2.4,-.6)); m.eli((1.0,.9,1.0),(0,2.6,-.6),grad('#b8543a','#ffd08a',1.8,3.4),GLOW(.55),sub=3,am=.12,fr=2); exporta(m)
    m=Modelo('ponta_g',.5,.5); Q=random.Random(4); m.torno([(.9,-.1),(.7,.5),(.4,1.3),(0,1.9)],grad('#b8543a','#ffd08a',0,1.8),GLOW(.25),seg=9,ond=.06,nond=4); cristais(m,9,1.1,.8,Q); exporta(m)
def itens_():
    m=Modelo('lente',.15,.4); m.torno([(.12,-.02),(.14,0),(.12,.02)],OURO,BRONZE,rot=(90,0,0),seg=28,fecha=False); m.eli((.115,.115,.02),(0,0,0),AZUL,(.06,0,.25,0),sub=3); m.tubo([(0,-.13,0),(0,-.26,0)],.018,MAD1,MAD,8); exporta(m)
    m=Modelo('negativo',.12,.4); m.box((.24,.18,.012),(0,0,0),ESC,(.1,0,0,0)); m.box((.19,.13,.016),(0,0,0),lambda P,N:np.where(P[:,1:2]<.0+.02*np.sin(P[:,0:1]*50),lin('#ffd9a0'),lin('#3a5a6a')),GLOW(.18),bev=0); exporta(m)
    m=Modelo('concha_c',.12,.4); m.torno([(.09,-.05),(.1,0),(.06,.05),(0,.06)],crosta,SALM,seg=14); Q=random.Random(2); [casinha(m,x,z,.05,.06,.045,Q,.04) for x,z in((-.04,.02),(.03,.03),(0,-.04))]; exporta(m)
    m=Modelo('bico',.2,.5); m.tubo([(0,-.3,0),(0,-.06,0)],.02,ESC,COURO,8); m.torno([(.02,-.07),(.09,-.03),(.03,.0)],OURO,BRONZE,seg=16); m.tubo([(0,0,0),(0,.5,.02),(0,1.02,0)],[.034,.024,.003],grad('#ff9a6a','#e8f4f2',.2,.9),(.12,0,.06,0),7); exporta(m)
    m=Modelo('pena_v',.1,.4); m.tubo([(0,-.14,0),(.01,.14,0)],[.008,.004],'#e8f4f2',(.1,0,.1,0),5); m.poli([(0,-.08),(.05,0),(.045,.1),(0,.17),(-.045,.1),(-.05,0)],.006,'#8fc6d4',(.1,0,.08,0)); exporta(m)
    m=Modelo('instante',.12,.4); m.box((.2,.24,.012),(0,0,0),'#efe6d4',PALHA); m.box((.16,.15,.016),(0,.03,0),lambda P,N:np.where(P[:,1:2]>.03,lin('#8fb6c0'),lin('#c8a878')),GLOW(.1),bev=0); exporta(m)
    m=Modelo('salgrosso',.12,.4); m.eli((.09,.085,.09),(0,-.04,0),'#c8b8a0',PANO,sub=3); m.torno([(.05,.03),(.03,.05),(.055,.1)],'#c8b8a0',PANO,seg=10,ond=.12,nond=5); Q=random.Random(3); cristais(m,6,.03,.08,Q,.07); m.torno([(.036,.045),(.04,.055),(.036,.065)],'#8a4a34',COURO,seg=10); exporta(m)
def tudo(): fora(); dentro_(); bichos(); carrega(); itens_()
