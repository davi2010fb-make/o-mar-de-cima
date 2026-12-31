// ===== Luz do fundo: o oceano é o céu =====
const T = { hora: 9.5, chuva: 0, alvo: 0, prox: 120, noite: 0, sub: 0, ch: 0, el: 1 };
const CEU = { uZen: { value: new C3() }, uHor: { value: new C3() }, uNoite: { value: 0 }, uSolC: { value: new C3() }, uSub: { value: 0 }, uRasgo: { value: 0 } };
// elevação: [fundo do mar, horizonte, brilho, sol, ambiente alto, ambiente baixo]
const CH = [
  [-.35, [.004, .03, .055], [.03, .045, .11], [.10, .05, .22], [.16, .34, .55], [.09, .22, .34], [.08, .04, .10]],
  [-.05, [.01, .055, .10], [.20, .09, .19], [.8, .2, .22], [.45, .32, .5], [.16, .26, .38], [.18, .07, .11]],
  [.10, [.012, .10, .15], [.52, .23, .20], [1.7, .6, .26], [2.6, 1.25, .72], [.20, .38, .46], [.32, .16, .13]],
  [.40, [.008, .15, .21], [.26, .36, .36], [1.0, .74, .44], [3.0, 2.6, 1.85], [.20, .48, .54], [.28, .22, .17]],
  [1, [.006, .17, .245], [.15, .36, .40], [.62, .66, .5], [3.2, 3.1, 2.5], [.20, .52, .58], [.28, .25, .19]],
];
const cz = [0, 1, 2, 3, 4, 5].map(() => new C3()), cinza = new C3(), dirSol = new V3();
const domo = new THREE.Mesh(new THREE.SphereGeometry(3600, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { ...U, ...CEU }, vertexShader: 'varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
  fragmentShader: `uniform vec3 uZen,uHor,uFogS,uFogC,uSun,uAlto,uSolC;uniform float uSub,uTime;uniform sampler2D uNoise;varying vec3 vD;void main(){vec3 d=normalize(vD);float mu=max(dot(d,uSun),0.);vec3 c=mix(uFogC,uFogS,pow(mu,5.)*.8);c=mix(c,uAlto,smoothstep(.02,.45,d.y));c+=uFogS*exp(-abs(d.y-.02)*26.)*(.10+.5*pow(mu,3.));
  float n=texture2D(uNoise,vec2(atan(d.x,d.z)*.8,d.y*3.)+uTime*.001).r;c*=mix(1.,.72+.5*n,smoothstep(.12,.0,abs(d.y)));
  vec3 s=mix(uZen*.25,uZen*1.6,smoothstep(-.9,.9,d.y));s+=uSolC*.10*pow(max(dot(d,vec3(0.,1.,0.)),0.),6.);c=mix(c,s,uSub);gl_FragColor=vec4(c,1.);}` })); domo.frustumCulled = false; domo.renderOrder = -10; scene.add(domo);
let envs = [];
function criaEnv() {
  // céu HDR próprio: a superfície do oceano vista de baixo, com cáusticas muito mais claras que o branco
  const pm = new THREE.PMREMGenerator(renderer), f = (z, h, g, s, si, br) => { const e = new THREE.Scene(), m = new THREE.Mesh(new THREE.SphereGeometry(20, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { uNoise: U.uNoise }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;uniform sampler2D uNoise;float rede(vec2 p){return pow(max(0.,1.-abs(texture2D(uNoise,p).r-texture2D(uNoise,p*1.13+.37).r)*8.),3.);}void main(){vec3 n=normalize(d),S=normalize(vec3(.5,${si},.3));vec3 c;if(n.y>0.){c=mix(vec3(${h}),vec3(${z}),pow(n.y,.5));vec2 p=n.xz/(n.y+.09)*.12;float k=smoothstep(.0,.3,n.y);c+=vec3(${s})*${br}*(rede(p)*.5+rede(p*3.1)*.3)*k*(.25+2.5*pow(max(dot(n,S),0.),3.));c*=.75+.5*texture2D(uNoise,p*.4).r;}else{c=mix(vec3(${h})*.7,vec3(${g}),min(1.,-n.y*3.));c*=.8+.4*texture2D(uNoise,n.xz*.5).g;}float m=max(dot(n,S),0.);c+=vec3(${s})*(pow(m,40.)+3.5*pow(m,420.));gl_FragColor=vec4(c,1.);}` })); e.add(m); return pm.fromScene(e, 0, .1, 100).texture; };
  envs = [f('.05,.55,.62', '.5,.62,.56', '.28,.22,.16', '6.,5.6,4.4', '.9', '.16'), f('.04,.24,.32', '.75,.36,.26', '.2,.11,.08', '4.5,2.,1.1', '.3', '.2'), f('.02,.09,.14', '.07,.05,.12', '.04,.02,.05', '.4,.9,1.1', '.9', '.3')]; pm.dispose();
}
function atualizaCeu(dt) {
  if (!G.horaFixa) T.hora = (T.hora + dt / 55) % 24; else T.hora += clamp(G.horaFixa - T.hora, -dt * 1.4, dt * 1.4); T.prox -= dt; if (T.prox < 0) { T.alvo = T.alvo ? 0 : Math.random() < .5 ? 1 : 0; T.prox = T.alvo ? rand(45, 80) : rand(90, 200); } T.chuva = damp(T.chuva, T.alvo, .2, dt); T.ch = ss(.5, .85, T.chuva);
  const a = (T.hora - 6) / 12 * Math.PI, el = Math.sin(a); T.el = el; dirSol.set(Math.cos(a) * .8, Math.max(.32, Math.abs(el)), .38).normalize(); let i = 0; while (i < CH.length - 2 && el > CH[i + 1][0]) i++; const A = CH[i], B = CH[i + 1], t = ss(A[0], B[0], el); for (let k = 0; k < 6; k++) cz[k].setRGB(lerp(A[k + 1][0], B[k + 1][0], t), lerp(A[k + 1][1], B[k + 1][1], t), lerp(A[k + 1][2], B[k + 1][2], t)); T.noite = ss(.02, -.16, el); if (T.ch > .01) { for (const k of [0, 1, 3]) cz[k].multiplyScalar(1 - T.ch * .38); }
  T.sub = damp(T.sub, camera.position.y > MAR ? 1 : 0, 9, dt); const s = T.sub, b = biomaEm(P.pos.x, P.pos.z); T.mist = damp(T.mist ?? 1, b === 2 ? 2.3 : b === 1 ? 1.5 : b === 3 ? .85 : 1.1, .4, dt); CEU.uSub.value = s; CEU.uZen.value.copy(cz[0]); CEU.uHor.value.copy(cz[1]); CEU.uSolC.value.copy(cz[3]); CEU.uNoite.value = T.noite; U.uAlto.value.copy(cz[0]).multiplyScalar(1.05); U.uFogC.value.copy(cz[1]).multiplyScalar(.8); if (b === 2) U.uFogC.value.lerp(cinza.setRGB(cz[1].r * .5, cz[1].g * .66, cz[1].b * .75), .6); if (b === 1) U.uFogC.value.lerp(cinza.setRGB(cz[1].r * 1.0, cz[1].g * .72, cz[1].b * .82), .5); U.uFogS.value.copy(cz[2]);
  if (s > .01) { U.uFogC.value.lerp(cinza.copy(cz[0]).multiplyScalar(.95), s); U.uFogS.value.lerp(cinza.copy(cz[0]).multiplyScalar(2.2), s); }
  U.uFogD.value = lerp(.0021 * T.mist * (1 + T.ch * .8), .0085, s) * GX.neb; U.uCloud.value = lerp(.62 - T.noite * .3, .8, s); U.uWind.value = .9 + T.ch * 1.3 + .3 * Math.sin(U.uTime.value * .2); U.uWet.value = damp(U.uWet.value, T.ch, .2, dt); U.uSun.value.copy(dirSol); T.D = dirSol; luaSol.color.copy(cz[3]); luaSol.intensity = 1.2; hemi.color.copy(cz[4]); hemi.groundColor.copy(cz[5]); hemi.intensity = 1.5 + s * .8; U.uRim.value.copy(cz[4]).multiplyScalar(.9); scene.environment = envs[T.noite > .6 ? 2 : el < .28 ? 1 : 0];
}
const _sx = new V3(), _sy = new V3(), _sa = new V3(), CIMA = new V3(0, 1, 0);
function posSombra(a0) { /* alinha a sombra aos seus próprios pixels: sem tremedeira */ const tx = 2 * q.raioS / q.sombra, alvo = _sa; _sx.crossVectors(T.D, CIMA).normalize(); _sy.crossVectors(_sx, T.D).normalize(); alvo.set(0, 0, 0).addScaledVector(_sx, Math.round(a0.dot(_sx) / tx) * tx).addScaledVector(_sy, Math.round(a0.dot(_sy) / tx) * tx).addScaledVector(T.D, a0.dot(T.D)); luaSol.position.copy(alvo).addScaledVector(T.D, 130); luaSol.target.position.copy(alvo); luaSol.target.updateMatrixWorld(); luaSol.updateMatrixWorld(); }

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
  fragmentShader: `uniform float uTime,uFogD,uCloud,uWind,uWet,uRO,uNoite;uniform vec3 uSun,uFogC,uFogS,uZen,uHor,uSolC,uAlto;uniform sampler2D uNoise,uNrm,uRef,uCena,uProfT;uniform vec2 uTela;uniform float uRefr;varying vec3 vW;varying vec4 vR;float lin(float z){return 1260./(4200.15-(z*2.-1.)*4199.85);}
  void main(){vec3 V=normalize(cameraPosition-vW);float dist=length(cameraPosition-vW);vec2 muv=((vW.xz+600.)/1.25+.5)/961.;float dentro=step(abs(muv.x-.5),.499)*step(abs(muv.y-.5),.499);
  float prof=mix(-1.,2.-(texture2D(uNrm,muv).a*12.-6.),dentro);if(prof<=0.01||prof>3.4)discard;prof*=.6;
  vec4 a=texture2D(uNoise,vW.xz*.045+uTime*vec2(.012,.008)),b=texture2D(uNoise,vW.xz*.11-uTime*vec2(.014,.02)),c=texture2D(uNoise,vW.xz*.012+uTime*.003);
  float at=1./(1.+dist*.012);vec2 n2=((a.ba-.5)*.8+(b.ba-.5)*.7+(c.ba-.5)*.5)*.07*mix(.35,1.,at);vec3 N=normalize(vec3(n2.x,1.,n2.y));
  float F=.16+.84*pow(1.-max(dot(N,V),0.),3.2);vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 sky=mix(uHor,uZen*1.4,smoothstep(0.,.5,R.y));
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
function temAgua() { if (camera.position.y > 70) return false; const f = camera.getWorldDirection(new V3()), a0 = Math.atan2(f.x, f.z); for (let k = -1; k <= 1; k++) for (const d of [4, 14, 30, 60, 100]) if (H(camera.position.x + Math.sin(a0 + k * .5) * d, camera.position.z + Math.cos(a0 + k * .5) * d) < 1.95) return true; return false; }
let fRef = 0;
function renderReflexo() {
  uAgua.uRO.value = 0; if (!q.refl || !(fRef++ % 20 ? refl.on : (refl.on = temAgua()))) return; const w = Math.round(tamW * q.refl), h = Math.round(tamH * q.refl);
  if (!refl.rt || refl.rt.width !== w || refl.rt.height !== h) { refl.rt?.dispose(); refl.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType }); }
  const c = refl.cam, p = camera.position, f = camera.getWorldDirection(new V3()); c.position.set(p.x, 4 - p.y, p.z); c.up.set(0, 1, 0).applyQuaternion(camera.quaternion); c.up.y *= -1; c.up.multiplyScalar(-1); c.lookAt(p.x + f.x, 4 - (p.y + f.y), p.z + f.z); c.updateMatrixWorld(); c.layers.enable(1); U.uRefr.value = 0; c.projectionMatrix.copy(camera.projectionMatrix); c.projectionMatrixInverse.copy(camera.projectionMatrixInverse);
  refl.m.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
  const pl = new THREE.Plane(new V3(0, 1, 0), -1.95).applyMatrix4(c.matrixWorldInverse), v = new THREE.Vector4(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant), e = c.projectionMatrix.elements, qv = new THREE.Vector4((Math.sign(v.x) + e[8]) / e[0], (Math.sign(v.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); v.multiplyScalar(2 / v.dot(qv)); e[2] = v.x; e[6] = v.y; e[10] = v.z + 1; e[14] = v.w;
  agua.visible = false; if (capim) capim.visible = false; atualizaTerreno(c); renderer.setRenderTarget(refl.rt); renderer.shadowMap.autoUpdate = false; renderer.render(scene, c); renderer.setRenderTarget(null); renderer.shadowMap.autoUpdate = true; agua.visible = true; if (capim) capim.visible = true; uAgua.uRef.value = refl.rt.texture; uAgua.uRO.value = 1;
}

// ===== O Mar de Cima, visto de baixo e de cima =====
const uTeto = { ...U, ...CEU };
const teto = new THREE.Mesh(new THREE.CircleGeometry(2600, 64).rotateX(Math.PI / 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: uTeto, vertexShader: 'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader: `uniform float uTime,uFogD,uNoite,uSub,uRasgo;uniform vec3 uSun,uFogC,uFogS,uAlto,uZen,uHor,uSolC;uniform sampler2D uNoise,uCena;uniform vec2 uTela;uniform float uRefr;varying vec3 vW;
  float rede(vec2 p,float t){float a=texture2D(uNoise,p+t*vec2(.013,.009)).r,b=texture2D(uNoise,p*1.13+.37-t*vec2(.011,.015)).r;return pow(max(0.,1.-abs(a-b)*8.),3.);}
  void main(){vec3 rd=vW-cameraPosition;float d=length(rd);rd/=d;vec2 p=vW.xz;float t=uTime;vec4 g=texture2D(uNoise,p*.0045+t*.0015);vec2 on=(texture2D(uNoise,p*.02+t*.006).ba+texture2D(uNoise,p*.055-t*.01).ba-1.);vec2 q=p+on*9.;
  float r1=rede(q*.0085,t*.55),r2=rede(q*.026,t),r3=rede(q*.07,t*1.5);float pt=exp(-d*.004);float luz=r1*.75+r2*.55*pt+r3*.3*exp(-d*.012);
  vec3 c=mix(uZen*.55,uZen*2.1,smoothstep(.3,.7,g.r))+uZen*vec3(1.6,1.25,1.1)*luz*(1.4-uNoite*.6);
  float lz=.33*(uSolC.r+uSolC.g+uSolC.b);vec2 sp=cameraPosition.xz+uSun.xz/uSun.y*(vW.y-cameraPosition.y);float ds=length(p+on*26.-sp);c+=uSolC*(exp(-ds*.03)*.55+exp(-ds*.012)*.12+exp(-ds*.13)*1.5*smoothstep(4.,40.,abs(vW.y-cameraPosition.y)))*(1.-uSub*.7)*(1.-uNoite*.75)*(.55+luz);
  c+=uNoite*vec3(.05,.6,.62)*pow(texture2D(uNoise,p*.016+t*.004).g,7.)*9.*(.4+luz);
  float gz=1.-abs(rd.y);c=mix(c,uHor*.95+uFogS*.12,pow(gz,7.)*.75);float al=mix(.72,1.,smoothstep(.2,.95,gz));al=mix(al,.34+.5*pow(gz,3.)+luz*.3,uSub);if(uSub>.5)c=mix(c,uHor*.55+luz*uHor*.8,.6);
  float f=1.-exp(-pow(d*uFogD*mix(.62,1.,uSub),1.25));vec3 fc=mix(uFogC,uFogS,pow(max(dot(normalize(vec3(rd.x,rd.y*.2,rd.z)),normalize(vec3(uSun.x,.1,uSun.z))),0.),5.)*.75);fc=mix(fc,uAlto,smoothstep(.02,.45,rd.y)*(1.-uSub));c=mix(c,fc,f);al=mix(al,1.,f*(1.-uSub));if(uRefr>.5){vec2 s=gl_FragCoord.xy*uTela,of=on*(.05+luz*.03)*pt;vec3 rf=vec3(texture2D(uCena,s+of*.6).r,texture2D(uCena,s+of).g,texture2D(uCena,s+of*1.5).b);c=mix(rf,c,al);al=1.;}gl_FragColor=vec4(c,al);}` })); teto.position.y = MAR; teto.frustumCulled = false; teto.renderOrder = 1; scene.add(teto);
// feixes de luz que descem da superfície
const feixes = (() => { const n = 26, g = new THREE.CylinderGeometry(2.4, 6.5, 118, 10, 1, true).translate(0, -59, 0), m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { ...U, ...CEU }, vertexShader: 'varying vec2 u;varying float vF,vS;uniform float uTime;void main(){u=uv;vec4 w=instanceMatrix*vec4(position,1.);vS=instanceMatrix[3][0]+instanceMatrix[3][2];vec4 v=viewMatrix*w;vec3 n=normalize(normalMatrix*mat3(instanceMatrix)*normal);vF=abs(dot(n,normalize(-v.xyz)));gl_Position=projectionMatrix*v;}', fragmentShader: 'varying vec2 u;varying float vF,vS;uniform vec3 uSolC;uniform float uTime,uNoite,uSub;void main(){float a=pow(vF,2.2)*pow(u.y,1.3)*smoothstep(0.,.25,u.y)*(.5+.5*sin(uTime*.35+vS));gl_FragColor=vec4(uSolC*vec3(.8,1.,.95)*a*.055*(1.-uNoite*.7)*(1.-uSub),1.);}' }), n); m.frustumCulled = false; m.renderOrder = 4; scene.add(m); const r = rng(8), B = Array.from({ length: n }, () => [r() * 260, r() * 260, .5 + r() * 1.5]), M = new THREE.Matrix4(), qt = new THREE.Quaternion(), up = new V3(0, 1, 0), v = new V3(), e = new V3(); return { m, passo() { m.visible = T.sub < .9 && qi > 0; if (!m.visible) return; qt.setFromUnitVectors(up, v.copy(U.uSun.value).setY(U.uSun.value.y * 1.6).normalize()); B.forEach(([x, z, s], i) => { const w = (a, c) => ((a - c) % 260 + 260 + 130) % 260 - 130 + c; v.set(w(x, camera.position.x), MAR, w(z, camera.position.z)); M.compose(v, qt, e.set(s, 1.15, s)); m.setMatrixAt(i, M); }); m.instanceMatrix.needsUpdate = true; } }; })();
