# Expressões e gestos de cena

Tudo em `src/56-corpovivo.js`. Chame sempre protegido: `typeof expressa === 'function' && expressa(...)`.

## `expressa(quem, nome, forca = 1, segundos = 0)`
- `quem`: `'iuna'`, `'Baltazar'`, `'Lia'`, `'Caíque'`, `'Zefa'`, `'Tomé'` (com ou sem acento) ou o próprio objeto do morador.
- `nome`: `neutro`, `triste`, `alerta`, `alivio`, `raiva`, `medo`, `sorriso`, `dor`, `esforco`, `serio`, `curioso`, `aflita`, `surpresa`, `firme`. `neutra` vale o mesmo que `neutro`.
- `forca`: 0 a 1.
- `segundos`: 0 vale até `expressa(quem, 'neutro')`, até outra chamada ou 1,5 s depois de a cena ou conversa acabar.
- Devolve `false` se o nome não existir.
- Mexe em sobrancelhas, pálpebras, cantos da boca, queixo, cabeça e ombros. Sem chamada nenhuma, Iúna e moradores já usam uma expressão automática conforme a situação.

## `moveBoca(quem, segundos)`
Faz a pessoa "falar" em legendas de cena. Nas conversas (`UI.conversa`) isso é automático, pelo nome de quem fala e pelo tamanho do texto. Em `legenda('Iúna', texto, 5)` chame junto `moveBoca('iuna', 3.5)`.

## `gesto(nome)` (só Iúna)
`gesto('sentar')` liga; `gesto(null)` devolve o corpo ao jogo com transição suave. A última pose fica segurada até trocar. Equivale a `G.gestoCena = GESTOS.sentar()`. O jogo não limpa sozinho: **termine a cena com `gesto(null)`**.

| Nome | O que faz | Tempo até a pose final |
|---|---|---|
| `cair` | joelhos cedem, mãos à frente, termina deitada de bruços | 0,95 s |
| `deitada` | já deitada de bruços, respirando (começo de cena) | imediato |
| `levantar` | parte de `deitada`: empurra o chão, ajoelha, fica de pé | 2,6 s |
| `olharCima` | ergue o rosto para o mar | 1,1 s |
| `tocarChao` | um joelho no chão, mão direita na areia | 0,9 s |
| `sentar` | senta no chão, mãos nos joelhos | 1,0 s |
| `abracar` | abraça os próprios braços, com tremor leve | 0,8 s |
| `maoNoPeito` | mão direita no peito | 0,7 s |
| `apontar` | braço direito esticado à frente | 0,45 s |
| `estender` | estende a mão com a palma para cima | 0,6 s |

Encadear: `gesto('deitada')`, depois `gesto('levantar')`, depois `gesto('olharCima')`, por fim `gesto(null)`.

Condições: `P.est = 'chao'` e `P.s = 1`. Para esconder a transição de entrada de `deitada`, ligue-a antes de mostrar o plano.

## Para quem escreve gestos novos
A função recebe `(j, t)`. Além das juntas, aceita `j.pel = [x, y, z]` (desloca o quadril), `j.ik = [1]` (solta os pés do chão, 0 a 1) e `j.raiz = [inclina, sobe]` (deita ou desloca o corpo inteiro).
