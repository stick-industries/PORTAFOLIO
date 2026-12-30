"""Tomas del vestier (propuesta 7) desde su modelo de SketchUp, con Blender (Cycles).
blender -b --factory-startup -P tomas_vestier.py -- <p7.glb> <carpeta> <ancho> <muestras> TOMA [TOMA...]
El glb se exporta de una COPIA del .skp en la que solo queda la propuesta 7. Las camaras van en las coordenadas del modelo (m).
La geometria del mueble no se toca: solo se agregan techo, luz, piso de madera y ropa en los tubos."""
import bpy, math, os, random, sys
from mathutils import Vector
fuente, carpeta, ancho, muestras, *tomas = sys.argv[sys.argv.index('--') + 1:]
ancho, muestras = int(ancho), int(muestras)
rgb = lambda h: tuple((lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)) + (1,)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=fuente)
S = bpy.context.scene
S.render.engine = 'CYCLES'
pr = bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type = 'OPTIX'; pr.get_devices()
for d in pr.devices: d.use = d.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = muestras; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'
S.cycles.max_bounces = 10; S.cycles.diffuse_bounces = 6; S.cycles.transparent_max_bounces = 24; S.cycles.sample_clamp_indirect = 4
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.render.image_settings.file_format = 'PNG'
S.render.resolution_x = ancho; S.render.resolution_y = round(ancho / 1.6)

# ---------- materiales
def nuevo(n, color, rug=.6, metal=0, **x):
    m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = rgb(color); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = metal
    for k, v in x.items(): p.inputs[k.replace('_', ' ')].default_value = v
    return m
def ajusta(n, **x):
    m = bpy.data.materials.get(n)
    if not m: print('SIN MATERIAL', n); return
    p = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED')
    for k, v in x.items():
        i = p.inputs[k.replace('_', ' ')]
        for l in list(i.links): m.node_tree.links.remove(l)
        i.default_value = v
    m.surface_render_method = 'DITHERED'
def madera(n, brillo, rug):
    """La textura del modelo, algo mas clara y con un poco de relieve de veta."""
    m = bpy.data.materials.get(n); t = m.node_tree; p = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); i = next(q for q in t.nodes if q.type == 'TEX_IMAGE')
    h = t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = brillo; h.inputs['Saturation'].default_value = 1.08
    t.links.new(i.outputs['Color'], h.inputs['Color']); t.links.new(h.outputs['Color'], p.inputs['Base Color'])
    b = t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .12; b.inputs['Distance'].default_value = .002
    t.links.new(i.outputs['Color'], b.inputs['Height']); t.links.new(b.outputs['Normal'], p.inputs['Normal'])
    for l in list(p.inputs['Roughness'].links): t.links.remove(l)
    p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = 0
madera('Material1', 1.5, .42); madera('TEXT_NEW_MAD_2', 1.25, .5)
for v in ('Glass_Basic_01', 'Glass_Safety_01', 'Translucent_Glass_Light'):
    ajusta(v, Base_Color=(1, 1, 1, 1), Roughness=.02, Metallic=0, Alpha=.12)
ajusta('LED CALIDO', Emission_Color=rgb('#ffc98a'), Emission_Strength=9)
ajusta('[Aluminum]', Base_Color=rgb('#b9bbbd'), Metallic=1, Roughness=.28)
ajusta('TERCIOPELO GRIS', Base_Color=rgb('#4a4a52'), Roughness=.95, Sheen_Weight=.6)
ajusta('TELA BEIGE', Roughness=.95, Sheen_Weight=.3)
MURO = nuevo('muro', '#e9e4dc', .9)
def piso():
    """Tablones de roble claro."""
    m = nuevo('piso', '#b59673', .38); t = m.node_tree; N = t.nodes.new; L = t.links.new; p = t.nodes['Principled BSDF']
    g = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.pi / 2); L(g.outputs['Position'], mp.inputs['Vector'])
    b = N('ShaderNodeTexBrick'); b.offset = .37; b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = 1.4; b.inputs['Row Height'].default_value = .18; b.inputs['Mortar Size'].default_value = .0015
    b.inputs['Color1'].default_value = rgb('#b99a76'); b.inputs['Color2'].default_value = rgb('#a5855f'); b.inputs['Mortar'].default_value = rgb('#5d4833'); L(mp.outputs['Vector'], b.inputs['Vector'])
    st = N('ShaderNodeMapping'); st.inputs['Scale'].default_value = (14, 1.1, 1); L(g.outputs['Position'], st.inputs['Vector'])
    v = N('ShaderNodeTexNoise'); v.inputs['Scale'].default_value = 5; v.inputs['Detail'].default_value = 9; L(st.outputs['Vector'], v.inputs['Vector'])
    r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .74; r.inputs['To Max'].default_value = 1.14; L(v.outputs['Fac'], r.inputs['Value'])
    x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L(b.outputs['Color'], x.inputs[6]); L(r.outputs['Result'], x.inputs[7]); L(x.outputs[2], p.inputs['Base Color'])
    return m
PISO = piso()
# Las piezas en espejo salen de SketchUp con las normales al reves y se pintan negras.
for o in S.objects:
    if o.type == 'MESH' and o.matrix_world.to_3x3().determinant() < 0 and 'custom_normal' in o.data.attributes: o.data.attributes.remove(o.data.attributes['custom_normal'])
for o in [o for o in S.objects if o.type == 'MESH']:
    q = [o.matrix_world @ Vector(c) for c in o.bound_box]; alto = max(c.z for c in q)
    for s in o.material_slots:
        if s.material is None or s.material.name.startswith('Default'): s.material = PISO if alto < .2 else MURO
    if not o.material_slots: o.data.materials.append(PISO if alto < .2 else MURO)

# ---------- cierre del cuarto
def caja(n, x0, x1, y0, y1, z0, z1, mat, bisel=0):
    me = bpy.data.meshes.new(n); v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    o = bpy.data.objects.new(n, me); me.materials.append(mat); S.collection.objects.link(o)
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 3
    return o
caja('techo', 62.8, 67.7, 6.0, 13.2, 2.585, 2.70, nuevo('techo', '#f3f0ea', .95))

# ---------- ropa en los tubos (se busca cada tubo en el modelo, asi no se inventa su sitio)
random.seed(7)
TELAS = [nuevo('tela' + str(i), c, .92, Sheen_Weight=.25) for i, c in enumerate(('#e8e1d5', '#c9b79f', '#8d7a66', '#3c3f45', '#d9cfc4', '#a8a39b', '#6d5f56', '#f2eee7', '#53606b'))]
GANCHO = nuevo('gancho', '#8f8f8f', .3, 1)
def prenda(x, y, z, largo, medio, sentido):
    """Una prenda colgada de canto: silueta con hombros y ruedo ondulado; `sentido` es el eje del tubo."""
    A, H = 9, 14; w0 = medio * random.uniform(.86, 1); g = random.uniform(.012, .02); V, F = [], []; f0 = random.random() * 6
    for lado in (-1, 1):
        for i in range(H + 1):
            t = i / H; w = w0 * (.28 + .72 * min(1, (t / .09) ** .6)) * (1 + .06 * t)
            for j in range(A + 1):
                s = j / A * 2 - 1; onda = math.sin(s * 9 + f0) * .012 * t
                d = lado * g * (1 - s * s * .55) * (.7 + .8 * t) + onda; u = s * w; V.append((d, u, -t * largo) if sentido == 'x' else (u, d, -t * largo))
    n = (H + 1) * (A + 1)
    for k in (0, n):
        for i in range(H):
            for j in range(A): a = k + i * (A + 1) + j; F.append((a, a + 1, a + A + 2, a + A + 1))
    for i in range(H):
        for j in (0, A): a = i * (A + 1) + j; F.append((a, a + A + 1, n + a + A + 1, n + a))
    me = bpy.data.meshes.new('prenda'); me.from_pydata(V, [], F); me.materials.append(random.choice(TELAS)); me.shade_smooth()
    o = bpy.data.objects.new('prenda', me); o.location = (x, y, z - .07); o.rotation_euler.z = random.uniform(-.07, .07); S.collection.objects.link(o)
    c = bpy.data.curves.new('gancho', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .002; c.materials.append(GANCHO); s = c.splines.new('POLY'); s.points.add(1)
    s.points[0].co = (x, y, z + .012, 1); s.points[1].co = (x, y, z - .075, 1); S.collection.objects.link(bpy.data.objects.new('gancho', c))
TUBOS = []
for o in [o for o in S.objects if o.type == 'MESH' and any(s.material and s.material.name == '[Aluminum]' for s in o.material_slots)]:
    q = [o.matrix_world @ Vector(c) for c in o.bound_box]; a = [min(c[i] for c in q) for i in range(3)]; b = [max(c[i] for c in q) for i in range(3)]; t = [b[i] - a[i] for i in range(3)]
    if max(t[0], t[1]) > .4 and t[2] < .06: TUBOS.append((a, b, 'x' if t[0] > t[1] else 'y'))
print('TUBOS', [[round(v, 2) for v in a + b] for a, b, _ in TUBOS])
dg = bpy.context.evaluated_depsgraph_get()
for a, b, e in TUBOS:
    i = 'xy'.index(e); z = (a[2] + b[2]) / 2; p = a[i] + .07
    c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z - .1]
    dio, d = S.ray_cast(dg, Vector(c), Vector((0, 0, -1)))[:2]; libre = (c[2] - d.z) if dio else 1
    while p < b[i] - .06:
        if random.random() < .86:
            q = [c[0], c[1]]; q[i] = p; prenda(q[0], q[1], z, min(libre - .12, random.uniform(.72, .9) if libre < 1.15 else random.uniform(1.0, 1.35)), .215, e)
        p += random.uniform(.05, .085)

# ---------- luz
W = bpy.data.worlds.new('cielo'); S.world = W; W.use_nodes = True
def cielo():
    """Lo que se ve por la ventana: cielo claro, horizonte y una loma lejana, sin detalle."""
    t = W.node_tree; N = t.nodes.new; L = t.links.new; bg = t.nodes['Background']; bg.inputs[1].default_value = 1.9
    g = N('ShaderNodeTexCoord'); x = N('ShaderNodeSeparateXYZ'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 3
    m = N('ShaderNodeMath'); m.operation = 'MULTIPLY_ADD'; m.inputs[1].default_value = .16; m.inputs[2].default_value = -.08; s = N('ShaderNodeMath'); s.operation = 'SUBTRACT'
    r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -.5; r.inputs['From Max'].default_value = .5; c = N('ShaderNodeValToRGB')
    L(g.outputs['Generated'], x.inputs[0]); L(g.outputs['Generated'], n.inputs['Vector']); L(n.outputs['Fac'], m.inputs[0]); L(x.outputs['Z'], s.inputs[0]); L(m.outputs[0], s.inputs[1]); L(s.outputs[0], r.inputs['Value']); L(r.outputs['Result'], c.inputs['Fac'])
    e = c.color_ramp.elements; e[0].position = 0; e[0].color = rgb('#7d8a74'); e[1].position = 1; e[1].color = rgb('#b9d2ea')
    for p, k in ((.42, '#8e9a86'), (.49, '#a9b3a8'), (.515, '#eef2f4')): q = e.new(p); q.color = rgb(k)
    L(c.outputs['Color'], bg.inputs['Color'])
cielo()
def area(p, a, w, tx, ty, color):
    d = bpy.data.lights.new('area', 'AREA'); d.shape = 'RECTANGLE'; d.size = tx; d.size_y = ty; d.energy = w; d.color = rgb(color)[:3]
    o = bpy.data.objects.new('area', d); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; o.visible_glossy = False; S.collection.objects.link(o)
def ojo(x, y, w=9):
    """Bala empotrada en el techo."""
    d = bpy.data.lights.new('bala', 'SPOT'); d.energy = w * 4; d.color = rgb('#ffd9ae')[:3]; d.spot_size = math.radians(95); d.spot_blend = .7; d.shadow_soft_size = .04
    o = bpy.data.objects.new('bala', d); o.location = (x, y, 2.575); S.collection.objects.link(o)
    me = bpy.data.meshes.new('disco'); n = 24; me.from_pydata([(x + .04 * math.cos(k * math.tau / n), y + .04 * math.sin(k * math.tau / n), 2.583) for k in range(n)], [], [tuple(range(n))])
    me.materials.append(DISCO); S.collection.objects.link(bpy.data.objects.new('disco', me))
DISCO = nuevo('disco', '#ffffff', Emission_Color=rgb('#ffe3c2'), Emission_Strength=12)
for x in (64.3, 65.4, 66.5):
    for y in (7.15, 8.65): ojo(x, y)
for x in (64.0, 65.9):
    for y in (10.5, 12.2): ojo(x, y, 6)
area((65.2, 7.9, 2.55), (65.2, 7.9, 0), 34, 2.6, 1.4, '#fff0dd'); area((65.2, 11.3, 2.55), (65.2, 11.3, 0), 30, 2.6, 1.8, '#fff3e4')

CAM = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(CAM); S.camera = CAM; CAM.data.sensor_width = 36; CAM.data.clip_start = .03
def camara(de, a, lente, luz=0):
    """A nivel: las verticales del mueble quedan a plomo y el encuadre se corrige con el desplazamiento."""
    dist = math.hypot(a[0] - de[0], a[1] - de[1]); CAM.location = de; CAM.rotation_euler = (Vector((a[0], a[1], de[2])) - Vector(de)).to_track_quat('-Z', 'Y').to_euler()
    CAM.data.lens = lente; CAM.data.shift_y = (a[2] - de[2]) / dist * lente / 36; S.view_settings.exposure = luz
TOMAS = dict(
    vestier=lambda: camara((66.75, 8.65, 1.5), (62.9, 6.85, 1.12), 19),
    isla=lambda: camara((66.3, 8.75, 1.75), (64.6, 7.5, .95), 24),
    zapateros=lambda: camara((65.9, 7.0, 1.5), (63.3, 8.6, 1.2), 22),
    alcoba=lambda: camara((66.35, 10.35, 1.4), (63.9, 12.9, 1.0), 21))
for n in tomas:
    TOMAS[n](); S.render.filepath = os.path.join(carpeta, f'vestier-{n}.png'); bpy.ops.render.render(write_still=True); print('LISTA', n, flush=True)
