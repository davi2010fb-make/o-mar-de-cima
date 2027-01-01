// ===== Luz do fundo: o oceano é o céu =====
const T = { hora: 9.5, chuva: 0, alvo: 0, prox: 120, noite: 0, sub: 0, ch: 0, el: 1 };
const CEU = { uZen: { value: new C3() }, uHor: { value: new C3() }, uNoite: { value: 0 }, uSolC: { value: new C3() }, uSub: { value: 0 }, uRasgo: { value: 0 } };
// elevação: [fundo do mar, horizonte, brilho, sol, ambiente alto, ambiente baixo]
const CH = [
  [-.35, [.004, .03, .055], [.026, .05, .10], [.08, .06, .20], [.16, .36, .55], [.07, .20, .31], [.05, .045, .085]],
  [-.05, [.008, .05, .095], [.15, .09, .17], [.62, .2, .22], [.55, .34, .48], [.12, .24, .36], [.13, .07, .10]],
  [.10, [.010, .085, .13], [.40, .21, .19], [1.35, .55, .25], [2.7, 1.25, .62], [.13, .30, .39], [.20, .12, .10]],
  [.40, [.005, .088, .135], [.14, .23, .245], [.68, .54, .33], [2.15, 1.70, 1.12], [.095, .28, .36], [.10, .115, .115]],
  [1, [.004, .082, .135], [.070, .195, .235], [.36, .42, .32], [1.95, 1.76, 1.36], [.085, .28, .37], [.085, .115, .115]],
];
// ondas do oceano de cima, iguais no teto, nos feixes, no chão e na água: cristas agudas que andam e penduram peso sobre o mundo
const MARG = `
#define ONDA(D,K,W,A) {float fo=dot(qo,D)*K-t*W,eo=exp(1.7*(sin(fo)-1.));h+=A*eo;vec2 vo=D*(K*A*1.7*cos(fo)*eo);g+=vo;qo-=vo*3.;}
float marH(vec2 p,float t,out vec2 g){vec2 qo=p;float h=0.;g=vec2(0.);ONDA(vec2(.94,.342),.037,.60,9.)ONDA(vec2(.643,.766),.0654,.80,5.)ONDA(vec2(.993,-.12),.11,1.04,2.7)return h;}
vec2 marP(vec2 p,sampler2D n){return p+(texture2D(n,p*.0011).rg-.5)*64.;}
// luz do sol que atravessa o mar e chega a um ponto do mundo: segue as cristas e as falhas do oceano
float marLuz(vec3 w,vec3 S,float t,sampler2D n){vec2 p=w.xz+S.xz/S.y*max(0.,125.-w.y),g;float h=marH(marP(p,n),t,g),m=texture2D(n,p*.0021+t*.0004).r;return smoothstep(.38,.66,m+(h-6.)*.024);}`;
const cz = [0, 1, 2, 3, 4, 5].map(() => new C3()), cinza = new C3(), dirSol = new V3();
const domo = new THREE.Mesh(new THREE.SphereGeometry(3600, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { ...U, ...CEU }, vertexShader: 'varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
  fragmentShader: `uniform vec3 uZen,uHor,uFogS,uFogC,uSun,uAlto,uSolC;uniform float uSub,uTime,uNoite;uniform sampler2D uNoise;varying vec3 vD;void main(){vec3 d=normalize(vD);float mu=max(dot(d,uSun),0.);vec3 c=mix(uFogC,uFogS,pow(mu,5.)*.8);c=mix(c,uAlto,smoothstep(.02,.45,d.y));c+=uFogS*exp(-abs(d.y-.02)*26.)*(.08+.5*pow(mu,3.));
  float n=textureLod(uNoise,vec2(atan(d.x,d.z)*.7958,d.y*3.)+uTime*.001,1.).r;c*=mix(1.,.72+.5*n,smoothstep(.12,.0,abs(d.y)));
  if(uSub>.01){float y=d.y;vec3 s=mix(uZen*.55,uZen*.16,smoothstep(.0,-.7,y));s=mix(s,uZen*1.9+uSolC*vec3(.004,.02,.022),smoothstep(-.12,.95,y));
    vec3 e1=normalize(cross(uSun,vec3(.0,.0,1.))),e2=cross(uSun,e1);float an=atan(dot(d,e1),dot(d,e2)),r1=textureLod(uNoise,vec2(an*.955,uTime*.006),1.).r,r2=textureLod(uNoise,vec2(an*2.546+.3,.5-uTime*.009),1.).r;float ra=smoothstep(.42,.78,r1*.55+r2*.5);
    s+=uSolC*vec3(.55,1.,.95)*(1.-uNoite*.6)*(ra*.066*smoothstep(-.35,.75,mu)*smoothstep(-.35,.35,y)+.10*pow(mu,8.)+.35*pow(mu,60.));
    vec2 lo=vec2(atan(d.x,d.z)*1.273,y*2.2);s*=.86+.28*textureLod(uNoise,lo*.75+uTime*.002,1.).r;c=mix(c,s,uSub);}
  gl_FragColor=vec4(c,1.);}` })); domo.frustumCulled = false; domo.renderOrder = .9; /* depois dos sólidos: o céu só pinta onde sobrou */ scene.add(domo);
let envs = [];
async function criaEnv() {
  // céu HDR próprio: a superfície do oceano vista de baixo, com cáusticas muito mais claras que o branco
  let pm = new THREE.PMREMGenerator(renderer); const poeT = pm => { const s = pm._setSize; pm._setSize = n => s.call(pm, qi > 1 ? n : n / 2); return pm; }; /* reflexo do ambiente: metade do tamanho no celular */ poeT(pm); const f = (z, h, g, s, si, br, fz = 1) => { const e = new THREE.Scene(), m = new THREE.Mesh(new THREE.SphereGeometry(20, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { uNoise: U.uNoise }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;uniform sampler2D uNoise;float rede(vec2 p){return pow(max(0.,1.-abs(texture2D(uNoise,p).r-texture2D(uNoise,p*1.13+.37).r)*8.),3.);}void main(){vec3 n=normalize(d),S=normalize(vec3(.5,${si},.3));vec3 c;if(n.y>0.){c=mix(vec3(${h}),vec3(${z}),pow(n.y,.5));vec2 p=n.xz/(n.y+.09)*.12;float k=smoothstep(.0,.3,n.y);c+=vec3(${s})*${br}*(rede(p)*.5+rede(p*3.1)*.3)*k*(.25+2.5*pow(max(dot(n,S),0.),3.));c*=.75+.5*texture2D(uNoise,p*.4).r;}else{c=mix(vec3(${h})*.7,vec3(${g}),min(1.,-n.y*3.));c*=.8+.4*texture2D(uNoise,n.xz*.5).g;}float m=max(dot(n,S),0.);c+=vec3(${s})*(pow(m,40.)+3.5*pow(m,420.));gl_FragColor=vec4(c*${fz.toFixed(2)},1.);}` })); e.add(m); const r = pm.fromScene(e, 0, .1, 100); soltaZ(r); m.geometry.dispose(); m.material.dispose(); return r.texture; };
  let claro = null; envs = { get 0() { if (!claro) { pm = poeT(new THREE.PMREMGenerator(renderer)); claro = f('.05,.55,.62', '.5,.62,.56', '.28,.22,.16', '6.,5.6,4.4', '.9', '.16'); pm.dispose(); } return claro; } /* só o inventário usa: nasce na primeira vez */, 2: f('.02,.09,.14', '.07,.05,.12', '.04,.02,.05', '.4,.9,1.1', '.9', '.3') }; await cedeVez(); envs.mundo = [f('.03,.40,.50', '.26,.46,.46', '.14,.14,.11', '6.,5.2,3.6', '.9', '.13', .30), (await cedeVez(), f)('.03,.21,.30', '.58,.29,.23', '.13,.08,.07', '4.5,2.,1.', '.3', '.18', .6), envs[2]]; pm.dispose();
}
// vila: verde-água limpo; recife: rosa apagado; cemitério de navios: cinza doente; costelas: osso azulado
const REG_CLIMA = [[1, 1, 1, 1, 1, 1], [1.45, .86, .98, 1.5, .92, 1.05], [.80, .82, .72, 1.1, .82, .70], [1.12, 1.02, 1.16, 1.2, 1.0, 1.1]];
function atualizaCeu(dt) {
  if (!G.horaFixa) T.hora = (T.hora + dt / 55) % 24; else T.hora += clamp(G.horaFixa - T.hora, -dt * 1.4, dt * 1.4); T.prox -= dt; if (T.prox < 0) { T.alvo = T.alvo ? 0 : Math.random() < .5 ? 1 : 0; T.prox = T.alvo ? rand(45, 80) : rand(90, 200); } T.chuva = damp(T.chuva, T.alvo, .2, dt); T.ch = ss(.5, .85, T.chuva);
  const a = (T.hora - 6) / 12 * Math.PI, el = Math.sin(a); T.el = el; dirSol.set(Math.cos(a) * .8, Math.max(.30, Math.abs(el) * .74), .40).normalize(); let i = 0; while (i < CH.length - 2 && el > CH[i + 1][0]) i++; const A = CH[i], B = CH[i + 1], t = ss(A[0], B[0], el); for (let k = 0; k < 6; k++) cz[k].setRGB(lerp(A[k + 1][0], B[k + 1][0], t), lerp(A[k + 1][1], B[k + 1][1], t), lerp(A[k + 1][2], B[k + 1][2], t)); T.noite = ss(.02, -.16, el); { const m = T.hora < 12 ? ss(.45, .16, el) * ss(-.2, .02, el) : 0; if (m > 0) { cz[1].lerp(cinza.setRGB(.27, .25, .35), m * .8); cz[2].lerp(cinza.setRGB(.95, .62, .52), m * .8); cz[3].lerp(cinza.setRGB(2.0, 1.32, 1.12), m * .8); cz[4].lerp(cinza.setRGB(.17, .30, .44), m * .7); } T.alva = m; } if (T.ch > .01) { for (const k of [0, 1, 3]) cz[k].multiplyScalar(1 - T.ch * .38); }
  T.sub = damp(T.sub, camera.position.y > nivMar() ? 1 : 0, 14, dt); uTeto.uPerto.value = damp(uTeto.uPerto.value, P.est === 'mar' || Math.abs(P.pos.y - nivMar()) < 14 ? 1 : 0, 3, dt); const s = T.sub, b = biomaEm(P.pos.x, P.pos.z); T.mist = damp(T.mist ?? 1, b === 2 ? 2.3 : b === 1 ? 1.5 : b === 3 ? .85 : 1.1, .4, dt); CEU.uSub.value = s; CEU.uZen.value.copy(cz[0]); CEU.uHor.value.copy(cz[1]); CEU.uSolC.value.copy(cz[3]); CEU.uNoite.value = T.noite; U.uAlto.value.copy(cz[0]).multiplyScalar(1.05); { const r = REG_CLIMA[b] || REG_CLIMA[0], k = T.reg ? 1 - Math.exp(-.7 * dt) : 1; T.reg ||= r.slice(); for (let i = 0; i < 6; i++) T.reg[i] += (r[i] - T.reg[i]) * k; const R = T.reg; U.uFogC.value.setRGB(cz[1].r * R[0], cz[1].g * R[1], cz[1].b * R[2]).multiplyScalar(.85); U.uAlto.value.r *= R[3]; U.uAlto.value.g *= R[4]; U.uAlto.value.b *= R[5]; } U.uFogS.value.copy(cz[2]);
  if (s > .01) { U.uFogC.value.lerp(cinza.copy(cz[0]).multiplyScalar(.75), s); U.uFogS.value.lerp(cinza.copy(cz[0]).multiplyScalar(2.4), s); }
  U.uFogD.value = lerp(.0021 * T.mist * (1 + T.ch * .8), .0085, s) * GX.neb; U.uCloud.value = lerp(qi > 1 ? .10 : .24 - T.noite * .12, .8, s); U.uWind.value = .9 + T.ch * 1.3 + .3 * Math.sin(U.uTime.value * .2); U.uWet.value = damp(U.uWet.value, T.ch, .2, dt); U.uSun.value.copy(dirSol); T.D = dirSol; luaSol.color.copy(cz[3]); luaSol.intensity = 1.2; hemi.color.copy(cz[4]); hemi.groundColor.copy(cz[5]); hemi.intensity = 1.5 + s * .85 + T.noite * .30; U.uRim.value.copy(cz[4]).multiplyScalar(.9); scene.environment = envs.mundo[T.noite > .6 ? 2 : el < .28 ? 1 : 0]; passoTeto(dt);
}
const _sx = new V3(), _sy = new V3(), _sa = new V3(), CIMA = new V3(0, 1, 0);
function posSombra(a0) { /* alinha a sombra aos seus próprios pixels: sem tremedeira */ const tx = 2 * q.raioS / q.sombra, alvo = _sa; _sx.crossVectors(T.D, CIMA).normalize(); _sy.crossVectors(_sx, T.D).normalize(); alvo.set(0, 0, 0).addScaledVector(_sx, Math.round(a0.dot(_sx) / tx) * tx).addScaledVector(_sy, Math.round(a0.dot(_sy) / tx) * tx).addScaledVector(T.D, a0.dot(T.D)); luaSol.position.copy(alvo).addScaledVector(T.D, 130); luaSol.target.position.copy(alvo); luaSol.target.updateMatrixWorld(); luaSol.updateMatrixWorld(); luaSol.shadow.bias = DENTRO ? -.0006 : -.00022; luaSol.shadow.normalBias = DENTRO ? .05 : .035; }

// ----- chuva que cai para cima -----
const chuva = (() => {
  const n = 1400, a = new Float32Array(n * 6), b = new Float32Array(n * 2), r = rng(4); for (let i = 0; i < n; i++) { const x = r(), y = r(), z = r(); a.set([x, y, z, x, y, z], i * 6); b[i * 2 + 1] = 1; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); g.setAttribute('aF', new THREE.BufferAttribute(b, 1));
  const u = { ...U, uI: { value: 0 }, uN: { value: 0 } }, m = new THREE.LineSegments(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: u, vertexShader: `attribute float aF;uniform float uTime,uN,uI;varying float vA;void main(){vec3 L=vec3(34.,22.,34.);float v=mix(26.,2.2,uN);vec3 p=position*L;p.y+=uTime*v*.55;p.x+=uTime*1.5+sin(uTime+position.z*40.)*uN;p=mod(p-cameraPosition+L*.5,L)-L*.5+cameraPosition;p+=aF*mix(vec3(-.09,.62,0.),vec3(.05,.05,0.),uN);vA=step(fract(position.x*91.7),uI)*mix(.32,.9,uN);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`, fragmentShader: 'uniform vec3 uFogC;varying float vA;void main(){if(vA<.01)discard;gl_FragColor=vec4(uFogC*1.5+.12,vA);}' })); m.frustumCulled = false; m.userData.u = u; m.visible = false; scene.add(m); return m;
})();

// ===== Água com reflexo planar =====
const refl = { rt: null, cam: new THREE.PerspectiveCamera(), m: new THREE.Matrix4(), on: false };
const uAgua = { ...U, ...CEU, uRef: { value: null }, uRM: { value: refl.m }, uRO: { value: 0 } };
const agua = new THREE.Mesh(new THREE.CircleGeometry(3400, 48).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({
  transparent: true, uniforms: uAgua, vertexShader: 'varying vec3 vW;varying vec4 vR;uniform mat4 uRM;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vR=uRM*w;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader: `uniform float uTime,uFogD,uCloud,uWind,uWet,uRO,uNoite;uniform vec3 uSun,uFogC,uFogS,uZen,uHor,uSolC,uAlto;uniform sampler2D uNoise,uNrm,uRef,uCena,uProfT;uniform vec2 uTela;uniform float uRefr;varying vec3 vW;varying vec4 vR;${MARG}float lin(float z){return 1260./(4200.15-(z*2.-1.)*4199.85);}
  void main(){vec3 V=normalize(cameraPosition-vW);float dist=length(cameraPosition-vW);vec2 muv=((vW.xz+600.)/1.25+.5)/961.;float dentro=step(abs(muv.x-.5),.499)*step(abs(muv.y-.5),.499);
  float prof=mix(-1.,2.-(texture2D(uNrm,muv).a*12.-6.),dentro);if(prof<=0.01||prof>3.4)discard;prof*=.6;
  vec4 a=texture2D(uNoise,vW.xz*.045+uTime*vec2(.012,.008)),b=texture2D(uNoise,vW.xz*.11-uTime*vec2(.014,.02)),c=texture2D(uNoise,vW.xz*.012+uTime*.003);
  float at=1./(1.+dist*.012);vec2 n2=((a.ba-.5)*.8+(b.ba-.5)*.7+(c.ba-.5)*.5)*.07*mix(.35,1.,at);vec3 N=normalize(vec3(n2.x,1.,n2.y));
  float F=.16+.84*pow(1.-max(dot(N,V),0.),3.2);vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 sky=mix(uHor*.85,uZen*.9,smoothstep(0.,.5,R.y));if(uRO<.5){vec2 gm;float hm=marH(marP(vW.xz+R.xz/max(R.y,.08)*123.,uNoise),uTime,gm);sky=mix(sky,uZen*2.1+uSolC*.03,smoothstep(6.,13.,hm)*smoothstep(.05,.35,R.y)*(1.-uNoite*.6));}
  if(uRO>.5){vec2 ru=vR.xy/vR.w+n2*.09*vec2(1.,.6);sky=texture2D(uRef,clamp(ru,.002,.998)).rgb;}
  float lz=dot(uSolC,vec3(.33))*.24+.02;vec3 raso=vec3(.30,.44,.42)*lz,fundo=vec3(.006,.07,.12)*(lz+.12);float t=1.-exp(-prof*.42);vec3 col=mix(raso,fundo,t);
  col+=uSolC*pow(max(dot(R,uSun),0.),200.)*.5*(1.-F*.3);
  if(uRefr>.5){vec2 s=gl_FragCoord.xy*uTela;float zw=lin(gl_FragCoord.z),z0=lin(texture2D(uProfT,s).r);vec2 of=n2*1.7*min(1.,(z0-zw)*1.6)/(1.+zw*.03);float z1=lin(texture2D(uProfT,s+of).r);if(z1<zw){of=vec2(0.);z1=z0;}
    float th=max(0.,z1-zw);vec3 rf=vec3(texture2D(uCena,s+of*.9).r,texture2D(uCena,s+of).g,texture2D(uCena,s+of*1.12).b);vec3 ab=exp(-th*vec3(.62,.2,.15));
    col=rf*ab+mix(raso,fundo,.55)*1.35*(1.-ab)+uSolC*pow(max(dot(R,uSun),0.),200.)*.5;float es2=smoothstep(.34,.0,th+(a.g-.5)*.35)*smoothstep(.35,.62,b.g+.25*sin(th*26.-uTime*2.2));col=mix(col,vec3(.8)*(lz*1.6+.05),es2*.55);}
  col=mix(col,sky,F);float al=uRefr>.5?1.:clamp(1.-exp(-prof*1.15)+F,0.,1.);
  float es=0.*sin(prof*7.-uTime*1.4+a.r*9.)*.5+.5;float esp=smoothstep(.05,.0,prof)*.25*(1.-uRefr);float cr=smoothstep(.72,.8,b.r+a.g*.25)*0.;
  col=mix(col,vec3(.8)*(lz*1.6+.05),clamp(esp+cr,0.,.9));al=max(al,esp);gl_FragColor=vec4(col,al);
  ${FOG} }` }));
agua.frustumCulled = false; agua.renderOrder = 2; scene.add(agua);
// há água à vista? Procura no leque da câmera e confere se nenhum morro tapa: sem isso o mundo inteiro era desenhado duas vezes à toa
const _dA = [3, 8, 14, 22, 32, 45, 60, 80, 105, 135]; function temAgua() {
  const c = camera.position, cx = c.x, cy = c.y, cz = c.z; if (cy > 70) return false; const f = camera.getWorldDirection(_sx), a0 = Math.atan2(f.x, f.z), ab = Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect) / 4;
  for (let k = -4; k <= 4; k++) { const sx = Math.sin(a0 + k * ab), sz = Math.cos(a0 + k * ab); for (const d of _dA) { if (H(cx + sx * d, cz + sz * d) > 1.95) continue; let livre = true; for (let t = 2; t < d - 1 && livre; t += 2.5) if (H(cx + sx * t, cz + sz * t) > cy + (2 - cy) * t / d + .4) livre = false; if (livre) return true; } } return false; }
let fRef = 0;
function renderReflexo() {
  uAgua.uRO.value = 0; if (!q.refl || !(fRef++ % 20 ? refl.on : (refl.on = temAgua()))) return; const w = Math.round(tamW * q.refl), h = Math.round(tamH * q.refl);
  if (!refl.rt || refl.rt.width !== w || refl.rt.height !== h) { refl.rt?.dispose(); refl.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType }); }
  const c = refl.cam, p = camera.position, f = camera.getWorldDirection(new V3()); c.position.set(p.x, 4 - p.y, p.z); c.up.set(0, 1, 0).applyQuaternion(camera.quaternion); c.up.y *= -1; c.up.multiplyScalar(-1); c.lookAt(p.x + f.x, 4 - (p.y + f.y), p.z + f.z); c.updateMatrixWorld(); c.layers.enable(1); U.uRefr.value = 0; c.projectionMatrix.copy(camera.projectionMatrix); c.projectionMatrixInverse.copy(camera.projectionMatrixInverse);
  refl.m.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
  const pl = new THREE.Plane(new V3(0, 1, 0), -1.95).applyMatrix4(c.matrixWorldInverse), v = new THREE.Vector4(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant), e = c.projectionMatrix.elements, qv = new THREE.Vector4((Math.sign(v.x) + e[8]) / e[0], (Math.sign(v.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); v.multiplyScalar(2 / v.dot(qv)); e[2] = v.x; e[6] = v.y; e[10] = v.z + 1; e[14] = v.w;
  agua.visible = false; if (capim) capim.visible = false; for (const m of barbas) m.layers.set(2); atualizaTerreno(c); renderer.setRenderTarget(refl.rt); renderer.shadowMap.autoUpdate = false; renderer.render(scene, c); renderer.setRenderTarget(null); renderer.shadowMap.autoUpdate = true; agua.visible = true; if (capim) capim.visible = true; for (const m of barbas) m.layers.set(0); uAgua.uRef.value = refl.rt.texture; uAgua.uRO.value = 1;
}

// ===== O Mar de Cima, visto de baixo e de cima =====
// De baixo: ondas de verdade (a malha desce e sobe), luz refratada pelas cristas, abismo por trás, cardumes e vultos.
// De cima, nadando: a mesma pele vista de dentro, com a janela por onde se vê a terra seca.
const uTeto = { ...U, ...CEU, uPerto: { value: 0 }, uMas: { value: [0, 1].map(() => new THREE.Vector4()) }, uCar: { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, uCor: { value: [0, 1, 2].map(() => new THREE.Vector2(1e5, 1e5)) } };
const geoTeto = (nr, na, lin) => { // anéis de fora para dentro: a onda perto cobre a de longe
  const p = [], ix = []; for (let i = nr; i >= 0; i--) { const r = i <= lin ? 420 * i / lin : 420 * Math.pow(2600 / 420, (i - lin) / (nr - lin)); for (let j = 0; j <= na; j++) { const a = (j + (i & 1) * .5) / na * TAU; p.push(Math.cos(a) * r, 0, Math.sin(a) * r); } }
  const m = na + 1; for (let i = 0; i < nr; i++) for (let j = 0; j < na; j++) { const a = i * m + j; ix.push(a, a + 1, a + m, a + m, a + 1, a + m + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); return g;
};
const gTeto = [geoTeto(26, 56, 18), geoTeto(50, 104, 38)];
const teto = new THREE.Mesh(gTeto[qi > 1 ? 1 : 0], new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: uTeto,
  vertexShader: `uniform float uTime,uPerto;uniform sampler2D uNoise;varying vec3 vW;${MARG}
  void main(){vec4 w=modelMatrix*vec4(position,1.);vec2 g;float h=marH(marP(w.xz,uNoise),uTime,g),d=length(w.xz-cameraPosition.xz);w.y-=(h-6.)*mix(.05,1.15,smoothstep(3.,50.,abs(cameraPosition.y-w.y)))*mix(1.,smoothstep(26.,120.,d),uPerto)*(1.-smoothstep(700.,1500.,d));vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader: `uniform float uTime,uFogD,uNoite,uSub,uRasgo;uniform vec3 uSun,uFogC,uFogS,uAlto,uZen,uHor,uSolC;uniform sampler2D uNoise,uCena,uProfT;uniform vec2 uTela;uniform float uRefr;uniform vec4 uMas[2],uCar[4];uniform vec2 uCor[3];varying vec3 vW;
  ${MARG}
  float rede(vec2 p,float t){float a=texture2D(uNoise,p+t*vec2(.013,.009)).r,b=texture2D(uNoise,p*1.13+.37-t*vec2(.011,.015)).r;return pow(max(0.,1.-abs(a-b)*8.),3.);}
  vec2 gira(vec2 p,float a){float c=cos(a),s=sin(a);return vec2(c*p.x+s*p.y,-s*p.x+c*p.y);}
  // vulto de bicho enorme nadando lá dentro
  float vulto(vec2 p,vec4 m){p=gira(p-m.xy,m.z)/m.w;if(abs(p.x)>1.5||abs(p.y)>.8)return 0.;p.y+=sin(uTime*.5+p.x*2.)*.05*(1.-p.x);float x=clamp(p.x,-1.,1.),w=.24*sqrt(max(0.,1.-x*x))*(1.+.35*x);float b=smoothstep(.07,-.05,abs(p.y)-w);
    float fl=length((vec2(p.x-.28,abs(p.y)-.34)-vec2(-.10,.02))*vec2(1.7,1.3)+vec2(abs(p.y)-.34,0.)*.7);b=max(b,smoothstep(.26,.12,fl));float c=length(vec2((p.x+1.12+abs(p.y)*.55)*2.6,abs(p.y)-.16));return max(b,smoothstep(.25,.14,c));}
  // cardume: grade torta de peixinhos, todos virados para onde o grupo nada
  float cardume(vec2 p,vec4 c,float px){p=gira(p-c.xy,c.z);float R=c.w;vec2 e=p/vec2(R,R*.42);float r=dot(e,e);if(r>1.25)return 0.;p.y+=sin(p.x*.09+uTime*.8)*2.6;vec2 cl=vec2(5.6,2.7),f=p/cl;f.x+=mod(floor(f.y),2.)*.5;vec2 id=floor(f);f=(fract(f)-.5)*cl;
    float h1=fract(sin(dot(id,vec2(12.9898,78.233)))*43758.5),h2=fract(h1*57.31);if(h1<.22+.78*smoothstep(.45,1.2,r))return 0.;f+=vec2(h2-.5,h1-.6)*vec2(1.8,.9);f.x+=sin(uTime*(1.+h2)+h1*20.)*.5;f.y+=sin(uTime*7.+h2*20.-f.x*1.6)*.12*(1.-f.x);
    float x=f.x/(1.35+.6*h2),b=abs(f.y)-.42*max(0.,(1.-x*x))*step(-1.,x)*step(x,1.),q=max(abs(f.y)-(-x-.75)*.9,max(-x-1.35,x+.75));return smoothstep(px,-px,min(b+step(1.,abs(x)),q));}
  void main(){vec3 rd=vW-cameraPosition;float d=length(rd);rd/=d;float t=uTime,cima=step(vW.y,cameraPosition.y),lz=.33*(uSolC.r+uSolC.g+uSolC.b),dia=1.-uNoite;vec2 p=vW.xz,g;
  float h=marH(marP(p,uNoise),t,g);
  #if QB>0
  {vec2 qo=p+g*6.;float A=exp(-d*.0032);ONDA(vec2(.31,.951),.21,1.42,1.5*A)
  #if QB>1
  ONDA(vec2(.80,-.60),.37,1.9,.75*A)
  #endif
  }
  #endif
  vec4 n1=texture2D(uNoise,p*.021+t*vec2(.006,.004)),n2=texture2D(uNoise,p*.063-t*vec2(.008,.011));vec2 mi=(n1.ba-.5)*.9+(n2.ba-.5)*.8*exp(-d*.006);
  float cr=smoothstep(8.5,15.,h);vec3 c;float al;
  float f=1.-exp(-pow(d*uFogD*mix(.50,1.,uSub),1.25));vec3 fc=mix(uFogC,uFogS,pow(max(dot(normalize(vec3(rd.x,rd.y*.2,rd.z)),normalize(vec3(uSun.x,.1,uSun.z))),0.),5.)*.75);
  if(cima<.5){
    // olhando do chão seco para dentro da água
    vec2 gg=g*1.75+mi*.27;vec3 N=-normalize(vec3(gg.x,1.,gg.y));float cs=max(dot(-rd,N),.02);vec3 rr=refract(rd,N,.752);
    float sol=max(dot(rr,normalize(refract(uSun,vec3(0.,-1.,0.),.752))),0.),passa=smoothstep(.34,.66,texture2D(uNoise,p*.0021+t*.0004).r+(h-6.)*.024);
    float raso=0.;for(int i=0;i<3;i++)raso+=exp(-length(p-uCor[i])*.017);raso=min(raso,1.);
    float fundo=texture2D(uNoise,p*.0016-t*.0006).r;
    vec2 fd=p+rr.xz/max(rr.y,.3)*34.;                       // o que nada mais acima, visto através da pele
    float ve=smoothstep(-.30,.40,dot(gg,normalize(uSun.xz)));  // face da onda virada para o sol
    vec3 abis=uZen*vec3(.30,.34,.42),meio=uZen*vec3(1.1,1.35,1.3),claro=uZen*vec3(2.6,2.9,2.5)+uSolC*vec3(.018,.050,.048);
    float vale=smoothstep(7.,1.5,h);float luz=.13+.50*ve+.50*cr*(.35+.65*ve)+.18*passa+.36*raso+(fundo-.5)*.34-.24*vale;
    c=mix(abis,meio,smoothstep(.02,.52,luz));c=mix(c,claro,smoothstep(.52,1.10,luz)*(.35+.65*dia));
    
    #if QB>0
    {float ca=rede(fd*.012,t*.7)*.8;
    #if QB>1
    ca+=rede(fd*.034+4.,t)*.45*exp(-d*.004);
    #endif
    c+=claro*ca*(.03+.42*passa*(.3+ve)+.4*raso)*(1.-uNoite*.35);}
    #endif
    // janela do sol: o disco se parte e volta a juntar conforme a onda passa
    c+=uSolC*vec3(.95,1.,.86)*dia*(pow(sol,6.)*vec3(.012,.045,.045)+pow(sol,30.)*vec3(.06,.11,.10)+pow(sol,170.)*.55+pow(sol,900.)*2.8);
    float bi=0.;for(int i=0;i<(QB>0?2:1);i++)bi=max(bi,vulto(fd+rr.xz*18.,uMas[i]));c*=1.-bi*.68;
    float px=.0011*d/max(rd.y,.25),pe=0.;for(int i=0;i<(QB>1?4:QB+2);i++){pe=max(pe,cardume(p+rr.xz*9.,uCar[i],px));}c=mix(c,abis*.35+uSolC*.06*dia*step(.55,n2.r),pe*.88);
    if(uNoite>.01){float pl=smoothstep(.46,.72,texture2D(uNoise,p*.0048+t*.0012).r),fi=1.-abs(n1.g-texture2D(uNoise,p*.0235-t*.003).g)*7.;c+=uNoite*vec3(.03,.50,.56)*((pl*.75+cr*.45)*pow(max(fi,0.),4.)*.55+cr*n2.g*.20+pl*.05)*(.35+.9*ve);}
    // espuma pendurada nas cristas e bolhas que sobem para ela
    vec2 ep=gira(marP(p,uNoise)+g*5.,.35);float es=texture2D(uNoise,ep*vec2(.045,.016)+vec2(-t*.02,0.)).g,e2=texture2D(uNoise,ep*vec2(.16,.075)).g;float re=1.-abs(e2-texture2D(uNoise,ep*vec2(.10,.06)+.4).r)*5.;float esp=smoothstep(.42,.80,cr*.85+(es-.5)*1.3+re*.28-.22)*cr*(.35+.65*clamp(re,0.,1.));
    c=mix(c,(uSolC*vec3(.15,.18,.17)+uHor*.55+uZen*.8)*(.55+.6*e2),esp*.62*exp(-d*.0016));
    // de raspão a pele vira espelho escuro do mundo de baixo
    float F=.03+.97*pow(1.-cs,4.);c=mix(c,mix(uHor*.42,uHor*.95+uFogS*.10,smoothstep(.25,.02,rd.y)),min(F,.8)*.75);
    fc=mix(fc,uAlto,smoothstep(.02,.45,rd.y)*(1.-uSub));c=mix(c,fc,f);al=mix(.93,1.,f);
  }else{
    // olhando de dentro do mar para baixo, para a terra seca
    vec2 gg=g*.30+mi*1.1;vec3 N=normalize(vec3(gg.x,1.,gg.y));float cs=max(dot(-rd,N),0.);float jan=smoothstep(.16,.46,cs);vec3 R=reflect(rd,N);float mu=max(dot(R,uSun),0.);
    float ca=rede(p*.05+mi*.5,t)*.7+rede(p*.017+mi*.3,t*.6)*.6;
    c=mix(uZen*.42,uZen*2.0,smoothstep(.0,.75,R.y))+uSolC*vec3(.6,1.,.92)*dia*(.05*pow(mu,3.)+.35*pow(mu,24.)+2.2*pow(mu,300.))+(uZen*1.6+uSolC*vec3(.05,.09,.085))*ca*exp(-d*.010)*(.35+.65*dia);
    c+=uNoite*vec3(.03,.42,.46)*pow(n1.g,5.)*3.;c=mix(c,(uSolC*.20+uZen*1.6)*(.6+.6*n2.g),smoothstep(.55,.85,cr*.75+n2.g*.5)*.30*exp(-d*.012));
    al=mix(.96,.20,jan)+ca*.22*exp(-d*.02);al=clamp(al,0.,1.);c=mix(c,fc,f);al=mix(al,1.,f);
  }
  if(uRefr>.5){vec2 s=gl_FragCoord.xy*uTela;if(cima<.5){float zs=1260./(4200.15-(texture2D(uProfT,s).r*2.-1.)*4199.85);al=mix(al,.30,step(zs,2500.)*exp(-max(0.,zs-gl_FragCoord.z/gl_FragCoord.w)*.012)*(1.-f));}vec2 of=(g*.012+mi*.05)*exp(-d*.004);vec3 rf=vec3(texture2D(uCena,s+of*.8).r,texture2D(uCena,s+of).g,texture2D(uCena,s+of*1.25).b);if(cima>.5)rf=rf*vec3(.50,.86,.88)+uZen*.16;c=mix(rf,c,al);al=1.;}
  gl_FragColor=vec4(c,al);}` })); teto.material.onBeforeCompile = s => { s.fragmentShader = `#define QB ${Math.min(qi, 2)}\n` + s.fragmentShader; }; teto.material.customProgramCacheKey = () => 'teto' + Math.min(qi, 2); teto.position.y = MAR; teto.frustumCulled = false; teto.renderOrder = 1; scene.add(teto);
const _cc = { x: 0, z: 0, on: 0, col: 0 };
function passoTeto(dt) {
  const g = gTeto[qi > 1 ? 1 : 0]; if (teto.geometry !== g) teto.geometry = g; const t = U.uTime.value, x = camera.position.x, z = camera.position.z, C = uTeto.uCar.value, M = uTeto.uMas.value;
  if (_cc.col-- <= 0) { _cc.col = 120; scene.traverse(o => { if (o.material === mCol) o.layers.set(1); }); } // correntes de água desenham por cima do teto, e não atrás dele
  if (!_cc.on || hyp(_cc.x - x, _cc.z - z) > 260) { _cc.x = x; _cc.z = z; _cc.on = 1; } _cc.x = damp(_cc.x, x, .05, dt); _cc.z = damp(_cc.z, z, .05, dt);
  // cardumes dão voltas largas no céu de quem olha; o vulto cruza devagar
  [[58, .055, .4, 30], [150, -.036, 2.4, 46], [205, .027, 4.1, 58], [175, -.030, 5.6, 50]].forEach(([r, w, f, R], i) => { const a = f + t * w, k = 1 + .16 * Math.sin(t * .05 + i * 2), s = Math.sign(w); C[i].set(_cc.x + Math.sin(a) * r * k, _cc.z + Math.cos(a) * r * k, Math.atan2(-Math.sin(a) * s, Math.cos(a) * s), R); });
  [[210, .014, 3.4, 62], [330, -.009, 1.2, 105]].forEach(([r, w, f, R], i) => { const a = f + t * w, s = Math.sign(w); M[i].set(_cc.x + Math.sin(a) * r, _cc.z + Math.cos(a) * r, Math.atan2(-Math.sin(a) * s, Math.cos(a) * s), R); });
  const L = uTeto.uCor.value; CORRENTES.map(c => [hyp(c.x - x, c.z - z), c]).sort((a, b) => a[0] - b[0]).slice(0, 3).forEach(([, c], i) => L[i].set(c.x, c.z));
}
// feixes de luz que descem da superfície, acesos quando a crista passa por cima deles
const feixes = (() => { const n = 26, g = new THREE.CylinderGeometry(2.4, 7.5, 118, 12, 1, true).translate(0, -59, 0), m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { ...U, ...CEU }, vertexShader: `varying vec2 u;varying float vF,vS,vL,vD;uniform float uTime;uniform vec3 uSun;uniform sampler2D uNoise;${MARG}void main(){u=uv;vec4 w=instanceMatrix*vec4(position,1.);vec3 o=instanceMatrix[3].xyz;vS=o.x+o.z;vL=marLuz(o,uSun,uTime,uNoise);vec4 v=viewMatrix*w;vD=-v.z;vec3 n=normalize(normalMatrix*mat3(instanceMatrix)*normal);vF=abs(dot(n,normalize(-v.xyz)));gl_Position=projectionMatrix*v;}`, fragmentShader: 'varying vec2 u;varying float vF,vS,vL,vD;uniform vec3 uSolC;uniform sampler2D uNoise;uniform float uTime,uNoite,uSub;void main(){float r=texture2D(uNoise,vec2(u.x*1.+vS*.013,u.y*.05+uTime*.012)).r;float a=pow(vF,1.8)*pow(u.y,1.15)*smoothstep(0.,.35,u.y)*smoothstep(1.,.80,u.y)*smoothstep(.30,.68,r)*(.12+.88*vL)*smoothstep(4.,22.,vD);gl_FragColor=vec4(uSolC*vec3(.62,1.,.92)*a*.17*(1.-uNoite*.35)*(1.-uSub),1.);}' }), n); m.frustumCulled = false; m.renderOrder = 4; scene.add(m); const r = rng(8), B = Array.from({ length: n }, () => [r() * 260, r() * 260, .5 + r() * 1.5]), M = new THREE.Matrix4(), qt = new THREE.Quaternion(), up = new V3(0, 1, 0), v = new V3(), e = new V3(); return { m, passo() { m.visible = T.sub < .9 && qi > 0; if (!m.visible) return; m.count = qi > 1 ? n : 15; qt.setFromUnitVectors(up, v.copy(U.uSun.value).setY(U.uSun.value.y * 1.6).normalize()); B.forEach(([x, z, s], i) => { const w = (a, c) => ((a - c) % 260 + 260 + 130) % 260 - 130 + c; v.set(w(x, camera.position.x), MAR, w(z, camera.position.z)); M.compose(v, qt, e.set(s, 1.15, s)); m.setMatrixAt(i, M); }); m.instanceMatrix.needsUpdate = true; } }; })();
