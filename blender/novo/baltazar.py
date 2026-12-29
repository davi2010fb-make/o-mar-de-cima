"""Baltazar, o faroleiro: velho, largo, curvado pelo vento. Tudo nele tem uso: lampião, chaves, luneta, corda."""
from iuna import *
import iuna
PELE_B=('#8a5a3d','#4a231b','#b4805a')
OSSOS=list(__import__('gente_ossos').OSSOS)+[('x_oE','cabeca',OLHO,(OLHO[0],OLHO[1],.09),.01),('x_oD','cabeca',(-OLHO[0],OLHO[1],OLHO[2]),(-OLHO[0],OLHO[1],.09),.01),('x_pal','cabeca',(0,OLHO[1],OLHO[2]),(0,OLHO[1],.09),.01)]
ESC=(1.10,1.5,-.022); rn=np.random.default_rng(11)
def cabeca():
    x,y,z=OLHO
    f=junta([eli((0,1.665,-.014),(.0845,.095,.1)),eli((0,1.61,.016),(.070,.072,.073)),eli((.039,1.603,.040),(.034,.028,.032)),tubo([(.069,1.605,-.012),(.060,1.566,.012),(.034,1.546,.042),(0,1.541,.057)],[.023,.022,.02,.02]),eli((0,1.545,.066),(.022,.018,.018)),
        tubo([(.003,1.6575,.083),(.024,1.6655,.084),(.048,1.6605,.067),(.065,1.646,.044)],[.0105,.012,.0105,.007]),tubo([(0,1.660,.085),(0,1.641,.0945),(.001,1.624,.1055),(0,1.608,.1125)],[.0098,.0105,.0128,.0175]),eli((.0165,1.6055,.0965),(.0125,.0105,.0135)),eli((0,1.574,.077),(.030,.02,.017)),tubo([(0,1.40,-.03),(0,1.47,-.022),(0,1.55,-.014)],[.066,.055,.056],24),eli((.052,1.562,.018),(.024,.026,.03))],[0,.05,.03,.026,.02,.016,.014,.010,.014,.03,.03])
    f=corta(f,eli((x,y,z),(RO+.0019,)*3),.0045); f=junta([f,tubo([(x-.0195,y-.0020,z+.0118),(x-.0115,y-.0105,z+.0172),(x+.002,y-.0132,z+.0184),(x+.0135,y-.0115,z+.0148),(x+.0205,y-.0070,z+.0088),(x+.0235,y-.002,z+.0045)],[.0022,.003,.0034,.0034,.003,.0018])],.005)
    f=junta([f,tubo([(0,1.566,.0905),(.010,1.5665,.0885),(.019,1.569,.0825)],[.0054,.005,.002])],.006); f=corta(f,tubo([(0,1.5716,.0985),(.009,1.5716,.096),(.020,1.5700,.0865)],[.0012,.0011,.0003]),.003); f=corta(f,eli((.0095,1.5975,.1045),(.0042,.003,.005)),.003)
    # sulcos: bigode chinês, testa, pé de galinha, olheira
    for p,k,m in(([(.0185,1.606,.0975),(.0285,1.592,.0865),(.0335,1.575,.078),(.0345,1.560,.070)],.0022,.010),([(.0,1.6815,.0905),(.025,1.6835,.0855),(.045,1.679,.0715)],.0012,.007),([(.0,1.694,.0885),(.022,1.6965,.0845),(.043,1.692,.071)],.0012,.007),([(.057,1.6385,.058),(.067,1.643,.044)],.0009,.004),([(.0565,1.634,.058),(.067,1.631,.044)],.0009,.004),([(.016,1.617,.0855),(.032,1.6125,.0845),(.048,1.619,.071)],.0011,.006),([(.0045,1.6625,.0985),(.0055,1.675,.094)],.0012,.005)): f=corta(f,tubo(p,k,4),m)
    o=corta(junta([eli((.0825,1.628,-.012),(.009,.0345,.0215),(8,-20,-12)),tubo([(.081,1.607,.0),(.0905,1.636,-.004),(.0935,1.656,-.017),(.091,1.64,-.034),(.085,1.608,-.022),(.078,1.594,-.006)],[.0036,.0042,.0044,.0042,.0048,.0062])],.006),eli((.0925,1.632,-.011),(.006,.0185,.011),(8,-20,-12)),.004); return espelha(junta([f,o],.007))
def pele(c):
    P=c.P; A=P.copy(); A[:,0]=np.abs(A[:,0]); x=base(c,*PELE_B,.8,55)
    for q,r,co,t in(((0,1.608,.112),(.024,.022,.03),'#b4503c',.7),((.046,1.606,.06),(.032,.024,.04),'#a9553c',.55),((.088,1.625,-.01),(.022,.04,.035),'#a4503a',.5),((0,1.69,.08),(.06,.03,.04),'#a87452',.35)): x=mix(x,cheio(c,co),ss(0,1,perto(A,q,r))*t)
    x=mix(x,cheio(c,'#45201b'),ss(.05,.7,perto(A,(OLHO[0],OLHO[1],OLHO[2]+.012),(.032,.024,.03)))*.55); w=worley(P,190); x=x*(1-.3*ss(.22,.1,w[0])*(w[2]>.72))[:,None] # manchas de sol
    ci=linha([(.018,1.668,.094),(.026,1.65,.09),(.031,1.625,.09),(.038,1.606,.08)]); x=mix(x,cheio(c,'#d3a489'),ss(.0022,.0008,ci(P*V(-1,1,1))[0])*.9) # cicatriz no olho cego
    b=ss(1.60,1.575,A[:,1]-A[:,0]*.1)*ss(.0,.03,A[:,2]+.02); x=mix(x,cheio(c,'#8f8880'),b*.35*(1-ss(.3,.6,worley(P,520)[0]))); return x,.56+.12*fbm(P,90,3)-.18*ss(0,1,perto(A,(0,1.608,.112),(.03,.03,.03))),0,0
dpele=lambda P:-.00004*ss(.5,.1,worley(P,480)[0])+.0004*(fbm(P*V(1,2.6,1),60,3)-.5)
def corpo(): # largo, barriga à frente, sem braços
    return espelha(junta([eli((0,1.30,-.028),(.142,.115,.115)),eli((.06,1.385,-.034),(.092,.05,.075),(0,0,-12)),eli((0,1.135,.028),(.150,.125,.142)),eli((0,1.0,-.004),(.136,.085,.112)),tubo([(0,1.40,-.035),(0,1.47,-.026)],[.075,.064]),tubo([(.088,.965,-.006),(.096,.82,.008),(.101,.66,.012),(.102,.525,.006)],[.088,.082,.068,.057]),tubo([(.102,.52,.0),(.104,.36,-.014),(.104,.12,-.02)],[.056,.056,.046])],[0,.04,.06,.06,.03,.04,.03]))
def braco(s): return junta([eli((s*.166,1.398,-.018),(.064,.066,.062)),tubo([(s*.172,1.40,-.014),(s*.199,1.28,-.012),(s*.215,1.165,-.012)],[.056,.052,.045]),tubo([(s*.215,1.17,-.012),(s*.224,1.08,-.003),(s*.2345,.945,.012)],[.045,.0455,.039])],[0,.03,.02])
FURO=eli((0,1.485,-.028),(.104,.075,.100))
def roupa():
    o=[]; c0=corpo(); bE,bD=braco(1),braco(-1); om=espelha(junta([tubo([(.03,1.43,-.036),(.10,1.43,-.034),(.158,1.408,-.02)],[.042,.044,.054])],.03))
    # calça
    ca=lambda P:smax(c0(P)-.003+dobras(P,.62,.10,.004,3.)+dobras(P,.86,.08,.003,2.),P[:,1]-1.0,.004); ca.bb=(V(-.2,.1,-.16),V(.2,1.01,.18)); mm=costuras([projeta(c0,V([s*.2,.96,0],[s*.2,.8,0],[s*.18,.6,0],[s*.17,.4,0]),6) for s in(1,-1)]); 
    o.append(Peca('calca',ca,lambda c:pano(c,'#4a4238','#17130f','#8a7d68',mm,'#c7b68e',36,420),['quadril','coE','coD','caE','caD'],.0068,2300,det=lambda P:mm(P)[0]+.0002*np.sin(P[:,0]*900)*np.sin((P[:,1]+P[:,2])*900),sim=True))
    # suéter de lã em tranças: peito aparente e gola alta
    su=lambda P:smax(c0(P)-.004,np.maximum(P[:,1]-1.45,1.0-P[:,1]),.006); go=junta([toro((0,1.452+.012*i,-.026+.002*i),.071-.0035*i,.0125,(-6,0,0),(1,.95)) for i in range(4)],.006); s2=junta([su,go],.012) if 0 else (lambda P:smin(su(P),go(P),.012)); s3=s2; s2=lambda P:smax(s3(P),np.where(P[:,1]<1.40,-.035-P[:,2],-9),.004); s2.bb=(V(-.17,1.0,-.16),V(.17,1.51,.18))
    def la(P): a=np.arctan2(P[:,0],P[:,2]+.05); u=a*9; t=np.abs((u%1)-.5)*2; k=np.sin(P[:,1]*190+np.where(np.floor(u)%2==0,1,-1)*u%1*6); r=.5+.5*np.sin(a*150); return .0016*(t<.62)*(.5+.5*k)+.0009*r*(t>=.62)
    lg=lambda P:np.where(P[:,1]>1.445,.0016*np.abs(np.sin(np.arctan2(P[:,0],P[:,2]+.026)*24)),la(P))
    def ps(c): x,r,_,_=pano(c,'#d9cdb2','#6b563f','#fff6df',None,f=30,trama=300); h=lg(c.P)/.0016; x=x*(.72+.3*h)[:,None]; b=ss(.012,.009,np.abs(c.P[:,1]-1.36))+ss(.012,.009,np.abs(c.P[:,1]-1.325)); return mix(x,cheio(c,'#2f5560')*(.7+.4*h)[:,None],np.clip(b,0,1)*.9),.92,0,0
    o.append(Peca('sueter',s2,ps,['barriga','tronco','pescoco','quadril'],.0050,900,det=lg))
    # capa de oleado: tronco, mangas e aba aberta na frente
    tr=lambda P:smin(c0(P),om(P),.05)
    saia=lambda P:np.hypot(P[:,0]/(1+.34*np.clip(1.02-P[:,1],0,.6)),(P[:,2]-.006)/(1+.30*np.clip(1.02-P[:,1],0,.6)))-.151+.010*np.sin(np.arctan2(P[:,0],P[:,2])*7+1)*np.clip(1.0-P[:,1],0,.5)*2.4
    of=lambda P:smin(tr(P)-.013,np.where(P[:,1]<1.08,saia(P),9)+np.maximum(P[:,1]-1.0,0)*.8+np.maximum(.0,np.abs(P[:,0])-.185)*.5,.03); 
    ab=lambda P:.030+.06*np.clip(1.40-P[:,1],0,.1)/.1*0+.035*ss(1.05,.62,P[:,1])+.030*ss(1.30,1.43,P[:,1]) # abertura
    cap=lambda P:smax(np.abs(of(P)-.002)-.0062,np.maximum(-FURO(P),np.maximum(.605+.02*np.sin(np.arctan2(P[:,0],P[:,2])*3)-P[:,1],np.maximum(ab(P)-np.abs(P[:,0]+.0),-P[:,2])*-1*0+np.where(P[:,2]>0,ab(P)-np.abs(P[:,0]),-9))),.004)
    punho=lambda P:np.where(np.abs(P[:,0])>.17,.99-P[:,1],-9)*(P[:,1]<1.1)+np.where((np.abs(P[:,0])>.17)&(P[:,1]<1.1),0,-9)
    # três peças costuradas no ombro (corpo e duas mangas): o braço sobe sem arrastar o corpo do casaco
    cp=lambda P:cap(P)+dobras(P,1.0,.05,.003,2.5); cp.bb=(V(-.27,.58,-.24),V(.27,1.49,.25))
    def manga(b,s_):
        f=lambda P:smax(np.abs(b(P)-.0155-.004*ss(1.05,.95,P[:,1]))-.0060+dobras(P,1.17,.05,.003,3)+dobras(P,1.30,.05,.0025,2.5,2.)+dobras(P,1.03,.03,.002,3.),.948+.004*np.sin(P[:,2]*90)-P[:,1],.004); f.bb=(V(.08,.93,-.10),V(.32,1.50,.09)) if s_>0 else (V(-.32,.93,-.10),V(-.08,1.50,.09)); return f
    q=lambda *p:projeta(lambda P:of(P)-.0075,V(*p),6); L=[]
    for s in(1,-1): L+=[q([s*.055,1.38,.13],[s*.042,1.2,.2],[s*.044,1.0,.19],[s*.06,.8,.2],[s*.078,.64,.2]),q([s*.12,1.44,-.01],[s*.165,1.36,.06],[s*.17,1.30,.05]),q([s*.24,1.42,-.01],[s*.262,1.28,0],[s*.268,1.15,0],[s*.28,1.02,.01])]
    L+=[q([0,1.42,-.17],[0,1.2,-.17],[0,.95,-.17],[0,.66,-.2])]; m2=costuras(L,.013,.0014); rem=[(q([-.10,1.06,.15])[0],.030,'#7a8a6a'),(q([.11,.80,.15])[0],.036,'#8a4a34'),(q([-.255,1.13,.02])[0],.026,'#5a6e78'),(q([.07,1.22,-.16])[0],.040,'#a07a3c')]
    def rd(P): # remendos quadradinhos de pano
        d=np.full(len(P),9,F); i=np.zeros(len(P),int)
        for k,(p,w,_) in enumerate(rem): u=P-p; e=np.maximum(np.maximum(np.abs(u[:,0]*.96+u[:,1]*.28),np.abs(u[:,1]*.96-u[:,0]*.28)),np.abs(u[:,2])*.6)-w; n=e<d; d[n]=e[n]; i[n]=k
        return d,i
    def pc(c):
        x,r,m,e=base(c,'#b98a2e','#3d2413','#f0c866',1.,28),.42,0,0; k=m2(c.P)[1]; x=mix(x,cheio(c,'#efe0b4'),k*.9); r=np.clip(.40+.3*(fbm(c.P,26,3)-.4)+(1-c.ao)*.3,.2,1); e2=np.clip(np.clip(c.cv,0,1)*1.8*(.3+fbm(c.P,80,3))-.3,0,1); x=mix(x,cheio(c,'#e8d3a0'),e2*.8); d,i=rd(c.P); w=ss(.0008,-.0008,d)
        for j,(_,_,co) in enumerate(rem): y,ry,_,_=pano(c,co,'#22201c','#d8d0b8',None,f=60,trama=520); g=w*(i==j); x=mix(x,y,g); r=r*(1-g)+ry*g
        t=((c.P[:,0]+c.P[:,1]+c.P[:,2])/.010)%1; x=mix(x,cheio(c,'#e9ddc2'),ss(.0014,.0006,np.abs(d+.0032))*(t<.6)); s_=sal(c,.62,.74,.8); x=mix(x,cheio(c,'#dfe3d4'),s_); x=x*(1-.35*ss(.70,.60,c.P[:,1])*(1-s_))[:,None]; mu=ss(.62,.78,fbm(c.P,24,4)+.3*np.clip(c.N[:,1],0,1)-.12); x=mix(x,cheio(c,'#5f6b3a'),mu*.55); return x,np.clip(r+s_*.3+mu*.2,0,1),0,0
    dt=lambda P:m2(P)[0]+.0018*ss(.001,-.001,rd(P)[0])+.0007*(fbm(P,38,3)-.5)
    o.append(Peca('capa',cp,pc,['quadril','barriga','tronco','ovE','ovD','brE','brD','coE','coD'],.0062,2500,det=dt)); o[-1].zona=lambda v,n:v[:,1]>1.36 if n[:2]=='br' else np.ones(len(v),bool)
    for s_,b in((1,bE),(-1,bD)): L_='E' if s_>0 else 'D'; o.append(Peca('manga'+L_,manga(b,s_),pc,['ov'+L_,'br'+L_,'an'+L_],.0050,820,det=dt))
    # gola levantada
    gl=lambda P:np.maximum(np.abs(np.hypot(P[:,0],(P[:,2]+.03)*1.02)-(.096+.30*(P[:,1]-1.43)+.006*np.sin(np.arctan2(P[:,0],P[:,2])*4)))-.0055,np.maximum(np.maximum(P[:,1]-1.505-.018*np.cos(np.arctan2(P[:,0],P[:,2])),1.42-P[:,1]),np.where(P[:,2]>0,.052+.4*(P[:,1]-1.43)-np.abs(P[:,0]),-9)))*.8; gl.bb=(V(-.14,1.41,-.16),V(.14,1.54,.12)); mg=costuras([[(math.sin(a)*.117,1.494+.018*math.cos(a)*.8,-.03+math.cos(a)*.117) for a in np.linspace(.6,2*np.pi-.6,16)]]); o.append(Peca('gola',gl,lambda c:(base(c,'#a87a26','#3d2413','#f0c866',1.,28)*(1-mg(c.P)[1]*.0)[:,None]+mg(c.P)[1][:,None]*.25,.5,0,0),['tronco'],.0042,620,det=lambda P:mg(P)[0]+.0007*(fbm(P,38,3)-.5)))
    # alamares: botões de madeira de naufrágio com laço de corda
    for i,y in enumerate((1.30,1.20,1.09)):
        p=q([.050,y,.2])[0]; p2=q([-.046,y-.004,.2])[0]; g=gradiente(of,p[None])[0]; g/=np.linalg.norm(g); o.append(Peca('alamar',tubo([p+g*.007+V(-.016,.0,0),p+g*.0085,p+g*.007+V(.016,.001,0)],[.0044,.0066,.0044],3),lambda c:(base(c,'#8a5a34','#2c170d','#d8a56a',1,120,(.2,1,1)),.6,0,0),'barriga' if y<1.2 else 'tronco',.0015,130,det=lambda P:.0005*np.sin(fbm(P*V(.2,1,1),200,2)*30))); mid=(p+p2)/2+V(0,0,.014); o.append(Peca('laco',None,lambda c:pano(c,'#cbb27c','#5a4022','#f6e4b4'),'barriga' if y<1.2 else 'tronco',malha=corda_malha([p2+V(0,.004,.004),mid+V(0,.006,0),p+g*.010+V(.008,.009,0),p+g*.011+V(.012,0,0),p+g*.010+V(.008,-.009,0),mid+V(0,-.006,0),p2+V(0,-.004,.004)],.0026,40,3,3),dens=.6))
    return o,c0,of
def cinto_corda(of):
    o=[]; q=lambda P:projeta(lambda Q:of(Q)-.0125,P,8); a=np.linspace(0,2*np.pi,30); R=q(V(*[(math.cos(t)*.2,1.02+.012*math.sin(t*2),math.sin(t)*.2) for t in a])); R2=q(V(*[(math.cos(t)*.2,1.036+.010*math.sin(t*2+1),math.sin(t)*.2) for t in a])); no=q(V([.02,1.028,.2]))[0]; ms=[corda_malha(R,.0088,20,2,3),corda_malha(R2,.0088,20,2,3),corda_malha([no+V(-.02,.004,.004),no+V(-.006,.016,.016),no+V(.014,.002,.018),no+V(.0,-.014,.014),no+V(-.014,0,.012)],.0092,22,4,4),corda_malha([no+V(.004,-.006,.012),no+V(.010,-.06,.014),no+V(.006,-.13,.012),no+V(.012,-.19,.006)],.0078,22,4,4),corda_malha([no+V(-.006,-.006,.012),no+V(-.016,-.05,.014),no+V(-.012,-.10,.014),no+V(-.018,-.145,.010)],.0078,22,4,4)]
    o.append(Peca('corda',None,lambda c:pano(c,'#cbb27c','#5a4022','#f6e4b4'),'quadril',malha=soma(*ms),dens=.75))
    # lampião de bronze aceso no quadril esquerdo
    p=q(V([.19,.99,.10]))[0]+V(.030,-.035,.018); T=[]
    cg=junta([cilindro(p+V(0,.050,0),.030,.008,.002),cilindro(p+V(0,.058,0),.021,.012,.002),eli(p+V(0,.070,0),(.013,.012,.013)),cilindro(p+V(0,-.048,0),.033,.010,.0025),cilindro(p+V(0,-.056,0),.028,.008,.002),toro(p+V(0,.092,0),.0125,.0022,(90,35,0))]+[tubo([p+V(math.cos(a)*.0285,-.046,math.sin(a)*.0285),p+V(math.cos(a)*.0325,0,math.sin(a)*.0325),p+V(math.cos(a)*.0275,.048,math.sin(a)*.0275)],.0021,3) for a in np.arange(6)/6*2*np.pi],.0025)
    o.append(Peca('lampiao',cg,lambda c:metal(c,p=.75),'quadril',.0022,1000,det=det_metal,dens=1.2)); o.append(Peca('vidro',eli(p,(.0255,.046,.0255)),lambda c:(mix(cheio(c,'#ffb24a'),cheio(c,'#fff3c9'),ss(.03,.005,np.linalg.norm((c.P-p)*V(1,.6,1),axis=1)+.012*fbm(c.P,80,2))),.15,0,.95*ss(.050,.0,np.abs(c.P[:,1]-p[1]))),'quadril',.0035,160,ao=False))
    # molho de chaves e luneta do outro lado
    k0=q(V([-.17,1.01,.09]))[0]+V(-.012,-.03,.008); ks=[toro(k0,.021,.0022,(90,-55,0))]
    for i,(dx,l) in enumerate(((-.010,.052),(.0,.062),(.010,.046))): b=k0+V(dx*.6,-.021,-dx); ks+=[toro(b+V(0,-.007,0),.0062,.002,(90,-55+dx*1500,0)),tubo([b+V(0,-.013,0),b+V(dx*.3,-.013-l*.7,0)],[.0021,.0021],1),caixa(b+V(dx*.3+.004,-.013-l*.62,.0),(.009,.009,.0032),.0008,(0,20,0))]
    o.append(Peca('chaves',junta(ks,.0012),lambda c:metal(c,'#9a8a6a','#2c1f16','#f0e0b8','#7a4a30',.8),'quadril',.0014,620,det=det_metal))
    l0=q(V([-.12,.99,-.14]))[0]+V(-.012,-.01,-.020); d=V(-.10,-.99,-.08); d/=np.linalg.norm(d); lu=junta([tubo([l0+d*-.05,l0+d*.045],[.0175,.0175],1),tubo([l0+d*.045,l0+d*.10],[.0145,.0145],1),tubo([l0+d*.10,l0+d*.145],[.0115,.0115],1)]+[tubo([l0+d*(t-.004),l0+d*(t+.004)],[r,r],1) for t,r in((-.05,.0205),(.042,.0195),(.098,.0165),(.146,.0145))],.001); o.append(Peca('luneta',lu,lambda c:(lambda a,b,k:(mix(a[0],b[0],k),np.where(k>.5,b[1],a[1]),a[2]*(1-k),0))(metal(c),couro(c,'#4a2a1e','#170b08','#a8714a'),ss(-.044,-.042,(c.P-l0)@d)*ss(.036,.034,(c.P-l0)@d)),'quadril',.0024,520,det=lambda P:det_metal(P)+.0003*np.sin(((P-l0)@d)*1500)*(((P-l0)@d)<.034),dens=1.)); return o
def botas():
    o=[]
    for s in(1,-1):
        L='E' if s>0 else 'D'; cx=s*.104; g=junta([tubo([(cx,.375,-.014),(cx,.27,-.018),(cx,.14,-.022),(cx,.085,-.022)],[.0665,.061,.0535,.0525]),eli((cx,.058,-.034),(.048,.050,.056)),eli((cx+s*.004,.056,.04),(.050,.043,.075)),eli((cx+s*.007,.045,.112),(.050,.036,.052))],[0,.03,.03,.024]); g2=inter(inter(g,lambda P:.018-P[:,1],.004),lambda P:P[:,1]-.372,.004); f=lambda P,g2=g2:g2(P)+dobras(P,.12,.035,.004,3.)+dobras(P,.24,.05,.003,2.4,1.); f.bb=(V(cx-.08,.01,-.1),V(cx+.08,.38,.19)); fa=lambda P:np.abs(P[:,1]-.030-.012*(P[:,2]>.07))
        def pt(c,fa=fa): x=base(c,'#28443f','#0a1413','#6fa393',1.,40); x=mix(x,cheio(c,'#c4b48a'),ss(.010,.007,fa(c.P))*.85); s_=sal(c,.045,.10,.6); x=mix(x,cheio(c,'#8f9c90'),s_); return x,np.clip(.36+.3*fbm(c.P,40,3)+s_*.3,0,1),0,0
        o.append(Peca('bota'+L,f,pt,['ca'+L,'pe'+L,'dp'+L],.0046,900,det=lambda P,fa=fa:.0022*ss(.011,.008,fa(P))+.0005*(fbm(P,50,3)-.5)))
        do=casca(tubo([(cx,.318,-.0165),(cx,.374,-.014)],[.0665,.0745],3),.0065,lambda P:np.maximum(.322-P[:,1]+.004*np.sin(np.arctan2(P[:,2],P[:,0]-cx)*3),P[:,1]-.372),.004); o.append(Peca('dobra'+L,do,lambda c:(base(c,'#8a6a3c','#2c1d10','#d9b878',1,40),.7,0,0),'ca'+L,.0038,420,det=lambda P:.0005*(fbm(P,60,3)-.5)))
        so=junta([eli((cx+s*.002,.013,-.032),(.052,.034,.058)),eli((cx+s*.004,.013,.045),(.051,.034,.08)),eli((cx+s*.007,.013,.116),(.054,.034,.055))],.03); so=inter(inter(so,lambda P:P[:,1]-.024,.003),lambda P:-P[:,1]+.0005,.003); o.append(Peca('sola'+L,so,lambda c:(base(c,'#1c1a18','#060505','#5a5048',1,60),.9,0,0),['pe'+L,'dp'+L],.004,280,det=lambda P:-.0025*ss(.35,.6,np.sin(P[:,2]*330)*.5+.5)*(P[:,1]<.004)))
    return o
def craca(p,n,r): # craca: coninho canelado com boca
    n=n/np.linalg.norm(n); a=tubo([p-n*r*.3,p+n*r*.95],[r,r*.52],1); b=tubo([p+n*r*.55,p+n*r*1.4],[r*.30,r*.36],1); return corta(a,b,r*.12)
def barba(pel):
    T=[]
    for i in range(23): # barba cheia
        a=(i/22-.5)*2.3; x=math.sin(a)*.070; z=math.cos(a)*.052+.026; y=1.572+.030*abs(math.sin(a))**1.5; l=.150-.075*abs(math.sin(a))+rn.uniform(-.012,.012); T.append(([(x*.94,y+.004,z-.008),(x*1.10,y-.030,z+.016),(x*.90,y-l*.62,z+.024),(x*.46,y-l,z+.012+.006*math.sin(i*2.1))],[.0125,.0160,.0125,.0012],4))
    for i in range(11): a=(i/10-.5)*1.7; x=math.sin(a)*.040; T.append(([(x,1.553,math.cos(a)*.03+.050),(x*1.1,1.525,math.cos(a)*.035+.062),(x*.8,1.462,.092),(x*.35,1.405+rn.uniform(-.012,.012),.090)],[.013,.0165,.012,.0012],4))
    for s in(1,-1): # bigode e costeletas
        for k in range(4): T.append(([(s*.002,1.589+.002*k,.1035-.002*k),(s*(.018+.002*k),1.5865-.003*k,.1045-.003*k),(s*(.036+.004*k),1.574-.006*k,.093-.004*k),(s*(.052+.004*k),1.548-.012*k,.082-.006*k)],[.0062,.0078,.0066,.0009],4))
        T.append(([(s*.081,1.64,.012),(s*.084,1.612,.012),(s*.080,1.585,.016),(s*.074,1.553,.026)],[.0062,.0105,.0125,.004],4))
        for k in range(5): T.append(([(s*(.074-.012*k),1.655,-.055-.012*k),(s*(.084-.012*k),1.625,-.062-.012*k),(s*(.088-.013*k),1.585,-.066-.010*k),(s*(.092-.013*k),1.560+.004*(k%2),-.060-.012*k)],[.010,.0125,.010,.0012],4))
    ff=fios(T,5,2.2); f=junta([tubo(*t) for t in T],.0042); o=[Peca('barba',f,cabelo_fios(ff,'#c9c4ba','#4a4448','#fbf7ee'),['cabeca'],.0036,3300,det=lambda P:.0012*ff(P)[0],dens=1.05)]
    # duas trancinhas com contas de concha
    for s in(1,-1):
        P0=[(s*.018,1.45,.104),(s*.023,1.41,.108),(s*.025,1.37,.106)]; B=[]
        for k in range(3): B.append((np.array([V(*P0[0])+(V(*P0[2])-V(*P0[0]))*t+V(math.sin(t*15+k*2.09)*.0058,0,math.sin(t*30+k*4.18)*.0032) for t in np.linspace(0,1,16)]),[.0052]*16,1))
        fb=fios(B,3,2.); o.append(Peca('trancinha',junta([tubo(*b) for b in B],.001),cabelo_fios(fb,'#c9c4ba','#4a4448','#fbf7ee'),'cabeca',.0018,300,det=lambda P,fb=fb:.0006*fb(P)[0]))
        for y,co in((1.402,'#2fb7ad'),(1.372,'#d9583c')): o.append(Peca('conta',toro((s*.0245,y,.107),.0072,.0042),lambda c,co=co:(base(c,co,'#22140f','#ffffff',1,90),.25,0,0),'cabeca',.0014,90,dens=.9))
    for s in(1,-1): # sobrancelhas de taturana
        S=[]
        for i in range(8): t=i/7; q=projeta(pel,V([s*(.009+.044*t),1.667+.006*math.sin(t*2.4)-.004*t,.10-.028*t*t],[s*(.017+.046*t),1.674+.005*math.sin(t*2.4)-.006*t,.10-.033*t*t]),5); g=gradiente(pel,q); S.append(([q[0]+g[0]*.001,(q[0]+q[1])/2+g[0]*.0055,q[1]+g[1]*.0045+V(s*.006,.002,0)],[.0034,.0042,.0004],3))
        fs=fios(S,4,2.); o.append(Peca('taturana',junta([tubo(*x) for x in S],.0016),cabelo_fios(fs,'#c9c4ba','#4a4448','#fbf7ee'),'cabeca',.0015,300,det=lambda P,fs=fs:.0006*fs(P)[0]))
    return o
def chapeu():
    o=[]; ce=V(0,1.700,-.014); R=(-9,0,0); M=rotm(R)
    def loc(P): p=(P-ce)@M; a=np.arctan2(p[:,0],p[:,2]); r=np.hypot(p[:,0],p[:,2]*.93); return p,a,r
    def f(P):
        p,a,r=loc(P); co=eli((0,0,0),(.0995,.094,.110))(p); copa=np.maximum(np.abs(co-.002)-.0045,-p[:,1]-.001); ab=.058+.034*(1-np.cos(a))*.5*1.8+.006*np.sin(a*5+.6); yb=.004-.28*(r-.098)+.16*np.maximum(np.cos(a),0)*np.maximum(r-.10,0)-.10*(1-np.cos(a))*np.maximum(r-.10,0)+.007*np.sin(a*3+.8)*ss(.10,.16,r); aba=np.maximum(np.abs(p[:,1]-yb)-.0042,np.maximum(r-.100-ab,.093-r)); return smin(copa,aba,.012)*.82+dobras(P,1.755,.03,.0012,2.)
    f.bb=(V(-.25,1.60,-.29),V(.25,1.82,.20)); tq=lambda t,rr,y:ce+M@V(math.sin(t)*rr,y,math.cos(t)*rr/.93)
    L=[projeta(f,V(*[ce+M@V(math.sin(a)*.07*math.sin(b),.12*math.cos(b),math.cos(a)*.075*math.sin(b)) for b in np.linspace(-1.35,1.35,12)]),8) for a in(0,math.pi/3*1,math.pi/3*2)]
    L+=[projeta(f,V(*[tq(t,.098+k*(.058+.034*(1-math.cos(t))*.9),.05) for t in np.linspace(0,2*np.pi,28)]),8) for k in(.30,.58,.86)]; mm=costuras(L,.012,.0013)
    def p(c): x=base(c,'#a87a26','#3a2011','#ecc261',1.,28); k=mm(c.P)[1]; x=mix(x,cheio(c,'#efe0b4'),k*.9); e=np.clip(np.clip(c.cv,0,1)*1.8*(.3+fbm(c.P,80,3))-.3,0,1); x=mix(x,cheio(c,'#e8d3a0'),e*.8); m=ss(.56,.70,fbm(c.P,26,4)); x=mix(x,cheio(c,'#4f6a45'),m*.6*(c.N[:,1]>-.2)); return x,np.clip(.42+.3*fbm(c.P,30,3)+m*.2,0,1),0,0
    o.append(Peca('chapeu',f,p,'cabeca',.0046,1900,det=lambda P:mm(P)[0]+.0007*(fbm(P,38,3)-.5)))
    cs=[]
    for (dx,dy,dz) in((.075,.06,.05),(.082,.05,.032),(.072,.075,.028),(.088,.038,.052),(-.06,.085,-.03),(-.072,.075,-.015)): q=projeta(f,(ce+V(dx,dy,dz)*1.15)[None],8); g=gradiente(f,q)[0]; cs.append(craca(q[0],g,rn.uniform(.006,.0105)))
    o.append(Peca('cracas',junta(cs,.002),lambda c:concha(c,'#d8d0bd','#5d5348','#fffaf0'),'cabeca',.0019,460,det=lambda P:.0006*ss(.1,.4,np.sin(np.arctan2(P[:,0]*900%6.28,P[:,2]*900%6.28)*3))))
    fz=projeta(f,V(*[tq(t,.105,.02) for t in np.linspace(0,2*np.pi,24)]),6); o.append(Peca('fita_chapeu',None,lambda c:pano(c,'#cbb27c','#5a4022','#f6e4b4'),'cabeca',malha=corda_malha(fz+gradiente(f,fz)*.003,.0042,30,2,3),dens=.7)); return o
def cachimbo():
    p=junta([tubo([(-.016,1.5715,.090),(-.026,1.568,.114),(-.036,1.560,.136)],[.0032,.0036,.0046],3),tubo([(-.036,1.556,.136),(-.0385,1.583,.142)],[.0105,.0125],1)],.004); p=corta(p,tubo([(-.0385,1.575,.142),(-.040,1.60,.144)],[.0085,.0095],1),.0015)
    return [Peca('cachimbo',p,lambda c:(mix(base(c,'#5a2c1a','#1a0a06','#b0693f',1,90),cheio(c,'#ff7a2a'),ss(.0095,.004,np.linalg.norm(c.P-V(-.0385,1.576,.142),axis=1))),.32,0,.8*ss(.0085,.003,np.linalg.norm(c.P-V(-.0385,1.576,.142),axis=1))),'cabeca',.0014,340)]
def caranguejo(of):
    c0=projeta(lambda P:of(P)-.005,V([-.135,1.50,-.01]),8)[0]; g=V(-.18,.97,.1); f=[eli(c0+V(0,.016,0),(.024,.0125,.0185),(0,-20,10))]; ol=[]
    fr=V(-.30,0,.95); la=V(.95,0,.30)
    for s in(1,-1):
        for i in range(3): b=c0+la*s*.018+fr*(.006-.009*i)+V(0,.013,0); f.append(tubo([b,b+la*s*.018+fr*(.004-.008*i)+V(0,.011,0),b+la*s*.031+fr*(.006-.012*i)+V(0,-.013-.003*s,0)],[.0034,.0030,.0008],3))
        b=c0+la*s*.017+fr*.012+V(0,.015,0); e=b+la*s*.014+fr*.016+V(0,.006,0); h=e+fr*.012-la*s*.006+V(0,.006,0); f+=[tubo([b,e,h],[.0042,.0044,.005],3),eli(h+fr*.006,(.0085,.0095,.0062),(0,-20,0)),tubo([h+fr*.008+V(0,.005,0),h+fr*.017+V(0,.010,0)],[.0038,.0009],1),tubo([h+fr*.008+V(0,-.002,0),h+fr*.018+V(0,.003,0)],[.0032,.0008],1)]; t=c0+la*s*.0075+fr*.017+V(0,.020,0); f.append(tubo([t,t+V(0,.010,0)],[.0018,.0018],1)); ol.append(eli(t+V(0,.0125,0),(.0036,.0036,.0036)))
    ff=junta(f,.003); return [Peca('caranguejo',ff,lambda c:coral(c,'#e0672f','#5e1f14','#ffc27a'),['tronco','ovD'],.0017,900,det=lambda P:.0005*ss(.4,.1,worley(P,300)[0])),Peca('olhinhos',junta(ol,0),lambda c:(np.where((c.N@fr>.4)[:,None],lin('#ffffff')*0+.95,lin('#0a0a0c')),.06,0,0),['tronco','ovD'],.0011,120,ao=False)]
def tudo():
    pel=cabeca(); ro,c0,of=roupa(); tat=lambda c,x:mix(x,cheio(c,'#2c4a52'),(ss(.0022,.0012,np.minimum(np.abs(c.P[:,2]-.016)+np.maximum(0,np.abs(c.P[:,1]-.872)-.014),np.minimum(np.abs(np.hypot(c.P[:,2]-.016,c.P[:,1]-.868)-.011)+9*(c.P[:,1]>.868),np.abs(c.P[:,1]-.881)+np.maximum(0,np.abs(c.P[:,2]-.016)-.007))))*(np.abs(c.P[:,0])>.243)*.8)) # âncora tatuada no dorso
    maos=[iuna.mao(s,luva=None,b=PELE_B[0],extra=tat) for s in(1,-1)]
    L=[Peca('cabeca',pel,pele,['pescoco','cabeca','tronco'],.0026,5000,det=dpele,sim=True,foco=FOCO,dens=1.4)]+iuna.olhos(('#4a2a12','#c98a3a','#1c0d06'),-1,lambda c:(pele(c)[0]*.86,.55,0,0))+ro+maos+cinto_corda(of)+botas()+barba(pel)+chapeu()+cachimbo()+caranguejo(of); L[0].aomin=lambda P:.62*ss(1.612,1.598,P[:,1]); return L
