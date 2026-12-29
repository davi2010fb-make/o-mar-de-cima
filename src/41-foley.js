// ===== Oficina de som: tudo é sintetizado por WebAudio, em tempo real. Nenhum arquivo de áudio; nada baixado. =====
// Aqui ficam as "peças": buffers gerados, passos, contatos, voz cantada e murmúrio de fala. Quem decide quando tocar é o Som (40-efeitos.js).
// somPasso(ctx,saida,piso,forca,pe) · somRoupa(ctx,saida,forca) · somPouso(ctx,saida,piso,forca) · somFreada(ctx,saida,piso) · ventoQueda(ctx,saida)
// forca 0..1; pe 0|1 ou 'E'|'D'. Os valores são estimativas de design conferidas por medição; ninguém os ouviu ainda.
const _bancos = new WeakMap(), _ultimo = {}, _fontes = { n: 0, pico: 0 };
const _al = (a, b) => a + Math.random() * (b - a), _lim = v => v < 0 ? 0 : v > 1 ? 1 : v;
function _escolhe(chave, n) { let i = Math.random() * (n - 1) | 0; if (i >= (_ultimo[chave] ?? n)) i++; return _ultimo[chave] = i % n; } // nunca repete a anterior
// toda fonte passa por aqui: é a conta de quantas estão vivas (limite de vozes no Som)
function _conta(s, ...fio) { if (++_fontes.n > _fontes.pico) _fontes.pico = _fontes.n; s.onended = () => { _fontes.n--; s.onended = null; try { s.disconnect(); for (const n of fio) n.disconnect(); } catch (e) { } }; return s; } // ao acabar, solta o fio inteiro: nó esquecido ligado custa bateria
const _lixo = []; function _solta(ctx, seg, ...n) { _lixo.push([ctx.currentTime + seg, n]); return n[0]; } // nós de saída, soltos depois da cauda
function _varre(t) { for (let i = _lixo.length; i--;) if (_lixo[i][0] < t) { for (const n of _lixo[i][1]) try { n.disconnect(); } catch (e) { } _lixo[i] = _lixo.at(-1); _lixo.pop(); } }

// ---- buffers: cada um é gerado na primeira vez que é pedido, uma vez por contexto, com pico 1 ----
function _banco(ctx) {
  let B = _bancos.get(ctx); if (B) return B; const sr = ctx.sampleRate;
  const buf = (seg, f) => { const b = ctx.createBuffer(1, sr * seg | 0, sr), d = b.getChannelData(0); f(d); let m = 0; for (let i = 0; i < d.length; i++) m = Math.max(m, Math.abs(d[i])); m = 1 / (m || 1); for (let i = 0; i < d.length; i++) d[i] *= m; return b; };
  const pontas = (d, a = 40, z = sr * .02 | 0) => { for (let i = 0; i < a; i++) d[i] *= i / a; for (let i = 0; i < z; i++) d[d.length - 1 - i] *= i / z; };
  // batida: soma de modos [Hz, ganho, decaimento em s] + clique. Cada variante sai um pouco diferente.
  const modal = (modos, clique, seg = .5, ds = .08) => buf(seg, d => { for (const [f, g, t] of modos) { const w = 6.2832 * f * _al(1 - ds, 1 + ds) / sr, r = Math.exp(-1 / (t * _al(.8, 1.2) * sr)), cr = Math.cos(w) * r, ci = Math.sin(w) * r, a = g * _al(.6, 1.2), p = _al(0, 6.28); let x = Math.cos(p) * a, y = Math.sin(p) * a; for (let i = 0; i < d.length; i++) { d[i] += y; const n = x * cr - y * ci; y = x * ci + y * cr; x = n; } } for (let i = 0; i < sr * .012; i++) d[i] += (Math.random() * 2 - 1) * clique * Math.exp(-i / sr / .0015); pontas(d); });
  // grãos: n estalos por segundo, cada um com g0..g1 s; tom = [f0,f1] vira "ping" (coral) ou bolha (subida>0). Dá a volta no fim: o laço não estala.
  const graos = (n, g0, g1, tom, subida = 0, seg = 1.5) => buf(seg, d => { for (let k = 0; k < n * seg; k++) { const i0 = Math.random() * d.length | 0, L = _al(g0, g1) * sr | 0, a = Math.random() ** 2, f = tom ? _al(tom[0], tom[1]) : 0; let fase = 0; for (let i = 0; i < L; i++) { const u = i / L; fase += 6.2832 * f * (1 + subida * u) / sr; d[(i0 + i) % d.length] += a * (f ? Math.sin(fase) : Math.random() * 2 - 1) * Math.exp(-5 * u) * Math.min(1, i / 24) * Math.min(1, (L - i) / 24); } } });
  // rangido (atrito que prende e solta): trem de impulsos irregular tocando ressonâncias
  const rangido = (seg, r0, r1, modos, falha) => buf(seg, d => { const e = new Float32Array(d.length), giro = _al(1.5, 4), fa = _al(0, 6); let t = .01; while (t < seg - .15) { const u = t / seg, v = r0 + (r1 - r0) * (.5 + .5 * Math.sin(u * giro * 3 + fa)) * (1 - .3 * u); if (Math.random() > falha) e[t * sr | 0] = (.35 + .65 * Math.random()) * Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .7; t += _al(.9, 1.1) / v; } for (const [f, g, k] of modos) { const w = 6.2832 * f * _al(.93, 1.07) / sr, r = Math.exp(-1 / (k * sr)), a = 2 * r * Math.cos(w), b = r * r, s = g * Math.sin(w); let y1 = 0, y2 = 0; for (let i = 0; i < d.length; i++) { const y = e[i] + a * y1 - b * y2; y2 = y1; y1 = y; d[i] += y * s; } } pontas(d, 40, sr * .12 | 0); });
  const ruido = f => (seg, emenda) => buf(seg, d => { const n = emenda * sr | 0, L = d.length, x = new Float32Array(L + n); f(x); for (let i = 0; i < L; i++) d[i] = x[i + n]; for (let i = 0; i < n; i++) { const u = i / n; d[L - n + i] = d[L - n + i] * Math.sqrt(1 - u) + x[i] * Math.sqrt(u); } }); // emenda cruzada: o laço não dá para notar
  const quantos = (n, f) => { const v = []; return new Proxy(v, { get: (o, k) => k in o ? o[k] : +k >= 0 && +k < n ? o[k] = f() : k === 'todos' ? n : undefined }); };
  const R = {
    branco: () => ruido(d => { for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; })(2.7, .05),
    marrom: () => ruido(d => { let s = 0, m = 0; for (let i = 0; i < d.length; i++) { s = (s + (Math.random() * 2 - 1) * .06) * .995; m += (s - m) * .0004; d[i] = s - m; } })(7.3, .8),
    areia: () => graos(2600, .001, .004), grama: () => graos(700, .002, .009), cascalho: () => graos(380, .001, .006), terra: () => graos(900, .001, .005),
    sal: () => graos(300, .0015, .007, [2600, 8200]), coral: () => graos(520, .003, .011, [1900, 6200]), bolhas: () => graos(130, .012, .05, [420, 1500], .7), bolhao: () => graos(16, .05, .16, [130, 480], .9, 3), range: () => graos(95, .002, .004, [700, 1100]),
    camarao: () => graos(26, .0008, .003, 0, 0, 4), // estalos esparsos de recife
    calc: () => ({ // batidas do calcanhar (4 variantes por piso)
      fofo: quantos(4, () => modal([[70, 1, .022], [118, .6, .016]], .12)),
      terra: quantos(4, () => modal([[92, 1, .02], [176, .5, .014], [420, .18, .006]], .35)),
      pedra: quantos(4, () => modal([[190, .5, .012], [1150, .45, .006], [2350, .35, .004], [3900, .25, .003]], 1)),
      sal: quantos(4, () => modal([[130, .8, .014], [880, .4, .007], [3100, .35, .006], [5200, .25, .004]], .9)),
      madeira: quantos(4, () => modal([[165, 1, .045], [390, .7, .032], [710, .4, .022], [1180, .2, .014]], .4)),
      metal: quantos(4, () => modal([[235, .7, .09], [612, .6, .11], [1270, .45, .085], [2140, .3, .06], [3380, .18, .035]], .6)),
    }),
    // corpos que apanham
    oco: () => quantos(4, () => modal([[171, 1, .17], [289, .85, .21], [433, .6, .16], [705, .5, .12], [1130, .34, .08], [1893, .2, .05], [3050, .1, .03]], .9, 1.1, .05)), // escafandro vazio
    casca: () => quantos(4, () => modal([[210, .8, .035], [455, 1, .026], [870, .85, .018], [1520, .6, .011], [2700, .4, .006]], 1.1, .3)),
    lamina: () => quantos(3, () => modal([[1184, .7, .34], [1191, .5, .3], [2467, 1, .3], [2481, .6, .24], [3893, .6, .2], [5317, .4, .13], [7404, .2, .07]], .7, 1.7, .025)),
    tabua: () => quantos(4, () => modal([[86, 1, .1], [141, .8, .08], [233, .7, .055], [402, .45, .036], [655, .28, .02], [1240, .12, .01]], .5, .7)),
    barro: () => quantos(3, () => modal([[520, 1, .034], [893, .7, .024], [1620, .5, .013], [2900, .25, .007]], .9, .3)),
    elo: () => quantos(4, () => modal([[152, .8, .2], [311, 1, .17], [548, .8, .2], [984, .6, .13], [1713, .45, .09], [2850, .28, .05]], .8, 1.2, .07)),
    vidro: () => quantos(3, () => modal([[1868, 1, .5], [1876, .6, .42], [4213, .45, .22], [6931, .25, .1]], .15, 1.9, .03)),
    rangeM: () => quantos(5, () => rangido(_al(.8, 1.7), _al(16, 30), _al(48, 85), [[172, 1, .02], [318, .9, .016], [560, .7, .011], [1040, .45, .007], [1900, .22, .004]], .12)),
    rangeF: () => quantos(4, () => rangido(_al(1.6, 2.6), _al(7, 14), _al(24, 44), [[118, 1, .09], [263, .9, .1], [471, .7, .08], [838, .45, .05], [1460, .3, .03]], .2)),
    pano: () => quantos(4, () => buf(.75, d => { const n = 2 + (Math.random() * 3 | 0), p = Array.from({ length: n }, (_, k) => [.03 + k * _al(.1, .19), _al(.4, 1), _al(.018, .05)]); let l = 0, m = 0; for (let i = 0; i < d.length; i++) { const t = i / sr; let e = 0; for (const [a, g, s] of p) e += g * (t < a ? Math.exp((t - a) / .008) : Math.exp((a - t) / s)); l += ((Math.random() * 2 - 1) - l) * .22; m += (l - m) * .03; d[i] = (l - m) * e; } pontas(d); })),
  };
  B = {}; _bancos.set(ctx, B); for (const k in R) { let v; Object.defineProperty(B, k, { enumerable: true, get: () => v ??= R[k]() }); }
  return B;
}
// gera tudo aos pouquinhos (um item por vez), para não travar um quadro do celular
function _aquece(ctx) { const B = _banco(ctx), f = []; for (const k of ['branco', 'marrom', 'areia', 'terra', 'grama', 'cascalho', 'sal', 'coral', 'bolhas', 'bolhao', 'range', 'camarao']) f.push(() => B[k]); for (const k of ['fofo', 'terra', 'pedra', 'madeira', 'sal', 'metal']) for (let i = 0; i < 4; i++) f.push(() => B.calc[k][i]); for (const k of ['oco', 'casca', 'lamina', 'tabua', 'barro', 'elo', 'vidro', 'rangeM', 'rangeF', 'pano']) for (let i = 0; i < B[k].todos; i++) f.push(() => B[k][i]); const vai = () => { const g = f.shift(); if (!g) return; try { g(); } catch (e) { return; } setTimeout(vai, 25); }; vai(); }

// ---- tijolos ----
const _kr = p => { try { p.automationRate = 'k-rate'; } catch (e) { } return p; }; // filtro e vibrato mudam a cada 128 amostras, não a cada uma: metade do custo
function _fonte(ctx, b, t, dur, taxa, destino, laco, ...fio) { const s = _conta(ctx.createBufferSource(), ...fio); s.buffer = b; s.playbackRate.value = taxa; s.loop = !!laco; s.connect(destino); if (laco) { s.start(t, Math.random() * (b.duration - .05)); s.stop(t + dur); } else s.start(t); return s; }
// camada = fonte -> filtro -> ganho -> saída (3 nós); env = [[tempo relativo, valor], ...]
function _camada(ctx, saida, t, b, tipo, f0, f1, Q, env, taxa = 1) {
  const fim = env[env.length - 1][0], g = ctx.createGain(), p = g.gain; p.setValueAtTime(0, t);
  env.forEach(([dt, v], i) => i && v < env[i - 1][1] ? p.exponentialRampToValueAtTime(Math.max(1e-4, v), t + dt) : p.linearRampToValueAtTime(v, t + dt));
  p.linearRampToValueAtTime(0, t + fim + .01);
  const fl = ctx.createBiquadFilter(); fl.type = tipo; fl.Q.value = Q; _kr(fl.frequency).setValueAtTime(f0, t); fl.frequency.exponentialRampToValueAtTime(f1, t + fim);
  fl.connect(g).connect(saida); _fonte(ctx, b, t, fim + .03, taxa, fl, true, fl, g); return g;
}
// uma batida pronta (buffer modal) com ganho próprio
function _bate(ctx, saida, t, b, v, taxa = 1) { const g = ctx.createGain(); g.gain.value = v; g.connect(saida); _fonte(ctx, b, t, 0, taxa, g, false, g); return g; }
// tom que escorrega: ataque curto, queda exponencial, fim em zero de verdade (sem clique)
function _tom(ctx, saida, t, f0, f1, d, v, tipo = 'sine', ataque = .004) { const g = ctx.createGain(), o = _conta(ctx.createOscillator(), g), p = g.gain; o.type = tipo; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(18, f1), t + d); p.setValueAtTime(0, t); p.linearRampToValueAtTime(v, t + ataque); p.exponentialRampToValueAtTime(Math.max(1e-5, v * .002), t + d); p.linearRampToValueAtTime(0, t + d + .012); o.connect(g).connect(saida); o.start(t); o.stop(t + d + .02); return g; }

// ---- pisos: calc=[banco,ganho] corpo=[ruído,filtro,f0,f1,Q,ganho,dur] tex=[grãos,filtro,f,Q,ganho,dur] ----
const PISOS = {
  areia:   { calc: ['fofo', .12],    corpo: ['branco', 'lowpass', 1500, 500, .5, .16, .11],   tex: ['areia', 'bandpass', 3000, .6, .75, .17] },
  trilha:  { calc: ['terra', .30],   corpo: ['branco', 'bandpass', 760, 420, .8, .17, .075],  tex: ['terra', 'bandpass', 2100, .7, .42, .12] },
  grama:   { calc: ['fofo', .11],    corpo: ['marrom', 'bandpass', 620, 320, .7, .15, .10],   tex: ['grama', 'bandpass', 4200, .7, .75, .19] },
  pedra:   { calc: ['pedra', .40],   corpo: ['branco', 'bandpass', 1400, 800, .9, .23, .055], tex: ['cascalho', 'highpass', 2400, .6, .38, .10] },
  sal:     { calc: ['sal', .24],     corpo: ['branco', 'bandpass', 2900, 1700, .8, .13, .07], tex: ['sal', 'highpass', 2300, .6, .52, .21] },
  madeira: { calc: ['madeira', .34], corpo: ['marrom', 'bandpass', 300, 200, 1.4, .14, .09],  tex: ['cascalho', 'bandpass', 1700, 1, .10, .08] },
  metal:   { calc: ['metal', .22],   corpo: ['branco', 'bandpass', 3100, 2400, 3, .12, .07],  tex: ['cascalho', 'highpass', 3600, .7, .12, .07] },
  agua:    { calc: ['fofo', .16],    corpo: ['branco', 'bandpass', 1300, 380, .8, .26, .22],  tex: ['bolhas', 'lowpass', 3200, .5, .30, .30] },
  coral:   { calc: ['pedra', .15],   corpo: ['branco', 'bandpass', 2000, 1200, 1, .10, .06],  tex: ['coral', 'highpass', 1700, .6, .40, .16] },
};

// 8 nós: calcanhar 2 + corpo 3 + textura 3; a ponta do pé é o 2º pico dos envelopes (0 nós a mais)
function _passo(ctx, saida, piso, forca, pe, t) {
  const B = _banco(ctx), P = PISOS[piso] || PISOS.areia, F = _lim(forca), lado = pe === 1 || pe === 'D' ? 1.025 : .975;
  const vol = (.4 + .75 * F) * _al(.84, 1.16), tom = lado * _al(.93, 1.07), brilho = (.8 + .45 * F) * _al(.88, 1.13);
  const ponta = (.11 - .065 * F) * _al(.85, 1.2); // intervalo calcanhar->ponta: ~100 ms andando, ~45 ms correndo
  const [bk, gk] = P.calc, g = ctx.createGain(); g.gain.value = gk * vol; g.connect(saida);
  _fonte(ctx, B.calc[bk][_escolhe(bk, 4)], t, .5, tom * _al(.96, 1.04), g, false, g);
  const [ru, ft, f0, f1, Q, gc, dc] = P.corpo, c = gc * vol;
  _camada(ctx, saida, t, B[ru], ft, f0 * brilho, f1 * brilho, Q, [[0, 0], [.006, c], [ponta, c * .12], [ponta + .008, c * .55], [ponta + dc, 1e-4]], tom);
  const [gr, gf, fr, gq, gt, dt] = P.tex, x = gt * vol * _al(.8, 1.2);
  _camada(ctx, saida, t + .004, B[gr], gf, fr * brilho, fr * brilho * .8, gq, [[0, 0], [.012, x], [ponta, x * .3], [ponta + .014, x * _al(.55, .9)], [ponta + dt, 1e-4]], tom);
}
function somPasso(ctx, saida, piso, forca = .5, pe = 0) { _passo(ctx, saida, piso, forca, pe, ctx.currentTime + .005); }

// tecido (farfalhar) + couro (rangido de atrito); 5 nós
function somRoupa(ctx, saida, forca = .5) {
  const B = _banco(ctx), F = _lim(forca), t = ctx.currentTime + .005, v = (.05 + .11 * F) * _al(.8, 1.2), d = _al(.11, .19), f = _al(1100, 2000) * (.85 + .5 * F);
  _camada(ctx, saida, t, B.branco, 'bandpass', f, f * _al(1.3, 1.9), .8, [[0, 0], [d * .4, v], [d * .65, v * .45], [d * .8, v * .7], [d, 1e-4]]);
  if (Math.random() < .25 + .5 * F) { const g = ctx.createGain(), p = g.gain; p.setValueAtTime(0, t); p.linearRampToValueAtTime(v * .9, t + .03); p.linearRampToValueAtTime(0, t + .13); g.connect(saida); _fonte(ctx, B.range, t, .14, _al(.75, 1.2), g, true, g); }
}

// aterrissagem: baque grave (2 nós) + dois pés quase juntos (16) + roupa (até 5); evento raro
function somPouso(ctx, saida, piso, forca = .6) {
  const F = _lim(forca), t = ctx.currentTime + .005, d = .1 + .16 * F; _tom(ctx, saida, t, _al(105, 135), 42, d, .08 + .3 * F * F, 'sine', .006);
  if (F > .5) { const B = _banco(ctx), P = PISOS[piso] || PISOS.areia; _camada(ctx, saida, t + .03, B[P.tex[0]], P.tex[1], P.tex[2] * .8, P.tex[2] * .5, .5, [[0, 0], [.03, .3 * F], [.22 + .25 * F, 1e-4]]); } // o chão que assenta depois
  const a = Math.random() < .5 ? 0 : 1; _passo(ctx, saida, piso, .45 + .55 * F, a, t); _passo(ctx, saida, piso, .3 + .55 * F, 1 - a, t + _al(.018, .045)); somRoupa(ctx, saida, F);
}

// freada/derrapagem: arrasto de ~0,35 s, 6 nós
function somFreada(ctx, saida, piso) {
  const B = _banco(ctx), P = PISOS[piso] || PISOS.areia, t = ctx.currentTime + .005, d = _al(.28, .42), [gr, gf, fr, gq, gt] = P.tex, v = _al(.85, 1.15);
  const ga = piso === 'metal' ? 2.6 : piso === 'madeira' ? 6 : 1;
  const bf = piso === 'metal' ? [1900, 1250, 7] : piso === 'agua' ? [2400, 600, .8] : piso === 'madeira' ? [800, 420, 3] : piso === 'sal' ? [3600, 1500, .9] : [2200, 650, .8];
  _camada(ctx, saida, t, B.branco, 'bandpass', bf[0], bf[1], bf[2], [[0, 0], [.04, .15 * ga * v], [d * .6, .09 * ga * v], [d, 1e-4]]);
  _camada(ctx, saida, t, B[gr], gf, fr * 1.15, fr * .7, gq, [[0, 0], [.03, gt * v], [d * .7, gt * .5 * v], [d, 1e-4]], 1.25);
}

// vento de queda contínuo, 6 nós: chame nivel(|vy|/vmax) a cada quadro e parar() ao pousar
function ventoQueda(ctx, saida) {
  const B = _banco(ctx), t = ctx.currentTime;
  const laco = (b, tipo, f, Q) => { const s = _conta(ctx.createBufferSource()), fl = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = b; s.loop = true; s.playbackRate.value = _al(.95, 1.05); fl.type = tipo; _kr(fl.frequency).value = f; fl.Q.value = Q; g.gain.value = 0; s.connect(fl).connect(g).connect(saida); s.start(t, Math.random()); s.addEventListener('ended', () => _solta(ctx, .1, fl, g)); return [s, fl, g]; };
  const corpo = laco(B.marrom, 'lowpass', 300, .6), assobio = laco(B.branco, 'bandpass', 600, 1.3);
  return {
    nivel(v) { v = _lim(v); const n = ctx.currentTime, r = _al(.9, 1.1); corpo[2].gain.setTargetAtTime(.3 * v ** 1.5, n, .12); corpo[1].frequency.setTargetAtTime(220 + 700 * v, n, .12); assobio[2].gain.setTargetAtTime(.16 * v * v * r, n, .09); assobio[1].frequency.setTargetAtTime((500 + 1700 * v) * r, n, .2); },
    parar() { const n = ctx.currentTime; for (const [s, , g] of [corpo, assobio]) { g.gain.cancelScheduledValues(n); g.gain.setTargetAtTime(0, n, .06); s.stop(n + .5); } },
  };
}

// ---- golpes: 1) antecipação, 2) corte no ar, 3) contato + cauda conforme o corpo atingido ----
// antecipação: braço que arma o golpe (pano, couro da empunhadura) e o ar puxado; pes = golpe pesado
function somArma(ctx, saida, pes) { const B = _banco(ctx), t = ctx.currentTime + .004, d = pes ? .2 : .11, v = pes ? .22 : .15; _camada(ctx, saida, t, B.branco, 'bandpass', _al(900, 1200), _al(1700, 2300), 1, [[0, 0], [d * .75, v], [d, 1e-4]]); _camada(ctx, saida, t, B.range, 'bandpass', 900, 1300, 1, [[0, 0], [d * .5, v * .9], [d, 1e-4]], _al(.6, .9)); }
// corte no ar: o assobio sobe e desce como quem passa perto; lâmina acrescenta um fio de metal
function somCorte(ctx, saida, pes, lamina = 1) {
  const B = _banco(ctx), t = ctx.currentTime + .004, k = _al(.9, 1.12), d = (pes ? .27 : .165) * _al(.92, 1.1), f = (pes ? 620 : 1150) * k, g = ctx.createGain(), p = g.gain, v = pes ? .95 : .72;
  const s = ctx.createBiquadFilter(); s.type = 'bandpass'; s.Q.value = 2.1; _kr(s.frequency); s.frequency.setValueAtTime(f * .45, t); s.frequency.exponentialRampToValueAtTime(f * 2.3, t + d * .5); s.frequency.exponentialRampToValueAtTime(f * .7, t + d); p.setValueAtTime(0, t); p.linearRampToValueAtTime(v * .3, t + d * .25); p.linearRampToValueAtTime(v, t + d * .5); p.exponentialRampToValueAtTime(1e-4, t + d); p.linearRampToValueAtTime(0, t + d + .01); s.connect(g).connect(saida); _fonte(ctx, B.branco, t, d + .02, 1, s, true, s, g);
  _camada(ctx, saida, t, B.marrom, 'bandpass', 160 * k, 330 * k, .8, [[0, 0], [d * .5, pes ? 1.1 : .5], [d * 1.15, 1e-4]], 1.6);
  if (lamina) { const l = _bate(ctx, saida, t + d * .35, B.lamina[_escolhe('lam', 3)], 0, k * 1.25); l.gain.setValueAtTime(0, t); l.gain.linearRampToValueAtTime(pes ? .035 : .024, t + d * .6); l.gain.setTargetAtTime(0, t + d * .7, .07); }
}
// contato: material + força. rev = envio para a sala (a cauda)
const _CORPOS = {
  oco(ctx, o, t, B, p, k) { _bate(ctx, o, t, B.oco[_escolhe('oco', 4)], p ? .5 : .36, k * (p ? .84 : 1)); _bate(ctx, o, t, B.calc.metal[_escolhe('metal', 4)], .3, k * 1.3); _camada(ctx, o, t, B.branco, 'bandpass', 2600, 900, .8, [[0, 0], [.002, .5], [.05, 1e-4]]); _camada(ctx, o, t + .05, B.bolhas, 'lowpass', 1100, 480, .7, [[0, 0], [.05, p ? .34 : .2], [p ? .5 : .34, 1e-4]], .55); }, // chapa oca, e a água que balança lá dentro
  pele(ctx, o, t, B, p, k) { _tom(ctx, o, t, 235 * k, 92, .15, .55); _camada(ctx, o, t, B.marrom, 'lowpass', 1300, 380, .7, [[0, 0], [.003, 1.5], [.09, 1e-4]], 1.5); _tom(ctx, o, t + .03, 410 * k, 760 * k, .13, .07, 'triangle', .02); _camada(ctx, o, t + .02, B.bolhas, 'bandpass', 1500, 800, .8, [[0, 0], [.02, .22], [.17, 1e-4]]); }, // couro esticado, com um chiado de borracha
  gelatina(ctx, o, t, B, p, k) { _tom(ctx, o, t, 300 * k, 120, .14, .4); _bate(ctx, o, t, B.vidro[_escolhe('vid', 3)], .07, k * .5); _camada(ctx, o, t, B.bolhas, 'lowpass', 1800, 700, .7, [[0, 0], [.008, .5], [.26, 1e-4]], .8); },
  casca(ctx, o, t, B, p, k) { _bate(ctx, o, t, B.casca[_escolhe('cas', 4)], p ? .85 : .62, k * (p ? .8 : 1)); _tom(ctx, o, t, 128 * k, 52, .13, .42); _camada(ctx, o, t + .006, B.cascalho, 'bandpass', 2300, 1300, .7, [[0, 0], [.004, .55], [.05, .12], [.24, 1e-4]], .8); }, // carapaça grossa e lascas
  corda(ctx, o, t, B, p, k) { _bate(ctx, o, t, B.tabua[_escolhe('tab', 4)], .4, k * 1.5); _camada(ctx, o, t, B.marrom, 'bandpass', 700, 300, .8, [[0, 0], [.003, 1.4], [.1, 1e-4]], 1.4); _camada(ctx, o, t + .02, B.range, 'bandpass', 1000, 700, .8, [[0, 0], [.02, .3], [.2, 1e-4]], .7); },
  agua(ctx, o, t, B, p, k) { _tom(ctx, o, t, 190 * k, 60, .22, .45); _camada(ctx, o, t, B.branco, 'bandpass', 1700, 420, .8, [[0, 0], [.006, .5], [.26, 1e-4]]); _bate(ctx, o, t, B.vidro[_escolhe('vid', 3)], .09, k * .3); _camada(ctx, o, t + .03, B.bolhas, 'lowpass', 1500, 700, .6, [[0, 0], [.03, .34], [.5, 1e-4]], .7); },
  escama(ctx, o, t, B, p, k) { _CORPOS.pele(ctx, o, t, B, p, k * .75); _bate(ctx, o, t, B.oco[_escolhe('oco', 4)], .14, k * 1.9); },
  chao(ctx, o, t, B, p, k) { _tom(ctx, o, t, 120 * k, 44, .2, .5); _camada(ctx, o, t, B.marrom, 'lowpass', 900, 240, .6, [[0, 0], [.004, 1.5], [.16, 1e-4]], 1.4); _camada(ctx, o, t + .02, B.terra, 'bandpass', 1900, 1000, .6, [[0, 0], [.02, .4], [.32, 1e-4]]); },
};
function somContato(ctx, saida, rev, mat, pes) {
  const B = _banco(ctx), t = ctx.currentTime + .004, k = _al(.93, 1.08), o = ctx.createGain(); o.gain.value = pes ? .74 : .56; o.connect(saida); if (rev) { const r = ctx.createGain(); r.gain.value = pes ? .34 : .2; o.connect(r).connect(rev); _solta(ctx, 3, r); } _solta(ctx, 3, o);
  _camada(ctx, o, t, B.branco, 'highpass', 2800, 1800, .5, [[0, 0], [.001, pes ? .42 : .34], [.018, 1e-4]]); // a mordida: 18 ms agudos marcam o instante do contato, até no alto-falante do celular
  _CORPOS[mat in _CORPOS ? mat : 'chao'](ctx, o, t, B, pes, k);
  if (pes) { _tom(ctx, o, t + .004, 82, 34, .32, .62, 'sine', .008); _camada(ctx, o, t + .09, B.cascalho, 'bandpass', 1900, 1100, .6, [[0, 0], [.03, .2], [.42, 1e-4]], .9); }
}
// sabre na defesa: seco (bloqueio) ou cantado (aparo no tempo certo)
function somAco(ctx, saida, rev, aparo) {
  const B = _banco(ctx), t = ctx.currentTime + .004, k = _al(.96, 1.05), o = ctx.createGain(); o.gain.value = .8; o.connect(saida); const r = ctx.createGain(); r.gain.value = aparo ? .4 : .14; o.connect(r).connect(rev); _solta(ctx, 3, o, r);
  _camada(ctx, o, t, B.branco, 'highpass', 4200, 2600, .6, [[0, 0], [.001, aparo ? .4 : .3], [.03, 1e-4]]); _bate(ctx, o, t, B.calc.metal[_escolhe('metal', 4)], aparo ? .22 : .34, k);
  const l = _bate(ctx, o, t, B.lamina[_escolhe('lam', 3)], aparo ? .3 : .2, k * (aparo ? 1 : .82)); if (!aparo) l.gain.setTargetAtTime(0, t + .03, .06); _tom(ctx, o, t, aparo ? 150 : 175, 62, aparo ? .16 : .12, aparo ? .3 : .34);
  if (aparo) _bate(ctx, o, t + .012, B.lamina[_escolhe('lam', 3)], .13, k * 1.498);
}
// postura quebrada: ranger curto, estouro, e as partes que caem
function somRacha(ctx, saida, rev, mat) {
  const B = _banco(ctx), t = ctx.currentTime + .004, o = ctx.createGain(); o.gain.value = .66; o.connect(saida); const r = ctx.createGain(); r.gain.value = .35; o.connect(r).connect(rev); _solta(ctx, 3, o, r); const m = mat === 'oco' || mat === 'escama' ? B.oco : mat === 'casca' ? B.casca : B.tabua, n = m === B.oco ? 'oco' : m === B.casca ? 'cas' : 'tab';
  _camada(ctx, o, t, B.range, 'bandpass', 500, 1700, .8, [[0, 0], [.05, .5], [.07, 1e-4]], 1.3); const a = t + .055;
  _camada(ctx, o, a, B.branco, 'bandpass', 3000, 500, .6, [[0, 0], [.002, .75], [.2, 1e-4]]); _tom(ctx, o, a, 165, 38, .34, .7); _bate(ctx, o, a, m[_escolhe(n, 4)], .55, .72); _bate(ctx, o, a + .01, m[_escolhe(n, 4)], .3, 1.12);
  for (let i = 0, q = a + .13; i < 3; i++, q += _al(.06, .13)) _bate(ctx, o, q, m[_escolhe(n, 4)], .16 - i * .04, _al(1.3, 1.9)); _camada(ctx, o, a + .06, B.cascalho, 'bandpass', 2400, 1400, .6, [[0, 0], [.03, .35], [.5, 1e-4]]);
}

// ---- voz cantada: boca fechada, sem palavra. Uma cantora só; notas seguidas se ligam (a mesma voz escorrega de uma para a outra) ----
let _ondas = new WeakMap(); function _ondaVoz(ctx, k, n) { let o = _ondas.get(ctx); if (!o) _ondas.set(ctx, o = {}); const c = k + '|' + n; if (o[c]) return o[c]; const re = new Float32Array(n + 1), im = new Float32Array(n + 1); for (let i = 1; i <= n; i++) im[i] = 1 / i ** k; return o[c] = ctx.createPeriodicWave(re, im); }
function somCantora(ctx, saida, rev) {
  const B = _banco(ctx), G = v => { const g = ctx.createGain(); g.gain.value = v; return g; }, F = (tp, f, Q, gn = 0) => { const b = ctx.createBiquadFilter(); b.type = tp; b.frequency.value = f; b.Q.value = Q; b.gain.value = gn; return b; }, O = (f, w) => { const o = _conta(ctx.createOscillator()); if (w) o.setPeriodicWave(w); o.frequency.value = f; return o; };
  const w = _ondaVoz(ctx, 1.25, 16), a = O(294, w), b = O(294, w), vib = O(5), der = O(.63), ond = O(.83), vibG = G(0), derG = G(3.5), ondG = G(0), soma = G(1), bG = G(.32), nasal = F('peaking', 270, 1.1, 5), cava = F('peaking', 980, 1.4, -9), brilho = F('peaking', 2350, 1.6, 6), env = G(0), lp = F('lowpass', 700, .5), seco = G(0), molh = G(0), ar = _conta(ctx.createBufferSource()), arF = F('bandpass', 2100, .7), arG = G(0);
  b.detune.value = 5; vib.connect(vibG); der.connect(derG); for (const o of [a, b]) { _kr(o.detune); vibG.connect(o.detune); derG.connect(o.detune); } a.connect(soma); b.connect(bG).connect(soma); soma.connect(nasal).connect(cava).connect(brilho).connect(env); ar.buffer = B.branco; ar.loop = true; ar.connect(arF).connect(arG).connect(env); ond.connect(ondG).connect(env.gain); env.connect(lp); lp.connect(seco).connect(saida); lp.connect(molh).connect(rev);
  const L = [a, b, vib, der, ond, ar], eu = { morta: false, fim: 0, canta }; for (const o of L) o.start(ctx.currentTime); a.addEventListener('ended', () => { eu.morta = true; });
  const vai = (p, v, t, k) => p.setTargetAtTime(v, t, k);
  function canta(f, vol, seg, longe) {
    const t = ctx.currentTime + .012, liga = t < eu.fim + .16, at = longe ? .068 : .028, alt = f > 500 ? 1.08 : f < 300 ? .94 : 1, v = vol * (longe ? .62 : .42) * alt, longa = seg > .85, resp = !longe && seg >= 1.1 && seg < 2, dur = resp ? seg - .24 : seg; // ataque: ~120 ms de longe, ~60 ms de perto
    for (const p of [a.frequency, b.frequency, env.gain, vibG.gain]) p.cancelScheduledValues(t);
    for (const o of [a, b]) { if (!liga) o.frequency.setValueAtTime(f * .972, t); vai(o.frequency, f, t, liga ? .026 : .035); }
    if (!liga) { vai(lp.frequency, longe ? 700 : 2400, t, .001); vai(seco.gain, longe ? .5 : 1, t, .001); vai(molh.gain, longe ? 1.15 : .2, t, .001); vai(arG.gain, longe ? .02 : .05, t, .001); vai(ondG.gain, longe ? v * .07 : 0, t, .02); }
    if (liga) vai(env.gain, v * .66, t, .018); const s = liga ? t + .045 : t; vai(env.gain, v * .93, s, at); vai(env.gain, v * 1.06, s + dur * .3, .18); if (longa) vai(env.gain, v * .78, s + dur * .7, .22); vai(env.gain, 0, t + dur + .05, longe ? .16 : .075);
    vai(vibG.gain, 3, t, .03); if (seg > .3) vai(vibG.gain, longa ? 17 : 13, t + Math.min(.3, seg * .4), .12); vib.frequency.setValueAtTime(_al(4.8, 5.25), t);
    if (resp) _camada(ctx, saida, t + dur + .06, B.branco, 'bandpass', 1500, 2500, .9, [[0, 0], [.13, vol * .16], [.19, 1e-4]]); // toma ar entre os versos
    eu.fim = t + seg; for (const o of L) o.stop(t + seg + 1.6);
  }
  a.addEventListener('ended', () => _solta(ctx, 1, lp, env, seco, molh, soma, brilho, cava, nasal, arG, arF, bG, vibG, derG, ondG));
  return eu;
}

// ---- murmúrio de fala: um timbre por personagem, sílaba a sílaba do texto na tela. Sem palavra inteligível, curto e baixo. ----
// f: tom (Hz) · r: sílabas por segundo · fo: tamanho da boca · lp: abafado · ar: sopro · ro: rouquidão · cv: quanto a melodia varia
const VOZES = {
  'Baltazar': { f: 94, r: 3.6, fo: .88, lp: 1500, v: .72, ar: .12, ro: .3, cv: .035, cai: .1 }, // grave e seco: cai no fim, sílabas curtas
  'Lia': { f: 232, r: 6.4, fo: 1.13, lp: 3300, v: .62, ar: .05, ro: 0, cv: .1, cai: .03 }, // rápida e clara
  'Caíque': { f: 142, r: 5.6, fo: 1, lp: 2700, v: .74, ar: .14, ro: 0, cv: .12, cai: -.04 }, // leve, termina para cima
  'Zefa': { f: 171, r: 4.4, fo: 1.02, lp: 2300, v: .6, ar: .3, ro: .75, cv: .06, cai: .08 }, // rouca
  'Tomé': { f: 108, r: 3.5, fo: .94, lp: 1050, v: .62, ar: .32, ro: 0, cv: .04, cai: .06 }, // baixo, quase sussurro
  'Maré': { f: 156, r: 2.7, fo: .97, lp: 1300, v: .28, ar: .2, ro: 0, cv: .05, cai: .05, eco: 1.1, dois: 1 }, // enorme e macia
  'Voz do alto': { f: 156, r: 2.5, fo: .97, lp: 640, v: .27, ar: .1, ro: 0, cv: .05, cai: .05, eco: 1.8, dois: 1 }, // a mesma, através da água
  'Iúna': { f: 203, r: 4.7, fo: 1.08, lp: 2500, v: .66, ar: .1, ro: 0, cv: .06, cai: .06 }, // médio
};
const _VOGAIS = { a: [760, 1300], á: [820, 1350], â: [620, 1200], ã: [600, 1150], à: [760, 1300], e: [480, 1950], é: [590, 1850], ê: [420, 2080], i: [310, 2350], í: [310, 2400], o: [470, 900], ó: [580, 980], ô: [410, 850], õ: [470, 950], u: [340, 760], ú: [330, 720] };
// texto -> sílabas [vogal, tônica, consoante antes, pausa depois]
function _silabas(tx, max) { const S = [], s = tx.toLowerCase().replace(/<[^>]*>/g, ''), re = /([bcçdfghjklmnpqrstvwxyz]*)([aeiouáàâãéêíóôõú]+)|([.!?…]+|[,;:])/g; let m; while ((m = re.exec(s)) && S.length < max) { if (m[3]) { if (S.length) S[S.length - 1][3] = m[3][0] === ',' || m[3][0] === ';' || m[3][0] === ':' ? .12 : .26; continue; } const v = [...m[2]].find(c => 'áàâãéêíóôõú'.includes(c)) || m[2][0]; S.push([v, m[2].length > 1 || 'áâãéêíóôõú'.includes(v), m[1].slice(-2), 0]); } return S; }
function somFala(ctx, saida, rev, quem, texto = '') {
  let V = VOZES[quem]; if (!V) { let h = 0; for (const c of quem) h = (h * 31 + c.charCodeAt(0)) % 997; V = { f: 110 + h % 120, r: 4.6, fo: .95 + h % 7 * .02, lp: 2200, v: .75, ar: .12, ro: 0, cv: .06, cai: .05 }; }
  const S = _silabas(texto, V.r > 5 ? 12 : V.r < 3 ? 6 : 9); if (!S.length) S.push(['u', 1, 'm', 0], ['a', 0, 'm', 0]); const B = _banco(ctx), t0 = ctx.currentTime + .02, perg = /\?\s*$/.test(texto), G = v => { const g = ctx.createGain(); g.gain.value = v; return g; }, F = (tp, f, Q) => { const b = ctx.createBiquadFilter(); b.type = tp; b.frequency.value = f; b.Q.value = Q; return b; };
  const o = _conta(ctx.createOscillator()), w = _ondaVoz(ctx, V.lp < 1600 ? 1.15 : .95, 32), F1 = F('bandpass', 500, 5), F2 = F('bandpass', 1400, 8), F3 = F('bandpass', 2750 * V.fo, 8), g2 = G(.62), g3 = G(.3), corpo = G(.1), am = G(0), lp = F('lowpass', V.lp, .6), mestre = G(V.v * .4), ru = _conta(ctx.createBufferSource()), ruG = G(V.ar * .16), fr = G(0), frF = F('highpass', 3300, .6); _kr(F1.frequency); _kr(F2.frequency);
  o.setPeriodicWave(w); ru.buffer = B.branco; ru.loop = true; o.connect(F1).connect(am); o.connect(F2).connect(g2).connect(am); o.connect(F3).connect(g3).connect(am); o.connect(corpo).connect(am); ru.connect(ruG); ruG.connect(F2); ruG.connect(F3); am.connect(lp).connect(mestre); ru.connect(frF).connect(fr).connect(mestre); mestre.connect(saida); if (V.eco) { const e = G(V.eco); mestre.connect(e).connect(rev); } else { const e = G(.06); mestre.connect(e).connect(rev); }
  const L = [o, ru]; if (V.dois) { const p = _conta(ctx.createOscillator()), g = G(.55); p.setPeriodicWave(w); p.detune.value = 9; p.connect(g).connect(F1); g.connect(corpo); L.push(p); const q = _conta(ctx.createOscillator()), h = G(.3); q.detune.value = -1200; q.connect(h).connect(am); L.push(q); }
  if (V.ro) { const r = _conta(ctx.createOscillator()), g = G(V.ro * .45), s = G(1); r.type = 'sawtooth'; r.frequency.value = 27 + V.f * .07; am.disconnect(); am.connect(s).connect(lp); r.connect(g).connect(s.gain); L.push(r); }
  F2.frequency.setValueAtTime(1400 * V.fo, t0); const p = am.gain; p.setValueAtTime(0, t0); fr.gain.setValueAtTime(0, t0); let t = t0; const n = S.length;
  S.forEach(([v, ton, c, pausa], i) => { const u = i / Math.max(1, n - 1), fim = i === n - 1 || pausa > .2; let d = _al(.88, 1.12) / V.r * (ton ? 1.15 : .92) * (fim ? 1.35 : 1); const f = V.f * (1 + V.cv * .8 - V.cai * u * 1.6 + _al(-V.cv, V.cv) + (ton ? V.cv * .9 : 0) + (perg && i === n - 1 ? .24 : 0)), [f1, f2] = _VOGAIS[v] || _VOGAIS.a, k = 1 - .16 * u, nas = /[mn]/.test(c), sib = /[sçzxjfv]|ch/.test(c), oc = /[ptkcqbdg]/.test(c) && !sib;
    if (sib) { fr.gain.setValueAtTime(0, t); fr.gain.linearRampToValueAtTime(.17 * k, t + .02); fr.gain.linearRampToValueAtTime(0, t + .062); t += .04; } else if (oc) t += .022;
    const ini = t + (nas ? .045 : .02); if (nas) { p.setValueAtTime(0, t); p.linearRampToValueAtTime(.42 * k, t + .02); } else p.setValueAtTime(0, t); p.linearRampToValueAtTime(k * (ton ? 1 : .8), ini + .022); p.linearRampToValueAtTime(k * .7, t + d * .62); p.linearRampToValueAtTime(0, t + d);
    for (const x of L) if (x.frequency && x.setPeriodicWave && (x === o || x.detune.value)) { x.frequency.setValueAtTime(f * (i ? .985 : .96), t); x.frequency.linearRampToValueAtTime(f, t + d * .35); x.frequency.linearRampToValueAtTime(f * (perg && i === n - 1 ? 1.16 : fim ? .92 : .98), t + d); }
    F1.frequency.setValueAtTime((nas ? 280 : f1 * .75) * V.fo, t); F1.frequency.linearRampToValueAtTime(f1 * V.fo, ini + .04); F2.frequency.linearRampToValueAtTime(f2 * V.fo, ini + .05); t += d + pausa; });
  mestre.gain.setValueAtTime(V.v * .4, t0); for (const x of L) { x.start(t0); x.stop(t + .12); } o.addEventListener('ended', () => _solta(ctx, 1, mestre, am, lp, F1, F2, F3, g2, g3, corpo, ruG, fr, frF));
  return { fim: t, para() { const n = ctx.currentTime; mestre.gain.cancelScheduledValues(n); mestre.gain.setTargetAtTime(0, n, .025); for (const x of L) x.stop(n + .2); } };
}
// respiração: fundo (0..1) e quanto dura; puxa e solta, com formantes de boca aberta
function somRespira(ctx, saida, t, v, puxa, solta) { const B = _banco(ctx); if (puxa) _camada(ctx, saida, t, B.branco, 'bandpass', 1300, 2300, 1.1, [[0, 0], [puxa * .7, v], [puxa, 1e-4]]); if (solta) { const s = t + (puxa ? puxa + .08 : 0); _camada(ctx, saida, s, B.branco, 'bandpass', 1500, 750, .9, [[0, 0], [solta * .18, v * .9], [solta, 1e-4]]); _camada(ctx, saida, s, B.branco, 'bandpass', 520, 380, 1.6, [[0, 0], [solta * .2, v * .5], [solta, 1e-4]]); } }
