from jogom import *
# distância entre braço (osso com raio) e busto/quadril em cada movimento; negativa = atravessa
with abre(300,400,0) as g:
    E=g.evaluate; er=[]; g.on('pageerror',lambda e:er.append(str(e))); E(open('medemov.js').read()); E("prep()")
    E("""()=>{window.folga=()=>{const j=J.corpo().j,W=(n,p)=>new J.V3(...p).applyMatrix4(j[n].matrixWorld);J.corpo().raiz.updateMatrixWorld(true);const vol=[['tronco',[.06,.107,.066],.062],['tronco',[-.06,.107,.066],.062],['quadril',[.063,-.014,-.0655],.083],['quadril',[-.063,-.014,-.0655],.083]].map(([n,p,r])=>[W(n,p),r]);let o={b:9,q:9};
    for(const L of['E','D']){const pt=['br','an','mao'].map(n=>W(n+L,[0,0,0]));pt.push(W('mao'+L,[0,-.07,.01]));const ra=[.036,.04,.02];for(let s=0;s<3;s++)for(let i=s?0:4;i<=8;i++){const p=pt[s].clone().lerp(pt[s+1],i/8);vol.forEach(([c,r],k)=>{const d=p.distanceTo(c)-r-ra[s];const q=k<2?'b':'q';if(d<o[q])o[q]=d})}}return o}}""")
    for n,c in dict(parada="{}",andar="{y:.32}",correr="{y:1}",disparar="{y:1,correr:1}",defesa="{guarda:1}",curva="{y:.4,x:i%80<40?1:-1,correr:1}",golpes="{atacar:i%22==0?1:0}",golpeforte="{forte:i%60==0?1:0}",pulo="{y:.8,pular:i%60<8?1:0}",esquiva="{y:1,rolar:i%50==0?1:0}").items():
        r=E("()=>{ponha(4,424,3.1);J.P.pr=3;let b=9,q=9,nb=0,N=0;for(let i=0;i<300;i++){J.P.pr=3;pq(%s);if(i<20)continue;const f=folga();b=Math.min(b,f.b);q=Math.min(q,f.q);N++;if(f.b<-.01||f.q<-.01)nb++}return [b*100,q*100,100*nb/N].map(x=>+x.toFixed(1))}"%c); print(n,'busto cm',r[0],'quadril cm',r[1],'% quadros atravessando',r[2])
    print(er)
