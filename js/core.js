// Núcleo: utilidades, constructor de geometría y materiales
import * as THREE from 'three'; import { conAlt, conAltS, alt } from './valle.js'; export { alt };
export { THREE };
export const G = { time: 0, dt: 0, ents: [], lamps: [], q: 'alta' }; // estado compartido entre módulos
// Modo ligero: lo usa el celular por defecto. En «alta» el celular dibuja igual que el computador
G.toque = (() => { try { return matchMedia('(pointer:coarse)').matches; } catch { return false; } })();
G.movil = (() => { const u = new URLSearchParams(location.search); if (u.has('ligero')) return true; let q; try { q = JSON.parse(localStorage.getItem('blackhaven-graf'))?.q; } catch { } return q === 'ligera' || G.toque && q !== 'alta'; })();
if (G.movil) { // sin pasadas extra sobre la imagen: el tono final va dentro de cada material
  THREE.ShaderChunk.colorspace_fragment += '\n{ vec3 c=clamp(gl_FragColor.rgb,0.,1.); float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,1.12); gl_FragColor.rgb=mix(c,c*c*(3.-2.*c),.2); }';
  THREE.ShaderMaterial.prototype.onBeforeCompile = function (s) { conAltS(s, this); if (/<colorspace_fragment>|depthTexture/.test(s.fragmentShader)) return; const i = s.fragmentShader.lastIndexOf('}'); s.fragmentShader = s.fragmentShader.slice(0, i) + '\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'; };
}
export const TAU = Math.PI * 2;
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, t) => a + (b - a) * t;
export const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
export const angDiff = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
export const rand = (a = 0, b = 1) => a + Math.random() * (b - a);
export const pick = a => a[Math.floor(Math.random() * a.length)];
export const dist2 = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
export function seeded(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ---------- Geometrías base (con normal suavizada para el contorno) ----------
const cache = new Map();
function finish(g) {
  const p = g.attributes.position, n = g.attributes.normal, m = new Map(), o = new Float32Array(p.count * 3);
  const key = i => `${Math.round(p.getX(i) * 500)},${Math.round(p.getY(i) * 500)},${Math.round(p.getZ(i) * 500)}`;
  for (let i = 0; i < p.count; i++) { const k = key(i), a = m.get(k) || [0, 0, 0]; a[0] += n.getX(i); a[1] += n.getY(i); a[2] += n.getZ(i); m.set(k, a); }
  for (let i = 0; i < p.count; i++) { const a = m.get(key(i)), l = Math.hypot(...a) || 1; o[i * 3] = a[0] / l; o[i * 3 + 1] = a[1] / l; o[i * 3 + 2] = a[2] / l; }
  g.userData.o = o; return g;
}
export const LO = { on: false }; // modelo liviano: las mismas piezas con menos caras
function base(k, fn) { if (!cache.has(k)) cache.set(k, finish(fn())); return cache.get(k); }
const boxG = (t = 1) => base('box' + t, () => { const g = new THREE.BoxGeometry(1, 1, 1); if (t !== 1) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) if (p.getY(i) > 0) { p.setX(i, p.getX(i) * t); p.setZ(i, p.getZ(i) * t); } g.computeVertexNormals(); } g.userData.caja = 1; return g; });
const puffG = (e = .5, U1 = LO.on ? 8 : 14, V1 = LO.on ? 6 : 10) => base(`puff${e},${U1}`, () => { // superelipsoide: cajas redondeadas
  const g = new THREE.SphereGeometry(.5, U1, V1), p = g.attributes.position;
  const f = v => Math.sign(v) * Math.pow(Math.abs(v) * 2, e) * .5;
  for (let i = 0; i < p.count; i++) p.setXYZ(i, f(p.getX(i)), f(p.getY(i)), f(p.getZ(i)));
  g.computeVertexNormals(); const n = g.attributes.normal; // cierra la costura de la esfera
  for (let r = 0; r <= V1; r++) { const a = r * (U1 + 1), b = a + U1, x = n.getX(a) + n.getX(b), y = n.getY(a) + n.getY(b), z = n.getZ(a) + n.getZ(b), l = Math.hypot(x, y, z) || 1; n.setXYZ(a, x / l, y / l, z / l); n.setXYZ(b, x / l, y / l, z / l); }
  return g; });
const sphG = (a = LO.on ? 7 : 12, b = LO.on ? 5 : 9) => base(`s${a},${b}`, () => new THREE.SphereGeometry(.5, a, b));
const cylG = (t, sg = 10, seg = LO.on ? Math.min(sg, 6) : sg) => base(`c${t},${seg}`, () => new THREE.CylinderGeometry(.5 * t, .5, 1, seg));
const torG = (r = .2, s = LO.on ? 8 : 14, q = LO.on ? 3 : 6) => base(`t${r},${s}`, () => new THREE.TorusGeometry(.5, r * .5, q, s));
const priG = () => base('prism', () => { // techo a dos aguas; cumbrera en X
  const v = [[-.5, 0, .5], [.5, 0, .5], [.5, 1, 0], [-.5, 1, 0], [.5, 0, -.5], [-.5, 0, -.5]], q = [[0, 1, 2], [0, 2, 3], [4, 5, 3], [4, 3, 2], [1, 4, 2], [5, 0, 3], [1, 0, 5], [1, 5, 4]];
  const a = []; q.forEach(t => t.forEach(i => a.push(...v[i]))); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); g.computeVertexNormals(); return g; });

const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = V(), S = V(), N3 = new THREE.Matrix3(), vv = V(), col = new THREE.Color();
export class Builder {
  constructor() { this.p = []; this.n = []; this.c = []; this.f = []; this.e = []; this.o = []; this.si = []; this.sw = []; this.ix = []; this.bone = 0; this.off = V(); this.base = null; }
  at(x, y, z, ry = 0) { this.base = new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z); return this; }
  on(i, off) { this.bone = i; this.off = off; return this; }
  add(g, sx, sy, sz, x, y, z, color, o = {}) {
    if (LO.on && !o.glow && Math.max(sx, sy, sz) < .06) return this; // de lejos no se ve
    const k3 = this.k3?.[this.bone]; if (k3) { const k = k3; x *= k[0]; y = y * k[1] + k[4]; z = z * k[2] + k[5]; sx *= k[0]; sy *= k[1]; sz *= k[2]; }
    M.compose(P.set(x + this.off.x, y + this.off.y, z + this.off.z), Q.setFromEuler(E.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ')), S.set(sx, sy, sz));
    if (this.base) M.premultiply(this.base);
    N3.getNormalMatrix(M); col.set(color);
    const s0 = this.p.length / 3, gp = g.attributes.position, gn = g.attributes.normal, go = g.userData.o, cnt = gp.count, j = o.jit || 0, ol = o.ol ?? 1, bx = g.userData.caja && !o.glow && !o.lisa && g.attributes.uv;
    for (let i = 0; i < cnt; i++) { if (bx) { const c = i >> 2, a = c < 2 ? sz : sx, b = c < 2 || c > 3 ? sy : sz; this.e.push(bx.getX(i) * a, bx.getY(i) * b, a, b); } else this.e.push(0, 0, 0, 0);
      vv.fromBufferAttribute(gp, i).applyMatrix4(M); this.p.push(vv.x, vv.y, vv.z);
      vv.fromBufferAttribute(gn, i).applyMatrix3(N3).normalize(); this.n.push(vv.x, vv.y, vv.z);
      vv.set(go[i * 3], go[i * 3 + 1], go[i * 3 + 2]).applyMatrix3(N3).normalize(); this.o.push(vv.x * ol, vv.y * ol, vv.z * ol);
      this.c.push(col.r, col.g, col.b); this.f.push(o.glow || 0, o.tex || 0); this.si.push(this.bone, 0, 0, 0); this.sw.push(1, 0, 0, 0);
    }
    if (g.index) for (let i = 0; i < g.index.count; i++) this.ix.push(s0 + g.index.getX(i)); else for (let i = 0; i < cnt; i++) this.ix.push(s0 + i);
    return this;
  }
  box(w, h, d, x, y, z, c, o = {}) { return this.add(boxG(o.t), w, h, d, x, y, z, c, o); }
  puff(w, h, d, x, y, z, c, o = {}) { return this.add(puffG(o.e), w, h, d, x, y, z, c, o); }
  sph(w, h, d, x, y, z, c, o = {}) { return this.add(o.lo ? sphG(7, 5) : sphG(), w, h, d, x, y, z, c, o); }
  cyl(r, h, x, y, z, c, o = {}) { return this.add(cylG(o.t ?? 1, o.seg), r * 2, h, (o.rz2 || r) * 2, x, y, z, c, o); }
  cone(r, h, x, y, z, c, o = {}) { return this.cyl(r, h, x, y, z, c, { ...o, t: 0.01 }); }
  tor(r, x, y, z, c, o = {}) { return this.add(torG(o.r), r * 2, r * 2, r * 2 * (o.d || 1), x, y, z, c, o); }
  prism(w, h, d, x, y, z, c, o = {}) { return this.add(priG(), w, h, d, x, y, z, c, o); }
  sheet(rows, color, lining, boneFn) { // capa: rows=[{y,w,z}], pesos suaves entre huesos
    const cols = 6, start = this.p.length / 3, cA = new THREE.Color(color), cB = new THREE.Color(lining), trim = new THREE.Color(rows.trim || color);
    for (let s = 0; s < 2; s++) rows.forEach((r, i) => { for (let j = 0; j <= cols; j++) {
      const u = j / cols * 2 - 1, zc = r.z + (1 - u * u) * -.09 + (s ? .025 : 0); this.p.push(u * r.w / 2, r.y, zc);
      const nx = u * .5, nz = s ? 1 : -1, l = Math.hypot(nx, nz); this.n.push(nx / l, 0, nz / l); this.o.push(nx / l, 0, nz / l);
      const C = s ? cB : (i >= rows.length - 1 || j === 0 || j === cols) ? trim : cA; this.c.push(C.r, C.g, C.b); this.f.push(0, 0);
      const [a, b, w] = boneFn(r.y); this.si.push(a, b, 0, 0); this.sw.push(1 - w, w, 0, 0);
    } });
    for (let s = 0; s < 2; s++) for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < cols; j++) {
      const a = start + s * rows.length * (cols + 1) + i * (cols + 1) + j, b = a + 1, c = a + cols + 1, d = c + 1;
      s ? this.ix.push(a, c, b, b, c, d) : this.ix.push(a, b, c, b, d, c);
    } return this;
  }
  geo(skin) {
    const g = new THREE.BufferGeometry(), F = (n, a, s) => g.setAttribute(n, new THREE.BufferAttribute(new Float32Array(a), s));
    F('position', this.p, 3); F('normal', this.n, 3); F('color', this.c, 3); F('aFx', this.f, 2);
    if (!skin) { while (this.e.length < this.p.length / 3 * 4) this.e.push(0); F('aEd', this.e, 4); }
    if (this.uvs) { const u = new Float32Array(this.p.length / 3 * 2); for (const [a, q] of this.uvs) u.set(q, a * 2); g.setAttribute('uv', new THREE.BufferAttribute(u, 2)); }
    if (this.uva) { const u = new Float32Array(this.p.length / 3 * 2); for (const [a, q] of this.uva) u.set(q, a * 2); g.setAttribute('aUa', new THREE.BufferAttribute(u, 2)); }
    if (skin) { F('oN', this.o, 3); g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint16Array(this.si), 4)); F('skinWeight', this.sw, 4); }
    g.setIndex(this.p.length / 3 > 65535 ? new THREE.BufferAttribute(new Uint32Array(this.ix), 1) : new THREE.BufferAttribute(new Uint16Array(this.ix), 1));
    return g;
  }
}

// ---------- Materiales ----------
const grad = new THREE.DataTexture(new Uint8Array([70, 125, 190, 240, 255]), 5, 1, THREE.RedFormat);
grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
export const U = { mgP: { value: [0, 1, 2].map(() => new THREE.Vector4(0, 0, 0, 1)) }, mgC: { value: [0, 1, 2].map(() => new THREE.Color(0, 0, 0)) }, glow: { value: 1 }, time: { value: 0 }, wind: { value: 1 }, wet: { value: 0 }, sky: { value: new THREE.Color() },
  rip: { value: Array.from({ length: 8 }, () => new THREE.Vector4(0, 0, -99, 0)) }, rain: { value: 0 }, lampP: { value: Array.from({ length: 5 }, () => new THREE.Vector4()) }, lampC: { value: Array.from({ length: 5 }, () => new THREE.Color()) }, sunC: { value: new THREE.Color() }, sunD: { value: V(0, 1, 0) }, hor: { value: new THREE.Color() }, top: { value: new THREE.Color() },
  agua: () => ({ uTm: U.time, uRip: U.rip, uRain: U.rain, uLP: U.lampP, uLC: U.lampC, uSunC: U.sunC, uSunD: U.sunD, uHor: U.hor, uTop: U.top }) };
// piezas comunes del agua: ondas de pisadas, gotas de lluvia, cielo y faroles reflejados
export const AG = `uniform float uTm,uRain; uniform vec4 uRip[8]; uniform vec4 uLP[5]; uniform vec3 uLC[5]; uniform vec3 uSunC,uSunD,uHor,uTop;
vec2 rizos(vec2 p){ vec2 g=vec2(0.); for(int i=0;i<8;i++){ float a=uTm-uRip[i].z; if(a<0.||a>1.9) continue; vec2 d=p-uRip[i].xy; float l=length(d); if(l>4.6) continue; float w=l-a*2.1; g+=d/max(l,.02)*cos(w*13.)*exp(-w*w*7.)*(1.-a/1.9)*uRip[i].w; } return g; }
float hg(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y); }
vec2 gotas(vec2 p){ if(uRain<.03) return vec2(0.); vec2 g=vec2(0.); for(int k=0;k<2;k++){ float s=k==0?1.5:2.3; vec2 q=p*s+float(k)*7.3,c=floor(q); float h=hg(c),t=uTm*(1.1+h*.5)+h*9.,f=fract(t); vec2 o=.5+.28*(vec2(hg(c+floor(t)),hg(c+floor(t)+5.))-.5),d=fract(q)-o; float l=length(d),w=l-f*.42; g+=d/max(l,.02)*cos(w*40.)*exp(-w*w*260.)*(1.-f)*step(h,uRain*1.1); } return g; }
vec3 cielo(vec3 R){ return mix(uHor,uTop,pow(clamp(R.y,0.,1.),.62)); }
vec3 faroles(vec3 w,vec3 R){ vec3 o=vec3(0.); for(int i=0;i<5;i++){ if(uLP[i].w<.01) continue; vec3 d=uLP[i].xyz-w; float l=length(d); vec3 e=d/l; vec3 r=normalize(vec3(R.x,mix(R.y,e.y,.72),R.z)); o+=uLC[i]*pow(max(dot(r,e),0.),110.)*min(uLP[i].w*.055,1.6)/(1.+l*.035); } return o; }
`;

// luces de magia: hasta tres a la vez, en coordenadas de la cámara
const MGF = `uniform vec4 uMP[3]; uniform vec3 uMC[3];
vec3 magia(vec3 vv,vec3 nn){ vec3 o=vec3(0.); for(int i=0;i<3;i++){ if(uMC[i].x+uMC[i].y+uMC[i].z<.01) continue; vec3 d=uMP[i].xyz+vv; float l=length(d); float a=max(0.,1.-l/uMP[i].w); o+=uMC[i]*a*a*(.3+.7*max(dot(nn,d/max(l,.01)),0.)); } return o; }
`;
export function conMagia(s) { s.uniforms.uMP = U.mgP; s.uniforms.uMC = U.mgC; s.fragmentShader = MGF + s.fragmentShader.replace(/#include <lights_(lambert|toon)_fragment>/, m => 'totalEmissiveRadiance+=(diffuseColor.rgb+.04)*magia(vViewPosition,normal);\n' + m); }
export const texAl = new THREE.DataArrayTexture(new Uint8Array(4 * 25).fill(255), 1, 1, 25); texAl.colorSpace = THREE.SRGBColorSpace; texAl.wrapS = texAl.wrapT = THREE.RepeatWrapping; texAl.magFilter = THREE.LinearFilter; texAl.minFilter = THREE.LinearMipmapLinearFilter; texAl.generateMipmaps = true; texAl.anisotropy = 4; texAl.needsUpdate = true; // texturas de aldea y naturaleza, una por capa
export const texCu = new THREE.Texture(); texCu.colorSpace = THREE.SRGBColorSpace; texCu.flipY = false; texCu.anisotropy = 4; // textura de cuerpos y ropa
export function charMat(rim = '#8fb4ff') {
  const m = new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: grad, map: texCu });
  m.userData = { ek: { value: 0 }, ea: { value: 0 }, ec: { value: new THREE.Color('#b48cff') }, flash: { value: 0 }, fc: { value: new THREE.Color('#fff') }, rim: { value: new THREE.Color(rim) }, fade: { value: 0 }, glow: { value: 1 }, gr: { value: 0 }, gc: { value: new THREE.Color('#cfe4ff') }, hn: { value: 0 }, hit: { value: Array.from({ length: 4 }, () => new THREE.Vector4(0, -9, 0, 0)) }, hb: { value: Array.from({ length: 4 }, () => new THREE.Vector2(-99, 0)) }, hc: { value: new THREE.Color('#ffab45') } };
  m.onBeforeCompile = s => { conAlt(s); const ud = m.userData; s.uniforms.uHn = ud.hn; s.uniforms.uGr = ud.gr; s.uniforms.uGc = ud.gc; s.uniforms.uHit = ud.hit; s.uniforms.uHb = ud.hb; s.uniforms.uHc = ud.hc; s.uniforms.uTi = U.time; s.uniforms.uEk = ud.ek; s.uniforms.uEa = ud.ea; s.uniforms.uEc = ud.ec;
    s.uniforms.uFlash = m.userData.flash; s.uniforms.uFC = m.userData.fc; s.uniforms.uRim = m.userData.rim; s.uniforms.uFade = m.userData.fade; s.uniforms.uGl = m.userData.glow;
    s.vertexShader = 'attribute vec2 aFx; uniform float uHn; uniform vec4 uHit[4]; varying float vG; varying vec3 vP;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vG=aFx.x; vP=position; if(uHn>.5){ for(int i=0;i<4;i++){ float d=distance(position,uHit[i].xyz)/max(uHit[i].w,.01); if(d<1.) transformed-=objectNormal*uHit[i].w*.2*(1.-d*d); } }');
    s.fragmentShader = `uniform float uFlash,uFade,uGl,uHn,uTi,uGr,uEk,uEa; uniform vec3 uGc,uEc; uniform vec4 uHit[4]; uniform vec2 uHb[4]; uniform vec3 uFC,uRim,uHc; varying float vG; varying vec3 vP;
      float hq(vec3 p){ p=fract(p*vec3(.3183,.3679,.2718)+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
      float n3(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(hq(i),hq(i+vec3(1,0,0)),f.x),mix(hq(i+vec3(0,1,0)),hq(i+vec3(1,1,0)),f.x),f.y),mix(mix(hq(i+vec3(0,0,1)),hq(i+vec3(1,0,1)),f.x),mix(hq(i+vec3(0,1,1)),hq(i+vec3(1,1,1)),f.x),f.y),f.z); }\n` + s.fragmentShader
      .replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n if(uFade>0.){ vec3 c=floor(vP*22.); float h=fract(sin(dot(c,vec3(12.98,78.23,37.7)))*43758.5); if(h<uFade) discard; }')
      .replace('#include <emissivemap_fragment>', `totalEmissiveRadiance += vColor.rgb*max(vG,0.)*uGl;
        if(uGr>.002){ vec3 q=vP*4.6+(n3(vP*9.)-.5)*.35, ci=floor(q), cf=q-ci; float f1=9.,f2=9.; for(int x=-1;x<=1;x++) for(int y=-1;y<=1;y++) for(int z=-1;z<=1;z++){ vec3 g=vec3(float(x),float(y),float(z)),c=ci+g; float h=hq(c); vec3 o=vec3(h,fract(h*57.31),fract(h*131.7)); vec3 v=g+o-cf; float d=dot(v,v); if(d<f1){ f2=f1; f1=d; } else if(d<f2) f2=d; } float e=sqrt(f2)-sqrt(f1), m=smoothstep(0.,.2,uGr*1.3-n3(vP*2.3+9.)*1.05), w=.035+.05*uGr, l=(1.-smoothstep(w*.45,w,e))*m; diffuseColor.rgb*=1.-m*.4*(1.-smoothstep(w,w*3.4,e)); diffuseColor.rgb*=1.-l*.9; totalEmissiveRadiance+=uGc*l*(1.5+.4*sin(uTi*7.+vP.y*9.)); }
        if(uHn>.5){ float dk=0.,gl=0.,li=0.; for(int i=0;i<4;i++){ float d=distance(vP,uHit[i].xyz)/max(uHit[i].w,.01); if(d<1.25){ float a=max(0.,uTi-uHb[i].x),k=1.-smoothstep(.35,1.25,d); dk=max(dk,k); gl=max(gl,k*exp(-a*.75)*(1.+2.*exp(-a*6.))); } }
          if(dk>.01){ float r=abs(n3(vP*17.)-.5)+abs(n3(vP*34.+5.)-.5)*.35; li=(1.-smoothstep(.02,.11,r))*smoothstep(0.,.35,dk); diffuseColor.rgb*=(1.-dk*.42)*(1.-li*.75); totalEmissiveRadiance+=uHc*li*gl*2.2+uHc*dk*gl*.1; } }
        if(uEa>.01){ if(uEk<1.5){ float fr=floor(uTi*15.); float a=abs(n3(vP*4.6+vec3(0.,uTi*2.,fr*3.7))-.5)+abs(n3(vP*10.+fr*5.1)-.5)*.4; float l=1.-smoothstep(.02,.085,a); diffuseColor.rgb*=1.-.3*uEa; totalEmissiveRadiance+=mix(uEc,vec3(1.),l*.5)*l*2.4*uEa+uEc*.12*uEa; }
          else if(uEk<2.5){ float n=n3(vP*7.-vec3(0.,uTi*1.1,0.))*.65+n3(vP*15.-vec3(0.,uTi*1.8,0.))*.35; float b=smoothstep(.50,.62,n); diffuseColor.rgb*=1.-uEa*.6; totalEmissiveRadiance+=mix(uEk>2.1?vec3(.6,.0,.03):vec3(1.5,.24,.03),uEk>2.1?vec3(1.5,.06,.12):vec3(2.3,1.25,.3),smoothstep(.60,.70,n))*b*uEa; }
          else if(uEk<3.5){ float n=n3(vec3(vP.x*9.,vP.y*3.2+uTi*2.4,vP.z*9.)); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.55,.75,.95),uEa); totalEmissiveRadiance+=uEc*smoothstep(.62,.70,n)*.75*uEa; }
          else { float n=n3(vP*5.)*.6+n3(vP*13.)*.4; float b=smoothstep(1.-uEa*.75,1.-uEa*.75+.05,n+.28); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.95,1.),b*.85); totalEmissiveRadiance+=uEc*b*.18; } }
        if(uFade>0.&&uEk>.5){ vec3 fc2=floor(vP*22.); float h=fract(sin(dot(fc2,vec3(12.98,78.23,37.7)))*43758.5); totalEmissiveRadiance+=uEc*2.6*smoothstep(uFade+.22,uFade,h); }
        float rm=1.-saturate(dot(normalize(vViewPosition),normal)); totalEmissiveRadiance += uRim*smoothstep(.62,.9,rm)*.22*step(-1.,vG);`)
      .replace('#include <opaque_fragment>', 'outgoingLight=mix(outgoingLight,uFC,uFlash);\n#include <opaque_fragment>');
    conMagia(s);
  };
  m.customProgramCacheKey = () => 'char'; return m;
}
export const outlineMat = new THREE.MeshBasicMaterial({ color: '#0c0a10', side: THREE.BackSide });
outlineMat.onBeforeCompile = s => { conAlt(s); s.vertexShader = 'attribute vec3 oN;\n' + s.vertexShader.replace('#include <begin_vertex>', 'vec3 transformed = position + oN*0.013;'); };

// ---------- La zona noble después de la explosión: los muros se cortan a una altura irregular y los techos se vienen abajo ----------
// ru: centro, radio alcanzado y fuerza · ro: círculo ya reconstruido y cuánto cayó el palacio · br: brasas
Object.assign(U, { ru: { value: new THREE.Vector4(79, -6, 0, 0) }, ro: { value: new THREE.Vector4(0, 0, 0, 0) }, br: { value: 0 }, fu: { value: new THREE.Vector4(0, 0, 0, 0) } });
export const conRuina = s => { s.uniforms.uRu = U.ru; s.uniforms.uRo = U.ro; s.uniforms.uBr = U.br; };
export const RUI = `uniform vec4 uRu,uRo;
float ruK(vec2 p){ if(uRu.w<=0.||p.x>102.6||p.y<-103.||p.y>38.6) return 0.; float z=max(step(53.2,p.x),step(39.,p.x)*step(p.y,-55.5))*step(7.4,min(distance(p,vec2(108.,0.)),min(distance(p,vec2(108.,-54.)),distance(p,vec2(108.,-108.))))); return z*uRu.w*(1.-smoothstep(uRu.z-20.,uRu.z,distance(p,uRu.xy)))*smoothstep(uRo.z-6.,uRo.z+.01,distance(p,uRo.xy)); }
vec3 ruY(vec3 w,float k){ if(k<=0.||(w.x<56.3&&w.y<3.6&&w.z>-40.2&&w.z<-3.9)) return w; float y0=w.y; float n=.5+.5*sin(w.x*.71+sin(w.z*.93)*1.4)*cos(w.z*.63+w.x*.23), h=.5+5.6*n*n; if(w.y>h){ float e=w.y-h; w.xz+=vec2(sin(w.y*2.9+w.x*.8),cos(w.y*2.3+w.z*.7))*min(1.9,e*.3)*k; w.y=mix(w.y,h+min(e,9.)*.075*sin(w.x*3.1+w.z*2.7+w.y),k); w.y=max(w.y,min(y0,.08)); } return w; }
`;
// Material del mundo: 1 piedra, 2 madera, 3 teja, 4 estuco, 5 adoquín, 6 pasto/tierra
export const worldMat = new THREE.MeshLambertMaterial({ vertexColors: true });
worldMat.onBeforeCompile = s => { conAlt(s); conRuina(s);
  s.uniforms.uAl = { value: texAl }; s.uniforms.uGl = U.glow; s.uniforms.uFu = U.fu; s.uniforms.uT = U.time; s.uniforms.uWet = U.wet; s.uniforms.uSky = U.sky; Object.assign(s.uniforms, U.agua());
  s.vertexShader = RUI + 'varying float vRu; attribute vec2 aFx; attribute vec2 aUa; varying vec2 vUa; varying float vCa; attribute vec4 aEd; varying vec4 vE; varying vec2 vFx; varying vec3 vW, vWN; varying float vAl;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vCa=max(0.,aFx.y-40.); vUa=aUa; vFx=vec2(aFx.x,aFx.y>39.5?0.:aFx.y); vE=aEd; vW=(modelMatrix*vec4(position,1.)).xyz; vRu=ruK(vW.xz); if(vRu>0.){ vec3 rw=ruY(vW,vRu); transformed+=(inverse(mat3(modelMatrix))*(rw-vW)); vFx.x*=1.-vRu; } vWN=normalize(mat3(modelMatrix)*normal); vAl=altura(vW.xz);');
  s.fragmentShader = AG + `precision highp sampler2DArray; uniform sampler2DArray uAl; varying vec2 vUa; varying float vCa; varying float vRu; uniform float uBr; uniform vec4 uFu; uniform float uGl,uT,uWet; uniform vec3 uSky; varying vec2 vFx; varying vec4 vE; varying vec3 vW, vWN; varying float vAl; float hB=0.,quem=0.;
  float h2(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y); }
  float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
  ` + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec3 an=abs(vWN); float dst=length(vViewPosition); float fd=1.-smoothstep(28.,85.,dst); vec2 uv= an.y>.75? vW.xz : an.x>an.z? vW.zy : vW.xy; float k=1.; int T=int(vFx.y+.5); int cap=vCa>.5?int(vCa+.5):T==1?1:T==3?4:T==4?3:T==5?2:0; vec2 tu=vCa>.5?vUa:T==1?uv*.24:T==3?(an.x>an.z?vec2(vW.z,-vW.y*1.35):vec2(vW.x,-vW.y*1.35))*.34:T==4?uv*.2:vW.xz*.2; vec3 tc=texture(uAl,vec3(tu,float(cap))).rgb; float tl=dot(tc,vec3(.33));
    if(T==1) k=clamp(tl/.27,.35,1.5);
    else if(T==2) k=mix(.72,1.,smoothstep(0.,.03,abs(fract(uv.x/.32)-.5)*.32))*(.88+.2*ns(uv*vec2(9.,1.3)));
    else if(T==3) k=clamp(tl/.17,.3,1.55);
    else if(T==4) k=clamp(tl/.42,.6,1.3);
    if(T==1||T==3) hB=tl*.05; else if(T==2) hB=smoothstep(0.,.05,abs(fract(uv.x/.32)-.5)*.32)*.012;
    if(T<=4) k=mix(.93,k,fd);
    if(vFx.y>4.5){ float g=clamp(vFx.y-5.,0.,1.); float c=mix(.93,g<.98?clamp(tl/.25,.4,1.5):.93,fd); vec2 gp=vW.xz+vW.y*vec2(.83,.57); float gr=.72+.36*ns(gp*.55)+.22*ns(gp*4.)*fd; k=mix(c,gr,g)*(.86+.24*ns(vW.xz*.09)); }
    float ao = vFx.y<4.5 ? mix(.72,1.,smoothstep(0.,2.2,vW.y)) : 1.;
    if(vFx.x<.01) diffuseColor.rgb*=k*ao; if(vCa>.5) diffuseColor.rgb*=tc*1.45;
    if(uFu.x>.01&&vFx.y<4.5&&vW.y>.25&&vW.z>80.&&vW.z<103.&&vW.x>17.&&vW.x<73.){ float dt=min(min(length(max(abs(vW.xz-vec2(40.,95.))-vec2(4.8,3.4),0.)),length(max(abs(vW.xz-vec2(21.5,92.))-vec2(3.2,10.6),0.))),length(max(abs(vW.xz-vec2(66.6,91.))-vec2(5.2,11.6),0.))); float hq=ns(uv*.6+4.)*.6+ns(uv*2.6)*.4; quem=uFu.x*step(dt,1.5)*(.62+.38*smoothstep(.3,.6,hq+min(.25,vW.y*.04))); if(vFx.x>.01) quem=0.; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.33)))*vec3(.17,.14,.14),quem*.93); }
    if(vRu>.01){ float hs=ns(uv*.55)*.6+ns(uv*2.3)*.4; diffuseColor.rgb=mix(diffuseColor.rgb,mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.33))),.45)*mix(.2,.86,smoothstep(.3,.72,hs)),vRu); }
    // esquinas: canto claro y gastado, con mordidas
    if(vE.z>.01){ vec2 q=min(vE.xy,vE.zw-vE.xy); float m=min(q.x,q.y), lo=min(vE.z,vE.w), an2=min(.055,lo*.13)*(.55+.9*ns(uv*3.1)), w=fwidth(m)+.002, b=1.-smoothstep(an2-w,an2+w,m); b*=1.-smoothstep(14.,46.,dst); diffuseColor.rgb*=1.+b*(T==2?.42:T==1?.36:T==0?.3:.2); if(T==1||T==4) diffuseColor.rgb*=1.-.16*smoothstep(an2*2.4,an2,m)*(1.-b)*fd; }
    // suciedad al pie, humedad que escurre y musgo donde pega poco el sol
    if(vFx.y<4.5 && vW.x<250. && vFx.x<.01 && (T==1||T==4||T==2)){ float an1=ns(uv*vec2(1.1,.7)+3.), pie=1.-smoothstep(.1,.55+an1*1.15,vW.y); vec3 g=T==1? vec3(.42,.42,.30): vec3(.44,.37,.28); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*g*1.5,pie*.62*step(an.y,.75));
      if(T!=2 && an.y<.6){ float es=ns(vec2(uv.x*2.3,uv.y*.16))*.65+ns(vec2(uv.x*7.,uv.y*.3))*.35; diffuseColor.rgb*=1.-.26*smoothstep(.55,.85,es)*mix(.4,1.,fd); }
      if(T==1){ float mu=smoothstep(.6,.8,ns(uv*.8+11.)*.7+ns(uv*3.7)*.3)*(vWN.y>.6?1.:.55*(1.-smoothstep(.2,2.6,vW.y))); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.16,.22,.07)*(.7+.6*ns(uv*9.)),mu*.7); } }
    if(T==3 && vW.x<250.){ float mu=smoothstep(.58,.82,ns(vW.xz*.45)*.6+ns(vW.xz*2.1)*.4); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.62,.74,.42),mu*.55); }
    hB*=(1.-smoothstep(9.,26.,dst))*(1.-clamp(vFx.y-5.,0.,1.)); }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
  if(hB>0.||length(vViewPosition)<26.){ vec3 sx=dFdx(-vViewPosition), sy=dFdy(-vViewPosition); vec3 r1=cross(sy,normal), r2=cross(normal,sx); float de=dot(sx,r1); vec3 gr=sign(de)*(dFdx(hB)*r1+dFdy(hB)*r2); vec3 nn=abs(de)*normal-gr; float ln=length(nn); if(ln>1e-9) normal=normalize(mix(normal,nn/ln,.8)); }`)
    .replace('#include <emissivemap_fragment>', 'if(quem>.01&&uFu.y>.01){ vec2 bu=(abs(vWN.y)>.75?vW.xz:abs(vWN.x)>abs(vWN.z)?vW.zy:vW.xy); float ve=ns(bu*1.5+3.)*.7+ns(bu*4.6)*.3; float b=smoothstep(.026,.0,abs(ve-.5))*smoothstep(.45,.7,ns(bu*.55+7.)); float bo=0.; totalEmissiveRadiance+=vec3(1.5,.34,.05)*(b*quem*.9+bo*.5)*uFu.y*(.7+.3*sin(uT*3.5+vW.x*2.+vW.y*3.)); }\n if(vRu>.01&&uBr>.01){ vec2 bu=vW.xz+vW.y*vec2(.7,.9); float b=smoothstep(.74,.86,ns(bu*.8)*.55+ns(bu*4.7)*.45)*(.35+.65*smoothstep(.1,.5,vW.y)); totalEmissiveRadiance+=vec3(1.1,.27,.05)*b*vRu*uBr*(.7+.3*sin(uT*3.+vW.x*2.+vW.z)); }\n if(vFx.x>0.){ float fl=.9+.1*sin(uT*7.+vW.x*3.+vW.z*5.); totalEmissiveRadiance += vColor.rgb*vFx.x*uGl*fl; }\n if((uWet>.01||vFx.y>4.5&&vFx.y<5.5&&vW.z<200.&&vW.x<200.) && vWN.y>.6 && vFx.x<.01){ vec3 vWr=vW+vec3(0.,vAl,0.); vec3 V=normalize(cameraPosition-vWr); float cw=max(uWet,.75*step(4.5,vFx.y)), th=mix(.84,.72,min(1.,uWet*2.)); float ch=smoothstep(th,th+.07+.05*uWet,ns(vW.xz*.42)*.75+ns(vW.xz*1.7)*.25)*step(4.5,vFx.y)*step(vW.y,.2)*(1.-.5*clamp(vFx.y-5.,0.,1.)); float fr=pow(1.-saturate(V.y),2.); diffuseColor.rgb*=1.-uWet*.24-cw*.24*ch; vec3 cs=uSky*(.08+fr*.62); if(ch>.01 && length(vViewPosition)<46.){ vec2 rz=rizos(vW.xz)*.34+gotas(vW.xz)*.2+(vec2(ns(vW.xz*2.6+uT*.3),ns(vW.xz*2.6-uT*.3+9.))-.5)*.05; vec3 R=reflect(-V,normalize(vec3(-rz.x,1.,-rz.y))); R.y=abs(R.y)+.02; cs=mix(uSky,cielo(R),.6)*(.1+fr*.7)+faroles(vWr,R)*(.55+fr)+vec3(.7,.8,1.)*pow(max(dot(rz,vec2(.6,.8)),0.)*2.4,2.)*.35; } totalEmissiveRadiance+=uSky*uWet*fr*.10+cs*cw*ch; }');
  conMagia(s);
  if (G.movil) { let f = s.fragmentShader; const q = (a, b) => { if (!f.includes(a)) console.error('Blackhaven: modo ligero, falta', a.slice(0, 40)); f = f.replace(a, b); };
    
    q('if(T!=2 && an.y<.6){', 'if(false){'); q('if(T==1){ float mu', 'if(false){ float mu'); q('if(T==3 && vW.x<250.){', 'if(false){'); q('if(hB>0.||length(vViewPosition)<26.){', 'if(false){'); q('(uWet>.01||vFx.y>4.5&&vFx.y<5.5&&vW.z<200.&&vW.x<200.)', 'uWet>.01'); s.fragmentShader = f; }
};

// ---------- Texturas de brillo ----------
export function radialTex(inner = .0, pow = 2) { const n = 64, d = new Uint8Array(n * n * 4); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const r = Math.hypot(x - 31.5, y - 31.5) / 32, a = r > 1 ? 0 : Math.pow(1 - Math.max(0, (r - inner) / (1 - inner)), pow), i = (y * n + x) * 4; d[i] = d[i + 1] = d[i + 2] = 255; d[i + 3] = a * 255; } const t = new THREE.DataTexture(d, n, n); t.needsUpdate = true; t.magFilter = t.minFilter = THREE.LinearFilter; return t; }
export const glowTex = radialTex(0, 2.4);
