# Inventário dos modelos

Medido antes da reforma. Todos ficam em `modelos.json` (índice) e `modelos.b64` (geometria). Nenhum tinha textura própria: usavam cor por vértice e uma folha genérica de acabamento, um material por peça.

| Modelo | Onde aparece | Triângulos | Animação | Colisão | Problema | Prioridade | Situação |
|---|---|---|---|---|---|---|---|
| `iuna` | todo o jogo | 39.124 | corpo completo, tecido e trança | cápsula | mãos e rosto simples, sem textura própria | 1 | refeito: 49.596 |
| `baltazar` | vila | 21.590 | rotina de conversa | cilindro | mesmo corpo dos outros, roupa genérica | 1 | refeito: 35.680 |
| `casa0` | vila | 4.520 | não tem | caixas | caixa com ripas, sem identidade | 1 | refeita: 37.704 |
| `sabre` | mão da Iúna | 872 | segue a mão | arco do golpe | poucos detalhes, sem textura | 2 | etapa 3 |
| `arpao` | manopla | 110 | corda e recuo | raio | muito simples | 2 | etapa 3 |
| `ferro` | mão de inimigos | 226 | segue a mão | arco do golpe | muito simples | 2 | etapa 3 |
| `lia` | vila | 20.804 | rotina de conversa | cilindro | divide o corpo com Caíque | 2 | etapa 4 |
| `caique` | vila | 20.804 | rotina de conversa | cilindro | divide o corpo com Lia | 2 | etapa 4 |
| `afogado` | acampamentos | 16.430 | completa | cilindro | sem textura própria | 2 | etapa 5 |
| `arpoador` | acampamentos | 16.494 | completa | cilindro | variação do afogado | 2 | etapa 5 |
| `capitao` | chefe, navio | 16.968 | completa | cilindro | abaixo do orçamento de chefe | 2 | etapa 5 |
| `mare` | chefe final | 32.362 | completa, três fases | cilindro | abaixo do orçamento de chefe | 2 | etapa 5 |
| `casco` | chefe, leste | 12.952 | pernas com IK | cilindro | abaixo do orçamento de chefe | 2 | etapa 5 |
| `baiacu` | céu e mar | 1.940 | incha | esfera | simples | 3 | etapa 5 |
| `baleia` | mar de cima | 5.612 | nado | superfície montável | pouco detalhe de perto | 3 | etapa 5 |
| `peixe` | mar | 32 | cardume | não tem | 32 triângulos | 4 | etapa 5 |
| `medusa` | guia e ambiente | 640 | pulsa | não tem | aceitável de longe | 4 | etapa 5 |
| `casa1` | vila | 4.344 | não tem | caixas | mesma linguagem da casa antiga | 2 | etapa 6 |
| `farol_grande` | vila | 1.862 | não tem | cilindro | listras com relevo repetido, porta chapada | 2 | etapa 6 |
| `farol` | checkpoints | 490 | chama | cilindro | simples | 3 | etapa 6 |
| `navio` | oeste | 3.054 | não tem | caixas | casco simples | 2 | etapa 6 |
| `costelas` | norte | 10.000 | não tem | caixas | sem textura | 3 | etapa 6 |
| `barco` | praia | 2.394 | não tem | caixa | simples | 3 | etapa 6 |
| `varal` | vila | 620 | não tem | não tem | parado no vento | 3 | etapa 6 |
| `elo` | correntes | 1.152 | balanço | caixas | sem textura | 3 | etapa 6 |
| `base_ancora` | âncoras | 1.252 | não tem | cilindro | sem textura | 3 | etapa 6 |
| `argola` | pontos de arpão | 384 | gira | esfera | simples | 4 | etapa 6 |
| `chama` | faróis | 80 | ondula | não tem | simples | 4 | etapa 6 |
| `coral0` | recife e campos | 2.300 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `coral1` | recife e campos | 2.520 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `coral2` | recife e campos | 1.824 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `coral3` | recife e campos | 1.100 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `alga` | todos os biomas | 350 | vento | não tem | geometria básica | 3 | etapa 7 |
| `rocha0` | todos os biomas | 300 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `rocha1` | todos os biomas | 300 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `rocha2` | todos os biomas | 300 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `concha` | recife e campos | 848 | não tem | cilindro | geometria básica | 3 | etapa 7 |
| `anemona` | todos os biomas | 758 | vento | não tem | geometria básica | 3 | etapa 7 |

## Modelos novos nesta etapa

| Modelo | Triângulos | Onde aparece | Física |
|---|---|---|---|
| `mangue` (mangue-lanterna) | 21.736 | vila e prado, 18 árvores no máximo | colisão no tronco, copa no vento |
| `caixote` | 3.830 | vila, farol, praia | 34 kg, tomba, empilha, boia |
| `barril` | 3.174 | vila, farol, praia | 42 kg, rola, boia |
| `anfora` e `cacos` | 1.824 e 1.460 | vila, farol, praia | 9 kg, quebra em 9 pedaços prontos |
| `poste_lampiao` | 3.054 | vila e trilha | lampião balança com vento, esbarrão e golpe |
| `bau` | 6.186 | vila e praia | tampa com peso |
