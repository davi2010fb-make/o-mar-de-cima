# Expansão de conteúdo: análise e plano

## O que já existia (versão 2.1)
- **Missões:** 1 principal (falar com Baltazar, quebrar 3 âncoras em qualquer ordem, subir ao Trono) e 3 coletas (8 páginas, 16 pérolas, 8 faróis). Nenhuma missão secundária com personagem e história própria.
- **Itens:** 5 armas, 4 roupas, 3 adornos, 5 consumíveis, 6 materiais, 4 itens-chave, 9 baús.
- **Inimigos:** Afogado, Arpoador, Baiacu. **Chefes:** O Casco, Capitão Mudo, Capitães Gêmeos, Maré.
- **Lugares:** Vila da Quilha, 3 âncoras, Trono, 8 faróis, 9 olhos-d'água, 23 ilhas suspensas, 4 naufrágios, costelas da baleia. **Nenhum interior.**
- **Áreas vazias:** todo o norte e o sudeste do Cemitério de Navios, o sul da Floresta de Coral, o leste do Espelho de Sal e a faixa entre a vila e o Trono.

## Regras da história que não mudam
A mãe de Iúna mandou o mar subir e o segura com três correntes; a quarta é ela. Baltazar, Lia e Caíque ficam na vila. Os Afogados são quem o mar não devolveu. O final (soltar ou segurar) continua sendo do jogador.

## Mapa de conteúdo por região
| Região | Masmorra e mecânica | Chefe | Interiores menores | Tema das missões |
|---|---|---|---|---|
| **Cemitério de Navios** (modelo) | **A Vigília**, navio de quilha para cima: o sino faz a água presa subir ou descer | **Moreia-Sineira** | Farol Deitado (luz e espelhos), Casa de Zefa (som) | O que se faz com quem não voltou |
| Floresta de Coral | **O Pulmão**, coral oco que respira: corredores abrem e fecham no ritmo, vento empurra velas | **O Engasgo** (feito na 2.6) | Ninho das medusas, estufa de Lia, casa engolida pelo coral | O que cresce em volta da perda |
| Espelho de Sal | **A Salina do Avesso**, cidade refletida: o que muda no reflexo muda no chão | **O Carrega-Cidade** (feito na 2.7) | Poço de sal, observatório, casa da fotógrafa | O que a lembrança muda |
| Prado das Quilhas | **As Raízes**, túneis sob a vila: peso, correntes de elos e contrapesos | **A Cepa** (feito na 2.8) | Porão do farol, moinho, estábulo de cavalos-marinhos | Quem ficou e por quê |

## Ordem da história
1. Baltazar manda quebrar as âncoras (já existia).
2. **A Vigília** (principal, abre junto com as âncoras, pode ser feita antes ou depois do Trono): explica por que o mar ainda sabe onde fica o fundo.
3. Uma masmorra por região, cada uma responde uma pergunta sobre a noite em que o mar subiu. Nenhuma revela quem é Maré: isso continua sendo do Trono.

## Sistemas
Interiores, missões, diálogos, inimigos e itens são descritos em tabelas de dados (`src/99-vigilia.js`), separadas do motor (`src/98-interiores.js`). Uma região nova é um arquivo novo.
