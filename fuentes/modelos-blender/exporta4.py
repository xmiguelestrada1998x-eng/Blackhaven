# Segunda tanda de modelos (jefes y gente): mismo proceso, archivo aparte
import os, sys, time
t0 = time.time(); src = open('/home/claude/blender/exporta2.py').read()
i0 = src.index('exec(open'); i1 = src.index('META = {'); i2 = src.index("limpia()\nfor p in PIEZAS:"); i3 = src.index("if __name__ == '__main__':")
exec(src[:i0]); exec('import sys, base64, zlib, json')
for f in 'gareth caras_lib armaduras arcanos hilda lobos corte reina'.split(): exec(open(f'/home/claude/blender/{f}.py').read())
PIEZAS.clear(); TANDAS = os.environ.get('T', 'jefes gente monstruos magias viejos').split()
for f in TANDAS:
    if os.path.exists(f'/home/claude/blender/{f}.py'): exec(open(f'/home/claude/blender/{f}.py').read())
if os.environ.get('G'): PIEZAS[:] = [p for p in PIEZAS if p['g'].split('.')[0] in os.environ['G'].split(',')]
PRE = {p['g'].split('.')[0] for p in PIEZAS}; print('armado', round(time.time() - t0), 's', len(PIEZAS), sorted(PRE))
exec(src[i1:i2]); ARC = tuple(x + '.' for x in PRE); BASE_ = {}
ARC = tuple(sorted({a[:3] for a in ARC}))
def RS(p): return RESTS.get(p['g'].split('.')[0], REST)[p['b']]
def DRA(p): return False
TOPE = {}  # peso máximo de la versión ligera por grupo
exec(src[i2:i3]); S = []
from collections import Counter
for lig_, meta in ((0, META), (1, LIG)):
    ps = nivel(meta, lig_); c = Counter(); [c.update({p['g'].split('.')[0]: len(p['me'].polygons)}) for p in ps]; cab, b, nv, nt = binario(empaca(ps)); print('ligero' if lig_ else 'completo', nv, nt, dict(c), len(b), round(time.time() - t0), 's'); S.append('{ h: %s, d: %s }' % (json.dumps(cab, separators=(',', ':')), json.dumps(base64.b64encode(b).decode())))
open(os.environ.get('SAL', '/home/claude/blackhaven/js/modelos2.js'), 'w').write('// Segunda tanda de modelos hechos en Blender\nexport const PIEZAS2 = [' + ',\n'.join(S) + '];\n')
