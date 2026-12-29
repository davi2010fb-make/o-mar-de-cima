"""Leva o modelo para o Blender (UV, texturas, esqueleto), salva .blend e renderiza as vistas de conferência."""
from esculpe import *
import math
from mathutils import Matrix, Vector
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def imagem(nome,a,srgb=False):
    h,w=a.shape[:2]; im=bpy.data.images.new(nome,w,h,alpha=a.shape[2]==4); im.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; b=np.ones((h,w,4),F); b[...,:a.shape[2]]=a; im.pixels.foreach_set(b.ravel()); im.pack(); return im
def material(nome,cor,nor,orm,alfa=False,tinta=False):
    m=bpy.data.materials.new(nome); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; bs=n['Principled BSDF']; T=lambda a,s,x:(lambda t:(setattr(t,'image',imagem(nome+x,a,s)),t)[1])(n.new('ShaderNodeTexImage')); c=T(cor,True,'_cor'); r=T(orm,False,'_orm'); q=nor.copy(); xy=q[...,:2]*2-1; em=q[...,2:3].copy(); q[...,2]=np.sqrt(np.clip(1-(xy**2).sum(-1),.01,1))*.5+.5; nn=T(q,False,'_nor'); e=T(np.repeat(em,3,2),False,'_emi')
    sp=n.new('ShaderNodeSeparateColor'); l.new(r.outputs[0],sp.inputs[0]); mu=n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.55; l.new(c.outputs[0],mu.inputs[6]); l.new(sp.outputs[0],mu.inputs[7]); s=mu.outputs[2]
    if tinta: at=n.new('ShaderNodeVertexColor'); at.layer_name='tinta'; m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; l.new(s,m2.inputs[6]); l.new(at.outputs[0],m2.inputs[7]); s=m2.outputs[2]
    l.new(s,bs.inputs['Base Color']); l.new(sp.outputs[1],bs.inputs['Roughness']); l.new(sp.outputs[2],bs.inputs['Metallic']); nm=n.new('ShaderNodeNormalMap'); l.new(nn.outputs[0],nm.inputs[1]); l.new(nm.outputs[0],bs.inputs['Normal']); l.new(c.outputs[0],bs.inputs['Emission Color']); ml=n.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=4; l.new(e.outputs[0],ml.inputs[0]); l.new(ml.outputs[0],bs.inputs['Emission Strength'])
    if alfa: l.new(c.outputs[1],bs.inputs['Alpha'])
    return m
def objeto(nome,v,fc,uvl,mat,nor=None,ossos=None,J=None,W=None,tinta=None,pai=None):
    # y para cima -> z para cima
    me=bpy.data.meshes.new(nome); vb=np.c_[v[:,0],-v[:,2],v[:,1]]; me.from_pydata(vb.tolist(),[],[tuple(map(int,f)) for f in fc]); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.asarray(uvl,F).ravel()); 
    if tinta is not None: a=me.color_attributes.new(name='tinta',type='FLOAT_COLOR',domain='POINT'); a.data.foreach_set('color',np.c_[tinta,np.ones(len(tinta))].astype(F).ravel())
    if nor is not None: me.normals_split_custom_set_from_vertices(np.c_[nor[:,0],-nor[:,2],nor[:,1]].tolist())
    else: [setattr(p,'use_smooth',True) for p in me.polygons]
    me.materials.append(mat); ob=bpy.data.objects.new(nome,me); bpy.context.collection.objects.link(ob)
    if ossos:
        ar=bpy.data.armatures.new(nome+'_esq'); ao=bpy.data.objects.new(nome+'_esqueleto',ar); bpy.context.collection.objects.link(ao); bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
        for n,p,a,b,r in ossos:
            e=ar.edit_bones.new(n); e.head=(a[0],-a[2],a[1]); e.tail=(b[0],-b[2],b[1]); 
            if p: e.parent=ar.edit_bones[p]
        bpy.ops.object.mode_set(mode='OBJECT'); g=[ob.vertex_groups.new(name=o[0]) for o in ossos]
        for i in range(len(v)):
            for k in range(4):
                if W[i,k]>0: g[J[i,k]].add([i],float(W[i,k]),'REPLACE')
        ob.parent=ao; ob.modifiers.new('esq','ARMATURE').object=ao; ao.hide_render=True
    return ob
def cena(alt=1.8,res=700,amostras=20):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=amostras; s.cycles.use_denoising=True; s.render.resolution_x=res; s.render.resolution_y=res; s.render.threads_mode='AUTO'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.16,.19,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9
    for nome,p,e,c,t in(('sol',(2.6,-3.4,4.2),420,(1,.93,.82),1.6),('contra',(-2.8,2.6,3.2),300,(.55,.85,1),1.4),('frente',(-2.4,-3,1.2),90,(.8,.9,1),2.5)): l=bpy.data.lights.new(nome,'AREA'); l.energy=e*(alt/1.8)**2; l.color=c; l.size=t*alt/1.8; o=bpy.data.objects.new(nome,l); o.location=Vector(p)*alt/1.8; o.rotation_euler=(Vector((0,0,alt*.5))-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o)
    me=bpy.data.meshes.new('chao'); g=alt*8; me.from_pydata([(-g,-g,0),(g,-g,0),(g,g,0),(-g,g,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('chao'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.13,.18,.19,1); me.materials.append(m); o=bpy.data.objects.new('chao',me); bpy.context.collection.objects.link(o)
    cm=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cm); bpy.context.collection.objects.link(co); s.camera=co; return co
def foto(co,alvo,dist,ang,elev,arq,lente=70):
    a=math.radians(ang); e=math.radians(elev); t=Vector((alvo[0],-alvo[2],alvo[1])); co.location=t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist; co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler(); co.data.lens=lente; bpy.context.scene.render.filepath=arq; bpy.context.scene.render.image_settings.file_format='JPEG'; bpy.ops.render.render(write_still=True); return cv2.imread(arq if arq.endswith('.jpg') else arq+'.jpg')
def arame(obs): # sobrepõe as arestas da malha
    for ob in obs:
        m=bpy.data.materials.new('arame'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; w=n.new('ShaderNodeWireframe'); w.use_pixel_size=True; w.inputs[0].default_value=.7; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.62,.66,.66,1); mx.inputs[7].default_value=(.02,.12,.14,1); l.new(w.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],n['Principled BSDF'].inputs[0]); n['Principled BSDF'].inputs['Roughness'].default_value=.8; ob.data.materials.clear(); ob.data.materials.append(m)
def monta_personagem(nome,r,pecas,ossos,esc=None):
    J=np.zeros((len(r['Vv']),4),int); W=np.zeros((len(r['Vv']),4)); o=0
    for p in pecas:
        n=len(p.v)
        if isinstance(p.osso,str): J[o:o+n,0]=[x[0] for x in ossos].index(p.osso); W[o:o+n,0]=1
        else: j,w=pesos(p.v,p.f,ossos,p.osso,getattr(p,'liso',14),zona=getattr(p,'zona',None)); J[o:o+n]=j; W[o:o+n]=w
        o+=n
    r['J']=J; r['W']=W
    if esc: # aumenta a cabeça e tudo que está preso nela, depois de assar
        k,y0,dy=esc; pr=np.concatenate([np.full(len(p.v),1. if isinstance(p.osso,str) and (p.osso=='cabeca' or p.osso.startswith('x_o') or p.osso=='x_pal') else 2. if not isinstance(p.osso,str) and 'cabeca' in p.osso else 0.) for p in pecas]); 
        def g(v,w): t=(np.where(w==1,1,np.where(w==2,np.clip((v[:,1]-y0+.02)/.05,0,1)*(v[:,1]>1.3),0)))[:,None]; q=(v-V(0,y0,0))*k+V(0,y0+dy,0); return (v*(1-t)+q*t).astype(F)
        r['Vv']=g(r['Vv'],pr); r['v']=r['Vv'][r['orig']]; nv=[]
        for i,(n,p,a,b,rr) in enumerate(ossos):
            if n in('x_oE','x_oD','x_pal','x_ca1'): a=tuple(map(float,g(np.array([a],F),np.ones(1))[0]))
            nv.append((n,p,a,b,rr))
        ossos[:]=nv
    return r
def quads_uv(r,pecas): # refaz os quads com UV por canto (a UV vem triangulada)
    ch={}; 
    for t in r['t']: 
        for i in t: ch.setdefault(tuple(sorted(int(r['orig'][k]) for k in t)),t)
    fc=[];uv=[];o=0
    for p in pecas:
        for f in p.f:
            g=[x+o for x in f]; T=[(g[0],g[1],g[2]),(g[0],g[2],g[3])] if len(g)==4 else [tuple(g)]; m=[ch.get(tuple(sorted(x))) for x in T]; 
            if len(T)==2 and m[0] is not None and m[1] is not None:
                a={int(r['orig'][k]):k for k in m[0]}; b={int(r['orig'][k]):k for k in m[1]}
                if a[g[0]]==b[g[0]] and a[g[2]]==b[g[2]]: fc.append(g); uv+=[r['uv'][a[g[0]]],r['uv'][a[g[1]]],r['uv'][a[g[2]]],r['uv'][b[g[3]]]]; continue
            for x,q in zip(T,m):
                if q is None: continue
                a={int(r['orig'][k]):k for k in q}; fc.append(list(x)); uv+=[r['uv'][a[y]] for y in x]
        o+=len(p.v)
    return fc,np.array(uv)
