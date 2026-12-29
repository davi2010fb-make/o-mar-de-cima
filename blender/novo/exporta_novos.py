"""Põe os modelos novos no pacote do jogo (modelos.json/b64) e gera as texturas em WebP.
Ordem: python3 g1.py && python3 novo/exporta_novos.py && node niveis.mjs .. <node_modules>"""
import os; SAIDA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'saida',''); AQUI=os.path.join(os.path.dirname(os.path.abspath(__file__)),''); os.makedirs(SAIDA,exist_ok=True)
import json,base64,pickle,sys,os,io; import numpy as np; from PIL import Image
aqui=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,aqui); S=SAIDA+''; D=aqui+'/../../'
import cenario; sys.modules['__main__'].Obra=cenario.Obra; import iuna,baltazar
J=json.load(open(D+'modelos.json')); B=bytearray(base64.b64decode(open(D+'modelos.b64').read())); sq=lambda c:np.round(np.sqrt(np.clip(c,0,1))*255)
def parte(n,P,N,C,uv,F,tex,pv=(0,0,0),pai=None,folha=False,JJ=None,WW=None,us=8192.):
    P=P-np.array(pv); s=float(np.abs(P).max()); key=np.c_[np.round(P/s*32767),np.round(N*100),np.round(uv*us),sq(C)] if JJ is None else None
    if key is not None: _,ix,inv=np.unique(key.astype(np.int64),axis=0,return_index=True,return_inverse=True); o=np.argsort(ix); r=np.empty_like(o); r[o]=np.arange(len(o)); ix=ix[o]; F=r[inv.reshape(-1)][F]; P,N,C,uv=P[ix],N[ix],C[ix],uv[ix]
    nv=len(P); assert nv<65535,(n,nv); off=len(B); q=np.zeros((nv,4),np.int16); q[:,:3]=np.round(P/s*32767); B.extend(q.tobytes()); q=np.zeros((nv,4),np.int8); q[:,:3]=np.round(N/np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]*127); B.extend(q.tobytes()); q=np.full((nv,4),255,np.uint8); q[:,:3]=sq(C); B.extend(q.tobytes()); q=np.zeros((nv,4),np.uint8); q[:,0]=200; B.extend(q.tobytes())
    if JJ is not None: B.extend(JJ.astype(np.uint8).tobytes()); w=np.round(WW*255).astype(int); w[:,0]+=255-w.sum(1); B.extend(np.clip(w,0,255).astype(np.uint8).tobytes())
    B.extend(np.clip(np.round(uv*us),-32768,32767).astype(np.int16).tobytes()); B.extend(F.astype(np.uint16).tobytes())
    while len(B)%4: B.append(0)
    d=dict(n=n,pv=[round(float(x),4) for x in pv],nv=nv,ni=int(F.size),o=off,s=round(s,6),t=tex,us=us)
    if pai: d['pai']=pai
    if folha: d['f']=1
    return d
def webp(a,nome,q,lado=None,alfa=False):
    im=Image.fromarray(a); 
    if lado: im=im.resize((lado,lado),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,exact=alfa,alpha_quality=92); os.makedirs(D+'texturas',exist_ok=True); open(D+f'texturas/{nome}.webp','wb').write(b.getvalue()); print(nome,len(b.getvalue())//1024,'KB')
for nm,M in (('iuna',iuna),('baltazar',baltazar)):
    z=np.load(S+nm+'.npz'); os_=json.load(open(S+nm+'_ossos.json')); J[nm]=dict(p=[parte('corpo',z['v'],z['n'],np.ones((len(z['v']),3)),z['uv'],z['t'],nm,JJ=z['J'],WW=z['W'],us=32767.)],os=os_); webp(z['cor'],nm+'_c',86); webp(z['nor'],nm+'_n',82); webp(z['orm'],nm+'_o',78,1024); print(nm,len(z['t']),'tri')
z=np.load(S+'atlas.npz'); webp(z['cor'],'cena_c',86,alfa=True); webp(z['nor'],'cena_n',84); webp(z['orm'],'cena_o',78,1024)
for nm in cenario.TODOS:
    o=pickle.load(open(S+nm+'.pkl','rb')); ps=[]
    for n in o.ordem:
        q=o.partes[n]
        if not q['P']: continue
        P,N,UV,C,Fc=cenario.junta_parte(q); T=np.array([t for f in Fc for t in ((f[0],f[1],f[2]),(f[0],f[2],f[3])) if len(set(t))==3]); ps.append(parte(n,P,N,C,UV,T,'cena',q['pv'],q['pai'],q['folha'],us=2048.*4 if np.abs(UV).max()<4 else 2048.)); print(nm,n,len(T),'tri',ps[-1]['nv'],'vert')
    J[nm]=dict(p=ps,**({'col':o.col} if o.col else {}))
# compacta: joga fora a geometria dos modelos antigos que foram substituídos
C=bytearray()
for m in J.values():
    for p in m['p']: t=p['nv']*(20+(8 if 'os' in m else 0)+(4 if 't' in p else 0))+p['ni']*2; o=p['o']; p['o']=len(C); C.extend(B[o:o+t]); C.extend(b'\0'*(-len(C)%4))
B=C
json.dump(J,open(D+'modelos.json','w'),separators=(',',':')); open(D+'modelos.b64','w').write(base64.b64encode(bytes(B)).decode())
