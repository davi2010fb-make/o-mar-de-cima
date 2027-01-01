# Créditos e licenças

## Próprio do projeto
| Parte | Origem |
|---|---|
| História, personagens, falas, canção de ninar (letra e melodia) | escritas para este jogo |
| Modelos 3D | gerados por script no Blender (`blender/`) e exportados em `modelos.json`, `modelos.b64` e `modelos-glb/` |
| Texturas (`texturas/`) | pintadas por script no Blender; as do cenário e do céu são geradas por código |
| Animações | calculadas em código (`src/55-animacao.js`, `src/56-corpovivo.js`) |
| Sons, vozes e música | sintetizados por código, em tempo real, com WebAudio (`src/40-efeitos.js`, `src/41-foley.js`) |

**Som:** não existe nenhum arquivo de áudio no jogo. Não há gravação, amostra, banco de sons, voz de pessoa real nem voz gerada por serviço. A cantora e o murmúrio dos moradores são osciladores e ruído filtrado; não imitam ninguém. A melodia da canção é original e a música do jogo é feita dela.

## Bibliotecas dentro do jogo
| Biblioteca | Versão | Autoria | Licença |
|---|---|---|---|
| [three.js](https://threejs.org) | 0.160.0 | three.js authors | MIT |
| [meshoptimizer](https://github.com/zeux/meshoptimizer) (só na preparação dos modelos) | 1.3.0 | Arseny Kapoulkine | MIT |

A licença MIT pede que o aviso de direitos acompanhe as cópias. O aviso do three.js:

> The MIT License. Copyright © 2010-2023 three.js authors. Texto completo em https://github.com/mrdoob/three.js/blob/r160/LICENSE

## Fontes
| Fonte | Autoria | Licença | Onde entra |
|---|---|---|---|
| Forum | Denis Masharov, 2011 | SIL Open Font License 1.1 | títulos |
| Alegreya Sans (500, 700, 800) | The Alegreya Sans Project Authors, Huerta Tipográfica, 2013 | SIL Open Font License 1.1 | textos |

As duas vão embutidas no `index.html`, a partir dos pacotes `@fontsource/forum` 6.0.0 e `@fontsource/alegreya-sans` 6.0.1. A OFL permite embutir e distribuir junto do jogo; não permite vender as fontes sozinhas. Palatino e Trebuchet MS aparecem só como reserva: se existirem no aparelho, são usadas de lá, e não vão no jogo.

## Ferramentas (não vão no jogo)
| Ferramenta | Uso | Licença |
|---|---|---|
| Blender | modelos e pinturas | GPL (não atinge o que se cria com ele) |
| esbuild 0.28.2 | montagem do `index.html` | MIT |
| Playwright, NumPy, SciPy, Matplotlib, FFmpeg | testes e medições | livres |

## Android
O aplicativo (`android/`) é uma janela WebView própria, sem biblioteca de terceiros declarada em `android/app/build.gradle`. O ícone é do projeto.

## Trailer
Trilha e efeitos do trailer compostos e sintetizados por código em `ferramentas/trailer/trilha.py`, sem amostras de terceiros. O tema é a canção de ninar original do jogo.
