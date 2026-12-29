# Física de "O Mar de Cima": pesquisa e plano

Linhas citadas referem-se a `/home/claude/mar/src` (lido em 28/12/2026; nada foi editado lá). "(est.)" = estimativa minha, a calibrar em jogo. Nada foi medido nem testado rodando.

## 1. Fontes

Páginas abertas e lidas (por resumo automático do WebFetch):
- [A] Holden, Spring-Roll-Call: https://theorangeduck.com/page/spring-roll-call
- [B] Müller, Kim, Chentanez, cabelo inextensível (Follow-The-Leader): https://matthias-research.github.io/pages/publications/FTLHairFur.pdf
- [C] Macklin, Müller, Chentanez, XPBD: https://matthias-research.github.io/pages/publications/XPBD.pdf
- [D] Verlet com correção de tempo: https://www.gamedev.net/reference/articles/article2200.asp
- [E] Parâmetros do KawaiiPhysics: https://pafuhana1213.github.io/KawaiiPhysics-Portal/en/docs/parameters/physics
- [F] Jakobsen, Advanced Character Physics: https://edelkas.github.io/n/files/bib/jakobsen.pdf
- [G] GPU Gems 3, cap. 16 (vegetação de Crysis): https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html

Só apareceram na busca, **não foram abertas** (leitura futura): Small Steps (https://diglib.eg.org/handle/10.1145/3309486-3340247), água por campo de altura (https://matthias-research.github.io/pages/publications/hfFluid.pdf), interação com água na Frostbite (https://media.contentapi.ea.com/content/dam/eacom/frostbite/files/water-interaction-ottosson-bjorn.pdf). O que digo sobre água, cordas e flutuação vem do meu conhecimento e de [F], não dessas três.

## 2. O que foi aprendido

**Verlet com dt variável [D].** `x' = x + (x - xAnt) * (dt/dtAnt) + a*dt²`. Sem a razão `dt/dtAnt`, o deslocamento do quadro anterior é reaproveitado como se o passo fosse igual: a velocidade é multiplicada por `dtAnt/dt`.

**PBD e XPBD [C].** No PBD a rigidez aparente muda com o número de iterações. O XPBD usa complacência α (inverso da rigidez), `α̃ = α/dt²`, `Δλ = (-C - α̃λ)/(∇C M⁻¹ ∇Cᵀ + α̃)`, `Δx = M⁻¹∇CᵀΔλ`. Ele não converge mais depressa; só torna o resultado estável entre contagens de iteração. Com α=0 volta ao PBD rígido. Para 3 ou 4 pontos por corrente não vale a troca (minha avaliação): FTL ou duas iterações resolvem.

**Follow-The-Leader [B].** Uma passada da raiz à ponta põe cada ponto à distância exata do anterior: não estica. Sozinho, age como se os pontos de baixo fossem muito mais leves. A correção: `v_i = (p_i - x_i)/dt - s*d_{i+1}/dt`, onde `d_{i+1}` é o ajuste aplicado ao filho e `s` fica em [0,1] (1 amortece demais; 0,9 é o exemplo do artigo). No artigo, o cabelo longo colide com 8 elipsoides.

**Verlet/relaxação [F].** Amortecimento simples: trocar o fator 2 por ~1,99 (por passo, depende do passo). Relaxar restrições uma a uma converge; em Hitman usavam de 1 a 10 iterações. Colisão = projetar para fora; atrito = reduzir a parte tangencial do deslocamento alterando a posição antiga, sem inverter o sentido. Membros são cilindros com pontas (cápsulas).

**Ossos com mola [E].** Padrões do KawaiiPhysics: amortecimento 0,1; rigidez de volta à pose 0,05; `WorldDamping` 0,8 para posição e rotação (só 20% do movimento do personagem no mundo entra no balanço); limite angular opcional; teleporte se o deslocamento num quadro passar de 300 unidades (cm) ou a rotação passar de 10. Esses números são por quadro/unidade da Unreal: servem de referência, não de cópia.

**Molas por frequência e amortecimento [A].** `k = (2πf)²`; `c = 2ζ√k = 4πfζ`. Meia-vida: `d = 4·ln2/meiaVida`. Amortecedor exato sem velocidade: `x = lerp(x, alvo, 1 - exp(-ln2·dt/meiaVida))`. Criticamente amortecida, exata (y = d/2): `j0 = x - alvo; j1 = v + j0*y; e = exp(-y*dt); x = e*(j0 + j1*dt) + alvo; v = e*(v - j1*y*dt)`. Inercialização: guardar o desvio de posição e velocidade na troca de pose e fazê-lo decair com essa mola.

**Vegetação [G].** Duas camadas: flexão do caule (cresce com a altura, e o vértice é reescalado para manter a distância à base) e detalhe das folhas com ondas triangulares suavizadas, mais baratas que seno: `tri(x)=|fract(x+.5)*2-1|`, `suave(x)=x²(3-2x)`, frequências 1,975, 0,793, 0,375 e 0,193, fase por folha em cor de vértice.

## 3. Defeitos vistos no código atual

### `Corrente` (55-animacao.js, linhas 18 a 22) e uso
1. **L20: Verlet sem correção de dt.** `v = p - a` é reaplicado mesmo com dt diferente. A Iúna recebe `pj` (90-jogo.js L47/L49), que cai a 5% na parada de impacto e 30% na câmera lenta. Na entrada, a trança anda cerca de 20x rápido demais; na saída, quase para. É o defeito mais grave.
2. **L20: `dt = min(dt, .033)`** enquanto o jogo aceita até .05 (L54): abaixo de 30 fps o tecido fica em câmera lenta.
3. **55 L146: só simula se `rz.visible`.** A visibilidade pisca quando a Iúna toma dano (e some com a câmera colada). Os pontos ficam parados no mundo e, ao voltar, levam um tranco.
4. **L19: teleporte só acima de 6 m.** Saltos de 1 a 6 m viram chicotada. O reinício põe a corrente reta para baixo, possivelmente dentro do corpo, e não considera a rotação.
5. **L20: arrasto contra o mundo, sem transmissão controlada de inércia.** Em regime, a inclinação é ≈ `atan(ar*v/g)` (est.): a 7,2 m/s, trança ≈ 60°, cachecol ≈ 71°. Numa corrente ascendente (até 20 m/s) tudo estica.
6. **L20: vento.** A aceleração cresce com o índice `i`; na ponta do cachecol (i=4, `vento` 1,5, `uWind` 1) a média é ≈ 7 m/s² contra `g` 6, ou seja, ≈ 50° parada (est.); em tempestade, quase horizontal. A rajada é um par de senos próprio, sem relação com a textura de ruído do capim e das árvores. Debaixo d'água ainda há "vento" (metade).
7. **L21: colisão é um plano só** (`costas`), sem cabeça, ombros, quadril, coxas, bolsas, sabre ou chão; pontos sem raio. Na trança o plano está no referencial da **cabeça** (pai de `x_ca1`), então gira com o olhar (até ±1,3 rad) e deixa de representar as costas.
8. **L21: colisão injeta velocidade** (move `p` sem ajustar `a`) e não há atrito.
9. **L21: restrições não garantem comprimento.** Ao resolver o segmento 2, move `p[1]` e desfaz o segmento 1. Como o osso só recebe direção (L22), o desenho diverge dos pontos simulados e a colisão não vale para o que se vê.
10. **L22: sem limite angular na Iúna** (só `e.pano` usa `cone`) e sem rigidez de volta à pose: a trança pode dobrar sobre si. `setFromUnitVectors` não controla a torção da fita.
11. **L19 a L22: alocações por quadro** (`clone`, `new Quaternion`), lixo para o coletor no celular.

### Molas e peso do corpo
- **L11 `Mola`:** estável (subpasso ≤ 12 ms). `mPel` (210, 17) ≈ 2,3 Hz, ζ 0,59; `mAcX/Z` (60, 9) ≈ 1,2 Hz, ζ 0,58. O problema é o alcance, não a integração.
- **Passo do corpo (L36-37):** só aceleração horizontal entra; a vertical (pulo, corrente, inversão) não pesa no tronco. A diferença de velocidade dividida por `max(dt,.004)` gera picos, hoje contidos pelos `clamp`.
- **L51:** `clamp(am,-.42,.08)` corta o retorno para cima da pelve.

### Bolsas e pingentes
Não há ossos nem simulação: em `blender/novo/iuna.py`, bolsas (L141-146) vão rígidas no `quadril`; dente (L242) no `tronco`; brinco (L243) na `cabeca`. O pincel da trança já herda `x_ca3`.

### Outros
- **65-fisica.js L58 (lampiões):** ≈ 0,66 Hz, ζ 0,10, um passo por quadro; estável, mas no `clamp` de ângulo a velocidade não é zerada (o lampião "gruda" no limite).
- **65 L31 (flutuação):** um só valor de submersão pelo centro, sem torque: barril e caixote não se endireitam nem balançam. Nível fixo 2,0.
- **20-mundo.js L96 (capim):** só a Iúna empurra, sem rastro nem retorno com mola; inimigos e objetos não afetam.

## 4. O que aplicar

### Parte 1: protagonista (ordem de prioridade)

Todos os valores abaixo são (est.), salvo indicação.

**1. Passo de tempo** (`Corrente.passo`): `n = min(6, ceil(dt/(1/90)))`, `h = dt/n`, `v = (p-a) * (h/hAnt) * exp(-h*ar)` [D]; tirar o teto .033; interpolar a raiz entre subpassos.

**2. Continuidade e teleporte** (`animaIuna`, L146): simular sempre; só pular o desenho. Se a raiz andar > 1 m num quadro, somar o mesmo delta a `p` e `a` (preserva a forma); giro > 60° idem com rotação.

**3. Inércia e vento** (`Corrente.passo`): somar `delta_raiz * (1-inercia)` a `p` e `a` antes de integrar. `inercia`: trança 0,5; cachecol 0,35. Arrasto em relação ao ar: `v = vAr + (v - vAr)*exp(-ar*h)`, `|vAr| = 2,0*uWind*rajada` m/s. Retirar o termo `*i`. Submersa: `vAr = 0`, arrasto 6, g -0,6. Molhada (`uWet`): g ×1,15, vento ×0,6.

**4. Cápsulas** (nova lista em `criaMovimento`, posições no mundo uma vez por quadro). Partículas: raio 0,03 (trança), 0,015 (cachecol).

| cápsula | ossos | raio (m) |
|---|---|---|
| cabeça | `cabeca` +y .02 a .12 | .105 |
| peito (2, lado a lado, x ±.06) | `barriga` a `tronco` +y .18 | .11 |
| ombros | `ovE` a `ovD` | .075 |
| quadril | `quadril` x ±.08 | .12 |
| coxas | `caE→coE`, `caD→coD` | .08 |

Ao empurrar: `a += (p-a)*0,25` (atrito [F]) e remover a velocidade para dentro. Testar também o chão (`H`/`apoio` + raio). Medir os raios no modelo.

```js
t = clamp(dot(p-A, B-A)/|B-A|², 0, 1); q = A + (B-A)*t; d = p - q; R = rc + rp;
if (|d| < R) p = q + d/|d| * R;
```

**5. Comprimento** (`Corrente`): colisão e depois FTL da raiz à ponta, com `a_i += 0,9 * d_{i+1}` [B]. Refazer a colisão só nos pontos que o FTL moveu para dentro.

**6. Rigidez e limite** : alvo de repouso = direção `r[i]` girada pelo pai. `p = lerp(p, alvo, 1-exp(-rig*h))`. Trança: rig 8, 4, 2 s⁻¹, cone 0,5/0,8/1,1 rad. Cachecol: rig 3, 1, 0, 0, cone 1,0/1,3/1,5/1,5. Usar o `cone` já existente com `acos` e `slerp` direto.

**7. Peso do corpo** (`Corpo`): criar `Mola` por `(f, ζ)`. Pelve: manter 2,3 Hz / 0,59. Tronco por aceleração: 1,6 Hz / 0,45. Vertical: entrada `-clamp(ay*.004, -.06, .06)` na pelve; soltar o teto de .08 para .12.

**8. Bolsas** (`iuna.py`: ossos `x_bo1..3` no `quadril`, pivô no topo; `60-heroina.js`/`55`: classe `Penduro`): 2 ângulos, `θ'' = -(2πf)²θ - 4πfζθ' - aLocal/l`; f 2,2 Hz, ζ 0,35, l 0,08; limite 0,35 rad para fora, 0,03 para dentro. A tira da coxa e a corda ficam rígidas.

**9. Pingentes** (`x_dente`, `x_brE`, `x_brD`): mesmo `Penduro`, incluindo a gravidade no referencial local. Dente 2,5 Hz / 0,20, ±0,6 rad; brinco 3,0 Hz / 0,15, ±0,7 rad. Desligar no nível Leve ou a mais de 8 m da câmera.

**10. Limpeza**: pré-alocar vetores e quatérnions da `Corrente`; teste automático: rodar com dt 1/30, 1/60, 1/144 e alternando 0,05×, conferir comprimentos (erro < 1%) e ausência de salto de velocidade.

### Parte 2: objetos (65-fisica.js)
- `Solto.passo`: flutuação por 4 a 8 pontos (submersão de cada um, força aplicada no ponto via `impulso`), o que dá torque e balanço; arrasto linear e angular proporcionais à fração submersa.
- Onda: `nivel(x,z,t)` única em JS e no shader de água, usada por flutuação e respingo.
- Lampiões: subpassos e zerar `vx/vz` no limite. Cordas soltas (se houver): 8 a 12 pontos Verlet, FTL, 1 iteração.

### Parte 3: vegetação (10-nucleo.js L90-106, 20-mundo.js)
- Uma função de rajada analítica (ondas viajando em (1; 0,6)) igual em JS e GLSL, usada por capim, árvores, tecido e lampiões.
- `uPls[4]`: posição e raio de Iúna, inimigos próximos e objetos rolando; rastro = pontos antigos com força que decai (meia-vida 0,6 s, est.).
- Flexão preservando comprimento e detalhe por ondas triangulares [G]; golpe de sabre empurra o capim num anel curto.

### Parte 4: água
- Primeiro: anéis analíticos no shader (8 impactos: centro, instante, força), `onda = A*exp(-t*1,5)*sin(12*(r - 2,5t))` com janela em r (est.), alimentados pelos respingos que já existem.
- Só depois, se o orçamento permitir: campo de altura 64×64 em textura ping-pong ao redor da Iúna, fora do nível Leve.
