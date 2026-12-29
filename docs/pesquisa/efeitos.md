# Efeitos, "game feel" e câmera — pesquisa para O Mar de Cima

Pesquisa de 28/12/2026. **[fonte]** = número lido numa página; **[código]** = lido no jogo; **[est.]** = estimativa minha, para ajustar jogando.
Nada foi testado em jogo: os problemas apontados vêm da leitura do código.

## 1. Fontes

| # | Fonte | O que deu para aproveitar |
|---|---|---|
| F1 | [Wikidocs: tremor = acumulado ao quadrado](https://wikidocs.net/461602) | trauma 0–1, intensidade = trauma², exemplo com máx. 10° (jogo 2D), queda 0,5/s, evento de 0,5 (o autor diz ser arbitrário) |
| F2 | [SmashWiki: Hitlag](https://ssbwiki.com/Hitlag) | golpe de 15% de dano congela 8 quadros (Melee), 10 (Brawl/Sm4sh), 15 (Ultimate); tetos de 20–30 quadros |
| F3 | [Xbox Accessibility Guideline 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) (página arquivada) | tremor, balanço e desfoque desligáveis; FOV ajustável; câmera automática desligável; sensibilidade por eixo |
| F4 | [50 erros de câmera, anotações da palestra de J. Nesky](https://matellion.blogspot.com/2016/08/50-common-game-camera-mistakes-and-how.html) (a página traz 16) | guardar câmera em yaw/pitch/distância; sensores laterais ("bigodes"); a intenção do jogador vence o desvio automático; esfera de colisão; subir em morros em vez de tratá-los como parede; folga entre plano próximo e avatar; distância e FOV derivados do pitch |
| F5 | [Game Developer: problemas de câmera em 3ª pessoa](https://gamedeveloper.com/design/third-person-camera-view-in-games---a-record-of-the-most-common-problems-in-modern-games-solutions-taken-from-new-and-retro-games) | centralizar o ombro em corrida/luta; pontilhado em obstáculos; bigodes; câmera estabilizada com atraso e limiar de altura contra enjoo |
| F6 | [PowerVR: partículas](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/optimal-particle-rendering-on-powervr.html) | o custo no celular é a sobreposição de pixels transparentes: menos partículas, menores na tela, geometria justa |
| F7 | [Unreal: seis ingredientes de câmera dinâmica](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera) | ideias (distância/FOV por pitch, modo de combate, jogador sobrepõe o automático); sem números no texto |
| F8 | [GDC: Juicing Your Cameras With Math (Eiserloh)](https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing) e [vídeo de Nesky](https://gamedeveloper.com/design/video-50-common-game-camera-mistakes----and-how-to-fix-them) | referências originais; **não assisti** — F1 e F4 são fontes secundárias |

**Lacuna:** para poeira, respingos, rastro e vento não li nenhuma fonte com números. Tudo nesses temas é [est.] ou [código].

## 2. O que foi aprendido

- Tremor: acumular "trauma" (soma, limitada a 1), mostrar trauma², decair linearmente, usar rotação com ruído (F1; a preferência por rotação em 3D é [est.]).
- Hit stop de referência: 133–250 ms para um golpe médio-forte num jogo de luta a 60 qps (F2). Num jogo de ação com vários inimigos, usar menos [est.].
- Conforto: tudo que mexe a imagem precisa de controle do jogador (F3).
- Câmera: atraso vertical com limiar, colisão que antecipa, automático que nunca briga com o polegar (F4, F5).
- Celular: o que pesa é área transparente sobreposta, mais que a contagem (F6).

## 3. Aplicar — Parte 1: protagonista e câmera (em ordem)

### 1.1 Tremor para de funcionar no hit stop — `60-heroina.js/atualizaCam`, `40-efeitos.js/tremor, atualizaFX`
[código] O tremor usa `U.uTime`, que é tempo de jogo (×0,05 no hit stop), e `tr.v` decai em `atualizaFX(w)`, idem. No impacto a câmera quase congela torta. Também: `tr.v = max(...)`, amplitude máx. 0,06 rad; um golpe leve (.17) dá ~0,1°, invisível.
Fazer: relógio e decaimento com `dt` real (dentro de `atualizaCam`); `tr.v = min(1, tr.v + add)`; queda 1,8/s [est.]; máximos: pitch 1,6°, yaw 1,2°, roll 2,5°; ruído suave (ou soma de 2 senos incomensuráveis) a 8–12 Hz; adicionar: leve .35, 3º golpe .45, pesado .55, finalizador .75, dano .45, dano forte .70, queda forte .45, meteoro .8 [est.].

### 1.2 Distância salta ao aterrissar — `atualizaCam`
[código] `cam.d` encurta com lerp 24/s e alonga com damp 4. A mesma regra vale para mudança de modo: todo pouso (5,6 → ~4,6 m) e fim de chefe (7,2) fecham num tranco.
Fazer: `cam.dd = damp(cam.dd, ddAlvo, 3, dt)` (finalizador: 10); só a colisão usa o caminho rápido: `dl = min(cam.dd, liv)` [est.].

### 1.3 Rastro da arma some no impacto — `40-efeitos.js/rastro.passo`
[código] Guarda 8 quadros: a 60 qps = 133 ms, a 30 qps = 267 ms; no hit stop entram pontos repetidos e o arco encolhe justo no acerto.
Fazer: guardar tempo de jogo por amostra, vida 0,11 s (pesado 0,16 s); não inserir se a ponta andou < 3 cm; máx. 12 amostras [est.].

### 1.4 Colisão — `atualizaCam`, `20-mundo.js/raio`
[código] Um raio só, partindo do ombro deslocado (que pode já estar dentro da parede); `rz.visible` corta o corpo de uma vez em `cam.d` .75.
Fazer: primeiro testar pivô→ombro e reduzir `cam.om`; 2 bigodes a ±20° com passo .6 que giram o yaw até 0,9 rad/s só sem toque na câmera há > 0,5 s; folga .3 m; voltar com damp 4 após 0,15 s livre; sumir com pontilhado entre 1,3 e 0,7 m em vez de piscar (F4, F5; números [est.]).

### 1.5 Recentralização — `atualizaCam`
[código] Após 1,6 s, gira para a direção da velocidade a 0,8/s. Andando em direção à câmera (ou de lado, já que o movimento é relativo a ela) isso vira rotação contínua.
Fazer: peso `k = max(0, cos(difYaw))`, taxa `0,8*k`; espera 2 s; desligar com `dif > 2,2 rad`; opção "câmera automática" (F3, F4) [est.].

### 1.6 Zona morta vertical no pulo — `atualizaCam`
[código] `cam.alvo.y` segue o pulo (damp 19).
Fazer: no ar, guardar a altura de saída; seguir só o que passar de 1,2 m acima (pulo simples ≈ 1,6 m) ou 0,4 m abaixo, ou queda > 12 m/s; no pouso, damp 8. Multiplicar diferenças por `P.s` (gravidade invertida). Desligar em `P.gancho` e `mar` (F5; números [est.]).

### 1.7 Acompanhamento e antecipação — `atualizaCam`
[código] damp 24 horizontal; sem antecipação.
Fazer: damp 16; alvo += velocidade horizontal × 0,12 s, limite 1,0 m, suavizado a 3/s; zero em combate travado. Zona morta horizontal desnecessária (só 0,05 m) [est.]. Distância por pitch: `dd *= 1 + .15*clamp(-pitch/1.2) - .2*clamp(pitch/1.25)` (F4).

### 1.8 FOV por velocidade — `atualizaCam`, `45-lentes.js/redimensiona`
[código] `60 + clamp((v-9)/28)*17`; correr é 9,4 m/s → +0,2°, imperceptível.
Fazer: `base + 5*clamp((vh-5.6)/3.8) + 10*clamp((v-12)/24)`; subir com damp 4, descer 3; esquiva +3° por 0,2 s. FOV vertical 60° em tela 2,1:1 dá ~101° na horizontal: base 55° quando `aspect > 1.9` [est.].

### 1.9 Hit stop em degraus — `60-heroina.js/golpeia, ferePlayer`, `90-jogo.js/passoJogo`
[código] .06 / .12 / aparo .13; escala .05.
Fazer (s): golpes 1–2 .05; 3º .07; pesado/avanço .11; meteoro .13; quebra de postura .14; finalizador .18; aparo .13; dano .07; com vários alvos, o maior, sem somar; 0,08 s de intervalo mínimo para golpes leves (F2 como teto; valores [est.]). Câmera segue em tempo real; o alvo vibra ±4 cm durante a pausa; guardar o botão apertado por 0,15 s.

### 1.10 Coice de câmera — novo `cam.coice` em `atualizaCam`, chamado de `golpeia`
Deslocar ao longo do olhar: leve .06 m, pesado .16 m, finalizador .25 m; ao levar dano, .12 m na direção do golpe; voltar com damp 12 (~0,2 s) [est.].

### 1.11 Peso de pouso, passo e água — `atualizaIuna` (pouso), `55-animacao.js/pisouIuna`, `fx.poeira`
[código] Passo: 2 poeiras se `r > .35`; pouso: 6 ou 18; mergulho: 40 gotas. O corpo já comprime (boa base).
Fazer [est.]: câmera afunda `min(.25, (q2-9)*.012)` m e volta em 0,25 s; pouso com `n = round(clamp((q2-9)/27)*16)+5` partículas em **anel** (velocidade radial 1,5–3,5 m/s, vy .2–.5, vida .4–.8); frenagem/meia-volta acima de 6 m/s: 6 partículas contra o movimento; corrida: 3 por passo, cor por bioma; passo na água: 6 gotas + anel atual; entrada no mar: gotas ∝ velocidade (15–40) e 2 anéis defasados 0,12 s.

### 1.12 Conforto — `50-controles.js/I.cfg`, menu
Controles: tremor 0–100%, coice/FOV dinâmico 0–100%, FOV base 50–70°, câmera automática, desfoque (já existe `desf`), sensibilidade por eixo (F3). `prefers-reduced-motion` passa a definir o padrão (tremor 0) em vez de ser a única chave. Não adicionar balanço de cabeça (F3).

## 4. Parte 2 — combate
1. Ordem no quadro do acerto: flash + faísca + som + pausa juntos; faísca sai **na direção do golpe** (hoje é esférica) — `fx.faisca` com vetor de direção; 70-inimigos.js/`fere`.
2. Clarão de impacto: 1 partícula aditiva grande (t0 .7 m, vida .07 s) antes das faíscas [est.].
3. Faíscas esticadas (quad alinhado à velocidade) para golpes pesados [est.].
4. Aparo: anel pequeno, hit stop .13, FOV −3° por .15 s [est.].
5. Cor de rastro por tipo já existe; engrossar no 4º golpe [est.].

## 5. Parte 3 — criaturas
1. Antecipação legível: brilho crescente 0,3–0,5 s antes do ataque e anel no chão nos ataques de área [est.].
2. Passo de criatura grande: tremor por distância (já há) com soma limitada a .25 para não saturar.
3. Morte: estouro em duas fases (clarão .07 s, detritos .6 s) [est.].

## 6. Parte 4 — mundo e desempenho
1. `poolP.passo` envia os três buffers inteiros todo quadro, mesmo vazio: pular quando não há partícula viva [código].
2. Limite de `gl_PointSize` é 420 px: baixar para ~18% da altura da tela; poeira perto da câmera some abaixo de 1 m (F6; números [est.]).
3. Escalar a contagem pela qualidade (100% / 60% / 35%) e priorizar impacto sobre ambiente [est.].
4. Vento: 20–30 riscos de velocidade só acima de 18 m/s; folhas/plâncton seguindo a mesma direção de `uWind` [est.].
5. Água: anéis em `aneis` reusam malha, mas `criaAnel` de água deve ir ao pool com opacidade menor; limitar a 12 simultâneos [est.].
