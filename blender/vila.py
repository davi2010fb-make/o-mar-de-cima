"""Peças da Vila da Quilha (prefixo v_): tudo feito do que o mar deixou. Y para cima, frente = +Z, chão em y=0.
As bases descem um pouco abaixo de zero para assentar em chão torto."""
from lib import *
from vigilia import corda, lamp, cracas, var, az, AZ, C, OURO, MADE, ESC, LAT, VERD
from cena import casco_navio, pedra
OSSO=(.6,0,0,.6); CIN='#8a7a66'; MD='#7d5a3a'; MC='#a58a66'; VERM='#a8483a'; TURQ='#3f7f7a'; LONA='#c9b894'
osso=lambda P,N:lin('#6f6550')+(lin('#c9bc9e')-lin('#6f6550'))*np.clip(P[:,1:2]/1.1+.1,0,1)
def velho(c,k=.18): # madeira de barco: tinta gasta, mais escura embaixo
    b=lin(c)*R.uniform(1-k,1+k); s=R.uniform(0,9)
    return lambda P,N:b*(.74+.3*np.clip(P[:,1:2]*.9+.25,0,1))*(.92+.16*np.sin(P[:,0:1]*3.1+P[:,2:3]*2.3+s))
def pano(m,f,nu,nv,cor,esp=.014):
    bm=bmesh.new(); g=[[bm.verts.new(f(i/nu,j/nv)) for j in range(nv+1)] for i in range(nu+1)]
    for i in range(nu):
        for j in range(nv): bm.faces.new([g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]])
    m.add(finaliza(bm,cor,PANO,70,[('SOLIDIFY',dict(thickness=esp,offset=0))]))
def tab(m,s,p,c=MD,rot=(0,0,0),k=.2): m.box(s,p,velho(c,k),MAD,rot=rot,bev=min(.02,min(s)*.3))
def no(m,p,r=.07,n=3,eixo=(90,0,0)): [m.torno([(r,-.014),(r+.014,0),(r,.014)],var('#a89468',.12),PALHA,pos=(p[0]+(k-1)*.03*(eixo[1]!=0 or eixo[2]!=0),p[1]+(k-1)*.03*(eixo==(0,0,0)),p[2]+(k-1)*.03*(eixo==(90,0,0))),rot=eixo,seg=7) for k in range(n)]
def bote(m,pos,rot,L=2.6,W=.85,H=.8,cor='#6b5646',nerv=3): # casco leve em tábuas trincadas
    T=mtx(pos,rot); w=lambda z:W*max(.04,1-abs(z)**2.6)*(1 if z<0 else 1-.12*z); h=lambda z:H*(1+.28*z*z); bm=bmesh.new(); g=[]
    for i in range(11):
        z=-1+i/5; r=[]
        for k in range(9): a=k/8*math.pi; x=-math.cos(a); y=math.sin(a); r.append(bm.verts.new((math.copysign(abs(x)**.75,x)*w(z),h(z)*(1-y**.75)-(.0 if abs(z)<.9 else -.1),z*L)))
        g.append(r)
    for i in range(10):
        for k in range(8): bm.faces.new([g[i][k],g[i+1][k],g[i+1][k+1],g[i][k+1]])
    b=lin(cor); m.add(finaliza(bm,lambda P,N:b*(.62+.5*(np.floor(P[:,1:2]*7.5+np.abs(P[:,0:1])*1.5)%2))*(.88+.16*np.sin(P[:,2:3]*3.1+np.floor(P[:,1:2]*7.5)*2)),MAD,40,[('SOLIDIFY',dict(thickness=.045))],T))
    for s in(-1,1): m.tubo([T@Vector((s*w(z)*1.03,h(z)+.01,z*L)) for z in np.linspace(-1,1,8)],.042,velho(ESC),MAD,5)
    for z in np.linspace(-.55,.55,nerv): m.tubo([T@Vector((-math.copysign(abs(math.cos(a))**.75,math.cos(a))*w(z)*1.035,h(z)*(1-math.sin(a)**.75)-.02,z*L)) for a in np.linspace(.05,math.pi-.05,8)],.036,velho(ESC),MAD,4)
def costela(m,x,z,h,incl,r=.075,d=1): m.tubo([(x-.03*d,-.35,z),(x+.05*d,h*.22,z+incl*.3),(x+.10*d,h*.5,z+incl*.9),(x+.06*d,h*.78,z+incl*1.0),(x-.07*d,h,z+incl*.5)],[r,r*1.0,r*.82,r*.6,r*.18],osso,OSSO,7)
def remo(m,a,b,c=VERM,r=.03):
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); m.tubo([a,a+(b-a)*.74],[r,r*.92],velho('#9a7a56'),MAD,6); q=Vector((0,1,0)).rotation_difference(d).to_euler(); L=(b-a).length*.3
    m.poli([(-.045,0),(-.085,L*.3),(-.08,L*.85),(-.04,L),(.04,L),(.08,L*.85),(.085,L*.3),(.045,0)],.03,lambda P,N:lin(c)*(.75+.3*np.abs(np.sin(P[:,0:1]*31+P[:,1:2]*7))),MAD,pos=a+(b-a)*.71,rot=[math.degrees(v) for v in q],bev=.006)
def simbolo(m,p,R0,z,cor='#e3d6b8',rot=0): # duas ondas dentro de um círculo
    x,y,_=p; m.tubo([(x+math.cos(a)*R0,y+math.sin(a)*R0,z) for a in np.linspace(0,TAU,19)],R0*.075,cor,PANO,4,False)
    for k in(.24,-.24): m.tubo([(x+t*R0*.74,y+k*R0+math.sin(t*math.pi*1.5)*R0*.17,z) for t in np.linspace(-1,1,9)],[R0*.03]+[R0*.075]*7+[R0*.03],cor,PANO,4)
def peixe(m,p,rot,L=.34,c='#9a8a72'):
    T=mtx(p,rot,(1,1,.42)); f=lambda P,N:lin(c)*(.7+.5*np.clip(np.sin(P[:,1:2]*60)*.5+.5,0,1)); m.tubo([T@Vector(q) for q in((0,L*.5,0),(0,L*.3,0),(0,0,0),(0,-L*.3,0),(0,-L*.42,0))],[L*.03,L*.13,L*.15,L*.06,L*.03],f,(.55,.1,0,.4),5); q=[T@Vector((x,y,0)) for x,y in((-.0,-L*.4),(-L*.15,-L*.6),(0,-L*.52),(L*.15,-L*.6))]
    bm=bmesh.new(); bm.faces.new([bm.verts.new(v) for v in q]); m.add(finaliza(bm,'#7d6d58',(.6,.1,0,.3),40,[('SOLIDIFY',dict(thickness=.012,offset=0))]))
def alga(m,x,z,h,c,n=5,y=0):
    for i in range(n):
        a=i*TAU/n+R.uniform(-.4,.4); d=Vector((math.cos(a),0,math.sin(a))); t=Vector((-d.z,0,d.x)); w=h*R.uniform(.13,.2); H=h*R.uniform(.75,1.1); b=R.uniform(.25,.6)*h; f=R.uniform(0,6)
        def q(u,v,d=d,t=t,w=w,H=H,b=b,f=f): e=math.sin(min(1,v*.9+.12)*math.pi)**.6; return Vector((x,y,z))+d*(b*v*v+.02)+t*((u-.5)*2*w*e*(1+.16*math.sin(v*11+f)))+Vector((0,H*(v-.25*v**3),0))
        bm=bmesh.new(); g=[[bm.verts.new(q(u,v)) for v in(0,.3,.62,1)] for u in(0,1)]
        for s in range(1):
            for k in range(3): bm.faces.new([g[s][k],g[s+1][k],g[s+1][k+1],g[s][k+1]])
        cc=lin(c)*R.uniform(.8,1.2); m.add(finaliza(bm,lambda P,N,cc=cc:cc*(.35+.95*np.clip((P[:,1:2]-y)/h,0,1)),(.6,0,0,.2),80,[('SOLIDIFY',dict(thickness=.008,offset=0))]))
def cercas():
    m=Modelo('v_cerca',.4,.55) # 3 m: costelas de peixe grande fincadas, amarradas com corda
    for i,(x,h) in enumerate(zip((-1.42,-.86,-.3,.28,.84,1.4),(1.2,1.05,1.3,1.0,1.18,1.08))): costela(m,x,0,h,.13,.07 if i%2 else .084,(-1)**i)
    for y,s in((.42,.0),(.82,.06)): corda(m,[(x,y+.05*math.sin(x*4+y*9),s+.06*math.sin(x*3)) for x in np.linspace(-1.5,1.5,9)],.024); 
    for x,y in((-1.42,.42),(-.3,.82),(.84,.42),(.28,.8),(-.86,.8)): no(m,(x,y,.04),.085,2,(0,0,0))
    cracas(m,(-1.4,.08,.02),.09,5); cracas(m,(.84,.08,.02),.09,4); m.eli((.05,.07,.05),(.28,.68,.09),'#6aa59a',(.2,.1,0,.1),sub=1); m.c('b',0,0,1.5,.12,0,-1,1.05); exporta(m)
    m=Modelo('v_cerca_remo',.4,.55) # 3 m: remos velhos cruzados entre mourões
    for x,h in((-1.45,1.15),(0,1.05),(1.45,1.2)): m.tubo([(x,-.4,0),(x+.03,h*.6,.02),(x-.01,h,-.01)],[.085,.075,.06],velho('#6b4c33'),MAD,7); m.torno([(.062,-.03),(.075,.0),(0,.05)],var('#5b6a66'),AZ,pos=(x-.01,h,-.01),seg=7)
    remo(m,(-1.42,.28,.07),(.05,.92,.09),VERM); remo(m,(-.02,.3,-.08),(-1.4,.96,-.07),'#c9b894'); remo(m,(.03,.88,.08),(1.45,.36,.08),TURQ); remo(m,(1.42,.98,-.08),(.02,.32,-.08),'#b08a4a')
    for x,y in((-1.45,.34),(-1.44,.9),(0,.86),(0,.4),(1.45,.42),(1.44,.9)): no(m,(x,y,0),.1,3,(0,0,0))
    cracas(m,(0,.06,.03),.1,5); m.c('b',0,0,1.5,.14,0,-1,1.05); exporta(m)
def horta():
    m=Modelo('v_canteiro',.5,.6) # algas comestíveis em fileiras dentro de um costado de barco
    L,W=1.3,.62; pf=lambda s,t:(s*W*(1-.42*abs(t)**3),0,t*L)
    for s in(-1,1):
        for y in(.02,.19):
            for k in range(3): a,b=pf(s,-1+k*2/3),pf(s,-1+(k+1)*2/3); d=Vector(b)-Vector(a); tab(m,(.05,.17,d.length+.06),((a[0]+b[0])/2,y+.05,(a[2]+b[2])/2),R.choice([MD,'#6b5a48','#5f6f68']),(R.uniform(-1.5,1.5),math.degrees(math.atan2(d.x,d.z)),0))
    for z in(-L,L): tab(m,(W*1.2,.34,.06),(0,.13,z),'#6b5a48')
    for x,z in((W*.6,L),(-W*.6,L),(W*.6,-L),(-W*.6,-L)): m.tubo([(x,-.3,z),(x*1.02,.5,z*1.01)],[.045,.036],velho(ESC),MAD,6)
    T=[(-W*.62,.2,-L*.95),(W*.62,.2,-L*.95),(W*.98,.2,-L*.3),(W*.98,.2,L*.3),(W*.62,.2,L*.95),(-W*.62,.2,L*.95),(-W*.98,.2,L*.3),(-W*.98,.2,-L*.3)]; bm=bmesh.new(); bm.faces.new([bm.verts.new(q) for q in T]); m.add(finaliza(bm,'#33271e',BARRO,30))
    for x in(-.3,.3): m.eli((.13,.08,1.1),(x,.2,0),lambda P,N:lin('#43332a')*(.8+.3*np.sin(P[:,2:3]*14+x)),BARRO,sub=1,am=.1,fr=6)
    for i in range(5): [alga(m,x+R.uniform(-.04,.04),-.94+i*.47,R.uniform(.3,.44),c,4,.25) for x,c in((-.3,'#5f8a5a'),(.3,'#9a5a4a'))]
    corda(m,[(-W*.6,.48,L),(0,.42,L),(W*.6,.48,L)],.012); m.c('b',0,0,.62,1.35,0,-1,.4); exporta(m)
def moveis():
    m=Modelo('v_mesa',.6,.6) # tampo de porta de porão sobre duas cavernas de barco
    [tab(m,(.27,.055,1.86+R.uniform(-.06,.06)),(-.42+i*.28,.76+R.uniform(-.004,.004),R.uniform(-.03,.03)),R.choice([MD,'#8a6a48','#5f7a74','#75553a'])) for i in range(4)]
    for z in(-.62,.62): m.tubo([(-.46,-.06,z),(-.5,.3,z),(-.36,.6,z),(0,.69,z),(.36,.6,z),(.5,.3,z),(.46,-.06,z)],[.055,.06,.06,.065,.06,.06,.055],velho(ESC),MAD,6)
    m.tubo([(0,.62,-.66),(0,.6,.66)],.035,velho(ESC),MAD,6); m.torno([(.0,.79),(.09,.79),(.13,.85),(.12,.852),(.08,.8)],var('#8f5a44'),BARRO,pos=(.18,0,-.35),seg=12,fecha=False); m.torno([(0,.79),(.05,.79),(.055,.88),(.05,.89),(.04,.81)],var('#5f7f7a'),BARRO,pos=(-.2,0,.15),seg=10,fecha=False); peixe(m,(.15,.81,.4),(90,30,0),.34); m.c('b',0,0,.56,.93,0,-1,.79); exporta(m)
    m=Modelo('v_banco',.4,.6) # banco: pedaço de borda de bote sobre vértebras
    [tab(m,(1.5,.05,.16),(0,.44+.012*i,-.09+i*.18),['#5f7a74',MD][i],(R.uniform(-2,2),0,0)) for i in(0,1)]
    for x in(-.52,.52): m.funde([m.torno([(.13,-.06),(.1,.1),(.1,.3),(.15,.41)],osso,OSSO,pos=(x,0,0),seg=10),m.eli((.07,.06,.2),(x,.2,0),osso,OSSO)],.035,190,1)
    m.c('b',0,0,.76,.2,0,-1,.47); exporta(m)
def pesca():
    m=Modelo('v_rede',.4,.5) # rede secando entre dois mastros, com boias de vidro e cortiça
    for x,h in((-1.65,2.45),(1.65,2.3)): m.tubo([(x*1.05,-.4,.0),(x,h*.5,.02),(x*.97,h,0)],[.075,.065,.05],velho('#6b4c33'),MAD,7); no(m,(x*.98,h-.16,0),.07,3,(0,0,0))
    top=lambda u:2.26-.32*math.sin(u*math.pi)-.1*u; f=lambda u,v:Vector((-1.6+3.2*u,top(u)-(1.5+.22*math.sin(u*7))*v,.12*math.sin(v*2.6+u*5)+.25*v*v*.6)); cr='#8c8468'
    corda(m,[f(u,0) for u in np.linspace(0,1,9)],.022)
    for k in range(-5,12): # malha em losango
        for s in(1,-1):
            q=[]
            for t in np.linspace(0,1,6):
                u=(k+(t*6 if s>0 else 6-t*6))/12
                if 0<=u<=1: q.append(f(u,t))
            if len(q)>1: m.tubo(q,.0085,cr,PALHA,3,False)
    corda(m,[f(u,1) for u in np.linspace(0,1,9)],.016)
    for i in range(7): p=f((i+.5)/7,0); (m.eli((.075,.085,.075),(p.x,p.y-.05,p.z),['#4f8f86','#6aa59a'][i%2],(.12,.1,0,.05),sub=1) if i%3 else m.torno([(0,-.07),(.06,-.05),(.06,.05),(0,.07)],var('#b3704a'),BARRO,pos=(p.x,p.y-.03,p.z),rot=(0,0,90),seg=9))
    p=f(.3,.95); m.eli((.12,.05,.1),(p.x,p.y+.02,p.z),'#a8604a',(.7,0,0,.5),am=.3,fr=9); m.c('c',-1.68,0,.12,-1,2.4); m.c('c',1.68,0,.12,-1,2.3); exporta(m)
    m=Modelo('v_peixe',.35,.6) # caixa de peixe seco
    for z in(-.27,.27): [tab(m,(.9,.14,.03),(0,.09+j*.17,z),R.choice(['#8a6a48','#75553a','#6b7a70']),(0,0,R.uniform(-1.5,1.5))) for j in range(2)]
    for x in(-.44,.44): [tab(m,(.03,.14,.52),(x,.09+j*.17,0),'#8a6a48') for j in range(2)]; [tab(m,(.05,.4,.05),(x*.94,.17,z),ESC) for z in(-.23,.23)]
    tab(m,(.88,.03,.52),(0,.03,0),ESC); m.box((.84,.05,.48),(0,.2,0),'#d9d2c0',BARRO,bev=.01)
    for i in range(11): peixe(m,(-.36+i*.072,.36+R.uniform(-.03,.04),[-.13,.02,.14][i%3]),(180+R.uniform(-22,22),R.uniform(-30,30),R.uniform(-16,16)),R.uniform(.38,.46),R.choice(['#a08c6c','#8a7a68','#b09a78','#7f8a80']))
    m.c('b',0,0,.46,.29,0,-1,.36); exporta(m)
def oficina():
    m=Modelo('v_oficina',1.4,.6) # bote emborcado sobre estacas; embaixo, bancada de carpinteiro
    bote(m,(0,2.95,0),(180,0,4),2.7,1.2,.95,'#6b5646',4)
    for x,z,h in((-1.0,-1.9,2.2),(1.0,-1.9,2.3),(-1.05,1.75,2.15),(1.05,1.75,2.25)): m.tubo([(x*1.08,-.4,z),(x,h*.5,z+.03),(x*.86,h,z)],[.1,.09,.075],velho('#5d4433'),MAD,7); no(m,(x*.9,h-.25,z),.095,3,(0,0,0))
    m.tubo([(-.95,2.05,-1.95),(-.95,2.0,1.8)],.05,velho(ESC),MAD,6); m.tubo([(.95,2.12,-1.95),(.95,2.06,1.8)],.05,velho(ESC),MAD,6)
    [tab(m,(.24,.07,1.9),(-.92+i*.25,.86,-.2),R.choice([MD,'#8a6a48','#75553a'])) for i in range(3)]; [m.tubo([(x,-.1,z),(x*.98,.84,z*.97)],.05,velho(ESC),MAD,6) for x in(-.98,-.4) for z in(-1.05,.65)]; tab(m,(.05,.5,1.9),(-1.06,1.4,-.2),'#5f6f68')
    for i,(z,L) in enumerate(((-.95,.34),(-.65,.26),(-.35,.38),(-.05,.3),(.25,.24))): m.tubo([(-1.02,1.56,z),(-1.02,1.56-L*.45,z)],.017,velho('#8a6a48'),MAD,5); m.box((.02,L*.5,[.1,.05,.16,.03,.07][i]),(-1.02,1.56-L*.7,z),'#7d8a8a',ACO,bev=.004)
    remo(m,(-.75,.93,-1.0),(-.62,.95,.55),TURQ); m.box((.16,.1,.26),(-.6,.95,.3),velho('#8a6a48'),MAD,rot=(0,24,0),bev=.02); m.torno([(0,0),(.12,0),(.14,.13),(.13,.22),(.11,.22),(.115,.05)],var('#5b4a3a'),MAD,pos=(-.7,.9,-.72),seg=10,fecha=False)
    # casquinho em conserto no cavalete
    for z in(-.75,.75): [m.tubo([(.62+s*.32,-.05,z),(.62-s*.08,.6,z)],.038,velho(ESC),MAD,5) for s in(-1,1)]; m.tubo([(.2,.55,z),(1.04,.55,z)],.042,velho(ESC),MAD,5)
    bote(m,(.62,.58,0),(0,0,0),1.15,.36,.32,'#9a7450',3); [m.eli((.05,.012,.03),(R.uniform(-.4,1.1),.012,R.uniform(-1.2,1.2)),var('#c7a878'),MAD,rot=(R.uniform(-20,20),R.uniform(0,180),0),sub=1) for _ in range(9)]
    lamp(m,(0,1.62,1.3),1.7); m.tubo([(0,1.95,1.3),(0,2.2,1.3)],.012,LAT,AZ,4); m.torno([(0,-.03),(.3,-.02),(.32,.0),(.3,.02),(0,.03)],velho('#5d4433'),MAD,pos=(0,2.0,1.82),rot=(90,0,0),seg=14); simbolo(m,(0,2.0,0),.22,1.86); [m.tubo([(x,2.0,1.8),(x*.9,2.12,1.8)],.02,'#a89468',PALHA,4) for x in(-.36,.36)]; m.tubo([(-1.0,2.1,1.78),(1.0,2.16,1.78)],.045,velho(ESC),MAD,6)
    m.c('b',-.67,-.2,.44,.98,0,-1,.9); m.c('b',.62,0,.45,1.1,0,-1,1.0); [m.c('c',x,z,.13,-1,2.2) for x in(-1.05,1.05) for z in(-1.9,1.75)]; exporta(m)
def banca():
    m=Modelo('v_banca',.9,.6) # banca de troca: toldo de vela remendada
    for x in(-1.15,1.15): m.tubo([(x,-.35,-.62),(x*1.02,1.3,-.6),(x,2.45,-.62)],[.07,.062,.05],velho('#6b4c33'),MAD,7); m.tubo([(x,-.35,.62),(x*1.01,1.2,.64),(x,2.05,.66)],[.065,.06,.05],velho('#6b4c33'),MAD,7); m.tubo([(x,2.42,-.7),(x,2.0,.95)],.035,velho(ESC),MAD,6)
    cl=lambda P,N:np.where(np.floor((P[:,0:1]+1.4)/.4)%2>0,lin('#b5a582'),lin('#8f4a3c'))*(.85+.15*np.sin(P[:,2:3]*8+P[:,0:1]*5)); pano(m,lambda u,v:Vector((-1.34+2.68*u,2.5-.5*v-.11*math.sin(u*math.pi*2)**2*math.sin(v*math.pi)-.05*math.sin(u*9)*v,-.74+1.76*v)),12,5,cl)
    for i in range(9): x=-1.2+i*.3; w=.14; pano(m,lambda u,v,x=x:Vector((x-w+2*w*u,1.99-(.2-.12*(2*u-1)**2)*v+.0*u,1.02+.02*v)),2,1,'#b5a582' if i%2 else '#8f4a3c',.01)
    [tab(m,(2.5,.05,.2),(0,.9,.18+i*.21),R.choice([MD,'#8a6a48','#5f7a74'])) for i in range(3)]; [tab(m,(.29,.82,.035),(-1.05+i*.3,.46,.72),R.choice([MD,'#6b5a48','#5f6f68','#75553a']),(0,0,R.uniform(-1.5,1.5))) for i in range(8)]
    def cesto(x,z,r,cc,cont): m.torno([(r*.7,.92),(r,1.02),(r*1.04,1.07),(r*.94,1.07),(r*.7,.97)],listras('#a88a58','#7d6238',passo=.025),PALHA,pos=(x,0,z),seg=12,fecha=False); [m.eli(r*.3,(x+math.cos(i*2.4)*r*.55*(i>0),1.05+.03*(i==0),z+math.sin(i*2.4)*r*.55*(i>0)),var(cc),cont,sub=1,am=.12,fr=9) for i in range(6)]
    cesto(-.85,.35,.2,'#c08a6a',(.45,0,0,.3)); cesto(-.36,.42,.17,'#6a8a5a',(.7,0,0,.4)); cesto(.1,.34,.18,'#d8c8a8',(.35,0,0,.2)); [peixe(m,(.55+i*.13,.95,.38),(90,R.uniform(-8,8),0),.36,var('#97876f')) for i in range(4)]
    for i in range(5): x=-.8+i*.4; m.tubo([(x,2.25,-.2),(x,1.98,-.2)],.006,'#a89468',PALHA,3); (peixe(m,(x,1.8,-.2),(0,i*40,0),.34,var('#8a7a62')) if i%2 else alga(m,x,-.2,-.34,'#5f7a4a',3,1.98))
    lamp(m,(1.0,1.78,.82),1.4); m.tubo([(1.0,2.0,.82),(1.02,2.07,.8)],.01,LAT,AZ,4); m.c('b',0,.42,1.28,.36,0,-1,.93); m.c('c',-1.15,-.62,.1,-1,2.4); m.c('c',1.15,-.62,.1,-1,2.4); exporta(m)
def poco():
    m=Modelo('v_poco',.7,.6); Q=[]
    for j in range(3):
        n=11
        for i in range(n): a=(i+.5*(j%2))/n*TAU; m.box((.52,.29,.3),(math.cos(a)*.86,.1+j*.27,math.sin(a)*.86),lin(R.choice(['#7d857c','#6b7570','#8f8f82','#747a6c']))*R.uniform(.85,1.12),PEDRA,rot=(R.uniform(-3,3),90-math.degrees(a),R.uniform(-3,3)),bev=.05)
    m.torno([(.74,.86),(.74,.92),(1.06,.93),(1.08,.86)],lambda P,N:lin('#7d6a52')*(.8+.3*np.sin(np.arctan2(P[:,0:1],P[:,2:3])*9)),MAD,seg=18,fecha=False,ang=30); m.torno([(0,.42),(.74,.42)],'#123038',(.06,0,.02,0),seg=16,fecha=False)
    for x in(-.95,.95): m.tubo([(x,-.2,0),(x*1.02,1.2,.02),(x*.94,2.1,0)],[.09,.08,.07],velho('#5d4433'),MAD,7)
    m.tubo([(-1.12,1.78,0),(1.25,1.8,0)],.065,velho('#6b4c33'),MAD,8); [m.tubo([(1.25,1.8,0),(1.25+.02,1.8+.24*math.sin(a),.24*math.cos(a))],.02,LAT,AZ,5) for a in(.4,2.5,4.6)]
    [m.torno([(.07,-.016),(.092,0),(.07,.016)],var('#a89468',.12),PALHA,pos=(-.14+i*.036,1.79,0),rot=(0,0,90),seg=8) for i in range(8)]; corda(m,[(0,1.73,.08),(0,1.3,.08),(0,1.12,.08)],.016)
    m.torno([(.0,.72),(.12,.72),(.17,.98),(.175,1.0),(.155,1.0),(.11,.76)],listras('#7d5a3a','#5f452e',passo=.09),MAD,pos=(0,.0,.08),seg=12,fecha=False); m.tubo([(-.16,.98,.08),(-.1,1.1,.08),(0,1.14,.08),(.1,1.1,.08),(.16,.98,.08)],.011,LAT,AZ,4)
    pano(m,lambda u,v:Vector((-1.15+2.3*u,2.2+.36*math.sin(v*math.pi)-.05*math.sin(u*math.pi),-.72+1.44*v)),6,6,listras('#6b5340','#584433','#75604a',passo=.24,eixo=2),.05)
    cracas(m,(.7,.25,.72),.2,7); m.eli((.2,.07,.16),(-.72,.93,.5),'#55704a',(.8,0,0,.5),am=.25,fr=8); m.c('c',0,0,1.08,-1,.93); exporta(m)
def luzes():
    m=Modelo('v_lanterna',.4,.55); P0=PEDRA # lanterna de pedra: pedras de lastro empilhadas, chama num vidro de boia
    pc=lambda P,N:(lin('#6f7871')+(lin('#59704c')-lin('#6f7871'))*np.clip(N[:,1:2]*1.2-.35,0,.7))
    m.funde([m.eli((.36,.16,.33),(0,.06,0),pc,P0,am=.1,fr=3),m.eli((.26,.13,.27),(.02,.27,0),pc,P0,am=.1,fr=4)],.06,150,0,ang=40); m.torno([(.13,.34),(.11,.5),(.105,.78),(.15,.9)],pc,P0,seg=9); m.torno([(.12,.86),(.27,.92),(.29,.98),(.2,1.02)],pc,P0,seg=8,ang=30)
    [m.box((.06,.3,.06),(math.cos(a)*.18,1.15,math.sin(a)*.18),pc,P0,rot=(0,-math.degrees(a),0),bev=.012) for a in(.785,2.356,3.927,5.498)]; m.eli((.115,.13,.115),(0,1.14,0),'#ffc27a',GLOW(.55),sub=2); m.torno([(.4,1.28),(.42,1.33),(.24,1.45),(.1,1.52),(.08,1.6),(0,1.64)],pc,P0,seg=8,ang=30); cracas(m,(.24,.12,.16),.1,5); m.c('c',0,0,.36,-1,1.5); exporta(m)
    m=Modelo('v_totem',.5,.55) # boias empilhadas num mastro: cada morador pintou uma
    m.tubo([(0,-.5,0),(.03,1.6,0),(-.02,3.3,.02)],[.085,.075,.05],velho('#6b4c33'),MAD,7); ys=(.42,.98,1.5,1.96,2.36)
    for i,(y,r,c1,c2) in enumerate(zip(ys,(.36,.31,.28,.24,.2),(VERM,'#c9b894',TURQ,'#b5853f','#a4596a'),('#d6c9a8','#6b4030','#d6c9a8','#3f4f4c','#d6c9a8'))): m.torno([(0,-r*.95),(r*.6,-r*.78),(r*.96,-r*.3),(r,0),(r*.96,r*.3),(r*.6,r*.78),(0,r*.95)],(lambda P,N,y=y,r=r,c1=c1,c2=c2:np.where(np.abs(P[:,1:2]-y)<r*.24,lin(c2),lin(c1))*(.8+.25*np.sin(P[:,0:1]*13+P[:,1:2]*9))),(.5,.1,0,.5),pos=(0,y,0),rot=(R.uniform(-5,5),0,R.uniform(-5,5)),seg=13); m.torno([(r*1.01,-.02),(r*1.06,0),(r*1.01,.02)],'#a89468',PALHA,pos=(0,y+r*.3,0),seg=13)
    simbolo(m,(0,.98,0),.15,.315); m.tubo([(-.5,2.82,0),(.5,2.86,0)],.03,velho(MC),MAD,6); [(m.tubo([(x,2.84,0),(x,2.6-.05*k,0)],.006,'#a89468',PALHA,3),m.torno([(0,.1),(.035,.05),(.055,-.05),(.045,-.05)],az,AZ,pos=(x,2.55-.05*k,0),seg=8)) for k,x in enumerate((-.44,.44))]
    pano(m,lambda u,v:Vector((.05+.75*u,3.22-.3*v*(1-.55*u)-.06*u,.08*math.sin(u*6))),5,2,'#a8483a'); m.c('c',0,0,.34,-1,2.7); exporta(m)
def placas():
    m=Modelo('v_placa',.4,.55); m.tubo([(-.62,-.45,0),(-.6,.8,.02),(-.64,1.85,0)],[.075,.065,.05],velho('#6b4c33'),MAD,7); m.tubo([(.62,-.45,0),(.64,.8,.0),(.6,1.75,.02)],[.07,.065,.05],velho('#6b4c33'),MAD,7)
    [tab(m,(1.62-.12*abs(i-1),.26,.05),(R.uniform(-.03,.03),1.02+i*.27,.07),['#5f7a74',MD,'#6b5a48'][i],(0,0,R.uniform(-1.6,1.6)),.1) for i in range(3)]; simbolo(m,(0,1.29,0),.3,.115)
    for x in(-.62,.62): no(m,(x,1.02,.03),.085,3,(0,0,0)); no(m,(x,1.54,.03),.085,3,(0,0,0))
    cracas(m,(-.62,.1,.03),.09,5); m.eli((.12,.05,.07),(.5,1.7,.08),'#55704a',(.8,0,0,.5),am=.25,fr=9); m.c('b',0,.03,.72,.1,0,-1,1.7); exporta(m)
    m=Modelo('v_varal',.4,.5) # roupa no vento
    for x,h in((-2.1,2.2),(2.1,2.3)): m.tubo([(x*1.03,-.4,0),(x,h*.5,.03),(x*.98,h,0)],[.07,.06,.045],velho('#6b4c33'),MAD,7); m.tubo([(x*.98,h-.1,-.3),(x*.98,h-.1,.3)],.028,velho(ESC),MAD,5)
    y=lambda x:2.12-.2*(1-(x/2.1)**2)+.02*x; corda(m,[(x,y(x),0) for x in np.linspace(-2.08,2.08,9)],.011)
    def roupa(x0,w,h,c,rec=0,lis=None): 
        f=R.uniform(0,6); cc=(lambda P,N:np.where(np.floor((P[:,1:2])/.13)%2>0,lin(c),lin(lis))) if lis else (lambda P,N:lin(c)*(.86+.2*np.sin(P[:,0:1]*17+f)))
        pano(m,lambda u,v:Vector((x0+w*(u-.5)*(1+rec*(v-.3)),y(x0+w*(u-.5))-h*v-(.03*math.sin(u*9+f)*v),(.05*math.sin(u*8+f)+.16*v*v+.05*math.sin(v*5+f))*min(1,v*3))),6,4,cc,.01); [m.box((.02,.07,.03),(x0+w*k,y(x0+w*k),0),MC,MAD,bev=0) for k in(-.4,.4)]
    roupa(-1.5,.62,.78,'#c9b894',.18); roupa(-.72,.5,.95,'#7a4038',0,'#c4b48e'); roupa(.0,.6,.6,'#4f7f86',.3); roupa(.72,.46,.88,'#a5814a'); roupa(1.42,.62,.7,'#8f8a7a',.1,'#5f6f78')
    for s in(-1,1): pano(m,lambda u,v,s=s:Vector((.0+s*(.3+.2*v),y(0)-.02-.2*u-.08*v,.02+.05*v)),2,2,'#4f7f86',.01)
    m.c('c',-2.13,0,.1,-1,2.2); m.c('c',2.13,0,.1,-1,2.3); exporta(m)
def caminho():
    m=Modelo('v_passarela',.4,.6) # 4 m de comprimento em Z, encaixa uma na outra
    for x in(-.58,.58): m.tubo([(x,.05,-2.0),(x+.02,.06,0),(x,.05,2.0)],.065,velho(ESC),MAD,6)
    for i in range(15): z=-1.86+i*.266; tab(m,(1.5+R.uniform(-.12,.12),.05,.225),(R.uniform(-.04,.04),.135,z),R.choice([MD,'#8a6a48','#75553a','#6b6a5a','#5f7a74']),(R.uniform(-1.2,1.2),R.uniform(-2.2,2.2),R.uniform(-.8,.8)),.16)
    for x,z in((-.72,-1.5),(.72,-.2),(-.7,1.3)): m.tubo([(x,-.4,z),(x,.34,z)],[.06,.05],velho('#5d4433'),MAD,6); no(m,(x,.2,z),.062,2,(0,0,0))
    alga(m,.86,.9,.3,'#5f7a4a',4); m.eli((.13,.03,.1),(-.35,.165,.4),'#55704a',(.85,0,0,.6),am=.25,fr=9); m.c('b',0,0,.76,2.0,0,-1,.16); exporta(m)
def memoria():
    m=Modelo('v_conchas',.35,.6); cs=['#d8bfa4','#c79a86','#b9a88c','#a87a74','#d9cdb8','#8f8f86'] # montinho de conchas comidas
    m.eli((.56,.17,.47),(0,.02,0),lambda P,N:lin('#6b5e52')*(.8+.4*np.sin(P[:,0:1]*31)*np.sin(P[:,2:3]*27)),BARRO,am=.12,fr=6,sub=2)
    def vieira(T,s,c): # concha em leque com nervuras
        bm=bmesh.new(); a0=bm.verts.new(T@Vector((-s*.16,0,0))); b0=bm.verts.new(T@Vector((s*.16,0,0))); L1=[];L2=[]
        for k in range(7): a=(k/6-.5)*2.5; z=.05*s*(1 if k%2 else -1); L1.append(bm.verts.new(T@Vector((math.sin(a)*s*.6,s*.12+math.cos(a)*s*.55,s*.26+z)))); L2.append(bm.verts.new(T@Vector((math.sin(a)*s*(1.02+.05*(k%2)),s*.1+math.cos(a)*s*1.02,s*.1+z*1.6))))
        for k in range(6): bm.faces.new([L1[k],L2[k],L2[k+1],L1[k+1]]); bm.faces.new([a0 if k<3 else b0,L1[k],L1[k+1]])
        bm.faces.new([a0,L1[3],b0]); o=T@Vector((0,0,0)); c0=lin(c); m.add(finaliza(bm,lambda P,N:c0*(.62+.5*np.clip(np.linalg.norm(P-np.array(o),axis=1)[:,None]/s,0,1))*(.9+.16*np.sin(np.linalg.norm(P-np.array(o),axis=1)[:,None]/s*22)),(.4,0,0,.15),28,[('SOLIDIFY',dict(thickness=.008))]))
    for i in range(34): # assentadas na encosta do monte, viradas para fora
        r=math.sqrt((i+.5)/34)*.97; a=i*2.4; q=Vector((math.cos(a)*r*.56,.02+.17*math.sqrt(1-r*r),math.sin(a)*r*.47)); n=Vector((q.x/.31,(q.y-.02)/.05+.35,q.z/.22)).normalized(); n=(n+Vector((R.gauss(0,.25),R.gauss(0,.2),R.gauss(0,.25)))).normalized(); s=R.uniform(.085,.135); T=Matrix.Translation(q-n*.02)@Vector((0,0,1)).rotation_difference(n).to_matrix().to_4x4()@Matrix.Rotation(R.uniform(0,TAU),4,'Z')@Matrix.Translation((0,-s*.6,0)); vieira(T,s,R.choice(cs))
    m.torno([(.11,0),(.09,.07),(.055,.15),(.025,.23),(0,.28)],listras('#c9a08a','#8f6a5c',passo=.045),(.35,0,0,.2),pos=(.12,.2,.03),rot=(25,20,-62),seg=10,ell=.9); m.c('c',0,0,.5,-1,.2); exporta(m)
    m=Modelo('v_altar',.5,.6) # dos que não voltaram: proa fincada como nicho, um remo por pessoa, velas em conchas
    pf=lambda s,t:Vector((s*(.52*math.cos(t*1.35)**.75),t*1.78,-.2-.12*math.sin(t*2.6)+(0 if s else -.2)))
    for s in(-1,1):
        for j in range(6):
            t0,t1=j/6,(j+1)/6; a,b,c,d=pf(s,t0)+Vector((0,0,.34)),pf(s,t1)+Vector((0,0,.34*(1-t1*.55))),pf(0,t1),pf(0,t0); bm=bmesh.new(); bm.faces.new([bm.verts.new(q) for q in(a,b,c,d)]); m.add(finaliza(bm,velho(['#5f7a74','#4f6a68','#6b5a48'][j%3],.12),MAD,30,[('SOLIDIFY',dict(thickness=.045,offset=0))]))
        m.tubo([pf(s,t)+Vector((0,0,.34*(1-t*.55))) for t in(0,.3,.6,.85,1)],[.05,.05,.046,.04,.03],velho(ESC),MAD,6)
    m.tubo([pf(0,t) for t in(-.12,.3,.6,1.02,1.1)],[.06,.06,.055,.045,.02],velho(ESC),MAD,6); simbolo(m,(0,1.2,0),.17,.0); tab(m,(1.02,.06,.46),(0,.42,.08),MD); m.funde([pedra(m,(.24,.24,.2),(x,.14,.08),'#757c74',am=.12,fr=4) for x in(-.36,.36)],.07,120,0,ang=35)
    for i,(x,z) in enumerate(((-.36,.16),(-.12,.2),(.14,.17),(.36,.2),(.0,.02))): m.torno([(0,.45),(.05,.455),(.085,.49),(.08,.495)],listras('#d8bfa4','#b58f7a',passo=.012),(.35,0,0,.2),pos=(x,0,z),seg=9,ond=.06,nond=4); h=.07+.03*(i%3); m.tubo([(x,.46,z),(x,.46+h,z)],.018,'#e6dcc2',(.5,0,0,0),6); m.torno([(0,.055),(.014,.018),(.009,0)],'#ffc27a',GLOW(.9),pos=(x,.465+h,z),seg=5)
    for x,z,a,c in((-.78,.0,-7,VERM),(-.98,.12,-13,'#c9b894'),(.8,.02,6,TURQ),(1.0,.1,14,'#8f8a7a')): remo(m,(x,-.15,z),(x+math.sin(math.radians(a))*1.5,1.42,z-.1),c,.026)
    m.box((.2,.13,.02),(-.24,.53,.0),MC,MAD,rot=(-14,8,0),bev=.004); m.torno([(.06,-.02),(.09,0),(.06,.02)],'#a89468',PALHA,pos=(.27,.47,.03),seg=9); corda(m,[(-.86,1.05,.03),(-.4,.9,.2),(0,.86,.22),(.4,.9,.2),(.9,1.05,.03)],.01); [m.poli([(-.05,0),(.05,0),(.0,-.13)],.006,var(R.choice([VERM,LONA,TURQ]),.1),PANO,pos=(x,.9+.35*abs(x)**2*.45,.2-.1*abs(x))) for x in(-.6,-.38,-.14,.12,.36,.58)]
    m.c('b',0,.02,.58,.36,0,-1,1.6); exporta(m)
def tudo(): cercas(); horta(); moveis(); pesca(); oficina(); banca(); poco(); luzes(); placas(); caminho(); memoria()
