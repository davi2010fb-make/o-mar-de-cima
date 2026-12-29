# Peças da vila (prefixo `v_`)

Feitas em `blender/vila.py`. Frente = +Z, chão em y = 0 (os mourões descem abaixo de zero para assentar em chão torto). Já vêm com colisão e três níveis de detalhe.

Uso: `ergue('v_poco', x, z, giro)`. Folha com todas: `docs/rodadas/pecas-vila.jpg`.

Quem brilha (`v_lanterna`, `v_banca`, `v_oficina`, `v_altar`) não acende o chão sozinho: para isso, acrescente um ponto em `LUZF` antes de `assaLuz`.

| Nome | O que é | Tamanho X × Y × Z (m) | Triângulos (perto / médio / longe) | Colisores |
|---|---|---|---|---|
| `v_cerca` | Cerca de costelas amarradas com corda; módulo de 3 m no eixo X | 3,0 × 1,3 × 0,3 | 1292 / 446 / 205 | 1 |
| `v_cerca_remo` | Cerca de remos cruzados; módulo de 3 m no eixo X | 3,1 × 1,25 × 0,2 | 1484 / 365 / 207 | 1 |
| `v_canteiro` | Canteiro de algas comestíveis; comprido no eixo Z | 1,3 × 0,6 × 2,7 | 1894 / 523 / 243 | 1 |
| `v_mesa` | Mesa de tampo de porão, com louça e peixe; comprida no eixo Z | 1,1 × 0,9 × 1,9 | 568 / 499 / 358 | 1 |
| `v_banco` | Banco de borda de bote sobre vértebras; comprido no eixo X | 1,5 × 0,5 × 0,4 | 468 / 468 / 260 | 1 |
| `v_rede` | Rede de pesca secando, com boias | 3,6 × 2,45 × 0,5 | 1440 / 420 / 235 | 2 |
| `v_peixe` | Caixa de peixe seco | 0,9 × 0,65 × 0,6 | 1254 / 444 / 402 | 1 |
| `v_oficina` | Barco emborcado virado oficina: bancada, ferramentas, casquinho no cavalete | 2,6 × 3,0 × 5,45 | 3952 / 1067 / 513 | 6 |
| `v_banca` | Banca de troca com toldo de vela | 2,7 × 2,5 × 1,8 | 2762 / 810 / 403 | 3 |
| `v_poco` | Poço com balde e telhado | 2,4 × 2,6 × 2,1 | 2752 / 844 / 844 | 1 |
| `v_lanterna` | Lanterna de pedra (vidro brilha) | 0,8 × 1,65 × 0,8 | 772 / 620 / 258 | 1 |
| `v_totem` | Totem de boias pintadas, com símbolo e bandeira | 1,3 × 3,3 × 0,8 | 1534 / 664 / 298 | 1 |
| `v_placa` | Placa com o símbolo da vila | 1,6 × 1,85 × 0,2 | 1184 / 778 / 206 | 1 |
| `v_varal` | Varal com roupas | 4,5 × 2,3 × 0,6 | 1076 / 500 / 292 | 2 |
| `v_passarela` | Passarela de tábuas; 4 m no eixo Z, encaixa uma na outra; topo a 0,16 m | 1,9 × 0,35 × 4,0 | 1204 / 398 / 178 | 1 |
| `v_conchas` | Montinho de conchas | 1,15 × 0,3 × 1,0 | 2198 / 608 / 383 | 1 |
| `v_altar` | Altar dos que não voltaram: proa, velas em conchas, um remo por pessoa | 2,8 × 1,95 × 0,9 | 1852 / 500 / 212 | 1 |
