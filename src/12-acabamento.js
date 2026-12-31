// ===== Folha de acabamentos (trim sheet): 8 faixas geradas aqui, sem nenhuma imagem baixada =====
// R altura (serve de cor e de relevo), G rugosidade, BA normal derivada da altura (bump -> normal)
function texAcabamentos() {
  const L = 256, A = 128, d = new Uint8Array(L * A * 8 * 4), r = rng(91), tab = {};
  const pn = (u, v, pu, pv, s = 0) => { const k = pu * 4096 + pv + s * 1e8, T0 = tab[k] ||= Float32Array.from({ length: pu * pv }, r); u = (u % 1 + 1) % 1 * pu; v = (v % 1 + 1) % 1 * pv; const a = u | 0, b = v | 0; let x = u - a, y = v - b; x = x * x * (3 - 2 * x); y = y * y * (3 - 2 * y); const a2 = (a + 1) % pu, b2 = (b + 1) % pv; return lerp(lerp(T0[b * pu + a], T0[b * pu + a2], x), lerp(T0[b2 * pu + a], T0[b2 * pu + a2], x), y); };
  const cel = (u, v, n, s) => { let m = 9; const U0 = u * n, V0 = v * n, a = Math.floor(U0), b = Math.floor(V0); for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const x = (a + i + n) % n / n, y = (b + j + n) % n / n, dx = a + i + .2 + .6 * pn(x + .001, y + .001, n, n, s) - U0, dy = b + j + .2 + .6 * pn(x + .001, y + .001, n, n, s + 1) - V0; m = Math.min(m, dx * dx + dy * dy); } return Math.sqrt(m); };
  const F = [
    () => [.5, .5],
    (u, v) => { const a = u * 28, b = v * 28, x = a % 1, y = b % 1, c = ((a | 0) + (b | 0)) & 1, h = c ? Math.sin(x * Math.PI) * .75 + .25 * Math.sin(y * Math.PI) : Math.sin(y * Math.PI) * .75 + .25 * Math.sin(x * Math.PI); return [h * .75 + pn(u, v, 6, 6) * .25, .6 + .3 * (1 - h)]; },
    (u, v) => { const a = Math.min(1, Math.abs(pn(u, v, 9, 9) - pn(u, v, 17, 17, 3)) * 5), b = Math.min(1, Math.abs(pn(u, v, 24, 24, 5) - .5) * 6); return [.25 + .5 * a + .25 * b, .75 - .35 * a]; },
    (u, v) => { const t = v * 4, k = t | 0, y = t % 1, f = Math.min(1, Math.min(y, 1 - y) * 14), g = pn(u + k * .27, v, 3, 64) * .55 + pn(u, v, 7, 128, 2) * .3 + pn(u + k * .4, v, 5, 5, 4) * .15, no = Math.hypot((u + k * .25) % 1 - .5, (y - .5) * .25) * 30, pr = no < .55 ? .15 : 0; return [(.25 + .65 * g) * (.25 + .75 * f) - pr + (.08 * pn(k / 4, .1, 4, 4, 7)), .55 + .35 * g]; },
    (u, v) => { const n = pn(u, v, 5, 5) * .45 + pn(u, v, 13, 13, 1) * .3 + pn(u, v, 41, 41, 2) * .25, p = ss(.12, .34, cel(u, v, 9, 11)); return [n * (.45 + .55 * p), .9 - .25 * n]; },
    (u, v) => { const o = .5 + .5 * Math.sin((v * 7 + pn(u, v, 3, 3) * .9 + pn(u, v, 9, 9, 2) * .25) * TAU); return [o * .55 + pn(u, v, 64, 64, 3) * .45, .85]; },
    (u, v) => { const g = pn(u, v, 3, 128) * .6 + pn(u, v, 9, 90, 2) * .4, m = pn(u, v, 6, 6, 3); return [.45 + .3 * g + .2 * m, .3 + .5 * m + .2 * g]; },
    (u, v) => { const c = ss(.0, .62, cel(u, v, 11, 21)), re = Math.hypot(((u * 8) % 1 - .5) * .5, (v - .1) * 4) , rb = ss(.2, .12, re), m = pn(u, v, 7, 7, 5); return [.3 + .4 * c + .35 * rb + .1 * m, .35 + .45 * m]; }];
  const al = new Float32Array(L * A);
  for (let f = 0; f < 8; f++) { for (let y = 0; y < A; y++) for (let x = 0; x < L; x++) { const v = (((y + .5) / A - .05) / .9 + 1) % 1, o = F[f](x / L, v), i = (f * A + y) * L + x; al[y * L + x] = clamp(o[0]); d[i * 4] = clamp(o[0]) * 255; d[i * 4 + 1] = clamp(o[1]) * 255; } for (let y = 0; y < A; y++) for (let x = 0; x < L; x++) { const i = (f * A + y) * L + x, dx = al[y * L + (x + 1) % L] - al[y * L + (x + L - 1) % L], dy = al[Math.min(A - 1, y + 1) * L + x] - al[Math.max(0, y - 1) * L + x]; d[i * 4 + 2] = clamp(.5 - dx * 1.6) * 255; d[i * 4 + 3] = clamp(.5 - dy * 1.6) * 255; } }
  const t = new THREE.DataTexture(d, L, A * 8); t.wrapS = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
}
// gerada em inicia(), já com a tela de progresso à vista

// ===== Sombras com penumbra real: nítidas junto ao objeto, macias longe dele =====
const CH_SOMBRA = THREE.ShaderChunk.shadowmap_pars_fragment;
function preparaSombra() {
  const a = '#elif defined( SHADOWMAP_TYPE_PCF_SOFT )', b = '#elif defined( SHADOWMAP_TYPE_VSM )', i = CH_SOMBRA.indexOf(a), k = CH_SOMBRA.indexOf(b); if (i < 0 || k < 0) return; const [nb, nf] = q.pen, tex = 2 * q.raioS / q.sombra;
  THREE.ShaderChunk.shadowmap_pars_fragment = CH_SOMBRA.slice(0, i) + a + `
    vec2 tz=1./shadowMapSize;float ig=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853,nb=0.,bl=0.,ac=0.;
    for(int i=0;i<${nb};i++){float r=sqrt((float(i)+.5)/${nb}.)*${(.5 / tex).toFixed(2)},an=float(i)*2.39996+ig;float z=unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+vec2(cos(an),sin(an))*r*tz));if(z<shadowCoord.z){nb+=1.;bl+=z;}}
    if(nb<.5)shadow=1.;else{float pn=clamp((shadowCoord.z-bl/nb)*${(259 * .06 / tex).toFixed(1)},1.1,${(1 / tex).toFixed(1)});
    for(int i=0;i<${nf};i++){float r=sqrt((float(i)+.5)/${nf}.)*pn,an=float(i)*2.39996+ig;ac+=step(shadowCoord.z,unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+vec2(cos(an),sin(an))*r*tz)));}shadow=ac/${nf}.;}
  ` + CH_SOMBRA.slice(k);
}
preparaSombra();

// ===== Luz que não chega não se calcula: mesma imagem, menos conta por pixel =====
{ const K = THREE.ShaderChunk, troca = (n, a, b) => { if (K[n].includes(a)) K[n] = K[n].replaceAll(a, b); else console.warn('trecho do three.js mudou:', n); };
  troca('lights_physical_pars_fragment', 'vec3 irradiance = dotNL * directLight.color;', 'vec3 irradiance = dotNL * directLight.color; if ( irradiance.r + irradiance.g + irradiance.b <= 0.0 ) return;'); // lâmpada fora de alcance ou de costas
  troca('lights_fragment_begin', '( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap', '( directLight.visible && receiveShadow && dot( geometryNormal, directLight.direction ) > 0.0 ) ? getShadow( directionalShadowMap'); // face virada contra o sol já é escura: não procura sombra
  // reflexo do ambiente em superfície fosca é a própria luz do ambiente (só no celular)
  troca('lights_fragment_maps', 'radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );', '\n#if defined( QT ) && QT < 2\nif ( material.roughness > .62 ) radiance += iblIrradiance * .31831; else\n#endif\nradiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );'); }
