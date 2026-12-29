# O Mar de Cima: pesquisa de animação

Marcas usadas: **[F1]** = número ou ideia lido na fonte; **[est.]** = estimativa minha, a calibrar jogando. Referências ao código são de `/home/claude/mar/src` (só leitura nesta pesquisa).

## 1. Fontes

### Lidas (conteúdo consultado, em resumo automático da página)
- F1. Burns et al., 2021, Scientific Reports: corredores de 1500 m em várias velocidades (leitura de ~88% do texto). https://pmc.ncbi.nlm.nih.gov/articles/PMC8131362
- F2. Estudo de técnica de corrida com 97 corredores, 10 a 12 km/h. https://pmc.ncbi.nlm.nih.gov/articles/PMC5473370
- F3. Curvas de 90° andando, planejadas e de última hora. https://pmc.ncbi.nlm.nih.gov/articles/PMC10722562
- F4. Aterrissagem macia, natural e dura de 22 e 44 cm. https://pmc.ncbi.nlm.nih.gov/articles/PMC5243232
- F5. D. Holden, "Spring-It-On": molas e inercialização. https://theorangeduck.com/page/spring-roll-call
- F6. Anatomia de um ataque inimigo (Game Developer). https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3

### Achadas, mas NÃO lidas ou sem números aproveitáveis (leitura futura; nada abaixo se apoia nelas)
- Marcha por velocidade (os valores estão só em figuras): https://pmc.ncbi.nlm.nih.gov/articles/PMC7440644
- Bollo, inercialização (GDC): https://gdcvault.com/play/1025165/Inertialization-High-Performance-Animation-Transitions
- Nesky, "50 Camera Mistakes" (GDC): https://gdcvault.com/play/1020460/50-Camera
- Cancelamento em God of War: https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design
- Buffer e coyote time: https://gamedeveloper.com/design/game-feel-tips-i-the-ghost-jump
- Água-viva: https://hu.gatech.edu/wp-content/uploads/2018/08/Hu18-jellyfish.pdf
- Caranguejo (tese): https://crablab.gatech.edu/pages/publications/pdf/Keli_Thesis.pdf
- Natação: https://jmercer.faculty.unlv.edu/wp-content/uploads/2026/07/swimming-kinematics-2020.pdf

**Lacunas:** não obtive números de fonte para marcha lenta, contra-rotação dos ombros, ângulo de inclinação em curva, antecipação da cabeça, câmera, salto em jogos, escalada, nado, golpe de espada nem criaturas. Nesses itens tudo é [est.].

## 2. O que foi aprendido

### Corrida e marcha
- Cadência e passo crescem juntos com a velocidade: cerca de +0,04 Hz e +0,07 m por km/h. A 14 km/h (3,9 m/s), grupo treinado: 2,72 passos/s e passo de 1,42 m [F1].
- A fração do ciclo com o pé no chão encolhe: 0,321 a 14 km/h, menos ~0,007 por km/h; o contato perde ~8 ms por km/h [F1].
- O deslocamento vertical do centro de massa durante o apoio diminui ~0,2 cm por km/h [F1].
- A rotação transversal da pelve variou de 5° a 28° entre corredores; a inclinação média do tronco diferiu em cerca de 20° de um corredor a outro [F2]. Há margem larga para estilo.
- [est.] Andando, o quadril fica mais ALTO no meio do apoio; correndo, mais BAIXO.

### Curvas e freadas
- Virar custa velocidade: mediana de 1,29 m/s em reta, 1,15 na curva planejada e 0,93 na de última hora (mínimo 0,57). O passo encurta de 0,75 para 0,70 e 0,58 m [F3, só caminhada].
- Na curva avisada tarde, a pelve começou a girar 0,52 s depois do aviso [F3].

### Aterrissagem
- Pico de flexão do joelho: de 22 cm, 75° (macia), 51° (natural), 45° (dura); de 44 cm, 88°, 67°, 59° [F4].
- O pico de força e de momento no joelho fica em torno de 70 a 90 ms [F4] (a fonte não dá o tempo até o pico de flexão).

### Transições e molas
- Suavização independente do quadro: `x = lerp(x, alvo, 1 - 2^(-dt/meia_vida))` [F5].
- Mola crítica: `y = 2·ln2/meia_vida; j0 = x-alvo; j1 = v + j0·y; e = exp(-y·dt); x = e·(j0 + j1·dt) + alvo; v = e·(v - j1·y·dt)` [F5].
- Inercialização: guardar a diferença de posição E de velocidade na troca e levá-la a zero com a mola [F5].

### Combate
- O ataque tem pose inicial, sinal, golpe, pose final e retorno. Sinal + golpe duram pelo menos 340 ms; a pose final, 170 a 240 ms; o retorno costuma ser a fase mais longa e é a janela do jogador [F6].
- A caixa de acerto fica ativa por só 2 a 4 quadros; a rolagem média tem 433 ms de invencibilidade desde o primeiro quadro; o autor testa a resposta do jogador em ~60 a 100 ms [F6].

## 3. O que aplicar

### Parte 1: protagonista e câmera (em ordem de prioridade)

1. **Passada** (`55-animacao.js`, `Corpo.passo`, `ciclo` e `D`). Hoje, a 5,6 m/s: ciclo 2,85 m = ~236 passos/min; a 9,4: ~272. Fica "patinha rápida". Interpolar por velocidade (ciclo = duas passadas):

   | m/s | ciclo (m) | apoio D | passos/min |
   |---|---|---|---|
   | 1,4 | 1,4 | 0,62 | 120 |
   | 2,5 | 2,1 | 0,42 | 143 |
   | 5,6 | 3,7 | 0,28 | 182 |
   | 9,4 | 4,6 | 0,23 | 245 |

   A linha de 5,6 sai da extrapolação de F1 (+6,2 km/h sobre 14: ~2,97 Hz, D~0,28); as outras são [est.] (9,4 m/s está acima da faixa estudada). O pé no chão percorre D×ciclo = 0,87 a 1,06 m (hoje 1,30 a 1,37 m), o que alivia a IK.
2. **Sobe-e-desce** (mesma função, `pel[1]`). O termo atual usa `w2=(2F-D/2)·2π`, defasado do meio do apoio, e `lerp(-1,1,0)` fixo. Usar `w=(2F-D)·2π` e `pel[1] = -A·cos(w)·lerp(-1,1,ss(1.8,2.8,sp)) - abaixamento`. A (metade do pico a pico): 0,020 andando, 0,040 a 5,6, 0,032 a 9,4 [est.; a tendência de cair com a velocidade é de F1].
3. **Pelve e ombros** (`j.quadril`, `j.barriga`, `j.tronco`). Guinada da pelve hoje chega a ±14° (28° de ponta a ponta, o teto de F2). Baixar para ±0,07 rad andando e ±0,12 rad correndo. Ombros em oposição: ±6° andando, ±10° correndo [est.]. Inclinação total do tronco: 4° andando, 10° a 5,6, 18° a 9,4 [est.]; somando quadril, barriga, tronco e `incZ`, hoje passa de ~20° em corrida.
4. **Inclinação na curva** (`animaIuna`, `P.lean`). Hoje ~3° a 5,6 m/s e 3 rad/s. Usar `clamp(atan(sp·yawV/23)·0.6, ±0,30 rad)`, mantendo o sinal atual; dá ~17° nesse caso (no teto) [est.; a base é o equilíbrio centrípeto]. Suavizar com meia-vida de 90 ms. Cabeça aponta para a direção desejada antes do tronco, até ±35° [est.].
5. **Parar e inverter** (`60-heroina.js`, ramo `chao`; pose em `animaIuna`). Hoje `damp(...,12)` para os dois casos (~0,8 m de deslize a partir de 9,4). Manter 12 para arrancar; soltar o comando acima de 6 m/s: k=9 (~1 m) com pose de freada de 0,22 s (pé à frente, tronco -8°, mão livre abre). Inversão >135° a mais de 6 m/s: 0,18 s de pivô com velocidade reduzida, começando no mesmo quadro do comando [est.; F3 confirma que curva brusca reduz velocidade e passo].
6. **Aterrissagem em três níveis** (`animaIuna`, `pousou`/`mPel`). A mola atual (210, 17) atinge o pico em ~80 ms, coerente com F4: manter. Leve (<9 m/s de queda): só mola, joelho ~45°. Média (9 a 14): joelho ~65°, 0,22 s. Pesada (>14 m/s, ~4,3 m): joelho ~85°, mão no chão, 0,40 s. Hoje a pose pesada só aparece acima de ~19,8 m/s (`pousoF>.55`, ~8,5 m). Com direção pressionada, cortar a pose pesada após 0,15 s (ou emendar numa rolada) [limiares e tempos est.].
7. **Salto** (`60-heroina.js`). Altura atual 1,61 m, subida 0,37 s: boa. (a) Soltar o botão: gravidade ×2,2 em vez de ×1,4 (altura mínima ~1,2 m em vez de ~1,4). (b) Queda: ×1,35. (c) Coyote de 0,12 s: hoje sair da beirada e apertar dá o segundo salto (7,6) e só depois de `dAr>.1`; se `pulos==0 && dAr<0.12`, dar o salto cheio (8,6, `pulos=1`). (d) Guardar o aperto por 0,12 s antes de tocar o chão. (e) Antecipação só visual: `mov.mPel.v -= 1.0` na saída, sem atrasar a física. Tudo [est.].
8. **Guardar comandos** (`atualizaIuna`). Ataque apertado durante a esquiva se perde (`!P.rol`), e no golpe só vale com `t>.3`. Fila de 0,18 s para ataque, esquiva e pulo; no combo, aceitar desde `t>.1` [est.].
9. **Esquiva** (`esquiva`, `passoRol`). Hoje 0,34 s, ~4 m, degrau 15→4 m/s, invencível 0,30 s. Passar a 0,44 s, `v = lerp(15, 4, ss(0.12, 0.40, t))`, invencível 0,30 s, ataque cancela a partir de 0,28 s, corrida a partir de 0,34 s. Como `passoRol` usa `P.rol.t`, ajustar também o `clamp(P.rol.t/.34)` em `animaIuna`. F6 cita 433 ms de invencibilidade em outro jogo; não copiar o valor [est.].
10. **Golpes** (`GOLPES`, `golpeia`, `M.a`–`M.d`). Janela ativa hoje `t` 0,30–0,66 (170 ms no golpe A) e começa antes do fim da armação (chaves em 0,28; `ATRASO` retarda a mão). Usar 0,36–0,54 para A e B (~80 ms), alinhada ao rastro da lâmina. Manter: armar ~130 ms, golpear ~60–80 ms, sustentar ~140 ms, voltar ~130 ms. Depois de `t>.74`, andar também deve cancelar a recuperação (hoje `v×0,1` até `t=1`). Parada de impacto: 0,06 leve e 0,12 pesado estão razoáveis; não somar quando acerta vários [est.].
11. **Inercialização com velocidade** (`Corpo.passo`, `off`/`offPel`). Hoje só a diferença de posição decai com `exp(-k·dt)` (meia-vida ln2/k: 35 ms no golpe, 58 no chão, 77 no ar). Guardar também a velocidade angular e usar a mola de decaimento de F5. Meias-vidas: golpe 35 ms, esquiva 30, chão 60, ar 80, parar→descanso 120 [est.].
12. **Câmera: enquadramento** (`atualizaCam`). Antecipação lateral/frontal: alvo + `vel`·0,08 s (máx. 0,6 m), suavizada com k=3. Distância 4,4 parada, 4,8 andando, 5,2 correndo. FOV pela velocidade horizontal: `60 + 8·ss(5.6, 9.4, v)` (hoje quase não muda ao correr, pois só cresce acima de 9 m/s), k=4; opção para desligar [est.].
13. **Câmera: vertical** (`cam.alvo.y`). Em salto curto, seguir devagar (k=5) enquanto `|y - y_saida| < 1,8 m`; caindo abaixo da saída, k=19 e olhar um pouco para baixo (até 8°). No chão, manter 13 [est.].
14. **Câmera: ajuda e conforto.** Realinhar após 1,6 s sem toque é bom no celular; reduzir a força quando a heroína vem em direção à câmera (ângulo >135°: não girar). Colisão atual (entra rápido, sai devagar) está certa. Tremor: escalar por `semMov` e limitar o giro a ~1,5° [est.].
15. **Vida no parado e no ar** (`animaIuna`). Manter gestos após 6 s; respiração 0,28 Hz já existe (`t*1.75`). Cambalhota de 0,46 s: cancelar pose ao aterrissar. [est.]

**Como conferir:** filmar de lado a 5,6 e 9,4 m/s; contar passos em 10 s (alvos ~30 e ~41); ver se o pé não escorrega e se o quadril está no ponto mais baixo com o pé sob o corpo.

### Parte 2: combate
- Inimigos (`EI`, `animaHumanoInimigo`): garantir sinal + golpe ≥ 0,34 s (comum: armação 0,45–0,6 s; chefe pode variar o ritmo) e retorno como fase mais longa, 0,4–0,7 s [F6 para o mínimo; resto est.].
- Congelar a mira do inimigo ~0,12 s antes do golpe, para a esquiva valer [est.].
- Silhueta de armação distinta para cada ataque; manter o tremor de `prep` [F6 para a silhueta].
- Reação ao dano: cabeça e tronco na direção do golpe nos primeiros 60 ms, volta em 0,25–0,4 s [est.].
- Golpes da Iúna: passo do pé da frente plantando junto do início da janela ativa; quadril → tronco → mão já existe em `ATRASO` [est.].

### Parte 3: NPCs (`animaMorador`)
- Olhar em sequência: olhos, cabeça (+0,15 s), tronco (+0,3 s); notar a 7–9 m com atraso de 0,2–0,5 s diferente por pessoa [est.].
- Fase e ritmo próprios na respiração e troca de peso a cada 5–9 s [est.].
- Ao conversar, gesto disparado por frase, não só por senoide contínua [est.].

### Parte 4: criaturas (tudo [est.]; fontes de criaturas não foram lidas)
- **O Casco** (`animaPernasCasco`): manter dois grupos alternados; passo 0,22–0,30 s parado/lento e 0,14 s na investida; corpo pesado com atraso de ~0,1 s atrás das pernas; antes da garra, abaixar 0,3 m e abrir a pinça por 0,5 s.
- **Baiacu** (`70-inimigos.js`, ramo `baiacu`): corpo rígido, nadadeiras rápidas (3–5 Hz, hoje ~2,2) e cauda lenta (~1 Hz); inflar com leve recuo, passar 8% do tamanho e assentar.
- **Baleia** (`Baleia.passo`): batida vertical de cauda ~0,2 Hz (o valor atual, 1,35 rad/s, já é esse); onda atrasando da raiz à ponta; inclinar na curva até 10°.
- **Água-viva** (`criaMedusas`): pulso assimétrico: contrair em 35% do ciclo, relaxar em 65%, com ~0,4 Hz; subir um pouco na contração; tentáculos com atraso.
- **Nado da Iúna** (`animaIuna`, `mar`): braçada 0,6–0,9 Hz e golfinho ~1,4 Hz já existem; acrescentar deslize (pausa de 15% do ciclo) e impulso de velocidade na puxada.
- **Escalada:** o código lido não tem escalada; se vier, mover um membro por vez, com três apoios, 0,25–0,35 s por alcance.
