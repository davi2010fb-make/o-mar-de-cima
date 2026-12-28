# Biblioteca de modelagem no Blender (bpy). Y para cima, frente = +Z.
import bpy, bmesh, math, random, json, base64
import numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
R=random.Random(7); TAU=math.tau
def lin(h):
    if not isinstance(h,str): return np.array(h,float)
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
# materiais PBR: rugosidade, metal, emissão, força do detalhe
PELE=(.6,0,0,.02);PANO=(.88,0,0,.22);COURO=(.6,0,0,.4);MAD=(.8,0,0,.8);PEDRA=(.92,0,0,1);BARRO=(.95,0,0,.6);ACO=(.4,1,0,.25);BRONZE=(.33,1,0,.3);PALHA=(.95,0,0,1);OLHO=(.12,0,0,0)
def GLOW(e=.6): return (.4,0,e,0)
def mtx(pos=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
    if not hasattr(sc,'__len__'): sc=(sc,)*3
    return Matrix.Translation(pos)@Euler([math.radians(a) for a in rot],'XYZ').to_matrix().to_4x4()@Matrix.Diagonal((*sc,1))
def finaliza(bm,cor,mat,ang=38,mods=(),T=None,corf=None):
    if T is not None: bm.transform(T)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); ob=None
    if mods:
        ob=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(ob)
        for t,kw in mods:
            m=ob.modifiers.new(t,t)
            for k,v in kw.items(): setattr(m,k,v)
        e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me2=bpy.data.meshes.new_from_object(e); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); me=me2
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(ang)); me.calc_loop_triangles()
    nl=len(me.loops); vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi)
    co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    cn=np.empty(nl*3); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
    tl=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',tl); bpy.data.meshes.remove(me)
    P=co[vi[tl]]; N=cn[tl]
    C=corf(P,N) if corf else (cor(P,N) if callable(cor) else np.tile(lin(cor),(len(P),1)))
    return [P,N,C,np.tile(np.array(mat,float),(len(P),1))]
def listras(*cs,passo=.05,eixo=1,zig=0):
    L=[lin(c) for c in cs]
    def f(P,N):
        P=np.repeat(P.reshape(-1,3,3).mean(1),3,0) if len(P)%3==0 else P
        a=np.arctan2(P[:,0],P[:,2]); t=P[:,eixo]+(np.abs((a*zig/TAU*2)%2-1)*passo if zig else 0)
        i=np.floor(t/passo).astype(int)%len(L); return np.array(L)[i]
    return f
def grad(a,b,y0,y1,eixo=1):
    A,B=lin(a),lin(b)
    return lambda P,N:A+(B-A)*np.clip((P[:,eixo:eixo+1]-y0)/(y1-y0),0,1)
def topo(a,b,lim=.55):  # cor b onde a normal aponta para cima (musgo, neve)
    A,B=lin(a),lin(b)
    return lambda P,N:A+(B-A)*np.clip((N[:,1:2]-lim)/.25,0,1)
def ru(p,f=1.0):
    s=np.sin(p[0]*f*2.1+1.3)*np.sin(p[1]*f*1.7+.7)*np.sin(p[2]*f*2.3+2.1); return s+.5*math.sin(p[0]*f*4.7+p[2]*f*3.9+p[1]*f*5.1)
class Modelo:
    def __init__(s,nome,ao=.6,forca=.62): s.nome=nome; s.partes={}; s.ordem=[]; s.col=[]; s.ao=ao; s.forca=forca; s.p('corpo')
    def p(s,n,pivo=(0,0,0),pai=None,folha=False):
        if n not in s.partes: s.partes[n]=dict(pv=pivo,pai=pai,f=folha,ch=[],uv=[]); s.ordem.append(n)
        s.cur=s.partes[n]; return s
    def add(s,ch): s.cur['ch'].append(ch); return ch
    # --- primitivas ---
    def box(s,size,pos,cor,mat=MAD,rot=(0,0,0),bev=.02,seg=1):
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bm.transform(Matrix.Diagonal((*size,1)))
        if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(size)*.4),segments=seg,affect='EDGES',profile=.6)
        return s.add(finaliza(bm,cor,mat,35,(),mtx(pos,rot)))
    def eli(s,r,pos,cor,mat=PELE,rot=(0,0,0),sub=2,am=0,fr=1):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); r=r if hasattr(r,'__len__') else (r,)*3
        for v in bm.verts:
            v.co=Vector([v.co[i]*r[i] for i in range(3)])
            if am: v.co*=1+am*ru(v.co+Vector(pos),fr)
        return s.add(finaliza(bm,cor,mat,60 if not am or am<.12 else 30,(),mtx(pos,rot)))
    def torno(s,perfil,cor,mat=BARRO,pos=(0,0,0),rot=(0,0,0),seg=16,ell=1,ond=0,nond=6,esp=0,ang=38,fecha=True):
        bm=bmesh.new(); an=[]
        for r,y in perfil:
            if r<1e-4: an.append([bm.verts.new((0,y,0))]); continue
            an.append([bm.verts.new((math.cos(a)*r*(1+ond*math.sin(a*nond)*(r/perfil[-1][0] if perfil[-1][0] else 1)),y,math.sin(a)*r*ell*(1+ond*math.sin(a*nond)))) for a in (i/seg*TAU for i in range(seg))])
        for A,B in zip(an,an[1:]):
            for i in range(seg):
                j=(i+1)%seg
                if len(A)==1 and len(B)==1: continue
                f=[A[0],B[i],B[j]] if len(A)==1 else [A[i],B[0],A[j]] if len(B)==1 else [A[i],B[i],B[j],A[j]]
                bm.faces.new(f)
        if fecha and not esp:
            for A in (an[0],an[-1]):
                if len(A)>1: bm.faces.new(A)
        return s.add(finaliza(bm,cor,mat,ang,[('SOLIDIFY',dict(thickness=esp))] if esp else (),mtx(pos,rot)))
    def tubo(s,pts,rs,cor,mat=MAD,seg=8,caps=True,am=0,fr=1,estria=0,ang=50):
        pts=[Vector(p) for p in pts]; rs=rs if hasattr(rs,'__len__') else [rs]*len(pts); bm=bmesh.new(); an=[]; up=Vector((.123,.2,.97))
        for i,p in enumerate(pts):
            d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            if abs(d.dot(up))>.95: up=Vector((.97,.1,.12))
            x=d.cross(up).normalized(); z=d.cross(x); ring=[]
            for k in range(seg):
                a=k/seg*TAU; r=rs[i]*(1+(estria if k%2 else -estria)); q=p+x*math.cos(a)*r+z*math.sin(a)*r
                if am: q=p+(q-p)*(1+am*ru(q,fr))
                ring.append(bm.verts.new(q))
            an.append(ring)
        for A,B in zip(an,an[1:]):
            for i in range(seg): bm.faces.new([A[i],B[i],B[(i+1)%seg],A[(i+1)%seg]])
        if caps:
            for A in (an[0],an[-1]): bm.faces.new(A)
        return s.add(finaliza(bm,cor,mat,ang))
    def poli(s,pts,esp,cor,mat=ACO,pos=(0,0,0),rot=(0,0,0),bev=.0):  # contorno XY extrudado em Z
        bm=bmesh.new(); vs=[bm.verts.new((x,y,-esp/2)) for x,y in pts]; f=bm.faces.new(vs)
        r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,esp),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)])
        if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=1,affect='EDGES')
        return s.add(finaliza(bm,cor,mat,30,(),mtx(pos,rot)))
    def lamina(s,comp,larg,esp,cor,pos=(0,0,0),rot=(0,0,0),mat=ACO,ponta=.15,curva=0,larga=1):
        n=7; bm=bmesh.new(); an=[]
        for i in range(n):
            t=i/(n-1); w=larg*(1+(larga-1)*t)*(1 if t<1-ponta else max(.03,1-((t-1+ponta)/ponta)**1.6)); x=curva*t*t; y=t*comp
            an.append([bm.verts.new(p) for p in ((x-w/2,y,0),(x,y,esp/2),(x+w/2,y,0),(x,y,-esp/2))])
        for A,B in zip(an,an[1:]):
            for k in range(4): bm.faces.new([A[k],B[k],B[(k+1)%4],A[(k+1)%4]])
        bm.faces.new(an[0]); bm.faces.new(an[-1]); return s.add(finaliza(bm,cor,mat,20,(),mtx(pos,rot)))
    def funde(s,chs,voxel,tris,suave=3,mat=None,ang=70):  # esculpe: une formas com remesh, suaviza e decima
        for c in chs:
            for i,x in enumerate(s.cur['ch']):
                if x is c: del s.cur['ch'][i]; break
        P=np.concatenate([c[0] for c in chs]); C=np.concatenate([c[2] for c in chs]); A=np.concatenate([c[3] for c in chs]); n=len(P)//3
        tri=[tuple(range(i*3,i*3+3)) for i in range(n)]; bv=BVHTree.FromPolygons([tuple(p) for p in P],tri)
        bm=bmesh.new(); vs=[bm.verts.new(p) for p in P]
        for t in tri:
            try: bm.faces.new([vs[i] for i in t])
            except ValueError: pass
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
        me=bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new('f',me); bpy.context.collection.objects.link(ob)
        m=ob.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=voxel
        if suave: m=ob.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=suave
        e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); k=len(e.data.polygons)*2
        m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1,tris/max(k,1))
        e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); bm=bmesh.new(); bm.from_mesh(e.to_mesh()); bpy.data.objects.remove(ob)
        r=finaliza(bm,'#ffffff',(0,0,0,0),ang)
        for i in range(0,len(r[0]),1):
            f=bv.find_nearest(Vector(r[0][i]))[2]
            if f is not None: r[2][i]=C[f*3]; r[3][i]=A[f*3] if mat is None else mat
        s.cur['ch'].append(r); return r
    def cartoes(s,blobs,n,tam,c1,c2,chato=.0):  # cartões de folha com normais esféricas
        P=[];N=[];C=[];UV=[]; A,B=lin(c1),lin(c2); W=sum(b[3]*b[3] for b in blobs)
        y0=min(b[1]-b[4] for b in blobs); y1=max(b[1]+b[4] for b in blobs); cen=np.mean([[b[0],b[1],b[2]] for b in blobs],0)
        for (x,y,z,r,h) in blobs:
            for _ in range(max(3,round(n*r*r/W))):
                u=R.uniform(-.55,1); a=R.uniform(0,TAU); q=math.sqrt(1-min(u*u,1)); d=Vector((q*math.cos(a),u,q*math.sin(a))); k=R.uniform(.72,1)
                p=Vector((x+d.x*r*k,y+d.y*h*k,z+d.z*r*k)); nn=Vector((R.gauss(0,1),R.gauss(0,1)+chato*2,R.gauss(0,1))).normalized(); nn=(nn+d*.8).normalized()
                t=nn.cross(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))).normalized(); b=nn.cross(t); w=tam*R.uniform(.7,1.15)
                no=(d*.6+(p-Vector(cen)).normalized()*.6+Vector((0,.35,0))).normalized(); cor=(A+(B-A)*min(1,max(0,(p.y-y0)/(y1-y0)+R.uniform(-.2,.2))))*R.uniform(.82,1.12)
                q=[p-t*w-b*w,p+t*w-b*w,p+t*w+b*w,p-t*w+b*w]; uv=[(0,0),(1,0),(1,1),(0,1)]
                for i in (0,1,2,0,2,3): P.append(q[i]);N.append(no);C.append(cor);UV.append(uv[i])
        s.cur['ch'].append([np.array([tuple(p) for p in P]),np.array([tuple(p) for p in N]),np.array(C),np.array([(u,v,0,0) for u,v in UV],float)])
    def folhas(s,quads):  # quads: (4 pontos, normal, cor)
        P=[];N=[];C=[];M=[]
        for q,no,cor in quads:
            uv=[(0,0),(1,0),(1,1),(0,1)]; c=lin(cor) if isinstance(cor,str) else cor
            for i in (0,1,2,0,2,3): P.append(tuple(q[i]));N.append(tuple(no));C.append(c);M.append((*uv[i],0,0))
        s.cur['ch'].append([np.array(P),np.array(N),np.array(C),np.array(M,float)])
    def c(s,*a): s.col.append(list(a))
# faixa da folha de acabamentos (trim sheet) de cada material: 0 liso, 1 pano, 2 couro, 3 madeira, 4 pedra, 5 areia/barro, 6 aco, 7 bronze
def faixa(A):
    T=[(PELE,0),(PANO,1),(COURO,2),(MAD,3),(PEDRA,4),(BARRO,5),(ACO,6),(BRONZE,7),(PALHA,1),(OLHO,0)]
    K=np.array([t for t,_ in T]); W=np.array([1.,2.,1.,.6]); d=(((A[:,None,:4]-K[None])*W)**2).sum(2); i=d.argmin(1); r=np.array([f for _,f in T])[i]; r[d.min(1)>.09]=0; r[A[:,2]>.1]=0; return r
def acaba(nome,A,VT,gente=False):
    r=faixa(A)
    if gente: # escala de roupa; cabelo e palha ficam lisos
        palha=np.abs(A-np.array(PALHA)).sum(1)<.05; r=np.where(palha,0,np.where(r==2,12,np.where(r==1,13,r)))
    if nome.startswith(('coral','anemona','concha','rocha')): r=np.where((r==3)|(r==1),4,r)
    return np.where((r==3)&(VT>.5),11,r) # 11: madeira em pe, veio na vertical
SAIDA={}; BIN=bytearray(); TOT=[0]
def pesos(P,ossos,blend=.055):
    D=[]
    for n,pai,a,b,r in ossos:
        a=np.array(a,float);b=np.array(b,float);ab=b-a;L=max((ab*ab).sum(),1e-9);t=np.clip(((P-a)@ab)/L,0,1);D.append(np.linalg.norm(P-(a+t[:,None]*ab),axis=1)-r)
    D=np.array(D).T; dm=D.min(1,keepdims=True); W=np.clip(1-(D-dm)/blend,0,1)**2; ix=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,ix,1); w/=w.sum(1,keepdims=True); return ix,w
def exporta(m):
    parts=[]; todos=[(n,m.partes[n]) for n in m.ordem if m.partes[n]['ch'] or n!='corpo']
    if m.ao:
        PP=[c[0] for _,p in todos if not p['f'] for c in p['ch']]
        P=np.concatenate(PP) if PP else np.zeros((0,3)); bv=BVHTree.FromPolygons([tuple(p) for p in P],[tuple(range(i*3,i*3+3)) for i in range(len(P)//3)]) if len(P) else None
        dirs=[]; 
        for i in range(14):
            z=1-(i+.5)/14; a=i*2.399963; r=math.sqrt(1-z*z); dirs.append((r*math.cos(a),r*math.sin(a),z))
    pq={'nv':0}
    for n,p in todos:
        ex={}
        if p['ch']:
            P=np.concatenate([c[0] for c in p['ch']]);N=np.concatenate([c[1] for c in p['ch']]);VT=np.concatenate([np.full(len(c[0]),float(np.ptp(c[0][:,1])>1.25*max(np.ptp(c[0][:,0]),np.ptp(c[0][:,2])))) for c in p['ch']]);C=np.concatenate([c[2] for c in p['ch']]).copy();A=np.concatenate([c[3] for c in p['ch']])
        else: P=np.zeros((3,3));N=np.tile([0,1,0],(3,1)).astype(float);C=np.zeros((3,3));A=np.zeros((3,4));VT=np.zeros(3)
        if hasattr(m,'ossos'):
            J=np.zeros((len(P),4),int);WG=np.zeros((len(P),4)); o=0
            nomes=[b[0] for b in m.ossos]
            for c in p['ch']:
                n0=len(c[0]); fx=getattr(m,'fixo',{}).get(id(c))
                if isinstance(fx,str): J[o:o+n0,0]=nomes.index(fx); WG[o:o+n0,0]=1
                else:
                    sub=[i for i,b in enumerate(m.ossos) if (fx is None and not b[0].startswith('x_')) or (fx and b[0] in fx)]; a,b=pesos(c[0],[m.ossos[i] for i in sub],.018 if fx and any(n.startswith('dd') for n in fx) else .055); J[o:o+n0,:a.shape[1]]=np.array(sub)[a]; WG[o:o+n0,:a.shape[1]]=b
                o+=n0
        P=P-np.array(p['pv']); s=float(max(np.abs(P).max(),1e-3))
        key=np.concatenate([np.round(P/s*32767),np.round(N*60),np.round(np.sqrt(np.clip(C,0,1))*127),np.round(A*255),VT[:,None]]+([J,np.round(WG*32)] if hasattr(m,'ossos') else []),1).astype(np.int32)
        _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); P=P[ix];N=N[ix];C=C[ix];A=A[ix];VT=VT[ix]; nv=len(P); assert nv<65535,(m.nome,nv)
        if m.ao and bv and not p['f'] and p['ch']:
            W=P+np.array(p['pv'])
            for i in range(nv):
                if A[i,2]>.2: continue
                no=Vector(N[i]); 
                if no.length<.1: continue
                no.normalize(); t=no.orthogonal().normalized(); b=no.cross(t); o=Vector(W[i])+no*m.ao*.02; oc=0
                for dx,dy,dz in dirs:
                    h=bv.ray_cast(o,t*dx+b*dy+no*dz,m.ao)
                    if h[0] is not None: oc+=1-h[3]/m.ao*.7
                C[i]*=1-m.forca*min(1,oc/len(dirs)*1.35)
        off=len(BIN); q=np.zeros((nv,4),np.int16); q[:,:3]=np.round(P/s*32767); BIN.extend(q.tobytes())
        q=np.zeros((nv,4),np.int8); q[:,:3]=np.clip(np.round(N*127),-127,127); BIN.extend(q.tobytes())
        q=np.zeros((nv,4),np.uint8); q[:,:3]=np.round(np.sqrt(np.clip(C,0,1))*255); q[:,3]=255 if p['f'] else acaba(m.nome,A,VT,hasattr(m,'ossos')); BIN.extend(q.tobytes())
        BIN.extend(np.round(np.clip(A,0,1)*255).astype(np.uint8).tobytes())
        if hasattr(m,'ossos'):
            jx=J[ix]; BIN.extend(jx.astype(np.uint8).tobytes()); wq=np.round(WG[ix]*255).astype(int); wq[:,0]+=255-wq.sum(1); BIN.extend(np.clip(wq,0,255).astype(np.uint8).tobytes())
        BIN.extend(inv.astype(np.uint16).tobytes())
        while len(BIN)%4: BIN.append(0)
        d=dict(n=n,pv=[round(x,3) for x in p['pv']],nv=nv,ni=len(inv),o=off,s=round(s,5))
        if p['pai']: d['pai']=p['pai']
        if p['f']: d['f']=1
        parts.append(d); TOT[0]+=len(inv)//3
    SAIDA[m.nome]=dict(p=parts,**({'os':[[b[0],b[1],[round(float(x),4) for x in b[2]]] for b in m.ossos]} if hasattr(m,'ossos') else {}),**({'col':m.col} if m.col else {})); print(m.nome,sum(p['ni'] for p in parts)//3,flush=True)
