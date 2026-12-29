"""Folha de acabamentos pintada do cenário (trim sheet) 2048x2048: cor, normal+emissão e AO/rugosidade/metal, tudo gerado aqui.
Faixas horizontais que repetem em U. Metade de baixo: decalques e folhagem com transparência."""
import os; SAIDA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'saida',''); AQUI=os.path.join(os.path.dirname(os.path.abspath(__file__)),''); os.makedirs(SAIDA,exist_ok=True)
from materiais import *
R=2048; ALT=np.zeros((R,R),F); COR=np.zeros((R,R,4),F); ORM=np.zeros((R,R,3),F); EMI=np.zeros((R,R),F); ESC=np.full((R,R),1.,F); COR[...,3]=1
rn=np.random.default_rng(21); FX={} # nome -> (v0,v1) em pixels
def tile(P,per): return P # os ruídos usam domínio circular em x para repetir sem emenda
def dom(w,h,metros): # coordenadas: x vira círculo (repete), y normal
    u=(np.arange(w)+.5)/w*2*np.pi; r=metros/(2*np.pi); y=(np.arange(h)+.5)/w*metros; U,Y=np.meshgrid(u,y); return np.stack([np.cos(U)*r,Y,np.sin(U)*r],-1).reshape(-1,3).astype(F),U.ravel()/(2*np.pi),Y.ravel()
class T: pass
def poe(nome,y0,h,cor,alt,rug,met=0,emi=0,ao=None,x0=0,w=R,alfa=None,relevo=1.):
    s=(slice(y0,y0+h),slice(x0,x0+w)); COR[s][...,:3]=np.clip(cor.reshape(h,w,3),0,1); ALT[s]=alt.reshape(h,w)*relevo; ORM[s][...,1]=np.clip(np.broadcast_to(rug,(h*w,)).reshape(h,w),.04,1); ORM[s][...,2]=np.broadcast_to(met,(h*w,)).reshape(h,w); EMI[s]=np.broadcast_to(emi,(h*w,)).reshape(h,w); FX[nome]=(x0,y0,w,h)
    if alfa is not None: COR[s][...,3]=alfa.reshape(h,w)
def h2(h): return lin(h)[None]
def cores(t,*cs): # rampa de cores
    t=np.clip(t,0,1)*(len(cs)-1); i=np.minimum(t.astype(int),len(cs)-2); f=(t-i)[:,None]; C=np.stack([lin(c) for c in cs]); return C[i]*(1-f)+C[i+1]*f
# ---- 8 tábuas de naufrágio, cada uma diferente (faixa de 96 px = ~0,2 m) ----
def tabua(nome,y0,h,base_,sem,tinta=None,musgo=0.,sal_=0.):
    P,u,y=dom(R,h,4.); yy=y/y.max(); P=P+sem*7.3; gr=fbm(P*V(.55,9,.55),9,4); fi=fbm(P*V(.5,14,.5)+3,22,3); no=np.zeros(len(P),F); al=fbm(P,1.1,2); an=np.zeros(len(P),F)
    for _ in range(4): a=rn.uniform(0,1); b=rn.uniform(.25,.75); d=np.abs(u-a); d=np.minimum(d,1-d)*4; e=np.hypot(d*.62,(yy-b)*.2)/.030; no=np.maximum(no,ss(1.,.35,e)); an=an+.5*np.sin(e*7.5)*ss(2.6,.8,e)
    v=np.clip(gr+an*.25,0,1); ra=ss(.018,.0,np.abs(fbm(P*V(.4,5,.4)+9,7,3)-.5))*ss(.5,.62,al); bd=np.minimum(yy,1-yy); ch=ss(0,.055,bd+.012*(fbm(P,30,2)-.5)); x=cores(v*.8+fi*.25,*base_); x=x*(.8+.3*al)[:,None]; x=mix(x,h2(base_[0])*.45,no*.8); x=mix(x,h2('#140b07')+0*x,np.clip(ra*.85+(1-ch)*.7,0,.9)); lz=ss(.10,.055,bd)*ss(.03,.055,bd)*ss(.4,.6,fbm(P,20,3)); x=mix(x,h2(base_[-1])*1.15+0*x,lz*.7)
    if tinta:
        g=ss(.44,.50,fbm(P*V(1,2.2,1)+5,4.5,4)+.10*(ch-1)-.25*ra); tx=cores(fbm(P*V(.6,5,.6),12,3)*.8+.1,*tinta); x=mix(x,tx*(.85+.25*al)[:,None],g*.94); al2=g*.0012
    else: g=0*v; al2=0
    m=ss(.56,.72,fbm(P+2,6,4)+.3*(1-ch))*musgo; x=mix(x,cores(fbm(P,60,3),'#26351a','#5d7a35','#9aae52'),m); s=ss(.55,.75,fbm(P+4,9,4))*sal_; x=mix(x,h2('#dfe6dc')+0*x,s*.8)
    A=.0016*v+.0009*fi-.0045*ra-.004*(1-ch)-.0014*no*(.5+.5*np.sin(an*9))+al2+m*.003*fbm(P,120,2); poe(nome,y0,h,x,A,np.clip(.72+.2*(1-v)-.22*g+.15*s+.1*m,0,1)); ORM[y0:y0+h,:,0]=np.clip(1-.7*ra-.55*(1-ch),0,1).reshape(h,R)
MD=['#3a2416','#6b4529','#94663d','#c79a66']; CZ=['#3b3a35','#66645a','#918d7c','#c4bda6']; ES=['#1d1310','#3b271c','#5d4230','#8a6a4c']
y=0
for i,(b,t,m,s) in enumerate(((MD,None,0,.2),(CZ,None,.4,.5),(ES,None,.2,.1),(MD,('#1d4a50','#2f7a7c','#69b3a8'),.2,.4),(CZ,('#7a2c20','#b8452f','#e07a54'),.1,.5),(MD,('#b98a3a','#d9b25c','#f0d993'),.2,.3),(ES,None,.9,.0),(CZ,('#c9c2ae','#e6dfca','#fbf6e6'),.2,.2))): tabua('tab%d'%i,y,80,b,i+1,t,m,s); y+=80
# casca da árvore: placas fundas, fungo e líquen (256 px)
def casca_arv(y0,h):
    P,u,yv=dom(R,h,5.); w=worley(P*V(.42,1.9,.42)+fbm(P,2.2,3)[:,None]*V(.12,.34,.12),4.2); e=w[1]-w[0]; pl=ss(.02,.30,e); fi=fbm(P*V(.7,4,.7),9,4); f2=fbm(P*V(.9,6,.9)+3,24,3); x=cores(.62*pl*fi*1.5+.35*f2,'#352a24','#4f3e34','#75604b','#a48d6e','#cdb890'); x=x*(.72+.5*w[2]*pl)[:,None]; li=ss(.58,.68,fbm(P+7,5,4))*pl; x=mix(x,cores(fbm(P,50,2),'#5d7f6e','#a9c9a8'),li*.75); mu=ss(.56,.7,fbm(P+3,3.2,4)); x=mix(x,cores(fbm(P,70,3),'#22301b','#4f6d33','#8aa04a'),mu*.8*(1-.3*pl)); A=.030*pl*(.55+.45*fi)+.006*f2+mu*.006*fbm(P,90,2)-.012*(1-ss(0,.06,e)); poe('casca',y0,h,x,A,.86-.1*li,relevo=.7); ORM[y0:y0+h,:,0]=(.5+.5*ss(0,.22,e)).reshape(h,R)
casca_arv(y,256); y+=256
# telha: escamas de casco (lascas sobrepostas de cortiça e cobre velho)
def telha(y0,h,rows=5,cols=26):
    P,u,yv=dom(R,h,5.); yy=(np.arange(h).repeat(R)+.5)/h*rows; r=yy.astype(int); f=yy-r; uu=u*cols+(r%2)*.5+.06*np.sin(r*3); c=uu.astype(int)%cols; g=uu-np.floor(uu); id=worley(np.stack([c*1.37,r*2.1,0*c],1).astype(F),1.)[2]; id2=worley(np.stack([c*2.37+9,r*1.7,0*c],1).astype(F),1.)[2]; bo=.90+.06*np.sin(g*np.pi)+.05*(id-.5)+.03*(fbm(P,14,2)-.5); at=ss(bo+.012,bo-.012,f); lat=np.minimum(g,1-g); la=ss(.0,.035,lat); t=fbm(P*V(2,1.2,2),8,4); cb=(id2>.80); x=cores(t*.7+.25*id,'#3d2c23','#6a4a35','#94704f','#c2a077'); co=cores(t,'#1f5a52','#4a9a86','#96d0b4','#b0713c'); x=mix(x,co,cb*1.); x=x*(.62+.55*id)[:,None]*(.55+.45*la*at)[:,None]; pr=np.hypot((lat-.14)*1.3*0+np.minimum(np.abs(g-.2),np.abs(g-.8)),(f-.72)*1.0); x=mix(x,h2('#2b1a12')+0*x,ss(.030,.018,pr)); mu=ss(.55,.68,fbm(P+3,4,4)+.12*(1-at)); x=mix(x,cores(fbm(P,70,3),'#26351a','#5d7a35','#9aae52'),mu*.75)
    A=.020*f*at*la+.004*t+.006*ss(.028,.016,pr)+mu*.005*fbm(P,100,2); poe('telha',y0,h,x,A,np.clip(.8-.35*cb+.1*mu,0,1),cb*.75*(1-mu)); ORM[y0:y0+h,:,0]=np.clip(.35+.65*la*at-.3*ss(.12,0,f),0,1).reshape(h,R)
telha(y,256); y+=256
# metais: bronze e ferro com rebites (64 cada), corda (64), trançado de rede de palha (64), reboco de concha (128), pedra (128)
def ferro(nome,y0,h,cs,pat,rug,passo=22):
    P,u,yv=dom(R,h,3.); yy=yv/yv.max(); t=fbm(P,11,4); q=ss(.52,.72,fbm(P+4,7,4)+.2*(np.abs(yy-.5)>.42)); x=cores(t,*cs); x=mix(x,cores(fbm(P,60,3),*pat),q*.85); g=(u*passo)%1; d=np.hypot((g-.5)*3/passo,(yy-.5)*.0938*h/64); rv=np.sqrt(np.clip(1-(d/.017)**2,0,1)); x=x*(1-.45*ss(.026,.017,d)*(rv<=0))[:,None]; x=mix(x,h2(cs[-1])+0*x,rv*.5); b=np.minimum(yy,1-yy); lz=ss(.12,.05,b); x=mix(x,h2(cs[-1])+0*x,lz*.45*(1-q)); a=arranhoes(P,14,.45); x=mix(x,h2(cs[-1])+0*x,a*.5); poe(nome,y0,h,x,.0010*t+.011*rv-.003*lz-.0006*a+q*.0014*fbm(P,80,2),np.clip(rug+q*.45-.1*a,.1,1),np.clip(1-q*1.1,0,1)); ORM[y0:y0+h,:,0]=np.clip(1-.5*ss(.028,.018,d)*(rv<=0),0,1).reshape(h,R)
ferro('bronze',y,64,('#5a3a1c','#9a6f33','#c99a4d','#ffe1a0'),('#1f5a52','#6ab39a'),.36); y+=64
ferro('ferro',y,64,('#262c2f','#48525a','#6d7a80','#b9c6c8'),('#5a2c18','#a0562c'),.46); y+=64
def corda(y0,h):
    P,u,yv=dom(R,h,3.); yy=yv/yv.max(); f=(u*40+yy*1.35)%1; h_=np.sin(f*np.pi)**.6*np.sin(np.clip(yy,0,1)*np.pi)**.5; fi=fbm(P*V(2,5,2)+f[:,None],26,2)+.25*np.sin(f*60+yy*20); x=cores(h_*.65+fi*.3,'#4a331c','#94733f','#cdb078','#f3e2b0'); poe('corda',y0,h,x,.012*h_+.0012*fi,.9); ORM[y0:y0+h,:,0]=(.4+.6*h_).reshape(h,R)
corda(y,64); y+=64
def palha(y0,h):
    P,u,yv=dom(R,h,3.); a=u*96; b=yv/yv.max()*6; c=((a.astype(int)+b.astype(int))%2)==0; k=np.where(c,np.sin(a%1*np.pi),np.sin(b%1*np.pi)); x=cores(k*.6+fbm(P,40,3)*.45,'#3f2d18','#8a6a38','#c9a662','#eed79a'); poe('palha',y0,h,x,.006*k,.88)
palha(y,64); y+=64
def lona(y0,h):
    P,u,yv=dom(R,h,3.); w=np.sin(u*2*np.pi*420)*np.sin(yv*880); t=fbm(P*V(1,2,1),3.,4); x=cores(t*.8+.12,'#8a7a5c','#c2b18c','#e6dabb'); f=(u*6)%1; x=mix(x,cores(t,'#7a2a20','#b8402c','#d9694a'),((f<.5)*.9)); m=ss(.55,.7,fbm(P+6,4,4)); x=x*(1-.35*m)[:,None]*(.94+.06*w)[:,None]; c=ss(.0025,.001,np.abs(yv/yv.max()-.08)*.14)*(((u*180)%1)<.6); x=mix(x,h2('#fff6df')+0*x,c); poe('lona',y0,h,x,.0008*w+.004*t+.0012*c,.88)
lona(y,64); y+=64
def barro(y0,h):
    P,u,yv=dom(R,h,3.); yy=yv/yv.max(); t=fbm(P*V(1,6,1),6,4); x=cores(t*.9+.05,'#6a3524','#a85a3a','#cf8455','#e9b888'); z=ss(.02,-.01,np.abs(((u*30)%1)-.5)*.6-.30+np.abs(yy-.5)*.55); b=ss(.05,.03,np.abs(np.abs(yy-.5)-.36)); x=mix(x,cores(t,'#154047','#2d7178','#69aaa4'),np.clip(z+b,0,1)*ss(.30,.42,fbm(P+3,10,3))); ra=ss(.012,.0,np.abs(fbm(P+9,7,3)-.5))*ss(.55,.65,fbm(P,3,2)); x=x*(1-.6*ra)[:,None]; poe('barro',y0,h,x,.0014*t-.003*ra+.0006*z,.55+.25*t)
barro(y,64); y+=64
YD=y; print('faixas até',y)
# ---- metade de baixo: folhas, algas, decalques com transparência ----
def tela(n): g=(np.arange(n)+.5)/n; return np.meshgrid(g*2-1,g*2-1)
def folha_arv(x0,y0,n,sem): # ramo com folhas alongadas tipo mangue e vagens que brilham
    X,Y=tela(n); q=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1).astype(F); d=np.full(len(q),9,F); cor=np.zeros((len(q),3),F); al=np.zeros(len(q),F); em=np.zeros(len(q),F); g=np.random.default_rng(sem); ram=linha([(0,1,0),(.03,.4,0),(-.04,-.2,0),(.02,-.72,0)]); dr,_=ram(q); r=ss(.020,.012,dr); cor=mix(cor,h2('#4a3626')+0*cor,r); al=np.maximum(al,r); alt=.004*r
    for i in range(26):
        t=1-i/25; s=1 if i%2 else -1; b=V(.03*math.sin(t*4),.86-1.60*(i/25),0); an=(-math.pi/2)+s*(1.15-.55*(i/25))+g.uniform(-.18,.18); l=(.50+.18*math.sin(i*1.3))*(1-.25*(i/25)); dx=V(math.cos(an),math.sin(an),0); nx=V(-dx[1],dx[0],0); p=q-b; a=(p@dx)/l; c=(p@nx); curv=.10*s*a*a; w=.088*np.sin(np.clip(a,0,1)**.8*np.pi)**.8*(1-.15*a); k=(a>0)&(a<1); w=np.nan_to_num(w); m=np.where(k,ss(.006,-.006,np.abs(c-curv*l)-w),0); vein=ss(.012,.004,np.abs(c-curv*l)); nv=.5+.5*np.sin((a*l-np.abs(c)*.8)*110); tc=np.clip(.25+.5*a+.25*(c*s>0)+g.uniform(-.2,.2),0,1); fc=cores(tc,'#16332c','#2b6650','#5da06a','#b9cf72')*(.82+.18*nv)[:,None]; fc=mix(fc,h2('#d7e59a')+0*fc,vein*.6); fc=mix(fc,h2('#8a5a2c')+0*fc,ss(.8,1.05,a+.25*fbm(q,9,3))*g.uniform(0,.9)); cor=mix(cor,fc,m); al=np.maximum(al,m); alt=np.where(m>.5,.006*(1-np.abs(c-curv*l)/np.maximum(w,.01))+.002*vein+.002*(i%3),alt)
    for i in range(1 if sem==1 else 0): c=V(g.uniform(-.4,.4),g.uniform(-.5,.5),0); e=np.sqrt((((q-c)/V(.055,.085,1))**2).sum(1)); m=ss(1.05,.95,e); cor=mix(cor,cores(1-e,'#e0672f','#ffd58a'),m); al=np.maximum(al,m); em=np.maximum(em,m*.55)
    poe('folha%d'%sem,y0,n,cor,alt,.52,0,em,None,x0,n,al,1.)
def franja(x0,y0,w,h,sem,cs): # algas pendentes
    u=(np.arange(w)+.5)/w; v=(np.arange(h)+.5)/h; U,Vv=np.meshgrid(u,v); q=np.stack([U.ravel()*3,Vv.ravel()*3,0*U.ravel()+sem],1).astype(F); al=np.zeros(len(q),F); cor=np.zeros((len(q),3),F); alt=np.zeros(len(q),F); g=np.random.default_rng(sem)
    for i in range(26): x=g.uniform(.02,.98); l=g.uniform(.35,.99); wi=g.uniform(.010,.026); cx=x+.030*np.sin(q[:,1]*g.uniform(1.5,4)+i)*q[:,1]/3; m=ss(wi,wi*.7,np.abs(q[:,0]/3-cx)*(1+.5*np.sin(q[:,1]*26+i)*.5))*(q[:,1]/3<l)*ss(0,.12,l-q[:,1]/3+.02); cor=mix(cor,cores(np.clip(q[:,1]/3*.7+g.uniform(0,.4),0,1),*cs),m); al=np.maximum(al,m); alt=np.where(m>.5,.004*(1-np.abs(q[:,0]/3-cx)/wi)+i*.0002,alt)
    poe('franja%d'%sem,y0,h,cor,alt,.6,0,0,None,x0,w,al)
def decal(nome,x0,y0,n,f): X,Y=tela(n); q=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1).astype(F); c,a,z,r,e=f(q); poe(nome,y0,n,c,z,r,0,e,None,x0,n,a)
def d_musgo(q): r=np.hypot(q[:,0],q[:,1]); a=ss(.02,.10,1-r-.55*fbm(q,2.2,4)+.03); t=fbm(q,18,4); return cores(t,'#1c2914','#45602c','#84994a','#c4cc7a'),a*ss(.25,.45,t+a*.5),.010*t,.95,0
def d_cracas(q): w=worley(q+3,4.6); r=np.hypot(q[:,0],q[:,1]); m=ss(.95,.75,r+.4*(fbm(q,2,3)-.5)); d=w[0]; a=ss(.44,.38,d)*m*(w[2]>.25); bo=ss(.17,.13,d); an=.5+.5*np.sin(np.arctan2(q[:,1]*4.6%1-.5,q[:,0]*4.6%1-.5)*8); return mix(cores(d*2.2+.2*an,'#f6f0df','#cfc4a8','#8d8270'),h2('#1c1612')+0*q,bo),a,.020*ss(.42,.18,d)*(1-bo),.8,0
def d_vidro(q): r=np.hypot(q[:,0],q[:,1]); c=np.minimum(np.abs(q[:,0]),np.abs(q[:,1])); x=cores(ss(.9,.0,r)+.25*(fbm(q,3,3)-.5),'#7a3a14','#f0a040','#fff0b8'); g=ss(.05,.035,c); x=mix(x,h2('#3a2414')+0*x,g); return x,ss(1.,.985,r),.006*g,.18,(1-g)*(.35+.45*ss(1.,.1,r))
def d_simbolo(q): # a corrente e a onda: marca pintada dos faroleiros
    r=np.hypot(q[:,0],q[:,1]); t=np.minimum(np.abs(r-.72)-.05,np.minimum(*[np.maximum(np.abs(q[:,1]-o-.10*np.sin(q[:,0]*7.5))-.045,np.abs(q[:,0])-.50) for o in(-.18,.18)])); a=ss(.012,-.012,t)*ss(.36,.5,fbm(q,6,4)+.12); return cores(fbm(q,9,3),'#bfe8dc','#f4fff6'),a,.001*a,.8,0
folha_arv(0,1536,512,1); folha_arv(512,1536,512,2); franja(1024,1536,512,512,3,('#2a3d24','#5b7a35','#a9b155')); franja(1536,1536,256,512,4,('#6a3a30','#b8563f','#e8a06a'))
def d_topo(q): r=np.hypot(q[:,0]*.9,q[:,1])+.08*(fbm(q,2,3)-.5); an=.5+.5*np.sin(r*46+fbm(q,5,2)*5); ra=ss(.03,.0,np.abs(fbm(q*V(1,1,1)+5,2.2,3)-.5)); return mix(cores(an*.6+.3*fbm(q,8,3),'#3a2416','#7a5233','#b98a5a'),h2('#160c08')+0*q,ra*.8),1+0*r,.004*an-.008*ra,.85,0
decal('musgo',1792,1536,256,d_musgo); decal('cracas',1792,1792,128,d_cracas); decal('janela',1920,1792,128,d_vidro); decal('simbolo',1792,1920,128,d_simbolo); decal('topo',1920,1920,128,d_topo)
# normal a partir da altura (metros por pixel ~ 2 mm)
def fecha():
    mp=.0022; dx=(np.roll(ALT,-1,1)-np.roll(ALT,1,1))/(2*mp); dy=(np.roll(ALT,-1,0)-np.roll(ALT,1,0))/(2*mp); n=np.stack([-dx,-dy,np.ones_like(dx)],-1); n/=np.linalg.norm(n,axis=-1)[...,None]; NOR=np.stack([n[...,0]*.5+.5,n[...,1]*.5+.5,EMI],-1); ORM[...,0]=np.where(ORM[...,0]==0,1,ORM[...,0])
    # a cor "sangra" para dentro do transparente, sem borda escura
    a=COR[1536:,:,3]>.5; _,lb=cv2.distanceTransformWithLabels((~a).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(a); mp2=np.zeros((lb.max()+1,2),int); mp2[lb[ys,xs]]=np.c_[ys,xs]; z=mp2[lb]; COR[1536:,:,:3]=np.where(a[...,None],COR[1536:,:,:3],COR[1536:,:,:3][z[...,0],z[...,1]]*.9); return COR,NOR,ORM
if __name__=='__main__':
    c,n,o=fecha(); np.savez_compressed(SAIDA+'atlas.npz',cor=(c*255+.5).astype(np.uint8),nor=(np.clip(n,0,1)*255+.5).astype(np.uint8),orm=(np.clip(o,0,1)*255+.5).astype(np.uint8)); import json; json.dump(FX,open(SAIDA+'atlas.json','w')); v=(c[...,:3]*c[...,3:]+(1-c[...,3:])*.35); cv2.imwrite(SAIDA+'atlas.jpg',cv2.resize(np.hstack([v,n,o])[...,::-1]*255,(2400,800),interpolation=cv2.INTER_AREA)); print(FX)
