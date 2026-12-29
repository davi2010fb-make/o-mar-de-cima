"""python3 faz.py <personagem> [res] [--so-ver]: esculpe, assa, salva .npz/.blend e renderiza a conferência"""
import os; SAIDA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'saida',''); AQUI=os.path.join(os.path.dirname(os.path.abspath(__file__)),''); os.makedirs(SAIDA,exist_ok=True)
import sys,pickle; from mostra import *; import importlib
nome=sys.argv[1]; res=int(sys.argv[2]) if len(sys.argv)>2 else 1024; ver=sys.argv[3].split(',') if len(sys.argv)>3 else ['frente','q34']
M=importlib.import_module(nome); P=M.tudo(); print(len(P),'peças',sum(len(p.f) for p in P),'faces',sum(len(p.t) if hasattr(p,'t') else 2*len(p.f) for p in P),'tri',flush=True); r=assa(P,res); monta_personagem(nome,r,P,M.OSSOS,getattr(M,'ESC',None)); from collections import Counter; C=Counter(); [C.update({p.nome:len(p.t)}) for p in P]; print(sum(C.values()),'tri',C.most_common(16),flush=True)
limpa(); fc,uv=quads_uv(r,P); m=material(nome,r['cor'],r['nor'],r['orm']); ob=objeto(nome,r['Vv'],fc,uv,m,ossos=M.OSSOS,J=r['J'],W=r['W'])
np.savez_compressed(SAIDA+f'{nome}.npz',v=r['v'],n=r['n'],uv=r['uv'],t=r['t'],J=r['J'][r['orig']],W=r['W'][r['orig']],cor=(r['cor']*255+.5).astype(np.uint8),nor=(r['nor']*255+.5).astype(np.uint8),orm=(r['orm']*255+.5).astype(np.uint8))
import json; json.dump([[a,b,[round(float(x),4) for x in c]] for a,b,c,d,e in M.OSSOS],open(SAIDA+f'{nome}_ossos.json','w'))
co=cena(1.8,860,16); A=dict(frente=((0,.92,0),3.7,0,4),lado=((0,.92,0),3.7,90,4),costas=((0,.92,0),3.7,180,4),q34=((0,.92,0),3.7,35,8),rosto=((0,1.63,0),1.25,-24,4),busto=((0,1.35,0),2.0,-25,5),mao=((.23,.95,0),1.1,60,5),botas=((0,.25,0),1.6,30,14),costasp=((0,1.35,0),2.1,155,8))
bpy.ops.wm.save_as_mainfile(filepath=AQUI+f'{nome}.blend',compress=True)
I=[]
for v in ver:
    if v=='arame': arame([ob]); I.append(foto(co,(0,.92,0),3.7,35,8,SAIDA+'x.jpg',70))
    else: a=A[v]; I.append(foto(co,a[0],a[1],a[2],a[3],SAIDA+'x.jpg',70))
cv2.imwrite(SAIDA+f'{nome}.jpg',np.hstack(I)); print('ok')
