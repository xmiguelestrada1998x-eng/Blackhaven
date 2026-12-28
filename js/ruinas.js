// La zona noble: la explosión del Cerrojo, las ruinas y la reconstrucción
import { THREE, G, V, U, TAU, Builder, worldMat, rand, clamp, lerp, pick, seeded, RUI } from './core.js'; import { ALT } from './valle.js';
import { scene, addCol, celda } from './world.js';
import { pon } from './natura.js';
import { part, smoke, burst, kick, addTemp, debris, crack, ringFx } from './fx.js';
import { sfx } from './audio.js';
import { estalla, haz, onda3, foco, destello, llama } from './magia.js';
export const EPI = { x: 79, z: 0 }, zona = (x, z) => x > 53.2 && x < 102.6 && z > -103 && z < 38.6 || x > 39 && x <= 53.2 && z < -55.5 && z > -103;
// círculo que Alarion y Ferrán ya levantaron
const HECHO = [66, 24, 27];
let rui = null, obra = null, prof = null, col = null, luces = null, est = 0;
const R = seeded(909), rr = (a, b) => a + R() * (b - a), pk = a => a[Math.floor(R() * a.length)];
const malla = b => { const m = new THREE.Mesh(b.geo(), worldMat); m.castShadow = m.receiveShadow = true; m.visible = false; scene.add(m); celda(m); return m; };
function haz2() { // escombros, vigas quemadas y la flor de vidrio donde reventó la magia
  const b = new Builder(), CL = ['#8f8d9c', '#a9a6b0', '#7f7d88', '#6b655f'], n = G.movil ? 80 : 150;
  // los escombros se amontonan en las calles de la zona, sin tapar el paso
  for (let i = 0; i < n; i++) { const c = pk([[74, -25, 2, 13], [84.6, -25, 1.6, 13], [74.4, 22, 1.4, 14], [82, 22, 1.4, 14], [64, 7.4, 9, 1.4], [92, 7.2, 9, 1.4], [64, -10.6, 9, 1.4], [94, -10.6, 8, 1.4], [79, -52, 8, 3], [70, -80, 2, 14], [91, -80, 3, 14], [47, -79, 6, 2.4], [56, -78, 2, 20], [64, -48, 8, 5]]), x = c[0] + rr(-1, 1) * c[2], z = c[1] + rr(-1, 1) * c[3], s = rr(.35, 1.25);
    if (i % 4 === 0) { b.at(x, 0, z, rr(0, 6)); b.box(rr(1.8, 3.6), .2, .22, 0, rr(.15, .7), 0, pk(['#241c18', '#33261f', '#1d1816']), { rz: rr(-.35, .35), tex: 2 }); b.base = null; } else if (i % 4 === 1) { b.at(x, 0, z, rr(0, 6)); b.box(s * 1.5, s * .9, s * .7, 0, s * .3, 0, pk(CL), { tex: 1, rz: rr(-.5, .5), rx: rr(-.4, .4) }); b.base = null; } else pon(b, 'ro' + (R() * 4 | 0), { x, y: -.15 * s, z, s: [s, s * rr(.6, 1), s], ry: rr(0, 6) }, { roca: pk(CL) }); }
  // esquinas que quedaron de pie, con el hueco de la ventana
  for (const [x, z, ry, h] of [[72.6, -12.6, 0, 5.2], [86.4, -37.4, 1.57, 6], [54.8, 35.6, 3.14, 4.6], [101.2, 9, 4.7, 5.6], [53, -58.4, 0, 5], [89.4, -67.4, 0, 9], [70.8, -93, 1.57, 7]]) { b.at(x, 0, z, ry); b.box(.5, h, .55, 0, h / 2, 0, '#9a98a6', { tex: 1 }); b.box(2.6, h * .42, .5, -1.4, h * .21, 0, '#9a98a6', { tex: 1 }); b.box(1.1, .36, .52, -.7, h * .72, 0, '#8f8d9c', { tex: 1, rz: .12 }); b.box(.5, h * .55, 1.9, 0, h * .27, -1.1, '#8f8d9c', { tex: 1 }); b.base = null; }
  // la flor de vidrio
  const X = EPI.x, Z = EPI.z; b.cyl(3.1, .16, X, .06, Z, '#2a2438', { seg: 18 }); for (let i = 0; i < 17; i++) { const a = i * 2.4, d = i < 1 ? 0 : .5 + (i % 5) * .42, h = i < 1 ? 4.6 : rr(1.3, 3.6) * (1.15 - d * .22), t = d * .3; b.cone(.24 + h * .07, h, X + Math.sin(a) * (d + t * h * .4), h * .46, Z + Math.cos(a) * (d + t * h * .4), pk(['#c9a8ff', '#e8dcff', '#a88cf0', '#ffd9a8']), { rx: Math.cos(a) * t, rz: -Math.sin(a) * t, seg: 5, glow: .55 }); }
  return malla(b); }
function hazObra() { // andamios, grúa y materiales alrededor de lo que se está levantando
  const b = new Builder(), M = '#7a5636', D = '#5a3f2a'; const andamio = (x, z, ry, w, h) => { b.at(x, 0, z, ry); for (let i = 0; i <= w; i += 2) for (const d of [0, 1.3]) b.cyl(.075, h, i - w / 2, h / 2, d, D, { seg: 6 }); for (let y = 2; y <= h; y += 2) { b.box(w + .4, .1, 1.5, 0, y, .65, M, { tex: 2 }); b.box(w + .3, .08, .08, 0, y + .9, 1.32, D); } b.box(.12, Math.hypot(h, w) * .9, .1, 0, h / 2, 1.36, D, { rz: Math.atan2(w, h) }); b.base = null; };
  andamio(63.5, -11.2, 0, 8, 6); andamio(94, -11.2, 0, 8, 6); andamio(73.4, 20, Math.PI / 2, 10, 6); andamio(82.4, 26, -Math.PI / 2, 8, 6); andamio(80, -61.6, 0, 10, 8); andamio(54.2, -68, Math.PI / 2, 8, 6);
  { b.at(88, 0, -46, .6); b.box(.5, 9, .5, 0, 4.5, 0, M, { tex: 2 }); b.box(.36, .36, 9, 0, 8.6, 2.2, M, { tex: 2 }); b.box(.2, 6, .2, 0, 6.4, 2.2, D, { rx: .9 }); b.cyl(.03, 4.4, 0, 6.3, 6.2, '#b09566', { seg: 5 }); b.box(1.3, .8, .9, 0, 3.8, 6.2, '#a9a6b0', { tex: 1 }); b.box(2.4, .3, 2.4, 0, .15, 0, D, { tex: 2 }); b.base = null; }
  for (const [x, z] of [[61, -8.4], [90, 8.6], [76, -44], [58, -52]]) for (let i = 0; i < 7; i++) b.box(1.1, .5, .6, x + (i % 3 - 1) * 1.2 + (i > 5 ? .5 : 0), .27 + (i / 3 | 0) * .52, z, ['#a9a6b0', '#b8b4be'][i % 2], { tex: 1, ry: .04 * (i % 3) }); for (const [x, z] of [[68, -8.8], [96, 8.4]]) for (let i = 0; i < 5; i++) b.box(4, .16, .3, x, .1 + i * .17, z + (i % 2) * .1, M, { tex: 2 });
  return malla(b); }
function sombras(on) { if (!prof) { prof = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); prof.onBeforeCompile = s => { s.uniforms.uRu = U.ru; s.uniforms.uRo = U.ro; s.uniforms.uAlt = ALT; s.vertexShader = RUI + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n { vec3 w=(modelMatrix*vec4(position,1.)).xyz; float k=ruK(w.xz); if(k>0.) transformed+=inverse(mat3(modelMatrix))*(ruY(w,k)-w); }'); }; }
  scene.traverse(m => { if (!m.isMesh || m.isInstancedMesh || m.material !== worldMat || !m.castShadow) return; const g = m.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); const c = g.boundingSphere; if (c.center.x + c.radius < 39 || c.center.x - c.radius > 103 || c.center.z - c.radius > 39) return; m.customDepthMaterial = on ? prof : undefined; }); }
// e: 0 como siempre · 1 recién destruida · 2 en obra
export function ruinas(e) { if (e && !rui) { rui = haz2(); obra = hazObra(); col = { x: EPI.x, z: EPI.z, r: 2.7, h: 3, off: true }; addCol(col); luces = G.lamps.filter(l => zona(l.pos.x, l.pos.z)); }
  if (e === est) return; est = e; G.ruN = e; U.ru.value.set(EPI.x, EPI.z, 400, e ? 1 : 0); U.ro.value.set(...(e === 2 ? HECHO : [0, 0, 0]), e ? 1 : 0); U.br.value = e === 1 ? 1 : 0; if (!rui) return; rui.visible = !!e; obra.visible = e === 2; col.off = !e; const h = l => e === 2 && Math.hypot(l.pos.x - HECHO[0], l.pos.z - HECHO[1]) < HECHO[2]; luces.forEach(l => { l.on = !e || h(l); }); sombras(!!e); }
// humo y fuego recién pasada la explosión
let ft = 0; export function tickRuinas(dt) { if (est !== 1) return; ft -= dt; if (ft > 0) return; ft = G.movil ? .16 : .08; const c = G.cam.position; for (let k = 0; k < 2; k++) { const x = rand(55, 101), z = rand(-98, 36); if (Math.hypot(x - c.x, z - c.z) > 120) continue; part({ x, y: rand(1, 3), z, vx: rand(.4, 1.2), vy: rand(1.4, 2.8), vz: rand(-.2, .3), s: rand(1.6, 3.2), s2: 6, l: rand(2.4, 3.6), c: pick(['#3a3440', '#4a4450', '#2a2630']) }, true); if (Math.random() < .35) llama(x, z, rand(1.4, 3), rand(.7, 1.3), rand(.7, 1.2)); } }

// ---------- La explosión vista desde la ciudad ----------
export async function reventon(wait, luz) { // deja la zona destruida
  ruinas(0); if (!rui) { ruinas(1); ruinas(0); } G.focus = V(62, 0, -14); G.shot = { p: V(-10, 30, 58), l: V(30, 26, -44), k: 1.2, f: 64, snap: 1 }; await wait(.1); luz(); await wait(1.1);
  // primero el palacio: la luz le sale por el techo
  const M = new THREE.MeshBasicMaterial({ color: new THREE.Color('#d9c2ff').multiplyScalar(2.6), transparent: true, opacity: 0, fog: false, depthWrite: false, blending: THREE.AdditiveBlending }), h1 = new THREE.Mesh(new THREE.CylinderGeometry(7, 11, 300, 18, 1, true), M); h1.position.set(0, 180, -235); sfx('latido', 1.8); kick(.4); if (G.wx) G.wx.ray = 1;
  addTemp(h1, 3.4, o => { const k = clamp(o.t / .25) * clamp((3.4 - o.t) / 1.6); M.opacity = .85 * k; h1.scale.set(.3 + k, 1, .3 + k); U.ro.value.w = clamp((o.t - .35) / 1.5) ** 1.6; if (Math.random() < .5) part({ x: rand(-45, 45), y: rand(34, 80), z: -228, vx: rand(-6, 6), vy: rand(4, 16), s: rand(4, 9), s2: 12, l: 1.6, c: pick(['#ffffff', '#c9a8ff', '#ffb84a']), b: 1.8 }); }, () => { h1.geometry.dispose(); M.dispose(); }); await wait(.4); sfx('boom', 1.6); sfx('trueno', 1.6); kick(.9); await wait(.8);
  // la magia corre por debajo de las calles
  const L = [[30, -112], [44, -92], [58, -76], [72, -58], [79, -40], [79, -22], [79, -6]]; for (const [x, z] of L) { crack(x, z, 9, '#c9a8ff', 6); burst(V(x, .5, z), 22, '#d9c2ff', { v: 9, vy: 8 }); foco(V(x, 2, z), '#c9a8ff', 22, .5, 2); haz(x, z, 1.6, 16, '#c9a8ff', .5); sfx('rock', .9); kick(.35); await wait(.13); } await wait(.22);
  // y revienta
  sfx('boom', 2); sfx('break', 1.8); sfx('trueno', 1.8); kick(1.5); G.hitstop = .1; const { x: X, z: Z } = EPI; rui.visible = true; estalla(V(X, 3, Z), '#e6d8ff', 26, 4); haz(X, Z, 9, 90, '#d9c2ff', 1.7); onda3(X, .4, Z, 78, '#ffe2b0', 1.7); onda3(X, .4, Z, 60, '#c9a8ff', 1.2); U.br.value = 1; U.ru.value.set(X, Z, 0, 1); let nx = 0;
  addTemp(new THREE.Group(), 2.6, o => { U.ru.value.z = 18 + o.t * 56; if (o.t > nx) { nx = o.t + (G.movil ? .09 : .05); const r = o.t * 50; for (let i = 0; i < 3; i++) { const a = rand(0, TAU), x = X + Math.sin(a) * r, z = Z + Math.cos(a) * r; if (!zona(x, z)) continue; debris(V(x, rand(2, 6), z), 5, pick(['#a9a6b0', '#3c4a66', '#8f8d9c']), 13, 2.4); smoke(V(x, 2, z), 5, '#5a5260', { r: 3, v: 9, s: 3.4 }); llama(x, z, rand(3, 6), rand(1.4, 2.4), .9); } } }); await wait(1.55);
  // desde la calle: la nube llega hasta la plaza
  G.shot = { p: V(27, 2.2, 5.4), l: V(70, 7, -3), k: 4, f: 56, snap: 1 }; kick(1); addTemp(new THREE.Group(), 1.7, o => { for (let i = 0; i < 7; i++) part({ x: 60 - o.t * 13 + rand(-4, 4), y: rand(.2, 7), z: rand(-11, 11), vx: -rand(12, 22), vy: rand(0, 3), vz: rand(-2, 2), s: rand(6, 9), s2: 15, l: 1.3, c: pick(['#5a5262', '#6d6570', '#413b48']) }, true); if (Math.random() < .3) debris(V(56, rand(2, 7), rand(-8, 8)), 3, '#a9a6b0', 12, 1.6); }); await wait(1.7);
  est = -1; ruinas(1); G.shot = { p: V(34, 27, 44), l: V(82, 1, -16), k: .5, f: 52, snap: 1 }; }
// reconstruir a la vista: el círculo crece y las casas se paran solas
export function levanta(dur, r1 = HECHO[2]) { U.br.value = 0; obra.visible = true; U.ro.value.set(HECHO[0], HECHO[1], 7, 1); let u = 0; addTemp(new THREE.Group(), dur, o => { const k = clamp(o.t / dur); U.ro.value.z = lerp(7, r1, k * k * (3 - 2 * k)); if (o.t > u) { u = o.t + .16; const a = rand(0, TAU), r = U.ro.value.z, x = HECHO[0] + Math.sin(a) * r, z = HECHO[1] + Math.cos(a) * r; if (zona(x, z)) { smoke(V(x, .4, z), 5, '#a08a70', { r: 1.4, v: 3 }); part({ x, y: 1, z, vy: 5, s: .8, l: .9, c: pick(['#ffb84a', '#e6ebf5']), b: 1.8 }); sfx('rock', .35, V(x, 0, z)); } } }); }
