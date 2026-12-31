# Testes da rodada 1 (Agente 8)

Versão unificada da branch `r1-testes`, comparada com a 2.3. Computador sem placa de vídeo. Fotos em `/home/claude/rodada1/testes/`. Quase tudo foi jogado por robô com comandos simulados em tempo de jogo; nenhuma pessoa jogou. O trabalho parou antes do fim por orçamento: veja "Não testado".

## Defeitos

### Críticos
Nenhum encontrado: sem travamento, perda de save ou bloqueio definitivo da história.

### Altos
| # | Defeito | Como reproduzir | Onde (suspeito) | Agente |
|---|---|---|---|---|
| A1 | **Inimigo fere durante conversa**, com os comandos presos. Em 10 s ao lado de Baltazar: 100 para 44 de vida. Com 5 de vida, ela morre falando. Acontece jogando: ao ler as pegadas da ilha, as lapas tiraram 36 | Conversar com inimigo em caça por perto | `60-heroina.js:16` (`ferePlayer` só olha `G.cena`) | Animação |
| A2 | **Coluna de água devolve a jogadora ao mar.** Depois de molhar o aro, Virar cai cerca de 5 m e a corrente a leva de volta em meio segundo; 5 de 5 tentativas. Só sai quem nada para o lado, e ninguém avisa. Parada ali, perde o ar e 15 de vida em 53 s | Gota-Guia: subir em (30,330), apertar Virar sem nadar | `60-heroina.js:68` (corrente vale também para quem acabou de se soltar) | Animação |
| A3 | **Entrar a pé na coluna não faz nada.** 15 s parada no pé dela e nada acontece: é preciso pular. A missão e Lia dizem só "entre" e "suba" | Andar até (30,330) e esperar | `60-heroina.js:60` (a corrente só age em `est === 'ar'`) | Animação |
| A4 | **No celular, dica e aviso saem um em cima do outro**, ilegíveis, a 844x390 e 740x360. Ocorre no jogo: ao entrar a gota, a dica do mar e "Diário: Leve o aro cheio" chegam com 0,1 s de diferença. Legenda longa também passa por baixo de Golpe, Avesso e Virar | `t_cel_tudo.jpg`, `t_mini_tudo.jpg` | estilos de `#dica`, `#aviso`, `#leg` em `00-pagina.html` | Supervisor |
| A5 | **Os dois acontecimentos da praia passam fora da tela.** Com a câmera normal, no "Estão baixando" não aparece nenhum peixe; o cardume só foi visto inclinando a câmera para cima. A arca também não foi vista caindo | `e_card1.jpg`, `e_card3.jpg`, `e_arca1.jpg` | `85-vila.js:171` e `:175` | Conteúdo |

### Médios
| # | Defeito | Onde | Agente |
|---|---|---|---|
| M1 | Poeira do cardume é uma nuvem branca lisa que cobre as pernas da Iúna; a da corrida é um floco branco opaco (`e_card2.jpg`, `j2_balt.jpg`) | `85-vila.js:174`, `fx.poeira` em `40-efeitos.js` | Gráficos |
| M2 | Pingo fica para trás na corrida e aparece enorme perto da câmera, à esquerda. O código é o mesmo da 2.3 (`j2_a458.jpg`) | `80-lugares.js:195` | Animação |
| M3 | Rosto da Iúna quase preto no título e ao falar com Nilo (`dez/01_titulo.jpg`, `j3_nilo.jpg`) | `30-ceu.js`, `45-lentes.js` | Gráficos |
| M4 | Com controle, a cena mostra "A Pular", mas o código só aceita Start. Visto na tela e lido no código; o teste com o botão não chegou a rodar | `97-olhos.js:47` e `90-jogo.js:19` | Supervisor |
| M5 | Com controle, item novo diz "Aperte [sem botão] para equipar" (`c1_b.jpg`) | `94-bolsa.js` | Supervisor |
| M6 | A dica cobre o nome e a barra do chefe (`c0_a.jpg`, `c2_b.jpg`) | `00-pagina.html` | Supervisor |
| M7 | Recife de dia ficou marrom-escuro e perdeu o roxo: brilho médio 135 na 2.3, 68 agora (`v24_recife_dia.jpg`) | `20-mundo.js`, `30-ceu.js` | Texturas, Gráficos |
| M8 | Vila de noite mais clara que de dia: 107 contra 94 | luzes em `85-vila.js`, `30-ceu.js` | Gráficos |
| M9 | Final "solta": mãe e filha fora do quadro e uma ilha tapando metade da tela na canção. Já era assim na 2.3 (`v24_final2` a `final6`) | `80-lugares.js:189` | História |
| M10 | Cabelo de Maré passa por cima da cabeça da Iúna antes da escolha. Já era assim na 2.3 (`m_e.jpg`) | `80-lugares.js:187` | História, Animação |
| M11 | Faixa branca do farol, de perto, parece neve borrada (`j3_caique.jpg`) | textura do `farol_grande` | Texturas |
| M12 | A lanterna de pedra da trilha tapa a Iúna: não entra no pontilhado (`dez/02_protagonista.jpg`) | `60-heroina.js:88` (`vaza`/`abreVista`) | Animação |

### Baixos
- "Conversar" continua na tela durante a conversa, e a dica anterior aparece por trás da caixa (`90-jogo.js:9`).
- "Espia 1 de 3" some em 1,2 s quando se acerta a seguinte.
- A chuva de baixo continua contando em outra região, depois da viagem pelo olho-d'água (`85-vila.js:161`).
- Peixes do cardume com poucas faces quando vistos de perto (`e_card3.jpg`).
- A areia da vila tem ondas que lembram veio de madeira (`e_v1.jpg`).
- O título ainda diz "Versão 2.3".

## Ritmo
Tempos do robô, correndo e lendo depressa; uma pessoa leva mais.

| Trecho | Tempo |
|---|---|
| Abertura inteira | 50 s |
| Praia até Baltazar, direto | 16 s |
| Praia até Baltazar, parando em quase tudo | 2 min |
| Primeira conversa com Baltazar | 36 s, 14 caixas |
| Da chegada até o fim da Gota-Guia | cerca de 3 min |
| Teimosa | cerca de 40 s |

Quem corre atravessa a praia sem ver o que há nela.

Sugestões:
1. Virar a câmera de leve para o cardume e para a arca.
2. Partir a primeira conversa de Baltazar em duas.
3. Afastar as lapas das pegadas da ilha, ou acalmá-las durante a leitura.
4. Depois da gota, dizer "nade para fora da coluna".
5. Fazer uma fila para dica, aviso e faixa.

## O que passou
- Abertura pulada em 67 instantes: sempre termina de pé, visível e andando.
- `missoes.py`: 42 de 42, com ordem trocada, morte e recarga no meio. `luta.py`: sem erro de página.
- 1433 pontos junto a colisores da vila, no chão e caindo de 9 m: nenhuma prisão nem queda pelo chão. Os 82 "jogada longe" começavam dentro de casas ou do farol.
- Gravidade virada em 12 lugares (pórtico, oficina, banca, poço, altar, sob ilha e Teimosa): volta sempre ao chão.
- Chuva de baixo com interior, viagem e recarga; salvar dentro da Vigília e recarregar; novo jogo depois do final: certos.
- Duas rodadas de cerca de 30 min simulados ao acaso: zero erro, zero NaN, listas estáveis. A maior parte foi no ar e no mar, com só 10 danos na segunda; valem para estabilidade, não para combate.
- Casco, Capitão, Gêmeos, Maré e Moreia: completos. O final "solta" foi visto inteiro; o "segura" só pela regressão. A Moreia foi por roteiro; os outros, por robô que esquiva com precisão de quadro, então os tempos não medem dificuldade.
- `regressao.sh`: sem erros.
- Toque real a 844x390: analógico, correr, dois dedos e os botões Golpe, Pular, Esquiva, Avesso, Defesa, Virar e Curar.
- Menus nas quatro resoluções: nenhum botão cortado na largura.

## Desempenho (parcial, contra a 2.3)
| Medida | 2.3 | Agora |
|---|---|---|
| Vila, triângulos | 1,84 mi | 2,03 mi (+10,1%) |
| Vila, chamadas | 235 | 266 (+13%) |
| Lógica por quadro | 0,69 ms | 1,14 ms |
| Memória | 97 MB | 157 MB |
| Carregamento | 5,0 s | 7,8 s |

A vila passa do limite de 10%. Tempo e lógica foram medidos com a máquina possivelmente dividida com outro agente.

## Notas
| Item | 2.3 | Agora | Por quê |
|---|---|---|---|
| Gráficos | 5 | 7,5 | Céu e contraste mudaram de patamar; rosto escuro, recife e noite da vila seguram |
| Texturas | 4 | 7 | Rocha, coral e chão muito melhores; farol e areia da vila ainda não |
| Animação | 6,5 | 7 | Moradores com gestos próprios; poeira e Pingo atrapalham. Avaliada só por fotos |
| Diversão | 5 | 6,5 | Há o que fazer, mas o melhor passa fora da tela e A1 a A3 irritam |
| História | 6 | 8 | Mistério concreto e vozes distintas; a conversa de Baltazar é longa |
| Som | sem nota | sem nota | Ninguém ouviu; só se sabe que não gera erro |
| Estabilidade | 8 | 8,5 | Nenhum erro de página nos testes |
| Desempenho | 6,5 | 5,5 | Mais pesado em tudo; sem FPS de aparelho real |

As notas da 2.3 vêm das fotos de antes, dos 20 problemas e das medidas, não de uma partida completa nela. Abaixo de 8, voltam ao responsável: gráficos, texturas, animação, diversão e desempenho.

## Não testado
- Saves gerados de verdade na 2.3 e na 2.1: o teste parou por erro do meu roteiro. Só passaram dois saves escritos à mão, um antigo e um com missões estragadas.
- A lista maior de saves estragados.
- Botões de toque Item, Arpão, Mapa, Pausa e Falar.
- Controle simulado, fora a virada com LB da regressão. Teclado, só andar.
- Procura automática de peças flutuando ou enterradas; objetos físicos empurrados contra missões.
- Casa da Zefa e farol deitado: entrar e sair funciona, a aparência não foi conferida.
- Pegadas inteiras sem teleporte: as lapas derrubaram o robô. A missão passa em `missoes.py`, com teleporte.
- A primeira luta chegando a pé.
- Som ouvido, FPS em celular e PC reais, APK.
