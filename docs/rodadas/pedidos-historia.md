# Pedidos do agente de História

## 1. Textos em arquivos de outros agentes (texto antigo, texto novo)
**src/94-bolsa.js**, descrição do sabre (Iúna já cai com ele, não pode ser presente da Lia):
- antigo: `Lia cortou esta lâmina da quilha do barco que caiu com você. Ainda cheira a breu quando esquenta.`
- novo: `Caíque cortou esta lâmina da quilha velha do barco de vocês. Ainda cheira a breu quando esquenta.`

**src/92-secoes.js**, missão `hist`, primeira descrição:
- antigo: `Você procurava seu irmão, Caíque, e caiu no fundo com um barco inteiro em volta. Um faroleiro chama da vila.`
- novo: `Você procurava seu irmão, Caíque, e o mar parou de segurar o seu barco. Alguém cantava dentro da água. Há luz acesa numa vila, no fim da trilha.`

**src/96-mapa.js**, Vila da Quilha:
- antigo: `Cascos virados que viraram casa. Baltazar, Lia e Caíque moram aqui.`
- novo: `Cascos virados que viraram casa. Baltazar e Lia moram aqui. Caíque diz que está só de passagem.`

## 2. Som: a canção de ninar
A cena já toca a melodia com `Som.nota` (sino baixo). Se existir `Som.canta(f, volume, segundos, longe)`, o jogo passa a usar essa função sozinho (`passoCanta`, em 80-lugares.js).
- Voz sem palavra, boca fechada ("hum"), feminina, com ar e vibrato lento (5 Hz, 15 a 20 centésimos). Notas ligadas.
- `longe = 1`: atrás da água. Passa-baixa perto de 700 Hz, muita reverberação, ataque de 120 ms.
- `longe = 0`: perto. Passa-baixa perto de 2,4 kHz, pouca reverberação.
- Sair pelo canal de vozes, para respeitar o volume escolhido nas opções.
- Ré menor, compasso de 3 tempos, 0,6 s por tempo (0,42 s no final). O verso 1 para no mi e não resolve: é de propósito. Só o verso 6 volta ao ré.

| Verso | Sílabas | Notas (tempos) |
|---|---|---|
| 1 | Dor me meu pei xe‿a ma ré já dei tou | Ré4 1, Fá4 1, Lá4 1, Sib4 1, Lá4 1, Sol4 1, Lá4 1, Sol4 1, Fá4 1, Mi4 3 |
| 2 | pôs a ca be ça no cais | Fá4 1, Mi4 1, Ré4 1, Fá4 1, Mi4 1, Dó4 1, Ré4 4 |
| 3 | Se‿o so no‿é fun do‿eu se gu ro‿o mar | Lá4 1, Ré5 2, Dó5 1, Sib4 1, Lá4 1, Sol4 1, Sib4 2, Sol4 1, Lá4 3 |
| 4 | um pou qui nho mais um pou qui nho mais | Lá4 ½, Sol4 ½, Fá4 2, Sol4 1, Lá4 2, Sol4 ½, Fá4 ½, Mi4 2, Fá4 1, Mi4 3 |
| 5 | E quan do‿a luz do fa rol a pa gar | Lá4 1, Ré5 2, Dó5 1, Sib4 1, Lá4 1, Sol4 1, Fá4 1, Sol4 1, Fá4 1, Lá4 3 |
| 6 | me can ta de vol ta que‿eu vou a trás | Sol4 1, Fá4 1, Mi4 1, Ré4 1, Fá4 1, Mi4 1, Ré4 1, Dó4 2, Mi4 1, Ré4 5 |

Hz: Dó4 261,6; Ré4 293,7; Mi4 329,6; Fá4 349,2; Sol4 392; Lá4 440; Sib4 466,2; Dó5 523,3; Ré5 587,3.

**Abertura, marcação para o som** (segundos desde o começo da cena): 0 água calma e madeira rangendo; 13,2 a água emudece em 1,8 s; 13,7 canção (longe); 23 o barco cai, sem respingo: **silêncio total até 26,1**; 26,1 dentro da água, 26,7 canção mais perto; 32,7 estouro na superfície de baixo; 34,6 vento; 37,6 o barco se quebra; 38,5 tudo para de novo enquanto ela flutua; 40,8 baque e tela preta; 42,5 respiração, vento baixo; 44,6 canção vinda de cima.

## 3. Animação: rosto
As cenas chamam `expressa('iuna', nome, força)` se a função existir. Nomes usados: `aflita`, `surpresa`, `medo`, `dor`, `triste`, `firme`, `neutra`. Se os nomes finais forem outros, basta trocar na linha `const sente` de 80-lugares.js.

## 4. Conteúdo: vestígios entre a praia e a vila
Já estão no jogo, com texto, posição e modelos que existem (`VEST`, em 80-lugares.js). Se o caminho ou as casas mudarem de lugar, mude só x e z na lista e em `criaVestigios`.

| Vestígio | x, z | Modelo agora | Modelo ideal |
|---|---|---|---|
| Barco partido e corda | 28, 488,6 | `barco` | o mesmo casco com a quilha rachada e a corda solta na proa |
| Caixote do Caíque | 21,4, 456,5 | `caixote` | tampa entreaberta, meia pendurada, "C." riscado |
| Mastro dos riscos | 9,6, 428 | `mastro_marco` | riscos entalhados à altura dos olhos: 15 espaçados e 4 juntos |
| Sapatinho | 7,6, 402 | feito em código sobre `caixote` | `sapatinho` no Blender, couro gasto e fivela brilhante |
| Mesa posta | 10,2, 367 | `mesa_i` | um prato usado, três com sal e copo cheio |
| Canção na parede | -2, 338,9 | desenho sobre o `farol_grande` | manter; se a textura do farol mudar, conferir o contraste |
