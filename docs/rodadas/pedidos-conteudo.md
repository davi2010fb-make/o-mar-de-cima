# Pedidos do agente de Conteúdo

Nada disto é obrigatório: o conteúdo funciona sem. Não foi preciso commit de GANCHOS.

## 1. De onde vêm os materiais (`src/94-bolsa.js`)
As lapas-do-avesso e a chuva de baixo também soltam ramo e vidro.
- Texto antigo: `de: 'Cai de quem ronda a Floresta de Coral.'` Texto novo: `de: 'Cai de quem ronda a Floresta de Coral, das lapas e da chuva de baixo.'`
- Texto antigo: `de: 'Cai dos arpoadores e dos capitães.'` Texto novo: `de: 'Cai dos arpoadores, dos capitães e das lapas.'`

## 2. Som (`src/40-efeitos.js`, `src/41-foley.js`)
Hoje usam sons que já existem. Ficariam melhores com voz própria:
| Momento | Som atual | Ideal |
|---|---|---|
| Cardume baixo (`vlPraia`) | `Som.pluma` | muita água passando por cima, da direita para a esquerda |
| Arca caindo | `Som.nota` descendo | assobio de queda, 1,9 s |
| Passos no teto (`vlPassos`) | `Som.passo('agua')` | pé descalço molhado em madeira |
| Lapa arrastando (`prep`) | `Som.range` | pedra raspando |
| Vassoura da Dita | nenhum | palha na areia, a cada 1,5 s, só até 12 m |

## 3. Aviso às Texturas
`v_rede`, `v_cerca` e `v_passarela` perdem fios e tábuas na malha intermediária (o simplificador os achata). Em `85-vila.js` as duas primeiras usam sempre a malha cheia; no lugar da terceira entrou `v_prancha` (`blender/vila2.py`).
