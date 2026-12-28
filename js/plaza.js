// La fuente del Primigenio: la estatua cambia con la historia
import { THREE, G, V, U, TAU, Builder, worldMat, clamp, damp, rand } from './core.js';
import { pon, suelta } from './natura.js';
import { scene, celda } from './world.js';
import { part } from './fx.js';
export function plazaBase(b) { const o = { tex: 0 }; pon(b, 'est.taza', o); pon(b, 'est.pedestal', o); pon(b, 'est.monedas', o); }
const E = {}; let est = -1, gl = 0;
const CH = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { t: U.time, s: { value: new THREE.Color() } }, vertexShader: 'varying vec2 u; varying float d; void main(){ u=uv; vec4 m=modelViewMatrix*vec4(position,1.); d=-m.z; gl_Position=projectionMatrix*m; }', fragmentShader: `uniform float t; uniform vec3 s; varying vec2 u; varying float d; float h(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
  void main(){ float k=n(vec2(u.x*7.,u.y*3.4-t*4.6))*.6+n(vec2(u.x*15.,u.y*7.-t*7.))*.4; float a=smoothstep(.0,.25,u.x)*smoothstep(1.,.75,u.x); a*=mix(.75,smoothstep(.3,.6,k),smoothstep(.1,1.,u.y)); vec3 c=mix(s*vec3(.62,.86,.98)+.05,vec3(1.),smoothstep(.55,.8,k)*.8); gl_FragColor=vec4(c,a*.72); 
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }` });
export function initPlaza() {
  const mk = (g, cast = true) => { const m = new THREE.Mesh(g, worldMat); m.castShadow = cast; m.receiveShadow = true; m.visible = false; scene.add(m); celda(m); return m; }, Y = 2.8, o = { y: Y - .05, tex: 0, s: 1.2 };
  E.ent = mk(suelta('est.entera', {}, o)); E.rota = mk(suelta('est.rota', {}, o)); E.trozos = mk(suelta('est.trozos', {}, { tex: 0 })); E.gema = new THREE.Mesh(suelta('est.gema', { gema: '#ffffff' }, o), new THREE.MeshBasicMaterial({ color: '#8a8f9c' })); scene.add(E.gema);
  // chorros: caen de las cinco cabezas a la taza
  const P = [], I = [], uv = []; for (let i = 0; i < 5; i++) { const a = Math.PI / 5 + i * TAU / 5, r0 = 2.6, y0 = 1.8, s0 = P.length / 3; for (let j = 0; j <= 10; j++) { const t = j / 10, r = r0 + t * .95, y = y0 - t * t * 1.22, w = .11 + t * .1; for (const q of [-1, 1]) { P.push(Math.sin(a) * r + Math.cos(a) * w * q, y, Math.cos(a) * r - Math.sin(a) * w * q); uv.push(q * .5 + .5, t); } if (j < 10) { const k = s0 + j * 2; I.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(I); E.agua = new THREE.Mesh(g, CH); E.agua.renderOrder = 2; scene.add(E.agua);
  // ofrendas del Acto I: flores y velas al pie
  { const b = new Builder(); for (let i = 0; i < 17; i++) { const a = i * 2.4 + .4, r = 5.75 + (i % 3) * .28; if (i % 3 === 2) pon(b, 'ob.vela', { x: Math.sin(a) * r, z: Math.cos(a) * r, s: 1 + (i % 2) * .4 }); else pon(b, 'ob.flores', { x: Math.sin(a) * r, z: Math.cos(a) * r, ry: i, s: .9 }, { flor: ['#e8dcc0', '#c9b0e0', '#e8dcc0'][i % 3], tela: ['#b9a47c', '#8a5a6a'][i % 2] }); } E.flores = mk(b.geo()); }
  // grietas encendidas del Acto III
  { const M = E.ent.geometry, m = new THREE.Mesh(M, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, uniforms: { t: U.time }, vertexShader: 'varying vec3 p; void main(){ p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: `uniform float t; varying vec3 p; vec3 h(vec3 q){ q=fract(q*vec3(.1031,.1030,.0973)); q+=dot(q,q.yxz+33.33); return fract((q.xxy+q.yxx)*q.zyx); }
    void main(){ vec3 q=p*1.05+vec3(sin(p.y*2.3),sin(p.z*1.9),sin(p.x*2.1))*.22, c=floor(q), f=fract(q); float a=9.,b=9.; for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){ vec3 g=vec3(x,y,z); float d=length(g+h(c+g)-f); if(d<a){b=a;a=d;}else if(d<b)b=d; } float e=b-a; float k=1.-smoothstep(.008,.045,e); float hal=1.-smoothstep(.0,.2,e); vec3 col=vec3(.62,.75,1.)*(1.7+.6*sin(t*2.+p.y)); gl_FragColor=vec4(col*(k+hal*.16),max(k,hal*.3)); }` })); m.visible = false; celda(m); E.gri = m; scene.add(m); }
}
// 0: entera, con ofrendas; 1: entera; 2: agrietada y encendida; 3: rota
function estado() { const S = G.S; if (!S) return 0; if (S.done.a3palacio) return 3; if (S.flags.a3) return 2; return S.act === 2 ? 1 : 0; }
export function tickPlaza(dt, f) { if (!E.ent) return; const cerca = Math.abs(f.x) < 160 && f.z < 200 && f.z > -200, e = estado(); if (e !== est) { est = e; E.ent.visible = e < 3; E.rota.visible = E.trozos.visible = e === 3; E.flores.visible = e === 0; E.gri.visible = e === 2; E.gema.visible = e < 3; E.agua.visible = e < 2; }
  if (!cerca) return; CH.uniforms.s.value.copy(U.sky.value); if (est === 2) { gl = 1.4 + Math.sin(G.time * 2) * .35; E.gema.material.color.setRGB(gl * .8, gl * .95, gl * 1.25); } else E.gema.material.color.set('#555a66');
  if (est < 2 && Math.hypot(f.x, f.z) < 40 && Math.random() < dt * 14) { const a = Math.PI / 5 + (Math.random() * 5 | 0) * TAU / 5; part({ x: Math.sin(a) * 3.5 + rand(-.2, .2), y: .68, z: Math.cos(a) * 3.5 + rand(-.2, .2), vx: rand(-.4, .4), vy: rand(.6, 1.3), vz: rand(-.4, .4), g: 5, s: .09, s2: .03, l: .4, c: '#dff0ff', a: .7 }); } }
