![Capa de O Mar de Cima](imagens/capa.png)

# O Mar de Cima

Jogo 3D original de ação e aventura em mundo aberto, em português. O oceano subiu e virou céu, preso por três correntes gigantes. Você é Iúna, a quem a gravidade obedece, e precisa descobrir quem ergueu o mar.

## Baixar

Na [versão 1.0](../../releases/tag/v1.0):

- **O-Mar-de-Cima.apk**: Android 8 ou mais novo.
- **O-Mar-de-Cima.html**: PC ou celular. Abra no navegador, funciona sem internet.

## O que tem no jogo

- Virar a gravidade a qualquer momento: cair para cima, andar embaixo das ilhas suspensas e nadar no céu
- Arpão para se puxar até aros, inimigos e baleias
- Combate com sequência de golpes, aparo, esquiva que desacelera o tempo e quebra de postura
- Quatro regiões, quatro lutas contra chefes, páginas de diário e dois finais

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

## Como o projeto é montado

- `src/`: código do jogo. `npm i three@0.160.0 esbuild meshoptimizer` e depois `node src/montar.mjs` geram o `index.html` (tree shaking do three.js e modelos comprimidos).
- `blender/novo/`: modelos da reforma visual, com os `.blend` e os scripts. `python3 faz.py iuna 2048` e `python3 cenario.py todos` recriam cada um; `exporta_novos.py` põe no jogo.
- `modelos-glb/` e `texturas/`: os mesmos modelos exportados e as texturas pintadas.
- `docs/`: inventário, guia visual, desempenho, conferência de qualidade e fichas de cada modelo.
- `blender/`: modelos 3D gerados por script. `python3 construir.py` (precisa do módulo `bpy`) recria `modelos.json` e `modelos.b64`; em seguida, `node blender/niveis.mjs . node_modules` cria os níveis de detalhe. Depois do `construir.py`, rode `blender/novo/exporta_novos.py`.
- `ferramentas/offline.py`: gera a versão de arquivo único.
- `android/`: aplicativo Android. O APK é gerado pelo GitHub Actions a cada envio.

## Créditos de terceiros

[three.js](https://threejs.org) (licença MIT). Fontes Forum e Alegreya Sans (SIL Open Font License).
