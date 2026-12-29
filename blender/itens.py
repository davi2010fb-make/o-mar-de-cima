"""Itens da bolsa: armas, frascos, materiais, adornos e chaves. Cada um é um modelo próprio, inspecionável."""
from lib import *
VIDRO=(.08,0,.0,0); OURO='#d8a24a'; LAT='#b98a3e'
C=lambda a,r=1,y=0:(math.cos(a)*r,y,math.sin(a)*r)
def volta(m,r,y,e,cor,mat=PANO,n=3,seg=5): m.tubo([(math.cos(a)*r,y+i*e*1.7/24,math.sin(a)*r) for i,a in((i,i/24*TAU) for i in range(24*n+1))],e,cor,mat,seg)
def cristal(m,p,d,h,r,cor,mat,seg=6):
    d=Vector(d).normalized(); q=Vector((0,1,0)).rotation_difference(d).to_euler(); g=[math.degrees(x) for x in q]
    m.torno([(r*.8,0),(r,h*.18),(r*.82,h*.72),(0,h)],cor,mat,pos=p,rot=g,seg=seg,ang=10)
def guarda(m,y=.05,cor=OURO): m.torno([(.02,y+.025),(.05,y+.01),(.056,y-.005),(.03,y-.02)],cor,BRONZE,seg=18,ell=1.4)
def cabo(m,cor='#5a2318',n=4,an=OURO): m.tubo([(0,.04,0),(0,-.06,-.004),(0,-.15,.006)],[.0165,.0175,.0155],cor,COURO,10); [m.torno([(.0175,-.004),(.0205,0),(.0175,.004)],an,BRONZE,pos=(0,-.02-i*.035,-.003),seg=12) for i in range(n)]
def folha(m,n,y0,h,w,curva,cor,mat,esp=.0065,costa=1.0):
    bm=bmesh.new(); an=[]
    for i in range(n):
        t=i/(n-1); y=y0+t*h; a,b=w(t); z=curva(t); an.append([bm.verts.new(p) for p in((0,y,z+a),(esp,y,z-b*.25),(esp*.75*costa,y,z-b),(-esp*.75*costa,y,z-b),(-esp,y,z-b*.25))])
    for A,B in zip(an,an[1:]): [bm.faces.new([A[k],B[k],B[(k+1)%5],A[(k+1)%5]]) for k in range(5)]
    bm.faces.new(an[0]); bm.faces.new(an[-1]); m.add(finaliza(bm,cor,mat,28))
def tudo():
    # --- armas ---
    m=Modelo('cutelo',.1,.45); ferr=lambda P,N:lin('#39464b')+(lin('#8a5a36')-lin('#39464b'))*np.clip(np.sin(P[:,1:2]*31+P[:,2:3]*47)*np.sin(P[:,1:2]*17)-.35,0,1)
    folha(m,14,.07,.76,lambda t:(.045+.035*t+(.02*math.sin(t*3) if t<.86 else -.08*(t-.86)/.14),.04-.012*t),lambda t:.10*t*t,ferr,(.42,.9,0,.6),.0095,1.3)
    m.tubo([(0,.1+i*.075,.052+.028*i/9+.1*((i*.075+.03)/.76)**2+.014*math.sin(i/9*3)) for i in range(9)],.0032,'#e8f2f0',(.2,1,0,.1),4)
    [m.torno([(.012,-.011),(.012,.011)],LAT,BRONZE,pos=(0,.2+i*.16,.002+.1*((.13+i*.16)/.76)**2),rot=(0,0,90),seg=10) for i in range(3)]
    m.tubo([(0,.06,.09),(0,.05,0),(0,.075,-.075)],[.011,.015,.008],LAT,BRONZE,8); m.tubo([(0,.05,.085),(0,-.05,.105),(0,-.15,.05),(0,-.175,.0)],[.010,.009,.009,.007],LAT,BRONZE,8); cabo(m,'#22343a',5,LAT); m.torno([(.0,-.205),(.02,-.195),(.024,-.18),(.012,-.165)],LAT,BRONZE,seg=12); exporta(m)
    m=Modelo('coralina',.08,.45); cc=grad('#a92340','#ff9a78',.05,.85); g=lambda t:.16*t*t-.02*math.sin(t*6)
    folha(m,16,.05,.80,lambda t:(.026*(1-t**3)+.004,.02*(1-t**2)+.003),g,cc,(.45,0,.05,.5),.011,1.6)
    for i in range(9):
        t=.12+i*.085; y=.05+t*.8; s=1 if i%2 else -1; z=g(t); L=.095*(1-t*.55); m.tubo([(s*.006,y,z-.012),(s*.02,y+L*.45,z-.012-L*.42),(s*.014,y+L*1.05,z-.012-L*.5)],[.0085*(1-t*.5),.0065*(1-t*.5),.0024],cc,(.5,0,.05,.5),6)
    [m.eli(.006,(R.uniform(-.008,.008),.1+R.random()*.62,g(.4)*R.random()-.005),'#ffe2cc',(.4,0,.12,0),sub=1) for _ in range(14)]
    m.eli((.03,.026,.036),(0,.045,0),'#8c1c36',(.5,0,0,.5),am=.15,fr=30); m.tubo([(0,.04,0),(0,-.06,-.004),(0,-.16,.01)],[.017,.016,.014],'#6b1730',(.6,0,0,.4),10); volta(m,.0185,-.13,.0042,'#e7d8b4',n=9); m.tubo([(.0,-.15,.01),(.012,-.2,.03),(.004,-.26,.028)],[.004,.0035,.002],'#e7d8b4',PANO,5); exporta(m)
    m=Modelo('espinho',.08,.4); sal=grad('#7fb4bd','#f6fffd',.05,1.2); SAL=(.16,0,.05,.12)
    m.torno([(.022,.05),(.034,.2),(.024,.75),(.0,1.24)],sal,SAL,seg=6,ang=10,ell=.62)
    for i,(y,a,h,r) in enumerate(((.1,.3,.24,.014),(.13,2.5,.2,.012),(.2,4.4,.26,.013),(.33,1.3,.2,.010),(.45,3.5,.22,.010),(.62,5.4,.18,.008))): cristal(m,(math.cos(a)*.016,y,math.sin(a)*.012),(math.cos(a)*.34,1,math.sin(a)*.34),h,r,sal,SAL)
    m.torno([(.024,.03),(.04,.045),(.044,.07),(.03,.1)],'#c8d2cf',ACO,seg=12); [m.poli([(0,0),(.045,.05),(.012,.075)],.009,'#c8d2cf',ACO,pos=C(a,.028,.03),rot=(0,-math.degrees(a),0),bev=.002) for a in(0,math.pi)]
    m.tubo([(0,.04,0),(0,-.2,0)],[.0165,.0155],'#3d4b50',COURO,10); volta(m,.0178,-.17,.0038,'#d9dfd6',n=12); m.eli((.02,.026,.02),(0,-.22,0),'#eafffb',SAL,sub=1); exporta(m)
    # --- frascos e provisões (centro na origem, uns 30 cm) ---
    def garrafa(n,vidro,g,rolha=1,perf=None):
        m=Modelo(n,.1,.4); m.torno(perf or [(.0,-.15),(.075,-.148),(.088,-.12),(.09,.0),(.075,.05),(.034,.085),(.03,.13),(.037,.135),(.037,.148),(.026,.15)],vidro,(.1,0,g,.0),seg=22,ang=50)
        if rolha: m.torno([(.026,.14),(.028,.185),(.022,.192),(0,.192)],'#b98a5a',(.9,0,0,.8),seg=12)
        return m
    m=garrafa('soro',grad('#a8481a','#ffce7a',-.14,.09),.14); volta(m,.036,.088,.006,'#e2d3a8',n=3); m.tubo([(.036,.095,.01),(.06,.06,.05),(.066,.01,.066)],[.004,.004,.003],'#e2d3a8',PANO,5); m.poli([(-.03,-.022),(.03,-.022),(.03,.016),(0,.03),(-.03,.016)],.004,'#f1e6c9',PANO,pos=(.066,-.01,.07),rot=(8,42,6),bev=.001); m.tubo([(math.cos(a)*.091,-.07+.012*math.sin(a*4),math.sin(a)*.091) for a in(i/40*TAU for i in range(41))],.003,'#ffe3a0',GLOW(.3),5); exporta(m)
    m=Modelo('pressao',.1,.45); m.torno([(.05,-.1),(.056,-.06),(.056,.06),(.05,.1)],grad('#0c6d74','#7dfff0',-.1,.1),(.08,0,.4,0),seg=20,ang=60); [m.torno([(.0,s*.155),(.03,s*.15),(.05,s*.13),(.064,s*.105),(.066,s*.085),(.056,s*.08)],LAT,BRONZE,seg=20) for s in(1,-1)]; [m.tubo([C(a,.063,-.1),C(a,.066,0),C(a,.063,.1)],.0055,OURO,BRONZE,6) for a in(i/5*TAU for i in range(5))]; m.tubo([(0,.15,0),(0,.19,0),(.05,.205,0)],[.012,.012,.009],OURO,BRONZE,8); m.torno([(.0,-.004),(.03,-.004),(.03,.004),(0,.004)],'#c9402c',(.4,.2,0,.2),pos=(0,.212,0),seg=6); m.torno([(.017,0),(.019,.012),(.0,.012)],'#e9f2ec',(.2,0,0,0),pos=(.0,.02,.058),rot=(90,0,0),seg=14); m.torno([(.022,0),(.024,.007),(.018,.009)],OURO,BRONZE,pos=(.0,.02,.056),rot=(90,0,0),seg=14,fecha=False); exporta(m)
    m=Modelo('folego',.1,.45); m.eli((.115,.125,.1),(0,-.02,0),grad('#c98d6d','#ffe4c4',-.14,.1),(.35,0,.03,.3),am=.05,fr=9,sub=4); [m.tubo([(math.sin(b)*math.cos(a)*.118,-.02-math.cos(b)*.128,math.sin(b)*math.sin(a)*.104) for b in(.25+i*.27 for i in range(10))],.0028,'#a8584a',(.5,0,0,.2),4) for a in(k/6*TAU for k in range(6))]; volta(m,.03,.092,.0065,'#6d4229',COURO,3); m.torno([(.03,.1),(.034,.125),(.02,.14),(.016,.18),(.022,.185),(.022,.196),(.01,.196)],OURO,BRONZE,seg=14); m.tubo([(.03,.105,0),(.11,.13,.02),(.13,.02,.03),(.1,-.09,.03)],[.004]*4,'#6d4229',COURO,5); exporta(m)
    m=Modelo('oleo',.12,.5); m.torno([(.0,-.14),(.098,-.138),(.1,-.12),(.096,.02),(.05,.07),(.026,.09),(.026,.105),(.0,.108)],'#54707a',(.45,.85,0,.7),seg=22,ang=30); [m.torno([(.1,y-.006),(.105,y),(.1,y+.006)],LAT,BRONZE,seg=22) for y in(-.115,-.0)]; m.tubo([(.07,.03,0),(.13,.1,0),(.18,.175,0)],[.016,.010,.006],LAT,BRONZE,9); m.tubo([(-.09,.0,0),(-.16,.03,0),(-.15,.12,0),(-.03,.1,0)],.008,LAT,BRONZE,7); m.torno([(.024,.1),(.034,.112),(.012,.13),(.012,.145),(0,.15)],LAT,BRONZE,seg=12); m.eli((.034,.044,.012),(0,-.05,.094),'#ffb84a',GLOW(.5)); exporta(m)
    m=Modelo('caldo',.12,.5); m.torno([(.0,-.1),(.06,-.098),(.115,-.06),(.13,.0),(.122,.045),(.134,.052),(.134,.062),(.112,.06),(.112,.03)],'#3b4648',(.55,.8,0,.8),seg=26,ang=40,fecha=False); m.torno([(.0,.036),(.113,.036)],'#d8803a',(.18,0,.06,.1),seg=26,fecha=False); [m.eli((.02,.01,.016),C(a,r,.041),c,(.35,0,0,.2),sub=2) for a,r,c in((.4,.05,'#f7e4b8'),(1.9,.07,'#e85c3c'),(3.2,.04,'#6f9a4a'),(4.4,.075,'#f7e4b8'),(5.5,.06,'#6f9a4a'),(2.7,.085,'#f0b05a'))]; m.eli((.045,.016,.02),(.02,.045,-.015),'#ffd9bd',(.4,0,0,.2),rot=(0,30,0)); [m.tubo([(s*.13,.03,-.03),(s*.165,.045,-.02),(s*.165,.045,.02),(s*.13,.03,.03)],.008,'#3b4648',(.55,.8,0,.8),7) for s in(1,-1)]; m.tubo([(-.05,.03,.05),(-.09,.1,.09),(-.13,.17,.13)],[.007,.006,.0075],'#8a5a3a',MAD,7); exporta(m)
    # --- materiais ---
    m=Modelo('rebite',.08,.5)
    for (p,r,k) in(((-.06,-.03,.02),(0,0,24),1),((.065,-.035,.045),(80,0,-20),.92),((.01,.02,-.05),(20,0,-60),1.05)): m.torno([(.0,.07*k),(.03*k,.062*k),(.05*k,.036*k),(.052*k,.02*k),(.022*k,.016*k),(.02*k,-.08*k),(.0,-.088*k)],lambda P,N:lin('#c08a3c')+(lin('#3f8d7c')-lin('#c08a3c'))*np.clip(np.sin(P[:,0:1]*60)*np.sin(P[:,1:2]*70+P[:,2:3]*50),0,1)*.8,BRONZE,pos=p,rot=r,seg=16,ang=40)
    exporta(m)
    m=Modelo('lona',.1,.5); esp=[(math.cos(a)*(.02+.0105*a),math.sin(a)*(.02+.0105*a)) for a in(i*.35 for i in range(20))]
    m.torno([(.0,-.155),(.088,-.15),(.094,-.14),(.094,.14),(.088,.15),(0,.155)],listras('#b9a67c','#a8946a',passo=.021),PANO,rot=(0,0,82),seg=22); [m.tubo([(s*.153,x,z) for x,z in esp],.005,'#7f6d4c',PANO,4) for s in(1,-1)]; [m.torno([(.095,-.009),(.101,0),(.095,.009)],'#6d4229',COURO,pos=(x,x*-.0,0),rot=(0,0,82),seg=20) for x in(-.07,.07)]; m.tubo([(.07,.1,.0),(.09,.13,.03),(.05,.135,.05)],.006,'#6d4229',COURO,5); exporta(m)
    m=Modelo('vidro',.08,.45); m.poli([(-.09,-.08),(-.02,-.12),(.07,-.06),(.095,.03),(.03,.115),(-.05,.075),(-.1,.01)],.016,grad('#1c7f86','#c8fff6',-.12,.12),(.05,0,.10,0),rot=(12,-18,0),bev=.004); m.tubo([(-.105,.0,.03),(-.1,-.085,.02),(-.02,-.13,0),(.08,-.065,-.035)],[.012,.014,.014,.011],LAT,BRONZE,8); [m.eli(.0085,p,OURO,BRONZE,sub=1) for p in((-.112,-.045,.034),(-.06,-.112,.022),(.03,-.105,-.005))]; exporta(m)
    m=Modelo('ramo',.1,.5); cr=grad('#c22f4e','#ffb08c',-.12,.15); M2=(.5,0,.05,.6)
    m.tubo([(0,-.15,0),(.005,-.05,.005),(-.01,.05,0),(.01,.15,.005)],[.024,.02,.015,.008],cr,M2,8,am=.15,fr=30)
    for y,a,l in((-.07,.2,.12),(-.04,2.6,.13),(.0,4.4,.1),(.03,1.2,.1),(.06,3.4,.09),(.09,5.6,.07)):
        d=Vector((math.cos(a),0,math.sin(a))); p=Vector((0,y,0)); q=p+d*l*.5+Vector((0,l*.35,0)); t=p+d*l*.8+Vector((0,l*1.05,0)); m.tubo([p,q,t],[.014,.011,.007],cr,M2,7,am=.12,fr=30); m.eli(.0095,t,'#ffe6d2',(.4,0,.15,0),sub=1); m.tubo([q,q+d.cross(Vector((0,1,0)))*l*.3+Vector((0,l*.3,0))],[.008,.005],cr,M2,6)
    exporta(m)
    m=Modelo('cristal',.1,.45); s2=grad('#6fa7b2','#f4fffd',-.12,.14); [cristal(m,(x,-.1,z),(x*2.6,1,z*2.6),h,r,s2,(.12,0,.07,.1)) for x,z,h,r in((0,0,.27,.036),(.05,.02,.19,.027),(-.05,.015,.21,.028),(.02,-.05,.17,.025),(-.02,.055,.14,.022),(.075,-.03,.11,.018),(-.07,-.04,.12,.019))]; m.eli((.1,.035,.09),(0,-.115,0),'#8d9a98',PEDRA,am=.2,fr=14,sub=3); exporta(m)
    m=Modelo('fel',.1,.5); m.eli((.085,.08,.08),(0,0,0),grad('#5c3a78','#e6a0d8',-.09,.09),(.25,0,.10,.3),am=.05,fr=16,sub=3)
    for i in range(26):
        z=1-(i+.5)/13; a=i*2.4; r=math.sqrt(max(0,1-z*z)); d=Vector((r*math.cos(a),z,r*math.sin(a))); p=d*.074; m.tubo([p,p+d*.052],[.0085,.001],'#f4dcc0',(.4,0,0,.2),5)
    exporta(m)
    # --- adornos ---
    m=Modelo('bussola',.08,.45); m.torno([(.0,-.02),(.085,-.02),(.098,-.01),(.098,.012),(.09,.02),(.082,.018),(.08,.01),(.0,.01)],LAT,BRONZE,rot=(90,0,0),seg=28,ang=30); m.torno([(.0,.0112),(.079,.0112)],'#efe6cb',(.6,0,0,.1),rot=(90,0,0),seg=28,fecha=False); [m.box((.004,.014,.002),(math.sin(a)*.066,math.cos(a)*.066,.0125),'#3a2a1c',MAD,rot=(0,0,-math.degrees(a)),bev=0) for a in(i/12*TAU for i in range(12))]; m.poli([(-.011,0),(0,.056),(.011,0)],.004,'#e5482f',(.4,.3,.05,0),pos=(0,0,.016),rot=(0,0,-28)); m.poli([(-.011,0),(0,-.056),(.011,0)],.004,'#2c4a52',(.4,.6,0,0),pos=(0,0,.016),rot=(0,0,-28)); m.eli((.008,.008,.006),(0,0,.018),OURO,BRONZE); m.tubo([(math.cos(a)*.017,.115+math.sin(a)*.017,0) for a in(i/12*TAU for i in range(13))],.004,OURO,BRONZE,6,False); exporta(m)
    m=Modelo('dente',.08,.45); m.tubo([(0,.09,0),(.0,.02,.0),(.012,-.05,0),(.04,-.13,0)],[.034,.036,.026,.002],grad('#fff6e2','#c9a878',-.13,.09),(.3,0,0,.3),14); m.torno([(.036,.06),(.041,.075),(.04,.095),(.02,.108),(0,.11)],LAT,BRONZE,seg=16); m.tubo([(math.cos(a)*.014,.12+math.sin(a)*.014,0) for a in(i/12*TAU for i in range(13))],.0035,OURO,BRONZE,6,False); [m.tubo([(math.cos(a)*.0365,.03-i*.012,math.sin(a)*.0365) for a in(k/20*TAU for k in range(21))],.0012,'#6d4229',COURO,4) for i in range(3)]; exporta(m)
    m=Modelo('sino',.08,.5); m.torno([(.0,.09),(.03,.088),(.046,.06),(.054,.0),(.068,-.05),(.088,-.075),(.09,-.086),(.078,-.084),(.05,-.02)],lambda P,N:lin('#c89a48')+(lin('#3f8d7c')-lin('#c89a48'))*np.clip(np.sin(P[:,0:1]*50+1)*np.sin(P[:,1:2]*44+P[:,2:3]*60)-.1,0,1)*.9,BRONZE,seg=26,ang=45,fecha=False); [m.torno([(.0,0),(r,0),(r,.0)],OURO,BRONZE,seg=8) for r in()]; m.eli(.018,(0,-.086,0),'#54605f',ACO); m.tubo([(0,0,0),(0,-.08,0)],.005,'#54605f',ACO,6); m.tubo([(math.cos(a)*.02,.105+math.sin(a)*.02,0) for a in(i/12*TAU for i in range(13))],.006,OURO,BRONZE,7,False); exporta(m)
    # --- chaves e achados ---
    m=Modelo('manopla',.1,.5); m.tubo([(0,-.17,0),(0,-.02,.0),(0,.12,.0)],[.05,.06,.075],'#6d3f26',COURO,16); [m.torno([(r,y-.011),(r+.008,y),(r,y+.011)],LAT,BRONZE,seg=20) for y,r in((-.13,.053),(-.02,.061),(.1,.074))]; m.torno([(.045,-.028),(.05,-.022),(.03,-.018),(.03,.018),(.05,.022),(.045,.028)],LAT,BRONZE,pos=(.085,.03,0),rot=(0,0,90),seg=18); m.tubo([(.066+.036*i/72,.03+math.cos(i/12*TAU)*.034,math.sin(i/12*TAU)*.034) for i in range(73)],.0045,'#5ed8cc',(.5,0,.15,.2),4); m.tubo([(.05,-.05,.045),(.055,-.17,.05)],[.016,.013],'#54605f',ACO,9); m.torno([(.0,.0),(.018,.03),(.007,.05),(0,.09)][::-1] and [(.007,.0),(.02,.02),(.0,.075)],'#dfe6e8',ACO,pos=(.057,-.17,.051),rot=(180,0,0),seg=6); m.eli((.02,.024,.014),(-.01,.045,.068),'#27d8c8',GLOW(.55)); exporta(m)
    for nm,c1,c2,br in(('elo_coral','#5c4a50','#c23a52','#ff9a78'),('elo_navio','#3f4a4e','#a5552e','#ffc46b'),('elo_sal','#7d9096','#dfeeee','#8ffcf0')):
        m=Modelo(nm,.1,.5); ar=[i/22*TAU for i in range(3,22)]; m.tubo([(math.sin(a)*.085,math.cos(a)*.14,0) for a in ar],[.032 if 0<i<len(ar)-1 else .024 for i in range(len(ar))],lambda P,N:lin(c1)+(lin(c2)-lin(c1))*np.clip(np.sin(P[:,0:1]*50+P[:,1:2]*40)*np.sin(P[:,1:2]*70)+.3,0,1),(.55,.8,0,1),12,am=.06,fr=20); [m.eli(.015,(math.sin(a)*.085,math.cos(a)*.14,0),br,GLOW(.35),sub=1,am=.3,fr=40) for a in(ar[0]-.05,ar[-1]+.05)]
        for a in(1.9,2.7,3.6,4.3):
            p=Vector((math.sin(a)*.085,math.cos(a)*.14,.02)); d=Vector((math.sin(a)*.8,math.cos(a)*.5,.75)).normalized()
            if nm=='elo_coral': m.tubo([p,p+d*.05,p+d*.085+Vector((.01,.02,0))],[.013,.009,.004],grad('#c22f4e','#ffb08c',-.15,.1),(.5,0,.04,.5),6); m.tubo([p+d*.04,p+d*.05+Vector((-.03,.025,.01))],[.008,.003],'#ff8f7a',(.5,0,.04,.5),6)
            elif nm=='elo_sal': [cristal(m,p+Vector((dx,0,0)),d+Vector((dx*8,0,0)),h,.011,grad('#8fc0c8','#f6fffd',-.15,.15),(.14,0,.05,.1)) for dx,h in((0,.075),(.018,.05),(-.016,.055))]
            else: [m.torno([(.017*k,0),(.014*k,.016*k),(.006*k,.02*k),(.005*k,.012*k)],'#cfc4ae',PEDRA,pos=p+d*.012+Vector((dx,dy,0)),rot=(70,0,0),seg=8) for dx,dy,k in((0,0,1.1),(.02,.012,.8),(-.016,.018,.7))]
        exporta(m)
    m=Modelo('perola',.1,.45); [m.torno([(0,0),(.04,.02),(.13,.075),(.142,.1)],grad('#8f5a5c','#f0d6c4',.0,.1),(.3,0,0,.2),pos=(0,.0,-.01*s),rot=(s*52-20,0,0),seg=26,ell=.95,ond=.05,nond=13,esp=.008) for s in(1,-1)]; m.eli(.048,(0,.045,.045),'#f3e2da',(.1,.15,.04,0),sub=4); exporta(m)
    m=Modelo('pagina',.05,.35); bm=bmesh.new(); n=10; G=[[bm.verts.new(((i/n-.5)*.2+.004*math.sin(j*2.1),(j/n-.5)*.28,.03*math.sin(i/n*3.0)+.03*(j/n-.4)**2*4+.008*math.sin(i*1.7+j))) for i in range(n+1)] for j in range(n+1)]
    for j in range(n):
        for i in range(n):
            if (i,j) in((n-1,n-1),(n-2,n-1),(0,0)): continue
            bm.faces.new([G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]])
    m.add(finaliza(bm,grad('#cdb888','#f3e8c8',-.14,.1),(.85,0,0,.3),60,[('SOLIDIFY',dict(thickness=.002))]))
    for k in range(11):
        y=.1-k*.02; x0=-.075; L=.15 if k%4!=3 else .08; m.tubo([(x0+L*i/14,y+.0016*math.sin(i*2.3+k),.03*math.sin((x0+L*i/14+.1)/.2*3.0)+.03*((y+.14)/.28-.4)**2*4+.0065) for i in range(15)],.0011,'#3b2a3a',(.7,0,0,0),3,False)
    exporta(m)
    # --- peças de roupa presas ao corpo ---
    m=Modelo('ombro_casco',.08,.5); [m.torno([(.0,.03),(.05,.022),(.082,-.01),(.092,-.045),(.086,-.045)],c,ma,pos=(0,-k*.034,0),seg=18,ell=1.0,fecha=False,esp=.004,ang=40) for k,c,ma in((0,'#7d8c90',(.4,.95,0,.6)),(1,'#5c6a6c',(.45,.95,0,.6)))]; [m.eli(.0065,(math.cos(a)*.088,-.034,math.sin(a)*.088),OURO,BRONZE,sub=1) for a in(i/9*TAU for i in range(9))]; exporta(m)
    m=Modelo('ombro_coral',.08,.5); m.torno([(.0,.03),(.05,.022),(.08,-.01),(.086,-.045)],'#8c1c36',(.5,0,0,.5),seg=16,fecha=False,esp=.006)
    for a,h in((.4,.1),(1.2,.13),(2.0,.11),(2.9,.08),(3.9,.09),(5.0,.1),(5.7,.08)): d=Vector((math.cos(a)*.6,.9,math.sin(a)*.6)).normalized(); p=Vector((math.cos(a)*.045,.012,math.sin(a)*.045)); m.tubo([p,p+d*h*.6,p+d*h+Vector((0,h*.15,0))],[.012,.008,.003],grad('#c22f4e','#ffb08c',0,.12),(.5,0,.06,.5),6)
    exporta(m)
    m=Modelo('ombro_sal',.08,.5); m.torno([(.0,.028),(.05,.02),(.078,-.01),(.088,-.05)],listras('#e9e4d2','#cfc7ae',passo=.012),PANO,seg=18,fecha=False,esp=.005)
    for i in range(20): a=i/20*TAU; m.tubo([(math.cos(a)*.087,-.045,math.sin(a)*.087),(math.cos(a)*.094,-.085,math.sin(a)*.094),(math.cos(a)*.09,-.115-.01*(i%2),math.sin(a)*.09)],[.005,.0045,.002],'#d9a24a' if i%2 else '#e9e4d2',PANO,4)
    [cristal(m,(math.cos(a)*.03,.015,math.sin(a)*.03),(math.cos(a)*.7,1,math.sin(a)*.7),.045,.009,'#eafffb',(.12,0,.1,.1)) for a in(.5,2.4,4.4)]; exporta(m)
def olhos():
    """Olhos-d'água: um por tipo de região, mesma boca de 1,35 m de raio no centro."""
    boca=lambda m,cor,mat,n=26,am=.05: m.tubo([(math.cos(a)*1.5,.1,math.sin(a)*1.5) for a in(i/n*TAU for i in range(n+1))],.2,cor,mat,9,False,am=am,fr=5)
    # prado: costelas de um casco abertas como flor, amarradas com corda, sinos pendurados
    m=Modelo('olho_prado',.8,.55); boca(m,grad('#5d4433','#8a6a4a',-.1,.3),MAD)
    for i in range(7):
        a=(i+.5)/8*TAU+.4; q=lambda r,y:(math.cos(a)*r,y,math.sin(a)*r); h=2.5+.35*(i%2); m.tubo([q(1.62,-.4),q(1.95,.5),q(2.0,1.3),q(1.7,h-.3),q(1.25,h)],[.16,.15,.13,.1,.06],grad('#4d3a2e','#9a7a58',0,2.6),MAD,8,am=.06,fr=4); [m.torno([(.17,-.05),(.19,0),(.17,.05)],'#d8c49a',PANO,pos=q(1.95,y),seg=10) for y in(.55,.68)]; m.c('c',math.cos(a)*1.95,math.sin(a)*1.95,.18,-1,2)
        if i<6:
            b=(i+1.5)/8*TAU+.4; m.tubo([(math.cos(a+(b-a)*t)*1.98,1.32-.22*math.sin(t*math.pi),math.sin(a+(b-a)*t)*1.98) for t in(k/8 for k in range(9))],.028,'#d8c49a',PANO,5)
            c=(a+b)/2; m.torno([(.0,.0),(.03,-.02),(.05,-.11),(.075,-.14)],OURO,BRONZE,pos=(math.cos(c)*1.98,1.08,math.sin(c)*1.98),seg=10,fecha=False,esp=.006)
    exporta(m)
    # coral: arco vivo que cresceu em volta da água
    m=Modelo('olho_coral',.8,.55); boca(m,grad('#8c2a48','#e0607a',-.1,.3),(.6,0,0,.6),am=.16); cc=grad('#a92340','#ffa184',0,3.2)
    for s_ in(1,-1):
        for k in range(3): o=k*.16-.16; m.tubo([(s_*1.75,-.3,o),(s_*(1.95+.1*k),.8,o*1.6),(s_*(1.6-.12*k),1.9,o*.5),(s_*(.85+.1*k),2.75+.1*k,-o),(s_*.0,3.05-.16*k,o)],[.2,.17,.14,.11,.08],cc,(.55,0,.02,.6),8,am=.12,fr=5)
        m.c('c',s_*1.9,0,.34,-1,2.2)
    for i in range(20):
        t=R.random(); s_=R.choice([-1,1]); y=.4+t*2.4; x=s_*(1.95-.55*max(0,(y-1.2)/1.8)**1.5*1.6); d=Vector((s_*R.uniform(.2,1),R.uniform(.1,.9),R.uniform(-1,1))).normalized(); p=Vector((x,y,0)); L=R.uniform(.3,.62); c=R.choice(['#ff8f6b','#ffc27a','#e84d7a','#7b5bd6']); m.tubo([p,p+d*L*.6,p+d*L+Vector((0,L*.25,0))],[.06,.045,.02],c,(.5,0,.03,.5),6); m.eli(.034,p+d*L+Vector((0,L*.25,0)),'#ffe6d2',(.4,0,.2,0),sub=1)
    [m.torno([(.05,0),(.16,.1),(.2,.24),(.16,.22)],R.choice(['#7b5bd6','#35b8b0','#ff8f6b']),(.5,0,.03,.4),pos=(math.cos(a)*1.72,.16,math.sin(a)*1.72),seg=10,fecha=False,esp=.015) for a in(.9,1.4,2.1,4.1,4.8,5.5)]; exporta(m)
    # navios: escotilha gigante, com a tampa ainda de pé na dobradiça
    fe=lambda P,N:lin('#46555b')+(lin('#a5552e')-lin('#46555b'))*np.clip(np.sin(P[:,0:1]*7+P[:,1:2]*9)*np.sin(P[:,2:3]*8+P[:,1:2]*5)+.25,0,1)
    m=Modelo('olho_navio',.8,.55); m.torno([(1.36,-.3),(1.36,.24),(1.46,.3),(1.86,.3),(1.95,.2),(2.0,-.3)],fe,(.5,.8,0,.8),seg=36,fecha=False); [m.torno([(.07,0),(.075,.06),(.04,.1),(0,.11)],LAT,BRONZE,pos=(math.cos(a)*1.66,.29,math.sin(a)*1.66),seg=7) for a in(i/14*TAU for i in range(14))]
    m.torno([(.0,-.1),(1.2,-.1),(1.5,-.05),(1.62,.05),(1.56,.12),(1.2,.06),(.0,.1)],fe,(.5,.8,0,.8),pos=(0,1.95,-2.05),rot=(78,0,0),seg=34); m.tubo([(math.cos(a)*1.02,1.98+math.sin(a)*1.0,-1.86-math.sin(a)*.2) for a in(i/28*TAU for i in range(29))],.07,LAT,BRONZE,8,False); m.eli((.9,.9,.05),(0,1.97,-1.9),'#1c7f86',(.08,0,.12,0),rot=(-12,0,0),sub=3); [m.tubo([(x,.2,-1.75),(x,.45,-2.1),(x,.75,-2.2)],.1,LAT,BRONZE,8) for x in(-.5,.5)]
    [m.torno([(.0,.0),(.05,0),(.05,.3),(.0,.3)],LAT,BRONZE,pos=(math.cos(a)*1.45,1.95+math.sin(a)*1.42,-1.95-math.sin(a)*.3),rot=(0,0,math.degrees(a)-90),seg=8) for a in(.6,1.2,1.94,2.54)]; [m.tubo([(1.75*x,.3,.9),(2.3*x,.15,1.3),(2.9*x,-.2,1.2)],.09,fe,(.5,.8,0,.8),7) for x in(-1,1)]; m.c('b',0,-2.1,1.5,.22,0,-1,3.4); exporta(m)
    # sal: cristais que nasceram em volta, apontando para o céu
    m=Modelo('olho_sal',.8,.5); m.torno([(1.34,-.3),(1.36,.1),(1.5,.2),(1.85,.12),(2.2,-.3)],grad('#8fa3a4','#e6efec',-.2,.2),(.6,0,0,.8),seg=30,fecha=False); sc=grad('#5fa0ad','#f4fffd',0,2.8)
    for i in range(15):
        a=.75+i/14*(TAU-1.5)+math.pi/2; h=1.1+1.9*abs(math.sin(i*1.9))+(.5 if i in(6,7,8) else 0); r=.13+.06*(i%3); cristal(m,(math.cos(a)*1.8,-.1,math.sin(a)*1.8),(math.cos(a)*(.16 if i%2 else .42),1,math.sin(a)*(.16 if i%2 else .42)),h,r,sc,(.14,0,.04,.12)); m.c('c',math.cos(a)*1.88,math.sin(a)*1.88,.2,-1,1.2)
        for _ in range(2): b=a+R.uniform(-.2,.2); cristal(m,(math.cos(b)*2.0,-.1,math.sin(b)*2.0),(math.cos(b)*.9,1,math.sin(b)*.9),R.uniform(.35,.8),.07,sc,(.14,0,.04,.12))
    exporta(m)
    # trono: pedras antigas com veio de bronze
    m=Modelo('olho_trono',.8,.6); m.torno([(1.34,-.4),(1.36,.18),(1.42,.24),(1.9,.24),(2.0,.12),(2.05,-.4)],'#4a5560',PEDRA,seg=32,fecha=False); m.tubo([(math.cos(a)*1.64,.245,math.sin(a)*1.64) for a in(i/40*TAU for i in range(41))],.028,OURO,BRONZE,6,False)
    for i in range(5):
        a=math.pi/2+(i+1)/6*TAU; h=(2.5,3.1,3.6,3.1,2.5)[i]; c=Vector((math.cos(a)*2.05,0,math.sin(a)*2.05)); g=-math.degrees(a)+90; m.box((.62,h,.34),(c.x,h/2-.3,c.z),lambda P,N:lin('#3d4752')*(1+.25*np.sin(P[:,1:2]*3+P[:,0:1]*4)),PEDRA,rot=(-5,g,0),bev=.08); d=Vector((-math.cos(a),0,-math.sin(a))); m.c('c',c.x,c.z,.4,-1,h-.3)
        for k in range(4): y=.5+k*(h-1.1)/4; p=c+d*(.18+.02*(y-1)); u=Vector((-d.z,0,d.x)); m.tubo([p+u*-.14+Vector((0,y,0)),p+u*(.1 if k%2 else -.02)+Vector((0,y+.12,0)),p+u*.14+Vector((0,y+(.26 if k%2 else .05),0))],.017,'#7ff3e6',GLOW(.5),5)
    exporta(m)
if __name__=='__main__':
    olhos()
    tudo(); open('/tmp/itens.json','w').write(json.dumps(SAIDA))
