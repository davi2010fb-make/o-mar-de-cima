# Testes da parte 1: Iúna e câmera

Versão testada: `http://127.0.0.1:8123/prova`, comparada com `/antes`. Data: 28/12/2026.
Nada em `mar/`, `prova/` ou `o-mar-de-cima/src` foi editado. Os scripts estão em `/home/claude/teste_agente/`.
Ambiente: Chromium sem placa de vídeo (SwiftShader), 2 núcleos.

**Veredito: a parte 1 não passa.** Quase todas as notas estão abaixo de 8. Os problemas mais sérios são a câmera junto a paredes e os pés dentro do chão em escada, descida íngreme e meteoro. Vários já existiam na versão antiga, mas continuam na nova.

## Notas

| Critério | Movimento | Câmera |
|---|---|---|
| Naturalidade | 6 | 6 |
| Peso | 6 | 7 |
| Fluidez | 6 | 5 |
| Resposta | 7 | 8 |
| Efeitos | 7 | 7 |
| Som | 6 (provisória) | não se aplica |
| Desempenho | 8 | 8 |

Abaixo de 8 significa refazer. Naturalidade, peso e efeitos são julgamento visual meu sobre tiras de quadros parados, sem vídeo em tempo real.

**Som: ninguém ouviu.** Só medi o pico do sinal na saída, depois do compressor, com um `AudioContext` real no navegador sem tela. Isso diz se estoura, não se soa bem. A nota 6 não vale como avaliação auditiva.

## Defeitos, do mais grave ao menos grave

### 1. A Iúna some e a câmera entra na parede
- A distância mínima é de 0,4 m. Encostada numa parede, a câmera fica em cima da personagem e ela desaparece do quadro.
- **Na vila:** posição (-18, 354), `cam.yaw` 5,5. Só se vê a parede e a boia da casa (`cam_vila.jpg`). Numa varredura de 7.548 quadros girando a câmera na vila: 1,0% com distância ≤ 0,6 m, 5 saltos acima de 0,8 m num quadro, o maior de 2,96 m.
- **Área de testes, parede:** posição (-20,27, -6) relativa ao deque. Ao girar o yaw 0,03 rad por quadro, a câmera fica até 17 cm dentro da parede, em até 76 de 648 quadros, com saltos de 1,0 m.
- **Outros pontos:** topo da escada, até 11 cm dentro e salto de 2,5 m; caixote, salto de 2,9 m; ao lado da rampa, até 0,9 m por dentro da rampa.
- **Código:** `60-heroina.js:100` em diante: `dl = Math.max(.4, ...)` e `cam.d = Math.min(damp(...), Math.max(.4, liv + .22))`. O piso de 0,4 m já existia na versão antiga. O corte instantâneo em `liv + .22` é novo.

### 2. Pés dentro do terreno em encosta íngreme
Medido na malha da sola.

| Lugar | Parada | Andando | Correndo |
|---|---|---|---|
| (42, 309), descendo | -3 cm | -17 cm | -66 cm |
| (-42, 526), descendo para a água | -15 cm | -74 cm | -78 cm |
| (20, 536), **ponto de início do jogo**, yaw 3,1 | -21 cm | -103 cm | -127 cm |

- Pela medida do osso do tornozelo, a penetração chega a 55–98 cm.
- Ela continua em estado `chao` descendo paredes quase verticais, com um pé no ar e outro enterrado (`rn_pior.jpg`).
- A versão antiga é igual ou um pouco pior.
- **Código:** `55-animacao.js:31`, `solo()` devolve 0 quando o desnível é ≥ 0,5 m. `60-heroina.js:58` só bloqueia a subida (`n3.y < .6`).
- Em rampa natural suave e em água rasa plana o resultado é bom (pior caso -3 cm).

### 3. Escada: a ponta da bota entra no degrau
- Escada da área de testes (degraus de 0,42 × 0,20 m).
- Andando: pior caso -21 cm subindo e -25 cm descendo; o ponto mais baixo das solas fica abaixo de -5 cm em 32% dos quadros subindo e 20% descendo.
- Correndo: -16 cm subindo e -27 cm descendo (29% e 43% dos quadros abaixo de -5 cm).
- Parada no degrau está correta.
- **Código:** `56-corpovivo.js:62`. O chão é amostrado sob o tornozelo, sem considerar o espelho do degrau à frente da ponta.
- Correndo na rampa de teste, o trecho de volta chegou a -15 cm.

### 4. Golpes e meteoro afundam as pernas e a espada
- Sequência: correr, pulo, golpe, esquiva, golpe, Avesso, pulo. No pouso do meteoro os pés ficam até **62 cm abaixo do chão** por cerca de 6 quadros. A espada chega a -85 cm.
- Terceiro golpe (giro): -23 cm por 4 quadros.
- A versão antiga tem valores parecidos nos golpes 3 e 4.
- **Código:** `55-animacao.js`, `M.met` (linha 78) e `M.c` (linha 75), com `ik:[0]` nas poses.

### 5. "Virar" nadando teleporta para baixo
- Em `est='mar'`, apertar F põe `pos.y = min(y, MAR - 2.2)` no mesmo quadro. Com `MAR` = 125 e nado até 167, a queda instantânea chega a 44 m.
- Medido no teste aleatório: 136,1 → 122,8 num quadro. A câmera salta 3,3 m na vertical no mesmo quadro.
- **Código:** `60-heroina.js:10`. Já existia na versão antiga.

### 6. Pulo e queda com os braços esticados e parados
- Na queda de 14 m (`tira_mar_queda.jpg`), ela mantém os braços à frente, quase sem mudar, por cerca de 1 s.
- No pulo correndo (`tira_mar_pulo.jpg`), o mesmo por cerca de 0,4 s.
- **Código:** `55-animacao.js:129` em diante.

### 7. Parte do comando ficou mais lenta que na versão antiga

| Medida (60 quadros/s) | Nova | Antiga |
|---|---|---|
| Meia-volta | 0,233 s | 0,183 s |
| Primeira mudança visível na esquiva | 33 ms | 17 ms |
| Parar depois de correr | 0,317 s / 0,45 m | 0,283 s / 0,41 m |
| Primeira mudança visível no pulo | 33 ms | 50 ms |
| Chegar a 80% da velocidade | 0,15 s | 0,15 s |
| Som do golpe | 0,133 s | 0,133 s |

**Código:** giro em `60-heroina.js:38` (`giraPara`, ω = 17 no chão).

### 8. Estalos de pose e cachecol
- Braço esquerdo gira 163–173° num único quadro no pouso do meteoro e ao virar a gravidade durante o quarto golpe.
- Cachecol gira até 165° num quadro a 20 quadros/s, 150° ao cancelar ações e 147° ao virar no golpe. Em corrida a 60 quadros/s fica em 26–51°.
- Cachecol ou trança passam pelo tronco em 7 de 140 quadros a 20 quadros/s e em 8 de 240 virando no quarto golpe.
- Na curva disparando, o cachecol sobe e cobre a cabeça (`tira_mar_curva.jpg`, quadros 20–30).
- **Código:** `56-corpovivo.js:70` (`Fita`).

### 9. Espada da cintura rígida
- Nadando, ela fica espetada acima das costas (`tira_mar_nado.jpg`).
- Correndo na rampa, atravessa o piso nas imagens.
- **Código:** `55-animacao.js:112` (`bainha` e `Pingo(sabreC, ...)`).

### 10. Observações visuais menores
- A parada quase não se distingue de uma estátua entre os gestos.
- A meia-volta parece girar sobre um prato, sem pé de apoio claro.
- Andando no plano, a ponta do pé entra 3 cm (a antiga, 1 cm).

### 11. Som: níveis
- Sons isolados têm pico de 0,10 a 0,74.
- Só passa de 1,0 em empilhamento forçado: 1,02 (2 amostras) e 1,03 no volume máximo (8 amostras).
- O golpe tem pico 0,096 e o passo forte na areia 0,54. O golpe pode ficar encoberto, mas pico não é volume percebido e isso precisa ser ouvido.

## O que passou
- **Teste aleatório:** 26.000 passos (cerca de 9,5 min de jogo), dt de 1/30, 1/60, 1/144 e variável (0,001 a 0,05 s), no chão, ar, mar e com gravidade invertida. Zero NaN, zero exceções, zero erros de console, quatérnios unitários. Um passo isolado de 0,5 s não quebrou nada.
- **Teclado:** andar, pular, esquivar, golpear, clicar, perder o foco e pausar funcionaram.
- **Toque:** joystick e botão ao mesmo tempo, corrida e arrasto da câmera funcionaram.
- **Controle simulado:** analógicos, zona morta, botões, Start e desconexão funcionaram.
- **Deslizamento dos pés e câmera em campo aberto:** melhores que na versão antiga. Na curva, o pico de aceleração da câmera caiu de 6.469 para 27.
- **Teleporte:** após saltos de 3 m e 120 m, cachecol, trança e bolsas não explodiram (no máximo 20° por quadro) e não houve NaN.
- **Baleia e arpão:** sem NaN. O arpão foi disparado por estado forçado, sem mira.
- **Área de testes:** 26 movimentos, 16 efeitos, 34 sons e 6 lugares clicados, além de velocidades e câmeras, sem erro. O save `mar-jogo-1` ficou idêntico durante o teste e ao sair.
- **Sair da área de testes:** vindo do jogo, volta à mesma posição. Vindo do título, entra direto no jogo salvo, **não volta ao título** (`95-testes.js:47`). Confirmar se é intencional.
- **Save antigo:** criado em `/antes` e carregado em `/prova` por "Continuar", com os campos conferidos iguais (etapa, lâmpadas, memórias, pérolas, âncoras, vida máxima, tempo, farol, posição).
- **Morrer e renascer:** pelo botão, sem pose presa. A morte foi forçada por estado.

## Desempenho
- **Lógica por passo (`passoJogo`, sem desenhar):** nova 0,57–0,75 ms; antiga 0,39–0,45 ms. É 40–80% mais cara, mas ainda perto de 4% de um quadro de 16,7 ms nesta máquina.
- **Memória:** após 7.500 passos, geometrias 99, texturas 30, 392 objetos na cena e heap de 86 MB, estáveis.

## O que não testei
- Quadros por segundo reais, custo de GPU, celular ou controle físico.
- Ouvir qualquer som.
- Combate com inimigos, trava de alvo, câmera de chefe e cenas.
- Caminhar no teto de ilhas com a gravidade invertida de forma dirigida (só o teste aleatório passou por esse estado).
- Mira real do arpão.
- Queda na Fossa, sessões longas.
- Escada e parede da área de testes na versão antiga, que não tem essa área.

## Reteste

Versão nova congelada em `/prova` (build de 28/12, 22:25). Refiz os defeitos acima com as mesmas medidas e lugares. Scripts em `/home/claude/teste_agente/r/`. As linhas de código abaixo são de `/home/claude/mar/src`.

**Veredito: melhorou muito, mas a parte 1 ainda não passa.** Só resposta e desempenho chegam a 8.

**Correção do relatório anterior:** escrevi que (20, 536) é o ponto de início do jogo. Está errado. O início é (24, 492), plano; (20, 536) é uma praia íngreme ("Beira da água").

### Notas novas (antes → agora)

| Critério | Movimento | Câmera |
|---|---|---|
| Naturalidade | 6 → **7** | 6 → **7** |
| Peso | 6 → **7** | 7 → **7** |
| Fluidez | 6 → **7** | 5 → **7** |
| Resposta | 7 → **8** | 8 → **8** |
| Efeitos | 7 → **7** | 7 → **7** |
| Som | 6 → **6** (provisória, ninguém ouviu) | não se aplica |
| Desempenho | 8 → **8** | 8 → **8** |

### O que passou
- **Câmera na vila, (-18, 354), yaw 5,5:** a Iúna aparece inteira (distância 3,05 m). Em 32 yaws parados ali, nenhum deixa a câmera a menos de 1,2 m da cabeça.
- **Varredura da vila (7.548 quadros):** distância ≤ 0,6 m caiu de 1,0% para 0,34%; saltos acima de 0,8 m, de 5 para 1; maior salto, de 2,96 para 0,85 m.
- **Queda rápida em plataforma fina:** não consegui quebrar. 360 casos em casas, caixotes e ilhas (180 com meteoro) e 360 na escada, com até -120 m/s e 40 m de altura: nenhum atravessou.
- **Virar nadando alto:** de y = 165, no máximo 0,6 m por quadro (câmera também); sai do mar em 1,8 s e pousa em 5 s. O mergulho não pode ser cancelado.
- **Tempos (60 quadros/s):** meia-volta 0,233 → 0,167 s; parada 0,317 s / 0,45 m → 0,267 s / 0,39 m. A esquiva segue em 33 ms (antiga 17 ms).
- **Sair da área de testes pelo título:** volta ao título, "Continuar" carrega o jogo certo. No save só mudaram hora e tempo jogado, já na abertura da página. Vindo do jogo, visitar "Beira da água" e sair não contamina o ponto seguro.
- **Teste aleatório:** 8.000 passos, zero NaN, zero exceções.
- **Desempenho:** 0,39–0,45 ms por passo, igual à versão antiga (medida ruidosa, havia outro processo na máquina). Memória estável.

### O que ficou, do mais grave ao menos grave

**A. A Iúna ainda some junto às paredes do deque** (itens 1; câmera: naturalidade, peso, fluidez, efeitos)
- Coordenadas relativas ao deque (x, z+559), com a câmera assentada: parede (-20,27, -6), yaw do personagem 1,5708, `cam.yaw` 1,37 (distância 0,58 m) e 1,57 (0,45 m); canto (-20,27, -2), yaw 0,2; lado da rampa (6, -3,3), yaw 6,09 (0,53 m). Ver `r/camera_pior.jpg`.
- Girando: ainda até 17 cm dentro da parede no canto (19 de 648 quadros; antes 47), saltos de 0,6–0,65 m.
- **Causa:** em `atualizaCam` (`60-heroina.js`, ~81–107), nenhum candidato escapa. O giro lateral máximo, ±1,15 rad, ainda aponta para a parede, e a subida máxima (e = 1,5) dá cerca de 56°.
- **Correção:** acrescentar candidatos com az ±1,9 e ±2,4 e um quase de cima (e 3–4). Se ainda assim `cam.d < 1`, forçar a vista por cima.

**B. Na encosta íngreme ela "corre" enquanto escorrega, e os pés ainda entram no chão** (item 2; naturalidade, peso)
- O escorregão novo (até 7,5 m em 2 s sem comando, em (-42, 526)) usa a animação de passada (`r/tira_desliza.jpg`). Parece trote no lugar.
- Pior sola parada / andando / correndo: (42, 309) -3 / -14 / -21 cm; (-42, 526) -22 / -30 / -22; (20, 536) -19 / -34 / -33. Antes chegava a -127.
- **Correção:** com `P.ladeira` alto (`60-heroina.js:58`), usar uma pose própria de deslize (pés afastados e alinhados à normal, quadril baixo, braços abertos, poeira) em vez da locomoção. Ajustar os pés também quando o desnível passa de 0,5 m (`56-corpovivo.js:10`).

**C. Braços de "sonâmbulo" no pulo e na queda** (item 6; naturalidade, fluidez). Não vi melhora.
- `r/tira_mar_pulo.jpg`, quadros 20–36, e `r/tira_mar_queda.jpg`, quadros 6–54: os dois braços retos para a frente, paralelos e quase imóveis.
- **Correção:** abrir os braços para os lados, com cotovelos dobrados e assimetria entre esquerdo e direito; fazer a pose variar com `vel.y` (subida, ápice, descida) e preparar o pouso.

**D. Golpes e meteoro: espada e pés no chão** (item 4; peso, efeitos)
- Pés: meteoro -62 → -11 cm; golpe 3 -23 → -3,5; golpe 4 -8; cancelamento -16.
- Espada: ainda -69 cm no meteoro, -56 no golpe 4, -30 no cancelamento.
- **Correção:** limitar a rotação da mão pela altura da ponta da lâmina sobre `apoio()`; no meteoro, subir um pouco o quadril (`55-animacao.js:75–78`).

**E. Estalos** (item 8; fluidez, efeitos)
- Braço: meteoro 163–173° → 89–97° por quadro; golpe 4 ainda 119°; virar no golpe 110°.
- Cachecol: continua em 172° a 20 quadros/s (antes 165°), 149° ao cancelar, 148° virando no golpe. Em corrida a 60 quadros/s, 23–47°.
- Cachecol ou trança no tronco: 8 de 140 quadros a 20 quadros/s; 5 de 172 no combo com meteoro.
- **Correção:** simular a `Fita` (`56-corpovivo.js:74`) em subpassos fixos de 1/60 s e limitar o ângulo por subpasso; misturar os braços em 60–80 ms na entrada do meteoro e do golpe 4.

**F. Escada** (item 3; peso). Melhorou, a descida andando ainda é marginal: -25 → -21 cm, abaixo de -5 cm em 15% dos quadros. Subindo -9 cm (3%); correndo -8 a -9 cm (1–6%). **Correção:** na descida, amostrar também o degrau sob o calcanhar e a ponta antes de fixar a altura do pé.

**G. Som** (item 11)
- O golpe subiu de 0,096 para cerca de 0,21 de pico (6 repetições). O passo na areia ficou em 0,28–0,42.
- No empilhamento forçado, as amostras estouradas subiram de 2 para 28 (pico 1,13); 30 passos no mesmo instante, 1,03.
- **Correção:** um limitador no barramento final. A nota continua 6 porque ninguém ouviu.

**H. Câmera na entrada do mar e em pouso rápido** (só no teste aleatório, dt 0,033–0,05 s): saltos de 2,6 m num quadro ao entrar no mar e de 1,8 m num pouso. Houve um de 4,9 m nadando que não consegui reproduzir. **Correção:** amortecer `cam.alvo` na troca de estado (`60-heroina.js:93`).

**Menores:** a parada continua quase estátua entre os gestos (em 5 s a cabeça se move até 4 cm e as mãos até 7 cm), e o gesto dos dois braços erguidos parece rendição. A espada no nado agora fica deitada ao longo do corpo, melhor, mas rígida (item 9). A ponta do pé ainda entra 3 cm andando no plano.

### Não refeito
Tira da curva disparando (cachecol sobre a cabeça), imagem da espada na rampa, teclado, toque e controle, e tudo o que já constava em "O que não testei".

## Terceiro teste

Versão de `/prova` com build de 28/12, 22:40. Verifiquei só as correções A–G. Scripts e imagens em `/home/claude/teste_agente/r3/`.

**Veredito: quase passa.** Faltam a naturalidade do movimento e a fluidez da câmera. O som não pode ser aprovado sem alguém ouvir.

### Notas finais

| Critério | Movimento | Câmera |
|---|---|---|
| Naturalidade | **7** | **8** |
| Peso | **8** (no limite, pela escada) | **8** |
| Fluidez | **8** | **7** |
| Resposta | **8** (tempos não remedidos) | **8** |
| Efeitos | **8** | **8** |
| Som | **7** (provisória, não ouvido) | não se aplica |
| Desempenho | **8** (não remedido) | **8** |

### Verificado
- **Câmera assentada no deque:** 0 de 32 yaws com a câmera a menos de 1,2 m da cabeça em parede, quina, lado da rampa e topo da escada. Na vila, (-18, 354), também 0.
- **Câmera girando:** nunca entra na parede (antes até 17 cm). Varredura da vila: distância ≤ 0,6 m em 0,24% dos quadros (antes 0,34%), 1 salto acima de 0,8 m (0,87 m).
- **Deslize:** agora tem pose própria, com braços abertos, pernas flexionadas e poeira. Não parece mais corrida.
- **Ladeiras, pior sola (parada / andando / correndo):** (42, 309) -3 / -14 / -18 cm; (-42, 526) -20 / -20 / -20; (20, 536) -6 / -6 / -5 (antes até -34).
- **Espada:** meteoro -69 → -8 cm (puro -2); golpe 4 -56 → -28; cancelamento -30 → -30. Pés no meteoro -11 cm.
- **Estalos a 60 quadros/s:** braço até 66° por quadro (antes 119°); pano até 42°.
- **Estalos a 20 quadros/s:** corpo até 120°; pano até 94° (antes 172°). Pano no tronco em no máximo 4 quadros por sequência.
- **Som:** nenhuma amostra estourada. Pilha x6 com pico 0,77 (antes 1,13); 30 passos juntos 0,76; golpe 0,24–0,34; passo na areia 0,34–0,44.
- **Teste aleatório:** 4.000 passos, zero NaN e zero exceções.

### O que resta
1. **Braços no ar viraram um "T" (naturalidade).** De frente (`pulo.jpg`, quadros 21–42; `queda.jpg`, quadros 11–66), os dois braços ficam quase retos, na altura dos ombros e espelhados, por cerca de 1 s na queda. O moinho existe, mas a mão oscila só 0,1–0,3 m e não se lê como moinho. **Corrigir** (`55-animacao.js:130`): cotovelos a 40–60°, um braço claramente mais alto que o outro e, na queda longa, círculos com pelo menos 0,4 m.
2. **Câmera girando junto à parede (fluidez).** A Iúna fica invisível por até 23 quadros seguidos (0,4 s) ao lado da rampa (64 de 648 quadros) e até 16 nas paredes (até 43 de 648). Há saltos de 0,6–0,96 m num quadro. A causa do sumiço é `rz.visible = cam.d > .75` (`55-animacao.js:157`). **Corrigir:** esmaecer em vez de ocultar, começar a subir antes de `cam.d` cair e limitar a variação de `cam.d` e `cam.el` por quadro.
3. **Escada (peso).** Andando, o pior caso é -18 cm subindo e -21 cm descendo (15% dos quadros abaixo de -5 cm). Correndo, subindo, -16 cm. Os picos de subida pioraram em relação ao reteste (-9 cm), com a mesma frequência (3%). **Corrigir:** limitar a compensação da ponta pela altura do degrau à frente.
4. **Parada.** Em 10 s ela quase não muda nos primeiros 5 s, depois ergue os dois braços (parece rendição) ou mexe as mãos, e perto do fim olha para os lados. **Sugestão:** antecipar as olhadas para uns 3 s e trocar o gesto de braços erguidos por um assimétrico.
5. **Espada** ainda entra 28–30 cm no chão no golpe 4 e no cancelamento.
6. **Som:** a nota não passa de 7 porque ninguém ouviu. Os níveis medidos estão bons.
7. **Câmera com quadros longos:** no teste aleatório, a 0,05 s por quadro, houve saltos de 1,6–2,7 m no ar ou em pousos. Parece ser o acompanhamento normal em velocidade alta, mas não confirmei.

## Depois do terceiro teste (supervisor)

Ajustes feitos depois desta avaliação e **não reavaliados pelo agente de testes**: braços no ar assimétricos e dobrados, com círculos maiores na queda longa (conferido em imagens); a Iúna só some com a câmera a menos de 0,52 m (antes 0,75) e a câmera começa a subir mais cedo; a lâmina corrige a altura no mesmo quadro; o gesto de braços erguidos virou um alongamento de um braço só; olhadas para os lados mais frequentes. Conferido por mim: 26 movimentos da área de testes sem erro, baleia, luta invertida, dois finais, controle simulado e 5.000 passos aleatórios sem NaN.
