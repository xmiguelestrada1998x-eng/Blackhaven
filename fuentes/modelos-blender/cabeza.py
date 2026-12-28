# ==================== CABEZA ==================== esculpida con volúmenes que se funden entre sí
grupo('cabeza')
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def elip(P, c, r): q = (P - np.array(c)); r = np.array(r); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-9)
def caps(P, a, b, ra, rb): a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def red(fn, lo, hi, h):
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * h for i in range(3)]; X = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = fn(X); S = D < 0
    m = n - 1; acc = np.zeros((*m, 3)); cnt = np.zeros(m); C = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]; sl = lambda c: tuple(slice(c[a], c[a] + m[a]) for a in range(3))
    for a in range(3):
        for c in C:
            if c[a]: continue
            e = list(c); e[a] = 1; d0, d1 = D[sl(c)], D[sl(e)]; x = (d0 < 0) != (d1 < 0); t = np.where(x, d0 / np.where(d0 == d1, 1, d0 - d1), 0); p = np.zeros((*m, 3)); p[:] = c; p[..., a] = t; acc += p * x[..., None]; cnt += x
    on = cnt > 0; id_ = -np.ones(m, int); id_[on] = np.arange(on.sum()); I = np.argwhere(on); V = lo + (I + acc[on] / cnt[on][:, None]) * h; F = []
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3; s0 = [slice(None)] * 3; s1 = [slice(None)] * 3; s0[a] = slice(0, -1); s1[a] = slice(1, None); x = S[tuple(s0)] != S[tuple(s1)]
        for q in np.argwhere(x):
            if q[b] == 0 or q[c] == 0 or q[b] >= m[b] or q[c] >= m[c]: continue
            f = []
            for db, dc in ((1, 1), (0, 1), (0, 0), (1, 0)): r = q.copy(); r[b] -= db; r[c] -= dc; f.append(int(id_[tuple(r)]))
            if min(f) >= 0: F.append(f if S[tuple(q)] else f[::-1])
    return V, F
def cara(X):
    P = X.copy(); P[..., 0] = np.abs(P[..., 0]); s = lambda d, e, k: smin(d, e, k)
    d = elip(P, (0, .235, -.022), (.134, .15, .152)); d = s(d, elip(P, (0, .155, .035), (.104, .12, .108)), .05)
    d = s(d, elip(P, (.07, .082, .03), (.036, .04, .055)), .035); d = s(d, elip(P, (.022, .046, .104), (.034, .028, .034)), .028)
    d = s(d, elip(P, (.078, .168, .083), (.034, .026, .034)), .035); d = s(d, caps(P, (.0, .262, .133), (.09, .268, .092), .021, .02), .028)
    d = smax(d, -elip(P, (.063, .216, .162), (.036, .024, .03)), .02)
    d = s(d, caps(P, (0, .245, .142), (0, .172, .172), .0145, .021), .018); d = s(d, elip(P, (.016, .16, .156), (.015, .012, .018)), .012)
    d = s(d, elip(P, (0, .102, .123), (.045, .03, .028)), .025); d = smax(d, -caps(P, (0, .098, .16), (.04, .096, .142), .004, .003), .008); d = s(d, caps(P, (0, .083, .145), (.022, .085, .137), .0095, .006), .012)
    d = s(d, caps(P, (0, -.12, -.02), (0, .1, -.02), .06, .057), .035)
    o = elip(P, (.142, .19, -.012), (.02, .042, .028)); o = smax(o, -elip(P, (.163, .194, -.002), (.014, .026, .016)), .01); return s(d, o, .014)
V, F = red(cara, (-.18, -.09, -.2), (.18, .4, .22), .0075); pon('head', 'sk', (V, F), ang=180)
# ojos: globo, iris, pupila y brillo; párpado con pestaña
for q in (-1, 1):
    c = np.array([q * .061, .214, .117]); V, F = esfera(.062, .05, .054, 14, 10); pon('head', 'ojo', (V + c, F), ang=180)
    dir_ = lambda V: rot(V, ry=q * .06)
    for r, g, z, rol in ((.0135, .006, .0232, 'iris'), (.007, .004, .0275, 'pup')): V, F = torno([(0, r), (g * .6, r * .92), (g, r * .5)], 14, 'z'); pon('head', rol, (dir_(mov(V, -q * .001, 0, z)) + c, F), ang=60)
    V, F = esfera(.0065, .0065, .004, 6, 4); pon('head', 'brillo', (V + c + np.array([.005, .006, .0315]), F), luz=.9)
    f = lambda a, r=1: np.array([c[0] + q * math.cos(a) * .031 * r, c[1] - .001 + math.sin(a) * (.0165 if math.sin(a) > 0 else .0195) * r, c[2] + .0275 * math.sqrt(max(0, 1 - (math.cos(a) * .97) ** 2)) * .72 + .009])
    pon('head', 'pest', tubo([f(a) for a in np.linspace(-.12, pi + .1, 11)], [.0022, .0042, .0052, .0056, .0054, .005, .0046, .004, .0034, .003, .0015], 6, arriba=(0, 0, 1)), ang=180)
    pon('head', 'sk2', tubo([f(a, 1.03) - np.array([0, .002, 0]) for a in np.linspace(pi + .25, TAU - .25, 8)], [.001, .003, .0036, .0038, .0038, .0036, .003, .001], 5, arriba=(0, 0, 1)), ang=180)
    pon('head', 'sk2', cascara(lambda u, v: c + np.array([.0335 * math.sin((u - .5) * 2.5) * math.cos(.5 + v * .8), .027 * math.sin(.5 + v * .8), .0288 * math.cos((u - .5) * 2.5) * math.cos(.5 + v * .8)]), 9, 4, .003), ang=180)
    V, F = esfera(.07, .06, .082, 12, 8); pon('lid', 'sk2', (V + c - (REST[18] - REST[3]), F), ang=180)
    # ceja gruesa con forma, en su propio hueso
    k = 'brR' if q < 0 else 'brL'; o = REST[BN.index(k)] - REST[3]; P = [(q * .02, .2505, .158), (q * .043, .2625, .155), (q * .068, .2715, .142), (q * .092, .2675, .12), (q * .108, .254, .1)]; pon(k, 'hr2', tubo([np.array(p) - o for p in P], [.0085, .012, .0115, .0085, .002], 6, ap=(.7, 1.05), arriba=(0, 0, 1)), ang=60)
o = REST[19] - REST[3] + np.array([0, .0135, 0]); pon('mou', 'boca', tubo([np.array(p) - o for p in ((-.041, .099, .1385), (-.02, .0965, .1505), (0, .0975, .1535), (.02, .0965, .1505), (.041, .101, .1385))], [.0015, .0045, .0052, .0045, .0015], 6, ap=(.9, 1), arriba=(0, 0, 1)), ang=180)
grupo('pelo')
def gorra(X):
    P = X; a = np.abs(P[..., 0]); d = elip(P, (0, .245, -.026), (.144, .16, .162)); corte = .03 * np.sin(P[..., 0] * 60) * .25 + .305 - np.clip((.1 - P[..., 2]) * 1.15, 0, .215) - .02 * (a > 10); d = smax(d, corte - P[..., 1], .012); return smax(d, -(elip(P, (0, .23, -.022), (.128, .144, .146))), .006)
V, F = red(gorra, (-.18, .05, -.21), (.18, .43, .16), .0105); pon('head', 'hr', (V, F), ang=180)
def mechon(a, e0, e1, L, w, q=0, alza=.05, g=.55):
    # a: rumbo (0 = frente), e0/e1: elevación donde nace y donde termina sobre la cabeza
    C = np.array([0, .245, -.026]); R = np.array([.137, .157, .157]); P = []
    for i in range(7):
        t = i / 6; e = e0 + (e1 - e0) * t; b = a + q * t * t; k = 1.0 + alza * math.sin(t * pi * .8) * 1.6 + L * t ** 2.2; P.append(C + R * k * np.array([math.sin(b) * math.cos(e), math.sin(e), math.cos(b) * math.cos(e)]))
    r = [w * x for x in (.55, .95, 1.08, 1.0, .8, .5, .03)]; n = P[2] - C; pon('head', 'hr', tubo(P, r, 6, ap=(1, g), arriba=tuple(np.cross(P[3] - P[0], n))), ang=40)
rh = np.random.RandomState(11)
for i in range(9): a = -1.25 + i * .31; mechon(a, 1.3, .62 + .08 * abs(a) - .24 * (i % 3 == 1), .13 + .08 * (i % 2), .046, q=.38 - .06 * i, alza=.17)     # flequillo
for i in range(9): a = 1.5 + i * .4; mechon(a, 1.15, .22 + .16 * (i % 2), .1 + .09 * gauss(a - pi, .8), .05, q=(pi - a) * .3 + rh.uniform(-.12, .12), alza=.07)                                     # corona hacia atrás
for i in range(8): a = 1.75 + i * .4; mechon(a, .5, -.5 - .2 * (i % 2), .03, .044, q=(pi - a) * .22 + rh.uniform(-.1, .1), alza=.03)                                # nuca
for q in (-1, 1): mechon(q * 1.42, .7, -.33, .02, .036, q=-q * .1, alza=.05); mechon(q * 1.2, .95, .12, .1, .04, q=q * .2, alza=.08)                     # patillas
for a, e in ((.2, 1.1), (-.5, 1.2), (1.2, 1.2), (2.4, 1.25), (-1.6, 1.15), (3.6, 1.2)): mechon(a, 1.5, e - .35, .2, .046, q=.5, alza=.12)                   # remolinos arriba
