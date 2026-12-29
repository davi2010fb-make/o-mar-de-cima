"""Vila da Quilha, segunda leva: pórtico, barco Teimosa, cadeira do avesso, lapa-do-avesso e quatro moradores.
Mesmas regras de vila.py: Y para cima, frente = +Z, chão em y=0."""
from lib import *
import gente
from vigilia import corda, lamp, cracas, var, az, AZ, OURO, ESC, LAT, VERD
from vila import velho, tab, no, costela, bote, simbolo, pano, peixe, osso, OSSO, MD, MC, VERM, TURQ, LONA
def portico(): # quilha de navio sobre quatro costelas de baleia: porta da vila, e chão para quem anda do avesso
    m=Modelo('v_portico',2.4,.6); Y=5.2
    for i in range(6): tab(m,(13.0-.5*(i in(0,5)),.09,.52),(R.uniform(-.1,.1),Y+.045,-1.33+i*.532),[MD,'#6b5a48','#75553a','#5f6f68','#6b4c33',MD][i],k=.12)
    bm=bmesh.new(); g=[] # costado: sobe pelos lados como casco, com a proa virada para leste
    for s in(-1,1): m.tubo([(-6.4,Y+.18,s*1.62),(-3,Y+.10,s*1.7),(0,Y+.08,s*1.72),(3,Y+.12,s*1.68),(6.1,Y+.32,s*1.45),(7.5,Y+1.15,s*.5),(8.0,Y+2.0,0)],[.13,.14,.14,.14,.13,.11,.08],velho(ESC),MAD,6)
    m.tubo([(6.0,Y+.1,0),(7.3,Y+.7,0),(8.0,Y+1.9,0),(7.9,Y+2.9,0),(7.4,Y+3.3,0),(7.1,Y+3.0,0)],[.17,.17,.14,.1,.07,.05],velho(ESC),MAD,7)
    for x in(-4.5,-1.5,1.5,4.5): m.tubo([(x,Y+.16,-1.66),(x,Y+.24,0),(x,Y+.16,1.66)],.08,velho(ESC),MAD,5)
    for sx in(-1,1):
        for z in(-1.15,1.15):
            m.tubo([(sx*6.7,-.5,z*1.25),(sx*6.95,1.3,z*1.2),(sx*6.7,3.0,z*1.1),(sx*5.9,4.5,z),(sx*4.9,5.35,z*.95)],[.24,.23,.19,.15,.07],osso,OSSO,8); no(m,(sx*5.75,4.72,z),.2,3,(0,0,0)); m.funde([m.eli((.42,.3,.42),(sx*6.75,.02,z*1.25),lambda P,N:lin('#6f7871')*(.8+.3*N[:,1:2]),PEDRA,am=.14,fr=3,sub=2)],.12,90,0,ang=40); m.c('c',sx*6.8,z*1.2,.32,-1,4.4)
        cracas(m,(sx*6.8,.25,1.5),.2,5)
    simbolo(m,(0,Y+.62,0),.5,1.86,'#e3d6b8'); [tab(m,(1.5,.26,.05),(0,Y+.34+i*.28,1.8),c,(0,0,R.uniform(-1,1)),.1) for i,c in enumerate(('#5f7a74',VERM,'#5f7a74'))]
    for x in(-3.1,3.1): m.tubo([(x,Y+.1,1.75),(x,Y-.05,2.0),(x,Y-.3,2.02)],.018,LAT,AZ,4); lamp(m,(x,Y-.5,2.02),1.7)
    corda(m,[(-5.6,4.7,1.5),(-3,4.35,1.75),(0,4.75,1.8),(3,4.35,1.75),(5.6,4.7,1.5)],.018)
    for i in range(9): x=-4.8+i*1.2; y=4.72-.36*abs(math.sin((x+.0)*math.pi/6)); pano(m,lambda u,v,x=x,y=y:Vector((x-.17+.34*u*(1-v)+.17*v,y-.34*v,1.74+.05*math.sin(v*3+x))),2,2,[VERM,LONA,TURQ][i%3],.01)
    m.eli((.5,.1,.3),(-4.2,Y+.2,.6),'#55704a',(.8,0,0,.5),am=.25,fr=6); m.c('b',0,0,6.4,1.62,0,Y,Y+.3); exporta(m)
def prancha(): # passarela leve (a de vila.py perde tábuas quando simplificada): 4 m em Z, encaixa uma na outra
    m=Modelo('v_prancha',.4,.6)
    for x in(-.58,.58): m.box((.12,.12,4.0),(x,.05,0),velho(ESC),MAD,bev=0)
    for i in range(15): m.box((1.5+R.uniform(-.14,.14),.05,.222),(R.uniform(-.05,.05),.135,-1.86+i*.266),velho(R.choice([MD,'#8a6a48','#75553a','#6b6a5a','#5f7a74']),.16),MAD,rot=(R.uniform(-1.4,1.4),R.uniform(-2.6,2.6),R.uniform(-1,1)),bev=0)
    for x,z in((-.72,-1.5),(.72,-.2),(-.7,1.3)): m.tubo([(x,-.4,z),(x+.02,.36,z)],[.06,.045],velho('#5d4433'),MAD,5)
    m.c('b',0,0,.76,2.0,0,-1,.16); exporta(m)
def teimosa(): # barco que voltou a boiar: convés plano em y=.62, mastro curto com lampião
    m=Modelo('v_teimosa',.8,.6); bote(m,(0,0,0),(0,0,0),2.7,1.15,.85,'#3f6a66',4)
    for i in range(7): z=-1.8+i*.6; w=1.0*max(.2,1-abs(z/2.7)**2.6); tab(m,(w*2,.05,.56),(0,.6,z),[MD,'#8a6a48','#75553a'][i%3],k=.14)
    m.tubo([(0,.1,-.9),(.03,1.7,-.92),(-.02,3.1,-.9)],[.085,.075,.05],velho('#6b4c33'),MAD,7); m.tubo([(-.02,2.85,-.9),(.0,2.9,.4),(0,2.78,1.5)],[.05,.045,.03],velho(ESC),MAD,6); no(m,(0,2.84,-.88),.075,3); lamp(m,(0,2.45,1.45),1.8,'#ffc27a'); m.tubo([(0,2.78,1.45),(0,2.62,1.45)],.01,LAT,AZ,4)
    pano(m,lambda u,v:Vector((.06+.9*u*(1-.5*v),2.98-.42*v-.08*u,-.9+.12*math.sin(u*5))),5,3,VERM); simbolo(m,(0,.55,0),.2,2.72)
    m.torno([(0,.62),(.2,.62),(.25,.84),(.22,.84),(.19,.68)],listras('#a88a58','#7d6238',passo=.04),PALHA,pos=(.5,0,.9),seg=11,fecha=False); [m.eli(.075,(.5+math.cos(a)*.09,.79,.9+math.sin(a)*.09),'#c96a2a',(.5,0,0,.2),sub=1) for a in(0,2,4)]
    exporta(m)
    m=Modelo('v_argola',.25,.5); m.torno([(.2,-.035),(.25,0),(.2,.035),(.17,0)],OURO,BRONZE,rot=(90,0,0),seg=18,fecha=False); [m.torno([(.05,-.02),(.066,0),(.05,.02)],var('#a89468',.12),PALHA,pos=(0,.24+k*.035,0),seg=7) for k in range(4)]; m.eli((.07,.09,.07),(0,-.32,0),'#4f8f86',(.12,.1,0,.05),sub=1); m.tubo([(0,-.2,0),(0,-.26,0)],.012,'#a89468',PALHA,4); exporta(m)
    m=Modelo('v_estaca',.3,.55); m.tubo([(.05,-.45,0),(0,.3,0),(-.04,.72,.02)],[.1,.095,.085],velho('#5d4433'),MAD,8); m.torno([(.1,-.03),(.12,0),(.09,.04)],az,AZ,pos=(-.035,.66,.02),seg=10); [m.torno([(.1,-.02),(.125,0),(.1,.02)],var('#a89468',.12),PALHA,pos=(0,.32+k*.045,0),seg=8) for k in range(3)]; exporta(m)
def avesso(): # um chão de quem mora no teto: no jogo entra de cabeça para baixo, preso à terra por um fio
    m=Modelo('v_cadeira',.9,.6)
    for i in range(7): tab(m,(.44,.08,3.4-.5*(i in(0,6))),(-1.38+i*.46,-.04,R.uniform(-.08,.08)),R.choice([MD,'#8a6a48','#6b6a5a','#5f7a74']),(0,R.uniform(-1.5,1.5),0),.14)
    for z in(-1.0,1.0): m.tubo([(-1.65,-.12,z),(1.65,-.12,z)],.07,velho(ESC),MAD,6)
    for x in(-.24,.24): m.tubo([(x,0,-.2),(x,.46,-.22),(x*1.02,1.08,-.32)],[.032,.03,.022],velho('#6b4c33'),MAD,6); m.tubo([(x,0,.24),(x,.46,.22)],[.032,.03],velho('#6b4c33'),MAD,6)
    tab(m,(.56,.05,.52),(0,.47,0),'#8a6a48'); [tab(m,(.5,.09,.028),(0,.72+i*.17,-.28-.03*i),MD,(-7,0,0)) for i in range(3)]; pano(m,lambda u,v:Vector((-.27+.54*u,.51-.0*v,.24-.46*v)),3,3,'#3f5f8f',.03); pano(m,lambda u,v:Vector((-.26+.52*u,1.0-.34*v+.03*math.sin(u*9),-.24+.02*v)),4,3,'#c9b894',.012)
    m.torno([(0,0),(.2,0),(.27,.16),(.24,.17),(.18,.04)],listras('#a88a58','#7d6238',passo=.035),PALHA,pos=(.72,0,.3),seg=13,fecha=False); [novelo(m,(.72+math.cos(a)*.1,.15,.3+math.sin(a)*.1),.095,c) for a,c in((0,'#3f6fae'),(2.1,'#dfe9e6'),(4.2,'#3f6fae'))]
    m.torno([(.11,.0),(.125,.05),(.1,.12),(.03,.155),(0,.16)],lambda P,N:lin('#3f6fae')*(.72+.35*(np.sin(P[:,1:2]*160)*.5+.5)),PANO,pos=(0,.52,.04),seg=16,ell=.95) # gorro pela metade
    for s in(-1,1): m.tubo([(s*.2,.6,.12),(-s*.06,.66,.02)],.006,'#e3d6b8',OSSO,4); 
    m.torno([(0,0),(.05,.005),(.085,.04),(.08,.045)],listras('#d8bfa4','#b58f7a',passo=.012),(.35,0,0,.2),pos=(-.75,.0,.2),seg=9,ond=.06,nond=4); m.tubo([(-.75,.02,.2),(-.75,.13,.2)],.024,'#e9ddc2',(.5,0,.1,0),6); m.eli((.018,.04,.018),(-.75,.17,.2),'#ffc27a',GLOW(.8),sub=1)
    m.c('b',0,0,1.6,1.65,0,-.12,.0); exporta(m)
    m=Modelo('v_vassoura',.4,.5); m.tubo([(0,.62,0),(0,-.75,0)],[.016,.018],velho('#9a7a56'),MAD,6); m.torno([(.02,-.66),(.045,-.72),(.13,-1.05),(.12,-1.08)],listras('#8a7a4a','#6b5a34','#a08c56',passo=.018),PALHA,seg=11,ell=.42,ang=25); [m.torno([(.04,-.02),(.055,0),(.04,.02)],'#a8483a',PALHA,pos=(0,-.74-.06*k,0),seg=9,ell=.55) for k in range(2)]; exporta(m)
def novelo(m,p,r,c):
    m.eli((r*.93,)*3,p,var(c,.1),PANO,sub=2)
    for k in range(5): q=Euler((R.uniform(0,3),R.uniform(0,6),R.uniform(0,3))).to_matrix(); m.tubo([Vector(p)+q@Vector((math.cos(t)*r,.18*r*math.sin(t*2+k),math.sin(t)*r)) for t in np.linspace(0,TAU,13)],r*.1,var(c,.14),PALHA,4,False)
def itens2():
    m=Modelo('v_relogio',.12,.45); m.torno([(0,-.03),(.11,-.03),(.125,-.01),(.125,.02),(.1,.03),(.1,.018),(0,.018)],az,AZ,rot=(90,0,0),seg=24); m.torno([(0,.0),(.098,.0),(.098,.004),(0,.004)],'#e3d6b8',(.6,0,0,.1),pos=(0,0,.02),rot=(90,0,0),seg=24)
    for i in range(12): a=i/12*TAU; m.box((.006,.018 if i%3 else .026,.004),(math.sin(a)*.082,math.cos(a)*.082,.027),'#3a2a20',MAD,rot=(0,0,-math.degrees(a)),bev=0)
    for a,l,w in((TAU*(6+10/60)/12,.045,.009),(TAU*10/60,.072,.006)): m.box((w,l,.004),(math.sin(a)*l*.5,math.cos(a)*l*.5,.031),'#8f2a22',ACO,rot=(0,0,-math.degrees(a)),bev=0) # seis e dez
    m.torno([(.02,-.012),(.03,0),(.02,.012)],OURO,BRONZE,pos=(0,.15,0),rot=(90,0,0),seg=12,fecha=False); cracas(m,(-.09,-.07,.02),.03,4); m.tubo([(-.06,.05,.034),(.0,.015,.034),(.02,-.05,.034)],.002,'#9ab0b0',ACO,3); exporta(m)
    m=Modelo('v_novelo',.12,.45); novelo(m,(0,0,0),.1,'#3f6fae'); m.tubo([(.05,-.08,.03),(.12,-.13,.05),(.1,-.2,.02),(.16,-.25,.03)],.008,'#3f6fae',PALHA,4); [m.tubo([(-s*.13,.13,.02*s),(s*.1,-.1,.03*s)],.007,'#e3d6b8',OSSO,5) for s in(-1,1)]; exporta(m)
    m=Modelo('v_cofre',.5,.6) # arca de latão que passou quinze anos no mar de cima
    m.box((1.0,.6,.66),(0,.32,0),velho('#4f6a68'),MAD,bev=.05); [m.box((.09,.66,.72),(x,.33,0),az,AZ,bev=.02) for x in(-.38,.38)]; m.box((1.04,.07,.7),(0,.5,0),az,AZ,bev=.02); m.box((.18,.2,.05),(0,.47,.35),OURO,BRONZE,bev=.02); cracas(m,(.3,.6,.2),.25,9); cracas(m,(-.3,.3,.34),.2,6)
    for i in range(5): x=-.4+i*.2; m.tubo([(x,.62,.3),(x+.03,.3,.38),(x-.03,.02,.4)],[.02,.028,.006],'#4f7a4a',(.6,0,0,.3),4)
    exporta(m)
    m=Modelo('v_laco',.5,.5) # nó de rede em volta da medusa
    for k in range(6): q=Euler((k*.52,k*1.3,0)).to_matrix(); corda(m,[q@Vector((math.cos(t)*.62,math.sin(t*3+k)*.06,math.sin(t)*.62)) for t in np.linspace(0,TAU,13)],.02,var('#a89468',.2))
    m.eli((.09,.1,.09),(.5,-.3,.2),'#4f8f86',(.12,.1,0,.05),sub=1); m.eli((.08,.09,.08),(-.42,.36,.3),'#6aa59a',(.12,.1,0,.05),sub=1); exporta(m)
def lapa(): # Lapa-do-avesso: cone de pedra por cima, carne mole e clara por baixo. Virada, não se desvira sozinha
    m=Modelo('lapa',.7,.65); m.p('casca',(0,.35,0)); n=20
    def cor(P,N): a=np.arctan2(P[:,0:1],P[:,2:3]); r=np.sin(a*10)*.5+.5; h=np.clip(P[:,1:2],0,1.3); b=lin('#6f6a5c')*(1-r)+lin('#b8a88a')*r; f=(np.floor(h*7+.5*np.sin(a*3))%2); return b*(.62+.3*f)*(.6+.45*h/1.1)+np.array([.02,.05,.045])*(h<.35)
    m.torno([(.98,.2),(1.02,.27),(.9,.42),(.7,.66),(.46,.94),(.22,1.17),(.07,1.27),(0,1.28)],cor,PEDRA,seg=n*2,ond=.075,nond=n//2,ang=28); m.torno([(.97,.21),(.82,.27),(.4,.36),(0,.38)],'#3a2f2c',(.7,0,0,.3),seg=20,fecha=False)
    cracas(m,(.4,.8,.35),.22,8); cracas(m,(-.5,.6,-.3),.2,7); m.eli((.18,.1,.16),(-.1,1.13,-.28),'#4f7a4a',(.8,0,0,.5),am=.3,fr=8,sub=2); [m.tubo([(.28+i*.06,.98,-.3),(.36+i*.1,1.2,-.36),(.32+i*.14,1.38,-.3)],[.03,.022,.005],'#c4532f',(.5,0,.04,.4),5) for i in(-1,0,1)]
    m.p('mole',(0,.3,0)); ca=lambda P,N:lin('#e08a5c')*(.7+.4*np.clip(P[:,1:2]*2.4,0,1)); m.funde([m.eli((.74,.15,.74),(0,.2,0),ca,(.25,0,.06,.15),sub=3),m.eli((.5,.13,.5),(0,.09,0),ca,(.25,0,.1,.15),sub=3)],.06,700,1); [m.torno([(.05,-.03),(.09,0),(.05,.02)],'#ffd9a8',(.2,0,.35,.1),pos=(math.cos(a)*r,.0,math.sin(a)*r),seg=8) for r,k in((.18,4),(.37,8)) for a in(i/k*TAU+r for i in range(k))]
    for x in(-1,1): m.p('o'+('E' if x>0 else 'D'),(x*.26,.24,.78),'mole'); m.tubo([(x*.26,.24,.74),(x*.32,.34,1.0),(x*.33,.52,1.08)],[.06,.045,.04],'#c86a48',(.3,0,0,.1),6); m.eli(.085,(x*.33,.57,1.09),'#ffd23a',GLOW(.75)); m.eli((.018,.06,.03),(x*.335,.575,1.165),'#140a08',OLHO)
    for i in range(3):
        for L,x in(('E',1),('D',-1)): a=[.55,1.45,2.35][i]*x; c,s=math.sin(a),math.cos(a); m.p('p%d%s'%(i,L),(c*.66,.24,s*.66),'mole'); m.tubo([(c*.6,.24,s*.6),(c*.98,.36,s*.98),(c*1.2,.2,s*1.2),(c*1.27,.0,s*1.27)],[.085,.08,.055,.014],'#a5553c',(.4,0,0,.3),6)
    exporta(m)
def vizinhos():
    P0=gente; D=dict(bota='#33231a',mt=(.88,0,0,.18),metal=0,det='#e9ddc2')
    for n,pele,cab,t,c2,larg,b in(('quirino','#754a33','#c4beb2','#7d8a78','#4a3f33',1.0,0),('dita','#b98463','#8d8580','#8f5a4a','#4f5a5f',1.14,.35),('nilo','#7a4c33','#1f130d','#c9b894','#3f6f6a',.92,0),('mirta','#96694c','#cfc9bd','#2f3a4d','#2a2a30',1.02,.2)):
        m=P0.Corpo(n,.18,.6); m.ossos=P0.OSS(); P0.corpo_base(m,dict(D,traje=t,traje2=t,calca=c2,manga=pele if n in('nilo','dita') else t,ante=pele),larg,b,3400,vox=.017); P0.rosto(m,pele,cab,'#3a2412',.5); P0.maos(m,pele)
        fx=lambda j,*q:m.fx(j,*q); F=lambda a,t=1100,v=.0105:m.funde(a,v,t,1,ang=55); cint=lambda c='#33231a':fx('quadril',m.torno([(.158,1.03),(.168,1.045),(.158,1.07)],c,COURO,seg=20,ell=.82))
        if n=='quirino':
            fx('cabeca',F([m.eli((.08,.05,.088),(0,1.69,-.03),cab,PANO,sub=3)]+[m.eli(R.uniform(.014,.024),(s*.072,1.65+R.uniform(-.05,.03),R.uniform(-.08,.01)),cab,PANO,sub=1) for s in(-1,1) for _ in range(9)],700)); fx('cabeca',F([m.eli((.05,.034,.03),(0,1.546,.07),cab,PANO),m.eli((.036,.009,.012),(0,1.592,.1),cab,PANO)],320,.009))
            fx('cabeca',m.torno([(0,1.83),(.055,1.825),(.09,1.775),(.1,1.725),(.27,1.685),(.275,1.692),(.1,1.742)],listras('#c9a868','#a8864a',passo=.012),PALHA,seg=26,ang=30),m.torno([(.1,1.725),(.105,1.738),(.098,1.755)],VERM,PANO,seg=20))
            fx(('tronco','barriga','quadril'),m.torno([(.168,1.38),(.176,1.24),(.172,1.1),(.186,.94)],lambda P,N:lin('#8a5a34')*(.75+.35*(np.sin(P[:,1:2]*150)*np.sin(np.arctan2(P[:,0:1],P[:,2:3])*30)>0)),PALHA,seg=26,ell=.84,esp=.012)); cint(); fx('quadril',m.box((.09,.11,.05),(.16,.97,.06),'#6b4c33',COURO,bev=.015),m.eli((.035,.045,.035),(-.165,.95,.07),'#4f8f86',(.12,.1,0,.05),sub=1))
        if n=='dita':
            fx('cabeca',F([m.eli((.09,.078,.1),(0,1.70,-.025),VERM,PANO,sub=3),m.eli((.045,.05,.045),(0,1.66,-.12),VERM,PANO,sub=2)],700)); fx('cabeca',m.tubo([(-.075,1.7,.045),(0,1.735,.075),(.075,1.7,.045)],.016,cab,PANO,6),m.eli((.05,.02,.02),(0,1.63,-.15),VERM,PANO,(20,0,30),sub=1)); 
            fx(('barriga','tronco','quadril','coE','coD'),m.torno([(.178,1.36),(.182,1.24),(.176,1.06),(.225,.8),(.25,.56)],lambda P,N:lin('#c9b894')*(.86+.12*np.sin(np.arctan2(P[:,0:1],P[:,2:3])*13)),PANO,seg=26,ell=.95,esp=.012,ond=.02)); cint('#a8483a'); fx('quadril',m.box((.13,.12,.03),(.09,.82,.2),'#a89468',PANO,bev=.01))
            fx(('tronco','pescoco'),m.torno([(.08,1.44),(.1,1.455),(.078,1.485)],'#5f7a74',PANO,seg=18,esp=.012))
        if n=='nilo':
            fx('cabeca',F([m.eli((.088,.08,.096),(0,1.70,-.02),cab,PANO,sub=3)]+[m.eli(R.uniform(.022,.036),(R.uniform(-.09,.09),1.745+R.uniform(-.05,.045),R.uniform(-.1,.06)),cab,PANO,sub=1) for _ in range(40)],1200)); fx(('tronco','pescoco'),m.torno([(.076,1.43),(.108,1.45),(.09,1.49),(.075,1.5)],TURQ,PANO,seg=18,esp=.014)); fx('tronco',m.tubo([(.05,1.45,.09),(.07,1.33,.14),(.05,1.2,.135)],[.03,.034,.02],TURQ,PANO,6)); fx(('quadril','coE','coD'),m.torno([(.156,1.06),(.175,.98),(.19,.9)],'#c9b894',PANO,seg=22,ell=.8,ond=.04,esp=.01)); cint('#a89468'); fx('tronco',m.tubo([(-.06,1.45,.08),(0,1.3,.135),(.06,1.45,.08)],.005,'#6b4c33',COURO,4),m.eli((.02,.026,.012),(0,1.29,.142),'#e3d6b8',OSSO,sub=2))
        if n=='mirta':
            fx('cabeca',F([m.eli((.083,.06,.092),(0,1.70,-.025),cab,PANO,sub=3)]+[m.eli(R.uniform(.014,.022),(R.uniform(-.08,.08),1.69+R.uniform(-.03,.045),R.uniform(-.09,.04)),cab,PANO,sub=1) for _ in range(26)],800)); fx('cabeca',m.torno([(0,1.795),(.06,1.79),(.092,1.76),(.098,1.715),(.092,1.7)],'#3f4f4c',PANO,seg=22,pos=(0,0,-.012)),m.box((.15,.012,.07),(0,1.712,.1),'#2a3432',COURO,rot=(8,0,0),bev=.005))
            fx(('quadril','coE','coD','tronco','barriga'),m.torno([(.176,1.4),(.166,1.22),(.174,1.05),(.21,.82),(.25,.45)],'#2f3a4d',PANO,seg=30,ell=.84,ond=.04,esp=.014)); fx(('tronco','pescoco'),m.torno([(.085,1.42),(.125,1.45),(.115,1.52),(.09,1.53)],'#2f3a4d',PANO,seg=18,esp=.014)); cint(); fx('quadril',m.tubo([(-.17,1.02,.05),(-.18,.82,.06)],[.026,.032],LAT,AZ,8),m.torno([(.034,-.012),(.04,0),(.034,.012)],OURO,BRONZE,pos=(-.18,.83,.06),seg=10)); fx('tronco',m.tubo([(-.07,1.44,.08),(0,1.27,.15),(.07,1.44,.08)],.005,'#a89468',PALHA,4),m.tubo([(0,1.265,.155),(.03,1.245,.16)],[.013,.01],OURO,BRONZE,6))
        P0.ajusta(m); exporta(m)
def tudo(): portico(); prancha(); teimosa(); avesso(); itens2(); lapa(); vizinhos()
