import re
src=open('exporta.py').read().split("if __name__")[0]; exec(src.replace('T = {c:','T0 = {c:') if 0 else src)
from collections import defaultdict
d=defaultdict(lambda:[0,0])
for p in PIEZAS: k=(p['g'],BN[p['b']],p['r']); d[k][0]+=1; d[k][1]+=len(p['me'].polygons)
for k,v in sorted(d.items(),key=lambda x:-x[1][1])[:48]: print(k,v)
