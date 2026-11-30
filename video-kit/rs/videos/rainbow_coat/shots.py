"""rainbow_coat (Sun Nov 29): "In this town, some cats are born with a rainbow coat."
Real game facts: Config.RainbowChanceNet = 0.015 (a stray is rolled rainbow when it spawns, 1.5%). The game's rainbow
(Effects/Rainbow.luau) flows six hues nose to tail, one lap every 3 s, and leaves eyes, nose and props alone.
Hero: Mage Cat (Epic, Castle). Montage: Fennec, Camel (Desert), Jester, Rogue (Castle), Glyph, Torch (Ruins).
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
from rbx.v4b import *
import math, random, colorsys
from mathutils import Vector

V = Video(__file__)
story.bind(V)

HERO = "Mage"
HUES = [(255, 72, 88), (255, 150, 48), (255, 222, 60), (84, 214, 112), (72, 182, 255), (168, 108, 255)]
HUES = [hexc("#%02x%02x%02x" % h) for h in HUES]
COAT = {"Head": 0.0, "EarL": 0.0, "EarR": 0.0, "LegF1": 0.25, "LegF2": 0.25, "Body": 0.4, "LegB1": 0.6, "LegB2": 0.6,
        "Tail": 0.8}
RAINBOW = (1.0, 0.55, 0.9)


def hue_at(p):
    p = p % 1.0 * len(HUES)
    i = int(p); f = p - i
    a, b = HUES[i % len(HUES)], HUES[(i + 1) % len(HUES)]
    return tuple(a[k] * (1 - f) + b[k] * f for k in range(3))


def rainbow(rig, t0, t1, step=2):
    """The game's flowing rainbow on the coat pieces: one lap every 3 s, nose to tail; eyes and props untouched."""
    for name, c in rig.p.items():
        if name not in COAT or c.type != "MESH":
            continue
        m = bpy.data.materials.new(f"rb_{rig.root.name}_{name}"); m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Roughness"].default_value = 0.4
        c.data = c.data.copy(); c.data.materials.clear(); c.data.materials.append(m)
        for poly in c.data.polygons:
            poly.material_index = 0
        f0, f1 = F(t0), F(t1)
        for f in range(f0, f1 + 1, step):
            col = hue_at(f / 30.0 / 3.0 + COAT[name])
            b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Base Color"].keyframe_insert("default_value", frame=f)
            b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Color"].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Strength"].default_value = 0.2
    return rig


def rb_cat(loc, look, t0, t1, body="sit", s=1.35, glow=True):
    c = cat(HERO, loc, look=look, body=body, s=s)
    rainbow(c, t0, t1)
    if glow:
        aura(c, (1.0, 1.0, 1.0), t0 + 0.01, r=1.4, power=220)
    return c


def trail(name, loc, t0, t1, every=0.18, seed=0):
    k, t = 0, t0
    while t < t1:
        sparkle(f"{name}{k}", (loc[0], loc[1], 0.8), t, hue_at(k / 6.0), 6, seed + k, 0.8)
        t += every; k += 1


def me_net(t0, t1, expr="determined", loc=(0, -4, 0), look=(0, 8, 0), pose="ready"):
    M = me(t0, t1, expr)
    stand(M, t0, loc, look)
    hold_net(M, t0, 3, 0.8, pose)
    return M


# Nov 30 (Derek): richer worlds that set the tone. The shots now stand inside the game's own zone sets
# (CatCafe_<Zone>_Set from the repo generators) in bright day light with clouds and a few townsfolk about.
STAGES = {"Castle": (18, 78), "Desert": (8, 96), "Ruins": (-22, 12)}
SKY_TOP, SKY_LOW = (0.02, 0.13, 0.78), (0.16, 0.46, 1.0)


def zone(name, townsfolk=True, t=(0, 99)):
    sx, sy = STAGES[name]
    W.sky(1.0, SKY_TOP, SKY_LOW)
    W.sun(4.3, rot=(48, 0, 32))
    f = light("fill", "SUN", (0, 0, 50), 1.1, (0.85, 0.9, 1.0), 2, rot=(60, 0, 210)); f.data.use_shadow = False
    z = cb.place(f"CatCafe_{name}_Set", (-sx, -sy, 0), 0)
    for nm, c in z.p.items():
        if any(k in nm for k in ("Barrier", "Invisible", "Snowfall", "Glass", "Hitbox", "Trigger")):
            c.hide_render = True
    bpy.context.view_layer.update()
    for nm, c in z.p.items():   # clear small props off the stage so nothing blocks the action
        if c.type != "MESH":
            continue
        bb = [c.matrix_world @ Vector(v) for v in c.bound_box]
        cx = sum(p.x for p in bb) / 8; cy = sum(p.y for p in bb) / 8
        h = max(p.z for p in bb); span = max(max(p.x for p in bb) - min(p.x for p in bb), max(p.y for p in bb) - min(p.y for p in bb))
        if abs(cx) < 8 and abs(cy) < 10 and h < 9 and span < 14 and h > 0.3:
            c.hide_render = True
    try:
        bpy.context.scene.view_settings.look = "AgX - Punchy"
        bpy.context.scene.view_settings.exposure = 0.4
    except TypeError:
        pass
    W.cloud_field("cl", (0, 0, 85), (260, 260, 10), n=12, seed=7, scale=(4, 8))
    if townsfolk:
        spots = [(-11, 17, 160), (-14, 22, 200), (12, 19, 200), (15, 24, 150), (-12, -16, 20), (13, -18, -20)]
        for i, (x, y, r) in enumerate(spots):
            k = story.townie(i + 2, t[0], t[1], "smile" if i % 2 else "neutral")
            k.pose(t[0], loc=(x, y, 0), rot=r)
            k.idle(0.8)


def desert(**kw):
    zone("Desert", **kw)


def castle(**kw):
    zone("Castle", **kw)


def ruins(**kw):
    zone("Ruins", **kw)


def catch_beat(t0, t1, set_fn, coat, expr="determined", cnt=None, cnt_at=None):
    set_fn()
    M = me_net(t0, t1, expr, loc=(0, -3.5, 0), look=(0, 8, 0))
    tc = t0 + 0.22
    c, spot = swing_catch(M, tc, coat, look=(0, 30, 0), name="c" + coat)
    if cnt:
        label("n" + coat, cnt, (0, 2, 7.2), 1.0, (1, 1, 1), 160, t_on=cnt_at or tc + 0.3)
    cam = Cam()
    cam.push(t0, t1, (spot[0] * 0.5, spot[1] * 0.5 - 1.5, 2.2), 12, 10, yaw=160, pitch=12, lens=24, yaw1=170)
    cam.crash(tc, 24, 28, 0.08)
    cam.handheld(1.0)


# ================================================================== HOOK
@S(1, 0, 6, "In this town, some cats: the rainbow Mage cat close, bands flowing, sparkles")
def s01(t0, t1):
    castle()
    c = rb_cat((0, 0, 0), (0, -20, 0), t0, t1 + 0.5, s=1.6, glow=False)
    trail("h", (0, 0, 0), t0, t1, 0.15)
    cb.wag(c, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.0), 8, 6, yaw=-14, pitch=6, lens=30, yaw1=0)
    cam.crash(t0 + 0.05, 30, 36, 0.12)
    cam.handheld(0.8)
    sfx(t0, "sparkle", 0.8); sfx(t0 + 0.1, "rise", 0.5)


@S(2, 6, 11, "born with a rainbow coat: Me close up, mouth open, rainbow light on the face")
def s02(t0, t1):
    castle()
    M = me(t0, t1, "gasp")
    stand(M, t0, (0, 0, 0), (0, -20, 0))
    for i, hc in enumerate(HUES[::2]):
        light(f"rbl{i}", "POINT", (-2 + i * 2, -3, 4), 250, hc, 1)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 4.6), 7, 5.5, yaw=0, pitch=2, lens=30)
    cam.crash(t0 + 0.05, 30, 36, 0.1)
    cam.handheld(0.7)
    sfx(t0, "gasp", 0.5)


@S(3, 11, 15, "Almost none of them: a crowd of plain cats, wide")
def s03(t0, t1):
    castle()
    rnd = random.Random(4)
    coats = ["Fennec", "Camel", "Jester", "Rogue", "Glyph", "Torch"] * 2
    for i, ct in enumerate(coats):
        x = -9 + (i % 6) * 3.6; y = (i // 6) * 3.4 + rnd.uniform(-0.5, 0.5)
        c = cat(ct, (x, y, 0), look=(x * 0.3, -20, 0)); cb.wag(c, t0, t1, 0.5 + 0.05 * i, 20)
    cam = Cam()
    cam.push(t0, t1, (0, 1.5, 1.6), 22, 18, yaw=0, pitch=12, lens=24)
    cam.handheld(0.5)


@S(4, 15, 21, "Only one and a half percent!: 1.5% pops over the crowd")
def s04(t0, t1):
    castle()
    coats = ["Fennec", "Camel", "Jester", "Rogue", "Glyph", "Torch"] * 2
    for i, ct in enumerate(coats):
        x = -9 + (i % 6) * 3.6; y = (i // 6) * 3.4
        cat(ct, (x, y, 0), look=(x * 0.3, -20, 0))
    label("pct", "1.5%", (0, 0, 6.0), 2.2, GOLD, 0, t_on=V.w(16))
    cam = Cam()
    cam.push(t0, t1, (0, 1.5, 3.2), 20, 17, yaw=0, pitch=8, lens=24)
    cam.crash(V.w(16), 24, 28, 0.1)
    cam.handheld(0.6)
    sfx(V.w(16), "ding", 0.6)


# ================================================================== MONTAGE
@S(5, 21, 30, "I'd caught hundreds of cats and never seen one: Me scoops a Fennec, counter 247")
def s05(t0, t1):
    catch_beat(t0, t1, desert, "Fennec", cnt="247")


@S(6, 30, 32, "Desert cats: swing on a Camel cat in the sand")
def s06(t0, t1):
    catch_beat(t0, t1, desert, "Camel", cnt="248", cnt_at=t0 + 0.5)


@S(7, 32, 34, "Castle cats: swing on the Jester by the castle wall")
def s07(t0, t1):
    catch_beat(t0, t1, castle, "Jester", cnt="249", cnt_at=t0 + 0.5)


@S(8, 34, 36, "Ruins cats: swing on the Torch cat among the columns")
def s08(t0, t1):
    catch_beat(t0, t1, ruins, "Torch", cnt="250", cnt_at=t0 + 0.5)


@S(9, 36, 38, "All normal: Me bored, net over the shoulder, sighs")
def s09(t0, t1):
    ruins()
    M = me_net(t0, t1, "bored", loc=(0, 0, 0), look=(0, -20, 0), pose="low")
    cam = Cam()
    cam.push(t0, t1, (0, 0, 4.2), 8, 7, yaw=-10, pitch=4, lens=30)
    cam.handheld(0.4)


# ================================================================== THE RAINBOW
@S(10, 38, 45, "Then I heard sparkles right behind me: Me in front, the rainbow cat strolls past behind")
def s10(t0, t1):
    castle()
    M = me_net(t0, t1, "bored", loc=(3.0, -4, 0), look=(0, -20, 0), pose="low")
    c = rb_cat((-9, 3, 0), (9, 3, 0), t0, t1 + 0.5, body="walk")
    stroll(c, t0, t1, (-9, 3, 0), (6, 3, 0), 0.16, 26)
    k, t = 0, t0
    while t < t1:
        sparkle(f"tr{k}", (-9 + 15 * (t - t0) / (t1 - t0), 3, 0.8), t, hue_at(k / 6.0), 6, k, 0.8)
        t += 0.2; k += 1
    M.face(V.w(41), "confused")
    cam = Cam()
    cam.push(t0, t1, (0.5, -1, 2.6), 15, 13, yaw=-8, pitch=6, lens=26)
    cam.handheld(0.5)
    sfx(V.w(41), "sparkle", 0.8)


@S(11, 45, 52, "I turned around, and there it was!: Me spins, gasps; the rainbow cat sits there")
def s11(t0, t1):
    castle()
    M = me_net(t0, t1, "confused", loc=(0, -4, 0), look=(0, -20, 0), pose="low")
    tt = V.w(46)
    M.pose(tt, rot=math.degrees(M.root.rotation_euler[2]))
    M.pose(tt + 0.25, rot=yaw_to((0, -4, 0), (0, 4, 0)))
    M.face(V.w(49), "gasp")
    c = rb_cat((0, 2.2, 0), (0, -4, 0), t0, t1 + 0.5)
    cb.wag(c, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0, -0.8, 2.2), 15, 12, yaw=70, pitch=8, lens=26, yaw1=60)
    cam.crash(V.w(49), 26, 32, 0.1)
    cam.handheld(0.8)
    sfx(tt, "whoosh", 0.6); sfx(V.w(49), "gasp", 0.5)


@S(12, 52, 60, "A Mage cat, glowing every colour at once: orbit the rainbow cat, bands flowing")
def s12(t0, t1):
    castle()
    c = rb_cat((0, 0, 0), (0, -20, 0), t0, t1 + 0.5, s=1.6, glow=False)
    cb.wag(c, t0, t1, 0.45, 22)
    trail("o", (0, 0, 0), t0, t1, 0.15, 5)
    label("rb", "RAINBOW", (0, 0, 4.3), 0.6, RAINBOW, 0, t_on=V.w(55))
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.2), 8, 7, yaw=-35, pitch=10, lens=28, yaw1=25)
    cam.handheld(0.5)
    sfx(V.w(55), "sparkle", 0.7)


@S(13, 60, 63, "Swoosh! Caught it!: the swing and scoop on the rainbow cat")
def s13(t0, t1):
    castle()
    M = me_net(t0, t1, "determined", loc=(0, -3.5, 0), look=(0, 8, 0))
    tc = V.w(60) + 0.3
    spot = swing_poses(M, tc)
    c = rb_cat(spot, (0, -10, 0), t0, t1 + 0.5)
    scoop(M, c, tc, spot, RAINBOW, "rbc", "RAINBOW", 160)
    root = bpy.data.objects.get("_bag_" + HERO)
    if root:
        kids = {}
        for ch in root.children_recursive:
            for key in COAT:
                if ch.name.split(".")[0].endswith("_" + key):
                    kids[key] = ch
        rainbow(cb.Rig(root, kids, "bag"), t0, t1 + 0.5)
    cam = Cam()
    cam.push(t0, t1, (spot[0] * 0.5, spot[1] * 0.5 - 1.5, 2.2), 12, 10, yaw=160, pitch=12, lens=24, yaw1=170)
    cam.crash(tc, 24, 30, 0.1)
    cam.handheld(1.2)


@S(14, 63, None, "Would you have spotted it?: Me holds up the net, the rainbow cat in the bag, a question mark")
def s14(t0, t1):
    castle()
    M = me_net(t0, t1, "joy", loc=(0, -2, 0), look=(0, -20, 0), pose="show")
    mini = bag_cat(M, HERO)
    rainbow(mini, t0, t1 + 0.5)
    aura(mini, (1, 1, 1), t0 + 0.01, r=1.0, z=0.8, power=200)
    label("q", "?", (-2.0, -2, 7.6), 1.6, GOLD, 0, t_on=V.w(66))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 4.0), 13, 11, yaw=-8, pitch=4, lens=26, yaw1=6)
    cam.handheld(0.7)
    sfx(V.w(66), "ding", 0.5)
