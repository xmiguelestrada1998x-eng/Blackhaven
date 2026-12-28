# ==================== LOS ARCANOS ==================== cuerpos completos: Alarion, Rufo, Maris, Ferrán y Valdrak
rnd = random.Random(12); sn, cs = math.sin, math.cos
def lin(a, b, n): return [float(x) for x in np.linspace(a, b, n)]
def tor(h, rol, sec, n=18, ang=55, **k): pon(h, rol, loft(sec, n), ang=ang, **k)
def zt(sec, dz=.0):
    f = fondo(sec, 0, .1, .8); return lambda x, y: f(x, y) + dz
# falda con pliegues; g: media abertura al frente (radianes), 0 = cerrada. on: ondas del ruedo
def fal(rol, L, r0, r1, n=14, amp=.05, g=0, y0=.12, asp=.84, nu=34, nv=6, p=.85, on=0, ho=0, cola=0, gr=.008, giro=0, rag=0, h='hips', ang=70):
    D = [rnd.uniform(0, 1) for _ in range(nu + 1)]
    def f(u, v, d=0):
        a = g + giro + u * (TAU - 2 * g); fr = abs(((a + pi) % TAU) - pi) / pi; r = r0 + (r1 - r0) * v ** p + d; r *= 1 + amp * v ** .7 * sn(n * a) + amp * .3 * v * sn(n * 2.3 * a + 1); y = y0 - L * v
        if on: y += on * v ** 6 * (abs(sn(ho * a / 2)) - .5)
        if rag: y += rag * v ** 5 * D[min(nu, int(round(u * nu)))]
        return (-sn(a) * r, y - (.02 * v if cola else 0), cs(a) * r * asp - cola * v ** 2 * max(0, -cs(a)) ** 2)
    pon(h, rol, cascara(f, nu, nv, gr, cerrada=not g), ang=ang); lig(h, rol, cascara(f, mn(nu), 4, gr, cerrada=not g), ang=ang); return f
def mn(nu): return nu // 2 + 1
def ribete(f, rol, r=.009, g=0, nu=34, lados=1, v0=.02, d=.004, h='hips', nv=7, pn=None, **k):
    if pn is None: ribete(f, rol, r, g, nu, lados, v0, d, h, nv, pon, **k); ribete(f, rol, r * 1.15, g, mn(nu), lados, v0, d + .003, h, 4, lig, **k); return
    ns = 4 if nv > 4 else 3
    if g:
        B = ([f(0, v, d) for v in lin(v0, 1, nv)][:-1] if lados else []) + [f(u, 1, d) for u in lin(0, 1, nu)] + ([f(1, v, d) for v in lin(1, v0, nv)][1:] if lados else []); pn(h, rol, tubo(B, r, ns, ap=(1, .8)), ang=80, **k)
    else: pn(h, rol, tubo([f(i / nu, 1, d) for i in range(nu)], r, ns, cerrado=True, ap=(1, .8)), ang=80, **k)
def franja(f, rol, v0, v1, nu, g=0, d=.007, h='hips', gr=.004, **k): pon(h, rol, cascara(lambda u, v: f(u, v0 + (v1 - v0) * v, d), nu, 2, gr, cerrada=not g), ang=80, **k); lig(h, rol, cascara(lambda u, v: f(u, v0 + (v1 - v0) * v, d + .003), mn(nu), 2, gr, cerrada=not g), ang=80, **k)
def mano(k, q, rol, puno=0, h=None):
    h = 'hand' + k; pon(h, rol, loft([(.05, .066, .076, .9, 0, 0), (0, .078, .1, .8, 0, 0), (-.045, .07, .108, .75, q * .006, 0)], 8), ang=75)
    for i, z in enumerate((-.04, -.013, .014, .04)):
        if puno: P = [(q * .047 * cs(a), -.05 - .047 * sn(a), z * 1.2) for a in lin(-.4, 3.8, 6)]; pon(h, rol, tubo(P, [.016, .019, .019, .018, .017, .01], 5), ang=80)
        else: l = (.075, .092, .096, .08)[i]; pon(h, rol, tubo([(q * .008, -.035, z), (q * .012, -.035 - l * .5, z * 1.08), (-q * .002, -.035 - l * .85, z * 1.1), (-q * .016, -.035 - l * 1.05, z * 1.08)], [.015, .0165, .015, .008], 5), ang=80)
    pon(h, rol, tubo(bezier([(-q * .02, .005, .04), (-q * .045, -.015, .062), (-q * .045, -.05, .064), (-q * .025, -.085, .055)], 4), [.018, .021, .018, .01], 5), ang=80)
def brazo(k, q, rol, w=1, codo=1): pon('arm' + k, rol, loft([(.08, .09 * w, .1 * w, .9, 0, 0), (.03, .158 * w, .172 * w, .88, 0, 0), (-.08, .168 * w, .18 * w, .88, 0, 0), (-.2, .15 * w, .16 * w, .88, 0, 0), (-.33, .125 * w, .132 * w, .88, 0, 0)], 11), ang=70)
# manga acampanada: r1 boca, cae: cuánto cuelga atrás
def manga(k, q, rol, forro, tr, r1=.15, L=.29, cae=.12, y0=.03, n=7, amp=.05, nu=18):
    def f(u, v, d=0): a = u * TAU; r = (.064 + (r1 - .064) * v ** 1.5 + d) * (1 + amp * v * sn(n * a)); return (-sn(a) * r * .92, y0 - (L + y0) * v - cae * v ** 2 * max(0, -cs(a)), cs(a) * r - .25 * cae * v ** 2 * max(0, -cs(a)))
    h = 'fore' + k; pon(h, rol, cascara(f, nu, 5, .006, cerrada=True), ang=75); lig(h, rol, cascara(f, 10, 4, .006, cerrada=True), ang=75); fi = lambda u, v: f(1 - u, .35 + .64 * v, -.012); pon(h, forro, cascara(fi, nu, 3, .003, cerrada=True), ang=80); lig(h, forro, cascara(fi, 10, 3, .003, cerrada=True), ang=80)
    if tr: pon(h, tr, tubo([f(i / nu, 1, .004) for i in range(nu)], .0085, 4, cerrado=True), ang=80); lig(h, tr, tubo([f(i / 10, 1, .004) for i in range(10)], .01, 3, cerrado=True), ang=80); pon(h, tr, tubo([f(i / nu, .82, .007) for i in range(nu)], .004, 4, cerrado=True), ang=80)
    return f
def bota(k, q, rol, alto, y0, suela='suela', W=1):
    s = 'sh' + k; pon(s, rol, loft([(alto, .125 * W, .14 * W, .85, 0, 0), (y0 + .1, .122 * W, .145 * W, .82, 0, .002), (y0 + .02, .135 * W, .18 * W, .75, 0, .015)], 9), ang=70); pie(s, q, rol, y0, W)
def pie(s, q, rol, y0, W=1, L=.27):
    V, n, m = [], 8, 5
    for j in range(m):
        t = [0, .3, .62, .88, 1][j]; w = (.115 + .035 * sn(t * pi * .75) - .05 * smooth(.75, 1, t)) * W; hh = .1 - .058 * smooth(.1, 1, t)
        for i in range(n): a = i / n * TAU + pi / 2; y = sn(a); V.append([cs(a) * w / 2, y0 + .012 + (hh * abs(y) ** .8 if y > 0 else -.01 * abs(y)), -.06 + t * L])
    pon(s, rol, (V, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)] + [list(range(n))[::-1], [(m - 1) * n + i for i in range(n)]]), ang=70)
def tira(h, rol, P, w, g=.01, nor=(0, 0, 1), **k):
    # cinta plana que sigue una línea
    P = np.array(P, float); w = [w] * len(P) if np.isscalar(w) else w; V, F = [], []; N = np.array(nor, float)
    for i in range(len(P)):
        t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t); s = np.cross(t, N); s /= np.linalg.norm(s); m = np.cross(s, t)
        for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1)): V.append(P[i] + s * a * w[i] / 2 + m * (b * g))
    for i in range(len(P) - 1):
        for j in range(4): a, b = i * 4 + j, i * 4 + (j + 1) % 4; F.append([a, b, b + 4, a + 4])
    F += [[3, 2, 1, 0], [(len(P) - 1) * 4 + j for j in range(4)]]; pon(h, rol, (V, F), ang=k.pop('ang', 45), **k)
def caj(h, rol, c, t, r=(0, 0, 0), b=.004, **k): V, F = caja(*t); pon(h, rol, (rot(V, *r) + np.array(c, float), F), bisel=b, **k)
GL = [[((0, .5), (0, -.5)), ((-.3, .2), (0, .5)), ((.3, .2), (0, .5)), ((-.35, -.5), (.35, -.5))], [((-.35, .4), (.35, .4)), ((0, .4), (0, -.4)), ((-.35, -.4), (.35, -.4))], [((-.3, 0), (0, .45)), ((0, .45), (.3, 0)), ((.3, 0), (0, -.45)), ((0, -.45), (-.3, 0))], [((-.3, .45), (.3, .1)), ((.3, .1), (-.3, -.15)), ((-.3, -.15), (.3, -.45))]]
def glifo(h, rol, c, s, k, z=lambda x, y: 0, g=.012, luz=.9, w=.13):
    for a, b in GL[k % 4]: P = [np.array([c[0] + (a[0] + (b[0] - a[0]) * t) * s, c[1] + (a[1] + (b[1] - a[1]) * t) * s, 0]) for t in (-.06, 1.06)]; P = [p + np.array([0, 0, c[2] + z(p[0], p[1])]) for p in P]; tira(h, rol, P, w * s, g, luz=luz)

# ==================== ALARION, el arcano de la tierra ====================
grupo('al.ropa')
SA = [(-.2, .335, .255), (-.06, .345, .265), (.1, .385, .29), (.27, .425, .29), (.39, .37, .25), (.47, .21, .17)]; ZA = zt([(a, b, c) for a, b, c in SA])
tor('chest', 'tun', [(a, b, c, .85, 0, 0) for a, b, c in SA]); pon('chest', 'skin', torno([(.4, .068), (.63, .062)], 9)); f = fal('tun', 1.1, .17, .31, 13, .055, nu=34, nv=5); franja(f, 'tr', .925, .965, 34); franja(f, 'tr', .978, .995, 34)
for q in (-1, 1): tira('chest', 'tr', [(q * x, y, ZA(x, y) + .002) for x, y in ((.02, .1), (.045, .3), (.085, .42))], .013, .008)
# abrigo verde abierto, con hojas bordadas
f = fal('cap', .98, .2, .375, 11, .06, g=.62, y0=.14, nu=30, nv=6, on=.05, ho=9); ribete(f, 'tr', .01, .62, 30)
for s in (0, 1):
    for i in range(7):
        v = .2 + i * .115; u = .035 if not s else .965; c = np.array(f(u, v, .008)); w = np.array(f(u + (.03 if not s else -.03), v - .035, .008)); tira('hips', 'tr', [c, (c + w) / 2 + [0, .004, 0], w], [.006, .024, .004], .006, nor=(c[0], 0, c[2]))
def ab(u, v): g = .5 - .18 * v; a = g + u * (TAU - 2 * g); y = -.17 + .62 * v; w = np.interp(y, [s[0] for s in SA], [s[1] for s in SA]) / 2 + .02; d = np.interp(y, [s[0] for s in SA], [s[2] for s in SA]) / 2 + .02; return (-sg(sn(a)) * abs(sn(a)) ** .85 * w, y, sg(cs(a)) * abs(cs(a)) ** .85 * d)
pon('chest', 'cap', cascara(lambda u, v: ab(1 - u, v), 24, 7, .012), ang=65)
for u in (0, 1): pon('chest', 'tr', tubo([np.array(ab(u, v)) + [0, 0, .006] for v in lin(0, 1, 8)], .011, 4), ang=80)
pon('chest', 'cap', cascara(lambda u, v: (-sn(.75 + (1 - u) * (TAU - 1.5)) * (.105 + .055 * v), .43 + .13 * v * (.75 + .25 * abs(cs(u * pi))), cs(.75 + (1 - u) * (TAU - 1.5)) * (.095 + .05 * v) - .012), 14, 3, .012), ang=70)
# faja ancha con nudo y puntas
tor('hips', 'faja', [(.04, .35, .28, .85, 0, 0), (.08, .372, .3, .85, 0, 0), (.15, .372, .3, .85, 0, 0), (.2, .345, .275, .85, 0, 0)], 18); [aro('hips', 'faja2', y, .376, .304, .008, 18, .85) for y in (.095, .145)]
bola('hips', 'faja', (-.09, .11, .16), .085, .08, .06, 8, 5); [tira('hips', 'faja', [(-.09 + d, .1, .175), (-.1 + d * 1.6, -.08, .21), (-.105 + d * 2, -.3 - e, .262)], [.045, .06, .07], .012) for d, e in ((-.02, .06), (.025, 0))]; [tira('hips', 'tr', [(-.105 + d * 2 - .0, -.3 - e + .035, .27), (-.105 + d * 2, -.3 - e + .012, .276)], .074, .006) for d, e in ((-.02, .06), (.025, 0))]
# libro, bolsita y tablillas de piedra
caj('hips', 'cuero', (.235, -.08, .1), (.05, .17, .13), (0, .25, .06), .008); caj('hips', 'papel', (.232, -.08, .108), (.034, .155, .128), (0, .25, .06), .002); caj('hips', 'tr', (.262, -.08, .1), (.008, .03, .135), (0, .25, .06), .002); tira('hips', 'cuero', [(.2, .1, .1), (.235, 0, .1)], .03, .01, nor=(1, 0, .3))
for i, (x, z, l) in enumerate(((-.215, .1, .1), (-.235, .055, .16), (-.23, .005, .12))): pon('hips', 'cuero', tubo([(x * .9, .09, z), (x, .04 - l * .5, z), (x * 1.04, .03 - l, z)], .005, 4)); roca('hips', 'roca', (x * 1.05, -.005 - l, z), (.045, .085, .06), 40 + i, 9, None, 0); caj('hips', 'am', (x * 1.05 - .024, -.005 - l, z), (.006, .035, .012), (0, 0, 0), 0, luz=1.1)
pon('chest', 'cuero', tubo([(sn(a) * (.1 + .02 * cs(a)), .4 - .115 * (1 + cs(a)) + .05, ZA(sn(a) * .1, .3) * (.45 + .55 * max(0, cs(a))) + .01) for a in lin(-2.2, 2.2, 13)], .006, 4)); V, F = torno([(-.045, .004), (-.012, .034), (.012, .034), (.045, .004)], 6); pon('chest', 'am', (np.array(V) * [1, 1.15, .6] + [0, .2, ZA(0, .2) + .022], F), ang=20, luz=1.3); pon('chest', 'tr', tubo([(sn(a) * .043, .2 + cs(a) * .058, ZA(0, .2) + .014) for a in lin(0, TAU, 11)[:-1]], .008, 4, cerrado=True))
def al(k, q):
    brazo(k, q, 'tun'); manga(k, q, 'cap', 'tun', 'tr', .15, .27, .13); mano(k, q, 'skin'); aro('hand' + k, 'roca', .035, .115, .125, .016, 9); bola('hand' + k, 'am', (q * .058, .035, 0), .014, .026, .026, 6, 4, luz=1); bota(k, q, 'boot', -.2, -.55)
par(al)
for k, q, g in (('R', -1, 'al.q1'), ('L', 1, 'al.q2')):
    grupo(g); h = 'arm' + k; roca(h, 'roca', (q * .035, .065, 0), (.25, .15, .27), 51 + q, 14); roca(h, 'roca2', (q * .095, .13, -.03), (.15, .13, .17), 57 + q, 12); roca(h, 'roca', (q * .1, .0, .075), (.12, .1, .12), 61 + q, 11); roca(h, 'roca2', (q * .02, .14, .07), (.09, .08, .1), 63 + q, 10)
    bola(h, 'musgo', (q * .0, .135, -.05), .15, .035, .13, 8, 4); bola(h, 'musgo', (q * .1, .19, -.04), .09, .03, .1, 8, 4); cristal(h, 'am', (q * .055, .15, .03), .1, .022, .35, -q * .35, 1.3); cristal(h, 'am', (q * .085, .14, .055), .065, .016, .7, -q * .7, 1.3); glifo(h, 'am', (q * .04, .07, .138), .075, 2 if q > 0 else 0, g=.01, luz=1.4)

# ==================== RUFO, el caminante ====================
grupo('ru.ropa')
SR = [(-.2, .3, .225), (-.07, .3, .22), (.08, .335, .245), (.24, .4, .27), (.36, .38, .24), (.46, .2, .16)]; ZR = zt(SR)
tor('chest', 'skin', [(a, b, c, .85, 0, 0) for a, b, c in SR]); pon('chest', 'skin', torno([(.4, .07), (.63, .064)], 9))
for q in (-1, 1): bola('chest', 'skin', (q * .085, .265, ZR(.085, .265) - .02), .15, .115, .06, 9, 5)
for i in range(2): [bola('chest', 'skin', (q * .038, .1 - i * .085, ZR(.038, .1 - i * .085) - .012), .066, .07, .034, 7, 4) for q in (-1, 1)]
def ch(u, v): g = .82 - .3 * v; a = g + u * (TAU - 2 * g); y = -.17 + .63 * v; Y = [s[0] for s in SR]; w = np.interp(y, Y, [s[1] for s in SR]) / 2 + .028; d = np.interp(y, Y, [s[2] for s in SR]) / 2 + .028; return (-sg(sn(a)) * abs(sn(a)) ** .85 * w, y, sg(cs(a)) * abs(cs(a)) ** .85 * d + .006)
pon('chest', 'cap', cascara(lambda u, v: ch(1 - u, v), 24, 7, .014), ang=65)
for u in (0, 1): s = 1 if u else -1; P = [np.array(ch(u, v)) for v in lin(0, 1, 8)]; tira('chest', 'cap2', [p + [s * .012, 0, .012] for p in P], [.05, .055, .06, .07, .08, .085, .075, .05], .014, nor=(-s * .35, 0, 1), ang=60); pon('chest', 'tr', tubo([p + [-s * .012, 0, .026] for p in P], .006, 4), ang=80)
pon('chest', 'cap2', cascara(lambda u, v: (-sn(.9 + (1 - u) * (TAU - 1.8)) * (.115 + .07 * v), .42 + .11 * v, cs(.9 + (1 - u) * (TAU - 1.8)) * (.1 + .065 * v) - .02), 14, 3, .016), ang=70)
f = fal('cap', .82, .205, .36, 10, g=.75, y0=.13, nu=33, nv=6, rag=.17, amp=.08); G_ = lambda u, v, d=0: f(u, v, d)
franja(f, 'quem', .82, .995, 33, 1, .004); franja(f, 'bra', .965, 1.004, 33, 1, .011, luz=2)
for i in range(13): u = (i * .377 + .05) % 1; v = .55 + (i * .29) % .3; c = np.array(f(u, v, .012)); bola('hips', 'bra', c, .018, .018, .012, 5, 3, luz=2)
# faja roja con punta larga, calabaza y alforja
tor('hips', 'faja', [(.03, .315, .25, .85, 0, 0), (.07, .345, .275, .85, 0, 0), (.14, .345, .275, .85, 0, 0), (.19, .315, .25, .85, 0, 0)], 16); [aro('hips', 'faja2', y, .35, .28, .007, 16, .85) for y in (.08, .125)]; bola('hips', 'faja', (-.1, .1, .14), .08, .075, .06, 8, 5); tira('hips', 'faja', [(-.1, .09, .155), (-.125, -.12, .2), (-.12, -.36, .235), (-.14, -.55, .24)], [.05, .075, .085, .06], .012); tira('hips', 'faja', [(-.085, .09, .15), (-.075, -.06, .19), (-.09, -.23, .215)], [.04, .06, .05], .012); tira('hips', 'tr', [(-.121, -.44, .25), (-.128, -.47, .25)], .078, .005)
pon('hips', 'cala', torno([(-.24, .003), (-.225, .05), (-.17, .066), (-.12, .045), (-.095, .03), (-.06, .036), (-.03, .022), (.0, .014)], 9)); PIEZAS[-1]['me'].transform(Matrix.Translation((.215, .03, .06))); pon('hips', 'cuero', tubo([(.2 + sn(a) * .036, -.065, .06 + cs(a) * .036) for a in lin(0, TAU, 9)[:-1]], .007, 4, cerrado=True)); pon('hips', 'cuero', tubo([(.17, .1, .07), (.21, .06, .065), (.215, .03, .06)], .006, 4))
tira('chest', 'cuero', [(.2, -.1, .11), (.13, .06, ZR(.13, .06) + .04), (0, .24, ZR(0, .24) + .025), (-.12, .41, .11), (-.15, .47, 0)], .042, .012, ang=60); tira('chest', 'cuero', [(-.15, .47, 0), (-.1, .38, -.155), (.06, .16, -.175), (.2, -.08, -.12)], .042, .012, nor=(0, 0, -1), ang=60); caj('chest', 'tr', (-.03, .28, ZR(0, .28) + .04), (.055, .055, .012), (0, 0, .7), .004)
caj('chest', 'alf', (.14, -.02, -.2), (.2, .19, .09), (.08, -.35, .1), .03); caj('chest', 'cuero', (.14, .045, -.215), (.21, .08, .1), (.08, -.35, .1), .02); caj('chest', 'tr', (.135, -.01, -.265), (.03, .03, .012), (.08, -.35, .1), .003); pon('chest', 'manta', torno([(-.17, .002), (-.168, .05), (-.06, .056), (.06, .056), (.168, .05), (.17, .002)], 9, 'x')); PIEZAS[-1]['me'].transform(Matrix.Translation((.06, .13, -.215)) @ Matrix.Rotation(.35, 4, 'Z')); [pon('chest', 'cuero', tubo([(.06 + d * .94, .13 + d * .34 + sn(a) * .06, -.215 + cs(a) * .06) for a in lin(0, TAU, 10)[:-1]], .008, 4, cerrado=True)) for d in (-.09, .09)]
for i in range(11): a = -1.2 + i * .24; bola('chest', 'cue1' if i % 3 else 'tr', (sn(a) * .125, .335 - cs(a) * .12, ZR(sn(a) * .12, .3) + .016), .03, .03, .028, 6, 4)
V, F = torno([(-.05, .003), (0, .026), (.03, .002)], 5); pon('chest', 'bra', (np.array(V) + [0, .17, ZR(0, .17) + .026], F), ang=20, luz=1.6)
def ru(k, q):
    brazo(k, q, 'cap', 1.02); h = 'fore' + k; pon(h, 'cap2', loft([(.05, .13, .14, .88, 0, 0), (.03, .172, .182, .88, 0, 0), (-.05, .176, .186, .88, 0, 0), (-.075, .15, .16, .88, 0, 0)], 11), ang=60); pon(h, 'skin', loft([(-.03, .125, .135, .9, 0, 0), (-.15, .115, .122, .9, 0, 0), (-.29, .078, .086, .9, 0, 0)], 10), ang=75)
    for i in range(5): pon(h, 'venda', tubo([(sn(a) * (.055 - i * .0028), -.135 - i * .031 + .009 * sn(a + i), cs(a) * (.06 - i * .0028)) for a in lin(0, TAU, 10)[:-1]], .0175, 4, cerrado=True, ap=(.45, 1)), ang=80)
    tira(h, 'venda', [(q * .05, -.25, .0), (q * .075, -.31, -.015), (q * .068, -.38, -.03)], [.022, .026, .012], .005, nor=(1, 0, 0)); mano(k, q, 'skin')
    pon('th' + k, 'pant', loft([(.09, .15, .17, .85, 0, 0), (.0, .2, .225, .85, 0, 0), (-.2, .225, .245, .85, 0, 0), (-.42, .215, .235, .85, 0, 0), (-.5, .15, .17, .9, 0, 0)], 10), ang=75); pon('sh' + k, 'pant', loft([(.06, .17, .185, .9, 0, 0), (-.05, .215, .235, .88, 0, -.005), (-.2, .2, .215, .88, 0, -.005), (-.26, .13, .14, .9, 0, 0)], 10), ang=75)
    s = 'sh' + k; pon(s, 'skin', loft([(-.22, .11, .125, .9, 0, -.006), (-.4, .08, .09, .9, 0, -.004), (-.5, .085, .11, .85, 0, .004)], 9), ang=75); [pon(s, 'venda', tubo([(sn(a) * (.054 - i * .003), -.29 - i * .034 + .008 * sn(a * 1 + i * 2), cs(a) * (.06 - i * .003) - .005) for a in lin(0, TAU, 10)[:-1]], .019, 4, cerrado=True, ap=(.45, 1)), ang=80) for i in range(4)]; pie(s, q, 'skin', -.55, .95, .21)
    for i in range(4): bola(s, 'skin', (q * (-.034 + i * .024), -.532, .162 - i * .01 - (i == 3) * .008), .032 - i * .003, .03, .05, 6, 4)
par(ru); tor('hips', 'pant', [(-.12, .28, .22, .8, 0, 0), (-.02, .34, .265, .8, 0, 0), (.13, .32, .25, .85, 0, 0)], 12)
# rastas con las puntas encendidas
grupo('ru.pelo'); pon('head', 'hr', cascara(lambda u, v: (-sn(u * TAU) * .172 * cs(v * pi / 2 * .98), .27 + .185 * sn(v * pi / 2) - .13 * (1 - v) ** 2 * max(0, -cs(u * TAU)), cs(u * TAU) * .182 * cs(v * pi / 2 * .98) - .022 + .0 * v), 18, 5, .01, cerrada=True), ang=80)
for i in range(27):
    fila = i % 3; a = 1.0 + (TAU - 2.0) * (i // 3 + .33 * fila) / 9; r = rnd.random(); c, s = cs(a), sn(a); y0 = .24 + fila * .085; R0 = .165 - fila * .035; L = .4 + r * .16 + (.06 if c < -.3 else -.06); ex = .055 + fila * .02 + .03 * r
    P = [(-s * R0, y0 + .02, c * R0 - .03), (-s * (R0 + ex), y0 + .02, c * (R0 + ex) - .03), (-s * (R0 + ex + .02), y0 - L * .35, c * (R0 + ex + .015) - .03), (-s * (R0 + ex + .02 + .02 * r), y0 - L * .72, c * (R0 + ex) - .03), (-s * (R0 + ex + .005), y0 - L, c * (R0 + ex * .6) - .03)]
    P = [np.array(p) for p in P]; pon('head', 'hr' if i % 4 else 'hr2', tubo(P, [.018, .026, .025, .022, .016], 5), ang=80); pon('head', 'pun', tubo([P[-1] + (P[-2] - P[-1]) * .12, P[-1] + [0, -.045, 0], P[-1] + [.004, -.085, 0]], [.0165, .013, .002], 5), ang=80, luz=.9)
    if i % 3 == 1: pon('head', 'tr', tubo([P[3] * .6 + P[2] * .4 + [sn(b) * .028, 0, cs(b) * .028] for b in lin(0, TAU, 7)[:-1]], .008, 4, cerrado=True))
for q, l in ((-1, .17), (1, .2), (-1, .11)): pon('head', 'hr2' if l > .15 else 'hr', tubo([(q * .02, .44, .06), (q * .07, .475, .12), (q * (.13 + l * .1), .42, .14), (q * (.16 + l * .1), .42 - l, .12)], [.02, .027, .024, .006], 5), ang=80)
pon('head', 'faja', tubo([(-sn(a) * .176, .335 + .035 * cs(a), cs(a) * .186 - .01) for a in lin(0, TAU, 19)[:-1]], .016, 4, cerrado=True, ap=(.5, 1.3)), ang=80)
grupo('ru.llama')
for x, y, z, s, gz in ((.66, 1.12, .5, 1.1, 1), (.55, 1.52, .42, .6, -1), (.74, 1.72, .48, .42, 1)):
    for dx, dz, al, an, rol, l, cur, br in ((0, 0, .42, .088, 'fu', .5, .07, 1), (-.062, .0, .25, .05, 'fu', .55, -.06, 1), (.066, .01, .2, .042, 'fu', .55, .075, 1), (0, .052, .24, .056, 'fu2', 1.15, .035, .9)):
        def f(u, v): a = u * TAU; q = abs(sn(min(1, v * .93 + .07) ** .62 * pi)) ** .9 * an * s + .001; return (x + gz * (dx * s + cur * s * sn(v * 3.6) * v) - sn(a) * q, y + (-.1 + al * v + (.02 if dx else 0)) * s, z + dz * s + cs(a) * q * .8 * br)
        pon('root', rol, cascara(f, 8, 7, .002, cerrada=True), ang=80, luz=l)

# ==================== MARIS, la dama del agua ====================
grupo('ma.ropa')
SM = [(-.22, .27, .2), (-.08, .245, .185), (.06, .275, .215), (.2, .335, .265), (.3, .35, .25), (.39, .33, .2), (.46, .17, .14)]; ZM = zt(SM)
tor('chest', 'tela', [(a, b, c, .88, 0, 0) for a, b, c in SM], 20); pon('chest', 'skin', torno([(.42, .055), (.66, .05)], 9)); pon('chest', 'tela2', cascara(lambda u, v: (-sn(u * TAU) * (.082 - .012 * v), .405 + .125 * v, cs(u * TAU) * (.082 - .014 * v)), 12, 2, .01, cerrada=True), ang=70); aro('chest', 'tr', .53, .15, .146, .008, 12)
for q in (-1, 1):
    tira('chest', 'tr', [(q * x, y, ZM(x, y) + .002) for x, y in ((.012, -.2), (.03, -.05), (.055, .1), (.1, .24), (.13, .36))], .012, .008); tira('chest', 'tela2', [(q * x, y, ZM(x, y)) for x, y in ((.02, -.18), (.055, 0), (.09, .15), (.125, .28))], [.02, .035, .05, .03], .008)
for i in range(6): bola('chest', 'perla', (0, .34 - i * .092, ZM(0, .34 - i * .092) + .006), .024, .024, .018, 7, 4, luz=.8)
# cuello en abanico, como una ola que rompe
def cu(u, v): a = (u - .5) * 4.1; k = cs(a * .55) ** .6 if abs(a) < 2.4 else 0; w = .012 * abs(sn(u * pi * 9)); H = (.27 * max(.2, cs(a * .5)) + w) * v; return (-sn(a) * (.1 + .13 * v ** 1.2), .4 + H, -cs(a) * (.085 + .115 * v ** 1.3) - .0)
pon('chest', 'tela', cascara(lambda u, v: cu(u, v), 28, 4, .008), ang=75); pon('chest', 'agua', cascara(lambda u, v: np.array(cu(1 - u, .08 + .86 * v)) * [.97, 1, .97] + [0, .004, .004], 28, 3, .003), ang=75); pon('chest', 'tr', tubo([cu(u, 1.01) for u in lin(0, 1, 28)], .008, 4), ang=80)
for i in range(7): u = .14 + i * .12; pon('chest', 'tr', tubo([np.array(cu(u, v)) * [.96, 1, .96] + [0, 0, .008] for v in (.05, .5, .97)], .0045, 4)); bola('chest', 'perla', np.array(cu(u, 1.03)), .02, .02, .02, 6, 4, luz=1)
# falda: panel de agua al frente y tres olas de tela encima
f = fal('agua', 1.18, .14, .345, 9, .06, y0=.1, nu=30, nv=5, cola=.05); franja(f, 'tr', .965, .985, 30)
for i in range(5):
    y = -.24 - i * .165; v = (.1 - y) / 1.18; z = f(0, v)[2] + .012; w = .05 + i * .014; tira('hips', 'gota', [(-w, y, z - .006), (-w * .5, y + .025, z + .002), (0, y, z + .004), (w * .5, y - .02, z + .006), (w, y + .004, z)], [.004, .013, .016, .013, .004], .006, luz=.5)
for L, r0, r1, g, y0 in ((1.14, .15, .39, .5, .1), (.8, .165, .345, .62, .115), (.45, .175, .285, .78, .125)):
    n = 34; f = fal('tela' if L != .8 else 'tela2', L, r0, r1, 8, .05, g=g, y0=y0, nu=n, nv=5, on=.075, ho=13, cola=.16 * L); ribete(f, 'tr', .0085, g, n, nv=5)
tor('hips', 'tr', [(.07, .262, .2, .88, 0, 0), (.09, .278, .214, .88, 0, 0), (.13, .278, .214, .88, 0, 0), (.15, .262, .2, .88, 0, 0)], 18); V, F = torno([(-.045, .003), (0, .036), (.045, .003)], 6); pon('hips', 'gota', (np.array(V) * [1, 1, .5] + [0, .11, .112], F), ang=20, luz=1.1); pon('hips', 'tr', tubo([(sn(a) * .044, .11 + cs(a) * .056, .108) for a in lin(0, TAU, 11)[:-1]], .009, 4, cerrado=True))
for q in (-1, 1): tira('hips', 'agua', [(q * .06, .12, -.115), (q * .12, -.1, -.24), (q * .13, -.45, -.36), (q * .19, -.85, -.47)], [.05, .09, .11, .07], .008, nor=(0, .3, -1), ang=70); bola('hips', 'agua', (q * .075, .13, -.13), .14, .1, .07, 8, 5)
def ma(k, q):
    h = 'arm' + k; pon(h, 'tela', loft([(-.12, .125, .13, .9, 0, 0), (-.33, .098, .104, .9, 0, 0)], 10), ang=75)
    def pf(u, v): a = u * TAU; r = .062 + .055 * sn(v * pi) ** .6; r *= 1 + .05 * cs(9 * a); return (-sn(a) * r + q * .012 * sn(v * pi), .085 - .24 * v, cs(a) * r * 1.06)
    pon(h, 'tela2', cascara(pf, 27, 6, .006, cerrada=True), ang=60); aro(h, 'tr', -.152, .14, .148, .009, 12); manga(k, q, 'tela', 'agua', 'tr', .125, .27, .2, .03, 6, .07, 18); aro('fore' + k, 'tr', -.03, .15, .156, .008, 12); mano(k, q, 'guante', puno=k == 'R'); aro('hand' + k, 'tr', .03, .088, .098, .007, 9); bota(k, q, 'tela2', -.3, -.61, W=.85)
par(ma)
grupo('ma.pelo')
pon('head', 'hr', cascara(lambda u, v: (-sn(u * TAU) * (.17 + .006 * cs(18 * u * TAU)) * cs(v * pi / 2 * .98), .25 + .19 * sn(v * pi / 2) + .06 * (1 - v) ** 2 * cs(u * TAU) - (.1 * (1 - v) ** 2 if cs(u * TAU) < .2 else 0), cs(u * TAU) * .18 * cs(v * pi / 2 * .98) - .016), 36, 6, .012, cerrada=True), ang=60)
for w, y, z in ((.24, .455, -.1), (.17, .56, -.11), (.1, .635, -.115)): pon('head', 'hr', (np.array(cascara(lambda u, v: (-sn(u * TAU + v * 1.3) * (w / 2 * sn((.08 + .84 * v) * pi) ** .7 * (1 + .06 * cs(7 * u * TAU))), y - w * .34 + w * .68 * v, cs(u * TAU + v * 1.3) * w / 2 * sn((.08 + .84 * v) * pi) ** .7 * (1 + .06 * cs(7 * u * TAU)) + z), 21, 5, .004, cerrada=True)[0]), cascara(lambda u, v: (u, v, 0), 21, 5, .004, cerrada=True)[1]), ang=60); aro('head', 'tr', y - w * .32, w * .72, w * .72, .008, 12, cz=z)
for q in (-1, 1):
    pon('head', 'hr', tubo(bezier([(q * .09, .41, .11), (q * .185, .36, .1), (q * .185, .2, .1), (q * .155, .06, .085)], 7), [.03, .038, .034, .029, .024, .018, .003], 6, ap=(.7, 1.2)), ang=70); pon('head', 'hr', tubo(bezier([(q * .1, .2, -.13), (q * .16, .05, -.17), (q * .1, -.15, -.2), (q * .14, -.38, -.21)], 7), [.045, .05, .045, .04, .034, .024, .003], 6), ang=70)
    for a, l in ((.5, .2), (.95, .17)): P0 = np.array([q * sn(a) * .09, .5 + cs(a) * .05, -.11]); P1 = P0 + np.array([q * sn(a) * l, cs(a) * l, -.02]); pon('head', 'tr', tubo([P0, P1], [.007, .005], 4)); V, F = torno([(-.045, .003), (.0, .021), (.04, .002)], 6); pon('head', 'gota', (np.array(V) + P1 + [0, .0, 0], F), ang=20, luz=1.2); pon('head', 'gota', (np.array(V) * .6 + P1 + [q * .012, -.06, 0], F), ang=20, luz=1.2); pon('head', 'tr', tubo([P1, P1 + [q * .012, -.045, 0]], .003, 4))
    V, F = torno([(-.05, .003), (-.01, .014), (.03, .002)], 6); pon('head', 'gota', (np.array(V) + [q * .16, .08, .005], F), ang=20, luz=1)
pon('head', 'tr', tubo([(sn(a) * .172, .39 - .035 * cs(a * 2.2), cs(a) * .175 - .005) for a in lin(-1.25, 1.25, 11)], .007, 4)); V, F = torno([(-.03, .002), (0, .018), (.03, .002)], 6); pon('head', 'gota', (np.array(V) + [0, .355, .178], F), ang=20, luz=1.2)
grupo('ma.abanico')
for i in range(11):
    a = -1.25 + i * .25; L = .37 + .02 * cs(i * 2.0); P = []
    for t in lin(0, 1, 5): r = .05 + L * t; b = a + .1 * t * t * sg(a); P.append((sn(b) * r, -.07 - cs(b) * r, .05 + .05 * t * t))
    tira('handR', 'ab' if i % 2 else 'ab2', P, [.02, .055, .082, .085, .02], .008, luz=.6 if i % 2 else .75, ang=60); pon('handR', 'tr', tubo([np.array(P[0]) + [0, 0, .008], np.array(P[2]) + [0, 0, .012]], [.006, .003], 4))
bola('handR', 'tr', (0, -.075, .055), .055, .055, .04, 8, 5)

# ==================== FERRÁN, el maestro de la fragua ====================
grupo('fe.ropa')
SF = [(-.22, .43, .33), (-.06, .45, .35), (.1, .52, .39), (.26, .6, .39), (.38, .52, .32), (.47, .26, .2)]; ZF = zt(SF)
tor('chest', 'tela', [(a, b, c, .8, 0, 0) for a, b, c in SF], 20); pon('chest', 'skin', torno([(.42, .1), (.62, .088)], 10)); aro('chest', 'tela2', .455, .3, .25, .03, 14)
f = fal('tela', 1.1, .215, .42, 9, .05, y0=.12, nu=32, nv=5); franja(f, 'bz', .93, .965, 32); franja(f, 'bz', .98, .996, 32)
# delantal de cuero en dos piezas, con costuras y remaches
def pec(u, v, d=0): w = .2 - .06 * smooth(.45, 1, v) - .03 * v; x = (u - .5) * 2 * w; y = -.2 + .56 * v; return (x, y, ZF(x, y) + .012 + d)
pon('chest', 'cue', cascara(pec, 9, 7, .016), ang=60); pon('chest', 'cue2', tubo([np.array(pec(0, v, .014)) for v in lin(0, 1, 7)] + [np.array(pec(u, 1, .014)) for u in (.5,)] + [np.array(pec(1, v, .014)) for v in lin(1, 0, 7)], .011, 4), ang=80)
for s in (0, 1): [bola('chest', 'bz', np.array(pec(.1 if not s else .9, v, .018)), .026, .026, .016, 6, 4) for v in (.05, .35, .65, .93)]; q = -1 if not s else 1; tira('chest', 'cue2', [pec(.08 if not s else .92, .96), (q * .16, .44, .13), (q * .17, .485, 0), (q * .12, .38, -.17), (-q * .05, .12, -.205), (-q * .2, -.1, -.165)], .05, .014, nor=(0, .3, 1 if 0 else .4), ang=70)
def del_(u, v, d=0): x = (u - .5) * (.4 + .12 * v); y = .1 - .82 * v - .05 * v * (1 - (2 * u - 1) ** 2); a = math.atan2(x, .4); vv = (.12 - y) / 1.1; r = (.215 + .205 * vv ** .85) * 1.06; return (x, y, math.sqrt(max(.01, 1 - (x / r) ** 2)) * r * .84 + .012 + d)
pon('hips', 'cue', cascara(del_, 11, 8, .016), ang=60); pon('hips', 'cue2', tubo([np.array(del_(0, v, .014)) for v in lin(.05, 1, 8)] + [np.array(del_(u, 1, .014)) for u in lin(.15, .85, 5)] + [np.array(del_(1, v, .014)) for v in lin(1, .05, 8)], .012, 4), ang=80)
zd = lambda x, y: del_(x / (.4 + .12 * (.1 - y) / .82) + .5, (.1 - y) / .82, .014)[2]
glifo('hips', 'hot', (0, -.3, .002), .26, 2, zd, .014, .7, .1); glifo('hips', 'hot', (0, -.3, .002), .1, 1, zd, .014, .7, .16); [glifo('hips', 'hot', (q * .15, -.6, .002), .11, 0 if q < 0 else 3, zd, .012, .6, .13) for q in (-1, 1)]; caj('hips', 'cue2', (.12, -.1, zd(.12, -.1) + .01), (.13, .12, .02), (-.1, .25, 0), .006)
tor('hips', 'cue2', [(.06, .46, .37, .8, 0, 0), (.08, .485, .39, .8, 0, 0), (.15, .485, .39, .8, 0, 0), (.17, .46, .37, .8, 0, 0)], 20); V, F = prisma([(cs(i * pi / 3) * .062, sn(i * pi / 3) * .055) for i in range(6)], .025); pon('hips', 'bz', (np.array(V) + [0, .115, .205], F), bisel=.006); bola('hips', 'hot', (0, .115, .22), .05, .045, .02, 7, 4, luz=.8)
# herramientas en el cinturón
pon('hips', 'mad', tubo([(-.24, .1, .1), (-.262, -.14, .13)], .014, 5)); caj('hips', 'met', (-.24, .12, .1), (.05, .055, .13), (0, .3, .08), .008); [pon('hips', 'met', tubo([(-.255 + d, .1, .02), (-.27 + d * 1.6, -.02, .025), (-.275 - d * .8, -.17, .03)], .009, 4)) for d in (-.012, .014)]; caj('hips', 'cue', (.25, .02, .08), (.07, .14, .13), (0, .3, .05), .018); caj('hips', 'bz', (.29, .03, .09), (.012, .03, .03), (0, .3, .05), .003)
for q in (-1, 1):
    for j in range(3):
        r = .235 + j * .018; ya = .06 - j * .115; pon('hips', 'met', cascara(lambda u, v: (q * cs((u - .5) * 1.25) * (r + .02 * v), ya - .15 * v - .02 * v * (1 - abs(2 * u - 1)), sn((u - .5) * 1.25) * (r + .02 * v) * 1.02 - .06), 7, 3, -q * .012 if 0 else .012), ang=45); pon('hips', 'bz', tubo([(q * cs((u - .5) * 1.25) * (r + .03), ya - .15 - .02 * (1 - abs(2 * u - 1)), sn((u - .5) * 1.25) * (r + .03) * 1.02 - .06) for u in lin(0, 1, 7)], .009, 4))
# manto de cuero con borde de bronce y estola de runas
def man(u, v): a = u * TAU; r = .135 + .19 * v ** .8; e = 1 + .26 * abs(sn(a)) ** 2 * v; F_ = max(0, cs(a)) ** 3; return (-sn(a) * r * 1.3 * e, .53 - .12 * v ** 1.6 - .06 * v ** 3 * abs(sn(a)) ** 3 - .1 * v * F_, cs(a) * r * (.74 - .06 * F_))
pon('chest', 'cue', cascara(man, 22, 5, .018, cerrada=True), ang=60); pon('chest', 'bz', tubo([man(i / 22, 1.0) for i in range(22)], .016, 5, cerrado=True), ang=80); [bola('chest', 'bz', np.array(man(i / 14, .8)) + [0, .016, 0], .026, .02, .026, 6, 4) for i in range(14)]; aro('chest', 'cue2', .53, .28, .22, .022, 14)
for q in (-1, 1):
    P = [(q * .14, .33, ZF(.14, .33) + .02), (q * .148, .27, ZF(.148, .27) + .03), (q * .15, .2, ZF(.15, .2) + .034), (q * .145, .0, ZF(.145, 0) + .032), (q * .14, -.13, ZF(.14, -.13) + .034)]; tira('chest', 'roja', P, [.08, .083, .085, .085, .085], .01, ang=70); tira('chest', 'bz', [(q * .14, -.115, ZF(.14, -.13) + .036), (q * .14, -.14, ZF(.14, -.13) + .036)], .092, .014); [glifo('chest', 'hot', (q * .147, y, 0), .062, i + (q > 0) * 2, lambda x, yy: ZF(.147, yy) + .044, .008, .8, .16) for i, y in enumerate((.21, .1, -.02))]
def dr(k, q):
    if k == 'R':
        brazo(k, q, 'tela', 1.3); h = 'fore' + k; pon(h, 'tela2', loft([(.06, .16, .17, .88, 0, 0), (.03, .205, .215, .88, 0, 0), (-.05, .21, .22, .88, 0, 0), (-.08, .17, .18, .88, 0, 0)], 11), ang=60); pon(h, 'skin', loft([(-.03, .15, .16, .9, 0, 0), (-.14, .145, .152, .9, 0, 0), (-.29, .095, .104, .9, 0, 0)], 10), ang=75); pon(h, 'cue', cascara(lambda u, v: (-sn(u * TAU) * (.078 - .017 * v), -.13 - .14 * v, cs(u * TAU) * (.083 - .017 * v)), 12, 3, .01, cerrada=True), ang=60); [aro(h, 'bz', y, w, w + .01, .009, 12) for y, w in ((-.135, .175), (-.265, .142))]; mano(k, q, 'skin', 1)
    else:
        a, h, m = 'arm' + k, 'fore' + k, 'hand' + k; brazo(k, q, 'tela', 1.3); pon(a, 'bz', cascara(lambda u, v: (-sn(u * TAU) * (.1 - .008 * v), -.13 - .08 * v, cs(u * TAU) * (.105 - .008 * v)), 14, 2, .014, cerrada=True), ang=45); [caj(a, 'met', (q * .1 * cs(b), -.27, .1 * sn(b)), (.05, .11, .06), (0, -b * q, 0), .01) for b in (0, 1.6, 3.1, 4.7)]; pon(a, 'met', torno([(-.36, .055), (-.2, .06)], 9))
        bola(h, 'bz', (0, 0, 0), .165, .165, .165, 11, 7); bola(h, 'met', (q * .078, 0, 0), .05, .085, .085, 9, 5); pon(h, 'met', loft([(-.05, .15, .16, .7, 0, 0), (-.09, .195, .205, .7, 0, 0), (-.23, .175, .185, .7, 0, 0), (-.29, .13, .14, .75, 0, 0)], 12), bisel=.004, ang=40)
        for y, w in ((-.085, .205), (-.16, .2), (-.238, .186)): aro(h, 'bz', y, w, w + .01, .0115, 14, .75)
        for d in (-1, 1): pon(h, 'st', tubo([(q * .02 + d * .0, .0, d * .1), (q * .03, -.1, d * .125), (q * .02, -.26, d * .1)], .013, 5)); bola(h, 'bz', (q * .02, .0, d * .1), .035, .035, .035, 6, 4)
        [glifo(h, 'hot', (0, y, 0), .05, i, lambda x, yy: .102, .008, .9, .2) for i, y in enumerate((-.122, -.2))]; caj(m, 'dk', (q * .005, -.03, 0), (.095, .1, .135), (0, 0, 0), .014); pon(m, 'bz', torno([(.02, .06), (.055, .06)], 9))
        for z in (-.05, -.017, .017, .05): P = [(q * .02, -.075, z), (q * .028, -.115, z * 1.05), (q * .01, -.15, z * 1.05), (-q * .02, -.165, z * 1.05)]; [caj(m, 'met', (np.array(P[i]) + np.array(P[i + 1])) / 2, (.034, .046, .029), (0, 0, q * (-.15 + i * .55)), .005) for i in range(3)]
        caj(m, 'met', (-q * .045, -.06, .07), (.03, .07, .034), (.3, 0, -q * .3), .006); caj(m, 'met', (-q * .035, -.11, .08), (.026, .05, .03), (.1, 0, q * .2), .005)
    bota(k, q, 'boot', -.2, -.55, W=1.25)
par(dr)
grupo('fe.barba')  # barba en tres trenzas con anillos, patillas y bigote
pon('head', 'hr', loft([(-.06, .1, .06, .9, 0, .15), (-.01, .21, .12, .85, 0, .13), (.05, .265, .16, .85, 0, .1), (.11, .29, .13, .85, 0, .06)], 13), ang=70)
for x, l, w in ((-.075, .3, .85), (0, .46, 1.1), (.075, .3, .85)):
    for i in range(int(l / .055)): t = i * .055 / l; s = 1 if i % 2 else -1; bola('head', 'hr' if x else 'hr2', (x + s * .008 * w, -.045 - i * .055, .172 + .1 * sn(min(1.57, t * 3)) + .02 * t), .072 * w * (1 - .4 * t), .078, .066 * w * (1 - .35 * t), 7, 4, ang=70)
    for y in (.09, l - .03): aro('head', 'bz', -.03 - y, .066 * w, .064 * w, .012, 8, cz=.172 + .1 * sn(min(1.57, y / l * 3)) + .02 * y / l)
    pon('head', 'hot' if not x else 'bz', torno([(-.045, .003), (-.02, .022), (.01, .018)], 7), luz=.8 if not x else 0); PIEZAS[-1]['me'].transform(Matrix.Translation((x, -.05 - l, .29)))
for q in (-1, 1): pon('head', 'hr2', tubo(bezier([(q * .008, .128, .168), (q * .06, .135, .175), (q * .11, .1, .15), (q * .135, .045, .13)], 6), [.02, .029, .026, .02, .013, .003], 6), ang=75); pon('head', 'hr', tubo([(q * .147, .25, .03), (q * .152, .15, .035), (q * .13, .06, .07)], [.012, .03, .03], 5, ap=(.7, 1.3)), ang=75); pon('head', 'bz', tubo([(q * .165, .125 + cs(a) * .028, sn(a) * .028) for a in lin(0, TAU, 9)[:-1]], .007, 4, cerrado=True))
pon('head', 'cue2', tubo([(-sn(a) * .15, .335 + .035 * cs(a), cs(a) * .168 - .008) for a in lin(0, TAU, 17)[:-1]], .02, 4, cerrado=True, ap=(.45, 1.3)))
for q in (-1, 1): pon('head', 'bz', torno([(-.02, .046), (.02, .05)], 10, 'z')); PIEZAS[-1]['me'].transform(Matrix.Translation((q * .058, .375, .15)) @ Matrix.Rotation(-.55, 4, 'X')); pon('head', 'hot', torno([(-.01, .036), (.024, .03), (.026, .002)], 10, 'z'), luz=.35); PIEZAS[-1]['me'].transform(Matrix.Translation((q * .058, .375, .15)) @ Matrix.Rotation(-.55, 4, 'X'))
grupo('fe.baston')
ZZ = lambda perf, n=12: torno([(p, r) for p, r in perf], n, 'z'); B0 = [0, -.05, 0]; P_ = lambda VF: (np.array(VF[0]) + B0, VF[1])
pon('handR', 'mad', P_(ZZ([(-.95, .02), (-.5, .027), (0, .024), (.5, .03)], 7)), ang=70); [pon('handR', 'bz', P_(ZZ([(z - .03, .028), (z - .02, .04), (z + .02, .04), (z + .03, .028)], 9))) for z in (-.92, -.3, .3, .48)]
pon('handR', 'dk', P_(ZZ([(.5, .04), (.54, .1), (.62, .142), (.76, .152), (.8, .15)], 12)), ang=40); pon('handR', 'bz', P_(ZZ([(.77, .15), (.775, .172), (.825, .172), (.83, .14), (.8, .12)], 12)), ang=40); pon('handR', 'bz', P_(ZZ([(.585, .125), (.59, .15), (.625, .155), (.63, .14)], 12)), ang=40); pon('handR', 'hot', P_(ZZ([(.78, .135), (.83, .12), (.86, .07), (.87, .002)], 12)), ang=80, luz=.8)
for i in range(6): a = i * TAU / 6 + .2; caj('handR', 'hot', (sn(a) * .15, -.05 + cs(a) * .15, .7), (.045, .02, .075), (0, 0, -a), .004, luz=.8); pon('handR', 'met', tubo([(sn(a) * .16, -.05 + cs(a) * .16, .8), (sn(a) * .185, -.05 + cs(a) * .185, .88), (sn(a) * .13, -.05 + cs(a) * .13, .985)], [.018, .016, .003], 5))
grupo('fe.gotas')
for i in range(9): a = -1.45 + i * .3625; k = .6 + .4 * cs(a); V, F = torno([(-.05, .003), (-.02, .032), (.015, .036), (.055, .003)], 7); pon('root', 'hot' if i % 2 else 'hot2', (np.array(V) * k + [sn(a) * .64, 1.62 + cs(a) * .64, -.25], F), ang=80, luz=.6)

# ==================== VALDRAK, el gran arcano ====================
grupo('va.ropa')
SV_ = [(-.22, .33, .25), (-.06, .34, .26), (.1, .4, .3), (.27, .47, .31), (.4, .42, .26), (.49, .2, .17)]; ZV = zt(SV_)
tor('chest', 'tun', [(a, b, c, .85, 0, 0) for a, b, c in SV_], 20); pon('chest', 'skin', torno([(.44, .07), (.65, .062)], 9)); f = fal('tun', 1.19, .17, .37, 17, .05, nu=40, nv=5, cola=.06); franja(f, 'tr', .945, .965, 40); franja(f, 'tr', .978, .995, 40)
f = fal('cap', 1.12, .2, .44, 12, .06, g=.62, y0=.14, nu=36, nv=6, cola=.16, on=.07, ho=11); ribete(f, 'tr', .011, .62, 36); f2 = fal('cap2', .7, .215, .37, 10, .06, g=.95, y0=.15, nu=30, nv=5, cola=.1, on=.09, ho=9); ribete(f2, 'tr', .008, .95, 30, nv=5)
def av(u, v): g = .55 - .1 * v; a = g + u * (TAU - 2 * g); y = -.18 + .64 * v; Y = [s[0] for s in SV_]; w = np.interp(y, Y, [s[1] for s in SV_]) / 2 + .022; d = np.interp(y, Y, [s[2] for s in SV_]) / 2 + .022; return (-sg(sn(a)) * abs(sn(a)) ** .85 * w, y, sg(cs(a)) * abs(cs(a)) ** .85 * d)
pon('chest', 'cap', cascara(lambda u, v: av(1 - u, v), 24, 7, .012), ang=65); [pon('chest', 'tr', tubo([np.array(av(u, v)) + [0, 0, .008] for v in lin(0, 1, 8)], .011, 4), ang=80) for u in (0, 1)]
# estola con una constelación bordada

zz = lambda y: (.17 + .2 * max(0, (.12 - y) / 1.19) ** .85) * 1.05 * .84 + .016
tira('hips', 'est', [(0, y, zz(y)) for y in lin(.1, -.86, 7)] + [(0, -.93, zz(-.93))], [.15, .155, .16, .165, .17, .175, .18, .02], .01, ang=70); [tira('hips', 'tr', [(q * w / 2, y, zz(y) + .004) for y, w in zip(lin(.1, -.86, 6), lin(.15, .18, 6))] + [(0, -.935, zz(-.93) + .004)], .011, .01) for q in (-1, 1)]
E_ = [(-.03, -.12), (.035, -.23), (-.02, -.34), (.045, -.43), (-.035, -.52), (.01, -.64), (.0, -.77)]
for i, (x, y) in enumerate(E_):
    V, F = prisma([(sn(j * pi / 4) * (.021 if j % 2 == 0 else .007), cs(j * pi / 4) * (.021 if j % 2 == 0 else .007)) for j in range(8)], .008); pon('hips', 'gem', (np.array(V) + [x, y, zz(y) + .016], F), luz=1.3)
    if i: a, b = E_[i - 1], E_[i]; tira('hips', 'tr', [(a[0], a[1] - .02, zz(a[1]) + .011), (b[0], b[1] + .02, zz(b[1]) + .011)], .004, .004)
tira('chest', 'est', [(0, y, ZV(0, y) + .014) for y in (-.2, -.05, .1, .25)], [.13, .13, .135, .14], .01, ang=70)
tor('hips', 'tr', [(.06, .345, .27, .85, 0, 0), (.08, .365, .285, .85, 0, 0), (.14, .365, .285, .85, 0, 0), (.16, .345, .27, .85, 0, 0)], 20); V, F = torno([(-.05, .003), (0, .045), (.05, .003)], 6); pon('hips', 'gem', (np.array(V) * [1, 1, .5] + [0, .11, .15], F), ang=20, luz=1.2)
# pectoral en forma de alas
for q in (-1, 1):
    for i, (a, l) in enumerate(((.25, .2), (.62, .2), (1.0, .19), (1.38, .17))): V, F = prisma([(0, -.014), (l * .55, -.026), (l, .0), (l * .55, .012), (0, .014)], .01); V = np.array(V); V = rot(V, rz=a - .35); V[:, 0] = q * (V[:, 0] + .025); V[:, 1] += .235; V[:, 2] += [ZV(abs(x), y) + .03 - i * .002 for x, y in V[:, :2]]; pon('chest', 'tr', (V, F if q > 0 else [c[::-1] for c in F]), ang=30)
V, F = torno([(-.055, .003), (0, .042), (.055, .003)], 6); pon('chest', 'gem', (np.array(V) * [1, 1, .55] + [0, .235, ZV(0, .235) + .035], F), ang=20, luz=1.4); pon('chest', 'tr', tubo([(sn(a) * .05, .235 + cs(a) * .066, ZV(0, .235) + .032) for a in lin(0, TAU, 11)[:-1]], .01, 4, cerrado=True))
pon('chest', 'cap2', cascara(lambda u, v: (-sn(.85 + (1 - u) * (TAU - 1.7)) * (.11 + .075 * v), .44 + .2 * v * (.6 + .4 * sn(u * pi)), cs(.85 + (1 - u) * (TAU - 1.7)) * (.1 + .07 * v) - .015), 16, 4, .012), ang=70); pon('chest', 'tr', tubo([(-sn(.85 + u * (TAU - 1.7)) * .187, .44 + .202 * (.6 + .4 * sn(u * pi)), cs(.85 + u * (TAU - 1.7)) * .172 - .015) for u in lin(0, 1, 16)], .01, 4), ang=80)
# manto de plumas en dos capas
def pluma(h, c, L, w, ang_, cae, q, rol):
    n = 5; P = []; W = [.55, 1, 1.12, .92, .22]
    for i in range(n): t = i / (n - 1); e = cae * t; r = L * t; P.append((c[0] + sn(ang_) * cs(e) * r, c[1] - sn(e) * r + .02 * sn(t * pi), c[2] + cs(ang_) * cs(e) * r))
    tira(h, rol, P, [w * x for x in W], .009, nor=(sn(ang_) * .4, 1, cs(ang_) * .4), ang=60)
    tira(h, 'tr', [np.array(P[i]) + [0, .009, 0] for i in (1, 2, 3)], [.006, .006, .003], .003, nor=(0, 1, 0))
for q in (-1, 1):
    for capa, (L, n, r, y, cae) in enumerate(((.29, 10, .12, .455, .95), (.2, 9, .1, .492, .75))):
        for i in range(n): a = q * (.42 + (i + .5 * capa) * (2.35 / (n - 1))); pluma('chest', (sn(a) * r * 1.3, y, cs(a) * r * .85), L * (1 + .16 * sn(abs(a))), .112, a, cae - .35 * sn(abs(a)) * (1 - .3 * capa), q, 'plu' if capa else 'plu2')
def va(k, q):
    brazo(k, q, 'tun', 1.06); manga(k, q, 'cap', 'est', 'tr', .175, .27, .34, .03, 8, .06, 20); mano(k, q, 'skin'); [bola('hand' + k, 'tr', (q * .012, -.055, z), .042, .014, .036, 6, 3) for z in (-.014, .043)]; aro('fore' + k, 'tr', -.0, .162, .172, .01, 12); bota(k, q, 'cap2', -.3, -.63, W=.95)
par(va)
grupo('va.corona')
pon('head', 'tr', tubo([(-sn(a) * .172, .345 + .03 * cs(a), cs(a) * .18 - .006) for a in lin(0, TAU, 21)[:-1]], .013, 4, cerrado=True, ap=(.6, 1.4)), ang=80)
for i in range(7): a = (i - 3) * .42; H = .2 - .035 * abs(i - 3); V, F = prisma([(-.016, 0), (-.01, H * .5), (0, H), (.01, H * .5), (.016, 0)], .012); pon('head', 'tr', (rot(rot(V, rx=.16), ry=a) + [sn(a) * .176, .37 + .028 * cs(a), cs(a) * .184 - .006], F), ang=30); bola('head', 'gem', (sn(a) * .19, .385 + .028 * cs(a), cs(a) * .197 - .004), .022, .03, .014, 6, 4, luz=1.3)
pon('head', 'aro', tubo([(sn(a) * .33, .4 + cs(a) * .33, -.26) for a in lin(0, TAU, 33)[:-1]], .009, 4, cerrado=True), luz=1.1)
for i in range(12): a = i * TAU / 12; l = .1 if i % 3 == 0 else .05; V, F = prisma([(-.011, 0), (0, l), (.011, 0), (0, -.025)], .008); pon('head', 'aro' if i % 3 else 'gem', (rot(V, rz=-a) + [sn(a) * .345, .4 + cs(a) * .345, -.26], F), ang=20, luz=1.2)
