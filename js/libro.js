// El libro de Gareth: bestiario en 3D, objetos con historia y logros. Vive aparte de las partidas: no se borra al empezar otra
import { THREE, G, V, clamp, rand } from './core.js';
import { Rig } from './rig.js'; import { Dragon } from './dragon.js';
import { ARMOR } from './player.js';
import { sfx } from './audio.js'; import * as UI from './ui.js'; import { marco } from './menu.js';
import { inter } from './story.js'; import { scene } from './world.js';
import { RAS, GRUPO, initRastros, tickRastros, cuantos, completa, disponible, total } from './rastros.js';
import { acto, anota } from './dif.js';
const KL = 'blackhaven-libro', $ = (s, r = document) => r.querySelector(s);
const L = { b: {}, r: {}, l: {}, h: {}, n: {} }; try { const q = JSON.parse(localStorage.getItem(KL)); if (q) for (const k in L) Object.assign(L[k], q[k]); } catch { }
let sucio = 0; const guarda = () => { sucio = 0; try { localStorage.setItem(KL, JSON.stringify(L)); } catch { } };
let src = null; const h = k => src ? src.h.has(k) : !!L.h[k]; // src: cuando se mira una sola partida

// ---------- Bestiario ----------
// k: clases que cuentan · l: aspecto · m: de dónde sale su magia · u: misiones que también lo revelan · al: alto para el encuadre
const NAT = 'Natural', SAN = 'De sangre', LUN = 'De la luna', LIC = 'De lich', PRI = 'Primigenia', CER = 'Prestada por el Cerrojo', NO = 'No tiene';
export const BEST = [
  ['Blackhaven', [
    { k: ['ghoul'], l: 'ghoul', n: 'Gul', m: NO, u: ['noche', 'turno'], t: 'Come lo que encuentra y duerme donde no da el sol. Baja por las murallas de cabeza y sin hacer ruido. El ruido lo hace cuando llega.', c: 'Pega rápido y viene con amigos. Bloquea la primera, contesta y no te dejes rodear.' },
    { k: ['grate'], l: 'ghoulG', s: 1.06, n: 'Gul con rejilla', m: NO, u: ['ronda'], t: 'Se llevó puesta la tapa de la alcantarilla. No es una armadura. Es que no supo quitársela.', c: 'Los golpes normales le rebotan. Con uno cargado se la quitas tú.' },
    { k: ['skeleton'], l: 'skeleton', al: 2.4, st: 'fight', n: 'Esqueleto', m: LIC, u: ['lich'], t: 'Alguien lo llamó por el nombre equivocado y se levantó igual. No tiene rencor. Tampoco tiene otra cosa.', c: 'Si se vuelve a armar, busca al que lo está llamando.' },
    { k: ['bandit', 'archer', 'brute'], l: 'bandit', al: 2.3, st: 'fight', n: 'Bandido', m: NO, u: ['camaradas'], t: 'Gente de Rasco Muelas. Pelean por plata, y casi nunca por mucha. El reglamento de la Orden dice que no son asunto tuyo.', c: 'El ballestero marca la línea antes de disparar. Al de la puerta se le abre con un golpe cargado.' },
    { k: ['chief'], l: 'chief', st: 'fight', s: 1.18, n: 'Rasco Muelas', m: NO, u: ['camaradas'], t: 'Mandaba en el Barrio Bajo porque nadie le había dicho que no. Tobin le dijo que no. Después te llamó.', c: 'Cuando levanta el arma con las dos manos, quítate. Ese golpe no se bloquea.' },
    { l: 'wolf', st: 'beast', s: 1.42, al: 2.7, n: 'El Desollado', m: LUN, u: ['lobo'], t: () => h('hueco') ? 'Se llamaba Runo y horneaba pan con forma de luna. El collar le borró el nombre. La noche hizo lo demás.' : 'El lobo de las curtiembres. Le falta media piel y lleva un collar que no parece suyo. Alguien le cosió una luna en el forro.', c: 'Embiste derecho y no sabe frenar. Déjalo que se estrelle.' },
    { l: 'vampire', al: 2.95, st: 'fight', s: 1.12, n: 'Condesa Ilvane', m: SAN, u: ['vampiro'], t: 'Emisaria de la Corte Carmesí. Tapó los vitrales de la capilla porque la luz de la primera Orden le hace daño. Entró con llave.', c: 'Deja que entre la luz, o bloquea perfecto. Las dos cosas la queman.' },
    { l: 'lich', st: 'float', n: 'Morvath', m: LIC, u: ['lich'], al: 3.3, t: 'Un lich guarda el alma por fuera para que no se la quiten. Morvath cuidaba más ese frasco que su propia puerta. Alarion dice que prefiere no saber de dónde sale esa magia.', c: 'Mientras tenga con qué protegerse, no pierdas golpes. Rompe primero lo que lo sostiene.' },
    { k: ['golem'], l: 'golem', st: 'fight', s: 1.15, al: 2.6, n: 'Gólem de tierra', m: NAT, u: ['acto1'], t: 'Alarion lo levanta con lo que haya en el piso. Si la calle está sucia, sale sucio.', c: 'Es lento y pega duro. Un golpe tuyo, un paso atrás.' },
    { l: 'alarion', al: 2.5, st: 'mage', s: 1.08, n: 'Alarion, Arcano de la Tierra', m: NAT, u: ['acto1'], t: 'Uno de los cinco. Quería la ciudad para él y también quería que comiera bien. Las dos cosas son verdad. Sin su puesto en el Cerrojo le queda lo que traía en los bolsillos.', c: 'Salta las ondas y no te quedes quieto: el piso está de su lado.' }]],
  ['Las afueras', [
    { k: ['brote'], l: 'brote', al: 2.2, s: .92, n: 'Brote hambriento', m: NAT, u: ['cosecha'], t: 'La tierra de por aquí lleva ciento veinte años sin magia. Cuando oyó tu martillo se despertó, y se despertó con hambre.', c: 'Solo no es gran cosa. Nunca viene solo.' },
    { l: 'astado', s: 1.75, al: 5.4, n: 'El Astado', m: NAT, u: ['astado'], t: 'Dueño viejo del bosque. El abuelo de Berro le dejaba leche. Después a la gente se le olvidó, y a él no.', c: 'Tiene corteza donde otros tienen piel. Rómpesela y saca a los tuyos de las ramas.' },
    { l: 'cantera', st: 'fight', s: 1.6, al: 4.2, n: 'El Quebrantarocas', m: NAT, u: ['roca'], t: 'De esta cantera salió la muralla de Blackhaven. Un día lo que quedaba se paró y se puso a buscar el resto.', c: 'Golpes cargados. Los otros solo le dan risa.' },
    { l: 'novia', st: 'float', s: 1.2, al: 3.2, n: 'La Novia de la ciénaga', m: NAT, u: ['novia'], t: 'Se llamaba Aurelia y curaba con las manos. Una carta con cinco sellos le prohibió seguir. La ciénaga le guardó la voz.', c: 'Muévete entre nota y nota, y no la dejes terminar la canción.' },
    { k: ['vacia'], l: 'vacia', al: 3.05, st: 'spear', s: 1.06, n: 'Armadura vacía', m: CER, u: ['hueco'], t: 'Un casco, un peto y nadie. El Cónclave las puso a cuidar las calles cuando cerró la Orden. No se cansan ni preguntan.', c: 'De pie casi no le entra nada. Atúrdela y se desarma.' },
    { k: ['pregonero'], l: 'pregon', st: 'spear', s: 1.5, al: 4.6, n: 'El Pregonero', m: CER, u: ['hueco'], t: 'Anuncia el toque de queda. No tiene boca: la voz se la pone alguien desde el palacio.', c: 'Salta sus ondas y sal de los círculos rojos.' }]],
  ['La Corte Carmesí', [
    { k: ['thrall'], l: 'thrall', st: 'fight', n: 'Siervo de la Corte', m: SAN, u: ['vampiro'], t: 'Alguien que aceptó una invitación. Todavía se acuerda de su casa, pero ya no de por qué se fue.', c: 'Es rápido y ataca de lado. Espéralo con el escudo.' },
    { k: ['novato'], l: 'novato', st: 'fight', n: 'Novato de la Corte', m: SAN, u: ['novatos'], t: 'Colmillos nuevos y espada prestada. Ser Lisandro les enseña a pararse derechos antes que a pelear.', c: 'Pelean en fila. Si rompes la fila, no saben qué sigue.' },
    { k: ['caido'], l: 'caido', st: 'hammer', n: 'Martillo caído', m: SAN, u: ['alquiler', 'ronda'], t: 'Guardias del Yunque. La Reina no entierra a los suyos: los levanta. Algunos salieron de las nueve cajas de la muralla norte.', c: 'Todavía saben cubrirse. Golpe cargado, y después lo que quieras.' },
    { l: 'lisandro', st: 'fight', s: 1.2, n: 'Ser Lisandro', m: SAN, u: ['novatos'], t: 'Entrenaba a los nuevos y corregía posturas en plena pelea. Llevaba en los hombros la piel de Varg, el hermano de Fenris. Ya no la lleva.', c: 'Cada guardia pide una respuesta distinta. Por debajo de la mitad se pone a contar cortes: cúbrete hasta el último y ese esquívalo.' },
    { l: 'reina', st: 'fight', s: 1.15, al: 3.35, n: 'La Reina Carmesí', m: SAN, u: ['catacumbas'], t: 'Invita, sonríe y promete. Toda la Corte le hacía reverencia. Ella también se la hacía a alguien, pero más abajo.', c: 'Se vuelve niebla y casi no le entra nada. Un bloqueo perfecto la saca de ahí.' },
    { l: 'primero', st: 'mage', s: 1.95, al: 6.7, an: 1.9, w: 10, n: 'El Primero', m: SAN, u: ['catacumbas'], t: 'El padre de la Corte y uno de los seres antiguos. De él salía toda la magia de sangre. Antes de morir dijo que en el palacio vivía alguien más viejo que él.', c: 'Mientras tenga devotos se cura. Rómpeles el hilo: no mueren, quedan libres.' }]],
  ['La Luna Rota', [
    { l: 'fenris', st: 'beast', s: 1.6, al: 3.05, n: 'Fenris', m: LUN, u: ['clan'], t: () => h('a3palacio') ? 'Alfa de los Hijos de la Luna Rota. Decía que cuando un alfa cae, la manada no se detiene a mirar. Alguien aúlla y siguen. Así fue.' : 'Alfa de los Hijos de la Luna Rota. Su magia viene de la luna, y por eso el Cerrojo nunca le quitó nada. Peleaste con él una vez. No para matarlo.', c: 'Cuando agacha la cabeza viene derecho. Hazte a un lado.' }]],
  ['El Cónclave', [
    { k: ['automata'], l: 'automata', st: 'fight', s: 1.18, al: 2.8, n: 'Autómata', m: CER, u: ['a3fuego'], t: 'Los fabrica Ferrán y los mueve el fuego de Rufo. No comen ni duermen. Cuando se quedaron sin fuego, uno se quedó con el puño en el aire.', c: 'Pesan mucho. El golpe de dos manos avisa: sal del círculo.' },
    { l: 'arcfuego', al: 2.55, st: 'fight', s: 1.1, n: 'Rufo, el Caminante', m: NAT, u: ['a3fuego'], t: 'Arcano del Fuego. Quemó una calle sin querer y desde entonces camina. Se escapaba del palacio con una gorra para tomar sopa salada.', c: 'Mientras arde recibe la mitad. Que embista contra la cerveza.' },
    { l: 'arcagua', al: 2.95, st: 'mage', s: 1.08, n: 'Maris, la Dama', m: NAT, u: ['a3agua'], t: 'Arcana del Agua. Escribía las multas con la mejor letra de la ciudad. Creía de verdad que la ciudad dormía tranquila gracias a ellos.', c: 'Se cura con los que tiene presos. Rompe las prisiones primero.' },
    { l: 'gran2', st: 'float', s: 1.22, al: 3.4, n: 'Valdrak, el Gran Arcano', m: PRI, u: ['a3palacio'], t: 'Su puesto en el Cerrojo siempre estuvo limpio. Nunca lo usó, porque nunca lo necesitó. Los otros cuatro tardaron ciento veinte años en preguntarse por qué.', c: 'Rómpele la guardia, y cuando se agriete no te confíes. Ahí empieza.' },
    { l: 'dragon', dr: 1, s: .62, al: 5.3, an: 2.2, w: 6.4, n: 'Valdrak, el Primigenio', m: PRI, u: ['a3palacio'], t: 'Los primigenios estaban antes que la gente. Los demás se fueron y él se quedó a mirar. No se les puede matar a golpes. Hizo falta toda la magia que él mismo había encerrado.', c: 'Esquiva sus líneas, pégale cuando aterrice y aguanta. Solo no lo ibas a tumbar.' }]]
];
const PLANO = BEST.flatMap(g => g[1]), CLASE = {}; PLANO.forEach(e => { e.id = e.l; (e.k || []).forEach(k => CLASE[k] = e); });
const visto = e => !!L.b[e.id] || (e.u || []).some(h);
export const nVistos = () => PLANO.filter(visto).length;

// ---------- Logros ----------
const HF = ['acto1', 'acto2', 'martenVive', 'martenRec', 'v_ines', 'v_cris', 'v_nob', 'dario', 'evaristo', 'c_torre', 'c_huesos', 'c_terrazas', 'c_prado', 'c_quemado'];
const va = (ks) => () => [ks.filter(h).length, ks.length], cu = (k, n) => () => [Math.min(n, (src || L).n[k] || 0), n];
export const LOG = [
  ['Historia', [
    ['media', 'Media puerta', 'Sobrevive a tu primera noche en la puerta sur.', va(['turno'])],
    ['a1', 'Once martillos', 'Termina el Acto I.', va(['acto1'])],
    ['runo', 'Tenía nombre', 'Averigua quién era el lobo de las curtiembres.', va(['hueco'])],
    ['a2', 'Treinta y dos', 'Termina el Acto II.', va(['acto2'])],
    ['a3', 'Blackhaven es de todos', 'Termina el Acto III.', va(['a3palacio'])],
    ['norma', 'Ninguna criatura pasa', 'Cumple el juramento con Brann.', va(['pacto_brann']), 1],
    ['cobija', 'La cobija fea', 'Dale otra oportunidad a Marten.', va(['pacto_marten']), 1],
    ['frio', 'Sigo con frío', 'Dale a Marten algo que no vuelve.', va(['martenVive']), 1]]],
  ['Pelea', [
    ['espejo', 'Que se pegue solo', 'Haz 25 bloqueos perfectos.', cu('perfect', 25)],
    ['aire', 'Ya no estaba ahí', 'Haz 20 esquivas perfectas.', cu('perfdodge', 20)],
    ['punto', 'Punto final', 'Acaba con 40 enemigos aturdidos.', cu('finish', 40)],
    ['luna', 'Con permiso de la luna', 'Transfórmate en lobo 5 veces.', cu('lobo', 5)],
    ['sobrio', 'Sin beber', 'Vence a un jefe sin tomar pociones.', va(['sinpocion'])],
    ['turnos', 'Doble turno', 'Vence a 500 enemigos.', cu('k', 500)],
    ['y1', 'A golpes se aprende', 'Termina un acto entero en dificultad Yunque.', () => [+(h('y1') || h('y2') || h('y3')), 1]],
    ['y3', 'Del Yunque', 'Termina los tres actos en dificultad Yunque.', va(['y1', 'y2', 'y3'])]]],
  ['El mundo', [
    ['tablero', 'Se ve la madera', 'Cumple los tres contratos de caza de Evaristo.', va(['astado', 'roca', 'novia'])],
    ['darios', 'Que no se apaguen', 'Descubre quién apagaba los braseros.', va(['ronda'])],
    ['camino', 'Gente del camino', 'Ayuda a cinco desconocidos en las afueras.', va(['enc_carreta', 'enc_lobezna', 'enc_velas', 'enc_olmo', 'enc_raro'])],
    ['vecino', 'Vecino', 'Ayuda a tres vecinos durante el asalto.', va(['v_ines', 'v_cris', 'v_nob'])],
    ['cofres', 'El que busca', 'Abre los cinco cofres del valle.', va(['c_torre', 'c_huesos', 'c_terrazas', 'c_prado', 'c_quemado'])],
    ['ropa', 'Hecho en casa', 'Ponte una armadura hecha por tu papá.', va(['armadura'])],
    ['forja', 'Corazón del Yunque', 'Templa el martillo hasta el final.', va(['forja'])]]],
  ['El libro', [
    ...Object.entries(GRUPO).map(([k, g]) => ['r_' + k, { nueve: 'Nueve nombres', cinco: 'Cinco sillas', casa: 'Te queda bien', antes: 'Antes del silencio' }[k], `Encuentra todo de «${g.n}».`, () => [cuantos(k), Object.values(RAS).filter(o => o.g === k).length]]),
    ['memoria', 'Memoria', 'Encuentra los veinticinco objetos con historia.', () => [cuantos(), total]],
    ['bicho', 'Tomar nota', 'Llena la mitad del bestiario.', () => [Math.min(nVistos(), Math.ceil(PLANO.length / 2)), Math.ceil(PLANO.length / 2)]],
    ['bichos', 'Todos los que muerden', 'Llena el bestiario.', () => [nVistos(), PLANO.length]]]]
];
const LP = LOG.flatMap(g => g[1]);

// ---------- Lo que va pasando ----------
let ses = null, tk = 0, jefe = null, seco = false; const CU = new Set(['perfect', 'perfdodge', 'finish', 'lobo']);
{ const e0 = G.ev; G.ev = (n, v = 1) => { e0(n, v); if (n === 'bebe') { seco = false; return; } if (CU.has(n)) { L.n[n] = (L.n[n] || 0) + v; const N = G.S && (G.S.n ||= {}); if (N) N[n] = (N[n] || 0) + v; sucio ||= 1; } }; }
const claves = () => { const S = G.S, K = Object.keys(S.done).filter(k => S.done[k]); for (const f of HF) if (S.flags[f]) K.push(f); if (S.flags.pacto) K.push('pacto_' + S.flags.pacto); if (S.hammer >= 5) K.push('forja'); if (S.armor) K.push('armadura'); return K; };
const YU = { acto1: 1, acto2: 2, a3palacio: 3 };
export function cargaLibro() { ses = new Set(claves()); jefe = null; if (!G.S.flags.prueba) for (const k of ses) L.h[k] ||= 1; initRastros(L, inter, leer); perks(); revisa(true); guarda(); }
function perks() { const f = G.S.flags; if (completa('casa') && !f.colcasa) { f.colcasa = true; G.S.maxPot++; G.S.pot = Math.min(G.S.maxPot, G.S.pot + 1); } }
function revisa(mudo) { let n = 0; for (const [k, nm, d, f] of LP) { if (L.l[k]) continue; const [a, b] = f(); if (a >= b) { L.l[k] = Date.now(); sucio = 9; n++; if (!mudo) cola.push([nm, d]); } } if (mudo && n) cola.push([n > 1 ? `${n} logros` : '1 logro', 'De lo que ya habías hecho. Míralos en el libro, desde la pausa.']); }
const nota = (k, e) => { if (!L.b[e.id]) { L.b[e.id] = 0; if (!e.u?.some(h)) UI.toast(`Bestiario: ${e.n}`); } L.b[e.id]++; };
// lo que se logró en esta partida. Las que empezaron antes de llevar esta cuenta muestran todo lo del libro
function partida() { for (const k of claves()) if (!ses?.has(k)) { ses?.add(k); L.h[k] = 1; if (YU[k] && G.S.flags['dm' + YU[k]] === 2) L.h['y' + YU[k]] = 1; } revisa(); guarda(); const S = G.S, K = claves(); for (const k in YU) if (K.includes(k) && S.flags['dm' + YU[k]] === 2) K.push('y' + YU[k]); if (S.flags.sinp) K.push('sinpocion'); const bes = [nVistos(), PLANO.length]; src = { h: new Set(K), n: { ...S.n, k: G.stats.kills } };
  try { return { bes, obj: [cuantos(), total], log: LOG.flatMap(([g, E]) => E.map(([k, n, d, f]) => { let ok = !!L.l[k]; if (S.n0 && g !== 'El libro') { const [a, b] = f(); ok = a >= b; } return { n, d, ok }; })) }; } finally { src = null; } }
G.libro = { partida, tiene: k => !!L.r[k], da: k => new Promise(r => { L.r[k] = 1; leer(k, r); }), mata(e) { L.n.k = (L.n.k || 0) + 1; const q = CLASE[e.kind] || PLANO.find(q => !q.k && q.l === e.look && e.boss); if (q) nota(0, q); sucio ||= 1; }, tick, abre: abrir };
const cola = []; let lt = 0, lE = null;
function tick(dt, f) { if (!ses || !G.S) return; tickRastros(dt, f); if (G.S && completa('antes') && !G.cine && G.time - (G.combat ?? -9) > 3 && G.p.runes < G.p.maxR) G.p.runes = Math.min(G.p.maxR, G.p.runes + 2.2 * dt);
  tk -= dt; if (tk > 0) return; tk = .5;
  for (const k of claves()) if (!ses.has(k)) { ses.add(k); L.h[k] = 1; sucio = 9; if (YU[k] && G.S.flags['dm' + YU[k]] === 2) L.h['y' + YU[k]] = 1; }
  anota(); const b = G.boss; if (b !== jefe) { if (jefe && jefe.dead && seco && !G.p.dead) L.h.sinpocion = G.S.flags.sinp = 1; jefe = b; seco = !!b; } else if (b?.dead && seco && !G.p.dead) { L.h.sinpocion = G.S.flags.sinp = 1; seco = false; } if (G.p.dead) seco = false;
  revisa(); if (sucio && ++sucio > 6) guarda(); }
// el aviso espera a que no haya diálogo encima
setInterval(() => { if (lt > 0) { if (--lt === 0) lE?.classList.remove('on'); return; } if (!cola.length || G.cine || G.ui || !G.playing || G.p?.dead) return; if (!lE) { lE = document.createElement('div'); lE.id = 'lgr'; lE.innerHTML = '<svg viewBox="0 0 40 40"><path d="M6 11h28l-6 8h-5v5l6 7H11l6-7v-5h-5z"/></svg><div><small>Logro</small><b></b><span></span></div>'; document.body.append(lE); } const [a, d] = cola.shift(); $('b', lE).textContent = a; $('span', lE).textContent = d; lE.classList.add('on'); sfx('win', .5); lt = 9; }, 500);

// ---------- Leer un objeto ----------
const val = v => typeof v === 'function' ? v() : v, esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
function hoja(k) { const o = RAS[k]; return `<article class="hoja"><small>${GRUPO[o.g].n}</small><h3>${o.n}</h3>${o.t.map(t => `<p>${esc(t)}</p>`).join('')}<footer>${esc(val(o.p))}</footer></article>`; }
function leer(k, fin) { sucio = 9; const o = RAS[k], g = o.g, n = cuantos(g), t = Object.values(RAS).filter(q => q.g === g).length, m = UI.modal(`<div class="pan hj">${hoja(k)}<p class="ct">${n < t ? `${n} de ${t} de «${GRUPO[g].n}»` : `Completaste «${GRUPO[g].n}». ${GRUPO[g].p}`}</p><div class="row"><button class="btn" data-f>Guardar en el libro</button></div></div>`, () => { G.api.xp(60); perks(); G.p.stats(); if (n === t) { sfx('level'); UI.banner(GRUPO[g].n, GRUPO[g].p.split(': ')[1]); } fin?.(); }); $('[data-f]', m).onclick = UI.closeUI; }

// ---------- La vitrina: la criatura en 3D, con la misma cámara de dibujo del juego ----------
const LEJ = -400; // fuera del mapa: ahí el piso mide 0 y los niveles de la ciudad no mueven la vitrina
let vt = null; function vitrina() { if (vt) return vt; const sc = new THREE.Scene(); sc.position.z = LEJ; sc.fog = scene.fog; sc.background = new THREE.Color('#2b2233'); const hemi = new THREE.HemisphereLight('#c9c4e6', '#5a4250', 1.5), sol = new THREE.DirectionalLight('#ffe2b8', 3); sol.castShadow = true; sol.shadow.mapSize.set(1024, 1024); const c = sol.shadow.camera; c.left = c.bottom = -7; c.right = c.top = 7; c.near = 1; c.far = 40; sol.shadow.normalBias = .05; sol.position.set(6, 11, 9); sc.add(hemi, sol, sol.target); for (let i = 0; i < (G.movil ? 3 : 5); i++) { const l = new THREE.PointLight('#8f7cff', i ? 0 : 16, 15, 1.6); l.position.set(-4, 3.5, -3.4); sc.add(l); }
  const pi = new THREE.Mesh(new THREE.CylinderGeometry(1, 1.06, .24, 48), new THREE.MeshLambertMaterial({ color: '#5b4d52' })); pi.position.y = -.12; pi.receiveShadow = true; sc.add(pi); return vt = { sc, cam: new THREE.PerspectiveCamera(32, 1, .2, 90), pi, rig: null, a: -.4, va: 0, t: 0, e: null }; }
function muestra(e, ok) { const v = vitrina(); if (v.e === e) return; v.rig?.dispose(); v.e = e; const s = e.s || 1; v.rig = e.dr ? new Dragon(s) : new Rig(e.l, s); if (!e.dr) v.rig.lod?.(G.movil ? 1 : 0); v.sc.add(v.rig.group); if (!ok) { v.rig.mat.color?.set('#07060a'); v.rig.mat.userData.glow && (v.rig.mat.userData.glow.value = 0); if (v.rig.wm) v.rig.wm.uniforms.tin.value.set('#07060a'); } v.a = -.45; v.va = 0; v.t = rand(3, 5); const an = (e.an || 1.05) * Math.max(1, s * .8); v.pi.scale.set(an, 1, an); for (let i = 0; i < 20; i++) mueve(.05); }
const POSE = { beast: 'roar', float: 'cast', mage: 'cast', fight: 'a1', spear: 'stab', hammer: 'a3' };
function mueve(dt) { const v = vt; if (!v?.rig) return; const g0 = G.time; v.r = (v.r || 0) + dt; G.time = 1000 + v.r; v.rig.update(dt, v.e.dr ? { sp: 0, vuelo: 0, mira: Math.sin(v.r * .5) * .35 } : { sp: 0, style: v.e.st || '', rest: true }); G.time = g0; v.t -= dt; if (v.t < 0 && visto(v.e)) { v.t = rand(5, 8); if (v.e.dr) v.rig.play('aletea', 2.2); else v.rig.play(POSE[v.e.st] || 'roar', 1.3); } if (!v.dr) { v.va *= Math.exp(-3 * dt); v.a += (v.va + .22) * dt; } v.rig.group.rotation.y = v.a; }
function encuadra() { const v = vt, z = $('#lib .viz'); if (!v || !z) return; const W = innerWidth, H = innerHeight, r = z.getBoundingClientRect(), al = v.e.al || 2.1 * (v.e.s || 1), an = Math.max(al * .95, v.pi.scale.x * 2.35, v.e.w || 0), c = v.cam, f = Math.tan(c.fov * Math.PI / 360), d = Math.max(al * 1.27 * H / (r.height * 2 * f), an * 1.1 * H / (r.width * 2 * f)); c.aspect = W / H; c.setViewOffset(W, H, W / 2 - (r.left + r.width / 2), H / 2 - (r.top + r.height / 2), W, H); c.position.set(0, al * .5 - .16 + d * .13, LEJ + d); c.lookAt(0, al * .48 - .16, LEJ); c.updateProjectionMatrix(); c.updateMatrixWorld(); }
const cierra = () => { if (raf) cancelAnimationFrame(raf); raf = 0; G.vit = null; document.body.classList.remove('vz'); if (vt?.rig) { vt.rig.dispose(); vt.rig = null; vt.e = null; } }; let raf = 0;

// ---------- El libro abierto ----------
let ult = 'b', eB = null; const PES = [['b', 'Bestiario'], ['r', 'Objetos'], ['l', 'Logros']];
export function abrir(p = ult) { if (typeof p !== 'string') p = ult; ult = p; cierra(); const ya = $('#lib') && !$('#modal').hidden; const cab = `<header><nav>${PES.map(([k, n]) => `<button data-p="${k}" class="${k === p ? 'on' : ''}">${n} <i>${k === 'b' ? `${nVistos()}/${PLANO.length}` : k === 'r' ? `${cuantos()}/${total}` : `${LP.filter(l => L.l[l[0]]).length}/${LP.length}`}</i></button>`).join('')}</nav></header>`;
  const m = marco('libro', `<div id="lib" class="p-${p}">${cab}${p === 'b' ? bestia() : p === 'r' ? objetos() : logros()}</div>`, () => { cierra(); G.p.stats?.(); }, ya || undefined); G.sale = (s => () => { s?.(); cierra(); })(G.sale); m.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { sfx('ui'); abrir(b.dataset.p); }); $(`[data-p="${p}"]`, m).focus({ preventScroll: true });
  if (p === 'b') montaB(m); if (p === 'r') m.querySelectorAll('[data-r]').forEach(b => b.onclick = () => { sfx('ui'); $('.lee', m).innerHTML = hoja(b.dataset.r); m.querySelectorAll('[data-r]').forEach(q => q.classList.toggle('on', q === b)); if (innerWidth < 760) $('.lee', m).scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }); }
const bestia = () => `<div class="lis">${BEST.map(([g, E]) => `<h4>${g}</h4>${E.map(e => `<button data-b="${e.id}" class="${visto(e) ? '' : 'no'}">${visto(e) ? e.n : 'Sin encontrar'}</button>`).join('')}`).join('')}</div><div class="viz"></div><div class="inf" aria-live="polite"></div>`;
function montaB(m) { document.body.classList.add('vz'); const v = vitrina(), sel = (id, foco) => { const e = PLANO.find(q => q.id === id), ok = visto(e); eB = id; m.querySelectorAll('[data-b]').forEach(b => { const on = b.dataset.b === id; b.classList.toggle('on', on); if (on && foco) b.scrollIntoView({ block: 'nearest' }); }); $('.inf', m).innerHTML = ok ? `<h3>${e.n}</h3><p class="mg"><b>Magia</b> ${e.m}${L.b[e.id] ? `<b>Vencidos</b> ${L.b[e.id]}` : ''}</p><p>${esc(val(e.t))}</p><p class="cj">${esc(e.c)}</p>` : '<h3>Sin encontrar</h3><p>Todavía no te has cruzado con esto. O sí, y no te diste cuenta.</p>'; muestra(e, ok); encuadra(); };
  m.querySelectorAll('[data-b]').forEach(b => { b.onclick = () => { sfx('ui'); sel(b.dataset.b); }; b.onfocus = () => { if (document.activeElement === b && eB !== b.dataset.b) sel(b.dataset.b); }; }); const z = $('.viz', m); let x0 = null; z.onpointerdown = e => { x0 = e.clientX; v.dr = 1; v.va = 0; z.setPointerCapture(e.pointerId); }; z.onpointermove = e => { if (x0 == null) return; const d = (e.clientX - x0) * .011; x0 = e.clientX; v.a += d; v.va = v.va * .6 + d * 24; }; z.onpointerup = z.onpointercancel = () => { x0 = null; v.dr = 0; };
  sel(eB && PLANO.some(e => e.id === eB) ? eB : (PLANO.find(visto) || PLANO[0]).id, true); G.vit = v; let t0 = 0; const r = t => { raf = requestAnimationFrame(r); if (!$('#lib .viz')) return cierra(); mueve(clamp((t - t0) / 1000, .001, .05)); t0 = t; encuadra(); }; raf = requestAnimationFrame(r); }
const objetos = () => `<div class="obj">${Object.entries(GRUPO).map(([g, o]) => `<section><h4>${o.n}</h4><p>${o.d} ${completa(g) ? `<b>${o.p}</b>` : ''}</p>${Object.keys(RAS).filter(k => RAS[k].g === g).map(k => L.r[k] ? `<button data-r="${k}">${RAS[k].n}</button>` : `<span>${RAS[k].h}</span>`).join('')}</section>`).join('')}</div><div class="lee">${cuantos() ? '<p class="va">Toca un objeto para volver a leerlo.</p>' : '<p class="va">Busca un brillo dorado encima de un cajón. Lo que encuentres se queda aquí, aunque empieces otra partida.</p>'}</div>`;
const logros = () => `<div class="log">${LOG.map(([g, E]) => `<h4>${g}</h4>${E.map(([k, n, d, f, oc]) => { const ok = L.l[k], [a, b] = f(); return `<div class="${ok ? 'ok' : ''}"><b>${oc && !ok ? 'Logro secreto' : n}</b><span>${oc && !ok ? 'Depende de lo que decidas.' : d}</span>${!ok && b > 1 ? `<i><u style="width:${a / b * 100}%"></u></i><em>${a}/${b}</em>` : ''}</div>`; }).join('')}`).join('')}</div>`;
G.L = L;
