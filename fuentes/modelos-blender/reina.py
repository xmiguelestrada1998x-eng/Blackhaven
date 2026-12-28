# ==================== LA REINA CARMESÍ ==================== vestido de pétalos, costillas de oro (la copia dorada del pecho del Primero), abanico de ala y corona de espinas
RR = [(0,0,0),(0,1.2,0),(0,1.4,0),(0,1.96,0),(-.235,1.79,0),(-.235,1.47,0),(-.235,1.17,0),(.235,1.79,0),(.235,1.47,0),(.235,1.17,0),(-.11,1.17,0),(-.11,.63,0),(.11,1.17,0),(.11,.63,0),(0,1.85,-.2),(0,1.45,-.2),(0,1.05,-.2),(0,1.22,-.12),(0,2.219,.15),(0,2.045,.148),(0,2.03,.08),(-.07,2.232,.163),(.07,2.232,.163)]
RESTR = [np.array(r, float) for r in RR]
grupo('re.p')
SQ = [(-.24, .3, .225), (-.16, .235, .185), (-.07, .205, .165), (.02, .225, .185), (.11, .28, .24), (.18, .31, .262), (.25, .315, .245), (.3, .3, .215)]; ZQ = zt(SQ)
tor('chest', 'tela2', [(a, b, c, .88, 0, 0) for a, b, c in SQ], 20); pon('chest', 'skin', loft([(.24, .28, .19, .9, 0, -.005), (.32, .31, .185, .85, 0, -.012), (.385, .25, .15, .85, 0, -.012), (.42, .125, .125, 1, 0, -.004), (.5, .104, .11, 1, 0, .0), (.62, .1, .108, 1, 0, .008)], 16), ang=75)
# borde del escote en pico y gargantilla
pon('chest', 'tr', tubo([(-sn(a) * .152, .3 + .035 * abs(sn(a)) - .055 * max(0, cs(a)) ** 6 + .02 * cs(3 * a) ** 2, cs(a) * .112 + .002) for a in lin(0, TAU, 25)[:-1]], .011, 4, cerrado=True), ang=80)
tor('chest', 'ne', [(.452, .132, .138, 1, 0, .003), (.52, .124, .132, 1, 0, .005)], 14); [aro('chest', 'tr', y, .134, .14, .006, 14, cz=.003) for y in (.455, .517)]; V, F = torno([(-.05, .002), (-.008, .026), (.03, .002)], 6); pon('chest', 'lu', (np.array(V) * [1, 1, .6] + [0, .445, .08], F), ang=20, luz=0.67)
# costillas de oro que abrazan el corsé, y la piedra en el centro
for i in range(5):
    y = .215 - i * .078; w = np.interp(y, [s[0] for s in SQ], [s[1] for s in SQ]) / 2; d = np.interp(y, [s[0] for s in SQ], [s[2] for s in SQ]) / 2
    for q in (-1, 1):
        P = [(q * sn(a) * (w + .012), y + .05 * (a / 1.9) - .045 * (1 - a / 1.9) ** 2, cs(a) * (d + .013) if a < 1.5 else cs(a) * (d + .01)) for a in lin(.2 + .05 * i, 2.1, 8)]
        pon('chest', 'tr', tubo(P, [.004, .013, .016, .0165, .016, .014, .01, .004], 5, ap=(1, .8)), ang=65)
V, F = torno([(-.085, .003), (-.01, .042), (.05, .003)], 7); pon('chest', 'lu', (np.array(V) * [1, 1, .55] + [0, .125, ZQ(0, .125) + .006], F), ang=20, luz=0.80); pon('chest', 'tr', tubo([(sn(a) * .05, .118 + cs(a) * .082, ZQ(0, .118) + .008) for a in lin(0, TAU, 13)[:-1]], .0095, 4, cerrado=True), ang=80)
# vestido: fondo negro con sangre que chorrea y tres hileras de pétalos
f = fal('ne', 1.3, .135, .5, 11, .05, y0=.1, nu=30, nv=5, cola=.1); franja(f, 'tr', .968, .99, 30)
for i, (u, v0, v1) in enumerate(((0, .2, .82), (.028, .24, .56), (-.03, .22, .68), (.056, .3, .74), (-.06, .3, .5))): P = [np.array(f(u % 1 * 1.0, v, .012)) for v in lin(v0, v1, 5)]; pon('hips', 'lu', tubo(P, [.004, .009, .009, .013, .003], 4, ap=(1, .6)), ang=80, luz=0.46)
def petalo(a0, wa, L, r0, r1, rol, y0, tr=1, p=.8, nu=7, nv=6, cola=0, ab=.03):
    def g(u, v, d=0):
        s = (u - .5) * 2; k = wa * (.62 + .62 * sn(min(1, v * 1.25) * pi * .55)) * (1 - max(0, (v - .55) / .45) ** 2.2 * .97); a = a0 + s * k; r = r0 + (r1 - r0) * v ** p + d + ab * v * (1 - s * s) + .035 * v ** 5
        return np.array([-sn(a) * r, y0 - L * v + .045 * v * s * s, cs(a) * r * .86 - cola * v ** 2 * max(0, -cs(a)) ** 2])
    pon('hips', rol, cascara(g, nu, nv, .009), ang=65); lig('hips', rol, cascara(g, 4, 4, .009), ang=65)
    if tr:
        def B(n, e): return [g(0, v, .006) for v in lin(.12, 1, n)][:-1] + [g(.5, 1.0, .006) + np.array([0, -.012, 0])] + [g(1, v, .006) for v in lin(1, .12, n)][1:]
        pon('hips', 'tr', tubo(B(7, 0), .0085, 4, ap=(1, .8)), ang=80); lig('hips', 'tr', tubo(B(4, 0), .011, 3, ap=(1, .8)), ang=80)
for i in range(7): petalo(.62 + i * (TAU - 1.24) / 6, .4, 1.22, .15, .56, 'tela' if i % 2 else 'tela2', .1, cola=.34, nv=6)
for i in range(6): petalo(.5 + i * (TAU - 1.0) / 5, .44, .82, .165, .47, 'tela2' if i % 2 else 'tela', .11, cola=.12, nv=5, nu=6)
for i in range(6): petalo(.36 + i * (TAU - .72) / 5, .42, .42, .172, .36, 'sa', .12, nv=5, nu=6, p=.65)
# cinturón de cadena con rosa
tor('hips', 'ne', [(.05, .31, .235, .88, 0, 0), (.09, .298, .226, .88, 0, 0), (.13, .27, .208, .88, 0, 0)], 18); [aro('hips', 'tr', y, w, d, .009, 18) for y, w, d in ((.05, .316, .24), (.13, .276, .213))]
def rosa(h, c, s, n=(0, 0, 1), rol='sa'):
    n = np.array(n, float); n /= np.linalg.norm(n); e1 = np.cross([0, 1, 0], n); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); c = np.array(c, float)
    for k, m, r, z in ((0, 5, 1, 0), (.6, 4, .66, .16)):
        for i in range(m): a = k + i * TAU / m; d = e1 * cs(a) + e2 * sn(a); t = -e1 * sn(a) + e2 * cs(a); pon(h, rol, tubo([c + n * z * s, c + d * r * .55 * s + n * (z + .22) * s, c + d * r * s + n * (z + .16) * s], [.18 * s * r, .5 * s * r, .16 * s * r], 5, ap=(1, .3), arriba=n), ang=60)
    V, F = esfera(.42 * s, .42 * s, .42 * s, 7, 5); pon(h, 'lu', (np.array(V) + c + n * .36 * s, F), ang=80, luz=0.50)
rosa('hips', (0, .085, .118), .072); [tira('hips', 'tr', [(q * .05, .07, .125), (q * .1, .0, .16), (q * .085, -.13, .2), (q * .02, -.2, .232)], .012, .008) for q in (-1, 1)]
def re_(k, q):
    a, fo, h = 'arm' + k, 'fore' + k, 'hand' + k
    pon(a, 'tela2', loft([(.06, .09, .1, .9, 0, 0), (.02, .13, .14, .88, 0, 0), (-.1, .125, .132, .88, 0, 0), (-.22, .105, .112, .88, 0, 0), (-.34, .092, .098, .88, 0, 0)], 11), ang=70); aro(a, 'tr', -.2, .117, .122, .009, 11); aro(a, 'tr', -.24, .112, .117, .006, 11)
    # hombro: tres hojas filosas como un ala recogida
    for i, (L, up, bk) in enumerate(((.34, .2, -.02), (.29, .06, .0), (.22, -.06, .03))):
        def g(u, v, d=0, L=L, up=up, bk=bk, i=i): s = (u - .5) * 2; w = (.115 - .012 * i) * (1 - v) ** .75; x = -.05 + (L + .05) * v; return (q * x, .075 - i * .045 + up * v ** 1.7 + .05 * sn(v * pi) - .055 * s * s * (1 - v), s * w + bk * v * 3 - .01)
        pon(a, 'ne' if i % 2 else 'tela', cascara((lambda u, v: g(1 - u, v)) if q < 0 else g, 6, 5, .01), ang=55); pon(a, 'tr', tubo([g(0, v, 0) for v in lin(0, 1, 5)][:-1] + [g(.5, 1)] + [g(1, v) for v in lin(1, 0, 5)][1:], .0075, 4), ang=80)
    manga(k, q, 'tela', 'sa', 'tr', .17, .3, .34, .02, 7, .06, 18); aro(fo, 'tr', -.02, .13, .136, .009, 12); mano(k, q, 'ne', puno=k == 'R'); aro(h, 'tr', .035, .086, .096, .008, 9)
    if k == 'L':
        for i, z in enumerate((-.04, -.013, .014, .04)): l = (.075, .092, .096, .08)[i]; pon(h, 'tr', tubo([(q * .001, -.035 - l * .72, z * 1.09), (-q * .012, -.035 - l * 1.05, z * 1.1), (-q * .045, -.035 - l * 1.05 - .075, z * 1.2)], [.0195, .016, .001], 5), ang=60)
        pon(h, 'tr', tubo([(-q * .036, -.065, .062), (-q * .02, -.1, .054), (q * .005, -.145, .05)], [.02, .015, .001], 5), ang=60)
    bota(k, q, 'ne', -.3, -.61, W=.8)
par(re_)
grupo('re.pelo')
def ce_(u, v): a = u * TAU; fr = max(0, cs(a)); pico = .055 * gauss(((a + pi) % TAU) - pi, .16); r = .17 + .005 * cs(20 * a) * (1 - v); y0 = .04 + .285 * fr ** .5 - pico; t = v * pi / 2 * .98; return (-sn(a) * r * cs(t) ** .8, y0 + (.462 - y0) * sn(t), cs(a) * r * 1.05 * cs(t) ** .8 - .014)
pon('head', 'hr', cascara(ce_, 36, 7, .013, cerrada=True), ang=60)
# moño alto, echado hacia atrás y trenzado
def mo(u, v): a = u * TAU + v * 1.9; r = (.125 + .035 * sn(v * pi)) * (1 - v ** 3 * .8); r *= 1 + .07 * cs(6 * u * TAU); return (-sn(a) * r, .37 + .3 * v, cs(a) * r - .09 - .13 * v)
pon('head', 'hr', cascara(mo, 24, 7, .004, cerrada=True), ang=60); [pon('head', 'tr', tubo([np.array(mo(u, v)) + np.array([0, .0, 0]) for u in lin(0, 1, 15)[:-1]], .009, 4, cerrado=True), ang=80) for v in (.3, .72)]
for q in (-1, 1):
    pon('head', 'hr', tubo(bezier([(q * .05, .36, .155), (q * .16, .37, .16), (q * .19, .22, .13), (q * .165, .02, .1)], 7), [.012, .03, .034, .03, .026, .022, .014], 6, ap=(.55, 1.3)), ang=70)
    pon('head', 'hr', tubo(bezier([(q * .165, .1, .09), (q * .17, -.12, .1), (q * .1, -.24, .16), (q * .135, -.52, .15)], 9), [.022, .03, .034, .035, .034, .031, .025, .015, .002], 6, ap=(1, .7)), ang=70); aro_ = np.array([q * .135, -.17, .125]); bola('head', 'tr', aro_, .075, .035, .06, 8, 4)
    pon('head', 'hr', tubo(bezier([(q * .1, .2, -.14), (q * .16, -.05, -.19), (q * .07, -.3, -.2), (q * .1, -.62, -.22)], 8), [.05, .065, .066, .06, .05, .038, .022, .003], 6), ang=70)
    V, F = torno([(-.05, .003), (-.01, .014), (.03, .002)], 6); pon('head', 'lu', (np.array(V) + [q * .165, .055, .0], F), ang=20, luz=0.55)
for lado, q in (('re.c1', -1), ('re.c2', 1)):  # corona de espinas: dos mitades que se rompen
    grupo(lado); A = [.0, .42, .84, 1.3, 1.8] if q > 0 else [.42, .84, 1.3, 1.8]
    pon('head', 'tr', tubo([(q * sn(a) * .178, .362 + .035 * cs(a), cs(a) * .186 - .014) for a in lin(0, 2.6, 13)], .0165, 5, ap=(.7, 1.5)), ang=60); pon('head', 'tr', tubo([(q * sn(a) * .182, .322 + .035 * cs(a) + .012 * cs(9 * a), cs(a) * .19 - .014) for a in lin(.12, 2.5, 13)], .009, 4), ang=80)
    for a in A:
        H = {0: .5, .42: .3, .84: .43, 1.3: .27, 1.8: .34}[a]; d = np.array([q * sn(a), 0, cs(a)]); B = d * [.176, 0, .184] + [0, .37 + .035 * cs(a), -.014]; T_ = B + d * .15 * (.4 + a * .5) + [0, H, -.05]; M_ = (B + T_) / 2 + d * .035
        pon('head', 'tr', tubo(bezier([B, B * .6 + M_ * .4 + d * .02, M_ + d * .02, T_], 6), [.026, .024, .021, .017, .011, .001], 5, ap=(1.15, .7), arriba=d), ang=50)
        if H > .29:
            for s in (-1, 1): t = np.array([q * cs(a) * s, 0, -sn(a) * s]); P0 = B * .55 + T_ * .45 + d * .012; pon('head', 'tr', tubo([P0, P0 + t * .035 + [0, .03, 0], P0 + t * .05 + [0, .085, 0]], [.013, .01, .001], 4), ang=60)
        V, F = torno([(-.032, .002), (0, .021), (.032, .002)], 6); pon('head', 'lu', (np.array(V) * (1.5 if a == 0 else 1) + B + d * .026 + [0, .0, 0], F), ang=20, luz=0.76)
    if q > 0: V, F = torno([(-.045, .002), (-.01, .016), (.025, .002)], 6); pon('head', 'lu', (np.array(V) + [0, .325, .19], F), ang=20, luz=0.76)
grupo('re.co')  # abanico: un ala de murciélago abierta detrás de la cabeza
NC = 11
def ab_(u, v, d=0):
    a = (u - .5) * 4.0; s = abs(sn(u * (NC - 1) * pi)); alto = .74 * (.42 + .58 * cs(a * .62) ** 1.0) ; H = alto * v * (1 - .13 * s * v ** 2); ab2 = .1 + .36 * v ** 1.25; return np.array([-sn(a) * (ab2 + d) * 1.12, .33 + H, -cs(a) * (ab2 * .8 + d) + .02 - .05 * v])
nu_ = (NC - 1) * 3 + 1; pon('chest', 'tela', cascara(lambda u, v: ab_(u, v), nu_, 5, .01), ang=70); lig('chest', 'tela', cascara(lambda u, v: ab_(u, v), (NC - 1) * 2 + 1, 3, .01), ang=70)
pon('chest', 'sa', cascara(lambda u, v: ab_(1 - u, .03 + .94 * v, -.013), nu_, 5, .003), ang=70); lig('chest', 'sa', cascara(lambda u, v: ab_(1 - u, .03 + .94 * v, -.013), (NC - 1) * 2 + 1, 3, .003), ang=70)
pon('chest', 'tr', tubo([ab_(u, 1.0, -.002) for u in lin(0, 1, nu_)], .0085, 4), ang=80)
for i in range(NC):
    u = i / (NC - 1); P = [ab_(u, v, -.014) for v in (0, .33, .66, 1.0)]; T_ = P[3] + (P[3] - P[2]) * .42; pon('chest', 'tr', tubo(P + [T_], [.015, .014, .012, .0095, .001], 4), ang=60)
    if i % 2 == 0: V, F = torno([(-.022, .002), (0, .015), (.022, .002)], 6); pon('chest', 'lu', (np.array(V) + ab_(u, .8, -.026), F), ang=20, luz=0.55)
grupo('re.esp')  # estoque: rosa en la guarda, espinas y hoja fina
pon('handR', 'ne', tubo([(0, -.05, -.1), (0, -.05, .06)], .0195, 7)); V, F = torno([(-.045, .002), (0, .026), (.04, .002)], 6, 'z'); pon('handR', 'lu', (np.array(V) + [0, -.05, -.135], F), ang=20, luz=0.67); bola('handR', 'tr', (0, -.05, -.1), .05, .05, .03, 8, 5)
rosa('handR', (0, -.05, .07), .085, (0, 0, 1), 'tr')
for a in (.5, 2.6, 4.7): d = np.array([cs(a), sn(a), 0]); pon('handR', 'tr', tubo(bezier([np.array([0, -.05, .08]), np.array([0, -.05, .06]) + d * .13, np.array([0, -.05, .14]) + d * .17, np.array([0, -.05, .27]) + d * .1], 6), [.013, .014, .013, .011, .008, .001], 5), ang=60)
def hq(w, g, z0, z1, rol, **k): V = np.array([[s * x, -.05 + y, z] for z, k_ in ((z0, 1), (z0 + (z1 - z0) * .5, .8), (z1, .02)) for s, x, y in ((1, 0, w * k_), (1, g, 0), (1, 0, -w * k_), (-1, g, 0))]); F = [[j * 4 + i, j * 4 + (i + 1) % 4, j * 4 + 4 + (i + 1) % 4, j * 4 + 4 + i] for j in range(2) for i in range(4)] + [[3, 2, 1, 0], [8, 9, 10, 11]]; pon('handR', rol, (V, F), ang=20, **k)
hq(.03, .012, .1, 1.5, 'st'); hq(.0095, .0165, .12, 1.2, 'lu', luz=0.63)
