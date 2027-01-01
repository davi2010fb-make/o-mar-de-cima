# mede cada efeito: pico, energia e onde está o som, e se a mistura estoura
from playwright.sync_api import sync_playwright
from camp import *
import json
MED="""async()=>{const B=new Float32Array(8192),esp=ms=>new Promise(r=>setTimeout(r,ms));let pk=0,en=0,n=0;for(let i=0;i<160;i++){J.passoJogo(.033);AN.getFloatTimeDomainData(B);let m=0,e=0;for(const v of B){m=Math.max(m,Math.abs(v));e+=v*v}pk=Math.max(pk,m);en+=Math.sqrt(e/8192);n++;await esp(33)}return ['parada',pk.toFixed(2),(en/n).toFixed(4)]}"""
with abre(480,270,0) as g:
    er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); ev=g.evaluate
    g.add_init_script("""(()=>{const AC=window.AudioContext,O=AudioNode.prototype.connect;window.AN=null;AudioNode.prototype.connect=function(d,...a){if(d instanceof AudioDestinationNode&&!window.AN){window.AN=this.context.createAnalyser();AN.fftSize=8192;AN.smoothingTimeConstant=0;O.call(this,AN);}return O.call(this,d,...a)}})()"""); g.reload(); g.wait_for_function('window.PRONTO',timeout=120000)
    prep(g); ev("()=>{J.Som.on();document.dispatchEvent(new Event('pointerdown'))}"); g.wait_for_timeout(800); print('ctx',ev("[!!window.AN,AN&&AN.context.state,AN&&AN.context.sampleRate]"))
    print(ev("""async()=>{const R={},S=J.Som,B=new Float32Array(8192),F=new Float32Array(4096),esp=ms=>new Promise(r=>setTimeout(r,ms));const mede=async(n,f,ms=500)=>{await esp(250);f();let pk=0,en=0,k=0,cen=0,cw=0;const t0=performance.now();while(performance.now()-t0<ms){AN.getFloatTimeDomainData(B);let m=0,e=0;for(const v of B){m=Math.max(m,Math.abs(v));e+=v*v}pk=Math.max(pk,m);en=Math.max(en,Math.sqrt(e/B.length));AN.getFloatFrequencyData(F);for(let i=2;i<4096;i++){const a=10**(F[i]/20);cen+=a*i*AN.context.sampleRate/8192;cw+=a}await esp(40)}R[n]=[+pk.toFixed(2),+en.toFixed(3),Math.round(cen/cw)]};
await mede('silencio',()=>{});for(let i=0;i<4;i++)await mede('resolve'+i,()=>S.resolve(),900);const ac=J.G.chefe;for(const t of ['capitao','moreia','bufo','lume','casco','cordame','mare','galo','rei','sombrio']){J.G.chefe={n:'x',L:[{t,vivo:1,pos:J.P.pos.clone(),c:{chefe:1}}]};await mede('rugido '+t,()=>S.rugido(),1100)}J.G.chefe=ac;await mede('tudo',()=>{S.rugido();S.acerto(1);S.boom();S.resolve();S.metal()},1200);return R}"""))
    
    for id in ('q_mob','vig','q_som'):
        entra(g,id); print(id,ev("()=>{for(let i=0;i<40;i++)J.passoJogo(.016);J.I.fonte='controle';J.I.y=.8;for(let i=0;i<90;i++)J.passoJogo(.016);J.I.y=0;return [J.Som.conta.piso,J.Som.conta.lugar]}"))
        print(ev(MED)); ev("async()=>{const t=setInterval(()=>J.passoJogo(.016),16);J.saiDe();await new Promise(r=>setTimeout(r,2300));clearInterval(t)}")
    ev("()=>{J.P.etapa=1;J.fm().feira=1;const t=J.F('tona');t.on=t.barco=t.viu=1;J.P.est='mar';J.P.pos.set(0,J.MAR+41.9,100);J.P.ar=100;J.emerge()}")
    for i in range(20): g.wait_for_timeout(120); ev("go(3)")
    for n,x,y,z in (('porto',18,.45,284),('ilhota',-330,.9,211),('vovo',-306,1.9,-198)):
        ev(f"()=>{{J.G.horaFixa=18;J.T.hora=18;J.VV.y=-.5;J.VV.t=0;J.poePlayer({x},{y},{z},0);go(6);J.I.y=.7;for(let i=0;i<36;i++)J.passoJogo(.016);J.I.y=0}}"); print(n,ev("[J.Som.conta.piso,J.Som.conta.lugar,J.P.est]"))
    print(er)
