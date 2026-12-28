// Agua: canal, termas, fuente y ciénaga reflejan el cielo, los faroles y (en calidad alta) lo que tienen encima. Las pisadas dejan ondas
import { THREE, G, V, U, AG, rand, clamp, dist2 } from './core.js';
import { scene } from './world.js';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { part } from './fx.js';
import { sfx } from './audio.js';
import { TER } from './mundo3.js';
import { Player } from './player.js'; import { RIO, LAGO, BAJO, ANCHO, alt, hondo, rio, NV } from './valle.js';
const CIE = [[70, 638, 4], [86, 640, 5], [80, 652, 3.4], [68, 650, 3], [88, 652, 3], [77, 632, 3.6]];
const VS1 = 'uniform mat4 textureMatrix; varying vec3 w; varying vec4 q; varying float d; void main(){ vec4 p=alza(modelMatrix*vec4(position,1.)); w=p.xyz; q=textureMatrix*vec4(position,1.); vec4 m=viewMatrix*p; d=-m.z; gl_Position=projectionMatrix*m; }';
// tipo 0: canal; 1: termas (transparente sobre el mosaico); 2: ciénaga y fuente
const FS = AG + `
uniform sampler2D tDiffuse; uniform float rf,tipo,k; uniform vec3 c,fc; varying vec3 w; varying vec4 q; varying float d;
float h1(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y); }
float n1(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
void main(){
  float te=step(.5,tipo)*step(tipo,1.5), ca=step(tipo,.5); vec2 p=w.xz, fl=vec2(uTm*.55*ca,uTm*.12);
  vec2 g=vec2(n1(p*1.1+fl)-.5,n1(p*1.1-fl+17.)-.5)*.11+vec2(n1(p*3.1-fl*1.7)-.5,n1(p*3.1+fl*1.4+9.)-.5)*.07; g*=mix(1.,.45,smoothstep(12.,60.,d)); g+=rizos(p)*.3+gotas(p)*.22;
  vec3 N=normalize(vec3(-g.x,1.,-g.y)), E=normalize(cameraPosition-w), R=reflect(-E,N); R.y=abs(R.y)+.02;
  float F=.06+.94*pow(1.-clamp(dot(E,N),0.,1.),4.); F=mix(F,F*.8+.1,ca);
  vec3 sk=te>.5? vec3(.16,.42,.55) : cielo(R);
  sk=min(sk,vec3(.95));
  if(rf>.01){ vec2 u=q.xy/q.w+g*.16; vec3 r=min(texture2D(tDiffuse,clamp(u,.002,.998)).rgb,vec3(1.7)); sk=mix(sk,r,.88*rf); }
  vec3 o=c*(.75+.5*n1(p*.5+fl*.4)); float al=1.;
  if(te>.5){ float a=n1(p*.55+uTm*.35),b=n1(p*.9-uTm*.28),z=pow(1.-abs(a-b),9.); o=mix(vec3(.05,.24,.36),vec3(.62,.93,1.),z*.7); al=mix(k*(.6+.36*z),.94,F*.85); }
  o=mix(o,sk,F); o+=faroles(w,R)*(.5+F); o+=uSunC*min(1.,pow(max(dot(R,uSunD),0.),420.)*.5+pow(max(dot(R,uSunD),0.),60.)*.05)*.55*(1.-te);
  o+=vec3(.75,.9,1.)*pow(max(dot(normalize(g+1e-4),vec2(.6,.8)),0.)*length(g)*2.6,2.)*.3;
  if(ca>.5){ float b=smoothstep(3.35,3.95,abs(w.z-44.)+ (n1(p*2.3+fl*2.)-.5)*.5); o=mix(o,cielo(vec3(0.,.4,.9))*.8+.08,b*.4); }
  o=mix(o,fc,smoothstep(40.,190.,d)); gl_FragColor=vec4(o,al);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const lista = [];
function lamina(geo, tipo, c, espejo) {
  const VS = tipo ? VS1 : VS1.replace('alza(modelMatrix*vec4(position,1.))', 'modelMatrix*vec4(position,1.)'); // el canal queda parejo aunque la ciudad suba
  const un = { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: new THREE.Matrix4() }, rf: { value: 0 }, tipo: { value: tipo }, k: { value: .46 }, c: { value: new THREE.Color(c) }, fc: { value: new THREE.Color() } }, sh = { name: 'agua', uniforms: un, vertexShader: VS, fragmentShader: FS }; let m;
  if (espejo) { m = new Reflector(geo, { textureWidth: 512, textureHeight: 512, clipBias: .003, multisample: 0, shader: sh }); const o = m.onBeforeRender; m.onBeforeRender = (r, s, cam) => { if (!m.on || cam.position.y < m.position.y || m.busy) return; m.busy = true; const L = [G.luz, G.water, G.halo, G.cienaga].filter(x => x && x !== m && x.visible); L.forEach(x => { x.visible = false; }); try { o.call(m, r, s, cam); } finally { L.forEach(x => { x.visible = true; }); m.visible = true; m.busy = false; } }; }
  else m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: un, vertexShader: VS, fragmentShader: FS }));
  const u = m.material.uniforms; Object.assign(u, U.agua()); u.fc.value = scene.fog.color; if (tipo === 1) { m.material.transparent = true; m.material.depthWrite = false; m.renderOrder = 2; } m.on = false; lista.push(m); scene.add(m); return m;
}
export function initAgua() {
  const v = G.water; v.removeFromParent(); G.water = lamina(new THREE.PlaneGeometry(224, 8), 0, '#2a5060', 1); G.water.rotation.x = -Math.PI / 2; G.water.position.set(0, NV.agua, 44); G.water.updateMatrixWorld();
  const a = G.agua3; a.removeFromParent(); G.agua3 = lamina(new THREE.CircleGeometry(19.6, 48), 1, '#0d3d5c', 1); G.agua3.rotation.x = -Math.PI / 2; G.agua3.position.copy(a.position); G.agua3.updateMatrixWorld();
  const P = [], I = []; for (const [x, z, r, y] of [...CIE.map(c => [...c, .085]), [0, 0, 4.28, .69]]) { const s = P.length / 3; P.push(x, y, z); for (let i = 0; i <= 28; i++) { const t = i / 28 * Math.PI * 2; P.push(x + Math.sin(t) * r, y, z + Math.cos(t) * r); if (i) I.push(s, s + i, s + i + 1); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); G.cienaga = lamina(g, 2, '#173a3c', 0);
  { // el río del valle y su laguna: el agua queda pareja aunque el fondo baje
    const P = [], B = [], F = [], I = [], M = 6, y = (n, x, z) => n - BAJO - alt(x, z); let lg = 0; RIO.forEach((q, i) => { if (i) lg += Math.hypot(q[0] - RIO[i - 1][0], q[1] - RIO[i - 1][1]); const a = RIO[Math.max(0, i - 1)], b = RIO[Math.min(RIO.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l, nz = (b[0] - a[0]) / l; for (let k = 0; k <= M; k++) { const u = k / M * 2 - 1, x = q[0] + nx * u * (ANCHO + .8), z = q[1] + nz * u * (ANCHO + .8); P.push(x, y(q[2], x, z), z); B.push(u); F.push(lg, 1); if (i && k && Math.hypot(q[0] - LAGO.x, q[1] - LAGO.z) > LAGO.r * .8) { const s = i * (M + 1) + k; I.push(s, s - 1, s - M - 1, s - 1, s - M - 2, s - M - 1); } } });
    const s0 = P.length / 3, W = 28; for (let j = 0; j <= 5; j++) for (let i = 0; i <= W; i++) { const a = i / W * Math.PI * 2, r = (LAGO.r + .8) * j / 5, x = LAGO.x + Math.sin(a) * r, z = LAGO.z + Math.cos(a) * r; P.push(x, y(LAGO.n, x, z) + .015, z); B.push(j / 5 * (rio(x, z)[0] < ANCHO + .3 ? .45 : .98)); F.push(r * 1.2 + Math.sin(a * 3), .3); if (j && i) { const s = s0 + j * (W + 1) + i; I.push(s, s - W - 1, s - 1, s - 1, s - W - 1, s - W - 2); } }
    const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); h.setAttribute('bo', new THREE.Float32BufferAttribute(B, 1)); h.setAttribute('fr', new THREE.Float32BufferAttribute(F, 2)); h.setIndex(I); const m = G.rio = lamina(h, 2, '#2b6672', 0), t = m.material; t.side = THREE.DoubleSide; m.frustumCulled = false;
    t.vertexShader = 'attribute float bo; attribute vec2 fr; varying float vB; varying vec2 vF;\n' + VS1.replace('void main(){', 'void main(){ vB=bo; vF=fr;');
    t.fragmentShader = 'varying float vB; varying vec2 vF;\n' + FS.replace('fl=vec2(uTm*.55*ca,uTm*.12);', 'fl=vec2(0.,-uTm*1.1*vF.y);').replace('  o=mix(o,fc,smoothstep(40.,190.,d));', '  { float e=abs(vB)+(n1(p*1.9+fl*1.2)-.5)*.42; float r=n1(vec2(vB*7.+n1(p*.6)*1.5,vF.x*.5-uTm*1.5*vF.y)); o+=vec3(.75,.9,.95)*(uSunC*.35+.1)*(smoothstep(.74,.98,e)*.8+smoothstep(.70,.86,r)*.3*vF.y); }\n  o=mix(o,fc,smoothstep(40.,190.,d));'); t.needsUpdate = true; }
}
// ---------- Ondas ----------
let ri = 0; const N = 8;
export function onda(x, z, a = .6) { U.rip.value[ri = (ri + 1) % N].set(x, z, G.time, a); }
G.onda = onda;
// ¿qué hay bajo los pies? 2 agua, 1 calle mojada
const pisa = p => { if (p.x > 250) return Math.hypot(p.x - TER.x, p.z - TER.z) < 19 ? 2 : 0; if (p.z > 500 && p.z < 900 && hondo(p.x, p.z) > .06) return 2; for (const [x, z, r] of CIE) if (Math.abs(p.z - z) < r && Math.hypot(p.x - x, p.z - z) < r) return 2; return U.wet.value > .15 ? 1 : 0; };
export function salpica(p, v = 1) { const k = pisa(p); if (!k) return 0; onda(p.x, p.z, Math.min(1.1, .5 * v + .15)); if (k === 2 || Math.random() < .5) { const n = k === 2 ? 5 : 2; for (let i = 0; i < n; i++) { const a = rand(0, 6.28), s = rand(.6, 1.6) * v; part({ x: p.x, y: .14, z: p.z, vx: Math.cos(a) * s, vz: Math.sin(a) * s, vy: rand(1.2, 2.4) * Math.min(1.4, v), g: 9, s: .09, s2: .02, l: .42, c: '#cfeaff', b: .9, a: .8 }); } } return k; }
const p0 = Player.prototype.pisada; Player.prototype.pisada = function () { const k = salpica(this.pos, this.wolf ? 1.8 : this.sp > 6 ? 1.35 : .9); if (k) sfx('splash', k === 2 ? .7 : .3); p0?.call(this); };
let et = 0, q0 = -1; const pl = V();
export function tickAgua(dt, focus, lamps) {
  const q = G.lv || 0, alto = q === 0 && !document.body.classList.contains('touch'); for (const m of lista) if (m.isReflector) { const c = G.cam.position, v = !alto ? 0 : m === G.water ? clamp((16 - Math.abs(c.z - 44)) / 5) : 1; m.on = v > .01; m.material.uniforms.rf.value = v; } // el espejo solo se dibuja cerca del canal
  const ins = focus.x > 250; G.agua3.visible = ins && Math.abs(focus.z - TER.z) < 60; G.cienaga.visible = !ins && (Math.hypot(focus.x - 78, focus.z - 645) < 80 || Math.hypot(focus.x, focus.z) < 110);
  G.rio.visible = !ins && focus.z > 430 && focus.z < 905; U.rain.value = G.wx?.r || 0; for (let i = 0; i < 5; i++) { const l = lamps[i], a = U.lampP.value[i]; if (l && l.l) { a.set(l.position.x, l.position.y, l.position.z, l.intensity); U.lampC.value[i].copy(l.color); } else a.w = 0; }
  et -= dt; if (et < 0) { et = .34; let n = 0; for (const e of G.ents) { if (e === G.p || !e.alive || e.hidden || e.y > .3 || e.sp < 1 || dist2(e.pos, focus) > 15) continue; const k = pisa(e.pos); if (k === 2 || k && Math.random() < .5) { salpica(e.pos, clamp(e.sp / 5, .5, 1.3) * Math.min(2, e.scale)); if (++n > 2) break; } } }
}
