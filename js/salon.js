// El salón del palacio se deshace durante la pelea con Valdrak: columnas que caen, el borde que se desprende y, al final, el piso entero
import { THREE, G, V, TAU, clamp, lerp, damp, rand } from './core.js';
import { SAL } from './mundo3.js';
import { sfx } from './audio.js';
import { part, smoke, kick, debris, crack, teleLine } from './fx.js';
import { after } from './ents.js';
import { util } from './act2.js';
const S = () => G.salon, eje = V(), PE = '#ff4a7a', PI = '#d4d3e2'; let turno = 0;
const todas = () => [...S().cuna, ...S().sec, ...S().col, S().tro];
export function reinicia() { const s = S(); turno++; s.cae.length = 0; s.k = s.k0 = 0; s.gm.uniforms.k.value = 0; s.gm.uniforms.r.value = 21; s.gm.uniforms.av.value = 0; for (const m of todas()) { m.visible = true; m.position.copy(m.userData.p0); m.rotation.set(0, 0, 0); m.userData.ido = 0; } s.tc.forEach(c => { c.off = false; }); }
export const agrieta = k => { S().k = Math.max(S().k, k); };
const polvo = (x, z, n = 14, r = 2) => { smoke(V(x, .3, z), n, '#c9c8d6', { r, v: 5 }); debris(V(x, .5, z), n, PI, 7, 1.1); };
// se suelta y cae al vacío
function suelta(m, d = 0) { if (m.userData.ido) return; m.userData.ido = 1; S().cae.push({ m, t: -d, tipo: 0, ex: V(rand(-1, 1), rand(-.3, .3), rand(-1, 1)).normalize(), w: rand(.15, .6) }); }
// una columna se vence. Hacia adentro avisa con una línea y golpea lo que haya debajo
export function columna(i, adentro, w) { const m = S().col[i], a = i / 10 * TAU, t0 = turno; if (m.userData.ido) return; m.userData.ido = 1; const D = adentro ? 1.25 : .2, y = a + Math.PI; if (adentro) { teleLine(m.position.x, m.position.z, y, 14.5, 3.4, D + 1.02, PE); sfx('rock', 1.1); } S().cae.push({ m, t: -D, tipo: 1, a: adentro ? y : a, dur: 1.02, fin: () => { if (t0 !== turno) return; m.visible = false; if (!adentro) return; const x = m.position.x, z = m.position.z; for (let k = 0; k < 6; k++) polvo(x + Math.sin(y) * (2 + k * 2.2), z + Math.cos(y) * (2 + k * 2.2), 9, 1.2); crack(x + Math.sin(y) * 9, z + Math.cos(y) * 9, 4, '#b9a4ff'); if (w?.alive) util.lineHit(w, x, z, y, 14.5, 3.4, 24); sfx('boom', 1.4); sfx('break', 1.3); kick(1.1); agrieta(S().k + .06); } }); }
// el borde completo avisa, empuja la pelea hacia el centro y se desprende
export function borde(C, dicho) { const s = S(), t0 = turno; s.av = 1; s.C = C; s.r0 = C.r; s.at = 0; sfx('rock', 1.4); after(2.3, () => { if (t0 !== turno) return; s.av = 0; s.gm.uniforms.r.value = 14.8; s.sec.forEach((m, i) => { suelta(m, i * .13); const c = s.col[i]; if (!c.userData.ido) suelta(c, i * .13 + .05); after(i * .13, () => { if (t0 === turno) { polvo(lerp(SAL.x, m.position.x, .84), lerp(SAL.z, m.position.z, .84), 7, 1.4); sfx('rock', .8); kick(.35); } }); }); suelta(s.tro, .5); s.tc.forEach(c => { c.off = true; }); sfx('boom', 1.5); sfx('break', 1.5); kick(1.2); dicho && after(1.7, () => t0 === turno && dicho()); }); }
// cede todo: las cuñas caen y con ellas los que estén encima
export function hunde(L) { const s = S(); s.gm.uniforms.r.value = 0; s.cuna.forEach((m, i) => suelta(m, (i * 3 % 8) * .05)); [...s.sec, ...s.col, s.tro].forEach(m => suelta(m, rand(0, .3))); s.L = L; s.lt = 0; }
export const suelo = () => { const s = S(); s.L?.forEach(e => { e.sink = 0; }); s.L = null; };
export function tickSalon(dt) { const s = S(); if (!s) return; const f = G.focus || G.p?.pos; if (!f) return; s.gr.visible = f.x > 250 && Math.abs(f.z - SAL.z) < 60; if (!s.gr.visible || G.ui) return; const u = s.gm.uniforms; u.k.value = damp(u.k.value, s.k, 1.1, dt); u.av.value = damp(u.av.value, s.av || 0, 6, dt); if (s.av && s.C) { s.at += dt; s.C.r = Math.min(s.C.r, lerp(s.r0, 14, clamp(s.at / 2.1))); kick(.12); }
  for (let i = s.cae.length - 1; i >= 0; i--) { const c = s.cae[i], m = c.m; c.t += dt; if (c.t < 0) { if (c.t > -.9) m.position.y = m.userData.p0.y + rand(-.05, .05); continue; } if (c.tipo) { const k = clamp(c.t / c.dur), an = k * k * k * 1.5; m.position.y = m.userData.p0.y; m.quaternion.setFromAxisAngle(eje.set(Math.cos(c.a), 0, -Math.sin(c.a)), an); if (k >= 1) { s.cae.splice(i, 1); c.fin(); } } else { m.position.y = m.userData.p0.y - 9 * c.t * c.t; m.quaternion.setFromAxisAngle(c.ex, c.w * c.t); if (c.t > 2.6) { m.visible = false; s.cae.splice(i, 1); } } }
  if (s.L) { s.lt += dt; s.L.forEach(e => { e.sink = -9 * s.lt * s.lt * .9; }); }
  if (u.k.value > .5 && Math.random() < u.k.value * .5) { const a = rand(0, TAU), r = Math.sqrt(Math.random()) * Math.min(14, u.r.value); part({ x: SAL.x + Math.sin(a) * r, y: .1, z: SAL.z + Math.cos(a) * r, vy: rand(1, 3), s: .22, s2: .04, l: 1.1, c: Math.random() < .5 ? '#a78bff' : '#dfe6ff', b: 1.6 }); } }
