// Movimientos: animaciones de Quaternius mezcladas por capas (caminar, brazos, golpes, reacciones)
import { THREE, G, clamp } from './core.js'; import { infla } from './abrir.js'; import { MOV_H, MOV_B, MOV_D } from './movs_datos.js';
export const HN = MOV_B, NH = HN.length, IH = Object.fromEntries(HN.map((n, i) => [n, i]));
const C = {}; { const nf = MOV_H.reduce((a, h) => a + h[2], 0), nc = NH * 4, B = infla(Uint8Array.from(atob(MOV_D), c => c.charCodeAt(0)), nf * (nc + 3) * 2), S = new Int16Array(B.buffer, 0, nf * (nc + 3)), Q = new Float32Array(nf * nc), T = new Float32Array(nf * 3);
  for (let c = 0; c < nc; c++) { let a = 0; for (let f = 0; f < nf; f++) { a = (a + S[c * nf + f]) << 16 >> 16; Q[f * nc + c] = a / 32767; } } for (let c = 0; c < 3; c++) for (let f = 0; f < nf; f++) T[f * 3 + c] = S[nc * nf + c * nf + f] / 8000;
  let o = 0; for (const [n, dur, k, raiz] of MOV_H) { C[n] = { n, dur, k, raiz: Math.abs(raiz), Q: Q.subarray(o * nc, (o + k) * nc), T: T.subarray(o * 3, (o + k) * 3), loop: n.includes('Loop') }; o += k; } }
export const CLIPS = C;
// postura de trabajo: 17 giros + desplazamiento de la cadera
export const pose = () => { const p = new Float32Array(NH * 4 + 3); for (let i = 0; i < NH; i++) p[i * 4 + 3] = 1; return p; };
const NC = NH * 4;
// lee un movimiento en el segundo t
export function lee(out, c, t) { const m = c.k - 1; let f = t / c.dur * m; if (c.loop) { f %= m; if (f < 0) f += m; } else f = clamp(f, 0, m); const i = Math.min(f | 0, m - 1), u = f - i, A = i * NC, B = A + NC, Q = c.Q; for (let k = 0; k < NC; k += 4) { const s = Q[A + k] * Q[B + k] + Q[A + k + 1] * Q[B + k + 1] + Q[A + k + 2] * Q[B + k + 2] + Q[A + k + 3] * Q[B + k + 3] < 0 ? -u : u, r = 1 - u; let x = Q[A + k] * r + Q[B + k] * s, y = Q[A + k + 1] * r + Q[B + k + 1] * s, z = Q[A + k + 2] * r + Q[B + k + 2] * s, w = Q[A + k + 3] * r + Q[B + k + 3] * s; const l = 1 / Math.hypot(x, y, z, w); out[k] = x * l; out[k + 1] = y * l; out[k + 2] = z * l; out[k + 3] = w * l; }
  for (let k = 0; k < 3; k++) out[NC + k] = c.T[i * 3 + k] * (1 - u) + c.T[i * 3 + 3 + k] * u; return out; }
// mezcla un hueso (o todos) de a hacia b
export function mezH(a, b, w, i) { if (w <= 0) return; const k = i * 4, s = a[k] * b[k] + a[k + 1] * b[k + 1] + a[k + 2] * b[k + 2] + a[k + 3] * b[k + 3] < 0 ? -w : w, r = 1 - w; const x = a[k] * r + b[k] * s, y = a[k + 1] * r + b[k + 1] * s, z = a[k + 2] * r + b[k + 2] * s, q = a[k + 3] * r + b[k + 3] * s, l = 1 / (Math.hypot(x, y, z, q) || 1); a[k] = x * l; a[k + 1] = y * l; a[k + 2] = z * l; a[k + 3] = q * l; }
export function mez(a, b, w) { if (w <= 0) return a; if (w >= 1) { a.set(b); return a; } for (let i = 0; i < NH; i++) mezH(a, b, w, i); for (let k = NC; k < NC + 3; k++) a[k] += (b[k] - a[k]) * w; return a; }
// espejo: izquierda por derecha
const ES = HN.map(n => IH[n.endsWith('R') ? n.slice(0, -1) + 'L' : n.endsWith('L') ? n.slice(0, -1) + 'R' : n]), tm = pose(); export function espejo(a) { tm.set(a); for (let i = 0; i < NH; i++) { const j = ES[i] * 4, k = i * 4; a[k] = tm[j]; a[k + 1] = -tm[j + 1]; a[k + 2] = -tm[j + 2]; a[k + 3] = tm[j + 3]; } a[NC] = -a[NC]; return a; }
// multiplica un hueso por un giro (x, y, z pequeños, en ángulos): pre = antes del movimiento
const qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), eu = new THREE.Euler();
export function gira(a, n, x, y = 0, z = 0, pre = 1) { const k = IH[n] * 4; qa.setFromEuler(eu.set(x, y, z, 'YXZ')); qb.set(a[k], a[k + 1], a[k + 2], a[k + 3]); pre ? qb.premultiply(qa) : qb.multiply(qa); a[k] = qb.x; a[k + 1] = qb.y; a[k + 2] = qb.z; a[k + 3] = qb.w; }
export function calma(a, n, w) { const k = IH[n] * 4; if (a[k + 3] < 0) for (let i = 0; i < 4; i++) a[k + i] *= -1; a[k] *= w; a[k + 1] *= w; a[k + 2] *= w; const l = 1 / Math.hypot(a[k], a[k + 1], a[k + 2], a[k + 3]); for (let i = 0; i < 4; i++) a[k + i] *= l; }
// fase de los pasos: dónde va adelante la pierna derecha, para que caminar, trotar y correr no se crucen
const fase = c => { if (c.fa !== undefined) return c.fa; let s = 0, q = 0; for (let i = 0; i < c.k - 1; i++) { const a = i / (c.k - 1) * 6.28318, v = c.Q[i * NC + IH.thR * 4] - c.Q[i * NC + IH.thL * 4]; s += v * Math.sin(a); q += v * Math.cos(a); } return c.fa = Math.atan2(s, q) / 6.28318; };
export const paso = (out, n, ph) => { const c = C[n]; return lee(out, c, ((ph + fase(c)) % 1 + 1) % 1 * c.dur); };

// ---------- golpes: por cada movimiento del juego, qué tramos de animación usa ----------
// s: tramos [animación, desde, hasta] en segundos · p: segundo del golpe (sumando tramos) · f: en qué fracción del golpe cae en el juego · e: espejo · m: solo estos huesos
const BR = ['chest', 'head', 'clR', 'armR', 'foreR', 'handR', 'clL', 'armL', 'foreL', 'handL'];
export const ACC = {
  a1: { s: [['Sword_Regular_A', 0, .433], ['Sword_Regular_A_Rec', 0, .5]], p: .25, f: .52 }, a2: { s: [['Sword_Regular_B', 0, .533], ['Sword_Regular_B_Rec', 0, .45]], p: .25, f: .52 }, a3: { s: [['Sword_Regular_C', .1, 1.5]], p: .56, f: .54 },
  charge: { s: [['Sword_Regular_C', 0, 1.2]], p: .5, f: .5 }, stab: { s: [['Sword_Dash', 0, 1.0]], p: .32, f: .55 },
  cast: { s: [['Spell_Simple_Enter', 0, .533], ['Spell_Simple_Shoot', 0, .5], ['Spell_Simple_Exit', 0, .433]], p: .64, f: .6 },
  clawR: { s: [['Zombie_Scratch', .1, 1.3]], p: .45, f: .56 }, clawL: { s: [['Zombie_Scratch', .1, 1.3]], p: .45, f: .56, e: 1 },
  shield: { s: [['Shield_OneShot', 0, .833]], p: .3, f: .5 }, throw: { s: [['OverhandThrow', 0, 1.1]], p: .35, f: .52 }, drink: { s: [['Consume', 0, 1.333]], p: .6, f: .5, m: BR },
  hit: { s: [['Hit_Chest', 0, .333]], p: .1, f: .2 }, hit2: { s: [['Hit_Head', 0, .433]], p: .1, f: .2 }, talk: { s: [['Idle_Talking_Loop', 0, 2.933]], p: 1.4, f: .5, m: BR }
};
for (const k in ACC) { const a = ACC[k]; a.t = a.s.reduce((x, s) => x + s[2] - s[1], 0); }
export function accion(out, a, f) { let t = f < a.f ? f / a.f * a.p : a.p + (f - a.f) / (1 - a.f) * (a.t - a.p); let s = a.s[0]; for (s of a.s) { const l = s[2] - s[1]; if (t <= l) break; t -= l; } lee(out, C[s[0]], Math.min(s[1] + t, s[2])); return a.e ? espejo(out) : out; }
