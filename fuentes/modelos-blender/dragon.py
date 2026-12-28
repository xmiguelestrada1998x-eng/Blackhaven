# ==================== EL PRIMIGENIO ==================== cada pieza en su propio origen; cabeza hacia +z, cola hacia -z
R0 = 'root'
def zloft(sec, n=14, tapa=(1, 1), e=.9, fn=None):
    # sec: (z, ancho, alto, cy)
    V, F = [], []
    for k, (z, w, h, cy) in enumerate(sec):
        for x, y in anillo(w, h, e, n, pi / 2): p = [x, y + cy, z]; V.append(fn(p, k) if fn else p)
    F = [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(len(sec) - 1) for i in range(n)]
    if tapa[0]: F.append(list(range(n)))
    if tapa[1]: F.append([len(V) - n + i for i in range(n)])
    return V, F
def arco(w, h, a, z0, z1, cy=0, c=0, abre=.06, punta=0, nu=9, nv=3, g=.05, lado=1):
    # placa curva sobre el lomo (c=0) o la panza (c=pi); a: medio ángulo; se abre hacia z1
    def f(u, v): t = c + (u - .5) * 2 * a; k = 1 + abre * v; pz = punta * (1 - abs(u - .5) * 2); return (math.sin(t) * w / 2 * k, math.cos(t) * h / 2 * k + cy, z0 + (z1 - z0) * v + (pz if z1 > z0 else -pz) * v)
    s = 1 if (z1 > z0) else -1
    V, F = cascara(f, nu, nv, g * s); return V, F
def hojaD(b, L, w, rx, ry=0, rz=0, g=.07, curva=.25):
    # púa plana y curva, nace en b y se inclina hacia atrás
    pol = [(-w * .5, 0), (w * .5, 0), (w * .42 - curva * L * .25, L * .4), (-curva * L, L), (-w * .45 - curva * L * .12, L * .45)]; V, F = prisma(pol, g, 'zy'); V = np.array(V, float); k = 1 - .85 * np.clip(V[:, 1] / L, 0, 1); V[:, 0] *= k; return rot(rot(V, rx=rx, ry=ry), rz=rz) + np.array(b), F
def escama(P, N, T, w, L, alza=.18):
    N = np.array(N, float); N /= np.linalg.norm(N); T = np.array(T, float); T -= N * (T @ N); T /= np.linalg.norm(T); S = np.cross(N, T); P = np.array(P, float); q = lambda s, t, n: P + S * s * w + T * t * L + N * n * L
    return [q(-.5, .05, .0), q(0, -.25, .02), q(.5, .05, .0), q(.32, .55, alza * .6), q(0, .9, alza), q(-.32, .55, alza * .6), q(0, .25, alza * .95), q(0, .3, -.06)], [[0, 1, 6], [1, 2, 6], [2, 3, 6], [3, 4, 6], [4, 5, 6], [5, 0, 6], [1, 0, 7], [2, 1, 7], [3, 2, 7], [4, 3, 7], [5, 4, 7], [0, 5, 7]]
def junta(L_):
    V, F, o = [], [], 0
    for v, f in L_: V += [list(p) for p in v]; F += [[i + o for i in q] for q in f]; o += len(v)
    return V, F
def escamas(rol, w, h, cy, filas, dz, L, n_ang, ang0, W, e=1):
    # hileras de escamas en los costados de un cilindro ovalado; dz<0: apuntan hacia atrás
    E = []
    for i, z in enumerate(filas):
        for q in (-1, 1):
            for j in range(n_ang): t = q * (ang0 + (j + (i % 2) * .5) * W); P = (math.sin(t) * w / 2 * 1.0, math.cos(t) * h / 2 + cy, z); N = (math.sin(t) / w, math.cos(t) / h, 0); E.append(escama(P, N, (0, 0, dz), L * .8, L))
    pon(R0, rol, junta(E), ang=30)

# --- cuello: cinco tramos que se afinan hacia la cabeza
for i in range(5):
    grupo(f'dcue{i}.p'); r = 1.2 - i * .115; r2 = r - .1
    pon(R0, 'pe', zloft([(-.22, r * .86, r * .9, 0), (.05, r * .98, r * 1.0, 0), (.45, r * .95, r * .98, 0), (.98, r2 * .9, r2 * .94, 0)], 14, (1, 1)), ang=80)
    for k in range(2): z = -.12 + k * .48; rr = r - k * .05; pon(R0, 'vi', arco(rr * .98, rr * 1.03, .92, z + .56, z, 0, pi, .07, 0, 8, 2, .05), ang=40); pon(R0, 'so', arco(rr * .98, rr * 1.03, .8, z + .56, z, 0, 0, .1, .2, 7, 2, .06), ang=40)
    for k in range(2): pon(R0, 'or' if i == 4 and k else 'so2', hojaD((0, r * .5, .1 + k * .46), .62 - i * .05, .34, -.75), ang=30, bisel=.015)
    escamas('lo', r * .97, r, 0, (.32, .72), -1, .3 - i * .015, 2, 1.18, .42)
# --- cola: ocho tramos y una media luna al final
for i in range(8):
    grupo(f'dcol{i}.p'); r = 1.4 - i * .155; r2 = r - .15
    pon(R0, 'pe', zloft([(.2, r * .84, r * .86, 0), (-.1, r * .98, r * .97, 0), (-.5, r * .95, r * .93, 0), (-1.05, r2 * .9, r2 * .88, 0)], 12 if i < 5 else 10, (1, 1)), ang=80)
    m = 2 if i < 6 else 1
    for k in range(m): z = .14 - k * .52; rr = r - k * .06; pon(R0, 'vi', arco(rr * .98, rr, .85, z, z - 1.12 / m, 0, pi, .06, 0, 7, 2, .05), ang=40); pon(R0, 'so', arco(rr * .98, rr, .82, z, z - 1.12 / m, 0, 0, .1, .22, 7, 2, .06), ang=40)
    pon(R0, 'so2', hojaD((0, r * .48, -.3), .66 - i * .04, .36, -.7), ang=30, bisel=.015)
    if i < 6: escamas('lo', r * .97, r * .95, 0, (-.05, -.5), -1, .34 - i * .025, 2, 1.2, .42)
    if i == 7:
        me = [(math.sin(a) * .62, -1.62 + math.cos(a) * .72) for a in np.linspace(-2.2, 2.2, 13)] + [(math.sin(a) * .42, -1.8 + math.cos(a) * .58) for a in np.linspace(2.1, -2.1, 11)]; me = [(x, z) for x, z in me]
        V, F = prisma([(x, -z) for x, z in me], .13); V = np.array(V); V = V[:, [0, 2, 1]]; V[:, 2] = -V[:, 2]; pon(R0, 'or', (V, F), bisel=.03, ang=35)
        V, F = torno([(-2.0, .001), (-1.55, .13), (-1.2, .09), (-.95, .16)], 7, 'z'); pon(R0, 'lu', (V, F), ang=25, luz=.9)
# --- torso
grupo('dtorso.p')
ST_ = [(-1.75, 1.75, 1.7, -.02), (-1.1, 2.1, 2.05, -.04), (-.3, 2.35, 2.35, -.02), (.6, 2.5, 2.5, .04), (1.25, 2.2, 2.3, .06), (1.7, 1.55, 1.8, .1), (1.95, .95, 1.2, .16)]
pon(R0, 'pe', zloft(ST_, 20), ang=80)
for k in range(6): z = 1.55 - k * .54; w = np.interp(z, [s[0] for s in ST_], [s[1] for s in ST_]); h = np.interp(z, [s[0] for s in ST_], [s[2] for s in ST_]); pon(R0, 'vi', arco(w * .97, h * 1.0, .82, z, z - .64, .02, pi, .05, .08, 9, 2, .07), ang=40)
for k in range(6): z = 1.35 - k * .52; w = np.interp(z, [s[0] for s in ST_], [s[1] for s in ST_]); h = np.interp(z, [s[0] for s in ST_], [s[2] for s in ST_]); pon(R0, 'so', arco(w * .98, h * 1.0, .62, z, z - .7, .02, 0, .08, .3, 9, 2, .08), ang=40); pon(R0, 'so2', hojaD((0, h * .5, z - .3), .95 - abs(k - 2) * .08, .5, -.75), ang=30, bisel=.02); escamas('lo' if k % 2 else 'lo2', w * .97, h * .98, .02, (z - .15,), -1, .5, 3, .86, .42)
for q in (-1, 1):   # hombros y placas doradas
    V, F = esfera(1.05, 1.5, 1.35, 12, 8); pon(R0, 'pe', (rot(V, rz=q * .28) + np.array([q * .82, .1, 1.0]), F), ang=80)
    for k in range(3): pon(R0, 'so' if k else 'or', hojaD((q * (.98 + k * .1), .72 - k * .22, .95 - k * .34), .85 - k * .12, .4, -1.05, q * .5, -q * (.75 + k * .16)), ang=30, bisel=.02)
    pon(R0, 'az', tubo([(q * (.52 + .62 * t), -.15 + .85 * t ** 1.5, 1.83 - .75 * t ** 1.7) for t in np.linspace(0, 1, 7)], [.02, .045, .05, .045, .04, .03, .006], 5), luz=1.2)
    pon(R0, 'az', tubo([(q * (.5 + .55 * t), -.42 - .3 * t, 1.75 - .8 * t ** 1.5) for t in np.linspace(0, 1, 5)], [.02, .045, .045, .03, .006], 5), luz=1.1)
V, F = torno([(1.6, .7), (1.86, .68), (1.94, .58), (1.88, .46)], 18, 'z'); pon(R0, 'or', (mov(V, 0, -.1, 0), F), ang=35)
for i in range(8): a = i / 8 * TAU + .39; V, F = prisma([(-.1, .6), (.1, .6), (0, .98 if i % 2 else .86)], .1); pon(R0, 'or', (rot(V, rz=-a) + np.array([0, -.1, 1.76]), F), bisel=.015, ang=30)
V, F = esfera(.98, .98, .55, 14, 9); pon(R0, 'lu', (mov(V, 0, -.1, 1.76), F), luz=1.5)
# --- cadera
grupo('dcadera.p'); SC = [(.5, 1.7, 1.65, 0), (0, 2.05, 1.95, 0), (-.6, 2.05, 1.95, 0), (-1.2, 1.6, 1.6, .06), (-1.55, 1.2, 1.2, .1)]
pon(R0, 'pe', zloft(SC, 18), ang=80)
for k in range(4): z = .42 - k * .5; w = np.interp(z, [s[0] for s in SC][::-1], [s[1] for s in SC][::-1]); h = np.interp(z, [s[0] for s in SC][::-1], [s[2] for s in SC][::-1]); pon(R0, 'vi', arco(w * .97, h, .8, z, z - .6, .02, pi, .05, .08, 8, 2, .06), ang=40); pon(R0, 'so', arco(w * .98, h, .62, z, z - .66, .02, 0, .08, .28, 8, 2, .08), ang=40); pon(R0, 'so2', hojaD((0, h * .5, z - .28), .8 - k * .04, .46, -.75), ang=30, bisel=.02); escamas('lo' if k % 2 else 'lo2', w * .97, h * .98, .02, (z - .12,), -1, .46, 3, .86, .42)
for q in (-1, 1): V, F = esfera(1.0, 1.45, 1.35, 11, 8); pon(R0, 'pe', (mov(V, q * .72, -.02, -.02), F), ang=80)
# --- cabeza esculpida
def sab(X):
    P = X.copy(); P[..., 0] = np.abs(P[..., 0]); s = smin
    d = elip(P, (0, .16, .15), (.46, .4, .5)); d = s(d, elip(P, (0, .06, .85), (.31, .2, .72)), .16); d = s(d, elip(P, (0, .02, 1.42), (.245, .165, .34)), .1); d = s(d, elip(P, (.13, .1, 1.58), (.1, .09, .14)), .06)
    d = s(d, caps(P, (.17, .36, .0), (.24, .33, .62), .1, .085), .08); d = s(d, caps(P, (.0, .3, .3), (0, .18, 1.35), .09, .055), .08); d = s(d, elip(P, (.36, .02, .22), (.17, .2, .34)), .1)
    d = smax(d, -elip(P, (.37, .2, .62), (.12, .1, .2)), .05); d = smax(d, -elip(P, (.17, .135, 1.7), (.055, .045, .08)), .03); d = smax(d, -.13 - P[..., 1] + .02 * np.sin(P[..., 2] * 9), .03); return d
grupo('dcabeza.p'); V, F = red(sab, (-.6, -.3, -.45), (.6, .65, 1.85), .042); pon(R0, 'pe', (V, F), ang=180)
pon(R0, 'car', zloft([(.1, .62, .1, -.15), (.8, .5, .1, -.15), (1.5, .36, .08, -.13), (1.66, .2, .05, -.12)], 10), ang=60)
for q in (-1, 1):
    V, F = esfera(.17, .15, .24, 10, 7); pon(R0, 'ne', (mov(V, q * .32, .205, .62), F), ang=180); V, F = esfera(.13, .115, .19, 10, 7); pon(R0, 'lu', (mov(V, q * .35, .205, .635), F), ang=180, luz=1.9)
    pon(R0, 'so', tubo(bezier([(q * .22, .27, 1.05), (q * .33, .36, .8), (q * .37, .4, .5), (q * .43, .53, .1)], 7), [.02, .055, .075, .08, .075, .05, .004], 6, ap=(1.0, .8)), ang=45)
    # cuernos dorados, con anillos
    P = bezier([(q * .3, .42, .05), (q * .42, .85, -.25), (q * .75, 1.05, -.85), (q * .62, 1.55, -1.5)], 12); rr = [.17 * (1 - (k / 11) ** 1.4) * (1.12 if k % 2 else .94) + .002 for k in range(12)]; pon(R0, 'or', tubo(P, rr, 9), ang=40)
    P = bezier([(q * .4, .2, .02), (q * .62, .3, -.2), (q * .85, .2, -.5), (q * .86, .42, -.95)], 8); pon(R0, 'or', tubo(P, [.1 * (1 - (k / 7) ** 1.3) + .002 for k in range(8)], 7), ang=40)
    for k, (y, L) in enumerate(((-.02, .62), (-.16, .46))): pon(R0, 'so', hojaD((q * .4, y, .05 - k * .02), L, .24, -1.35, q * .55, 0), ang=30, bisel=.012)
    # aleta de la mejilla
    f = lambda u, v: (q * (.42 + .34 * v * math.sin(.4 + u * 2.2)), .42 - .72 * u, -.05 - .42 * v * (1 - .35 * abs(u - .4)) - .08 * math.sin(u * pi * 3) ** 2 * v); pon(R0, 'az2', cascara(f, 10, 3, .025), ang=50)
    for k in range(6): z = 1.62 - k * .2; x = np.interp(z, [.6, 1.3, 1.66], [.26, .2, .13]); L = (.27, .17, .3, .17, .2, .14)[k]; V, F = torno([(0, .042), (L * .5, .032), (L, .001)], 6); pon(R0, 'di', (rot(np.array(V) * np.array([1, -1, 1]), rx=-.12, rz=q * .1) + np.array([q * x, -.1, z]), F), ang=50)
pon(R0, 'or', tubo([(math.sin(a) * .36, .42 + .1 * math.cos(a), .12 + .0 * a) for a in np.linspace(-1.25, 1.25, 9)], [.02, .045, .055, .06, .075, .06, .055, .045, .02], 6), ang=45)
for k, (z, L) in enumerate(((.42, .34), (.16, .55), (-.1, .42))): pon(R0, 'or' if k == 1 else 'so2', hojaD((0, .44 - abs(k - 1) * .02, z), L, .26, -.85), ang=30, bisel=.012)
bola(R0, 'lu', (0, .5, .3), .13, .16, .1, 7, 5, luz=1.5)
# --- mandíbula
grupo('dboca.p'); pon(R0, 'vi', zloft([(-.2, .62, .34, -.08), (.3, .56, .26, -.1), (.85, .4, .2, -.08), (1.2, .28, .17, -.05), (1.34, .14, .09, -.03)], 12), ang=60); pon(R0, 'pe', cascara(lambda u, v: (math.sin((u - .5) * 3.3) * np.interp(v, [0, .4, 1], [.34, .3, .13]), -.1 - math.cos((u - .5) * 3.3) * np.interp(v, [0, .4, 1], [.19, .15, .09]), -.2 + 1.5 * v), 9, 5, -.03), ang=60)
pon(R0, 'len', tubo([(0, .05, -.05), (0, .07, .35), (0, .1, .75), (0, .07, 1.02)], [.13, .14, .11, .03], 8, ap=(1.2, .35)), ang=60)
for q in (-1, 1):
    for k in range(5): z = 1.2 - k * .2; x = np.interp(z, [.4, 1.2], [.23, .11]); L = (.24, .15, .2, .13, .13)[k]; V, F = torno([(0, .036), (L * .5, .028), (L, .001)], 6); pon(R0, 'di', (rot(V, rz=-q * .1) + np.array([q * x, -.02, z]), F), ang=50)
    pon(R0, 'so', hojaD((q * .27, -.12, .02), .5, .2, -1.5, q * .4, 0), ang=30, bisel=.01)
for k, (x, z, L) in enumerate(((0, .95, .5), (-.09, .7, .42), (.09, .7, .42), (0, .42, .5))): V, F = torno([(0, .055), (L * .4, .06), (L, .001)], 5); pon(R0, 'lu2', (rot(np.array(V) * np.array([1, -1, 1]), rx=.55) + np.array([x, -.16, z]), F), ang=15, luz=.55)
# --- alas: huesos con músculo, garra y dedos
grupo('dala1.p'); pon(R0, 'pe', tubo([(-.15, 0, 0), (.4, .06, .02), (1.2, .02, .03), (2.3, -.02, 0), (3.1, 0, 0), (3.5, 0, 0)], [.3, .37, .3, .19, .2, .17], 9, ap=(1.15, .85)), ang=80)
for k in range(5): x = .35 + k * .6; pon(R0, 'so', escama((x, .27 - k * .035, .05), (0, 1, .15), (1, 0, 0), .55 - k * .05, .75, .1), ang=30)
bola(R0, 'so', (3.42, 0, 0), .52, .46, .5, 9, 6); pon(R0, 'or', tubo(bezier([(3.45, .1, .12), (3.55, .5, .35), (3.8, .85, .35), (4.05, .95, .05)], 6), [.13, .12, .1, .07, .04, .002], 6), ang=45)
grupo('dala2.p'); D2 = [(0, 3.95, .15), (.35, 3.7, .1), (.85, 3.35, .1), (1.4, 3.05, .1)]
for k, (a, L, r) in enumerate(D2):
    P = [(math.cos(a - .1 * math.sin(t * pi)) * L * t, .05 * math.sin(t * pi), -math.sin(a - .1 * math.sin(t * pi)) * L * t) for t in np.linspace(0, 1, 6)]; pon(R0, 'pe' if k == 0 else 'so', tubo(P, [r, r * 1.05, r * .85, r * .7, r * .5, r * .22], 7), ang=70); e = np.array(P[-1]); d = (e - np.array(P[-2])); d /= np.linalg.norm(d); pon(R0, 'or', tubo([e - d * .1, e + d * .18, e + d * .42 + np.array([0, -.1, 0])], [r * .55, r * .5, .002], 5), ang=45)
# --- patas
grupo('dmus.p'); pon(R0, 'pe', loft([(.35, .55, .6, .9, 0, 0), (.1, .95, 1.1, .9, 0, .02), (-.35, .92, 1.05, .9, 0, .02), (-.85, .62, .74, .9, 0, -.02), (-1.2, .48, .52, .9, 0, -.02)], 12), ang=80)
pon(R0, 'lo', junta([escama((q * .47 * math.cos(b), y, .5 * math.sin(b)), (q * math.cos(b), .1, math.sin(b)), (0, -1, 0), .36, .44) for q in (-1, 1) for y in (.05, -.3) for b in (-.7, 0, .7)]), ang=30)
for k in range(2): pon(R0, 'so2', hojaD((0, -.35 - k * .34, -.44 + k * .07), .5, .26, -1.75), ang=30, bisel=.012)
grupo('desp.p'); pon(R0, 'pe', loft([(.12, .46, .5, .9, 0, -.02), (-.15, .52, .58, .9, 0, -.01), (-.6, .42, .46, .9, 0, 0), (-1.0, .4, .44, .9, 0, .03)], 11), ang=80); pon(R0, 'so', junta([escama((0, -.12, .275), (0, 0, 1), (0, 1, .1), .46, .5, .12), escama((0, -.34, .265), (0, 0, 1), (0, 1, .05), .36, .4, .1)]), ang=30)
pon(R0, 'or', cascara(lambda u, v: (-math.sin(u * TAU) * (.255 + .03 * math.sin(v * pi)), -.66 - .24 * v - .05 * math.cos(u * TAU * 4), math.cos(u * TAU) * (.275 + .03 * math.sin(v * pi)) + .01), 16, 3, .035, cerrada=True), ang=45)
V, F = zloft([(-.32, .42, .2, -1.14), (-.05, .62, .36, -1.08), (.3, .7, .28, -1.12), (.5, .62, .2, -1.15)], 10); pon(R0, 'so', (V, F), ang=60)
for x, a in ((-.23, -.28), (0, 0), (.23, .28)):
    d = np.array([math.sin(a), 0, math.cos(a)]); b = np.array([x, -1.12, .38]); pon(R0, 'so', tubo([b, b + d * .2 + [0, .05, 0], b + d * .38], [.13, .14, .11], 7), ang=60); pon(R0, 'di', tubo([b + d * .34 + [0, .02, 0], b + d * .52 + [0, .03, 0], b + d * .74 + [0, -.13, 0]], [.09, .075, .002], 6), ang=50)
pon(R0, 'di', tubo([(0, -1.08, -.3), (0, -1.06, -.46), (0, -1.2, -.6)], [.08, .06, .002], 5), ang=50); pon(R0, 'so2', hojaD((0, -.1, -.24), .5, .24, -2.1), ang=30, bisel=.012)
