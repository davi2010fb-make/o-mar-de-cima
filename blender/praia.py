# 3.3: paredes próprias das salas de chefe e a carga da praia da queda
from lib import *
def tudo():
    Q=random.Random(33); S=math.sin; C=math.cos
    # artérias do Coração: sobem a parede e se dividem
    m=Modelo('arteria_c',.6,.45); c=grad('#4a0a1c','#c43a4e',0,15)
    def ramo(x,y,a,L,r,n):
        P=[(x+S(a)*L*t+S(t*5+x)*.35,y+C(a)*L*t,.15+.35*S(t*math.pi)) for t in[i/7 for i in range(8)]]; m.tubo(P,[r*(1-.45*i/7) for i in range(8)],c,(.35,0,.05,.4),9)
        if n: 
            for s in(-1,1): ramo(P[-1][0],P[-1][1],a+s*Q.uniform(.45,.75),L*.66,r*.56,n-1)
    ramo(0,-.3,0,5.6,.95,3); ramo(-3.4,-.3,-.25,3.6,.5,1); ramo(3.2,-.3,.3,3.2,.45,1)
    for x,y in((-.3,3),(.35,6.6),(-3.6,2),(3.4,1.8)): m.eli((.34,.34,.2),(x,y,.95 if abs(x)<1 else .6),'#ff8a7a',GLOW(.9),sub=2)
    exporta(m)
    m=Modelo('costela_c',.8,.5)
    m.tubo([(0,-.3,.2),(0,5,-.1),(0,10,.9),(0,14,3.6),(0,16.6,7.4)],[.9,.75,.6,.45,.2],grad('#7a3a44','#f0c8b0',0,15),(.5,0,.02,.6),10)
    for i in range(6): m.tubo([(-.1,1.4+i*2.1,.3+.02*i*i*.9),(-1.3,1.9+i*2.1,.1)],[.28,.1],'#c98a80',(.5,0,.02,.5),7)
    exporta(m)
    # rua de sal da Lâmina: fachadas em relevo, com janelas acesas
    for k in(0,1):
        m=Modelo('fachada_s%d'%k,.25,.75); x=-7.2
        while x<6.2:
            w=Q.uniform(2.1,3.3); h=Q.uniform(4.2,8.6); d=Q.uniform(.5,1.1); cx=x+w/2; t=Q.choice(('#8b97a6','#76859a','#a09a94')); m.box((w-.12,h,d),(cx,h/2-.2,d/2),t,(.55,0,.03,.5),bev=.06)
            e=Q.randrange(3)
            if e==0: m.box((w*.74,w*.74,d*.9),(cx,h-.15,d/2),t,(.55,0,.03,.5),rot=(0,0,45),bev=.05)
            elif e==1: m.torno([(w*.42,h-.2),(w*.36,h+.7),(.12,h+1.6),(0,h+2.3)],'#6d8098',(.4,0,.04,.4),pos=(cx,0,d/2),seg=14)
            else: [m.box((w*.2,.5,d),(cx+j*w*.34,h,d/2),t,(.55,0,.03,.5),bev=.04) for j in(-1,0,1)]
            for y in range(1,int(h/1.7)+1):
                for j in((-1,1) if w>2.5 else (0,)):
                    on=Q.random()<.45; m.box((.62,.9,.1),(cx+j*w*.24,y*1.7-.35,d+.01),'#ff9a3c' if on else '#1c2634',GLOW(.55) if on else (.2,0,0,.1),bev=.02); m.box((.82,.1,.24),(cx+j*w*.24,y*1.7-.86,d+.04),'#aab6c4',(.5,0,.03,.3),bev=.02)
            x+=w
        exporta(m)
    # Miolo: anéis do tronco e raízes que descem como colunas
    m=Modelo('aneis_r',.5,.85)
    for i in range(9):
        r=.7+i*.72; P=[(C(a)*r*(1+.05*S(a*3+i)+.03*S(a*7)),S(a)*r*(1+.04*S(a*2+i*.7)),.1+.06*(8-i)) for a in[j*TAU/36 for j in range(37)]]; m.tubo(P,.2+.05*(i%2),('#8a5a2c','#5c3a1e')[i%2],MAD,6)
    m.torno([(6.6,0),(6.5,.12),(0,.5)],lambda P,N:lin('#3c2614')+(lin('#a8743a')-lin('#3c2614'))*(.5+.5*np.sin(np.hypot(P[:,0],P[:,1])*8.7))[:,None]*.8,MAD,rot=(90,0,0),seg=48); m.eli((.55,.55,.35),(0,0,.55),'#ffb24a',GLOW(.9),sub=3)
    for a in(.4,2.3,4.4): m.tubo([(C(a)*.6,S(a)*.6,.62),(C(a+.08)*3.6,S(a+.08)*3.6,.45),(C(a-.04)*6.4,S(a-.04)*6.4,.25)],[.12,.16,.05],'#1c1008',MAD,5)
    exporta(m)
    m=Modelo('coluna_r',.9,.45); c=grad('#2c1c10','#7a5a30',0,15)
    for i in range(6): a=i*TAU/6; m.tubo([(C(a+t*.32)*(.62+.9*abs(t/7-.5)**2*3),t*2.25-.4,S(a+t*.32)*(.5+.8*abs(t/7-.5)**2*3)) for t in range(8)],[.42,.36,.3,.27,.27,.3,.36,.42],c,MAD,7)
    for i in range(5): a=i*TAU/5+.3; m.tubo([(C(a)*.9,.9,S(a)*.9),(C(a)*2,.35,S(a)*1.9),(C(a)*3,-.25,S(a)*2.8)],[.36,.25,.08],c,MAD,6)
    for i in range(4): a=i*1.9; m.eli((.16,.13,.16),(C(a)*1.0,2+i*1.3,S(a)*1.0),'#ffc45a',GLOW(.9),sub=1)
    exporta(m)
    # carga do barco
    CASCA='#6b4c33'; OURO='#d8a24a'; LAT='#b98a48'
    m=Modelo('bule_q',.2,.45); m.torno([(0,0),(.2,.01),(.27,.14),(.25,.28),(.14,.38),(.13,.4)],'#4f93a8',(.3,.1,0,.3),seg=18); m.torno([(.15,.4),(.12,.45),(.03,.48),(.04,.53),(0,.55)],'#3a7488',(.3,.1,0,.3),seg=14); m.tubo([(.22,.14,0),(.38,.22,0),(.44,.38,0)],[.07,.045,.035],'#4f93a8',(.3,.1,0,.3),8); m.tubo([(-.2,.3,0),(-.4,.32,0),(-.38,.12,0),(-.24,.08,0)],.025,LAT,BRONZE,6); m.box((.1,.14,.02),(.05,.2,.255),'#e8e0d0',(.9,0,0,.2),rot=(0,0,20)); exporta(m)
    m=Modelo('rede_q',.35,.5); [m.tubo([(C(a)*r+Q.uniform(-.04,.04),.06+.1*S(a*3+r*9)+.12*(1-r/.5),S(a)*r) for a in[j*TAU/14 for j in range(15)]],.022,'#b9a27a',PALHA,4) for r in(.5,.42,.34,.26,.18,.1)]; [m.tubo([(C(a)*.06,.26,S(a)*.06),(C(a)*.3,.17,S(a)*.3),(C(a)*.55,.03,S(a)*.55)],.016,'#a08a62',PALHA,4) for a in[j*TAU/12 for j in range(12)]]; [m.eli((.07,.06,.07),(C(a)*.52,.08,S(a)*.52),'#d8694a',MAD,sub=2) for a in(.3,1.6,2.9,4.2,5.4)]; exporta(m)
    m=Modelo('lata_q',.25,.45); m.box((.46,.24,.3),(0,.12,0),'#a84a34',(.45,.5,0,.4),bev=.03); m.box((.48,.05,.32),(0,.25,0),'#c96a48',(.45,.5,0,.4),bev=.02); m.box((.09,.09,.03),(0,.19,.16),LAT,BRONZE,bev=.01); m.tubo([(-.1,.27,0),(-.08,.34,0),(.08,.34,0),(.1,.27,0)],.014,LAT,BRONZE,5); m.box((.2,.02,.1),(.02,.285,.05),'#f0e4c8',(.9,0,0,.1),rot=(0,14,0)); exporta(m)
    m=Modelo('abrigo_q',1.4,.5)
    for x in(-1.5,1.5): m.tubo([(x,-.2,1.3),(x*.96,1.0,.5),(x*.9,2.1,-.2)],.06,CASCA,MAD,7)
    m.tubo([(-1.6,2.1,-.2),(0,2.02,-.2),(1.6,2.1,-.2)],.055,CASCA,MAD,7)
    N=10
    for i in range(N):
        x0=-1.5+3*i/N; x1=x0+3/N; f=lambda x,t:(x,2.12-t*1.95-.22*S(t*math.pi)*(1-(x/1.6)**2),-.2-t*1.5)
        m.tubo([f((x0+x1)/2,t/5) for t in range(6)],[.17]*6,('#c9b48a','#d8694a')[i%2],PANO,5)
    m.box((1.0,.14,1.9),(-.5,.07,-.3),'#5f8f9a',PANO,bev=.05); m.box((1.02,.06,1.1),(-.5,.16,.05),'#d8a070',PANO,bev=.03); m.eli((.38,.11,.2),(-.5,.2,-1.05),'#efe6d2',PANO,sub=2)
    m.tubo([(1.0,2.05,-.2),(1.0,1.62,-.1)],.014,'#b9a27a',PALHA,4); m.torno([(.05,1.3),(.13,1.34),(.14,1.55),(.05,1.62)],LAT,BRONZE,pos=(1.0,0,-.1),seg=10); m.eli((.09,.1,.09),(1.0,1.45,-.1),'#ffc070',GLOW(1.3),sub=2)
    exporta(m)
