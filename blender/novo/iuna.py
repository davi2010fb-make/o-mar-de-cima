from materiais import *
OLHO=(.0335,1.6345,.0655); RO=.0205; FOCO=[((0,1.608,.085),(.075,.07,.07),1.05)]
def ruido_pincel(P,f=60): return (fbm(P*V(1,.35,1),f,3)-.5)
def perto(P,q,r): return np.clip(1-np.linalg.norm((P-V(*q))/V(*r),axis=1),0,1)
def cabeca():
    x,y,z=OLHO
    f=junta([eli((0,1.672,-.014),(.0805,.098,.099)),eli((0,1.614,.018),(.061,.072,.073)),eli((.034,1.604,.044),(.0315,.027,.031)),
        tubo([(.062,1.608,-.012),(.049,1.573,.012),(.026,1.5545,.044),(0,1.550,.061)],[.019,.017,.0145,.016]),eli((0,1.5515,.0715),(.0175,.015,.0155)),
        tubo([(.004,1.6585,.0815),(.024,1.6655,.0815),(.046,1.6625,.066),(.063,1.65,.044)],[.0085,.0095,.0085,.006]),
        tubo([(0,1.659,.0835),(0,1.64,.0895),(0,1.622,.0975),(0,1.6095,.1035)],[.0085,.0078,.009,.0112]),eli((.0115,1.6065,.0925),(.0088,.0072,.0105)),
        eli((0,1.572,.0775),(.0265,.0185,.0165)),tubo([(0,1.40,-.03),(0,1.47,-.024),(0,1.55,-.016)],[.05,.0405,.044],24)],[0,.05,.03,.022,.02,.016,.014,.009,.014,.03])
    f=corta(f,eli((x,y,z),(RO+.0019,)*3),.0045)                       # órbita
    f=junta([f,tubo([(x-.0195,y-.0015,z+.0118),(x-.0115,y-.0105,z+.0172),(x+.002,y-.0132,z+.0184),(x+.0135,y-.0105,z+.0148),(x+.0205,y-.0045,z+.0088),(x+.0225,y+.002,z+.0045)],[.0020,.0024,.0026,.0025,.0024,.0018])],.005) # pálpebra de baixo
    f=junta([f,tubo([(0,1.5768,.0925),(.0062,1.5792,.0925),(.014,1.5766,.0885),(.0225,1.5736,.0795)],[.0042,.0047,.0039,.0016]),tubo([(0,1.5658,.0918),(.008,1.5660,.0905),(.016,1.5690,.0855),(.022,1.5728,.0795)],[.0064,.0060,.0042,.0014])],.0045)
    f=corta(f,tubo([(0,1.5716,.0985),(.009,1.5722,.0970),(.015,1.5727,.0925),(.0205,1.5738,.0850)],[.0012,.0011,.0009,.0002]),.003)
    f=corta(f,eli((.0072,1.6005,.0985),(.0032,.0026,.0045)),.003); f=corta(f,tubo([(0,1.599,.0975),(0,1.585,.0935)],[.0022,.0018]),.006)
    o=corta(junta([eli((.0785,1.63,-.012),(.0078,.0295,.0185),(8,-18,-10)),tubo([(.077,1.612,.0),(.0845,1.638,-.004),(.0865,1.655,-.017),(.085,1.64,-.031),(.08,1.612,-.02),(.0745,1.601,-.006)],[.0032,.0036,.0038,.0036,.004,.0045])],.006),eli((.0865,1.634,-.011),(.0055,.0165,.0095),(8,-18,-10)),.004)
    return espelha(junta([f,o],.007))
def pinta_pele(c,b='#9d6344'):
    P=c.P; A=P.copy(); A[:,0]=np.abs(A[:,0]); x=base(c,b,'#5a2a22','#bf8259',.75,55)
    for q,r,co,t in(((.045,1.604,.06),(.03,.024,.04),'#b8543c',.55),((0,1.608,.105),(.016,.014,.02),'#b4523b',.5),((.08,1.63,-.01),(.02,.035,.03),'#a5452f',.5),((0,1.69,.08),(.05,.03,.04),'#b57a55',.35),((0,1.555,.07),(.03,.02,.03),'#ad6b4c',.3)): x=mix(x,np.broadcast_to(lin(co),x.shape),ss(0,1,perto(A,q,r))*t)
    X,Y,Z=OLHO; e=perto(A,(X,Y,Z+.012),(.03,.022,.03)); x=mix(x,np.broadcast_to(lin('#4a201c'),x.shape),ss(.05,.7,e)*.6)
    d=np.minimum(tubo([(0,1.5768,.0925),(.0062,1.5792,.0925),(.014,1.5766,.0885),(.0225,1.5736,.0795)],[.0041,.0046,.0038,.0014])(A),tubo([(0,1.5658,.0918),(.008,1.5660,.0905),(.016,1.5690,.0855),(.022,1.5728,.0795)],[.0063,.0059,.0041,.0012])(A)); lb=ss(.0014,-.0006,d); x=mix(x,np.broadcast_to(lin('#8a3a34'),x.shape)*(1+.25*ruido_pincel(P,300)[:,None]),lb*.85); x=x*(1-.6*ss(.0018,.0002,np.abs(A[:,1]-1.5716-A[:,0]*.09)+np.maximum(0,A[:,0]-.024)*.5)*(A[:,2]>.074))[:,None]
    # sardas e marcas de sal (três riscos claros sob cada olho, tradição de quem mergulha)
    w=worley(P,260)[0]; x=x*(1-.28*ss(.28,.12,w)*ss(0,.6,perto(A,(.03,1.612,.075),(.04,.022,.05))))[:,None]
    for i,(px,py) in enumerate(((.026,1.6085),(.0355,1.6075),(.045,1.608))): m=ss(.0014,.0004,np.hypot((A[:,0]-px-(A[:,1]-py)*.25),np.maximum(np.abs(A[:,1]-py)-(.0048-.0008*i),0)))*(A[:,2]>.03); x=mix(x,np.broadcast_to(lin('#cfe9e2'),x.shape),m*.85)
    # nuca e laterais raspadas
    cab=ss(1.668,1.682,A[:,1]+np.clip(-A[:,2],-.03,.1)*.62+A[:,0]*.1)*ss(.074,.05,A[:,2]-A[:,0]*-.1); pt=.55+.45*ss(.55,.2,worley(P*V(1,.6,1),520)[0]); x=mix(x,np.broadcast_to(lin('#b9ac9c'),x.shape)*(.62+.5*pt)[:,None],cab*.85*(1-ss(.0,.5,perto(A,(.08,1.63,-.012),(.022,.036,.03)))))
    return x,np.clip(.52-.16*lb+.12*cab+.1*ruido_pincel(P,120),.2,1),0,0
def det_pele(P): return -.00003*ss(.5,.1,worley(P,520)[0])+.0002*(fbm(P,120,2)-.5)
def olhos(iris=('#0f6d70','#5ff0de','#06282c'),leite=None,pp=None):
    o=[]; X,Y,Z=OLHO
    for s,L in((1,'E'),(-1,'D')):
        cx=X*s; g=eli((cx,Y,Z),(RO,RO,RO)); g=junta([g,eli((cx+s*.0004,Y,Z+.0112),(.0105,.0105,.0105))],.004)
        def pinta(c,cx=cx,s=s):
            d=np.hypot(c.P[:,0]-(cx+s*.0004),c.P[:,1]-Y); a=np.arctan2(c.P[:,1]-Y,c.P[:,0]-cx); fr=c.P[:,2]>Z; x=np.broadcast_to(lin('#e9e2d6'),c.P.shape).copy(); x=mix(x,np.broadcast_to(lin('#c98d7c'),x.shape),ss(.012,.02,np.abs(c.P[:,0]-cx))*.5)
            i=ss(.0109,.0101,d)*fr; st=.5+.5*np.sin(a*26+fbm(c.P,500,2)*9); ir=mix(np.broadcast_to(lin(iris[0]),x.shape),np.broadcast_to(lin(iris[1]),x.shape),np.clip(ss(.0095,.004,d)*.75+st*.25-ss(.0,.009,c.P[:,1]-Y+.001)*.35,0,1)); ir=mix(ir,np.broadcast_to(lin(iris[2]),x.shape),ss(.0088,.0104,d)); x=mix(x,ir,i); x=mix(x,np.broadcast_to(lin('#020507'),x.shape),ss(.0048,.0041,d)*fr)
            x=mix(x,np.broadcast_to(lin('#b9c4c4'),x.shape),(leite==s)*.78*ss(.0125,.0095,d)*fr); b=np.maximum(ss(.0024,.0017,np.hypot(c.P[:,0]-cx-.0042,c.P[:,1]-Y-.0044)),ss(.0013,.0008,np.hypot(c.P[:,0]-cx+.0036,c.P[:,1]-Y+.0038)))*fr; x=mix(x,np.ones_like(x),b); x*=(1-.45*ss(.002,.0125,c.P[:,1]-Y))[:,None]*(1-b[:,None])+b[:,None]; return x,.07,0,np.maximum(b*.22,i*.05)*(leite!=s)
        o.append(Peca('olho'+L,g,pinta,'x_o'+L,.0022,260,dens=1.9,ao=False))
        # pálpebra de cima com espessura, dobra e cílios
        pe=inter(casca(eli((cx,Y,Z),(RO+.0006,)*3),.0026),lambda P,cx=cx,s=s:(Y+.0072-((P[:,0]-cx)*s*.02)-9.*(P[:,0]-cx-s*.002)**2*1.0-(P[:,2]-Z)*.0)-P[:,1]+0*P[:,2],.0016); pe=inter(pe,lambda P:(Z-.004)-P[:,2],.002)
        o.append(Peca('palpebra'+L,pe,(pp or pinta_palp),'x_pal',.0013,300,dens=1.3))
        ci=[]
        zf=lambda px,py,r=RO+.0032:Z+math.sqrt(max(1e-6,r*r-(px-cx)**2-(py-Y)**2))
        li=[(cx-s*.0185,Y+.0035),(cx-s*.012,Y+.0066),(cx-s*.002,Y+.0078),(cx+s*.009,Y+.0068),(cx+s*.0172,Y+.0035),(cx+s*.0215,Y+.0042)]; p3=[(a,b,zf(a,b) if abs(a-cx)<.02 else Z+.0065) for a,b in li]; p3[-1]=(cx+s*.0245,Y+.0072,Z+.0055)
        o.append(Peca('cilio'+L,tubo(p3,[.0009,.0016,.002,.0021,.0018,.0005]),lambda c:(np.broadcast_to(lin('#1a0f12'),c.P.shape),.5,0,0),'x_pal',malha=tubo_malha(p3,[.0009,.0016,.002,.0021,.0018,.0004],6,3,1.),dens=.6))
    return o
def pinta_palp(c): x,r,m,e=pinta_pele(c); return x*.86,r,m,e
def sobrancelhas(pele):
    o=[]
    for s in(1,-1):
        L=[]
        for i in range(10):
            t=i/9; q=projeta(pele,V([s*(.0105+.043*t),1.6640+.0078*math.sin(t*2.35)-.004*t,.09-.026*t*t],[s*(.016+.043*t),1.6665+.0070*math.sin(t*2.35)-.0055*t,.089-.031*t*t],[s*(.0225+.042*t),1.6668+.0060*math.sin(t*2.35)-.0085*t,.086-.037*t*t]),5); q=q+gradiente(pele,q)*V([.0006],[.0011],[.0004]); L.append(tubo(q,[.0016,.0022-.0006*t,.0004],3))
        o.append(Peca('sobrancelha',junta(L,.0014),lambda c:pinta_cab(c,'#8d8078','#3b2c2c','#d8ccba'),'cabeca',.001,240,det=lambda P:.00018*np.sin(P[:,0]*2600+P[:,1]*1500),dens=1.2))
    return o
def pinta_cab(c,b='#ddd5c2',s='#6f6a72',l='#fffaf0'):
    f=fbm(c.P*V(1,.22,1),420,3); x=mix(np.broadcast_to(lin(b),c.P.shape),np.broadcast_to(lin(l),c.P.shape),np.clip(ss(.45,.75,f)+np.clip(c.cv,0,1)*.5,0,1)*.7); x=mix(x,np.broadcast_to(lin(s),x.shape),np.clip((1-c.ao)*1.1+ss(.5,.25,f)*.4+np.clip(-c.cv,0,1)*.5,0,.9)); return x,.55+.2*(1-f),0,0

# ================= corpo =================
OSSOS=__import__('gente_ossos').OSSOS+[('x_ca1','cabeca',(0,1.70,-.112),(0,1.55,-.158),.02),('x_ca2','x_ca1',(0,1.55,-.158),(0,1.38,-.18),.02),('x_ca3','x_ca2',(0,1.38,-.18),(0,1.2,-.182),.02)]+[('x_f%d%s'%(i,L),'tronco' if i==1 else 'x_f%d%s'%(i-1,L),(x*.05,1.44-.2*(i-1),-.105-.02*(i-1)),(x*.055,1.44-.2*i,-.105-.02*i),.03) for L,x in(('E',1),('D',-1)) for i in(1,2,3,4)]+[('x_oE','cabeca',OLHO,(OLHO[0],OLHO[1],.09),.01),('x_oD','cabeca',(-OLHO[0],OLHO[1],OLHO[2]),(-OLHO[0],OLHO[1],.09),.01),('x_pal','cabeca',(0,OLHO[1],OLHO[2]),(0,OLHO[1],.09),.01)]
# Formas do corpo: 0 = original, 1 = leve, 2 = média (padrão), 3 = acentuada. Tudo o que veste nasce por cima desta forma.
import os; CORPO=int(os.environ.get('CORPO','2'))
def k_(*v): return v[CORPO]
def tronco_nu(): # base do corpo, sem braços
    return espelha(junta([eli((0,1.325,-.012),(.115,.1,.09)),eli((.05,1.385,-.022),(k_(.085,.086,.088,.089),.05,k_(.066,.067,.068,.069)),(0,0,-14)),eli((0,1.18,-.006),(k_(.088,.087,.086,.086),.1,k_(.074,.0735,.073,.073))),eli((0,1.03,-.008),(k_(.118,.122,.127,.132),.085,k_(.088,.089,.091,.093))),eli((k_(.054,.057,.060,.063),k_(1.315,1.311,1.307,1.303),k_(.052,.058,.0635,.069)),(k_(.05,.0545,.0595,.0655),k_(.047,.0525,.058,.064),k_(.048,.0535,.0595,.066)),(k_(0,4,6,8),k_(0,8,10,12),0)),eli((k_(.06,.0615,.0635,.066),k_(.972,.969,.966,.963),k_(-.05,-.058,-.0655,-.072)),(k_(.07,.0735,.078,.083),k_(.074,.078,.082,.087),k_(.066,.0735,.081,.0875))),tubo([(0,1.40,-.03),(0,1.46,-.024)],[.062,.05]),
        tubo([(.083,.965,-.006),(.092,.82,.01),(.098,.66,.012),(.101,.525,.006)],[k_(.083,.0855,.089,.0925),k_(.0775,.0795,.0825,.0855),k_(.062,.063,.0645,.066),.05]),eli((.101,.505,.016),(.043,.05,.046)),tubo([(.101,.5,.0),(.1035,.38,-.016),(.104,.25,-.018),(.104,.12,-.02)],[.0465,.053,.041,.034]),eli((.104,.37,-.034),(.034,.075,.032))]+([eli((.056,k_(0,1.352,1.351,1.350),k_(0,.036,.040,.044)),(.05,.05,.036),(-14,0,0))] if CORPO else []),[0,.04,.055,.06,k_(.03,.04,.046,.052),k_(.035,.04,.045,.05),.05,.05,.02,.02,.02]+([.04] if CORPO else [])))
def dobras(P,y0,larg,amp,n=3.,ph=0.,z=1.): a=np.arctan2(P[:,2]*z,P[:,0]); return amp*np.exp(-((P[:,1]-y0)/larg)**2)*(np.sin((P[:,1]-y0)/larg*n*3.1+a*1.0+ph+fbm(P,14,2)*5))
def traje():
    b0=tronco_nu(); bE,bD=braco_nu(1),braco_nu(-1); om=espelha(junta([tubo([(.03,1.432,-.03),(.10,1.432,-.028),(.158,1.412,-.016)],[.034,.036,.046]),eli((.128,1.345,-.045),(.04,.07,.04))],.03)); b=lambda P:smin(smin(b0(P),om(P),.045),np.minimum(bE(P),bD(P)),.034*ss(1.27,1.34,P[:,1])+.0005); b.bb=(np.min([b0.bb[0],bD.bb[0]],0),np.max([b0.bb[1],bE.bb[1],om.bb[1]],0)); lat=lambda P:ss(.165,.19,np.abs(P[:,0]))*(P[:,1]>.88); f=lambda P:b(P)+(dobras(P,1.165,.035,.0018,3)+dobras(P,1.33,.03,.0014,2.5,2.))*lat(P)+(1-lat(P))*(dobras(P,.53,.05,.0022)+dobras(P,1.09,.05,.0018,2.5)+dobras(P,.9,.07,.0022,2.2,1.)+dobras(P,.3,.06,.0015,2.4)); f.bb=b.bb
    L=[]; 
    for s in(1,-1): L+=[projeta(b,V([s*.13,1.36,0],[s*.115,1.2,0],[s*.14,1.03,0],[s*.165,.85,0],[s*.155,.66,0],[s*.148,.53,0],[s*.15,.36,-.02]),6),projeta(b,V([s*.02,.9,.1],[s*.06,.8,.1],[s*.09,.68,.1],[s*.14,.62,.05]),6)]
    L+=[projeta(b,V([0,1.42,-.12],[0,1.2,-.12],[0,1.0,-.14]),6)]; L+=[projeta(b,V([s*.2,1.46,0],[s*.24,1.3,0],[s*.25,1.17,0],[s*.26,1.06,0],[s*.26,.95,0]),6) for s in(1,-1)]; mm=costuras(L); br=[linha(projeta(b0,V([s*.145,.99,.03],[s*.172,.84,.03],[s*.16,.66,.03],[s*.15,.54,.03]),6)) for s in(1,-1)]
    def pinta(c):
        x,r,m,e=pano(c,'#17404b','#071a24','#3c7f86',mm,'#8fc7bd',40,520); A=c.P.copy(); A[:,0]=np.abs(A[:,0]); k=ss(.054,.046,np.hypot(A[:,0]-.103,(A[:,1]-.51)*.72))*(A[:,2]>.0); x=mix(x,couro(c,'#3b2a2a','#150c10','#7d5a48')[0],k); r=np.where(k>.5,.6,.66); r=r-.16*ss(.5,.7,fbm(c.P,30,3))
        q=np.minimum(br[0](c.P)[0],br[1](c.P)[0]); g=ss(.0034,.0018,q); x=mix(x,cheio(c,'#59efe0'),g); s=sal(c,.40,.55,.28); x=mix(x,cheio(c,'#8fb5b0'),s); an=np.minimum(np.abs(c.P[:,1]-1.24),np.abs(c.P[:,1]-1.222)); x=mix(x,cheio(c,'#d9cfb4')*.85,ss(.0042,.003,an)*(c.P[:,0]<-.165)); return x,r,0,g*.42
    def det(P): A=P.copy(); A[:,0]=np.abs(A[:,0]); k=np.hypot(A[:,0]-.103,(A[:,1]-.51)*.72); q=np.minimum(br[0](P)[0],br[1](P)[0]); return mm(P)[0]+.0018*ss(.054,.048,k)*(A[:,2]>0)+.0014*ss(.0045,.0025,q)+.00012*np.sin(P[:,0]*1300)*np.sin((P[:,1]+P[:,2]*.6)*1300)
    p=Peca('traje',f,pinta,['quadril','barriga','tronco','ovE','ovD','brE','brD','anE','anD','maoE','maoD','coE','coD','caE','caD'],.006,6900 if CORPO else 5600,det=det,sim=True); bc=(lambda P:smin(b0(P),om(P),.045)) if CORPO else b0; bc.bb=(np.min([b0.bb[0],om.bb[0]],0),np.max([b0.bb[1],om.bb[1]],0)); return p,b0,bc
def braco_nu(s): return junta([eli((s*.166,1.402,-.013),(.054,.058,.053)),tubo([(s*.170,1.40,-.012),(s*.196,1.28,-.012),(s*.213,1.165,-.012)],[.046,.040,.0325]),eli((s*.199,1.285,.006),(.028,.052,.03)),tubo([(s*.213,1.17,-.012),(s*.222,1.08,-.003),(s*.234,.925,.012)],[.0325,.0365,.0225])],[0,.03,.02,.02])
def mao(s,pele=True,luva='#2a1d1c',b='#9d6344',gr=1.,extra=None):
    X=s*.2385; dd=[]; un=[]
    D=((.0675,-.0125,.0082),(.0775,.0065,.0087),(.0735,.0255,.0085),(.0605,.0435,.0076)) # comprimento, z, raio
    for l,z,r in D: dd.append(tubo([(X,.833,z*.92+.002),(X+s*.0015,.828-l*.42,z+.002),(X-s*.006,.828-l*.76,z*1.02+.003),(X-s*.0145,.828-l,z*1.0+.004)],[r*1.05,r,r*.93,r*.76],4)); un.append(eli((X-s*.0085,.828-l*.93,z+.004),(.0022,.0078,.0055),(0,0,s*-24)))
    dd=[(lambda d:(lambda P:d(P)-(gr-1)*.008))(d) for d in dd] if 0 else dd
    pol=tubo([(X-s*.002,.892,.034),(X-s*.012,.866,.056),(X-s*.018,.842,.067),(X-s*.021,.822,.070)],[.0135,.0112,.0095,.0074],4); un.append(eli((X-s*.0135,.829,.0745),(.0052,.0085,.0025),(18,0,0)))
    pa=junta([caixa((X,.862,.0155),(.030,.066,.071),.0135),eli((X-s*.007,.872,.034),(.0145,.028,.018)),tubo([(s*.2345,.93,.012),(X,.885,.014)],[.0225,.024],2)],.012); de=dd[0]
    for q in dd[1:]: de=(lambda a,b:(lambda P:smin(a(P),b(P),.0025)))(de,q)
    f=lambda P:smin(smin(pa(P),de(P),.009),pol(P),.010); f.bb=(np.min([pa.bb[0],pol.bb[0]]+[q.bb[0] for q in dd],0),np.max([pa.bb[1],pol.bb[1]]+[q.bb[1] for q in dd],0)); u=junta(un,.0)
    corte=lambda P:P[:,1]-(.795+.006*np.sin(P[:,2]*160)) # luva sem dedos
    def pinta(c):
        x,r,_,_=pinta_pele_simples(c,b); x=extra(c,x) if extra else x; k=ss(.0008,-.0004,u(c.P)); x=mix(x,cheio(c,'#d9a88c'),k*.8); r=r*(1-k)+.28*k; g=ss(-.0008,.0008,corte(c.P)) if luva else np.zeros(len(x),F)
        if luva: y,ry,_,_=couro(c,luva,'#0d0809','#6e4a3c',gasto=1.3); x=mix(x,y,g); x=x*(1-.5*ss(.0022,.0,np.abs(corte(c.P)))[:,None]); r=r*(1-g)+ry*g
        return x,r,0,0
    def det(P): n=0*P[:,0]; 
    j=lambda P:sum(np.exp(-((P[:,1]-(.828-l*.42))/.0022)**2)*ss(.012,.008,np.abs(P[:,2]-z-.002)) for l,z,_ in D)
    det=lambda P:.0007*ss(.0006,-.0004,u(P))-.0005*j(P)+(.0016*ss(-.0006,.0006,corte(P)) if luva else 0)
    return Peca('mao'+('E' if s>0 else 'D'),f,pinta,['an'+('E' if s>0 else 'D'),'mao'+('E' if s>0 else 'D'),'dd'+('E' if s>0 else 'D')],.0019,1000,det=det,dens=1.35)
def pinta_pele_simples(c,b='#9d6344'):
    x=base(c,b,'#5a2a22','#bf8259',.7,70); return mix(x,cheio(c,'#b0573f'),ss(.4,.9,np.clip(c.cv,0,1))*.35),.55,0,0
def bota(s):
    L='E' if s>0 else 'D'; cx=s*.104; q=s*.004
    f=junta([tubo([(cx,.40,-.016),(cx,.27,-.019),(cx,.14,-.022),(cx,.085,-.022)],[.0595,.0485,.0425,.0445]),eli((cx,.056,-.034),(.041,.046,.05)),eli((cx+q,.052,.04),(.0425,.036,.07)),eli((cx+q*1.6,.04,.108),(.043,.0275,.047)),eli((cx+q*1.2,.075,.03),(.03,.03,.05),(28,0,0))],[0,.03,.03,.022,.03]); f=corta(f,lambda P:P[:,1]-.016+0*P[:,0],.004) if 0 else inter(f,lambda P:.018-P[:,1],.004); g0=f; f=lambda P:g0(P)+dobras(P,.115,.03,.0022,3)+dobras(P,.25,.05,.0012,2.); f.bb=g0.bb
    mm=costuras([projeta(g0,V([cx+s*.06,.37,-.016],[cx+s*.05,.24,-.02],[cx+s*.048,.12,-.02],[cx+s*.05,.07,-.03]),5),projeta(g0,V([cx-.043,.045,.09],[cx-.02,.075,.082],[cx+.02,.075,.082],[cx+.047,.045,.09]),5)])
    biq=lambda P:P[:,2]-.088+.25*(P[:,1]-.05)
    def pinta(c): x,r,m,e=couro(c,'#33232a','#0f080c','#8a5f4c',mm); k=ss(-.002,.002,biq(c.P))*(c.P[:,1]<.08); y=couro(c,'#5a3626','#1f0f0b','#b57d50')[0]; x=mix(x,y,k); s_=sal(c,.05,.12,.55); x=mix(x,cheio(c,'#a9b5a8'),s_); return x,np.clip(r+s_*.3,0,1),0,0
    o=[Peca('bota'+L,f,pinta,['ca'+L,'pe'+L,'dp'+L],.0042,1000,det=lambda P:mm(P)[0]+det_couro(P)+.0014*ss(-.0015,.0015,biq(P))*(P[:,1]<.08))]
    so=junta([eli((cx+q*.5,.012,-.03),(.044,.03,.052)),eli((cx+q,.012,.045),(.043,.03,.075)),eli((cx+q*1.6,.012,.112),(.046,.03,.05))],.03); so=inter(inter(so,lambda P:P[:,1]-.0225,.003),lambda P:-P[:,1]+.0005,.003); so=corta(so,caixa((cx,-.001,.012),(.12,.012,.03),.004),.004)
    o.append(Peca('sola'+L,so,lambda c:(base(c,'#2a2320','#0a0808','#6b5a4c',1,60),.85,0,0),['pe'+L,'dp'+L],.0036,360,det=lambda P:-.0022*ss(.35,.6,np.sin(P[:,2]*420)*.5+.5)*(P[:,1]<.004)-.0012*ss(.0012,.0,np.abs(P[:,1]-.014))))
    # cano dobrado, duas tiras com fivela
    cn=casca(tubo([(cx,.375,-.0162),(cx,.43,-.0157)],[.0585,.066],4),.0055,lambda P:np.maximum(.372-P[:,1]+.006*np.sin(np.arctan2(P[:,2]+.016,P[:,0]-cx)*2),P[:,1]-.428),.004); m2=costuras([[(cx+math.cos(a)*.066,.381+.006*math.sin(a*2)*-1,-.016+math.sin(a)*.066) for a in np.linspace(0,2*np.pi,20)]],.012,.0012)
    o.append(Peca('cano'+L,cn,lambda c:couro(c,'#5a3626','#1f0f0b','#b57d50',m2),['ca'+L],.0034,560,det=lambda P:m2(P)[0]+det_couro(P)))
    for y,rr,dz in((.30,.0545,-.0178),(.165,.0455,-.0215)):
        t=toro((cx,y,dz),rr,.0065,(6,0,s*4)); t=(lambda t:lambda P:t(P*V(1,1,1)))(t); a=np.linspace(0,2*np.pi,26)[:-1]; R=[]
        for w in a: n_=V(math.cos(w),0,math.sin(w)); p0=V(cx,y+.004*math.sin(w+1),dz)+n_*rr; R.append([p0+n_*.004+V(0,.0085,0),p0+n_*.0055,p0+n_*.004-V(0,.0085,0),p0-n_*.004-V(0,.007,0),p0-n_*.005,p0-n_*.004+V(0,.007,0)])
        o.append(Peca('tira'+L,None,lambda c:couro(c,'#6d4229','#26130c','#c08a5a',gasto=1.4),'ca'+L,malha=anel_malha(np.array(R),volta=True,tampa=False)))
        fx=cx+s*rr*.72; fz=dz+rr*.74; an=math.degrees(math.atan2(s*.72,.74)); fv=corta(caixa((fx,y+.003,fz),(.021,.024,.006),.0025,(0,an,0)),caixa((fx,y+.003,fz),(.0115,.0145,.02),.002,(0,an,0)),.002); fv=junta([fv,tubo([(fx-.008*math.cos(math.radians(an)),y+.003,fz+.002+.008*math.sin(math.radians(an))),(fx+.009*math.cos(math.radians(an)),y+.004,fz+.0035-.009*math.sin(math.radians(an)))],[.0014,.0014],1)],.001)
        o.append(Peca('fivela'+L,fv,lambda c:metal(c),'ca'+L,.0013,170,det=det_metal,dens=1.1))
    return o
def ponte(corpo): # o couro passa reto entre os seios em vez de colar no corpo
    if not CORPO: return corpo
    g=junta([corpo,eli((0,1.300,k_(0,.052,.058,.064)),(.070,k_(0,.058,.062,.066),k_(0,.047,.052,.057)))],.062); g.bb=(corpo.bb[0]-V(0,0,.0),corpo.bb[1]+V(0,0,.03)); return g
def colete(corpo):
    nu=lambda P:corpo(P)-.0075; dec=lambda P:np.maximum(np.maximum(P[:,1]-(1.405-.55*np.clip(.075-np.abs(P[:,0]),0,1)*(P[:,2]>0)+.02*(P[:,2]<0)),1.055-P[:,1]-.02*np.cos(P[:,0]*22)*(P[:,2]>0)),np.hypot((np.abs(P[:,0])-.178),(P[:,1]-1.385)*(.8 if not CORPO else .72))*-1+(.062 if not CORPO else .058))
    f=lambda P:smax(np.abs(nu(P)-.001)-.0052,dec(P),.005); f.bb=(V(-.185,1.02,-.17),V(.185,1.44,.175)); meio=lambda P:np.abs(P[:,0])-.0065; g=lambda P:smax(f(P),-np.maximum(meio(P),-P[:,2]),.004); g.bb=f.bb
    q=lambda *p:projeta(lambda P:nu(P)-.0065,V(*p),6)
    L=[];
    for s in(1,-1): L+=[q([s*.02,1.34,.12],[s*.02,1.2,.12],[s*.02,1.075,.12]),q([s*.075,1.38,.1],[s*.09,1.28,.1],[s*.07,1.16,.1],[s*.075,1.075,.1]),q([s*.1,1.36,-.1],[s*.075,1.2,-.1],[s*.09,1.06,-.1])]
    mm=costuras(L); pl=lambda P:worley(P*V(1,.75,1),21)
    def pinta(c): x,r,m,e=couro(c,'#6d3f26','#22100b','#c78a55',mm); w=worley(c.P,75); lado=ss(.05,.075,np.abs(c.P[:,0]))*(c.P[:,2]>-.02)*ss(1.31,1.28,c.P[:,1]); y=base(c,'#9a6a40','#3d2014','#d9a873',1,80,(1,1,1)); y=y*(.75+.45*w[2])[:,None]; x=mix(x,mix(x,y,.75),lado); return x,np.clip(r+lado*.16,0,1),0,0
    def det(P): w=worley(P,75); lado=ss(.05,.075,np.abs(P[:,0]))*(P[:,2]>-.02)*ss(1.31,1.28,P[:,1]); return mm(P)[0]+det_couro(P)+lado*.0011*ss(.0,.2,w[1]-w[0])
    o=[Peca('colete',g,pinta,['barriga','tronco','quadril'],.0036 if CORPO else .0042,2900 if CORPO else 1700,det=det,sim=True)]
    # cadarço de corda cruzado na frente e ilhoses de bronze
    ys=np.linspace(1.085,1.325,7); il=[]; cs=[]
    for i,y in enumerate(ys):
        for s in(1,-1): il.append(q([s*.017,y,.12])[0])
    for i in range(6): cs+=[corda_malha([il[i*2]+V(0,0,.003),(il[i*2]+il[i*2+3])/2+V(0,0,.0065),il[i*2+3]+V(0,0,.003)],.0024,60,2,3),corda_malha([il[i*2+1]+V(0,0,.003),(il[i*2+1]+il[i*2+2])/2+V(0,0,.0045),il[i*2+2]+V(0,0,.003)],.0024,60,2,3)]
    for s in(1,-1): cs.append(corda_malha([il[-1 if s<0 else -2]+V(0,0,.004)]+([V(s*.03,1.315,.135),V(s*.034,1.275,.138),V(s*.026,1.235,.134)] if not CORPO else [q([s*a,y,.13])[0]+V(0,0,.005) for a,y in((.03,1.315),(.034,1.275),(.026,1.235))]),.0024,60,3,3))
    o.append(Peca('cadarco',None,lambda c:pano(c,'#d8c69a','#6b5336','#fff2cf'),['barriga','tronco'],malha=soma(*cs),dens=.7)); 
    o.append(Peca('ilhos',None,lambda c:metal(c),['barriga','tronco'],malha=soma(*[tubo_malha([p+V(math.cos(a)*.0052,math.sin(a)*.0052,.0005) for a in np.linspace(0,2*np.pi,8)[:-1]],.0017,4,1,volta=True) for p in il]),dens=.8))
    return o
def cinto(corpo):
    o=[]; b=lambda P:corpo(P*V(1,1,1)); f=lambda P:smax(np.abs(b(P)-.0125)-.0052,np.abs(P[:,1]-1.028-.05*P[:,0]*.35)-.0185,.004); f.bb=(V(-.195,.98,-.19),V(.195,1.08,.17)); yy=lambda s:[(math.cos(a)*.3,1.028+math.cos(a)*.3*.0+s*.0135,math.sin(a)*.3) for a in np.linspace(0,2*np.pi,30)]
    sp=lambda P:projeta(lambda Q:b(Q)-.0175,P,8); m=costuras([sp(V(*[(math.cos(a)*.14,1.028+s*.0135+.0175*math.cos(a)*.14*0,math.sin(a)*.11) for a in np.linspace(0,2*np.pi,28)])) for s in(1,-1)],.012,.0012)
    o.append(Peca('cinto',f,lambda c:couro(c,'#4a2a1e','#170b08','#a8714a',m,gasto=1.4),['quadril'],.0038,640,det=lambda P:m(P)[0]+det_couro(P)))
    fz=float(sp(V([0,1.03,.12]))[0,2]); fv=junta([corta(caixa((0,1.030,fz+.003),(.058,.05,.008),.006),caixa((0,1.030,fz+.003),(.034,.027,.03),.005),.002),toro((0,1.030,fz+.006),.0085,.0028,(90,0,0)),tubo([(-.018,1.030,fz+.005),(.02,1.0305,fz+.007)],[.0026,.0022],1)],.002)
    o.append(Peca('fivelao',fv,lambda c:metal(c,p=.7),'quadril',.0018,420,det=lambda P:det_metal(P)+.0006*np.sin(np.arctan2(P[:,1]-1.03,P[:,0])*16)*ss(.02,.024,np.hypot(P[:,0],P[:,1]-1.03)),dens=1.3))
    for k,(a,w,h,y) in enumerate(((62,.066,.072,.985),(-58,.058,.064,.99),(140,.074,.06,.99))): # bolsas: corpo gordinho, aba, botão
        r=math.radians(a); d=V(math.sin(r),0,math.cos(r)); p0=sp((V(0,y+.02,0)+d*.14)[None])[0]; p0[1]=y; ce=p0+d*.017; R=(0,a,0); co=junta([caixa(ce,(w,h,.03),.012,R),eli(ce-V(0,h*.12,0)+d*.004,(w*.46,h*.4,.021),R)],.012); M=rotm(R)
        ab=inter(casca(junta([caixa(ce,(w+.001,h+.001,.031),.012,R),eli(ce-V(0,h*.12,0)+d*.004,(w*.46,h*.4,.0215),R)],.012),.0042),lambda P,ce=ce,M=M,h=h,w=w:-(((P-ce)@M)[:,1]-h*.02+np.sqrt(np.maximum(0,(w*.62)**2-((P-ce)@M)[:,0]**2))*.62-w*.32),.003)
        u=np.linspace(-1,1,9); lm=[ce+(M@V(x*w*.47,h*.02-math.sqrt(max(0,(w*.62)**2-(x*w*.47)**2))*.62+w*.32+.0055,.03)) for x in u]; mm=costuras([projeta(co,np.array(lm,F),5)],.01,.0011)
        o.append(Peca('bolsa',co,lambda c:couro(c,('#6b4028','#50352c','#5d4630')[k%3],'#1c0d08','#b27c50'),'quadril',.0032,300,det=det_couro)); o.append(Peca('aba',ab,lambda c,mm=mm:couro(c,('#7d4a2e','#5f4034','#6f5539')[k%3],'#22100b','#cc9462',mm,gasto=1.4),'quadril',.0026,400,det=lambda P,mm=mm:mm(P)[0]+det_couro(P)))
        bp=projeta(co,(ce+(M@V(0,-h*.14,.05)))[None],8)[0]; o.append(Peca('botao',junta([eli(bp+d*.0035,(.0075,.0075,.004),R),toro(bp+d*.004,.006,.0014,(90,0,0) if 0 else (90,0,0))],.001) if 0 else eli(bp+d*.0035,(.0078,.0078,.0042),R),lambda c:metal(c),'quadril',.0013,60,det=det_metal,dens=.9))
    # corda enrolada no quadril direito e concha amuleto
    p1=sp(V([-.14,1.0,-.03]))[0]; vo=[]
    for i in range(3): vo.append(corda_malha([p1+V(-.012-.004*i,-.045+.045*math.cos(a)*1.0-.004*i,.034*math.sin(a)) for a in np.linspace(0,2*np.pi*.97,14)],.0042,40,1,4))
    o.append(Peca('rolo',None,lambda c:pano(c,'#c9ad78','#553a22','#f3deac'),'quadril',malha=soma(*vo),dens=.7))
    # tira da coxa com faquinha
    cx=-.0945; t=lambda P:smax(np.abs(corpo(P)-.0035)-.0042,np.abs(P[:,1]-.80+.0*P[:,0])-.0145,.004); t2=lambda P:np.maximum(t(P),P[:,0]+.002); t2.bb=(V(-.215,.77,-.12),V(-.005,.83,.13)); o.append(Peca('tira_coxa',t2,lambda c:couro(c,'#4a2a1e','#170b08','#a8714a',gasto=1.3),['coD'],.0034,320,det=det_couro))
    q0=projeta(corpo,V([-.2,.80,.02]),8)[0]; fa=junta([caixa(q0+V(-.009,-.012,0),(.013,.085,.028),.005,(0,0,2))],.002); cb=junta([tubo([q0+V(-.0105,.032,0),q0+V(-.012,.068,.001),q0+V(-.0125,.088,.003)],[.0085,.0078,.0098],3)],.002); o+= [Peca('bainha',fa,lambda c:couro(c,'#33231f','#0c0606','#8f644a',gasto=1.6),'coD',.0026,140,det=det_couro),Peca('cabo',cb,lambda c:couro(c,'#b8a47c','#4f3a24','#f0e2b8'),'coD',.0022,150,det=lambda P:.0011*np.sin(P[:,1]*900+np.arctan2(P[:,2],P[:,0]-q0[0]+.011)*1.)),Peca('guarda',caixa(q0+V(-.0105,.0335,0),(.017,.006,.036),.0025),lambda c:metal(c),'coD',.0018,90,det=det_metal)]
    return o
def cachecol():
    o=[]; P0=[]; n=15
    for i in range(n+1): a=i/n*2*np.pi*1.94+.6; k=i/n; P0.append((math.sin(a)*(.079+.010*k),1.437+.036*(i%8)/8*.4+.034*k+.006*math.sin(a*2),math.cos(a)*(.077+.012*k)-.022+.012*math.cos(a)))
    g0=tubo(P0,[.019+.0045*math.sin(i*1.9) for i in range(n+1)],6); noh=junta([eli((.045,1.432,-.088),(.03,.026,.024),(20,20,0)),eli((-.02,1.43,-.1),(.034,.022,.02),(0,-10,20))],.012); g=junta([g0,noh],.012)
    f=lambda P:g(P)+.0024*np.sin(fbm(P*V(1,2.4,1),9,2)*22); f.bb=(g.bb[0]-.003,g.bb[1]+.003); cor=lambda c:pano(c,'#c23a28','#4a0d18','#ff8a5c',None,f=60,trama=480)
    o.append(Peca('cachecol',f,cor,['tronco','pescoco'],.0044,1500,det=lambda P:.00025*np.sin(P[:,0]*1500)*np.sin(P[:,1]*1500)))
    for s,L in((1,'E'),(-1,'D')):
        n=22; R=[]; m=7
        for i in range(n):
            t=i/(n-1); y=1.445-.80*t*(1 if s>0 else .92); z=-.108-.085*t-.012*math.sin(t*5+s)-k_(0,.002,.006,.017)*math.exp(-((y-.965)/.16)**2); w=.036+.012*math.sin(t*2.6)-.004*t; tw=.25*math.sin(t*3+s); li=[]
            for u in np.linspace(-1,1,m): li.append((s*.05+s*.006*t+u*w*math.cos(tw),y-(.012*abs(u) if i==n-1 else 0)-.006*math.sin(u*9+s)*(i==n-1),z-.0075*math.cos(u*4.2+t*3)*(.5+t)+u*w*math.sin(tw)))
            fr=np.array(li); R.append(np.r_[fr+V(0,0,-.0026),fr[::-1]+V(0,0,.0026)])
        fl=[]
        for u in np.linspace(-.92,.92,9): x=s*.056+u*.036; y0=1.445-.80*(1 if s>0 else .92); fl.append(tubo_malha([(x,y0+.006,-.193-.012*math.sin(5+s)),(x+.002*math.sin(u*9),y0-.022,-.197-.012*math.sin(5+s)),(x+.004*math.sin(u*7+1),y0-.05-.008*math.sin(u*13),-.2-.012*math.sin(5+s))],[.0028,.0024,.0008],4,2))
        def pinta(c,s=s): x,r,_,_=pano(c,'#c23a28','#4a0d18','#ff8a5c',None,f=60,trama=480); t=np.clip((1.445-c.P[:,1])/.8,0,1); x=mix(x,cheio(c,'#ffb071'),ss(.72,.98,t)*.75); b=np.minimum(np.abs(t-.86),np.abs(t-.9)); x=mix(x,cheio(c,'#f6e6c4'),ss(.009,.006,b)*.9); x=mix(x,cheio(c,'#1d5b62'),ss(.010,.006,np.abs(t-.8))*.9); fu=ss(.0062,.004,np.hypot(c.P[:,0]-s*.066,(t-.5)*.8)); return mix(x,cheio(c,'#e9ddc2')*.9,fu),r,0,0
        o.append(Peca('ponta'+L,None,pinta,['tronco']+['x_f%d%s'%(i,L) for i in(1,2,3,4)],malha=soma(anel_malha(np.array(R)),*fl),dens=.9)); o[-1].liso=5
    return o
def ombreira():
    c0=V(.196,1.425,-.012); o=[]
    for k,(dy,e,cor) in enumerate(((.0,1.,'#e9d3b8'),(-.036,.93,'#d9a88c'),(-.068,.84,'#c9826a'))): # três conchas sobrepostas, caneladas
        ce=c0+V(.012+.012*k,dy,0); a=-34-9*k; M=rotm((0,0,a)); el=eli(ce,(.068*e,.045*e,.072*e),(0,0,a))
        def f(P,ce=ce,el=el,M=M,e=e): p=(P-ce)@M; an=np.arctan2(p[:,2],p[:,0]+.055*e); return smax(np.abs(el(P)+.0022*np.cos(an*17)*ss(.02,.06,np.hypot(p[:,0]+.05*e,p[:,2])))-.0034,-(p[:,1]-.004+.004*np.cos(an*17)),.003)
        f.bb=(ce-.09,ce+.09)
        def pinta(c,ce=ce,M=M,e=e,cor=cor): p=(c.P-ce)@M; r=np.hypot(p[:,0]+.055*e,p[:,2]); x,ru,_,_=concha(c,cor,'#7a3a34','#fff3e2'); x=mix(x,cheio(c,'#b1483c'),(.5+.5*np.sin(r*260+fbm(c.P,40,2)*4))*.35); return x,ru,0,0
        o.append(Peca('concha',f,pinta,['ovE','brE'],.0032,520,det=lambda P,ce=ce,M=M,e=e:.0004*np.sin(np.hypot(((P-ce)@M)[:,0]+.055*e,((P-ce)@M)[:,2])*900)))
    rn=np.random.default_rng(5); L=[];pt=[]
    for i,(x,z,h,ax,az) in enumerate(((.182,-.045,.085,.1,-.35),(.205,-.02,.105,.35,-.1),(.198,.02,.075,.25,.35),(.172,.0,.06,-.1,.1))):
        p=V(x,1.462,z); q=p+V(ax*.4,1,az*.4)*h*.55; r=q+V(ax,1,az)*h*.45; L.append(tubo([p,q,r],[.0115,.009,.0062],4)); pt.append(r)
        for j in(0,1): d=V(*(rn.normal(size=3)*[.6,.2,.6]+[ax*.5,.9,az*.5])); d/=np.linalg.norm(d); t=p+(q-p)*(.55+.4*j); L.append(tubo([t,t+d*h*.24,t+d*h*.42+V(0,h*.05,0)],[.0072,.0062,.0045],3)); pt.append(t+d*h*.42+V(0,h*.05,0))
    pts=np.array(pt); po=lambda P:ss(.02,.004,np.min([np.linalg.norm(P-q,axis=1) for q in pts],0)); o.append(Peca('ramos',junta(L,.006),lambda c:coral(c,ponta=po),['ovE'],.0028,900,det=det_coral)); return o
def tira_peito(corpo):
    q=projeta(lambda P:corpo(P)-.0185,V([.12,1.43,.02],[.075,1.38,.12],[0,1.27,.14],[-.07,1.15,.12],[-.125,1.06,.05],[-.12,1.05,-.05],[-.04,1.16,-.12],[.05,1.32,-.12],[.11,1.42,-.05]),8); q=np.r_[q,q[:1]]; p,_=suaviza(q,.01,7); g=gradiente(corpo,p.astype(F)); g/=np.linalg.norm(g,axis=1)[:,None]; T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; B=np.cross(T,g); w=.0125; e=.0028; p=p[:-1];g=g[:-1];B=B[:-1]; R=np.stack([p+B*w+g*e*.6,p+B*w*.5+g*e,p-B*w*.5+g*e,p-B*w+g*e*.6,p-B*w-g*e,p+B*w-g*e],1); m=costuras([p[::4]+B[::4]*w*.72+g[::4]*e,p[::4]-B[::4]*w*.72+g[::4]*e],.011,.001)
    return [Peca('talabarte',None,lambda c:couro(c,'#7d4a2e','#22100b','#cc9462',m,gasto=1.4),['tronco','barriga'],malha=anel_malha(R,volta=True,tampa=False),det=lambda P:m(P)[0]+det_couro(P))]
def manopla():
    o=[]; ax=[(.2145,1.115,-.008),(.2215,1.05,-.001),(.233,.935,.012)]
    pl=casca(tubo(ax,[.0415,.0425,.0325],6),.0058,lambda P:np.maximum(P[:,1]-1.108-.02*np.cos(np.arctan2(P[:,2],P[:,0]-.218)),.937-P[:,1]),.003); riv=[]
    for y in(1.085,.955):
        for k in range(7): a=k/7*2*np.pi; c=V(.2145+(1.115-y)*.103,y,-.008+(1.115-y)*.11); riv.append(projeta(pl,(c+V(math.cos(a),0,math.sin(a))*.07)[None],8)[0])
    rv=np.array(riv); dr=lambda P:np.min([np.linalg.norm(P-q,axis=1) for q in rv],0)
    def pinta(c): x,r,m,e=metal(c,'#7d8c90','#1c272c','#dfeeee','#8a5a36',.8,.4); k=ss(.0052,.004,dr(c.P)); y=metal(c)[0]; x=mix(x,y,k); f=ss(.0045,.0025,np.abs(np.abs(c.P[:,1]-1.02)-.052)); x=mix(x,metal(c)[0],f); return x,r,m,0
    o.append(Peca('manopla',pl,pinta,'anE',.003,820,det=lambda P:det_metal(P)+.0024*np.sqrt(np.clip(1-(dr(P)/.005)**2,0,1))+.0012*ss(.005,.0035,np.abs(np.abs(P[:,1]-1.02)-.052))-.0011*ss(.0016,.0004,np.abs(np.abs(P[:,2]-.004)-.018))))
    # carretel com corda, tubo de disparo, ponta
    cr=V(.272,1.045,.004); o.append(Peca('carretel',junta([cilindro(cr+V(.0,0,-.016),.024,.004,.0015,(90,0,0)),cilindro(cr+V(0,0,.016),.024,.004,.0015,(90,0,0)),cilindro(cr,.011,.036,.002,(90,0,0)),cilindro(cr+V(0,0,.021),.0065,.008,.002,(90,0,0))],.002),lambda c:metal(c),'anE',.0024,520,det=det_metal))
    n=30; o.append(Peca('corda_carretel',None,lambda c:pano(c,'#5ed8cc','#10505a','#d5fff4'),'anE',malha=tubo_malha([cr+V(math.cos(a)*.0178,math.sin(a)*.0178,-.012+.024*i/(n*2)) for i,a in ((i,i/10*2*np.pi) for i in range(n*2))],.0026,4,1),dens=.7))
    tb=corta(tubo([(.2705,1.012,.014),(.2795,.9,.0245)],[.0135,.0125],2),tubo([(.2782,.915,.023),(.2815,.875,.0265)],[.0082,.0082],1),.002); an=junta([tb,toro((.2712,1.004,.0147),.0145,.0026,(0,0,8)),toro((.2788,.908,.0238),.0138,.0026,(0,0,8))],.002); o.append(Peca('tubo',an,lambda c:metal(c,'#55646a','#10181c','#b9cbcc','#8a5a36',.7,.38),'anE',.0024,420,det=det_metal))
    pt=junta([tubo([(.2795,.915,.0235),(.2832,.868,.0282)],[.0058,.0055],1),tubo([(.2832,.868,.0282),(.2865,.822,.0325)],[.0112,.0006],1)],.002); pt=junta([pt]+[tubo([(.2835,.866,.0285),(.2835+dx,.884,.0285+dz)],[.0036,.0006],1) for dx,dz in((.014,.002),(-.012,.004),(.002,-.0135),(.0,.0145))],.002); o.append(Peca('ponta',pt,lambda c:metal(c,'#aebcbd','#273238','#ffffff','#3f8f7e',.2,.24),'anE',.0018,260,det=det_metal))
    o.append(Peca('gema',eli((.2515,1.018,.034),(.0105,.0125,.0085)),lambda c:vidro(c,'#27d8c8',.75),'anE',.0018,130,ao=False)); o.append(Peca('aro_gema',toro((.2505,1.018,.0325),.0118,.0026,(70,0,-28)),lambda c:metal(c),'anE',.0016,150,det=det_metal))
    for y in(1.066,.978): c=V(.2145+(1.115-y)*.103,y,-.008+(1.115-y)*.11); R=[]; rr=.0395 if y>1.02 else .0355; [R.append([c+n_*(rr+.0065)+V(0,.0065,0),c+n_*(rr+.0065)-V(0,.0065,0),c+n_*(rr+.001)-V(0,.0055,0),c+n_*(rr+.001)+V(0,.0055,0)]) for n_ in (V(math.cos(a),0,math.sin(a)) for a in np.linspace(0,2*np.pi,21)[:-1])]; o.append(Peca('tira_manopla',None,lambda c:couro(c,'#4a2a1e','#170b08','#a8714a',gasto=1.3),'anE',malha=anel_malha(np.array(R),volta=True,tampa=False)))
    return o
def bracadeira():
    o=[]; b=casca(tubo([(-.2145,1.115,-.008),(-.2215,1.05,-.001),(-.233,.94,.012)],[.036,.0385,.0285],6),.0052,lambda P:np.maximum(P[:,1]-1.105,.945-P[:,1]),.003); L=[projeta(b,V([-.2-.02*0,1.1,.05],[-.215,1.02,.05],[-.225,.95,.05]),6)]; m=costuras(L)
    o.append(Peca('bracadeira',b,lambda c:couro(c,'#6d3f26','#22100b','#c78a55',m),'anD',.0032,460,det=lambda P:m(P)[0]+det_couro(P)))
    cs=[]; 
    for y in np.linspace(1.09,.965,4): c=V(-.2145-(1.115-y)*.103,y,-.008+(1.115-y)*.11); r=.0425-(1.09-y)*.055; cs.append(corda_malha([c+V(math.cos(a)*r,.0045*math.sin(a*2),math.sin(a)*r) for a in np.linspace(0,2*np.pi,15)],.0027,46,1,3))
    o.append(Peca('cordoes',None,lambda c:pano(c,'#d8c69a','#6b5336','#fff2cf'),'anD',malha=soma(*cs),dens=.6)); return o
def cabelos(pele):
    rn=np.random.default_rng(3); o=[]; T=[]; casco=eli((0,1.706,-.022),(.066,.066,.088))
    # topo comprido penteado de um lado para o outro: fileiras da frente para trás, todas caindo para a direita dela
    for lin_ in range(7):
        z=.062-.022*lin_
        for j in range(4):
            x0=.052-.030*j+rn.uniform(-.004,.004); y0=1.757-.55*(x0-.0)**2*8-.010*(lin_>4)*(lin_-4)-.006*(lin_==0); l=1+.25*(lin_<3)+rn.uniform(-.1,.1); fr=max(0,1-lin_/2.5); r0=rn.uniform(.0145,.0185)
            T.append(([(x0,y0-.012,z),(x0-.024*l,y0+.010-.003*j,z+.012*fr),(x0-.052*l,y0-.004-.010*j,z+.026*fr),(x0-.074*l,y0-.030-.016*j*(j>1),z+.034*fr+rn.uniform(-.004,.006))],[r0*.9,r0,r0*.72,.0014],4))
    for i in range(5): t=i/4; p=V(.028-.058*t,1.755,.056); T.append(([p,p+V(-.010,.004,.030),p+V(-.026-.012*t,-.020-.008*t,.042),p+V(-.034-.022*t,-.044-.012*(i%2),.037)],[.013,.0125,.0082,.0011],4))
    for s_ in(1,-1): T.append(([(s_*.066,1.725,.012),(s_*.0815,1.70,.022),(s_*.0835,1.662,.020),(s_*.0825,1.628,.014)],[.0085,.0078,.005,.0009],4))
    M=[tubo(p,r_,k) for p,r_,k in T]; f=junta([casco]+M,[0]+[.0045]*len(M)); ff=fios(T)
    o.append(Peca('cabelo',f,cabelo_fios(ff),'cabeca',.0028,3400,det=lambda P:.0011*ff(P)[0],dens=1.15))
    L=[] # trança de três mechas de verdade
    for k in range(3):
        pt=[];rr=[]
        for i in range(46): t=i/45; a=t*2*np.pi*4.6+k*2*np.pi/3; w=.0135*(1-.5*t)+.002; c0=V(0,1.715-.53*t,-.108-.075*math.sin(min(1,t*1.5)*1.55)+.004*t); pt.append(c0+V(math.sin(a)*w,0,math.sin(a*2)*w*.42)); rr.append(.0122*(1-.48*t))
        L.append((pt,rr,2))
    ft=fios(L,5); L=[tubo(*q) for q in L]; tr=junta(L,.0018); o.append(Peca('tranca',tr,cabelo_fios(ft),['cabeca','x_ca1','x_ca2','x_ca3'],.0032,1300,det=lambda P:.0009*ft(P)[0])); o[-1].liso=6
    pf=[]
    for i in range(7): a=i/7*2*np.pi; pf.append(tubo([(math.sin(a)*.004,1.19,-.18+math.cos(a)*.004),(math.sin(a)*.011,1.155,-.181+math.cos(a)*.011),(math.sin(a)*.005,1.105-.012*(i%3),-.18+math.cos(a)*.006)],[.0055,.0058,.0006],3))
    o.append(Peca('pincel',junta(pf,.003),lambda c:cabelo(c,'#dcd4c2','#5d5866','#fffaf0',(1,.3,1),200),'x_ca3',.0026,300))
    for y,z,r in((1.700,-.121,.0205),(1.205,-.1815,.0135),(1.45,-.176,.0195)): o.append(Peca('anel_tranca',junta([toro((0,y,z),r,.0032),toro((0,y+.005,z),r*.97,.0022),toro((0,y-.005,z),r*.97,.0022)],.001),lambda c:metal(c,p=.4),'x_ca3' if y<1.3 else 'x_ca2' if y<1.6 else 'cabeca',.0017,170,det=det_metal,dens=.9))
    return o
def oculos(pele):
    o=[]; t=lambda P:smax(np.abs(eli((0,1.665,-.014),(.0875,.106,.107))(P))-.0024,np.abs(P[:,1]-1.722+.36*(P[:,2]+.02))-.0105,.003); t.bb=(V(-.1,1.63,-.13),V(.1,1.77,.1)); o.append(Peca('correia',t,lambda c:couro(c,'#3a231c','#0f0706','#93643f',gasto=1.3),'cabeca',.0032,560,det=det_couro))
    for s in(1,-1):
        c0=V(s*.0315,1.7075,.0885); R=(62,s*14,0); ar=junta([toro(c0,.0225,.0052,R),toro(c0+rotm(R)@V(0,.0045,0),.0208,.003,R),toro(c0-rotm(R)@V(0,.005,0),.0235,.0036,R)],.002); ds=[c0+rotm(R)@V(math.cos(a)*.0228,.0058,math.sin(a)*.0228) for a in np.arange(6)/6*2*np.pi]; ar=junta([ar]+[eli(d,(.0021,.0021,.0021)) for d in ds],.0008)
        o.append(Peca('aro',ar,lambda c:metal(c,p=.45),'cabeca',.0016,520,det=det_metal,dens=1.1)); lv=eli(c0+rotm(R)@V(0,.0015,0),(.0205,.0062,.0205),R)
        def pl(c,c0=c0,s=s): x,r,m,e=vidro(c,'#157f86',.16); d=np.abs((c.P[:,0]-c0[0])*.8+(c.P[:,1]-c0[1])*.6-.004); x=mix(x,cheio(c,'#e9fffa'),ss(.0035,.002,d)*.6); tr=ss(.0007,.0002,np.abs((c.P[:,0]-c0[0])*.9-(c.P[:,1]-c0[1])*.5+.006+.002*np.sin(c.P[:,1]*700)))*(s>0); return mix(x,cheio(c,'#ffffff'),tr*.9),r+tr*.4,0,e
        o.append(Peca('lente',lv,pl,'cabeca',.002,200,ao=False))
    o.append(Peca('ponte',tubo([(-.0105,1.712,.0985),(0,1.716,.1015),(.0105,1.712,.0985)],[.0036,.003,.0036],3),lambda c:metal(c),'cabeca',.0014,70,dens=.8)); return o
def enfeites(corpo):
    o=[]; q=projeta(lambda P:corpo(P)-.0145,V([0,1.338,.12]),8)[0]; o.append(Peca('dente',tubo([q+V(-.002,.012,0),q+V(0,-.008,.004),q+V(.005,-.030,.002)],[.0058,.0062,.0006],4),lambda c:concha(c,'#efe2c6','#8a6a4a','#fffbee'),'tronco',.0016,150)); o.append(Peca('cordao',None,lambda c:couro(c,'#3a231c','#0f0706','#93643f'),'tronco',malha=tubo_malha([q+V(-.052,.075,-.045),q+V(-.03,.04,-.006),q+V(-.001,.012,.004),q+V(.03,.04,-.006),q+V(.052,.075,-.045)],.0017,5,4),dens=.6))
    for s in(1,-1): o.append(Peca('brinco',toro((s*.0835,1.596,-.004),.0085,.0014,(90,0,0)),lambda c:metal(c),'cabeca',.0011,130,dens=.8))
    return o
ESC=(1.09,1.5,-.018) # cabeça estilizada: fator, base, ajuste
def tudo():
    pe=cabeca(); t,b,bc=traje(); L=[Peca('cabeca',pe,pinta_pele,['pescoco','cabeca','tronco'],.0024,6000,det=det_pele,sim=True,foco=FOCO,dens=1.5)]+olhos()+sobrancelhas(pe)+[t]+[mao(1),mao(-1)]+bota(1)+bota(-1)+colete(ponte(bc))+cinto(b)+cachecol()+ombreira()+tira_peito(ponte(bc))+manopla()+bracadeira()+cabelos(pe)+oculos(pe)+enfeites(ponte(bc)); L[0].aomin=lambda P:.72*ss(1.635,1.655,P[:,1])*ss(.06,.03,P[:,2]); return L
