# Progresso da expansão de conteúdo

Plano completo e mapa por região: [docs/conteudo/plano.md](docs/conteudo/plano.md)

## Pronto (versão 2.2): região modelo, Cemitério de Navios
- **Motor de interiores** (`src/98-interiores.js`): salas descritas em tabela, porta com animação, tela que escurece, conferência de chão antes de devolver o controle, saída na mesma porta, mundo de fora retirado da cena, mapa interno, ponto de descanso, atalho, tudo salvo. Se o interior falhar ao carregar, o jogador volta para a porta.
- **Masmorra A Vigília**: 12 salas, água presa que sobe ou desce com o sino, 1 item novo (Badalo), 1 chave, 1 atalho, 2 segredos, chefe Moreia-Sineira em 3 fases.
- **Interiores menores**: Farol Deitado (luz e espelhos) e Casa de Zefa (som).
- **Missões**: 1 principal (O sino que não cala) e 3 secundárias (Carta para ninguém, Batidas no casco, O farol que caiu), duas delas com escolha que muda o mundo.
- **Inimigos**: craqueiro, lume, cordame.
- **Itens**: Badalo, Croque, Casaco do Sineiro, Isca de Lume, Coração da Moreia, Barrilete de Breu, breu, cabo vivo.
- **Mapa**: posto com Tomé, acampamento largado, jangada, 5 boias-sino, 4 mastros de referência, 4 grupos de inimigos.
- **Diário**: cada passo se confere pelo estado do jogo, então fazer fora de ordem não trava a missão.

## Pronto (versão 2.3): Gota-Guia, o minimapa como item
- Missão **A gota que lembra**, na Vila da Quilha, logo depois de falar com Baltazar: Lia, aro embaixo da ilha suspensa, gota no mar de cima, volta para Lia.
- Prêmio permanente **Gota-Guia**: liga o minimapa, aparece no cinto da Iúna e nos itens-chave. Sem ela só existe a bússola.
- O minimapa agora funciona também dentro dos interiores e mostra só as salas já visitadas.
- Saves antigos que já usavam o minimapa recebem o item sozinhos.

## Pronto (versão 2.4): Rodada 1 de melhorias com agentes
Trecho da abertura até a Gota-Guia, a vila e a primeira luta. Detalhes em `docs/rodadas/`.
- **Gráficos**: oceano no céu refeito, luz, sombras e horários. **Texturas**: chão, capim, rochas, corais, 17 peças da vila.
- **Animação**: golpes com peso, rostos, gestos, câmera que vê através dos objetos. **Som**: canção, 10 ambientes, vozes, música adaptativa.
- **História**: abertura nova, falas por progresso, 6 vestígios, `docs/conteudo/historia.md`. **Conteúdo**: vila habitada, 4 vizinhos, 2 missões, 3 acontecimentos, chuva de baixo, lapa-do-avesso.
- **Desempenho**: vila de 235 para 149 desenhos e de 1,84 para 1,28 milhão de triângulos na qualidade alta; escolha automática de qualidade e medidor de FPS nas Opções.
- **Testes**: nenhum defeito crítico; os 5 altos e 7 médios corrigidos pelo Supervisor.

## Pronto (versão 2.5): Rodada 2
- Mais luz nas sombras e nos paredões, em todas as qualidades; recife mais claro.
- Farol em tábuas pintadas, pedras soltas e esponjas refeitas, peças da vila melhores no celular.
- Final "soltar" reencenado: as duas no quadro, a mãe sobe e o mar desce. Iúna e Maré mais afastadas antes da escolha.
- Primeira conversa com Baltazar mais curta; chuva de baixo para ao sair da região; botões e dicas somem na conversa.
- Conferidos: botão A pula cena, dica acima da barra do chefe, noite mais escura que o dia.

## Pronto (versões 2.6 e 2.6.1): Rodada 3, Floresta de Coral
Detalhes em [docs/conteudo/regiao-2-coral.md](docs/conteudo/regiao-2-coral.md).
- **Masmorra O Pulmão**: 9 salas vivas que inspiram e expiram, respiros que sobem, vento que empurra, 5 pranchetas de Ciro, 1 atalho, 1 bolso secreto e o chefe **O Engasgo** em 3 fases.
- **Interiores menores**: Ninho das Medusas (levar três filhotes à mãe sem lutar) e Estufa de Lia (canos e água).
- **Missões**: 1 principal (O fôlego preso, com escolha sobre o elmo) e 3 secundárias. Duas deixam correntes permanentes no mapa.
- **Inimigos**: bufo, ouriço e falsa-pérola. **Itens**: 11, com o Véu de Água-Viva para planar.
- Paredes orgânicas no motor de interiores, sem custo maior que o da vila.

## Pronto (versão 2.7): Rodada 3, Espelho de Sal
Detalhes em [docs/conteudo/regiao-3-sal.md](docs/conteudo/regiao-3-sal.md).
- **Masmorra A Salina do Avesso**: 7 salas de duas faces. Virar a gravidade em cima de um espelho leva ao reflexo, e o que muda lá muda em cima. Chefe **O Carrega-Cidade** em 3 fases.
- **Interiores menores**: Casa da Fotógrafa e Observatório.
- **Missões**: 1 principal (O que a lembrança muda, com escolha) e 3 secundárias.
- **Inimigos**: garça de vidro, estalo e boneco de sal. **Itens**: 9.

## Pronto (versões 2.8 e 2.8.1): Rodada 3, Prado das Quilhas
Detalhes em [docs/conteudo/regiao-4-prado.md](docs/conteudo/regiao-4-prado.md).
- **Masmorra As Raízes**: 7 salas de pratos e contrapesos. De pé você empurra o prato para baixo; de cabeça para baixo, para cima. Chefe **A Cepa** em 3 fases, lutada também no teto.
- **Interiores menores**: Moinho Velho (subir por rodas em movimento) e Estábulo (chegar perto sem assustar).
- **Missões**: 1 principal (O peso de ficar, com escolha) e 3 secundárias, uma delas uma corrida contra o tempo.
- **Inimigos**: toupeira-broca, besouro de pedra e mariposa de seiva. **Itens**: 8.
- **Câmera**: dentro dos interiores ela não entra mais no corpo do chefe nem sai das paredes. Clarão ao acertar chefes ficou mais fraco.

## Pronto (versão 2.9): Rodada 3, fim do Cemitério de Navios
- **Pesca para cima**: 5 pesqueiros, 6 peixes, um deles só de noite. **Cozinha**: 4 panelas, 5 pratos com efeito de 5 minutos.
- **Chefe opcional Boca-de-Lampião**, fora dos interiores, chamado pela linha. **Inimigo** Anzol, que desce do mar e levanta quem passa embaixo.
- **Correio dos Afogados**: interior novo, triagem de 5 cartas pelas pistas e entrega a 4 moradores.
- **4 missões**: pesca, cozinha, o rei da poça e as cartas.
- Moinho, Observatório, Casa da Fotógrafa e Estábulo com material e cor próprios. Luz dentro dos navios abertos. A porta some quando fica na frente da câmera (no Correio ainda sobra uma peça na frente ao entrar).

## Pronto (versão 3.0): Rodada 4, campanha e acabamento
- **Campanha**: o robô passou da conversa com Baltazar às três âncoras, à Maré e à escolha, com a vida normal de quem começa, em dois níveis de habilidade. Ele foi levado de um lugar ao outro, não andou o caminho.
- **Equilíbrio**: a primeira âncora durava de 166 a 224 s e matava duas vezes; agora dura de 79 a 114 s. Os capitães, fáceis demais, ganharam vida conforme a ordem em que você os enfrenta.
- **Câmera**: a entrada de seis interiores mostra a sala inteira; a porta não fica mais na frente.
- **Cenário**: paredes vivas sem mancha repetida, casco dos navios mais claro, brilho nas pistas ainda não lidas da praia e da trilha.

![Rodada 4](docs/conteudo/rodada-4.jpg)

## Pronto (versão 3.1): campanha em cinco atos e mar de cima
- **Campanha** "Quem ergueu o mar": de 5 para 22 passos, em cinco atos. As quatro masmorras entram na história; cada âncora só parte depois que o lugar doente da região é curado. Detalhes em [docs/conteudo/campanha.md](docs/conteudo/campanha.md).
- **Secundárias liberadas aos poucos**: 17 missões aparecem como rumor conforme a história anda.
- **Mar de cima** (`src/99-zzzzz-mar.js`): 4 rios de viagem rápida nos dois sentidos, 18 bolhas de ar, Feira Parada com loja de 4 melhorias, Bosque de Algas, Redemoinho, Farol Virado, Barco das Seis e Dez, cardumes que fogem, arraias e o Sombrio.
- **Save**: progresso do mar guardado; saves da 3.0 entram no passo certo da campanha.

## Pronto (versão 3.2): segundas partes e missões do mar
- Sete missões novas em `src/99-zzzzzz-depois.js`, todas liberadas como rumor: `ninho2`, `respiros2`, `fotos2`, `ceu2`, `povo2`, `fregues`, `baleia2`. Cada uma deixa uma mudança no mundo. As segundas partes são missões separadas, para não mexer em saves antigos.
- Cinco modelos novos em `blender/depois.py`.
- Algas encolhem entre a câmera e Iúna. A rota do mapa evita os cascos dos navios.
- Testado por robô: as sete missões do começo ao fim e depois de recarregar o save, campanha de 22 passos, caminho da campanha a pé (506 s, sem travar), 42 testes de missão, chefes da história, saves antigos.
- Notas: missões 8, mundo que reage 8,5, mar de cima 8,5, câmera no Bosque 8.

## Pronto (versão 3.2.5): revisão completa e campanha fechada
- Robô `toda.py`: novo jogo até a despedida num save só, salvando e recarregando entre as etapas. Viaja por teletransporte entre os pontos; o caminho a pé é conferido à parte por `h7.py` (19 trechos, 492 s, todos chegam).
- Robô de entradas ao acaso em 34 lugares, 14 interiores e 152 botões dos menus.
- Corrigido: entrar no morro pulando; rota por barrancos (`degrau` e `ajustaRota` em `96-mapa.js`); seta da casa de Inês; ordem dos passos da Vigília; "libre" num texto.
- Novo: "Ver o outro final" (`outroFinal` em `80-lugares.js`). O save guarda o final antigo até o novo terminar.
- Moreia-Sineira: vida de 760 para 660.
- Busca por buracos sem saída no mapa: nenhum.
- Notas: campanha 9, rota do mapa 9, chefes 8,5.

## Pronto (versão 3.3): salas de chefe e praia da queda
- Modelos em `blender/praia.py`. Sem colisão nas peças de parede, para não mudar as lutas.
- Missão `carga` e abrigo em `src/99-zzzzzzz-praia.js`. Aparece desde o começo, antes de Baltazar.
- Campanha inteira refeita pelo robô com o final "segurar junto"; 19 trechos a pé; 42 testes de missão; saves antigos.
- Custo das salas de chefe: até 122 chamadas e 205 mil triângulos na qualidade alta.
- Notas: salas de chefe 8,5, praia 8, navios por dentro 8.

## Pronto (versão 4.0): A Tona
- Modelos em `blender/tona.py`. Código em `src/99-zzzzzzzz-tona.js` (região, barco, puzzles), `-ventos.js` (Torre e Galo), `-sombrio.js`, `-tona2.js` (Temporal, Vovó, regata) e `-quartos.js`.
- Missões novas: `tona`, `ventos`, `temporal`, `vovo`, `regata`, `olhos` e `quartos`.
- Mar de cima: a superfície desenhada fica plana perto da câmera e a saída do mar usa a mesma altura.
- Sons medidos com analisador (pico, energia e faixa). Nada estoura. Ninguém ouviu ainda.
- Robô: campanha inteira num save só com os dois finais (um em cada rodada), 19 trechos a pé, 42 testes de missão, saves antigos, todas as missões novas do começo ao fim, 14 pontos de subida para a Tona e botões ao acaso nos lugares novos.
- Custo: Tona até 60 chamadas e 228 mil triângulos na qualidade alta; quartos até 26 chamadas.
- Notas: Tona 8,5, Torre 8, Temporal 8,5, Vovó Casco 8,5, regata 8, quartos 8,5, Sombrio 8, sons 8 (sem ouvir).

## Pronto (versão 4.0.1): quartos e vida na Tona
- Papel de parede desenhado em código em `src/99-zzzzzzzzzzzz-quartos.js`; bichos, marinheiros e a missão `guia` em `-vida.js`.
- Robô: campanha inteira, missões da Tona, quatro quartos, saves antigos e botões ao acaso, sem erro.
- Custo: quartos até 80 chamadas e 176 mil triângulos na qualidade alta; Tona até 60 chamadas na média.
- Notas: quartos 9, vida na Tona 8,5, O barco sem dono 8,5.

## Pronto (versão 4.0.2): revisão dos sons
- Rugido por matéria do corpo (`GARG`), variações de acerto, ambiente e música dos quartos, piso certo nos lugares fechados e na Tona.
- Medido com analisador (`ferramentas/testes/som5.py`): picos entre 0,46 e 0,63, sem estourar. Ninguém ouviu ainda.
- Nota: 8 (sem ouvir).

### Defeitos conhecidos
- Notas dadas por quem fez o trabalho, sem um segundo testador.
- Dificuldade das lutas e dos quebra-cabeças novos não medida com uma pessoa.
- Os testes antigos `u3` e `u4` pulam a campanha e por isso não chegam mais aos chefes; `camp.py` cobre essas lutas.

## Próximo passo
Ouvir a opinião sobre a 4.0 e ajustar. Depois: as partes que faltam dos pedidos antigos.

## Ainda falta na região modelo (para chegar ao total do pedido)
- 1 a 3 interiores menores, 2 a 5 missões secundárias, 1 a 3 inimigos, 1 chefe opcional, pesca e cozinha.

## Não testado
Celular de verdade, controle de verdade, som ouvido por alguém, quadros por segundo em aparelho real, dificuldade com uma pessoa jogando.
