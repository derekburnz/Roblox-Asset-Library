"""Bring Catch a Cat Cafe's own game models (repo generators) into a story-kit shot.
Units: game studs = kit units (an R6 kit character is about 5.5 tall, a game cat about 2)."""
import math, os, sys
import bpy
from mathutils import Matrix
B = os.environ.get("CATCAFE_BLENDER", "/home/user/Cat-Cafe/assets/cat-cafe/blender")
if B not in sys.path:
    sys.path.insert(0, B)
import build_all, cats, common, palette  # noqa: E402
from .core import F

HEAD_KIDS = ("Eye1", "Eye2", "EarL", "EarR")
_ASSETS = build_all.all_assets()
_state = {"mat": None, "built": {}, "scene": None}


class Rig:
    def __init__(self, root, pieces, asset):
        self.root, self.p, self.asset = root, pieces, asset

    def piece(self, name):
        return self.p.get(name)


def _mat():
    sc = bpy.context.scene
    alive = False
    try:
        alive = _state["mat"] is not None and _state["mat"].name in bpy.data.materials
    except ReferenceError:
        alive = False
    if not alive:
        png = "/tmp/sk/" + palette.TEXTURE_NAME + ".png"
        os.makedirs("/tmp/sk", exist_ok=True)
        if not os.path.exists(png):
            palette.write_palette_png(png)
        _state["mat"] = common.palette_material(png)
        _state["built"] = {}
        _state["scene"] = sc
    return _state["mat"]


def _asset(name):
    m = _mat()
    b = _state["built"]
    def dead(objs):
        try:
            return any(o.name not in bpy.data.objects for o in objs)
        except ReferenceError:
            return True
    if name not in b or dead(b[name]):
        objs = _ASSETS[name][0](m)
        for ob in objs:
            ob.hide_render = True
            ob.hide_viewport = True
        b[name] = objs
    return b[name]


def place(name, loc=(0, 0, 0), rot=0.0, scale=1.0, skip_glass=True):
    src = _asset(name)
    sc = bpy.context.scene
    root = bpy.data.objects.new("_r_" + name, None)
    sc.collection.objects.link(root)
    pieces = {}
    for ob in src:
        if skip_glass and ob.name.endswith("_Glass"):
            continue
        c = ob.copy()
        c.hide_render = False
        c.hide_viewport = False
        sc.collection.objects.link(c)
        suffix = ob.name[len(name) + 1:] if ob.name.startswith(name + "_") else ""
        pieces[suffix or "Root"] = c
    local = {s: c.matrix_basis.copy() for s, c in pieces.items()}
    for suffix, c in pieces.items():
        ps = None
        if suffix in HEAD_KIDS and "Head" in pieces:
            ps = "Head"
        elif c.get("rides") and c["rides"] in pieces:
            ps = c["rides"]
        c.parent = pieces[ps] if ps else root
        c.matrix_parent_inverse = Matrix.Identity(4)
        c.matrix_basis = (local[ps].inverted() @ local[suffix]) if ps else local[suffix]
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot))
    root.scale = (scale,) * 3
    for c in pieces.values():
        c["_rest"] = tuple(c.rotation_euler)
    return Rig(root, pieces, name)


def cat(coat, loc=(0, 0, 0), rot=0.0, body="walk", scale=1.0):
    return place(f"CatCafe_Cat_{coat}{cats.SUFFIX[body]}", loc, rot, scale)


def k(ob, path, t, value=None, interp="BEZIER"):
    if value is not None:
        setattr(ob, path, value)
    ob.keyframe_insert(path, frame=F(t))


def move(ob, keys):
    for t, v in keys:
        k(ob, "location", t, v)


def turn(ob, keys):
    for t, deg in keys:
        r = list(ob.rotation_euler); r[2] = math.radians(deg); k(ob, "rotation_euler", t, r)


def bend(rig, piece, keys):
    """keys: (t, (x, y, z) degrees) added to the rest rotation of a hinged piece."""
    c = rig.piece(piece)
    if not c:
        return
    rest = c["_rest"]
    for t, d in keys:
        k(c, "rotation_euler", t, tuple(rest[i] + math.radians(d[i]) for i in range(3)))


def walk(rig, t0, t1, p0, p1, step=0.16, swing=28, bob=0.06):
    move(rig.root, [(t0, p0), (t1, p1)])
    t, i = t0, 0
    while t <= t1 + 1e-6:
        s = swing if i % 2 == 0 else -swing
        for leg, sign in (("LegF1", 1), ("LegB2", 1), ("LegF2", -1), ("LegB1", -1)):
            bend(rig, leg, [(t, (s * sign, 0, 0))])
        body = rig.piece("Body")
        t += step; i += 1
    z0 = rig.root.location[2]


def wag(rig, t0, t1, period=0.4, amp=25):
    t, i = t0, 0
    while t <= t1:
        bend(rig, "Tail", [(t, (0, 0, amp if i % 2 else -amp))]); t += period / 2; i += 1


def hop(rig, t, h=1.0, dur=0.35):
    x, y, z = rig.root.location
    move(rig.root, [(t, (x, y, z)), (t + dur / 2, (x, y, z + h)), (t + dur, (x, y, z))])


def glow_mat(name, rgb, strength=6.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission"); o = nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0])
    return m, e


def pool_glow(rig, keys, strength=5.0):
    """Recolour the Mystic Pool liquid: keys = (t, (r,g,b), strength)."""
    m, e = glow_mat("_pool_glow", keys[0][1], strength)
    for name, c in rig.p.items():
        if "Liquid" in name:
            c.data = c.data.copy()
            c.data.materials.clear(); c.data.materials.append(m)
            for poly in c.data.polygons:
                poly.material_index = 0
    for t, rgb, s in keys:
        e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Color"].keyframe_insert("default_value", frame=F(t))
        e.inputs["Strength"].default_value = s; e.inputs["Strength"].keyframe_insert("default_value", frame=F(t))
    return e


def hexrgb(h):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb)
