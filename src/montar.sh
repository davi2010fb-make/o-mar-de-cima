#!/bin/bash
cd "$(dirname "$0")"; { cat 00-pagina.html; echo '<script type="application/json" id="mj">'; cat ../modelos.json; echo '</script><script type="text/plain" id="mb">'; cat ../modelos.b64; echo; echo '</script>'; echo '<script type="module">'
echo 'const falha=e=>{const m=document.getElementById("cmsg");if(m)m.textContent="Não consegui abrir o jogo neste aparelho: "+(e&&e.message||e);console.error(e)};let THREE;try{THREE=await import("https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js")}catch(e){falha("a biblioteca 3D não carregou. Verifique a internet.");throw e}
const PARAM_Q=window.FORCA_Q??null;'
for f in 10-nucleo 20-mundo 30-ceu 40-efeitos 50-controles 60-heroina 70-inimigos 80-lugares 90-jogo; do echo "// ---------- $f ----------"; cat $f.js; done
echo 'try{await inicia()}catch(e){falha(e)}'; echo 'if(window.TESTE)window.J={P,G,T,I,U,Q,UI,cam,camera,scene,renderer,inimigos,ancObj,lampObj,H,V3,passoJogo,renderTudo,canvas,atualizaVeg,comeca,leEntrada,novoInimigo,biomaEm,apoio,nrm,hyp,tiros,ILHAS,argolas,baleias,roteiro,pulaCena,viraGravidade,cenaMare,cenaFinal,get mare(){return mare},npcs,memObj,perObj,G_FIM,GOLPES,CORRENTES,MAR,ondas,inverteArena,setQ:i=>{qi=i;mudaQ()},ataca,corpo:()=>corpo,falaBaltazar,FT};</script></body></html>'; } > ../index.html

