"""Oficina de escultura: campos de distância -> malha alta -> malha em quads -> texturas pintadas e assadas.
Y para cima, frente = +Z, 1 unidade = 1 metro."""
import bpy, bmesh, numpy as np, ctypes, os, math, time
from skimage import measure
import xatlas, cv2
from scipy import sparse
import scipy.sparse.csgraph
from scipy.spatial import cKDTree
F=np.float32; _l=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nucleo.so')); _p=lambda a:a.ctypes.data_as(ctypes.c_void_p)
V=lambda *a:np.array(a,F)
def fbm(P,f=1.,o=4): P=np.ascontiguousarray(P,F); r=np.empty(len(P),F); _l.fbm(_p(P),len(P),ctypes.c_float(f),o,_p(r)); return r
def worley(P,f): P=np.ascontiguousarray(P,F); a,b,c=(np.empty(len(P),F) for _ in range(3)); _l.worley(_p(P),len(P),ctypes.c_float(f),_p(a),_p(b),_p(c)); return a,b,c
def lin(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],F); return c
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*(t[:,None] if np.ndim(t)==1 and np.ndim(a+b)>=1 and np.shape(a+b)[-1:]==(3,) else t)
def rotm(r):
    x,y,z=[math.radians(v) for v in r]; cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return (np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])).astype(F)
# ---- formas ----
def eli(c,r,rot=None):
    c=V(*c); r=V(*r); M=rotm(rot) if rot else None
    def f(P):
        p=P-c; p=p@M if M is not None else p; a=p/r; k0=np.sqrt((a*a).sum(1))+1e-9; k1=np.sqrt(((a/r)**2).sum(1))+1e-9; return k0*(k0-1)/k1
    f.bb=(c-r.max(),c+r.max()); return f
def cone(a,b,ra,rb):
    a=V(*a); b=V(*b); d=b-a; L=float(d@d)+1e-12
    def f(P): p=P-a; t=np.clip(p@d/L,0,1); return np.linalg.norm(p-t[:,None]*d,axis=1)-(ra+(rb-ra)*t)
    m=max(ra,rb); f.bb=(np.minimum(a,b)-m,np.maximum(a,b)+m); return f
def suaviza(pts,rs,n): # curva catmull-rom
    pts=np.array(pts,float); rs=np.array(rs if np.ndim(rs) else [rs]*len(pts),float); q=np.c_[pts,rs]; q=np.r_[[2*q[0]-q[1]],q,[2*q[-1]-q[-2]]]; o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(q[-2]); o=np.array(o); return o[:,:3],np.maximum(o[:,3],1e-4)
def tubo(pts,rs,n=6,achata=None):
    """linha grossa de raio variável; distância mínima aos segmentos, vetorizada"""
    p,r=suaviza(pts,rs,n) if n>1 else (np.array(pts,float),np.array(rs if np.ndim(rs) else [rs]*len(pts),float)); A=p[:-1].astype(F); D=(p[1:]-p[:-1]).astype(F); LL=(D*D).sum(1)+1e-12; ra=r[:-1].astype(F); dr=(r[1:]-r[:-1]).astype(F)
    def f(P):
        m=np.full(len(P),9,F)
        for i in range(len(A)): q=P-A[i]; t=np.clip(q@D[i]/LL[i],0,1); np.minimum(m,np.sqrt(((q-t[:,None]*D[i])**2).sum(1))-(ra[i]+dr[i]*t),out=m)
        return m
    R=r.max(); f.bb=((p.min(0)-R).astype(F),(p.max(0)+R).astype(F)); return f
def caixa(c,s,r=.004,rot=None):
    c=V(*c); s=V(*s)/2-r; M=rotm(rot) if rot else None
    def f(P): p=P-c; p=p@M if M is not None else p; q=np.abs(p)-s; return np.sqrt((np.maximum(q,0)**2).sum(1))+np.minimum(q.max(1),0)-r
    d=np.linalg.norm(s+r); f.bb=(c-d,c+d); return f
def toro(c,R,r,rot=None,ell=(1,1)): # eixo Y local
    c=V(*c); M=rotm(rot) if rot else None
    def f(P): p=P-c; p=p@M if M is not None else p; return np.hypot(np.hypot(p[:,0]/ell[0],p[:,2]/ell[1])-R,p[:,1])-r
    d=(R+r)*max(ell)*1.01; f.bb=(c-d,c+d); return f
def cilindro(c,R,h,r=.002,rot=None): # eixo Y local
    c=V(*c); M=rotm(rot) if rot else None
    def f(P): p=P-c; p=p@M if M is not None else p; a=np.hypot(p[:,0],p[:,2])-R+r; b=np.abs(p[:,1])-h/2+r; return np.minimum(np.maximum(a,b),0)+np.hypot(np.maximum(a,0),np.maximum(b,0))-r
    d=math.hypot(R,h/2); f.bb=(c-d,c+d); return f
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def junta(fs,k=.01): # k pode ser lista (um por forma)
    ks=k if hasattr(k,'__len__') else [k]*len(fs)
    def f(P):
        m=None
        for g,kk in zip(fs,ks): d=g(P); m=d if m is None else smin(m,d,kk) if kk>0 else np.minimum(m,d)
        return m
    f.bb=(np.min([g.bb[0] for g in fs],0),np.max([g.bb[1] for g in fs],0)); return f
def corta(a,b,k=.004):
    f=lambda P:smax(a(P),-b(P),k); f.bb=a.bb; return f
def inter(a,b,k=.004):
    f=lambda P:smax(a(P),b(P),k); f.bb=a.bb; return f
def casca(a,e,abre=None,k=.003): # espessura e a partir da superfície
    f0=lambda P:np.abs(a(P)-e/2)-e/2
    f=(lambda P:smax(f0(P),abre(P),k)) if abre else f0; f.bb=(a.bb[0]-e,a.bb[1]+e); return f
def espelha(g):
    def f(P): Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return g(Q)
    a,b=g.bb; m=max(abs(a[0]),abs(b[0])); f.bb=(V(-m,a[1],a[2]),V(m,b[1],b[2])); return f
def grade(f,vox,marg=.006,lim=26e6):
    a=f.bb[0]-marg-vox; b=f.bb[1]+marg+vox; n=np.maximum(((b-a)/vox).astype(int)+1,4)
    # avalia grosso primeiro e refina só perto da superfície
    k=4; nc=(n//k)+2; ax=[a[i]+np.arange(nc[i])*vox*k for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3).astype(F); D=np.concatenate([f(G[i:i+400000]) for i in range(0,len(G),400000)]).reshape(nc)
    N=nc*k; vol=np.full(N,1.,F); pert=np.argwhere(np.abs(D)<vox*k*2.2); vol=np.repeat(np.repeat(np.repeat(D,k,0),k,1),k,2)
    of=np.stack(np.meshgrid(*[np.arange(k)]*3,indexing='ij'),-1).reshape(-1,3)
    for i in range(0,len(pert),6000):
        c=(pert[i:i+6000,None]*k+of[None]).reshape(-1,3); vol[c[:,0],c[:,1],c[:,2]]=f((a+c*vox).astype(F))
    return vol,a
def malha(f,vox):
    vol,a=grade(f,vox); v,t,_,_=measure.marching_cubes(vol,0); v=v*vox+a; return v.astype(F),t[:,::-1].astype(np.int32)
def gradiente(f,P,e=.0008):
    k=V(1,-1,-1),V(-1,-1,1),V(-1,1,-1),V(1,1,1); g=sum(c*f(P+c*e)[:,None] for c in k); return g/(4*e)
def projeta(f,P,n=4,lim=.03):
    Q=P.copy()
    for _ in range(n): g=gradiente(f,Q); d=f(Q); s=g*(d/np.maximum((g*g).sum(1),.2))[:,None]; Q-=np.clip(s,-lim,lim)
    return Q
def redes(f,vox):
    '''surface nets: um vértice por célula, só quads, sem triângulos degenerados'''
    vol,a=grade(f,vox); s=vol<0; n=np.array(vol.shape); c=np.zeros(n-1,np.int8); 
    for i in(0,1):
        for j in(0,1):
            for k in(0,1): c+=s[i:n[0]-1+i,j:n[1]-1+j,k:n[2]-1+k]
    at=(c>0)&(c<8); id=np.full(at.shape,-1,np.int32); C=np.argwhere(at); id[at]=np.arange(len(C)); P=(a+(C+.5)*vox).astype(F); q=[]
    for e in range(3):
        u,w=(e+1)%3,(e+2)%3; sl=[slice(1,-1)]*3; sl[e]=slice(0,-1); A=s[tuple(sl)]; sl2=list(sl); sl2[e]=slice(1,None); B=s[tuple(sl2)]; X=np.argwhere(A!=B); X[:,u]+=1; X[:,w]+=1
        inv=s[tuple(X.T)]; g=lambda du,dw:(lambda Y:id[tuple(Y.T)])(X-np.eye(3,dtype=int)[u]*du-np.eye(3,dtype=int)[w]*dw); Q=np.c_[g(1,1),g(0,1),g(0,0),g(1,0)]; Q[~inv]=Q[~inv][:,::-1]; q.append(Q)
    q=np.concatenate(q); q=q[(q>=0).all(1)]; P=projeta(f,P,3,vox*.8); g=sparse.coo_matrix((np.ones(len(q)*3),(np.r_[q[:,0],q[:,1],q[:,2]],np.r_[q[:,1],q[:,2],q[:,3]])),(len(P),len(P))); k,l=sparse.csgraph.connected_components(g,False); cc=np.bincount(l[q[:,0]],minlength=k); q=q[cc[l[q[:,0]]]>.02*cc.max()]; un,i=np.unique(q,return_inverse=True); return P[un],i.reshape(-1,4)
def tira_ilhas(v,t,frac=.02):
    n=len(v); g=sparse.coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(n,n)); k,l=sparse.csgraph.connected_components(g,False); c=np.bincount(l[t[:,0]],minlength=k); ok=c>frac*c.max(); m=ok[l[t[:,0]]]; t=t[m]; u,i=np.unique(t,return_inverse=True); return v[u],i.reshape(-1,3).astype(np.int32)
def lupa(P,foco,volta=False): # amplia o espaço em volta de olhos e boca: mais quads onde o rosto deforma
    if not foco: return P
    def ida(Q): return Q+sum((Q-V(*c))*(a*np.exp(-(((Q-V(*c))/s)**2).sum(1)))[:,None] for c,s,a in foco)
    if not volta: return ida(P)
    Q=P.copy(); 
    for _ in range(60): Q-=(ida(Q)-P)*.45
    return Q
POUPA=[.56] # fator global de quads: o detalhe fino mora no mapa normal
def quads(f,vox,alvo,vivas=False,sim=False,foco=None):
    alvo=max(48,int(alvo*(POUPA[0] if alvo<5000 else POUPA[0]+.03)))
    """malha alta do campo e depois quadriflow: malha só de quads que acompanha a forma"""
    v,t=redes(f,vox); K=.05/vox; v=lupa(v,foco)*K; bm=bmesh.new(); vs=[bm.verts.new(map(float,p)) for p in v]
    for q in t:
        try: bm.faces.new([vs[i] for i in q])
        except ValueError: pass
    for _ in range(6): # tira pontos onde a superfície se toca (não-manifold) e fecha o buraco
        ruim={v for e in bm.edges if not e.is_manifold for v in e.verts}|{v for v in bm.verts if not v.is_manifold}
        if not ruim: break
        bmesh.ops.delete(bm,geom=list(ruim),context='VERTS'); bmesh.ops.delete(bm,geom=[e for e in bm.edges if e.is_wire],context='EDGES'); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('q'); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new('q',me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True); me.use_mirror_x=sim
    for k in range(7): # o resolvedor às vezes falha numa semente; tenta outra
        try:
            r=bpy.ops.object.quadriflow_remesh(use_mesh_symmetry=sim,use_preserve_sharp=vivas,use_preserve_boundary=False,smooth_normals=False,mode='FACES',target_faces=int(alvo*(1,1.04,.96,1.1,.9,1.2,.8)[k]),seed=k+1)
            if 'FINISHED' in r: break
        except RuntimeError: pass
    else:
        if vox<.02 and not getattr(quads,'_r',0):
            quads._r=1
            try: bpy.data.objects.remove(ob); return quads(f,vox*.83,alvo/POUPA[0],vivas,sim,foco)
            finally: quads._r=0
    me=ob.data; vv=np.empty(len(me.vertices)*3,F); me.vertices.foreach_get('co',vv); vv=vv.reshape(-1,3); fc=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
    vv=lupa(vv/K,foco,True)
    if len(fc)>alvo*3: # plano B: redução comum
        print('AVISO redução comum',len(fc),alvo); me=bpy.data.meshes.new('d'); me.from_pydata((vv*K).tolist(),[],[list(map(int,q)) for q in fc]); ob=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(ob); md=ob.modifiers.new('d','DECIMATE'); md.ratio=alvo*2/(len(fc)*2); e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); vv=np.empty(len(e.vertices)*3,F); e.vertices.foreach_get('co',vv); vv=vv.reshape(-1,3)/K; fc=[tuple(p.vertices) for p in e.polygons]; bpy.data.objects.remove(ob)
    vv=projeta(f,vv,3); return vv,fc
# malha paramétrica em quads: anéis explícitos (melhor fluxo para tiras, tubos, barras)
def anel_malha(R,fecha=True,tampa=True,volta=False): # R: [n aneis, m pontos, 3]
    n,m=R.shape[:2]; v=R.reshape(-1,3).astype(F); fc=[]
    for i in range(n if volta else n-1):
        for j in range(m if fecha else m-1): a=i*m+j; b=i*m+(j+1)%m; c=((i+1)%n)*m+(j+1)%m; d=((i+1)%n)*m+j; fc.append((a,b,c,d))
    if tampa and fecha and not volta:
        for i,inv in((0,1),(n-1,0)):
            idx=[i*m+j for j in range(m)]; idx=idx[::-1] if inv else idx
            if m%2==0:
                h=m//2
                for k in range(h-1): fc.append((idx[k],idx[k+1],idx[m-2-k],idx[m-1-k]))
    return v,fc
def quadros(p,up=(0,1,0)): # triedro ao longo da curva
    p=np.array(p,float); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.array(up,float); N=[]; 
    for t in T: x=u-t*(u@t); l=np.linalg.norm(x); x=x/l if l>1e-3 else (N[-1] if N else np.array([1,0,0.])); N.append(x); u=x
    N=np.array(N); return T,N,np.cross(T,N)
def tubo_malha(pts,rs,lados=8,n=4,ell=1.,volta=False,up=(0,1,0)):
    p,r=suaviza(pts,rs,n) if n>1 else (np.array(pts,float),np.array(rs if np.ndim(rs) else [rs]*len(pts),float)); T,N,B=quadros(p,up); a=np.arange(lados)/lados*2*np.pi; return anel_malha(p[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*N[:,None]*ell+np.sin(a)[None,:,None]*B[:,None]),volta=volta)
# ---- peça, montagem e forno ----
class Peca:
    """sdf: forma; det(P): relevo fino em metros (só no mapa normal); pinta(ctx)->(cor sRGB, rugosidade, metal, emissão); osso: str | lista"""
    def __init__(s,nome,sdf,pinta,osso,vox=.004,alvo=600,det=None,malha=None,dens=1.,ao=True,solto=False,vivas=False,sim=False,foco=None,emend=None):
        s.__dict__.update(nome=nome,sdf=sdf,pinta=pinta,osso=osso,det=det,dens=dens,ao=ao,emend=emend); print('·',nome,alvo,vox,flush=True); s.v,s.f=malha if malha else quads(sdf,vox,alvo,vivas,sim,foco)
        if not solto and malha is not None and sdf is not None: s.v=projeta(sdf,s.v,2,.004)
def tris(fc): o=[]; [o.extend(((f[0],f[1],f[2]),(f[0],f[2],f[3])) if len(f)==4 else [tuple(f)]) for f in fc]; return np.array(o,np.int32)
def normais(v,t):
    a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]; n=np.cross(b-a,c-a); N=np.zeros_like(v); [np.add.at(N,t[:,i],n) for i in range(3)]; return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
def assa(pecas,res,cena=None,ao_d=(.004,.012,.03,.07),desgaste=1.,verb=True):
    """abre UV (xatlas), rasteriza e pinta. devolve malha e mapas"""
    t0=time.time(); Vv=[];Tt=[];No=[];pid=[];o=0
    for i,p in enumerate(pecas): t=tris(p.f); p.t=t; p.n=normais(p.v,t); g=(gradiente(p.sdf,p.v) if p.sdf else p.n); s=(p.n*g).sum(1).mean(); 
    for i,p in enumerate(pecas):
        if p.sdf is not None and (p.n*gradiente(p.sdf,p.v)).sum(1).mean()<0: p.f=[tuple(f[::-1]) for f in p.f]; p.t=tris(p.f); p.n=normais(p.v,p.t)
        Vv.append(p.v);Tt.append(p.t+o);No.append(p.n);pid+= [i]*len(p.t);o+=len(p.v)
    Vv=np.concatenate(Vv);Tt=np.concatenate(Tt);No=np.concatenate(No);pid=np.array(pid); A=xatlas.Atlas(); VE=Vv.copy(); o=0
    for p in pecas: VE[o:o+len(p.v)]*=p.dens; o+=len(p.v)
    A.add_mesh(VE,Tt.astype(np.uint32),No); co=xatlas.ChartOptions(); co.max_iterations=3; co.normal_deviation_weight=1.2; co.max_cost=3.; po=xatlas.PackOptions(); po.resolution=res; po.padding=max(3,res//512); po.bilinear=True; po.bruteForce=False; A.generate(co,po); vm,ti,uv=A[0]; ti=ti.astype(np.int32); uv=uv.astype(F); esc=max(A.width,A.height)
    uv=uv*np.array([A.width/esc,A.height/esc],F)
    if verb: print('uv',len(vm),'vértices de',len(Vv),'cartas',A.chart_count,'ocupação %.2f'%A.utilization,round(time.time()-t0),'s',flush=True)
    W=H=res; tri=np.empty(W*H,np.int32); b=np.empty(W*H*3,F); q=np.ascontiguousarray(uv[ti].reshape(-1),F); _l.rast(_p(q),len(ti),W,H,_p(tri),_p(b)); b=b.reshape(-1,3); m=np.where(tri>=0)[0]; T0=tri[m]; B0=b[m]; vo=vm.astype(int)[ti]
    P=(Vv[vo[T0]]*B0[:,:,None]).sum(1); N=(No[vo[T0]]*B0[:,:,None]).sum(1); N/=np.linalg.norm(N,axis=1)[:,None]
    # triedro igual ao do three.js (derivadas da posição e da UV)
    e1=(Vv[vo[:,1]]-Vv[vo[:,0]]); e2=(Vv[vo[:,2]]-Vv[vo[:,0]]); d1=uv[ti[:,1]]-uv[ti[:,0]]; d2=uv[ti[:,2]]-uv[ti[:,0]]; det=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1]; det=np.where(np.abs(det)<1e-14,1e-14,det); dPu=(e1*d2[:,1:2]-e2*d1[:,1:2])/det[:,None]; dPv=(e2*d1[:,0:1]-e1*d2[:,0:1])/det[:,None]
    cor=np.zeros((W*H,3),F); nor=np.zeros((W*H,3),F); nor[:,:2]=.5; orm=np.zeros((W*H,3),F); orm[:,0]=1
    todos=[p.sdf for p in pecas if p.sdf is not None and p.ao]
    pt=pid[T0]
    for i,p in enumerate(pecas):
        s=np.where(pt==i)[0]
        if not len(s): continue
        for c0 in range(0,len(s),300000):
            k=s[c0:c0+300000]; Pk=P[k]; Nk=N[k]
            if p.sdf is not None:
                Q=projeta(p.sdf,Pk,4,.012); far=np.linalg.norm(Q-Pk,axis=1)>.02; Q[far]=Pk[far]; g=gradiente(p.sdf,Q); G=g/np.maximum(np.linalg.norm(g,axis=1),1e-6)[:,None]; bad=(G*Nk).sum(1)<.15; G[bad]=Nk[bad]
                e=.0035; cv=(sum(p.sdf(Q+V(*d)*e) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)))-6*p.sdf(Q))/(e) ; cv=np.clip(cv*.5,-1,1)
            else: Q=Pk; G=Nk.copy(); cv=np.zeros(len(k),F)
            h0=None
            if p.det:
                e=.0005; h0=p.det(Q); dh=np.stack([(p.det(Q+V(*d)*e)-h0)/e for d in((1,0,0),(0,1,0),(0,0,1))],1); dh-=(dh*G).sum(1)[:,None]*G; G2=G-dh; G2/=np.linalg.norm(G2,axis=1)[:,None]
            else: G2=G
            ao=np.zeros(len(k),F)
            if p.ao:
                for w,d in zip((.34,.28,.22,.16),ao_d):
                    X=Q+G*d; m0=np.full(len(k),d,F)
                    for f in todos:
                        a,b_=f.bb; ins=np.where(((X>a-d)&(X<b_+d)).all(1))[0]
                        if len(ins): m0[ins]=np.minimum(m0[ins],f(X[ins]))
                    ao+=w*np.clip((d-m0)/d,0,1.2)
            ao=np.clip(1-ao*1.05,0,1); ao=np.maximum(ao,p.aomin(Q)) if hasattr(p,'aomin') else ao; ctx=type('C',(),dict(P=Q,N=G,cv=cv,ao=ao,h=h0))(); c,r,me,em=p.pinta(ctx); n=len(k); c=np.broadcast_to(c,(n,3)); f1=lambda x:np.broadcast_to(np.asarray(x,F),(n,))
            tx=T0[k]; Tn=dPu[tx]; Bn=dPv[tx]; Nk2=Nk; # q1perp/q0perp: componentes ortogonais ao normal interpolado
            Tn=np.cross(Bn,Nk2)*np.sign(det[tx])[:,None]*-1; Tn2=np.cross(Nk2,dPu[tx])*np.sign(det[tx])[:,None]*1
            tU=dPu[tx]-(dPu[tx]*Nk2).sum(1)[:,None]*Nk2; tV=dPv[tx]-(dPv[tx]*Nk2).sum(1)[:,None]*Nk2; ec=1/np.maximum(np.maximum(np.linalg.norm(tU,axis=1),np.linalg.norm(tV,axis=1)),1e-12); tU*=ec[:,None]; tV*=ec[:,None]
            M=np.stack([tU,tV,Nk2],2); M=M+np.eye(3)*1e-6; x=np.linalg.solve(M,G2[:,:,None])[:,:,0]; x[:,2]=np.maximum(x[:,2],.12); x/=np.linalg.norm(x,axis=1)[:,None]
            j=m[k]; nor[j,0]=x[:,0]*.5+.5; nor[j,1]=x[:,1]*.5+.5; nor[j,2]=np.clip(f1(em),0,1); cor[j]=np.clip(c,0,1); orm[j,0]=ao; orm[j,1]=np.clip(f1(r),.04,1); orm[j,2]=np.clip(f1(me),0,1)
    ch=(tri<0).reshape(H,W); im=[]
    for a in(cor,nor,orm): # sangra as bordas das cartas
        a=a.reshape(H,W,3); _,lb=cv2.distanceTransformWithLabels(ch.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(~ch); mp=np.zeros((lb.max()+1,2),int); mp[lb[ys,xs]]=np.c_[ys,xs]; z=mp[lb]; im.append(a[z[...,0],z[...,1]])
    if verb: print('assado',res,round(time.time()-t0),'s',flush=True)
    return dict(v=Vv[vm.astype(int)],n=No[vm.astype(int)],uv=uv,t=ti,orig=vm.astype(int),pid_v=np.concatenate([np.full(len(p.v),i) for i,p in enumerate(pecas)])[vm.astype(int)],cor=im[0],nor=im[1],orm=im[2],Vv=Vv,F=pecas)
# ---- pesos: osso mais próximo + suavização andando pela malha (nunca vaza de uma perna para a outra) ----
def pesos(v,fc,ossos,sub,liso=14,raio=None,zona=None): # zona(v,osso)->bool: onde cada osso pode mandar
    nm=[o[0] for o in ossos]; ix=[nm.index(n) for n in sub]; D=[]
    for i in ix: a=np.array(ossos[i][2],float);b=np.array(ossos[i][3],float);r=ossos[i][4];d=b-a;t=np.clip((v-a)@d/max(d@d,1e-9),0,1);D.append(np.linalg.norm(v-(a+t[:,None]*d),axis=1)-r)
    D=np.array(D).T; Z=np.stack([zona(v,n) for n in sub],1) if zona else np.ones(D.shape,bool); D=np.where(Z,D,9.); W=np.exp(-((D-D.min(1,keepdims=True))/.018)**2); W/=W.sum(1,keepdims=True); n=len(v); E=np.array([(f[k],f[(k+1)%len(f)]) for f in fc for k in range(len(f))]); A=sparse.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)); A=((A+A.T)>0).astype(float); dg=np.asarray(A.sum(1)).ravel(); S=sparse.diags(1/np.maximum(dg,1))@A
    for _ in range(liso): W=(.5*W+.5*(S@W))*Z; W/=np.maximum(W.sum(1,keepdims=True),1e-9)
    o=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,o,1); w[w<.03]=0; w/=w.sum(1,keepdims=True); J=np.array(ix)[o]
    if o.shape[1]<4: k=4-o.shape[1]; J=np.c_[J,np.zeros((n,k),int)]; w=np.c_[w,np.zeros((n,k))]
    return J,w
