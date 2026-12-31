// ===== Núcleo: matemática, ruído, sombreadores compartilhados =====
const V3 = THREE.Vector3, C3 = THREE.Color, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
const lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
const angDiff = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
const dampAng = (a, b, k, dt) => a + angDiff(a, b) * (1 - Math.exp(-k * dt));
const hyp = (a, b, c = 0) => Math.sqrt(a * a + b * b + c * c); // Math.hypot é lento e cria lixo a cada chamada
const rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const pick = (a, r = Math.random) => a[Math.floor(r() * a.length)];
const rand = (a, b) => a + Math.random() * (b - a);

const hash2 = (() => { const p = new Float32Array(65536), r = rng(77); for (let i = 0; i < 65536; i++) p[i] = r(); return (x, y) => p[((x & 255) << 8) | (y & 255)]; })();
function vnoise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y); let fx = x - xi, fy = y - yi;
  fx = fx * fx * fx * (fx * (fx * 6 - 15) + 10); fy = fy * fy * fy * (fy * (fy * 6 - 15) + 10);
  const a = hash2(xi, yi), b = hash2(xi + 1, yi), c = hash2(xi, yi + 1), d = hash2(xi + 1, yi + 1);
  return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
}
function fbm(x, y, o = 4) { let s = 0, a = .5, n = 0; for (let i = 0; i < o; i++) { s += a * vnoise(x, y); n += a; a *= .5; const t = x * 1.62 + y * 1.18; y = y * 1.62 - x * 1.18 + 17.3; x = t + 9.1; } return s / n; }
function ridge(x, y, o = 5) { let s = 0, a = .5, n = 0; for (let i = 0; i < o; i++) { const v = 1 - Math.abs(vnoise(x, y) * 2 - 1); s += a * v * v; n += a; a *= .5; const t = x * 1.62 + y * 1.18; y = y * 1.62 - x * 1.18 + 5.7; x = t + 31.4; } return s / n; }

// ----- qualidade -----
const ehToque = matchMedia('(pointer:coarse)').matches || 'ontouchstart' in window && navigator.maxTouchPoints > 1;
// Cada opção gráfica tem níveis; um perfil é só uma escolha pronta de níveis.
const NIV = {
  sombra: { n: ['Desligadas', 'Baixas', 'Médias', 'Altas', 'Máximas'], v: [{ somOn: 0, sombra: 512, raioS: 28, pen: [4, 5] }, { somOn: 1, sombra: 1024, raioS: 28, pen: [4, 5] }, { somOn: 1, sombra: 1024, raioS: 36, pen: [5, 8] }, { somOn: 1, sombra: 2048, raioS: 52, pen: [8, 16] }, { somOn: 1, sombra: 4096, raioS: 64, pen: [8, 16] }] },
  veg: { n: ['Pouca', 'Normal', 'Densa', 'Cheia'], v: [{ grama: 7000, raioG: 26, arv: 75 }, { grama: 15000, raioG: 34, arv: 105 }, { grama: 34000, raioG: 46, arv: 150 }, { grama: 52000, raioG: 56, arv: 200 }] },
  dist: { n: ['Curta', 'Média', 'Longa', 'Máxima'], v: [{ longe: 480, det: .7 }, { longe: 720, det: 1 }, { longe: 1000, det: 1.5 }, { longe: 1500, det: 2.2 }] },
  agua: { n: ['Sem reflexo', 'Leve', 'Nítido', 'Completo'], v: [{ refl: 0 }, { refl: .3 }, { refl: .5 }, { refl: .75 }] },
  vol: { n: ['Desligada', 'Raios de sol', 'Completa'], v: [{ raios: false, vol: false }, { raios: true, vol: false }, { raios: true, vol: true }] },
  prof: { n: ['Desligado', 'Normal', 'Alto'], v: [{ prof: false, ao: 6 }, { prof: true, ao: 6 }, { prof: true, ao: 12 }] },
  aa: { n: ['Desligado', '2×', '4×'], v: [{ msaa: 0 }, { msaa: 2 }, { msaa: 4 }] },
  bloom: { n: ['Desligado', 'Leve', 'Completo'], v: [{ bloom: false, niv: 4 }, { bloom: true, niv: 4 }, { bloom: true, niv: 5 }] },
  part: { n: ['Poucas', 'Normais'], v: [{ part: .4 }, { part: 1 }] },
  fis: { n: ['Só perto', 'Completa'], v: [{ fis: 22 }, { fis: 46 }] },
  luz: { n: ['Só o céu', 'Um lampião', 'Dois lampiões'], v: [{ pra: 0 }, { pra: 1 }, { pra: 2 }] },
  dof: { n: ['Não', 'Sim'], v: [{ dof: false }, { dof: true }] }
};
const PERFIS = { // Baixo, Médio, Alto, Ultra
  sombra: [1, 2, 3, 4], veg: [0, 1, 2, 3], dist: [0, 1, 2, 3], agua: [0, 1, 2, 3], vol: [0, 1, 2, 2], prof: [0, 1, 2, 2], aa: [0, 1, 2, 2], bloom: [0, 1, 2, 2], part: [0, 1, 1, 1], fis: [0, 1, 1, 1], luz: [0, 1, 2, 2], dof: [0, 1, 1, 1]
};
const Q = [['Baixo', .8], ['Médio', 1.15], ['Alto', 1.5], ['Ultra', 2]].map(([nome, pr], k) => Object.assign({ nome, pr }, ...Object.keys(NIV).map(o => NIV[o].v[PERFIS[o][k]])));
const GX0 = { perfil: 'auto', c: {}, resol: 0, esc: 1, fps: 0, din: true, fov: 60, brilho: 1, neb: 1, tex: 0, bat: false, cont: false }, GX = { ...GX0 };
try { Object.assign(GX, JSON.parse(localStorage.getItem('mar-gfx') || '{}')); if (localStorage.getItem('mar-gfx-prova')) { Object.assign(GX, GX0, JSON.parse(localStorage.getItem('mar-gfx-prova'))); localStorage.removeItem('mar-gfx-prova'); localStorage.setItem('mar-gfx', JSON.stringify(GX)); } } catch (e) { }
let qi = ehToque ? (navigator.deviceMemory || 4) < 4 ? 0 : 1 : 2; // celular com 3 GB ou menos começa no Baixo
try { const s = localStorage.getItem('mar-q'); if (s !== null) qi = clamp(+s | 0, 0, 3); } catch (e) { }
if (PARAM_Q !== null) { qi = PARAM_Q; Object.assign(GX, GX0); }
const montaQ = () => { const o = { ...Q[qi] }; if (GX.perfil === 'custom') for (const k in GX.c) if (NIV[k]?.v[GX.c[k]]) Object.assign(o, NIV[k].v[GX.c[k]]); if (GX.bat) Object.assign(o, { part: Math.min(o.part, .4), raios: false, vol: false, refl: Math.min(o.refl, .3), msaa: Math.min(o.msaa, 2) }); return o; };
let q = montaQ();
const semMov = matchMedia('(prefers-reduced-motion:reduce)').matches;

// ----- renderizador -----
const canvas = document.getElementById('tela');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false });
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.info.autoReset = false;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(62, 1, .15, 4200);
const luaSol = new THREE.DirectionalLight(0xffffff, 3); scene.add(luaSol, luaSol.target);
const hemi = new THREE.HemisphereLight(0xbfd8ff, 0x8a6a45, 1.1); scene.add(hemi);
luaSol.castShadow = true;
function ajustaSombra() {
  luaSol.castShadow = !!q.somOn; const s = luaSol.shadow; s.mapSize.set(q.sombra, q.sombra); const r = q.raioS;
  Object.assign(s.camera, { left: -r, right: r, top: r, bottom: -r, near: 1, far: 260 }); s.camera.updateProjectionMatrix();
  s.bias = -.0006; s.normalBias = .05; if (s.map) { s.map.dispose(); s.map = null; }
}
ajustaSombra();

// ----- memória: o que já está na placa de vídeo não precisa de cópia aqui -----
function soltaDados(t) { t.onUpdate = () => { const i = t.image; t.onUpdate = null; t.source.data = { width: i.width, height: i.height, depth: i.depth, data: null }; i.close?.(); }; return t; } // textura que nunca mais muda
function soltaLista() { this.array = new this.array.constructor(0); } // atributo que nunca mais muda (o tamanho já ficou guardado)
function soltaZ(rt) { const p = renderer.properties.get(rt), g = renderer.getContext(); if (!p.__webglDepthbuffer || p.__webglDepthbuffer.length) return; renderer.state.bindFramebuffer(g.FRAMEBUFFER, p.__webglFramebuffer); g.framebufferRenderbuffer(g.FRAMEBUFFER, g.DEPTH_ATTACHMENT, g.RENDERBUFFER, null); g.deleteRenderbuffer(p.__webglDepthbuffer); p.__webglDepthbuffer = undefined; renderer.state.bindFramebuffer(g.FRAMEBUFFER, null); } // profundidade só serviu para gerar a imagem

// ----- textura de ruído repetível (nuvens, detalhe PBR, sombras de nuvem) -----
function texRuido() {
  const N = 256, d = new Uint8Array(N * N * 4), r = rng(5), base = {};
  const g = p => base[p] || (base[p] = Float32Array.from({ length: p * p }, r));
  const tv = (x, y, p) => { const G = g(p), fx0 = x / N * p, fy0 = y / N * p, xi = Math.floor(fx0), yi = Math.floor(fy0); let fx = fx0 - xi, fy = fy0 - yi; fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); const a = G[yi % p * p + xi % p], b = G[yi % p * p + (xi + 1) % p], c = G[(yi + 1) % p * p + xi % p], e = G[(yi + 1) % p * p + (xi + 1) % p]; return lerp(lerp(a, b, fx), lerp(c, e, fx), fy); };
  const alt = new Float32Array(N * N);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = y * N + x, a = tv(x, y, 4) * .5 + tv(x, y, 8) * .25 + tv(x, y, 16) * .15 + tv(x, y, 32) * .1, b = tv(x, y, 16) * .4 + tv(x, y, 32) * .3 + tv(x, y, 64) * .2 + tv(x, y, 128) * .1;
    d[i * 4] = a * 255; d[i * 4 + 1] = b * 255; alt[i] = b;
  }
  // canais B e A: normal de detalhe derivada da altura (mapa normal PBR)
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = y * N + x, dx = alt[y * N + (x + 1) % N] - alt[y * N + (x + N - 1) % N], dy = alt[(y + 1) % N * N + x] - alt[(y + N - 1) % N * N + x];
    d[i * 4 + 2] = clamp(dx * 4 + .5) * 255; d[i * 4 + 3] = clamp(dy * 4 + .5) * 255;
  }
  const t = new THREE.DataTexture(d, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}

const U = {
  uTime: { value: 0 }, uSun: { value: new V3(0, 1, 0) }, uFogC: { value: new C3(.5, .6, .7) }, uFogS: { value: new C3(1, .8, .5) }, uFogD: { value: .001 },
  uCloud: { value: .8 }, uAlto: { value: new C3(.02, .12, .16) }, uWind: { value: 1 }, uWet: { value: 0 }, uPl: { value: new V3() }, uNoise: { value: texRuido() }, uRim: { value: new C3(.4, .4, .5) },
  uH: { value: null }, uCol: { value: null }, uNrm: { value: null }, uMask: { value: null }, uLuz: { value: null }, uChao: { value: null }, uChaoM: { value: [] }, uMapaC: { value: null }, uLamp: { value: 0 }, uTrim: { value: null }, uCena: { value: null }, uProfT: { value: null }, uTela: { value: new THREE.Vector2(1, 1) }, uRefr: { value: 0 },
};
const DEF = `uniform float uTime,uFogD,uCloud,uWind,uWet;uniform vec3 uSun,uFogC,uFogS,uPl,uRim,uAlto;uniform sampler2D uNoise;varying vec3 vW;`;
const FOG = `{vec3 rd=vW-cameraPosition;float d=length(rd);rd/=max(d,.001);vec2 cu=vW.xz*.034+vW.y*.013;
if(d<110.){vec4 kz=texture2D(uNoise,vW.xz*.017+uTime*.003);cu+=(kz.gr-.5)*.16;float k1=texture2D(uNoise,cu+uTime*vec2(.011,.007)).g,k2=texture2D(uNoise,cu*1.17-uTime*vec2(.009,.012)+.5).g;vec3 ca=pow(max(vec3(0.),1.-abs(k1-k2+vec3(-.008,0.,.008))*5.5),vec3(5.));
gl_FragColor.rgb*=1.+(ca*.6*smoothstep(.36,.66,kz.r)-.06)*uCloud*exp(-d*.028);}
float f=1.-exp(-pow(d*uFogD,1.25));vec3 fc=mix(uFogC,uFogS,pow(max(dot(rd,uSun),0.),5.)*.8);fc=mix(fc,uAlto,smoothstep(.02,.45,rd.y));gl_FragColor.rgb=mix(gl_FragColor.rgb,fc,f);}`;
const WPOS = `{vec4 wp=vec4(transformed,1.);
#ifdef USE_INSTANCING
wp=instanceMatrix*wp;
#endif
vW=(modelMatrix*wp).xyz;}`;
// adapta materiais PBR do three.js: vento, névoa volumétrica, detalhe triplanar, borda de luz
function remenda(m, o = {}) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, o.un || {});
    let v = s.vertexShader.replace('#include <common>', '#include <common>\n' + DEF + (o.vdef || ''));
    if (o.vento) v = v.replace('#include <begin_vertex>', `#include <begin_vertex>
      {
      #ifdef USE_INSTANCING
      vec3 ip=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz;float es=length(instanceMatrix[1].xyz);
      #else
      vec3 ip=(modelMatrix*vec4(0.,0.,0.,1.)).xyz;float es=1.;
      #endif
      float k=max(position.y*es,0.);float w=texture2D(uNoise,ip.xz*.004-vec2(uTime*.05,uTime*.03)).r;
      transformed.xz+=vec2(1.,.6)*(w-.35)*uWind*k*k*${(o.vento).toFixed(5)};
      ${o.folha ? 'transformed+=vec3(sin(uTime*3.1+position.y*2.+ip.x),cos(uTime*2.7+position.x*2.),sin(uTime*2.3+position.z*3.))*.045*uWind;' : ''}
      }`);
    if (o.begin) v = v.replace('#include <begin_vertex>', o.begin);
    if (o.norm) v = v.replace('#include <beginnormal_vertex>', o.norm);
    v = v.replace('#include <color_vertex>', '#include <color_vertex>\n#ifdef USE_COLOR_ALPHA\nvColor.rgb*=color.rgb;\n' + (o.faixa ? 'vFx=color.a*255.;' : '') + '\n#endif');
    v = v.replace('#include <project_vertex>', WPOS + '\n#include <project_vertex>');
    s.vertexShader = v;
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n#define QT ' + qi + '\n' + DEF + (o.fdef || ''));
    if (o.cor) f = f.replace('#include <color_fragment>', '#include <color_fragment>\n' + o.cor);
    if (o.rough) f = f.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n' + o.rough);
    if (o.metal) f = f.replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + o.metal);
    if (o.emis) f = f.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + o.emis);
    if (o.ao) f = f.replace('#include <aomap_fragment>', o.ao);
    if (o.nmap) f = f.replace('#include <normal_fragment_maps>', o.nmap);
    if (o.fnorm) f = f.replace('#include <normal_fragment_begin>', o.fnorm);
    if (o.fnorm2) f = f.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + o.fnorm2);
    f = f.replace('#include <opaque_fragment>', `{vec3 vd=normalize(vViewPosition);float rim=pow(1.-clamp(dot(vd,normal),0.,1.),3.);outgoingLight+=uRim*rim*${(o.rim ?? .25).toFixed(3)}*diffuseColor.rgb;}\n#include <opaque_fragment>`);
    s.fragmentShader = f.replace('#include <fog_fragment>', FOG);
  };
  m.customProgramCacheKey = () => qi + JSON.stringify(o, (k, v) => k === 'un' ? 0 : v);
  return m;
}
const NAO_VIRA = `float faceDirection=1.;vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;`;

// ===== Modelos feitos no Blender (geometria compacta embutida) =====
// atributo aM: rugosidade, metal, emissão, força do detalhe
const DETALHE = `{vec2 tu=tuP;vec4 t1=texture2D(uNoise,tu*.9),t2=texture2D(uNoise,tu*3.7);vec2 dn=(t1.ba+t2.ba-1.)*vM.a*1.3;
vec3 tx=normalize(dFdx(vP)+1e-6);normal=normalize(normal+(viewMatrix*vec4(dn.x,dn.y*.6,dn.y,0.)).xyz);
if(kT>.01){vec2 nt=(trm.ba-.502)*kT*2.6;vec3 px=dFdx(-vViewPosition),py=dFdy(-vViewPosition);vec2 ux=dFdx(tuP),uy=dFdy(tuP);float dt=ux.x*uy.y-ux.y*uy.x;vec3 T1=(px*uy.y-py*ux.y)*sign(dt),B1=(py*ux.x-px*uy.x)*sign(dt);float iv=1./max(sqrt(max(dot(T1,T1),dot(B1,B1))),1e-7);normal=normalize(normal+(T1*nt.x+B1*nt.y)*iv);}}`;
// escolhe a faixa da folha de acabamentos conforme o material e projeta pelo eixo dominante
const TRIM_F = `uniform sampler2D uTrim;flat varying float vFx;const float EF[8]=float[8](1.,5.,2.6,.8,.55,.7,1.6,2.2);const float FF[8]=float[8](0.,.55,.7,.95,.8,.35,.45,.65);`;
const TRIM_C = `vec3 anP=abs(normalize(cross(dFdx(vP),dFdy(vP))));vec2 tuP=anP.y>anP.x&&anP.y>anP.z?vP.xz:(anP.x>anP.z?vP.zy:vP.xy);int fx=int(vFx+.5);if(fx==11){fx=3;tuP=anP.y>anP.x&&anP.y>anP.z?tuP:tuP.yx;}float eT=1.;if(fx==12){fx=2;eT=2.8;}if(fx==13){fx=1;eT=2.4;}fx=clamp(fx,0,7);vec2 tq=tuP*EF[fx]*eT;float lt=.5*log2(max(max(dot(dFdx(tq),dFdx(tq)),dot(dFdy(tq),dFdy(tq)))*16384.,1e-8));float kT=FF[fx]*(1.-smoothstep(2.6,5.,lt));vec4 trm=vec4(.5);if(kT>.01)trm=textureLod(uTrim,vec2(tq.x,(float(fx)+fract(tq.y)*.9+.05)/8.),clamp(lt,0.,3.));diffuseColor.rgb*=mix(1.,.45+1.05*trm.r,kT);`;
const VM = { vdef: 'attribute vec4 aM;varying vec4 vM;varying vec3 vP;flat varying float vFx;', begin: '#include <begin_vertex>\nvM=aM;vP=position;', fdef: 'varying vec4 vM;varying vec3 vP;' + TRIM_F, faixa: 1 };
const matModelo = (extra = {}, par = {}) => remenda(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 1, ...par }), {
  ...VM, fdef: VM.fdef + 'uniform vec3 uTinta;uniform float uTintaF;', un: { uTinta: { value: new C3(1, 0, 0) }, uTintaF: { value: 0 } },
  cor: TRIM_C + 'diffuseColor.rgb*=.8+.45*texture2D(uNoise,vP.xy*2.1+vP.z*1.7).g*vM.a+.1*(1.-vM.a);diffuseColor.rgb=mix(diffuseColor.rgb,uTinta,uTintaF);',
  rough: 'roughnessFactor=clamp(vM.r+(texture2D(uNoise,vP.xz*1.7+vP.y).g-.5)*.3*vM.a+(trm.g-.5)*.5*kT-uWet*.35,.08,1.);', metal: 'metalnessFactor=vM.g;', emis: 'totalEmissiveRadiance+=diffuseColor.rgb*vM.b*5.;', fnorm2: DETALHE, rim: .35, ...extra
});
const mSolido = matModelo();
// ===== Texturas pintadas (WebP dentro da página): cor+recorte, normal+emissão, oclusão/rugosidade/metal =====
const TX = {}, matsTex = {};
// roupa trocável: o tecido azul e o vermelho da pintura viram outras duas cores; pele, olhos e couro ficam
const TRAJE = { uTk: { value: 0 }, uTa: { value: new C3() }, uTb: { value: new C3() }, uTm: { value: 0 } }, TROCA = { un: TRAJE, vdef: 'varying float vOl;', begin: '#include <begin_vertex>\nvOl=step(33.5,skinIndex.x)*step(skinIndex.x,35.5);', fdef: 'uniform float uTk,uTm;uniform vec3 uTa,uTb;varying float vOl;float mTr=0.;', cor: 'if(uTk>0.&&vOl<.5){vec3 c=diffuseColor.rgb;float l=dot(c,vec3(.3,.6,.1)),a=smoothstep(1.6,2.4,c.b/max(c.r,.002))*(1.-smoothstep(.3,.45,l)),b=(1.-smoothstep(.14,.24,c.g/max(c.r,.002)))*smoothstep(.012,.03,c.r)*(1.-a);vec3 n=mix(c,min(uTa*pow(l/.045+.02,.62),vec3(.9)),a);n=mix(n,min(uTb*pow(l/.19+.02,.8),vec3(.95)),b);diffuseColor.rgb=n;mTr=a*uTm;}', metal: 'metalnessFactor=max(metalnessFactor,mTr);' };
const deB64 = t => { if (Uint8Array.fromBase64) try { return Uint8Array.fromBase64(t); } catch (e) { } const s = atob(t), b = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) b[i] = s.charCodeAt(i); return b; };
// carregamento em fatias: a cada 24 ms de trabalho o navegador respira, então o progresso anda e a tela não trava
let tResp = 0, prAtual = null; const filaR = [], canalR = new MessageChannel(); canalR.port1.onmessage = () => { tResp = performance.now(); filaR.shift()?.(); };
function cedeVez(f, t) { if (performance.now() - tResp < 24) return; if (f !== undefined) prAtual?.(f, t); return new Promise(r => { filaR.push(r); canalR.port2.postMessage(0); }); }
async function leTexturas() {
  const L = [...document.querySelectorAll('script[data-tx]')], fila = [];
  for (const e of L) { await cedeVez(); /* uma por vez no fio principal; a decodificação corre em paralelo com o resto */ fila.push((async () => { const n = e.dataset.tx, b = deB64(e.textContent.trim()); e.remove(); const cel = GX.tex ? GX.tex === 1 : qi === 0 || ehToque && qi === 1, lado = n.endsWith('_o') ? (cel ? 512 : 1024) : (cel ? 1024 : 2048); const bm = await createImageBitmap(new Blob([b], { type: 'image/webp' }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none', resizeWidth: lado, resizeHeight: lado, resizeQuality: 'high' }); const t = new THREE.Texture(bm); t.flipY = false; t.wrapS = THREE.RepeatWrapping; t.anisotropy = qi === 2 ? 8 : 4; t.generateMipmaps = true; if (n.endsWith('_c')) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; TX[n] = soltaDados(t); })()); }
  await Promise.all(fila);
}
function matTex(n, folha = false, extra = {}, chave = '') {
  if (n === 'iuna') extra = TROCA; const id = n + (folha ? 'f' : '') + chave; if (matsTex[id]) return matsTex[id]; const alfa = n === 'cena', nm = TX[n + '_n'], or = TX[n + '_o'];
  return matsTex[id] = remenda(new THREE.MeshStandardMaterial({ map: TX[n + '_c'], normalMap: nm, roughnessMap: or, metalnessMap: or, vertexColors: true, roughness: 1, metalness: 1, alphaTest: alfa ? .45 : 0, side: folha ? THREE.DoubleSide : THREE.FrontSide }), {
    cor: folha ? 'diffuseColor.rgb*=.72;diffuseColor.a*=1.+min(2.5,length(vW-cameraPosition)*.012);' : '', rough: 'roughnessFactor=clamp(roughnessFactor-uWet*.3,.06,1.);', emis: 'totalEmissiveRadiance+=diffuseColor.rgb*smoothstep(.05,.9,texture2D(normalMap,vNormalMapUv).b)*5.;',
    nmap: 'vec2 nxy=texture2D(normalMap,vNormalMapUv).xy*2.-1.;vec3 mapN=vec3(nxy*1.15,sqrt(max(.06,1.-dot(nxy,nxy))));' + (folha ? 'normal=normalize(vNormal);mat3 tbf=getTangentFrame(-vViewPosition,normal,vNormalMapUv);normal=normalize(tbf*mapN);' : 'normal=normalize(tbn*mapN);'),
    ao: 'float oT=texture2D(roughnessMap,vRoughnessMapUv).r;reflectedLight.indirectDiffuse*=oT;reflectedLight.indirectSpecular*=oT*oT;reflectedLight.directDiffuse*=.7+.3*oT;' + (folha ? 'reflectedLight.directSpecular*=.12;reflectedLight.indirectSpecular*=.4;{vec3 dF=reflectedLight.directDiffuse;float mF=max(dF.r,max(dF.g,dF.b));reflectedLight.directDiffuse=dF/(1.+mF*1.6);}' : ''), rim: folha ? 0 : .3, ...(folha ? { vento: .0011, folha: 1, emis: 'totalEmissiveRadiance+=diffuseColor.rgb*(smoothstep(.05,.9,texture2D(normalMap,vNormalMapUv).b)*5.+pow(max(dot(normalize(vW-cameraPosition),uSun),0.),4.)*uRim*.10);' } : {}), ...extra });
}
const mFolhaDe = (tex, vento = .0009) => remenda(new THREE.MeshStandardMaterial({ map: tex, alphaTest: .42, side: THREE.DoubleSide, vertexColors: true, roughness: .75, metalness: 0 }), { vento, folha: 1, cor: 'diffuseColor.a*=1.+min(3.,length(vW-cameraPosition)*.011);', fnorm: NAO_VIRA, rim: .5, emis: 'totalEmissiveRadiance+=diffuseColor.rgb*pow(max(dot(normalize(vW-cameraPosition),uSun),0.),4.)*uRim*.9;' });

const MOD = {}; // nome -> {partes:[{nome,pai,pivo,geo,folha}], col}
// desfaz o arranjo que montar.mjs faz antes do gzip: bytes separados e diferença para o vértice anterior
function desfaz(u8, o, n, c, t, tmp) {
  const N = n * c; if (t === 2) { const v = new Uint16Array(u8.buffer, o, N), e = tmp.subarray(0, N * 2); e.set(u8.subarray(o, o + N * 2)); for (let k = 0, p = 0; k < c; k++, p += n) { let a = 0; for (let i = 0, j = k; i < n; i++, j += c) { const z = e[p] | e[p + n] << 8; a = a + (z & 1 ? ~(z >> 1) : z >> 1) & 65535; v[j] = a; p++; } } }
  else { const e = tmp.subarray(0, N); e.set(u8.subarray(o, o + N)); for (let k = 0, p = 0; k < c; k++) { let a = 0; for (let i = 0, j = o + k; i < n; i++, j += c) { a = a + e[p++] & 255; u8[j] = a; } } } return o + n * c * t;
}
async function leModelos(json, b64) { // geometria comprimida (gzip) dentro da própria página
  const buf = await new Response(new Blob([deB64(b64)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const u8 = new Uint8Array(buf); let mx = 0; for (const n in json) for (const p of json[n].p) mx = Math.max(mx, p.nv * 8, p.ni * 2); const tmp = new Uint8Array(mx);
  for (const nome in json) {
    await cedeVez(); const m = json[nome]; MOD[nome] = { col: m.col || [], os: m.os, partes: m.p.map(p => {
      { let a = desfaz(u8, p.o, p.nv, 4, 2, tmp); for (let i = 0; i < 3 + (m.os ? 2 : 0); i++) a = desfaz(u8, a, p.nv, 4, 1, tmp); if (p.t) a = desfaz(u8, a, p.nv, 2, 2, tmp); desfaz(u8, a, p.ni, 1, 2, tmp); for (const l of p.l || []) if (l) desfaz(u8, l[0], l[1], 1, 2, tmp); }
      const g = new THREE.BufferGeometry(), nv = p.nv; let o = p.o;
      const qz = new Int16Array(buf, o, nv * 4), pos = new Float32Array(nv * 3); o += nv * 8;
      for (let i = 0; i < nv; i++) for (let k = 0; k < 3; k++) pos[i * 3 + k] = qz[i * 4 + k] / 32767 * p.s;
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(buf, o, nv * 4), 4, true)); o += nv * 4; // normais em 4 bytes
      g.setAttribute('color', new THREE.BufferAttribute(new Uint8Array(buf, o, nv * 4), 4, true)); o += nv * 4; // cor em raiz quadrada; o 4º byte é a faixa de acabamento
      const extra = new Uint8Array(buf, o, nv * 4); o += nv * 4;
      if (p.f && !p.t) { const uv = new Float32Array(nv * 2); for (let i = 0; i < nv; i++) { uv[i * 2] = extra[i * 4] / 255; uv[i * 2 + 1] = extra[i * 4 + 1] / 255; } g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); }
      else g.setAttribute('aM', new THREE.BufferAttribute(extra, 4, true));
      g.userData.tex = p.t; if (m.os) { g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint8Array(buf, o, nv * 4), 4)); o += nv * 4; g.setAttribute('skinWeight', new THREE.BufferAttribute(new Uint8Array(buf, o, nv * 4), 4, true)); o += nv * 4; }
      if (p.t) { const q = new Int16Array(buf, o, nv * 2), uv = new Float32Array(nv * 2); o += nv * 4; for (let i = 0; i < nv * 2; i++) uv[i] = q[i] / p.us; g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); }
      g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, o, p.ni), 1)); g.computeBoundingSphere(); g.lods = [g, ...(p.l || [0, 0]).map(l => { if (!l) return g; const h = new THREE.BufferGeometry(); for (const a in g.attributes) h.setAttribute(a, g.attributes[a]); h.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, l[0], l[1]), 1)); h.boundingSphere = g.boundingSphere; h.userData.tex = p.t; return h; })]; g.lods.forEach((h, k) => { const b = g.lods[Math.min(k + 1, 2)]; if (b.index !== h.index) h.ixS = b.index; }); // ixS: nível abaixo, usado na sombra e no reflexo
      return { nome: p.n, pai: p.pai, pivo: p.pv, geo: g, folha: !!p.f, tex: p.t };
    }) };
  }
}
// cria uma árvore de objetos articulada a partir do modelo
function instancia(nome, mat = mSolido, sombra = true) {
  const m = MOD[nome]; if (!m) throw new Error('modelo ausente: ' + nome);
  const raiz = new THREE.Group(), j = {}, piv = {};
  if (m.os) { const os = []; for (const [n, pai, pv] of m.os) { const b = new THREE.Bone(), pp = pai ? piv[pai] : [0, 0, 0]; b.name = n; b.position.set(pv[0] - pp[0], pv[1] - pp[1], pv[2] - pp[2]); b.userData.p0 = b.position.clone(); piv[n] = pv; j[n] = b; (pai ? j[pai] : raiz).add(b); os.push(b); } const me = new THREE.SkinnedMesh(m.partes[0].geo, m.partes[0].tex ? matTex(m.partes[0].tex) : mat); me.castShadow = sombra; me.receiveShadow = true; me.frustumCulled = false; raiz.add(me); passeLeve(me, true); raiz.updateMatrixWorld(true); me.bind(new THREE.Skeleton(os), new THREE.Matrix4()); return { raiz, j, malha: me, piv }; }
  for (const p of m.partes) { const g = new THREE.Group(); j[p.nome] = g; piv[p.nome] = p.pivo; const pp = p.pai ? piv[p.pai] : [0, 0, 0]; g.position.set(p.pivo[0] - pp[0], p.pivo[1] - pp[1], p.pivo[2] - pp[2]); g.userData.p0 = g.position.clone(); (p.pai ? j[p.pai] : raiz).add(g); const me = new THREE.Mesh(p.geo, p.tex ? matTex(p.tex, p.folha) : mat); me.castShadow = sombra; me.receiveShadow = true; passeLeve(me); g.add(me); }
  return { raiz, j };
}
// sombra e reflexo desenham um nível de detalhe abaixo: a silhueta é a mesma e o custo cai pela metade
const _desce = g => { if (g.ixS) { g._ix = g.index; g.index = g.ixS; } }, _volta = g => { if (g._ix) { g.index = g._ix; g._ix = null; } };
const _sAnt = (r, o, c, sc, g) => _desce(g), _sDep = (r, o, c, sc, g) => _volta(g), _rAnt = (r, s, c, g) => { if (c === refl.cam) _desce(g); }, _rDep = (r, s, c, g) => _volta(g);
const _sPele = (r, o, c, sc, g) => { if (qi < 2 || !(G.close > 0 || G.cena || UI.aberta === 'fala')) _desce(g); }; // de perto, no Alto, a sombra do rosto continua inteira
function passeLeve(m, pele) { m.onBeforeShadow = pele ? _sPele : _sAnt; m.onAfterShadow = _sDep; m.onBeforeRender = _rAnt; m.onAfterRender = _rDep; return m; }
const geoDe = (nome, i = 0) => MOD[nome].partes[i].geo;
function pose(h, alvo, k) { // alvo: {junta:[x,y,z]}
  for (const n in h.j) { const o = h.j[n], a = alvo[n]; const r = o.rotation, x = a ? a[0] || 0 : 0, y = a ? a[1] || 0 : 0, z = a ? a[2] || 0 : 0; r.x += (x - r.x) * k; r.y += (y - r.y) * k; r.z += (z - r.z) * k; }
}

// texturas de folha (desenhadas aqui)
function texFolha(tipo) {
  if (tipo > 4) { // 5: uma folha de alga com borda ondulada; 6: a planta inteira, para ver de longe
    const W = 128, A = tipo === 5 ? 256 : 1024, c = document.createElement('canvas'); c.width = W; c.height = A; const x = c.getContext('2d'), r = rng(tipo * 17); x.lineJoin = x.lineCap = 'round';
    const folha = (px, py, a, l, w, t) => { const n = 18, E = [], D = [], f1 = r() * 6, f2 = r() * 6; for (let i = 0; i <= n; i++) { const u = i / n, k = w * Math.pow(Math.sin(Math.PI * Math.min(1, u * .93 + .055)), .62) * (.86 + .14 * Math.sin(u * 23 + f1)), q = w * Math.pow(Math.sin(Math.PI * Math.min(1, u * .93 + .055)), .62) * (.86 + .14 * Math.sin(u * 21 + f2)); E.push([u * l, -k]); D.unshift([u * l, q]); } x.save(); x.translate(px, py); x.rotate(a); const g = x.createLinearGradient(0, -w, 0, w); g.addColorStop(0, `rgb(${t},${t},${t})`); g.addColorStop(.46, `rgb(${t * .72 | 0},${t * .74 | 0},${t * .7 | 0})`); g.addColorStop(.5, `rgb(${t * .5 | 0},${t * .5 | 0},${t * .46 | 0})`); g.addColorStop(.54, `rgb(${t * .8 | 0},${t * .8 | 0},${t * .76 | 0})`); g.addColorStop(1, `rgb(${Math.min(255, t * 1.1) | 0},${Math.min(255, t * 1.1) | 0},${t})`); x.fillStyle = g; x.beginPath(); [...E, ...D].forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.fill(); if (w > 14) { x.strokeStyle = `rgba(20,24,16,.28)`; x.lineWidth = 1.6; for (let i = 1; i < 15; i++) for (const s of [-1, 1]) { const u = i / 15 * l; x.beginPath(); x.moveTo(u, 0); x.quadraticCurveTo(u + 7, s * w * .5, u + 15, s * w * .92); x.stroke(); } x.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 5; i++) { x.beginPath(); x.ellipse(l * (.35 + r() * .55), (r() < .5 ? -1 : 1) * w * (.5 + r() * .5), 3 + r() * 6, 2 + r() * 4, r() * 3, 0, TAU); x.fill(); } x.globalCompositeOperation = 'source-over'; } x.restore(); };
    if (tipo === 5) { folha(64, 250, -Math.PI / 2, 246, 52, 205); x.fillStyle = '#b9b78e'; x.beginPath(); x.ellipse(64, 238, 11, 15, 0, 0, TAU); x.fill(); }
    else for (let k = 0; k < 5; k++) { const h = A * [.97, .76, .88, .54, .66][k], x0 = 64 + (k - 2) * 5, f = r() * 6, X = t => x0 + (k - 2) * 7 * t + Math.sin(t * 5 + f) * 13 * t; x.strokeStyle = '#7c7c62'; x.lineWidth = 2.4; x.beginPath(); for (let i = 0; i <= 20; i++) x[i ? 'lineTo' : 'moveTo'](X(i / 20), A - h * i / 20); x.stroke(); const n = Math.round(h / 52); for (let i = 0; i < n; i++) { const t = .07 + .93 * (i + .5) / n, s = i % 2 ? 1 : -1; folha(X(t), A - h * t, (s > 0 ? 0 : Math.PI) - s * (.55 - r() * .8), (30 + 26 * Math.sin(Math.min(1, t * 1.15) * Math.PI)) * (.7 + r() * .5), 6.5 + r() * 3, 150 + r() * 95 | 0); } }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
  }
  const S = 128, c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d'), r = rng(tipo * 31 + 3);
  const folha = (px, py, a, l, w, t) => { x.save(); x.translate(px, py); x.rotate(a); const g = x.createLinearGradient(0, 0, l, 0); g.addColorStop(0, `rgb(${t - 50},${t - 50},${t - 50})`); g.addColorStop(1, `rgb(${t},${t},${t})`); x.fillStyle = g; x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(l * .45, -w, l, 0); x.quadraticCurveTo(l * .45, w, 0, 0); x.fill(); x.strokeStyle = `rgba(255,255,255,.25)`; x.beginPath(); x.moveTo(0, 0); x.lineTo(l * .9, 0); x.stroke(); x.restore(); };
  if (tipo === 0) for (let i = 0; i < 46; i++) { const a = r() * TAU, d = Math.sqrt(r()) * 44; folha(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, a + (r() - .5) * 2, 15 + r() * 10, 5 + r() * 4, 175 + r() * 80 | 0); }
  if (tipo === 1) for (let i = 0; i < 40; i++) { const a = r() * TAU, d = Math.sqrt(r()) * 46, t = 200 + r() * 55 | 0; for (let k = 0; k < 5; k++) { x.fillStyle = `rgb(${t},${t - 8},${t})`; x.beginPath(); x.ellipse(64 + Math.cos(a) * d + Math.cos(k * 1.257) * 4, 64 + Math.sin(a) * d + Math.sin(k * 1.257) * 4, 4.6, 3.6, k * 1.257, 0, TAU); x.fill(); } }
  if (tipo === 2) { for (let i = 0; i < 90; i++) { const a = r() * TAU, d = r() * 20; folha(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, a + (r() - .5) * .5, 26 + r() * 16, 2.2, 150 + r() * 100 | 0); } }
  if (tipo === 3) for (let k = 0; k < 7; k++) { const a = -Math.PI / 2 + (k - 3) * .38; for (let i = 0; i < 13; i++) { const d = 8 + i * 7.5; for (const l of [-1, 1]) folha(64 + Math.cos(a) * d, 122 + Math.sin(a) * d, a + l * 1.1, 17 - i * .8, 5.5, 150 + i * 7); } }
  if (tipo === 4) for (let i = 0; i < 9; i++) folha(64 + (i - 4) * 11, 140, -Math.PI / 2 + (r() - .5) * .16, 150 + r() * 20, 11 + r() * 6, 170 + r() * 80 | 0);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
