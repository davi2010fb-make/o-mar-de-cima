"""Região modelo, Cemitério de Navios: a nau Vigília, seus interiores, criaturas, moradores e itens."""
from lib import *
import gente
OURO='#d8a24a'; MADE='#5a4030'; ESC='#33261f'; VERD='#3f7f73'; LAT='#8d6a34'; AZ=(.42,.85,0,.7)
C=lambda a,r=1,y=0:(math.cos(a)*r,y,math.sin(a)*r)
az=lambda P,N:lin(LAT)+(lin(VERD)-lin(LAT))*np.clip(np.sin(P[:,0:1]*7+P[:,1:2]*5)*np.sin(P[:,2:3]*6+1)*.6+.42,0,1) # bronze com azinhavre
def var(c,k=.2): return tuple(lin(c)*R.uniform(1-k,1+k))
def cracas(m,p,r,n,c='#d9cfb8'):
    for _ in range(n): a=R.uniform(0,TAU); d=R.uniform(0,r); m.torno([(.05,0),(.035,.05),(.018,.055)],c,(.9,0,0,.5),pos=(p[0]+math.cos(a)*d,p[1]+R.uniform(-r,r)*.5,p[2]+math.sin(a)*d),rot=(R.uniform(-60,60),0,R.uniform(-60,60)),seg=6)
def corda(m,pts,r=.03,c='#a89468'): m.tubo(pts,r,c,PALHA,6,estria=.12)
def lamp(m,p,s=1,c='#ffc27a'):
    x,y,z=p; m.torno([(0,.17*s),(.05*s,.15*s),(.085*s,.11*s),(.03*s,.1*s)],LAT,AZ,pos=p,seg=12); m.eli((.062*s,.085*s,.062*s),(x,y+.02*s,z),c,GLOW(.4)); m.torno([(.07*s,-.09*s),(.085*s,-.07*s),(.05*s,-.06*s)],LAT,AZ,pos=p,seg=12)
    for i in range(4): a=i*TAU/4+.4; m.tubo([(x+math.cos(a)*.074*s,y-.07*s,z+math.sin(a)*.074*s),(x+math.cos(a)*.08*s,y+.02*s,z+math.sin(a)*.08*s),(x+math.cos(a)*.07*s,y+.11*s,z+math.sin(a)*.07*s)],.007*s,LAT,AZ,4)
# ---------------- a nau por fora: quilha para cima, popa erguida ----------------
W0=lambda z:10.2*max(.03,1-abs(z/33.)**3.2)*(1-.18*(z/33.)); H0=lambda z:14.5+1.6*(z/33.)**2+(3.2 if z<-24 else 0)*min(1,(-24-z)/7 if z<-24 else 0)
def nau():
    m=Modelo('nau_fora',5,.62); T=Matrix.Rotation(math.radians(8.5),4,'X')
    bm=bmesh.new(); NZ,NA=50,28; g=[]
    for i in range(NZ+1):
        z=-32+64*i/NZ; w,h=W0(z),H0(z); r=[]
        for k in range(NA+1):
            t=k/NA; a=t*math.pi; x=-math.cos(a); y=math.sin(a); x=math.copysign(abs(x)**.8,x); y=abs(y)**.72; e=.13*((k*1.0)%2); r.append(bm.verts.new((x*(w+e),y*h+e*.6-7*(1-min(1,y*6)),z)))
        g.append(r)
    fura=lambda i,k:((i-31)**2/7.+(k-24.5)**2/3.<1) or ((i-9)**2/16.+(k-6)**2/7<1) or ((i-41)**2/9.+(k-4.5)**2/3.<1) or ((i-20)**2/3.+(k-21)**2/2<1)
    for i in range(NZ):
        for k in range(NA):
            if not fura(i,k): bm.faces.new([g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1]])
    cor=lambda P,N:lin('#4a3629')*(.62+.5*((np.floor(P[:,1:2]*1.15+np.abs(P[:,0:1])*.6)%3)/2)+.22*np.sin(P[:,2:3]*.9+np.floor(P[:,1:2]*1.2)*2.1))+(lin('#2f5a4a')-lin('#4a3629'))*np.clip((4.5-P[:,1:2])/9,0,.55)
    m.add(finaliza(bm,cor,(.85,0,0,1),32,[('SOLIDIFY',dict(thickness=.45))],T)); tp=lambda x,y,z:T@Vector((x,y,z))
    # cavername à vista nos rombos
    for z in range(-30,31,3):
        w,h=W0(z)-.35,H0(z)-.35; m.tubo([tp(-math.copysign(abs(math.cos(a))**.8,math.cos(a))*w,abs(math.sin(a))**.72*h,z) for a in np.linspace(.03,math.pi-.03,13)],.26,ESC,MAD,5)
    m.tubo([tp(0,H0(z)+.25,z) for z in np.linspace(-32,31,16)],[.55]*15+[.35],'#3a2a20',MAD,6); m.box((.5,11,4.6),tp(0,H0(-32)-1.6,-34.6),MADE,MAD,rot=(8.5,0,0),bev=.1)
    for y in(-4,0,3.4): m.box((.72,.4,4.9),tp(0,H0(-32)-1.6+y,-34.6),LAT,AZ,rot=(8.5,0,0),bev=.06)
    # castelo de popa: janelas de cabeça para baixo, ainda acesas
    for s in(-1,1):
        for j in range(3):
            for i in range(3):
                z=-30.6+i*2.5; y=5.2+j*2.6; w=W0(z)*((1-(y/H0(z))**2.4)**.5 if y<H0(z) else 0)
                if w>.6: m.box((.5,1.5,1.25),tp(s*w,y,z),'#ffbe6a',GLOW(.42),bev=.05); m.box((.62,.16,1.7),tp(s*w,y+.85,z),ESC,MAD); m.box((.62,.16,1.7),tp(s*w,y-.85,z),ESC,MAD); m.box((.66,1.6,.1),tp(s*w,y,z),ESC,MAD,bev=0)
    # campanário que a tripulação ergueu em cima da quilha depois do tombo
    q=tp(0,H0(-6)+.2,-6); X,Y,Z=q
    for x in(-1.7,1.7):
        for z in(-1.7,1.7): m.tubo([(X+x*1.25,Y-1.6,Z+z*1.25),(X+x,Y+3.4,Z+z),(X+x*.9,Y+6.6,Z+z*.9)],[.24,.2,.17],'#6b4c33',MAD,7)
    m.torno([(2.9,6.4),(3.05,6.55),(1.7,8.2),(.5,9.8),(.12,11.4),(0,11.5)],listras('#6b4c33','#4d382a',passo=.34),(.9,0,0,.9),pos=(X,Y,Z),seg=8); m.torno([(0,12.6),(.2,12.2),(.26,11.9),(.16,11.5)],'#ffc27a',GLOW(.9),pos=(X,Y,Z),seg=10)
    [m.box((3.9,.22,.22),(X,Y+y,Z+z),ESC,MAD) for y in(3.1,6.3) for z in(-1.6,1.6)]; [m.box((.22,.22,3.9),(X+x,Y+y,Z),ESC,MAD) for y in(3.1,6.3) for x in(-1.6,1.6)]
    m.torno([(0,6.2),(.3,6.1),(.62,5.7),(.78,4.9),(.95,4.2),(1.25,3.8),(1.18,3.74),(.85,4.1)],az,AZ,pos=(X,Y,Z),seg=26)
    # mastros partidos, correntes e lanternas no costado
    m.tubo([(-9,-.5,8),(-17,1.6,10),(-26,1.0,15)],[.62,.5,.3],'#6b4c33',MAD,10); m.tubo([(-18,1.7,6.5),(-19,1.7,13.4)],.22,'#6b4c33',MAD,7); m.tubo([(9,-.5,-14),(17,2.2,-17),(24,1.5,-18)],[.6,.5,.38],'#6b4c33',MAD,10)
    for s in(-1,1):
        for z in range(-26,29,6):
            w=W0(z)*.93; y=H0(z)*.42; p=tp(s*(w+.55),y,z); m.tubo([tp(s*(w-.2),y+.75,z),(p[0],p[1]+.55,p[2]),(p[0],p[1]+.25,p[2])],.045,LAT,AZ,5); lamp(m,(p[0],p[1],p[2]),1.7)
    for i in range(70):
        z=R.uniform(-29,29); a=R.uniform(.08,.5) if R.random()<.5 else math.pi-R.uniform(.08,.5); w,h=W0(z),H0(z); m.eli(R.uniform(.25,.7),tp(-math.copysign(abs(math.cos(a))**.8,math.cos(a))*w,abs(math.sin(a))**.72*h,z),R.choice(['#7a5b52','#a3543f','#4f6f5c','#8a7d5a']),PEDRA,am=.28,fr=2.5,sub=1)
    for k in range(5): # algas penduradas do avesso: crescem para o mar
        z=-22+k*10; p=tp(0,H0(z),z); [m.tubo([(p[0]+x,p[1],p[2]+x*.4),(p[0]+x*1.3,p[1]+1.2,p[2]+.2),(p[0]+x*1.1,p[1]+2.1+abs(x),p[2]-.2)],[.07,.05,.01],'#3f6b4a',(.7,0,0,.4),5) for x in(-.6,-.2,.25,.7)]
    # alpendre da porta (lado +X, z=2)
    m.box((3.4,.4,5.2),(11.2,.05,2),'#5a4030',MAD,bev=.05); m.box((1.3,.22,4.2),(13.2,-.02,2),'#6b4c33',MAD,bev=.04)
    for z in(-.3,4.3): m.tubo([(12.4,-.2,z),(12.3,4.4,z)],[.2,.16],'#6b4c33',MAD,8); lamp(m,(12.4,3.3,z+(.42 if z<2 else -.42)),1.9)
    m.box((3.4,.2,5.8),(11.0,4.6,2),'#4d382a',MAD,rot=(0,0,-9),bev=.04); m.box((2.6,5.4,5.0),(9.2,2.2,2),ESC,MAD,bev=.05)
    # colisores: camadas de caixas
    for y0,y1,f in((-5,3.6,1.0),(3.6,7.2,.93),(7.2,10.5,.79),(10.5,13.2,.56),(13.2,16,.25)):
        for z in range(-28,30,7): zc=z+3.0; dy=-math.sin(math.radians(8.5))*zc; m.c('b',0,zc,W0(zc)*f,3.6,0,y0+(dy if y0>0 else 0),y1+dy)
    m.c('b',0,-34.6,.4,2.4,0,-4,H0(-32)+9); m.c('b',9.4,2,1.4,2.6,0,-2,4.9); m.c('b',11.6,2,1.7,2.6,0,-2,.25); m.c('c',12.3,-.3,.22,-1,4.4); m.c('c',12.3,4.3,.22,-1,4.4); m.c('b',-17,10,9,.6,-15,-2,1.9); m.c('b',16.5,-16.4,8,.6,16,-2,2.1); exporta(m)
# ---------------- peças de interior ----------------
def porta(nome,w,h,cor,chefe=0):
    m=Modelo(nome,.5,.6); a=w/2
    for x in(-1,1): m.box((.36,h+.3,.7),(x*(a+.18),(h+.3)/2,0),MADE,MAD,bev=.05); m.box((.42,.2,.78),(x*(a+.18),.6,0),LAT,AZ,bev=.03); m.box((.42,.2,.78),(x*(a+.18),h-.4,0),LAT,AZ,bev=.03)
    m.box((w+1.1,.44,.8),(0,h+.3,0),ESC,MAD,bev=.07)
    if chefe:
        for i in range(15): t=i/14*math.pi; m.torno([(.2,0),(.13,.22),(0,.62)],'#d9cfb8',(.5,0,0,.4),pos=(math.cos(t)*(a+.1),h*.62+math.sin(t)*(h*.42),.34),rot=(0,0,math.degrees(t)+90),seg=7)
        for x in(-1,1): m.eli((.34,.34,.16),(x*a*.62,h+.72,.3),'#ffb347',GLOW(.75)); m.torno([(.33,-.06),(.44,0),(.36,.1)],az,AZ,pos=(x*a*.62,h+.72,.34),rot=(90,0,0),seg=20,fecha=False)
        m.funde([m.eli((a*1.25,.55,.45),(0,h+.75,0),'#2f4a45',(.5,0,0,.6),am=.12,fr=2),m.eli((a*.5,.4,.6),(0,h+.95,.2),'#2f4a45',(.5,0,0,.6),am=.1,fr=2)],.09,900,1)
    for L,x in(('E',1),('D',-1)):
        m.p('f'+L,(x*a,0,0)); n=max(3,int(a/.26))
        for i in range(n): u=(i+.5)/n; m.box((a/n-.012,h-.06,.16),(x*u*a,h/2,0),var(cor,.16),MAD,bev=.02)
        for y in(h*.18,h*.5,h*.82): m.box((a-.05,.2,.22),(x*a/2,y,0),LAT,AZ,bev=.03); [m.eli(.035,(x*a*(.15+.7*k/3),y,z),OURO,BRONZE,sub=1) for k in range(4) for z in(-.12,.12)]
        for z in(-1,1): m.torno([(.13,-.02),(.16,0),(.13,.02)],az,AZ,pos=(x*.3,h*.42,z*.15),rot=(90,0,0),seg=14,fecha=False)
        if chefe:
            for z in(1,): m.funde([m.tubo([(x*.12,h*(.2+.09*k),.12) if k%2 else (x*(.12+.32*a*.5*(k/6)),h*(.2+.09*k),.18) for k in range(7)],[.09,.12,.14,.15,.14,.12,.08],'#3a5a50',(.45,0,0,.5),8)],.05,500,1)
    exporta(m)
def pecas():
    porta('porta_nau',2.6,3.2,'#6b4c33'); porta('porta_chefe',4.4,4.6,'#3c2d28',1)
    m=Modelo('grade_i',.3,.5)
    for i in range(7): x=-1.35+i*.45; m.tubo([(x,0,0),(x,3.3,0)],.045,'#3d4648',(.5,.9,0,.7),7); m.torno([(.045,0),(0,.16)],'#3d4648',(.5,.9,0,.7),pos=(x,3.3,0),seg=7)
    for y in(.5,1.7,2.9): m.box((3.0,.11,.09),(0,y,0),'#4a5557',(.5,.9,0,.7),bev=.02)
    exporta(m)
    def sino(m,s,y): # corpo do sino pendurado em y
        m.torno([(0,0),(.13*s,-.02*s),(.27*s,-.1*s),(.36*s,-.34*s),(.42*s,-.66*s),(.56*s,-.9*s),(.6*s,-.98*s),(.53*s,-1.0*s),(.38*s,-.7*s),(.3*s,-.34*s),(0,-.2*s)],az,AZ,pos=(0,y,0),seg=30); m.torno([(.605*s,-.95*s),(.63*s,-.92*s),(.6*s,-.88*s)],OURO,BRONZE,pos=(0,y,0),seg=30,fecha=False); m.torno([(.4*s,-.58*s),(.425*s,-.56*s),(.4*s,-.53*s)],OURO,BRONZE,pos=(0,y,0),seg=30,fecha=False); m.torno([(.12*s,.0),(.16*s,.1*s),(.05*s,.2*s)],az,AZ,pos=(0,y,0),seg=12)
    m=Modelo('sino_p',.4,.55); m.box((.24,.24,1.1),(0,.05,-.5),ESC,MAD,bev=.03); m.tubo([(0,-.75,-1.0),(0,-.2,-.55),(0,.0,-.2)],.07,ESC,MAD,7); m.box((.5,1.5,.12),(0,-.4,-1.06),MADE,MAD,bev=.03); m.p('sino',(0,-.06,0)); sino(m,.95,-.24); m.eli(.1,(0,-1.18,0),LAT,AZ); m.tubo([(0,-.5,0),(0,-1.15,0)],.03,LAT,AZ,6); exporta(m)
    m=Modelo('sino_g',1.4,.55); m.p('sino',(0,0,0)); sino(m,3.1,-.3); 
    for i in range(9): a=i/9*TAU; m.torno([(.13,0),(.1,.05),(0,.08)],'#49d9cf',GLOW(.35),pos=C(a,1.33,-2.2),rot=(0,-math.degrees(a),-90),seg=10)
    exporta(m)
    m=Modelo('placa_i',.3,.5); m.torno([(1.3,0),(1.3,.1),(1.12,.14),(1.05,.05)],'#4a5557',(.6,.8,0,.8),seg=28); m.p('tampo',(0,.1,0)); m.torno([(1.04,-.1),(1.04,.12),(.95,.17),(0,.17)],az,AZ,seg=28); m.torno([(.5,.17),(.55,.2),(.6,.17)],OURO,BRONZE,seg=24,fecha=False); [m.box((.12,.04,.3),C(i*TAU/6,.8,.18),OURO,BRONZE,rot=(0,90-60*i,0),bev=.01) for i in range(6)]; exporta(m)
    m=Modelo('lastro',.5,.55)
    for f in range(6):
        for i in range(5):
            u=-.64+i*.32; s=1 if f%2 else -1; q={0:((.3,1.56,.1),(u,0,s*.74)),1:((.3,1.56,.1),(u,0,s*.74)),2:((.1,1.56,.3),(s*.74,0,u)),3:((.1,1.56,.3),(s*.74,0,u)),4:((.3,.1,1.5),(u,s*.74,0)),5:((.3,.1,1.5),(u,s*.74,0))}[f]; m.box(q[0],q[1],var('#7d5a3a',.2),MAD,bev=.02)
    for x in(-1,1):
        for z in(-1,1): m.box((.2,1.64,.2),(x*.73,0,z*.73),'#4a5557',(.5,.85,0,.7),bev=.03)
        for y in(-1,1): m.box((1.6,.18,.18),(0,y*.73,x*.73),'#4a5557',(.5,.85,0,.7),bev=.03); m.box((.18,.18,1.6),(x*.73,y*.73,0),'#4a5557',(.5,.85,0,.7),bev=.03)
    [corda(m,[(x,-.84,-.84),(x,0,-.87),(x,.84,-.84),(x,.86,0),(x,.84,.84),(x,0,.87),(x,-.84,.84)],.035) for x in(-.35,.35)]; m.torno([(.2,-.03),(.25,0),(.2,.03)],az,AZ,pos=(0,.87,0),seg=16,fecha=False); exporta(m)
    m=Modelo('mesa_i',.5,.6) # refeição que ninguém terminou
    [m.box((.27,.08,3.4),(-.42+i*.28,.86,0),var('#6b4c33',.15),MAD,bev=.015) for i in range(4)]; [(m.box((.12,.86,.12),(x,.43,z),ESC,MAD),) for x in(-.4,.4) for z in(-1.4,1.4)]; [m.box((.34,.07,3.2),(x,.48,0),'#5a4030',MAD) for x in(-.95,.95)]; [m.box((.3,.46,.08),(x,.23,z),ESC,MAD) for x in(-.95,.95) for z in(-1.3,1.3)]
    for i in range(6): z=-1.25+i*.5; x=.26*(1 if i%2 else -1); m.torno([(0,0),(.1,.0),(.14,.03),(.12,.03),(.09,.012)],'#cfc6ae',(.35,0,0,.2),pos=(x,.9,z),seg=16); m.torno([(.0,0),(.04,0),(.05,.1),(.042,.1),(.035,.02)],LAT,AZ,pos=(x*.3,.9,z+.2),seg=10)
    m.torno([(.05,0),(.03,.06),(.028,.2),(.05,.22)],LAT,AZ,pos=(0,.9,0),seg=10); m.eli((.02,.05,.02),(0,1.18,0),'#ffb45a',GLOW(.9)); m.c('b',0,0,.6,1.7,0,0,.9); exporta(m)
    m=Modelo('beliche',.5,.6); [m.tubo([(x,0,z),(x,2.3,z)],.06,ESC,MAD,6) for x in(-.45,.45) for z in(-1,1)]; [(m.box((.95,.08,2.0),(0,y,0),MADE,MAD),m.box((.86,.13,1.9),(0,y+.1,0),c,PANO,bev=.05,seg=2),m.box((.6,.14,.36),(0,y+.2,-.72),'#cfc6ae',PANO,bev=.06,seg=2)) for y,c in((.45,'#4a5a5e'),(1.5,'#6e3b32'))]; m.c('b',0,0,.5,1.05,0,0,2.2); exporta(m)
    m=Modelo('luz_i',.3,.4); m.box((.16,.4,.08),(0,0,-.22),ESC,MAD); m.tubo([(0,.12,-.2),(0,.2,-.02),(0,.06,.04)],.018,LAT,AZ,6); lamp(m,(0,-.14,.04),1.25); exporta(m)
    m=Modelo('caverna_i',1,.6); q=[(0,0),(-.02,2.2),(-.12,4.0),(-.55,5.6),(-1.5,6.55),(-3.0,7.0)]; m.tubo([(-x*-1,y,0) for x,y in q],[.3,.27,.25,.24,.22,.12],ESC,MAD,6); m.tubo([(-.05,3.4,0),(-.9,4.9,0),(-1.9,6.7,0)],[.1,.13,.1],MADE,MAD,6); [m.eli(.05,(x+.24,y,z),LAT,AZ,sub=1) for x,y in((-.02,1.0),(-.03,2.6),(-.2,4.6)) for z in(-.1,.1)]; exporta(m)
    m=Modelo('tabuas_i',.4,.6); [m.box((.34,3.1,.09),(-1.15+i*.38,1.55,R.uniform(-.03,.03)),var('#8a6a48',.2),MAD,rot=(0,0,R.uniform(-3,3)),bev=.02) for i in range(7)]; [m.box((2.9,.22,.1),(0,y,.1),'#6b4c33',MAD,rot=(0,0,r),bev=.02) for y,r in((.7,3),(2.3,-5))]; exporta(m)
    m=Modelo('bomba_i',.6,.6); m.torno([(1.0,0),(1.0,.25),(.62,.35),(.6,2.3),(.75,2.4),(.75,2.6),(.3,2.75),(.12,3.4)],az,AZ,seg=22); m.torno([(.62,1.2),(.68,1.26),(.62,1.32)],OURO,BRONZE,seg=22,fecha=False); m.tubo([(.55,.8,0),(1.3,.8,0),(1.6,.5,0),(1.6,-.2,0)],.2,az,AZ,10); m.torno([(.0,-.05),(.3,-.03),(.33,0),(.3,.03),(0,.05)],'#dcd3bb',(.3,0,.12,.1),pos=(0,1.8,.62),rot=(90,0,0),seg=20); m.box((.02,.24,.03),(.05,1.86,.7),'#a5352a',ACO,rot=(0,0,-35),bev=0); m.c('c',0,0,1,0,2.7); exporta(m)
    # luz e espelhos
    m=Modelo('espelho_i',.4,.5); m.torno([(.75,0),(.75,.14),(.3,.26),(.14,.5),(.12,1.0),(.2,1.06)],az,AZ,seg=22); m.p('disco',(0,1.7,0)); m.torno([(.72,-.05),(.82,0),(.72,.06)],OURO,BRONZE,pos=(0,1.7,0),rot=(90,0,0),seg=30,fecha=False); m.torno([(0,.02),(.74,.02),(.74,-.02),(0,-.02)],'#cfe9ea',(.06,1,.03,0),pos=(0,1.7,0),rot=(90,0,0),seg=30); m.tubo([(-.86,1.7,0),(-.7,1.15,0),(0,.98,0),(.7,1.15,0),(.86,1.7,0)],.055,LAT,AZ,7); m.torno([(.12,.2),(.0,.42)],'#ff8f5a',GLOW(.5),pos=(0,1.7,.1),rot=(90,0,0),seg=3); m.c('c',0,0,.7,0,2.4); exporta(m)
    m=Modelo('fonte_i',.5,.5); m.torno([(.95,0),(.95,.3),(.6,.45),(.55,1.0),(.7,1.1)],az,AZ,seg=22); m.torno([(0,-.85),(.5,-.7),(.75,-.3),(.8,.1),(.78,.45),(.7,.5)],az,AZ,pos=(0,1.7,0),rot=(90,0,0),seg=26); m.torno([(0,.62),(.4,.58),(.7,.46)],'#ffe9b0',GLOW(.6),pos=(0,1.7,0),rot=(90,0,0),seg=26); m.c('c',0,0,.95,0,2.5); exporta(m)
    m=Modelo('olho_luz',.4,.5); m.torno([(.7,-.1),(.82,0),(.62,.14)],az,AZ,rot=(90,0,0),seg=26,fecha=False); m.p('cristal'); m.torno([(0,.24),(.32,.17),(.62,0),(.3,-.1)],'#49d9cf',(.1,0,.12,0),rot=(90,0,0),seg=8,ang=8); exporta(m)
def lugares_():
    # Farol Deitado
    m=Modelo('farol_caido',3,.6); T=Matrix.Rotation(math.radians(84),4,'X')
    ch=m.torno([(3.6-1.05*i/32,25*i/32) for i in range(33)]+[(2.9,25.6),(2.9,26.4)],lambda P,N:np.where((np.floor(np.repeat(P.reshape(-1,3,3).mean(1),3,0)[:,1:2]/3.125)%2)>0,lin('#a5352a'),lin('#cfc6ae'))*(.8+.25*np.sin(P[:,0:1]*3+P[:,1:2]*1.7)),(.9,0,0,.9),seg=30); ch[0][:]=(np.c_[ch[0],np.ones(len(ch[0]))]@np.array(T).T)[:,:3]+np.array([0,2.6,-13]); ch[1][:]=ch[1]@np.array(T)[:3,:3].T
    for c in(m.torno([(3.1,26.4),(3.1,26.8),(2.0,26.8)],LAT,AZ,seg=24),m.torno([(1.9,26.8),(1.9,29.6)],'#ffe2a0',GLOW(.4),seg=12),m.torno([(2.3,29.6),(2.3,29.9),(1.2,31.2),(0,31.8)],az,AZ,seg=20)): c[0][:]=(np.c_[c[0],np.ones(len(c[0]))]@np.array(T).T)[:,:3]+np.array([0,2.6,-13]); c[1][:]=c[1]@np.array(T)[:3,:3].T
    for i in range(12): a=i/12*TAU; m.eli((R.uniform(.8,1.7),R.uniform(.5,1.1),R.uniform(.8,1.5)),(math.cos(a)*4.4,.1,-14+math.sin(a)*3.4),R.choice(['#6b7a7c','#57676a']),PEDRA,am=.2,fr=1.3,sub=2)
    m.torno([(4.6,-1),(4.4,.5),(3.4,.7),(0,.7)],'#5a686b',PEDRA,pos=(0,0,-16.4),seg=20); m.box((3.4,3.9,1.2),(0,2.1,-12.9),ESC,MAD); cracas(m,(2.6,2,2),1.6,20)
    for i in range(9): z=-9+i*2.6; m.c('b',0,z,2.9,1.4,0,-2,5.2-i*.12)
    m.c('b',0,15,2.4,3,0,-2,3.9); exporta(m)
    # Casa de Zefa: bote grande virado, com chaminé de cano e varanda de remos
    m=Modelo('casa_zefa',1.6,.6); bm=bmesh.new(); g=[]
    for i in range(21):
        z=-6+12*i/20; w=3.5*max(.12,1-abs(z/6.6)**2.6); h=3.9+.5*(z/6)**2; g.append([bm.verts.new((-math.copysign(abs(math.cos(a))**.75,math.cos(a))*(w+.05*(k%2)),max(0,math.sin(a))**.7*h+1.3,z)) for k,a in enumerate(np.linspace(0,math.pi,19))])
    [bm.faces.new([g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1]]) for i in range(20) for k in range(18)]; m.add(finaliza(bm,lambda P,N:lin('#2f6a66')*(.7+.45*(np.floor(P[:,1:2]*2.6)%2))*(1-.35*np.clip(np.sin(P[:,2:3]*3)*np.sin(P[:,1:2]*4),0,1)),(.8,0,0,.9),32,[('SOLIDIFY',dict(thickness=.12))]))
    m.box((5.9,1.5,10.6),(0,.7,0),'#7d6a4a',MAD,bev=.06); m.tubo([(0,5.3,-6),(0,5.15,0),(0,5.4,6),(0,6.4,7)],[.16,.2,.18,.08],ESC,MAD,7); [m.box((.14,1.2,.12),(x,1.4,z),ESC,MAD) for x in(-2.98,2.98) for z in(-4,-1.4,1.4,4)]
    m.tubo([(1.5,4.4,-2.6),(1.55,6.2,-2.6),(1.9,6.7,-2.6)],.17,az,AZ,9); m.box((2.6,3.0,.5),(0,1.75,5.9),ESC,MAD); m.box((4.2,.2,2.2),(0,.12,7),'#6b4c33',MAD); [m.tubo([(x,0,7.9),(x*1.02,3.5,7.8)],.07,'#8a6a48',MAD,6) for x in(-1.9,1.9)]; m.box((4.6,.1,2.4),(0,3.5,7),'#c9803a',PANO,rot=(9,0,0),bev=.02); lamp(m,(1.7,2.8,7.6),1.5)
    for x in(-3.05,3.05):
        for z in(-2.7,1.4): m.torno([(.36,-.04),(.44,0),(.36,.05)],LAT,AZ,pos=(x*.97,2.6,z),rot=(0,0,90),seg=20,fecha=False); m.eli((.06,.36,.36),(x*.97,2.6,z),'#ffc27a',GLOW(.5))
    m.c('b',0,0,3.2,5.6,0,-2,5.1); m.c('b',0,7,2.1,1.1,0,-1,.22); exporta(m)
    m=Modelo('tenda',.8,.6); [m.tubo([(x,0,z),(0,2.6,z*.9)],.05,'#8a6a48',MAD,6) for x in(-1.7,1.7) for z in(-1.5,1.5)]; m.tubo([(0,2.6,-1.6),(0,2.55,1.6)],.05,'#8a6a48',MAD,6)
    for s in(-1,1): m.box((3.0,.05,3.3),(s*.86,1.36,0),'#7d3d2f' if s>0 else '#8d4a38',PANO,rot=(0,0,-s*56),bev=.01)
    m.box((.9,.16,2),(.5,.09,0),'#4a5a5e',PANO,bev=.06,seg=2); m.c('b',-.8,0,.5,1.5,0,0,1.5); m.c('b',.95,0,.4,1.5,0,0,1.2); exporta(m)
    m=Modelo('braseiro',.4,.5); [m.tubo([C(a,.45),C(a,.2,.6)],.03,'#3d4648',(.5,.9,0,.7),5) for a in(0,2.1,4.2)]; m.torno([(.1,.5),(.4,.6),(.5,.85),(.44,.85),(.3,.62)],az,AZ,seg=18); [m.eli(.1,(R.uniform(-.2,.2),.78,R.uniform(-.2,.2)),'#ff7a2a',GLOW(.9),sub=1) for _ in range(7)]; m.c('c',0,0,.45,0,.9); exporta(m)
    m=Modelo('boia_sino',.7,.55); m.torno([(0,-.3),(.9,-.2),(1.2,.1),(1.25,.2),(1.23,.42),(1.2,.6),(.6,.85),(0,.9)],lambda P,N:np.where((lambda y:(y>.2)&(y<.42))(np.repeat(P.reshape(-1,3,3).mean(1),3,0)[:,1:2]),lin('#cfc6ae'),lin('#a5352a')),(.5,.3,0,.6),seg=24); [m.tubo([C(a,.75,.8),C(a,.28,2.7)],.05,'#4a5557',(.5,.9,0,.7),6) for a in(i*TAU/4+.4 for i in range(4))]; m.torno([(.36,2.65),(.4,2.75),(0,3.1)],az,AZ,seg=14); lamp(m,(0,3.25,0),1.2,'#49d9cf'); m.c('c',0,0,1.1,-1,.8); m.p('sino',(0,2.6,0)); sino2=[(0,0),(.12,-.02),(.24,-.12),(.32,-.5),(.42,-.72),(.38,-.74),(0,-.4)]; m.torno(sino2,az,AZ,pos=(0,2.6,0),seg=20); exporta(m)
    m=Modelo('mastro_marco',1,.55); m.tubo([(0,-1,0),(.2,6,0),(.1,13,.2)],[.36,.28,.14],'#6b4c33',MAD,9); m.tubo([(-2.6,9.4,0),(2.9,9.9,.1)],.12,'#6b4c33',MAD,7); m.tubo([(-1.7,6.1,0),(1.9,5.9,0)],.1,'#6b4c33',MAD,7); m.poli([(-2.2,9.2),(-.2,9.5),(.0,6.3),(-.8,6.9),(-1.0,6.2),(-1.6,6.8)],.03,'#a5452f',PANO); m.poli([(.4,9.6),(2.4,9.7),(2.2,7.6),(1.6,8.2),(1.2,7.2),(.5,7.9)],.03,'#c9803a',PANO); lamp(m,(0,13.3,.2),2); m.c('c',0,0,.4,-1,13); exporta(m)
    m=Modelo('ponte_corda',.6,.55); n=26; f=lambda t:-1.3*math.sin(t*math.pi)
    [m.box((1.9,.08,.42),(0,f((i+.5)/n),-9+18*(i+.5)/n),var('#7d5a3a',.25),MAD,rot=(R.uniform(-3,3),R.uniform(-4,4),0),bev=.015) for i in range(n) if i not in(9,)]
    for x in(-1,1): corda(m,[(x,f(t)+1.0,-9+18*t) for t in np.linspace(0,1,14)],.035); corda(m,[(x*.9,f(t)+.02,-9+18*t) for t in np.linspace(0,1,14)],.045); [corda(m,[(x*.92,f(t),-9+18*t),(x,f(t)+1,-9+18*t)],.02) for t in np.linspace(.06,.94,12)]; [m.tubo([(x*1.05,-2,z),(x*1.05,1.4,z)],.13,'#6b4c33',MAD,7) for z in(-9.1,9.1)]
    exporta(m)
    m=Modelo('garrafa',.2,.4); m.torno([(0,0),(.1,0),(.11,.03),(.11,.24),(.04,.33),(.038,.42),(.05,.43),(.05,.45),(0,.45)],'#4f8f7a',(.08,0,.03,0),rot=(0,0,68),pos=(0,.1,0),seg=18); m.torno([(.04,0),(.045,.22)],'#efe3c4',PANO,pos=(-.05,.11,0),rot=(0,0,68),seg=10); m.torno([(.036,.42),(.036,.5)],'#8a6a48',PALHA,rot=(0,0,68),pos=(0,.1,0),seg=8); exporta(m)
    m=Modelo('jangada',.6,.6); [m.tubo([(-1.4+i*.47,.12,-2.1+R.uniform(-.2,.2)),(-1.4+i*.47,.14,2.1+R.uniform(-.2,.2))],.23,var('#7d5a3a',.2),MAD,8) for i in range(7)]; [corda(m,[(-1.65,.36,z),(0,.4,z),(1.65,.36,z)],.04) for z in(-1.4,1.4)]; m.tubo([(0,.2,-.4),(.5,2.4,-.6)],[.09,.06],'#6b4c33',MAD,7); m.poli([(0,0),(1.5,.2),(.9,.9),(1.1,1.5),(.2,1.7)],.03,'#b9ad90',PANO,pos=(.2,.6,-.45),rot=(0,14,6)); m.c('b',0,0,1.6,2.1,0,-1,.36); exporta(m)
# ---------------- criaturas ----------------
def criaturas():
    cm=(.45,0,0,.6); c=lambda P,N:lin('#7a3a2c')*(.7+.5*np.clip(N[:,1:2],0,1))+np.array([.05,.025,.0])*(np.sin(P[:,0:1]*22)*np.sin(P[:,2:3]*19)>.3)
    # Craqueiro: vive num barril e finge que é carga
    m=Modelo('craqueiro',.5,.6); m.p('barril',(0,.62,0)); n=14
    for i in range(n):
        a=i/n*TAU; pr=[(.37,-.52),(.47,-.2),(.5,.06),(.47,.32),(.38,.62)]; col=var('#6b4c33',.2); bm=bmesh.new(); v=[]
        for r,y in pr: v.append([bm.verts.new((math.cos(a+d)*r,y+.72,math.sin(a+d)*r)) for d in(-.205,.205)])
        [bm.faces.new([v[k][0],v[k+1][0],v[k+1][1],v[k][1]]) for k in range(4)]; m.add(finaliza(bm,col,MAD,30,[('SOLIDIFY',dict(thickness=.05))]))
    [m.torno([(r-.01,y-.045),(r+.02,y-.03),(r+.02,y+.03),(r-.01,y+.045)],'#4a5557',(.5,.9,0,.8),pos=(0,.72,0),seg=26,fecha=False) for r,y in((.445,-.3),(.5,.02),(.445,.4))]; m.torno([(.37,1.27),(.0,1.3)],'#5a4030',MAD,seg=18,fecha=False); cracas(m,(.1,1.28,.05),.3,16); [m.eli(R.uniform(.05,.09),(math.cos(a)*.46,.7+R.uniform(-.3,.4),math.sin(a)*.46),R.choice(['#d9cfb8','#a3543f']),PEDRA,am=.2,fr=9,sub=1) for a in(R.uniform(0,TAU) for _ in range(9))]
    m.p('miolo',(0,.45,0)); m.funde([m.eli((.34,.22,.32),(0,.42,.1),c,cm,sub=3),m.eli((.24,.17,.22),(0,.42,.34),c,cm,sub=3)],.035,700,1)
    for x in(-1,1): m.tubo([(x*.1,.5,.42),(x*.13,.66,.52)],[.025,.02],'#a5553c',cm,6); m.eli(.055,(x*.13,.69,.53),'#ffd23a',GLOW(.7))
    for i in range(3):
        for L,x in(('E',1),('D',-1)): m.p('p%d%s'%(i,L),(x*.26,.42,.22-i*.24),'miolo'); z=.22-i*.24; m.tubo([(x*.26,.42,z),(x*.62,.62,z*1.25),(x*.86,.3,z*1.5),(x*.94,.0,z*1.6)],[.065,.06,.045,.012],c,cm,7)
    for L,x,k in(('E',1,1.25),('D',-1,.9)):
        m.p('g'+L,(x*.28,.46,.36),'miolo'); m.tubo([(x*.28,.46,.36),(x*.5,.5,.62),(x*.42,.46,.9)],[.075,.08,.07],c,cm,8); m.funde([m.eli((.13*k,.1*k,.2*k),(x*.4,.46,1.05),c,cm,sub=3)],.03,260,1); m.tubo([(x*.34,.5,1.12),(x*.24,.53,1.3),(x*.32,.5,1.46)],[.06*k,.05*k,.012],c,cm,7); m.p('d'+L,(x*.44,.44,1.12),'g'+L); m.tubo([(x*.46,.44,1.12),(x*.5,.42,1.3),(x*.38,.44,1.45)],[.055*k,.045*k,.01],c,cm,7)
    exporta(m)
    # Lume: peixe do fundo com uma lâmpada roubada
    m=Modelo('lume',.4,.55); m.p('corpo2',(0,0,0)); pc=grad('#0f1d26','#2c4a55',-.5,.6); m.funde([m.eli((.42,.5,.55),(0,.02,.0),pc,(.35,0,0,.3),sub=3),m.eli((.24,.3,.5),(0,.02,-.5),pc,(.35,0,0,.3),sub=3),m.eli((.36,.2,.24),(0,.24,.36),pc,(.35,0,0,.3),sub=3)],.05,1400,1)
    for x in(-1,1): m.eli((.1,.1,.06),(x*.26,.26,.47),'#bff5ee',GLOW(.35)); m.eli((.04,.05,.03),(x*.265,.26,.52),'#02080a',OLHO)
    [m.torno([(.022,0),(0,-.17-.05*(i%2))],'#e8f3ea',(.2,0,.05,0),pos=(math.sin(a)*.34,.06,math.cos(a)*.44),rot=(-8,0,0),seg=5) for i,a in enumerate(np.linspace(-1.1,1.1,11))]
    m.p('quei',(0,-.12,.1),'corpo2'); m.funde([m.torno([(.0,-.3),(.24,-.27),(.36,-.16),(.4,-.05),(.33,-.06),(.2,-.16),(0,-.19)],pc,(.35,0,0,.3),pos=(0,.0,.12),seg=22,ell=1.1)],.035,700,1); [m.torno([(.024,0),(0,.2+.06*(i%2))],'#e8f3ea',(.2,0,.05,0),pos=(math.sin(a)*.36,-.08,.12+math.cos(a)*.4),rot=(8,0,0),seg=5) for i,a in enumerate(np.linspace(-1.25,1.25,11))]
    m.p('haste',(0,.42,.2),'corpo2'); m.tubo([(0,.42,.2),(0,.86,.36),(0,1.02,.74),(0,.86,1.02)],[.035,.028,.02,.016],'#2c4a55',(.4,0,0,.2),7); m.torno([(0,.02),(.05,0),(.07,-.04),(.03,-.05)],LAT,AZ,pos=(0,.86,1.02),seg=12); m.eli((.11,.14,.11),(0,.7,1.02),'#ffd070',GLOW(.5)); m.torno([(.1,-.3),(.12,-.28),(.06,-.25)],LAT,AZ,pos=(0,.86,1.02),seg=12)
    for L,x in(('E',1),('D',-1)): m.p('n'+L,(x*.36,-.02,-.05),'corpo2'); m.poli([(0,.08),(x*.42,.26),(x*.5,.05),(x*.44,-.14),(x*.3,-.1),(0,-.08)],.025,'#3f7f83',(.4,0,.06,0),pos=(x*.36,-.02,-.05),rot=(0,x*20,0))
    m.p('cau',(0,.02,-.85),'corpo2'); m.poli([(0,-.08),(-.32,-.34),(-.26,0),(-.36,.36),(0,.1)],.025,'#3f7f83',(.4,0,.08,0),pos=(0,.02,-.88),rot=(0,-90,0)); m.poli([(-.4,0),(-.2,.3),(.1,.34),(.3,.05)],.025,'#3f7f83',(.4,0,.06,0),pos=(0,.44,-.25),rot=(0,90,0)); exporta(m)
    # Cordame: nó de cabos que aprendeu a pescar
    m=Modelo('cordame',.4,.6); m.p('no',(0,0,0)); pal='#8f7c55'
    for k in range(9):
        a0=R.uniform(0,TAU); inc=R.uniform(-1.2,1.2); r=R.uniform(.34,.5); q=Euler((inc,a0,R.uniform(-.8,.8))).to_matrix(); corda(m,[q@Vector((math.cos(t)*r,math.sin(t*2+k)*.07,math.sin(t)*r*.92)) for t in np.linspace(0,TAU,15)],R.uniform(.055,.08),var(pal,.25))
    m.eli((.3,.3,.3),(0,0,0),'#3a2a20',PANO,sub=2); m.eli((.17,.17,.1),(0,-.04,.4),'#b8e86a',GLOW(.55)); m.eli((.035,.13,.03),(0,-.04,.5),'#10160a',OLHO); [m.torno([(.05,-.02),(.07,0),(.05,.02)],LAT,AZ,pos=(R.uniform(-.4,.4),R.uniform(-.3,.3),-.35),rot=(R.uniform(0,90),0,0),seg=10,fecha=False) for _ in range(3)]
    exporta(m)
    m=Modelo('gancho_c',.2,.5); m.torno([(.05,.0),(.06,-.1),(.05,-.2)],pal,PALHA,seg=10); m.tubo([(0,-.18,0),(0,-.4,0),(.06,-.56,0),(.2,-.6,0),(.28,-.48,0),(.27,-.38,0)],[.035,.035,.035,.032,.025,.006],'#59666a',ACO,8); exporta(m)
    m=Modelo('trecho_corda',0,.4); corda(m,[(0,0,0),(0,.25,0),(0,.5,0),(0,.75,0),(0,1,0)],.05,pal); [m.torno([(.05,-.012),(.062,0),(.05,.012)],var(pal,.3),PALHA,pos=(0,y,0),rot=(12,0,0),seg=8,fecha=False) for y in np.arange(.08,1,.14)]; exporta(m)
    # Moreia-Sineira
    pm=(.32,0,0,.55); lus=lambda P,N:lin('#24453f')*(.55+.6*np.clip(N[:,1:2]*.5+.5,0,1))+np.array([.17,.13,.03])*(np.sin(P[:,0:1]*3.1+np.sin(P[:,2:3]*2.7)*1.6)*np.sin(P[:,2:3]*3.3+P[:,1:2]*2.4)>.42)
    m=Modelo('moreia_cab',1.2,.55); m.p('cab',(0,0,0)); m.funde([m.eli((1.05,1.0,1.3),(0,.25,-.4),lus,pm,sub=3),m.eli((.8,.55,1.5),(0,.5,1.0),lus,pm,sub=3),m.eli((.5,.36,.7),(0,.52,2.2),lus,pm,sub=3),m.eli((.42,.9,.9),(0,1.2,-.6),lus,pm,sub=3)],.11,3600,1)
    m.eli((.62,.3,1.3),(0,.18,1.25),'#7a2f3a',(.25,0,.03,.2)); 
    for x in(-1,1): m.eli((.2,.24,.24),(x*.62,.86,1.1),'#ffcf4a',GLOW(.7)); m.eli((.08,.17,.1),(x*.76,.87,1.16),'#0a0a06',OLHO); m.torno([(.07,0),(.09,.2),(.06,.34)],'#5a7a4a',pm,pos=(x*.26,.72,2.62),rot=(38,0,-x*18),seg=9); [m.torno([(.07,0),(.045,-.24),(0,-.52-.1*(i%2))],'#efe6cf',(.25,0,0,.1),pos=(x*(.55-.06*max(0,i-2)),.22,.6+i*.42),rot=(-12,0,x*7),seg=7) for i in range(5)]
    [m.torno([(.07,0),(0,-.6)],'#efe6cf',(.25,0,0,.1),pos=(x,.24,2.72-abs(x)),rot=(-16,0,0),seg=7) for x in(-.2,0,.2)]
    m.p('mand',(0,-.05,-.1),'cab'); m.funde([m.eli((.7,.3,1.35),(0,-.28,.9),lus,pm,sub=3),m.eli((.42,.24,.62),(0,-.24,2.0),lus,pm,sub=3),m.eli((.85,.6,.8),(0,-.3,-.3),lus,pm,sub=3)],.1,1500,1); m.eli((.5,.16,1.1),(0,-.06,1.1),'#8f3a44',(.25,0,.03,.2)); [m.torno([(.065,0),(.04,.22),(0,.46+.1*(i%2))],'#efe6cf',(.25,0,0,.1),pos=(x*(.52-.05*max(0,i-1)),-.12,.5+i*.42),rot=(-8,0,-x*7),seg=7) for i in range(5) for x in(-1,1)]; exporta(m)
    m=Modelo('moreia_seg',1,.5); m.funde([m.torno([(.9,-1.0),(1.03,-.6),(1.05,0),(1.03,.6),(.9,1.0)],lus,pm,rot=(90,0,0),seg=26)],.12,700,0); m.poli([(-1.0,.7),(-.9,1.45),(-.3,1.6),(.3,1.55),(.95,1.75),(1.0,.7)],.09,'#a8752f',(.4,0,.05,.3),rot=(0,90,0)); exporta(m)
    m=Modelo('moreia_sino',1,.5); m.funde([m.torno([(.92,-1.0),(1.2,-.5),(1.3,0),(1.2,.5),(.92,1.0)],lus,pm,rot=(90,0,0),seg=26)],.12,900,0); m.eli((1.1,1.0,.62),(0,-.42,0),'#ffb347',GLOW(.55),sub=3); m.poli([(-1.0,.8),(-.9,1.6),(-.3,1.8),(.3,1.75),(.95,1.75),(1.0,.8)],.09,'#a8752f',(.4,0,.05,.3),rot=(0,90,0)); exporta(m)
    m=Modelo('moreia_cau',1,.5); m.funde([m.tubo([(0,0,.8),(0,0,-.6),(0,.05,-1.8),(0,.1,-2.9)],[.94,.8,.45,.1],lus,pm,18)],.1,700,0); m.poli([(.8,.8),(-.4,1.5),(-2.0,1.2),(-3.3,.1),(-2.2,-.8),(-.4,-.9)],.08,'#a8752f',(.4,0,.05,.3),rot=(0,-90,0)); exporta(m)
    # Casquinha, o eremita sem concha
    m=Modelo('casquinha',.2,.5); c2=grad('#c4532f','#e08a5c',.0,.3); m.funde([m.eli((.13,.1,.15),(0,.13,.02),c2,cm,sub=3),m.eli((.09,.09,.13),(0,.17,-.14),'#d98a6e',cm,sub=3)],.018,420,1)
    for x in(-1,1): m.tubo([(x*.04,.19,.12),(x*.06,.3,.16)],[.014,.01],c2,cm,5); m.eli(.032,(x*.06,.32,.165),'#fffdf5',OLHO); m.eli(.017,(x*.063,.322,.19),'#140a08',OLHO); [m.tubo([(x*.1,.13,z),(x*.22,.17,z*1.4),(x*.27,.0,z*1.7)],[.022,.018,.006],c2,cm,5) for z in(-.03,.05,.12)]; m.tubo([(x*.09,.13,.13),(x*.17,.14,.25),(x*.1,.15,.33)],[.026,.036,.01],c2,cm,6)
    m.p('concha',(0,.2,-.14)); exporta(m)
    m=Modelo('c_chaleira',.2,.5); m.torno([(0,0),(.15,.01),(.19,.09),(.17,.2),(.1,.26),(.03,.27),(.03,.31),(0,.32)],'#c9803a',BRONZE,seg=22); m.tubo([(0,.08,-.17),(0,.14,-.28),(0,.24,-.31)],[.04,.03,.022],'#c9803a',BRONZE,8); m.tubo([(-.13,.22,0),(-.1,.38,0),(.1,.38,0),(.13,.22,0)],.012,ESC,MAD,6); exporta(m)
    m=Modelo('c_elmo',.2,.5); m.eli((.2,.21,.2),(0,.17,0),az,AZ,sub=3); m.torno([(.09,-.02),(.11,0),(.09,.03)],OURO,BRONZE,pos=(0,.18,-.18),rot=(-90,0,0),seg=18,fecha=False); m.eli((.085,.085,.03),(0,.18,-.185),'#ff8a4a',GLOW(.6)); m.torno([(.17,0),(.22,-.01),(.21,.03)],az,AZ,seg=22); exporta(m)
    m=Modelo('c_boia',.2,.5); m.eli((.21,.2,.21),(0,.17,0),listras('#a5352a','#cfc6ae',passo=.1),(.4,.2,0,.4),sub=3); m.torno([(0,.0),(.03,.0),(.05,-.06),(.07,-.09)],OURO,BRONZE,pos=(0,.5,0),seg=14); m.tubo([(-.08,.35,0),(-.06,.54,0),(.06,.54,0),(.08,.35,0)],.012,LAT,AZ,6); exporta(m)
def itens_():
    m=Modelo('badalo',.12,.45); m.torno([(0,.0),(.055,.01),(.075,.05),(.05,.09),(.022,.12),(.016,.34),(.03,.37),(0,.4)],az,AZ,seg=20); m.torno([(.024,-.02),(.036,0),(.024,.02)],OURO,BRONZE,pos=(0,.4,0),rot=(90,0,0),seg=16,fecha=False); m.eli((.078,.012,.078),(0,.05,0),'#49d9cf',GLOW(.5)); corda(m,[(0,.42,0),(.05,.5,.02),(.0,.58,.0),(-.05,.5,-.02),(0,.42,0)],.009); exporta(m)
    m=Modelo('cavilha',.12,.45); m.tubo([(0,-.2,0),(0,.16,0)],[.026,.03],'#59666a',ACO,8); m.torno([(.05,.0),(.075,.03),(.05,.06)],az,AZ,pos=(0,.2,0),rot=(90,0,0),seg=18,fecha=False); [m.box((.09,.03,.03),(.045,y,0),'#59666a',ACO,bev=.005) for y in(-.17,-.1)]; exporta(m)
    m=Modelo('croque',.15,.45); m.tubo([(0,-.62,0),(0,.0,0),(0,.95,0)],[.02,.021,.018],'#6b4c33',MAD,9); m.tubo([(0,.9,0),(0,1.12,0),(0,1.3,.0)],[.026,.022,.004],'#8fa3a8',ACO,8); m.tubo([(0,1.02,.01),(0,1.1,.12),(0,1.02,.2),(0,.92,.2),(0,.87,.16)],[.02,.019,.017,.013,.003],'#8fa3a8',ACO,7); [m.torno([(.024,-.015),(.03,0),(.024,.015)],OURO,BRONZE,pos=(0,y,0),seg=12) for y in(.88,.96,-.6)]; corda(m,[(.022*math.cos(t),-.12+t*.012,.022*math.sin(t)) for t in np.linspace(0,30,60)],.007); exporta(m)
    m=Modelo('isca',.1,.45); m.torno([(0,.02),(.05,0),(.07,-.04),(.03,-.05)],LAT,AZ,pos=(0,.16,0),seg=14); m.eli((.075,.1,.075),(0,.03,0),'#ffd070',GLOW(.45),sub=3); m.torno([(.07,-.09),(.085,-.07),(.05,-.05)],LAT,AZ,pos=(0,.03,0),seg=14); m.tubo([(0,.18,0),(.03,.24,0),(0,.29,0),(-.03,.24,0),(0,.18,0)],.006,LAT,AZ,5); exporta(m)
    m=Modelo('breu',.1,.45); m.torno([(0,0),(.1,0),(.12,.08),(.1,.2),(.085,.2),(.08,.16),(0,.16)],'#6b4c33',MAD,seg=14); m.torno([(0,.175),(.075,.17),(.084,.155)],'#0d0b0c',(.12,0,0,.1),seg=14); m.tubo([(.08,.18,0),(.105,.1,.01),(.11,.03,.01)],[.02,.016,.012],'#0d0b0c',(.12,0,0,.1),7); m.torno([(.115,.05),(.125,.06),(.121,.08)],'#4a5557',(.5,.9,0,.7),seg=16,fecha=False); exporta(m)
    m=Modelo('cabo',.1,.45); [corda(m,[(math.cos(t)*(.12+.012*k),.03+k*.035+.008*math.sin(t*3),math.sin(t)*(.12+.012*k)) for t in np.linspace(0,TAU,20)],.021,var('#a89468',.15)) for k in range(4)]; corda(m,[(.12,.12,0),(.02,.17,.06),(-.12,.14,.02)],.021); exporta(m)
    m=Modelo('coracao_m',.12,.45); m.funde([m.eli((.09,.12,.08),(.02,.0,0),'#2fb8a8',(.15,0,.2,.1),sub=3),m.eli((.07,.09,.07),(-.05,.05,.01),'#2fb8a8',(.15,0,.2,.1),sub=3)],.016,420,1); [m.tubo([(x,.08,0),(x*1.6,.15,.01),(x*1.4,.2,.0)],[.026,.022,.018],'#8f3a44',(.3,0,.05,.2),8) for x in(-.05,.03)]; [m.tubo([(-.08,.02,.05),(0,-.02,.09),(.08,-.06,.04)],.008,'#ffcf4a',GLOW(.8),5)]; exporta(m)
    m=Modelo('carta',.1,.3); m.box((.2,.004,.14),(0,.0,0),'#e8dcc0',PANO,bev=0); m.box((.19,.004,.13),(.01,.008,.01),'#efe6cf',PANO,rot=(0,8,0),bev=0); m.torno([(0,.012),(.022,.01),(.024,0)],'#a5352a',(.3,0,0,.1),pos=(.02,.01,.02),seg=12); exporta(m)
    m=Modelo('ombro_sino',.2,.5); m.funde([m.eli((.1,.05,.1),(0,.03,0),'#24453f',(.35,0,0,.5),(0,0,-20),sub=3),m.eli((.085,.04,.085),(.04,-.01,0),'#2f5a50',(.35,0,0,.5),(0,0,-30),sub=3)],.012,420,1); m.torno([(0,0),(.018,-.01),(.03,-.05),(.04,-.06)],OURO,BRONZE,pos=(.1,-.02,.03),seg=12); m.poli([(-.09,0),(-.04,.09),(.03,.1),(.09,0)],.012,'#a8752f',(.4,0,.05,.2),pos=(0,.05,0),rot=(0,90,0)); exporta(m)
def gota():
    for n in('aro_guia','gota_guia'): # aro de latao que Lia forjou; com a gota presa, desenha o chao em volta
        m=Modelo(n,.12,.45); m.torno([(.1,-.018),(.122,-.012),(.128,0),(.122,.012),(.1,.018),(.094,0)],OURO,BRONZE,rot=(90,0,0),seg=36,fecha=False); m.torno([(.02,-.012),(.03,0),(.02,.012)],OURO,BRONZE,pos=(0,.152,0),rot=(90,0,0),seg=16,fecha=False)
        for i in range(12): a=i/12*TAU; m.box((.007,.02 if i%3 else .034,.012),(math.sin(a)*.112,math.cos(a)*.112,.016),'#5b3a1e' if i%3 else '#49d9cf',BRONZE if i%3 else GLOW(.4),rot=(0,0,-math.degrees(a)),bev=0)
        for a in(.6,2.7,4.8): m.tubo([(math.sin(a)*.1,math.cos(a)*.1,0),(math.sin(a+.25)*.08,math.cos(a+.25)*.08,.012),(math.sin(a+.3)*.064,math.cos(a+.3)*.064,.006)],[.007,.006,.004],LAT,AZ,6)
        if n=='gota_guia': m.torno([(0,-.066),(.02,-.063),(.04,-.053),(.054,-.037),(.062,-.016),(.062,.004),(.054,.022),(.042,.038),(.027,.053),(.014,.067),(0,.084)],'#12707f',(.08,0,.07,0),seg=32); m.eli((.02,.026,.01),(-.022,.004,.052),'#dcf5f0',GLOW(.5)); m.tubo([(-.04,-.03,.045),(-.01,-.022,.06),(.02,-.034,.056),(.045,-.024,.04)],.004,'#dcf5f0',GLOW(.6),5)
        exporta(m)
def gentes():
    P0=gente
    for n,pele,cab,t,c2,b in(('zefa','#5e3a28','#2a2220','#7d3d2f','#3f4a3c',.2),('tome','#8a5b40','#8d8a84','#3a4a5e','#4a3a2c',0)):
        m=P0.Corpo(n,.18,.6); m.ossos=P0.OSS(); P0.corpo_base(m,dict(traje=t,traje2=t,calca=c2,bota='#33231a',manga=t,ante=t if n=='zefa' else pele,mt=(.88,0,0,.18),metal=0,det='#e9ddc2'),1.1 if n=='zefa' else 1.02,b,4500,vox=.015); P0.rosto(m,pele,cab,'#3a2412',.5); P0.maos(m,pele)
        if n=='zefa':
            a=[m.eli((.083,.07,.092),(0,1.692,-.02),cab,PANO,sub=3)]+[m.eli(R.uniform(.026,.036),(R.uniform(-.05,.05),1.80+R.uniform(-.03,.05),-.05+R.uniform(-.05,.04)),cab,PANO,sub=1) for _ in range(22)]; m.fx('cabeca',m.funde(a,.0095,1300,1,ang=55)); m.fx('cabeca',m.torno([(.086,1.70),(.093,1.725),(.088,1.755)],'#d9a441',PANO,seg=26,ell=1.1,esp=.01,pos=(0,0,-.018)))
            m.fx(('barriga','tronco','quadril','coE','coD'),m.torno([(.166,1.4),(.172,1.32),(.163,1.2),(.166,1.06),(.2,.8),(.215,.6)],'#8a7350',COURO,seg=26,ell=.95,esp=.012,ond=.02)); m.fx('quadril',m.torno([(.165,1.05),(.172,1.065),(.165,1.09)],'#33231a',COURO,seg=24,ell=.82),m.box((.05,.16,.03),(.16,.96,.05),'#59666a',ACO,bev=.008),m.box((.03,.2,.03),(-.165,.95,.04),'#6b4c33',MAD,bev=.008))
        else:
            a=[m.eli((.082,.05,.09),(0,1.70,-.026),cab,PANO,sub=3)]+[m.eli(R.uniform(.014,.024),(s*.07,1.66+R.uniform(-.05,.03),R.uniform(-.08,.01)),cab,PANO,sub=1) for s in(-1,1) for _ in range(10)]; m.fx('cabeca',m.funde(a,.0095,900,1,ang=55)); b2=[m.eli((.05,.034,.03),(0,1.555,.072),cab,PANO),m.eli((.04,.012,.014),(0,1.592,.1),cab,PANO)]; m.fx('cabeca',m.funde(b2,.009,380,1)); m.fx('cabeca',m.torno([(0,1.8),(.06,1.795),(.09,1.76),(.097,1.715),(.092,1.70)],'#5b2f2a',PANO,seg=22,pos=(0,0,-.012)))
            m.fx(('quadril','coE','coD','tronco','barriga'),m.torno([(.17,1.38),(.158,1.2),(.168,1.05),(.2,.85),(.225,.6)],'#2f3d4d',PANO,seg=30,ell=.8,ond=.04,esp=.012)); m.fx(('tronco','pescoco'),m.torno([(.075,1.43),(.1,1.445),(.09,1.49)],'#a5452f',PANO,seg=20,esp=.014)); m.fx('quadril',m.torno([(.17,1.04),(.178,1.055),(.17,1.075)],'#33231a',COURO,seg=24,ell=.82)); m.fx('tronco',m.torno([(0,0),(.012,-.01),(.022,-.05),(.028,-.055)],OURO,BRONZE,pos=(.07,1.3,.125),seg=12))
        P0.ajusta(m); exporta(m)
def tudo(): nau(); pecas(); lugares_(); criaturas(); itens_(); gentes(); gota()
if __name__=='__main__':
    import sys
