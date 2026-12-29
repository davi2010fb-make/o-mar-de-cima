# Pedidos de Texturas (rodada 1)

## 1. Colunas de água que sobe: trocar o material (src/80-lugares.js)
Os sombreadores novos já estão em `src/20-mundo.js` (`CORR_V`, `CORR_F`). Falta só usar no `mCol`.

**Texto antigo:** a linha inteira que começa com `const mCol = new THREE.ShaderMaterial({` (uma só, termina em `});`).

**Texto novo:**
```js
const mCol = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uTime: U.uTime, uNoise: U.uNoise, uZen: CEU.uZen, uFogC: U.uFogC }, vertexShader: CORR_V, fragmentShader: CORR_F });
```
Já inclui o esmaecer com a distância que o agente de Gráficos pediu (item 1 dele).
Mesma malha, mesmos uniformes, mesma quantidade de chamadas. Sem isso o jogo funciona, mas as cachoeiras seguem como faixa azul.
