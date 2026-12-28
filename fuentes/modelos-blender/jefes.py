# ==================== JEFES: Ilvane, Morvath, la Novia, el Astado y el Quebrantarocas ====================
RESTS = {}
def esq(pref, hy=.95, sw=.27, ua=.3, fa=.28, th=.44, sy=.58, ny=.7, nz=0, ly=.259, jy=.07, jz=.08):
    s = hy + sy; H = (0, hy + ny, nz); f = lambda x, y, z: (H[0] + x, H[1] + y, H[2] + z)
    RESTS[pref] = [np.array(r, float) for r in [(0,0,0),(0,hy,0),(0,hy+.2,0),H,(-sw,s,0),(-sw,s-ua,0),(-sw,s-ua-fa,0),(sw,s,0),(sw,s-ua,0),(sw,s-ua-fa,0),(-.13,hy-.03,0),(-.13,hy-.03-th,0),(.13,hy-.03,0),(.13,hy-.03-th,0),(0,hy+.6,-.2),(0,hy+.2,-.2),(0,hy-.2,-.2),(0,hy+.02,-.12),f(0,ly,.15),f(0,.085,.148),f(0,jy,jz),f(-.07,.272,.163),f(.07,.272,.163)]]
def A(*p): return np.array(p, float)
def gema(h, c, s, luz=.8, rol='lu', ap=.6, n=6): V, F = torno([(-1.1 * s, .002), (-.15 * s, .55 * s), (.7 * s, .002)], n); pon(h, rol, (np.array(V) * [1, 1, ap] + A(*c), F), ang=20, luz=luz)
def cad(h, rol, P, r=.008, n=9): P = [A(*p) for p in P]; pon(h, rol, tubo(bezier(P, n) if len(P) == 4 else P, r, 4, ap=(1, .7)), ang=70)

# ---------- La Condesa Ilvane: traje de visita, sombrero ladeado y cuello de ala. Plata vieja, no oro: es enviada, no reina
esq('il', hy=1.08, sw=.225, ua=.31, fa=.29, th=.5, sy=.575, ny=.735)
grupo('il.p')
SI = [(-.24, .28, .215), (-.15, .222, .178), (-.06, .2, .162), (.03, .222, .182), (.12, .27, .232), (.19, .295, .252), (.26, .3, .238), (.32, .28, .205), (.38, .2, .165)]; ZI = zt(SI); Yi, Wi, Di = zip(*SI)
tor('chest', 'top', [(a, b, c, .88, 0, 0) for a, b, c in SI], 18); pon('chest', 'skin', loft([(.34, .2, .16, .9, 0, -.008), (.4, .125, .125, 1, 0, -.004), (.48, .1, .106, 1, 0, 0), (.6, .096, .104, 1, 0, .008)], 14), ang=75)
# chorrera de encaje y camafeo rojo
for i in range(4):
    y = .36 - i * .075; w = .085 - .008 * i
    pon('chest', 'enc', cascara(lambda u, v, y=y, w=w: ((u - .5) * 2 * w * (.35 + .65 * v), y - .095 * v + .012 * cs(u * 5 * TAU) * v, ZI(0, max(-.2, y - .09 * v)) + .012 + .035 * v + .014 * cs(u * 4 * TAU) * v), 13, 3, .006), ang=65)
tor('chest', 'enc', [(.395, .15, .15, 1, 0, -.002), (.47, .118, .124, 1, 0, .002), (.505, .128, .134, 1, 0, .004)], 14); gema('chest', (0, .4, .098), .05, .75); pon('chest', 'tr', tubo([(sn(a) * .034, .395 + cs(a) * .048, .09) for a in lin(0, TAU, 11)[:-1]], .008, 4, cerrado=True), ang=80)
# saco entallado: abierto adelante, solapas en punta y botones de plata
def sac(u, v, d=0):
    g = .34 + .5 * smooth(.35, 1, v) - .1 * gauss(v, .2); a = g + u * (TAU - 2 * g); y = -.2 + .56 * v; w = np.interp(y, Yi, Wi) / 2 + .022 + d; z = np.interp(y, Yi, Di) / 2 + .022 + d; return (-sn(a) * w, y, cs(a) * z)
pon('chest', 'tela', cascara(sac, 26, 8, .012), ang=62)
for lado in (0, 1):
    q = -1 if lado == 0 else 1
    pon('chest', 'sa', cascara(lambda u, v: A(*sac(lado, .3 + .7 * v, .012)) + A(q * (.02 + .115 * sn(min(1, v * 1.15) * pi * .62) * (1 if v < .87 else .75)) * u, .02 * u * v, -.035 * u * v + .012), 5, 8, .012) if q > 0 else cascara(lambda u, v: A(*sac(lado, .3 + .7 * v, .012)) + A(q * (.02 + .115 * sn(min(1, v * 1.15) * pi * .62) * (1 if v < .87 else .75)) * (1 - u), .02 * (1 - u) * v, -.035 * (1 - u) * v + .012), 5, 8, .012), ang=55)
    pon('chest', 'tr', tubo([A(*sac(lado, v, .014)) for v in lin(0, .34, 4)], .008, 4), ang=80); [bola('chest', 'tr', A(*sac(.035 if lado == 0 else .965, v, .02)), .026, .026, .018, 7, 4) for v in (.05, .17, .29)]
# falda recta larga y faldón del saco en dos colas de murciélago
f = fal('top', 1.0, .135, .31, 9, .06, y0=.1, nu=26, nv=5)
def col_(u, v, d=0):
    g = .5; a = g + u * (TAU - 2 * g); b = (1 - cs(a)) / 2; L = .34 + .62 * b ** 1.6 - .3 * gauss(a - pi, .16) - .05 * abs(sn(a * 4)); r = .155 + .2 * v ** .8 * (.8 + .35 * b) + d; r *= 1 + .05 * v * sn(9 * a); return (-sn(a) * r, .13 - L * v, cs(a) * r * .84 - .07 * v * v * b)
pon('hips', 'tela', cascara(col_, 35, 7, .012), ang=62); lig('hips', 'tela', cascara(col_, 19, 4, .012), ang=62); pon('hips', 'sa', cascara(lambda u, v: col_(1 - u, .1 + .89 * v, -.012), 35, 4, .003), ang=70); lig('hips', 'sa', cascara(lambda u, v: col_(1 - u, .1 + .89 * v, -.012), 19, 3, .003), ang=70)
pon('hips', 'tr', tubo([col_(0, v, .004) for v in lin(.05, 1, 5)][:-1] + [col_(u, 1, .004) for u in lin(0, 1, 35)] + [col_(1, v, .004) for v in lin(1, .05, 5)][1:], .009, 4, ap=(1, .8)), ang=80); lig('hips', 'tr', tubo([col_(u, 1, .006) for u in lin(0, 1, 19)], .011, 3, ap=(1, .8)), ang=80)
aro('hips', 'ne', .115, .3, .235, .02, 18, ap=(.5, 1.6)); caj('hips', 'tr', (0, .115, .125), (.062, .055, .014)); caj('hips', 'ne', (0, .115, .133), (.034, .028, .01))
cad('hips', 'tr', [(-.05, .1, .13), (-.09, -.02, .16), (-.16, -.03, .13), (-.18, .08, .07)], .007); gema('hips', (-.105, -.07, .16), .04, .6)
def il_(k, q):
    a, fo, h = 'arm' + k, 'fore' + k, 'hand' + k
    # hombro abullonado con tajos rojos y antebrazo ceñido
    pon(a, 'tela', loft([(.1, .07, .08, .95, -q * .02, 0), (.085, .14, .15, .92, 0, 0), (.03, .185, .2, .9, q * .012, 0), (-.05, .19, .205, .9, q * .012, 0), (-.13, .15, .16, .9, 0, 0), (-.17, .108, .116, .9, 0, 0), (-.34, .092, .1, .9, 0, 0)], 13), ang=66)
    for b in (.5, 1.57, 2.64, 4.71): pon(a, 'sa', tubo([(q * sn(b) * .06 + q * .005, .085, cs(b) * .065), (q * sn(b) * .1 + q * .012, .01, cs(b) * .106), (q * sn(b) * .098 + q * .01, -.065, cs(b) * .104), (q * sn(b) * .062, -.15, cs(b) * .066)], [.004, .017, .017, .004], 5, ap=(1, .5)), ang=65)
    aro(a, 'tr', -.172, .122, .13, .009, 12)
    pon(fo, 'tela', loft([(.05, .09, .098, .9, 0, 0), (0, .102, .11, .9, 0, 0), (-.12, .096, .104, .9, 0, 0), (-.23, .086, .092, .9, 0, 0)], 11), ang=70); [bola(fo, 'tr', (q * .046, -.06 - i * .05, -.02), .02, .02, .02, 6, 4) for i in range(3)]
    pon(fo, 'sa', cascara(lambda u, v: (-sn(u * TAU) * (.047 + .045 * v), -.17 - .045 * v, cs(u * TAU) * (.05 + .05 * v)), 16, 3, .008, cerrada=True), ang=60); pon(fo, 'enc', cascara(lambda u, v: (-sn(u * TAU) * (.046 + .045 * v + .008 * cs(u * 7 * TAU) * v), -.205 - .085 * v - .012 * cs(u * 7 * TAU) * v, cs(u * TAU) * (.05 + .05 * v + .008 * cs(u * 7 * TAU) * v)), 21, 3, .005, cerrada=True), ang=60)
    mano(k, q, 'ne', puno=k == 'R')
    if k == 'L':
        for i, z in enumerate((-.04, -.013, .014, .04)): l = (.075, .092, .096, .08)[i]; pon(h, 'tr', tubo([(-q * .012, -.035 - l * 1.0, z * 1.1), (-q * .04, -.035 - l * 1.05 - .05, z * 1.18)], [.013, .001], 4), ang=60)
    pon('th' + k, 'ne', loft([(.05, .13, .14, .9, 0, 0), (-.2, .13, .14, .9, 0, 0), (-.5, .105, .115, .9, 0, 0)], 9), ang=70); bota(k, q, 'ne', .02, -.53, W=.8); caj('sh' + k, 'tr', (0, -.4, .055), (.05, .035, .012))
par(il_)
grupo('il.pelo')  # blanco, recogido bajo en la nuca, con onda al frente
def ci_(u, v): a = u * TAU; fr = max(0, cs(a)); r = .17 + .005 * cs(18 * a) * (1 - v); y0 = .03 + .275 * fr ** .5; t = v * pi / 2 * .98; return (-sn(a) * r * cs(t) ** .8, y0 + (.455 - y0) * sn(t), cs(a) * r * 1.05 * cs(t) ** .8 - .014)
pon('head', 'hr', cascara(ci_, 32, 6, .013, cerrada=True), ang=60)
def rod(u, v): a = u * TAU; t = v * pi; return (-sn(a) * .098 * sn(t) * (1 + .06 * cs(7 * a + 5 * v)), .035 + .095 * cs(t), -.205 + cs(a) * .085 * sn(t) * (1 + .06 * cs(7 * a + 5 * v)))
pon('head', 'hr', cascara(lambda u, v: rod(1 - u, .03 + .94 * v), 18, 7, .003, cerrada=True), ang=60); pon('head', 'tr', tubo([(-.17, .09, -.2), (-.05, .06, -.27), (.05, .02, -.275), (.17, -.03, -.22)], [.012, .009, .009, .003], 5), ang=60); gema('head', (-.18, .09, -.195), .035, .6)
for P, r, w in ((((-.09, .4, .12), (.06, .39, .2), (.185, .3, .16), (.15, .14, .1)), (.01, .04, .045, .042, .034, .024, .008), 1.3), (((-.08, .4, .12), (-.17, .36, .15), (-.19, .22, .12), (-.155, .06, .08)), (.012, .03, .034, .032, .027, .018, .006), 1.2)): pon('head', 'hr', tubo(bezier([A(*p) for p in P], 7), list(r), 6, ap=(.5, w)), ang=70)
for q, L in ((-1, .3), (1, .4)): pon('head', 'hr', tubo(bezier([(q * .16, .13, .08), (q * .19, .02, .1), (q * .12, -.08, .13), (q * .165, .1 - L, .12)], 8), [.014, .02, .022, .021, .018, .014, .008, .001], 5), ang=70); pon('head', 'tr', tubo([(q * .162, .1, .012), (q * .166, .03, .014)], [.004, .004], 4)); gema('head', (q * .166, .015, .014), .035, .55)
grupo('il.som')  # sombrero ladeado con rosas y plumas de cuervo
HM = lambda V: rot(rot(np.array(V, float), rx=-.2), rz=.3) + A(.03, .4, -.02)
def hp(rol, VF, h='head', **k): V, F = VF; pon(h, rol, (HM(V), F), **k)
def alaS(u, v, d=0): a = u * TAU; r = .105 + .215 * v * (1 + .1 * cs(2 * a)); return (-sn(a) * r * 1.05, .055 * v ** 2 * cs(2 * a + .5) + .02 * sn(3 * a) * v + d, cs(a) * r)
hp('tela', cascara(lambda u, v: alaS(1 - u, v), 30, 5, .014, cerrada=True), ang=62); hp('tr', tubo([alaS(i / 30, 1, .007) for i in range(30)], .011, 4, cerrado=True), ang=80)
hp('tela', loft([(-.01, .25, .25, 1, 0, 0), (.05, .235, .235, 1, 0, 0), (.13, .22, .22, 1, 0, -.01), (.165, .17, .17, 1, 0, -.012), (.17, .08, .08, 1, 0, -.012)], 18), ang=45); hp('sa', loft([(.01, .258, .258, 1, 0, 0), (.06, .248, .248, 1, 0, 0)], 18), ang=50)
def rosaS(c, s):
    n0 = len(PIEZAS); rosa('head', (0, 0, 0), s, (.55, .35, .75))
    for p in PIEZAS[n0:]:
        for v in p['me'].vertices: v.co = Vector(HM([np.array(v.co) + A(*c)])[0])
        p['me'].update()
rosaS((.12, .06, .1), .085); rosaS((.145, .035, .0), .06); rosaS((.055, .045, .15), .055)
for P, w in ((((.1, .06, .02), (.2, .3, -.02), (.02, .5, -.2), (-.25, .47, -.42)), .062), (((.12, .05, .0), (.27, .24, -.06), (.17, .42, -.26), (-.03, .42, -.5)), .052), (((.12, .04, -.03), (.3, .14, -.12), (.26, .24, -.34), (.1, .2, -.54)), .044)): hp('ne', tubo(bezier([A(*p) for p in P], 9), [.008, w * .5, w * .85, w, w, w * .95, w * .8, w * .5, .002], 5, ap=(1, .2), arriba=(0, 0, 1)), ang=60); hp('tr', tubo(bezier([A(*p) + A(0, .004, .006) for p in P], 6), [.007, .006, .006, .005, .004, .001], 4), ang=60)
hp('ne', cascara(lambda u, v: (lambda a: (-sn(a) * (.3 - .05 * v), -.01 - .2 * v * (1 - .35 * abs(sn(3 * a))), cs(a) * (.27 - .05 * v)))((u - .5) * 1.5 - .95), 11, 3, .004), ang=70) if 0 else None
grupo('il.cue')  # cuello alto de ala, dos hojas
for q in (-1, 1):
    def cu2(u, v, d=0, q=q):
        a = pi - q * (.03 + u * 2.15); H = (.4 - .19 * u ** 1.3) * (1 - .16 * abs(sn(u * 3 * pi)) * v ** 2); r = .12 + (.09 + .13 * u) * v ** 1.4 + d; return (sn(a) * r * 1.12, .36 + H * v, cs(a) * r - .02 - .05 * v * (1 - u))
    F_ = (lambda u, v: cu2(u, v)) if q > 0 else (lambda u, v: cu2(1 - u, v)); I_ = (lambda u, v: cu2(1 - u, .04 + .93 * v, -.013)) if q > 0 else (lambda u, v: cu2(u, .04 + .93 * v, -.013))
    pon('chest', 'tela', cascara(F_, 19, 5, .01), ang=65); pon('chest', 'sa', cascara(I_, 19, 5, .003), ang=70); pon('chest', 'tr', tubo([cu2(u, 1, -.002) for u in lin(0, 1, 19)] + [cu2(1, v, -.002) for v in lin(1, .1, 4)][1:], .0095, 4), ang=80)
    for u in (1 / 3, 2 / 3, 1): p = [A(*cu2(u, v, -.012)) for v in (.0, .5, 1)]; pon('chest', 'tr', tubo(p + [p[2] + (p[2] - p[1]) * .3], [.01, .009, .0075, .001], 4), ang=60)
grupo('il.esp')  # hoja de bastón: empuñadura negra con cabeza de murciélago
pon('handR', 'ne', tubo([(0, -.05, -.12), (0, -.05, .06)], .021, 7)); [pon('handR', 'tr', tubo([(cs(a) * .023, -.05 + sn(a) * .023, z) for a in lin(0, TAU, 9)[:-1]], .006, 4, cerrado=True), ang=80) for z in (-.085, -.03, .03)]
bola('handR', 'tr', (0, -.05, -.155), .062, .055, .065, 8, 6)
for q in (-1, 1): pon('handR', 'tr', tubo([(q * .015, -.035, -.16), (q * .035, .015, -.165), (q * .03, .04, -.175)], [.016, .014, .001], 4), ang=60); V, F = cascara(lambda u, v: (q * (.02 + .15 * u), -.05 + (.055 - .03 * u) * (1 - 2 * v) * (1 - .3 * abs(sn(u * 2.5 * pi)) * v), .085 + .07 * u ** 2), 9, 3, .012); pon('handR', 'tr', (V, F), ang=40); gema('handR', (q * .012, -.035, -.187), .014, .8)
def hqI(w, g, z0, z1, rol, **k): hq(w, g, z0, z1, rol, **k)
hqI(.034, .011, .09, 1.22, 'st'); hqI(.011, .016, .11, .95, 'lu', luz=.6)

# ---------- Morvath: lich de los Sepultureros. Costillas abiertas, corona con velas de tumba, frascos de almas
esq('mo', hy=1.14, sw=.29, ua=.36, fa=.36, th=.5, sy=.64, ny=.8, nz=.06)
grupo('mo.p')
# columna, costillas y el alma adentro
pon('chest', 'hueso', tubo([(0, -.24, -.05), (0, -.05, -.07), (0, .18, -.085), (0, .38, -.06), (0, .55, -.02), (0, .64, .03)], [.04, .038, .042, .04, .036, .034], 7), ang=60); [bola('chest', 'hueso', (0, y, z), .1, .045, .09, 8, 4, ang=60) for y, z in ((-.2, -.05), (-.1, -.065), (0, -.075), (.46, -.045), (.54, -.02))]
for i in range(6):
    y = .4 - i * .083; w = (.15, .175, .185, .178, .16, .13)[i]
    for q in (-1, 1): pon('chest', 'hueso', tubo(bezier([(q * .02, y + .04, -.09), (q * w * 1.5, y + .07, -.09), (q * w * 1.25, y - .03, .2), (q * (.03 if i < 4 else .07), y - .045 - .012 * i, .15 - .006 * i)], 8), [.017, .02, .021, .021, .02, .019, .016, .009 if i > 3 else .013], 5, ap=(.75, 1.2)), ang=65)
pon('chest', 'hueso', tubo([(0, .38, .14), (0, .25, .155), (0, .08, .145)], [.024, .021, .008], 5, ap=(1.3, .6)), ang=60)
bola('chest', 'lu', (0, .18, .03), .19, .24, .15, 10, 7, luz=1.5); [pon('chest', 'lu', tubo([(q * .05, .28, .03), (q * .09, .36, .04), (q * .05, .44, .03), (q * .02, .5, .04)], [.03, .022, .013, .001], 5), luz=1.2) for q in (-1, 1)]
# hábito de entierro: abierto en el pecho, forro oscuro
def hab(u, v, d=0): g = .5 + .22 * v; a = g + u * (TAU - 2 * g); y = -.26 + .72 * v; k = sn(min(1, v * 1.1) * pi * .5); return (-sn(a) * (.2 + .1 * k * (1 - .35 * max(0, v - .8) / .2) + d), y, cs(a) * (.165 + .055 * k + d) - .025)
pon('chest', 'tela', cascara(hab, 24, 7, .014), ang=62); pon('chest', 'forro', cascara(lambda u, v: hab(1 - u, v, -.012), 24, 4, .003), ang=70); pon('chest', 'tr', tubo([hab(0, v, .006) for v in lin(0, 1, 7)], .012, 4), ang=80); pon('chest', 'tr', tubo([hab(1, v, .006) for v in lin(0, 1, 7)], .012, 4), ang=80)
f = fal('tela', 1.16, .2, .47, 11, .1, y0=.02, nu=40, nv=6, rag=.2); pon('hips', 'forro', cascara(lambda u, v: f(1 - u, .3 + .68 * v, -.014), 40, 3, .003, cerrada=True), ang=70)
f2 = fal('tela2', .86, .215, .46, 9, .08, g=.62, y0=.06, nu=30, nv=5, rag=.3); ribete(f2, 'tr', .009, .62, 30, d=.004)
for q in (-1, 1): bola('hips', 'hueso', (q * .1, .04, .06), .17, .12, .17, 9, 5, ang=60)
# estola con letras de sepulturero, y cinturón de cadena con llaves y frascos
for q in (-1, 1):
    P = [(q * .095, .1, .185), (q * .115, -.15, .255), (q * .135, -.45, .335), (q * .14, -.72, .39)]; tira('hips', 'tab', P, [.09, .1, .11, .115], .014); tira('hips', 'tr', [(q * .14, -.7, .398), (q * .141, -.735, .404)], .125, .012)
    for i, (y, z) in enumerate(((-.1, .262), (-.3, .312), (-.5, .366))): glifo('hips', 'lu', (q * (.113 + .01 * i), y, z), .075, (i + (q > 0) * 2) % 4, luz=.9, g=.008)
cad('hips', 'dk', [(sn(a) * .232, .07 - .02 * cs(a), cs(a) * .19 - .01) for a in lin(0, TAU, 21)], .02)
for a, L in ((.95, .2), (1.45, .3), (-1.0, .27), (-1.5, .18)):
    x, z = sn(a), cs(a); p = A(x * .27, .05, z * .225); cad('hips', 'dk', [p, p + A(x * .05, -L * .5, z * .05), p + A(x * .1, -L, z * .1)], .009); c = p + A(x * .105, -L - .07, z * .105)
    pon('hips', 'lu', (np.array(torno([(-.065, .012), (-.045, .042), (.02, .044), (.045, .02)], 8)[0]) + c, torno([(-.065, .012), (-.045, .042), (.02, .044), (.045, .02)], 8)[1]), ang=60, luz=1.1); pon('hips', 'dk', (np.array(torno([(.036, .03), (.075, .026), (.085, .008)], 7)[0]) + c, torno([(.036, .03), (.075, .026), (.085, .008)], 7)[1]), ang=50); [pon('hips', 'dk', tubo([c + A(cs(b) * .05, .04, sn(b) * .05), c + A(cs(b) * .055, -.02, sn(b) * .055), c + A(cs(b) * .02, -.075, sn(b) * .02)], .006, 4), ang=60) for b in (.3, 2.4, 4.5)]
# jirones de alma bajo el ruedo
for i in range(9): a = i * TAU / 9 + .2; x, z = sn(a), cs(a); r = .26 + .08 * (i % 3); L = .16 + .1 * (i * 7 % 3) / 2; pon('hips', 'lu', tubo([(x * r, -.86, z * r), (x * r * 1.1, -.98, z * r * 1.1), (x * r * .95, -1.04 - L * .4, z * r * .95 - .03), (x * r * 1.05, -1.0 - L, z * r * 1.05 - .06)], [.004, .035, .022, .001], 5), ang=60, luz=.55)
# manto de tierra sobre los hombros, roto, con aro al cuello
def man_(u, v, d=0): a = u * TAU; i = int(u * 24 + .5) % 24; r = .1 + .27 * v ** .8; return (-sn(a) * (r * 1.28 + d), .56 - .15 * v ** 1.4 - (.09 + .05 * (i * 5 % 3)) * v ** 3 * (.6 if i % 2 else 1.5) * (1 - .6 * max(0, cs(a))), cs(a) * (r * .82 + d) - .04)
pon('chest', 'tela2', cascara(man_, 24, 5, .014, cerrada=True), ang=55); aro('chest', 'dk', .555, .23, .2, .024, 14, cz=-.035); gema('chest', (0, .5, .115), .06, 1); caj('chest', 'tr', (0, .515, .09), (.1, .06, .03), r=(-.3, 0, 0))
def mo_(k, q):
    a, fo, h = 'arm' + k, 'fore' + k, 'hand' + k
    pon(a, 'tela', loft([(.08, .1, .11, .9, 0, 0), (.02, .155, .17, .88, 0, 0), (-.12, .145, .155, .88, 0, 0), (-.34, .15, .16, .88, 0, 0)], 11), ang=66)
    D = [rnd.uniform(0, 1) for _ in range(21)]
    def mg(u, v, d=0): A_ = u * TAU; r = .075 + .12 * v ** 1.4 + d; bk = max(0, -cs(A_)); return (-sn(A_) * r * .9, .05 - (.3 + .06 * D[min(20, int(u * 20 + .5))]) * v - .2 * v ** 2 * bk, cs(A_) * r - .05 * v ** 2 * bk)
    pon(fo, 'tela', cascara(mg, 20, 5, .01, cerrada=True), ang=60); pon(fo, 'forro', cascara(lambda u, v: mg(1 - u, .25 + .74 * v, -.012), 20, 3, .003, cerrada=True), ang=70); pon(fo, 'lu', tubo([mg(i / 20, .8, .008) for i in range(20)], .007, 4, cerrado=True), ang=80, luz=.6)
    # cúbito, radio y mano de huesos largos
    for z in (-.022, .024): pon(fo, 'hueso', tubo([(0, -.05, z), (q * .008 * (1 if z > 0 else -1), -.2, z * 1.25), (0, -.36, z * .9)], [.022, .015, .021], 6), ang=65)
    pon(h, 'hueso', loft([(.03, .05, .07, .9, 0, 0), (-.02, .05, .1, .8, 0, 0), (-.07, .04, .115, .8, 0, 0)], 8), ang=60)
    if k == 'R':
        for i, z in enumerate((-.05, -.017, .017, .05)): P = [(q * .05 * cs(b), -.055 - .05 * sn(b), z * 1.25) for b in lin(-.5, 3.9, 7)]; pon(h, 'hueso', tubo(P, [.015, .017, .012, .016, .012, .014, .004], 5), ang=60)
    else:
        for i, z in enumerate((-.048, -.016, .016, .048)): l = (.17, .21, .215, .18)[i]; pon(h, 'hueso', tubo([(0, -.06, z), (q * .015, -.06 - l * .42, z * 1.3), (q * .006, -.06 - l * .75, z * 1.45), (-q * .03, -.06 - l * 1.15, z * 1.5)], [.0145, .0165, .0135, .001], 5), ang=60)
    pon(h, 'hueso', tubo([(-q * .01, 0, .05), (-q * .045, -.05, .085), (-q * .04, -.13, .09)], [.015, .015, .002], 5), ang=60)
par(mo_)
# calavera larga, con mandíbula que se mueve
pon('head', 'hueso', loft([(.075, .13, .17, .8, 0, .045), (.12, .2, .21, .8, 0, .025), (.18, .235, .25, .85, 0, .005), (.25, .26, .3, .92, 0, -.015), (.33, .27, .32, .95, 0, -.03), (.41, .22, .27, 1, 0, -.045), (.465, .1, .13, 1, 0, -.055)], 18), ang=65)
for q in (-1, 1):
    pon('head', 'os', tubo([(q * .025, .215, .128), (q * .065, .222, .136), (q * .107, .23, .095)], [.024, .048, .016], 8, ap=(1, .95)), ang=80); bola('head', 'lu', (q * .063, .218, .152), .036, .044, .03, 7, 5, luz=2.2)
    pon('head', 'hueso', tubo([(q * .014, .272, .15), (q * .06, .29, .146), (q * .115, .275, .095), (q * .135, .235, .03)], [.015, .023, .021, .008], 5), ang=65); pon('head', 'hueso', tubo([(q * .05, .15, .135), (q * .1, .16, .1), (q * .13, .185, .02)], [.016, .021, .01], 5), ang=65); pon('head', 'os', tubo([(q * .01, .15, .152), (q * .017, .185, .148)], [.013, .003], 4), ang=80)
[caj('head', 'dien', (-.052 + i * .021, .087, .125 - abs(i - 2.5) * .006), (.018, .045, .016), b=.003) for i in range(6)]
pon('head', 'os', tubo([(.07, .4, .08), (.05, .35, .115), (.085, .32, .115), (.07, .29, .135)], [.002, .006, .006, .002], 4), ang=80)
for i in range(7): a = pi + (i - 3) * .42; x, z = -sn(a) * .14, cs(a) * .145; L = .42 + .1 * (i * 5 % 3); pon('head', 'cana', tubo([(x, .34, z - .03), (x * 1.3, .15, z * 1.25 - .04), (x * 1.35, .15 - L * .5, z * 1.2 - .05), (x * 1.15, .2 - L, z * 1.15 - .02)], [.008, .022, .018, .001], 5, ap=(1, .45)), ang=70)
JM = A(0, .07, .08); V, F = nasa([(-.06, .16, .05, .012, .85), (.0, .15, .055, .0, .85), (.055, .11, .06, -.005, .85), (.075, .07, .045, -.004, .9)], 12); pon('jaw', 'hueso', (np.array(V) + A(0, -.028, .0), F), ang=62); [caj('jaw', 'dien', (-.042 + i * .021, -.002, .05 - abs(i - 2) * .008), (.018, .034, .015), b=.003) for i in range(5)]; pon('jaw', 'hueso', tubo([(0, -.04, .06), (0, -.075, .075), (0, -.13, .07)], [.022, .016, .001], 5), ang=60)
def pau(k, q, g):
    grupo(g)  # hombrera: lápida partida, calavera y púas de hueso
    c = A(q * .3, .5, -.01); M_ = lambda V: rot(np.array(V, float), rz=-q * .42) + c
    for i, (w, d, y, x) in enumerate(((.3, .34, .02, 0), (.27, .3, -.06, .035), (.22, .26, -.13, .065))):
        V, F = cascara(lambda u, v: (q * (x - .13 + w * sn(v * pi * .52)), y + .11 * cs(v * pi * .6) - .015 * abs(sn(u * 3 * pi)) * v, (u - .5) * d * (1 - .25 * v)), 9, 5, .022) if q < 0 else cascara(lambda u, v: (q * (x - .13 + w * sn(v * pi * .52)), y + .11 * cs(v * pi * .6) - .015 * abs(sn(u * 3 * pi)) * v, (.5 - u) * d * (1 - .25 * v)), 9, 5, .022); pon('chest', 'dk' if i % 2 == 0 else 'c', (M_(V), F), ang=50)
    for i, (z, L, t) in enumerate(((-.12, .34, .1), (-.04, .46, .25), (.05, .4, .4), (.12, .26, .6))): V, F = tubo(bezier([(q * .0, .08, z), (q * t * .3, .08 + L * .5, z - .02), (q * t * .7, .08 + L * .8, z - .05), (q * t * .55, .08 + L, z - .1)], 6), [.032, .03, .026, .02, .011, .001], 6); pon('chest', 'hueso', (M_(V), F), ang=60)
    craneo('chest', tuple(c + A(q * .07, .03, .11)), .82, ry=q * .55, rx=.25); [V_ for V_ in ()]
pau('R', -1, 'mo.p'); pau('L', 1, 'mo.h2')
grupo('mo.co')  # corona vieja con velas de tumba encendidas
pon('head', 'tr', cascara(lambda u, v: (-sn(u * TAU) * (.15 + .016 * v), .345 + .075 * v + .012 * cs(u * TAU), cs(u * TAU) * (.17 + .016 * v) - .03), 24, 3, .02, cerrada=True), ang=55)
for i in range(8):
    a = i * TAU / 8; x, z = -sn(a), cs(a); B = A(x * .172, .41, z * .19 - .03)
    if i % 2 == 0: H = .36 if i == 0 else .28; pon('head', 'tr', tubo([B + A(0, -.05, 0), B + A(x * .02, H * .45, z * .02), B + A(x * .06, H, z * .05)], [.045, .028, .001], 4, ap=(1.1, .4), arriba=(x, 0, z)), ang=40); gema('head', B + A(x * .022, .0, z * .022), .036, 1.0)
    else: H = .15 + .05 * (i % 3); pon('head', 'cera', tubo([B + A(0, -.02, 0), B + A(0, H * .5, 0), B + A(0, H, 0)], [.036, .031, .029], 7), ang=60); [pon('head', 'cera', tubo([B + A(cs(b) * .028, H - .01, sn(b) * .028), B + A(cs(b) * .033, H - .07 - .03 * j, sn(b) * .033)], [.009, .013], 4), ang=70) for j, b in enumerate((.4, 2.5, 4.4))]; pon('head', 'lu', tubo([B + A(0, H, 0), B + A(0, H + .045, 0), B + A(.008, H + .13, -.01)], [.01, .026, .001], 6), ang=80, luz=2.0)
grupo('mo.bas')  # báculo: pala de enterrador hecha cetro, con el alma en una jaula de costillas
pon('handR', 'madera', tubo([(0, -.05, -.92), (.008, -.042, -.4), (-.008, -.056, .15), (.006, -.045, .7), (0, -.05, 1.08)], [.026, .029, .027, .029, .034], 7), ang=65); [pon('handR', 'dk', tubo([(cs(a) * .036, -.05 + sn(a) * .036, z) for a in lin(0, TAU, 9)[:-1]], .011, 4, cerrado=True), ang=80) for z in (-.86, -.2, .22, .95, 1.05)]
V, F = prisma([(-.075, 0), (-.085, -.1), (-.06, -.2), (0, -.27), (.06, -.2), (.085, -.1), (.075, 0)], .022, 'xz'); V = np.array(V); pon('handR', 'dk', (V + A(0, -.05, -.9), F), bisel=.005, ang=40)
bola('handR', 'lu', (0, -.05, 1.32), .2, .2, .2, 10, 7, luz=2.1)
for i in range(6): a = i * TAU / 6; d = A(cs(a), sn(a), 0); pon('handR', 'hueso', tubo(bezier([A(0, -.05, 1.08), A(0, -.05, 1.14) + d * .22, A(0, -.05, 1.42) + d * .22, A(0, -.05, 1.62 + .1 * (i % 2)) + d * .05], 7), [.03, .026, .025, .022, .019, .013, .001], 5), ang=60)
cad('handR', 'dk', [(.1, -.05, 1.2), (.17, -.05, 1.08), (.14, -.05, .98)], .008); pon('handR', 'tr', (np.array(torno([(0, .045), (.03, .04), (.07, .022), (.085, .006)], 8, 'z')[0]) + A(.14, -.05, .9), torno([(0, .045), (.03, .04), (.07, .022), (.085, .006)], 8, 'z')[1]), ang=55)

# ---------- La Novia de la ciénaga: curandera ahogada; vestido de nenúfar al revés, velo roto y la boca cosida con hilo de oro
esq('no', hy=1.12, sw=.23, ua=.32, fa=.31, th=.5, sy=.59, ny=.75)
grupo('no.p')
SN = [(-.24, .28, .21), (-.15, .22, .176), (-.06, .2, .16), (.03, .225, .182), (.12, .27, .228), (.19, .295, .248), (.26, .3, .235), (.32, .285, .2), (.37, .235, .165)]; ZN = zt(SN)
tor('chest', 'tela', [(a, b, c, .88, 0, 0) for a, b, c in SN], 18); pon('chest', 'skin', loft([(.3, .25, .17, .9, 0, -.008), (.37, .17, .14, .95, 0, -.008), (.42, .115, .118, 1, 0, -.004), (.5, .096, .104, 1, 0, 0), (.62, .094, .104, 1, 0, .008)], 14), ang=75)
# encaje del pecho hecho de raíces y perlas
for q in (-1, 1):
    for i in range(3): P = [(q * (.02 + .03 * i), -.18 + .02 * i), (q * (.05 + .035 * i), -.02), (q * (.03 + .045 * i), .14), (q * (.075 + .025 * i), .3)]; pon('chest', 'raiz', tubo([(x, y, ZN(x, y) + .006) for x, y in P], [.009, .008, .007, .003], 4), ang=70)
    [bola('chest', 'perla', (q * x, y, ZN(x, y) + .012), .024, .024, .02, 6, 4) for x, y in ((.05, .05), (.09, .16), (.04, .2))]
# cinta de la ley en la garganta, con el sello de la ciudad
tor('chest', 'raiz', [(.47, .118, .124, 1, 0, .002), (.525, .112, .12, 1, 0, .004)], 14); pon('chest', 'tr', (np.array(esfera(.075, .075, .025, 9, 5)[0]) + A(0, .492, .066), esfera(.075, .075, .025, 9, 5)[1]), ang=50); [tira('chest', 'raiz', [(q * .01, .47, .07), (q * .03, .38, .095), (q * .024, .27, .14)], [.022, .026, .02], .006) for q in (-1, 1)]
f = fal('tela', 1.17, .14, .46, 13, .07, y0=.1, nu=36, nv=6, rag=.13, cola=.16)
for i in range(7): petalo(.3 + i * (TAU - .6) / 6, .46, .98, .15, .47, 'tela2' if i % 2 else 'pet', .11, tr=0, cola=.2, nv=6, ab=.05)
for i in range(7): petalo(.75 + i * (TAU - 1.5) / 6, .42, .55, .16, .36, 'pet' if i % 2 else 'tela2', .12, tr=0, nv=5, ab=.06, p=.6)
# algas, cinturón de raíces y hojas de nenúfar pegadas al ruedo
[aro('hips', 'raiz', y, .29, .225, .013, 18, fn=lambda p, i_=i: (p[0], p[1] + .018 * sn(p[0] * 30 + i_ * 2), p[2])) for i, y in enumerate((.09, .12))]
r_ = random.Random(5)
for i in range(13):
    a = r_.uniform(0, TAU); L = r_.uniform(.35, .85); x, z = -sn(a), cs(a); k = lambda v: .15 + .33 * v ** .85 + .035
    P = [(x * k(v) + .02 * sn(v * 9 + i), .1 - 1.05 * v, z * k(v) * .84) for v in lin(0, L, 5)]; pon('hips', 'alga' if i % 2 else 'alga2', tubo(P, [.012, .018, .018, .014, .001], 4, ap=(1.4, .45), arriba=(x, 0, z)), ang=70)
def nenufar(h, rol, c, r, rx=0, ry=0, rz=0): V, F = prisma([(0, 0)] + [(sn(a) * r, cs(a) * r) for a in lin(.35, TAU - .35, 11)], .014, 'xz'); pon(h, rol, (rot(rot(V, ry=ry), rx=rx, rz=rz) + A(*c), F), ang=40)
for a, y, r in ((.6, -.82, .12), (2.2, -.7, .1), (3.6, -.88, .13), (5.0, -.6, .09), (5.7, -.92, .1)): x, z = -sn(a), cs(a); k = .15 + .33 * ((.1 - y) / 1.17) ** .85 + .05; nenufar('hips', 'hoja', (x * k, y, z * k * .84), r, rx=z * 1.05, rz=-x * 1.05, ry=a)
def flor(h, c, s, n=(0, 1, 0), m=7, luz=1.5, rol='pet'):
    n = A(*n) / np.linalg.norm(n); e1 = np.cross([.1, .2, 1], n); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); c = A(*c)
    for k, mm, r, z in ((0, m, 1, .1), (.45, m - 2, .72, .3)):
        for i in range(mm): a = k + i * TAU / mm; d = e1 * cs(a) + e2 * sn(a); pon(h, rol, tubo([c, c + d * r * .55 * s + n * z * .7 * s, c + d * r * s + n * (z + .28) * s], [.1 * s, .24 * s, .008 * s], 5, ap=(1, .3), arriba=n), ang=55)
    bola(h, 'lu', c + n * .22 * s, .36 * s, .36 * s, .36 * s, 7, 5, luz=luz)
flor('chest', (.1, .33, .115), .07, (.3, .3, 1))
def no_(k, q):
    a, fo, h = 'arm' + k, 'fore' + k, 'hand' + k
    pon(a, 'tela', loft([(.06, .09, .1, .9, 0, 0), (.02, .125, .138, .88, 0, 0), (-.1, .118, .126, .88, 0, 0), (-.33, .096, .102, .88, 0, 0)], 11), ang=70); [aro(a, 'raiz', y, .118, .124, .008, 10, fn=lambda p: (p[0], p[1] + p[2] * .5, p[2])) for y in (-.1, -.2)]
    D = [rnd.uniform(0, 1) for _ in range(19)]
    def mg(u, v, d=0): b = u * TAU; r = .062 + .13 * v ** 1.6 + d; bk = max(0, -cs(b)); j = min(18, int(u * 18 + .5)); return (-sn(b) * r * .9, .04 - (.29 + .1 * D[j]) * v - .34 * v ** 2 * bk, cs(b) * r - .06 * v ** 2 * bk)
    pon(fo, 'tela', cascara(mg, 18, 6, .007, cerrada=True), ang=68); pon(fo, 'forro', cascara(lambda u, v: mg(1 - u, .3 + .69 * v, -.01), 18, 3, .003, cerrada=True), ang=70); pon(fo, 'pet', tubo([mg(i / 18, 1, .004) for i in range(18)], .008, 4, cerrado=True), ang=80)
    pon(fo, 'skin', loft([(-.12, .07, .076, .95, 0, 0), (-.32, .062, .068, .95, 0, 0)], 9), ang=75); pon(h, 'skin', loft([(.05, .058, .066, .95, 0, 0), (0, .066, .088, .85, 0, 0), (-.045, .058, .096, .8, 0, 0)], 8), ang=75)
    for i, z in enumerate((-.036, -.012, .013, .037)): l = (.12, .15, .152, .125)[i]; pon(h, 'skin', tubo([(0, -.035, z), (q * .012, -.035 - l * .5, z * 1.15), (-q * .012, -.035 - l, z * 1.2)], [.0135, .0125, .009], 5), ang=80); pon(h, 'alga', tubo([(-q * .01, -.03 - l * .95, z * 1.2), (-q * .022, -.035 - l * 1.25, z * 1.22)], [.0095, .001], 4), ang=70)
    pon(h, 'skin', tubo([(-q * .015, .005, .036), (-q * .04, -.03, .06), (-q * .032, -.085, .062)], [.016, .017, .008], 5), ang=80)
par(no_)
# farol de nenúfar en la mano izquierda: la luz que siguen los perdidos
cad('handL', 'raiz', [(0, -.07, .02), (.01, -.2, .03), (0, -.3, .03)], .008); flor('handL', (0, -.36, .03), .13, (0, -1, .1), 8, 2.2)
grupo('no.pelo')
def cn_(u, v): a = u * TAU; fr = max(0, cs(a)); r = .168 + .005 * cs(16 * a) * (1 - v); y0 = .0 + .33 * fr ** .5; t = v * pi / 2 * .98; return (-sn(a) * r * cs(t) ** .8, y0 + (.452 - y0) * sn(t), cs(a) * r * 1.05 * cs(t) ** .8 - .014)
pon('head', 'hr', cascara(cn_, 32, 6, .013, cerrada=True), ang=60)
for i, (a, L, w) in enumerate(((1.05, .74, .036), (-1.05, .84, .034), (1.4, .9, .042), (-1.4, .78, .044), (1.85, .7, .04), (-1.85, .82, .042), (2.4, .8, .046), (-2.4, .74, .046), (pi, .84, .05), (.72, .5, .02), (-.74, .42, .02))):
    x, z = -sn(a), cs(a); e = .02 if abs(a) > 1 else .0; pon('head', 'hr' if i % 3 else 'hr2', tubo(bezier([(x * .14, .33 if abs(a) > 1 else .36, z * .15 - .01), (x * .21, .12, z * .2 - .02), (x * (.17 + e), .1 - L * .5, z * .16 + (.05 if abs(a) < 2 else -.02)), (x * (.2 + e), .2 - L, z * .17 + (.06 if abs(a) < 2 else -.05))], 9), [.012, w * .85, w, w, w * .95, w * .85, w * .6, w * .35, .001], 5, ap=(1, .55), arriba=(x, 0, z)), ang=70)
# la boca cosida
for i in range(5): x = -.034 + i * .017; zz = .152 - abs(i - 2) * .0035; pon('head', 'hilo', tubo([(x - .004, .1135, zz), (x + .004, .083, zz)], [.0042, .0042], 4), ang=80, luz=.35)
pon('head', 'hilo', tubo([(.042, .1, .144), (.062, .075, .137), (.058, .03, .125), (.066, -.02, .118)], [.004, .004, .0035, .002], 4), ang=80, luz=.35)
grupo('no.velo')  # velo rasgado: cae de la corona hasta la cintura
D9 = [r_.uniform(0, 1) for _ in range(27)]
def vel(u, v, d=0):
    a = pi + (u - .5) * 3.7; j = min(26, int(u * 26 + .5)); L = .98 + .16 * D9[j] - .24 * abs(u - .5) * 2; t = min(1, v * 4); r = (.075 + .125 * sn(t * pi / 2) + .11 * max(0, v - .25) + .018 * sn(u * 40) * v + d); y = .47 - .1 * (1 - cs(t * pi / 2)) - L * max(0, v - .12) / .88 * (1 - 0); return (-sn(a) * r * 1.1, y, cs(a) * r * 1.02 - .02 - .06 * v)
pon('head', 'velo', cascara(vel, 27, 9, .006), ang=70); lig('head', 'velo', cascara(vel, 14, 6, .006), ang=70); pon('head', 'pet', tubo([vel(u, 1, .003) for u in lin(0, 1, 27)], .008, 4), ang=80)
pon('head', 'velo2', cascara(lambda u, v: A(*vel(.12 + .76 * u, .1 + .58 * v, .035)), 19, 5, .006), ang=70)
grupo('no.co')  # corona de raíces y nenúfares
[pon('head', 'raiz', tubo([(sn(a) * (.17 + .008 * sn(5 * a + k)), .372 + .022 * cs(a) + .016 * sn(4 * a + k * 2), cs(a) * (.182 + .008 * sn(5 * a + k)) - .014) for a in lin(0, TAU, 21)[:-1]], .0125, 4, cerrado=True), ang=70) for k in (0, 1.6, 3.1)]
for a, s, rr in ((.55, .105, 7), (-.5, .085, 7), (1.5, .08, 6), (-1.45, .095, 7), (2.6, .08, 6), (-2.5, .085, 6)): x, z = sn(a), cs(a); flor('head', (x * .178, .395 + .02 * z, z * .188 - .014), s, (x, .75, z), rr, 1.7)
for i, a in enumerate((.1, .95, -.95, 2.0, -2.0)): x, z = sn(a), cs(a); L = (.3, .22, .25, .2, .24)[i]; pon('head', 'raiz', tubo([(x * .17, .38, z * .18 - .014), (x * .2, .38 + L * .55, z * .2 - .02), (x * (.17 if i % 2 else .25), .38 + L, z * .2 - .05)], [.014, .01, .001], 4), ang=60)

# ---------- El Astado: raíces trenzadas, cráneo de ciervo y una cornamenta que todavía crece
esq('as', hy=1.1, sw=.37, ua=.44, fa=.46, th=.5, sy=.64, ny=.8, nz=.16, jy=.0, jz=.1)
grupo('as.p')
SAst = [(-.26, .3, .25), (-.12, .3, .27), (.04, .42, .36), (.2, .58, .44), (.36, .68, .45), (.5, .6, .4), (.62, .36, .32), (.72, .24, .26)]
r_ = random.Random(9)
pon('chest', 'madera', loft([(y, a, b, .85, 0, .01) for y, a, b in SAst], 18, fn=lambda p, i: [p[0] * (1 + .05 * sn(math.atan2(p[0], p[2]) * 7 + i)), p[1], p[2] * (1 + .05 * sn(math.atan2(p[0], p[2]) * 7 + i))]), ang=55)
Ya, Wa, Da = zip(*SAst); sup_ = lambda a, y, d=.0: A(sn(a) * (np.interp(y, Ya, Wa) / 2 + d), y, cs(a) * (np.interp(y, Ya, Da) / 2 + d) + .01)
for i in range(12):  # raíces que suben torciéndose; adelante se abren y dejan ver el corazón
    a0 = i * TAU / 12 + .26; gi = .7 if i % 2 else -.55; P = []
    for v in lin(0, 1, 7):
        a = a0 + gi * v; y = -.28 + .86 * v; fr = ((a + pi) % TAU) - pi
        if abs(fr) < .5 and .02 < y < .42: a += (1 if fr >= 0 else -1) * (.5 - abs(fr)) * .9
        P.append(sup_(a, y, .018))
    pon('chest', 'rama' if i % 3 else 'madera2', tubo(P, [.02, .038, .044, .046, .044, .036, .014], 5), ang=62)
pon('chest', 'os', cascara(lambda u, v: (-sn(u * TAU) * .12 * v ** .6 * (1 + .12 * cs(4 * u * TAU)), .22 + cs(u * TAU) * .19 * v ** .6, .235 - .035 * v ** 2), 14, 3, .006, cerrada=True), ang=60); bola('chest', 'lu', (0, .22, .235), .13, .19, .09, 9, 6, luz=1.9)
for q in (-1, 1): [pon('chest', 'rama', tubo(bezier([(q * .16, y + .03, .19), (q * .13, y + .02, .27), (q * .07, y, .29), (q * .015, y - .035, .272)], 5), [.02, .022, .018, .012, .001], 4), ang=60) for y in (.33, .23, .13)]
for a, y, L in ((.5, .36, .16), (-.55, .1, .16), (.45, .02, .14), (-.4, .4, .13)): p = sup_(a, y, .03); p2 = sup_(a * 1.6, y + L * .6, .04); pon('chest', 'lu', tubo([p, (p + p2) / 2 + A(0, .02, .01), p2], [.004, .01, .001], 4), luz=1.3)
# melena de hojas: del verde al otoño
for y, rx, rz, n, L, w, s, r in ((.44, .4, .28, 20, .3, .15, 3, 'hoja'), (.53, .35, .27, 18, .28, .15, 4, 'hoja2'), (.62, .27, .24, 15, .26, .14, 5, 'hoja3'), (.71, .18, .19, 11, .22, .12, 6, 'hoja')): corona('chest', r, y, rx, rz, n, L, w, baja=.62, cz=.0, cae=.3, seed=s, gr=.22)
# hongos de repisa y un arbolito que le nació en el hombro
for a, y, s in ((1.75, .12, .1), (1.95, .03, .075), (1.6, -.03, .06)): p = sup_(a, y, .01); pon('chest', 'hongo', (np.array(loft([(0, s * 1.5, s * 1.3, 1, 0, 0), (.02, s * 1.7, s * 1.5, 1, 0, 0), (.045, s * .9, s * .8, 1, 0, 0)], 9)[0]) + p, loft([(0, 1, 1, 1, 0, 0), (.02, 1, 1, 1, 0, 0), (.045, 1, 1, 1, 0, 0)], 9)[1]), ang=50)
pon('chest', 'rama', tubo(bezier([(-.22, .5, -.16), (-.26, .72, -.24), (-.2, .9, -.22), (-.3, 1.12, -.28)], 6), [.04, .032, .027, .022, .016, .002], 6), ang=60); [pon('chest', 'rama', tubo([p, A(*p) + d * .6, A(*p) + d], [.014, .01, .001], 4), ang=60) for p, d in (((-.245, .82, -.22), A(-.16, .12, .04)), ((-.24, .95, -.235), A(.14, .1, -.04)))]
for c, s in (((-.31, 1.14, -.28), .22), ((-.42, .98, -.19), .17), ((-.1, 1.06, -.28), .17), ((-.27, 1.0, -.38), .16)):
    for i in range(9): d = A(r_.gauss(0, 1), r_.gauss(.1, .8), r_.gauss(0, 1)); d /= np.linalg.norm(d); hoja('chest', 'oto' if i % 3 else 'oto2', A(*c) + d * s * .45, s * .75, s * .62, r_.uniform(-1.4, 1.4), r_.uniform(0, 6.3))
# cadera, paño de musgo y cola de raíz
pon('hips', 'madera', loft([(-.14, .28, .24, .85, 0, 0), (-.04, .36, .3, .85, 0, 0), (.06, .34, .29, .85, 0, 0), (.14, .29, .25, .85, 0, 0)], 13), ang=60); corona('hips', 'musgo', .06, .19, .165, 15, .34, .12, baja=1.4, cae=.1, seed=8, gr=.25); corona('hips', 'hoja2', .1, .19, .165, 12, .2, .11, baja=1.1, cae=.2, seed=12, gr=.25)
cola([(0, 0, 0), (.02, -.12, -.14), (-.03, -.3, -.22), (.03, -.5, -.24)], [.05, .042, .03, .012], 8, .14, 'musgo')
def as_(k, q):
    a, fo, h, t, s = 'arm' + k, 'fore' + k, 'hand' + k, 'th' + k, 'sh' + k
    pon(a, 'madera', loft([(.1, .14, .16, .9, 0, 0), (.02, .22, .23, .85, 0, 0), (-.16, .17, .18, .85, 0, 0), (-.44, .13, .14, .9, 0, 0)], 10), ang=60); [pon(a, 'rama', tubo([(cs(b + v * 1.8) * (.105 - .035 * v), .06 - .5 * v, sn(b + v * 1.8) * (.11 - .035 * v)) for v in lin(0, 1, 6)], [.012, .03, .032, .03, .025, .008], 5), ang=62) for b in (.4, 2.5, 4.4)]
    corona(a, 'hoja' if q > 0 else 'hoja2', .1, .13, .13, 11, .26, .14, baja=.8, cae=.35, seed=10 + q, gr=.24); corona(a, 'hoja3', .02, .13, .13, 9, .2, .12, baja=1.1, cae=.25, seed=15 + q, gr=.24)
    pon(fo, 'madera', loft([(.05, .13, .14, .9, 0, 0), (-.1, .175, .18, .85, 0, 0), (-.3, .165, .17, .85, 0, 0), (-.46, .11, .13, .9, 0, 0)], 10), ang=60)
    for i in range(5): b = i * TAU / 5 + .4; V, F = cascara(lambda u, v: ((.082 + .03 * v) * cs(b + (u - .5) * .9), -.04 - .3 * v - .05 * (1 - (2 * u - 1) ** 2) * v, (.086 + .03 * v) * sn(b + (u - .5) * .9)), 4, 4, .02); pon(fo, 'corteza', (V, F), ang=45)
    [pon(fo, 'rama', tubo([(q * .05, y, -.07), (q * .08, y + .05, -.15), (q * .06, y + .13, -.21)], [.026, .018, .001], 5), ang=60) for y in (-.05, -.2)]; pon(fo, 'lu', tubo([(q * .06, -.1, .095), (q * .03, -.22, .115), (q * .06, -.35, .1)], [.003, .009, .001], 4), luz=1.1)
    pon(h, 'madera', loft([(.06, .11, .12, .9, 0, 0), (-.02, .13, .17, .85, 0, 0), (-.1, .1, .18, .8, 0, 0)], 9), ang=60)
    for i, z in enumerate((-.07, -.024, .024, .07)): l = (.27, .33, .34, .28)[i]; pon(h, 'rama', tubo([(0, -.07, z), (q * .05, -.07 - l * .45, z * 1.35), (q * .015, -.07 - l * .8, z * 1.5), (-q * .05, -.07 - l * 1.15, z * 1.5)], [.03, .029, .02, .001], 5), ang=60)
    pon(h, 'rama', tubo([(-q * .02, -.01, .08), (-q * .09, -.09, .13), (-q * .08, -.22, .14)], [.03, .027, .001], 5), ang=60)
    # patas de ciervo
    pon(t, 'madera', loft([(.1, .17, .22, .85, 0, 0), (-.06, .22, .29, .85, 0, .015), (-.26, .18, .22, .85, 0, .03), (-.46, .125, .14, .9, 0, .03), (-.54, .11, .12, .9, 0, .02)], 11), ang=60); [pon(t, 'rama', tubo([(cs(b + v * 1.5) * (.11 - .05 * v), .06 - .54 * v, sn(b + v * 1.5) * (.13 - .06 * v) + .02) for v in lin(0, 1, 5)], [.012, .03, .032, .026, .01], 5), ang=62) for b in (.9, 3.3, 5.2)]
    pon(s, 'madera', loft([(.06, .11, .125, .9, 0, .02), (-.08, .115, .13, .9, 0, -.03), (-.24, .085, .095, .9, 0, -.06), (-.4, .08, .09, .9, 0, -.02), (-.47, .1, .11, .9, 0, .01)], 9), ang=62); corona(s, 'musgo', -.33, .05, .055, 9, .2, .08, baja=1.6, cz=-.03, cae=0, seed=20 + q, gr=.3)
    for e in (-1, 1): V, F = loft([(-.565, .085, .19, .8, e * .044, .05), (-.52, .08, .16, .8, e * .042, .035), (-.45, .055, .08, .85, e * .026, .01)], 8); pon(s, 'garra', (V, F), ang=45)
par(as_)
# cuello y cráneo de ciervo, largo, con mandíbula
pon('chest', 'madera2', nasa([(-.06, .26, .28, .66, .9), (.06, .22, .25, .74, .9), (.17, .18, .21, .82, .9)], 11), ang=60)
CZ = [(-.13, .15, .16, .15, .95), (-.06, .22, .23, .16, .92), (.03, .24, .24, .15, .9), (.1, .2, .2, .125, .88), (.18, .14, .15, .09, .88), (.3, .115, .11, .06, .88), (.38, .1, .085, .045, .88), (.415, .06, .05, .04, .9)]
pon('head', 'hueso', nasa(CZ, 14), ang=58)
for q in (-1, 1):
    pon('head', 'os', tubo([(q * .085, .15, .11), (q * .115, .165, .06), (q * .115, .165, .0)], [.016, .05, .014], 7, ap=(.6, 1)), ang=80); bola('head', 'lu', (q * .117, .165, .062), .03, .06, .06, 7, 5, luz=2.4)
    pon('head', 'hueso', tubo([(q * .06, .24, .13), (q * .115, .235, .08), (q * .125, .2, -.02)], [.012, .024, .008], 5), ang=60); pon('head', 'os', tubo([(q * .018, .085, .34), (q * .024, .1, .27), (q * .014, .11, .23)], [.01, .014, .002], 5), ang=80); [pon('head', 'hueso', tubo([(q * .04, .02, z), (q * .043, -.02, z + .004)], [.012, .006], 4), ang=60) for z in (.2, .235, .27, .305)]; pon('head', 'hueso', tubo([(q * .025, .02, .385), (q * .027, -.055, .4)], [.013, .001], 4), ang=60)
    for i in range(3): hoja('head', ('hoja', 'hoja3', 'hoja2')[i], (q * .1, .16 - .03 * i, -.05), .26 - .03 * i, .1, -.3, 0, -q * (1.25 + .3 * i))
JM = A(0, .0, .1); V, F = nasa([(-.12, .15, .07, .035, .85), (.0, .12, .055, .0, .85), (.14, .075, .04, -.02, .85), (.26, .06, .035, -.02, .9)], 9); pon('jaw', 'hueso', (np.array(V) + A(0, .0, .0), F), ang=58); [pon('jaw', 'hueso', tubo([(q * .022, -.01, .235), (q * .024, .045, .24)], [.011, .001], 4)) for q in (-1, 1)]
corona('head', 'musgo', .02, .09, .08, 9, .3, .11, baja=1.6, cz=.0, cae=0, seed=31, gr=.3, a0=.9, a1=TAU - .9); [pon('head', 'raiz2', tubo([(q * .1, .05, z), (q * .12, -.12, z + .02), (q * .09, -.3 - .1 * abs(z), z - .01)], [.014, .012, .001], 4), ang=60) for q in (-1, 1) for z in (.0, .09)]
def asta(q, g):
    grupo(g); B = A(q * .085, .25, -.02); P = bezier([B, B + A(q * .22, .3, -.2), B + A(q * .72, .42, -.18), B + A(q * .78, 1.02, .08)], 11); pon('head', 'asta', tubo(P, [.062, .058, .055, .053, .051, .048, .043, .037, .029, .018, .001], 7), ang=58); bola('head', 'asta', B, .15, .08, .15, 8, 5)
    for i, d, r in ((1, (.05, .28, .3), .036), (3, (.02, .36, .2), .036), (5, (.12, .4, .12), .034), (7, (.3, .16, .1), .028), (8, (-.14, .3, .05), .022)): d = A(q * d[0], d[1], d[2]); p = P[i]; pon('head', 'asta', tubo([p, p + d * .5 + A(0, -.03, .03), p + d], [r, r * .75, .001], 6), ang=58)
    # musgo que cuelga, brotes y las ofrendas que le amarran los del pueblo
    for i in (2, 4, 6): p = P[i]; [pon('head', 'musgo', tubo([p + A(x, -.02, 0), p + A(x * 1.2, -.14, .01), p + A(x, -.24 - .1 * abs(x) * 10, 0)], [.022, .016, .001], 4, ap=(1.3, .5)), ang=60) for x in (-.03, .03)]
    for i in (4, 6, 8): [hoja('head', ('hoja', 'hoja3')[j], P[i] + A(0, .02, 0), .15, .09, -.5 + j, q * (1 + j * 2.0)) for j in (0, 1)]
    p = P[5]; pon('head', 'cinta', tubo([p + A(cs(b) * .056, sn(b) * .056, 0) for b in lin(0, TAU, 8)[:-1]], .014, 4, cerrado=True), ang=60); [tira('head', 'cinta', [p + A(x * .3, -.04, .03), p + A(x, -.2, .06), p + A(x * .6, -.36, .03)], .04, .006) for x in (-.03, .05)]; p = P[7]; cad('head', 'raiz2', [p, p + A(0, -.1, .02)], .006); T_ = torno([(0, .05), (.03, .044), (.08, .026), (.095, .008)], 7); pon('head', 'tr', (np.array(T_[0]) + p + A(0, -.19, .02), T_[1]), ang=50)
asta(-1, 'as.a1'); asta(1, 'as.a2')

# ---------- El Quebrantarocas: cantera a medio cortar, con el andamio y las vías todavía encima
esq('qu', hy=1.02, sw=.54, ua=.42, fa=.42, th=.44, sy=.6, ny=.66, nz=.2, jy=.02, jz=.1)
grupo('qu.p')
R_ = lambda h, rol, c, s, sd, n=15, r=None: roca(h, rol, c, s, sd, n, r, bis=.022)
R_('chest', 'pie', (0, .2, .0), (1.02, .86, .74), 3, 20); R_('chest', 'pie', (-.05, .52, -.2), (1.0, .52, .62), 5, 17); R_('chest', 'pie2', (-.33, .36, .14), (.5, .5, .46), 8); R_('chest', 'pie2', (.35, .3, .12), (.46, .56, .44), 11); R_('chest', 'pie2', (0, -.12, .05), (.6, .4, .5), 12)
for x, y, z, s, sd in ((-.3, .72, -.1, .2, 21), (-.12, .74, -.02, .15, 22), (.05, .66, .1, .17, 23)): R_('chest', 'pie2', (x, y, z), (s * 1.2, s * .8, s), sd, 11)
# corazón de cristal en el pecho
for i, (x, y, L, w, rz) in enumerate(((0, .12, .34, .075, 0), (-.085, .11, .24, .055, .35), (.085, .12, .25, .055, -.35), (-.05, .2, .19, .045, .15), (.05, .06, .17, .045, -.6))): cristal('chest', 'lu', (x, y, .33), L, w, .5 if i == 0 else .75, rz, 1.7)
for a, L in ((.5, .3), (2.2, .26), (3.6, .28), (5.3, .3)): c = A(cs(a) * .13, .2 + sn(a) * .14, .39); e = A(cs(a) * (.13 + L), .2 + sn(a) * (.14 + L * .7), .33); m = (c + e) / 2 + A(.03, -.03, .03); pon('chest', 'lu', tubo([c, m, e], [.022, .014, .001], 4), luz=1.2)
R_('hips', 'pie2', (0, -.02, 0), (.62, .42, .48), 31, 16); R_('hips', 'pie', (0, -.16, .12), (.34, .3, .26), 32, 12)
# cabeza hundida entre los hombros, con ceja de piedra y mandíbula
R_('head', 'pie2', (0, .13, .04), (.42, .36, .4), 41, 17); R_('head', 'pie', (0, .235, .15), (.42, .13, .22), 42, 13); [pon('head', 'lu', tubo([(q * .045, .15, .222), (q * .1, .165, .215), (q * .145, .18, .17)], [.012, .026, .008], 5, ap=(1, .8)), luz=2.4) for q in (-1, 1)]; R_('jaw', 'pie', (0, .0, .06), (.34, .15, .24), 43, 13)
def qu_(k, q):
    a, fo, h, t, s = 'arm' + k, 'fore' + k, 'hand' + k, 'th' + k, 'sh' + k; sd = 50 if q < 0 else 70
    R_(a, 'pie', (q * .04, .04, 0), (.5, .46, .48), sd, 16); R_(a, 'pie2', (q * .02, -.24, 0), (.32, .36, .34), sd + 1, 13); R_(a, 'corte' if q > 0 else 'pie2', (q * .12, .2, -.02), (.3, .2, .34), sd + 2, 12)
    R_(fo, 'pie', (q * .02, -.2, .0), (.44, .5, .46), sd + 3, 17); R_(fo, 'pie2', (q * .1, -.05, -.06), (.3, .3, .32), sd + 4, 12); pon(fo, 'lu', tubo([(q * .02, -.06, .22), (q * .06, -.18, .25), (-q * .02, -.32, .23)], [.003, .02, .001], 4), luz=1.1)
    # puño: bloque y dedos de cantera
    R_(h, 'pie2', (0, -.08, .0), (.46, .38, .48), sd + 5, 16)
    for i, z in enumerate((-.14, 0, .14)): caj(h, 'corte' if i == 1 else 'pie', (q * .02, -.26, z * 1.05), (.32, .2, .135), (0, .06 * (i - 1), 0), b=.022); cristal(h, 'lu', (q * .14, -.2, z), .13, .03, 0, -q * 1.3, .8)
    caj(h, 'pie', (-q * .2, -.13, .17), (.15, .24, .16), (.3, 0, q * .2), b=.022)
    R_(t, 'pie', (q * .13, -.16, .0), (.36, .5, .4), sd + 6, 15); R_(s, 'pie2', (q * .15, -.2, .02), (.38, .44, .42), sd + 7, 15); R_(s, 'pie', (q * .16, -.46, .06), (.44, .2, .54), sd + 8, 15); [R_(s, 'pie2', (q * .16 + x, -.49, .3), (.15, .12, .14), sd + 9 + i, 10) for i, x in enumerate((-.13, 0, .13))]
par(qu_)
for h, c, s, sd in (('chest', (-.18, .78, -.22), (.62, .12, .44), 90), ('armR', (-.06, .25, -.02), (.42, .12, .42), 91), ('foreR', (-.1, .1, -.08), (.26, .08, .26), 93), ('head', (0, .31, .0), (.3, .08, .26), 94), ('shL', (.17, .02, .1), (.28, .08, .24), 95)): R_(h, 'musgo', c, s, sd, 15)
corona('chest', 'musgo', .74, .4, .3, 13, .2, .14, baja=1.2, cz=-.2, cae=.1, seed=44, gr=.25, a0=2.0, a1=4.6)
grupo('qu.m')  # lo que dejaron los mineros
# escalones de corte: piedra fresca, más clara, en el hombro izquierdo y la espalda
for i, (x, y, z, w, hh, d) in enumerate(((.34, .66, -.2, .46, .2, .5), (.27, .83, -.24, .32, .18, .4), (.2, .98, -.27, .2, .15, .28), (.44, .52, -.36, .3, .26, .26))): caj('chest', 'corte', (x, y, z), (w, hh, d), (0, .12, -.06), b=.012); [caj('chest', 'os', (x - w * .3 + j * w * .3, y + .01, z + d / 2 + .003), (.018, hh * .62, .012), (0, .12, -.06), b=.002) for j in range(3)]
VI_ = lambda P, r=.032, rol='madera', h='chest': pon(h, rol, tubo(P, r, 5), ang=40)
for x in (-.36, -.02): VI_([(x, -.1, -.46), (x - .02, .5, -.52), (x - .03, 1.12, -.5)])
for y in (.12, .5, .88): VI_([(-.46, y, -.5), (.1, y + .03, -.52)], .026)
VI_([(-.38, .14, -.5), (.0, .86, -.54)], .022, 'madera2'); caj('chest', 'madera2', (-.2, 1.1, -.42), (.56, .035, .3), (.06, 0, .05), b=.006); [caj('chest', 'madera', (-.4 + i * .1, 1.125, -.42), (.075, .03, .32), (.06, 0, .05), b=.006) for i in range(5)]
for x in (-.13, -.02): VI_([(x - .2, 1.12, -.3), (x - .22, .62, .2), (x - .2, .3, .42)], .017, 'madera')
for i in range(6): t = i / 5.5 + .06; p = (A(-.33, 1.12, -.3) * (1 - t) + A(-.34, .34, .4) * t) + A(0, .0, .07 * sn(t * pi)); VI_([p, p + A(.11, 0, 0)], .013, 'madera2')
# riel doblado que le cruza la espalda y sale por el hombro, soga y pico clavado
[VI_(bezier([(.5 + d, -.05, -.4), (.62 + d, .5, -.5), (.62 + d, 1.0, -.3), (.86 + d, 1.3, -.12)], 7), .024, 'dk') for d in (0, .15)]; [VI_([p, p + A(.15, 0, 0)], .03, 'madera2') for p in [A(*x) for x in bezier([(.5, -.05, -.41), (.62, .5, -.51), (.62, 1.0, -.31), (.86, 1.3, -.13)], 6)][1:5]]
pon('chest', 'soga', tubo([(sn(a) * .53, .1 + .3 * sn(a), cs(a) * .42) for a in lin(0, TAU, 19)[:-1]], .028, 5, cerrado=True), ang=60)
VI_([(-.18, .06, .0), (-.3, .32, .04)], .001, 'madera', 'armR'); VI_([(-.12, .2, .1), (-.42, .56, .14)], .024, 'madera', 'armR'); pon('armR', 'dk', tubo(bezier([(-.36, .08, .12), (-.16, .13, .12), (-.02, .26, .12), (.06, .46, .12)], 7) if 0 else [(-.33, .06, .11), (-.2, .13, .11), (-.09, .24, .11), (-.03, .4, .11)], [.002, .03, .032, .002], 5), ang=50)
for i, (x, z) in enumerate(((.24, .14), (-.24, .14))): pass
grupo('qu.k1')
for x, z, L, w, rz, rx in ((-.36, .02, .5, .075, .5, -.1), (-.26, -.1, .66, .085, .22, -.25), (-.47, -.08, .4, .065, .75, -.2), (-.2, .08, .34, .055, .1, .15)): cristal('chest', 'lu', (x, .58, z), L, w, rx, rz, 1.0)
grupo('qu.k2')
for x, z, L, w, rz, rx in ((.4, .06, .46, .07, -.55, .1), (.5, -.06, .54, .075, -.8, -.15), (.33, .14, .32, .055, -.25, .3)): cristal('chest', 'lu', (x, .56, z), L, w, rx, rz, 1.0)
def grieta(g, L_):
    grupo(g); [pon('chest', 'lu', tubo([A(x, y, z) for x, y, z in P], [.006] + [.026] * (len(P) - 2) + [.001], 4), luz=1.9) for P in L_]
grieta('qu.g1', [[(-.12, .42, .38), (-.24, .5, .36), (-.3, .4, .39), (-.46, .5, .32)], [(-.16, .1, .4), (-.32, .06, .37), (-.42, -.08, .3)], [(-.3, .4, .385), (-.36, .24, .39)]])
grieta('qu.g2', [[(.14, .4, .37), (.24, .5, .36), (.36, .44, .36), (.5, .56, .28)], [(.16, .12, .4), (.3, .1, .37), (.36, -.06, .32), (.48, -.1, .24)], [(0, .0, .4), (.05, -.12, .33), (-.04, -.24, .3)], [(.24, .49, .37), (.2, .6, .26), (.28, .7, .14)]])
