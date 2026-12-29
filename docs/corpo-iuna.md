# Corpo da Iúna

Quatro formas no mesmo script: `CORPO=0` original, `1` leve, `2` média (padrão), `3` acentuada.

    cd blender/novo && CORPO=2 python3 faz.py iuna 2048 && python3 soltos.py

- Cada forma tem o seu `.blend`: `iuna-corpo0-original`, `iuna-corpo1`, `iuna-corpo2`, `iuna-corpo3`. Só a média vai no jogo.
- Colete, cinto, bolsas, tiras e cadarço são recalculados sobre cada corpo. O colete é cortado reto entre os seios, como peça costurada.
- Pesos do esqueleto recalculados. Dois ossos novos (`x_buE`, `x_buD`) dão no máximo 2,6 graus de movimento, amortecido. Glúteos sem balanço: a calça é firme.
- O braço contorna o busto (`desviaBraco`). Em dez movimentos medidos, nenhum quadro passou de 1 cm.
- Triângulos: 49.596 para cerca de 52.900.
