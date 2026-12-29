"""Pintura à mão por material. Cada função devolve (cor sRGB, rugosidade, metal, emissão)."""
from esculpe import *
def cheio(c,h): return np.broadcast_to(lin(h) if isinstance(h,str) else h,c.P.shape)
def base(c,cor,somb,luz,forca=1.,f=45,est=(1,.35,1)):
    n=fbm(c.P*V(*est),f,3)-.5; x=mix(cheio(c,cor),cheio(c,luz),np.clip(.12+n*.8+c.N[:,1]*.16+np.clip(c.cv,0,1)*.8,0,1)*forca); return mix(x,cheio(c,somb),np.clip((1-c.ao)*1.15+np.clip(-c.cv,0,1)*.6-n*.25,0,.92))
def linha(pts,n=8): # distância e comprimento percorrido ao longo de uma linha (costuras, cadarços)
    p,_=suaviza(pts,.001,n); A=p[:-1].astype(F); D=(p[1:]-p[:-1]).astype(F); LL=(D*D).sum(1); s0=np.r_[0,np.cumsum(np.sqrt(LL))].astype(F)
    def f(P):
        m=np.full(len(P),9,F); s=np.zeros(len(P),F)
        for i in range(len(A)): q=P-A[i]; t=np.clip(q@D[i]/LL[i],0,1); d=np.sqrt(((q-t[:,None]*D[i])**2).sum(1)); k=d<m; m[k]=d[k]; s[k]=(s0[i]+t*(s0[i+1]-s0[i]))[k]
        return m,s
    return f
def costuras(linhas,passo=.011,larg=.0011): # -> relevo e máscara do fio
    fs=[linha(l) for l in linhas]
    def m(P):
        h=np.zeros(len(P),F); fio=np.zeros(len(P),F)
        for f in fs: d,s=f(P); t=(s/passo)%1; tr=ss(.0,.16,t)*ss(.72,.56,t)*ss(larg,larg*.45,d); fio=np.maximum(fio,tr); h=np.minimum(h,-.0011*ss(larg*3.2,0,d))
        return h+fio*.0014,fio
    return m
def arranhoes(P,f=26,q=.5): # riscos finos em direções variadas
    a=np.abs(fbm(P*V(1,4.5,1),f,2)-.5); b=np.abs(fbm(P*V(4.5,1,2)+3,f,2)-.5); return np.maximum(ss(.012,.0,a),ss(.010,.0,b))*ss(q,q+.12,fbm(P+7,18,3))
def sal(c,y0,y1,forca=.7): # marca de maré: crosta clara que some para cima
    P=c.P; b=y0+(y1-y0)*(.55+.9*(fbm(P,22,3)-.5)); return np.clip(ss(b+.02,b-.03,P[:,1])*.55+ss(.012,.0,np.abs(P[:,1]-b))*.9,0,1)*ss(.35,.6,fbm(P,130,3))*forca
def couro(c,cor='#5a3321',somb='#24120e',luz='#a46a42',m=None,fio='#d9b98a',gasto=1.,f=40):
    x=base(c,cor,somb,luz,.9,f); w=worley(c.P,150)[1]-worley(c.P,150)[0]; x=x*(.86+.22*ss(0,.25,w))[:,None]; e=np.clip(np.clip(c.cv,0,1)*1.6*gasto*(.4+fbm(c.P,90,3)*1.2)-.25,0,1); x=mix(x,cheio(c,'#c79568'),e*.75); a=arranhoes(c.P)*.45*gasto; x=mix(x,cheio(c,luz),a); r=np.clip(.58+.14*(fbm(c.P,60,3)-.5)-e*.16+(1-c.ao)*.2,.2,1)
    if m: k=m(c.P)[1]; x=mix(x,cheio(c,fio),k*.95); r=r*(1-k)+.85*k
    return x,r,0,0
det_couro=lambda P:.00022*ss(0,.22,(lambda w:w[1]-w[0])(worley(P,150)))+.0005*(fbm(P,45,3)-.5)
def pano(c,cor,somb,luz,m=None,fio='#e9ddc2',f=45,trama=700):
    x=base(c,cor,somb,luz,1.,f); x=x*(.93+.1*np.sin(c.P[:,0]*trama*2.4)*np.sin((c.P[:,1]+c.P[:,2]*.6)*trama*2.4))[:,None]; e=np.clip(np.clip(c.cv,0,1)*1.3*(.3+fbm(c.P,120,3))-.3,0,1); x=mix(x,cheio(c,luz),e*.7); r=np.full(len(x),.86,F)
    if m: k=m(c.P)[1]; x=mix(x,cheio(c,fio),k*.9)
    return x,r,0,0
def metal(c,cor='#b7893f',somb='#3a2314',luz='#ffe0a0',patina='#3f8f7e',p=.5,rug=.34,met=1.,f=50):
    x=base(c,cor,somb,luz,.9,f,(1,1,1)); q=np.clip((1-c.ao)*1.6+np.clip(-c.cv,0,1)*1.2+fbm(c.P,70,4)*1.1-.95,0,1)*p; x=mix(x,cheio(c,patina)*(.8+.5*fbm(c.P,200,2))[:,None],np.clip(q*1.7,0,.9)); a=arranhoes(c.P,30,.42); e=np.clip(np.clip(c.cv,0,1)*2-.3,0,1); x=mix(x,cheio(c,luz),np.clip(e*.75+a*.5,0,1)); return x,np.clip(rug+.2*(fbm(c.P,90,3)-.5)+q*.6-e*.1+a*.1,.12,1),np.clip(met-q*1.1,0,1),0
det_metal=lambda P:.0004*(fbm(P,55,3)-.5)-.00018*arranhoes(P,30,.42)
def concha(c,cor='#efdcc4',somb='#a8705c',luz='#fff7ea',f=40): x=base(c,cor,somb,luz,1.,f); ir=np.stack([.5+.5*np.sin(c.N[:,0]*7+c.P[:,1]*60),.5+.5*np.sin(c.N[:,0]*7+2+c.P[:,1]*60),.5+.5*np.sin(c.N[:,0]*7+4+c.P[:,1]*60)],1).astype(F); return np.clip(x*(.9+.2*ir),0,1),np.clip(.32+.2*fbm(c.P,80,3),0,1),0,0
def coral(c,cor='#d9482f',somb='#5e1420',luz='#ff9a6a',ponta=None): 
    x=base(c,cor,somb,luz,1.,70,(1,1,1)); w=worley(c.P,230)[0]; x=mix(x,cheio(c,luz),ss(.32,.12,w)*.6); e=0
    if ponta is not None: k=ponta(c.P); x=mix(x,cheio(c,'#ffe2bf'),k*.85); e=k*.1
    return x,.62,0,e
det_coral=lambda P:.0009*ss(.4,.1,worley(P,230)[0])
def cabelo(c,b,s,l,dir=(1,.22,1),f=420): q=fbm(c.P*V(*dir),f,3); x=mix(cheio(c,b),cheio(c,l),np.clip(ss(.45,.75,q)+np.clip(c.cv,0,1)*.5,0,1)*.7); x=mix(x,cheio(c,s),np.clip((1-c.ao)*1.1+ss(.5,.25,q)*.4+np.clip(-c.cv,0,1)*.5,0,.9)); return x,.52+.2*(1-q),0,0
def vidro(c,cor='#1fb8ae',brilho=.35): d=fbm(c.P,60,3); x=mix(cheio(c,cor),cheio(c,'#c9fff4'),ss(.55,.8,d)*.6); return x,.08,0,brilho*(.6+.6*d)
def corda_malha(pts,r,voltas=16,n=10,lados=5): # três fios torcidos
    p,_=suaviza(pts,r,n); T,N,B=quadros(p); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; out=[]
    for k in range(3): a=s*voltas*2*np.pi+k*2*np.pi/3; q=p+(np.cos(a)[:,None]*N+np.sin(a)[:,None]*B)*r*.52; out.append(tubo_malha(q,r*.56,lados,1))
    v=np.concatenate([o[0] for o in out]); f=[];o=0
    for a,b in out: f+=[tuple(x+o for x in y) for y in b]; o+=len(a)
    return v,f
def soma(*ms): # une malhas
    v=[];f=[];o=0
    for a,b in ms: v.append(a); f+=[tuple(int(x)+o for x in y) for y in b]; o+=len(a)
    return np.concatenate(v).astype(F),f

def fios(tubos,n=9,fino=2.6): # coordenada em volta da mecha mais próxima: sulcos que correm no sentido do fio
    TS=[]
    for pts,rs,k in tubos:
        p,r=suaviza(pts,rs,k); T,N,B=quadros(p); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; TS.append((p[:-1].astype(F),(p[1:]-p[:-1]).astype(F),r.astype(F),N.astype(F),B.astype(F),L.astype(F)))
    def f(P):
        m=np.full(len(P),9,F); a=np.zeros(len(P),F); s=np.zeros(len(P),F); id=np.zeros(len(P),F)
        for i,(A,D,r,N,B,L) in enumerate(TS):
            for j in range(len(A)):
                q=P-A[j]; ll=float(D[j]@D[j])+1e-12; t=np.clip(q@D[j]/ll,0,1); w=q-t[:,None]*D[j]; d=np.sqrt((w*w).sum(1))-(r[j]+(r[j+1]-r[j])*t); k=d<m
                if k.any(): m[k]=d[k]; a[k]=np.arctan2(w[k]@B[j],w[k]@N[j]); s[k]=L[j]+t[k]*(L[j+1]-L[j]); id[k]=i
        o=.5+.5*np.sin(a*n+id*2.1+np.sin(s*28+id)*.7); o2=.5+.5*np.sin(a*n*fino+id*5+np.sin(s*40+id*3)*.9); return .62*o+.38*o2,id,s
    return f
def cabelo_fios(ff,b='#d9d0bd',s='#5a5360',l='#fffaf0'):
    def p(c): h,i,t=ff(c.P); x=mix(cheio(c,b)*(.88+.2*((i*.618)%1))[:,None],cheio(c,l),ss(.5,.95,h)*.75+np.clip(c.cv,0,1)*.2); x=mix(x,cheio(c,s),np.clip((1-c.ao)*1.0+ss(.42,.05,h)*.62,0,.9)); return x,.42+.25*(1-h),0,0
    return p
