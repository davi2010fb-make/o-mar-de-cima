// Protótipo: foley 100% sintetizado (WebAudio, sem dependências). Original do projeto; nada baixado.
// somPasso(ctx,saida,piso,forca,pe) · somRoupa(ctx,saida,forca) · somPouso(ctx,saida,piso,forca) · somFreada(ctx,saida,piso) · ventoQueda(ctx,saida)
// forca 0..1; pe 0|1 ou 'E'|'D'. Todos os valores são estimativas de design, ainda não ouvidas por ninguém.
const _bancos = new WeakMap(), _ultimo = {};
const _al = (a, b) => a + Math.random() * (b - a), _lim = v => v < 0 ? 0 : v > 1 ? 1 : v;
function _escolhe(chave, n) { let i = Math.random() * (n - 1) | 0; if (i >= (_ultimo[chave] ?? n)) i++; return _ultimo[chave] = i % n; } // nunca repete a anterior

// ---- buffers: gerados uma vez por contexto, normalizados em 1 ----
function _banco(ctx) {
  let B = _bancos.get(ctx); if (B) return B; const sr = ctx.sampleRate;
  const buf = (seg, f) => { const b = ctx.createBuffer(1, sr * seg | 0, sr), d = b.getChannelData(0); f(d); let m = 0; for (let i = 0; i < d.length; i++) m = Math.max(m, Math.abs(d[i])); for (let i = 0; i < d.length; i++) d[i] /= m || 1; return b; };
  // modos: [Hz, ganho, decaimento (s, constante de tempo)]
  const modal = (modos, clique) => buf(.5, d => { const q = modos.map(([f, g, t]) => [f * _al(.92, 1.09), g * _al(.6, 1.2), t * _al(.8, 1.2), _al(0, 6.28)]); for (let i = 0; i < d.length; i++) { const t = i / sr; let s = (Math.random() * 2 - 1) * clique * Math.exp(-t / .0015); for (const [f, g, k, p] of q) s += g * Math.sin(6.2832 * f * t + p) * Math.exp(-t / k); d[i] = s * Math.min(1, t / .0008) * Math.min(1, (.5 - t) / .02); } });
  // grãos: n estalos por segundo, cada um com duração g0..g1 s; tom = [f0,f1] faz o grão virar "ping" (coral) ou bolha (subida>0)
  const graos = (n, g0, g1, tom, subida = 0) => buf(1.5, d => { for (let k = 0; k < n * 1.5; k++) { const i0 = Math.random() * d.length | 0, L = _al(g0, g1) * sr | 0, a = Math.random() ** 2, f = tom ? _al(tom[0], tom[1]) : 0; let fase = 0; for (let i = 0; i < L && i0 + i < d.length; i++) { const u = i / L; fase += 6.2832 * f * (1 + subida * u) / sr; d[i0 + i] += a * (f ? Math.sin(fase) : Math.random() * 2 - 1) * Math.exp(-5 * u) * Math.min(1, i / 24); } } });
  const branco = buf(2, d => { for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; });
  const marrom = buf(2, d => { let s = 0; for (let i = 0; i < d.length; i++) { s = (s + (Math.random() * 2 - 1) * .06) * .995; d[i] = s; } });
  const quatro = f => [0, 1, 2, 3].map(f);
  return _bancos.set(ctx, B = { branco, marrom,
    calc: { // batidas do calcanhar (4 variantes por piso)
      fofo: quatro(() => modal([[70, 1, .022], [118, .6, .016]], .12)),
      pedra: quatro(() => modal([[190, .5, .012], [1150, .45, .006], [2350, .35, .004], [3900, .25, .003]], 1)),
      madeira: quatro(() => modal([[165, 1, .045], [390, .7, .032], [710, .4, .022], [1180, .2, .014]], .4)),
      metal: quatro(() => modal([[235, .7, .09], [612, .6, .11], [1270, .45, .085], [2140, .3, .06], [3380, .18, .035]], .6)),
    },
    areia: graos(2600, .001, .004), grama: graos(700, .002, .009), cascalho: graos(380, .001, .006),
    coral: graos(520, .003, .011, [1900, 6200]), bolhas: graos(130, .012, .05, [420, 1500], .7), range: graos(95, .002, .004, [700, 1100]),
  }), B;
}

// ---- tijolos ----
function _fonte(ctx, b, t, dur, taxa, destino, laco) { const s = ctx.createBufferSource(); s.buffer = b; s.playbackRate.value = taxa; s.loop = !!laco; s.connect(destino); if (laco) { s.start(t, Math.random() * (b.duration - .05)); s.stop(t + dur); } else s.start(t); return s; }
// camada = fonte -> filtro -> ganho -> saída (3 nós); env = [[tempo relativo, valor], ...]
function _camada(ctx, saida, t, b, tipo, f0, f1, Q, env, taxa = 1) {
  const fim = env[env.length - 1][0], g = ctx.createGain(), p = g.gain; p.setValueAtTime(0, t);
  env.forEach(([dt, v], i) => i && v < env[i - 1][1] ? p.exponentialRampToValueAtTime(Math.max(1e-4, v), t + dt) : p.linearRampToValueAtTime(v, t + dt));
  p.linearRampToValueAtTime(0, t + fim + .01);
  const fl = ctx.createBiquadFilter(); fl.type = tipo; fl.Q.value = Q; fl.frequency.setValueAtTime(f0, t); fl.frequency.exponentialRampToValueAtTime(f1, t + fim);
  fl.connect(g).connect(saida); _fonte(ctx, b, t, fim + .03, taxa, fl, true);
}

// ---- pisos: calc=[banco,ganho] corpo=[ruído,filtro,f0,f1,Q,ganho,dur] tex=[grãos,filtro,f,Q,ganho,dur] ----
const PISOS = {
  areia:   { calc: ['fofo', .12],    corpo: ['branco', 'lowpass', 1500, 500, .5, .16, .11],   tex: ['areia', 'bandpass', 3000, .6, .75, .17] },
  grama:   { calc: ['fofo', .11],    corpo: ['marrom', 'bandpass', 620, 320, .7, .15, .10],   tex: ['grama', 'bandpass', 4200, .7, .75, .19] },
  pedra:   { calc: ['pedra', .24],   corpo: ['branco', 'bandpass', 1400, 800, .9, .14, .055], tex: ['cascalho', 'highpass', 2400, .6, .24, .10] },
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
  _fonte(ctx, B.calc[bk][_escolhe(bk, 4)], t, .5, tom * _al(.96, 1.04), g);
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
  if (Math.random() < .25 + .5 * F) { const g = ctx.createGain(), p = g.gain; p.setValueAtTime(0, t); p.linearRampToValueAtTime(v * .9, t + .03); p.linearRampToValueAtTime(0, t + .13); g.connect(saida); _fonte(ctx, B.range, t, .14, _al(.75, 1.2), g, true); }
}

// aterrissagem: baque grave (2 nós) + dois pés quase juntos (16) + roupa (até 5); evento raro
function somPouso(ctx, saida, piso, forca = .6) {
  const F = _lim(forca), t = ctx.currentTime + .005, o = ctx.createOscillator(), g = ctx.createGain(), d = .1 + .16 * F;
  o.frequency.setValueAtTime(_al(105, 135), t); o.frequency.exponentialRampToValueAtTime(42, t + d);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.08 + .3 * F * F, t + .006); g.gain.exponentialRampToValueAtTime(1e-4, t + d + .06); g.gain.linearRampToValueAtTime(0, t + d + .07);
  o.connect(g).connect(saida); o.start(t); o.stop(t + d + .08);
  const a = Math.random() < .5 ? 0 : 1; _passo(ctx, saida, piso, .45 + .55 * F, a, t); _passo(ctx, saida, piso, .3 + .55 * F, 1 - a, t + _al(.018, .045)); somRoupa(ctx, saida, F);
}

// freada/derrapagem: arrasto de ~0,35 s, 6 nós
function somFreada(ctx, saida, piso) {
  const B = _banco(ctx), P = PISOS[piso] || PISOS.areia, t = ctx.currentTime + .005, d = _al(.28, .42), [gr, gf, fr, gq, gt] = P.tex, v = _al(.85, 1.15);
  const ga = piso === 'metal' ? 2.6 : piso === 'madeira' ? 2.4 : 1;
  const bf = piso === 'metal' ? [1900, 1250, 7] : piso === 'agua' ? [2400, 600, .8] : piso === 'madeira' ? [800, 420, 3] : [2200, 650, .8];
  _camada(ctx, saida, t, B.branco, 'bandpass', bf[0], bf[1], bf[2], [[0, 0], [.04, .15 * ga * v], [d * .6, .09 * ga * v], [d, 1e-4]]);
  _camada(ctx, saida, t, B[gr], gf, fr * 1.15, fr * .7, gq, [[0, 0], [.03, gt * v], [d * .7, gt * .5 * v], [d, 1e-4]], 1.25);
}

// vento de queda contínuo, 6 nós: chame nivel(|vy|/vmax) a cada quadro e parar() ao pousar
function ventoQueda(ctx, saida) {
  const B = _banco(ctx), t = ctx.currentTime;
  const laco = (b, tipo, f, Q) => { const s = ctx.createBufferSource(), fl = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = b; s.loop = true; s.playbackRate.value = _al(.95, 1.05); fl.type = tipo; fl.frequency.value = f; fl.Q.value = Q; g.gain.value = 0; s.connect(fl).connect(g).connect(saida); s.start(t, Math.random()); return [s, fl, g]; };
  const corpo = laco(B.marrom, 'lowpass', 300, .6), assobio = laco(B.branco, 'bandpass', 600, 1.3);
  return {
    nivel(v) { v = _lim(v); const n = ctx.currentTime, r = _al(.9, 1.1); corpo[2].gain.setTargetAtTime(.22 * v ** 1.5, n, .12); corpo[1].frequency.setTargetAtTime(220 + 700 * v, n, .12); assobio[2].gain.setTargetAtTime(.16 * v * v * r, n, .09); assobio[1].frequency.setTargetAtTime((500 + 1700 * v) * r, n, .2); },
    parar() { const n = ctx.currentTime; for (const [s, , g] of [corpo, assobio]) { g.gain.setTargetAtTime(0, n, .06); s.stop(n + .5); } },
  };
}
