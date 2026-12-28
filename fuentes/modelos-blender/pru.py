import os
exec(open('gareth.py').read()); exec(open('caras_lib.py').read()); exec(open('armaduras.py').read()); PIEZAS.clear(); exec(open('arcanos.py').read()); PIEZAS.clear(); exec(open('hilda.py').read()); exec(open('lobos.py').read())
from collections import Counter; c=Counter()
for p in PIEZAS: c[p['g']]+=len(p['me'].polygons)
print(dict(c))
