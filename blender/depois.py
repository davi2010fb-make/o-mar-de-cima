# Segunda parte das secundárias: estrela caída, apito, caixa de Rosa, guardado de sal, anzol velho, barco-freguês
from lib import *
CASCA='#6b4c33'; CLARO='#a88456'; OURO='#d8a24a'; FERRO='#4a4e54'
def tudo():
    m=Modelo('estrela_c',.2,.4); m.eli((.16,.16,.16),(0,.1,0),'#dff0ff',GLOW(1.2),sub=2)
    for i in range(7): a=i*TAU/7; m.torno([(.07,.08),(.045,.25),(0,.48)],'#a8c8ff',(.15,.1,.6,.1),pos=(math.cos(a)*.02,.1+math.sin(a)*.02,0),rot=(0,0,math.degrees(a)),seg=5)
    exporta(m)
    m=Modelo('apito',.12,.4); m.tubo([(-.1,0,0),(0,.02,0),(.1,.07,0)],[.035,.045,.03],'#ff9a8a',(.5,0,.05,.3),9); [m.eli((.012,.012,.012),(-.05+i*.045,.055+i*.012,.0),'#3a1a1a',COURO,sub=1) for i in range(3)]; m.torno([(.05,-.012),(.056,0),(.05,.012)],OURO,BRONZE,pos=(.075,.055,0),rot=(0,0,62),seg=12); m.tubo([(.1,.09,0),(.06,.18,0),(-.03,.2,0)],.006,CLARO,PALHA,4); exporta(m)
    m=Modelo('caixa_r',.4,.45); m.box((.62,.34,.42),(0,.17,0),'#3c6a78',MAD,bev=.03); m.box((.66,.08,.46),(0,.37,0),'#5f9aa8',MAD,bev=.02); m.box((.1,.12,.03),(0,.3,.22),OURO,BRONZE); [m.box((.05,.36,.44),(s*.22,.18,0),OURO,BRONZE) for s in(-1,1)]; m.eli((.07,.05,.07),(0,.43,0),'#ffc9a0',PANO,sub=2); exporta(m)
    m=Modelo('sal_g',.5,.5); Q=random.Random(4); [m.torno([(.16,0),(.12,.3*k),(0,.55*k)],'#e8f0f2',(.3,0,.06,.4),pos=(Q.uniform(-.35,.35),-.05,Q.uniform(-.35,.35)),rot=(Q.uniform(-25,25),0,Q.uniform(-25,25)),seg=6) for k in(1,.8,1.2,.7,.9)]; m.box((.34,.24,.26),(0,.14,0),CASCA,MAD,rot=(8,20,5),bev=.02); exporta(m)
    m=Modelo('anzol_v',.5,.5); m.tubo([(0,1.1,0),(0,.1,0),(.22,-.3,0),(.55,-.2,0),(.6,.15,0)],[.07,.08,.08,.07,.01],'#7a4a34',ACO,8); m.tubo([(0,1.1,0),(-.2,1.7,.2),(-.1,2.3,.5)],.035,CLARO,PALHA,5); m.torno([(.1,-.03),(.14,0),(.1,.03)],'#7a4a34',ACO,pos=(0,1.12,0),rot=(90,0,0),seg=10,fecha=False); exporta(m)
