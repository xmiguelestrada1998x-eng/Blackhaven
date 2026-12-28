import sys; sys.path.insert(0, '/home/claude/blender')
from kit import *
rs = np.random.RandomState(4)

# ==================== CUERPO ====================
grupo('cuerpo')
pon('hips', 'leg', loft([(-.13, .3, .24, .75, 0, 0), (-.06, .37, .28, .7, 0, 0), (.05, .37, .27, .7, 0, 0), (.15, .35, .25, .75, 0, 0)], 16))
pon('chest', 'top', loft([(-.12, .34, .24, .75, 0, 0), (.05, .4, .27, .72, 0, 0), (.25, .46, .3, .7, 0, 0), (.4, .42, .26, .75, 0, 0), (.47, .24, .18, .9, 0, 0)], 16))
pon('chest', 'skin', torno([(.4, .078), (.5, .068), (.6, .07)], 12))
def miembros(k, q):
    f = lambda p, i: [p[0], p[1] + .004 * math.sin(i * 2.3 + p[2] * 40), p[2]]
    pon('arm' + k, 'top', loft([(.07, .1, .11, .9, 0, 0), (.03, .165, .175, .85, 0, 0), (-.08, .16, .17, .85, 0, 0), (-.1, .172, .182, .85, 0, 0), (-.13, .158, .165, .85, 0, 0), (-.19, .152, .16, .85, 0, 0), (-.21, .162, .17, .85, 0, 0), (-.25, .146, .152, .85, 0, 0), (-.33, .13, .136, .85, 0, 0)], 12, fn=f))
    pon('fore' + k, 'top', loft([(.06, .11, .12, .9, 0, 0), (.02, .14, .145, .85, 0, 0), (-.05, .142, .15, .85, 0, 0), (-.2, .115, .12, .85, 0, 0), (-.29, .09, .1, .9, 0, 0)], 12))
    pon('th' + k, 'leg', loft([(.07, .13, .15, .85, 0, 0), (.02, .175, .2, .82, 0, 0), (-.12, .19, .212, .82, 0, .004), (-.28, .172, .188, .82, 0, .004), (-.42, .145, .158, .85, 0, 0), (-.48, .125, .135, .9, 0, 0)], 14, fn=f))
    pon('sh' + k, 'leg', loft([(.05, .125, .14, .9, 0, 0), (-.05, .15, .17, .85, 0, -.008), (-.16, .155, .178, .85, 0, -.014), (-.34, .105, .115, .85, 0, -.004)], 12))
par(miembros)
# manos: palma, cuatro dedos cerrados sobre el mango (eje z) y pulgar
def mano(k, q):
    h = 'hand' + k; pon(h, 'glove', loft([(.04, .075, .085, .85, 0, 0), (0, .09, .115, .75, 0, 0), (-.03, .092, .135, .7, q * .012, 0)], 12), bisel=0)
    for i, z in enumerate((-.053, -.018, .017, .052)):
        r = [.049, .052, .051, .047][i]; a0, a1 = -.5, 3.9
        P = [(q * r * math.cos(a), -.05 + -r * math.sin(a) * .98, z + .004 * math.sin(a)) for a in [a0 + (a1 - a0) * t / 9 for t in range(10)]]
        pon(h, 'glove', tubo(P, [.017, .0195, .0195, .0205, .019, .0205, .019, .0185, .017, .012], 8, ap=(1, .9)))
    P = bezier([(-q * .03, .0, .05), (-q * .06, -.02, .075), (-q * .055, -.06, .06), (-q * .02, -.095, .035)], 7); pon(h, 'glove', tubo(P, [.022, .024, .022, .022, .02, .018, .012], 8))
par(mano)
# botas de cuero con caña vuelta, suela y tacón
def bota(k, q):
    s = 'sh' + k; y0 = -(.95 - .03 - .44)
    pon(s, 'boot', loft([(-.285, .13, .144, .82, 0, -.004), (-.31, .134, .148, .82, 0, -.002), (y0 + .1, .132, .15, .8, 0, .002), (y0 + .05, .138, .17, .75, 0, .01), (y0 + .018, .142, .18, .72, 0, .012)], 14))
    pie = lambda t: (.13 + .035 * math.sin(t * pi * .75) - .05 * smooth(.75, 1, t), .115 - .058 * smooth(.1, 1, t) - .03 * smooth(.8, 1, t))
    V, F = [], []; n, m = 12, 9
    for j in range(m):
        t = j / (m - 1); w, h = pie(t); z = -.06 + t * .26
        for i in range(n): a = i / n * TAU; x, y = sg(math.cos(a)) * abs(math.cos(a)) ** .8 * w / 2, math.sin(a); V.append([x + q * .008 * math.sin(t * pi), y0 + .02 + (h * abs(y) ** .8 if y > 0 else -.008 * abs(y)), z])
    for j in range(m - 1):
        for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; F.append([a, b, b + n, a + n])
    F += [list(range(n))[::-1], [(m - 1) * n + i for i in range(n)]]; pon(s, 'boot', (V, F))
    con = [(q * .008 * math.sin(t * pi) + d * (pie(t)[0] / 2 + .009), -.068 + t * .28) for d, ts in ((1, np.linspace(0, 1, 9)), (-1, np.linspace(1, 0, 9))) for t in ts]
    V, F = prisma(con, .022, 'xz'); pon(s, 'suela', (mov(V, 0, y0 + .011, 0), F), bisel=.004, seg=1); V, F = caja(.12, .02, .07); pon(s, 'suela', (mov(V, 0, y0 + .012, -.035), F), bisel=.004, seg=1)
    for y in (-.33, -.375): pon(s, 'suela', tubo([(math.sin(a) * .075, y + .01 * math.cos(a), math.cos(a) * .084 + .002) for a in np.linspace(0, TAU, 17)[:-1]], .008, 6, cerrado=True, ap=(.6, 1.5)))
    pon(s, 'tr', (mov(caja(.03, .034, .012)[0], q * .02, -.33, .09), caja(1, 1, 1)[1]), bisel=.004, seg=1)
par(bota)

# ==================== ARMADURA ====================
grupo('peto')
def quilla(p, k=1, s=.075, a=.03): return [p[0], p[1], p[2] + (a * gauss(p[0], s) * k if p[2] > 0 else 0)]
PT = [(.035, .43, .325), (.07, .468, .352), (.13, .505, .385), (.2, .53, .41), (.28, .538, .418), (.35, .52, .4), (.41, .47, .355), (.455, .37, .29), (.475, .3, .25)]
pon('chest', 'c', loft([(y, w, d, .72, 0, 0) for y, w, d in PT], 28, fn=lambda p, i: quilla(p, smooth(0, 3, i) * (1 - smooth(5, 8, i)) + .25)), ang=50)
def borde(PTy, w, d, r, dy=0, n=36, e=.72, k=.25, rol='tr', h='chest', fr=None): pon(h, rol, tubo([quilla((x, PTy + (dy * gauss(x, .1) if z > 0 else 0), z), k) for x, z in anillo(w, d, e, n)], r, 7, cerrado=True, ap=(.75, 1.2) if fr is None else fr))
borde(.03, .447, .342, .0115)
# segunda placa: sube en punta sobre el abdomen
pon('chest', 'dk', loft([(-.115, .4, .31, .72, 0, 0), (-.06, .398, .31, .72, 0, 0), (0, .418, .325, .72, 0, 0), (.05, .452, .352, .72, 0, 0)], 28, fn=lambda p, i: [quilla(p, .5)[0], p[1] + (.085 * gauss(p[0], .11) if p[2] > 0 and i == 3 else .05 * gauss(p[0], .11) if p[2] > 0 and i == 2 else 0), quilla(p, .5 + (.55 if i > 1 else 0))[2] + (.012 if p[2] > 0 and i > 1 else 0)]), ang=50)
pon('chest', 'tr', tubo([(x, .052 + (.085 * gauss(x, .11) if z > 0 else 0), quilla((x, 0, z), 1.05)[2] + (.013 if z > 0 else 0)) for x, z in anillo(.458, .358, .72, 40)], .009, 6, cerrado=True))
# nervios del pecho y remaches
for q in (-1, 1):
    P = [(q * (.07 + .16 * t), .405 - .02 * t - .2 * t ** 2.4, 0) for t in np.linspace(0, 1, 9)]
    def zf(x, y):
        k = np.interp(y, [a[0] for a in PT], range(len(PT))); w = np.interp(y, [a[0] for a in PT], [a[1] for a in PT]) / 2; d = np.interp(y, [a[0] for a in PT], [a[2] for a in PT]) / 2; c = min(.999, abs(x) / w) ** (1 / .72); return d * (1 - c * c) ** (.36) + .03 * gauss(x, .075) * (smooth(0, 3, k) * (1 - smooth(5, 8, k)) + .25)
    pon('chest', 'c2', tubo([(x, y, zf(x, y)) for x, y, _ in P], [.004, .009, .011, .011, .011, .01, .009, .007, .003], 6, ap=(1.1, .8)))
    for t in (.12, .42, .72): x, y = q * (.115 + .12 * t), .1 + .02 * t; pon('chest', 'tr', (mov(esfera(.02, .02, .014, 8, 5)[0], x, y - .015, zf(x, y - .015)), esfera(1, 1, 1, 8, 5)[1]))
# gola con dos láminas
for y0, y1, w0, w1, r in ((.435, .485, .36, .275, 'dk'), (.465, .518, .28, .24, 'c')):
    pon('chest', r, cascara(lambda u, v: (math.sin(u * TAU) * 0 / 2, y0 + (y1 - y0) * v + .012 * math.cos(u * TAU), math.cos(u * TAU) * 0 / 2 * .86 + .004), 24, 4, .012, cerrada=True) if False else cascara(lambda u, v, w0=w0, w1=w1, y0=y0, y1=y1: (-math.sin(u * TAU) * (w0 + (w1 - w0) * v ** .8) / 2, y0 + (y1 - y0) * v + .012 * math.cos(u * TAU), math.cos(u * TAU) * (w0 + (w1 - w0) * v ** .8) / 2 * .86 + .004), 24, 4, .012, cerrada=True), ang=45)
    pon('chest', 'tr', tubo([(math.sin(a) * w1 / 2 * 1.03, y1 + .012 * math.cos(a), math.cos(a) * w1 / 2 * .885 + .004) for a in np.linspace(0, TAU, 25)[:-1]], .0085, 6, cerrado=True))
# emblema: yunque de luz con marco
YU = [(-.085, .044), (.05, .044), (.082, .04), (.06, .016), (.03, .012), (.022, -.004), (.024, -.024), (.052, -.04), (.052, -.056), (-.052, -.056), (-.052, -.04), (-.024, -.024), (-.022, -.004), (-.03, .01), (-.06, .02)]
grupo('emblema'); V, F = prisma([(x * 1.0, y * 1.0) for x, y in YU], .02); pon('chest', 'em', (rot(mov(V, .002, 0, 0), rx=-.1) + np.array([0, .3, .243]), F), bisel=.003, seg=1, luz=1.5)
V, F = prisma([(x * 1.2, y * 1.3) for x, y in YU], .014); pon('chest', 'dk', (rot(mov(V, .002, 0, 0), rx=-.1) + np.array([0, .3, .234]), F), bisel=.003, seg=1)
grupo('hombros')
def hombro(k, q):
    h = 'arm' + k
    def lam(i, r0, y0, v0, v1, g, a=1.95):
        c = np.array([q * .03, y0, 0]); R = np.array([.152, .135, .178]) * r0
        return lambda u, v: (lambda A, B: (c[0] + q * R[0] * math.cos(A) * math.sin(B), c[1] + R[1] * math.cos(B), c[2] + q * R[2] * math.sin(A) * math.sin(B)))((u - .5) * 2 * a, v0 + (v1 - v0) * v)
    for i, (r0, y0, v0, v1, r) in enumerate(((1.0, -.055, 1.02, 1.6, 'dk'), (1.07, -.008, .98, 1.55, 'c'), (1.13, .035, .04, 1.5, 'c'))):
        f = lam(i, r0, y0, v0, v1, .013); pon(h, r, cascara(f, 17, 7 if i == 2 else 4, .014), ang=45)
        P = [np.array(f(u, 1)) * np.array([1.01, 1, 1.01]) for u in np.linspace(0, 1, 17)]; pon(h, 'tr', tubo(P, .0095 if i == 2 else .0065, 6))
    # cresta que protege el cuello y nervio central
    f = lam(2, 1.13, .035, .04, 1.5, .013); P = [np.array(f(.5, v)) * 1.0 + np.array([q * .012, .006, 0]) for v in np.linspace(.0, .86, 9)]; pon(h, 'c2', tubo(P, [.004, .012, .015, .016, .016, .015, .013, .01, .004], 6, ap=(1.2, .9), arriba=(0, 0, 1)))
    pon(h, 'c', cascara(lambda u, v: (-q * .045 + q * .018 * v * v - q * .012 * math.sin(u * pi), .12 + v * .085 * math.sin(u * pi) ** .7, (u - .5) * .25 * (1 - .12 * v)), 13, 4, q * .012), ang=45)
    pon(h, 'tr', tubo([(-q * .045 + q * .008 - q * .012 * math.sin(u * pi), .12 + .087 * math.sin(u * pi) ** .7, (u - .5) * .222) for u in np.linspace(0.02, .98, 13)], .007, 6))
    for s in (-1, 1): b = f(.5 + s * .3, .82); pon(h, 'tr', (mov(esfera(.026, .026, .026, 8, 5)[0], *(np.array(b) * 1.03)), esfera(1, 1, 1, 8, 5)[1]))
par(hombro)
grupo('brazos')
def brazo(k, q):
    f = 'fore' + k
    pon(f, 'c', loft([(-.045, .168, .178, .85, 0, 0), (-.08, .172, .184, .85, 0, 0), (-.15, .158, .168, .85, 0, 0), (-.215, .138, .148, .85, 0, 0), (-.25, .142, .154, .85, 0, 0)], 16), ang=50)
    pon(f, 'dk', loft([(-.235, .15, .162, .85, 0, 0), (-.262, .164, .178, .85, 0, 0), (-.285, .182, .198, .85, 0, 0), (-.29, .17, .185, .85, 0, 0)], 16, (0, 0)) if False else cascara(lambda u, v: (-math.sin(u * TAU) * (.074 + .022 * v ** 1.6), -.228 - .066 * v, math.cos(u * TAU) * (.08 + .024 * v ** 1.6)), 18, 5, .009, cerrada=True), ang=45)
    for y, w, d, r in ((-.045, .174, .184, .009), (-.232, .15, .162, .008), (-.294, .204, .22, .0075)): pon(f, 'tr', tubo([(x, y, z) for x, z in anillo(w, d, 1, 20)], r, 6, cerrado=True))
    # codera con abanico
    pon(f, 'c', (mov(esfera(.075, .13, .13, 12, 8)[0], q * .072, .0, 0), esfera(1, 1, 1, 12, 8)[1])); pon(f, 'tr', (mov(esfera(.03, .045, .045, 10, 6)[0], q * .108, 0, 0), esfera(1, 1, 1, 10, 6)[1]))
    V, F = prisma([(.0, .1), (.055, .085), (.095, .03), (.095, -.03), (.055, -.085), (0, -.1), (-.02, 0)], .014, 'zy'); pon(f, 'dk', (mov(V[:, [0, 1, 2]] * np.array([1, 1, -1]), q * .078, 0, -.03), F), bisel=.004, seg=1)
    # nervio del antebrazo y dorso del guante
    pon(f, 'c2', tubo([(q * x, y, 0) for x, y in ((.086, -.07), (.089, -.11), (.084, -.16), (.075, -.21))], [.004, .012, .011, .004], 6, arriba=(0, 0, 1)))
    h = 'hand' + k; pon(h, 'c', cascara(lambda u, v: (q * (.05 + .012 * math.sin(u * pi)), .03 - .07 * v, (u - .5) * (.1 + .05 * v)), 7, 4, q * -.009 * 1), ang=45)
    for z in (-.053, -.018, .017, .052): V, F = caja(.016, .03, .03); pon(h, 'c', (mov(V, q * .069, -.052, z), F), bisel=.005, seg=1)
par(brazo)
grupo('piernas')
def pierna(k, q):
    t, s = 'th' + k, 'sh' + k; sec = lambda w, d, a, cz=0: (lambda u, y: (-math.sin((u - .5) * 2 * a) * w / 2 * -1, y, math.cos((u - .5) * 2 * a) * d / 2 + cz))
    pon(t, 'dk', cascara(lambda u, v: sec(.216 - .03 * v, .244 - .034 * v, 1.75, .004)(1 - u, -.09 - .26 * v + .03 * math.cos((u - .5) * 6) * (1 - v)), 14, 6, .012), ang=45)
    pon(t, 'tr', tubo([np.array(sec(.226, .256, 1.72, .004)(u, -.088 + .03 * math.cos((u - .5) * 6))) for u in np.linspace(0, 1, 14)], .0075, 6))
    # rodillera: cazoleta con arista y ala
    pon(s, 'c', loft([(-.07, .06, .05, .9, 0, .062), (-.045, .125, .1, .9, 0, .05), (0, .15, .13, .9, 0, .045), (.045, .125, .105, .9, 0, .045), (.075, .055, .05, .9, 0, .05)], 14, fn=lambda p, i: [p[0], p[1], p[2] + (.02 * gauss(p[0], .03) if p[2] > .05 else 0)]), ang=40)
    pon(s, 'tr', tubo([(math.sin(a) * .079, .0 + math.cos(a) * .062, .05 + .018 * math.cos(a * 2)) for a in np.linspace(0, TAU, 21)[:-1]], .0085, 6, cerrado=True, arriba=(0, 0, 1)))
    V, F = prisma([(-.045, .05), (.02, .062), (.05, .02), (.05, -.02), (.02, -.062), (-.045, -.05), (-.03, 0)], .012, 'zy'); pon(s, 'dk', (mov(V, q * .083, 0, .01), F), bisel=.004, seg=1)
    # greba con arista al frente
    G1 = [(-.075, .168, .184, -.004), (-.12, .176, .194, -.01), (-.18, .172, .188, -.012), (-.26, .148, .158, -.006), (-.3, .15, .16, -.004)]
    pon(s, 'c', loft([(y, w, d, .85, 0, z) for y, w, d, z in G1], 16, fn=lambda p, i: [p[0], p[1], p[2] + (.016 * gauss(p[0], .03) if p[2] > 0 else 0)]), ang=42)
    pon(s, 'tr', tubo([(x, -.078 + (.018 * gauss(x, .04) if z > 0 else 0), z - .004 + (.016 * gauss(x, .03) if z > 0 else 0)) for x, z in anillo(.174, .19, .85, 22)], .0075, 6, cerrado=True))
    pon(s, 'tr', tubo([(x, -.302, z - .004 + (.016 * gauss(x, .03) if z > 0 else 0)) for x, z in anillo(.156, .166, .85, 22)], .0075, 6, cerrado=True))
    # escarpe: tres láminas sobre el empeine
    y0 = -.48
    for j, (z0, w, y) in enumerate(((.03, .148, .106), (.075, .156, .086), (.122, .15, .066))): pon(s, 'c' if j % 2 == 0 else 'dk', cascara(lambda u, v, z0=z0, w=w, y=y: (-math.cos(u * pi) * w / 2 * (1 + .02 * v), y0 + .032 + (y - .012) * math.sin(u * pi) ** .8 - .012 * v, z0 + .062 * v + .02 * math.sin(u * pi)), 11, 3, -.01), ang=45)
par(pierna)
grupo('faldar')
for j in range(3):
    y0, y1 = .05 - j * .05, -.012 - j * .05; w0, w1 = .415 + j * .028, .447 + j * .034; pon('hips', 'c' if j % 2 == 0 else 'dk', cascara(lambda u, v, y0=y0, y1=y1, w0=w0, w1=w1: (-math.sin(u * TAU) * (w0 + (w1 - w0) * v) / 2, y0 + (y1 - y0) * v, math.cos(u * TAU) * (w0 + (w1 - w0) * v) / 2 * .76), 28, 3, .011, cerrada=True), ang=45)
for q in (-1, 1):
    def esc(u, v, q=q): a = q * (.76 + (u - .5) * 1.05); r = .235 + .035 * v; return (math.sin(a) * r, -.1 - .19 * v - .035 * math.sin(u * pi) * v, math.cos(a) * r * .76 + .012 * math.sin(u * pi))
    pon('hips', 'dk', cascara(esc, 9, 6, q * .013), ang=45); B = [esc(0, v) for v in np.linspace(0, 1, 6)] + [esc(u, 1) for u in np.linspace(0, 1, 9)][1:] + [esc(1, v) for v in np.linspace(1, 0, 6)][1:]; pon('hips', 'tr', tubo(np.array(B) * np.array([1.02, 1, 1.02]), .0075, 6))
    c = np.array(esc(.5, .5)) * np.array([1.06, 1, 1.06]); pon('hips', 'tr', (mov(esfera(.032, .032, .024, 8, 5)[0], *c), esfera(1, 1, 1, 8, 5)[1]))
# cinturón con hebilla, bolsa y frasco de runas
pon('hips', 'cuero', cascara(lambda u, v: (-math.sin(u * TAU) * .2, .1 - .05 * v, math.cos(u * TAU) * .155), 28, 2, .014, cerrada=True), ang=45)
pon('hips', 'tr', tubo([(math.sin(a) * abs(math.sin(a)) ** -.35 * .042 if abs(math.sin(a)) > .01 else 0, .075 + math.cos(a) * .034, .19) for a in np.linspace(0, TAU, 17)[:-1]], .0085, 6, cerrado=True, arriba=(0, 0, 1)))
V, F = caja(.012, .012, .02); pon('hips', 'tr', (mov(V, .01, .075, .192), F), bisel=.003, seg=1)
V, F = loft([(-.05, .085, .05, .6, 0, 0), (-.035, .1, .06, .6, 0, 0), (.02, .092, .056, .6, 0, 0), (.035, .08, .046, .6, 0, 0)], 12); pon('hips', 'cuero2', (rot(V, ry=1.35) + np.array([.215, .03, -.03]), F)); V, F = caja(.1, .045, .068); pon('hips', 'cuero', (rot(V, ry=1.35) + np.array([.217, .048, -.03]), F), bisel=.012, seg=2); pon('hips', 'tr', (mov(esfera(.018, .018, .018, 8, 5)[0], .252, .03, -.022), esfera(1, 1, 1, 8, 5)[1]))
grupo('tabardo')
def pano(q, L, w, z):
    f = lambda u, v: (q * (u - .5) * w * (1 + .16 * v), .055 - L * v - .05 * v * (1 - abs(u - .5) * 2) ** 1, q * (z + .02 * v + .009 * math.sin(u * 9.4 + .6) * v + .02 * math.sin(v * 2.6)))
    pon('hips', 'tab', cascara(f, 13, 9, .01), ang=60); B = [f(0, v) for v in np.linspace(0, 1, 9)] + [f(u, 1) for u in np.linspace(0, 1, 13)][1:] + [f(1, v) for v in np.linspace(1, 0, 9)][1:]; B = np.array(B) + np.array([0, 0, q * .006]); pon('hips', 'tr', tubo(B, .0095, 5, ap=(1, .7)))
    return f
f = pano(1, .43, .2, .206); pano(-1, .47, .24, .208)
V, F = prisma([(x * .78, y * .8) for x, y in YU], .02); pon('hips', 'tr', (rot(V, rx=-.05) + np.array([0, -.2, f(.5, .6)[2] + .024]), F), bisel=.002, seg=1)
grupo('bufanda')
P = [(math.sin(a) * (.165 + .012 * math.sin(a * 5)), .485 + .02 * math.cos(a) + .008 * math.sin(a * 4 + 1), math.cos(a) * (.14 + .01 * math.cos(a * 3))) for a in np.linspace(0, TAU, 33)[:-1]]
pon('chest', 'tela', tubo(P, [.043 + .007 * math.sin(i * 1.9) for i in range(32)], 9, cerrado=True, ap=(.85, 1.05)), ang=70)
P = [(math.sin(a) * .148, .517 + .012 * math.cos(a + .6), math.cos(a) * .124) for a in np.linspace(0, TAU, 29)[:-1]]; pon('chest', 'tela', tubo(P, [.033 + .006 * math.sin(i * 2.3 + 1) for i in range(28)], 8, cerrado=True, ap=(.85, 1)), ang=70)

# ==================== CAPA ==================== (coordenadas del cuerpo entero)
grupo('capa')
def capa(u, v, L=1.12):
    t = v; y = 1.62 - t * L; x = (u - .5) * 2; W = .235 + .2 * smooth(0, .25, t) * .4 + t * .16; pl = (.008 + .034 * t); o = math.sin(u * 5.5 * TAU + .8) * pl + math.sin(u * 2.5 * TAU) * pl * .5
    return (x * W, y - .03 * abs(x) * (1 - t) ** 3 + .022 * math.cos(u * 5.5 * TAU + .8) * smooth(.93, 1, t), -.182 - .058 * smooth(0, .16, t) - .05 * t + .075 * abs(x) ** 2.4 * (1 - .4 * t) + o)
pon('root', 'capa', cascara(lambda u, v: capa(1 - u, v), 37, 11, .006), ang=80, peso='capa')
pon('root', 'forro', cascara(lambda u, v: np.array(capa(u, v)) + np.array([0, 0, .012]), 37, 11, .004), ang=80, peso='capa')
for a, b in ((.945, .985),): pon('root', 'tr', cascara(lambda u, v: np.array(capa(1 - u, a + (b - a) * v)) + np.array([0, 0, -.0095]), 37, 2, .006), ang=80, peso='capa')
for u0, u1 in ((.012, .05), (.95, .988)): pon('root', 'tr', cascara(lambda u, v: np.array(capa(1 - (u0 + (u1 - u0) * u), .03 + .955 * v)) + np.array([0, 0, -.0095]), 3, 11, .006), ang=80, peso='capa')
for i in range(9): u = .09 + i * .1025; c = np.array(capa(u, .895)); V, F = prisma([(0, .02), (.014, 0), (0, -.02), (-.014, 0)], .006); pon('root', 'tr', (V + c + np.array([0, 0, -.012]), F), peso='capa')
pon('chest', 'capa', tubo([(math.sin(a) * .225, .47 + .012 * math.sin(a * 7), -.05 - math.cos(a) * .15) for a in np.linspace(-1.35, 1.35, 17)], [.022] + [.04 + .006 * math.sin(i * 2.1) for i in range(15)] + [.022], 9, ap=(1, .9)), ang=70)
for q in (-1, 1): V, F = torno([(-.012, .036), (-.004, .042), (.004, .04), (.008, .03), (.014, .027), (.018, .012)], 12, 'z'); pon('chest', 'tr', (rot(V, ry=q * .5) + np.array([q * .178, .435, .118]), F))

# ==================== ESCUDO ==================== hueso de la mano izquierda, el frente mira a +x
grupo('escudo')
def cont(s=1, n=9):
    P = [(-.0, .4)] + [(-.1 * t * 3, .4 + .03 * math.sin(t * pi * 1.0) * 0 + .035 * t) for t in np.linspace(.33, 1, 3)]
    lado = bezier([(-.31, .435), (-.335, .1), (-.28, -.25), (0, -.5)], n + 3); L = [(0, .405), (-.16, .412)] + [tuple(p) for p in lado]; R = [(-z, y) for z, y in L[1:-1]][::-1]; return [(z * s, (y + .0) * s) for z, y in L + R]
curva = lambda z, y: .135 - .55 * z * z - .1 * y * y
def tabla(s, g, x0, rol, hue=None, nr=7):
    C = cont(s); n = len(C); V, F = [], []
    for cap, off in ((0, x0), (1, x0 + g)):
        for r in range(nr):
            k = 1 - r / nr
            for z, y in C: V.append([curva(z * k, y * k) + off, y * k, z * k])
        V.append([curva(0, 0) + off, 0, 0])
    m = nr * n + 1
    for c in (0, 1):
        o = c * m
        for r in range(nr - 1):
            for i in range(n): a, b = o + r * n + i, o + r * n + (i + 1) % n; F.append([a, b, b + n, a + n][::1 if c else -1])
        for i in range(n): F.append([o + (nr - 1) * n + i, o + (nr - 1) * n + (i + 1) % n, o + m - 1][::1 if c else -1])
    for i in range(n): F.append([i, (i + 1) % n, m + (i + 1) % n, m + i])
    pon('handL', rol, (V, F), ang=40); return C
C = tabla(1, .022, 0, 'dk'); pon('handL', 'c2', tubo([(curva(z, y) + .012, y, z) for z, y in C], .021, 8, cerrado=True, ap=(1, .85), arriba=(1, 0, 0)), ang=50)
tabla(.86, .014, .02, 'c'); C = cont(.875); pon('handL', 'tr', tubo([(curva(z, y) + .03, y, z) for z, y in C], .0095, 6, cerrado=True, arriba=(1, 0, 0)))
C = cont(.95)
for i in range(0, len(C), 2): z, y = C[i]; V, F = esfera(.018, .024, .024, 8, 5); pon('handL', 'tr', (mov(V, curva(z, y) + .028, y, z), F))
# nervio central y runas en forma de aguja
yc = .06
for a0, l0, l1, w in ((0, .1, .27, .036), (pi, .1, .4, .04), (pi / 2, .1, .235, .034), (-pi / 2, .1, .235, .034)):
    pol = [(0, l0), (w * .5, l0 + (l1 - l0) * .22), (w * .32, l0 + (l1 - l0) * .6), (0, l1), (-w * .32, l0 + (l1 - l0) * .6), (-w * .5, l0 + (l1 - l0) * .22)]
    for k, g, dx, r, lz in ((1.55, .012, .036, 'dk', 0), (1, .016, .042, 'em', 1.4)):
        P = [(p[0] * k, (p[1] - (l0 + l1) / 2) * (1 + (k - 1) * .16) + (l0 + l1) / 2) for p in pol]; V, F = prisma(P, g, 'zy'); c, s = math.cos(a0), math.sin(a0); V = np.array([[x, y * c - z * s, y * s + z * c] for x, y, z in V]); V[:, 1] += yc; V[:, 0] += [curva(z, y) + dx for _, y, z in V]; pon('handL', r, (V, F), bisel=.002 if lz else .003, seg=1, luz=lz)
bx = curva(0, yc) + .03; V, F = torno([(0, .1), (.012, .102), (.022, .092), (.026, .074), (.034, .07), (.05, .058)], 20, 'x'); pon('handL', 'tr', (mov(V, bx, yc, 0), F), ang=32)
V, F = torno([(0, .056), (.018, .05), (.032, .034), (.04, .01)], 12, 'x'); pon('handL', 'em', (mov(V, bx + .046, yc, 0), F), ang=20, luz=1.8)
for i in range(8): a = i / 8 * TAU + .39; V, F = esfera(.018, .018, .018, 7, 5); pon('handL', 'c2', (mov(V, bx + .022, yc + math.sin(a) * .084, math.cos(a) * .084), F))
pon('handL', 'cuero', tubo(bezier([(.1, .02, -.15), (-.03, .02, -.13), (-.03, .02, .1), (.1, .02, .14)], 10), .02, 6, ap=(.35, 1.5)))

# ==================== MARTILLO ==================== mango en z, golpea por arriba y por abajo (y)
Y = -.05; ZC = .84
def zt(V, F=None): return mov(V, 0, Y, 0)
grupo('ham0')
V, F = torno([(-.24, .026), (-.2, .03), (-.05, .031), (.12, .034), (.3, .031), (.5, .03), (.7, .034)], 12, 'z'); pon('handR', 'madera', (zt(V), F))
for z0, z1, n in ((-.17, .2, 9), (.3, .56, 6)):
    P = [(math.cos(t * TAU * n) * .034, Y + math.sin(t * TAU * n) * .034, z0 + (z1 - z0) * t) for t in np.linspace(0, 1, n * 7 + 1)]; pon('handR', 'cuero', tubo(P, .0145, 5, ap=(1.5, .6), arriba=(0, 0, 1)), ang=60)
for z in (-.185, .215, .285, .575): V, F = torno([(-.016, .036), (-.011, .045), (0, .048), (.011, .045), (.016, .036)], 12, 'z'); pon('handR', 'met', (mov(V, 0, Y, z), F), ang=30)
V, F = torno([(-.085, .006), (-.07, .026), (-.045, .043), (-.02, .046), (0, .036), (.012, .03)], 8, 'z'); pon('handR', 'tr', (mov(V, 0, Y, -.21), F), ang=20)
V, F = loft([(.6, .085, .085, .6, 0, 0), (.64, .11, .11, .55, 0, 0), (.7, .15, .15, .5, 0, 0), (.74, .17, .17, .45, 0, 0)], 16); V = np.array(V)[:, [0, 2, 1]]; pon('handR', 'dk', (zt(V), F), ang=35)
for q in (-1, 1): V, F = prisma([(-.02, .74), (.02, .74), (.014, .5), (0, .46), (-.014, .5)], .012, 'xz'); pon('handR', 'met', (mov(V, 0, Y + q * .034, 0), F), bisel=.003, seg=1)
oc = lambda w, c: [(w - c, w), (w, w - c), (w, -w + c), (w - c, -w), (-w + c, -w), (-w, -w + c), (-w, w - c), (-w + c, w)]
def bloque(sec, rol, q=1, luz=0, bisel=0, h='handR', ang=28):
    V, F = [], []
    for y, w, c in sec: V += [[x, Y + q * y, ZC + z] for x, z in oc(w, c)]
    for k in range(len(sec) - 1):
        for i in range(8): a, b = k * 8 + i, k * 8 + (i + 1) % 8; F.append([a, b, b + 8, a + 8])
    F += [list(range(8))[::-1], [len(V) - 8 + i for i in range(8)]]; pon(h, rol, (V, F), bisel=bisel, seg=2, ang=ang, luz=luz, lim=25)
bloque([(-.17, .1, .03), (.17, .1, .03)], 'dk', bisel=.006)
for q in (-1, 1):
    bloque([(.09, .102, .032), (.13, .122, .036), (.15, .124, .036), (.165, .112, .034)], 'met', q, bisel=.003)
    bloque([(.16, .118, .035), (.178, .118, .035)], 'g', q, luz=1.7)
    bloque([(.175, .124, .036), (.2, .148, .04), (.275, .158, .042), (.298, .148, .04), (.31, .126, .034)], 'st', q, bisel=.005)
    bloque([(.305, .1, .026), (.318, .096, .026)], 'dk', q, bisel=.003)
    # caras laterales: marco y runa del yunque
    V, F = prisma([(z * .98, y) for z, y in ((-.072, .066), (.072, .066), (.086, .05), (.086, -.05), (.072, -.066), (-.072, -.066), (-.086, -.05), (-.086, .05))], .016, 'zy'); pon('handR', 'st', (mov(V, q * .102, Y, ZC), F), bisel=.004, seg=1)
    V, F = prisma([(x * .82, y * .82) for x, y in YU], .014, 'zy'); pon('handR', 'g', (mov(V * np.array([1, 1, -1]), q * .111, Y, ZC), F), bisel=.002, seg=1, luz=2)
V, F = torno([(.1, .07), (.12, .062), (.135, .04), (.16, .034), (.2, .004)], 8, 'z'); pon('handR', 'tr', (mov(V, 0, Y, ZC), F), ang=25)
# nivel 1: abrazaderas y remaches
grupo('ham1')
for q in (-1, 1):
    bloque([(.21, .156, .043), (.216, .166, .046), (.256, .17, .047), (.262, .162, .045)], 'bz', q, bisel=.003)
    for x in (-1, 1):
        for z in (-1, 1): V, F = esfera(.034, .034, .034, 8, 6); pon('handR', 'bz', (mov(V, x * .135, Y + q * .236, ZC + z * .135), F))
for z in (-.1, .02, .12): V, F = torno([(-.009, .036), (0, .052), (.009, .036)], 10, 'z'); pon('handR', 'bz', (mov(V, 0, Y, z), F), ang=25)
# nivel 2: alas de acero a los lados y punta en el pomo
grupo('ham2')
for q in (-1, 1):
    for s in (-1, 1): V, F = prisma([(.1, s * .02), (.2, s * .035), (.262, s * .15), (.19, s * .105), (.1, s * .1)], .026, 'xy'); V = np.array(V) * np.array([q, 1, 1]); pon('handR', 'st', (mov(V, 0, Y, ZC), F), bisel=.007, seg=1); V, F = prisma([(.14, s * .045), (.195, s * .055), (.226, s * .108), (.18, s * .085)], .032, 'xy'); pon('handR', 'dk', (mov(np.array(V) * np.array([q, 1, 1]), 0, Y, ZC), F), bisel=.003, seg=1)
V, F = torno([(-.17, .002), (-.1, .016), (-.03, .034), (0, .03)], 6, 'z'); pon('handR', 'st', (mov(V, 0, Y, -.26), F), ang=15); V, F = torno([(-.014, .04), (0, .054), (.014, .04)], 10, 'z'); pon('handR', 'bz', (mov(V, 0, Y, -.265), F), ang=25)
# nivel 3: cabezas dobles con ranuras de runa y colmillos
grupo('ham3')
for q in (-1, 1):
    bloque([(.296, .16, .043), (.306, .182, .05), (.352, .186, .051), (.372, .17, .046), (.38, .14, .038)], 'st2', q, bisel=.005); bloque([(.376, .112, .03), (.392, .106, .03)], 'dk', q, bisel=.003)
    for i in range(4):
        a = i * pi / 2; V, F = prisma([(-.062, 0), (-.05, .01), (.05, .01), (.062, 0), (.05, -.01), (-.05, -.01)], .016); V = rot(mov(V, 0, 0, .184), ry=a); pon('handR', 'g', (V + np.array([0, Y + q * .33, ZC]), F), bisel=.002, seg=1, luz=2)
    for x in (-1, 1): P = bezier([(x * .15, Y + q * .3, ZC - .13), (x * .2, Y + q * .34, ZC - .19), (x * .22, Y + q * .42, ZC - .2), (x * .19, Y + q * .47, ZC - .15)], 8); pon('handR', 'st', tubo(P, [.026, .026, .024, .021, .017, .012, .007, .001], 6), ang=30)
# nivel 4: aro rúnico partido que flota alrededor
grupo('ham4')
for i in range(4):
    a0 = i * pi / 2 + .16; P = [(math.sin(a) * .36, Y, ZC + math.cos(a) * .36) for a in np.linspace(a0, a0 + pi / 2 - .32, 12)]; pon('handR', 'g', tubo(P, [.003] + [.0095] * 10 + [.003], 6, ap=(1.3, .7)), luz=1.5); P = [(x * 1.045, y, ZC + (z - ZC) * 1.045) for x, y, z in P[2:-2]]; pon('handR', 'bz', tubo(P, [.004] + [.012] * 6 + [.004], 6, ap=(.6, 1.7)))
    a = i * pi / 2 + pi / 4 - pi / 4; V, F = prisma([(0, .062), (.026, .03), (.026, -.03), (0, -.062), (-.026, -.03), (-.026, .03)], .02); V = rot(mov(V, 0, 0, .362), ry=a); pon('handR', 'bz', (V + np.array([0, Y, ZC]), F), bisel=.004, seg=1); V, F = prisma([(0, .038), (.013, 0), (0, -.038), (-.013, 0)], .03); V = rot(mov(V, 0, 0, .362), ry=a); pon('handR', 'g', (V + np.array([0, Y, ZC]), F), luz=2.4)
for i in range(4): V, F = prisma([(0, .02), (.009, 0), (0, -.02), (-.009, 0)], .01, 'xz'); pon('handR', 'g', (mov(V, 0, Y + .034, .34 + i * .06), F), luz=2)
# nivel 5: núcleo encendido, corona y plumas de oro
grupo('ham5')
for q in (-1, 1):
    V, F = torno([(0, .1), (.012, .104), (.024, .092), (.028, .07)], 16, 'y'); V[:, 1] *= q; pon('handR', 'tr', (mov(V, 0, Y + q * .39, ZC), F), ang=30); V, F = torno([(0, .072), (.02, .062), (.034, .038), (.04, .01)], 12, 'y'); V[:, 1] *= q; pon('handR', 'g', (mov(V, 0, Y + q * .4, ZC), F), ang=20, luz=2.2)
    for x in (-1, 1):
        for j, (l, a) in enumerate(((.24, .25), (.2, .62), (.15, 1.0))):
            P = [(0, 0), (.022, l * .3), (.016, l * .75), (0, l), (-.012, l * .7), (-.016, l * .25)]; V, F = prisma(P, .016); V = rot(V, rz=-x * a) if q > 0 else rot(np.array(V) * np.array([1, -1, 1]), rz=x * a); pon('handR', 'tr', (V + np.array([x * (.165 + j * .012), Y + q * (.2 + .02 * j), ZC - .02 - j * .03]), F), bisel=.003, seg=1)
        V, F = prisma([(0, .02), (.008, .07), (0, .16), (-.008, .07)], .024); V = rot(np.array(V) * np.array([1, q, 1]), rz=-x * q * .25); pon('handR', 'g', (V + np.array([x * .167, Y + q * .2, ZC - .02]), F), luz=1.8)
V, F = esfera(.07, .07, .07, 10, 7); pon('handR', 'g', (mov(V, 0, Y, -.215), F), luz=2)
