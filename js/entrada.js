// La entrada de las catacumbas: la Corte llega tarde y Alarion se queda afuera, solo
import { THREE, G, V, TAU, clamp, rand, pick, damp } from './core.js';
import { scene } from './world.js';
import { after } from './ents.js';
import { sfx, setMusic } from './audio.js';
import { part, smoke, burst, kick, crack, addTemp, debris, rockMesh } from './fx.js';
import * as UI from './ui.js';
import { E } from './story.js';
import { util } from './act2.js';
import { estalla, oscurece, picos, piedra, sismo3, foco, junta, onda3, huella } from './magia.js';
const { N, say, wait } = E, { with1 } = util, AMB = '#ffa040', C = { x: 70, z: 701 };
const LK = ['novato', 'thrall', 'caido', 'novatob', 'caidob', 'novatoc', 'thrall', 'caido'];
const mira = (e, x, z) => { e.yaw = Math.atan2(x - e.pos.x, z - e.pos.z); };
const quieto = q => { q.sp = damp(q.sp, 0, 8, G.dt); };

// Alarion con la tierra despierta: las piedras le dan vueltas y camina sin afán
function despierta(A) { const ai = A.ai, R = []; for (let i = 0; i < 6; i++) { const m = rockMesh(1, '#9a8468'); m.userData.s = rand(.1, .19); m.scale.setScalar(.01); scene.add(m); R.push(m); }
  let on = true; const t0 = G.time; addTemp(new THREE.Group(), 1e9, o => { if (!on) { o.off = true; return; } const s = clamp((G.time - t0) * 1.6); R.forEach((m, i) => { const a = G.time * 1.3 + i / 6 * TAU; m.position.set(A.pos.x + Math.cos(a) * 1.15, .95 + Math.sin(G.time * 1.8 + i * 2) * .45, A.pos.z + Math.sin(a) * 1.15); m.scale.setScalar(s * m.userData.s); m.rotation.x += G.dt; m.rotation.y += G.dt * 1.2; }); });
  A.ai = quieto; return () => { if (!on) return; on = false; R.forEach(m => m.removeFromParent()); A.ai = ai; }; }

const cae = (e, x, z, up = 1) => { if (e.dead || e.gone) return; const dx = e.pos.x - x, dz = e.pos.z - z, l = Math.hypot(dx, dz) || 1; e.hx = dx / l; e.hz = dz / l; e.hh = 1; e.lastHit = G.time; e.keep = true; e.xp = 0; e.vx = e.hx * 4 * up; e.vz = e.hz * 4 * up; e.die(); e.vy = 6.5 * up; e.rig.flash = .5; debris(V(e.pos.x, 1, e.pos.z), 4, '#8a7a66', 5, .5);
  // la tierra se los traga sin soltarlos
  after(1.7 + rand(0, .4), () => { if (e.gone) return; smoke(e.pos, 4, '#a08a70'); sfx('rock', .35, e.pos); addTemp(new THREE.Group(), .8, o => { e.sink = -1.5 * o.t / .8; }, () => { if (!e.gone) e.hidden = true; }); }); };

export async function defensa(act, todos, lobosEn) { const A = N.alarion, P = G.p, few = G.movil, xs = []; let fin = () => { };
  const vamp = (a, r, i) => { const e = act(LK[i % LK.length], C.x + Math.sin(a) * r, C.z + Math.cos(a) * r, a + Math.PI, { spd: 5.6, style: 'fight' }); e.ai = quieto; e.go = 0; xs.push(e); return e; };
  const corre = (e, x, z, v = rand(6.4, 7.6)) => { mira(e, x, z); e.ai = (q, dt) => { q.sp = damp(q.sp, v, 7, dt); q.move(Math.sin(q.yaw) * q.sp * dt, Math.cos(q.yaw) * q.sp * dt); }; };
  try {
    // el bosque se calla y aparecen los ojos
    const n = few ? 11 : 21, F = []; for (let i = 0; i < n; i++) { const e = vamp((i / (n - 1) - .5) * 2.7, 21 + (i % 3) * 2.2, i); e.hidden = true; F.push(e); }
    const mid = Math.floor(n / 2), or = F.map((_, i) => i).sort((a, b) => Math.abs(a - mid) - Math.abs(b - mid)); or.forEach((k, j) => after(.7 + j * .09, () => { const e = F[k]; if (e.gone) return; e.hidden = false; smoke(V(e.pos.x, .6, e.pos.z), few ? 2 : 4, '#3a1420', { r: .6 }); if (j % 5 === 0) sfx('whoosh', .5, e.pos); }));
    [P, ...todos().map(k => N[k]), N.alfa].forEach(e => { if (e && !e.gone) { e.hy = 0; e.yaw = 0; } }); setMusic('night'); sfx('howl', .5);
    await say([[null, 'La piedra se movió media vara. En el bosque, todo lo que hacía ruido dejó de hacerlo.', { cam: [[70.6, 4.6, 693], [70, 1, 716]], k: 2.4 }], ['alfa', 'La Corte. Ya saben que abrimos.', { wide: 1 }], ['p', 'Escudos arriba. Primero ellos, después la Reina.'], ['alarion', 'No. El que baja cansado no sube.']], { keep: 1 }); UI.lineEnd();
    // sale del círculo él solo
    G.cine = true; UI.bars(true); fin = despierta(A); const X = 69.2, Z = 711.6; A.pos.set(69.6, 0, 705.4); A.yaw = 0; G.shot = { p: V(X - 2.1, 1.2, Z + 3.8), l: V(X + .1, 1.5, Z - 3), k: 9 }; let ya = false; addTemp(new THREE.Group(), 2.9, o => { if (A.gone || ya) return; const k = o.t / 2.9; A.pos.set(69.6 - .4 * k, 0, 705.4 + 6.2 * k); A.yaw = -.06; A.sp = 2.1; A.home.copy(A.pos); if (Math.random() < .3) part({ x: A.pos.x + rand(-.5, .5), y: .1, z: A.pos.z + rand(-.5, .5), vy: 1.4, s: .3, l: .7, c: AMB, b: 1.4 }); }); await wait(2.9); ya = true; A.sp = 0; A.pos.set(X, 0, Z); A.yaw = 0; A.home.copy(A.pos); A.hy = 0;
    const cara = { cam: [[X + 1.1, 1.75, Z - 2.1], [X - .1, 1.62, Z]], k: 9 };
    await say([['p', 'Alarion. Son como cuarenta.'], ['alarion', 'Ya los conté.', cara], ['alarion', 'Antes de que hubiera Orden, a esta ciudad la cuidábamos cinco. Todas las noches. Con cosas peores que estas.', cara], ['alarion', 'Estos son de los menores, Gareth. Un martes cualquiera.', cara], ['alfa', 'Arcano. Te van a comer.', { wide: 1 }], ['alarion', 'Que hagan fila.', cara]], { keep: 1 }); UI.lineEnd(); A.yaw = 0;
    // primera carga, de frente: una línea de púas
    setMusic('fight'); sfx('roar', .9); const g1 = or.slice(0, few ? 5 : 7).map(k => F[k]), g2 = F.filter(e => !g1.includes(e)), pega = (L, r) => L.forEach(e => { if (!e.dead && Math.hypot(e.pos.x - X, e.pos.z - Z) < r) cae(e, X, Z, rand(.9, 1.25)); });
    g1.forEach((e, i) => { e.pos.z = Math.max(e.pos.z - 1.6, Z + 9.5); corre(e, X + (i - (g1.length - 1) / 2) * 1.1, Z + 2, 7.6); }); G.shot = { p: V(X + 2.5, 2.5, Z - 3.7), l: V(X - .4, .9, Z + 5), k: 9 }; await wait(.75); A.rig.play('stomp', 1.25); junta(() => V(X, .3, Z), AMB, .5, 2.4); await wait(.62);
    kick(.8); sfx('boom', 1); oscurece(.35, .35); huella('grieta', X, Z, 2.6, AMB, 6); for (let i = 1; i <= (few ? 6 : 8); i++) after(i * .05, () => { for (const s of few ? [-.24, .24] : [-.32, 0, .32]) picos(X + Math.sin(s) * i * 1.35, Z + 1 + Math.cos(s) * i * 1.35, .85 + i * .06); sfx('rock', .8, V(X, 0, Z + i)); kick(.3); pega(g1, 2.4 + i * 1.45); }); await wait(1.5); g1.forEach(e => cae(e, X, Z));
    // por los dos lados a la vez: el suelo entero
    G.shot = { p: V(X - 7.4, 4.8, Z + 9.6), l: V(X, .9, Z), k: 3.6 }; g2.forEach((e, i) => { const a = Math.atan2(e.pos.x - X, e.pos.z - Z); e.pos.set(X + Math.sin(a) * 14, 0, Z + Math.cos(a) * 14 + 1.5); corre(e, X, Z, 7.4 + (i % 3) * .5); }); sfx('howl', .4); await wait(.95); A.rig.play('cast', 1.1); await wait(.42);
    oscurece(.5, .45); estalla(V(X, 1, Z), AMB, 6.4, 2.8); sismo3(X, Z, 7.4); onda3(X, .15, Z, 11, AMB, .6); crack(X, Z, 6, '#ffab45', 9); sfx('boom', 1.5); kick(1.1); G.hitstop = .1; for (let i = 0; i < 4; i++) after(i * .09, () => pega(g2, 4 + i * 2.4)); await wait(1.3); g2.forEach(e => cae(e, X, Z));
    // el último cae del cielo; él ni se voltea
    const v = act('caidob', X + 2.2, Z + 1.7, 0, { style: 'fight' }); mira(v, X, Z); v.ai = quieto; v.rig.play('both', 1.2, true); G.shot = { p: V(X - 1.5, 1.2, Z + 4.2), l: V(X + .5, 2.3, Z), k: 7 }; A.yaw = -.5; addTemp(new THREE.Group(), .62, o => { if (v.gone) return; const k = o.t / .62; v.y = 7.5 - 4.4 * k * k; v.vy = 0; v.pos.x = X + 2.8 - 1.5 * k; v.pos.z = Z + 1.7 - 1.2 * k; }); sfx('whoosh', 1); await wait(.55); for (const [dx, dz, h, w] of [[1.35, .55, 3.3, 1], [1.75, .2, 2.5, .8], [1.8, .95, 2.1, .7]]) piedra(X + dx, Z + dz, h, w, -.12, 0, 0, 1.5); sfx('rock', 1.4); sfx('hit', 1); kick(.6); G.hitstop = .12; foco(V(X + 1.4, 2, Z + .5), AMB, 6, .4, 1.4); burst(V(X + 1.3, 3.2, Z + .5), 20, '#c9b48a', { v: 6 }); cae(v, X, Z, 1.5); await wait(1.25);
    A.yaw = Math.PI + .3; await say([['alarion', '¿Y ustedes qué hacen aquí todavía?', { cam: [[X + .7, 1.7, Z - 2.4], [X, 1.62, Z]], k: 9 }], ...with1(['berro', '¿Nos podemos quedar a ver?'], ['brann', 'Dieciséis años en la Orden y nunca lo había visto pelear en serio.'], ['ysolde', 'Yo le gané a ese señor en el patio. Se dejó.'], ['evaristo', 'Le debo una rebaja.']), ['p', 'Todos abajo. Ya.']], { keep: 1 }); UI.lineEnd();
    // vienen más; él cierra el círculo
    A.yaw = 0; const m = few ? 10 : 20; for (let i = 0; i < m; i++) { const e = vamp(i / m * TAU + .1, 17 + (i % 2) * 2.4, i + 3); corre(e, X, Z, 5.6); } todos().forEach(k => { N[k].hidden = true; }); lobosEn(e => { e.hidden = true; }); P.sink = -5; xs.slice(0, n).forEach(e => e.remove());
    G.shot = { p: V(X + 6.5, 7.4, Z + 11), l: V(X, .8, Z - .5), k: 2.2 }; sfx('roar', 1); UI.sub('Alarion', 'Ahora sí. Vengan todos.', 1.7, 'alarion'); await wait(1.15); A.rig.play('stomp', 1.3); await wait(.68); oscurece(.55, .7); estalla(V(X, 1, Z), AMB, 8, 3); sismo3(X, Z, 9); const pa = few ? 14 : 22; for (let i = 0; i < pa; i++) { const a = i / pa * TAU; piedra(X + Math.sin(a) * 6.6, Z + Math.cos(a) * 6.6, rand(3, 4.2), rand(1.2, 1.6), Math.sin(a) * .2, Math.cos(a) * .2, .1 + rand(0, .1), 3.4); } onda3(X, .15, Z, 13, AMB, .7); sfx('boom', 1.8); sfx('rock', 1.4); kick(1.2); G.hitstop = .1; after(.12, () => xs.forEach(e => { if (!e.dead && !e.gone) cae(e, X, Z, 1.3); })); await wait(1.5);
    return () => { fin(); E.endCine(); G.focus = null; P.sink = 0; for (const k of todos()) N[k].hidden = false; lobosEn(e => { e.hidden = false; }); };
  } catch (e) { fin(); P.sink = 0; throw e; } }

// abajo se sigue sintiendo la pelea
export function retumba() { const X = G.p; for (const [t, k] of [[1.6, .5], [2.3, .35], [6.5, .6], [11, .4]]) after(t, () => { if (G.p.pos.x < 250) return; kick(k); sfx('boom', k * .8); for (let i = 0; i < 3; i++) smoke(V(X.pos.x + rand(-4, 4), rand(3, 4.5), X.pos.z - rand(1, 8)), 2, '#8a8078', { s: .7 }); }); }

// al salir: ninguno muerto, todos enterrados hasta el cuello
export const ENTERRADOS = [[73.8, 717.6, 'novato'], [75.2, 718.8, 'caido'], [76.8, 717.4, 'thrall'], [74.6, 720.6, 'novatob'], [77, 720.4, 'caidob'], [63, 720.4, 'novatoc'], [64.8, 721.6, 'caido']];
export function enterrados(act) { ENTERRADOS.slice(0, G.movil ? 5 : 7).forEach(([x, z, l], i) => { const e = act(l, x, z, Math.atan2(71.8 - x, 714.8 - z)); e.sink = -1.27 * e.scale; e.r = .3; }); }
