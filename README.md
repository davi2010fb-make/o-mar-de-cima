![Capa de O Mar de Cima](imagens/capa.png)

# O Mar de Cima

Jogo 3D original de ação e aventura em mundo aberto, em português. O oceano subiu e virou céu, preso por três correntes gigantes. Você é Iúna, a quem a gravidade obedece, e precisa descobrir quem ergueu o mar.

[![Assista ao trailer](imagens/trailer.jpg)](trailer/trailer-o-mar-de-cima.mp4)

## Baixar

**[Baixar o APK para Android](../../releases/latest/download/O-Mar-de-Cima.apk)** (Android 8 ou mais novo)

**[Baixar para PC ou navegador](../../releases/latest/download/O-Mar-de-Cima.html)** (abra o arquivo no navegador, funciona sem internet)

Os dois links baixam sempre a versão mais recente. As anteriores ficam em [Versões](../../releases).

Para instalar o APK, abra o arquivo baixado e permita a instalação de fontes desconhecidas quando o Android pedir. Ele entra por cima da versão 1.2 ou mais nova e mantém o save. Versões mais antigas precisam ser desinstaladas antes, e o save delas se perde.

## O que tem no jogo

- Virar a gravidade a qualquer momento: cair para cima, andar embaixo das ilhas suspensas e nadar no céu
- Arpão para se puxar até aros, inimigos e baleias
- Combate com sequência de golpes, aparo, esquiva que desacelera o tempo e quebra de postura
- Campanha em cinco atos e 22 passos, com dois finais
- Cinco masmorras, catorze lugares menores para entrar e nove chefes
- Mar de cima para explorar: rios de viagem rápida, Feira Parada, Bosque de Algas, Redemoinho e Farol Virado
- A Tona, em cima de tudo: barco à vela, céu aberto, uma tempestade parada e uma ilha que respira
- Quatro Quartos de Ninar, cada um com um quebra-cabeça que só existe ali
- Mais de trinta missões, que aparecem como rumores conforme a história anda
- Pesca para cima, cozinha, coletas e trocas
- Inventário com a Iúna em 3D: 5 armas que mudam o combate, 4 roupas, adornos, preparo de itens, atalhos e conjuntos
- Mapa em relevo com névoa de exploração, marcas próprias, rota, filtros e minimapa opcional
- Nove olhos-d'água para viajar entre regiões pelo oceano no céu
- Três vagas de save e opções de imagem, câmera, teclas, controle, som e leitura

![A Tona](docs/conteudo/tona.jpg)

![Quartos de Ninar](docs/conteudo/quartos.jpg)

![O mar de cima](docs/conteudo/mar-de-cima.jpg)

Lista completa do que mudou: [notas da versão](docs/notas-da-versao.md). Andamento: [PROGRESSO.md](PROGRESSO.md).

## Controles

| Ação | Teclado e mouse | Joystick | Toque |
|---|---|---|---|
| Andar / câmera | WASD / mouse | analógicos | polegar esquerdo / arrastar à direita |
| Virar a gravidade | F | LB | Virar |
| Arpão | G ou roda | RT | Arpão |
| Golpe | clique | X | Golpe |
| Avesso (no ar, meteoro) | botão direito | RB | Avesso |
| Defesa e trava | Q | LT | Defesa |
| Esquiva | Ctrl | B | Esquiva |
| Pular / salto duplo | Espaço | A | Pular |
| Curar / usar | R / E | ↑ / Y | Curar / Usar |
| Atalhos de item | 1 a 4 | ← troca, → usa | botão do item (deslize para trocar) |
| Mapa / inventário / missões | M / I / O | Select e LB/RB | Mapa, ou Pausa |
| Pausa | Esc | Start | Pausa |

Teclas e botões podem ser trocados em Opções.

## Como o projeto é montado

- `src/`: código do jogo. `npm i three@0.160.0 esbuild meshoptimizer` e depois `node src/montar.mjs` geram o `index.html` (tree shaking do three.js e modelos comprimidos).
- `blender/novo/`: modelos da reforma visual, com os `.blend` e os scripts. `python3 faz.py iuna 2048` e `python3 cenario.py todos` recriam cada um; `exporta_novos.py` põe no jogo.
- `modelos-glb/` e `texturas/`: os mesmos modelos exportados e as texturas pintadas.
- `docs/`: inventário, guia visual, desempenho, conferência de qualidade e fichas de cada modelo.
- `blender/`: modelos 3D gerados por script. `python3 construir.py` (precisa do módulo `bpy`) recria `modelos.json` e `modelos.b64`; em seguida, `node blender/niveis.mjs . node_modules` cria os níveis de detalhe. Depois do `construir.py`, rode `blender/novo/exporta_novos.py`.
- `ferramentas/offline.py`: gera a versão de arquivo único.
- `android/`: aplicativo Android. O APK é gerado pelo GitHub Actions a cada envio. Na `main`, sai uma versão com o número de `android/app/build.gradle`; na `modelos-novos`, atualiza a prévia.

## Créditos de terceiros

[three.js](https://threejs.org) (licença MIT). Fontes Forum e Alegreya Sans (SIL Open Font License).
