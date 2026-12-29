# Menus: etapas 1 e 2

## Problemas encontrados nas telas antigas

1. Opções abertas no título ficavam por baixo dele: texto cobria texto e os toques iam para o botão errado.
2. No celular, pausa e mapa passavam da tela e não rolavam com o dedo.
3. "Novo jogo" gravava por cima do progresso sem avisar. Só havia um save.
4. Volume, música e sensibilidade não eram alcançados por teclado nem controle.
5. A dificuldade voltava ao normal toda vez que o jogo abria.
6. Com o celular em pé, a Iúna saía da tela de título.
7. As dicas mostravam sempre os nomes do Xbox, mesmo em PlayStation ou Nintendo, e não mudavam ao trocar de aparelho.
8. Dentro do Claude, as letras próprias do jogo dependiam da internet.
9. Na abertura, a legenda falava da baleia, mas ela nunca aparecia.

## Padrão visual

- Ideia: o mar é o teto deste mundo. Abrir um menu faz o mar descer sobre a tela, com a linha d'água embaixo. As opções pendem de uma corrente e um gancho corre até a escolhida.
- Cores: fundo do mar `#031a21`, água `#0c5560`, espuma `#dcf5f0`, lampião `#ffc46b` (escolhido), coral `#ff6f52` (gancho e perigo), maré `#49d9cf` (valores).
- Letras: Forum nos nomes e opções, Alegreya Sans no texto. As duas vão dentro do arquivo.
- Movimento: 0,16 a 0,3 s dentro dos menus; 0,8 s só na passagem do título para o jogo. Quem pede menos movimento no aparelho não vê animações.
- Sons: elo de corrente ao mover, viola ao confirmar e voltar, água ao abrir e fechar.

## Fluxo

```mermaid
flowchart LR
  T[Título] --> C[Continuar] --> J[Jogo]
  T --> N[Novo jogo] -->|há vaga livre| J
  N -->|vagas cheias| V[Escolher vaga] --> K[Confirmar] --> J
  T --> L[Carregar] --> J
  L --> A[Apagar] --> K2[Confirmar] --> L
  T --> O[Opções]
  T --> R[Créditos]
  J <--> P[Pausa]
  P --> M[Mapa]
  P --> O2[Opções]
  P --> B[Controles]
  P --> S[Salvar]
  P -.etapa 3.-> I[Inventário, Missões, Voltar ao título]
```

Voltar sobe sempre um nível: Esc, B ou bola, botão Voltar do Android ou o botão na tela.

## Saves

- Três vagas. O save antigo continua sendo a vaga 1 e abre igual; sem foto, mostra o trecho do mapa.
- Cada vaga guarda foto, lugar, tempo, progresso e data. Save estragado aparece como danificado e pode ser apagado.

## Fora desta entrega

- Sair (no PC): o jogo roda no navegador, que não deixa uma página fechar a própria janela. Entra se houver versão de PC instalável.
