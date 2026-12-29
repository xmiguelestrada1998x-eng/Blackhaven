// Cámara de los diálogos: busca un ángulo donde se vea la cara de quien habla y la sigue
import { THREE, G, V, clamp, damp, angDiff, dist2 } from './core.js';
import { solid, scene } from './world.js'; import { tapa } from './suave.js';
const H = V(), Q = V(), D = V(), R = new THREE.Raycaster(); let bv = 0;
const cross = (a, b, c) => (b.x - a.x) * (c.z - a.z) - (b.z - a.z) * (c.x - a.x);
const bear = (a, b) => Math.atan2(b.x - a.x, b.z - a.z);
export function headOf(e, out) { const g = e.rig.group; g.position.set(e.pos.x, e.y + (e.sink || 0), e.pos.z); g.rotation.y = e.yaw; g.updateMatrixWorld(true); return e.rig.point('head', 0, .1, .04, out); }
// ¿qué hay entre la cámara y la cara?
function blocked(p, h, e, soft) { const dx = p.x - h.x, dy = p.y - h.y, dz = p.z - h.z, l = Math.hypot(dx, dz), n = Math.ceil(l / .2); let c = 0;
  if (solid(p.x, p.z, p.y, .25)) c += 12; for (let i = 2; i < n; i++) if (solid(h.x + dx * i / n, h.z + dz * i / n, h.y + dy * i / n, .1)) { c += 10; break; }
  for (const o of G.ents) { if (o === e || o.hidden || o.down || o.gone || o.dead) continue; const t = ((o.pos.x - h.x) * dx + (o.pos.z - h.z) * dz) / (l * l); if (t < .06 || t > 1.12) continue; const k = o.rig.scale; if (h.y + dy * t > o.y + 1.95 * k || h.y + dy * t < o.y) continue; const d = Math.hypot(h.x + dx * t - o.pos.x, h.z + dz * t - o.pos.z), m = (o === G.p ? .5 : .36) * k + .12; if (d < m) c += o === G.p ? 6 : (1 - t) * l < 2.2 ? 1.5 : 7; else if (o === G.p && d < m + .2) c += soft ? 0 : 1; }
  return c; }
let still = null, stT = -9; function props() { if (still && G.time - stT < 2) return still; stT = G.time; still = []; scene.traverseVisible(o => { if (o.isMesh && !o.isSkinnedMesh && !o.material.transparent && !o.material.isShaderMaterial && o.material.side !== THREE.BackSide) still.push(o); }); return still; }
function sees(p, h) { D.copy(h).sub(p); const l = D.length(); R.set(p, D.normalize()); R.near = .02; R.far = l - .3; return !tapa(R, props()); }
const place = (h, yaw, c, out) => out.set(h.x + Math.sin(yaw + c.a) * c.d, Math.max(h.y - .62, h.y + c.h, .4), h.z + Math.cos(yaw + c.a) * c.d);
// plano de la cara: o es a quién le habla
export function faceShot(e, o, a = {}) { const s = e.rig.scale, same = G.shot?.face === e ? G.shot : null; let yaw = e.yaw; if (o && o !== e && dist2(o.pos, e.pos) > .35) yaw = bear(e.pos, o.pos); e.yaw = yaw; headOf(e, H); const ax = o && o !== e, L = [], big = s > 1.25 ? 1 : 0, kn = e.kneel ? -.4 : big ? -.22 * s : -.02;
  for (const d of a.wide ? [3.4, 2.9, 2.4] : [2.15, 1.85, 2.5, 1.6]) for (const t of [.36, .24, .5, .66, .1, .85]) for (const sg of [1, -1]) { const c = { a: t * sg, d: d * Math.max(1, s * .92) * (innerWidth < innerHeight ? 1.25 : 1), h: kn + (a.low ? -a.low : 0) }; place(H, yaw, c, Q); let v = blocked(Q, H, e) + Math.abs(t - .36) * 2.2 + Math.abs(d - (a.wide ? 3.4 : 2.15)) * .8; if (same && Math.abs(same.c.a - c.a) < .01) v -= .8; if (ax && G.shot) { const q = cross(e.pos, o.pos, G.cam.position), w = cross(e.pos, o.pos, Q); if (q * w < 0) v += .4; } L.push([v, c]); }
  L.sort((x, y) => x[0] - y[0]); let c = L[0][1]; for (let i = 0; i < 6; i++) { place(H, yaw, L[i][1], Q); if (sees(Q, H)) { c = L[i][1]; break; } }
  place(H, yaw, c, Q);   G.spk = e; G.shot = { face: e, to0: o, o: a, c, yaw, h: H.clone(), p: Q.clone(), l: V(), k: 9, t: 0, at: e.pos.clone(), snap: !same }; aim(G.shot); return G.shot; }
function aim(s) { const c = s.c, z = c.d * (1 - .05 * Math.min(1, s.t / 7)); place(s.h, s.yaw, { a: c.a, h: c.h, d: z }, s.p); const low = innerHeight < 520 ? .3 : .16; s.l.set(s.h.x, s.h.y - Math.tan(.3665) * z * low, s.h.z); }
// cada cuadro: la cara sigue en el plano aunque el personaje camine, se agache o gire
export function track(dt) { const s = G.shot; if (!s) return; const e = s.face || s.who; if (!e || e.gone || G.ui) return; s.t = (s.t || 0) + dt;
  if (s.face) { const walk = e.sp > .7 || e.state === 'atk' || e.dead; if (walk) s.yaw += angDiff(s.yaw, e.yaw) * (1 - Math.exp(-3 * dt)); else if (!e.down) e.yaw = s.yaw;
    headOf(e, H); if (H.distanceTo(s.h) > 1.6) s.h.copy(H); const k = 1 - Math.exp(-(walk ? 12 : 5) * dt); s.h.lerp(H, k); if (dist2(e.pos, s.at) > 1.1 || s.t > .4 && !s.chk && (s.chk = 1) && blocked(s.p, s.h, e, 1) > 5) { const t = s.t, d = s.yaw; const n = faceShot(e, walk ? null : s.to0, s.o); if (walk) n.yaw = d; n.t = t; n.snap = false; n.chk = 1; return; } aim(s); G.hideP = e !== G.p && inWay(G.cam.position, s.h); return; }
  // plano fijo: si la cara se sale, pasa al plano de la cara
  G.hideP = false; if (s.t < .5) { bv = 0; return; } headOf(e, H); D.copy(G.cam.position).sub(H); const d = D.length(), ang = Math.abs(angDiff(e.yaw, Math.atan2(D.x, D.z))); Q.copy(H).project(G.cam); const bad = ang > 1.15 || d > 5.6 * Math.max(1, e.rig.scale) || Q.z > 1 || Math.abs(Q.x) > .8 || Q.y > .85 || Q.y < -.3; bv = bad ? bv + dt : 0; if (bv > .2) { bv = 0; faceShot(e, s.to0, s.o || {}); } }
function inWay(p, h) { const g = G.p, dx = p.x - h.x, dz = p.z - h.z, l2 = dx * dx + dz * dz, t = ((g.pos.x - h.x) * dx + (g.pos.z - h.z) * dz) / l2; return t > .05 && t < 1.1 && Math.hypot(h.x + dx * t - g.pos.x, h.z + dz * t - g.pos.z) < .5 && !g.down; }
