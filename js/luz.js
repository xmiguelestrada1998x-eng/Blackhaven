// Luz que se ve en el aire: haces entre los árboles, por las ventanas y por el techo roto. Se apagan en calidad baja
import { THREE, G, V, U, rand, clamp, damp, seeded } from './core.js';
import { scene, arboles, cols, LOCK } from './world.js';
import { TAV, TER, SAL } from './mundo3.js';
import { part } from './fx.js';
const H = []; let M = null, S = null; const D = V(), tC = new THREE.Color();
// un haz: punto donde toca el piso, dirección hacia la luz (nada: sigue al sol), ancho, largo, fuerza, color (nada: el del sol) y zona
const haz = (x, y, z, d, w, l, f, c, zona) => H.push({ p: V(x, y, z), d, w, l, f, c, zona });
export function initLuz() {
  const R = seeded(77), rr = (a, b) => a + R() * (b - a);
  for (const [x, z, s, dead] of arboles) { if (z < 400 || dead && R() < .5) continue; for (let j = 0; j < 2; j++) { const a = rr(0, 6.28), r = rr(1.8, 5); haz(x + Math.sin(a) * r, 0, z + Math.cos(a) * r, null, rr(.7, 1.9), rr(8, 12) * Math.min(1.3, s), rr(.6, 1), null, 'aire'); } }
  for (const c of cols) if (c.r != null && c.z > 910 && c.x < 200 && c.h > 13 && c.r < 6) { const a = rr(0, 6.28), r = c.r + rr(1, 4); haz(c.x + Math.sin(a) * r, 0, c.z + Math.cos(a) * r, null, rr(.8, 2), rr(9, 13), rr(.6, 1), null, 'aire'); }
  { const d = V(.5, .8, .35).normalize(); for (let i = 0; i < 13; i++) { const a = i / 13 * 6.283 + .2, r = 6 + (i * 5 % 9); haz(SAL.x + Math.sin(a) * r, 0, SAL.z + Math.cos(a) * r, d, rr(1.3, 2.6), 15, rr(.55, 1), '#ffd6a0', 'salon'); } }
  for (let i = 0; i < 6; i++) { const a = (i * 6 + 3) / 36 * 6.283, d = V(Math.sin(a) * .8, .62, Math.cos(a) * .8).normalize(); haz(TER.x + Math.sin(a) * 9.5, .1, TER.z + Math.cos(a) * 9.5, d, 2.1, 11.5, .9, '#7fdcff', 'termas'); }
  for (const [x, z] of [[-6, 3.4], [6, 3.4], [0, 6]]) haz(TAV.x + x, 0, TAV.z + z, V(x * .03, .7, .62).normalize(), 1.7, 8, .55, '#ffc27a', 'taberna');
  { const d = V(-.4, .8, .45).normalize(); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283, r = i ? 5 + (i * 3 % 7) : 1; haz(LOCK.x + Math.sin(a) * r, 0, LOCK.z + Math.cos(a) * r, d, rr(1.6, 3.4), 20, rr(.6, 1), '#d9ccff', 'cerrojo'); } }
  const g = new THREE.InstancedBufferGeometry(), n = H.length, a = { p: [], d: [], s: [], c: [] }; g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  for (const h of H) { a.p.push(h.p.x, h.p.y, h.p.z); a.d.push(...(h.d ? [h.d.x, h.d.y, h.d.z] : [0, 0, 0])); a.s.push(h.w, h.l, h.f, R() * 40); tC.set(h.c || '#000'); a.c.push(tC.r, tC.g, tC.b); }
  g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(a.p), 3)); g.setAttribute('aD', new THREE.InstancedBufferAttribute(new Float32Array(a.d), 3)); g.setAttribute('aS', new THREE.InstancedBufferAttribute(new Float32Array(a.s), 4)); g.setAttribute('aC', new THREE.InstancedBufferAttribute(new Float32Array(a.c), 3)); g.instanceCount = n;
  S = { t: U.time, kA: { value: 0 }, kI: { value: 0 }, sd: U.sunD, sc: { value: new THREE.Color() } };
  M = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: S,
    vertexShader: `attribute vec3 aP,aD,aC; attribute vec4 aS; uniform vec3 sd,sc; uniform float kA,kI; varying vec2 u; varying vec3 c; varying float f,ph;
      void main(){ float s=step(dot(aD,aD),.01); vec3 P0=aP+vec3(0.,altura(aP.xz),0.); vec3 d=normalize(mix(aD,vec3(sd.x,max(sd.y,.42),sd.z),s)); vec3 m=P0+d*aS.y*.45; float ds=distance(cameraPosition.xz,m.xz); vec3 b=P0+d*aS.y*position.y; vec3 lado=cross(d,cameraPosition-b); lado/=max(length(lado),.001);
        float mu=dot(normalize(m-cameraPosition),d); f=aS.z*mix(kI,kA,s)*(.42+1.1*pow(max(mu,0.),2.5))*(1.-smoothstep(34.,58.,ds)); u=vec2(position.x,position.y); ph=aS.w; c=mix(aC,sc,s); b+=lado*position.x*aS.x*mix(1.2,.72,position.y); if(f<.004) b=vec3(0.,-900.,0.);
        vec4 p=viewMatrix*vec4(b,1.); f*=smoothstep(1.2,5.5,-p.z); gl_Position=projectionMatrix*p; }`,
    fragmentShader: `uniform float t; varying vec2 u; varying vec3 c; varying float f,ph; float h(float n){ return fract(sin(n)*43758.5); } float n1(float x){ float i=floor(x),q=fract(x); q=q*q*(3.-2.*q); return mix(h(i),h(i+1.),q); }
      void main(){ float x=1.-u.x*u.x; float s=n1(u.x*3.2+ph+t*.05)*.6+n1(u.x*8.+ph*2.-t*.08)*.4; float a=x*x*(.25+.95*s)*smoothstep(0.,.1,u.y)*(1.-smoothstep(.45,1.,u.y)); gl_FragColor=vec4(c*a*f,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }` })); M.frustumCulled = false; M.renderOrder = 4; scene.add(M); G.luz = M;
}
// brillo por ambiente al aire libre
const AIRE = { alba: .5, tarde: .4, ocaso: .55, tardeC: .5, bosque: .42, luna: .75, noche: .5, final: .5, calma: .4 }, DENTRO = { salon: .6, salon2: .22, termas: .3, taberna: .26, dragon: .36, calma: .3 };
let mt = 0, en = '', eD = V(9, 9, 9);
// un haz al aire libre solo existe si llega al piso sin atravesar copas ni colinas
function despeja() { const at = M.geometry.attributes.aS; const d = D.set(U.sunD.value.x, Math.max(U.sunD.value.y, .42), U.sunD.value.z).normalize(); H.forEach((h, i) => { if (h.d) return; let ok = 1; for (let k = 0; k < 6 && ok; k++) { const t = k / 5 * h.l * .85, x = h.p.x + d.x * t, y = d.y * t, z = h.p.z + d.z * t; for (const [X, Z, s, dead] of arboles) if (!dead && Math.abs(x - X) < 6 && Math.hypot(x - X, z - Z) < 1.5 * s + h.w && y > 1.8 * s && y < 5.4 * s) { ok = 0; break; } if (ok) for (const c of cols) if (c.r != null && !c.off && Math.abs(x - c.x) < c.r + 2 && y < c.h && Math.hypot(x - c.x, z - c.z) < c.r * (c.h > 13 && c.r < 6 ? 1 : 1.25) + h.w * .7) { ok = 0; break; } } at.setZ(i, ok ? h.f : 0); }); at.needsUpdate = true; }
export function tickLuz(dt, focus) {
  if (!M) return; const q = G.lv || 0, ins = focus.x > 250, r = G.wx?.r || 0; let ki = 0; if (ins) { ki = DENTRO[G.env] || 0; if (focus.z > 600 && !G.ruina?.visible) ki = 0; }
  const off = q > 2; S.kA.value = damp(S.kA.value, off || ins ? 0 : (AIRE[G.env] ?? .3) * (1 - r), 2, dt); S.kI.value = damp(S.kI.value, off ? 0 : ki * (G.movil ? .5 : 1), 3, dt); M.visible = !off && S.kA.value + S.kI.value > .01; if (!M.visible) return;
  S.sc.value.copy(U.sunC.value).multiplyScalar(.55); tC.copy(U.hor.value); S.sc.value.lerp(tC, .18);
  if (!ins && focus.z > 400 && eD.distanceTo(U.sunD.value) > .06) { eD.copy(U.sunD.value); despeja(); }
  // polvo que flota dentro del haz más cercano
  mt -= dt; if (mt < 0 && !G.ui) { mt = .16; const h = H[Math.floor(rand(0, H.length))]; let b = null, bd = 13; for (let i = 0; i < 40; i++) { const k = H[(Math.floor(rand(0, H.length)) + i) % H.length], d = Math.hypot(k.p.x - focus.x, k.p.z - focus.z); if (d < bd && (k.zona !== 'cerrojo' || G.ruina?.visible) && (k.d || eD.y < 5)) { bd = d; b = k; } } if (b) { D.copy(b.d || U.sunD.value); D.y = Math.max(D.y, .42); D.normalize(); const l = rand(.4, 3.6) / D.y; part({ x: b.p.x + D.x * l + rand(-.5, .5) * b.w, y: b.p.y + D.y * l, z: b.p.z + D.z * l + rand(-.5, .5) * b.w, vx: rand(-.1, .1), vy: rand(-.05, .12), vz: rand(-.1, .1), s: .055, s2: .03, l: rand(2, 3.6), c: b.c || '#fff0d0', b: 1.1, a: .7 }); } }
}
