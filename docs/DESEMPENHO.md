# Desempenho antes e depois

Triângulos por quadro (com sombras) e chamadas de desenho, em cinco pontos do mapa. Dados crus em `medicao_antes.json` e `medicao_depois.json`.

| Perfil | Ponto | Antes | Depois | Triângulos |
|---|---|---|---|---|
| Alta | Praia da vila | 1235 mil / 183 | 1617 mil / 227 | +31% |
| Alta | Oeste | 1321 mil / 157 | 1352 mil / 157 | +2% |
| Alta | Leste (acampamento) | 1288 mil / 173 | 1385 mil / 179 | +7% |
| Alta | Costa sul | 1071 mil / 124 | 1102 mil / 124 | +3% |
| Alta | Oeste, cume | 1341 mil / 191 | 1379 mil / 195 | +3% |
| Média | Praia da vila | 755 mil / 162 | 1117 mil / 198 | +48% |
| Média | Oeste | 788 mil / 142 | 819 mil / 142 | +4% |
| Média | Leste (acampamento) | 797 mil / 163 | 857 mil / 169 | +7% |
| Média | Costa sul | 656 mil / 111 | 688 mil / 111 | +5% |
| Média | Oeste, cume | 824 mil / 170 | 862 mil / 174 | +5% |
| Leve | Praia da vila | 383 mil / 78 | 520 mil / 99 | +36% |
| Leve | Oeste | 391 mil / 78 | 354 mil / 78 | -9% |
| Leve | Leste (acampamento) | 415 mil / 86 | 397 mil / 90 | -4% |
| Leve | Costa sul | 345 mil / 53 | 308 mil / 53 | -11% |
| Leve | Oeste, cume | 396 mil / 86 | 359 mil / 87 | -9% |

| Perfil | Lógica e física por passo (ms), antes → depois | Memória JS (MB), antes → depois |
|---|---|---|
| Alta | 0.55 → 0.53 | 54 → 60 |
| Média | 0.47 → 0.6 | 54 → 60 |
| Leve | 0.39 → 0.44 | 47 → 64 |

**Não medido:** quadros por segundo. O ambiente de teste não tem placa de vídeo, então 60 FPS no PC e 30 FPS no celular ainda precisam ser conferidos em aparelhos reais. A vila é o ponto mais pesado.

O arquivo do jogo foi de 5,4 MB para 13,2 MB por causa das texturas próprias.
