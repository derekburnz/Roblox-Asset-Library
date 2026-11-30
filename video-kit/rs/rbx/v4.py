"""Shared helpers for the v4 story videos (Nov 22 2026): picnic_party, moon_shadow, sunrise_rush.
Facing rule (Derek Nov 22: some old videos had cats and characters facing the wrong way):
every game model and kit character faces -Y at rot 0. Never type a rot for something that moves:
stroll() and run() turn it toward where it goes, and face() turns a still one toward a point.
tools/render.py <slug> facecheck flags anything that moves without facing its travel."""
import math, random
import bpy
from mathutils import Vector
from rbx.core import *          # noqa: F401,F403
from rbx import story, chars, sets
from rbx.story import confetti, puff, look_at, facing
from rbx import catbridge as cb
from rbx import world as W

CS = 1.25
CYAN = cb.hexrgb("#53E0FF")
GOLD = cb.hexrgb("#F4C430")
RARE = cb.hexrgb("#5FA8FF")
EPIC = cb.hexrgb("#C07CFF")
GREEN = cb.hexrgb("#7BE07B")
SECRET_GLOW = cb.hexrgb("#E2D6FF")


def lin(c):
    return c if isinstance(c, tuple) else cb.hexrgb(c)


def yaw_to(frm, to):
    return math.degrees(math.atan2(to[0] - frm[0], -(to[1] - frm[1])))


# ------------------------------------------------------------------ cats
def cat(coat, loc, look=None, body="sit", s=CS, rot=None):
    """A still cat. look = a point it faces (the camera, Me, the blanket). rot only when look is impossible."""
    r = rot if rot is not None else (yaw_to(loc, look) if look is not None else 0.0)
    return cb.cat(coat, loc, r, body, s)


def stroll(rig, t0, t1, p0, p1, step=0.16, swing=28):
    """Walk a cat from p0 to p1, facing the way it goes."""
    y = yaw_to(p0, p1)
    cb.turn(rig.root, [(t0, y), (t1, y)])
    cb.walk(rig, t0, t1, p0, p1, step, swing)
    return rig


def walker(coat, t0, t1, p0, p1, step=0.16, swing=28, s=CS):
    c = cb.cat(coat, p0, yaw_to(p0, p1), "walk", s)
    return stroll(c, t0, t1, p0, p1, step, swing)


def turn_to(rig, t, look, dur=0.25):
    """Turn a cat (or customer) on the spot to face a point, starting at t."""
    r0 = math.degrees(rig.root.rotation_euler[2])
    r1 = yaw_to(tuple(rig.root.location), look)
    d = (r1 - r0 + 180) % 360 - 180
    cb.turn(rig.root, [(t, r0), (t + dur, r0 + d)])


def sit_down(rig, t, look):
    """A walk-body cat arriving: snap its legs to rest and face look."""
    for leg in ("LegF1", "LegF2", "LegB1", "LegB2"):
        cb.bend(rig, leg, [(t, (0, 0, 0))])
    turn_to(rig, t, look, 0.2)


# ------------------------------------------------------------------ people
def me(t0, t1, expr="happy"):
    # Nov 29 (Derek): cozy Christmas default - cat-ear beanie, jumper, scarf, dark shiny eyes (chars.cozy_me)
    return story._live(chars.cozy_me(), t0, t1, expr)


def stand(ch, t, loc, look):
    ch.pose(t, loc=loc, rot=yaw_to(loc, look))
    return ch


def run(ch, t0, t1, p0, p1, rate=3.4, swing=48, arm=50):
    ch.walk(t0, t1, p0, p1, rate=rate, swing=swing, arm=arm, bob=0.2, face_dir=True)
    return ch


# ------------------------------------------------------------------ FX
def aura(rig, color, t_on, t_off=None, r=1.9, z=1.4, power=350):
    c = lin(color)
    m = mat("aura" + str(round(c[0], 3)) + str(round(c[1], 3)), c, 0.5, emit=c, estr=0.5, alpha=0.06)
    s = sphere(rig.root.name + "_aura", r, (0, 0, z), m, parent=rig.root, seg=24)
    lt = light(rig.root.name + "_auralt", "POINT", (0, -1.2, z + 0.6), 0, c, 1.0)
    lt.parent = rig.root
    sets.set_obj_visible(s, t_on - 0.04, False)
    sets.set_obj_visible(s, t_on, True)
    lt.data.energy = 0; lt.data.keyframe_insert("energy", frame=F(t_on - 0.04))
    lt.data.energy = power; lt.data.keyframe_insert("energy", frame=F(t_on + 0.1))
    s.scale = (0.3,) * 3; s.keyframe_insert("scale", frame=F(t_on))
    s.scale = (1.1,) * 3; s.keyframe_insert("scale", frame=F(t_on + 0.15))
    s.scale = (1.0,) * 3; s.keyframe_insert("scale", frame=F(t_on + 0.3))
    noise(s, "scale", 0, 0.03, 6); noise(s, "scale", 2, 0.03, 7)
    if t_off is not None:
        sets.set_obj_visible(s, t_off, False)
        lt.data.energy = power; lt.data.keyframe_insert("energy", frame=F(t_off - 0.04))
        lt.data.energy = 0; lt.data.keyframe_insert("energy", frame=F(t_off))
    return s


def pillar(loc, color, t_on, h=16, r=1.3, estr=4.0, alpha=0.45, name="pillar"):
    c = lin(color)
    p = cyl(name, r, h, (loc[0], loc[1], loc[2] + h / 2), mat(name + "m", c, 0.3, emit=c, estr=estr, alpha=alpha), 32)
    p.scale = (0.05, 0.05, 1); p.keyframe_insert("scale", frame=F(t_on))
    p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=F(t_on + 0.2))
    noise(p, "scale", 0, 0.06, 5); noise(p, "scale", 1, 0.06, 5)
    sets.set_obj_visible(p, t_on - 0.04, False)
    sets.set_obj_visible(p, t_on, True)
    return p


def hide_rig(rig, t, show_before=True):
    for c in [rig.root] + list(rig.p.values()):
        sets.set_obj_visible(c, t - 0.04, show_before)
        sets.set_obj_visible(c, t, not show_before)


def show_rig(rig, t):
    hide_rig(rig, t, show_before=False)


def pop_in(rig, t, s=CS):
    r = rig.root
    r.scale = (0.01,) * 3; r.keyframe_insert("scale", frame=F(t - 0.02))
    r.scale = (s * 1.2,) * 3; r.keyframe_insert("scale", frame=F(t + 0.12))
    r.scale = (s,) * 3; r.keyframe_insert("scale", frame=F(t + 0.24))


def net_catch(name, rig, t, color=CYAN, level=3, from_side=1):
    """The net swoops over a cat: the hoop drops on it, the cat shrinks into a sparkle puff."""
    x, y, z = rig.root.location
    n = cb.place(f"CatCafe_Item_Net_L{level}", (x + 2.6 * from_side, y - 0.6, 5.5), 0, 1.0)
    nr = n.root
    nr.rotation_euler = (math.radians(-60), 0, math.radians(90 * from_side))
    nr.keyframe_insert("rotation_euler", frame=F(t - 0.3)); nr.keyframe_insert("location", frame=F(t - 0.3))
    nr.location = (x + 0.2 * from_side, y, 3.4)
    nr.rotation_euler = (math.radians(-150), 0, math.radians(90 * from_side))
    nr.keyframe_insert("rotation_euler", frame=F(t)); nr.keyframe_insert("location", frame=F(t))
    nr.keyframe_insert("rotation_euler", frame=F(t + 0.35)); nr.keyframe_insert("location", frame=F(t + 0.35))
    for c in [nr] + list(n.p.values()):
        sets.set_obj_visible(c, t - 0.34, False); sets.set_obj_visible(c, t - 0.3, True)
        sets.set_obj_visible(c, t + 0.45, False)
    r = rig.root
    s0 = r.scale[0]
    r.keyframe_insert("scale", frame=F(t + 0.02))
    r.scale = (0.01,) * 3; r.keyframe_insert("scale", frame=F(t + 0.2))
    hide_rig(rig, t + 0.22)
    sparkle(name, (x, y, 1.2), t + 0.15, color)
    sfx(t - 0.3, "whoosh", 0.6)
    sfx(t + 0.1, "pop", 0.7)
    sfx(t + 0.15, "sparkle", 0.5)


def sparkle(name, loc, t, color=CYAN, n=12, seed=0, size=1.0):
    rnd = random.Random(seed + len(name))
    c = lin(color)
    M = mat("spk" + name, c, 0.2, emit=c, estr=3.0)
    for i in range(n):
        a = rnd.uniform(0, math.tau); e = rnd.uniform(-0.3, 1.2)
        ob = sphere(f"{name}_s{i}", rnd.uniform(0.1, 0.22) * size, loc, M, (1, 1, 1), seg=8)
        ob.scale = (0.01,) * 3; ob.keyframe_insert("scale", frame=F(t - 0.02)); ob.keyframe_insert("location", frame=F(t))
        ob.scale = (1, 1, 1); ob.keyframe_insert("scale", frame=F(t + 0.06))
        d = rnd.uniform(1.2, 2.6) * size
        ob.location = (loc[0] + math.cos(a) * d, loc[1] + math.sin(a) * d * 0.6, loc[2] + e * d)
        ob.keyframe_insert("location", frame=F(t + 0.45))
        ob.scale = (0.01,) * 3; ob.keyframe_insert("scale", frame=F(t + 0.55))


def ring(name, loc, r, color, t_on=None, t_off=None, estr=2.5, alpha=0.7, th=0.08):
    c = lin(color)
    o = cyl(name, r, th, (loc[0], loc[1], loc[2] + th / 2 + 0.02), mat(name + "m", c, 0.3, emit=c, estr=estr, alpha=alpha), 48)
    inner = cyl(name + "_in", r - 0.35, th + 0.04, (loc[0], loc[1], loc[2] + th / 2 + 0.02),
                mat("ring_hole", (0, 0, 0), 1.0, alpha=0.0), 48)
    inner.hide_render = True
    if t_on is not None:
        sets.set_obj_visible(o, t_on - 0.04, False); sets.set_obj_visible(o, t_on, True)
        o.scale = (0.6, 0.6, 1); o.keyframe_insert("scale", frame=F(t_on))
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=F(t_on + 0.25))
    if t_off is not None:
        sets.set_obj_visible(o, t_off, False)
    return o


def label(name, body, loc, size, color, cam_yaw=0.0, t_on=None, t_off=None, estr=1.6, pop=True, outline=True):
    """Flat 3D text that reads toward a camera at yaw cam_yaw (see orbit_pos)."""
    c = lin(color)
    m = mat("lbl" + name, c, 0.4, emit=c, estr=estr)
    rot = (90, 0, cam_yaw)
    t = text(name, body, loc, size, m, rot=rot, extrude=0.06)
    objs = [t]
    if outline:
        mo = mat("lbl_ink", (0.03, 0.02, 0.05), 0.6)
        back = Vector((math.sin(math.radians(cam_yaw)), math.cos(math.radians(cam_yaw)), 0)) * 0.08
        o = text(name + "_o", body, tuple(Vector(loc) + back), size, mo, rot=rot, extrude=0.06)
        o.data.offset = size * 0.06
        objs.append(o)
    for ob in objs:
        if t_on is not None:
            sets.set_obj_visible(ob, t_on - 0.04, False); sets.set_obj_visible(ob, t_on, True)
            if pop:
                ob.scale = (0.01,) * 3; ob.keyframe_insert("scale", frame=F(t_on))
                ob.scale = (1.2,) * 3; ob.keyframe_insert("scale", frame=F(t_on + 0.12))
                ob.scale = (1.0,) * 3; ob.keyframe_insert("scale", frame=F(t_on + 0.22))
        if t_off is not None:
            sets.set_obj_visible(ob, t_off, False)
    return t


def coin_stacks(name, spots, t0, t1, seed=0, drop=2.6):
    """Coins rain onto growing stacks: spots = [(x, y, z, n_coins)]."""
    rnd = random.Random(seed)
    Mg = mat("coin_gold2", hexc("#f5c542"), 0.22, metal=0.85, emit=hexc("#f2a81e"), estr=0.25)
    Mr = mat("coin_rim2", hexc("#c98a1a"), 0.3, metal=0.8)
    TH = 0.11
    span = max(0.2, (t1 - 0.15) - t0)
    k = 0
    for si, (x, y, z, n) in enumerate(spots):
        off = rnd.uniform(0, 0.06)
        for j in range(n):
            t = t0 + off + span * j / n
            zz = z + TH * j + TH / 2
            dx, dy = rnd.uniform(-0.035, 0.035), rnd.uniform(-0.035, 0.035)
            c = cyl(f"{name}_{si}_{j}", 0.33, TH * 0.86, (x + dx, y + dy, zz + drop), Mg if j % 4 else Mr, 20)
            sets.set_obj_visible(c, t - 0.02, False); sets.set_obj_visible(c, t, True)
            c.rotation_euler = (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), 0)
            c.keyframe_insert("location", frame=F(t)); c.keyframe_insert("rotation_euler", frame=F(t))
            c.location = (x + dx, y + dy, zz); c.rotation_euler = (0, 0, rnd.uniform(0, 3))
            c.keyframe_insert("location", frame=F(t + 0.13)); c.keyframe_insert("rotation_euler", frame=F(t + 0.13))
            if k % 5 == 0:
                sfx(t + 0.12, "coin", 0.45)
            k += 1


# ------------------------------------------------------------------ sets
def park_set(seed=5, sun=3.2):
    world((0.62, 0.78, 1.0), 0.55)
    W.sun(sun, rot=(50, 0, 30))
    box("park_grass", (120, 120, 0.4), (0, 0, -0.2), mat("park_grass", hexc("#7cc46a"), 0.9), 0)
    box("park_path", (60, 4.5, 0.42), (0, -9, -0.19), mat("park_path", hexc("#e6d3a8"), 0.9), 0)
    rnd = random.Random(seed)
    spots = [(-14, 9), (-8, 15), (9, 14), (15, 7), (-19, 2), (20, 1), (-3, 22), (5, 24), (-22, 16), (24, 18)]
    for i, (x, y) in enumerate(spots):
        cb.place("CatCafe_Park_Tree", (x + rnd.uniform(-1, 1), y + rnd.uniform(-1, 1), 0), rnd.uniform(0, 360),
                 rnd.uniform(1.0, 1.4))


def blanket_set(ready=True, t_ring=None):
    """The Picnic Party: blanket at the origin, basket behind it, the ring you step into."""
    cb.place("CatCafe_Prop_PicnicBlanket", (0, 0, 0), 0, 1.0)
    cb.place("CatCafe_Camp_Park_PicnicStation", (0, 6.5, 0), 180, 0.8)
    if ready:
        ring("party_ring", (0, 0, 0), 4.2, GOLD, t_on=t_ring, estr=2.0, alpha=0.55)


def cafe_room(t0, t1, tables=((-7, -1), (0, -1), (7, -1), (-7, -8), (0, -8), (7, -8))):
    world((0.95, 0.85, 0.75), 0.35)
    box("cafe_floor", (40, 40, 0.4), (0, -4, -0.2), mat("cafe_floor", hexc("#c99a6b"), 0.7), 0)
    box("cafe_wall_b", (40, 0.6, 12), (0, 9, 6), mat("cafe_wall", hexc("#f3dcc4"), 0.9), 0)
    box("cafe_wall_l", (0.6, 40, 12), (-14, -4, 6), mat("cafe_wall2", hexc("#efd2b6"), 0.9), 0)
    box("cafe_trim", (40, 0.7, 1.2), (0, 8.6, 0.6), mat("cafe_trim", hexc("#9a6a46"), 0.6), 0)
    cb.place("CatCafe_Furniture_Counter", (4, 5, 0), 0)
    cb.place("CatCafe_Furniture_CatTree", (-11, 6, 0), 0)
    for (x, y) in tables:
        cb.place("CatCafe_Furniture_TableRound", (x, y, 0))
        cb.place("CatCafe_Furniture_Chair", (x + 2.6, y, 0), 90)
        cb.place("CatCafe_Furniture_Chair", (x - 2.6, y, 0), -90)
    light("cafe_key", "AREA", (4, -14, 14), 2600, (1.0, 0.86, 0.68), 14, rot=(35, 0, 15))
    light("cafe_fill", "AREA", (-10, -4, 10), 900, (1.0, 0.9, 0.8), 10, rot=(30, -30, 0))
    return tables


def woods_night(moon=(-30, 70, 34), fire=False):
    bg = world((0.10, 0.14, 0.34), 1.0)
    lt = light("moonlight", "SUN", (0, 0, 50), 2.4, (0.7, 0.78, 1.0), 2, rot=(55, 0, 200))
    light("moonfill", "SUN", (0, 0, 50), 0.6, (0.55, 0.6, 1.0), 2, rot=(60, 0, 20))
    box("woods_ground", (160, 160, 0.4), (0, 0, -0.2), mat("woods_ground", hexc("#3b6a4b"), 0.95), 0)
    Mm = mat("moon", hexc("#fff6d8"), 0.5, emit=hexc("#fff6d8"), estr=6.0)
    sphere("moon", 7, moon, Mm, seg=32)
    rnd = random.Random(11)
    Mt = mat("pine_n", hexc("#2b5a40"), 0.9)
    Mk = mat("trunk_n", hexc("#3a2a1e"), 0.9)
    for i in range(34):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(9, 40)
        x, y = math.cos(a) * r, math.sin(a) * r + 8
        if abs(x) < 5 and y < 6:
            continue
        s = rnd.uniform(0.9, 1.5)
        cyl(f"wt{i}", 0.45 * s, 3 * s, (x, y, 1.5 * s), Mk, 10)
        for j, (rr, z) in enumerate(((2.8, 3.8), (2.2, 5.6), (1.4, 7.2))):
            cyl(f"wp{i}_{j}", rr * s, 1.8 * s, (x, y, z * s), Mt, 10)
    return bg


def silhouette(rig, eyes=True, antlers=SECRET_GLOW, antler_str=1.5):
    """A Secret cat outside the game only as a dark shape: every piece near black, eyes and antlers a faint glow."""
    Md = mat("secret_dark", (0.008, 0.008, 0.012), 0.9)
    Mg = mat("secret_glow", antlers, 0.4, emit=antlers, estr=antler_str)
    for name, c in rig.p.items():
        if c.type != "MESH":
            continue
        c.data = c.data.copy()
        n = len(c.data.materials) or 1
        glow = name.startswith("Eye") and eyes
        c.data.materials.clear(); c.data.materials.append(Mg if glow else Md)
        for poly in c.data.polygons:
            poly.material_index = 0
    return rig


def antlers(rig, color=SECRET_GLOW, estr=0.9, k=0.6):
    """Thin branched antlers on the Head (the in-game text: its antlers glow), for the silhouette only."""
    hd = rig.p["Head"]
    M = mat("antler_glow", color, 0.4, emit=color, estr=estr)
    hz = max((hd.matrix_world @ Vector(c)).z for c in hd.bound_box) - hd.matrix_world.translation.z
    for sx in (1, -1):
        bx, by, bz = 0.28 * sx, 0.05, hz - 0.12
        cyl(f"ant{sx}_a", 0.05, 1.0 * k, (bx + 0.12 * k * sx, by, bz + 0.45 * k), M, 8, rot=(0, 18 * sx, 0), parent=hd)
        cyl(f"ant{sx}_b", 0.04, 0.55 * k, (bx + 0.42 * k * sx, by, bz + 0.75 * k), M, 8, rot=(0, 60 * sx, 0), parent=hd)
        cyl(f"ant{sx}_c", 0.035, 0.45 * k, (bx + 0.12 * k * sx, by + 0.1 * k, bz + 1.05 * k), M, 8, rot=(-15, -20 * sx, 0), parent=hd)
