"""Tomas de las estructuras del portafolio, hechas desde los modelos de Revit con Blender (Cycles).
blender -b --factory-startup -P tomas_estructuras.py -- <gambita.json|loma.json|masaryk.json> <carpeta> <ancho> <muestras> TOMA [TOMA...]
El json lo saca extraer_revit.py (solo lee el modelo)."""
import bpy, json, math, sys, os
from mathutils import Vector
fuente, carpeta, ancho, muestras, *tomas = sys.argv[sys.argv.index('--') + 1:]
ancho, muestras = int(ancho), int(muestras)
obra = next(o for o in ('gambita', 'loma', 'masaryk') if o in os.path.basename(fuente))
D = json.load(open(fuente))
rgb = lambda h: tuple((lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)) + (1,)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = muestras; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'
S.cycles.max_bounces = 6; S.cycles.transparent_max_bounces = 40; S.cycles.sample_clamp_indirect = 6
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.render.image_settings.file_format = 'PNG'

# ---------- materiales
def principal(n, color, rug=.6, metal=0, **x):
    m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = rgb(color); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = metal
    for k, v in x.items(): p.inputs[k.replace('_', ' ')].default_value = v
    return m
def concreto(n, c1, c2, formaleta=True, rug=.72):
    """Concreto a la vista: nubes suaves, poros finos y las juntas de la formaleta."""
    m = principal(n, c1, rug); t = m.node_tree; N = t.nodes.new; L = t.links.new; p = t.nodes['Principled BSDF']
    g = N('ShaderNodeNewGeometry')
    a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = .9; a.inputs['Detail'].default_value = 9; a.inputs['Roughness'].default_value = .62
    b = N('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 26; b.inputs['Detail'].default_value = 6
    L(g.outputs['Position'], a.inputs['Vector']); L(g.outputs['Position'], b.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .33; r.color_ramp.elements[1].position = .7
    r.color_ramp.elements[0].color = rgb(c2); r.color_ramp.elements[1].color = rgb(c1); L(a.outputs['Fac'], r.inputs['Fac'])
    ao = N('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = .35
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .55
    L(r.outputs['Color'], mx.inputs[6]); L(ao.outputs['Color'], mx.inputs[7]); L(mx.outputs[2], p.inputs['Base Color'])
    bu = N('ShaderNodeBump'); bu.inputs['Strength'].default_value = .16; bu.inputs['Distance'].default_value = .012; L(b.outputs['Fac'], bu.inputs['Height'])
    bi = N('ShaderNodeBevel'); bi.samples = 4; bi.inputs['Radius'].default_value = .012; L(bi.outputs['Normal'], bu.inputs['Normal'])
    L(bu.outputs['Normal'], p.inputs['Normal'])
    return m
CON = concreto('concreto', '#b9b8b4', '#8f8f8d')
LOS = concreto('losa', '#c6c5c1', '#a2a19e')
MUR = concreto('muro', '#a3a29f', '#7c7b79')
LAM = principal('lamina', '#aeb6bd', .32, 1)
ACE = principal('acero', '#6d7d8c', .38, 1)
AZU = principal('acero-luz', '#1b6fb8', .3, .6, Emission_Color=rgb('#1f8fff'), Emission_Strength=.75)
def suelo():
    """Piso que se funde con el horizonte (sin linea) y, de noche, mojado."""
    m = principal('suelo', '#8d8f92', .8); t = m.node_tree; N = t.nodes.new; L = t.links.new; p = t.nodes['Principled BSDF']; o = t.nodes['Material Output']
    g = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'LENGTH'; L(g.outputs['Position'], d.inputs[0])
    r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = 16; r.inputs['From Max'].default_value = 75; L(d.outputs['Value'], r.inputs['Value'])
    tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader'); L(r.outputs['Result'], mx.inputs[0]); L(p.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .22; n.inputs['Detail'].default_value = 5; L(g.outputs['Position'], n.inputs['Vector'])
    q = N('ShaderNodeMapRange'); q.name = 'charco'; q.inputs['From Min'].default_value = .3; q.inputs['From Max'].default_value = .8; L(n.outputs['Fac'], q.inputs['Value']); L(q.outputs['Result'], p.inputs['Roughness'])
    return m
SUE = suelo()
def piso(color, r0, r1):
    t = SUE.node_tree; t.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgb(color); t.nodes['charco'].inputs['To Min'].default_value = r0; t.nodes['charco'].inputs['To Max'].default_value = r1
AGU = principal('agua', '#1c86a8', .03, 0, Emission_Color=rgb('#1fa4d0'), Emission_Strength=.22)
def vidrio():
    """Concreto de rayos X: solo se ven los cantos."""
    m = bpy.data.materials.new('rayosx'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new
    o = N('ShaderNodeOutputMaterial'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); w = N('ShaderNodeLayerWeight'); mx = N('ShaderNodeMixShader'); mr = N('ShaderNodeMapRange')
    em.inputs['Color'].default_value = rgb('#8fc4ee'); em.inputs['Strength'].default_value = .4; w.inputs['Blend'].default_value = .35
    mr.inputs['To Min'].default_value = .018; mr.inputs['To Max'].default_value = .2; L(w.outputs['Facing'], mr.inputs['Value'])
    L(mr.outputs['Result'], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    return m

# ---------- modelo
mallas = [m for m in D['mallas'] if min(v[2] for v in m['v']) > -6 and max(v[0] for v in m['v']) < 60 and 'DETALLE' not in m['t']]
if obra == 'masaryk': mallas = [m for m in mallas if max(v[2] for v in m['v']) < 9]   # fuera las piezas sueltas de los despieces
X = [v for m in mallas for v in m['v']]
cx, cy = [(min(v[i] for v in X) + max(v[i] for v in X)) / 2 for i in (0, 1)]
OBJ = []
for m in mallas:
    me = bpy.data.meshes.new(m['c']); me.from_pydata([(x - cx, y - cy, z) for x, y, z in m['v']], [], m['f']); me.validate()
    o = bpy.data.objects.new(m['c'], me); S.collection.objects.link(o)
    me.materials.append(LAM if m['t'].startswith('PLA ') else LOS if m['c'] == 'losa' else MUR if m['c'] == 'muro' else CON)
    o['c'] = m['c']; o['t'] = m['t']; OBJ.append(o)
BAR = []
por = {}
for b in D['barras']:
    if len(b['p']) > 1 and min(q[2] for q in b['p']) > -6 and max(q[0] for q in b['p']) < 60: por.setdefault(b['d'], []).append(b['p'])
for d, L_ in por.items():
    c = bpy.data.curves.new('acero', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = d / 2; c.bevel_resolution = 2; c.materials.append(ACE)
    for P in L_:
        s = c.splines.new('POLY'); s.points.add(len(P) - 1)
        for q, r in zip(s.points, P): q.co = (r[0] - cx, r[1] - cy, r[2], 1)
    o = bpy.data.objects.new('acero', c); S.collection.objects.link(o); o.hide_render = True; o['d'] = d; BAR.append(o)
PISO = []
def caja(n, x0, x1, y0, y1, z0, z1, mat):
    me = bpy.data.meshes.new(n); v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    o = bpy.data.objects.new(n, me); me.materials.append(mat); S.collection.objects.link(o); PISO.append(o); return o
G = 200
if obra != 'loma': caja('suelo', -G, G, -G, G, -.4, -.02, SUE)
else:
    y = 3.25 - cy
    caja('bajo', -G, G, -G, y, -3.5, -3.12, SUE); caja('alto', -G, G, y, G, -3.5, .1, SUE); caja('agua', -5.95 - cx, -1.15 - cx, -7.75 - cy, -2.25 - cy, -3.2, -3.06, AGU)

# ---------- luz
W = bpy.data.worlds.new('cielo'); S.world = W; W.use_nodes = True
fo = W.node_tree.nodes['Background']
def cielo(arriba, horizonte, fuerza, camara=None):
    t = W.node_tree
    for n in list(t.nodes):
        if n.type not in ('BACKGROUND', 'OUTPUT_WORLD') or n != fo and n.type == 'BACKGROUND': t.nodes.remove(n)
    N = t.nodes.new; L = t.links.new
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); r = N('ShaderNodeValToRGB'); L(tc.outputs['Generated'], sp.inputs[0]); L(sp.outputs['Z'], r.inputs[0])
    r.color_ramp.elements[0].color = rgb(horizonte); r.color_ramp.elements[0].position = 0; r.color_ramp.elements[1].color = rgb(arriba); r.color_ramp.elements[1].position = .55
    L(r.outputs[0], fo.inputs[0]); fo.inputs[1].default_value = fuerza
LUZ = []
def sol(az, alt, w, color, ang=1.2):
    d = bpy.data.lights.new('sol', 'SUN'); d.energy = w; d.color = rgb(color)[:3]; d.angle = math.radians(ang)
    o = bpy.data.objects.new('sol', d); S.collection.objects.link(o); LUZ.append(o)
    a, e = math.radians(az), math.radians(alt); v = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
def foco(p, w, color, r=.5):
    d = bpy.data.lights.new('foco', 'POINT'); d.energy = w; d.color = rgb(color)[:3]; d.shadow_soft_size = r
    o = bpy.data.objects.new('foco', d); o.location = p; o.visible_glossy = False; S.collection.objects.link(o); LUZ.append(o)
CAM = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(CAM); S.camera = CAM; CAM.data.sensor_width = 36; CAM.data.clip_end = 900
def camara(de, a, lente, prop=1.6, desplaza=0, foco_=None, f=4, recta=False):
    if recta:                       # verticales a plomo: la camara mira a nivel y el encuadre sube
        dist = math.hypot(a[0] - de[0], a[1] - de[1]); desplaza = (a[2] - de[2]) / dist * lente / 36; a = (a[0], a[1], de[2])
    CAM.location = de; CAM.rotation_euler = (Vector(a) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); CAM.data.lens = lente; CAM.data.shift_y = desplaza
    S.render.resolution_x = ancho; S.render.resolution_y = round(ancho / prop); CAM.data.sensor_fit = 'HORIZONTAL'
    CAM.data.dof.use_dof = bool(foco_)
    if foco_: CAM.data.dof.focus_distance = (Vector(foco_) - Vector(de)).length; CAM.data.dof.aperture_fstop = f
def dia(az=-62): cielo('#6fa3d6', '#e6edf3', .85); sol(az, 30, 4.6, '#ffe6c8'); piso('#c3c7cb', .7, .85); S.view_settings.exposure = .1
def noche():
    """La hora azul: cielo azul profundo y luz calida dentro de cada piso."""
    cielo('#12407f', '#8fbce6', .62); piso('#3b4654', .14, .34); S.view_settings.exposure = .7
def rayosx():
    cielo('#04101f', '#0b2440', .5)
    v = vidrio()
    for o in OBJ: o.data.materials[0] = v; o.visible_shadow = False
    for o in BAR: o.hide_render = False; o.data.materials[0] = AZU
    for o in PISO: o.hide_render = True

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tomas_' + obra + '.py'), encoding='utf-8-sig').read())
base = {o.name: o.data.materials[0] for o in OBJ + BAR}
for n in tomas:
    for l in LUZ: bpy.data.objects.remove(l, do_unlink=True)
    LUZ.clear()
    for o in OBJ: o.hide_render = False; o.visible_shadow = True; o.data.materials[0] = base[o.name]
    for o in BAR: o.hide_render = True; o.data.materials[0] = base[o.name]
    for o in PISO: o.hide_render = False
    S.view_settings.exposure = 0
    TOMAS[n]()
    S.render.filepath = os.path.join(carpeta, f'{obra}-{n}.png'); bpy.ops.render.render(write_still=True); print('LISTA', n, flush=True)


