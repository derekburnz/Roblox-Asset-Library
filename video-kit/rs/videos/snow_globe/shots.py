"""snow_globe (Christmas, Nov 27 teaser and Nov 28 launch share this render; the day line is on the end card).
"In this town, one giant snow globe has a whole village inside it!"
Real game facts: Snowglobe Village is the Christmas area inside the giant snow globe portal in Town Square
(CatCafe_Snowglobe_Portal); inside: cottages, snowy pines, a frozen pond, a field of glowing Snowflakes to pick up,
a lit tree on the square; eight Christmas cats. The cats are shown ONLY as dark shapes (silhouette()).
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
from rbx.v4b import *
import math, random

V = Video(__file__)
story.bind(V)

NIGHT = (0.05, 0.07, 0.2)
XMAS = ["Gingerbread", "Snowball", "CandyCane", "Tinsel", "Jingle", "Mistletoe", "SugarPlum", "StarTopper"]
GLOBE_C = (0, 4.0, 10.8)        # the portal globe's middle (Blender), radius 8
SQ = (0.0, 4.0)                 # the village square inside


def snow(name, center, rx, ry, t0, t1, n=140, top=14, seed=1, size=0.07):
    """Falling flakes: small white balls drifting down over the shot."""
    rnd = random.Random(seed)
    m = mat("flake", (1, 1, 1), 0.4, emit=(0.9, 0.95, 1.0), estr=0.6)
    for i in range(n):
        x = center[0] + rnd.uniform(-rx, rx); y = center[1] + rnd.uniform(-ry, ry)
        z0 = rnd.uniform(0.5, top); fall = rnd.uniform(1.2, 2.4) * (t1 - t0 + 0.5)
        s = sphere(f"{name}{i}", size * rnd.uniform(0.7, 1.4), (x, y, z0), m, seg=6)
        s.location = (x, y, z0); s.keyframe_insert("location", frame=F(t0))
        s.location = (x + rnd.uniform(-0.6, 0.6), y, z0 - fall); s.keyframe_insert("location", frame=F(t1 + 0.1))
        for fc in s.animation_data.action.fcurves if hasattr(s.animation_data.action, "fcurves") else []:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def town_night(glow=1.0):
    """Town Square at night: snowy cobbles, lamps, pines and the giant globe portal."""
    bg = world(NIGHT, 0.55)
    moon = light("moon", "SUN", (0, 0, 50), 1.6, (0.7, 0.78, 1.0), 2, rot=(55, 0, 200))
    fill = light("fill", "SUN", (0, 0, 50), 0.9, (1.0, 1.0, 1.0), 2, rot=(60, 0, 20)); fill.data.use_shadow = False
    box("sq_ground", (140, 140, 0.4), (0, 0, -0.2), mat("sq_snow", hexc("#e8eef8"), 0.9), 0)
    box("sq_path", (12, 60, 0.42), (0, -30, -0.18), mat("sq_cobble", hexc("#8c8796"), 0.9), 0)
    g = cb.place("CatCafe_Snowglobe_Portal", (0, 0, 0), 0, skip_glass=False)
    gm = mat("globe_glass", hexc("#cfe6ff"), 0.05, emit=hexc("#9fc8ff"), estr=0.6, alpha=0.5)
    for nm, c in g.p.items():
        if nm.endswith("Glass") and c.type == "MESH":
            c.data = c.data.copy(); c.data.materials.clear(); c.data.materials.append(gm)
        if nm.endswith("Screen") or "Barrier" in nm:
            c.hide_render = True
    label("sign", "SNOWGLOBE VILLAGE", (0, -5.6, 12.4), 0.7, (1, 1, 1), 0, estr=1.2, pop=False)
    inner = light("globe_in", "POINT", (0, 4.0, 9.0), 1800 * glow, (1.0, 0.82, 0.55), 3)
    light("portal_glow", "POINT", (0, -4.5, 4.0), 700 * glow, (0.6, 0.85, 1.0), 2)
    for i, x in enumerate((-9.0, 9.0)):
        cb.place("CatCafe_Alley_StreetLamp", (x, -10.0, 0), 0)
        light(f"lamp{i}", "POINT", (x, -10.6, 8.6), 600, (1.0, 0.8, 0.5), 0.6)
    pine_ring((0, 4), 20, 34, 16, seed=3)
    return inner


def pine_ring(c, r0, r1, n, seed=1, skip_front=True):
    rnd = random.Random(seed)
    Mt = mat("pine_x", hexc("#2b5a40"), 0.9); Ms = mat("pine_snow", hexc("#f2f6ff"), 0.8); Mk = mat("trunk_x", hexc("#3a2a1e"), 0.9)
    for i in range(n):
        a = rnd.uniform(0, math.tau); r = rnd.uniform(r0, r1)
        x, y = c[0] + math.cos(a) * r, c[1] + math.sin(a) * r
        if skip_front and y < c[1] - 4 and abs(x) < 16:
            continue
        s = rnd.uniform(1.0, 1.6)
        cyl(f"pt{seed}_{i}", 0.45 * s, 3 * s, (x, y, 1.5 * s), Mk, 10)
        for j, (rr, z) in enumerate(((2.8, 3.8), (2.2, 5.6), (1.4, 7.2))):
            cyl(f"pp{seed}_{i}_{j}", rr * s, 1.8 * s, (x, y, z * s), Mt, 10)
            cyl(f"ps{seed}_{i}_{j}", rr * s * 0.75, 0.35 * s, (x, y, (z + 0.95) * s), Ms, 10)


def village(lights=1.0):
    """Inside the globe: the Snowglobe Village set at night (Blender axes, the square round (0, 4))."""
    bg = world(NIGHT, 0.6)
    light("v_moon", "SUN", (0, 0, 50), 1.5, (0.7, 0.78, 1.0), 2, rot=(55, 0, 200))
    f = light("v_fill", "SUN", (0, 0, 50), 1.0, (1.0, 1.0, 1.0), 2, rot=(60, 0, 20)); f.data.use_shadow = False
    vs = cb.place("CatCafe_Snowglobe_Set", (0, 0, 0), 0)
    for nm, c in vs.p.items():
        if "Barrier" in nm or "Snowfall" in nm:
            c.hide_render = True
    light("v_tree", "POINT", (SQ[0], SQ[1], 10), 2500 * lights, (1.0, 0.8, 0.5), 4)
    for i, (x, y) in enumerate(((-46, -16), (-14, 46), (14, 47), (46, 2))):
        light(f"v_cot{i}", "POINT", (x, y, 4), 500 * lights, (1.0, 0.75, 0.45), 2)
    return bg


def shade(coat, loc, look, eyes_at=None, s=1.35, glow=(0.85, 0.92, 1.0)):
    """A Christmas cat as a dark shape only (no colours before you meet it in the game)."""
    c = cat(coat, loc, look=look, s=s)
    silhouette(c, eyes=eyes_at is not None, antlers=glow, antler_str=2.2)
    if eyes_at is not None:
        for e in ("Eye1", "Eye2"):
            p = c.p.get(e)
            if p:
                sets.set_obj_visible(p, eyes_at - 0.04, False); sets.set_obj_visible(p, eyes_at, True)
    return c


def me_at_glass(t0, t1, expr="gasp", loc=(0, -11.5, 0)):
    M = me(t0, t1, expr)
    stand(M, t0, loc, (GLOBE_C[0], GLOBE_C[1], 0))
    return M


# ================================================================== HOOK
@S(1, 0, 4, "In this town, one: the giant glowing snow globe in the night square, snow falling, crash push")
def s01(t0, t1):
    town_night()
    snow("f1", (0, -6), 22, 14, t0, t1, seed=1)
    cam = Cam()
    cam.push(t0, t1, (0, 4, 12), 38, 30, yaw=-12, pitch=14, lens=24, yaw1=-4)
    cam.crash(t0 + 0.05, 24, 30, 0.12)
    cam.handheld(1.0)
    sfx(t0, "rise", 0.6); sfx(t0 + 0.1, "sparkle", 0.6)


@S(2, 4, 9, "giant snow globe has a: through the glass, the tiny lit village inside")
def s02(t0, t1):
    village()
    snow("f2", SQ, 26, 20, t0, t1, n=120, top=18, seed=2, size=0.12)
    cam = Cam()
    cam.push(t0, t1, (SQ[0], SQ[1], 6), 48, 38, yaw=8, pitch=22, lens=26, yaw1=-2)
    cam.handheld(0.6)
    sfx(t0, "whoosh", 0.5)


@S(3, 9, 13, "whole village inside it!: Me close up, gasping, the glow on the face")
def s03(t0, t1):
    town_night()
    M = me(t0, t1, "gasp")
    stand(M, t0, (0, -14, 0), (0, -30, 0))
    light("faceglow", "POINT", (0, -18, 5), 400, (1.0, 0.85, 0.6), 1)
    cam = Cam()
    cam.push(t0, t1, (0, -14, 4.6), 7, 5.5, yaw=0, pitch=2, lens=30)
    cam.crash(t0 + 0.05, 30, 36, 0.1)
    cam.handheld(0.7)
    sfx(t0, "gasp", 0.5)


@S(4, 13, 22, "It sits right in the middle of the square: wide, players walk past the giant globe")
def s04(t0, t1):
    town_night()
    snow("f4", (0, -10), 30, 18, t0, t1, n=120, seed=4)
    for i, (p0, p1) in enumerate((((-24, -18, 0), (-6, -20, 0)), ((22, -22, 0), (8, -16, 0)))):
        k = townie(i + 2, t0, t1, "happy")
        stroll_ch = k.walk(t0, t1, p0, p1, rate=2.2)
    M = me_at_glass(t0, t1, "happy", loc=(-3, -13, 0))
    cam = Cam()
    cam.push(t0, t1, (0, 0, 8), 52, 46, yaw=-18, pitch=10, lens=24, yaw1=-10)
    cam.handheld(0.5)
    sfx(t0, "footsteps", 0.4)


@S(5, 22, 27, "and it glows at night: the globe lights up brighter, a pulse")
def s05(t0, t1):
    inner = town_night(glow=0.3)
    tg = V.w(24)
    inner.data.keyframe_insert("energy", frame=F(tg - 0.05))
    inner.data.energy = 3600; inner.data.keyframe_insert("energy", frame=F(tg + 0.3))
    snow("f5", (0, -6), 22, 14, t0, t1, n=100, seed=5)
    cam = Cam()
    cam.push(t0, t1, (0, 4, 13), 30, 26, yaw=150, pitch=16, lens=24, yaw1=160)
    cam.handheld(0.5)
    sfx(tg, "sparkle", 0.7)


@S(6, 27, 34, "I pressed my face on the glass: Me steps up, hands up on the glass, leaning in")
def s06(t0, t1):
    town_night()
    M = me(t0, t1, "gasp")
    M.walk(t0, t0 + 0.4, (0, -12.5, 0), (0, -9.6, 0), rate=2.6)
    M.pose(t0 + 0.45, armL=(150, 10), armR=(150, -10))
    cam = Cam()
    cam.push(t0, t1, (0, -9.6, 4.4), 9, 7.5, yaw=-60, pitch=6, lens=28, yaw1=-70)
    cam.handheld(0.6)
    sfx(t0 + 0.45, "thud", 0.4)


# ================================================================== INSIDE
@S(7, 34, 36, "Tiny houses: a cottage with lit windows, snow on the roof")
def s07(t0, t1):
    village()
    snow("f7", (14, 40), 14, 10, t0, t1, n=90, top=14, seed=7, size=0.1)
    cam = Cam()
    cam.push(t0, t1, (14, 47, 5), 24, 20, yaw=-8, pitch=8, lens=26, yaw1=4)
    cam.handheld(0.5)
    sfx(t0, "sparkle", 0.4)


@S(8, 36, 38, "Snowy trees: the pines along the glass, snow falling")
def s08(t0, t1):
    village()
    snow("f8", (-30, -36), 16, 12, t0, t1, n=90, top=16, seed=8, size=0.1)
    cam = Cam()
    cam.push(t0, t1, (-32, -42, 7), 20, 16, yaw=-30, pitch=4, lens=26, yaw1=-40)
    cam.handheld(0.5)


@S(9, 38, 41, "A frozen pond: the pond with the snowman and sled")
def s09(t0, t1):
    village()
    cam = Cam()
    cam.push(t0, t1, (POND_X, POND_Y, 1.5), 26, 22, yaw=-30, pitch=18, lens=26, yaw1=-20)
    cam.handheld(0.5)


POND_X, POND_Y = 32.0, -22.0     # the set POND (Blender axes)


@S(10, 41, 47, "Glowing snowflakes all over the ground: the pale blue patch dotted with glowing flakes")
def s10(t0, t1):
    village()
    rnd = random.Random(10)
    for i in range(9):
        x = 36 + rnd.uniform(-10, 10); y = 24 + rnd.uniform(-8, 8)
        cb.place("CatCafe_Snowglobe_Snowflake", (x, y, 0.05), rnd.uniform(0, 360))
        light(f"fl{i}", "POINT", (x, y, 1.4), 120, (0.6, 0.85, 1.0), 0.5)
    cam = Cam()
    cam.push(t0, t1, (36, 24, 1.0), 20, 15, yaw=-20, pitch=20, lens=26, yaw1=-8)
    cam.handheld(0.5)
    sfx(t0, "sparkle", 0.6)


# ================================================================== THE SHAPES
@S(11, 47, 50, "Then something moved: a dark shape darts between the pines")
def s11(t0, t1):
    village()
    c = shade("Jingle", (-8, -30, 0), look=(8, -30, 0))
    stroll(c, t0 + 0.1, t1, (-8, -30, 0), (8, -31, 0), 0.08, 36)
    cam = Cam()
    cam.push(t0, t1, (0, -30, 1.2), 14, 12, yaw=0, pitch=4, lens=28)
    cam.handheld(0.9)
    sfx(t0 + 0.1, "whoosh", 0.6)


@S(12, 50, 56, "Eight cats nobody has ever caught!: eight dark shapes in a row by the lit tree, 0/8 above")
def s12(t0, t1):
    village()
    for i, coat in enumerate(XMAS):
        x = -10.5 + i * 3.0
        shade(coat, (x, SQ[1] - 12, 0), look=(x, -40, 0))
    label("cnt", "0/8", (0, SQ[1] - 14, 4.4), 1.4, (1, 1, 1), 0, t_on=V.w(51))
    cam = Cam()
    cam.push(t0, t1, (0, SQ[1] - 12, 2.2), 26, 22, yaw=0, pitch=8, lens=26)
    cam.handheld(0.6)
    sfx(V.w(50), "rise", 0.5); sfx(V.w(51), "ding", 0.5)


@S(13, 56, 62, "I could only see their shadows: dolly along the dark shapes, close")
def s13(t0, t1):
    village()
    for i, coat in enumerate(XMAS):
        x = -10.5 + i * 3.0
        shade(coat, (x, SQ[1] - 12, 0), look=(x, -40, 0))
    cam = Cam()
    cam.push(t0, t1, (-4, SQ[1] - 12, 1.4), 9, 8, yaw=-25, pitch=4, lens=30, yaw1=20)
    cam.handheld(0.5)


@S(14, 62, 69, "One of them looked right at me: one shape turns, its eyes glint, crash zoom")
def s14(t0, t1):
    village()
    tl = V.w(65)
    c = shade("StarTopper", (0, SQ[1] - 12, 0), look=(-6, -12, 0), eyes_at=tl, s=1.5)
    turn_to(c, tl - 0.1, (0, -40, 0), 0.25)
    cam = Cam()
    cam.push(t0, t1, (0, SQ[1] - 12, 1.6), 7, 5.5, yaw=0, pitch=4, lens=32)
    cam.crash(tl, 32, 40, 0.1)
    cam.handheld(0.8)
    sfx(tl, "sparkle", 0.8); sfx(tl, "gasp", 0.4)


@S(15, 69, None, "Which one would you catch first?: Me at the glowing globe, eight shapes inside, a question mark")
def s15(t0, t1):
    town_night()
    snow("f15", (0, -8), 22, 14, t0, t1, n=100, seed=15)
    M = me_at_glass(t0, t1, "joy", loc=(0, -11.5, 0))
    label("q", "?", (0, -6, 19.5), 2.4, GOLD, 0, t_on=V.w(73))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 9.5), 36, 31, yaw=0, pitch=8, lens=24)
    cam.handheld(0.6)
    sfx(V.w(73), "ding", 0.5)
