# setkit.py: shared mesh, material and export helpers for the Henry Molaison set.
# Everything is authored in THREE.JS axes (x, y up, z), 1 unit = 1 D, UV 1 = 1 D. to_blender() converts once.
import bpy, json, math, os, random
from pathlib import Path
from mathutils import Vector

TAU = math.tau

# material name -> (display rgb, emission strength). Only the NAME travels in the glb; the renderer gives it a look.
MATERIALS = {
    # floors, walls, ceilings
    'floor_wood':      ((.52, .38, .24), 0), 'floor_rug': ((.46, .32, .22), 0),
    'floor_tile_or':   ((.68, .72, .74), 0), 'floor_tile_ward': ((.56, .62, .55), 0),
    'floor_concrete':  ((.55, .54, .5), 0), 'wall_bedroom': ((.82, .74, .6), 0),
    'wall_home2':      ((.74, .66, .52), 0), 'wall_tile_or': ((.66, .7, .72), 0),
    'or_panel_upper':  ((.72, .76, .78), 0), 'wall_ward': ((.74, .78, .72), 0),
    'wainscot_ward':   ((.5, .62, .54), 0), 'wainscot_or': ((.6, .66, .68), 0),
    'ceiling_plaster': ((.84, .8, .72), 0), 'ceiling_tile': ((.8, .8, .77), 0),
    'ceiling_grid':    ((.62, .62, .58), 0), 'trim_wood': ((.42, .3, .19), 0),
    'window_frame':    ((.88, .84, .74), 0), 'ceiling_stain': ((.58, .5, .38), 0),
    'peel':            ((.86, .8, .68), 0),
    'grout':           ((.44, .46, .43), 0), 'wall_shelf': ((.5, .36, .24), 0),
    'corridor_wall':   ((.66, .7, .66), 0), 'corridor_floor': ((.5, .53, .48), 0),
    # window / glass
    'window_glass':    ((.7, .82, .8), 0), 'glass_door': ((.68, .8, .78), 0),
    'car_glass':       ((.5, .62, .66), 0), 'glass_water': ((.8, .9, .9), 0),
    # soft things
    'curtain':         ((.78, .68, .52), 0), 'bedding': ((.86, .82, .72), 0),
    'pillow':          ((.9, .88, .82), 0), 'blanket': ((.55, .62, .6), 0),
    'curtain_ward':    ((.52, .64, .6), 0), 'mattress': ((.8, .78, .7), 0),
    'sheet':           ((.88, .88, .84), 0), 'towel': ((.84, .82, .76), 0),
    # furniture / metals
    'wood_furniture':  ((.46, .32, .2), 0), 'wood_dark': ((.3, .21, .14), 0),
    'metal_dark':      ((.28, .29, .3), 0), 'metal_steel': ((.55, .58, .6), 0),
    'surgical_steel':  ((.68, .71, .72), 0), 'surgical_white': ((.86, .88, .86), 0),
    'instrument_steel': ((.74, .76, .76), 0), 'bed_frame': ((.62, .64, .62), 0),
    'iv_pole':         ((.66, .68, .66), 0), 'anaesthesia_body': ((.72, .74, .74), 0),
    'monitor_case':    ((.32, .34, .33), 0), 'car_paint': ((.3, .36, .38), 0),
    'street_lamp':     ((.3, .32, .3), 0),
    # practicals / screens
    'lamp_warm':       ((1, .84, .56), 3.4), 'lamp_fitting': ((.78, .75, .66), 0),
    'lamp_surgical':   ((.92, .96, 1), 5.0), 'monitor_screen': ((.4, .95, .62), 2.4),
    'window_glow':     ((1, .94, .72), 2.2), 'exit_sign': ((.32, 1, .5), 3.2),
    'distant_window':  ((1, .82, .5), 1.8), 'street_lamp_glow': ((1, .82, .5), 4),
    'desk_lamp_bulb':  ((1, .82, .48), 3.2), 'iv_bag': ((.88, .9, .82), 0),
    # signs / art (each gets a canvas picture in set.js)
    'sign_or':         ((.82, .86, .84), .6), 'sign_exit': ((.2, .7, .34), 2.2),
    'sign_ward':       ((.86, .88, .82), .5), 'sign_street': ((.9, .78, .5), .9),
    'sign_head':       ((.9, .9, .86), .8), 'picture_a': ((.6, .5, .4), 0),
    'picture_b':       ((.5, .55, .5), 0), 'picture_c': ((.55, .45, .4), 0),
    'clock_face':      ((.92, .9, .82), .35), 'clock_rim': ((.24, .24, .22), 0),
    # outside
    'street_asphalt':  ((.32, .32, .31), 0), 'street_sidewalk': ((.6, .58, .52), 0),
    'brick_facade':    ((.55, .34, .27), 0), 'roof_tar': ((.28, .28, .3), 0),
    'tree_bark':       ((.32, .25, .19), 0), 'tree_leaf': ((.26, .4, .22), 0),
    'plant_leaf':      ((.3, .48, .26), 0), 'pot_ceramic': ((.62, .38, .26), 0),
    'paper':           ((.88, .86, .8), 0),
    'xray_film':       ((.7, .8, .78), .9), 'night_glass': ((.16, .24, .34), .35),
    'office_wall':     ((.62, .58, .48), 0), 'office_desk': ((.4, .3, .2), 0),
    'wheel_rubber':    ((.14, .14, .14), 0),
    # kit materials
    'kit_wood':        ((.46, .32, .18), 0), 'kit_metal': ((.58, .6, .6), 0),
    'kit_glass':       ((.72, .84, .82), 0), 'kit_ceramic': ((.86, .86, .8), 0),
    'kit_paper':       ((.9, .88, .82), 0), 'kit_fabric': ((.7, .68, .58), 0),
    'kit_rubber':      ((.24, .25, .24), 0), 'kit_red': ((.72, .22, .2), 0),
    'kit_green':       ((.28, .5, .36), 0), 'kit_glow': ((1, .78, .42), 2.0),
    'kit_brass':       ((.72, .56, .26), 0), 'kit_white': ((.9, .9, .86), 0),
    'kit_dark':        ((.18, .18, .18), 0), 'kit_steel': ((.66, .68, .7), 0),
    'kit_red_glow':    ((1, .3, .26), 1.8),
    # hero cutaway
    'head_glass':      ((.72, .84, .82), 0), 'brain_tissue': ((.78, .6, .62), 0.12),
    'hippocampus_glow': ((.35, 1, .72), 2.8), 'stand_metal': ((.5, .52, .52), 0),
}

def material(name):
    rgb, emit = MATERIALS.get(name, ((.6, .6, .6), 0))
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    if m.node_tree is None or not any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes):
        m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = .82
    b.inputs['Metallic'].default_value = .25 if 'steel' in name or 'metal' in name or 'stand' in name else 0
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1)
        b.inputs['Emission Strength'].default_value = emit
    return m

def to_blender(p): return (p[0], -p[2], p[1])

def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def norm(a):
    l = math.sqrt(dot(a, a)) or 1
    return (a[0] / l, a[1] / l, a[2] / l)

def lines(a, b, step):
    n = max(1, round((b - a) / step))
    return [a + (b - a) * i / n for i in range(n + 1)]

class MB:
    """Collects polygons for one material. UVs are world units by default (1 UV = 1 D)."""
    def __init__(self):
        self.v, self.f, self.uv, self.smooth = [], [], [], []

    def poly(self, pts, ref=None, uv=None, smooth=False):
        pts = list(pts)
        n = (0, 0, 0)
        for i in range(1, len(pts) - 1):
            c = cross(sub(pts[i], pts[0]), sub(pts[i + 1], pts[0]))
            n = (n[0] + c[0], n[1] + c[1], n[2] + c[2])
        if ref is not None and dot(n, ref) < 0:
            pts = pts[::-1]
            if uv: uv = uv[::-1]
        if uv is None:
            ax, ay, az = abs(n[0]), abs(n[1]), abs(n[2])
            if ay >= ax and ay >= az: uv = [(p[0], p[2]) for p in pts]
            elif ax >= az: uv = [(p[2], p[1]) for p in pts]
            else: uv = [(p[0], p[1]) for p in pts]
        base = len(self.v)
        self.v.extend(pts)
        self.f.append(list(range(base, base + len(pts))))
        self.uv.extend(uv)
        self.smooth.append(smooth)

    def grid(self, fn, us, vs, ref, uvfn=None):
        for i in range(len(us) - 1):
            for j in range(len(vs) - 1):
                q = [(us[i], vs[j]), (us[i + 1], vs[j]), (us[i + 1], vs[j + 1]), (us[i], vs[j + 1])]
                self.poly([fn(u, v) for u, v in q], ref=ref, uv=[uvfn(u, v) for u, v in q] if uvfn else None)

    def tris(self): return sum(len(f) - 2 for f in self.f)

    def to_mesh(self, name):
        me = bpy.data.meshes.new(name)
        me.from_pydata([to_blender(p) for p in self.v], [], self.f)
        me.update()
        layer = me.uv_layers.new(name='UVMap')
        flat = []
        for u, v in self.uv: flat += (u, 1 - v)
        layer.uv.foreach_set('vector', flat)
        me.polygons.foreach_set('use_smooth', self.smooth)
        me.update()
        return me

def add_object(name, mb, mat_name, coll):
    me = mb.to_mesh(name)
    me.materials.append(material(mat_name))
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob

def bbox(m, x0, x1, y0, y1, z0, z1, b=.02, skip=()):
    """A box with bevelled edges so its corners catch the light. skip: (axis, sign) faces left out."""
    if x1 < x0: x0, x1 = x1, x0
    if y1 < y0: y0, y1 = y1, y0
    if z1 < z0: z0, z1 = z1, z0
    c = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    h = ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2)
    b = min(b, h[0] * .9, h[1] * .9, h[2] * .9)
    def pt(o): return (c[0] + o[0], c[1] + o[1], c[2] + o[2])
    for ax in range(3):
        a1, a2 = (ax + 1) % 3, (ax + 2) % 3
        for s in (-1, 1):
            if (ax, s) in skip: continue
            q = []
            for t1, t2 in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                v = [0, 0, 0]; v[ax] = s * h[ax]; v[a1] = t1 * (h[a1] - b); v[a2] = t2 * (h[a2] - b)
                q.append(pt(v))
            r = [0, 0, 0]; r[ax] = s
            m.poly(q, ref=tuple(r))
    for a in range(3):
        for bb in range(a + 1, 3):
            cc = 3 - a - bb
            for sa in (-1, 1):
                for sb in (-1, 1):
                    q = []
                    for sc, first in ((-1, True), (1, True), (1, False), (-1, False)):
                        v = [0, 0, 0]
                        v[a] = sa * (h[a] - (0 if first else b)); v[bb] = sb * (h[bb] - (b if first else 0)); v[cc] = sc * (h[cc] - b)
                        q.append(pt(v))
                    r = [0, 0, 0]; r[a] = sa; r[bb] = sb
                    m.poly(q, ref=tuple(r))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                q = [pt((sx * h[0], sy * (h[1] - b), sz * (h[2] - b))), pt((sx * (h[0] - b), sy * h[1], sz * (h[2] - b))), pt((sx * (h[0] - b), sy * (h[1] - b), sz * h[2]))]
                m.poly(q, ref=(sx, sy, sz))

def tube(m, path, r, sides=8, caps=True):
    pts = [Vector(p) for p in path]
    if len(pts) < 2: return
    rings = []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        a = d.cross(Vector((0, 1, 0)))
        if a.length < .15: a = d.cross(Vector((1, 0, 0)))
        a.normalize(); b = a.cross(d).normalized()
        rr = r if not isinstance(r, (list, tuple)) else r[min(i, len(r) - 1)]
        rings.append([tuple(p + a * (rr * math.cos(k * TAU / sides)) + b * (rr * math.sin(k * TAU / sides))) for k in range(sides)])
    for i in range(len(rings) - 1):
        mid = (pts[i] + pts[i + 1]) / 2
        for k in range(sides):
            k2 = (k + 1) % sides
            q = [rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]]
            out = (Vector(q[0]) + Vector(q[2])) / 2 - mid
            m.poly(q, ref=tuple(out), smooth=True, uv=[(k / sides * TAU * r, i), (k2 / sides * TAU * r, i), (k2 / sides * TAU * r, i + 1), (k / sides * TAU * r, i + 1)])
    if caps:
        m.poly(rings[0], ref=tuple(pts[0] - pts[1]))
        m.poly(rings[-1], ref=tuple(pts[-1] - pts[-2]))

def cyl(m, a, b, r, sides=10, caps=True): tube(m, [a, b], r, sides, caps)
def cyl_y(m, x, y0, y1, z, r, sides=10): cyl(m, (x, y0, z), (x, y1, z), r, sides)

def sph(m, c, r, seg=16, rings=10, scale=(1, 1, 1), smooth=True, half=None):
    """A lat/long sphere (or its top half, for a cutaway shell)."""
    th0, th1 = 0, math.pi if half is None else math.pi * .5
    for i in range(rings):
        t0 = th0 + (th1 - th0) * i / rings
        t1 = th0 + (th1 - th0) * (i + 1) / rings
        for j in range(seg):
            p0 = j * TAU / seg
            p1 = (j + 1) * TAU / seg
            def q(t, p): return (c[0] + r * scale[0] * math.sin(t) * math.cos(p), c[1] + r * scale[1] * math.cos(t), c[2] + r * scale[2] * math.sin(t) * math.sin(p))
            a, b, d, e = q(t0, p0), q(t0, p1), q(t1, p1), q(t1, p0)
            uv = [(p0 / TAU, 1 - t0 / math.pi), (p1 / TAU, 1 - t0 / math.pi), (p1 / TAU, 1 - t1 / math.pi), (p0 / TAU, 1 - t1 / math.pi)]
            m.poly([a, b, d, e], smooth=smooth, uv=uv)
    if half is not None:
        rim = []
        for j in range(seg):
            p = j * TAU / seg
            rim.append((c[0] + r * scale[0] * math.sin(th1) * math.cos(p), c[1] + r * scale[1] * math.cos(th1), c[2] + r * scale[2] * math.sin(th1) * math.sin(p)))
        m.poly(rim, ref=(0, 1, 0))

def torus(m, c, axis, R, r, seg=24, sides=8, a0=0, a1=TAU):
    path = []
    for i in range(seg + 1):
        a = a0 + (a1 - a0) * i / seg
        if axis == 'y': path.append((c[0] + R * math.cos(a), c[1], c[2] + R * math.sin(a)))
        elif axis == 'x': path.append((c[0], c[1] + R * math.cos(a), c[2] + R * math.sin(a)))
        else: path.append((c[0] + R * math.cos(a), c[1] + R * math.sin(a), c[2]))
    tube(m, path, r, sides, caps=False)

def lathe(m, profile, c, sides=20, axis='y', smooth=True):
    """profile: [(radius, y), ...] bottom to top; a shade, a bowl, a plinth."""
    rings = []
    for rad, y in profile:
        if axis == 'y':
            rings.append([(c[0] + rad * math.cos(k * TAU / sides), c[1] + y, c[2] + rad * math.sin(k * TAU / sides)) for k in range(sides)])
        else:
            rings.append([(c[0] + y, c[1] + rad * math.cos(k * TAU / sides), c[2] + rad * math.sin(k * TAU / sides)) for k in range(sides)])
    for i in range(len(rings) - 1):
        for k in range(sides):
            k2 = (k + 1) % sides
            m.poly([rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]], smooth=smooth,
                   uv=[(k / sides, i / max(1, len(rings) - 1)), ((k + 1) / sides, i / max(1, len(rings) - 1)), ((k + 1) / sides, (i + 1) / max(1, len(rings) - 1)), (k / sides, (i + 1) / max(1, len(rings) - 1))])

def quad(m, a, b, c, d, ref=None, uv=None, smooth=False):
    m.poly([a, b, c, d], ref=ref, uv=uv, smooth=smooth)

def sign_plane(m, center, right, up, w, h):
    """A readable label plane with UV 0..1 (the canvas picture). right/up are unit vectors."""
    a = (center[0] - right[0] * w / 2 - up[0] * h / 2, center[1] - right[1] * w / 2 - up[1] * h / 2, center[2] - right[2] * w / 2 - up[2] * h / 2)
    b = (center[0] + right[0] * w / 2 - up[0] * h / 2, center[1] + right[1] * w / 2 - up[1] * h / 2, center[2] + right[2] * w / 2 - up[2] * h / 2)
    c = (center[0] + right[0] * w / 2 + up[0] * h / 2, center[1] + right[1] * w / 2 + up[1] * h / 2, center[2] + right[2] * w / 2 + up[2] * h / 2)
    d = (center[0] - right[0] * w / 2 + up[0] * h / 2, center[1] - right[1] * w / 2 + up[1] * h / 2, center[2] - right[2] * w / 2 + up[2] * h / 2)
    m.poly([a, b, c, d], uv=[(0, 0), (1, 0), (1, 1), (0, 1)])

def export_glb(path, objs):
    tmp = str(path) + '.tmp.glb'
    bpy.ops.object.select_all(action='DESELECT')
    for ob in objs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.gltf(filepath=tmp, export_format='GLB', use_selection=True, export_apply=False, export_yup=True,
                              export_texcoords=True, export_normals=True, export_tangents=False, export_materials='EXPORT',
                              export_vertex_color='NONE', export_animations=False, export_skins=False, export_morph=False,
                              export_cameras=False, export_lights=False, export_extras=False, export_gn_mesh=False,
                              export_gpu_instances=False, export_image_format='NONE')
    os.replace(tmp, path)

def atomic_json(path, data):
    tmp = str(path) + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f, separators=(',', ':'))
    os.replace(tmp, path)

def qy(ry):
    return (0, math.sin(ry / 2), 0, math.cos(ry / 2))

def inst(x, y, z, ry=0, s=1):
    q = qy(ry)
    return [round(x, 4), round(y, 4), round(z, 4), round(q[0], 5), round(q[1], 5), round(q[2], 5), round(q[3], 5), round(s, 4), round(s, 4), round(s, 4)]

def dec(cell, pos, normal, spin, size, alpha=1.0):
    return dict(cell=int(cell), pos=[round(v, 4) for v in pos], normal=[round(v, 3) for v in normal],
                spin=round(spin, 3), size=[round(size[0], 3), round(size[1], 3)], surface='floor' if normal[1] > .5 else 'wall',
                alpha=round(alpha, 3))
