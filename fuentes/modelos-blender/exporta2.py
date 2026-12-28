# Junta las piezas, hornea sombra y desgaste por vértice, saca versión ligera y escribe js/modelos.js
import os
import sys, base64, zlib, json
exec(open('/home/claude/blender/gareth.py').read()); exec(open('/home/claude/blender/caras_lib.py').read()); exec(open('/home/claude/blender/armaduras.py').read()); exec(open('/home/claude/blender/arcanos.py').read()); exec(open('/home/claude/blender/hilda.py').read()); exec(open('/home/claude/blender/lobos.py').read()); exec(open('/home/claude/blender/corte.py').read()); exec(open('/home/claude/blender/reina.py').read()); LOB_ = os.environ.get('LOBOS') or os.path.exists('/home/claude/blender/lobos_ok'); PIEZAS[:] = [p for p in PIEZAS if p['g'][:2] not in ('wA', 'wX') and p['g'] != 'wC.col']; exec(open('/home/claude/blender/dragon.py').read())
META = {'cabeza': 6000, 'capa': 1900}
LIG = {'cuerpo': 1300, 'peto': 420, 'emblema': 80, 'hombros': 500, 'brazos': 380, 'piernas': 420, 'faldar': 260, 'tabardo': 130, 'bufanda': 120, 'capa': 420, 'escudo': 420, 'ham0': 480, 'ham1': 90, 'ham2': 90, 'ham3': 170, 'ham4': 160, 'ham5': 120, 'cabeza': 420, 'pelo': 220}
ESCP = 4000; ESC = bpy.context.scene; MET = {'malla', 'c', 'c2', 'dk', 'tr', 'met', 'st', 'st2', 'bz'}
ARC = ('re.', 'vk.', 'pr.', 'al.', 'ru.', 'ma.', 'fe.', 'va.', 'hi.', 'wA.', 'wB.', 'wC.')
def RS(p): return (RESTW if p['g'][0] == 'w' and '.' in p['g'] else RESTP if p['g'][:3] == 'pr.' else RESTR if p['g'][:3] == 're.' else REST)[p['b']]
def reduce(me, ratio, ang):
    ob = bpy.data.objects.new('t', me); ESC.collection.objects.link(ob); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = ratio; m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); r = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); bpy.data.objects.remove(ob)
    for p in r.polygons: p.use_smooth = True
    r.set_sharp_from_angle(angle=math.radians(ang)); return r
def plano(me, a=3):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(a), verts=bm.verts, edges=bm.edges, use_dissolve_boundaries=False); bmesh.ops.triangulate(bm, faces=bm.faces, quad_method='BEAUTY', ngon_method='BEAUTY'); bm.to_mesh(me); bm.free()
def nivel(meta, lig):
    PIEZAS = [p for p in globals()['PIEZAS'] if not (lig and DRA(p))]; out = []; tot = {}
    for p in PIEZAS: tot[p['g']] = tot.get(p['g'], 0) + len(p['me'].polygons)
    for p in PIEZAS:
        if lig and 'lo' in p: out.append({**p, 'me': p['lo']}); continue
        me = p['me']; n = len(me.polygons); L_ = LIB(p); k = (1 if not lig or n < 24 or p['r'] in ('pup', 'ojo', 'rend', 'oj') else (1 if n <= 32 else .5 if n < 90 or p['luz'] else .32) if p['g'][:3] in ARC else .36 if SET(p) else .3 if p['g'].startswith(('pe', 'ba')) else .34) if L_ else meta[p['g']] / tot[p['g']] if lig else META.get(p['g'], 9e9) / tot[p['g']]; d = np.array([v.co for v in me.vertices]); tam = np.sort(d.max(0) - d.min(0))
        if L_ and lig and (p['b'] == 18 or p['r'] in ('brillo', 'pest', 'sk2') or SET(p) and p['r'] != 'oj' and (tam[2] < .06 or p['r'] == 'tr' and tam[1] < .05)): continue
        if not L_ and lig and (tam[2] < .05 or tam[1] < .024 and not p['luz']) and p['r'] not in ('ojo', 'iris', 'pest', 'boca', 'hr2', 'pup', 'nar'): continue
        if lig and p['r'] in ('brillo',): continue
        if not lig and not L_ and p['g'] not in META:
            k = 1; o_ = p['r']
            if p['g'] == 'pelo': k = 1
            elif o_ in ('ojo',): k = .5
            elif n > 110 and o_ not in ('tr', 'em', 'g'): k = .8
            elif n > 200: k = .82
        if DRA(p) and p['g'] == 'dcabeza.p' and p['r'] == 'pe': k = 1700 / n
        if k < .98 and n > 24: me = reduce(me, max(k, 16 / n), 50 if lig else 42)
        out.append({**p, 'me': me})
    return out
def bvh(ps, esc=lambda p: True):
    V, F, o = [], [], 0
    for p in ps:
        if not esc(p): continue
        r = RS(p); V += [Vector(np.array(v.co) + r) for v in p['me'].vertices]; F += [[i + o for i in q.vertices] for q in p['me'].polygons]; o = len(V)
    return BVHTree.FromPolygons(V, F)
def DRA(p): return p['g'][0] == 'd' and '.' in p['g']
def SET(p): return '.' in p['g'] or p['g'] in ('capaA', 'capaV', 'capaG', 'capaY')
def LIB(p): return '_' in p['g'] or SET(p)
def mismo(p, q): return q['g'].split('.')[0] == p['g'].split('.')[0] if SET(p) else q['g'] in (p['g'], 'cab_' + p['g'][-1])
def limpia():
    # quita las caras que nunca se ven: tapadas por completo por piezas del mismo hueso
    import collections; H = collections.defaultdict(list); a = d = 0
    for p in PIEZAS: H[(p['b'], conj(p))].append(p)
    for ps in H.values():
        for p in [x for q in ps for x in ([q, {**q, 'me': q['lo']}] if 'lo' in q else [q])]:
            if p['b'] >= 18 or p['g'].startswith('cab_') or p['r'] in ('ojo', 'iris', 'pup', 'brillo'): continue
            # el escudo y el martillo comparan solo contra lo que siempre llevan puesto
            t = bvh([q for q in PIEZAS if q['b'] == p['b'] and mismo(p, q)]) if LIB(p) else bvh([q for q in ps if not (q['g'].startswith('ham') and q['g'] > p['g']) and q['g'] not in (('pelo', 'bufanda') if p['g'] not in ('pelo', 'bufanda') else ())]); t = bvh([{**q, 'me': q.get('lo', q['me'])} for q in PIEZAS if q['b'] == p['b'] and mismo(p, q)]) if p['me'] is p.get('lo') else t; bm = bmesh.new(); bm.from_mesh(p['me']); fuera = []; r = RS(p)
            for f in bm.faces:
                n = np.array(f.normal); c = np.array(f.calc_center_median()); vs = [c + (np.array(v.co) - c) * .8 for v in f.verts] + [c]
                if all(sombra2(t, q + r, n) for q in vs): fuera.append(f)
            a += len(bm.faces); d += len(fuera); bmesh.ops.delete(bm, geom=fuera, context='FACES'); bm.to_mesh(p['me']); bm.free()
    print('caras ocultas', d, 'de', a); PIEZAS[:] = [p for p in PIEZAS if len(p['me'].polygons)]
def sombra2(t, P, N):
    a = np.array([1, 0, 0]) if abs(N[0]) < .8 else np.array([0, 1, 0]); u = np.cross(N, a); u /= np.linalg.norm(u); v = np.cross(N, u); O = Vector(P + N * .001)
    for h in HEM:
        if t.ray_cast(O, Vector(u * h[0] + v * h[1] + N * h[2]), 5)[0] is None: return False
    return True
def conj(p):
    if LIB(p): return p['g']
    return 'ham' if p['g'].startswith('ham') else p['g'] if p['g'] in ('escudo', 'capa') else p['g'] if '_' in p['g'] else 'cuerpo'
k_ = np.arange(26) + .5; ph = np.arccos(1 - k_ / 26); th_ = pi * (1 + 5 ** .5) * k_; HEM = np.stack([np.cos(th_) * np.sin(ph), np.sin(th_) * np.sin(ph), np.cos(ph)], 1)
limpia()
for p in PIEZAS:
    if not LIB(p) and p['g'] not in ('capa', 'bufanda'): plano(p['me'])
T = {c: bvh(PIEZAS, lambda p, c=c: conj(p) == c and p['b'] != 18) for c in ('ham', 'escudo', 'capa', 'cuerpo')}
for g_ in {p['g']: p for p in PIEZAS if LIB(p)}.values(): T[g_['g']] = bvh(PIEZAS, lambda p, g_=g_: mismo(g_, p) and p['b'] != 18)
def sombra(t, P, N, dist):
    a = np.array([1, 0, 0]) if abs(N[0]) < .8 else np.array([0, 1, 0]); u = np.cross(N, a); u /= np.linalg.norm(u); v = np.cross(N, u); O = Vector(P + N * .003); s = 0
    for h in HEM:
        d = Vector(u * h[0] + v * h[1] + N * h[2]); r = t.ray_cast(O, d, dist)
        if r[0] is not None and r[1].dot(d) < 0: s += 1 - r[3] / dist
    return 1 - s / 26
def ruido(p): x, y, z = p * 21; return math.sin(x * 1.7 + math.sin(y * 2.1)) * math.sin(y * 1.3 + math.sin(z * 1.9)) * math.sin(z * 1.5 + math.sin(x * 1.1))
def color(p, L, W, n, ao, cv):
    r = p['r']; g = p['g']; s = .5 + .5 * ao ** 1.15; m = np.ones(3)
    if p['luz'] or r in ('ojo', 'pup', 'boca', 'boca2', 'pest', 'rend', 'lab'): return np.ones(3)
    if r in ('sk', 'sk2', 'nar'): return np.ones(3) * (.8 + .2 * ao)
    if r in MET: s *= 1 + np.clip(cv * 1.5, -.3, .42) + .07 * ruido(W); m = np.array([1, 1, 1.02])
    elif r in ('cuero', 'cuero2', 'boot', 'boot2', 'suela', 'glove', 'madera', 'cor', 'cor2', 'rama', 'asta', 'hueso', 'pie', 'pie2', 'garra'): s *= 1 + np.clip(cv * 1.3, -.3, .4) + .09 * ruido(W * 1.6)
    elif r in ('tela', 'capa', 'tab', 'capu', 'capu2', 'hoja', 'hoja2', 'musgo', 'forro', 'top', 'leg'): s *= 1 + np.clip(cv * 1.1, -.25, .22) + .04 * ruido(W)
    elif r in ('hr', 'hr2', 'cana', 'piel', 'piel2', 'pluma'): s *= 1 + np.clip(cv * 1.2, -.3, .35)
    if r in ('capa', 'forro') and p['b'] == 0: t = smooth(1.0, .5, W[1]); s *= 1.06 - .3 * t
    if False:
        x, y, z = L; ax = abs(x)
        barba = smooth(.135, .095, y) * smooth(-.02, .05, z) * (1 - .75 * gauss(ax, .03) * gauss(y - .092, .012)) * smooth(-.02, .03, y); m = m * (1 - barba * np.array([.34, .3, .22]))
        rub = gauss(ax - .078, .03) * gauss(y - .165, .026) * smooth(.04, .09, z) * .8 + gauss(ax, .022) * gauss(y - .168, .02) * smooth(.15, .17, z); m = m * (1 + rub * np.array([.06, -.13, -.12]))
        m = m * (1 - .3 * gauss(ax - .062, .036) * gauss(y - .216, .024) * smooth(.06, .1, z))
        oreja = smooth(.137, .15, ax) * gauss(y - .19, .05); m = m * (1 + oreja * np.array([.02, -.1, -.1])); m = m * (1 - .35 * smooth(.03, -.06, y))
    if DRA(p) and r == 'pe': t = smooth(-.15, .85, n[1]) * (1 - .5 * smooth(1.1, 1.7, L[2]) * (g == 'dcabeza.p')); m = m * (1 - t * np.array([.42, .44, .26]))
    if DRA(p) and r in ('lo', 'lo2'): t = smooth(-.3, .8, n[1]); m = m * (1 - t * np.array([.34, .36, .2]))
    return np.clip(m * s, 0, 1.95)
def empaca(ps):
    G_ = {}
    for p in ps:
        me = p['me']; me.calc_loop_triangles(); nv = len(me.vertices); L = np.array([v.co for v in me.vertices]); vn = np.array([v.normal for v in me.vertices]); W = L + RS(p); c = np.zeros(nv); k = np.zeros(nv)
        for e in me.edges:
            a, b = e.vertices; d = L[a] - L[b]; l = np.linalg.norm(d) or 1; c[a] += vn[a] @ d / l; c[b] -= vn[b] @ d / l; k[a] += 1; k[b] += 1
        cv = c / np.maximum(k, 1); t = T[conj(p)]; D = {'ham': .13, 'escudo': .12, 'capa': .1, 'capaA': .1, 'capaV': .1, 'capaG': .1, 'capaY': .1, 'cuerpo': .13}.get(conj(p), .7 if DRA(p) else .13 if SET(p) else .07); C = [color(p, L[i], W[i], vn[i], 1 if p['luz'] else sombra(t, W[i], vn[i], D), cv[i]) for i in range(nv)]
        cn = np.array([x.vector for x in me.corner_normals]); q = G_.setdefault((p['g'], p['b'], p['r'], p['luz'], p['tex']), dict(v=[], n=[], c=[], i=[], k={})); base = id(p); dm = np.sort(L.max(0) - L.min(0)); fino = float(np.clip(dm[1] / (.45 if DRA(p) else .11), .22, 1)) if p['r'] not in ('sk', 'hr', 'capa', 'forro', 'tab') else {'sk': 1, 'hr': .7}.get(p['r'], .8); fino = .5 if p['r'] in ('piel', 'piel2', 'hoja', 'hoja2') else fino; fino = 0 if p['b'] == 18 or p['r'] in ('boca2', 'nar', 'rend', 'lab', 'iris', 'pup', 'brillo', 'boca', 'pest', 'sk2', 'ojo', 'hr2') else fino
        for tr in me.loop_triangles:
            for l in tr.loops:
                v = me.loops[l].vertex_index; n = np.round(cn[l] * 127).astype(int); key = (base, v, *(n // 6)); j = q['k'].get(key)
                if j is None: j = q['k'][key] = len(q['v']); q['v'].append(L[v]); q['n'].append(n); q['c'].append([*np.round(C[v] * 128).clip(0, 255), round(fino * 255)])
                q['i'].append(j)
    return G_
def binario(G_):
    cab, P, N, C, I = [], [], [], [], []
    for (g, b, r, luz, tex), q in G_.items(): assert len(q['v']) < 65536; cab.append([g, b, r, luz, len(q['v']), len(q['i'])]); P += q['v']; N += q['n']; C += q['c']; I += q['i']
    P = np.round(np.array(P) * ESCP).astype(np.int32); I = np.array(I, np.int32); N = (np.round(np.array(N) / 4) * 4).clip(-124, 124).astype(np.int32); C = np.array(C); C = np.minimum(np.round(C / 4) * 4, 252).astype(np.int32)
    # deltas y bytes separados: comprime mucho mejor
    def dl(a): d = np.diff(a, prepend=0); z = np.where(d >= 0, d * 2, -d * 2 - 1).astype('<u2').tobytes(); return z[0::2] + z[1::2]
    def db(a): return (np.diff(a, prepend=0) & 255).astype('u1').tobytes()
    raw = b''.join(dl(P[:, k]) for k in range(3)) + dl(I) + b''.join(db(N[:, k]) for k in range(3)) + b''.join(db(C[:, k]) for k in range(4)); co = zlib.compressobj(9, zlib.DEFLATED, -15); return cab, co.compress(raw) + co.flush(), len(P), len(I) // 3
if __name__ == '__main__':
    S = []
    for lig, meta in ((0, META), (1, LIG)):
        ps = nivel(meta, lig); from collections import Counter; c = Counter()
        for p in ps: c[p['g']] += len(p['me'].polygons)
        cab, b, nv, nt = binario(empaca(ps)); print('ligero' if lig else 'completo', nv, nt, dict(c), len(b)); S.append('{ h: %s, d: %s }' % (json.dumps(cab, separators=(',', ':')), json.dumps(base64.b64encode(b).decode())))
        if not lig: import pickle; pickle.dump([(p['g'], BN[p['b']], p['r'], [tuple(round(x, 4) for x in v.co) for v in p['me'].vertices], [tuple(q.vertices) for q in p['me'].polygons]) for p in ps], open('/home/claude/blender/gareth.pkl', 'wb'))
    open(os.environ.get('SAL', '/home/claude/blackhaven/js/modelos.js'), 'w').write('// Modelos hechos en Blender: posiciones, índices, normales y sombra horneada por vértice\nexport const PIEZAS = [' + ',\n'.join(S) + '];\n')
