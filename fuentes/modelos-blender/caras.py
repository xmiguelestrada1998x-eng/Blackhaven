# ==================== CARAS SIMPLES ==================== variante en la variable CARA
import os
exec(open('/home/claude/blender/cabeza.py').read().split("def cara(X)")[0].split('\n',2)[2]); K = os.environ.get('CARA', 'A'); grupo('cabeza')
RB = REST[3]
def proyecta(fn, c, nu, nv):
    # superficie lisa: rayos desde el centro hasta el volumen
    c = np.array(c); D = []
    for j in range(nv + 1):
        e = -pi / 2 + pi * j / nv
        for i in range(nu): a = i / nu * TAU; D.append([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)])
    return rayo(fn, c, D), [[j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i] for j in range(nv) for i in range(nu)]
def rayo(fn, c, D):
    c = np.array(c); D = np.array(D); lo = np.zeros(len(D)); hi = np.full(len(D), .4)
    for _ in range(26): m = (lo + hi) / 2; o = fn(c + D * m[:, None]) < 0; lo = np.where(o, m, lo); hi = np.where(o, hi, m)
    return c + D * lo[:, None]
def fija(V, F):
    global SUP; SUP = BVHTree.FromPolygons([Vector(v) for v in V], F)
def sup(x, y): r = SUP.ray_cast(Vector((x, y, .5)), Vector((0, 0, -1))); return r[0].z if r[0] else 0
def calco(rol, pol, off=.002, dom=.003, h='head', luz=0, nr=1, o=(0, 0, 0)):
    # figura plana que se pega a la curva de la cara
    pol = np.array(pol, float); c = pol.mean(0); n = len(pol); V = [[c[0], c[1], sup(*c) + off + dom]]; F = []
    for r in range(1, nr + 1):
        k = r / nr
        for p in c + (pol - c) * k: V.append([p[0], p[1], sup(*p) + off + dom * (1 - k * k)])
    for p in pol: V.append([p[0], p[1], sup(*p) - .006])
    F += [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)]
    for r in range(nr): F += [[1 + r * n + i, 1 + r * n + (i + 1) % n, 1 + (r + 1) * n + (i + 1) % n, 1 + (r + 1) * n + i] for i in range(n)]
    pon(h, rol, (np.array(V) - np.array(o), F), ang=70, luz=luz)
def ov(cx, cy, rx, ry, n=14, e=1, rz=0): return [(cx + x * math.cos(rz) - y * math.sin(rz), cy + x * math.sin(rz) + y * math.cos(rz)) for x, y in anillo(rx * 2, ry * 2, e, n)]
def banda(P, w):  # cinta de ancho variable siguiendo una línea
    P = np.array(P, float); A, B = [], []
    for i, p in enumerate(P): t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t); n = np.array([-t[1], t[0]]); A.append(p + n * w[i] / 2); B.append(p - n * w[i] / 2)
    return A + B[::-1]
def tira(rol, P, w, off=.002, g=.006, h='head', o=(0, 0, 0)):
    # cinta con volumen pegada a la cara (cejas, boca)
    P = np.array(P, float); m = len(P); V, F = [], []
    for i, p in enumerate(P):
        t = P[min(i + 1, m - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t); n = np.array([-t[1], t[0]]) * w[i] / 2
        for s, z in ((1, -.005), (1, off + g * .6), (0, off + g), (-1, off + g * .6), (-1, -.005)): q = p + n * s; V.append([q[0], q[1], sup(*p) + z])
    for i in range(m - 1): F += [[i * 5 + k, i * 5 + (k + 1) % 5, i * 5 + 5 + (k + 1) % 5, i * 5 + 5 + k] for k in range(5)]
    F += [[0, 1, 2, 3, 4], [(m - 1) * 5 + k for k in range(5)]]; pon(h, rol, (np.array(V) - np.array(o), F), ang=60)
OM = REST[19] - RB + np.array([0, .0135, 0]); OL = REST[18] - RB
def ceja(P, w, g=.01):
    for q in (-1, 1): k = 'brR' if q < 0 else 'brL'; tira('hr2', [(q * x, y) for x, y in P][::q], w[::q], .002, g, k, REST[BN.index(k)] - RB)
def parpado(cx, cy, rx, ry):
    for q in (-1, 1): calco('sk', ov(q * cx, cy, rx * 1.12, ry * 1.1), .009, .004, 'lid', o=OL); tira('pest', [(q * cx + t * rx, cy - ry * .75 + .25 * ry * t * t) for t in np.linspace(-1, 1, 7)], [.002, .004, .005, .005, .005, .004, .002], .011, .003, 'lid', OL)
def oreja(x, y, z, s=1):
    for q in (-1, 1): V, F = esfera(.034 * s, .078 * s, .056 * s, 8, 6); pon('head', 'sk', (rot(V, ry=q * .35, rx=-.15) + np.array([q * x, y, z]), F), ang=180); V, F = esfera(.014 * s, .042 * s, .028 * s, 6, 4); pon('head', 'sk2', (rot(V, ry=q * .35, rx=-.15) + np.array([q * (x + .013 * s), y, z + .006]), F), ang=180)
def cuello(r=.058): pon('head', 'sk', torno([(-.12, r * 1.08), (-.02, r), (.09, r * .95)], 10), ang=180)
CC = np.array([0, .235, -.02])
def casco(R, linea, rol='hr', nu=40, nv=7, dientes=10, pico=.2, vol=.05, surco=.05, giro=.25, copete=None, g=.016, ang=70):
    # pelo de una sola pieza: volumen, surcos y puntas en el borde
    def f(u, v):
        a0 = (u - .5) * TAU; fr = max(0, math.cos(a0)); fase = (u * dientes) % 1; di = 1 - abs(fase * 2 - 1); a = a0 + giro * v * v * di; a = (a + pi) % TAU - pi
        e = pi / 2 - (pi / 2 - (linea(abs(a0)) - pico * (di - .5))) * v; k = 1 + vol * math.sin(min(1, v * 1.25) * pi * .8 + .5) + surco * (di - .5) * smooth(0, .45, v) + (copete(a0, v) if copete else 0) + .015 * (1 - di) * v
        return CC + np.array(R) * k * np.array([-math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)])
    pon('head', rol, cascara(f, nu, nv + 1, g, cerrada=True), ang=ang)
def linea(fr=.62, te=.42, si=-.05, nu=-.62): return lambda a: float(np.interp(a, [0, .75, 1.05, 1.35, 1.62, 1.95, 2.4, pi], [fr, fr - .02, te, si, si + .02, -.42, nu, nu]))
def gajo(a, e0, e1, L, w, q=0, alza=.08, g=.5, n=8, R=(.143, .155, .157)):
    # mechón grande y limpio
    P = []
    for i in range(8):
        t = i / 7; e = e0 + (e1 - e0) * t; b = a + q * t * t; k = 1 + alza * math.sin(t * pi * .8) + L * t ** 2; P.append(CC + np.array(R) * k * np.array([math.sin(b) * math.cos(e), math.sin(e), math.cos(b) * math.cos(e)]))
    m = P[3] - CC; pon('head', 'hr', tubo(P, [w * x for x in (.45, .85, 1.05, 1.08, .98, .76, .42, .02)], n + 1, ap=(1, g), arriba=tuple(np.cross(P[4] - P[0], m))), ang=70)

if K == 'A':   # sencilla: ojos ovalados oscuros, casi caricatura
    def fa(P): d = elip(P, (0, .24, -.015), (.138, .148, .15)); d = smin(d, elip(P, (0, .15, .03), (.108, .125, .11)), .06); return smin(d, elip(P, (0, .055, .08), (.052, .034, .048)), .045)
    V, F = proyecta(fa, (0, .19, .01), 24, 16); fija(V, F); pon('head', 'sk', (V, F), ang=180); cuello(); oreja(.135, .19, -.01)
    z = sup(0, .163); pon('head', 'nar', loft([(.144, .02, .016, .9, 0, z - .002), (.151, .034, .036, .9, 0, z + .003), (.166, .028, .034, .9, 0, z + .001), (.19, .014, .018, .9, 0, z - .004)], 8), ang=180)
    for q in (-1, 1): calco('pup', ov(q * .05, .212, .0125, .0215), .0015, .003, nr=2); calco('brillo', ov(q * .05 + .0035, .2205, .0042, .0055, 8), .005, .002, luz=.7)
    parpado(.05, .212, .0135, .0225); ceja([(.02, .2475), (.045, .2585), (.072, .26), (.094, .2495)], [.0155, .019, .0165, .005])
    tira('boca', [(-.03, .1025), (-.012, .1), (.008, .1), (.032, .107)], [.003, .0065, .0065, .003], .001, .003, 'mou', OM)
    grupo('pelo'); casco((.149, .162, .163), linea(.62, .42), pico=.34, vol=.06, surco=.07, giro=.5, copete=lambda a, v: .1 * gauss(a, .9) * math.sin(min(1, v * 1.5) * pi) )

if K == 'B':   # tallada en planos, como figura de madera
    S = [(.012, .036, .112, .05, .07, -.02), (.05, .056, .122, .088, .055, -.05), (.1, .062, .125, .108, .04, -.075), (.155, .068, .134, .122, .04, -.13), (.205, .07, .131, .13, .04, -.155), (.25, .078, .142, .137, .05, -.17), (.31, .075, .13, .135, .03, -.17), (.36, .055, .09, .1, .0, -.13), (.385, .03, .04, .055, -.02, -.08)]
    V, F = [], []; n = 10
    for y, a, zf, w, zm, zb in S: h = [(a * .5, zf), (a, zf - .02), (w, zm - .015), (w * .98, (zm + zb) / 2 - .02), (w * .55, zb)]; V += [[x, y, z] for x, z in h] + [[-x, y, z] for x, z in h[::-1]]
    for k in range(len(S) - 1): F += [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for i in range(n)]
    F += [list(range(n)), [len(V) - n + i for i in range(n)]]; fija(V, F); pon('head', 'sk', (V, F), bisel=.005, ang=24, lim=12); cuello(.064)
    for q in (-1, 1): V, F = prisma([(.0, .038), (.03, .03), (.03, -.012), (.008, -.04), (-.016, -.02)], .022, 'zy'); pon('head', 'sk', (rot(np.array(V) * np.array([1, 1, -1]), ry=q * .3) + np.array([q * .138, .19, -.012]), F), bisel=.005, seg=1)
    V = [[-.011, .235, .132], [.011, .235, .132], [-.013, .228, .148], [.013, .228, .148], [-.024, .15, .12], [.024, .15, .12], [-.017, .158, .176], [.017, .158, .176], [0, .146, .162]]; F = [[0, 1, 3, 2], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3], [4, 6, 8], [6, 7, 8], [7, 5, 8], [4, 8, 5], [0, 4, 5, 1]]; pon('head', 'sk', (V, F), bisel=.003, ang=24)
    for q in (-1, 1):
        ojo = [(q * x, y) for x, y in ((.03, .2085), (.042, .2205), (.066, .2225), (.084, .2135), (.068, .2025), (.046, .2005))]; calco('ojo', ojo, .001, .001); calco('iris', ov(q * .056, .2125, .0112, .0116, 10), .002, .002); calco('pup', ov(q * .056, .2125, .005, .0058, 8), .004, .001)
        tira('pest', [(q * x, y) for x, y in ((.028, .21), (.042, .2225), (.066, .2245), (.088, .2145))][::q], [.003, .0065, .0065, .003], .003, .003)
    parpado(.057, .2125, .03, .0125); ceja([(.02, .234), (.045, .2455), (.072, .25), (.096, .2395)], [.017, .02, .017, .006], .013)
    tira('boca', [(-.032, .108), (-.012, .1055), (.012, .1055), (.032, .108)], [.004, .0065, .0065, .004], .001, .003, 'mou', OM)
    grupo('pelo'); casco((.147, .158, .162), linea(.6, .42, -.1, -.55), 'hr', 24, 6, 6, .24, .03, .05, .3, lambda a, v: (.15 * gauss(a, 1.0) * math.sin(min(1, v * 1.1) * pi) ** .7 + .05 * math.sin(min(1, v * 1.6) * pi)), ang=26)

if K == 'C':   # con barba corta: la barba reemplaza boca y mandíbula
    def fc(P): d = elip(P, (0, .24, -.015), (.137, .148, .15)); d = smin(d, elip(P, (0, .14, .03), (.112, .125, .11)), .05); d = smin(d, elip(P, (0, .05, .08), (.06, .034, .045)), .05); return smin(d, caps(P, (-.05, .262, .115), (.05, .262, .115), .026, .026), .03)
    V, F = proyecta(fc, (0, .19, .01), 24, 16); fija(V, F); pon('head', 'sk', (V, F), ang=180); cuello(.062); oreja(.134, .195, -.01)
    pon('head', 'sk', loft([(.146, .044, .036, .85, 0, .148), (.155, .05, .046, .85, 0, .148), (.17, .04, .044, .9, 0, .146), (.2, .024, .032, .9, 0, .139), (.235, .02, .02, .9, 0, .132)], 8), ang=180)
    for q in (-1, 1):
        calco('ojo', ov(q * .054, .2125, .0205, .0145), .0015, .002, nr=2); calco('iris', ov(q * .052, .2125, .0105, .0125, 10), .004, .002); calco('pup', ov(q * .052, .2125, .0055, .0065, 8), .0065, .001); calco('brillo', ov(q * .052 + .003, .2165, .0028, .0028, 6), .008, .001, luz=.7)
        tira('pest', [(q * .054 + t * .0225, .2135 + .0145 * math.sqrt(max(0, 1 - t * t * .96))) for t in np.linspace(-1, 1, 7)], [.002, .005, .0065, .0065, .0065, .005, .002], .003, .003)
    parpado(.054, .2125, .0225, .0155); ceja([(.018, .2405), (.042, .2525), (.07, .2565), (.094, .245)], [.0165, .021, .018, .006], .012)
    O = np.array([0, .14, .0])
    def barba(u, v):
        a = (u - .5) * 2 * 1.72; q = abs(a); t = np.interp(q, [0, .28, .5, .75, 1.1, 1.45, 1.72], [-.03, -.045, -.17, -.2, .02, .4, .52]); e = t + (-1.25 - t) * v ** .9 * np.interp(q, [0, 1.1, 1.72], [1, .8, .45])
        d = np.array([-math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]); g = .004 + .02 * math.sin(min(1, v * 1.5 + .12) * pi * .62) * np.interp(q, [0, 1.2, 1.72], [1, .8, .35]) + .02 * v * gauss(a, .5); return rayo(fc, O, [d])[0] + d * g
    VB = cascara(lambda u, v: barba(1 - u, v), 23, 7, -.012); VB = cascara(barba, 23, 7, .004); pon('head', 'hr', VB, ang=180); fija(*VB)
    tira('boca', [(-.026, .1), (0, .0985), (.026, .1)], [.005, .0085, .005], .002, .003, 'mou', OM)
    grupo('pelo'); casco((.146, .159, .161), linea(.72, .5, -.1, -.66), 'hr', 24, 5, 12, .0, .02, .0, 0)
    for x in np.linspace(-1, 1, 6):   # peinado hacia atrás en franjas anchas
        P = [CC + np.array([x * (.055 + .075 * math.sin(t * pi * .55)), .16 * math.sin(e) * (1 + .13 * math.sin(t * pi)) , .163 * math.cos(e)]) * np.array([1, math.sqrt(1 - (x * .62) ** 2), math.sqrt(1 - (x * .5) ** 2)]) for t, e in [(t, .74 + t * 2.75) for t in np.linspace(0, 1, 8)]]
        pon('head', 'hr', tubo(P, [.01, .032, .039, .04, .04, .037, .027, .003], 9, ap=(1, .62), arriba=(1, 0, 0)), ang=70)
