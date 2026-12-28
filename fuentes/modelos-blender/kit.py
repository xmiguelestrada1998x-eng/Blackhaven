# Herramientas de modelado. Todo se escribe en el espacio del juego (y arriba, z al frente, metros, relativo al hueso)
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
pi = math.pi; TAU = 2 * pi
BN = ['root','hips','chest','head','armR','foreR','handR','armL','foreL','handL','thR','shR','thL','shL','c1','c2','c3','tail','lid','mou','jaw','brR','brL']
def rest():
    h, sw, ua, fa, th = .95, .27, .3, .28, .44; s = h + .58
    R = [[0,0,0],[0,h,0],[0,h+.2,0],[0,h+.7,0],[-sw,s,0],[-sw,s-ua,0],[-sw,s-ua-fa,0],[sw,s,0],[sw,s-ua,0],[sw,s-ua-fa,0],[-.13,h-.03,0],[-.13,h-.03-th,0],[.13,h-.03,0],[.13,h-.03-th,0],[0,h+.6,-.2],[0,h+.2,-.2],[0,h-.2,-.2],[0,h+.02,-.12]]
    H = R[3]; f = lambda x,y,z: [H[0]+x,H[1]+y,H[2]+z]
    return R + [f(0,.259,.15), f(0,.085,.148), f(0,.07,.08), f(-.07,.272,.163), f(.07,.272,.163)]
REST = [np.array(r, float) for r in rest()]
PIEZAS = []
class G: nombre = ''
def grupo(n): G.nombre = n
def sg(a): return -1. if a < 0 else 1.
def smooth(a, b, x): t = min(1, max(0, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def gauss(x, s): return math.exp(-(x / s) ** 2)
def rot(V, rx=0, ry=0, rz=0): M = np.array(Euler((rx, ry, rz), 'XYZ').to_matrix()); return np.asarray(V, float) @ M.T
def mov(V, x=0, y=0, z=0): return np.asarray(V, float) + np.array([x, y, z], float)
def esp(V): V = np.array(V, float); V[:, 0] *= -1; return V

def caja(w, h, d):
    V = [[x * w / 2, y * h / 2, z * d / 2] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    return V, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]
def anillo(w, d, e, n, a0=0): return [(w / 2 * sg(math.cos(a)) * abs(math.cos(a)) ** e, d / 2 * sg(math.sin(a)) * abs(math.sin(a)) ** e) for a in [a0 + i / n * TAU for i in range(n)]]
def loft(sec, n=16, tapa=(1, 1), fn=None):
    # sec: (y, ancho, fondo, e, cx, cz)
    V, F = [], []
    for k, s in enumerate(sec):
        y, w, d, e, cx, cz = (list(s) + [1, 0, 0])[:6] if len(s) < 6 else s
        for x, z in anillo(w, d, e, n):
            p = [x + cx, y, z + cz]; V.append(fn(p, k) if fn else p)
    for k in range(len(sec) - 1):
        for i in range(n): a, b = k * n + i, k * n + (i + 1) % n; F.append([a, a + n, b + n, b])
    if tapa[0]: F.append(list(range(n)))
    if tapa[1]: F.append([len(V) - n + i for i in range(n)][::-1])
    return V, F
def torno(perf, n=16, eje='y', e=1):
    # perf: (posición a lo largo del eje, radio)
    V, F = loft([(p, r * 2, r * 2, e, 0, 0) for p, r in perf], n); V = np.array(V, float)
    if eje == 'z': V = V[:, [0, 2, 1]]
    if eje == 'x': V = V[:, [1, 0, 2]]
    return V, F
def cascara(fn, nu, nv, g, cerrada=False):
    # superficie fn(u,v) con espesor g hacia afuera de su normal
    P = np.array([[fn(i / (nu - 1) if not cerrada else i / nu, j / (nv - 1)) for i in range(nu)] for j in range(nv)], float); N = np.zeros_like(P)
    for j in range(nv):
        for i in range(nu):
            i0, i1 = ((i - 1) % nu, (i + 1) % nu) if cerrada else (max(i - 1, 0), min(i + 1, nu - 1)); j0, j1 = max(j - 1, 0), min(j + 1, nv - 1); n = np.cross(P[j, i1] - P[j, i0], P[j1, i] - P[j0, i]); N[j, i] = n / (np.linalg.norm(n) or 1)
    A = P.reshape(-1, 3); B = (P + N * g).reshape(-1, 3); m = nu * nv; F = []; q = nu if cerrada else nu - 1
    for j in range(nv - 1):
        for i in range(q): a, b = j * nu + i, j * nu + (i + 1) % nu; F += [[a, b, b + nu, a + nu], [m + a, m + a + nu, m + b + nu, m + b]]
    for i in range(q):
        b = (i + 1) % nu; F += [[i, m + i, m + b, b], [m - nu + i, m - nu + b, 2 * m - nu + b, 2 * m - nu + i]]
    if not cerrada:
        for j in range(nv - 1): a = j * nu; b = a + nu - 1; F += [[a, a + nu, m + a + nu, m + a], [b, m + b, m + b + nu, b + nu]]
    return np.vstack([A, B]), F
def tubo(P, r, n=8, cerrado=False, ap=(1, 1), punta=True, arriba=(0, 1, 0)):
    n = {5: 4, 6: 4, 7: 5, 8: 6, 9: 7}.get(n, n); P = np.array(P, float); m = len(P); r = [r] * m if np.isscalar(r) else r; V, F = [], []; up = np.array(arriba, float); ant = None
    for i in range(m):
        t = (P[(i + 1) % m] - P[i - 1]) if cerrado else P[min(i + 1, m - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t) or 1
        s = np.cross(up, t) if ant is None else ant - t * np.dot(ant, t)
        if np.linalg.norm(s) < 1e-5: s = np.cross([1, 0, .1], t)
        s /= np.linalg.norm(s); ant = s; u = np.cross(t, s)
        for k in range(n): a = k / n * TAU; V.append(P[i] + s * math.cos(a) * r[i] * ap[0] + u * math.sin(a) * r[i] * ap[1])
    for i in range(m if cerrado else m - 1):
        for k in range(n): a, b = i * n + k, i * n + (k + 1) % n; c, d = ((i + 1) % m) * n + k, ((i + 1) % m) * n + (k + 1) % n; F.append([a, b, d, c])
    if not cerrado: F += [list(range(n))[::-1], [(m - 1) * n + k for k in range(n)]]
    return V, F
def prisma(pol, g, plano='xy'):
    # contorno 2D con espesor g centrado
    n = len(pol); V = [[x, y, -g / 2] for x, y in pol] + [[x, y, g / 2] for x, y in pol]; F = [list(range(n))[::-1], [n + i for i in range(n)]] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]; V = np.array(V, float)
    if plano == 'zy': V = V[:, [2, 1, 0]]
    if plano == 'xz': V = V[:, [0, 2, 1]]
    return V, F
def bezier(p, n): p = [np.array(q, float) for q in p]; return [((1-t)**3)*p[0] + 3*((1-t)**2)*t*p[1] + 3*(1-t)*t*t*p[2] + (t**3)*p[3] for t in [i / (n - 1) for i in range(n)]]
def esfera(w, h, d, n=14, m=9): return loft([(-h / 2 * math.cos(j / m * pi), w * max(.02, math.sin(j / m * pi)), d * max(.02, math.sin(j / m * pi)), 1, 0, 0) for j in range(m + 1)], n)

def pon(hueso, rol, VF, bisel=0, seg=2, ang=38, luz=0, tex=0, sub=0, lim=30, peso=None):
    V, F = VF; me = bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float, v)) for v in V], [], [list(map(int, f)) for f in F]); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bisel:
        ed = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(lim)]
        bmesh.ops.bevel(bm, geom=ed, offset=bisel, segments=1, profile=.6, affect='EDGES', clamp_overlap=True)
    if sub: bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=sub, use_grid_fill=True, smooth=1)
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(ang)); PIEZAS.append(dict(g=G.nombre, b=BN.index(hueso), r=rol, me=me, luz=luz, tex=tex, peso=peso)); return me
def lig(*a, **k):
    # versión ligera hecha a mano para la última pieza
    pon(*a, **k); q = PIEZAS.pop(); PIEZAS[-1]['lo'] = q['me']
def par(f):
    for k, q in (('R', -1), ('L', 1)): f(k, q)
