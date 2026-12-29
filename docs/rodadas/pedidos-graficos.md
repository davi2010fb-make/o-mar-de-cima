# Pedidos do agente de Gráficos

## 1. Correntes de água somem na névoa com a distância (opcional) — `src/80-lugares.js`, `const mCol`
Agora elas são desenhadas por cima do teto do mar e aparecem até a superfície, como marco da missão. De longe, ficariam melhores com um pouco de névoa.

Texto antigo (vertexShader): `varying vec2 u;varying float f;void main(){u=uv;`
Texto novo: `varying vec2 u;varying float f,vD;void main(){u=uv;`

Texto antigo (vertexShader): `vec4 v=modelViewMatrix*vec4(p,1.);f=abs(`
Texto novo: `vec4 v=modelViewMatrix*vec4(p,1.);vD=length(v.xyz);f=abs(`

Texto antigo (fragmentShader): `varying vec2 u;varying float f;uniform float uTime;`
Texto novo: `varying vec2 u;varying float f,vD;uniform float uTime;`

Texto antigo (fragmentShader): `*mix(1.,.55,f));}`
Texto novo: `*mix(1.,.55,f)*mix(1.,.45,smoothstep(120.,420.,vD)));}`

(Não testado: é arquivo de outro agente.)
