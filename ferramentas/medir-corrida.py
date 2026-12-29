# mede e fotografa a corrida: python3 corr.py antes|mar [casos]
import sys,cv2,numpy as np,importlib
v=sys.argv[1]; m=importlib.import_module('jogop' if v=='antes' else 'jogom')
JSM="""()=>{window.md=()=>{const C=J.corpo(),b=C.j,P=J.P,y=P.yaw;C.raiz.updateMatrixWorld(true);const L=n=>{const e=b[n].matrixWorld.elements,dx=e[12]-P.pos.x,dz=e[14]-P.pos.z;return[dx*Math.cos(y)-dz*Math.sin(y),e[13]-P.pos.y,dx*Math.sin(y)+dz*Math.cos(y)]};
const an=(a,o,c)=>{const u=a.map((x,i)=>x-o[i]),w=c.map((x,i)=>x-o[i]),d=u[0]*w[0]+u[1]*w[1]+u[2]*w[2];return Math.acos(d/Math.hypot(...u)/Math.hypot(...w))*57.3};const o={};for(const k of['E','D']){const s=L('br'+k),e=L('an'+k),h=L('mao'+k),q=L('co'+k),j=L('ca'+k),p=L('pe'+k);o['cot'+k]=an(s,e,h);o['cotz'+k]=e[2]-s[2];o['cotx'+k]=Math.abs(e[0])-Math.abs(s[0]);o['maoh'+k]=h[1]-s[1];o['maoz'+k]=h[2]-s[2];o['joe'+k]=an(q,j,p);o['coxa'+k]=Math.atan2(j[2]-q[2],q[1]-j[1])*57.3;o['ap'+k]=J.mov().pe[k].chao?1:0;o['pe'+k]=p;}
const q=L('quadril'),n=L('pescoco'),h=L('cabeca');o.tr=Math.atan2(n[2]-q[2],n[1]-q[1])*57.3;o.trx=Math.atan2(n[0]-q[0],n[1]-q[1])*57.3;o.pel=q[1];o.cab=h;o.pes=q[2];const f=new J.V3(0,0,1).applyQuaternion(b.cabeca.getWorldQuaternion(J.camera.quaternion.clone()));o.cabp=Math.asin(f.y)*57.3;o.cq=b.quadril.rotation.y*57.3;return o};
window.vz=(s,d=2.9,h=.95)=>{const p=J.P.pos,a=J.P.yaw+s,c=J.camera;c.up.set(0,1,0);c.position.set(p.x+Math.sin(a)*d,p.y+h+.15,p.z+Math.cos(a)*d);c.lookAt(p.x,p.y+h-.1,p.z);c.fov=40;c.updateProjectionMatrix();c.updateMatrixWorld()}}"""
if __name__=='__main__':
  with m.abre(300,400,0) as g:
    E=g.evaluate; E(open('medemov.js').read()); E(JSM); E("prep()"); R=[]
    CS=[('corre',dict(y=1),0,-1.571),('dispara',dict(y=1,correr=1),0,-1.571),('dispara costas',dict(y=1,correr=1),0,3.1416),('corre frente',dict(y=1),0,0),('espada',dict(y=1),4,-1.571),('espada costas',dict(y=1),4,3.1416)]
    for nome,e,al,ang in CS:
        E("ponha(4,424,3.1)"); D=E("a=>{const r=[];for(let i=0;i<150;i++){J.P.alerta=a[1];pq(a[0]);if(i>70)r.push(md())}return r}",[e,al])
        A=lambda k:np.array([d[k] for d in D]); z=lambda k:f'{np.round(A(k).min(),2)}..{np.round(A(k).max(),2)}'
        voo=np.mean((A('apE')+A('apD'))==0)
        ti=[i for i in range(1,len(D)) if D[i-1]['apE']==1 and D[i]['apE']==0]; mid=[d for d in D if d['apE'] and abs(d['peE'][2])<.15]
        corpo=[np.degrees(np.arctan2(d['cab'][2]-d['peE'][2],d['cab'][1]-d['peE'][1])) for d in mid if abs(d['peE'][2])<.06]
        print(f"{v} {nome}: tronco {A('tr').mean():.1f} | tornozelo-cabeça {np.mean(corpo) if corpo else 0:.1f} | cot E {z('cotE')} D {z('cotD')} | cot atrás {z('cotzE')} | cot lado {z('cotxE')} {z('cotxD')} | mão alt {z('maohE')} | mão z {z('maozE')} | joelho na saída {np.mean([D[i-1]['joeE'] for i in ti]) if ti else 0:.0f} min {A('joeE').min():.0f} | coxa {z('coxaE')} | voo {voo:.2f} | quadril {np.ptp(A('pel'))*100:.1f}cm cab {np.ptp(np.array([d['cab'][1] for d in D]))*100:.1f}cm pitch {z('cabp')}")
        i=np.argmax(A('maozE')); j=np.argmin(A('maozE')); print('    cotovelo: braço à frente',round(D[i]['cotE']),'atrás',round(D[j]['cotE']))
        fs=[]
        for k in range(8):
            E("a=>{for(let i=0;i<a[1];i++){J.P.alerta=a[2];pq(a[0])}}",[e,5 if 'disp' not in nome else 4,al]); E(f"vz({ang})"); m.foto(g,'c_'+v); fs.append(cv2.imread(f'c_{v}.jpg'))
        cv2.putText(fs[0],v+' '+nome,(8,24),0,.6,(255,255,255),2); R.append(np.hstack(fs))
    cv2.imwrite(f'co1_{v}.jpg',np.vstack(R[:3])); cv2.imwrite(f'co2_{v}.jpg',np.vstack(R[3:]))
