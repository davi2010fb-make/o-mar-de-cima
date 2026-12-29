# Parte 1: protagonista e câmera

Medido a 60 passos por segundo com um roteiro fixo (parada, andar, correr, frear, meia-volta, disparar, curva, pular, golpear, esquivar) na versão antiga e na nova, e conferido quadro a quadro em tiras de imagens.

## O que estava errado antes

| Movimento | Defeito encontrado |
|---|---|
| Andar e correr | cadência de 236 a 272 passos por minuto; joelho com tranco quando o pé tocava o chão; quadril subia e descia fora de fase; pé escorregava |
| Curva | quase sem inclinação (cerca de 3 graus) |
| Meia-volta | pés deslizando até 3,8 m/s |
| Frear | parava de pernas abertas e arrastava os pés por mais de 1 s |
| Pular e cair | uma pose só na subida e outra na queda, congeladas; pouso igual para qualquer altura |
| Esquiva | velocidade em degrau; ataque apertado durante a esquiva se perdia |
| Trocas de ação | a pose nova começava parada, sem continuar o movimento anterior |
| Trança e cachecol | aceleravam cerca de 20 vezes na parada de impacto; voavam na horizontal até andando devagar |
| Espada, bolsas, brincos | rígidos |
| Câmera | parede medida em degraus de meio metro, o que causava saltos; aproximação brusca ao pousar; tremor congelava no impacto; postes finos empurravam a câmera |
| Som | um único ruído por passo, três pisos, pouso sempre de pedra |

## O que mudou, e onde

- `56-corpovivo.js` (novo): marcha com cada pé preso a um ponto do mundo, passada conforme a velocidade, inclinação na curva, transição que herda a velocidade, degrau e ladeira, respiração por fôlego; física de fita com cápsulas do corpo; pêndulos para espada, bolsas, dente e brincos.
- `55-animacao.js`: salto em quatro tempos com a perna que saiu por último, freada, pouso em três pesos.
- `60-heroina.js`: fila de comandos de 0,18 s, salto até 0,12 s depois da beirada, giro por mola, esquiva contínua, ladeira íngreme, queda rápida que não atravessa plataforma; câmera refeita.
- `41-foley.js` (novo): passos em 7 pisos, roupa, pouso, freada e vento, tudo sintetizado no jogo.
- `40-efeitos.js`: poeira por passo e por pouso na cor do piso.
- `95-testes.js` (novo): Área de Testes.

História, missões, mapa e formato do save não mudaram.

## Origem e licença dos sons

Todos os sons desta parte são gerados por código no próprio jogo. Nenhum arquivo de áudio foi baixado. Autoria original do projeto.

## Versão 1.2, depois da opinião do jogador

O jogador viu pernas tortas e abertas e corpo travado. Estava certo: a conferência anterior olhava quase só de lado.

- Distância lateral entre os pés andando: de 20 para 14 a 15 cm. Entre os joelhos: de 25 para 16 cm. Com a espada na mão, o pior caso, os joelhos foram de até 39 para 17 cm. Medido com `cmp.py`, entre os ossos.
- Quadril e ombros giram e inclinam em sentidos opostos; cada passo varia um pouco.
- Tronco, cabeça, braços e mãos seguem por molas: chegam com atraso e passam um pouco do ponto.
- Cabeça e ombros entram na curva antes do quadril.
- Parada: o peso troca de perna a cada 3 a 6 segundos e o corpo responde.
- Defesa em postura de luta, sem tapar o rosto.

## Versão 1.3: corrida refeita

Medido com `ferramentas/medir-corrida.py` (antes → agora).

| | Corrida | Corrida máxima |
|---|---|---|
| Inclinação do corpo a partir do tornozelo | 1,5° → 9,5° | 0° → 16° |
| Inclinação do tronco | 5° → 10° | 12° → 18° |
| Cotovelo, braço à frente | 90° → 75° | 81° → 72° |
| Cotovelo, braço atrás | 123° → 103° | 115° → 103° |
| Tempo com os dois pés no ar | 39% → 46% | 56% → 59% |

- Arrancada inclina até 16°; freada do disparo joga o corpo 16° para trás; curva fechada inclina até 18° para dentro.
- Subida aumenta a inclinação, descida reduz. A cabeça compensa e fica no prumo.
- Parar da corrida normal agora tem passo de freio, com pouca poeira e sem som de derrapada.
- Correr com a espada: braço direito para trás com a lâmina baixa, braço esquerdo livre.
- Parada: joelhos deixaram de ficar dobrados o tempo todo.
- Não existe escudo no jogo, então não há variação com escudo.
- Resposta do controle igual à anterior.
