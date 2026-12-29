// La Luna: la forma de lobo es el último recurso de Gareth. Se carga peleando, dura poco y termina con todo
import { THREE, G, V, TAU, clamp, lerp, damp, rand, dist2 } from './core.js';
import { scene, solid } from './world.js';
import { Player } from './player.js';
import { foes, hurt, breakNear } from './ents.js';
import { sfx } from './audio.js';
import { part, burst, smoke, debris, crack, ringFx, addTemp, kick, num, Trail } from './fx.js';
import * as UI from './ui.js';
import { I } from './input.js';

const T0 = 15, ROJO = '#ff5a3a', DEB = /^(thrall|bandit|ghoul|brote|archer|skeleton|cub|vacia)$/;
let luna = null, dir = V(0, .4, 1), trs = null;
export const armaLuna = () => { luna ||= cielo(); };
function cielo() { // la luna roja: un disco siempre detrás de Gareth
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { k: { value: 0 }, t: { value: 0 } }, vertexShader: 'varying vec2 u; void main(){ u=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `varying vec2 u; uniform float k,t; float h(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y);} float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
    void main(){ float l=length(u)*2.; float d=1.-smoothstep(.97,1.,l); float cr=n(u*7.)*.55+n(u*17.)*.3+n(u*36.)*.15; float bite=smoothstep(.60,.63,length(u-vec2(.34,.24))+.05*n(u*22.)); float lit=mix(.10,1.,bite); vec3 c=mix(vec3(.62,.05,.05),vec3(1.5,.42,.2),smoothstep(.25,.75,cr))*lit*(1.-.35*l*l); float hl=pow(clamp(1.-(l-1.),0.,1.),3.)*(1.-d)*(.42+.06*sin(t*2.)); gl_FragColor=vec4(c*d+vec3(1.,.16,.1)*hl, (d+hl)*k); }` }));
  m.material.plano = true; m.renderOrder = -2; m.frustumCulled = false; m.visible = false; scene.add(m); return m;
}
const tomas = (P, a, d, h, y, k = 9) => { let r = d; for (let q = 1; q <= d; q += .3) if (solid(P.pos.x + Math.sin(a) * q, P.pos.z + Math.cos(a) * q, h, .25)) { r = Math.max(1.6, q - .4); break; } G.shot = { p: V(P.pos.x + Math.sin(a) * r, h, P.pos.z + Math.cos(a) * r), l: V(P.pos.x, y, P.pos.z), k, on: G.shot?.on }; };
const ojos = P => { for (const q of [-1, 1]) { const p = P.rig.point('head', q * .09, .17, .22, V()); part({ x: p.x, y: p.y, z: p.z, s: .34, s2: 0, l: .28, c: '#ff3a1e', b: 2 }); } };
// marcas de garra en el piso, en forma de luna partida
function zarpas(x, z, y, r) { const g = new THREE.Group(), mt = new THREE.MeshBasicMaterial({ color: new THREE.Color(ROJO).multiplyScalar(1.9), transparent: true, depthWrite: false }); for (let i = 0; i < 4; i++) for (const s of [0, 1]) { const m = new THREE.Mesh(new THREE.RingGeometry(r * (.42 + i * .16), r * (.42 + i * .16) + .1 + .05 * (i % 2), 30, 1, s * 1.35 + .12, 1.05 - i * .07), mt); m.rotation.x = -Math.PI / 2; m.position.y = .07 + i * .004; g.add(m); } g.position.set(x, 0, z); g.rotation.y = y - .4; addTemp(g, 3.4, o => { mt.opacity = clamp(1.6 - o.t / 2.1); mt.color.set(ROJO).multiplyScalar(1.9 - o.t * .4); }, () => { mt.dispose(); g.children.forEach(m => m.geometry.dispose()); }); }
const suelta = (x, z, n, c = '#4a3a34') => { smoke(V(x, .3, z), n, c, { r: 1, v: 5 }); };

Object.assign(Player.prototype, {
  // ---------- La barra ----------
  luz(n) { const S = G.S; if (!S || S.act !== 2 || !S.skills.lobo || this.wolf || this.ulti || S.free) return; const a = S.moon || 0; if (a >= 100) return; S.moon = Math.min(100, a + n); if (S.moon >= 100) { sfx('howl', .5); sfx('cast', .6); num(V(this.pos.x, 2.4, this.pos.z), '¡Luna llena!', 'big'); ringFx(this.pos.x, this.pos.z, 2.6, .6, ROJO); G.api.hintOnce('luna', UI.key('La Luna está llena. Pulsa T para transformarte.', 'La Luna está llena. Toca el botón del lobo.', 'La Luna está llena. L2 + cruceta derecha.')); } },
  caza(e, src) { if (src === this && this.wolf && !this.calma) { this.wolfT = Math.min(this.wolfM + 5, this.wolfT + 1); num(V(this.pos.x, 3.4, this.pos.z), '+1 s', 'perf'); } else this.luz(e.boss ? 20 : 2.6); },
  // ---------- Entrar ----------
  turn() {
    const S = G.S, P = this; if (!G.skill('lobo') || this.dead || this.stun > 0 || this.ulti) return;
    if (S.active === 'cachorro' && S.free) return this.wolf ? this.human() : this.rastreo();
    if (this.wolf) { if (S.free || this.wolfM - this.wolfT < 1) return; return this.cerca() ? this.final() : this.human(); }
    if (this.mode !== 'full' || this.air || this.noHam || this.state === 'skill') return;
    if (!S.free && (S.moon || 0) < 100) { if (!(G.nr > G.time)) { G.nr = G.time + 4; UI.toast('La Luna no está llena. Se llena peleando.'); } return; }
    if (!S.free) S.moon = 0; this.entrar();
  },
  // forma tranquila: solo para seguir rastros
  rastreo() { if (this.mode !== 'full' || this.air || this.state === 'skill') return; this.calma = true; const { x, z } = this.pos; burst(V(x, 1.1, z), 30, '#ffb45a', { v: 6 }); smoke(V(x, .4, z), 14, '#4a3a34', { r: .7 }); sfx('howl', .7); this.gear('wolf'); this.stats(); this.rig.play('roar', .8); G.ev('lobo'); },
  entrar() {
    const P = this, y0 = P.yaw, a0 = G.camYaw + Math.PI, inn = P.pos.x > 250; P.ulti = 'in'; P.calma = false; P.blocking = false; P.charging = 0; P.buf = 0; P.heat = 0; P.state = 'skill'; P.st = 0; P.iframe = 9; P.rig.stop(); let paso = 0, lat = 0; dir.set(Math.sin(y0 + Math.PI), .36, Math.cos(y0 + Math.PI)); UI.bars(true); sfx('latido', 1.4); G.ev('ulti');
    P.sk = dt => { const t = P.st, { x, z } = P.pos, g = P.rig.group; G.slow = Math.max(G.slow || 0, .3); G.combat = G.time;
      if (t < 1.15) { // se rompe por dentro de la armadura
        P.kneel = t > .1; const u = t / 1.15; tomas(P, y0 + .5 - u * .9, 3.5 - u * .9, .75 + u * .25, 1.05 + u * .15, 7); g.scale.setScalar(P.scale * (1 + u * u * .16 + (t > .4 ? Math.sin(t * 70) * .02 * u : 0))); P.rig.tint('#ff4a2a'); P.rig.flash = Math.max(P.rig.flash, t > .35 ? .25 + .45 * Math.abs(Math.sin(t * 13)) * u : 0);
        if ((lat += dt) > .42) { lat = 0; sfx('latido', 1.2 + u); kick(.25 + u * .3); ringFx(x, z, 1.6 + u * 1.6, .4, ROJO); } if (t > .45 && Math.random() < .35) { debris(V(x, rand(.7, 1.7), z), 2, Math.random() < .6 ? '#aab2c6' : '#e2b04a', 5, .5); if (Math.random() < .5) sfx('break', .5); } for (let i = 0; i < 2; i++) { const a = rand(0, TAU), r = 2.4 * (1 - u) + .7; part({ x: x + Math.sin(a) * r, y: rand(.1, .5), z: z + Math.cos(a) * r, vx: -Math.sin(a) * 2.4, vy: 2, vz: -Math.cos(a) * 2.4, s: .3, l: .6, c: i ? ROJO : '#ffb45a', b: 1.6 }); }
      } else if (!paso) { paso = 1; P.kneel = false; P.gear('wolf'); P.stats(); P.state = 'skill'; P.wolfM = P.wolfT = T0 + (G.S.armor === 'luna' ? 4 : 0); P.rig.play('roar', 1.25); P.rig.flash = 1; P.rig.tint('#ffd0b0');
        G.hitstop = .1; kick(1.2); sfx('boom', 1.5); sfx('howl', 1.6); sfx('roar', 1.2); sfx('break', 1.4); burst(V(x, 1.4, z), 80, ROJO, { v: 13, vy: 3 }); burst(V(x, 1.2, z), 40, '#ffc48a', { v: 9 }); debris(V(x, 1.3, z), 26, '#aab2c6', 9, .9); debris(V(x, 1.3, z), 8, '#b3303a', 7, .8); crack(x, z, 5, ROJO); ringFx(x, z, 9, .7, ROJO); ringFx(x, z, 6, .5, '#ffc48a'); suelta(x, z, 26); breakNear(x, z, 4);
        const au = G.skill('aullido'); for (const e of [...G.ents]) { if (foes(P, e) && dist2(e.pos, P.pos) < 8 + e.r) { hurt(e, 45 * P.power, P, { skill: 1, kb: 13, stun: au ? 3 : 2.2 }); if (e.boss && e.alive) { if (e.state === 'atk') e.state = 'idle'; e.cd = Math.max(e.cd, 1.6); e.rig.play('hit', .6); } } if (foes(P, e) && e.alive && !e.boss && DEB.test(e.kind) && dist2(e.pos, P.pos) < 17) e.miedo = G.time + 3.4 + Math.random(); if (au && e.follow && !e.down) { e.rage = G.time + 10; burst(V(e.pos.x, 1.4, e.pos.z), 16, ROJO, { v: 4 }); } }
      } else { const u = clamp((t - 1.15) / .3), s = u < 1 ? lerp(.62, 1.1, 1 - (1 - u) ** 3) : damp(g.scale.x / P.scale, 1, 9, dt); g.scale.setScalar(P.scale * s); const w = clamp((t - 1.15) / 1); tomas(P, y0 - .25 - w * .35, inn ? 4 : 4.4 + w * 1.2, .55 + w * .3, 2.1, 10); if (Math.random() < .6) part({ x: x + rand(-2.5, 2.5), y: .1, z: z + rand(-2.5, 2.5), vy: rand(1.5, 3.5), s: .24, l: .8, c: ROJO, b: 1.5 }); }
      if (t > 2.15) { g.scale.setScalar(P.scale); P.ulti = 0; P.iframe = .5; P.state = 'idle'; G.shot = null; G.slow = .2; UI.bars(false); G.ev('lobo'); } };
  },
  // ---------- Salir ----------
  human(q) {
    if (this.ulti) { this.ulti = 0; this.kneel = false; G.shot = null; this.y = 0; this.iframe = .3; this.rig.group.scale.setScalar(this.scale); if (!G.cine) UI.bars(false); if (this.state === 'skill') this.state = 'idle'; }
    if (!this.wolf) return; const { x, z } = this.pos; if (!this.calma && !G.S.free && this.wolfT > 1 && !this.dead) G.S.moon = Math.round(clamp(this.wolfT / this.wolfM) * 80); this.wolfT = 0; this.calma = false; if (!q) { smoke(V(x, .4, z), 16, '#4a3a34', { r: .7 }); burst(V(x, 1.1, z), 20, '#ffb45a', { v: 5 }); sfx('dodge', 1); } this.gear('full'); this.stats();
  },
  cerca(r = 24) { return G.ents.some(e => foes(this, e) && !e.static && dist2(e.pos, this.pos) < r); },
  // ---------- El golpe final ----------
  final() {
    const P = this, L = G.skill('lunarota'), inn = P.pos.x > 250, H = inn ? 3.2 : 6.2; let t0 = G.lock && foes(P, G.lock) ? G.lock : null, bd = 17; if (!t0) for (const e of G.ents) if (foes(P, e)) { const d = dist2(e.pos, P.pos) - (e.boss ? 8 : 0); if (d < bd) { bd = d; t0 = e; } }
    P.ulti = 'fin'; P.state = 'skill'; P.st = 0; P.buf = 0; P.iframe = 9; P.rig.stop(); P.rig.play('both', 1.3, true); const y = t0 ? Math.atan2(t0.pos.x - P.pos.x, t0.pos.z - P.pos.z) : P.yaw, d = t0 ? Math.min(15, Math.max(0, dist2(t0.pos, P.pos) - t0.r - .6)) : 5, V0 = d / .95; P.yaw = y; dir.set(Math.sin(y + .62), inn ? .5 : .74, Math.cos(y + .62)); sfx('howl', 1.2); sfx('dodge', 1.6); suelta(P.pos.x, P.pos.z, 12); crack(P.pos.x, P.pos.z, 2.4, ROJO); UI.bars(true); let did = 0;
    P.sk = dt => { const t = P.st; P.yaw = y; G.combat = G.time; P.vy = 0;
      if (t < .95) { if (t < .5 || t > .82) P.move(Math.sin(y) * V0 * (t > .82 ? 2.4 : 1.3) * dt, Math.cos(y) * V0 * (t > .82 ? 2.4 : 1.3) * dt); P.y = t < .5 ? H * (1 - (1 - t / .5) ** 2) : t < .82 ? H : H * (1 - ((t - .82) / .13) ** 2); P.air = true; if (t > .4) G.slow = Math.max(G.slow || 0, .3); const a = y + Math.PI + .7; tomas(P, a, inn ? 5 : 8.2, .7, .9 + P.y, 14); ojos(P); for (let i = 0; i < 3; i++) part({ x: P.pos.x + rand(-1, 1), y: P.y + rand(0, 2.6), z: P.pos.z + rand(-1, 1), s: .4, l: .4, c: i ? ROJO : '#ffc48a', b: 1.6 }); }
      else if (!did) { did = 1; P.y = 0; P.air = false; const x = P.pos.x + Math.sin(y), z = P.pos.z + Math.cos(y), r = L ? 9 : 6.8, pc = L ? .16 : .1; P.rig.stop(); P.rig.play('both', .7); P.rig.ct = .36; G.hitstop = .18; G.slow = .7; kick(1.2);
        for (const e of [...G.ents]) if (foes(P, e) && dist2(e.pos, { x, z }) < r + e.r) { hurt(e, Math.max((L ? 210 : 150) * P.power * P.claw, e.boss ? e.max * pc : 0), P, { heavy: 1, skill: 1, kb: 15, stun: 2.4 }); if (e.boss && e.alive) { if (e.state === 'atk') e.state = 'idle'; e.cd = Math.max(e.cd, 1.4); e.rig.play('hit', .6); } }
        num(V(x, 3.2, z), '¡Luna rota!', 'big'); sfx('boom', 1.8); sfx('crit', 1.2); sfx('break', 1.4); sfx('trueno', .7); zarpas(x, z, y, r * .8); crack(x, z, r * .8, ROJO); for (const [q, s, c] of [[r * 1.4, .8, ROJO], [r, .55, '#ffc48a'], [r * .6, .4, '#ffffff']]) ringFx(x, z, q, s, c); burst(V(x, .6, z), 90, ROJO, { v: 15, vy: 5 }); burst(V(x, .6, z), 40, '#ffd0a0', { v: 10, vy: 6 }); debris(V(x, .3, z), 34, '#6a5a4c', 11, 1.1); suelta(x, z, 34, '#5a4a44'); breakNear(x, z, r); G.api.probe(x, z); tomas(P, y + Math.PI + .5, 7.2, 2.2, .9, 14); }
      else if (t > 1.45 && did === 1) { did = 2; const { x, z } = P.pos; P.wolfT = 0; P.gear('full'); P.stats(); P.state = 'skill'; P.kneel = true; P.rig.flash = 1; P.rig.tint('#ffd0b0'); smoke(V(x, .5, z), 22, '#4a3a34', { r: .9 }); burst(V(x, 1, z), 34, '#ffb45a', { v: 6 }); sfx('anvil', 1.4); }
      if (t > 2) { P.kneel = false; P.ulti = 0; P.iframe = .8; P.state = 'idle'; G.shot = null; UI.bars(false); } };
  },
  // ---------- Como lobo ----------
  howl() { if (!G.skill('aullido') || this.hwT > G.time) return; this.hwT = G.time + 7; this.state = 'skill'; this.st = 0; this.iframe = .4; this.rig.play('roar', .9); let did = 0; const P = this; this.sk = () => { if (!did && P.st > .3) { did = 1; const { x, z } = P.pos; sfx('howl', 1.5); kick(.7); for (const [r, t] of [[11, .7], [6, .5]]) ringFx(x, z, r, t, ROJO, .6); for (const e of [...G.ents]) if (foes(P, e) && dist2(e.pos, P.pos) < 10 + e.r) { hurt(e, 26 * P.power, P, { skill: 1, stun: 2.2, kb: 6 }); } else if (e.follow && !e.down) { e.rage = G.time + 8; burst(V(e.pos.x, 1.4, e.pos.z), 14, '#ffb45a', { v: 4 }); } } if (P.st > .8) P.state = 'idle'; }; },
  pounce() { if (this.pcT > G.time || this.sta < 6) return; const B = !this.calma, L = G.skill('lunarota') && B; this.pcT = G.time + (B ? .7 : .9); this.spend(B ? 9 : 16); const t = this.aim(11, 1.5), d = t ? clamp(dist2(t.pos, this.pos) - t.r - .7, 1, 10.5) : 7, y = this.yaw = t ? Math.atan2(t.pos.x - this.pos.x, t.pos.z - this.pos.z) : I.mx || I.my ? this.wish : G.camYaw, P = this; this.buf = 0; this.state = 'skill'; this.st = 0; this.iframe = .34; this.rig.play('both', .62); sfx('dodge', 1.3); let did = 0;
    this.sk = dt => { if (P.st < .34) { P.move(Math.sin(y) * d / .34 * dt, Math.cos(y) * d / .34 * dt); P.y = Math.max(P.y, Math.sin(P.st / .34 * Math.PI) * 1.6); P.vy = 0; } else if (!did) { did = 1; const x = P.pos.x + Math.sin(y) * .9, z = P.pos.z + Math.cos(y) * .9, r = B ? 3.6 : 2.4; let n = 0; for (const e of [...G.ents]) if (foes(P, e) && dist2(e.pos, { x, z }) < r + e.r) { if (hurt(e, (B ? 52 : 40) * P.power * P.claw, P, { heavy: 1, kb: 8, stun: B ? .9 : 0 }) !== 'no') n++; } breakNear(x, z, 2.4); G.api.probe(x, z); crack(x, z, B ? 3.2 : 1.8, B ? ROJO : '#ffab45'); if (B) ringFx(x, z, 4.6, .4, ROJO); smoke(V(x, .1, z), 10); kick(B ? .6 : .35); sfx('boom', B ? .9 : .5); P.bite(n); G.ev('salto'); } if (P.st > .5) P.state = 'idle'; }; },
  bite(n) { if (!(n > 0) || this.calma) return; const c = G.skill('colmillo'), h = Math.min(this.max - this.hp, this.max * (c ? .024 : .009) * Math.min(3, n)); if (h > 0) { this.hp += h; for (let i = 0; i < (c ? 5 : 2); i++) part({ x: this.pos.x + rand(-.5, .5), y: rand(.4, 2.2), z: this.pos.z + rand(-.5, .5), vy: 1.6, s: .22, l: .6, c: '#7dff9a' }); } },
  // ---------- Cada cuadro ----------
  lunaTick(dt) {
    const w = this.wolf && !this.calma, wx = G.wx; armaLuna(); if (!trs) trs = [new Trail('#ff4a2a', 12), new Trail('#ff4a2a', 12)];
    if (wx) wx.luna = damp(wx.luna || 0, this.ulti ? 1 : w ? .72 : 0, this.ulti ? 4 : 2.2, dt); const k = wx?.luna || 0, inn = this.pos.x > 250; luna.visible = k > .02; if (luna.visible) { const c = G.cam.position, D = 420, l = Math.hypot(dir.x, dir.y, dir.z), s = 210 * (.75 + .25 * k); luna.position.set(c.x + dir.x / l * D, c.y + dir.y / l * D, c.z + dir.z / l * D); luna.lookAt(c); luna.scale.setScalar(s * 2); luna.material.uniforms.k.value = clamp(k * 1.25); luna.material.uniforms.t.value = G.time; }
    const at = w && this.state === 'atk' && Math.abs(this.st / this.c.dur - this.c.at) < .24 || w && this.state === 'skill' && !this.ulti && this.st < .5; ['handR', 'handL'].forEach((h, i) => trs[i].push(this.rig.point(h, 0, .05, 0, V()), this.rig.point(h, 0, -.45, .12, V()), at));
    if (!w) return; if (Math.random() < .7) ojos(this); if (Math.random() < .3) part({ x: this.pos.x + rand(-.7, .7), y: rand(.2, 2.6), z: this.pos.z + rand(-.7, .7), vy: 1, s: .22, l: .7, c: ROJO, b: 1.4 });
    if (G.cine || G.ui || this.ulti || G.S.free) return; this.wolfT -= dt; if (this.wolfT < 3 && Math.floor(this.wolfT) !== this.wolfS) { this.wolfS = Math.floor(this.wolfT); sfx('latido', .9); } if (this.wolfT <= 0 && !['skill', 'dodge'].includes(this.state) && !this.air) { this.wolfT = 0; this.cerca() ? this.final() : this.human(); }
  },
  pisada() { if (!this.wolf || this.calma || this.sp < 5) return; this.pz = (this.pz || 0) + 1; sfx('boom', .16); kick(.09); smoke(V(this.pos.x, .08, this.pos.z), 2, '#5a4a44'); if (this.pz % 2) crack(this.pos.x, this.pos.z, .85, ROJO, 3.4); }
});
