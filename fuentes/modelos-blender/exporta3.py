# Exporta el escenario a js/paisaje.js con el mismo empaquetado de los personajes
src = open('/home/claude/blender/exporta2.py').read(); a, b = src.split("if __name__ == '__main__':")
i = a.index("ESC = bpy.context"); pre = a[:i]; pos = a[i:]
exec(pre)
PIEZAS_D = [p for p in PIEZAS if p['g'][0] == 'd' and '.' in p['g']]; PIEZAS.clear()
exec(open('/home/claude/blender/escenario.py').read())
ESFERA = {id(PIEZAS[i]['me']): c for i, c in PIEZAS_ESF if i < len(PIEZAS)}
for i, c in PIEZAS_ESF: PIEZAS[i]['esf'] = c
pos = pos.replace("def SET(p):", "def SET(p): return True\ndef SET_(p):").replace("def DRA(p):", "def DRA(p): return False\ndef DRA_(p):").replace("def mismo(p, q): return q['g'].split('.')[0] == p['g'].split('.')[0] if SET(p) else", "def mismo(p, q): return q['g'] == p['g'] if SET(p) else").replace(".13 if SET(p) else .07", "DIST(p) if SET(p) else .07")
pos = pos.replace("p['g'].startswith('cab_') or", "p['g'].startswith(('ar', 'pi', 'se', 'gig', 'hi', 'mat', 'an')) or")
def DIST(p): return .9 if p['g'][:3] in ('est', 'gig', 'pu.', 'lu.') else .8 if p['g'][:2] in ('ar', 'pi', 'ro') else .2
n0 = "cn = np.array([x.vector for x in me.corner_normals]);"; assert n0 in pos
pos = pos.replace(n0, n0 + " esf = p.get('esf'); vi_ = [me.loops[i].vertex_index for i in range(len(me.loops))]; cn = (lambda d: d / np.linalg.norm(d, axis=1)[:, None])(np.array([L[v] for v in vi_]) - esf + 1e-6) if esf is not None else cn;")
exec(pos)
ESCP = 1200
import colorsys
_col = color
def color(p, L, W, n, ao, cv):
    r = p['r']; m = np.ones(3)
    if p['luz']: return m
    s = .42 + .58 * ao ** 1.1
    if r in ('hoja', 'hoja2'): s = (.55 + .45 * ao) * (.8 + .28 * smooth(-.6, .9, n[1])) * (.72 if r == 'hoja2' else 1) * (1 + .13 * ruido(W * .9)); m = m * np.array([1 + .06 * n[1], 1, 1 - .12 * n[1]])
    elif r == 'hiedra': s *= 1 + .2 * ruido(W * 3)
    elif r in ('pied', 'pied2', 'pied3', 'roca', 'luna'):
        s *= 1 + np.clip(cv * 1.4, -.3, .38) + .07 * ruido(W * .8); mu = smooth(.35, .9, n[1]) * smooth(-.15, .5, ruido(W * .45) + .3 * ruido(W * 1.3)) * (.75 if r != 'luna' else .25); m = m * (1 - mu * np.array([.38, .22, .58]))
        esc_ = smooth(.2, .8, ruido(np.array([W[0] * 2, W[1] * .25, W[2] * 2]))) * (1 - abs(n[1])); s *= 1 - .2 * esc_
    else: s *= 1 + np.clip(cv * 1.3, -.3, .4) + .08 * ruido(W * 1.6)
    return np.clip(m * s, 0, 1.95)
def nivel_(lig):
    if not lig: return PIEZAS
    out = []
    for p in PIEZAS:
        if p['g'][:2] not in ('ar', 'pi', 'se', 'ma'): continue
        n = len(p['me'].polygons)
        if p['r'] == 'hoja' and p['g'][0] != 'p': continue
        if p['r'] == 'hoja2': me = p['me'].copy(); c = np.array(p['esf']); [setattr(v, 'co', Vector(c + (np.array(v.co) - c) * 1.16)) for v in me.vertices]; out.append({**p, 'r': 'hoja', 'me': me}); continue
        if p['r'] == 'tronco' and max(v.co.y for v in p['me'].vertices) - min(v.co.y for v in p['me'].vertices) < 1 and p['g'][0] != 's': continue
        out.append({**p, 'me': reduce(p['me'], .55, 50) if n > 40 and p['r'] == 'tronco' else p['me']})
    return out
S = []
for lig, meta in ((0, META), (1, LIG)):
    ps = nivel_(lig); from collections import Counter; c = Counter()
    for p in ps: c[p['g']] += sum(len(q.vertices) - 2 for q in p['me'].polygons)
    cab, b_, nv, nt = binario(empaca(ps)); print('ligero' if lig else 'completo', nv, nt, dict(c), len(b_)); S.append('{ h: %s, d: %s }' % (json.dumps(cab, separators=(',', ':')), json.dumps(base64.b64encode(b_).decode())))
open('/home/claude/blackhaven/js/paisaje.js', 'w').write('// Escenario hecho en Blender: estatua, árboles, rocas y objetos\nexport const PAISAJE = [' + ',\n'.join(S) + '];\n')
