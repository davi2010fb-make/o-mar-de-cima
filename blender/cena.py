from lib import *
def tabuado(a,b,passo): # tabuas de casco pintadas em faixas: escorrido de sal e ferrugem, pe umido
    A,B=lin(a),lin(b)
    def f(P,N):
        M=np.repeat(P.reshape(-1,3,3).mean(1),3,0) if len(P)%3==0 else P; t=np.floor(M[:,1]/passo).astype(int)%2; an=np.arctan2(P[:,0],P[:,2]); k=np.sin(an*13+np.floor(an*4)*2.1)*np.sin(an*31+1.3)
        s1=np.clip(k*.5+.5,0,1)**3*(.55+.45*np.sin(P[:,1]*1.1+an*5)); C=np.where(t[:,None]==0,A,B)*(1-.42*s1[:,None])
        pe=np.clip(1-(P[:,1])/3.2,0,1)[:,None]; return C*(1-pe*.6)+lin('#3d4a35')*pe*.6
    return f
def lasca(c): # pedra solta: base umida, veio claro, musgo no topo
    A=lin(c)
    def f(P,N):
        v=np.sin(P[:,0]*7+np.sin(P[:,1]*9)*1.6+P[:,2]*4); w=np.sin(P[:,1]*13+P[:,0]*3)*np.sin(P[:,2]*11)
        C=A*(.72+.22*v[:,None]*.5+.16*w[:,None]); mu=np.clip((N[:,1]-.45)*2.2,0,1)*np.clip(.6+w*.6,0,1); C=C*(1-mu[:,None]*.65)+lin('#5d6a3a')*mu[:,None]*.65
        return C*(.9+.35*np.clip(P[:,1]/.55,0,1))[:,None]
    return f
def pedra(m,r,pos,cor,rot=(0,0,0),am=.13,fr=1.5,sub=2,mat=PEDRA): return m.eli(r,pos,cor,mat,rot,sub,am,fr)
CR=['#f0644a','#ff8f6b','#e84d7a','#ffc27a','#7b5bd6','#35b8b0']
def armas():
    m=Modelo('sabre',.08,.4); pts=[]; n=16; bm=bmesh.new(); an=[]
    for i in range(n):
        t=i/(n-1); y=.07+t*.84; z=.2*t*t; w=.034*(1+.35*math.sin(t*3.0))*(1 if t<.8 else max(.02,1-((t-.8)/.2)**1.8)); an.append([bm.verts.new(p) for p in((0,y+.0,z+w),(.0065,y,z-w*.2),(.0045,y,z-w),(-.0045,y,z-w),(-.0065,y,z-w*.2))])
    for A,B in zip(an,an[1:]): [bm.faces.new([A[k],B[k],B[(k+1)%5],A[(k+1)%5]]) for k in range(5)]
    bm.faces.new(an[0]); bm.faces.new(an[-1]); m.add(finaliza(bm,grad('#e9dfc8','#fff7e6',.1,.8),(.22,.1,0,.25),28)); m.tubo([(0,.12+i*.06,-.026+.2*((i*.06+.05)/.84)**2) for i in range(12)],.0042,'#49d9cf',GLOW(.6),5); m.torno([(.02,.075),(.05,.06),(.056,.045),(.03,.03)],'#d8a24a',BRONZE,seg=18,ell=1.4); m.tubo([(0,.04,0),(0,-.06,-.004),(0,-.15,.006)],[.0165,.0175,.0155],'#5a2318',COURO,10); [m.torno([(.0175,-.004),(.0205,0),(.0175,.004)],'#d8a24a',BRONZE,pos=(0,-.02-i*.035,-.003),seg=12) for i in range(4)]; m.eli((.021,.024,.021),(0,-.17,.008),'#efe3cf',(.3,0,0,.2)); m.tubo([(0,.05,.055),(0,-.03,.085),(0,-.13,.05),(0,-.16,.014)],[.007,.0065,.006,.006],'#d8a24a',BRONZE,7); exporta(m)
    m=Modelo('arpao',.05,.4); m.tubo([(0,0,-.5),(0,0,.3)],.012,'#5d3420',MAD,7); m.torno([(0,.24),(.016,.14),(.03,.08),(.012,.05),(.014,0)],'#dfe6e8',ACO,pos=(0,0,.3),rot=(90,0,0),seg=8); [m.poli([(0,0),(.05,-.07),(.012,-.02)],.008,'#dfe6e8',ACO,pos=(0,0,.44),rot=(90,0,a),bev=0) for a in(0,120,240)]; exporta(m)
    m=Modelo('ferro',.1,.45); m.tubo([(0,-.35,0),(0,1.0,0)],.021,'#4a3a2c',MAD,8); m.tubo([(0,.98,-.3),(0,1.12,-.24),(0,1.18,0),(0,1.12,.24),(0,.98,.3)],[.01,.028,.034,.028,.01],'#5c6a6c',(.5,1,0,.6),8); m.torno([(.0,.2),(.035,.1),(.04,0)],'#5c6a6c',(.5,1,0,.6),pos=(0,1.17,0),seg=8); m.torno([(.026,.8),(.036,.82),(.036,.92),(.026,.94)],'#8d6a34',BRONZE,seg=12); exporta(m)
def bichos():
    # baiacu
    m=Modelo('baiacu',.3,.5); m.eli((.5,.46,.52),(0,0,0),grad('#fff0cf','#e8a53a',-.3,.25),(.45,0,0,.35),sub=3)
    for i in range(54):
        y=1-(i+.5)/27; r=math.sqrt(max(0,1-y*y)); a=i*2.4; d=Vector((r*math.cos(a),y,r*math.sin(a)))
        if d.z>.75: continue
        q=Vector((0,1,0)).rotation_difference(d).to_euler(); m.torno([(0,.2),(.035,0)],'#7a3a24',(.4,0,0,.2),pos=d*.46,rot=[math.degrees(v) for v in q],seg=5)
    for x in(-1,1): m.eli((.13,.14,.08),(x*.23,.14,.42),'#fffdf5',OLHO,sub=3); m.eli((.07,.08,.04),(x*.235,.14,.485),'#ff4a2a',GLOW(.5)); m.eli((.03,.035,.02),(x*.235,.14,.52),'#1a0a0a',OLHO); 
    m.torno([(.05,0),(.11,.02),(.1,.05),(.05,.06)],'#ff8f6b',PELE,pos=(0,-.1,.46),rot=(90,0,0),seg=14)
    for L,x in(('E',1),('D',-1)): m.p('ab'+L,(x*.47,0,0)); m.poli([(0,-.1),(x*.3,-.2),(x*.36,0),(x*.3,.2),(0,.1)],.03,'#ff8f6b',PELE,pos=(x*.45,0,-.05),bev=.008)
    m.p('rabo',(0,0,-.5)); m.poli([(0,-.08),(.3,-.24),(.24,0),(.3,.24),(0,.08)],.03,'#ff8f6b',PELE,pos=(0,0,-.48),rot=(0,90,0),bev=.008); exporta(m)
    # Casco: caranguejo-eremita gigante com um navio como concha
    m=Modelo('casco',1.6,.6); c=lambda P,N:lin('#8c2f2a')*(.75+.5*np.clip(N[:,1:2],0,1))+np.array([.05,.02,.0])*(np.sin(P[:,0:1]*9)*np.sin(P[:,2:3]*8)>.3); cm=(.45,0,0,.7)
    m.p('corpo2',(0,2.0,0)); m.funde([m.eli((1.5,.85,1.3),(0,2.0,.7),c,cm,sub=3),m.eli((1.0,.6,.7),(0,2.1,1.7),c,cm,sub=3)]+[m.torno([(0,.5),(.16,0)],c,cm,pos=(x,2.6,1.6+abs(x)*-.2),rot=(35,0,-x*25),seg=8) for x in(-.9,-.45,.45,.9)],.1,1500,1,ang=50)
    casco_navio(m,(0,2.5,-1.4),(-24,180,8),.42); 
    for i in range(16): m.funde([pedra(m,(R.uniform(.2,.45),)*3,(R.uniform(-1.6,1.6),R.uniform(3.0,4.6),R.uniform(-3.4,.2)),R.choice(CR),am=.25,fr=4,sub=1)],.12,60,0)
    m.p('nucleo',(0,2.35,-3.9),'corpo2'); m.eli((.62,.62,.5),(0,2.7,-4.0),'#b86bff',GLOW(.85),sub=3)
    m.p('cabeca',(0,2.3,2.2),'corpo2'); 
    for x in(-1,1): m.tubo([(x*.3,2.4,2.1),(x*.4,2.9,2.4),(x*.42,3.2,2.6)],[.1,.08,.07],c,cm,8); m.eli((.17,.2,.17),(x*.42,3.32,2.64),'#ffb03a',GLOW(.7),sub=3); m.tubo([(x*.2,2.2,2.3),(x*.7,2.8,3.4),(x*1.4,2.6,4.6)],[.05,.03,.008],c,cm,6)
    [m.tubo([(x*.14,1.8,2.2),(x*.16,1.4,2.45),(x*.08,1.15,2.4)],[.09,.07,.02],c,cm,7) for x in(-2,-1,1,2)]
    for L,x,g in(('E',1,1.35),('D',-1,.95)):
        m.p('br'+L,(x*1.35,2.0,1.4),'corpo2'); m.funde([m.tubo([(x*1.3,2.0,1.4),(x*2.3,2.2,2.1),(x*2.5,1.9,2.9)],[.32,.34*g,.3*g],c,cm,10,am=.06,fr=3),m.eli((.4*g,.4*g,.4*g),(x*2.4,2.1,2.3),c,cm)],.09,520,1,ang=50)
        m.p('an'+L,(x*2.5,1.9,2.9),'br'+L); m.funde([m.eli((.55*g,.48*g,.75*g),(x*2.45,1.85,3.5),c,cm,sub=3),m.tubo([(x*2.75,1.75,3.9),(x*2.8,1.6,4.6),(x*2.5,1.5,5.2)],[.36*g,.25*g,.04],c,cm,10)]+[m.torno([(0,.2),(.1,0)],'#f3dcb0',cm,pos=(x*(2.62-.05*i),1.72,4.3+i*.25),rot=(0,0,x*90),seg=6) for i in range(3)],.085,800,1,ang=50); m.p('pin'+L,(x*2.2,2.0,3.9),'an'+L); m.funde([m.tubo([(x*2.2,2.05,3.8),(x*2.1,2.15,4.5),(x*2.4,1.75,5.15)],[.27*g,.2*g,.03],c,cm,9)],.08,240,1,ang=50)
    for i in range(3):
        for L,x in(('E',1),('D',-1)): z=1.0-i*.95; m.p('p%d%s'%(i,L),(x*1.2,1.9,z),'corpo2'); m.funde([m.tubo([(x*1.1,1.9,z),(x*1.7,2.4,z-.05*i),(x*2.3,2.7,z-.1*i)],[.25,.25,.2],c,cm,8,am=.05,fr=3),m.eli((.23,.23,.23),(x*2.3,2.7,z-.1*i),c,cm)],.08,300,1,ang=50); m.p('t%d%s'%(i,L),(x*2.3,2.7,z-.1*i),'p%d%s'%(i,L)); m.funde([m.tubo([(x*2.28,2.72,z-.1*i),(x*3.05,1.6,z-.2*i),(x*3.5,.0,z-.25*i)],[.2,.17,.025],c,cm,8,am=.05,fr=3)],.075,320,1,ang=50)
    exporta(m)
    # baleia de luz
    m=Modelo('baleia',3,.45); pc=lambda P,N:np.where(N[:,1:2]<-.25,lin('#d6efe8'),lin('#1c5a74')*(.8+.5*np.clip(N[:,1:2],0,1))); wm=(.35,0,.02,.3); m.p('corpo2',(0,0,0)); m.funde([m.tubo([(0,-.1,9.5),(0,0,8),(0,.1,5),(0,.2,1),(0,.1,-3),(0,0,-6.5)],[.9,1.9,2.9,3.0,2.1,1.0],pc,wm,24),m.eli((1.9,1.3,2.6),(0,-.7,7.2),pc,wm,sub=3)],.3,2600,3,ang=80)
    for k in range(7): x=(k-3)*.42; m.tubo([(x*.6,-1.75,8.6),(x*1.2,-2.7+abs(x)*.25,5),(x,-2.75+abs(x)*.2,1),(x*.5,-2.2,-1.5)],.05,'#7fe9dc',GLOW(.35),4)
    for i in range(46): a=R.uniform(-1.2,1.2); z=R.uniform(-5,8.5); r=float(np.interp(z,[-6.5,-3,1,5,8,9.5],[1.0,2.1,3.0,2.9,1.9,.9])); m.eli(R.uniform(.05,.14),(math.sin(a)*r*1.0,.12+math.cos(a)*r*1.0,z),'#8ffcf0',GLOW(.8),sub=1)
    for x in(-1,1): m.eli((.1,.16,.2),(x*2.0,-.3,7.6),'#ffe9b0',GLOW(.5))
    for L,x in(('E',1),('D',-1)): m.p('nad'+L,(x*2.6,-.8,4.2),'corpo2'); m.funde([m.eli((2.6,.22,.95),(x*4.7,-1.1,3.2),pc,wm,(0,x*24,-x*8),sub=3)],.17,420,2,ang=70)
    m.p('cau',(0,0,-6),'corpo2'); m.funde([m.tubo([(0,0,-5.8),(0,0,-8.5),(0,0,-10.4)],[1.05,.6,.35],pc,wm,14)]+[m.eli((2.0,.16,.95),(x*1.7,0,-11),pc,wm,(0,x*-28,0),sub=3) for x in(-1,1)],.18,900,2,ang=70); exporta(m)
    m=Modelo('peixe',.0,.3); m.eli((.07,.15,.32),(0,0,.05),grad('#ffd9a0','#ff7a52',-.12,.1),(.25,.3,.12,0),sub=1); m.poli([(-.26,0),(-.46,.16),(-.4,0),(-.46,-.16)],.02,'#ff9a6b',(.3,0,.1,0),rot=(0,-90,0)); exporta(m)
    m=Modelo('medusa',.0,.3); m.torno([(0,.42),(.2,.4),(.42,.28),(.55,.05),(.52,-.06),(.42,-.04),(0,.08)],grad('#5b3fd0','#ff8fc9',-.1,.42),GLOW(.32),seg=20,ond=.04,nond=8); 
    for i in range(10): a=i/10*TAU; r=.36; m.tubo([(math.cos(a)*r,-.03,math.sin(a)*r)]+[(math.cos(a+k*.25)*r*(1-.12*k)+.05*math.sin(k*2+i),-.03-.38*k,math.sin(a+k*.25)*r*(1-.12*k)) for k in range(1,6)],[.022,.02,.017,.013,.01,.003],'#ffa8dc',GLOW(.28),4)
    exporta(m)
def casco_navio(m,pos=(0,0,0),rot=(0,0,0),e=1.0,cor='#5a4030',quebra=0):
    # casco: seções ao longo de Z
    T=mtx(pos,rot,(e,e,e)); L=[(-9,1.6,2.6,.6),(-7.5,2.4,3.0,.1),(-4,2.9,3.1,-.1),(0,3.0,3.0,-.2),(4,2.6,3.2,0),(7,1.5,3.7,.4),(9,.12,4.4,1.4)]; bm=bmesh.new(); an=[]
    for z,w,h,b in L:
        pf=[(-w,h),(-w*1.02,h*.62),(-w*.8,h*.28+b*.5),(-w*.35,b*.8),(0,b*.6-.12),(w*.35,b*.8),(w*.8,h*.28+b*.5),(w*1.02,h*.62),(w,h)]; an.append([bm.verts.new((x,y,z)) for x,y in pf])
    for i,(A,B) in enumerate(zip(an,an[1:])): [bm.faces.new([A[k],B[k],B[k+1],A[k+1]]) for k in range(8) if not(quebra and (i*7+k*3)%11 in(2,5))]
    if not quebra: bm.faces.new(an[0])
    bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=2,use_grid_fill=True); f=lambda P,N:lin(cor)*(.62+.6*((np.floor(P@np.array([.0,1,.0])*5.2/e)%2))[:,None]*.5+.25)
    m.add(finaliza(bm,f,MAD,40,[('SOLIDIFY',dict(thickness=.14))],T))
    for i in range(1,len(L)-1):
        z,w,h,b=L[i]; q=[T@Vector(p) for p in((-w*1.04,h+.15,z),(-w*1.07,h*.6,z),(-w*.85,h*.26+b*.5,z),(0,b*.5-.2,z),(w*.85,h*.26+b*.5,z),(w*1.07,h*.6,z),(w*1.04,h+.15,z))]; m.tubo(q,.11*e,'#3a2a20',MAD,5)
    for s in(-1,1): m.tubo([T@Vector((s*w*1.04,h+.08,z)) for z,w,h,b in L],.13*e,'#7d5a3a',MAD,6)
def cenario():
    m=Modelo('elo',2.5,.6); m.tubo([(math.sin(a)*2.6,math.cos(a)*4.1*(1),0) if True else 0 for a in(i/22*TAU for i in range(24))],.95,lambda P,N:lin('#4c5458')+(lin('#a5552e')-lin('#4c5458'))*np.clip(np.sin(P[:,0:1]*2.1+P[:,1:2]*1.7)*np.sin(P[:,1:2]*3.1+P[:,2:3]*4)+.35,0,1),(.6,.75,0,1),12,False,am=.05,fr=1.2); 
    for i in range(12): a=R.uniform(0,TAU); m.funde([pedra(m,(R.uniform(.25,.5),R.uniform(.15,.3),R.uniform(.25,.5)),(math.sin(a)*3.2,math.cos(a)*4.6,R.uniform(-.6,.6)),R.choice(CR),am=.3,fr=3,sub=1)],.14,50,0)
    exporta(m)
    m=Modelo('base_ancora',3,.6); m.torno([(7.5,-3),(7,.0),(6.2,.5),(4.6,.7),(4.2,1.6),(3.4,1.9),(0,1.9)],listras('#6b7a7c','#5a686b','#77878a',passo=.33),PEDRA,seg=28); 
    for i in range(8): a=i/8*TAU; m.box((1.0,1.6,.5),(math.cos(a)*6.3,.7,math.sin(a)*6.3),'#4c5a5e',PEDRA,rot=(0,-math.degrees(a)+90,0),bev=.12); m.box((.5,.9,.1),(math.cos(a)*6.58,.75,math.sin(a)*6.58),'#ff7a4a',GLOW(.5),rot=(0,-math.degrees(a)+90,0),bev=.03)
    m.torno([(1.6,1.9),(1.7,2.5),(1.2,2.9),(1.2,4.2),(1.5,4.4),(1.5,4.8),(0,4.8)],'#8d6a34',(.5,.9,0,.8),seg=18); m.c('c',0,0,6.2,-3,.55); m.c('c',0,0,3.6,-3,1.9); m.c('c',0,0,1.5,1,4.8); exporta(m)
    for k,c in enumerate(CR[:4]):
        m=Modelo('coral%d'%k,.9,.3 if k==2 else .55); c2=lin(c)*.35; gg=lambda y1:(lambda P,N:c2+(lin(c)-c2)*np.clip(P[:,1:2]/y1,0,1))
        if k==0:
            def ramo(p,d,r,n):
                q=p+d*(1.15*r/.22); a=[m.tubo([p,(p+q)/2+Vector((R.uniform(-.1,.1),0,R.uniform(-.1,.1))),q],[r,r*.9,r*.75],gg(5),(.7,0,.02,.7),7)]
                if n: 
                    for _ in range(2 if n<3 else 3): a+=ramo(q,(d+Vector((R.uniform(-.9,.9),R.uniform(.0,.5),R.uniform(-.9,.9)))).normalized(),r*.72,n-1)
                else: a.append(m.eli(r*.95,q,'#ffe0c8',(.6,0,.12,.3),sub=1))
                return a
            m.funde(ramo(Vector((0,-.3,0)),Vector((0,1,0)),.34,4),.085,2300,1,ang=60)
        if k==1: # esponja-tubo: anéis de crescimento e boca torta
            for x,z,h in((0,0,3.0),(.62,.2,2.1),(-.5,.35,2.5),(.1,-.6,1.7),(-.35,-.5,1.1),(.5,-.5,1.3)):
                q=[(.15,-.3)]+[(.17+.17*t**1.5+.028*math.sin(t*h*9+x*7),h*t) for t in np.linspace(.06,.93,9)]+[(.40,h*.99),(.435,h*1.03),(.36,h*1.035),(.27,h*.96),(.22,h*.8)]
                m.torno(q,lambda P,N,h=h:(lin('#8a4a3c')+(lin('#e08a5e')-lin('#8a4a3c'))*np.clip(P[:,1:2]/h,0,1)**.8)*(.8+.3*np.sin(P[:,1:2]*9+x*7)),(.75,0,.0,.8),pos=(x,0,z),rot=(x*9,0,-z*9),seg=14,ond=.055,nond=5,fecha=False,ang=65)
        if k==2: # coral-alface: folhas onduladas de borda clara, saindo de um pé só
            Q=random.Random(41)
            def folha(a,W,H,cur,y0=-.25,NU=20,NV=4): # leque arredondado: ângulo x raio
                bm=bmesh.new(); d=Vector((math.cos(a),0,math.sin(a))); t=Vector((-d.z,0,d.x)); f1,f2=Q.uniform(0,TAU),Q.uniform(0,TAU); fr=Q.choice((3,4)); g=[]
                for i in range(NU+1):
                    u=i/NU*2-1; th=u*1.42; r=[]
                    for j in range(NV+1):
                        v=(j/NV)**.85*(1-.38*abs(u)**7); bor=1+.055*math.sin(th*6.5+f1)*v*v; la=W*v*bor*math.sin(th)*1.02; alt=H*v*bor*(math.cos(th)*.86+.14); on=(math.sin(th*fr+f2)*.26*v**1.4+math.sin(th*fr*2.1+f1)*.15*v**2.6)*W/1.4
                        r.append(bm.verts.new(d*(.06+cur*v**1.7*(.55+.45*math.cos(th))+on)+t*la+Vector((0,y0+alt,0))))
                    g.append(r)
                for i in range(NU):
                    for j in range(NV): bm.faces.new([g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]])
                def cor(P,N):
                    e=np.linalg.norm(P*np.array([.75,1,.75])-np.array([0,y0,0]),axis=1)[:,None]/H; x=(P@np.array(t))[:,None]; an=np.arctan2(x,P[:,1:2]-y0+.4)
                    c=lin('#6b2c4a')+(lin('#c25f82')-lin('#6b2c4a'))*np.clip(e*1.25-.1,0,1); c=c*(.82+.22*np.sin(an*42)); return c+(lin('#eec0ae')-c)*np.clip((e-.74)/.26,0,1)**1.6*.8
                m.add(finaliza(bm,cor,(.72,0,.03,.7),75,[('SOLIDIFY',dict(thickness=.045,offset=0))]))
            for a,W,H,cur in((.2,1.5,2.75,.35),(1.55,1.25,2.35,.75),(2.75,1.35,2.6,.6),(3.95,1.2,2.1,.95),(5.2,1.3,2.4,.8)): folha(a,W,H,cur)
            for a,W,H,cur in((.9,.85,1.25,1.25),(3.3,.8,1.15,1.3),(4.7,.8,1.0,1.2)): folha(a,W,H,cur,NU=12,NV=3)
        if k==3: # coral-cérebro: gomos juntos, sulco escuro
            Q=random.Random(17); B=[pedra(m,(1.05,.62,1.0),(0,.2,0),gg(1),am=.06,fr=3,sub=3)]
            for i in range(17):
                a=i*2.4; r=.98*math.sqrt((i+.4)/17); s0=Q.uniform(.34,.52)*(1.12-.35*r); B.append(m.eli((s0,s0*.85,s0),(math.cos(a)*r*1.02,.16+.72*math.sqrt(max(0,1-r*r*.86)),math.sin(a)*r*.98),gg(1),PEDRA,sub=2,am=.05,fr=8))
            co=lambda P,N:(lin('#4b4030')+(lin('#a98a58')-lin('#4b4030'))*np.clip(P[:,1:2]/1.1+.2,0,1))*(.86+.2*np.sin(P[:,0:1]*17+3*np.sin(P[:,2:3]*7))*np.sin(P[:,2:3]*15+2*np.sin(P[:,1:2]*9)))
            r=m.funde(B,.055,1500,1,ang=70); r[2][:]=co(r[0],r[1]); r[3][:]=np.array((.85,0,0,.9))
        if k in(0,1): m.c('c',0,0,.5,-1,2.2)
        if k==3: m.c('c',0,0,1.2,-1,1.15)
        exporta(m)
    for i in range(5): R.uniform(20,30)
    for i in range(85): R.uniform(-.4,.4); R.uniform(0,TAU); R.choice(CR) # mantém a sequência de sorteios das peças seguintes
    # alga-bambu: colmos em S com nós, folhas de borda ondulada que caem e uma penca de boias de ar
    m=Modelo('alga',0); Q=random.Random(23); m.p('corpo'); T=[]
    for i,h in enumerate((27.5,22,25,15.5,19)):
        a=i*2.51+.3; r=.18+.42*(i%3)/2; f=Q.uniform(0,TAU); ab=Q.uniform(.5,1.5); T.append((lambda t,a=a,r=r,f=f,ab=ab,h=h:Vector((math.cos(a)*(r+ab*t**1.3)+.75*math.sin(t*5.2+f)*t**.7,h*t-1*(1-t),math.sin(a)*(r+ab*t**1.3)+.75*math.cos(t*4.3+f)*t**.7)),h,a))
        n=9; m.tubo([T[-1][0](k/(n-1)) for k in range(n)],[.075*(1-.75*k/(n-1))*(1.0+.12*(k%2)) for k in range(n)],lambda P,N:lin('#2c3a26')+(lin('#6d7440')-lin('#2c3a26'))*np.clip(P[:,1:2]/24,0,1),(.6,0,0,.3),4,False,ang=80)
    m.p('folhas',folha=True); P=[];N=[];C=[];M=[]
    for c,h,a in T:
        n=round(h*.62); f=Q.uniform(0,TAU)
        for k in range(n):
            t=.07+.93*(k+.5)/n; p=c(t); b=f+k*2.05+Q.uniform(-.4,.4); L=(1.25+1.35*math.sin(min(1,t*1.15)*math.pi)**.7)*Q.uniform(.75,1.2); d=Vector((math.cos(b),0,math.sin(b))); l=Vector((-d.z,0,d.x))*L*.17; so=Q.uniform(.25,.75); tq=Q.uniform(-.5,.5)
            S=[p,p+d*L*.52+Vector((0,L*.30*so,0)),p+d*L*.93+Vector((0,L*(.16*so-.30),0))]; w=[.55,1.25,.9]; cor=lin(Q.choice(['#59683a','#7d7f43','#4c6a4c','#8a7c46','#5e7a5a','#6c5a3a']))*Q.uniform(.8,1.15)*(.62+.5*t)
            for j in range(2):
                e=[S[j]-l*w[j],S[j]+l*w[j]+Vector((0,tq*.12*j,0)),S[j+1]+l*w[j+1]+Vector((0,tq*.12*(j+1),0)),S[j+1]-l*w[j+1]]; uv=[(0,j/2),(1,j/2),(1,j/2+.5),(0,j/2+.5)]; no=(d*.55+Vector((0,.85,0))).normalized()
                for q in(0,1,2,0,2,3): P.append(tuple(e[q])); N.append(tuple(no)); C.append(cor*(1 if q in(0,1) and j==0 else 1.12)); M.append((*uv[q],0,0))
    m.cur['ch'].append([np.array(P),np.array(N),np.array(C),np.array(M,float)]); exporta(m)
    # versão de longe: a planta inteira pintada em duas tiras curvas cruzadas
    m=Modelo('alga_l',0); m.p('folhas',folha=True); P=[];N=[];C=[];M=[]; n=4
    for g,(ca,sa) in enumerate(((1,.25),(-.25,1))):
        pt=lambda s,t:(ca*2.5*s-sa*.55*math.sin(t*3.4+g)*t,-1+28.5*t,sa*2.5*s+ca*.55*math.sin(t*3.4+g)*t)
        for j in range(n):
            e=[pt(-1,j/n),pt(1,j/n),pt(1,(j+1)/n),pt(-1,(j+1)/n)]; uv=[(0,j/n),(1,j/n),(1,(j+1)/n),(0,(j+1)/n)]
            for q in(0,1,2,0,2,3): P.append(e[q]); N.append((0,.9,.3)); C.append(lin('#6c7343')*(.55+.6*uv[q][1])); M.append((*uv[q],0,0))
    m.cur['ch'].append([np.array(P,float),np.array(N,float),np.array(C),np.array(M,float)]); exporta(m)
    for i in range(3): m=Modelo('rocha%d'%i,1.2,.5); m.funde([pedra(m,(1.2,.9+.4*i,1.0),(0,.35,0),lasca('#b8b8b0'),am=.2,fr=1.3+i*.4,sub=3),pedra(m,(.7,.6,.8),(.8-i*.6,.15,.3),lasca('#a7a79f'),am=.2,fr=2)],.12,300,0,ang=30); m.c('c',0,0,1.05,-1,1.0+.4*i); exporta(m)
    m=Modelo('concha',.4,.5); [m.torno([(0,0),(.16,.1),(.5,.62),(.55,.72)],listras('#f3dcc0','#e8a58a',passo=.09),(.35,0,0,.2),pos=(0,.1,s*.02),rot=(s*(35),0,0),seg=22,ell=.3,ond=.05,nond=11,esp=.03) for s in(1,-1)]; m.eli(.13,(0,.24,.12),'#fff4e8',GLOW(.45),sub=3); exporta(m)
    m=Modelo('anemona',.3,.45); m.torno([(.3,-.1),(.34,.12),(.26,.2),(0,.18)],grad('#4a2436','#a34d63',-.1,.2),PELE,seg=14,ond=.05,nond=7); [m.tubo([(math.cos(a)*r,.16,math.sin(a)*r),(math.cos(a)*r*1.5,.42,math.sin(a)*r*1.5),(math.cos(a)*r*2.1,.55+.1*math.sin(i),math.sin(a)*r*2.1)],[.034,.024,.013],grad('#b5566e','#f3b9b0',.16,.62),(.5,0,.07,.1),5) for i,(a,r) in enumerate((i*2.4,.08+.2*math.sqrt(i/26)) for i in range(26))]; exporta(m)
    # farol de descanso
    m=Modelo('farol',.8,.55); m.torno([(.75,-.6),(.7,.1),(.45,.25),(.32,.4),(.28,2.4),(.4,2.55),(.42,2.7),(.2,2.75)],listras('#4f6266','#5f7478',passo=.24),PEDRA,seg=16); [m.tubo([(math.cos(a)*.3,2.7,math.sin(a)*.3),(math.cos(a)*.42,3.1,math.sin(a)*.42),(math.cos(a)*.12,3.65,math.sin(a)*.12)],.03,'#d8a24a',BRONZE,6) for a in(i/6*TAU for i in range(6))]; m.torno([(.14,3.6),(.2,3.66),(.0,3.95)],'#d8a24a',BRONZE,seg=12); m.c('c',0,0,.5,-1,3.6); exporta(m)
    m=Modelo('chama',0); m.eli((.25,.31,.25),(0,3.12,0),'#8ffcf0',GLOW(.9),sub=2); exporta(m)
    m=Modelo('argola',.4,.5); m.torno([(.0,-.35),(.3,-.3),(.34,-.12),(.0,-.05)],'#5f7478',PEDRA,seg=12); m.tubo([(math.sin(a)*.36,.3+math.cos(a)*.36,0) for a in(i/16*TAU for i in range(17))],.06,'#d8a24a',BRONZE,8,False); m.eli(.12,(0,.3,0),'#ff8a4a',GLOW(.9),sub=2); exporta(m)
    m=Modelo('navio',4,.6); casco_navio(m,(0,0,0),(0,0,0),1.75,'#4d3a2e',1); [m.tubo([(0,0,z),(x,9,z+.5),(x*2.2,h,z+1.2)],[.45,.36,.2],'#6b4c33',MAD,9) for z,x,h in((-5,.6,17),(5,-.7,13))]; [m.tubo([(x-4.5,y,z),(x,y+.4,z),(x+4.5,y-.3,z)],[.1,.2,.1],'#6b4c33',MAD,7) for x,y,z in((1,12,-4),(-1,9.5,5.7))]; m.box((9,.2,12),(0,4.6,-3),'#6b5340',MAD,bev=0); m.box((8,3.2,5),(0,6.2,-12.6),'#5d4433',MAD,bev=.1); [m.box((1.1,1.2,.15),(x,6.4,-15.15),'#ffb060',GLOW(.3)) for x in(-2.4,0,2.4)]
    for i in range(26): m.eli((R.uniform(.3,.9),R.uniform(.2,.5),R.uniform(.3,.9)),(R.choice([-1,1])*R.uniform(4.6,5.2),R.uniform(1,5),R.uniform(-14,9)),R.choice(CR),(.7,0,.02,.7),am=.3,fr=3,sub=1)
    m.c('b',0,-3,4.7,12,0,-3,4.75); m.c('b',0,-12.6,4,2.5,0,4,7.8); exporta(m)
    m=Modelo('costelas',4,.55); osso=(.6,0,0,.6); cb=grad('#b9ad95','#efe6d2',0,9)
    m.funde([m.eli((.9,.8,1.0),(0,10.2-abs(i-5)*.12,-20+i*4),cb,osso,am=.08,fr=2) for i in range(11)]+[m.tubo([(0,10.2,-21),(0,10.4,0),(0,9.6,22)],.5,cb,osso,8)],.24,2300,1,ang=60)
    for i in range(9):
        z=-17+i*4; k=1-abs(i-4)*.07
        for x in(-1,1): m.funde([m.tubo([(0,10.1,z),(x*4.5*k,9.7*k,z+.3),(x*7.2*k,6,z+.6),(x*6.6*k,2,z+.5),(x*5*k,-1.5,z)],[.5,.52,.48,.42,.3],cb,osso,8)],.2,330,1,ang=60); a=mtx(); m.c('c',x*6.4*k,z+.5,.55,-2,4.5)
    m.c('b',0,0,.75,22,0,9.4,10.9); m.funde([m.eli((3.2,2.4,4.2),(0,3.2,28),cb,osso,sub=3),m.tubo([(1.6,2.4,30),(1.8,1.4,36),(.3,.6,41)],[1.3,.9,.3],cb,osso,12),m.tubo([(-1.6,2.4,30),(-1.8,1.4,36),(-.3,.6,41)],[1.3,.9,.3],cb,osso,12)],.3,1600,1,ang=60); [m.eli((.8,.9,.9),(x*2.5,3.6,29.4),'#0d1416',OLHO) for x in(-1,1)]; m.c('c',0,28,3.0,-2,5.4); exporta(m)
def casas():
    for n,c in(('casa0','#6b4a34'),('casa1','#4f5f5a')):
        m=Modelo(n,1.6,.6); casco_navio(m,(0,3.5,0),(180,0,0),.62 if n=='casa0' else .55,c); m.box((3.0,2.6,.2),(0,1.2,5.15 if n=='casa0' else 4.4),'#7d5a3a',MAD,bev=.03); [m.box((.35,2.2,.16),(x*1.62,.8,-4.2+i*.5+(0 if n=='casa0' else .4)),lin('#7d5a3a')*R.uniform(.7,1.15),MAD,rot=(0,90,0),bev=.02) for x in(-1,1) for i in range(18 if n=='casa0' else 16)]; m.box((3.0,2.2,.2),(0,.8,-4.7 if n=='casa0' else -4.0),'#6b4a34',MAD,bev=.03); z=5.3 if n=='casa0' else 4.55
        m.box((1.0,1.9,.12),(-.6,.95,z),'#e5533d',MAD,bev=.03); m.torno([(.36,0),(.42,.03),(.42,.08),(.34,.1)],'#d8a24a',BRONZE,pos=(.85,1.5,z-.02),rot=(90,0,0),seg=20,fecha=False); m.eli((.36,.36,.05),(.85,1.5,z+.02),'#ffc070',GLOW(.45)); m.tubo([(1.2,4,-2),(1.2,5.6,-2),(1.6,5.9,-2)],.16,'#4c5458',(.6,.9,0,.6),9); [m.tubo([(-1.6+i*.8,2.65,z),(-1.6+i*.8,2.2-.1*(i%2),z+.05)],.02,'#d8c9a0',PANO,4) for i in range(5)]; [m.eli((.09,.12,.09),(-1.6+i*.8,2.1-.1*(i%2),z+.05),['#8ffcf0','#ffc070'][i%2],GLOW(.6),sub=1) for i in range(5)]; m.c('b',0,0,1.9,5.2 if n=='casa0' else 4.5,0,-1,4.3); exporta(m)
    m=Modelo('farol_grande',2.2,.6); H=17; m.torno([(3.4,-3),(3.2,.6),(2.7,1.2),*[(2.7-.6*k/16,1.2+(H-2.2)*k/16) for k in range(1,17)],(2.8,H-.4),(2.8,H)],tabuado('#c9bb9c','#a83a2a',1.85),MAD,seg=26,ang=60); [m.tubo([(math.cos(a)*1.7,H,math.sin(a)*1.7),(math.cos(a)*1.7,H+2.6,math.sin(a)*1.7)],.08,'#4c5458',ACO,6) for a in(i/8*TAU for i in range(8))]; m.torno([(1.9,H+2.6),(2.1,H+2.7),(.5,H+4.1),(0,H+4.5)],'#3f7f73',(.6,.5,0,.7),seg=20); m.eli((.8,1.0,.8),(0,H+1.3,0),'#ffc870',GLOW(.9),sub=3); m.box((1.1,2.1,.2),(0,1.05,3.1),'#2f5d6b',MAD,bev=.03); [m.box((.5,.8,.1),(math.sin(a)*2.45,y,math.cos(a)*2.45),'#ffc070',GLOW(.35),rot=(0,math.degrees(a),0)) for a,y in((.8,6),(2.6,9),(-1,12))]; m.c('c',0,0,2.75,-3,H); exporta(m)
    m=Modelo('barco',.8,.55); casco_navio(m,(0,-.2,0),(0,0,0),.26,'#8a5a3a'); m.c('b',0,0,.85,2.4,0,-1,.7); exporta(m)
    m=Modelo('varal',.5,.5); [m.tubo([(x,-.3,0),(x,2.6,0)],.06,'#6b4c33',MAD,6) for x in(-2.4,2.4)]; m.tubo([(-2.4,2.5,0),(0,2.25,0),(2.4,2.5,0)],.015,'#d8c9a0',PANO,4); [m.eli((.1,.2,.03),(-1.8+i*.6,2.12,0),R.choice(['#ff9a6b','#9fdcd6','#ffd9a0']),(.4,0,0,.2),rot=(0,0,8*(-1)**i)) for i in range(7)]; exporta(m)
def tudo(): armas(); bichos(); cenario(); casas()
