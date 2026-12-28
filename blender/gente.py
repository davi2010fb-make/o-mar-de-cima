from lib import *
def esp(pts): return pts+[(-x,y,z) for x,y,z in pts]
class Corpo(Modelo):
    def fx(s,osso,*chs):
        if not hasattr(s,'fixo'): s.fixo={}
        for c in chs: s.fixo[id(c)]=osso
        s._g=getattr(s,'_g',[])+list(chs); return chs[0]
OSS=lambda h=1:[('quadril',None,(0,.98,0),(0,1.08,0),.1),('barriga','quadril',(0,1.08,0),(0,1.2,0),.095),('tronco','barriga',(0,1.2,0),(0,1.4,0),.12),('pescoco','tronco',(0,1.46,-.012),(0,1.53,.005),.05),('cabeca','pescoco',(0,1.545,.005),(0,1.68,.01),.09)]+[o for L,x in(('E',1),('D',-1)) for o in(('ov'+L,'tronco',(x*.035,1.425,-.01),(x*.14,1.43,-.012),.05),('br'+L,'ov'+L,(x*.172,1.42,-.01),(x*.215,1.16,-.012),.045),('an'+L,'br'+L,(x*.215,1.155,-.012),(x*.235,.93,.012),.036),('mao'+L,'an'+L,(x*.237,.905,.015),(x*.24,.835,.022),.03),('dd'+L,'mao'+L,(x*.239,.822,.022),(x*.222,.768,.026),.012),('co'+L,'quadril',(x*.088,.94,0),(x*.1,.53,.006),.075),('ca'+L,'co'+L,(x*.1,.51,.004),(x*.104,.12,-.022),.05),('pe'+L,'ca'+L,(x*.104,.095,-.02),(x*.108,.035,.06),.04),('dp'+L,'pe'+L,(x*.108,.03,.078),(x*.112,.028,.15),.03))]
def rosto(m,pele,cab,olho='#2fb7b0',f=1.0,velho=0,labio=None):
    P=(.5,0,0,.03); e=lambda r,p,rot=(0,0,0):m.eli(r,p,pele,P,rot,sub=3)
    a=[e((.077,.095,.094),(0,1.655,-.012)),e((.0665,.075,.072),(0,1.605,.022)),e((.046,.042,.052),(0,1.562,.04)),e((.02,.017,.02),(0,1.545,.077)),
       e((.056,.028,.032),(0,1.672,.056)),m.tubo([(0,1.66,.082),(0,1.635,.09),(0,1.612,.101)],[.0085,.009,.0105],pele,P,10),e((.0115,.009,.0105),(0,1.606,.102)),
       e((.025,.0165,.0165),(0,1.5715,.0795)),e((.017,.006,.007),(0,1.5765,.0935)),e((.0155,.0065,.0075),(0,1.5665,.0925))]
    for x in(-1,1): a+=[e((.031,.027,.03),(x*.037,1.609,.046)),e((.0075,.006,.0085),(x*.0115,1.604,.0935)),e((.007,.0235,.0145),(x*.0755,1.632,-.008),(0,0,-x*8)),e((.02,.034,.04),(x*.043,1.582,.016)),e((.025,.007,.012),(x*.033,1.6605,.0725),(0,0,-x*5)),e((.022,.006,.0095),(x*.033,1.6225,.0725))]
    # cavidade ocular: comprime a malha depois
    c=m.funde(a+[m.tubo([(0,1.42,-.018),(0,1.5,-.014),(0,1.56,-.006)],[.056,.047,.05],pele,P,14)],.006,int(5600*f),9,ang=80); 
    V=c[0]; 
    for x in(-1,1):
        d=np.sqrt(((V[:,0]-x*.033)/.0245)**2+((V[:,1]-1.6415)/.0148)**2); k=np.clip(1-d,0,1)**.7*(V[:,2]>.04); V[:,2]-=k*.022
        c[2][(d<1.25)&(V[:,2]>.03)]*=.86
    L=lin(labio) if labio else lin(pele)*.6+np.array([.12,.015,.02]); m.fx(('pescoco','cabeca','tronco'),c)
    zf=lambda x,y:float(V[np.argmin((V[:,0]-x)**2+(V[:,1]-y)**2+(V[:,2]<.04)*9)][2]); LM=(.38,0,0,0)
    m.fx('cabeca',m.tubo([(x,1.5755-.0012*(abs(x)<.004)-abs(x)*.12,zf(x,1.5755)-.0012) for x in(-.0225,-.015,-.007,0,.007,.015,.0225)],[.0008,.0028,.0038,.0034,.0038,.0028,.0008],L*.85,LM,8),m.tubo([(x,1.5685+abs(x)*.16,zf(x,1.5685)-.001) for x in(-.0215,-.013,-.006,0,.006,.013,.0215)],[.0008,.0034,.0046,.0049,.0046,.0034,.0008],L,LM,8),m.tubo([(x,1.5722,zf(x,1.5722)+.0022) for x in(-.02,-.01,0,.01,.02)],[.0005,.0011,.0012,.0011,.0005],L*.3,LM,5))
    ch=np.clip(1-np.sqrt(((np.abs(V[:,0])-.047)/.022)**2+((V[:,1]-1.607)/.016)**2),0,1)*(V[:,2]>.05); c[2][:]=c[2]*(1+ch[:,None]*np.array([.28,-.06,-.05]))
    o=[]
    for x in(-1,1):
        o+=[m.eli((.0182,.0182,.0175),(x*.0325,1.6415,.0635),'#efe9e0',(.12,0,0,0),sub=3),m.eli((.0098,.0098,.004),(x*.0318,1.6415,.0788),olho,(.08,0,.05,0)),m.eli((.005,.005,.0025),(x*.0318,1.6415,.0815),'#05070a',(.05,0,0,0)),m.eli((.0021,.0021,.001),(x*.0318+.0036,1.6455,.0835),'#ffffff',GLOW(.12),sub=1)]
        o+=[m.tubo([(x*.0135,1.639,.0755),(x*.022,1.6525,.0805),(x*.036,1.6555,.079),(x*.052,1.6455,.066),(x*.058,1.65,.061)],[.0012,.0024,.003,.0024,.0008],'#120b0c',PELE,5),m.tubo([(x*.0125,1.6695,.0835),(x*.024,1.6755,.0835),(x*.038,1.6765,.078),(x*.055,1.669,.063)],[.0026,.0042,.0036,.0012],cab,PANO,6)]
        o+=[m.eli((.0205,.0098,.0192),(x*.0327,1.6528,.0628),lin(pele)*.88,(.5,0,0,0),(-14,0,-x*5),sub=3),m.eli((.0198,.0052,.0186),(x*.0327,1.6272,.0628),lin(pele)*.95,(.5,0,0,0),sub=3)]
    m.ossos+=[('x_oE','cabeca',(.0357,1.6337,.0699),(.0357,1.6337,.09),.01),('x_oD','cabeca',(-.0357,1.6337,.0699),(-.0357,1.6337,.09),.01),('x_pal','cabeca',(0,1.6337,.0695),(0,1.6337,.09),.01)]
    for i,L in ((0,'D'),(1,'E')):
        q=o[i*8:i*8+8]; m.fx('x_o'+L,*q[:4]); m.fx('cabeca',q[4],q[5],q[7]); m.fx('x_pal',q[6])
def maos(m,cor,osso=True,pele2=None):
    for L,x in(('E',1),('D',-1)):
        X=x*.239; a=[m.eli((.017,.042,.034),(X,.862,.018),cor),m.eli((.018,.026,.026),(X,.9,.014),cor)]
        for i,(l,z) in enumerate(((.066,-.01),(.076,.008),(.073,.026),(.058,.042))): a.append(m.tubo([(X,.828,z),(X-x*.004,.828-l*.5,z+.002),(X-x*.016,.828-l*.88,z+.004),(X-x*.024,.828-l,z+.004)],[.0092,.0086,.0076,.005],cor,PELE,7))
        a.append(m.tubo([(X-x*.004,.88,.042),(X-x*.012,.852,.064),(X-x*.018,.828,.07)],[.0105,.0095,.007],cor,PELE,7)); m.fx(('mao'+L,'dd'+L),m.funde(a,.0052,1000,2,ang=75))
def fita(m,pts,w,cor,ossos,esp_=.006,lado=(1,0,0),mat=PANO,fim=.7):
    bm=bmesh.new(); g=[]; n=len(pts); l=Vector(lado)
    for i,p in enumerate(pts): t=i/(n-1); ww=w*(1-(1-fim)*t); g.append([bm.verts.new(Vector(p)+l*ww*u+Vector((0,0,-abs(u)*.012))) for u in(-1,-.5,0,.5,1)])
    [bm.faces.new([g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]]) for i in range(n-1) for j in range(4)]
    c=m.add(finaliza(bm,cor,mat,70,[('SOLIDIFY',dict(thickness=esp_))])); m.fx(ossos,c); return c
def corpo_base(m,s,larg=1.0,busto=.5,tris=9000,luva=None,bota=None,pele=None,vox=.0115):
    """s: dict de cores"""
    T=s['traje'];T2=s['traje2'];CA=s['calca'];B=s['bota']; mt=s.get('mt',(.5,0,0,.18))
    e=lambda r,p,c,rot=(0,0,0),mat=None:m.eli(r,p,c,mat or mt,rot,sub=3); W=larg
    a=[e((.13*W,.1,.1),(0,1.33,-.012),T),e((.105*W,.085,.082),(0,1.2,-.004),T2),e((.118*W,.075,.09),(0,1.085,-.004),T2),e((.142*W,.09,.1),(0,1.0,-.008),CA),m.tubo([(0,1.38,-.02),(0,1.45,-.016)],[.075,.055],T,mt,14)]
    for x in(-1,1):
        a+=[e((.075,.05,.062),(x*.105*W,1.41,-.018),T,(0,0,-x*18)),e((.062,.075,.045),(x*.07,1.38,-.075),T),e((.052+.006*busto,.05,.03+.034*busto),(x*.058*W,1.318,.068),T),e((.078,.078,.075),(x*.066*W,.965,-.05),CA)]
        lx=.09*W; a+=[m.tubo([(x*lx,.97,-.004),(x*(lx+.006),.82,.008),(x*(lx+.01),.66,.01),(x*(lx+.012),.52,.008)],[.088*W,.084*W,.068,.055],CA,mt,16),e((.05,.055,.053),(x*(lx+.012),.505,.016),CA)]
        cx=x*(lx+.014); a+=[m.tubo([(cx,.5,.004),(cx,.4,-.014),(cx,.27,-.014),(cx,.12,-.02)],[.049,.056,.045,.036],CA,mt,14),e((.038,.075,.036),(cx,.375,-.032),CA)]
    if busto<.1: a+=[e((.128*W,.13,.1),(0,1.2,-.004),T2),e((.13*W,.1,.098),(0,1.08,-.004),T2)]
    m.fx(('quadril','barriga','tronco','coE','coD','caE','caD','ovE','ovD'),m.funde(a,vox,tris,3,ang=80))
    for L,x in(('E',1),('D',-1)):
        sx=.172*W; o=x*(sx-.172); mg=s.get('manga',T); ab=s.get('ante',T2)
        b=[e((.06,.066,.06),(x*sx,1.4,-.012),mg),m.tubo([(x*sx,1.41,-.012),(x*.198+o,1.28,-.012),(x*.214+o,1.165,-.012)],[.055,.046,.038],mg,mt,14),e((.033,.055,.034),(x*.2+o,1.27,.006),mg),m.tubo([(x*.214+o,1.17,-.012),(x*.224+o,1.07,-.004),(x*.235+o,.91,.013)],[.038,.042,.026],ab,mt,14)]
        m.fx(('tronco','ov'+L,'br'+L,'an'+L,'mao'+L),m.funde(b,.0095,1700,2,ang=80))
        cx=x*.104; f=[m.tubo([(cx,.4,-.014),(cx,.27,-.015),(cx,.13,-.02),(cx,.07,-.02)],[.062,.053,.045,.045],B,COURO,16),e((.042,.043,.05),(cx,.05,-.03),B),e((.043,.036,.075),(cx+x*.006,.045,.055),B),e((.041,.026,.05),(cx+x*.008,.034,.115),B)]
        m.fx(('ca'+L,'pe'+L,'dp'+L),m.funde(f,.0105,1300,2,ang=70)); m.fx('pe'+L,m.box((.074,.022,.16),(cx+x*.003,.011,-.004),s.get('sola','#15171a'),COURO,bev=.01,seg=2)); m.fx('dp'+L,m.box((.074,.022,.084),(cx+x*.005,.011,.112),s.get('sola','#15171a'),COURO,bev=.01,seg=2)); m.fx('ca'+L,m.torno([(.062,.385),(.069,.392),(.069,.418),(.061,.424)],s.get('det','#d9a441'),BRONZE if s.get('metal',1) else PANO,pos=(cx,0,-.014),seg=20))
def iuna():
    m=Corpo('iuna',.16,.62); m.ossos=OSS()+[('x_ca1','cabeca',(0,1.66,-.1),(0,1.52,-.15),.02),('x_ca2','x_ca1',(0,1.52,-.15),(0,1.36,-.17),.02),('x_ca3','x_ca2',(0,1.36,-.17),(0,1.2,-.17),.02)]+[('x_f%d%s'%(i,L),'tronco' if i==1 else 'x_f%d%s'%(i-1,L),(x*.05,1.44-.2*(i-1),-.105-.02*(i-1)),(x*.055,1.44-.2*i,-.105-.02*i),.03) for L,x in(('E',1),('D',-1)) for i in(1,2,3,4)]
    s=dict(traje='#123c46',traje2='#0c2a33',calca='#0f323c',bota='#241d22',manga='#123c46',ante='#0c2a33',det='#d8a24a'); corpo_base(m,s,.94,.62); pele='#9a6142'
    rosto(m,pele,'#e8e4da','#35d0c4')
    maos(m,'#1a1518')
    # cabelo claro: raspado nas laterais, topo volumoso e trança
    cb='#e9e3d4'; a=[m.eli((.074,.062,.088),(0,1.7,-.022),cb,PANO,sub=3)]
    for i in range(34):
        t=i/33; x=(t-.5)*.125; z0=.055+R.uniform(-.012,.012)-abs(x)*.35; h=.035+R.uniform(0,.022); lado=1 if x>-.02 else -1
        a.append(m.tubo([(x*.8,1.712,z0-.045),(x,1.738+h*.35-abs(x)*.35,z0),(x+lado*.018,1.725+h*.1-abs(x)*.5,z0+.036),(x+lado*.045,1.692-abs(x)*.5,z0+.04)],[.011,.0125,.009,.002],lin(cb)*R.uniform(.8,1.06),PANO,6)); 
    for i in range(26):
        x=R.uniform(-.05,.05); y=R.uniform(-.01,.012); a.append(m.tubo([(x,1.735-abs(x)*.6,.03),(x*1.05,1.745-abs(x)*.6+y,-.04),(x*.7,1.715+y,-.098),(x*.25,1.66,-.118)],[.009,.013,.012,.008],lin(cb)*R.uniform(.78,1.05),PANO,6))
    m.fx('cabeca',m.funde(a,.0044,5200,0,ang=60)); m.fx('cabeca',m.eli((.0785,.07,.09),(0,1.665,-.018),'#6f5a4c',(.8,0,0,.5),sub=3))
    br=[]
    for i in range(30):
        t=i/29; y=1.665-.47*t; z=-.118-.05*math.sin(t*2.2); br.append(m.eli((.0215*(1-.45*t),.017,.018*(1-.4*t)),((1 if i%2 else -1)*.0095*(1-.4*t),y,z),lin(cb)*(.82+.2*(i%3)/2),PANO,(0,0,(1 if i%2 else -1)*34),sub=1))
    m.fx(('cabeca','x_ca1','x_ca2','x_ca3'),m.funde(br,.0062,1500,0,ang=50)); [m.fx('x_ca3' if y<1.3 else 'x_ca1',m.torno([(.019*k,-.012),(.0235*k,0),(.019*k,.012)],'#d8a24a',BRONZE,pos=(0,y,z),seg=12)) for y,z,k in((1.625,-.136,1),(1.225,-.166,.75))]
    # tatuagem de sal no rosto e olho-vidro erguido na testa
    for x in(-1,1): m.fx('cabeca',m.torno([(.019,-.007),(.0265,-.004),(.0265,.007),(.021,.01)],'#d8a24a',BRONZE,pos=(x*.032,1.712,.082),rot=(66,x*10,0),seg=20,fecha=False),m.eli((.021,.005,.021),(x*.032,1.713,.086),'#49d9cf',(.05,0,.12,0),(66,x*10,0)))
    m.fx('cabeca',m.torno([(.0815,-.008),(.0845,0),(.0815,.008)],'#2a1c18',COURO,pos=(0,1.697,-.016),rot=(-8,0,0),seg=30,ell=1.13,fecha=False))
    # colete de cortiça e couro, peitoral de concha
    v=[(.118,1.075),(.114,1.14),(.128,1.22),(.158,1.29),(.162,1.335),(.15,1.39)]; m.fx(('barriga','tronco'),m.torno(v,grad('#5d3420','#7d4a2b',1.05,1.4),(.6,0,0,.5),seg=40,ell=.83,esp=.01,pos=(0,0,.004)))
    for i in range(5): m.fx(('barriga','tronco'),m.box((.036,.016,.012),(0,1.1+i*.05,[.106,.108,.114,.13,.145][i]),'#d8a24a',BRONZE,bev=.004))
    m.fx('tronco',m.funde([m.eli((.05,.05,.022),(.095,1.405,.045),'#efe3cf',(.35,0,0,.3)),m.eli((.034,.034,.03),(.085,1.41,.058),'#f3c9b2',(.3,0,0,.2))],.008,300,2)) 
    # cinto, bolsas, lâmina presa
    m.fx('quadril',m.torno([(.147,1.012),(.153,1.018),(.153,1.05),(.146,1.056)],'#3a221a',COURO,seg=34,ell=.76,pos=(0,0,-.006)),m.box((.05,.044,.016),(0,1.034,.114),'#d8a24a',BRONZE,bev=.007)); [m.fx('quadril',m.box((.062,.07,.036),(x,.995,z),'#5d3420',COURO,rot=(0,r,0),bev=.012,seg=2),m.box((.066,.028,.04),(x,1.02,z),'#3a221a',COURO,rot=(0,r,0),bev=.01)) for x,z,r in((.135,.045,65),(-.128,.055,-62),(.1,-.09,130))]
    m.fx('coD',m.torno([(.09,.8),(.0935,.808),(.0925,.835),(.0895,.842)],'#3a221a',COURO,pos=(-.095,0,.006),seg=22))
    # ombreira esquerda de coral, faixa cruzada
    m.fx('brE',m.funde([m.eli((.066,.04,.066),(.19,1.435,-.012),'#e5533d',(.45,0,0,.6),(0,0,-28),sub=3),m.eli((.06,.034,.06),(.208,1.395,-.012),'#c93f30',(.45,0,0,.6),(0,0,-28),sub=3)],.009,500,1),*[m.tubo([(.2+i*.006,1.46-i*.01,-.04+i*.03),(.232+i*.004,1.505-i*.012,-.045+i*.032),(.238,1.535-i*.02,-.05+i*.034)],[.011,.008,.003],'#ff8a5c',(.4,0,.04,.3),7) for i in range(3)])
    m.fx(('tronco','barriga'),m.tubo([(-.11,1.415,.052),(-.04,1.33,.15),(.05,1.21,.122),(.118,1.09,.062)],[.013,.0145,.0145,.013],'#e5533d',PANO,8),m.tubo([(-.11,1.42,-.07),(0,1.29,-.128),(.1,1.12,-.085)],[.013,.0145,.013],'#e5533d',PANO,8))
    # cachecol e duas pontas longas
    m.fx(('tronco','pescoco'),m.funde([m.torno([(.073,1.43),(.092,1.445),(.09,1.475),(.066,1.492)],'#e5533d',PANO,seg=26,ond=.05,nond=7,esp=.014,ell=.95,pos=(0,0,-.01)),m.tubo([(math.cos(t/12*TAU)*.086,1.462+.012*math.sin(t*1.3),math.sin(t/12*TAU)*.082-.01) for t in range(13)],[.018+.005*math.sin(t*2) for t in range(13)],'#f0674a',PANO,8,False)],.0085,900,1))
    for L,x in(('E',1),('D',-1)): fita(m,[(x*.05,1.455-.1*i,-.1-.011*i-.02*math.sin(i*.9)) for i in range(9)],.038,grad('#ffb27a','#e5533d',.68,1.0),('tronco','x_f1'+L,'x_f2'+L,'x_f3'+L,'x_f4'+L),fim=.62)
    # manopla do arpão (esquerda) e braçadeira
    g=[m.torno([(.047,1.09),(.052,1.1),(.049,1.0),(.043,.94),(.046,.93)],'#7f8d90',(.35,1,0,.35),pos=(.227,0,.0),seg=20),m.torno([(.0525,1.07),(.056,1.078),(.0525,1.086)],'#d8a24a',BRONZE,pos=(.227,0,.0),seg=20,fecha=False),m.tubo([(.275,1.1,.0),(.285,.9,.016)],[.017,.0155],'#4b585c',(.35,1,0,.3),12),m.torno([(0,.052),(.007,.03),(.013,.02),(.006,0),(.006,-.05)],'#e9eef0',ACO,pos=(.288,.875,.018),rot=(176,0,0),seg=8),m.torno([(.026,-.013),(.03,0),(.026,.013)],'#d8a24a',BRONZE,pos=(.277,1.06,.004),rot=(0,0,90),seg=18),m.eli((.011,.011,.011),(.262,1.0,.042),'#49d9cf',GLOW(.7))]; m.fx('anE',*g)
    m.fx('anD',m.torno([(.044,1.08),(.048,1.085),(.041,.96),(.037,.945)],'#5d3420',COURO,pos=(-.2275,0,.0),seg=18),*[m.torno([(.047-.003*i,1.065-i*.042),(.0505-.003*i,1.058-i*.042),(.0465-.003*i,1.05-i*.042)],'#d8a24a',BRONZE,pos=(-.2275,0,.002),seg=18,fecha=False) for i in range(3)])
    # costuras luminosas do traje
    for x in(-1,1): m.fx(('quadril','coE','coD','caE','caD'),m.tubo([(x*.165,.99,.0),(x*.176,.84,.006),(x*.165,.66,.008),(x*.156,.53,.006)],.0035,'#49d9cf',GLOW(.4),5))
    ajusta(m); exporta(m)
def ajusta(m,k=1.1,y0=1.5,dy=-.022):
    for c in m.cur['ch']:
        P=c[0]; t=np.clip((P[:,1:2]-y0+.02)/.05,0,1); f=getattr(m,'fixo',{}).get(id(c)); 
        if f in('cabeca','x_oE','x_oD','x_pal') or (isinstance(f,tuple) and ('cabeca' in f)): c[0]=np.where(P[:,1:2]>1.3,P*(1-t)+t*((P-np.array([0,y0,0]))*k+np.array([0,y0+dy,0])),P); m.fixo[id(c)]=f
def afogado(nome,cor,casaco,cap=0,arp=0):
    m=Corpo(nome,.18,.65); m.ossos=OSS()+[('x_s1E','quadril',(.09,1.0,-.03),(.13,.66,-.05),.06),('x_s1D','quadril',(-.09,1.0,-.03),(-.13,.66,-.05),.06)]
    s=dict(traje=casaco,traje2='#2b3135',calca='#2c3a3c',bota='#23211f',manga=casaco,ante='#5f7f78',det='#7d6a45',mt=(.8,0,0,.22)); corpo_base(m,s,1.14 if not cap else 1.2,0,4200,vox=.016); maos(m,'#6f938a')
    # escafandro de bronze com vigia acesa
    pt=lambda P,N:lin('#8d6a34')+(lin('#3f7f73')-lin('#8d6a34'))*np.clip(np.sin(P[:,0:1]*30+P[:,1:2]*22)*.5+.35,0,1); h=[m.eli((.135,.145,.135),(0,1.63,.0),pt,(.42,.85,0,.7),sub=3),m.torno([(.12,1.47),(.165,1.45),(.17,1.475),(.12,1.52)],pt,(.42,.85,0,.7),seg=26)]; m.fx('cabeca',h[0]); m.fx('tronco',h[1],*[m.eli(.012,(math.cos(a)*.155,1.468,math.sin(a)*.155),'#c79a4a',BRONZE,sub=1) for a in(i/8*TAU for i in range(8))])
    v=[m.torno([(.07,-.02),(.083,0),(.083,.02),(.066,.03)],'#b78a45',BRONZE,pos=(0,1.64,.118),rot=(90,0,0),seg=24,fecha=False),m.eli((.067,.067,.02),(0,1.64,.128),'#ff5a3a' if not cap else '#b86bff',GLOW(.75),sub=3)]+[m.box((.135,.009,.01),(0,1.64,.152),'#b78a45',BRONZE,rot=(0,0,r),bev=0) for r in(0,90)]; 
    for x in(-1,1): v+=[m.torno([(.036,-.02),(.046,0),(.046,.014),(.034,.02)],'#b78a45',BRONZE,pos=(x*.13,1.64,.01),rot=(0,0,-x*90),seg=16),m.eli((.012,.034,.034),(x*.143,1.64,.01),'#ff5a3a' if not cap else '#b86bff',GLOW(.4))]
    v+=[m.tubo([(0,1.76,-.04),(.03,1.8,-.12),(.02,1.68,-.2),(0,1.45,-.17)],.022,'#23292b',COURO,8)]; m.fx('cabeca',*v)
    for i in range(16): a=R.uniform(0,TAU); u=R.uniform(-.2,.9); q=math.sqrt(1-u*u); m.fx('cabeca',m.torno([(.004,.014),(.012,0)],'#d9cfb8',(.9,0,0,.5),pos=(math.cos(a)*q*.134,1.63+u*.143,-abs(math.sin(a)*q)*.134),rot=(-90+u*60,math.degrees(math.atan2(math.cos(a),-.4)),0),seg=6))
    # casaco rasgado
    f=lambda x,n:fita(m,[(x*.1,1.05-.06*i,.0) for i in range(8)],.0,casaco,(n,))
    m.fx(('quadril','x_s1E','x_s1D'),m.torno([(.15,1.05),(.19,.95),(.222,.8),(.255,.62)],grad(lin(casaco)*.5,casaco,.6,1.05),PANO,seg=34,ell=.82,ond=.07,nond=8,esp=.01)); m.fx('quadril',m.torno([(.158,1.03),(.166,1.04),(.166,1.075),(.157,1.085)],'#3a2a20',COURO,seg=28,ell=.8))
    m.fx('tronco',*[m.tubo([(-.13,1.42-.02*i,.05),(0,1.3-.07*i,.128),(.13,1.2-.05*i,.05)],.011,'#a89468',PALHA,6) for i in range(2)]); [m.fx('br'+L,m.funde([m.eli((.075,.05,.08),(x*.2,1.44,-.01),'#4a565a' if not cap else '#7d5a2a',(.5,.9,0,.6),(0,0,-x*24),sub=3),m.eli((.05,.02,.05),(x*.21,1.47,0),'#c98a7a',PEDRA,am=.2,fr=20)],.012,350,1)) for L,x in(('E',1),('D',-1))]
    if cap: 
        m.fx('cabeca',m.torno([(0,1.86),(.1,1.85),(.13,1.79),(.135,1.755)],'#1f2430',PANO,seg=20),m.torno([(.13,1.75),(.2,1.755),(.215,1.79),(.13,1.765)],'#1f2430',PANO,seg=26,ell=.8),m.torno([(.137,1.76),(.14,1.775),(.136,1.79)],'#d8a24a',BRONZE,seg=22)); [m.fx('tronco',m.tubo([(x*.17,1.46,0),(x*.2,1.44,.03),(x*.22,1.38,.04)],[.03,.025,.01],'#d8a24a',BRONZE,8)) for x in(-1,1)]
    if arp: m.fx('tronco',*[m.tubo([(-.08+i*.03,1.1,-.16),(-.04+i*.05,1.75,-.2)],.009,'#9aa7a8',ACO,5) for i in range(4)])
    exporta(m)
def mare():
    m=Corpo('mare',.25,.6); m.ossos=OSS()+[('x_s%d%s'%(i,L),'quadril' if i==1 else 'x_s%d%s'%(i-1,L),(x*.12,1.02-.3*(i-1),-.02-.06*(i-1)),(x*.18,1.02-.3*i,-.02-.06*i),.12) for L,x in(('E',1),('D',-1)) for i in(1,2,3)]+[('x_c%d'%i,'cabeca' if i==1 else 'x_c%d'%(i-1),(0,1.72-.26*(i-1),-.1-.05*(i-1)),(0,1.72-.26*i,-.1-.05*i),.08) for i in(1,2,3,4)]
    s=dict(traje='#dfe9e6',traje2='#a9c9c6',calca='#a9c9c6',bota='#e9e2d2',manga='#8f6a55',ante='#8f6a55',det='#d8a24a',mt=(.4,0,0,.12)); corpo_base(m,s,.96,.6,7000); rosto(m,'#8f6a55','#dff5f2','#ffc062'); maos(m,'#8f6a55')
    a=[m.eli((.084,.082,.095),(0,1.69,-.02),'#dff5f2',PANO,sub=3)]
    for i in range(60):
        t=R.uniform(-1,1); x0=t*.07; l=R.uniform(.7,1.05); a.append(m.tubo([(x0,1.75-abs(t)*.05,-.01),(x0*1.6,1.68,-.1),(x0*2.1+math.sin(i)*.02,1.68-.42*l,-.17),(x0*2.7+math.sin(i*2)*.05,1.68-.95*l,-.24)],[.014,.02,.016,.003],lin(R.choice(['#dff5f2','#9fdcd6','#6fc3c6']))*R.uniform(.85,1.1),PANO,6))
    m.fx(('cabeca','x_c1','x_c2','x_c3','x_c4'),m.funde(a,.0095,5200,0,ang=55))
    for i in range(9): t=(i-4)/4; h=.2-.08*abs(t); an=t*1.35; bx,bz=math.sin(an)*.085,math.cos(an)*.09-.01; m.fx('cabeca',m.tubo([(bx,1.735,bz),(bx*1.35,1.735+h*.5,bz*1.1),(bx*1.6+R.uniform(-.02,.02),1.735+h,bz*1.0)],[.011,.008,.002],'#ff8a5c',(.4,0,.12,.4),7),m.tubo([(bx*1.35,1.735+h*.5,bz*1.1),(bx*1.75,1.735+h*.72,bz*1.25)],[.007,.002],'#ff8a5c',(.4,0,.12,.4),6))
    cs=lambda P,N:lin('#e9f3f0')+(lin('#1f7f8a')-lin('#e9f3f0'))*np.clip((1.05-P[:,1:2])/1.0,0,1)**1.3
    for k,(r0,r1) in enumerate(((.33,.0),(.4,.02))): m.fx(('quadril','x_s1E','x_s1D','x_s2E','x_s2D','x_s3E','x_s3D'),m.torno([(.145,1.06),(.18+.02*k,.9),(.25+.03*k,.6),(.36+.05*k,.3),(.5+.08*k,.06+.1*k)],cs,(.5,0,.02,.15),seg=54,ell=.9,ond=.1,nond=11+k*3,esp=.008,pos=(0,0,-.03)))
    m.fx('tronco',*[m.tubo([(-.1,1.44-.03*i,.03),(0,1.36-.04*i,.13),(.1,1.44-.03*i,.03)],.006,'#d8a24a',BRONZE,6) for i in range(3)],m.eli((.03,.036,.018),(0,1.31,.128),'#ffc062',GLOW(.8),sub=3)); ajusta(m); exporta(m)
def moradores():
    for n,pele,cab,t,c2,v in(('baltazar','#7a4c33','#d9d4c8','#3d4f5c','#7d4a2b',1),('lia','#b07a55','#5a2c1c','#c9803a','#5b3d5e',0),('caique','#8a5638','#1d130d','#2f6f66','#3a2f28',0)):
        m=Corpo(n,.18,.6); m.ossos=OSS(); corpo_base(m,dict(traje=t,traje2=t,calca=c2,bota='#33231a',manga=t,ante=pele,mt=(.88,0,0,.18),metal=0,det='#e9ddc2'),1.06,.45 if n=='lia' else 0,4500,vox=.015); rosto(m,pele,cab,'#4a2a14',.5); maos(m,pele)
        a=[m.eli((.082,.075,.093),(0,1.692,-.02),cab,PANO,sub=3)]+[m.eli(R.uniform(.016,.028),(R.uniform(-.075,.075),1.72+R.uniform(-.03,.035),R.uniform(-.1,.05)),cab,PANO,sub=1) for _ in range(46)]
        if n=='lia': a+=[m.tubo([(x*.06,1.7,-.06),(x*.09,1.56,-.07),(x*.085,1.42,-.05)],[.035,.034,.012],cab,PANO,8) for x in(-1,1)]
        m.fx('cabeca',m.funde(a,.0095,1300,1,ang=55))
        if v: b=[m.eli((.052,.05,.03),(0,1.55,.07),cab,PANO),m.eli((.036,.06,.024),(0,1.49,.07),cab,PANO),m.eli((.034,.01,.014),(0,1.594,.1),cab,PANO)]; m.fx('cabeca',m.funde(b,.009,500,1)); m.fx('cabeca',m.torno([(0,1.8),(.07,1.795),(.095,1.75),(.099,1.7),(.15,1.7),(.099,1.695)],'#2c3a44',PANO,seg=24)); m.fx('tronco',m.torno([(.17,1.38),(.15,1.44),(.09,1.47)],'#7d4a2b',PANO,seg=24,ell=.8,esp=.012))
        else: m.fx(('tronco','pescoco'),m.torno([(.07,1.44),(.092,1.455),(.07,1.485)],'#e9ddc2',PANO,seg=20,esp=.012))
        m.fx(('quadril','coE','coD'),m.torno([(.16,1.06),(.182,.98),(.205,.84)],t,PANO,seg=30,ell=.8,ond=.04,esp=.01)); m.fx('quadril',m.torno([(.155,1.03),(.162,1.045),(.155,1.065)],'#33231a',COURO,seg=24,ell=.8)); ajusta(m); exporta(m)
def tudo(): iuna(); afogado('afogado','#5f7f78','#46545a'); afogado('arpoador','#5f7f78','#5a4a3a',arp=1); afogado('capitao','#5f7f78','#3a2340',cap=1); mare(); moradores()
