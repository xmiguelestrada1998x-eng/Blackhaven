# ==================== ESCENARIO ==================== estatua, naturaleza y objetos. Unidades: metros, y arriba
from mathutils import Matrix as Mx
W0 = 'root'
def P_(rol, VF, **k): return pon(W0, rol, VF, **k)
def mueve(VF, x=0, y=0, z=0, rx=0, ry=0, rz=0, s=1): V, F = VF; return rot(np.array(V, float) * s, rx, ry, rz) + np.array([x, y, z], float), F
def cajaP(rol, w, h, d, x, y, z, rx=0, ry=0, rz=0, b=.02, **k): P_(rol, mueve(caja(w, h, d), x, y, z, rx, ry, rz), bisel=b, ang=28, **k)

# ---------- estatua ----------
def pose(arbol_):
    # arbol_: nombre -> (padre, xyz, rx, ry, rz); orden de giro YXZ como en el juego
    M = {}
    for n, (pa, p, rx, ry, rz) in arbol_.items(): L = Mx.Translation(p) @ Mx.Rotation(ry, 4, 'Y') @ Mx.Rotation(rx, 4, 'X') @ Mx.Rotation(rz, 4, 'Z'); M[n] = (M[pa] if pa else Mx.Identity(4)) @ L
    return M
def arma_dragon():
    A = {'root': (None, (0, 2.45, -.1), -.62, 0, 0), 'torso': ('root', (0, 0, 0), 0, 0, 0), 'cadera': ('root', (0, -.05, -1.6), .3, 0, 0)}
    pa, p = 'torso', (0, .45, 1.5)
    for i, (rx, ry) in enumerate(((-.35, .12), (-.2, .14), (.35, .1), (.6, .06), (.55, .0))): A[f'cue{i}'] = (pa, p, rx, ry, 0); pa, p = f'cue{i}', (0, .04, .88)
    A['cabeza'] = (pa, (0, .04, .88), .42, .1, 0); A['boca'] = ('cabeza', (0, -.2, .35), .5, 0, 0)
    pa, p = 'cadera', (0, .1, -1.3)
    for i in range(8): A[f'col{i}'] = (pa, p, (.42, .12, .0, -.02, 0, 0, -.08, -.2)[i], (.35, .58, .6, .62, .62, .6, .55, .5)[i], 0); pa, p = f'col{i}', (0, 0, -.98 + i * .02)
    for s, k in ((-1, 'i'), (1, 'd')):
        A['ala' + k] = ('torso', (s * .85, .75, .7), 0, 0, 0)
        for j, z, d in ((0, 1.05, 1), (1, -.5, 0)):
            n = f'mus{k}{j}'; up = 1 if (d and s > 0) else 0; A[n] = ('torso' if d else 'cadera', (s * .95, -.45, z), (-.35 - up * .75) if d else -.25, 0, s * .16); A[f'esp{k}{j}'] = (n, (0, -1.05, 0), (.75 + up * .35) if d else .62, 0, 0)
    M = pose(A); R_ = {}
    for s, k in ((-1, 'i'), (1, 'd')): R_[k] = M['ala' + k] @ Mx.Scale(s, 4, (1, 0, 0)) @ Mx.Rotation(.35, 4, 'Y') @ Mx.Rotation(-.1, 4, 'X') @ Mx.Rotation(.98, 4, 'Z')
    return M, R_
DP = {}
for p in PIEZAS_D: DP.setdefault(p['g'][1:].split('.')[0], []).append(p)
def malla(me, M):
    V = [M @ v.co for v in me.vertices]; F = [tuple(q.vertices) for q in me.polygons]; return V, F
def estatua(nombre, quita=(), corte=None):
    grupo(nombre); M, AL = arma_dragon(); V, F, o = [], [], 0; ME = []
    def mete(n, T):
        nonlocal o
        for p in DP[n]:
            if p['r'] in ('len', 'car', 'az', 'ne'): continue
            v, f = malla(p['me'], T); V.extend(v); F.extend([[i + o for i in q] for q in f]); o += len(v)
    for n in M:
        if n in ('root',) or n.startswith('ala') or n in quita: continue
        mete(n[:3] if n[:3] in ('mus', 'esp') else n, M[n])
    D2_ = [(0, 3.95), (.35, 3.7), (.85, 3.35), (1.4, 3.05)]
    for k in AL:
        if 'ala' + k in quita: continue
        a = AL[k]; b = a @ Mx.Translation((3.4, 0, 0)) @ Mx.Rotation(-.55, 4, 'Y') @ Mx.Rotation(-.5, 4, 'Z'); mete('ala1', a); mete('ala2', b)
        dd_ = lambda an, L: (lambda t: Vector((math.cos(an) * L * t, 0, -math.sin(an) * L * t)))
        paños = [(b, dd_(*D2_[i]), dd_(*D2_[i + 1]), .16, .16) for i in range(3)] + [(b, dd_(*D2_[3]), lambda t: Vector((0, 0, -3 * t)), .06, .06), (a, lambda t: Vector((.05 * t, 0, -2.6 * t)), lambda t: Vector((1.7, 0, -3 * t)), .22, .12), (a, lambda t: Vector((1.7, 0, -3 * t)), lambda t: Vector((3.4, 0, -3 * t)), .22, .14)]
        for T, fa, fb, comba, mella in paños:
            nu, nv = 6, 5
            def f(u, v): e = math.sin(u * pi); kk = v * (1 - mella * e); q = fa(kk).lerp(fb(kk), u); q.y -= comba * e * math.sin(min(1, v * 1.1) * pi * .75) + .02; return tuple(T @ q)
            v_, f_ = cascara(f, nu, nv, .07); V.extend([Vector(q) for q in v_]); F.extend([[i + o for i in q] for q in f_]); o += len(v_)
    E = .66; V = [v * E for v in V]
    me = bpy.data.meshes.new('e'); me.from_pydata([tuple(v) for v in V], [], F); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0006); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def talla(me, tris, ang=38):
    me = reduce_(me, tris / max(1, sum(len(p.vertices) - 2 for p in me.polygons)), ang); PIEZAS.append(dict(g=G.nombre, b=0, r='pied', me=me, luz=0, tex=0, peso=None))
def reduce_(me, ratio, ang):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(ob); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, ratio); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); r = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); bpy.data.objects.remove(ob)
    for p in r.polygons: p.use_smooth = True
    r.set_sharp_from_angle(angle=math.radians(ang)); return r
talla(estatua('est.entera'), 9000); talla(estatua('est.rota', quita=('cabeza', 'boca', 'cue4', 'cue3', 'alad', 'espd0')), 6500)
# el pecho: gema apagada u encendida
grupo('est.gema'); M_, _ = arma_dragon(); T = M_['torso']; c = T @ Vector((0, -.1, 1.8)); V, F = esfera(.98, .98, .55, 12, 8); V = [tuple((T @ Vector(v)) * .66) for v in mov(V, 0, -.1, 1.78)]; P_('gema', (V, F), luz=1)
# pedazos en el suelo
grupo('est.trozos'); hd = [p for p in DP['cabeza'] + DP['boca'] if p['r'] not in ('len', 'car', 'az', 'ne')]; V, F, o = [], [], 0
for p in hd: v, f = malla(p['me'], Mx.Translation((3.1, .95, 1.3)) @ Mx.Rotation(1.1, 4, 'Y') @ Mx.Rotation(1.35, 4, 'Z') @ Mx.Scale(.66, 4)); V += v; F += [[i + o for i in q] for q in f]; o += len(v)
me = bpy.data.meshes.new('h'); me.from_pydata([tuple(v) for v in V], [], F); talla(me, 1500)
# pedestal de cinco caras con los relieves
grupo('est.pedestal')
def penta(r, y0, y1, r2=None, giro=0): r2 = r2 or r; V = [[math.sin(giro + i * TAU / 5) * q, y, math.cos(giro + i * TAU / 5) * q] for q, y in ((r, y0), (r2, y1)) for i in range(5)]; return V, [[0, 1, 2, 3, 4], [9, 8, 7, 6, 5]] + [[i, i + 5, (i + 1) % 5 + 5, (i + 1) % 5] for i in range(5)]
gi = pi / 5
P_('pied2', penta(2.45, .3, .95, 2.35, gi), bisel=.06, ang=28); P_('pied', penta(2.05, .95, 2.45, 1.95, gi), bisel=.04, ang=28); P_('pied2', penta(2.3, 2.45, 2.62, 2.42, gi), bisel=.04, ang=28); P_('pied2', penta(2.42, 2.62, 2.8, 2.2, gi), bisel=.04, ang=28)
ap = 2.0 * math.cos(pi / 5)
def cara5(i, L):
    for VF, g in L: V, F = VF; V = np.array(V, float); a = i * TAU / 5; V = rot(rot(V, rx=-.062) + np.array([0, 1.7, ap * 1.0]), ry=a); P_(g, (V, F), bisel=.02, ang=30)
def pris(pol, g=.12, z=0): V, F = prisma(pol, g); return mov(V, 0, 0, z), F
marco = lambda: [((mov(caja(w, h, .1)[0], x, y, .02)), caja(1, 1, 1)[1]) for w, h, x, y in ((1.75, .1, 0, .62), (1.75, .1, 0, -.62), (.1, 1.34, -.86, 0), (.1, 1.34, .86, 0))]
SIM = [ # luna y corona (Valdrak), fuego (Rufo), agua (Maris), metal (Ferrán), tierra (Alarion)
 [pris([(math.sin(a) * .46, math.cos(a) * .46) for a in np.linspace(-2.5, 2.5, 15)] + [(math.sin(a) * .36, .1 + math.cos(a) * .33) for a in np.linspace(2.35, -2.35, 13)])] + [pris([(-.05 + x, .52 - abs(x) * .2), (.05 + x, .52 - abs(x) * .2), (x, .3)], .1) for x in (-.18, 0, .18)],
 [pris([(0, .52), (.12, .28), (.3, .12), (.34, -.16), (.2, -.42), (-.2, -.42), (-.34, -.14), (-.24, .14), (-.16, .02), (-.08, .24)]), pris([(0, .08), (.14, -.12), (.1, -.34), (-.1, -.34), (-.14, -.14)], .2)],
 [pris([(x, y + .09 * math.sin(x * 9)) for x in np.linspace(-.62, .62, 13)] + [(x, y - .1 + .09 * math.sin(x * 9)) for x in np.linspace(.62, -.62, 13)], .12) for y in (.36, .08, -.2)],
 [pris([(-.09, -.48), (.09, -.48), (.07, .1), (-.07, .1)]), pris([(-.4, .12), (.4, .12), (.46, .2), (.46, .4), (.4, .48), (-.4, .48), (-.46, .4), (-.46, .2)], .2)],
 [pris([(-.62, -.42), (.62, -.42), (.3, .1), (.14, -.02), (-.1, .46), (-.3, .06)]), pris([(-.2, .27), (-.1, .46), (.0, .26), (-.06, .2), (-.12, .27)], .18)]]
for i in range(5): cara5(i, [(m, 'pied2') for m in marco()] + [(s_, 'pied3') for s_ in SIM[i]])
for i in range(5): # caños con cabeza de dragón en las esquinas
    a = gi + i * TAU / 5; r = 2.02; V, F = esfera(.42, .4, .5, 8, 6); P_('pied3', (rot(mov(V, 0, 0, r + .05), ry=a) + np.array([0, 1.9, 0]), F), ang=50); V, F = zloft([(0, .3, .26, 0), (.3, .24, .16, -.02), (.42, .18, .1, -.03)], 8); P_('pied3', (rot(mov(V, 0, 0, r + .18), ry=a) + np.array([0, 1.86, 0]), F), ang=50)
    for q in (-1, 1): P_('pied3', (rot(mov(tubo([(q * .1, .14, .02), (q * .17, .3, -.06), (q * .2, .42, -.2)], [.05, .04, .005], 5)[0], 0, 0, r + .02), ry=a) + np.array([0, 1.95, 0]), tubo([(0, 0, 0), (0, 1, 0), (0, 2, .1)], [.05, .04, .005], 5)[1]), ang=50)
# taza de la fuente
grupo('est.taza'); V, F = torno([(0, 5.0), (.18, 5.0), (.2, 4.86), (.52, 4.8), (.6, 4.94), (.78, 5.02), (.9, 4.94), (.92, 4.6), (.86, 4.48), (.5, 4.4), (.3, 4.36)], 40); P_('pied', (V, F), ang=35)
for i in range(20): a = i / 20 * TAU; cajaP('pied2', .34, .44, .16, math.sin(a) * 4.9, .37, math.cos(a) * 4.9, ry=a, b=.03)
V, F = torno([(0, 5.55), (.14, 5.5), (.15, 4.9)], 40); P_('pied2', (V, F), ang=30)
grupo('est.monedas'); rm = random.Random(4)
for i in range(46): a, r = rm.uniform(0, TAU), rm.uniform(2.6, 4.2); V, F = torno([(0, .055), (.014, .055)], 7); P_('moneda' if i % 3 else 'moneda2', mueve((V, F), math.sin(a) * r, .34, math.cos(a) * r, rm.uniform(-.2, .2), 0, rm.uniform(-.2, .2)), ang=30)

# ---------- naturaleza ----------
def hojita(c, n, t, L, w, g=0):
    # penacho plano de hojas: 5 puntas
    n = np.array(n) / np.linalg.norm(n); t = np.array(t) - n * (np.array(t) @ n); t /= np.linalg.norm(t) or 1; s = np.cross(n, t); q = lambda a, b, e: np.array(c) + s * a * w + t * b * L + n * e * L
    return [q(0, -.35, -.05), q(-.62, .02, .04), q(-.42, .62, .0), q(0, 1, -.04), q(.45, .58, .0), q(.6, -.02, .04)], [[0, 5, 4], [0, 4, 3], [0, 3, 2], [0, 2, 1]]
def copa(c, r, seed, n=20, rol='hoja', esc=(1, .82, 1), L=.62):
    rr_ = random.Random(seed); c = np.array(c, float); e = np.array(esc); V, F = esfera(r * 1.7 * e[0], r * 1.7 * e[1], r * 1.7 * e[2], 7, 5); PIEZAS_ESF.append((len(PIEZAS), c)); P_(rol + '2', (V + c, F), ang=180); L_ = []
    for i in range(n):
        y = 1 - 2 * (i + .5) / n; ph_ = i * 2.4 + rr_.uniform(-.3, .3); rad = math.sqrt(max(0, 1 - y * y)); d = np.array([math.cos(ph_) * rad, y, math.sin(ph_) * rad])
        if y < -.72: continue
        t = np.array([d[0] * .5 + rr_.uniform(-.5, .5), -.9 + .5 * d[1], d[2] * .5 + rr_.uniform(-.5, .5)]); L_.append(hojita(c + d * r * e * rr_.uniform(.84, 1.02), d + np.array([0, .25, 0]), t, r * L * rr_.uniform(.85, 1.2), r * L * .95))
    PIEZAS_ESF.append((len(PIEZAS), c)); P_(rol, junta(L_), ang=180)
PIEZAS_ESF = []
def rama(P, r0, r1, n=6, rol='tronco'): k = len(P); P_(rol, tubo(P, [r0 + (r1 - r0) * (i / (k - 1)) for i in range(k)], n), ang=60)
def raices(r, n, L, seed, rol='tronco'):
    q = random.Random(seed)
    for i in range(n): a = i / n * TAU + q.uniform(-.3, .3); l = L * q.uniform(.75, 1.25); P_(rol, tubo([(math.sin(a) * r * .4, r * 1.9, math.cos(a) * r * .4), (math.sin(a) * r * .95, r * .7, math.cos(a) * r * .95), (math.sin(a) * l, -.03, math.cos(a) * l)], [r * .42, r * .36, r * .08], 5), ang=60)
def arbolB(nm, seed, H=2.5, copas=(), r=.28, torcido=.15):
    grupo(nm); q = random.Random(seed); P = [(0, -.05, 0)]; x = z = 0
    for i in range(1, 5): x += q.uniform(-torcido, torcido); z += q.uniform(-torcido, torcido); P.append((x, H * i / 4, z))
    rama(P, r * 1.1, r * .62, 7); raices(r, 5, r * 2.7, seed); t = np.array(P[-1])
    for i, (cx, cy, cz, cr) in enumerate(copas):
        c = np.array([cx, cy, cz]); b = np.array(P[2 + i % 3]); m = (b + c) / 2 + np.array([0, -.12, 0]); rama([b, m, c], r * .48, r * .16, 5); copa(c, cr, seed * 10 + i, 19 if cr > 1 else 15)
arbolB('ar1.a', 1, 2.6, [(0, 4.5, .1, 1.45), (1.25, 3.5, .4, 1.12), (-1.2, 3.7, -.3, 1.15), (.2, 3.4, -1.15, 1.05), (-.2, 3.3, 1.2, 1.0)])
arbolB('ar2.a', 2, 2.9, [(.3, 5.1, 0, 1.3), (1.15, 4.1, -.5, 1.05), (-1.05, 4.4, .35, 1.1), (-.5, 3.5, -1.0, .9), (.5, 3.4, 1.05, .95), (1.5, 3.1, .6, .72)], .25, .22)
arbolB('ar3.a', 3, 2.1, [(0, 3.7, 0, 1.5), (1.45, 3.0, .2, 1.1), (-1.4, 2.9, .3, 1.15), (0, 2.9, -1.4, 1.05)], .32, .1)
def pino(nm, seed, H=5.6, n=6, r0=1.65):
    grupo(nm); rama([(0, -.05, 0), (.03, H * .5, 0), (0, H * .97, 0)], .24, .04, 6); raices(.22, 4, .55, seed); q = random.Random(seed)
    for k in range(n):
        t = k / (n - 1); y = H * (.24 + .72 * t); R1 = r0 * (1 - t) ** .85 + .22; pts = 9 if k < 3 else 7; V = [[0, y + .5 + .45 * (1 - t), 0]]; g_ = q.uniform(0, 6)
        for i in range(pts * 2): a = g_ + i / (pts * 2) * TAU; out = i % 2 == 0; l = R1 * (1 if out else .62) * q.uniform(.88, 1.1); V.append([math.sin(a) * l, y - (.34 if out else .02) * (1.1 - t * .5), math.cos(a) * l])
        V.append([0, y + .12, 0]); m = pts * 2; F = [[0, 1 + i, 1 + (i + 1) % m] for i in range(m)] + [[m + 1, 1 + (i + 1) % m, 1 + i] for i in range(m)]; PIEZAS_ESF.append((len(PIEZAS), None)); P_('hoja', (V, F), ang=55)
pino('pi1.a', 11); pino('pi2.a', 12, 6.6, 7, 1.5)
def seco(nm, seed):
    grupo(nm); q = random.Random(seed); P = [(0, -.05, 0), (q.uniform(-.2, .2), .8, q.uniform(-.2, .2)), (q.uniform(-.35, .35), 1.7, q.uniform(-.35, .35)), (q.uniform(-.3, .3), 2.7, q.uniform(-.3, .3)), (q.uniform(-.6, .6), 3.8, q.uniform(-.6, .6))]; P_('tronco', tubo(P, [.32, .25, .2, .14, .02], 6), ang=45); raices(.28, 5, .85, seed)
    for i in range(6):
        b = np.array(P[1 + i % 3]) + np.array([0, q.uniform(.1, .7), 0]); a = i * 1.15 + q.uniform(-.3, .3); d = np.array([math.sin(a), .55, math.cos(a)]); l = q.uniform(1.0, 1.7); p1 = b + d * l * .5; p2 = b + d * l + np.array([0, q.uniform(.1, .6), 0]); P_('tronco', tubo([b, p1, p2], [.1, .07, .008], 5), ang=45)
        for s in (-1, 1): e = a + s * .8; P_('tronco', tubo([p1, p1 + np.array([math.sin(e), .5, math.cos(e)]) * l * .42], [.05, .005], 4), ang=45)
seco('se1.a', 21); seco('se2.a', 23)
def arbusto(nm, seed): grupo(nm); [copa((x, y, z_), r, seed + i, 12, L=.75) for i, (x, y, z_, r) in enumerate(((0, .42, 0, .55), (.5, .3, .15, .4), (-.42, .32, -.2, .42)))]
arbusto('mat.a', 31)
# rocas talladas en tres tamaños
def rocaP(nm, s, seed, n=15): grupo(nm); roca(W0, 'roca', (0, s[1] * .32, 0), s, seed, n, bis=.05); roca(W0, 'roca', (s[0] * .36, s[1] * .12, s[2] * .24), (s[0] * .45, s[1] * .42, s[2] * .5), seed + 50, 12, bis=.04)
for i, (s, sd) in enumerate((((1, 1, 1), 3), ((1.25, .8, 1), 8), ((.95, 1.45, .9), 14), ((1.1, 1.1, 1.05), 27))): rocaP(f'ro{i}.a', s, sd)
# árbol gigante de Cabraluna: tronco hueco con puerta de raíces, faroles y copas en capas
grupo('gig.a'); P = [(0, -.1, 0), (.25, 3, .1), (-.2, 6.5, .3), (.4, 10, 0), (.2, 13.5, -.3)]; P_('tronco', tubo(P, [2.5, 1.9, 1.65, 1.45, 1.1], 12), ang=60)
for i in range(9): a = i / 9 * TAU + .2; l = 4.6 + (i * 7 % 5) * .55; P_('tronco', tubo([(math.sin(a) * 1.1, 3.4, math.cos(a) * 1.1), (math.sin(a) * 2.0, 1.5, math.cos(a) * 2.0), (math.sin(a + .12) * 3.2, .55, math.cos(a + .12) * 3.2), (math.sin(a + .25) * l, -.12, math.cos(a + .25) * l)], [.75, .72, .48, .1], 7), ang=60)
CG = [(0, 17.5, 0, 5.2), (5.6, 14.5, 1.5, 4.1), (-5.4, 15, -1.2, 4.3), (1.2, 14.2, 5.8, 4.0), (-1.4, 14.4, -5.8, 4.1), (8.8, 12.0, -2.2, 3.0), (-8.6, 12.2, 2.6, 3.1), (-4.4, 12.4, 6.6, 2.9), (5.2, 12.2, -6.4, 3.0), (6.8, 11.2, 5.6, 2.5)]
for i, (cx, cy, cz, cr) in enumerate(CG): b = np.array(P[2 + (i % 3 > 0) + (i % 5 == 0)]); c = np.array([cx, cy - cr * .35, cz]); rama([b, b * .55 + c * .45 + np.array([0, -.4, 0]), c], .85 if i < 5 else .55, .25, 7); copa((cx, cy, cz), cr, 70 + i, 46 if cr > 3.5 else 34, L=.42)
for i, (cx, cy, cz, cr) in enumerate(CG[1:]): x, z_ = cx * .8, cz * .8; y = cy - cr * .9; L = 2.2 + (i % 3) * .9; P_('cuerda', tubo([(x, y + .6, z_), (x, y - L, z_)], .03, 4)); V, F = torno([(-.42, .16), (-.36, .24), (.18, .24), (.3, .1)], 6); P_('farol', (mov(V, x, y - L - .3, z_), F), luz=1.7); V, F = torno([(-.5, .1), (-.42, .27), (-.38, .27)], 6); P_('fierro', (mov(V, x, y - L - .3, z_), F), ang=30); V, F = torno([(.18, .3), (.36, .06)], 6); P_('fierro', (mov(V, x, y - L - .3, z_), F), ang=30)
for i in range(7): a = 1.1 + i * .62; y = 1.2 + i * .85; P_('tabla', mueve(caja(1.5, .13, .75), math.sin(a) * 2.35, y, math.cos(a) * 2.35, 0, a, 0), bisel=.03, ang=30)
# ---------- hiedra, macetas y objetos de la calle ----------
def hiedra(nm, seed, w, h, n):
    grupo(nm); q = random.Random(seed); L_ = []
    for i in range(n):
        t = i / n; y = h * t ** .8 * q.uniform(.75, 1.05); x = (q.random() - .5) * w * (1.05 - .75 * (y / h) ** 1.2) + math.sin(y * 1.7 + seed) * .18 * w; L_.append(hojita((x, y, .05 + q.uniform(0, .07)), (q.uniform(-.35, .35), .35, 1), (q.uniform(-.4, .4), -1, 0), q.uniform(.2, .32), .26))
    P_('hiedra', junta(L_), ang=180)
    for k in range(3): x = (k - 1) * w * .25; P_('rama', tubo([(x * 1.2, 0, .02), (x + .1, h * .35, .03), (x * .5, h * .7, .02)], [.035, .025, .008], 4))
hiedra('hi1.a', 1, 1.7, 3.6, 64); hiedra('hi2.a', 2, 2.6, 2.6, 64); hiedra('hi3.a', 5, 1.3, 5.2, 70)
grupo('fa.pared'); cajaP('fierro', .08, .34, .05, 0, 0, .02, b=0); P_('fierro', tubo(bezier([(0, .12, .04), (0, .34, .2), (0, .36, .42), (0, .2, .44)], 6), .022, 5)); V, F = torno([(-.2, .08), (-.16, .13), (.14, .15), (.17, .12)], 6); P_('farol', (mov(V, 0, -.02, .44), F), luz=1.6); V, F = torno([(.13, .2), (.27, .04), (.31, .03)], 6); P_('fierro', (mov(V, 0, -.02, .44), F), ang=30); V, F = torno([(-.25, .05), (-.2, .15), (-.17, .15)], 6); P_('fierro', (mov(V, 0, -.02, .44), F), ang=30)
grupo('le.brazo'); P_('fierro', tubo([(0, 0, 0), (0, 0, 1.35)], .028, 5)); P_('fierro', tubo(bezier([(0, -.42, 0), (0, -.38, .35), (0, -.05, .4), (0, 0, .8)], 7), .02, 5)); P_('fierro', tubo([(0, .0 + math.sin(a) * .09, 1.35 + .09 + math.cos(a + pi) * .09) for a in np.linspace(0, 5, 8)], .018, 4)); [P_('fierro', tubo([(0, 0, z_), (0, -.16, z_)], .012, 4)) for z_ in (.5, 1.15)]
OV = [(math.sin(a) * .42, math.cos(a) * .36) for a in np.linspace(0, TAU, 17)[:-1]]
def letrero(nm, dib): grupo(nm); V, F = prisma(OV, .07, 'zy'); P_('letra', (mov(V, 0, -.52, .82), F), bisel=.012, ang=30); V, F = prisma([(x * 1.12, y * 1.12) for x, y in OV], .045, 'zy'); P_('letra2', (mov(V, 0, -.52, .82), F), bisel=.01, ang=30); [P_('oro', (mov(prisma(d, .11, 'zy')[0], 0, -.52, .82), prisma(d, .11, 'zy')[1]), ang=30) for d in dib]
letrero('le.jarra', [[(-.14, .2), (.1, .2), (.1, -.2), (-.14, -.2)], [(.12, .13), (.22, .13), (.22, -.1), (.12, -.1), (.12, -.05), (.17, -.05), (.17, .08), (.12, .08)]]); letrero('le.pan', [[(math.sin(a) * .26, math.cos(a) * .13 - .02) for a in np.linspace(0, TAU, 13)[:-1]]]); letrero('le.tijera', [[(-.2, .18), (-.12, .22), (.22, -.12), (.16, -.18)], [(.2, .18), (.12, .22), (-.22, -.12), (-.16, -.18)]]); letrero('le.yunque', [[(x * 2.6, y * 2.6) for x, y in YU]]); letrero('le.llave', [[(-.05, .05), (.05, .05), (.05, -.24), (.14, -.24), (.14, -.18), (.05, -.18), (-.05, -.24)], [(math.sin(a) * .13, .13 + math.cos(a) * .13) for a in np.linspace(0, TAU, 11)[:-1]]]); letrero('le.pez', [[(-.26, 0), (-.1, .13), (.1, .08), (.18, 0), (.28, .12), (.28, -.12), (.18, 0), (.1, -.08), (-.1, -.13)]])
def saco(nm): grupo(nm); P_('tela', loft([(0, .42, .36, .8, 0, 0), (.12, .58, .5, .75, 0, 0), (.38, .55, .48, .75, .01, 0), (.56, .3, .27, .9, .02, 0), (.62, .16, .14, 1, .02, 0), (.7, .26, .2, 1, .03, 0)], 10), ang=70); P_('cuerda', tubo([(.02 + math.sin(a) * .085, .62, math.cos(a) * .075) for a in np.linspace(0, TAU, 9)[:-1]], .022, 4, cerrado=True))
saco('ob.saco')
grupo('ob.canasta'); V, F = torno([(0, .2), (.05, .25), (.26, .31), (.3, .33), (.3, .27), (.12, .24)], 12); P_('mimbre', (V, F), ang=40); P_('mimbre', tubo([(math.cos(a) * .3, .28 + math.sin(a) * .28, 0) for a in np.linspace(0, pi, 9)], .025, 5)); [P_('mimbre2', tubo([(math.sin(a) * r_, y, math.cos(a) * r_) for a in np.linspace(0, TAU, 13)[:-1]], .018, 4, cerrado=True)) for y, r_ in ((.09, .265), (.19, .295))]
def pan_(nm, n): grupo(nm); [P_('pan', mueve(esfera(.3, .13, .15, 9, 6), (i % 3 - 1) * .1, .06 + (i // 3) * .1, (i % 2 - .5) * .16, 0, i * 1.1, 0), ang=180) for i in range(n)]
pan_('ob.pan', 6)
grupo('ob.jarron'); V, F = torno([(0, .13), (.08, .22), (.28, .25), (.44, .15), (.5, .1), (.58, .14), (.6, .12)], 11); P_('barro', (V, F), ang=50)
grupo('ob.balde'); V, F = torno([(0, .16), (.32, .21), (.32, .18), (.05, .14)], 10); P_('tabla', (V, F), ang=35); [P_('fierro', tubo([(math.sin(a) * r_, y, math.cos(a) * r_) for a in np.linspace(0, TAU, 11)[:-1]], .014, 4, cerrado=True)) for y, r_ in ((.07, .178), (.25, .204))]
grupo('ob.banca'); cajaP('tabla', 2.1, .1, .3, 0, .5, .12); cajaP('tabla', 2.1, .1, .26, 0, .5, -.16); cajaP('tabla', 2.1, .26, .07, 0, .88, -.36, rx=-.2); [cajaP('fierro', .08, .5, .5, x, .25, -.02, b=.01) or cajaP('fierro', .07, .62, .07, x, .72, -.33, rx=-.2, b=.01) for x in (-.85, .85)]
grupo('ob.carro')  # carro de carga
cajaP('tabla', 1.7, .1, 3.0, 0, .86, 0); [cajaP('tabla', .08, .24, 3.0, q * .83, 1.0 + j * .29, 0, rz=q * -.12) for q in (-1, 1) for j in (0, 1)]; [cajaP('tabla2', .1, .78, .1, q * .88, 1.18, z_, rz=q * -.12) for q in (-1, 1) for z_ in (-1.3, 0, 1.3)]; cajaP('tabla', 1.7, .55, .08, 0, 1.15, -1.48)
for q in (-1, 1):
    for z_ in (-.95, .95):
        P_('tabla2', tubo([(q * 1.02, .52 + math.sin(a) * .47, z_ + math.cos(a) * .47) for a in np.linspace(0, TAU, 15)[:-1]], .06, 5, cerrado=True, arriba=(1, 0, 0))); P_('fierro', tubo([(q * 1.02, .52 + math.sin(a) * .53, z_ + math.cos(a) * .53) for a in np.linspace(0, TAU, 15)[:-1]], .025, 4, cerrado=True, arriba=(1, 0, 0))); [P_('tabla2', tubo([(q * 1.02, .52, z_), (q * 1.02, .52 + math.sin(a) * .46, z_ + math.cos(a) * .46)], .032, 4)) for a in np.linspace(0, TAU, 9)[:-1]]; V, F = torno([(-.1, .09), (.1, .09)], 7, 'x'); P_('fierro', (mov(V, q * 1.03, .52, z_), F), ang=30)
[P_('tabla2', tubo([(q * .5, .78, 1.4), (q * .42, .5, 3.1)], .05, 5)) for q in (-1, 1)]; [P_('fierro', tubo([(-1.0, .52, z_), (1.0, .52, z_)], .04, 5)) for z_ in (-.95, .95)]
grupo('ob.heno'); P_('heno', (loft([(-.4, .8, 1.3, .6, 0, 0), (0, .86, 1.36, .6, 0, 0), (.4, .8, 1.3, .6, 0, 0)], 12)), ang=40); [P_('cuerda', tubo([(math.sin(a) * .45, math.cos(a) * .43, z_) for a in np.linspace(0, TAU, 13)[:-1]], .02, 4, cerrado=True)) for z_ in (-.35, .35)]
grupo('ob.flores'); q_ = random.Random(6)
for i in range(16): a, r_ = i * 2.4, .06 + i * .017; x, z_ = math.sin(a) * r_, math.cos(a) * r_; h_ = .26 + q_.uniform(0, .14); P_('tallo', tubo([(x * .3, 0, z_ * .3), (x, h_, z_)], .012, 4)); V, F = torno([(0, .015), (.03, .075), (.055, .05), (.06, .01)], 6); P_(('flor', 'flor2', 'flor3')[i % 3], mueve((V, F), x, h_, z_, z_ * 1.2, 0, -x * 1.2), ang=30)
P_('tela', torno([(0, .1), (.1, .13), (.2, .19)], 8), ang=40)
grupo('ob.vela'); V, F = torno([(0, .05), (.17, .05), (.18, .03)], 7); P_('cera', (V, F), ang=35); V, F = torno([(.18, .012), (.23, .035), (.32, .002)], 6); P_('llama', (V, F), luz=2.4)
grupo('ob.andamio'); [P_('tabla2', tubo([(x, 0, z_), (x, 5.6, z_)], .06, 5)) for x in (-1.7, 0, 1.7) for z_ in (0, 1.1)]; [cajaP('tabla', 3.7, .08, .52, 0, y, z_) for y in (2.0, 4.0) for z_ in (.28, .84)]; [P_('tabla2', tubo([(-1.7, y, z_), (1.7, y, z_)], .045, 5)) for y in (2.9, 4.9) for z_ in (1.1,)]; P_('tabla2', tubo([(-1.7, .1, 1.12), (1.7, 3.9, 1.12)], .045, 5)); [P_('tabla2', tubo([(q * .22 + .9, 0, 1.75), (q * .22 + .9, 4.4, 1.2)], .04, 5)) for q in (-1, 1)]; [P_('tabla2', tubo([(.68, y, 1.75 - y * .125), (1.12, y, 1.75 - y * .125)], .028, 4)) for y in np.arange(.4, 4.2, .42)]
grupo('ob.quemado'); q_ = random.Random(9); [P_('carbon', mueve(caja(.24, q_.uniform(2.2, 4.2), .24), q_.uniform(-2, 2), .55 + i * .12, q_.uniform(-1, 1), q_.uniform(-.4, .4), q_.uniform(0, 3), 1.2 + q_.uniform(-.3, .35)), bisel=.03, ang=30) for i in range(8)]; [roca(W0, 'carbon', (q_.uniform(-2.2, 2.2), .15, q_.uniform(-1.3, 1.3)), (.8, .5, .7), 200 + i, 11) for i in range(6)]; V, F = esfera(.9, .3, .7, 8, 5); P_('brasa', (mov(V, .2, .12, .1), F), luz=.9)
grupo('ob.muneco'); P_('tela', esfera(.22, .3, .16, 8, 6), ang=60)
# puente alto: un arco del acueducto (tramo de 9 m)
grupo('pu.arco'); H_, S_, T_ = 9.0, 9.0, 2.2; A_ = [(math.cos(a) * 3.3, 4.6 + math.sin(a) * 3.0) for a in np.linspace(0, pi, 13)]; pol = [(-S_ / 2, 0), (-3.3, 0)] ; cont_ = [(-4.5, 4.4), (-4.5, H_), (4.5, H_), (4.5, 4.4), (3.3, 4.6)] + A_[1:-1] + [(-3.3, 4.6)]
V, F = prisma(cont_, T_); P_('pied', (V, F), ang=30)
for i in range(13): a = (i + .5) / 13 * pi; V, F = prisma([(math.cos(a - .1) * 3.24, 4.6 + math.sin(a - .1) * 2.94), (math.cos(a - .1) * 3.95, 4.6 + math.sin(a - .1) * 3.65), (math.cos(a + .1) * 3.95, 4.6 + math.sin(a + .1) * 3.65), (math.cos(a + .1) * 3.24, 4.6 + math.sin(a + .1) * 2.94)], T_ + .24); P_('pied2', (V, F), bisel=.04, ang=28)
cajaP('pied2', S_, .34, T_ + .6, 0, H_ + .1, 0, b=.05); [cajaP('pied', S_, .8, .34, 0, H_ + .65, q * (T_ / 2 + .02), b=.03) for q in (-1, 1)]; [cajaP('pied2', .62, 1.2, .5, x, H_ + .8, q * (T_ / 2 + .02), b=.04) for q in (-1, 1) for x in (-3, 0, 3)]
grupo('pu.pila'); P_('pied', loft([(0, 2.9, 3.4, .35, 0, 0), (.7, 2.8, 3.3, .35, 0, 0), (.75, 2.35, 2.6, .35, 0, 0), (4.3, 2.2, 2.4, .35, 0, 0)], 12), ang=30); P_('pied2', loft([(4.2, 2.7, 2.9, .35, 0, 0), (4.5, 2.8, 3.0, .35, 0, 0), (4.65, 2.5, 2.7, .35, 0, 0)], 12), ang=30)
# luna de piedra partida
grupo('lu.media'); r1, r2 = 5.4, 3.7; me_ = [(math.sin(a) * r1, math.cos(a) * r1) for a in np.linspace(.32, 5.75, 26)] + [(.9 + math.sin(a) * r2, .5 + math.cos(a) * r2) for a in np.linspace(5.6, .55, 22)]
V, F = prisma(me_, 1.5); V = np.array(V); rq = np.random.RandomState(3); P_('luna', (V, F), bisel=.16, ang=24)
for i in range(11): a = .7 + i * .46; r_ = (r1 + r2) / 2 + .35 * math.sin(i); [P_('runa', mueve(prisma([(-.09, .4), (.09, .4), (.12, -.4), (-.12, -.4)], .1), math.sin(a) * r_, math.cos(a) * r_, q * .76, 0, 0, -a), luz=1.0) for q in (-1, 1)]
for i in range(9): a = 1 + i * .55; rr2 = r1 * 1.0; roca(W0, 'luna', (math.sin(a) * rr2, math.cos(a) * rr2, .2 * math.sin(i * 3)), (1.3, 1.1, 1.7), 300 + i, 12)
grupo('lu.trozo'); roca(W0, 'luna', (0, 0, 0), (2.6, 1.8, 1.7), 340, 15, bis=.08); roca(W0, 'luna', (1.1, .5, .2), (1.3, 1.1, 1.2), 341, 12)
# gato y paloma
def gato(nm, sentado=1):
    grupo(nm)
    if sentado: P_('gato', tubo([(0, .08, -.1), (0, .2, -.06), (0, .34, .03), (0, .42, .08)], [.13, .135, .1, .07], 8), ang=180); [P_('gato', tubo([(q * .05, .3, .1), (q * .05, .12, .15), (q * .05, .02, .17)], [.045, .03, .03], 6), ang=180) for q in (-1, 1)]; P_('gato', tubo(bezier([(.05, .06, -.18), (.28, .04, -.2), (.26, .03, .1), (.1, .04, .2)], 7), [.045, .045, .04, .035, .03, .025, .01], 6), ang=180); h = (0, .47, .13)
    else: P_('gato', tubo([(0, .1, -.24), (0, .13, -.1), (0, .13, .08), (0, .13, .2)], [.09, .12, .11, .07], 8), ang=180); P_('gato', tubo(bezier([(0, .1, -.3), (.24, .05, -.34), (.3, .04, -.1), (.2, .05, .08)], 7), [.045, .045, .04, .035, .03, .025, .01], 6), ang=180); h = (.02, .17, .27)
    V, F = esfera(.2, .17, .18, 9, 7); P_('gato', (mov(V, *h), F), ang=180)
    for q in (-1, 1): V, F = torno([(0, .05), (.09, .003)], 4); P_('gato', mueve((V, F), h[0] + q * .06, h[1] + .055, h[2] - .01, 0, .78, -q * .2), ang=25); V, F = esfera(.03, .04, .015, 6, 4); P_('ojo', (mov(V, h[0] + q * .042, h[1] + .015, h[2] + .085), F))
    V, F = esfera(.025, .018, .02, 5, 4); P_('nariz', (mov(V, h[0], h[1] - .015, h[2] + .095), F))
gato('an.gato1'); gato('an.gato2', 0)
grupo('an.paloma'); P_('plu', zloft([(-.17, .05, .02, .02), (-.1, .09, .05, .01), (-.02, .13, .12, 0), (.07, .1, .11, .02), (.12, .06, .07, .07), (.15, .06, .06, .1), (.19, .035, .035, .1)], 8), ang=180); V, F = torno([(0, .014), (.05, .002)], 4, 'z'); P_('pico', (mov(V, 0, .1, .2), F)); [P_('pico', tubo([(q * .025, -.05, .0), (q * .025, -.11, .01)], .008, 4)) for q in (-1, 1)]
grupo('an.alap'); P_('plu2', ([[0, .02, .06], [.12, .03, .07], [.27, .02, .0], [.2, .015, -.07], [.1, .015, -.09], [0, .02, -.08]], [[0, 1, 2, 3, 4, 5]]), ang=60)
