// Naturaleza y objetos hechos en Blender: árboles que se mecen, rocas y piezas sueltas para el escenario
import { THREE, G, V, U, conMagia, Builder, seeded, conRuina, RUI } from './core.js'; import { conAlt } from './valle.js';
import { PAISAJE } from './paisaje.js';
import { abrir } from './abrir.js';
const PZ = abrir(PAISAJE), K = 1 / 1200, C = new THREE.Color(), M4 = new THREE.Matrix4(), N3 = new THREE.Matrix3(), v = V(), E = new THREE.Euler(), Q = new THREE.Quaternion(), S = V(), P = V();
// colores por papel; tex: textura del material del mundo (0 lisa, 2 madera)
const PAL = { pied: '#9a968d', pied2: '#7f7b76', pied3: '#aaa59b', roca: '#857e74', luna: '#c4cad6', runa: '#a8c4ff', moneda: '#e0b44a', moneda2: '#b9c0c8', gema: '#8a8f9c', tronco: '#5f4532', rama: '#5a4030', tabla: '#7d5a3a', tabla2: '#5a3f2a', fierro: '#2e2c33', farol: '#ffb54d', cuerda: '#a08a5c', hiedra: '#5c7a34', tela: '#b9a47c', mimbre: '#a9824a', mimbre2: '#86632f', pan: '#c98f4a', barro: '#a8623f', heno: '#bf9a48', tallo: '#5d7a3c', flor: '#e8dcc0', flor2: '#d25a5a', flor3: '#e0b44a', cera: '#efe5cc', llama: '#ffb04a', carbon: '#2a2523', brasa: '#ff6a2a', letra: '#7a5836', letra2: '#4a3426', oro: '#e2b45c', gato: '#6d6460', ojo: '#d8e86a', nariz: '#c98a83', plu: '#8d93a3', plu2: '#a5abba', pico: '#c98a5a', hoja: '#ffffff', hoja2: '#ffffff' }, MAD = { tabla: 2, tabla2: 2 };
const pos = (o, m) => { m.compose(P.set(o.x || 0, o.y || 0, o.z || 0), Q.setFromEuler(E.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ')), Array.isArray(o.s) ? S.set(...o.s) : S.setScalar(o.s || 1)); return m; };
// agrega una pieza a un constructor. col: cambia colores por papel (nada: no se dibuja); glow: brillo por papel
export function pon(b, n, o = {}, col = {}, lig = 0) { if (n.indexOf('.') < 0) n += '.a'; pos(o, M4); if (b.base) M4.premultiply(b.base); N3.getNormalMatrix(M4); for (const q of PZ[lig]) { if (q.g !== n) continue; const c = q.r in col ? col[q.r] : PAL[q.r]; if (!c) continue; const [cc, gl] = Array.isArray(c) ? c : [c, q.luz]; C.set(cc); const s0 = b.p.length / 3, tx = o.tex ?? MAD[q.r] ?? 0;
  for (let i = 0; i < q.n; i++) { v.set(q.P[i * 3] * K, q.P[i * 3 + 1] * K, q.P[i * 3 + 2] * K).applyMatrix4(M4); b.p.push(v.x, v.y, v.z); v.set(q.N[i * 3], q.N[i * 3 + 1], q.N[i * 3 + 2]).applyMatrix3(N3).normalize(); b.n.push(v.x, v.y, v.z); b.o.push(v.x, v.y, v.z); const h = i * 4; b.c.push(C.r * q.C[h] / 128, C.g * q.C[h + 1] / 128, C.b * q.C[h + 2] / 128); b.f.push(gl, gl ? 0 : tx); b.e.push(0, 0, 0, 0); b.si.push(0, 0, 0, 0); b.sw.push(1, 0, 0, 0); } for (const i of q.I) b.ix.push(s0 + i); } return b; }
export const suelta = (n, col, o) => pon(new Builder(), n, o, col).geo();
// ---------- hojas: se mecen, dejan pasar luz y se abren si la cámara queda encima ----------
export const hojaMat = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
hojaMat.onBeforeCompile = s => { conAlt(s); conRuina(s); s.uniforms.uT = U.time; s.uniforms.uW = U.wind; s.uniforms.uSD = U.sunD; s.uniforms.uSC = U.sunC;
  s.vertexShader = RUI + 'attribute vec2 aFx; varying float vH; varying vec3 vWp; uniform float uT,uW;\n' + s.vertexShader.replace('#include <color_vertex>', 'vH=step(6.5,aFx.y); vColor=color;\n#ifdef USE_INSTANCING_COLOR\n vColor*=mix(vec3(1.),instanceColor,vH);\n#endif').replace('#include <begin_vertex>', `vec3 transformed=position; vec4 w0=vec4(position,1.);
#ifdef USE_INSTANCING
 w0=instanceMatrix*w0;
#endif
 w0=modelMatrix*w0; float rk=0.;
#ifdef USE_INSTANCING
 rk=ruK((modelMatrix*instanceMatrix[3]).xz); if(rk>0.){ vColor*=mix(1.,.22,rk); }
#endif
 float f=w0.x*.35+w0.z*.27; float al=max(0.,position.y-1.)*.02; transformed.x+=(sin(uT*1.1+f)*.6+sin(uT*2.3+f*2.1)*.4)*al*uW; transformed.z+=cos(uT*.9+f)*al*.7*uW; transformed+=normal*vH*sin(uT*3.1+position.x*4.+position.y*3.+f)*.028*uW; if(rk>0.) transformed*=vec3(1.-vH*rk,1.-rk*.35-vH*rk*.65,1.-vH*rk); vWp=w0.xyz+vec3(0.,altura(w0.xz),0.);`);
  s.fragmentShader = 'varying float vH; varying vec3 vWp; uniform vec3 uSD,uSC;\n' + s.fragmentShader.replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;').replace('#include <color_fragment>', `#include <color_fragment>
 float dc=length(vViewPosition); if(dc<3.4*(.3+vH)){ vec2 g=floor(gl_FragCoord.xy*.5); if(fract(sin(dot(g,vec2(12.98,78.2)))*43758.5)>smoothstep(.7,3.4,dc)) discard; }`).replace('#include <emissivemap_fragment>', 'if(vH>.5){ vec3 E=normalize(vWp-cameraPosition); totalEmissiveRadiance+=vColor.rgb*uSC*pow(max(dot(E,uSD),0.),3.)*.42*vec3(1.1,1.,.4); }'); conMagia(s); };
hojaMat.customProgramCacheKey = () => 'hoja2';
const VERDE = { a: ['#6f8f45', '#8a9a48', '#557a46', '#c07a38'], pi: ['#37593f', '#42664a', '#2f4d3b'], mat: ['#5f7f3f', '#6f8f45'] };
export const plantas = []; // { k, x, z, s, ry, c }
export function planta(k, x, z, s, ry, c, y = 0) { plantas.push({ k, x, z, s, ry, c, y }); }
let L = null, lx = 1e9, lz = 1e9, llv = -1;
const geoV = (k, lig) => { const b = new Builder(); pon(b, k + '.a', { tex: 0 }, {}, lig); let i = 0; for (const q of PZ[lig]) if (q.g === k + '.a') { const h = q.r[0] === 'h' ? 7 : 0; for (let j = 0; j < q.n; j++, i++) if (h) { b.f[i * 2 + 1] = 7; } } return b.geo(); };
export function siembra(scene) { L = {}; const by = {}; for (const p of plantas) (by[p.k] ||= []).push(p); for (const k in by) { const a = by[k], mk = lig => { const m = new THREE.InstancedMesh(geoV(k, lig), hojaMat, a.length); m.frustumCulled = false; m.castShadow = !lig; m.receiveShadow = !lig; m.count = 0; m.setColorAt(0, C.set('#fff')); scene.add(m); return m; }; for (const p of a) { p.m = pos({ x: p.x, y: p.y, z: p.z, ry: p.ry, s: p.s }, new THREE.Matrix4()); p.cc = new THREE.Color(p.c || '#fff'); } L[k] = { a, n: mk(0), f: mk(1) }; } }
export function tickNatura(f) { if (!L) return; const q = G.lv || 0; if (Math.hypot(f.x - lx, f.z - lz) < 3 && q === llv) return; lx = f.x; lz = f.z; llv = q; const R1 = (G.movil ? [0, 0, 14, 10, 0] : [48, 40, 28, 16, 0])[q] ** 2, R2 = (G.movil ? [0, 0, 95, 80, 65] : [175, 160, 130, 105, 85])[q] ** 2; for (const k in L) { const { a, n, f: F } = L[k]; let i = 0, j = 0; for (const p of a) { const d = (p.x - lx) ** 2 + (p.z - lz) ** 2; if (d > R2) continue; if (d < R1) { n.setMatrixAt(i, p.m); n.setColorAt(i++, p.cc); } else { F.setMatrixAt(j, p.m); F.setColorAt(j++, p.cc); } } n.count = i; F.count = j; n.visible = i > 0; F.visible = j > 0; for (const m of [n, F]) { m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; } } }
