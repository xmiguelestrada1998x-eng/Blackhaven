import bpy, pickle, sys; sys.argv=['x']
from kit import REST, BN
P=pickle.load(open('gareth.pkl','rb')); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.name='Gareth'
C=dict(c='#6b7284',c2='#9099ad',dk='#454a59',tr='#d9a648',em='#55dcff',g='#ffab45',tab='#8f2f35',tela='#9c2f38',capa='#9c2f38',forro='#5d1d2a',top='#3b3f4d',leg='#34323d',skin='#dba47f',sk='#dba47f',sk2='#b98a6b',hr='#6a4024',hr2='#4a2c19',ojo='#e9e2d6',iris='#3b5a3a',pup='#0d0b10',brillo='#ffffff',pest='#241812',boca='#48201d',glove='#3d2c24',boot='#5a3b28',suela='#2a1d17',cuero='#54382a',cuero2='#75503a',madera='#5d4130',met='#747a88',st='#6c7385',st2='#7f8799',bz='#c98a3e')
N=dict(cuerpo='Cuerpo',peto='Peto',emblema='Emblema',hombros='Hombreras',brazos='Brazales',piernas='Piernas',faldar='Faldar',tabardo='Tabardo',bufanda='Bufanda',capa='Capa',escudo='Escudo',cabeza='Cabeza',pelo='Pelo',**{f'ham{i}':f'Martillo nivel {i}' for i in range(6)})
lin=lambda v: v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
M={}
def mat(r):
    if r in M: return M[r]
    m=M[r]=bpy.data.materials.new(r); m.use_nodes=True; h=C[r]; c=[lin(int(h[i:i+2],16)/255) for i in (1,3,5)]+[1]; m.diffuse_color=c; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=.6
    if r in ('em','g'): b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=3
    return m
cols={}; cnt={}
for g,b,r,V,F in P:
    if b=='lid': continue
    if g not in cols: cols[g]=bpy.data.collections.new(N[g]); sc.collection.children.link(cols[g])
    o=REST[BN.index(b)]; cnt[(g,b)]=cnt.get((g,b),0)+1; me=bpy.data.meshes.new(f'{N[g]} {b} {cnt[(g,b)]}'); me.from_pydata([(v[0],-v[2],v[1]) for v in V],[],F); me.materials.append(mat(r))
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=.73); ob=bpy.data.objects.new(me.name,me); ob.location=(o[0],-o[2],o[1]); cols[g].objects.link(ob)
import math
ca=bpy.data.objects.new('Cámara',bpy.data.cameras.new('Cámara')); ca.location=(-2.3,-4.6,1.7); ca.rotation_euler=(1.46,0,-.43); ca.data.lens=52; sc.collection.objects.link(ca); sc.camera=ca
su=bpy.data.objects.new('Sol',bpy.data.lights.new('Sol','SUN')); su.data.energy=3.5; su.rotation_euler=(.8,-.4,-.5); sc.collection.objects.link(su)
w=bpy.data.worlds.new('Mundo'); sc.world=w; w.use_nodes=True; next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.35,.38,.45,1)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blender/Gareth y su martillo.blend',compress=True)
sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.render.resolution_x=640; sc.render.resolution_y=760; sc.render.filepath='/home/claude/blender/r.png'; bpy.ops.render.render(write_still=True)
