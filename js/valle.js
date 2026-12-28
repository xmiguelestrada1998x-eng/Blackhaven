// El relieve del valle de Cabraluna. La lógica del juego sigue siendo plana (y = altura sobre el piso);
// esta capa le suma la altura del terreno a todo lo que se dibuja, a la cámara y a las etiquetas en pantalla.
import * as THREE from 'three';
export const VX = -225, VZ = 500, T = 2.5, NX = 181, NZ = 161, CZ = 695;
const H = new Float32Array(NX * NZ), cl = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, s = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); }, mix = (a, b, k) => a + (b - a) * k;
const h2 = (x, y) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return v - Math.floor(v); }, ns = (x, y) => { const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g); return mix(mix(h2(i, j), h2(i + 1, j), u), mix(h2(i, j + 1), h2(i + 1, j + 1), u), v) * 2 - 1; };
// ---------- Borde: hasta dónde se puede caminar, por ángulo (0 sur, 90 este, 180 norte, 270 oeste) ----------
const BO = [[0, 158], [30, 176], [60, 190], [90, 197], [120, 195], [150, 172], [180, 158], [205, 168], [230, 184], [250, 152], [262, 114], [270, 109], [278, 113], [292, 150], [310, 185], [335, 176], [360, 158]];
export function rho(x, z) { const a = (Math.atan2(x, z - CZ) * 180 / Math.PI + 360) % 360; let i = 0; while (BO[i + 1][0] < a) i++; const k = s(BO[i][0], BO[i + 1][0], a); return Math.hypot(x, z - CZ) / (mix(BO[i][1], BO[i + 1][1], k) + ns(x / 21, z / 21) * 3); }
export const enValle = (x, z) => z > 480 && z < 905 && x > -250 && x < 250;
export function encierra(p, r) { if (!enValle(p.x, p.z)) return false; const q = rho(p.x, p.z), m = 1 - r / 165; if (q <= m) return false; p.x *= m / q; p.z = CZ + (p.z - CZ) * m / q; return true; }
// ---------- Río: del salto de agua al norte hasta la salida del sur. [x, z, nivel de la orilla] ----------
const RP = [[-39, 546, 7.6], [-37, 566, 7.5], [-42, 590, 6.4], [-47, 616, 5.4], [-45, 640, 4.6], [-44, 662, 3.8], [-41, 684, 2.8], [-33, 700, 2.2], [-35, 722, 1.4], [-38, 745, .8], [-34, 775, 0], [-30, 800, -.7], [-20, 828, -1.4], [-14, 852, -2], [-10, 890, -3]];
export const RIO = []; for (let i = 0; i < RP.length - 1; i++) { const a = RP[Math.max(0, i - 1)], b = RP[i], c = RP[i + 1], d = RP[Math.min(RP.length - 1, i + 2)], n = Math.ceil(Math.hypot(c[0] - b[0], c[1] - b[1]) / 1.6); for (let j = 0; j < n; j++) { const t = j / n, f = k => .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t * t * t); RIO.push([f(0), f(1), f(2)]); } }
export const LAGO = { x: -39, z: 551, r: 11, n: 7.6 }, BAJO = .55, ANCHO = 4;
export function rio(x, z) { let b = 1e9, n = 0; for (let i = 0; i < RIO.length; i++) { const q = RIO[i], d = (q[0] - x) ** 2 + (q[1] - z) ** 2; if (d < b) { b = d; n = q[2]; } } return [Math.sqrt(b), n]; }
// ---------- Lugares planos: [x, z, radio, transición, altura] ----------
const PL = [[0, 686, 27, 13, 3.2], [-70, 700, 9, 9, 4.6], [70, 700, 13, 12, 5.4], [-76, 770, 26, 13, 7.5], [78, 645, 24, 13, 1.2], [80, 772, 23, 12, 10], [-2, 643, 9, 9, 5.2], [8, 751, 13, 9, 2], [3, 807, 17, 11, .6], [-100, 700, 7, 9, 6], [26, 659, 9, 9, 4.6], [-34, 660, 6, 6, 4.3], [-38, 706, 4, 5, 2.6],
  [140, 690, 8, 26, 19], [97, 588, 14, 11, 13], [-116, 803, 12, 10, 13], [120, 806, 13, 10, 11], [-47, 726, 5, 5, 2.4], [-106, 641, 4, 6]];
const CO = [[-56, 634, 22, 7], [16, 605, 30, 10], [50, 618, 22, 7], [42, 790, 22, 8], [-58, 806, 22, 7], [140, 690, 46, 9], [36, 728, 17, 4], [44, 664, 18, 4.5], [-16, 588, 16, 5], [112, 730, 24, 8], [-90, 735, 16, 4], [40, 838, 22, 7]];
const TE = { x: -116, z: 632, r: 27 };
// caminos nuevos, además de los de siempre
export const SENDAS = [[[66, 700], [84, 697], [104, 699], [120, 694], [138, 691]], [[0, 636], [10, 624], [30, 612], [58, 598], [84, 590], [97, 588]], [[-2, 634], [-14, 612], [-22, 586], [-25, 562]], [[-66, 697], [-78, 676], [-94, 654], [-106, 636]], [[2, 812], [-14, 818], [-48, 822], [-84, 812], [-114, 804]], [[6, 790], [34, 806], [70, 812], [118, 806]]];
export const senda = (x, z) => { let b = 1e9; for (const L of SENDAS) for (let i = 0; i < L.length - 1; i++) { const [ax, az] = L[i], [bx, bz] = L[i + 1], dx = bx - ax, dz = bz - az, t = cl(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)), d = Math.hypot(x - ax - dx * t, z - az - dz * t); if (d < b) b = d; } return b + Math.sin(x * .21 + z * .17) * .5; };
function forma(x, z) {
  const r = rho(x, z), und = ns(x / 33, z / 33) * 1.9 + ns(x / 14, z / 14) * .6; let h = 2.4 + 4 * s(.3, .62, r) + 17 * s(.56, 1, r) ** 1.25 + 58 * s(.99, 1.42, r) + und * (1 + 2.2 * s(.55, 1.1, r)) + ns(x / 9, z / 9) * 2.6 * s(.98, 1.2, r);
  for (const [cx, cz, R, a] of CO) { const d = Math.hypot(x - cx, z - cz) / R; if (d < 1) h += a * (1 - d * d) ** 2; }
  { const d = Math.hypot(x - TE.x, z - TE.z) / TE.r; if (d < 1) { const p = 2.1, q = h / p, f = q - Math.floor(q); h = mix(h, (Math.floor(q) + s(.55, .95, f)) * p, 1 - s(.7, 1, d)); } } // terrazas
  if (x < -58) { const k = (1 - s(6, 15, Math.abs(z - 700 - Math.sin(x * .08) * 2))) * s(-58, -70, x); h = mix(h, 4.4 + (-x - 60) * .045 + 46 * s(-136, -196, x), k * .94); } // el paso hacia la Luna Rota
  const [d, n] = rio(x, z); h = mix(h, n + .25 + ns(x / 8, z / 8) * .25, 1 - s(4.5, 21, d)); { const e = Math.hypot(x - LAGO.x, z - LAGO.z); h = mix(h, LAGO.n + .2, 1 - s(LAGO.r, LAGO.r + 7, e)); h += 27 * s(541, 533, z) * Math.exp(-(((x + 39) / 19) ** 2)) * (1 - s(.0, 1, 0)); }
  for (const q of PL) { const [cx, cz, R, b, a] = q, e = Math.hypot(x - cx, z - cz); if (e < R + b) h = mix(h, a ?? (q.h ?? h), 1 - s(R, R + b, e)); }
  const pu = Math.abs(z - 700) < 6 && Math.abs(x + 33) < 14 ? s(4.4, 2.9, Math.abs(z - 700)) : 0; if (pu) h = mix(h, 2.75, pu); // el puente tapa el cauce
  h -= 1.3 * (1 - s(1.4, 4.7, d)) * (1 - pu); { const e = Math.hypot(x - LAGO.x, z - LAGO.z); if (e < LAGO.r) h = Math.min(h, LAGO.n - .25 - 1.15 * (1 - s(LAGO.r * .45, LAGO.r, e))); }
  return h; }
for (const q of PL) if (q[4] === undefined) q.h = forma(q[0], q[1]);
for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) H[j * NX + i] = forma(VX + i * T, VZ + j * T);
// ---------- Blackhaven en cuatro niveles: el muelle abajo, la puerta sur en 0, la plaza arriba y los nobles y el cuartel en lo alto ----------
// Todo son zonas planas unidas por rampas cortas; los quiebres van en números pares para que el suelo los dibuje justo
export const NV = { muelle: -1.3, plaza: 2.2, alto: 4.4, agua: -2.1 };
const rp = (a, b, x) => cl((x - a) / (b - a)); export const enCiudad = (x, z) => x > -113 && x < 113 && z > -113 && z < 131;
export function ciudad(x, z) { const A = 2.2, D = -1.3; if (z > 40) { if (x > 74.05 && x < 81.95 && z < 50) return A + (D - A) * (z - 40) / 10; if (z < 47.99) { if (x > 73.3 && x < 82.7) return A + (D - A) * (z - 40) / 10; if (Math.abs(x) < 7 || Math.abs(Math.abs(x) - 49) < 5 || Math.abs(x + 74) < 4.5) return A * (1 - (z - 40) / 8); } return x > 60 && z < 74 ? D * Math.min(rp(60, 68, x), 1 - rp(66, 74, z)) : 0; }
  const n = rp(-32, -40, z), gr = z > -4.05 && z < 8.05 && x < 62; let e = x > 54.05 ? gr ? (x - 54) / 8 : 1 : 0; e *= 1 - rp(20, 32, z); return A + A * Math.max(n, e); }
// altura en un punto: los mismos triángulos que dibuja el suelo, para que nadie flote ni se hunda
export function alt(x, z) { if (z < 131) return enCiudad(x, z) ? ciudad(x, z) : 0; const u = (x - VX) / T, v = (z - VZ) / T; if (!(u >= 0 && v >= 0 && u < NX - 1 && v < NZ - 1)) return 0; const i = u | 0, j = v | 0, f = u - i, g = v - j, k = j * NX + i, b = H[k + 1], c = H[k + NX]; return f + g < 1 ? H[k] + f * (b - H[k]) + g * (c - H[k]) : H[k + NX + 1] + (1 - f) * (c - H[k + NX + 1]) + (1 - g) * (b - H[k + NX + 1]); }
export const pend = (x, z) => [(alt(x + 1.6, z) - alt(x - 1.6, z)) / 3.2, (alt(x, z + 1.6) - alt(x, z - 1.6)) / 3.2];
// ¿cuánta agua hay aquí?
export function hondo(x, z) { if (!enValle(x, z)) return 0; const e = Math.hypot(x - LAGO.x, z - LAGO.z); if (e < LAGO.r) return Math.max(0, LAGO.n - BAJO - alt(x, z)); if (x < -60 || x > 5) return 0; const [d, n] = rio(x, z); return d > ANCHO ? 0 : Math.max(0, n - BAJO - alt(x, z)); }

// ---------- La misma altura dentro de los shaders ----------
const tx = new THREE.DataTexture(H, NX, NZ, THREE.RedFormat, THREE.FloatType); tx.minFilter = tx.magFilter = THREE.NearestFilter; tx.needsUpdate = true; export const ALT = { value: tx };
export const GLA = `uniform highp sampler2D uAlt;
float ciud(vec2 p){ if(p.y>40.){ if(p.x>74.05&&p.x<81.95&&p.y<50.) return 2.2-.35*(p.y-40.); if(p.y<47.99){ if(p.x>73.3&&p.x<82.7) return 2.2-.35*(p.y-40.); if(abs(p.x)<7.||abs(abs(p.x)-49.)<5.||abs(p.x+74.)<4.5) return 2.2*(1.-(p.y-40.)/8.); } return p.x>60.&&p.y<74.?-1.3*min(clamp((p.x-60.)/8.,0.,1.),1.-clamp((p.y-66.)/8.,0.,1.)):0.; } float n=clamp((-32.-p.y)/8.,0.,1.),e=0.; if(p.x>54.05) e=p.y>-4.05&&p.y<8.05&&p.x<62.?(p.x-54.)/8.:1.; e*=1.-clamp((p.y-20.)/12.,0.,1.); return 2.2+2.2*max(n,e); }
float altura(vec2 p){ if(p.y<131.) return abs(p.x)<113.&&p.y>-113.?ciud(p):0.; vec2 q=(p-vec2(${VX}.,${VZ}.))/${T}; if(q.x<0.||q.y<0.||q.x>=${NX - 1}.||q.y>=${NZ - 1}.) return 0.; ivec2 i=ivec2(q); vec2 f=q-vec2(i); float b=texelFetch(uAlt,i+ivec2(1,0),0).r, c=texelFetch(uAlt,i+ivec2(0,1),0).r; if(f.x+f.y<1.){ float a=texelFetch(uAlt,i,0).r; return a+f.x*(b-a)+f.y*(c-a); } float d=texelFetch(uAlt,i+ivec2(1,1),0).r; return d+(1.-f.x)*(c-d)+(1.-f.y)*(b-d); }
vec4 alza(vec4 w){ w.y+=altura(w.xz); return w; }
vec4 alzaF(mat4 m,vec3 p){ vec4 w=m*vec4(p,1.); w.y+=altura(m[3].xz); return w; }
vec4 alzaP(vec4 w){ vec2 q=w.xz; w.y+=altura(q); if(q.y<131.) w.y+=min(.11,abs(altura(q+vec2(.6,0.))-altura(q-vec2(.6,0.)))+abs(altura(q+vec2(0.,.6))-altura(q-vec2(0.,.6)))); return w; }
`;
const K = THREE.ShaderChunk, pie = v => `#if defined( USE_INSTANCING )\n ${v}.y+=altura((modelMatrix*instanceMatrix[3]).xz);\n#elif defined( USE_SKINNING )\n ${v}.y+=altura(modelMatrix[3].xz);\n#else\n ${v}.y+=altura(${v}.xz);\n#endif\n`;
{ const a = K.project_vertex, b = 'mvPosition = modelViewMatrix * mvPosition;', c = K.worldpos_vertex, d = 'worldPosition = modelMatrix * worldPosition;'; if (!a.includes(b) || !c.includes(d)) console.error('Blackhaven: cambió three.js, el relieve no se aplica');
  K.project_vertex = a.replace(b, `{ vec4 wA=modelMatrix*mvPosition;\n${pie('wA')} mvPosition=viewMatrix*wA; }`); K.worldpos_vertex = c.replace(d, d + '\n' + pie('worldPosition')); K.clipping_planes_pars_vertex += '\n' + GLA; }
export const conAlt = m => { m.uniforms.uAlt = ALT; };
// a los shaders propios: todo lo que use modelViewMatrix pasa por la altura (salvo cielo, luna y pantalla)
// firme: la pieza entera toma la altura de su centro · piso: manchas y avisos que se acomodan a los escalones y se cortan en los bordes
export function conAltS(sh, mat) { if (mat.plano) return; const re = /modelViewMatrix\s*\*\s*vec4\(\s*([a-z]+)\s*,\s*1\.\s*\)/g; if (mat.firme) sh.vertexShader = sh.vertexShader.replace(re, 'viewMatrix*alzaF(modelMatrix,$1)'); if (mat.piso) { sh.vertexShader = 'varying vec3 vPi;\n' + sh.vertexShader.replace(re, 'viewMatrix*alzaP(modelMatrix*vec4($1,1.))').replace(/void main\(\)\s*\{/, 'void main(){ vPi=alzaP(modelMatrix*vec4(position,1.)).xyz;'); sh.fragmentShader = 'varying vec3 vPi;\n' + sh.fragmentShader.replace(/void main\(\)\s*\{/, 'void main(){ if(abs(normalize(cross(dFdx(vPi),dFdy(vPi))).y)<.7) discard;'); }
  let v = sh.vertexShader.replace(/modelViewMatrix\s*\*\s*vec4\(\s*([a-z]+)\s*,\s*1\.\s*\)/g, 'viewMatrix*alza(modelMatrix*vec4($1,1.))'); if (!/alza[FP]?\(|altura\(/.test(v)) return; sh.vertexShader = GLA + v; sh.uniforms.uAlt = ALT; }
THREE.Material.prototype.onBeforeCompile = function (sh) { conAlt(sh); }; THREE.ShaderMaterial.prototype.onBeforeCompile = function (sh) { conAltS(sh, this); };
{ const P = THREE.Vector3.prototype, p0 = P.project; P.project = function (c) { this.y += alt(this.x, this.z); return p0.call(this, c); }; }
{ const P = THREE.Frustum.prototype, i0 = P.intersectsSphere, q = new THREE.Sphere(); P.intersectsSphere = function (o) { const C = o.center, r = o.radius; if (C.z < 131) { if (!enCiudad(C.x, C.z)) return i0.call(this, o); const h = ciudad(C.x, C.z), u = r * .7; let a = h, b = h; for (const [i, j] of [[r, 0], [-r, 0], [0, r], [0, -r], [u, u], [-u, u], [u, -u], [-u, -u]]) { const v = alt(C.x + i, C.z + j); if (v < a) a = v; if (v > b) b = v; } if (b === 0 && a === 0) return i0.call(this, o); q.copy(o); q.center.y += (a + b) / 2; q.radius += (b - a) / 2 + .2; return i0.call(this, q); } const h = alt(C.x, C.z); if (!h) return i0.call(this, o); q.copy(o); q.center.y += h; q.radius = q.radius * 1.35 + 2; return i0.call(this, q); }; }
