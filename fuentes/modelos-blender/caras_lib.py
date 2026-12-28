# ==================== CARAS SIMPLES ==================== variante en la variable CARA
import os
exec(open('/home/claude/blender/cabeza.py').read().split("def cara(X)")[0].split('\n',2)[2]); K = os.environ.get('CARA', 'A'); RB = REST[3]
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


# ==================== BIBLIOTECA ==================== cabezas n (normal), a (ancha), f (fina), v (vieja) y piezas sueltas
CARA = dict(
 n=dict(c=(.108, .125, .11), ch=(.052, .034, .048), cy=.055, ex=.05, ey=.212, er=(.0125, .0215), cu=.058, on=1.0, orj=.135),
 a=dict(c=(.12, .125, .114), ch=(.07, .038, .052), cy=.05, ex=.051, ey=.21, er=(.0125, .02), cu=.074, on=1.08, orj=.138),
 f=dict(c=(.1, .12, .106), ch=(.036, .03, .042), cy=.058, ex=.05, ey=.208, er=(.0145, .0245), cu=.048, on=.86, orj=.132),
 v=dict(c=(.099, .132, .108), ch=(.046, .036, .054), cy=.043, ex=.048, ey=.213, er=(.0115, .0195), cu=.052, on=1.1, orj=.134))
def espejo(P): return [(-x, y) for x, y in P][::-1]
NARIZ = {1: [(.144, .02, .016, -.002), (.151, .034, .036, .003), (.166, .028, .034, .001), (.19, .014, .018, -.004)],
 2: [(.14, .03, .02, -.002), (.149, .056, .044, .004), (.168, .046, .046, .004), (.195, .022, .026, 0), (.225, .016, .014, -.004)],
 3: [(.136, .02, .02, 0), (.144, .034, .046, .007), (.162, .026, .048, .008), (.195, .02, .036, .003), (.228, .015, .016, -.003)]}
for X, D in CARA.items():
    def fc(P, D=D):
        d = elip(P, (0, .24, -.015), (.138, .148, .15)); d = smin(d, elip(P, (0, .15 if X != 'v' else .142, .03), D['c']), .06); d = smin(d, elip(P, (0, D['cy'], .08), D['ch']), .045)
        if X == 'a': d = smin(d, caps(P, (-.05, .258, .112), (.05, .258, .112), .026, .026), .03)
        if X == 'v': P2 = P.copy(); P2[..., 0] = np.abs(P2[..., 0]); d = smin(d, elip(P2, (.074, .172, .078), (.03, .018, .03)), .03); d = smax(d, -elip(P2, (.112, .118, .07), (.02, .03, .04)), .03)
        return d
    grupo('cab_' + X); V, F = proyecta(fc, (0, .19, .01), 24, 16); fija(V, F); BASE = SUP; pon('head', 'sk', (V, F), ang=180); cuello(D['cu']); oreja(D['orj'], .19, -.01, .92 if X == 'f' else 1.08 if X == 'v' else 1)
    for k, S in NARIZ.items(): grupo(f'na{k}_{X}'); z = sup(0, .163); e = .85 if X == 'f' else 1; pon('head', 'nar', loft([(y, w * e, d * e, .9, 0, z + dz) for y, w, d, dz in S], 8), ang=180)
    ex, ey = D['ex'], D['ey']; rx, ry = D['er']
    for k in (1, 2, 3):
        grupo(f'oj{k}_{X}')
        for q in (-1, 1):
            P = ov(0, 0, rx, ry)
            if k == 3: P = [(x, min(y, ry * .42 + x * .42)) for x, y in P]
            P = [(q * (ex + x), ey + y) for x, y in P]; calco('pup', P if q > 0 else P[::-1], .0015, .003, nr=2); calco('brillo', ov(q * ex + .0035, ey + (.0085 if k != 3 else .002), .0042, .0055, 8), .005, .002, luz=.7)
            if k == 2: tira('pest', [(q * (ex + x), ey + y) for x, y in ((-rx * .8, ry * .72), (0, ry * 1.08), (rx * .95, ry * .72), (rx * 2.0, ry * .82))][::q], [.002, .006, .007, .0015], .003, .003)
            if k == 3: tira('pest', [(q * (ex + x), ey + ry * .47 + x * .42) for x in (-rx * 1.15, 0, rx * 1.45)][::q], [.003, .0065, .003], .003, .003)
        parpado(ex, ey, rx * 1.1, ry * 1.05)
    grupo('ow_' + X); [calco('ojo', ov(q * ex, ey - .001, rx * 1.75, ry * 1.18), .0003, .001) for q in (-1, 1)]
    grupo('rj_' + X); [calco('rend', ov(q * ex, ey, rx * .45, ry * .5, 10), .0052, .001) for q in (-1, 1)]
    dy = ey - .212
    CEJA = {1: ([(.02, .2475), (.045, .2585), (.072, .26), (.094, .2495)], [.0155, .019, .0165, .005], .01), 2: ([(.024, .252), (.046, .2635), (.07, .264), (.09, .2525)], [.008, .0105, .009, .003], .007),
            3: ([(.016, .24), (.042, .2525), (.072, .2645), (.096, .259)], [.018, .021, .017, .005], .012), 4: ([(.014, .2455), (.044, .26), (.076, .261), (.104, .243)], [.022, .029, .026, .008], .017)}
    for k, (P, w, g) in CEJA.items(): grupo(f'ce{k}_{X}'); ceja([(x, y + dy) for x, y in P], w, g)
    my = .1 if X != 'v' else .094; grupo('bo1_' + X); tira('boca', [(-.03, my + .0025), (-.012, my), (.008, my), (.032, my + .006)], [.003, .0065, .0065, .003], .001, .003)
    habla = lambda y, z=.0055: calco('boca2', ov(.001, y, .0215, .0036, 12), z, .001, 'mou', o=OM); habla(my)
    grupo('bo2_' + X); tira('lab', [(-.024, my + .003), (-.008, my + .0005), (.008, my + .0005), (.025, my + .004)], [.003, .0115, .0115, .003], .001, .004)
    habla(my + .0005, .0065); grupo('bo3_' + X); tira('boca', [(-.032, my - .005), (-.012, my), (.012, my), (.032, my - .005)], [.004, .0075, .0075, .004], .001, .003); habla(my)
    if X == 'f': continue
    O = np.array([0, .14, .0]); OJ = REST[20] - RB
    for k, (lar, gr) in {1: (.0, .014), 2: (.055, .022), 3: (.15, .028)}.items():
        SUP = BASE; grupo(f'ba{k}_{X}')
        def barba(u, v):
            a = (u - .5) * 2 * 1.72; q = abs(a); t = np.interp(q, [0, .28, .5, .75, 1.1, 1.45, 1.72], [-.03, -.045, -.17, -.2, .02, .4, .52]); e = t + (-1.25 - t) * v ** .9 * np.interp(q, [0, 1.1, 1.72], [1, .8, .45])
            d = np.array([-math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]); on = math.cos(a * 7) * .5 + .5
            g = .004 + gr * math.sin(min(1, v * 1.5 + .12) * pi * .62) * np.interp(q, [0, 1.2, 1.72], [1, .8, .35]) + gr * v * gauss(a, .5); p = rayo(fc, O, [d])[0] + d * g; w = smooth(.35, .85, v) * (1 - .5 * smooth(.85, 1, v)); return p + np.array([0, -lar * w * gauss(a, .75) * (.75 + .25 * on), .012 * w * (lar > 0) * gauss(a, .7)])
        VB = cascara(barba, 23, 8, .004); pon('jaw', 'hr', (np.array(VB[0]) - OJ, VB[1]), ang=180 if k < 3 else 60); fija(*VB)
        tira('hr2' if k > 1 else 'hr', [(-.05, .108), (-.03, .121), (0, .1255), (.03, .121), (.05, .108)], [.004, .015, .017, .015, .004] if k > 1 else [.003, .009, .01, .009, .003], .0, .008)
        tira('boca', [(-.024, .1), (0, .0985), (.024, .1)], [.005, .0085, .005], .002, .003); habla(.0985, .007)
def melena(a0, y0, y1, r0, r1, nu=26, nv=6, on=8, g=.02, punta=.04, zz=0):
    # cortina de pelo que cae por detrás
    def f(u, v):
        a = a0 + (TAU - 2 * a0) * u; w = math.sin(u * on * pi) ** 2; t = v; r = r0 + (r1 - r0) * math.sin(t * pi * .55) + .014 * w * t; y = y0 + (y1 - y0) * t - punta * w * smooth(.6, 1, t); return (math.sin(a) * r * .98, y, -.01 + math.cos(a) * r - zz * t)
    pon('head', 'hr', cascara(lambda u, v: f(1 - u, v), nu, nv, g), ang=70)
cop = lambda a, v: .1 * gauss(a, .9) * math.sin(min(1, v * 1.5) * pi)
grupo('pemessy_n'); casco((.149, .162, .163), linea(.62, .42), pico=.34, vol=.06, surco=.07, giro=.5, copete=cop)
grupo('peshort_n'); casco((.147, .159, .162), linea(.68, .44, -.02, -.5), nu=32, nv=6, dientes=8, pico=.16, vol=.04, surco=.045, giro=.25, copete=lambda a, v: .05 * gauss(a, .8) * math.sin(min(1, v * 1.4) * pi))
raya = lambda a, v: .07 * gauss(abs(a) - .55, .4) * math.sin(min(1, v * 1.2) * pi) - .05 * gauss(a, .12) * smooth(.1, .5, v)
grupo('pelong_n'); casco((.15, .162, .164), linea(.74, .22, -.25, -.4), nu=36, nv=6, dientes=12, pico=.05, vol=.05, surco=.04, giro=0, copete=raya); melena(1.32, .2, -.17, .15, .172)
def tirante(): casco((.147, .16, .163), linea(.74, .5, .02, -.5), nu=36, nv=6, dientes=12, pico=.0, vol=.035, surco=.035, giro=0, copete=lambda a, v: .035 * gauss(a, .8) * math.sin(min(1, v * 1.3) * pi))
grupo('petail_n'); tirante(); V, F = esfera(.08, .066, .07, 9, 6); pon('head', 'aro', (V + np.array([0, .325, -.19]), F)); pon('head', 'hr', tubo(bezier([(0, .335, -.19), (0, .36, -.32), (.0, .12, -.3), (.03, -.12, -.24)], 9), [.022, .042, .054, .058, .056, .05, .04, .025, .003], 9, ap=(1, .75), arriba=(1, 0, 0)), ang=60)
for q in (-1, 1): gajo(q * 1.05, .95, -.12, .02, .026, q * .22, .03)
grupo('pebun_n'); tirante(); V, F = esfera(.16, .145, .15, 11, 8); pon('head', 'hr', (V + np.array([0, .43, -.095]), F), ang=180); pon('head', 'hr2', tubo([(math.cos(a) * .058, .378 + .02 * math.sin(a), -.075 + math.sin(a) * .056) for a in np.linspace(0, TAU, 13)[:-1]], .014, 6, cerrado=True))
grupo('pebald_n'); pon('head', 'hr', cascara(lambda u, v: CC + np.array([.146, .155, .16]) * (1 + .05 * math.sin(v * pi) + .02 * math.sin(u * 22)) * (lambda a, e: np.array([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]))(1.4 + (TAU - 2.8) * (1 - u), .12 - .1 * abs(u - .5) + (-.75 - .02) * v * (1 - .55 * abs(u * 2 - 1) ** 3)), 22, 5, .012), ang=70)
grupo('pecoils_n'); casco((.142, .155, .158), linea(.72, .5, .0, -.5), nu=28, nv=5, dientes=7, pico=.0, vol=.02, surco=0, giro=0)
for i in range(30): a = i * 2.4; e = pi / 2 - (.12 + i * .047); b = (a + pi) % TAU - pi; e = max(e, .78 if abs(b) < .9 else .45 if abs(b) < 1.4 else -9); V, F = esfera(.092, .088, .092, 7, 5); pon('head', 'cana' if i % 5 == 0 else 'hr', (V + CC + np.array([.155, .172, .165]) * np.array([math.sin(b) * math.cos(e), math.sin(e), math.cos(b) * math.cos(e)]), F), ang=180)
