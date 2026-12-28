# ==================== ARMADURAS LIGERAS ==================== piezas para la Orden, los compañeros, los caídos y las cuatro del Acto II
import random
E1 = (1, 1)
def bola(h, rol, c, w, hh, d, n=7, m=5, **k): V, F = esfera(w, hh, d, n, m); pon(h, rol, (np.array(V) + np.array(c, float), F), ang=k.pop('ang', 180), **k)
def aro(h, rol, y, w, d, r, n=16, e=1, cz=0, fn=None, ap=(.8, 1.15)): P = [(x, y, z + cz) for x, z in anillo(w, d, e, n)]; pon(h, rol, tubo([fn(p) for p in P] if fn else P, r, 5, cerrado=True, ap=ap))
def fondo(sec, kq=.03, s=.075, e=.72):
    def z(x, y): Y = [a[0] for a in sec]; w = np.interp(y, Y, [a[1] for a in sec]) / 2; d = np.interp(y, Y, [a[2] for a in sec]) / 2; c = min(.999, abs(x) / w) ** (1 / e); return d * (1 - c * c) ** (e / 2) + kq * gauss(x, s)
    return z
def yunque(h, rol, c, s=1, g=.018, rx=-.1, luz=1.4, borde=None):
    V, F = prisma([(x * s, y * s) for x, y in YU], g); pon(h, rol, (rot(V, rx=rx) + np.array(c), F), luz=luz)
    if borde: V, F = prisma([(x * s * 1.22, y * s * 1.32) for x, y in YU], g * .8); pon(h, borde, (rot(V, rx=rx) + np.array(c) - np.array([0, 0, .009]), F))

# ---------- cuerpo común: brazos, manos, piernas, botas ----------
grupo('or.cuerpo')
def orc(k, q):
    pon('arm' + k, 'top', loft([(.07, .1, .11, .9, 0, 0), (.02, .16, .172, .85, 0, 0), (-.1, .164, .174, .85, 0, 0), (-.2, .15, .158, .85, 0, 0), (-.33, .128, .134, .85, 0, 0)], 10))
    pon('fore' + k, 'top', loft([(.06, .11, .12, .9, 0, 0), (.0, .142, .148, .85, 0, 0), (-.29, .09, .1, .9, 0, 0)], 10))
    pon('th' + k, 'leg', loft([(.07, .13, .15, .85, 0, 0), (.0, .182, .205, .82, 0, 0), (-.14, .186, .208, .82, 0, .004), (-.3, .165, .182, .82, 0, .004), (-.48, .125, .135, .9, 0, 0)], 10))
    pon('sh' + k, 'leg', loft([(.05, .125, .14, .9, 0, 0), (-.1, .15, .172, .85, 0, -.012), (-.34, .1, .112, .85, 0, -.004)], 10))
    h = 'hand' + k; pon(h, 'glove', loft([(.04, .078, .088, .85, 0, 0), (0, .09, .12, .75, 0, 0), (-.03, .085, .13, .7, q * .012, 0)], 8))
    for i, z in enumerate((-.053, -.018, .017, .052)):
        r = [.049, .052, .051, .047][i]; pon(h, 'glove', tubo([(q * r * math.cos(a), -.05 - r * math.sin(a) * .98, z) for a in np.linspace(-.4, 3.8, 6)], [.018, .021, .021, .021, .019, .012], 5, ap=(1.05, .9)))
    pon(h, 'glove', tubo(bezier([(-q * .03, .0, .05), (-q * .06, -.02, .075), (-q * .055, -.06, .06), (-q * .02, -.095, .035)], 5), [.022, .025, .023, .02, .012], 5))
    s = 'sh' + k; y0 = -.48; pon(s, 'boot', loft([(-.27, .128, .142, .82, 0, -.004), (y0 + .1, .132, .15, .8, 0, .002), (y0 + .018, .142, .18, .72, 0, .012)], 10))
    V, F = [], []; n, m = 9, 6; pie = lambda t: (.13 + .035 * math.sin(t * pi * .75) - .05 * smooth(.75, 1, t), .115 - .058 * smooth(.1, 1, t) - .03 * smooth(.8, 1, t))
    for j in range(m):
        t = [0, .2, .45, .7, .9, 1][j]; w, hh = pie(t)
        for i in range(n): a = i / n * TAU + pi / 2; y = math.sin(a); V.append([math.cos(a) * w / 2 + q * .008 * math.sin(t * pi), y0 + .016 + (hh * abs(y) ** .8 if y > 0 else -.012 * abs(y)), -.06 + t * .26])
    F = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)] + [list(range(n))[::-1], [(m - 1) * n + i for i in range(n)]]; pon(s, 'boot', (V, F))
    con = [(q * .008 * math.sin(t * pi) + d * (pie(t)[0] / 2 + .008), -.066 + t * .276) for d, ts in ((1, (0, .3, .6, .85, 1)), (-1, (1, .85, .6, .3, 0))) for t in ts]; V, F = prisma(con, .02, 'xz'); pon(s, 'suela', (mov(V, 0, y0 + .01, 0), F))
par(orc); pon('hips', 'leg', loft([(-.13, .3, .24, .75, 0, 0), (-.04, .36, .275, .7, 0, 0), (.15, .35, .25, .75, 0, 0)], 12)); pon('chest', 'skin', torno([(.4, .07), (.58, .066)], 9))
grupo('or.brazal')
def bra(k, q):
    f = 'fore' + k; pon(f, 'c', loft([(-.045, .166, .176, .85, 0, 0), (-.09, .17, .182, .85, 0, 0), (-.215, .138, .148, .85, 0, 0)], 12), ang=50); pon(f, 'dk', cascara(lambda u, v: (-math.sin(u * TAU) * (.072 + .025 * v ** 1.5), -.21 - .08 * v, math.cos(u * TAU) * (.078 + .027 * v ** 1.5)), 12, 3, .009, cerrada=True), ang=45)
    aro(f, 'tr', -.046, .174, .184, .0095, 14); aro(f, 'tr', -.291, .2, .216, .008, 14); bola(f, 'c', (q * .068, 0, 0), .08, .125, .125, 8, 6); bola(f, 'tr', (q * .106, 0, 0), .026, .042, .042, 7, 5)
    pon('hand' + k, 'c', cascara(lambda u, v: (q * (.05 + .012 * math.sin(u * pi)), .03 - .07 * v, (u - .5) * (.1 + .05 * v)), 5, 3, q * -.01), ang=45)
par(bra)
grupo('or.greba')
def gre(k, q):
    t, s = 'th' + k, 'sh' + k; sec = lambda w, d, a, u, y: (math.sin((u - .5) * 2 * a) * w / 2, y, math.cos((u - .5) * 2 * a) * d / 2 + .004)
    pon(t, 'dk', cascara(lambda u, v: sec(.21 - .03 * v, .238 - .034 * v, 1.7, 1 - u, -.1 - .25 * v + .03 * math.cos((u - .5) * 6) * (1 - v)), 9, 4, .012), ang=45)
    pon(s, 'c', loft([(-.07, .06, .05, .9, 0, .062), (-.045, .125, .1, .9, 0, .05), (0, .15, .13, .9, 0, .045), (.045, .125, .105, .9, 0, .045), (.075, .055, .05, .9, 0, .05)], 10, fn=lambda p, i: [p[0], p[1], p[2] + (.02 * gauss(p[0], .03) if p[2] > .05 else 0)]), ang=40)
    pon(s, 'tr', tubo([(math.sin(a) * .079, math.cos(a) * .062, .05 + .018 * math.cos(a * 2)) for a in np.linspace(0, TAU, 13)[:-1]], .0095, 5, cerrado=True, arriba=(0, 0, 1)))
    kq = lambda p, i: [p[0], p[1], p[2] + (.016 * gauss(p[0], .03) if p[2] > 0 else 0)]
    pon(s, 'c', loft([(-.075, .168, .184, .85, 0, -.004), (-.15, .176, .194, .85, 0, -.011), (-.3, .15, .16, .85, 0, -.004)], 12, fn=kq), ang=42); aro(s, 'tr', -.302, .156, .166, .0085, 14, .85, -.004, fn=lambda p: tuple(kq(p, 0)))
    for z0, w, y in ((.03, .148, .106), (.095, .154, .078)): pon(s, 'dk', cascara(lambda u, v: (-math.cos(u * pi) * w / 2 * (1 + .02 * v), -.448 + (y - .012) * math.sin(u * pi) ** .8 - .016 * v, z0 + .08 * v + .02 * math.sin(u * pi)), 8, 3, -.01), ang=45)
par(gre)
grupo('or.faldar')
for j in range(2): y0, y1, w0, w1 = .05 - j * .065, -.03 - j * .065, .415 + j * .035, .455 + j * .04; pon('hips', 'c' if j == 0 else 'dk', cascara(lambda u, v: (-math.sin(u * TAU) * (w0 + (w1 - w0) * v) / 2, y0 + (y1 - y0) * v, math.cos(u * TAU) * (w0 + (w1 - w0) * v) / 2 * .76), 18, 2, .011, cerrada=True), ang=45)
for q in (-1, 1):
    esc = lambda u, v: (lambda a, r: (math.sin(a) * r, -.09 - .2 * v - .035 * math.sin(u * pi) * v, math.cos(a) * r * .76 + .012 * math.sin(u * pi)))(q * (.8 + (u - .5) * 1.05), .24 + .035 * v)
    pon('hips', 'dk', cascara(esc, 6, 4, q * .013), ang=45); B = [esc(0, v) for v in (0, .5, 1)] + [esc(u, 1) for u in (.25, .5, .75)] + [esc(1, v) for v in (1, .5, 0)]; pon('hips', 'tr', tubo(np.array(B) * np.array([1.02, 1, 1.02]), .0085, 5))
pon('hips', 'cuero', cascara(lambda u, v: (-math.sin(u * TAU) * .2, .1 - .05 * v, math.cos(u * TAU) * .155), 18, 2, .014, cerrada=True), ang=45)
pon('hips', 'tr', prisma_ := (lambda VF: (mov(VF[0], 0, .075, .18), VF[1]))(prisma([(-.045, .03), (.045, .03), (.045, -.03), (-.045, -.03)], .022)), bisel=.007)

# ---------- petos ----------
def peto(pref, sec, kq=.03, n=20, bajo=(.39, .31), rol='c'):
    z = fondo(sec, kq); grupo(pref + '.peto'); f = lambda p, i: [p[0], p[1], p[2] + (kq * gauss(p[0], .075) if p[2] > 0 else 0)]
    pon('chest', rol, loft([(y, w, d, .72, 0, 0) for y, w, d in sec], n, fn=f), ang=50); y, w, d = sec[0]; aro('chest', 'tr', y, w * 1.02, d * 1.02, .0115, 22, .72, fn=lambda p: tuple(f(p, 0)))
    bw, bd = bajo; pon('chest', 'dk', loft([(-.115, bw, bd, .72, 0, 0), (-.03, bw * 1.01, bd * 1.02, .72, 0, 0), (.05, w * 1.0, d * 1.02, .72, 0, 0)], n, fn=lambda p, i: [p[0], p[1] + (.075 * gauss(p[0], .11) if p[2] > 0 and i == 2 else 0), p[2] + (kq * .5 * gauss(p[0], .075) + (.02 if i == 2 else 0) if p[2] > 0 else 0)]), ang=50)
    pon('chest', 'tr', tubo([(x, .052 + (.075 * gauss(x, .11) if zz > 0 else 0), zz + (kq * .5 * gauss(x, .075) + .021 if zz > 0 else 0)) for x, zz in anillo(w * 1.01, d * 1.03, .72, 24)], .009, 5, cerrado=True))
    return z
def gola(y0=.455, y1=.515, w0=.33, w1=.25):
    pon('chest', 'c', cascara(lambda u, v: (-math.sin(u * TAU) * (w0 + (w1 - w0) * v ** .8) / 2, y0 + (y1 - y0) * v + .012 * math.cos(u * TAU), math.cos(u * TAU) * (w0 + (w1 - w0) * v ** .8) / 2 * .86 + .004), 16, 3, .012, cerrada=True), ang=45)
    pon('chest', 'tr', tubo([(math.sin(a) * w1 / 2 * 1.03, y1 + .012 * math.cos(a), math.cos(a) * w1 / 2 * .885 + .004) for a in np.linspace(0, TAU, 17)[:-1]], .0095, 5, cerrado=True))
def nervios(z, amp=1):
    for q in (-1, 1): P = [(q * (.07 + .16 * t) * amp, .405 - .02 * t - .2 * t ** 2.4) for t in np.linspace(0, 1, 6)]; pon('chest', 'c2', tubo([(x, y, z(x, y)) for x, y in P], [.004, .01, .012, .011, .009, .003], 5, ap=(1.1, .8)))
SA = [(.035, .43, .33), (.09, .48, .365), (.18, .525, .405), (.28, .535, .415), (.37, .505, .385), (.44, .4, .31), (.475, .3, .25)]
z = peto('pA', SA); gola(); nervios(z); yunque('chest', 'em', (0, .3, z(0, .3) + .008), .95)
SF = [(.03, .365, .295), (.09, .41, .33), (.18, .485, .39), (.27, .505, .405), (.36, .475, .365), (.44, .37, .29), (.475, .29, .24)]
z = peto('pF', SF, .018, bajo=(.355, .275)); gola(.455, .515, .32, .24); yunque('chest', 'em', (0, .315, z(0, .315) + .008), .78)
for q in (-1, 1): pon('chest', 'tr', tubo([(x, y, z(x, y) + .001) for x, y in [(q * (.2 - .175 * t), .405 - .27 * t ** 1.25) for t in np.linspace(0, 1, 7)]], [.004, .008, .009, .009, .009, .008, .003], 5))
SB = [(.02, .455, .375), (.08, .505, .415), (.17, .54, .435), (.28, .54, .425), (.37, .51, .39), (.44, .41, .32), (.475, .3, .25)]
z = peto('pB', SB, .012, bajo=(.42, .34)); gola(.45, .53, .36, .27); yunque('chest', 'em', (0, .33, z(0, .33) + .009), .9)
for y in (.13, .235): w = np.interp(y, [a[0] for a in SB], [a[1] for a in SB]); d = np.interp(y, [a[0] for a in SB], [a[2] for a in SB]); pon('chest', 'dk', tubo([(x, y, zz + (.012 * gauss(x, .075) if zz > 0 else 0)) for x, zz in anillo(w * 1.01, d * 1.01, .72, 22)], .019, 5, cerrado=True, ap=(.45, 1.1))); [bola('chest', 'tr', (x, y, z(x, y) + .008), .024, .024, .016, 6, 4) for x in (-.18, -.09, 0, .09, .18)]
SV = [(.03, .4, .315), (.09, .45, .35), (.18, .515, .4), (.28, .53, .41), (.37, .5, .38), (.44, .4, .31), (.475, .3, .25)]
z = peto('pV', SV, .04, bajo=(.37, .29)); gola(.45, .56, .34, .27)
for j in range(3):
    for q in (-1, 1): pon('chest', 'tr', tubo([(x, y, z(x, y) + .002) for x, y in [(q * (.03 + .2 * t), .13 + j * .062 + .06 * t ** 1.5) for t in np.linspace(0, 1, 5)]], [.012, .0115, .01, .008, .001], 5))
yunque('chest', 'em', (0, .355, z(0, .355) + .008), .72)

# ---------- hombreras ----------
def lamina(q, r0, y0, esc_=1, a=1.9):
    c = np.array([q * .03, y0, 0]); R = np.array([.152, .135, .178]) * r0 * esc_
    def f(u, v, v0, v1): A = (u - .5) * 2 * a; B = v0 + (v1 - v0) * v; return np.array([c[0] + q * R[0] * math.cos(A) * math.sin(B), c[1] + R[1] * math.cos(B), c[2] + q * R[2] * math.sin(A) * math.sin(B)])
    return f
def hombrera(k, q, capas, nu=12, rema=0, cresta=1):
    h = 'arm' + k
    for i, (r0, y0, v0, v1, rol, tr) in enumerate(capas):
        f = lamina(q, r0, y0); pon(h, rol, cascara(lambda u, v: f(u, v, v0, v1), nu, 5 if v0 < .5 else 3, .014), ang=45)
        if tr: pon(h, 'tr', tubo([f(u, 1, v0, v1) * np.array([1.01, 1, 1.01]) for u in np.linspace(0, 1, nu)], tr, 5))
    if cresta: P = [f(.5, t, v0, v1) + np.array([q * .012, .006, 0]) for t in np.linspace(.05, .86, 6)]; pon(h, 'c2', tubo(P, [.005, .014, .016, .016, .013, .004], 5, ap=(1.2, .9), arriba=(0, 0, 1)))
    for u in ([.2, .5, .8] if rema else []): b = f(u, .84, v0, v1); bola(h, 'tr', b * 1.03, .03, .03, .03, 6, 4)
def cuellera(k, q, alto=.085): pon('arm' + k, 'c', cascara(lambda u, v: (-q * .045 + q * .018 * v * v - q * .012 * math.sin(u * pi), .12 + v * alto * math.sin(u * pi) ** .7, (u - .5) * .25 * (1 - .12 * v)), 8, 3, q * .012), ang=45)
grupo('hA.h'); par(lambda k, q: hombrera(k, q, [(1.02, -.045, .98, 1.55, 'dk', .007), (1.1, .02, .04, 1.5, 'c', .0095)]))
grupo('hB.h'); par(lambda k, q: (hombrera(k, q, [(1.0, -.085, 1.0, 1.6, 'dk', 0), (1.08, -.03, .95, 1.55, 'c', .008), (1.18, .035, .04, 1.5, 'c', .011)], 11, 1, 0), cuellera(k, q, .1)))
grupo('hF.h'); hombrera('L', 1, [(1.0, -.05, .98, 1.55, 'dk', .007), (1.08, .015, .04, 1.5, 'c', .0095)]); hombrera('R', -1, [(.92, .01, .04, 1.45, 'cuero', .0085)], cresta=0)
grupo('hV.h')
def hv(k, q):
    hombrera(k, q, [(1.02, -.045, .98, 1.55, 'dk', .007), (1.1, .02, .04, 1.45, 'c', .009)], cresta=0)
    for z0, L in ((-.07, .12), (.0, .17), (.07, .12)): pon('arm' + k, 'c2', tubo(bezier([(q * .1, .1, z0), (q * .16, .13, z0 * 1.2), (q * .2, .16, z0 * 1.4), (q * (.17 + L * .3), .13 + L, z0 * 1.5)], 6), [.026, .025, .021, .016, .01, .001], 5), ang=40)
par(hv)

# ---------- faldones, capas y mantos ----------
def panel(rol, q, L, w, z, y0=.055, punta=.05, nu=8, nv=6, tr=.0095, fl=.16):
    f = lambda u, v: (q * (u - .5) * w * (1 + fl * v), y0 - L * v - punta * v * (1 - abs(u - .5) * 2), q * (z + .02 * v + .009 * math.sin(u * 9.4 + .6) * v + .02 * math.sin(v * 2.6)))
    pon('hips', rol, cascara(f, nu, nv, .01), ang=60)
    if tr: B = [f(0, v) for v in np.linspace(0, 1, nv)] + [f(u, 1) for u in np.linspace(0, 1, 5)][1:] + [f(1, v) for v in np.linspace(1, 0, nv)][1:]; pon('hips', 'tr', tubo(np.array(B) + np.array([0, 0, q * .006]), tr, 4, ap=(1, .7)))
    return f
grupo('tA.t'); f = panel('tab', 1, .43, .2, .206); panel('tab', -1, .47, .24, .208); yunque('hips', 'tr', (0, -.2, f(.5, .6)[2] + .024), .75, .02, -.05, 0)
grupo('tB.t'); f = panel('tab', 1, .3, .26, .212, punta=.03); panel('tab', -1, .32, .28, .212, punta=.03); yunque('hips', 'tr', (0, -.14, f(.5, .6)[2] + .024), .85, .02, -.05, 0)
for j in range(2): r0, r1, ya = .214 + j * .01, .226 + j * .012, -.06 - j * .085; pon('hips', 'malla', cascara(lambda u, v: (-math.sin(u * TAU) * (r0 + (r1 - r0) * v), ya - .1 * v + .014 * math.cos(u * TAU * 9) * v, math.cos(u * TAU) * (r0 + (r1 - r0) * v) * .8), 18, 2, .008, cerrada=True), ang=35)
def capaL(pref, L, w0=.235, w1=.24, z0=-.182, nu=25, nv=8, on=4.5, rasga=0, cen=1):
    grupo(pref); r = random.Random(5); D = [r.uniform(0, 1) for _ in range(nu)]
    def c(u, v):
        t = v; x = (u - .5) * 2; W = w0 + w1 * t; pl = .008 + .036 * t; o = math.sin(u * on * TAU + .8) * pl; return (x * W, 1.62 - t * L * (1 - rasga * D[min(nu - 1, int(round(u * (nu - 1))))] * smooth(.8, 1, t)) - .03 * abs(x) * (1 - t) ** 3, z0 - .058 * smooth(0, .16, t) - .05 * t + .075 * abs(x) ** 2.4 * (1 - .4 * t) + o)
    f1, f2 = lambda u, v: c(1 - u, v), lambda u, v: np.array(c(u, v)) + np.array([0, 0, .012]); pon('root', 'capa', cascara(f1, nu, nv, .006), ang=80); lig('root', 'capa', cascara(f1, 13, 5, .006), ang=80); pon('root', 'forro', cascara(f2, nu, nv, .004), ang=80); lig('root', 'forro', cascara(f2, 13, 5, .004), ang=80)
    if cen:
        f3 = lambda u, v: np.array(c(1 - u, .93 + .055 * v)) + np.array([0, 0, -.0095]); pon('root', 'tr', cascara(f3, nu, 2, .006), ang=80); lig('root', 'tr', cascara(lambda u, v: np.array(f3(u, v)) + [0, 0, -.006], 13, 2, .006), ang=80)
        for u0, u1 in ((.012, .055), (.945, .988)): f4 = lambda u, v: np.array(c(1 - (u0 + (u1 - u0) * u), .03 + .955 * v)) + np.array([0, 0, -.0095]); pon('root', 'tr', cascara(f4, 2, nv, .006), ang=80); lig('root', 'tr', cascara(lambda u, v: np.array(f4(u, v)) + [0, 0, -.006], 2, 5, .006), ang=80)
    pon('chest', 'capa', tubo([(math.sin(a) * .225, .47 + .012 * math.sin(a * 7), -.05 - math.cos(a) * .15) for a in np.linspace(-1.35, 1.35, 11)], [.022] + [.042] * 9 + [.022], 7, ap=(1, .9)), ang=70)
capaL('capaA', 1.1); capaL('capaV', 1.14, w1=.27, rasga=.22, cen=0, on=5.5); capaL('capaG', 1.22, w0=.27, w1=.3)
# media capa de Ysolde, prendida al hombro izquierdo
grupo('capaY')
def cy(u, v): x = -.06 + u * .36; t = v; o = math.sin(u * 3.2 * TAU) * (.006 + .03 * t); return (x + .05 * t * (u + .2), 1.6 - t * .82 - .05 * (u - .3) ** 2 - .12 * t * (1 - u), -.18 - .055 * smooth(0, .2, t) - .04 * t + .1 * max(0, u - .55) ** 1.5 * 2 + o)
pon('root', 'capa', cascara(lambda u, v: cy(1 - u, v), 15, 7, .006), ang=80); pon('root', 'forro', cascara(lambda u, v: np.array(cy(u, v)) + np.array([0, 0, .012]), 15, 7, .004), ang=80); pon('root', 'tr', cascara(lambda u, v: np.array(cy(1 - u, .92 + .06 * v)) + np.array([0, 0, -.0095]), 15, 2, .006), ang=80)
grupo('xY.b')  # pañuelo al cuello y broche
pon('chest', 'tela', tubo([(math.sin(a) * .16, .49 + .022 * math.cos(a) + .008 * math.sin(a * 4 + 1), math.cos(a) * .136) for a in np.linspace(0, TAU, 19)[:-1]], [.036 + .007 * math.sin(i * 1.9) for i in range(18)], 7, cerrado=True, ap=(.85, 1.05)), ang=70); bola('chest', 'tr', (.15, .455, .125), .06, .06, .03, 8, 5)
def pelaje(h, capas, seed=2):
    # capas de piel: anillos abombados con el borde en mechones desiguales
    for ci, (rx, rz, y0, y1, ab, n, cz) in enumerate(capas):
        rr = random.Random(seed + ci); D = [rr.uniform(.35, 1) for _ in range(n)]; G_ = [rr.uniform(-.3, .3) for _ in range(n)]
        def f(u, v):
            k = u * n; i = int(k + 1e-6) % n; t = (k + 1e-6) % 1; punta = 1 - abs(t * 2 - 1); a = u * TAU + G_[i] * punta * v * TAU / n; b = 1 + ab * math.sin(min(1, v * 1.15) * pi * .75) + .05 * punta * math.sin(v * pi); L = (y0 - y1) * (.72 + .5 * D[i] * punta)
            return (-math.sin(a) * rx * b, y0 - L * v ** 1.1, math.cos(a) * rz * b + cz)
        pon(h, 'piel' if ci % 2 == 0 else 'piel2', cascara(f, n * 2, 4, .014, cerrada=True), ang=48)
grupo('xP.piel'); pelaje('chest', [(.2, .155, .49, .3, .55, 15, -.01), (.165, .13, .53, .385, .55, 13, -.008), (.135, .112, .555, .45, .5, 11, -.004)])
grupo('xM.manto')  # manto de viaje de Marten
def mt(u, v): a = u * TAU; r = .15 + .185 * v ** .75; return (-math.sin(a) * r * 1.12, .53 - .165 * v ** 1.5 - .035 * v * math.cos(a) + .012 * math.sin(a * 6) * v - .03 * v * (int(u * 18 + .5) % 2), math.cos(a) * r * .8 - .005)
pon('chest', 'tela', cascara(mt, 18, 5, .012, cerrada=True), ang=60); pon('chest', 'tela', tubo([(math.sin(a) * .148, .535 + .012 * math.cos(a), math.cos(a) * .124) for a in np.linspace(0, TAU, 15)[:-1]], .034, 6, cerrado=True), ang=70); bola('chest', 'tr', (0, .475, .185), .055, .055, .03, 8, 5)
grupo('xB.cuerno')  # Brann: cinturón ancho y cuerno
pon('hips', 'cuero2', cascara(lambda u, v: (-math.sin(u * TAU) * .228, .115 - .075 * v, math.cos(u * TAU) * .182), 18, 2, .016, cerrada=True), ang=45); V, F = prisma([(0, .055), (.05, .035), (.06, -.02), (0, -.06), (-.06, -.02), (-.05, .035)], .026); pon('hips', 'tr', (mov(V, 0, .078, .212), F), bisel=.008)
pon('hips', 'hueso', tubo(bezier([(.2, .06, .06), (.27, -.03, .07), (.27, -.14, .04), (.21, -.17, -.02)], 7), [.034, .034, .03, .025, .018, .012, .002], 6), ang=50); pon('hips', 'tr', tubo([(.2 + .0 + math.sin(a) * .036, .055 + math.cos(a) * .012, .06 + math.cos(a) * .036) for a in np.linspace(0, TAU, 9)[:-1]], .009, 4, cerrado=True))

# ---------- escudos ----------
def cont2(tp, s=1):
    if tp == 'A': L = [(0, .33), (-.15, .335), (-.27, .355), (-.285, .1), (-.24, -.17), (-.12, -.34), (0, -.42)]
    if tp == 'V': L = [(0, .25), (-.12, .3), (-.27, .44), (-.25, .2), (-.3, .02), (-.2, -.16), (-.13, -.36), (0, -.52)]
    if tp == 'B': L = [(math.sin(a) * -.36, .04 + math.cos(a) * .36) for a in np.linspace(0, pi, 11)]
    return [(z * s, (y - .04) * s + .04) for z, y in L + [(-z, y) for z, y in L[1:-1]][::-1]]
def escudoL(tp, bor='c2'):
    grupo('e' + tp + '.e'); cu = (lambda z, y: .135 - .75 * z * z - .12 * y * y) if tp != 'B' else (lambda z, y: .14 - .55 * (z * z + (y - .04) ** 2))
    def tab(s, g, x0, rol):
        C = cont2(tp, s); n = len(C); V, F = [], []; ce = .04; nr = 3
        for off in (x0, x0 + g):
            for r in range(nr): k = 1 - r / nr; V += [[cu(z * k, (y - ce) * k + ce) + off, (y - ce) * k + ce, z * k] for z, y in C]
            V.append([cu(0, ce) + off, ce, 0])
        m = nr * n + 1
        for c in (0, 1):
            o = c * m; d = 1 if c else -1; F += [[o + r * n + i, o + r * n + (i + 1) % n, o + (r + 1) * n + (i + 1) % n, o + (r + 1) * n + i][::d] for r in range(nr - 1) for i in range(n)] + [[o + (nr - 1) * n + i, o + (nr - 1) * n + (i + 1) % n, o + m - 1][::d] for i in range(n)]
        F += [[i, (i + 1) % n, m + (i + 1) % n, m + i] for i in range(n)]; pon('handL', rol, (V, F), ang=40)
    tab(1, .02, 0, 'dk'); tab(.84, .014, .016, 'c'); C = cont2(tp); pon('handL', bor, tubo([(cu(z, y) + .012, y, z) for z, y in C], .021, 6, cerrado=True, ap=(1, .85), arriba=(1, 0, 0)), ang=50)
    if tp != 'V': C = cont2(tp, .855); pon('handL', 'tr', tubo([(cu(z, y) + .027, y, z) for z, y in C], .0095, 4, cerrado=True, arriba=(1, 0, 0)))
    yc = .05; R = {'A': ((0, .09, .23, .034), (pi, .09, .33, .038), (pi / 2, .09, .2, .032), (-pi / 2, .09, .2, .032)), 'V': ((0, .07, .17, .04), (pi, .07, .42, .044), (2.2, .07, .2, .03), (-2.2, .07, .2, .03)), 'B': tuple((i * pi / 3, .12, .26, .034) for i in range(6))}[tp]
    for a0, l0, l1, w in R:
        pol = [(0, l0), (w * .5, l0 + (l1 - l0) * .25), (0, l1), (-w * .5, l0 + (l1 - l0) * .25)]; V, F = prisma(pol, .022, 'zy'); c, s = math.cos(a0), math.sin(a0); V = np.array([[x, y * c - z * s, y * s + z * c] for x, y, z in V]); V[:, 1] += yc; V[:, 0] += [cu(z, y) + .03 for _, y, z in V]; pon('handL', 'em', (V, F), luz=1.3)
    bx = cu(0, yc) + .026; ra = .125 if tp == 'B' else .088; V, F = torno([(0, ra), (.014, ra), (.026, ra * .78), (.04, ra * .55)], 14, 'x'); pon('handL', 'tr', (mov(V, bx, yc, 0), F), ang=32); V, F = torno([(0, ra * .52), (.02, ra * .44), (.036, .008)], 9, 'x'); pon('handL', 'em', (mov(V, bx + .036, yc, 0), F), ang=30, luz=1.6)
    if tp == 'B':
        for i in range(8): a = i / 8 * TAU + .26; z, y = math.sin(a) * .33, .04 + math.cos(a) * .33; bola('handL', 'tr', (cu(z, y) + .03, y, z), .02, .03, .03, 6, 4)
    if tp == 'V':
        for q in (-1, 1): pon('handL', 'c2', tubo([(.09, .36, q * .24), (.1, .44, q * .28), (.12, .54, q * .27)], [.026, .018, .001], 5))
    pon('handL', 'cuero', tubo(bezier([(.1, .02, -.14), (-.03, .02, -.13), (-.03, .02, .1), (.1, .02, .14)], 6), .02, 4, ap=(.35, 1.5)))
escudoL('A'); escudoL('B'); escudoL('V')

# ---------- martillos ----------
def martilloL(tp):
    grupo('m' + tp + '.m'); V, F = torno([(-.24, .028), (-.05, .031), (.3, .032), (.7, .034)], 8, 'z'); pon('handR', 'madera', (zt(V), F))
    for z in (-.18, .21, .56) if tp == 'A' else (-.18, .18, .3, .56): V, F = torno([(-.018, .036), (0, .05), (.018, .036)], 8, 'z'); pon('handR', 'met', (mov(V, 0, Y, z), F), ang=30)
    P = [(math.cos(t * TAU * 6) * .034, Y + math.sin(t * TAU * 6) * .034, -.15 + .33 * t) for t in np.linspace(0, 1, 37)]; pon('handR', 'cuero', tubo(P, .017, 4, ap=(1.5, .55), arriba=(0, 0, 1)), ang=60); bola('handR', 'tr', (0, Y, -.25), .075, .075, .07, 8, 5)
    V, F = loft([(.6, .085, .085, .6, 0, 0), (.7, .15, .15, .5, 0, 0), (.74, .17, .17, .45, 0, 0)], 8); V = np.array(V)[:, [0, 2, 1]]; pon('handR', 'dk', (zt(V), F), ang=35)
    B = (lambda s, r, q=1, **k: bloque([(y, w * (1.14 if tp == 'B' else 1), c) for y, w, c in s], r, q, **k)); B([(-.17, .1, .03), (.17, .1, .03)], 'dk')
    for q in (-1, 1):
        B([(.12, .118, .035), (.15, .122, .036)], 'met', q); B([(.15, .114, .034), (.172, .114, .034)], 'g', q, luz=1.6); B([(.168, .124, .036), (.195, .148, .04), (.28, .156, .042), (.31, .126, .034)], 'st', q); B([(.305, .1, .026), (.318, .096, .026)], 'dk', q)
        V, F = prisma([(x * .82, y * .82) for x, y in YU], .016, 'zy'); pon('handR', 'g', (mov(V * np.array([1, 1, -1]), q * (.104 if tp == 'A' else .118), Y, ZC), F), luz=1.9)
        if tp == 'B':
            B([(.225, .163, .045), (.262, .167, .046)], 'tr', q)
            for x in (-1, 1):
                for z in (-1, 1): bola('handR', 'met', (x * .155, Y + q * .243, ZC + z * .155), .04, .04, .04, 6, 4)
    V, F = torno([(.1, .07), (.135, .04), (.2, .004)], 6, 'z'); pon('handR', 'tr', (mov(V, 0, Y, ZC), F), ang=25)
martilloL('A'); martilloL('B')
grupo('kC.casco')  # casco de la guardia
ca = lambda u, v, k=1: CC_ + np.array([.158, .168, .172]) * k * (lambda a, e: np.array([-math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]))(u * TAU, 1.53 - 1.38 * v)
CC_ = np.array([0, .235, .0])
pon('head', 'c', cascara(lambda u, v: ca(u, v, 1 + .05 * gauss(((u + .5) % 1) - .5, .035)), 20, 6, .012, cerrada=True), ang=50); pon('head', 'tr', tubo([ca(u, .97, 1.05) for u in np.linspace(0, 1, 21)[:-1]], .013, 5, cerrado=True)); V, F = prisma([(-.016, .07), (.016, .07), (.02, -.045), (0, -.065), (-.02, -.045)], .016); pon('head', 'tr', (rot(V, rx=.05) + np.array([0, .235, .188]), F), bisel=.004)
for q in (-1, 1): V, F = prisma([(-.05, .06), (.045, .06), (.05, -.02), (.02, -.1), (-.03, -.06)], .014, 'zy'); pon('head', 'dk', (rot(V, rz=q * .08) + np.array([q * .158, .2, -.0]), F), bisel=.004)
pon('head', 'pluma', cascara(lambda u, v: (0.0 + .001, .39 + .09 * v * math.sin(u * pi) ** .5 + .03 * math.sin(u * pi) - .06 * u * u, .13 - .36 * u - .03 * v), 9, 3, .05), ang=50)

# ==================== ACTO II, para Gareth ====================
def roca(h, rol, c, s, seed, n=13, r=None, bis=.007):
    rr = np.random.RandomState(seed); P = rr.normal(size=(n, 3)); P /= np.abs(P).max(1)[:, None] ** .75 * np.linalg.norm(P, axis=1)[:, None] ** .25; P = P * np.array(s) / 2; bm = bmesh.new(); [bm.verts.new(p) for p in P]; o = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.verts.index_update(); bm.verts.ensure_lookup_table(); V = np.array([v.co for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); V = rot(V, *(r or (0, 0, 0))) + np.array(c); pon(h, rol, (V, F), bisel=bis, ang=16, lim=14)
def hoja(h, rol, c, L, w, rx, ry, rz=0): V, F = prisma([(0, 0), (w * .5, L * .3), (w * .42, L * .62), (0, L), (-w * .42, L * .62), (-w * .5, L * .3)], .008); V = np.array(V, float); V[:, 2] += -.35 * V[:, 1] ** 2 / L + .25 * np.abs(V[:, 0]); V = rot(rot(V, rx=rx), ry=ry) if not rz else rot(rot(rot(V, rz=rz), rx=rx), ry=ry); pon(h, rol, (V + np.array(c), F), ang=30)
def cristal(h, rol, c, L, w, rx=0, rz=0, luz=1.2, ry=0): V, F = torno([(0, w * .7), (L * .2, w), (L * .75, w * .75), (L, .001)], 5); pon(h, rol, (rot(V, rx, ry, rz) + np.array(c), F), ang=15, luz=luz)
# --- Corteza del astado: placas de madera, astas y hojas
grupo('gC.p'); z = fondo(PT)
r = random.Random(3)
for i in range(7):
    x = (i - 3) * .068; y0, y1 = .02 + abs(i - 3) * .022 + r.uniform(-.02, .01), .43 - abs(i - 3) * .026; w = .044; pol = [(-w, 0), (-w * .3, -.03), (w * .2, .008), (w * .7, -.025), (w, .01), (w * .86, (y1 - y0) * .5), (w, y1 - y0 - .01), (w * .3, y1 - y0 + .018), (-w * .6, y1 - y0 - .006), (-w, y1 - y0 - .02), (-w * .84, (y1 - y0) * .45)]
    V, F = prisma(pol, .03); V = np.array(V); V[:, 1] += y0; V[:, 0] += x; V[:, 2] += [z(max(-.24, min(.24, a)), b) + (.012 if i % 2 else .004) for a, b in V[:, :2]]; pon('chest', 'cor' if i % 2 else 'cor2', (V, F), bisel=.008, ang=35)
for q in (-1, 1): pon('chest', 'rama', tubo([(q * (.21 - .2 * t), .41 - .3 * t + .05 * math.sin(t * 5), z(q * (.21 - .2 * t), .41 - .3 * t) + .034) for t in np.linspace(0, 1, 8)], [.013, .017, .016, .017, .015, .014, .011, .004], 5))
pon('chest', 'rama', tubo([(math.sin(a) * .05, .3 + math.cos(a) * .056, z(0, .3) + .034) for a in np.linspace(0, TAU, 11)[:-1]], .015, 5, cerrado=True, arriba=(0, 0, 1))); cristal('chest', 'gema', (0, .262, z(0, .3) + .034), .078, .026, luz=1.5)
def hc(k, q):
    h = 'arm' + k
    for i, (r0, y0, v0, v1) in enumerate(((1.06, -.05, .95, 1.62), (1.16, .0, .7, 1.45), (1.24, .04, .04, 1.25))): f = lamina(q, r0, y0); den = [((j * 5 + i * 3) % 4) * .07 for j in range(15)]; pon(h, 'cor' if i % 2 else 'cor2', cascara(lambda u, v: f(u, v, v0, v1 + den[int(round(u * 14))] * v), 15, 4 if i == 2 else 3, .02), ang=28)
    for (z0, L, gi) in ((.03, .3, .25), (-.06, .24, -.15)):
        P = bezier([(q * .07, .14, z0), (q * .16, .22, z0 + gi * .1), (q * .24, .24, z0 + gi * .3), (q * .21, .2 + L, z0 + gi * .35)], 7); pon(h, 'asta', tubo(P, [.024, .023, .021, .018, .014, .009, .001], 6), ang=60)
        for t, dx, dy in ((3, .07, .06), (4, .02, .1)): b = P[t]; pon(h, 'asta', tubo([b, b + np.array([q * dx * .6, dy * .4, gi * .06]), b + np.array([q * dx * .9, dy * 1.2, gi * .1])], [.015, .011, .001], 5), ang=60)
    for j in range(7): a = j * .9; hoja(h, 'hoja' if j % 2 else 'hoja2', (q * (.03 + .05 * math.cos(a)), .155 - .02 * (j % 3), .07 * math.sin(a * 1.3)), .1 + .02 * (j % 3), .055, 1.15 + .3 * (j % 2), a + 1.57 * q)
    f_ = 'fore' + k
    for j in range(5): a = j / 5 * TAU; V, F = prisma([(-.045, .0), (-.02, .03), (.02, .012), (.045, .025), (.04, -.13), (.01, -.16), (-.02, -.135), (-.045, -.15)], .022); pon(f_, 'cor' if j % 2 else 'cor2', (rot(mov(V, 0, -.075, .084), ry=a), F), bisel=.006, ang=35)
par(hc)
for i, a in enumerate(np.linspace(-1.9, 1.9, 9)): hoja('hips', 'hoja' if i % 2 else 'hoja2', (math.sin(a) * .235, .05, math.cos(a) * .19 + (.02 if abs(a) < .5 else 0)), .15, .08, pi - .22, a)
# --- Piedra de la cantera: losas, musgo y cristales
grupo('gM.p')
for i, (x, y, w, hh, s) in enumerate(((-.115, .31, .23, .2, 1), (.12, .325, .22, .18, 5), (-.09, .14, .2, .17, 9), (.1, .15, .21, .19, 12), (0, .43, .2, .09, 21))): roca('chest', 'pie' if i % 2 else 'pie2', (x, y, z(x, y) - .012), (w, hh, .1), s, 16)
for i, (x, y) in enumerate(((-.13, .3), (.13, .3), (0, .16))): roca('chest', 'pie2' if i % 2 else 'pie', (x, y, -.158), (.24, .2, .07), 30 + i, 16)
cristal('chest', 'gema', (.0, .19, z(0, .25) + .02), .15, .036, luz=1.3); cristal('chest', 'gema', (-.04, .2, z(0, .25) + .012), .1, .024, rz=.4, luz=1.1); cristal('chest', 'gema', (.04, .2, z(0, .25) + .012), .09, .022, rz=-.45, luz=1.1)
def hm(k, q):
    h = 'arm' + k; roca(h, 'pie', (q * .055, .045, 0), (.29, .22, .33), 41 if q > 0 else 47, 22, (0, 0, -q * .25)); roca(h, 'pie2', (q * .1, -.06, .02), (.2, .15, .29), 53 + q, 16, (0, 0, -q * .35)); roca(h, 'pie2', (q * .02, .14, -.06), (.17, .11, .17), 61 + q, 13)
    for x, y, z0, s in ((.02, .16, .05, .17), (.09, .13, -.02, .13), (-.01, .15, -.02, .12)): V, F = esfera(s, .055, s * 1.05, 8, 5); pon(h, 'musgo', (np.array(V) * (1 + .12 * np.sin(np.array(V)[:, :1] * 90)) + np.array([q * x, y, z0]), F), ang=60)
    cristal(h, 'gema', (q * .1, .1, -.07), .15, .024, rz=-q * .7, rx=-.3, luz=.9); cristal(h, 'gema', (q * .07, .12, -.1), .11, .02, rz=-q * .3, rx=-.5, luz=.9)
    f_ = 'fore' + k; [roca(f_, 'pie' if j % 2 else 'pie2', (math.sin(a) * .068, -.13 - .012 * (j % 2), math.cos(a) * .072), (.11, .19, .07), 71 + j + (9 if q > 0 else 0), 13, (0, a, 0)) for j, a in enumerate(np.linspace(0, TAU, 6)[:-1])]
    s = 'sh' + k; roca(s, 'pie', (0, -.17, .072), (.13, .2, .07), 91 + q, 14); roca(s, 'pie2', (0, .0, .085), (.12, .11, .07), 95 + q, 12)
par(hm)
# --- Bruma: capucha con caída, manto en puntas y velo
grupo('gB.cap')
def cap(u, v):
    a = (u - .5) * 2 * 2.42; e = 1.5 - v * 2.25; b = abs(a) / 2.42; r = np.array([.182, .196, .198]) * (1 + .08 * v); at = max(0, -math.cos(a + pi)) ; p = np.array([0, .215, -.028]) + r * np.array([math.sin(a + pi) * math.cos(e), math.sin(e), math.cos(a + pi) * math.cos(e)]); bk = max(0, math.cos(a)) ; return p + np.array([0, .02 * bk * (1 - v), -(.09 * bk * math.exp(-((v - .22) / .2) ** 2))])
pon('head', 'capu', cascara(cap, 23, 9, .013), ang=75); B = [cap(0, v) for v in np.linspace(0.02, 1, 8)][::-1] + [cap(1, v) for v in np.linspace(0.02, 1, 8)]; pon('head', 'tr', tubo(B, .012, 5, ap=(1.2, .8)))
grupo('gB.p')
for j, (r0, r1, ya, yb, n, rol) in enumerate(((.2, .355, .5, .2, 9, 'capu2'), (.15, .31, .545, .3, 9, 'capu'))):
    f = lambda u, v: (lambda a, r, d: (-math.sin(a) * r * 1.02, ya + (yb - ya) * v ** 1.4 - .06 * v * v * d, math.cos(a) * r * .8 - .005))(u * TAU, r0 + (r1 - r0) * v ** .7, abs(((u * n) % 1) * 2 - 1)); pon('chest', rol, cascara(f, 36, 4, .011, cerrada=True), ang=60); pon('chest', 'tr', tubo([f(u, 1) for u in np.linspace(0, 1, 37)[:-1]], .0085, 4, cerrado=True))
pon('chest', 'tr', tubo([(math.sin(a) * .062, .39 + math.cos(a) * .062, .262) for a in np.linspace(0, TAU, 13)[:-1]], .011, 5, cerrado=True, arriba=(0, 0, 1))); cristal('chest', 'gema', (0, .345, .262), .095, .03, luz=1.6)
for x, L in ((-.045, .07), (0, .1), (.045, .07)): V, F = torno([(0, .001), (-L * .75, .013), (-L, .001)], 5); pon('chest', 'gema', (mov(V, x, .33, .268), F), luz=1.1, ang=20)
for i, a in enumerate(np.linspace(.7, TAU - .7, 9)): L = .3 + .07 * (i % 2); V, F = prisma([(-.05, 0), (.05, 0), (.062, -L * .7), (0, -L), (-.062, -L * .7)], .01); pon('hips', 'capu2' if i % 2 else 'capu', (rot(rot(V, rx=-.1), ry=a) + np.array([math.sin(a) * .262, .045, math.cos(a) * .212]), F), ang=30)
# --- Luna: piel de lobo, garras y media luna
grupo('gL.p'); pelaje('chest', [(.225, .165, .475, .27, .62, 17, -.012), (.19, .145, .515, .345, .6, 15, -.01), (.15, .12, .55, .425, .55, 12, -.005)], 5)
par(lambda k, q: (pelaje('fore' + k, [(.066, .07, .02, -.085, .45, 9, 0), (.06, .064, .045, -.03, .45, 8, 0)], 8), pelaje('sh' + k, [(.066, .072, -.25, -.36, .4, 9, -.002)], 11)))
P = [(math.sin(a) * .075 - .0, .225 + math.cos(a) * .075) for a in np.linspace(-2.45, 2.45, 13)]; pol = P + [(math.sin(a) * .058, .243 + math.cos(a) * .054) for a in np.linspace(2.3, -2.3, 11)]; V, F = prisma(pol, .022); pon('chest', 'luna', (mov(rot(mov(V, 0, -.225, 0), rz=pi), 0, .165, z(0, .17) + .014), F), luz=1.1)
for i in range(-3, 4):
    if i: x = i * .05; y = .345 - .013 * (3 - abs(i)) ; pon('chest', 'garra', tubo([(x, y, z(x, y) + .03), (x * .98, y - .045, z(x, y) + .038), (x * .9, y - .085, z(x, y) + .022)], [.014, .011, .001], 5), ang=60)

# ---------- la armadura de la Corte: el mismo corte, sin yunque ----------
z = peto('pL', SF, .018, bajo=(.355, .275)); gola(.455, .515, .32, .24)
for q in (-1, 1): pon('chest', 'tr', tubo([(x, y, z(x, y) + .001) for x, y in [(q * (.2 - .175 * t), .405 - .27 * t ** 1.25) for t in np.linspace(0, 1, 7)]], [.004, .008, .009, .009, .009, .008, .003], 5))
grupo('tL.t'); f = panel('tab', 1, .43, .2, .206); panel('tab', -1, .47, .24, .208)
zt = f(.5, .6)[2] + .022; pon('hips', 'tr', tubo([(0, -.1, zt - .012), (0, -.15, zt - .004), (0, -.19, zt), (0, -.225, zt), (0, -.25, zt)], [.003, .014, .027, .03, .006], 8, ap=(1, .45)), ang=60)
