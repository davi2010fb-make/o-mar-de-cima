"""Ossos próprios para o que balança na Iúna (bolsas, dente e brincos), sem assar tudo de novo:
acha cada peça pela conectividade da malha em iuna.npz e troca o osso dela."""
import numpy as np,json,os
from scipy import sparse
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'saida',''); z=dict(np.load(S+'iuna_base.npz')); O=json.load(open(S+'iuna_ossos_base.json')); nm=[o[0] for o in O]
v,t=z['v'],z['t']; _,w=np.unique(np.round(v*1e5).astype(np.int64),axis=0,return_inverse=True); w=w.reshape(-1); q=w[t]; n=w.max()+1
k,l=sparse.csgraph.connected_components(sparse.coo_matrix((np.ones(len(q)*2),(np.r_[q[:,0],q[:,1]],np.r_[q[:,1],q[:,2]])),(n,n)),False); L=l[w]; J,W=z['J'].copy(),z['W'].copy()
qi,ti,ci=nm.index('quadril'),nm.index('tronco'),nm.index('cabeca'); I=[(c,np.where(L==c)[0]) for c in range(k)]; C=[(i,v[i].mean(0),v[i].max(0)-v[i].min(0),J[i[0],0] if W[i[0],0]>.99 else -1) for c,i in I if len(i)>8]
novos=[]
def liga(nome,pai,sel,piv):
    ix=np.concatenate(sel); O.append([nome,pai,[round(float(x),4) for x in piv]]); J[ix]=0; W[ix]=0; J[ix,0]=len(O)-1; W[ix,0]=1; novos.append((nome,len(sel),len(ix),O[-1][2]))
import math
for b,(a,y) in enumerate(((62,.985),(-58,.99),(140,.99))):
    d=np.array([math.sin(math.radians(a)),0,math.cos(math.radians(a))]); sel=[(i,c,s) for i,c,s,j in C if j==qi and s.max()<.105 and abs(c[1]-y)<.05 and (c*[1,0,1])@d>.10 and np.linalg.norm((c*[1,0,1])-((c*[1,0,1])@d)*d)<.03]
    if sel: p=np.concatenate([v[i] for i,_,_ in sel]); liga('x_bo%d'%(b+1),'quadril',[i for i,_,_ in sel],[p[:,0].mean()-d[0]*.02,p[:,1].max(),p[:,2].mean()-d[2]*.02])
sel=[i for i,c,s,j in C if j==ti and abs(c[0])<.02 and 1.28<c[1]<1.36 and c[2]>.08 and s.max()<.06 and s[0]<.03]
if sel: p=np.concatenate([v[i] for i in sel]); liga('x_dente','tronco',sel,[p[:,0].mean(),p[:,1].max(),p[:,2].mean()])
for s_,nmb in((1,'x_brE'),(-1,'x_brD')):
    sel=[i for i,c,s,j in C if j==ci and s_*c[0]>.08 and s.max()<.035 and 1.5<c[1]<1.63]
    if sel: p=np.concatenate([v[i] for i in sel]); liga(nmb,'cabeca',sel,[p[:,0].mean(),p[:,1].max(),p[:,2].mean()])
print(novos); z['J']=J; z['W']=W; np.savez_compressed(S+'iuna.npz',**z); json.dump(O,open(S+'iuna_ossos.json','w'))
