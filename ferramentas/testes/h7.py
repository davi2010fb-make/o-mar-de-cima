# caminho da campanha andado de verdade, sem viagem nem teleporte entre os pontos
from camp import *
ANDA="""()=>{window.PJ=()=>{if(J.UI.aberta)J.UI.zera();J.P.hp=J.P.hpM;J.passoJogo(.0167);for(const k in J.I.p)J.I.p[k]=false};
window.anda=(x,z,tol=6,max=14000)=>{const P=J.P,I=J.I;J.P.rota={x,z};J.calculaRota&&J.calculaRota();let L=(J.ROTA&&(J.ROTA.L||J.ROTA.pts||J.ROTA))||[];window.RT=L;L=Array.isArray(L)?L.map(p=>Array.isArray(p)?{x:p[0],z:p[1]??p[2]}:p).filter(p=>p&&isFinite(p.x)):[];L=[...L,{x,z}];let k=0,n=0,par=0,T=[],ux=P.pos.x,uz=P.pos.z,des=0,lado=1,pior=0,quedas=0,y0=P.pos.y;
 while(n++<max){const fim=Math.hypot(x-P.pos.x,z-P.pos.z);if(fim<tol)break;while(k<L.length-1&&Math.hypot(L[k].x-P.pos.x,L[k].z-P.pos.z)<5)k++;const q=L[k],a=Math.atan2(q.x-P.pos.x,q.z-P.pos.z);J.cam.yaw=des>0?a+lado*1.1:a;J.cam.pitch=0;I.y=1;I.x=0;I.h.correr=true;if(des>0)des--;
  if(n%30===0){const d=Math.hypot(P.pos.x-ux,P.pos.z-uz);ux=P.pos.x;uz=P.pos.z;if(d<1.1){par++;if(par%2)I.p.pular=true;if(par%4===0){des=70;lado*=-1}if(par===14)T.push([Math.round(P.pos.x),Math.round(P.pos.z),+P.pos.y.toFixed(1),P.est,k,L.length]);pior=Math.max(pior,par);if(par>60)break}else par=Math.max(0,par-1)}
  if(P.est==='ar'&&P.pulos===1&&P.vel.y<1&&par)I.p.pular=true;if(P.est==='mar'){T.push(['mar']);break}
  PJ()}
 I.y=0;I.h={};return {chegou:Math.hypot(x-P.pos.x,z-P.pos.z)<tol,seg:Math.round(n/60),falta:Math.round(Math.hypot(x-P.pos.x,z-P.pos.z)),rota:L.length,pior,travou:T.slice(0,6)}}}"""
if __name__=='__main__':
  with abre(320,180,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); ev=g.evaluate; prep(g); ev("()=>{J.I.fonte='controle';J.P.etapa=1;J.G.semSalvar=1;J.VL.prox=1e9}"); ev(ANDA)
    ev("()=>{const P=J.POSTO}"); pt=ev("""(()=>{const p=id=>{const o=J.PORTAS.find(p=>p.id===id);return [o.x+Math.sin(o.ry)*2.5,o.z+Math.cos(o.ry)*2.5]};const n=q=>{const o=J.npcs.find(k=>k.n===q);return [o.x,o.z]};const an=i=>[J.ancObj[i].x,J.ancObj[i].z];
      return [['praia',[0,486]],['Baltazar',n('Baltazar')],['Caíque',n('Caíque')],['Lia',n('Lia')],['coluna',[30,330]],['Pulmão',p('pul')],['âncora coral',an(0)],['Caíque',n('Caíque')],['Tomé',n('Tomé')],['Vigília',p('vig')],['âncora navios',an(1)],['coluna meio',[140,50]],['âncora sal',an(2)],['Salina',p('salina')],['âncora sal',an(2)],['vila',n('Lia')],['Raízes',p('raizes')],['coluna',[30,330]],['platô',[0,120]],['Trono',[0,8]]]})()""")
    ev(f"J.poePlayer({pt[0][1][0]},J.H({pt[0][1][0]},{pt[0][1][1]}),{pt[0][1][1]},3.14)"); ev("J.P.etapa=3"); tot=0
    for n,(x,z) in pt[1:]:
        r=ev(f"anda({x},{z},{'16' if 'âncora' in n or n=='Trono' else '5'})"); tot+=r['seg']; print(n,r,flush=True)
        if not r['chegou']: ev(f"J.poePlayer({x},J.H({x},{z})+.1,{z},0)")
    print('total',tot,er)
