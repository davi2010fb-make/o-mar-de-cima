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
  const pm = new THREE.PMREMGenerator(renderer), f = (z, h, g, s, si) => { const e = new THREE.Scene(), m = new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: {}, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=n.y>0.?mix(vec3(${h}),vec3(${z}),pow(n.y,.5)):mix(vec3(${h})*.7,vec3(${g}),min(1.,-n.y*3.));c+=vec3(${s})*pow(max(dot(n,normalize(vec3(.5,${si},.3))),0.),40.);gl_FragColor=vec4(c,1.);}` })); e.add(m); return pm.fromScene(e, 0, .1, 100).texture; };
  envs = [f('.05,.55,.62', '.5,.62,.56', '.28,.22,.16', '6.,5.6,4.4', '.9'), f('.04,.24,.32', '.75,.36,.26', '.2,.11,.08', '4.5,2.,1.1', '.3'), f('.02,.09,.14', '.07,.05,.12', '.04,.02,.05', '.4,.9,1.1', '.9')]; pm.dispose();
}
function atualizaCeu(dt) {
  if (!G.horaFixa) T.hora = (T.hora + dt / 55) % 24; else T.hora += clamp(G.horaFixa - T.hora, -dt * 1.4, dt * 1.4); T.prox -= dt; if (T.prox < 0) { T.alvo = T.alvo ? 0 : Math.random() < .5 ? 1 : 0; T.prox = T.alvo ? rand(45, 80) : rand(90, 200); } T.chuva = damp(T.chuva, T.alvo, .2, dt); T.ch = ss(.5, .85, T.chuva);
  const a = (T.hora - 6) / 12 * Math.PI, el = Math.sin(a); T.el = el; dirSol.set(Math.cos(a) * .8, Math.max(.32, Math.abs(el)), .38).normalize(); let i = 0; while (i < CH.length - 2 && el > CH[i + 1][0]) i++; const A = CH[i], B = CH[i + 1], t = ss(A[0], B[0], el); for (let k = 0; k < 6; k++) cz[k].setRGB(lerp(A[k + 1][0], B[k + 1][0], t), lerp(A[k + 1][1], B[k + 1][1], t), lerp(A[k + 1][2], B[k + 1][2], t)); T.noite = ss(.02, -.16, el); if (T.ch > .01) { for (const k of [0, 1, 3]) cz[k].multiplyScalar(1 - T.ch * .38); }
  T.sub = damp(T.sub, camera.position.y > MAR ? 1 : 0, 9, dt); const s = T.sub, b = biomaEm(P.pos.x, P.pos.z); T.mist = damp(T.mist ?? 1, b === 2 ? 2.3 : b === 1 ? 1.5 : b === 3 ? .85 : 1.1, .4, dt); CEU.uSub.value = s; CEU.uZen.value.copy(cz[0]); CEU.uHor.value.copy(cz[1]); CEU.uSolC.value.copy(cz[3]); CEU.uNoite.value = T.noite; U.uAlto.value.copy(cz[0]).multiplyScalar(1.05); U.uFogC.value.copy(cz[1]).multiplyScalar(.8); if (b === 2) U.uFogC.value.lerp(cinza.setRGB(cz[1].r * .5, cz[1].g * .66, cz[1].b * .75), .6); if (b === 1) U.uFogC.value.lerp(cinza.setRGB(cz[1].r * 1.0, cz[1].g * .72, cz[1].b * .82), .5); U.uFogS.value.copy(cz[2]);
  if (s > .01) { U.uFogC.value.lerp(cinza.copy(cz[0]).multiplyScalar(.95), s); U.uFogS.value.lerp(cinza.copy(cz[0]).multiplyScalar(2.2), s); }
  U.uFogD.value = lerp(.0021 * T.mist * (1 + T.ch * .8), .0085, s); U.uCloud.value = lerp(.62 - T.noite * .3, .8, s); U.uWind.value = .9 + T.ch * 1.3 + .3 * Math.sin(U.uTime.value * .2); U.uWet.value = damp(U.uWet.value, T.ch, .2, dt); U.uSun.value.copy(dirSol); T.D = dirSol; luaSol.color.copy(cz[3]); luaSol.intensity = 1.2; hemi.color.copy(cz[4]); hemi.groundColor.copy(cz[5]); hemi.intensity = 1.5 + s * .8; U.uRim.value.copy(cz[4]).multiplyScalar(.9); scene.environment = envs[T.noite > .6 ? 2 : el < .28 ? 1 : 0];
}
function posSombra(alvo) { const r = q.raioS, tx = 2 * r / q.sombra; luaSol.position.copy(alvo).addScaledVector(T.D, 130); luaSol.target.position.copy(alvo); luaSol.target.updateMatrixWorld(); luaSol.updateMatrixWorld(); }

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
  fragmentShader: `uniform float uTime,uFogD,uCloud,uWind,uWet,uRO,uNoite;uniform vec3 uSun,uFogC,uFogS,uZen,uHor,uSolC,uAlto;uniform sampler2D uNoise,uNrm,uRef;varying vec3 vW;varying vec4 vR;
  void main(){vec3 V=normalize(cameraPosition-vW);float dist=length(cameraPosition-vW);vec2 muv=((vW.xz+600.)/1.25+.5)/961.;float dentro=step(abs(muv.x-.5),.499)*step(abs(muv.y-.5),.499);
  float prof=mix(-1.,2.-(texture2D(uNrm,muv).a*12.-6.),dentro);if(prof<=0.01||prof>3.4)discard;prof*=.6;
  vec4 a=texture2D(uNoise,vW.xz*.045+uTime*vec2(.012,.008)),b=texture2D(uNoise,vW.xz*.11-uTime*vec2(.014,.02)),c=texture2D(uNoise,vW.xz*.012+uTime*.003);
  float at=1./(1.+dist*.012);vec2 n2=((a.ba-.5)*.8+(b.ba-.5)*.7+(c.ba-.5)*.5)*.07*mix(.35,1.,at);vec3 N=normalize(vec3(n2.x,1.,n2.y));
  float F=.16+.84*pow(1.-max(dot(N,V),0.),3.2);vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 sky=mix(uHor,uZen*1.4,smoothstep(0.,.5,R.y));
  if(uRO>.5){vec2 ru=vR.xy/vR.w+n2*.09*vec2(1.,.6);sky=texture2D(uRef,clamp(ru,.002,.998)).rgb;}
  float lz=dot(uSolC,vec3(.33))*.24+.02;vec3 raso=vec3(.30,.44,.42)*lz,fundo=vec3(.006,.07,.12)*(lz+.12);float t=1.-exp(-prof*.42);vec3 col=mix(raso,fundo,t);
  col+=uSolC*pow(max(dot(R,uSun),0.),200.)*.5*(1.-F*.3);
  col=mix(col,sky,F);float al=clamp(1.-exp(-prof*1.15)+F,0.,1.);
  float es=0.*sin(prof*7.-uTime*1.4+a.r*9.)*.5+.5;float esp=smoothstep(.05,.0,prof)*.25;float cr=smoothstep(.72,.8,b.r+a.g*.25)*0.;
  col=mix(col,vec3(.8)*(lz*1.6+.05),clamp(esp+cr,0.,.9));al=max(al,esp);gl_FragColor=vec4(col,al);
  ${FOG} }` }));
agua.frustumCulled = false; agua.renderOrder = 2; scene.add(agua);
function temAgua() { if (camera.position.y > 70) return false; const f = camera.getWorldDirection(new V3()), a0 = Math.atan2(f.x, f.z); for (let k = -1; k <= 1; k++) for (const d of [4, 14, 30, 60, 100]) if (H(camera.position.x + Math.sin(a0 + k * .5) * d, camera.position.z + Math.cos(a0 + k * .5) * d) < 1.95) return true; return false; }
let fRef = 0;
function renderReflexo() {
  uAgua.uRO.value = 0; if (!q.refl || !(fRef++ % 20 ? refl.on : (refl.on = temAgua()))) return; const w = Math.round(tamW * q.refl), h = Math.round(tamH * q.refl);
  if (!refl.rt || refl.rt.width !== w || refl.rt.height !== h) { refl.rt?.dispose(); refl.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType }); }
  const c = refl.cam, p = camera.position, f = camera.getWorldDirection(new V3()); c.position.set(p.x, 4 - p.y, p.z); c.up.set(0, 1, 0).applyQuaternion(camera.quaternion); c.up.y *= -1; c.up.multiplyScalar(-1); c.lookAt(p.x + f.x, 4 - (p.y + f.y), p.z + f.z); c.updateMatrixWorld(); c.projectionMatrix.copy(camera.projectionMatrix); c.projectionMatrixInverse.copy(camera.projectionMatrixInverse);
  refl.m.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
  const pl = new THREE.Plane(new V3(0, 1, 0), -1.95).applyMatrix4(c.matrixWorldInverse), v = new THREE.Vector4(pl.normal.x, pl.normal.y, pl.normal.z, pl.constant), e = c.projectionMatrix.elements, qv = new THREE.Vector4((Math.sign(v.x) + e[8]) / e[0], (Math.sign(v.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); v.multiplyScalar(2 / v.dot(qv)); e[2] = v.x; e[6] = v.y; e[10] = v.z + 1; e[14] = v.w;
  agua.visible = false; if (capim) capim.visible = false; atualizaTerreno(c); renderer.setRenderTarget(refl.rt); renderer.shadowMap.autoUpdate = false; renderer.render(scene, c); renderer.setRenderTarget(null); renderer.shadowMap.autoUpdate = true; agua.visible = true; if (capim) capim.visible = true; uAgua.uRef.value = refl.rt.texture; uAgua.uRO.value = 1;
}

// ===== O Mar de Cima, visto de baixo e de cima =====
const uTeto = { ...U, ...CEU };
const teto = new THREE.Mesh(new THREE.CircleGeometry(2600, 64).rotateX(Math.PI / 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: uTeto, vertexShader: 'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader: `uniform float uTime,uFogD,uNoite,uSub,uRasgo;uniform vec3 uSun,uFogC,uFogS,uAlto,uZen,uHor,uSolC;uniform sampler2D uNoise;varying vec3 vW;
  float rede(vec2 p,float t){float a=texture2D(uNoise,p+t*vec2(.013,.009)).r,b=texture2D(uNoise,p*1.13+.37-t*vec2(.011,.015)).r;return pow(max(0.,1.-abs(a-b)*8.),3.);}
  void main(){vec3 rd=vW-cameraPosition;float d=length(rd);rd/=d;vec2 p=vW.xz;float t=uTime;vec4 g=texture2D(uNoise,p*.0045+t*.0015);vec2 on=(texture2D(uNoise,p*.02+t*.006).ba+texture2D(uNoise,p*.055-t*.01).ba-1.);vec2 q=p+on*9.;
  float r1=rede(q*.0085,t*.55),r2=rede(q*.026,t),r3=rede(q*.07,t*1.5);float pt=exp(-d*.004);float luz=r1*.75+r2*.55*pt+r3*.3*exp(-d*.012);
  vec3 c=mix(uZen*.55,uZen*2.1,smoothstep(.3,.7,g.r))+uZen*vec3(1.6,1.25,1.1)*luz*(1.4-uNoite*.6);
  float lz=.33*(uSolC.r+uSolC.g+uSolC.b);vec2 sp=cameraPosition.xz+uSun.xz/uSun.y*(vW.y-cameraPosition.y);float ds=length(p+on*26.-sp);c+=uSolC*(exp(-ds*.03)*.55+exp(-ds*.012)*.12+exp(-ds*.13)*1.5*smoothstep(4.,40.,abs(vW.y-cameraPosition.y)))*(1.-uSub*.7)*(1.-uNoite*.75)*(.55+luz);
  c+=uNoite*vec3(.05,.6,.62)*pow(texture2D(uNoise,p*.016+t*.004).g,7.)*9.*(.4+luz);
  float gz=1.-abs(rd.y);c=mix(c,uHor*.95+uFogS*.12,pow(gz,7.)*.75);float al=mix(.72,1.,smoothstep(.2,.95,gz));al=mix(al,.34+.5*pow(gz,3.)+luz*.3,uSub);if(uSub>.5)c=mix(c,uHor*.55+luz*uHor*.8,.6);
  float f=1.-exp(-pow(d*uFogD*mix(.62,1.,uSub),1.25));vec3 fc=mix(uFogC,uFogS,pow(max(dot(normalize(vec3(rd.x,rd.y*.2,rd.z)),normalize(vec3(uSun.x,.1,uSun.z))),0.),5.)*.75);fc=mix(fc,uAlto,smoothstep(.02,.45,rd.y)*(1.-uSub));c=mix(c,fc,f);gl_FragColor=vec4(c,mix(al,1.,f*(1.-uSub)));}` })); teto.position.y = MAR; teto.frustumCulled = false; teto.renderOrder = 1; scene.add(teto);
// feixes de luz que descem da superfície
const feixes = (() => { const n = 26, g = new THREE.CylinderGeometry(2.4, 6.5, 118, 10, 1, true).translate(0, -59, 0), m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { ...U, ...CEU }, vertexShader: 'varying vec2 u;varying float vF,vS;uniform float uTime;void main(){u=uv;vec4 w=instanceMatrix*vec4(position,1.);vS=instanceMatrix[3][0]+instanceMatrix[3][2];vec4 v=viewMatrix*w;vec3 n=normalize(normalMatrix*mat3(instanceMatrix)*normal);vF=abs(dot(n,normalize(-v.xyz)));gl_Position=projectionMatrix*v;}', fragmentShader: 'varying vec2 u;varying float vF,vS;uniform vec3 uSolC;uniform float uTime,uNoite,uSub;void main(){float a=pow(vF,2.2)*pow(u.y,1.3)*smoothstep(0.,.25,u.y)*(.5+.5*sin(uTime*.35+vS));gl_FragColor=vec4(uSolC*vec3(.8,1.,.95)*a*.055*(1.-uNoite*.7)*(1.-uSub),1.);}' }), n); m.frustumCulled = false; m.renderOrder = 4; scene.add(m); const r = rng(8), B = Array.from({ length: n }, () => [r() * 260, r() * 260, .5 + r() * 1.5]), M = new THREE.Matrix4(), qt = new THREE.Quaternion(), up = new V3(0, 1, 0), v = new V3(), e = new V3(); return { m, passo() { m.visible = T.sub < .9 && qi > 0; if (!m.visible) return; qt.setFromUnitVectors(up, v.copy(U.uSun.value).setY(U.uSun.value.y * 1.6).normalize()); B.forEach(([x, z, s], i) => { const w = (a, c) => ((a - c) % 260 + 260 + 130) % 260 - 130 + c; v.set(w(x, camera.position.x), MAR, w(z, camera.position.z)); M.compose(v, qt, e.set(s, 1.15, s)); m.setMatrixAt(i, M); }); m.instanceMatrix.needsUpdate = true; } }; })();
// ===== Pós-processamento: brilho, raios volumétricos, correção de cor =====
let tamW = 2, tamH = 2, escala = 1, rtA, rtB = [], cenaPP = new THREE.Scene(), camPP = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); cenaPP.add(quad); quad.frustumCulled = false;
const VQ = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', mk = (f, un) => new THREE.ShaderMaterial({ vertexShader: VQ, fragmentShader: 'varying vec2 u;' + f, uniforms: un, depthTest: false, depthWrite: false });
const ppBrilho = mk(`uniform sampler2D t;uniform vec2 p;void main(){vec3 s=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);s+=min(texture2D(t,u+o*p).rgb,vec3(12.));}s*=.25;float l=max(s.r,max(s.g,s.b));gl_FragColor=vec4(s*smoothstep(.95,2.2,l),1.);}`, { t: { value: null }, p: { value: new THREE.Vector2() } });
const ppBorra = mk(`uniform sampler2D t;uniform vec2 d;void main(){vec3 s=texture2D(t,u).rgb*.227;s+=(texture2D(t,u+d*1.385).rgb+texture2D(t,u-d*1.385).rgb)*.316;s+=(texture2D(t,u+d*3.23).rgb+texture2D(t,u-d*3.23).rgb)*.0703;gl_FragColor=vec4(s,1.);}`, { t: { value: null }, d: { value: new THREE.Vector2() } });
const ppRaios = mk(`uniform sampler2D t,z;uniform vec2 s;uniform float f;void main(){vec2 d=(s-u)/26.*.92;vec2 c=u;vec3 a=vec3(0.);float w=1.;float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.99,78.2)))*43758.5);c+=d*j;for(int i=0;i<26;i++){float o=step(.99999,texture2D(z,c).r);vec3 k=min(texture2D(t,c).rgb,vec3(3.));float r=length((c-s)*vec2(1.6,1.));a+=k*o*w*exp(-r*2.6);w*=.955;c+=d;}gl_FragColor=vec4(a/26.*f,1.);}`, { t: { value: null }, z: { value: null }, s: { value: new THREE.Vector2() }, f: { value: 0 } });
const ppFinal = mk(`uniform sampler2D t,b1,b2,r;uniform float ex,sat,vig,dano,foco,cinz,tm;uniform vec3 som,alt,rc;
  vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
  void main(){vec3 c=texture2D(t,u).rgb;c+=texture2D(b1,u).rgb*.5+texture2D(b2,u).rgb*.55;c+=texture2D(r,u).rgb*rc;c*=ex;c=aces(c*.82);
  float l=dot(c,vec3(.2126,.7152,.0722));c=mix(c,c*mix(som,alt,smoothstep(.0,.75,l)),.9);c=mix(vec3(l),c,sat);c=mix(c,smoothstep(vec3(0.),vec3(1.),c),.28);
  vec2 q=u-.5;float v=dot(q,q);c*=1.-v*vig;c=mix(c,vec3(.55,.03,.02)*(.4+l),clamp(dano*v*3.2,0.,.8));c=mix(c,vec3(l)*vec3(.72,.9,1.05),foco*.55*smoothstep(.02,.4,v+.12));c=mix(c,vec3(l)*.6,cinz);
  c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));c+=(fract(sin(dot(gl_FragCoord.xy+tm,vec2(12.9898,78.233)))*43758.5)-.5)/255.;gl_FragColor=vec4(c,1.);}`,
  { t: { value: null }, b1: { value: null }, b2: { value: null }, r: { value: null }, ex: { value: 1 }, sat: { value: 1.08 }, vig: { value: .55 }, dano: { value: 0 }, foco: { value: 0 }, cinz: { value: 0 }, tm: { value: 0 }, som: { value: new V3(1, 1, 1) }, alt: { value: new V3(1, 1, 1) }, rc: { value: new V3(1, 1, 1) } });
const preto = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); preto.needsUpdate = true;
// correção de cor por bioma: [sombras, altas-luzes, saturação]
const GRAD = [[[.93, 1.0, 1.05], [1.05, 1.0, .93], 1.1], [[1.02, .95, 1.03], [1.06, .99, .95], 1.12], [[.9, 1.0, 1.08], [.98, 1.02, 1.0], .92], [[.95, 1.0, 1.06], [1.03, 1.01, .98], 1.02]];
function redimensiona() {
  const w = innerWidth, h = innerHeight, pr = Math.min(devicePixelRatio || 1, q.pr) * escala; renderer.setPixelRatio(1); renderer.setSize(Math.max(2, Math.round(w * pr)), Math.max(2, Math.round(h * pr)), false); tamW = renderer.domElement.width; tamH = renderer.domElement.height; camera.aspect = w / h; camera.updateProjectionMatrix(); rtA?.depthTexture?.dispose(); rtA?.dispose(); rtB.forEach(r => r.dispose());
  rtA = new THREE.WebGLRenderTarget(tamW, tamH, { type: THREE.HalfFloatType, samples: q.msaa }); rtA.depthTexture = new THREE.DepthTexture(tamW, tamH, THREE.UnsignedIntType); const o = { type: THREE.HalfFloatType, depthBuffer: false }, m = (d) => new THREE.WebGLRenderTarget(Math.max(1, tamW / d | 0), Math.max(1, tamH / d | 0), o); rtB = [m(4), m(4), m(12), m(12), m(4)];
}
const passa = (m, rt) => { quad.material = m; renderer.setRenderTarget(rt); renderer.render(cenaPP, camPP); };
const _s = new V3();
function renderTudo() {
  renderer.info.reset(); renderReflexo(); atualizaTerreno(camera); renderer.setRenderTarget(rtA); renderer.render(scene, camera); const u = ppFinal.uniforms; u.t.value = rtA.texture; u.b1.value = u.b2.value = u.r.value = preto;
  if (q.bloom) { ppBrilho.uniforms.t.value = rtA.texture; ppBrilho.uniforms.p.value.set(1 / tamW, 1 / tamH); passa(ppBrilho, rtB[0]); const bl = (a, b, r = 1) => { ppBorra.uniforms.t.value = a.texture; ppBorra.uniforms.d.value.set(r / a.width, 0); passa(ppBorra, b); }; const bv = (a, b, r = 1) => { ppBorra.uniforms.t.value = a.texture; ppBorra.uniforms.d.value.set(0, r / a.height); passa(ppBorra, b); }; bl(rtB[0], rtB[1]); bv(rtB[1], rtB[0]); bl(rtB[0], rtB[3]); bv(rtB[3], rtB[2]); bl(rtB[2], rtB[3], 1.6); bv(rtB[3], rtB[2], 1.6); u.b1.value = rtB[0].texture; u.b2.value = rtB[2].texture; }
  if (q.raios) { _s.copy(camera.position).addScaledVector(U.uSun.value, 1000).project(camera); const f = camera.getWorldDirection(new V3()).dot(U.uSun.value), k = ss(.15, .6, f) * (1 - T.noite * .7); if (k > .01) { const r = ppRaios.uniforms; r.t.value = rtA.texture; r.z.value = rtA.depthTexture; r.s.value.set(_s.x * .5 + .5, _s.y * .5 + .5); r.f.value = k; passa(ppRaios, rtB[4]); u.r.value = rtB[4].texture; const m = .55 + (T.mist-1)*.2 + T.sub * 1.4; u.rc.value.set(m, m, m); } }
  const g = GRAD[biomaEm(camera.position.x, camera.position.z)], kk = .02; for (let i = 0; i < 3; i++) { const e = ['x', 'y', 'z'][i]; u.som.value[e] += (g[0][i] - u.som.value[e]) * kk; u.alt.value[e] += (g[1][i] - u.alt.value[e]) * kk; } u.sat.value += (g[2] - u.sat.value) * kk; u.ex.value = lerp(1.12, 1.9, T.noite) * (1 + T.sub * .35); u.tm.value = U.uTime.value % 7; passa(ppFinal, null);
}
