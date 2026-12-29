# Pesquisa de som — O Mar de Cima

Data: 28/12/2026. Regra do projeto: **só som original, sintetizado pelo próprio jogo**. Nada é baixado.

Como ler: **[F]** = veio de fonte aberta e consultada; **[C]** = lido no código do jogo; **[M]** = conhecimento geral meu, não conferido nesta pesquisa; **[E]** = estimativa de design minha. Quase todos os números das receitas são **[E]**. **Ninguém ouviu nenhum som**: só houve medição automática.

## 1. Fontes

Consultadas (abertas):
- Nordahl, Turchet, Serafin, [simulação áudio-tátil de caminhada](https://vbn.aau.dk/ws/files/39622533/Audio-haptic%20physically-based%20simulation%20of%20walking%20on%20different%20grounds.pdf): impacto + atrito para madeira; eventos aleatórios (PhISM, distribuição de Poisson) para cascalho; sensores separados em calcanhar e ponta. Não dá tabela de frequências.
- Serafin, Turchet, Nordahl, [DAFx-10](https://vbn.aau.dk/files/37619408/Serafin_Turchet_Nordahl_DAFx10_P82.pdf): a energia da síntese segue a força de reação do solo estimada de passos gravados.
- [Practical 26 do livro *Designing Sound* (Farnell), em Pure Data](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/practical26.html): controles de calcanhar, rolamento e planta moldam a curva de força; sobreposição muda entre andar e correr; a força alimenta geradores de textura por piso.
- [MDN, boas práticas de Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices): criar ou retomar o contexto num gesto; usar métodos de `AudioParam` para tempo.
- [WebKit 237322](https://bugs.webkit.org/show_bug.cgi?id=237322): no iPhone a chave de silencioso cala o Web Audio; desde o iOS 17, `navigator.audioSession.type = 'playback'` é a alternativa citada por um engenheiro do WebKit.
- [MDN, DynamicsCompressorNode](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/DynamicsCompressorNode): padrões −24 dB, knee 30, razão 12, ataque 3 ms, release 250 ms.
- [MDN, PannerNode](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode): modelo de distância padrão `inverse`.
- [HdM Stuttgart, desempenho em Web Audio](https://blog.mi.hdm-stuttgart.de/index.php/2021/02/24/web-audio-api-tips-for-performance/): HRTF e convolução longa são caros; no celular, preferir `equalpower` e reverb curto. Sem medições.

Só apareceram na busca (não abri ou vieram vazias; ficam para consulta):
- [Selfridge et al., tom eólico em tempo real](https://qmro.qmul.ac.uk/xmlui/bitstream/123456789/25915/1/Selfridge%20REAL-TIME%20PHYSICAL%202017%20Published.pdf) (a página veio vazia)
- [web.dev, A tale of two clocks](https://web.dev/articles/audio-scheduling)
- [Audiokinetic, foley interativo](https://www.audiokinetic.com/en/blog/12-days-of-interactive-foley-design)
- [Nordahl et al., IEEE TVCG 2011](https://vbn.aau.dk/ws/files/58485705/NORDAHL_IEEE_TVCG_VOL_17_NO._9_SEPTEMBER_2011.pdf)

## 2. Diagnóstico do código atual [C]

- `Som.passo(b)` só conhece `agua`, `pedra` e `terra`: um sopro de ruído filtrado, igual para todos os passos, sem tom nem volume aleatórios. Madeira, metal, grama e coral não existem.
- Heroína, inimigos humanos e as patas do Casco usam o mesmo `passo`, sem atenuar por distância (há só corte em 14 m e 30 m).
- Aterrissagem (`60-heroina.js`) toca sempre `passo('pedra')`; queda forte reaproveita `acerto(1)`, o som de golpe em inimigo.
- Não há roupa, freada nem vento de queda próprio.
- `quadro()` agenda a música com `prox = t + bt` no instante do quadro: a 30 fps o ritmo pode atrasar até ~33 ms por batida [E].
- `on()` retoma só o estado `suspended`; o iOS também usa `interrupted` [M].
- Destravamento ligado a `pointerdown`/`keydown`/`click`. Pela especificação HTML, em toque o `pointerdown` não conta como ativação; contam `pointerup`, `touchend` e `click` [M]. Os botões de toque em `50-controles.js` chamam `Som.on()` no `pointerdown` com `preventDefault`.
- Reverb: IR estéreo de 2,6 s em todos os aparelhos.
- Colisores (`20-mundo.js`, `colMod`) não guardam material, então não há como saber o piso de um barco ou ponte.

## 3. O que foi aprendido e adotado

- Um passo tem fases (calcanhar → rolamento → ponta) guiadas pela força no solo [F: Farnell, Serafin]. Correr sobrepõe e encurta as fases [F: Farnell]. No protótipo: intervalo calcanhar→ponta de ~110 ms parado/andando a ~45 ms correndo [E].
- Pisos soltos (areia, cascalho) = muitos microimpactos aleatórios; pisos sólidos (madeira, metal) = impacto excitando ressonâncias [F: Nordahl/Turchet].
- Variação [M/E]: 4 variantes por piso sem repetir a última; tom ±7%; volume ±16% (~±1,4 dB); brilho ±12%; pé esquerdo/direito ±2,5% de tom; força controla volume, brilho e tempo ao mesmo tempo.
- Celular [F: HdM]: nada de HRTF; `equalpower`; reverb curto; gerar buffers uma vez.

## 4. Receitas de síntese (valores [E])

### 4.1 Passos (protótipo `/home/claude/pesquisa_som/passos.js`)
8 nós: calcanhar (buffer + ganho), corpo (ruído + filtro + ganho), textura (grãos + filtro + ganho). A ponta do pé é o segundo pico dos envelopes de corpo e textura.

| piso | calcanhar (Hz, decaimento τ) | corpo (filtro, Hz) | textura (grãos/s, duração do grão) | cauda |
|---|---|---|---|---|
| areia | 70/118, 16–22 ms | passa-baixa 1500→500 | 2600, 1–4 ms, banda 3000 | 170 ms |
| grama | 70/118 | banda 620→320 (ruído marrom) | 700, 2–9 ms, banda 4200 | 190 ms |
| pedra | 190/1150/2350/3900, 3–12 ms | banda 1400→800 | 380, 1–6 ms, passa-alta 2400 | 100 ms |
| madeira | 165/390/710/1180, 14–45 ms | banda 300→200 | cascalho fraco, 1700 | 80–90 ms |
| metal | 235/612/1270/2140/3380, 35–110 ms | banda 3100, Q 3 | cascalho fraco, 3600 | ~450 ms |
| água | grave fraco | banda 1300→380 | 130 bolhas/s, 420–1500 Hz subindo 70% | 250–300 ms |
| coral | pedra fraca | banda 2000→1200 | 520 estalos senoidais/s, 1,9–6,2 kHz | 160 ms |

Envelope do corpo: ataque 6 ms → cai a 12% na ponta → sobe a 55% em 8 ms → silêncio. Textura: ataque 12 ms, segundo pico 55–90%.

### 4.2 Roupa e couro
Farfalhar: ruído branco, passa-banda 1,1–2 kHz subindo 1,3–1,9×, 110–190 ms, dois picos. Couro: trem irregular de estalos (95/s, pings 700–1100 Hz), 140 ms, mais frequente quanto maior a força. Disparar em: início de corrida, pulo, rolamento, golpe, pouso, e um fio baixo a cada 2 passos correndo.

### 4.3 Pouso e freada
Pouso: senoide 105–135 → 42 Hz em 100–260 ms + os dois pés com 18–45 ms de diferença + roupa. `forca = clamp((v_queda − 6)/24)`.
Freada: ruído em passa-banda 2200→650 Hz (madeira 800→420, Q 3; metal 1900→1250, Q 7; água 2400→600) + textura do piso acelerada 1,25×, 280–420 ms.

### 4.4 Vento de queda
Ruído marrom em passa-baixa 220–920 Hz (ganho 0,22·v^1,5) + ruído branco em passa-banda 500–2200 Hz (ganho 0,16·v²), suavizado com `setTargetAtTime` (90–200 ms). `v = clamp((|vy| − 12)/34)`.

### 4.5 Lâmina e impacto
- Whoosh: tom eólico `f ≈ 0,2·v/d` [M]. Ponta a 20 m/s com 8 mm ≈ 500 Hz; a 35 m/s com 4 mm ≈ 1750 Hz. Ruído em passa-banda Q 3–6 cujo centro e ganho sobem e descem com a velocidade da ponta (usar `rastro`/posição do sabre, ou a fase `a.t/a.d`), mais uma camada larga em Q 0,8.
- Impacto = transiente (2–5 ms, ruído passa-alta) + corpo (grave 90–180 Hz) + material: carne encharcada (ruído passa-baixa 900→250, 90 ms + bolhas); carapaça do Casco (modos 420/980/1730, τ 40 ms + estalo de coral); metal (buffer modal de metal tocado 1,6–2×); madeira; barro (modos 620/1350, τ 25 ms + cacos).
- Aparo: manter os `sinoS`, somar transiente de 3 ms e baixar a música 4 dB por 250 ms.

### 4.6 Criaturas (voz)
Fonte-filtro [M]: dente-de-serra (+ ruído) → 2 passa-bandas em paralelo como formantes → envelope. Vibrato/rosnado por LFO de 20–35 Hz no ganho.
| criatura | f0 | formantes | gesto |
|---|---|---|---|
| afogado | 90–130 Hz | 400 / 900 | gorgolejo: bolhas + LFO 12 Hz; 0,4 s |
| arpoador | 140–180 | 600 / 1400 | grunhido curto; estalo de molinete antes do tiro |
| baiacu | 300→700 | 900 / 2200 | inflar: assobio subindo até a explosão |
| capitão | 70–90 | 350 / 800 | sem voz ("Mudo"): respiração e correntes |
| Casco | 40–60 | 180 / 520 | ranger de madeira + rugido 1,2 s |
| Maré | 190–230 | 500 / 1500 | coro de 3 osciladores desafinados ±8 cents, muito reverb |

Sempre um aviso sonoro em `prep` diferente por ataque (ajuda a jogar).

### 4.7 Ambiente por bioma
Um leito contínuo (ruído filtrado) + eventos esparsos aleatórios. Crossfade de 2–3 s na troca.
- Prado: vento 300–600 Hz, capim 3–5 kHz pulsando, pássaros-peixe (já existe), ranger de casco-casa.
- Coral: "respiração" — ruído 200–400 Hz com LFO de 0,15 Hz; estalos 2–6 kHz.
- Navios: rangidos de madeira (ruído Q 8, 150–400 Hz, deslizando), corrente, gotas.
- Sal: quase silêncio, vento fino 1,2–2 kHz, tinidos de cristal com reverb longo.
- Oceano (b=4): passa-baixa geral ~800 Hz no barramento de efeitos + bolhas.

### 4.8 Música em camadas
Relógio com antecedência [M]: a cada quadro, agendar tudo o que cai nos próximos 120–200 ms usando `c.currentTime` (nunca "agora"). Camadas com ganho próprio, sempre no mesmo compasso: 0 bordão do bioma; 1 viola (exploração); 2 percussão leve (inimigo alerta); 3 combate; 4 chefe (sino). Entrar em 1 compasso, sair em 2–4; manter combate 4 s após o último inimigo para não piscar.

### 4.9 Som 3D e reverb
- Um `PannerNode` `equalpower` por **voz de pool** (6 no celular, 12 no PC), não por inimigo. `inverse`, `refDistance` 4, `rolloffFactor` 1,2, `maxDistance` 60. Ganho ≈ ref/(ref + rolloff·(d − ref)) [M]. Passos da heroína: sem panner.
- Ouvinte na posição da heroína com a orientação da câmera.
- Reverb gerado: 1,2 s no celular, 2,2 s no PC; ruído × (1−t)³ passando a escurecer na cauda; envio por categoria (passos 0,05; golpes 0,12; criaturas 0,25; sinos 0,5) e por bioma.

### 4.10 Mixagem, limitador, celular, iOS/Android
- Barramentos: `efeitos`, `ambiente`, `musica`, `ui` → `master` 0,8 → limitador (threshold −10, knee 0, razão 20, ataque 2 ms, release 120 ms) [E]. Hoje o compressor usa os padrões.
- Alvos de pico antes do master [E]: passo 0,1–0,45; roupa 0,03–0,15; pouso forte 0,4–0,7; golpe 0,3–0,6; ambiente ≤0,15.
- Teto de vozes: 24 no celular; descartar passos distantes; o mesmo evento no máximo a cada 40 ms.
- Desbloqueio: chamar `on()` em `pointerup`, `touchend`, `click` e `keydown`; retomar se `state !== 'running'`; repetir em `visibilitychange`; suspender o contexto com a aba oculta; `if (navigator.audioSession) navigator.audioSession.type = 'playback'` (decisão de produto: passa a ignorar a chave de silencioso).
- Gerar os buffers do protótipo leva ~160 ms na máquina de teste (Chromium headless, 2 núcleos): gerar na carga ou em fatias, não no primeiro passo.

## 5. O que aplicar, em ordem

### Parte 1 — protagonista
1. `40-efeitos.js`, `Som`: incorporar `passos.js`; expor `passo(piso, forca, pe)` com um barramento de efeitos.
2. `55-animacao.js`, `pisouIuna(L, r)`: passar `r` como força e `L` como pé.
3. `20-mundo.js`, `addCol`/`colMod`: gravar `c.piso` por modelo (casco de barco → madeira, âncora/corrente → metal, rocha → pedra, coral → coral). Nova `pisoEm(x,y,z)`: água → `apoio.c.piso` → `trilha` (areia) → bioma (0 grama, 1 coral, 2 areia, 3 pedra). Ilhas flutuantes: pedra ou grama.
4. `60-heroina.js` (linha do pouso): `somPouso(piso, forca)`; tirar `acerto(1)` daí.
5. `60-heroina.js`: roupa em pulo, pulo duplo, esquiva e golpe.
6. `60-heroina.js`, chão: freada quando vel > 6 m/s e o comando solta ou inverte (com espera de 0,4 s).
7. `90-jogo.js`/`Som.quadro`: `ventoQueda` quando `P.est==='ar'` e `s·vy < −12`; `parar()` ao pousar.
8. `40-efeitos.js`, `on()` e `90-jogo.js`: desbloqueio da seção 4.10.
9. Limitador no master.
10. Passos de inimigos: versão própria, mais grave (taxa 0,8), com volume por distância.

### Parte 2 — combate
`Som.golpe(p)` (whoosh em duas camadas, por tipo de golpe), `Som.acerto(p, material)` chamado em `70-inimigos.js` `fere`, `aparo`, `metal`, ducking.

### Parte 3 — criaturas
Nova `Som.criatura(tipo, gesto, pos)` para alerta, preparo, dor, morte; substituir `bicho()`; pool de panners.

### Parte 4 — ambiente
`Som.quadro`: leitos por bioma com crossfade; reverb por bioma; IR menor no celular.

### Parte 5 — música
Relógio com antecedência primeiro (correção barata), depois camadas.

## 6. Medições do protótipo

`node --check` passou. Renderização em `OfflineAudioContext` 44,1 kHz, Chromium headless (`/home/claude/pesquisa_som/mede.py`), 24 variações por passo/roupa, 16 por pouso/freada, 4 por vento. Sem o master do jogo. Duração = até −40 dB do pico. Os valores mudam um pouco a cada execução.

| som | pico mín–máx | RMS dBFS | duração ms | centroide Hz | nós |
|---|---|---|---|---|---|
| areia f=0,3 / 1 | 0,10–0,21 / 0,17–0,41 | −33,8 / −28,1 | 183 / 134 | 2355 / 2363 | 8 |
| grama | 0,11–0,19 / 0,16–0,46 | −35,1 / −29,3 | 196 / 142 | 2537 / 2698 | 8 |
| pedra | 0,11–0,17 / 0,20–0,32 | −37,4 / −30,8 | 147 / 98 | 3058 / 2601 | 8 |
| madeira | 0,17–0,24 / 0,34–0,46 | −29,2 / −23,7 | 185 / 197 | 274 / 257 | 8 |
| metal | 0,12–0,17 / 0,21–0,32 | −34,5 / −29,1 | 449 / 455 | 793 / 742 | 8 |
| água | 0,10–0,20 / 0,20–0,49 | −33,0 / −28,0 | 244 / 190 | 784 / 772 | 8 |
| coral | 0,09–0,24 / 0,14–0,43 | −35,3 / −30,1 | 187 / 137 | 3469 / 3447 | 8 |
| roupa 0,3 / 1 | 0,03–0,08 / 0,08–0,13 | −39,7 / −32,8 | 136 / 141 | 3105 / 3942 | ≤5 |
| pouso f=1 (7 pisos) | 0,37–0,69 | −22,3 a −18,2 | 172–434 | 275–758 | 23 |
| freada (7 pisos) | 0,06–0,44 | −35,4 a −27,8 | 269–299 | 957–4925 | 6 |
| vento v=0,3 / 0,6 / 1 | 0,04 / 0,11 / 0,27 | −41 / −31 / −24 | contínuo | 126 / 288 / 629 | 6 |

Estresse: 4 pousos de metal no mesmo instante, direto na saída, chegam a **1,93 (estoura)**; com o master atual (0,8 + compressor padrão) ficam em 0,49; com o limitador proposto, 0,66. O pouso usa 23 nós (evento raro); o teto de ~8 vale para o passo.

Limites: ninguém ouviu; timbre, realismo e equilíbrio precisam de ouvido humano em alto-falante de celular (que quase não reproduz abaixo de ~200 Hz [M]: madeira e pouso podem soar fracos). Não houve teste em iOS nem Android reais, nem medição de CPU em celular.

## 7. Origem e licença

| sons | origem | licença |
|---|---|---|
| passos (7 pisos), roupa, couro, pouso, freada, vento de queda | gerados em tempo real por `passos.js`, escrito para este projeto | original do projeto |
| efeitos, sinos, viola, tambor, música, ambiente atuais | sintetizados em `40-efeitos.js` | original do projeto |
| reverb (resposta ao impulso) | ruído gerado no jogo | original do projeto |
| receitas propostas (lâmina, criaturas, biomas, camadas) | a implementar por síntese | original do projeto |

Nenhum arquivo de áudio, amostra ou código de terceiros foi copiado ou baixado; as fontes serviram só como referência de técnica.
