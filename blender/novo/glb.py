"""python3 glb.py: exporta cada .blend desta pasta para ../../modelos-glb/*.glb (malha, texturas, esqueleto e pesos)"""
import bpy,glob,os
A=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(A,'../../modelos-glb'); os.makedirs(D,exist_ok=True)
for f in sorted(glob.glob(A+'/*.blend')):
    bpy.ops.wm.open_mainfile(filepath=f); bpy.ops.object.select_all(action='DESELECT'); n=0
    for o in bpy.context.scene.objects:
        if o.type in('MESH','ARMATURE') and o.name.lower() not in('chao','plano','fundo','piso'): print(o.name,o.type,len(getattr(o.data,'polygons',[])))
    bpy.ops.export_scene.gltf(filepath=os.path.join(D,os.path.basename(f)[:-6]+'.glb'),export_format='GLB',export_image_format='WEBP',export_cameras=False,export_lights=False,export_animations=False); print('ok',f)
