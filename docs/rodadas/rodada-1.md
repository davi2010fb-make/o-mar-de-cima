# Rodada 1

Medidas de antes (computador de teste sem placa de vídeo, qualidade alta): carregamento 5,0 s, lógica 0,83 ms por quadro, 109 MB de memória, 195 a 243 chamadas de desenho, 1,3 a 1,85 milhão de triângulos fora dos interiores. FPS em aparelho real não medido.

## O trecho desta rodada (10 a 15 min, vira o padrão de qualidade)
Título → cena de abertura → praia onde Iúna cai (24,492) → trilha → Vila da Quilha (~0,370) → Baltazar (3,362) → Lia (-14,362) e a missão da Gota-Guia: ilha suspensa (-40,300), corrente de água (30,330), mergulho no mar de cima (y=125) → volta à vila → Caíque no farol (-7.5,331) → primeiro grupo de inimigos (-60,268 e 70,300).
Melhore ESSE trecho a fundo. O que for sistema global (céu, shader, animação) naturalmente vale para tudo: não estrague as outras regiões nem os interiores.

## Os 20 problemas, do mais grave ao menos grave (capturas em /home/claude/rodada1/antes/*.jpg — OLHE todas)
1. O dia é claro e amarelo-lavado: chão quase branco, estourado, sem contraste; perde o clima misterioso. (gráficos, texturas)
2. O oceano no céu parece nuvem: sem ondas legíveis, profundidade, cardumes visíveis nem sensação de peso. (gráficos)
3. Capim em lâminas enormes de papel, pálidas, sem raiz nem variação. (texturas)
4. Vila vazia: poucas casas soltas num campo aberto, sem caminhos, cercas, vida. (conteúdo, texturas)
5. Terreno borrado, repetido, com veios brancos que parecem rachadura de luz. (texturas, gráficos)
6. Iúna parada parece boneco: pouca respiração, rosto sem expressão nas cenas. (animação)
7. Personagens NPC têm uma fala fixa e gestos repetidos; pouca voz própria. (história, animação)
8. Abertura curta e explicada pelo narrador; não há queda nem emoção. (história)
9. Rochedos lisos, com listras horizontais esticadas; cachoeiras são faixas azuis chapadas. (texturas)
10. Algas-bambu em blocos quadrados verde vivo, iguais, retas demais. (texturas)
11. Corais magenta de poucas faces, parecem papel dobrado. (texturas)
12. Luz sem direção: quase não há sombra lendo no chão, objetos parecem flutuar. (gráficos)
13. Golpe sem peso visível: contato, recuo e poeira fracos. (animação, som)
14. Pouco a fazer entre praia e vila; 3 min sem acontecimento. (conteúdo)
15. Som igual em quase todo lugar; vozes inexistentes. (som)
16. Entre 1,3 e 1,8 milhão de triângulos na qualidade alta fora dos interiores; carregamento 5 s no computador de teste. (desempenho)
17. Objetivo da missão ambíguo no começo; nada chama o olhar para o faroleiro. (conteúdo)
18. Movimento sem inércia nas viradas e paradas em alguns casos; cotovelos presos. (animação)
19. Objetos da câmera próxima tampam a visão (coral, vigas). (desempenho/animação: câmera em 60)
20. O começo não apresenta nenhum mistério concreto para o jogador perseguir. (história)

## Divisão de arquivos
| Agente | Branch | Arquivos |
|---|---|---|
| 1 Gráficos | r1-graficos | 30, 45, 12 |
| 2 Texturas | r1-texturas | 10, 20, 25, blender, texturas |
| 3 Animação | r1-animacao | 55, 56, 60, 65 |
| 5 História | r1-historia | 80, textos do 99, historia.md |
| 4 Conteúdo | r1-conteudo | 85 (novo), 70, 72 |
| 6 Som | r1-som | 40, 41, CREDITOS.md |
| 7 Desempenho | r1-desempenho | depois de todos |
| 8 Testes | nenhuma | só relatórios |
| 9 Supervisor | modelos-novos | junção, 00, 90 a 98 |
