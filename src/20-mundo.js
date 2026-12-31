// ===== O leito do antigo oceano =====
const S = 1200, HS = S / 2, NC = 960, NV = NC + 1, CEL = 1.25, MAR = 125; // MAR: altura da superfície do oceano que virou céu
const HM = new Float32Array(NV * NV), BIO = new Uint8Array(NV * NV);
let corTex = new Uint8Array(NV * NV * 4), nrmTex = new Uint8Array(NV * NV * 4), chaoTex = new Uint8Array(NV * NV * 2); // cor, relevo e caminho pisado + umidade: soltos depois do mapa pronto
const mascara = new Uint8Array(NV * NV), trilha = new Float32Array(NV * NV);
const BIOMAS = [{ id: 'prado', nome: 'Prado das Quilhas', x: 0, z: 330, frase: 'onde os barcos viraram casas' }, { id: 'coral', nome: 'Floresta de Coral', x: -330, z: 70, frase: 'ela ainda respira devagar' }, { id: 'navios', nome: 'Cemitério de Navios', x: 340, z: 70, frase: 'ninguém avisou os que navegavam' }, { id: 'sal', nome: 'Espelho de Sal', x: 0, z: -330, frase: 'aqui o céu olha de volta' }];
const ANCORAS = [{ x: -360, z: 40, n: 'Âncora de Coral' }, { x: 370, z: 40, n: 'Âncora dos Afogados' }, { x: 10, z: -385, n: 'Âncora do Espelho' }], TRONO = { x: 0, z: -20, r: 46 };
const VILA = { x: 0, z: 370, r: 46 }, INICIO = { x: 24, z: 492 };
const LAMPADAS = [{ x: 9, z: 352, n: 'Quilha' }, { x: -205, z: 150, n: 'Beira do Coral' }, { x: -330, z: 95, n: 'Âncora de Coral' }, { x: 205, z: 160, n: 'Primeiro Naufrágio' }, { x: 335, z: 95, n: 'Âncora dos Afogados' }, { x: 60, z: -210, n: 'Costelas' }, { x: 40, z: -330, n: 'Âncora do Espelho' }, { x: 0, z: 66, n: 'Portão do Trono' }];
const TRILHAS = [[[24, 492], [14, 430], [0, 385]], [[0, 370], [-90, 270], [-205, 150], [-300, 90], [-350, 60]], [[0, 370], [100, 270], [205, 160], [300, 90], [355, 60]], [[0, 370], [0, 210], [0, 66], [0, 20]], [[-205, 150], [-170, -40], [-110, -190], [0, -260], [30, -330], [15, -375]], [[205, 160], [180, -40], [100, -180], [0, -260]]];
// ruas da vila: só pintura (não mudam relevo, plantio nem colisão)
const RUAS = [[[0, 385], [2, 372], [3, 360]], [[3, 366], [-12, 364], [-17, 357]], [[2, 372], [13, 360], [19, 352]], [[1, 380], [14, 383], [25, 384]], [[1, 380], [-12, 382], [-24, 383]], [[2, 388], [-3, 398], [-7, 404]], [[3, 360], [1, 350], [-5, 341]], [[6, 362], [9, 354], [22, 338], [30, 330]], [[-5, 341], [-22, 326], [-40, 302]]];
const PADS = [{ ...INICIO, r: 10, f: 26 }, { ...VILA, f: 30, h: 13 }, { x: 415, z: 235, r: 42, f: 18, h: 21 }, { x: 430, z: -140, r: 19, f: 14, h: 18 }, { x: 222, z: 234, r: 11, f: 10, h: 18.5 }, { x: 290, z: -196, r: 8, f: 9 }, ...ANCORAS.map((a, i) => ({ x: a.x, z: a.z, r: 32, f: 26, h: i === 2 ? 2.7 : undefined })), { x: TRONO.x, z: TRONO.z, r: 50, f: 30, h: 24 }, ...LAMPADAS.map(a => ({ x: a.x, z: a.z, r: 7, f: 12 })), { x: 250, z: 128, r: 16, f: 14 }, { x: 420, z: 140, r: 16, f: 14 }, { x: -110, z: -300, r: 34, f: 20, h: 2.6 }];
// colunas de água que sobe: elevadores até o oceano
const CORRENTES = [[30, 330], [-250, 190], [-400, 120], [260, 200], [410, 110], [-60, -230], [90, -350], [0, 120], [-130, 60], [140, 50]].map(([x, z]) => ({ x, z, r: 4.5 }));
// ilhas suspensas: dá para andar em cima e, com a gravidade virada, embaixo
const ILHAS = [[-40, 300, 13, 34, 7], [-95, 235, 11, 46, 6], [60, 268, 10, 40, 6], [-180, 200, 14, 52, 8], [-262, 130, 16, 44, 8], [-318, 20, 15, 38, 7], [-402, 78, 12, 52, 7], [-385, -20, 13, 60, 8], [-250, -30, 18, 56, 9], [180, 215, 13, 44, 7], [262, 150, 15, 50, 8], [330, 0, 14, 42, 7], [405, 85, 12, 56, 7], [420, -10, 15, 64, 8], [120, 120, 17, 60, 9], [-110, 110, 15, 58, 8], [-60, -150, 16, 48, 8], [70, -170, 14, 56, 8], [-40, -350, 13, 40, 7], [62, -400, 14, 46, 7], [0, -20, 44, 70, 14], [150, -260, 15, 52, 8], [-190, -260, 15, 50, 8]].map(([x, z, r, y, b]) => ({ x, z, r, y, b }));
const distSeg = (x, z, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1], t = clamp(((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz)); return hyp(x - a[0] - dx * t, z - a[1] - dz * t); };
const pesos = new Float32Array(4);
function calcPesos(x, z) { const wx = x + (fbm(x * .012, z * .012, 3) - .5) * 110, wz = z + (fbm(x * .012 + 40, z * .012 + 7, 3) - .5) * 110; let s = 0, m = 0; for (let i = 0; i < 4; i++) { const b = BIOMAS[i]; pesos[i] = Math.exp(-hyp(wx - b.x, wz - b.z) / 24); s += pesos[i]; } for (let i = 0; i < 4; i++) { pesos[i] /= s; if (pesos[i] > pesos[m]) m = i; } return m; }
function alturaBruta(x, z) {
  const m = calcPesos(x, z), w = pesos, g = fbm(x * .007 + 11, z * .007 + 3, 4); let h = 0; const rug = Math.sin(x * .35 + fbm(x * .03, z * .03, 2) * 9) * .16;
  if (w[0] > .01) h += w[0] * (7 + g * 15); if (w[1] > .01) { const r = ridge(x * .013, z * .013, 4); h += w[1] * (8 + g * 14 + r * r * 20 + ss(.6, .66, fbm(x * .016 + 9, z * .016, 3)) * 13); } if (w[2] > .01) { const f = Math.abs(fbm(x * .012 + 60, z * .012 + 8, 4) - .5); h += w[2] * (15 + g * 10 - ss(.05, .0, f) * 13); } if (w[3] > .01) { const p = fbm(x * .018 + 3, z * .018 + 30, 3); h += w[3] * (1.72 + (p - .5) * 1.1 + ss(.66, .72, p) * 9); }
  const D = hyp(x, z); const esp = ss(.74, .79, fbm(x * .021 + 100, z * .021 + 50, 3)) * (1 - w[3]) * ss(90, 130, D); h += esp * 34; h = lerp(h, 6, ss(150, 90, D) * .8); { const dT = hyp(x - TRONO.x, z - TRONO.z); h += ss(120, 78, dT) * ss(52, 62, dT) * 9 * (.6 + ridge(x * .04, z * .04, 3)) * ss(.2, .5, Math.abs(Math.atan2(x, z + 20))); }
  h += rug * (w[0] + w[3] * .15); const an = Math.atan2(x, z), e = D / (535 + (fbm(Math.cos(an) * 2.4 + 5, Math.sin(an) * 2.4 + 5, 4) - .5) * 130); h = lerp(h, -75, ss(.94, 1.06, e) ** .7); return [h, m, e];
}
const idx = (i, j) => j * NV + i;
const CORB = { prado: [0x6e7160, 0x9c8c74, 0x4c6f63], coral: [0xa8705f, 0xc09476, 0x75595f], navios: [0x4f5a5c, 0x6d6f66, 0x3f4c52], sal: [0xc3d0cf, 0xdad9cf, 0xafc4c8] }, CORR = [0x6f7468, 0x8c5f5c, 0x434d52, 0xa9b5b5];
const hex3 = h => [(h >> 16) & 255, (h >> 8) & 255, h & 255];
async function geraTerreno(f0, f1) {
  const cb = BIOMAS.map(b => CORB[b.id].map(hex3)), cr = CORR.map(hex3); const pausa = (f, t) => cedeVez(f0 + (f1 - f0) * f / .85, t);
  for (let j = 0; j < NV; j++) { for (let i = 0; i < NV; i++) { const [h, m] = alturaBruta(i * CEL - HS, j * CEL - HS), k = idx(i, j); HM[k] = h; BIO[k] = m; } await pausa(j / NV * .6, 'Virando o oceano'); }
  for (const p of PADS) { const ci = Math.round((p.x + HS) / CEL), cj = Math.round((p.z + HS) / CEL); let a = 0, n = 0; for (let y = -3; y <= 3; y++) for (let x = -3; x <= 3; x++) { a += HM[idx(ci + x, cj + y)]; n++; } p.y = p.h ?? Math.max(4, a / n); if (BIO[idx(ci, cj)] === 3 && p.h === undefined) p.y = 2.7; const R = Math.ceil((p.r + p.f) / CEL); for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) { const i = ci + x, j = cj + y; if (i < 0 || j < 0 || i > NC || j > NC) continue; const k = idx(i, j); HM[k] = lerp(HM[k], p.y, ss(p.r + p.f, p.r, hyp(i * CEL - HS - p.x, j * CEL - HS - p.z))); } }
  for (const L of TRILHAS) for (let s = 0; s < L.length - 1; s++) { const a = L[s], b = L[s + 1], n = Math.ceil(hyp(b[0] - a[0], b[1] - a[1])); for (let q = 0; q <= n; q++) { const w = Math.sin(q / n * Math.PI) * 9, x = lerp(a[0], b[0], q / n) + (fbm(q * .05 + s * 9, a[0] * .1, 2) - .5) * w, z = lerp(a[1], b[1], q / n) + (fbm(q * .05 + s * 5, a[1] * .1 + 7, 2) - .5) * w, ci = Math.round((x + HS) / CEL), cj = Math.round((z + HS) / CEL); for (let y = -3; y <= 3; y++) for (let u = -3; u <= 3; u++) { const k = idx(ci + u, cj + y); trilha[k] = Math.max(trilha[k], ss(3.4, 1.2, hyp(u, y) * CEL)); } } }
  const pisada = trilha.slice(); for (const L of RUAS) for (let s = 0; s < L.length - 1; s++) { const a = L[s], b = L[s + 1], n = Math.ceil(hyp(b[0] - a[0], b[1] - a[1]) * 1.5); for (let q = 0; q <= n; q++) { const x = lerp(a[0], b[0], q / n) + (vnoise(q * .13 + s * 9, a[0] * .3) - .5) * 1.6, z = lerp(a[1], b[1], q / n) + (vnoise(q * .13 + s * 5, a[1] * .3 + 7) - .5) * 1.6, ci = Math.round((x + HS) / CEL), cj = Math.round((z + HS) / CEL); for (let y = -3; y <= 3; y++) for (let u = -3; u <= 3; u++) { const k = idx(ci + u, cj + y); pisada[k] = Math.max(pisada[k], .92 * ss(2.7, .8, hyp((ci + u) * CEL - HS - x, (cj + y) * CEL - HS - z))); } } }
  await pausa(.65, 'Abrindo caminhos');
  for (let j = 0; j < NV; j++) { for (let i = 0; i < NV; i++) {
    const k = idx(i, j), h = HM[k], b = BIO[k], x = i * CEL - HS, z = j * CEL - HS, hx = (HM[idx(Math.max(i - 1, 0), j)] - HM[idx(Math.min(i + 1, NC), j)]) / 2.5, hz = (HM[idx(i, Math.max(j - 1, 0))] - HM[idx(i, Math.min(j + 1, NC))]) / 2.5, l = 1 / Math.sqrt(hx * hx + 1 + hz * hz), ny = l; nrmTex[k * 4] = (hx * l * .5 + .5) * 255; nrmTex[k * 4 + 1] = (ny * .5 + .5) * 255; nrmTex[k * 4 + 2] = (hz * l * .5 + .5) * 255; nrmTex[k * 4 + 3] = clamp((h + 6) / 12) * 255;
    const n1 = fbm(x * .035, z * .035, 3), C = cb[b], a = ss(.38, .62, n1), v = ss(.56, .72, fbm(x * .016 + 50, z * .016, 2)); let r = lerp(lerp(C[0][0], C[1][0], a), C[2][0], v), g = lerp(lerp(C[0][1], C[1][1], a), C[2][1], v), u = lerp(lerp(C[0][2], C[1][2], a), C[2][2], v), dens = 0; if (b === 0) dens = .25 + .75 * ss(.35, .6, n1 * .6 + v * .5); if (b === 1) dens = .45 * ss(.45, .65, n1); if (b === 2) dens = .3 * ss(.52, .66, n1);
    const mix = (c, t) => { r = lerp(r, c[0], t); g = lerp(g, c[1], t); u = lerp(u, c[2], t); }, t = pisada[k]; chaoTex[k * 2] = t * 255; { const o = 4 * CEL | 0, me = (HM[idx(Math.max(i - o, 0), j)] + HM[idx(Math.min(i + o, NC), j)] + HM[idx(i, Math.max(j - o, 0))] + HM[idx(i, Math.min(j + o, NC))]) / 4 - h; chaoTex[k * 2 + 1] = 255 * clamp(ss(.05, 1.1, me) * .8 + ss(3.4, 1.9, h) * .8); } /* claro para o mapa; o sombreador do chão escurece de volta (terra pisada) */ mix(b === 3 ? [240, 230, 216] : b === 2 ? [159, 142, 122] : b === 1 ? [232, 173, 139] : [196, 164, 134], t * .85); dens *= 1 - t; const D = hyp(x - TRONO.x, z - TRONO.z); if (D < 110) { mix([92, 74, 104], ss(110, 60, D) * .75); dens *= ss(70, 120, D); } const pe = ss(.86, .72, ny); mix(cr[b], pe); dens *= ss(.82, .92, ny); if (b === 3) { const m2 = ss(2.05, 1.85, h); mix([176, 194, 198], m2 * .6); } if (h < 0) mix([22, 48, 58], ss(0, -30, h));
    const f = .93 + hash2(i, j) * .1; corTex[k * 4] = clamp(r * f, 0, 255); corTex[k * 4 + 1] = clamp(g * f, 0, 255); corTex[k * 4 + 2] = clamp(u * f, 0, 255); corTex[k * 4 + 3] = 255; mascara[k] = clamp(dens) * 255; } await pausa(.65 + j / NV * .2, 'Assentando a areia'); }
  for (const p of PADS) { const R = Math.ceil(p.r / CEL), ci = Math.round((p.x + HS) / CEL), cj = Math.round((p.z + HS) / CEL); for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) mascara[idx(ci + x, cj + y)] *= ss(p.r * .5, p.r, hyp(x, y) * CEL) * .85 + (p.r === VILA.r ? .1 + .5 * ss(.5, .62, fbm((ci + x) * .13, (cj + y) * .13 + 5, 2)) : .05); }
  const dt = (d, f, t, cs) => { const x = new THREE.DataTexture(d, NV, NV, f, t); if (cs) x.colorSpace = THREE.SRGBColorSpace; if (t !== THREE.FloatType) { x.magFilter = THREE.LinearFilter; x.minFilter = THREE.LinearFilter; } x.unpackAlignment = f === THREE.RedFormat && t !== THREE.FloatType ? 1 : 4; x.needsUpdate = true; return x; };
  const so = soltaDados; U.uH.value = dt(HM, THREE.RedFormat, THREE.FloatType); U.uCol.value = so(dt(corTex, THREE.RGBAFormat, THREE.UnsignedByteType, true)); U.uNrm.value = so(dt(nrmTex, THREE.RGBAFormat, THREE.UnsignedByteType)); U.uMask.value = dt(mascara, THREE.RedFormat, THREE.UnsignedByteType); { const x = new THREE.DataTexture(chaoTex, NV, NV, THREE.RGFormat, THREE.UnsignedByteType); x.magFilter = x.minFilter = THREE.LinearFilter; x.unpackAlignment = 2; x.needsUpdate = true; U.uMapaC.value = so(x); }
}
let DENTRO = null, colAlvo = null; // interior carregado agora (null: mundo de fora) e grade que recebe colisores novos
function H(x, z) { if (DENTRO) return -60; // altura na mesma triangulação da malha
  const gx = clamp((x + HS) / CEL, 0, NC - .001), gz = clamp((z + HS) / CEL, 0, NC - .001), i = gx | 0, j = gz | 0, fx = gx - i, fz = gz - j, k = idx(i, j), a = HM[k], b = HM[k + 1], c = HM[k + NV], d = HM[k + NV + 1];
  return fx + fz < 1 ? a + (b - a) * fx + (c - a) * fz : d + (c - d) * (1 - fx) + (b - d) * (1 - fz);
}
function nrm(x, z, o, e = 1.2) { const a = H(x - e, z) - H(x + e, z), b = H(x, z - e) - H(x, z + e); return o.set(a, 2 * e, b).normalize(); }
const biomaEm = (x, z) => DENTRO ? DENTRO.def.bioma : BIO[idx(clamp(Math.round((x + HS) / CEL), 0, NC), clamp(Math.round((z + HS) / CEL), 0, NC))];

// ----- terreno em blocos com LOD, instanciado e recortado pelo campo de visão -----
const GLH = `uniform highp sampler2D uH;uniform sampler2D uCol,uNrm,uMask,uLuz;uniform float uLamp;`, LZ = 'reflectedLight.indirectDiffuse*=lz.a;reflectedLight.indirectSpecular*=lz.a*lz.a;reflectedLight.directDiffuse*=.55+.45*lz.a;';
const AUV = `vec2 muv=((vW.xz+600.)/1.25+.5)/961.;`;
// Colunas de água que sobe (material mCol, em 80-lugares): véu em fios, furos, borda que se desfaz em gotas e espuma no pé
const CORR_V = `varying vec3 vC;varying vec2 vQ;varying float vF,vD;uniform float uTime;uniform sampler2D uNoise;void main(){vec3 p=position;
#ifdef USE_INSTANCING
p.y*=instanceMatrix[1][1];
#endif
float a=uv.x*6.2831853;vec2 d=vec2(cos(a),sin(a));
float r=.78+.3*(texture2D(uNoise,d*.13+vec2(0.,p.y*.006-uTime*.02)).g-.35)+.1*sin(p.y*.21-uTime*.9+a*2.)+pow(uv.y,6.)*2.2+pow(1.-uv.y,40.)*.3;p.xz*=r;vC=vec3(d*2.1,p.y);vQ=uv;
#ifdef USE_INSTANCING
p+=instanceMatrix[3].xyz;
#endif
vec4 v=modelViewMatrix*vec4(p,1.);vD=length(v.xyz);vF=abs(dot(normalize(normalMatrix*normal),normalize(-v.xyz)));gl_Position=projectionMatrix*v;}`,
CORR_F = `varying vec3 vC;varying vec2 vQ;varying float vF,vD;uniform float uTime;uniform sampler2D uNoise;uniform vec3 uZen,uFogC;void main(){float a=vQ.x,y=vC.z,t=uTime;
vec2 w=(texture2D(uNoise,vec2(a*1.,y*.013-t*.05)).ba-.5)*.16;
float f1=texture2D(uNoise,vec2(a*3.+w.x,y*.011-t*.16)).g,f2=texture2D(uNoise,vec2(a*7.+w.y+.3,y*.02-t*.3)).g,f3=texture2D(uNoise,vec2(a*2.+.6,y*.045-t*.42)+w).r;
float fio=smoothstep(.42,.66,f1*.62+f2*.42),gota=smoothstep(.6,.72,f2*.55+f3*.5),pe=exp(-y*.42),onda=texture2D(uNoise,vec2(a*4.,y*.12-t*.35)).g;
float esp=clamp(pe*1.5*smoothstep(.25,.6,onda+pe*.35)+gota*.75,0.,1.);
vec3 c=mix(uZen*1.15+uFogC*.1,uFogC*.75+vec3(.02,.07,.075),fio);c=mix(c,vec3(.62,.72,.72)*(.35+.8*dot(uFogC,vec3(.333))),esp*.85);
float borda=smoothstep(.02,.5,vF+(f1-.5)*.7),al=(.12+.13*smoothstep(50.,140.,vD)+.42*fio+.5*esp)*borda;al*=smoothstep(.2,.5,f3+.25+pe)*mix(1.,.45,smoothstep(.55,1.,vF)*(1.-fio));
gl_FragColor=vec4(c,clamp(al,0.,.86)*smoothstep(1.,.93,vQ.y)*smoothstep(.05,1.5,y+(onda-.55)*2.4)*mix(1.,.8,smoothstep(120.,420.,vD)));}`;
const NBL = NC / 40, blocos = [];
let terrenoLOD = [];
// Leitura das camadas de texChao sem repetição visível: dois recortes sorteados pelo ruído largo (só no Alto)
// cor do capim por região: marinho (verde-azulado), seco (palha) e arruivado; t = da raiz à ponta. O chão usa a mesma, para emendar ao longe
const CAPIM_C = `vec3 corCapim(vec2 p,vec3 bc,float t,float s){vec4 r=texture2D(uNoise,p*.0071+.13);float a=smoothstep(.4,.6,r.g+(s-.5)*.09),b=smoothstep(.57,.68,r.r+(s-.5)*.05);
vec3 ra=mix(mix(vec3(.02,.042,.034),vec3(.06,.044,.022),a),vec3(.045,.02,.02),b),po=mix(mix(vec3(.15,.25,.16),vec3(.34,.26,.13),a),vec3(.27,.13,.09),b);return mix(ra,po,t)*mix(vec3(1.),bc/(dot(bc,vec3(.35,.5,.15))+.02),.55);}`;
// fpC: quanto chão cabe num pixel. Quando cabe um pedaço grande da camada, a leitura daria a média dela: usa a média pronta e não lê nada
const FPC = '{vec3 aF=dFdx(vW),bF=dFdy(vW);fpC=max(dot(aF,aF),dot(bF,bF));}';
const CHAO_F = CAPIM_C + `uniform highp sampler2DArray uChao;uniform sampler2D uMapaC;uniform vec4 uChaoM[6];float fpC=0.;
#define LONGE(e) (fpC>(e)*(e)*(QT>2?4.:QT>1?1.:QT>0?.25:.0625))
vec4 cam(vec2 p,float l,float e,float k){if(LONGE(e))return uChaoM[int(l)];p/=e;vec2 dx=dFdx(p),dy=dFdy(p);
#if QT>1
float q=k*9.,i=floor(q),f=fract(q);vec4 a=textureGrad(uChao,vec3(p+sin(vec2(3.1,7.3)*i),l),dx,dy),b=textureGrad(uChao,vec3(p+sin(vec2(3.1,7.3)*(i+1.)),l),dx,dy);return mix(a,b,smoothstep(.15,.85,f+.35*(b.r-a.r)));
#else
return texture(uChao,vec3(p,l));
#endif
}
// rocha: projeção pelos lados, camadas de sedimento quebradas, fendas, cracas embaixo, musgo e sal em cima
void rocha(vec3 p,vec3 n,vec3 base,float n2,float pe,out vec3 c,out vec3 nr,out float ru){
vec3 an=abs(n);vec2 w=vec2(an.x,an.z);w=pow(w,vec2(4.));w/=w.x+w.y+1e-5;
vec4 ax=uChaoM[3],az=ax,bx=vec4(.5),bz=vec4(.5);bool pt=!LONGE(4.2);
if(w.x>.08){if(pt)ax=texture(uChao,vec3(p.zy/4.2,3.));bx=texture(uChao,vec3(p.zy*vec2(.061,.047)+n2*.3,3.));}
if(w.y>.08){if(pt)az=texture(uChao,vec3(p.xy/4.2+.37,3.));bz=texture(uChao,vec3(p.xy*vec2(.061,.047)+n2*.3,3.));}
vec4 a=ax*w.x+az*w.y,b=bx*w.x+bz*w.y;
float warp=(texture2D(uNoise,p.xz*.021).g-.5)*5.+(b.r-.5)*2.6,y=p.y*.42+warp,id=floor(y),f=y-id;
float h1=fract(sin(id*12.98)*43758.5),h2=fract(sin((id+1.)*12.98)*43758.5),qb=smoothstep(.35,.62,texture2D(uNoise,vec2(p.x+p.z,p.x-p.z)*.018+id*.37).r);
float deg=smoothstep(.78,1.,f),cor=mix(h1,h2,deg),lab=(smoothstep(.7,.86,f)-smoothstep(.93,1.,f))*qb;
float fn=texture2D(uNoise,vec2(p.x+p.z*.7,p.z-p.x*.6)*.052+vec2(0.,p.y*.006)).r,fenda=pow(1.-min(1.,abs(fn-.5)*13.),3.)*smoothstep(.35,.6,b.g+.1);
c=base*mix(.62,1.18,a.g)*mix(.78,1.22,b.g)*mix(.84,1.14,cor*qb+.5*(1.-qb));c=mix(c,c*vec3(1.16,.97,.8),smoothstep(.45,.75,h1)*qb*.7);
c*=(1.-.62*fenda)*(1.-.45*lab);
float gx=(ax.b-.5)*w.x+(az.b-.5)*w.y,gy=(a.a-.5),Gx=(bx.b-.5)*w.x+(bz.b-.5)*w.y,Gy=(b.a-.5);
vec3 tg=normalize(vec3(n.z,0.,-n.x)+1e-4);nr=n+tg*(gx*1.5+Gx*2.2)*-1.+vec3(0.,1.,0.)*(gy*1.5+Gy*2.2+lab*.9-smoothstep(0.,.16,f)*(1.-smoothstep(.16,.4,f))*.35*qb);ru=.96-.12*a.r;
#if QT>0
float craca=smoothstep(.5,.66,(texture2D(uNoise,p.zy*.046+.3).g*w.x+texture2D(uNoise,p.xy*.046+.3).g*w.y)+.22*pe-.06);if(craca>.02){vec4 g=texture(uChao,vec3(p.xy*.52,1.))*w.y+texture(uChao,vec3(p.zy*.52,1.))*w.x;float m=craca*smoothstep(.42,.56,g.r);c=mix(c,vec3(.5,.45,.37)*(.45+.8*g.g),m*.85);nr+=(tg*(g.b-.5)+vec3(0.,g.a-.5,0.))*1.6*m;}
#endif
float sal=smoothstep(.55,.78,(texture2D(uNoise,vec2(p.z*.13,p.y*.008+.6)).g*w.x+texture2D(uNoise,vec2(p.x*.13,p.y*.008+.6)).g*w.y)*.75+texture2D(uNoise,p.xz*.021+.2).r*.4)*(.45+.55*a.r);c=mix(c,vec3(.62,.63,.6),sal*.42);
float mu=smoothstep(.28,.62,n.y+(a.r-.5)*.55+(b.r-.5)*.5+(texture2D(uNoise,p.xz*.03).r-.62)*1.1);if(mu>.02){vec4 g=texture(uChao,vec3(p.xz/1.6,5.));c=mix(c,mix(vec3(.035,.05,.03),vec3(.2,.21,.1),g.g)*(.6+base*1.4),mu*.8*smoothstep(.1,.5,g.r+mu-.4));nr.xz+=(g.ba-.5)*mu;}
nr=normalize(nr);}`;
function criaTerreno() {
  const mat = remenda(new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }), {
    vdef: GLH, begin: `vec2 wxz=(instanceMatrix*vec4(position.x,0.,position.z,1.)).xz;float hh=texelFetch(uH,ivec2(clamp((wxz+600.)/1.25+.5,vec2(0.),vec2(960.))),0).r;vec3 transformed=vec3(position.x,hh-position.y*9.,position.z);`, norm: 'vec3 objectNormal=vec3(0.,1.,0.);',
    fdef: GLH + CHAO_F, ao: LZ, emis: 'totalEmissiveRadiance+=diffuseColor.rgb*lz.rgb*uLamp*1.6;', cor: AUV + FPC + `vec4 cb=texture2D(uCol,muv),lz=texture2D(uLuz,muv);vec4 nh=texture2D(uNrm,muv);vec3 wn=normalize(nh.xyz*2.-1.);vec2 mc=texture2D(uMapaC,muv).rg;cb.rgb*=mix(vec3(1.),vec3(.47,.44,.43),mc.r);float den=texture2D(uMask,muv).r;
      vec4 d2=texture2D(uNoise,vW.xz*.013),d4=texture2D(uNoise,vW.xz*.047+.31);float perto=1.-smoothstep(30.,90.,distance(vW,cameraPosition));
      float ingreme=smoothstep(.86,.7,wn.y+(d4.g-.5)*.16);vec3 wn2=wn;float ruC=.95,altC=.5;
      if(ingreme<.97){vec4 a=cam(vW.xz,0.,3.6,d2.r),g;vec2 nn=a.ba-.5;float hC=a.r,w,t;
        vec3 cc=cb.rgb*mix(vec3(.66,.64,.62),vec3(1.3,1.27,1.2),a.g);ruC=.93;
        // t: a camada de cima só cobre onde é mais alta que a de baixo, então a borda quebra em grãos
        w=clamp(den*1.25-.12+(d4.r-.5)*.7,0.,1.);if(w>.08){g=cam(vW.xz,5.,1.9,d2.g);t=smoothstep(.3,.62,w+(g.r-hC)*.5);cc=mix(cc,corCapim(vW.xz,cb.rgb,g.g*.62,.5),t*.92);nn=mix(nn,(g.ba-.5)*1.1,t);hC=mix(hC,g.r,t);}
        
        #if QT>0
        w=smoothstep(.56,.74,d4.g*.55+d2.g*.5+.12*(1.-wn.y)*4.)*(1.-.5*den);if(w>.15){g=cam(vW.xz,1.,2.3,d2.r);t=smoothstep(.42,.6,w*.9+(g.r-hC)*.55);cc=mix(cc,mix(cb.rgb,vec3(.34,.31,.27),.6)*mix(.35,1.42,g.g),t);nn=mix(nn,(g.ba-.5)*1.5,t);hC=mix(hC,g.r,t);}
        #endif
        w=clamp(mc.g*1.15-.1+(d2.r-.5)*.8,0.,1.)*(1.-mc.r);if(w>.1){g=cam(vW.xz,2.,4.4,d2.g);t=smoothstep(.36,.66,w+(.5-hC)*.7+(g.r-.5)*.3);cc=mix(cc,cb.rgb*mix(vec3(.26,.29,.3),vec3(.66,.69,.66),g.g),t*.9);nn=mix(nn,(g.ba-.5)*.9,t);ruC=mix(ruC,.34+.3*g.g,t);}
        w=mc.r;if(w>.12){g=cam(vW.xz,4.,3.2,d2.r);float bd=w+(d4.g-.5)*.35;t=smoothstep(.36,.6,bd+(g.r-hC)*.32);cc=mix(cc,cb.rgb*mix(vec3(.5,.47,.44),vec3(1.34,1.26,1.14),g.g),t);nn=mix(nn,(g.ba-.5)*1.2,t);ruC=mix(ruC,.9,t);
          #if QT>0
          float bo=smoothstep(.16,.34,bd)*(1.-smoothstep(.4,.62,bd));if(bo>.03){vec4 s=texture(uChao,vec3(vW.xz*.31,1.));float ts=bo*smoothstep(.5,.62,s.r);cc=mix(cc,vec3(.3,.26,.21)*(.4+1.3*s.g),ts);nn=mix(nn,(s.ba-.5)*1.7,ts);}
          #endif
          }
        float mol=smoothstep(.36,.26,nh.a*.5+.18+(d4.r-.5)*.1)*.5;cc*=1.-.4*mol;ruC=mix(ruC,.4,mol);
        cc*=mix(.78,1.24,d2.r)*mix(.9,1.1,d4.r);diffuseColor.rgb=cc;wn2=normalize(wn+vec3(nn.x,0.,nn.y)*(.9+.6*perto));altC=hC;}
      if(ingreme>.06){vec3 cr,nr;float rr;rocha(vW,wn,cb.rgb,d2.r,smoothstep(.75,.35,nh.a),cr,nr,rr);cr=cr*1.9+vec3(.018,.026,.028);float t=smoothstep(.25,.75,ingreme+(.5-altC)*.6*step(ingreme,.98));diffuseColor.rgb=mix(diffuseColor.rgb,cr,t);wn2=normalize(mix(wn2,nr,t));ruC=mix(ruC,rr,t);}`,
    rough: 'roughnessFactor=clamp(ruC-uWet*.42*(.5+.6*(1.-altC)),.16,1.);',
    fnorm: `float faceDirection=1.;vec3 normal=normalize((viewMatrix*vec4(wn2,0.)).xyz);vec3 nonPerturbedNormal=normal;`, rim: .12
  });
  for (const n of [40, 20, 10, 5]) {
    const p = [], ix = [], st = 50 / n, m = n + 1; for (let j = 0; j < m; j++) for (let i = 0; i < m; i++) p.push(i * st, 0, j * st);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * m + i, b = a + 1, c = a + m, d = c + 1; ix.push(a, c, b, b, c, d); }
    const borda = (f, inv) => { let o = p.length / 3; for (let i = 0; i < m; i++) { const [x, z] = f(i * st); p.push(x, 0, z, x, 1, z); if (i < n) { const a = o + i * 2; inv ? ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3) : ix.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); } } };
    borda(t => [t, 0], true); borda(t => [t, 50]); borda(t => [0, t]); borda(t => [50, t], true);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); const im = new THREE.InstancedMesh(g, mat, n === 40 ? 40 : 580); im.frustumCulled = false; im.receiveShadow = true; im.count = 0; im.renderOrder = .5; /* por último entre os sólidos: o que está na frente já tapou o pixel */ scene.add(im); terrenoLOD.push(im);
  }
  for (let j = 0; j < NBL; j++) for (let i = 0; i < NBL; i++) { let a = 1e9, b = -1e9; for (let y = 0; y <= 40; y += 2) for (let x = 0; x <= 40; x += 2) { const h = HM[idx(i * 40 + x, j * 40 + y)]; a = Math.min(a, h); b = Math.max(b, h); } if (b < -70) continue; const o = new V3(i * 50 - HS, 0, j * 50 - HS); blocos.push({ o, box: new THREE.Box3(new V3(o.x, a - 9, o.z), new V3(o.x + 50, b, o.z + 50)), cx: o.x + 25, cz: o.z + 25, topo: b, oc: false }); }
}
const frus = new THREE.Frustum(), mPV = new THREE.Matrix4(), mT = new THREE.Matrix4();
let gOc = 0; const cOc = new V3(1e9, 0, 0);
function atualizaTerreno(cam) {
  const princ = cam === camera; if (princ) { const p = camera.position, tudo = hyp(p.x - cOc.x, p.y - cOc.y, p.z - cOc.z) > 9, n0 = tudo ? blocos.length : Math.ceil(blocos.length / 12); if (tudo) cOc.copy(p); for (let k = 0; k < n0; k++) { const b = blocos[gOc = (gOc + 1) % blocos.length]; b.oc = ocluso(b.cx, b.cz, 36, b.topo + 1.5); } }
  mPV.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); frus.setFromProjectionMatrix(mPV); const n = [0, 0, 0, 0], k = qi === 0 ? .75 : 1;
  for (const b of blocos) { if (princ && b.oc || !frus.intersectsBox(b.box)) continue; const d = Math.max(0, hyp(b.cx - cam.position.x, b.cz - cam.position.z) - 30) / k; let l = d < 45 ? 0 : d < 130 ? 1 : d < 320 ? 2 : 3; if (l === 0 && n[0] >= 40) l = 1; mT.makeTranslation(b.o.x, 0, b.o.z); terrenoLOD[l].setMatrixAt(n[l]++, mT); }
  terrenoLOD.forEach((t, i) => { t.count = n[i]; t.visible = n[i] > 0; t.instanceMatrix.needsUpdate = true; });
}

// ----- capim instanciado inteiramente na placa de vídeo -----
let capim, texCap;
// folha do capim: à esquerda fitas de capim-marinho, à direita alga ramificada. R claro/escuro, G variação, A recorte
function texCapim() {
  const W = 512, H0 = 256, c = document.createElement('canvas'); c.width = W; c.height = H0; const x = c.getContext('2d'), r = rng(61); x.lineCap = 'round';
  const fita = (x0, xf, h, w, cor) => { const n = 14, L = [], D = []; for (let i = 0; i <= n; i++) { const t = i / n, px = x0 + (xf - x0) * t * t, py = H0 - t * h, k = w * (1 - Math.pow(t, 3)) * (.75 + .25 * Math.sin(t * 9 + x0)); L.push([px - k, py]); D.unshift([px + k, py]); } x.fillStyle = cor(1); x.beginPath(); [...L, ...D].forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.fill(); x.strokeStyle = cor(1.28); x.lineWidth = w * .4; x.beginPath(); for (let i = 0; i <= n; i++) { const t = i / n; x[i ? 'lineTo' : 'moveTo'](x0 + (xf - x0) * t * t - w * .2, H0 - t * h * .96); } x.stroke(); };
  for (let i = 0; i < 15; i++) { const x0 = 128 + (r() - .5) * 130, k = 85 + i * 9 + r() * 30, g = r() * 255 | 0; x.save(); x.beginPath(); x.rect(2, 0, 252, H0); x.clip(); fita(x0, clamp(x0 + (x0 - 128) * .9 + (r() - .5) * 110, 12, 244), 70 + Math.pow(r(), 1.3) * 180, 2 + r() * 1.9, m => `rgb(${Math.min(255, k * m) | 0},${g},0)`); x.restore(); }
  const ramo = (px, py, a, l, w, n) => { const g = r() * 255 | 0, k = 120 + n * 14 + r() * 50 | 0, qx = px + Math.cos(a) * l, qy = py + Math.sin(a) * l; x.strokeStyle = `rgb(${k},${g},0)`; x.lineWidth = w; x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + Math.cos(a + .3) * l * .5, py + Math.sin(a + .3) * l * .5, qx, qy); x.stroke(); if (n < 1) { x.fillStyle = `rgb(${Math.min(255, k + 60)},${g},0)`; x.beginPath(); x.ellipse(qx, qy, w * 1.5, w * .9, a, 0, TAU); x.fill(); return; } const m = 2 + (r() < .45); for (let i = 0; i < m; i++) ramo(qx, qy, a + (i - (m - 1) / 2) * .62 + (r() - .5) * .3, l * (.74 + r() * .14), w * .78, n - 1); };
  x.save(); x.beginPath(); x.rect(258, 0, 252, H0); x.clip(); for (let i = 0; i < 4; i++) ramo(384 + (i - 1.5) * 17, H0 + 4, -Math.PI / 2 + (i - 1.5) * .3, 50 + r() * 18, 4.6, 4); x.restore();
  // cor vaza para fora do recorte: sem halo escuro nas bordas
  const im = x.getImageData(0, 0, W, H0), d = im.data, e = new Uint8Array(W * H0 * 4); for (let i = 0; i < W * H0; i++) { const j = (H0 - 1 - (i / W | 0)) * W + i % W; e[i * 4] = d[j * 4 + 3] > 8 ? d[j * 4] : 150; e[i * 4 + 1] = d[j * 4 + 3] > 8 ? d[j * 4 + 1] : 128; e[i * 4 + 3] = d[j * 4 + 3]; }
  const t = new THREE.DataTexture(e, W, H0); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
function criaCapim() {
  if (capim) { capim.removeFromParent(); capim.geometry.dispose(); capim.material.dispose(); } texCap ??= texCapim();
  // cada tufo: cartões curvos com várias lâminas finas + lâminas soltas que quebram a silhueta (nunca mais triângulos que antes)
  const g = new THREE.InstancedBufferGeometry(), p = [], uv = [], ix = [], r = rng(9), nc = qi > 1 ? 3 : 2, nl = qi > 1 ? 2 : 1;
  for (let c = 0; c < nc; c++) { const a = c / nc * Math.PI + r() * .5, ca = Math.cos(a), sa = Math.sin(a), w = .19 + r() * .07, h = .85 + r() * .3, l = (r() - .5) * .4, ox = (r() - .5) * .2, oz = (r() - .5) * .2, o = p.length / 3; for (const [t, k] of [[0, .72], [.52, 1], [1, 1.25]]) for (const s of [-1, 1]) { const d = l * t * t + (s * .05); p.push(ox + ca * w * s * k - sa * d, h * t, oz + sa * w * s * k + ca * d); uv.push(s * .5 + .5, t); } ix.push(o, o + 1, o + 2, o + 2, o + 1, o + 3, o + 2, o + 3, o + 4, o + 4, o + 3, o + 5); }
  for (let b = 0; b < nl; b++) { const a = r() * TAU, ox = (r() - .5) * .16, oz = (r() - .5) * .16, h = .95 + r() * .3, w = .0045 + r() * .003, o = p.length / 3, l = .2 + r() * .4; for (const [t, k] of [[0, 1], [.55, .85]]) for (const s of [-1, 1]) { p.push(ox + Math.cos(a) * w * s * k + Math.sin(a) * l * t * t, h * t, oz + Math.sin(a) * w * s * k - Math.cos(a) * l * t * t); uv.push(-1, t); } p.push(ox + Math.sin(a) * l, h * .93, oz - Math.cos(a) * l); uv.push(-1, 1); ix.push(o, o + 1, o + 2, o + 2, o + 1, o + 3, o + 2, o + 3, o + 4); }
  g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aU', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const n = q.grama, a = new Float32Array(n * 4); for (let i = 0; i < n; i++) { a[i * 4] = r(); a[i * 4 + 1] = r(); a[i * 4 + 2] = r(); a[i * 4 + 3] = r(); } g.setAttribute('aI', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = n;
  const R = q.raioG, mat = new THREE.MeshStandardMaterial({ roughness: .78, side: THREE.DoubleSide }); mat.alphaToCoverage = q.msaa > 0; const m = remenda(mat, {
    un: { uCap: { value: texCap } }, vdef: GLH + CAPIM_C + 'attribute vec4 aI;attribute vec2 aU;varying vec3 vC0,vC1;varying vec4 vLz;varying vec4 vU;float hAt(vec2 w){vec2 g=(w+600.)/1.25;ivec2 i=ivec2(floor(g));vec2 f=fract(g);float a=texelFetch(uH,i,0).r,b=texelFetch(uH,i+ivec2(1,0),0).r,c=texelFetch(uH,i+ivec2(0,1),0).r,d=texelFetch(uH,i+ivec2(1,1),0).r;return f.x+f.y<1.?a+(b-a)*f.x+(c-a)*f.y:d+(c-d)*(1.-f.x)+(b-d)*(1.-f.y);}',
    norm: 'float rx=aI.w*6.283,cx=cos(rx),sx=sin(rx);vec3 objectNormal=normalize(vec3((position.x*cx-position.z*sx)*1.1,1.,(position.x*sx+position.z*cx)*1.1));',
    begin: `const float P=${(R * 2).toFixed(1)};vec2 cn=cameraPosition.xz+normalize(-vec2(viewMatrix[0][2],viewMatrix[2][2])+1e-4)*P*.32;vec2 b0=aI.xy*P;vec2 wp0=b0+floor((cn-b0)/P+.5)*P;
      vec4 tf=texture2D(uNoise,wp0*.037);wp0+=(tf.ba-.5)*3.4;/* junta em moitas */vec2 gu=((wp0+600.)/1.25+.5)/961.;
      float md=texture2D(uMask,gu).r;float dd=min(1.,length(wp0-cn)/(P*.5));float k=step(aI.z,md*1.5*smoothstep(.2,.62,tf.g+.3*md))*(1.-smoothstep(.72,1.,dd))*smoothstep(.7,2.1,distance(wp0,cameraPosition.xz)+max(0.,cameraPosition.y-uPl.y-3.));
      float reg=texture2D(uNoise,wp0*.0133+.4).g,al=(.3+.42*md)*(.5+1.05*aI.w*aI.w+.25*fract(aI.z*13.7))*(.68+.8*smoothstep(.34,.66,reg));al=.56*(1.-exp(-al*1.75))*k;
      float ram=step(.9-.3*smoothstep(.55,.68,tf.r),fract(aI.z*29.3+aI.w*17.3));al*=1.-.42*ram;float solto=step(aU.x,-.5);ram*=1.-solto;float lg=solto*(1.+dd*1.2)+(1.-solto)*(.78+.5*dd);vec3 lp=vec3(position.x*cx-position.z*sx,position.y*al,position.x*sx+position.z*cx)*vec3(lg,1.,lg)*vec3(step(.01,k),1.,step(.01,k));
      float t2=position.y*position.y;vec2 wv=wp0*.011-vec2(uTime*.05,uTime*.035);float raj=texture2D(uNoise,wv).r;/* balanço lento de fundo de mar, com um tremor pequeno */float on=sin(uTime*1.15+wp0.x*.35+wp0.y*.22+position.y*-1.4);vec2 bend=vec2(1.,.6)*((raj-.32)*.95*uWind+on*.12+sin(uTime*3.3+aI.w*20.)*.025)*t2*al;
      vec2 pd=wp0-uPl.xz;float pl=length(pd);bend+=normalize(pd+1e-3)*(1.-smoothstep(.2,1.1,pl))*t2*al*1.3*step(abs(uPl.y-hAt(wp0)),1.6);
      vec3 transformed=vec3(wp0.x+lp.x+bend.x,hAt(wp0+lp.xz)-.035+lp.y*(1.-.35*min(1.,length(bend)/max(al,.01))),wp0.y+lp.z+bend.y);vLz=texture2D(uLuz,gu);vec3 bc=texture2D(uCol,gu).rgb;
      vU=vec4((aU.x*.98+.01+ram)*.5,aU.y*.99,solto,position.y);float cl=.72+.56*fract(aI.z*7.31);vC0=corCapim(wp0,bc,0.,aI.w)*cl;vC1=corCapim(wp0,bc,1.,aI.w)*cl*(1.+raj*.5)*(.72+.6*smoothstep(.3,.7,tf.g));`,
    fdef: 'uniform float uLamp;uniform sampler2D uCap;varying vec3 vC0,vC1;varying vec4 vLz,vU;', ao: LZ, cor: `vec4 lz=vLz;vec4 tc=vec4(.7,.5,0.,1.);if(vU.z<.5){tc=texture2D(uCap,vU.xy);float dc=distance(vW,cameraPosition);tc.a*=1.+min(1.6,dc*.035);
      #if QT>1
      tc.a=(tc.a-.45)/max(fwidth(tc.a),.02)+.5;if(tc.a<.12)discard;diffuseColor.a=clamp(tc.a,0.,1.);
      #else
      if(tc.a<.45)discard;
      #endif
      }diffuseColor.rgb=mix(vC0,vC1,smoothstep(.02,.95,vU.w))*(.42+.95*tc.r)*mix(vec3(1.1,.95,.85),vec3(.92,1.06,1.05),tc.g);`, fnorm: NAO_VIRA, rim: 0, emis: 'totalEmissiveRadiance+=diffuseColor.rgb*lz.rgb*uLamp*1.3;totalEmissiveRadiance+=diffuseColor.rgb*vU.w*uRim*(.06+.9*pow(max(dot(normalize(vW-cameraPosition),uSun),0.),5.));'
  });
  capim = new THREE.Mesh(g, m); capim.frustumCulled = false; capim.receiveShadow = true; (DENTRO ? DENTRO.fora : scene).add(capim);
}
let mascSuja = 0;
function cortaCapim(x, z, r, f = 0) { const ci = (x + HS) / CEL, cj = (z + HS) / CEL, R = Math.ceil(r / CEL); for (let j = Math.floor(cj - R); j <= cj + R + 1; j++) for (let i = Math.floor(ci - R); i <= ci + R + 1; i++) if (i >= 0 && j >= 0 && i < NV && j < NV && hyp(i - ci, j - cj) * CEL <= r) { const k = idx(i, j); if (mascara[k] > f * 255) { mascara[k] = f * 255; mascSuja = 1; } } }

// ===== Colisores estáticos em grade =====
const GC = 10, grade = new Map(), gk = (i, j) => i * 4096 + j;
function addCol(c) { // c: {t:'c',x,z,r,y0,y1} | {t:'b'|'g'|'p',x,z,hw,hd,cs,sn,y0,y1,rise}
  const R = c.t === 'c' ? c.r : hyp(c.hw, c.hd); c.R = R; for (let i = Math.floor((c.x - R + HS) / GC); i <= Math.floor((c.x + R + HS) / GC); i++) for (let j = Math.floor((c.z - R + HS) / GC); j <= Math.floor((c.z + R + HS) / GC); j++) { const k = gk(i, j), g = colAlvo || (DENTRO ? DENTRO.grade : grade); let a = g.get(k); if (!a) g.set(k, a = []); a.push(c); } return c;
}
const perto = (x, z) => (DENTRO ? DENTRO.grade : grade).get(gk(Math.floor((x + HS) / GC), Math.floor((z + HS) / GC))) || VAZIO, VAZIO = [];
function topoCol(c, x, z) { if (c.t === 'c') return c.y1; const dx = x - c.x, dz = z - c.z, lx = dx * c.cs - dz * c.sn, lz = dx * c.sn + dz * c.cs; if (c.t === 'g') return c.y1 + c.rise * Math.max(0, 1 - Math.abs(lz) / c.hd); if (c.t === 'p') return c.y1 + c.rise * Math.sin(clamp((lz + c.hd) / (2 * c.hd)) * Math.PI); return c.y1; }
const _o = { d: 0, nx: 0, nz: 0 };
function penetra(c, x, z, r) { // profundidade horizontal e normal
  const dx = x - c.x, dz = z - c.z; if (c.t === 'c') { const d = hyp(dx, dz); _o.d = c.r + r - d; const k = d || 1e-4; _o.nx = dx / k; _o.nz = dz / k; return _o; }
  const lx = dx * c.cs - dz * c.sn, lz = dx * c.sn + dz * c.cs, qx = Math.abs(lx) - c.hw, qz = Math.abs(lz) - c.hd; let nx, nz, d; if (qx > 0 && qz > 0) { d = hyp(qx, qz); nx = qx / d * Math.sign(lx); nz = qz / d * Math.sign(lz); } else if (qx > qz) { d = qx; nx = Math.sign(lx) || 1; nz = 0; } else { d = qz; nx = 0; nz = Math.sign(lz) || 1; } _o.d = r - d; _o.nx = nx * c.cs + nz * c.sn; _o.nz = -nx * c.sn + nz * c.cs; return _o;
}
function chao(x, y, z, passo = .7) { let h = H(x, z), col = null; for (const c of perto(x, z)) { if (penetra(c, x, z, 0).d < 0) continue; const t = topoCol(c, x, z); if (t <= y + passo && t > h) { h = t; col = c; } } chao.col = col; return h; }
function colMod(nome, x, y, z, ry = 0, s = 1) {
  const co = Math.cos(ry), si = Math.sin(ry), out = [], P = (a, b) => [x + (a * co + b * si) * s, z + (-a * si + b * co) * s];
  for (const c of MOD[nome].col) { if (c[0] === 'c') { const [px, pz] = P(c[1], c[2]); out.push(addCol({ t: 'c', x: px, z: pz, r: c[3] * s, y0: y + c[4] * s, y1: y + c[5] * s })); } else { const [px, pz] = P(c[1], c[2]), a = ry + c[5] * Math.PI / 180; out.push(addCol({ t: c[0], x: px, z: pz, hw: c[3] * s, hd: c[4] * s, cs: Math.cos(a), sn: Math.sin(a), y0: y + c[6] * s, y1: y + c[7] * s, rise: (c[8] || 0) * s })); } } return out;
}
function raio(o, d, max, passo = .5) { const ox = o.x, oy = o.y, oz = o.z, ux = d.x, uy = d.y, uz = d.z; for (let t = passo; t < max; t += passo) { const x = ox + ux * t, y = oy + uy * t, z = oz + uz * t; if (y < H(x, z) || dentroIlha(x, y, z)) return t; const L = perto(x, z); for (let i = 0; i < L.length; i++) { const c = L[i]; if (y > c.y0 && !(raio.fino && (c.t === 'c' ? c.r < .55 : c.hw < .62 && c.hd < .62)) && penetra(c, x, z, .05).d > 0 && y < topoCol(c, x, z)) return t; } } return max; }

// ===== Vegetação: 3 níveis de malha + impostor, em células recortadas por visão e por oclusão =====
const VEG = {}, CV = 25; let folhasMat, celV = new Map();
function criaVeg() {
  folhasMat = [5, 6].map(i => mFolhaDe(texFolha(i), .0006)); const matV = matModelo({ vento: .0002, begin: VM.begin }), matA = matModelo({ vento: .0006, begin: VM.begin }); // colmo e folha da alga balançam juntos
  const lote = (geos, cap, sombra, alga) => { let m0 = null; return geos.map(([g, f]) => { const tx = g.userData.tex, im = new THREE.InstancedMesh(g, tx ? matTex(tx, !!f, f ? {} : { vento: .00016 }, 'v') : f ? folhasMat[alga - 1] : alga ? matA : matV, cap); if (m0) { im.instanceMatrix = m0.instanceMatrix; im.instanceColor = m0.instanceColor; } else { im.setColorAt(0, BRANCO); m0 = im; } im.frustumCulled = false; im.castShadow = sombra; im.receiveShadow = true; im.count = 0; im.visible = false; passeLeve(im); scene.add(im); return im; }); };
  const def = (n, D, imp) => { const m = MOD[n], ns = MOD[n + '_l'] ? [lote(m.partes.map(p => [p.geo, p.folha]), 520, true, 1), lote(MOD[n + '_l'].partes.map(p => [p.geo, p.folha]), 1400, false, 2)] : D.map((_, k) => lote(m.partes.map(p => [p.geo.lods[k], p.folha]), [90, 220, 420][k], k < 2 && n !== 'anemona')); VEG[n] = { ns, D, imp: imp ? IMP.nomes.indexOf(n) : -1, itens: [], n: [] }; };
  def('alga', [78, 420]); for (let i = 0; i < 4; i++) def('coral' + i, [13, 36, 78], 1); for (let i = 0; i < 3; i++) def('rocha' + i, [18, 50, 110], 1); def('mangue', [26, 70, 520]); def('anemona', [8, 22, 48], 1); def('concha', [7, 18, 46]);
}
function celulasVeg() { celV = new Map(); for (const n in VEG) for (const t of VEG[n].itens) { const k = Math.floor(t.x / CV) + ',' + Math.floor(t.z / CV); let c = celV.get(k); if (!c) celV.set(k, c = { x: (Math.floor(t.x / CV) + .5) * CV, z: (Math.floor(t.z / CV) + .5) * CV, y0: 1e9, y1: -1e9, L: [] }); t.s = Math.hypot(t.m.elements[0], t.m.elements[1], t.m.elements[2]); const y = t.m.elements[13]; c.y0 = Math.min(c.y0, y - 6); c.y1 = Math.max(c.y1, y + 4 * t.s + 2); t.v = VEG[n]; t.vira = t.m.elements[5] < 0; c.L.push(t); } celV = [...celV.values()]; for (const c of celV) { c.esf = new THREE.Sphere(new V3(c.x, (c.y0 + c.y1) / 2, c.z), hyp(CV * .8, (c.y1 - c.y0) / 2) + 3); } }
function plantar(n, x, z, s, ry, cor) { const y = H(x, z), m = new THREE.Matrix4().compose(new V3(x, y - .1 * s, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), new V3(s, s, s)); VEG[n].itens.push({ x, z, m, cor }); colMod(n, x, y, z, ry, s); }
const livre = (x, z, m = 3) => { for (const p of PADS) if (hyp(x - p.x, z - p.z) < p.r + m) return false; for (const c of CORRENTES) if (hyp(x - c.x, z - c.z) < 6) return false; const k = idx(Math.round((x + HS) / CEL), Math.round((z + HS) / CEL)); return trilha[k] < .1 && H(x, z) > 1.2; };
async function semeia(f0, f1) {
  // mangues-lanterna: poucos, grandes, na beira da vila e pelo prado (longe das trilhas)
  { const rm = rng(77); let n = 0; for (const [x, z, s] of [[-52, 398, 1.05], [48, 408, .95], [52, 352, 1.15], [-58, 338, 1], [30, 452, .9], [-36, 446, 1.1]]) { plantar('mangue', x, z, s, rm() * TAU); n++; } for (let k = 0; k < 400 && n < 18; k++) { const x = (rm() - .5) * 330, z = 230 + rm() * 260; if (biomaEm(x, z) === 0 && livre(x, z, 14) && nrm(x, z, new V3()).y > .93 && !VEG.mangue.itens.some(t => hyp(t.x - x, t.z - z) < 34)) { plantar('mangue', x, z, .8 + rm() * .45, rm() * TAU); n++; } } }
  const r = rng(515), N = new V3(), TR = [0x9a9f8c, 0xb58478, 0x5d686c, 0xd5dedc].map(h => new C3(h));
  for (let z = -HS + 10; z < HS - 10; z += 5) { await cedeVez(f0 + (f1 - f0) * (z + HS) / S, 'Plantando corais');
    for (let x = -HS + 10; x < HS - 10; x += 5) { const px = x + r() * 5, pz = z + r() * 5, a = r(), b = r(), h = H(px, pz); if (h < 1.2) continue; const bi = biomaEm(px, pz), D = hyp(px - TRONO.x, pz - TRONO.z), ry = r() * TAU, d = fbm(px * .022 + 9, pz * .022, 3); if (D < 75 || !livre(px, pz, 1.5)) continue; const ny = nrm(px, pz, N).y; if (ny < .74) { if (a < .03 && ny > .5) plantar('rocha' + (b * 3 | 0), px, pz, .5 + r(), ry, TR[bi]); continue; }
      if (a > .986) { plantar('rocha' + (b * 3 | 0), px, pz, .4 + b * 1.7, ry, TR[bi]); continue; }
      if (bi === 0) { if (d > .56 && a < .1) plantar('alga', px, pz, .55 + b * .5, ry); else if (a < .02) plantar('coral' + (b * 4 | 0), px, pz, .5 + r() * .7, ry); else if (a > .965) plantar('anemona', px, pz, .8 + b, ry); else if (a > .958) plantar('concha', px, pz, .7 + b * .8, ry); }
      if (bi === 1) { const k = clamp((d - .3) * 2.2); if (a < .06 + .2 * k) plantar('coral' + (Math.floor((fbm(px * .03, pz * .03, 2) * 6 + b * 1.6)) % 4), px, pz, (.6 + b * 1.5) * (a < .02 ? 2.1 : 1), ry); else if (a < .28 && d > .6) plantar('alga', px, pz, .6 + b * .6, ry); else if (a > .94) plantar('anemona', px, pz, .8 + b * 1.4, ry); }
      if (bi === 2) { if (a < .022) plantar('coral' + (b < .5 ? 0 : 2), px, pz, .5 + b, ry); else if (d > .6 && a < .1) plantar('alga', px, pz, .5 + b * .5, ry); else if (a > .978) plantar('concha', px, pz, 1 + b, ry); }
      if (bi === 3) { if (a < .004) plantar('coral' + (b * 4 | 0), px, pz, .8 + b, ry, new C3(1.5, 1.5, 1.5)); else if (a > .983) plantar('rocha' + (b * 3 | 0), px, pz, .3 + b * .6, ry, TR[3]); } } }
}
const BRANCO = new C3(1, 1, 1); let vegX = 1e9, vegZ = 0, vegA = 0, vegP = 0;
const fruV = new THREE.Frustum(), camV = new THREE.PerspectiveCamera();
function atualizaVeg(cam, forca) {
  const f = cam.getWorldDirection(new V3()), an = Math.atan2(f.x, f.z); if (!forca && hyp(cam.position.x - vegX, cam.position.z - vegZ) < 3.5 && Math.abs(angDiff(an, vegA)) < .12 && Math.abs(f.y - vegP) < .12) return; vegX = cam.position.x; vegZ = cam.position.z; vegA = an; vegP = f.y;
  camV.fov = Math.min(150, cam.fov + 24); camV.aspect = cam.aspect * 1.12; camV.near = .1; camV.far = q.longe; camV.position.copy(cam.position); camV.quaternion.copy(cam.quaternion); camV.updateProjectionMatrix(); camV.updateMatrixWorld(); fruV.setFromProjectionMatrix(mPV.multiplyMatrices(camV.projectionMatrix, camV.matrixWorldInverse));
  for (const n in VEG) VEG[n].n = VEG[n].ns.map(() => 0); IMP.n = 0; estat.vis = 0; const L = q.arv * 2.6, cy = cam.position.y;
  for (const c of celV) { const dc = hyp(c.x - vegX, c.z - vegZ) - CV * .75; if (dc > L) continue; const pertoS = dc < q.raioS * .8; if (!fruV.intersectsSphere(c.esf) && !(dc < 16) || dc > 40 && ocluso(c.x, c.z, CV * .72, c.y1)) continue; estat.vis++;
    for (const t of c.L) { const v = t.v, d = hyp(t.x - vegX, t.z - vegZ, (t.m.elements[13] - cy) * .8), e = d / clamp(t.s, .7, 1.8) / q.det; let k = 0; while (k < v.D.length && e > v.D[k]) k++; while (k < v.D.length && v.n[k] >= v.ns[k][0].instanceMatrix.count) k++; if (k < v.D.length) { const i = v.n[k]++, m = v.ns[k][0]; m.setMatrixAt(i, t.m); m.setColorAt(i, t.cor || BRANCO); } else if (v.imp >= 0 && !t.vira && e < v.D[2] * 3.6) poeImpostor(t, v.imp); } }
  for (const n in VEG) VEG[n].ns.forEach((ms, k) => { const c = VEG[n].n[k]; for (const m of ms) { m.count = c; m.visible = c > 0; } ms[0].instanceMatrix.needsUpdate = ms[0].instanceColor.needsUpdate = true; });
  IMP.g.instanceCount = IMP.n; IMP.m.visible = IMP.n > 0; IMP.a.needsUpdate = IMP.b.needsUpdate = true;
}

// ===== apoio para os dois sentidos da gravidade =====
const topoI = (o, d) => o.y, baseI = (o, d) => o.y - o.b * Math.sqrt(Math.max(0, 1 - (d / o.r) ** 2)) - .6;
function apoio(x, y, z, s, passo = .6) { // s=1: chão; s=-1: teto onde se pode andar
  apoio.c = null; const L = perto(x, z); if (s > 0) { let h = H(x, z); for (let i = 0; i < L.length; i++) { const c = L[i]; if (penetra(c, x, z, 0).d < 0) continue; const t = topoCol(c, x, z); if (t <= y + passo && t > h) { h = t; apoio.c = c; } } if (!DENTRO && y + passo >= ILC) for (const o of ILHAS) { const d = hyp(x - o.x, z - o.z); if (d < o.r && o.y <= y + passo && o.y > h) { h = o.y; apoio.c = o; } } const tf = topoFisica(x, z, y + passo); if (tf > h) { h = tf; apoio.c = null; } return h; }
  let h = 1e5; if (!DENTRO && y < ILT + 5) for (const o of ILHAS) { const d = hyp(x - o.x, z - o.z); if (d < o.r) { const b = baseI(o, d); if (b >= y - passo && b < h) { h = b; apoio.c = o; } } } for (let i = 0; i < L.length; i++) { const c = L[i]; if (penetra(c, x, z, 0).d < 0 || c.y0 < H(x, z) + 1.5) continue; if (c.y0 >= y - passo && c.y0 < h) { h = c.y0; apoio.c = c; } } return h;
}
function empurraCol(p, r, alt, s, passo = .5) { empurraCol.c = null; const lo = s > 0 ? p.y + passo : p.y - alt, hi = s > 0 ? p.y + alt : p.y - passo; for (let k = 0; k < 2; k++) for (const c of perto(p.x, p.z)) { if (hi < c.y0) continue; if (lo >= topoCol(c, p.x, p.z)) continue; penetra(c, p.x, p.z, r); if (_o.d > 0) { p.x += _o.nx * _o.d; p.z += _o.nz * _o.d; empurraCol.c = c; empurraCol.nx = _o.nx; empurraCol.nz = _o.nz; } } return empurraCol.c; }
const forcaCorrente = (x, y, z) => { if (DENTRO) return DENTRO.sobeEm?.(x, y, z) || 0; for (const c of CORRENTES) if (hyp(x - c.x, z - c.z) < c.r && y < MAR + 1) return 1; return 0; };
const ILB = Math.min(...ILHAS.map(o => o.y - o.b - 1)), ILT = Math.max(...ILHAS.map(o => o.y)), ILC = Math.min(...ILHAS.map(o => o.y));
const dentroIlha = (x, y, z) => { if (DENTRO || y < ILB || y > ILT) return null; for (const o of ILHAS) { const d = hyp(x - o.x, z - o.z); if (d < o.r && y < o.y && y > baseI(o, d)) return o; } return null; };
const n3i = new V3();
// ilhas vizinhas dividem um desenho; as de trás da câmera e as fora do mapa de sombra não são desenhadas. Vértices e índices continuam num buffer só
const barbas = []; function porRegiao(g, faixas, mat, ehBarba) { const R = new Map(), src = g.index.array, ix = new src.constructor(src.length); faixas.forEach((f, i) => { const o = ILHAS[i], cel = qi ? 300 : 601, k = Math.floor((o.x + HS) / cel) + ',' + Math.floor((o.z + HS) / cel); (R.get(k) || R.set(k, []).get(k)).push([...f, o]); }); let p = 0; const ind = new THREE.BufferAttribute(ix, 1); for (const L of R.values()) { const h = new THREE.BufferGeometry(), a0 = p, bx = new THREE.Box3(); for (const n in g.attributes) h.setAttribute(n, g.attributes[n]); h.setIndex(ind); for (const [a, b, o] of L) { ix.set(src.subarray(a, b), p); p += b - a; bx.expandByPoint(n3i.set(o.x - o.r * 1.25 - 1, o.y - o.b - 4, o.z - o.r * 1.25 - 1)); bx.expandByPoint(n3i.set(o.x + o.r * 1.25 + 1, o.y + 2, o.z + o.r * 1.25 + 1)); } h.setDrawRange(a0, p - a0); h.boundingBox = bx; h.boundingSphere = bx.getBoundingSphere(new THREE.Sphere()); const m = new THREE.Mesh(h, mat); m.castShadow = !ehBarba; m.receiveShadow = true; scene.add(m); if (ehBarba) barbas.push(m); } }
function criaIlhas() { // por cima, tapete de algas; na borda, rocha quebrada com barba de alga; por baixo, a mesma rocha dos paredões (o apoio dos pés não muda)
  const P0 = [], N0 = [], C0 = [], IX = [], fxR = [], fxB = [], an = 44, roc = new C3(0x8f8478), roc2 = new C3(0xa07468), top = new C3(0x8a8a68), top2 = new C3(0xa8846e), v = new V3(), rr = rng(505), K = { p: [], n: [], u: [], k: [], i: [] };
  const cartao = (x, y, z, ax, az, w, h, tile, l, c) => { const o = K.p.length / 3; for (const [t, k] of [[0, 1], [.5, 1.05], [1, .9]]) for (const s of [-1, 1]) { K.p.push(x + ax * w * s * k - az * l * t * t, y + h * t, z + az * w * s * k + ax * l * t * t); K.n.push(-az * .4, .85, ax * .4); K.u.push((s * .49 + .5 + tile) / 2, t * .98 + .01); K.k.push(c.r, c.g, c.b); } K.i.push(o, o + 1, o + 2, o + 2, o + 1, o + 3, o + 2, o + 3, o + 4, o + 4, o + 3, o + 5); };
  for (const o of ILHAS) { const iR = IX.length, iB = K.i.length;
    const L = [[0, 0], [.4, 0], [.75, 0], [.93, 0], [1, .1], [1.045, .45], [1.03, .8], [1, 1], [.95, 2], [.86, 2], [.74, 2], [.6, 2], [.44, 2], [.27, 2], [.12, 2], [0, 2]], b0 = P0.length / 3, cR = (biomaEm(o.x, o.z) === 1 ? roc2 : roc);
    L.forEach(([f, t], i) => { for (let k = 0; k <= an; k++) { const a = k % an / an * TAU, ca = Math.cos(a), sa = Math.sin(a), bo = fbm(ca * 2.6 + o.x, sa * 2.6 + o.z, 3) - .5, l2 = ridge(ca * 3.4 + o.z, sa * 3.4 + o.x, 3), w = 1 + (f >= .9 ? bo * .12 + (t > .3 && t < 2 ? (l2 - .45) * .11 : 0) : 0), d = f * o.r, x = o.x + ca * d * w, z = o.z + sa * d * w, baixo = 1 + l2 * 1.9; const y = t < .2 ? o.y - (t ? .04 : 0) : t < 2 ? o.y - t * baixo : baseI(o, d) - ss(.5, .97, f) * l2 * .8 - (ridge(x * .16, z * .16, 3) - .4) * .5 * ss(0, .3, f); P0.push(x, y, z); const c = t < .2 ? top.clone().lerp(top2, fbm(x * .1, z * .1, 2)) : cR.clone().multiplyScalar((t < 2 ? .95 : .55 + .35 * f) * (.75 + .5 * fbm(x * .25, z * .25 + y * .2, 2))); C0.push(c.r, c.g, c.b); if (i && k < an) { const p = b0 + (i - 1) * (an + 1) + k, q2 = p + an + 1; IX.push(p, p + 1, q2, q2, p + 1, q2 + 1); }
      if (i === 6 && k < an) { const n = o.r > 40 ? 3 : 2; for (let j = 0; j < n; j++) { const a2 = a + rr() * TAU / an, e = o.r * (1.01 + bo * .12 + rr() * .02), h = -(.7 + rr() * rr() * 3.6); cartao(o.x + Math.cos(a2) * e, o.y + .02 - rr() * .5, o.z + Math.sin(a2) * e, -Math.sin(a2), Math.cos(a2), .35 + rr() * .45, h, rr() < .55 ? 1 : 0, (rr() - .5) * .5, v.set(.09, .15, .1).multiplyScalar(.6 + rr() * .8).lerp(n3i.set(.2, .1, .08), rr() * .5) && { r: v.x, g: v.y, b: v.z }); } } } });
    const nt = Math.min(130, o.r * o.r * .38); for (let k = 0; k < nt; k++) { const a = rr() * TAU, d = o.r * Math.sqrt(rr()) * .97, x = o.x + Math.cos(a) * d, z = o.z + Math.sin(a) * d; if (fbm(x * .22, z * .22, 2) < .46 && rr() < .8) continue; const q2 = rr() * Math.PI, h = .28 + rr() * .4, c = rr() < .5 ? { r: .13, g: .21, b: .13 } : { r: .26, g: .2, b: .1 }; for (const e of [0, 1.5]) cartao(x, o.y - .03, z, Math.cos(q2 + e), Math.sin(q2 + e), .26, h, rr() < .3 ? 1 : 0, (rr() - .5) * .3, c); }
    fxR.push([iR, IX.length]); fxB.push([iB, K.i.length]);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P0, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C0, 3)); g.setIndex(IX); g.computeVertexNormals(); { const N = g.attributes.normal, m = an + 1, a = new V3(), b = new V3(); for (let i = 0; i < N.count; i += m) { a.fromBufferAttribute(N, i).add(b.fromBufferAttribute(N, i + m - 1)).normalize(); N.setXYZ(i, a.x, a.y, a.z); N.setXYZ(i + m - 1, a.x, a.y, a.z); } for (let i = 0; i < N.count; i++) { const r2 = Math.floor(i / m) % 16; if (r2 < 3) N.setXYZ(i, 0, 1, 0); if (r2 === 15) N.setXYZ(i, 0, -1, 0); } }
  porRegiao(g, fxR, remenda(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 0, side: THREE.DoubleSide }), { vdef: 'varying vec3 vNw;', begin: '#include <begin_vertex>\nvNw=normal;', fdef: CHAO_F + 'varying vec3 vNw;', cor: FPC + `vec3 wn=normalize(vNw),wn2;float ruC;vec4 d2=texture2D(uNoise,vW.xz*.013);{vec3 cr,nr;float rr;rocha(vW,normalize(wn+vec3(.001,0.,.002)),diffuseColor.rgb,d2.r,.6,cr,nr,rr);cr=cr*1.55+vec3(.01,.015,.017);float bx=smoothstep(-.35,-.8,wn.y);if(bx>.01){vec4 a=cam(vW.xz,3.,4.2,d2.r),b=texture(uChao,vec3(vW.xz*.052,3.));cr=mix(cr,diffuseColor.rgb*mix(.55,1.2,a.g)*mix(.6,1.35,b.g),bx);nr=normalize(mix(nr,wn+vec3(a.b-.5+(b.b-.5)*1.6,0.,a.a-.5+(b.a-.5)*1.6)*1.5,bx));}
      float tp=smoothstep(.55,.85,wn.y);if(tp>.01){vec4 a=cam(vW.xz,5.,1.9,d2.g),c=cam(vW.xz,1.,2.3,d2.r);float t=smoothstep(.42,.6,texture2D(uNoise,vW.xz*.06).g+(c.r-a.r)*.3);vec3 ct=mix(corCapim(vW.xz,diffuseColor.rgb,a.g*.7,.5),diffuseColor.rgb*mix(.45,1.5,c.g),t);cr=mix(cr,ct,tp);nr=normalize(mix(nr,wn+vec3(mix(a.b,c.b,t)-.5,0.,mix(a.a,c.a,t)-.5)*1.5,tp));}diffuseColor.rgb=cr;wn2=nr;ruC=rr;}`, emis: 'totalEmissiveRadiance+=diffuseColor.rgb*(uFogC*2.4+.13)*smoothstep(.1,-.7,wn.y);', rough: 'roughnessFactor=clamp(ruC-uWet*.3,.2,1.);', fnorm: 'float faceDirection=1.;vec3 normal=normalize((viewMatrix*vec4(wn2,0.)).xyz);vec3 nonPerturbedNormal=normal;', rim: .15 }));
  // barbas de alga na borda e tufos por cima
  const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(K.p, 3)); g2.setAttribute('normal', new THREE.Float32BufferAttribute(K.n, 3)); g2.setAttribute('color', new THREE.Float32BufferAttribute(K.k, 3)); g2.setAttribute('aU', new THREE.Float32BufferAttribute(K.u, 2)); g2.setIndex(K.i);
  porRegiao(g2, fxB, remenda(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .85, side: THREE.DoubleSide }), { un: { uCap: { value: texCap ??= texCapim() } }, vdef: 'attribute vec2 aU;varying vec2 vU;', begin: 'vec3 transformed=position;vU=aU;transformed.xz+=vec2(1.,.6)*sin(uTime*1.1+position.x*.4+position.z*.3)*.12*aU.y*aU.y*uWind;', fdef: 'uniform sampler2D uCap;varying vec2 vU;', cor: 'vec4 tc=texture2D(uCap,vU);if(tc.a*(1.+min(2.,distance(vW,cameraPosition)*.03))<.45)discard;diffuseColor.rgb*=(.45+1.3*tc.r)*(.6+.7*vU.y);', fnorm: NAO_VIRA, rim: .1 }), 1);
  const r = rng(31); for (const o of ILHAS) { const n = Math.round(o.r * .7); for (let k = 0; k < n; k++) { const a = r() * TAU, d = o.r * Math.sqrt(r()) * .82, x = o.x + Math.cos(a) * d, z = o.z + Math.sin(a) * d; if (o.r > 40 && d < 30) continue; const cima = r() < .55, y = cima ? o.y : baseI(o, d), nome = cima ? pick(['coral0', 'coral1', 'coral2', 'anemona', 'concha'], r) : pick(['anemona', 'coral1', 'coral2', 'coral0'], r), s = .35 + r() * .6, mt = new THREE.Matrix4().compose(new V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(cima ? 0 : Math.PI, r() * 6, 0)), new V3(s, s, s)); VEG[nome].itens.push({ x, z, m: mt }); } }
}
