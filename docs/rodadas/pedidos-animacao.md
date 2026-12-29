# Pedidos do agente de animação

## 1. Baiacu: aviso de explosão mais legível e reação ao golpe (`src/70-inimigos.js`, `anima`)
O Baiacu não é humanoide, então a pose dele fica neste arquivo, que não é meu.

Texto antigo:

    if (u === 'prep') this.mat.emissive.setRGB(t / T0 * .9, t / T0 * .15, 0); const w =

Texto novo:

    if (u === 'prep') { const pu = Math.sin(t * t * 34) > 0 ? 1 : .35; this.mat.emissive.setRGB((.25 + t / T0 * .8) * pu, t / T0 * .12 * pu, 0); } else if (u === 'dor') { const f = Math.exp(-t * 6), ip = this.imp; esc *= 1 - .24 * f * Math.cos(t * 26); if (ip) this.nada += f * 1.1 * (ip.k === 'b' ? -1 : 1); rx -= .5 * f; } const w =

Efeito: pisca cada vez mais rápido antes de explodir; ao levar golpe, amassa, gira e volta. `this.imp` já é preenchido por `impacto()` em `60-heroina.js`.

## 2. API de teste (`src/teste-api.txt`)
Já acrescentei na minha branch `expressa,moveBoca,gesto,GESTOS,FACES,GENTE,M,medusas` ao fim da lista (o BRIEF permite). Se der conflito, some as duas listas.
