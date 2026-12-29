# Pedidos do agente de Som

Nada aqui é obrigatório: o som já descobre sozinho quem apanhou, quem fala e em que ponto da abertura a cena está. Os trechos abaixo tornam isso explícito e resolvem dois casos ambíguos.

## 1. src/98-interiores.js: tique do relógio de comporta
Hoje `Som.passo('pedra')` serve de tique. Se houver um inimigo andando a menos de 30 m, ele vira passo de bota.
- antigo: `this.tk = Math.ceil(this.t); Som.passo('pedra');`
- novo: `this.tk = Math.ceil(this.t); Som.bate('metal', .35);`

## 2. src/99-vigilia.js: pavio
- antigo: `if (n % 2) Som.passo('pedra'); return depois(.22, tic);`
- novo: `if (n % 2) Som.bate('madeira', .4); return depois(.22, tic);`

## 3. src/90-jogo.js: texto da fala direto para a voz (opcional)
Sem isto o murmúrio lê o texto da tela, e funciona.
- na `legenda`: antigo `if (q2) Som.voz(q2); },` novo `if (q2) Som.voz(q2, t); },`
- na `fpinta`: antigo `this.npc = npcs.find(n => n.n === q2); Som.voz(q2); }` novo `this.npc = npcs.find(n => n.n === q2); Som.voz(q2, t); }`

## 4. src/80-lugares.js: abertura
Nenhuma mudança é necessária: `Som.quadro` lê `AB.f`, `AB.t` e `AB.caiu` e marca a cena toda. **Quem mexer na abertura precisa manter esses três nomes e a numeração dos trechos** (1 e 2 em cima, 2,5 e 2,7 mar mudo, 3 gotas e queda, 4 dentro, 5 estouro, 6 vento, 7 quebra e parada, 8 chão). `Som.slow` e `Som.pluma` ficam calados durante a abertura, de propósito.

## 5. Para quem fizer a vila (85, 80)
As fontes de som da vila usam estas posições, no começo de `src/40-efeitos.js` (`CASAS`, `VARAIS`, `BARCOS`, `NAVIOS`). Se mudarem de lugar ou surgirem outras, avise ou acrescente na lista: só x e z.

## 6. Para quem criar inimigo novo (70, 72)
Material do contato em `CORPO`, `src/40-efeitos.js`: `oco`, `pele`, `gelatina`, `casca`, `corda`, `agua`, `escama`. Sem entrada, soa como escafandro oco.

## 7. Créditos na tela (src/91-menus.js)
A tela já diz que os sons são originais. Nada a mudar. `CREDITOS.md` traz a lista completa.
