"""v4b helpers (Nov 23 2026 polish pass, Derek's notes on the v4 drafts):
- nets face forward: hold_net() and net_pose() hold the pole forward and up with the hoop out front
  (the net model's grip is at its origin, the pole runs -Y, the hoop opens +Z; measured in videos/netlab);
- a real catch: swing_catch() winds the net up over the shoulder, slams the hoop down over the cat, the cat
  ends up in the bag and the net comes up with it, with a sparkle burst and a ring;
- a real stream: stream() builds a winding water channel with dirt banks, rocks, reeds, moving ripples and foam;
  splash() throws droplets and ripple rings;
- leap() gives a cat a real jump: crouch, stretch out in the air, land and squash."""
import math, random
import bpy
from mathutils import Vector
from rbx.core import *          # noqa: F401,F403
from rbx import sets
from rbx import catbridge as cb
from rbx.v4 import *            # noqa: F401,F403
from rbx.v4 import cat as _cat, lin, yaw_to, sparkle, ring, hide_rig, label, CS, GOLD

# pose name -> (arm forward degrees, net tilt degrees); pole elevation above forward = arm - tilt
NET_POSES = {
    "ready": (25, -30),      # in the fist, pole angled forward and up, hoop out front, mesh bag trailing back (Derek Nov 23 15:12)
    "low": (15, -22),        # the same, a little lower
    "front": (12, -40),      # pole 52 deg up, hoop out in front (used only in the swing wind-in)
    "raised": (165, 90),     # straight up over the head
    "show": (110, 50),       # held up and forward to show what is in the bag
    "windup": (150, -15),    # up and back over the shoulder
    "strike": (62, 92),      # hoop slammed down in front
}


import os
NET_ROLL = math.radians(float(os.environ.get("NET_ROLL", "180")))


def hold_net(M, t, level=3, scale=0.8, pose="ready"):
    n = cb.place(f"CatCafe_Item_Net_L{level}", (0, 0, 0), 0, scale)
    n.root.parent = M.shR
    n.root.location = (0, -0.1, -1.3)   # in the fist on the arm's outer side, so the pole runs beside the arm, not through it
    M._net = n
    net_pose(M, t, pose)
    return n


def net_pose(M, t, pose, out=-8, torso=None, interp="BEZIER"):
    arm, tilt = NET_POSES[pose] if isinstance(pose, str) else pose
    kw = dict(armR=(arm, out))
    if torso is not None:
        kw["torso"] = torso
    M.pose(t, interp=interp, **kw)
    r = M._net.root
    r.rotation_mode = "YXZ"   # roll about the pole first, then tilt
    r.rotation_euler = (math.radians(tilt), NET_ROLL, 0)
    r.keyframe_insert("rotation_euler", frame=F(t))


def _hoop_world(n, t):
    sc = bpy.context.scene
    sc.frame_set(F(t))
    bpy.context.view_layer.update()
    h = n.p.get("Hoop") or n.root
    pts = [h.matrix_world @ Vector(c) for c in h.bound_box]
    return sum(pts, Vector()) / len(pts)


def swing_poses(M, t, hold_until=None, show=True):
    """Key the swing on Me (who must already hold_net) so the hoop hits the ground at t; return where it lands."""
    net_pose(M, t - 0.42, "ready", torso=(0, 0, 0))
    net_pose(M, t - 0.18, "windup", torso=(0, -10, 0))
    net_pose(M, t, "strike", torso=(0, 16, 0), interp="LINEAR")
    net_pose(M, t + 0.3, "strike", torso=(0, 14, 0))
    if show:
        net_pose(M, t + 0.62, "show", torso=(0, -4, 0))
    if hold_until:
        net_pose(M, hold_until, "show", torso=(0, -4, 0))
    sp = _hoop_world(M._net, t)
    return (sp.x, sp.y, 0.0)


def scoop(M, rig, t, spot, color=CYAN, name="catch", caught_label=None, cam_yaw=0.0):
    """The cat at spot is scooped at t: ducks, vanishes into the hoop, rides up in the bag; burst, ring, label."""
    n = M._net
    gx, gy = spot[0], spot[1]
    r = rig.root
    s0 = r.scale[0]
    r.keyframe_insert("scale", frame=F(t - 0.1))
    r.scale = (s0 * 1.1, s0 * 1.1, s0 * 0.8); r.keyframe_insert("scale", frame=F(t + 0.02))
    r.scale = (s0, s0, s0); r.keyframe_insert("scale", frame=F(t + 0.12))
    hide_rig(rig, t + 0.3)
    mini = bag_cat(M, _coat_of(rig))
    for c in [mini.root] + list(mini.p.values()):
        sets.set_obj_visible(c, t + 0.26, False); sets.set_obj_visible(c, t + 0.3, True)
    sparkle(name + "_b1", (gx, gy, 0.8), t + 0.02, color, 16, 3, 1.3)
    sparkle(name + "_b2", (gx, gy, 1.4), t + 0.62, GOLD, 12, 5, 1.0)
    rg = ring(name + "_ring", (gx, gy, 0), 1.6, color, t_on=t + 0.02, t_off=t + 0.5, estr=3.0, alpha=0.6)
    rg.scale = (0.6, 0.6, 1); rg.keyframe_insert("scale", frame=F(t + 0.02))
    rg.scale = (2.4, 2.4, 1); rg.keyframe_insert("scale", frame=F(t + 0.48))
    if caught_label:
        label(name + "_lbl", caught_label, (gx, gy + 0.4, 4.6), 0.7, color, cam_yaw, t_on=t + 0.35)
    sfx(t - 0.2, "whoosh", 0.7)
    sfx(t, "thud", 0.5)
    sfx(t + 0.05, "pop", 0.7)
    sfx(t + 0.1, "meow", 0.35)
    sfx(t + 0.62, "sparkle", 0.6)


def swing_catch(M, t, coat=None, rig=None, color=CYAN, name="catch", look=None, s=CS, caught_label=None,
                cam_yaw=0.0, hold_until=None, body="sit"):
    """Swing and scoop a still cat placed where the hoop lands. Returns (cat rig, spot)."""
    spot = swing_poses(M, t, hold_until)
    if rig is None:
        lk = look if look is not None else tuple(M.root.location)
        rig = _cat(coat, spot, look=lk, body=body, s=s)
    scoop(M, rig, t, spot, color, name, caught_label, cam_yaw)
    return rig, spot


def bag_cat(M, coat):
    """A small cat riding in Me's net bag (named _bag_ so the facing check skips it: it rides the net)."""
    mini = cb.cat(coat, (0, 0, 0), 0, "sit", 0.5)
    mini.root.name = "_bag_" + coat
    mini.root.parent = M._net.root
    mini.root.location = (0, -4.75, -0.95)
    mini.root.rotation_euler = (math.radians(-90), 0, math.radians(180))
    return mini


def _coat_of(rig):
    a = rig.asset[len("CatCafe_Cat_"):]
    for suf in ("_Sit", "_Walk", "_Sleep", "_Loaf"):
        if a.endswith(suf):
            return a[: -len(suf)]
    return a


def leap(rig, t_up, t_down, p0, p1, h=3.0, stretch=1.0):
    """A cat's real jump from p0 to p1: crouch before t_up, legs out in the air, squash on landing at t_down."""
    r = rig.root
    s0 = r.scale[0]
    yaw = yaw_to(p0, p1)
    cb.turn(r, [(t_up - 0.25, yaw), (t_down + 0.2, yaw)])
    mid = t_up + (t_down - t_up) / 2
    n = 6
    for i in range(n + 1):
        u = i / n
        tt = t_up + (t_down - t_up) * u
        x = p0[0] + (p1[0] - p0[0]) * u
        y = p0[1] + (p1[1] - p0[1]) * u
        z = 4 * h * u * (1 - u)
        cb.k(r, "location", tt, (x, y, z))
    # crouch, stretch, tuck, squash
    cb.k(r, "scale", t_up - 0.16, (s0, s0, s0))
    cb.k(r, "scale", t_up - 0.04, (s0 * 1.08, s0 * 1.08, s0 * 0.78))
    cb.k(r, "scale", t_up + 0.08, (s0 * 0.94, s0 * 1.12, s0 * 1.06))
    cb.k(r, "scale", t_down - 0.02, (s0, s0, s0))
    cb.k(r, "scale", t_down + 0.06, (s0 * 1.1, s0 * 1.1, s0 * 0.75))
    cb.k(r, "scale", t_down + 0.2, (s0, s0, s0))
    a = 70 * stretch
    for leg, sgn in (("LegF1", -1), ("LegF2", -1), ("LegB1", 1), ("LegB2", 1)):
        cb.bend(rig, leg, [(t_up - 0.05, (25 * sgn * -1, 0, 0)), (t_up + 0.1, (a * sgn, 0, 0)),
                           (mid, (a * sgn, 0, 0)), (t_down - 0.08, (-0.5 * a * sgn, 0, 0)), (t_down + 0.15, (0, 0, 0))])
    cb.bend(rig, "Tail", [(t_up, (0, 0, 0)), (mid, (40, 0, 0)), (t_down + 0.2, (0, 0, 0))])
    cb.bend(rig, "Body", [(t_up - 0.05, (8, 0, 0)), (t_up + 0.1, (-14, 0, 0)), (mid, (0, 0, 0)),
                          (t_down - 0.05, (12, 0, 0)), (t_down + 0.2, (0, 0, 0))])
    return rig


# ------------------------------------------------------------------ water
def stream_x(y, amp=1.6, freq=0.11, phase=0.0):
    return amp * math.sin(y * freq + phase)


def _strip(name, rows, m):
    """rows: list of lists of (x, y, z) across the strip, one list per step along it."""
    verts, faces = [], []
    w = len(rows[0])
    for row in rows:
        verts += row
    for i in range(len(rows) - 1):
        for j in range(w - 1):
            a = i * w + j
            faces.append((a, a + 1, a + w + 1, a + w))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(m)
    return ob


def water_mat(t0, t1, name="water"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (0.012, 0.045, 0.11, 1)
    b.inputs["Roughness"].default_value = 0.06
    try:
        b.inputs["Coat Weight"].default_value = 0.5
    except KeyError:
        pass
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6
    nz.inputs["Detail"].default_value = 4
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.35
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    loc = mp.inputs["Location"]
    loc.default_value = (0, 0, 0); loc.keyframe_insert("default_value", frame=F(t0))
    loc.default_value = (0, -1.8 * (t1 - t0), 0.4 * (t1 - t0)); loc.keyframe_insert("default_value", frame=F(t1))
    return m


def stream(t0, t1, y0=-14.0, y1=80.0, width=5.0, z=0.1, seed=3, foam=True):
    """A winding stream running along Y through x = stream_x(y): water, dirt banks, rocks, reeds, moving foam."""
    rnd = random.Random(seed)
    step = 1.0
    ys = [y0 + i * step for i in range(int((y1 - y0) / step) + 1)]
    hw = width / 2
    Mw = water_mat(t0, t1)
    rows = [[(stream_x(y) - hw - 0.6, y, z), (stream_x(y), y, z), (stream_x(y) + hw + 0.6, y, z)] for y in ys]
    _strip("stream_water", rows, Mw)
    # the stream bed under the water, dark, so the ground never shows through
    bed = [[(stream_x(y) - hw - 0.6, y, -0.5), (stream_x(y) + hw + 0.6, y, -0.5)] for y in ys]
    _strip("stream_bed", bed, mat("stream_bed", hexc("#0d1a24"), 0.9))
    Md = mat("bank_dirt", hexc("#4d3b2a"), 0.95)
    Mg = mat("bank_grass", hexc("#335c40"), 0.95)
    for side in (-1, 1):
        dirt, grass = [], []
        for y in ys:
            cx = stream_x(y)
            e = cx + side * hw
            dirt.append([(e - side * 0.7, y, -0.3), (e, y, 0.05), (e + side * 0.5, y, 0.42), (e + side * 1.0, y, 0.5)])
            grass.append([(e + side * 1.0, y, 0.5), (e + side * 1.8, y, 0.45), (e + side * 2.8, y, 0.02)])
        a = _strip(f"bank_dirt{side}", dirt if side > 0 else [list(reversed(r)) for r in dirt], Md)
        b = _strip(f"bank_grass{side}", grass if side > 0 else [list(reversed(r)) for r in grass], Mg)
    Mr = mat("stream_rock", hexc("#5b6270"), 0.85)
    Mrw = mat("stream_rock_wet", hexc("#3b4250"), 0.25)
    Mreed = mat("reed", hexc("#4f7a3a"), 0.9)
    for i in range(46):
        y = rnd.uniform(y0 + 2, min(y1, 50))
        side = rnd.choice((-1, 1))
        x = stream_x(y) + side * (hw + rnd.uniform(-0.3, 0.6))
        r = rnd.uniform(0.35, 0.85)
        sphere(f"srock{i}", r, (x, y, 0.15), Mrw if abs(x - stream_x(y)) < hw else Mr,
               (1.0, rnd.uniform(0.7, 1.1), rnd.uniform(0.45, 0.65)), seg=8, rot=(0, 0, rnd.uniform(0, 90)))
    for i in range(5):
        y = rnd.uniform(4, 30)
        sphere(f"midrock{i}", rnd.uniform(0.4, 0.6), (stream_x(y) + rnd.uniform(-1.2, 1.2), y, 0.08), Mrw,
               (1.0, 0.8, 0.45), seg=8)
    for i in range(26):
        y = rnd.uniform(y0 + 2, 40)
        side = rnd.choice((-1, 1))
        x = stream_x(y) + side * (hw + rnd.uniform(0.6, 1.4))
        if abs(y) < 3.5:
            continue
        for j in range(4):
            h = rnd.uniform(1.0, 2.0)
            cyl(f"reed{i}_{j}", 0.05, h, (x + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.3, 0.3), 0.45 + h / 2), Mreed, 6,
                rot=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), 0))
    if foam:
        Mf = mat("foam", hexc("#cfe3ff"), 0.4, emit=hexc("#9fc0ff"), estr=0.4)
        for i in range(30):
            ya = rnd.uniform(y0, y1 - 20)
            off = rnd.uniform(-hw * 0.7, hw * 0.7)
            sp = rnd.uniform(1.6, 2.4)
            ob = sphere(f"foam{i}", rnd.uniform(0.12, 0.25), (stream_x(ya) + off, ya, z + 0.02), Mf,
                        (rnd.uniform(1.5, 3.0), 1.0, 0.15), seg=8)
            for tt in (t0, t1):
                yy = ya - sp * (tt - t0)
                ob.location = (stream_x(yy) + off, yy, z + 0.02)
                ob.keyframe_insert("location", frame=F(tt))
    return Mw


def splash(name, loc, t, n=26, seed=0, size=1.0, z_water=0.1):
    """Water thrown up from loc at t: droplets on arcs, then ripple rings on the water."""
    rnd = random.Random(seed + len(name))
    Mw = mat("splash_drop", hexc("#bfe0ff"), 0.05, emit=hexc("#6f9fe0"), estr=0.6, alpha=0.85)
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        sp = rnd.uniform(0.8, 2.6) * size
        up = rnd.uniform(2.0, 4.2) * size
        ob = sphere(f"{name}_d{i}", rnd.uniform(0.08, 0.2) * size, loc, Mw, seg=8)
        sets.set_obj_visible(ob, t - 0.04, False); sets.set_obj_visible(ob, t, True)
        T = rnd.uniform(0.45, 0.7)
        for k in range(5):
            u = k / 4
            tt = t + T * u
            ob.location = (loc[0] + math.cos(a) * sp * u, loc[1] + math.sin(a) * sp * u,
                           max(z_water, loc[2] + up * 4 * u * (1 - u) * 0.6))
            ob.keyframe_insert("location", frame=F(tt))
        sets.set_obj_visible(ob, t + T, False)
    Mr = mat("ripple", hexc("#d8ecff"), 0.3, emit=hexc("#9fc8ff"), estr=0.8, alpha=0.5)
    for j in range(3):
        tj = t + 0.08 + j * 0.16
        o = cyl(f"{name}_rip{j}", 1.0, 0.03, (loc[0], loc[1], z_water + 0.03), Mr, 40)
        inner = None
        o.scale = (0.3, 0.3, 1); o.keyframe_insert("scale", frame=F(tj))
        o.scale = (2.6 * size, 2.6 * size, 1); o.keyframe_insert("scale", frame=F(tj + 0.8))
        sets.set_obj_visible(o, tj - 0.04, False); sets.set_obj_visible(o, tj, True); sets.set_obj_visible(o, tj + 0.8, False)
        bpy.context.view_layer.update()
    sfx(t, "splat", 0.8)
    sfx(t + 0.02, "whoosh", 0.4)


def woods2(moon=(-26, 80, 34), clear_x=None):
    """woods_night with the trees kept off a stream (|x - stream_x(y)| < clear_x)."""
    bg = world((0.10, 0.14, 0.34), 1.0)
    light("moonlight", "SUN", (0, 0, 50), 2.4, (0.7, 0.78, 1.0), 2, rot=(55, 0, 200))
    light("moonfill", "SUN", (0, 0, 50), 1.3, (0.55, 0.6, 1.0), 2, rot=(60, 0, 20))
    # shadowless fill (Derek Nov 23: shirts went black when people walked into tree shadow and looked recoloured)
    f = bpy.data.objects.get("moonfill")
    if f is not None:
        f.data.use_shadow = False
    box("woods_ground", (160, 160, 0.4), (0, 0, -0.2), mat("woods_ground", hexc("#3b6a4b"), 0.95), 0)
    sphere("moon", 7, moon, mat("moon", hexc("#fff6d8"), 0.5, emit=hexc("#fff6d8"), estr=6.0), seg=32)
    rnd = random.Random(11)
    Mt = mat("pine_n", hexc("#2b5a40"), 0.9)
    Mk = mat("trunk_n", hexc("#3a2a1e"), 0.9)
    for i in range(34):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(9, 40)
        x, y = math.cos(a) * r, math.sin(a) * r + 8
        if abs(x) < 5 and y < 6:
            continue
        if clear_x and abs(x - stream_x(y)) < clear_x:
            continue
        s = rnd.uniform(0.9, 1.5)
        cyl(f"wt{i}", 0.45 * s, 3 * s, (x, y, 1.5 * s), Mk, 10)
        for j, (rr, z) in enumerate(((2.8, 3.8), (2.2, 5.6), (1.4, 7.2))):
            cyl(f"wp{i}_{j}", rr * s, 1.8 * s, (x, y, z * s), Mt, 10)
    return bg
