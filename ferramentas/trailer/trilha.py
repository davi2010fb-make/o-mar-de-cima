# Trilha original de "O Mar de Cima": 96 BPM, 24 compassos, ré menor. O tema é a canção de ninar do próprio jogo.
import numpy as np; from scipy.signal import butter,sosfilt,fftconvolve; from scipy.io import wavfile
SR=48000; T=60.0; N=int(SR*T); B=.625; rng=np.random.default_rng(7)
seco=np.zeros((N+SR*8,2)); molh=np.zeros_like(seco); sfx=np.zeros_like(seco)
def filt(x,f,tipo='low',o=2):
    f=np.clip(np.array(f)/(SR/2),1e-4,.98); return sosfilt(butter(o,f,tipo,output='sos'),x,axis=0)
def poe(bus,x,t,g=1,pan=0):
    i=int(round(t*SR)); x=np.asarray(x); 
    if x.ndim==1: a=(pan+1)*np.pi/4; x=np.c_[x*np.cos(a),x*np.sin(a)]*1.2
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(bus)-i); bus[i:i+n]+=x[:n]*g
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a,r,s=1): t=tt(d+r); return np.minimum(1,t/max(a,1e-4))*np.where(t<d,1,np.exp(-(t-d)/max(r,1e-3)*5))*s
m2f=lambda m:440*2**((m-69)/12)
def serra(f,d,det=(-.09,-.04,0,.05,.1),vib=0):
    t=tt(d); y=0; v=vib*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.5)
    for k in det: ph=np.cumsum(f*2**((k+v)/12))/SR+rng.random(); y=y+2*(ph%1)-1
    return y/len(det)
def cordas(f,d,g=1,br=2600,a=.12,r=.5,pan=0,w=.5,t=0):
    e=env(d,a,r); x=filt(serra(f,d+r,vib=.12)[:len(e)],br)*e; poe(seco,x,t,g*(1-w),pan); poe(molh,x,t,g*w,pan)
def stac(f,t,g=1,pan=0,br=3200):
    d=.16; e=np.exp(-tt(.34)/.075)*np.minimum(1,tt(.34)/.008); x=filt(serra(f,.34)[:len(e)],br)*e; poe(seco,x,t,g*.7,pan); poe(molh,x,t,g*.3,pan)
def metal(f,d,t,g=1,pan=0,a=.07,r=.5,forte=1):
    e=env(d,a,r); s=serra(f,d+r,det=(-.05,0,.06))[:len(e)]; lo=filt(s,f*3.2); hi=filt(s,f*9); k=np.minimum(1,np.arange(len(e))/SR/(d*.8+.01))*forte; x=(lo*(1-k*.6)+hi*k*.8)*e; x=np.tanh(x*1.6); poe(seco,x,t,g*.55,pan); poe(molh,x,t,g*.45,pan)
def coro(f,d,t,g=1,pan=0,a=.5,r=1.0,form=((640,1),(1080,.7),(2500,.25))):
    e=env(d,a,r); s=serra(f,d+r,det=(-.12,-.05,.03,.11),vib=.22)[:len(e)]; x=sum(filt(s,[F*.86,F*1.16],'band',1)*q for F,q in form)*e; poe(molh,x,t,g,pan); poe(seco,x,t,g*.25,pan)
def caixinha(f,t,g=1,pan=0,d=3.2):
    q=tt(d); x=sum(a*np.sin(2*np.pi*f*h*q)*np.exp(-q*k) for h,a,k in((1,1,1.5),(2,.32,2.6),(3.01,.16,4.5),(5.4,.09,9),(8.9,.04,16)))*np.minimum(1,q/.003); x+=filt(rng.normal(size=len(q)),[2500,6000],'band')*np.exp(-q*220)*.3; poe(seco,x,t,g*.45,pan); poe(molh,x,t,g*.75,pan)
def taiko(t,g=1,f=62,pan=0,d=1.1):
    q=tt(d); ph=np.cumsum(f*(1+1.5*np.exp(-q*28)))/SR; x=np.sin(2*np.pi*ph)*np.exp(-q*5.2)+filt(rng.normal(size=len(q)),900)*np.exp(-q*42)*1.3; x=np.tanh(x*1.5); poe(seco,x,t,g*.8,pan); poe(molh,x,t,g*.35,pan)
def tarol(t,g=1,pan=0): q=tt(.2); x=filt(rng.normal(size=len(q)),[900,5200],'band')*np.exp(-q*26)+np.sin(2*np.pi*190*q)*np.exp(-q*30)*.5; poe(seco,x,t,g*.6,pan); poe(molh,x,t,g*.4,pan)
def prato(t,g=1,d=2.6): q=tt(d); x=filt(rng.normal(size=(len(q),2)),4200,'high')*np.exp(-q*1.7)[:,None]; poe(molh,x,t,g*.5); poe(seco,x,t,g*.4)
def impacto(t,g=1,d=2.6,f=46):
    q=tt(d); ph=np.cumsum(f*(1+2.2*np.exp(-q*11)))/SR; x=np.tanh((np.sin(2*np.pi*ph)*np.exp(-q*2.1)*1.5+filt(rng.normal(size=len(q)),320)*np.exp(-q*7)*2.2)*1.4); poe(sfx,x,t,g*.75); poe(molh,x,t,g*.35); y=filt(rng.normal(size=(int(.5*SR),2)),2200,'high')*np.exp(-tt(.5)*16)[:,None]; poe(molh,y,t,g*.35)
def whoosh(t,g=1,d=.7,pan=0,pico=.72): # o pico cai exatamente em t
    q=np.linspace(0,1,int(d*SR)); e=np.where(q<pico,(q/pico)**2.4,np.exp(-(q-pico)*9)); n=rng.normal(size=len(q)); x=0
    for a,b,f in((0,.45,500),(.3,.8,1500),(.6,1.01,3800)): x=x+filt(n,[f*.55,f*1.7],'band',1)*np.clip(1-np.abs((q-(a+b)/2)/((b-a)/2+.12)),0,1)
    L=np.c_[x*e*(1.1-q),x*e*(.1+q)] if pan>=0 else np.c_[x*e*(.1+q),x*e*(1.1-q)]; poe(sfx,L*1.5,t-pico*d,g); poe(molh,L,t-pico*d,g*.35)
def sobe_(t0,t1,g=1):
    d=t1-t0; q=tt(d); k=q/d; n=rng.normal(size=(len(q),2)); x=sum(filt(n,[f*.7,f*1.4],'band',1)*(np.clip(1-np.abs(k-c)*3.2,0,1))[:,None] for f,c in((400,.15),(1100,.45),(2800,.75),(6500,1)))*(k**1.8)[:,None]; ph=np.cumsum(70*2**(k*2.6))/SR; x+=filt((2*(ph%1)-1),1800)[:,None]*(k**2)[:,None]*.35; poe(sfx,x,t0,g); poe(molh,x,t0,g*.3)
def rugido(t,g=1,f=58,d=1.15,asp=1):
    q=tt(d); k=q/d; fr=f*(1+.5*np.sin(np.pi*np.minimum(1,k*1.5))-.35*k)*(1+.05*filt(rng.normal(size=len(q)),40)*6); ph=np.cumsum(fr)/SR; s=(2*(ph%1)-1)+.6*(2*((ph*1.5)%1)-1); s=s*(1+.8*np.sign(np.sin(2*np.pi*31*q*(1+.2*k))))+rng.normal(size=len(q))*.5*asp; x=filt(s,[90,380],'band',1)*1.3+filt(s,[600,1300],'band',1)*.7; x=np.tanh(x*1.3)*np.minimum(1,q/.05)*np.clip((1-k)*2.4,0,1); poe(sfx,x,t,g*.7); poe(molh,x,t,g*.5)
def lamina(t,g=1,pan=0):
    q=tt(.9); x=sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((2310,1,9),(3470,.8,11),(5180,.6,15),(7390,.4,20)))+filt(rng.normal(size=len(q)),3000,'high')*np.exp(-q*60)*1.5; poe(sfx,x*.3,t,g,pan); poe(molh,x*.3,t,g*.6,pan)
def agua(t,g=1,d=1.6):
    q=tt(d); x=filt(rng.normal(size=(len(q),2)),[300,2600],'band',1)*np.minimum(1,q/.02)[:,None]*np.exp(-q*3)[:,None]; poe(sfx,x*1.6,t,g); poe(molh,x,t,g*.6)
    for _ in range(26): tb=rng.random()*d; f=rng.uniform(300,1300); p=tt(.07); poe(sfx,np.sin(2*np.pi*np.cumsum(f*(1+p*9))/SR)*np.exp(-p*50),t+tb,g*.16,rng.uniform(-.8,.8))
def corrente(t,g=1):
    for k in range(13): f=rng.uniform(420,1500); q=tt(.8); x=sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(7+h*3))/h for h in(1,2.76,5.4)); poe(sfx,x*.3,t+k*.075+rng.uniform(0,.03),g*(1-k*.04),rng.uniform(-.7,.7)); poe(molh,x*.3,t+k*.075,g*.5)
C=lambda c:c*4*B  # início do compasso
# ---- FASE 1 (0 a 17,5 s): quase nada ----
q=tt(19); dr=sum(np.sin(2*np.pi*f*q+p)*a for f,a,p in((36.7,.5,0),(73.4,.5,1),(73.9,.35,2),(110,.16,.5),(146.8,.07,0)))*np.minimum(1,q/4)*np.where(q<17.5,1,np.exp(-(q-17.5)*5))*(.8+.2*np.sin(2*np.pi*q/6.3)); poe(seco,dr,0,.34); poe(molh,dr,0,.1)
amb=filt(rng.normal(size=(int(54*SR),2)),420,o=1); tA=tt(54); g=(.5+.5*np.sin(2*np.pi*tA/7.3)**2)*np.minimum(1,tA/2.5)*np.interp(tA,[0,16,18,24.9,25.1,29.9,30.1,52.4,52.5],[1,1,.35,.35,1.1,1.1,.3,.3,0]); poe(sfx,amb*g[:,None],0,.36)
V1=[(293.7,1),(349.2,1),(440,1),(466.2,1),(440,1),(392,1),(440,1),(392,1),(349.2,1),(329.6,3)]; V2=[(349.2,1),(329.6,1),(293.7,1),(349.2,1),(329.6,1),(261.6,1),(293.7,4)]; V3=[(440,1),(587.3,2),(523.3,1),(466.2,1),(440,1),(392,1),(466.2,2),(392,1),(440,3)]
t=2.5
for i,(f,d) in enumerate(V1): caixinha(f*2,t,.34,[-.25,.25][i%2]); t+=d*B
t=10.0
for i,(f,d) in enumerate(V2): caixinha(f*2,t,.34,[-.25,.25][i%2]); coro(f,d*B*.96,t,1.0,0,a=.14,r=.7,form=((420,1),(900,.35),(2400,.08))); t+=d*B
for t0,ms in((5,(38,45,50)),(10,(34,41,50)),(13.75,(33,40,49))): [cordas(m2f(m),3.4 if t0>12 else 4.4,.15,700,a=1.6,r=1.2,t=t0,pan=p) for m,p in zip(ms,(-.5,0,.5))]
for t0 in(5,10,13.75): whoosh(t0,.35,1.6); impacto(t0,.33,2.2,40)
sobe_(14.4,17.5,.55); impacto(17.5,1.0)
# ---- FASE 2 (17,5 a 45 s): camadas e percussão ----
AC=[(38,50,53,57),(34,50,53,58),(41,48,53,57),(36,48,52,55),(38,50,53,57),(34,50,53,58),(31,50,55,58),(33,49,52,57),(38,50,53,57),(39,51,55,58),(33,49,52,57)]
for i,ac in enumerate(AC):
    t0=17.5+i*2.5; nv=i/10; raiz=ac[0]; alto=ac[1:]
    for k in range(8): # baixo pulsante
        f=m2f(raiz+(12 if k in(3,7) and i>3 else 0)); e=np.exp(-tt(.3)*9); x=filt(serra(f,.3)[:len(e)],260+500*nv)*e; poe(seco,np.tanh(x*2),t0+k*B/2,.30+.12*nv)
    for m,p in zip(alto,(-.45,.1,.5)): cordas(m2f(m),2.4,.10+.05*nv,1100+1900*nv,a=.25,r=.4,t=t0,pan=p)
    if i>=2: # ostinato
        P=[alto[0],alto[2],alto[1],alto[2]]
        for k in range(16): stac(m2f(P[k%4]+12),t0+k*B/4,(.16+.13*nv)*(1.25 if k%4==0 else .85),.35*(-1)**k,2200+2800*nv)
    for b,g in((0,1),(2,.7)): taiko(t0+b*B,.5+.38*nv if g==1 else .36+.3*nv,62 if b==0 else 70)
    if i>=3: [taiko(t0+b*B,.3+.2*nv,92,p) for b,p in((1.5,-.5),(3,.4),(3.5,.55))]
    if i>=5: [tarol(t0+b*B,.16+.16*nv,.2) for b in(1,3)]; [taiko(t0+b*B,.22+.2*nv,120,p,.5) for b,p in((.75,.5),(1.75,-.5),(2.75,.4),(3.75,-.4))]
    if i>=6: metal(m2f(raiz+12),2.0,t0,.26+.12*nv,-.2,a=.3,forte=.6)
    if i>=8: metal(m2f(raiz),.9,t0,.5,0,a=.03); [coro(m2f(m+12),2.3,t0,.55,p,a=.2) for m,p in zip(alto,(-.5,0,.5))]
    if i in(4,8): prato(t0,.35)
t=27.5
for f,d in V3: metal(f/2,d*B*.95,t,.32,.15,a=.06,r=.35,forte=.5); cordas(f,d*B*.95,.13,3200,a=.08,r=.3,t=t,pan=-.2); t+=d*B
for t0 in(20,22.5,25,27.5,30): whoosh(t0,.6,.8,(-1)**int(t0)); impacto(t0,.42,1.4,50)
for t0 in(31.25,32.5,33.75,35,36.25): whoosh(t0,.5,.5,(-1)**int(t0)); impacto(t0,.36,1.0,54)
agua(24.55,.8); agua(25.0,.5,2.2); [lamina(t0,.5,p) for t0,p in((30.3,-.3),(30.75,.3),(31.35,.1),(31.9,-.2))]
sobe_(35.6,37.5,.5); impacto(37.5,1.0); rugido(37.7,.85,52,1.9)
for t0,f,g in((40,74,.75),(41.25,46,.75),(42.5,92,.5),(43.75,40,.85)): whoosh(t0,.55,.4); impacto(t0,.6,1.1,48); rugido(t0+.05,g,f,1.15)
rugido(36.3,.5,66,.9); sobe_(42.6,45,.75)
# ---- FASE 3 (45 a 52,5 s): ápice, corte seco, silêncio, logo ----
impacto(45,1.25,3); prato(45,.8,3.5)
t=45.0
for f,d in V3: [metal(f/2*o,d*B*.97,t,g,p,a=.03,r=.25) for o,g,p in((1,.42,-.3),(2,.2,.3))]; cordas(f*2,d*B*.97,.22,5200,a=.04,r=.25,t=t); coro(f,d*B*.97,t,.9,0,a=.06,r=.3); caixinha(f*2,t,.22); t+=d*B
for i,ac in enumerate([(34,50,53,58),(36,48,52,55),(33,49,52,57)]):
    t0=45+i*2.5; metal(m2f(ac[0]),2.3,t0,.6,0,a=.02); cordas(m2f(ac[0]),2.4,.3,900,a=.03,r=.1,t=t0)
    for m,p in zip(ac[1:],(-.5,0,.5)): cordas(m2f(m),2.4,.2,3600,a=.05,r=.2,t=t0,pan=p); coro(m2f(m+12),2.4,t0,.8,p,a=.08,r=.3)
    for k in range(16): stac(m2f([ac[1],ac[3],ac[2],ac[3]][k%4]+12),t0+k*B/4,.26,.4*(-1)**k,5200)
    for b,g,f in((0,1,58),(.5,.5,80),(1,.8,62),(1.5,.5,92),(2,1,58),(2.5,.55,80),(3,.8,62),(3.5,.7,92)): taiko(t0+b*B,g*.85,f,.3*np.sin(b*5))
    [tarol(t0+b*B,.34,.15) for b in(1,3)]
for t0 in(47.5,48.75,49.375,50,50.625,51.25): whoosh(t0,.6,.35,(-1)**int(t0*8)); impacto(t0,.62,.9,50)
lamina(48.85,.6); lamina(49.15,.5,.4); rugido(50.02,.8,50,.6); corrente(51.28,.9); impacto(51.3,1.1,2); rugido(45.2,.0)
for k in range(30): u=k/30; tarol(50+2.5*(1-(1-u)**1.0),.12+.34*u,.3*(-1)**k); taiko(50+2.5*u,.12+.4*u,110,.2*(-1)**k,.4)
sobe_(48.6,52.5,1.05)
# reverberação
L=int(3.6*SR); h=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*1.75)[:,None]; h=filt(h,5200,o=1); h=filt(h,140,'high',1); h[:int(.012*SR)]=0; h/=np.sqrt((h**2).sum(0))
def rev(x): return np.c_[fftconvolve(x[:,0],h[:,0]),fftconvolve(x[:,1],h[:,1])][:len(x)]
y=seco*.62+rev(molh)*.55+sfx*.62
# corte seco: nada passa de 52,5 s, nem a cauda
i0=int(52.5*SR); r=int(.006*SR); y[i0-r:i0]*=np.linspace(1,0,r)[:,None]; y[i0:]=0
# logo
seco[:]=0; molh[:]=0; sfx[:]=0
tl=53.75; impacto(tl,1.9,5,34); impacto(tl,.9,3,52); prato(tl,.35,5); [metal(m2f(m),2.6,tl,g,p,a=.012,r=2.6,forte=.9) for m,g,p in((26,.8,0),(38,.6,-.3),(45,.35,.3))]; [coro(m2f(m),2.8,tl,g,p,a=.02,r=2.2) for m,g,p in((50,.8,-.4),(57,.7,.4),(62,.5,0))]; agua(tl+.1,.45,3)
for (f,t) in((392,55.9),(349.2,56.525),(329.6,57.15),(293.7,57.775)): caixinha(f*2,t,.42 if f<300 else .36,0,4)
y+=seco*.62+rev(molh)*.6+sfx*.72; y=y[:N]; fad=int(1.3*SR); y[-fad:]*=np.cos(np.linspace(0,np.pi/2,fad))[:,None]**1.5
y=filt(y,26,'high'); fase=np.interp(np.arange(N)/SR,[0,5,17.3,17.5,30,37.4,37.5,45,60],[.95,.62,.55,2.1,2.15,1.95,1.25,1.1,1.1]); y*=fase[:,None]
pk=np.percentile(np.abs(y),99.9); y=np.tanh(y/pk*1.05)*.84
i1=int(53.75*SR)-int(.004*SR); y[i0:i1]=0
wavfile.write('trilha.wav',SR,(y*32767).astype(np.int16))
rms=lambda a,b:20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for a,b in((0,5),(5,10),(10,17.4),(17.5,22.5),(22.5,30),(30,37.5),(37.5,45),(45,52.4),(52.51,53.7),(53.75,54.5),(56,58)): print(a,b,round(rms(a,b),1))
