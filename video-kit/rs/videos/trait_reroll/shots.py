"""trait_reroll v3: "In this world, every cat can get a trait from the Mystic Pool." Biscuit the plain tabby rolls Mythic.
Catch a Cat Cafe's own models (cats, Mystic Pool, cafe furniture, customers) come in through rbx.catbridge."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
import math, random
from mathutils import Vector

V = Video(__file__)
story.bind(V)

POOL = (-0.9, 0.45, 0.9)        # liquid centre of CatCafe_Camp_Park_MysticPool at the origin
CYAN = cb.hexrgb("#53E0FF")
GREY = cb.hexrgb("#9AA0A6")
GOLD = cb.hexrgb("#F4C430")
PINK = cb.hexrgb("#FF5E7E")
CS = 1.25                        # cat scale in shots (game cats are 2 studs tall, kit people 5.5)


def lin(c):
    return c if isinstance(c, tuple) else cb.hexrgb(c)


# ------------------------------------------------------------------ sets
def park(t0, t1, glow=CYAN, keys=None):
    world((0.62, 0.78, 1.0), 0.55)
    W.sun(3.2, rot=(50, 0, 30))
    g = box("park_grass", (80, 80, 0.4), (0, 0, -0.2), mat("park_grass", hexc("#7cc46a"), 0.9), 0)
    box("park_path", (5, 30, 0.42), (-0.9, -18, -0.19), mat("park_path", hexc("#e6d3a8"), 0.9), 0)
    rnd = random.Random(3)
    for i in range(10):
        a = i / 10 * math.tau
        r = rnd.uniform(24, 32)
        x, y = math.cos(a) * r, math.sin(a) * r + 6
        cyl(f"tree_t{i}", 0.5, 4, (x, y, 2), mat("trunk", hexc("#8a5a32"), 0.8))
        sphere(f"tree_c{i}", rnd.uniform(2.6, 3.4), (x, y, 5.6), mat("leaf", hexc("#4f9e4a"), 0.8))
    pool = cb.place("CatCafe_Camp_Park_MysticPool")
    e = cb.pool_glow(pool, keys or [(t0, glow, 5.0)])
    light("pool_lt", "POINT", (POOL[0], POOL[1] - 1.0, 2.5), 900, glow if not keys else keys[0][1], 2.0)
    return pool, e


def cafe(t0, t1, night=False, tables=True):
    world((0.95, 0.85, 0.75), 0.35)
    box("cafe_floor", (34, 26, 0.4), (0, 2, -0.2), mat("cafe_floor", hexc("#c99a6b"), 0.7), 0)
    box("cafe_wall_b", (34, 0.6, 12), (0, 15, 6), mat("cafe_wall", hexc("#f3dcc4"), 0.9), 0)
    box("cafe_wall_l", (0.6, 26, 12), (-17, 2, 6), mat("cafe_wall2", hexc("#efd2b6"), 0.9), 0)
    box("cafe_trim", (34, 0.7, 1.2), (0, 14.6, 0.6), mat("cafe_trim", hexc("#9a6a46"), 0.6), 0)
    cb.place("CatCafe_Furniture_Counter", (0, 9, 0), 180)
    cb.place("CatCafe_Furniture_EspressoMachine_L2", (-3, 9.5, 3.0), 180)
    cb.place("CatCafe_Furniture_CatTree", (-12, 10, 0), 180)
    for i, (x, y) in enumerate(((-7, -1), (6, -1), (0, -7)) if tables else ()):
        cb.place("CatCafe_Furniture_TableRound", (x, y, 0))
        cb.place("CatCafe_Furniture_Chair", (x + 2.6, y, 0), 90)
        cb.place("CatCafe_Furniture_Chair", (x - 2.6, y, 0), -90)
    light("cafe_key", "AREA", (4, -10, 14), 2600, (1.0, 0.86, 0.68), 14, rot=(35, 0, 15))
    light("cafe_fill", "AREA", (-10, 0, 10), 900, (1.0, 0.9, 0.8), 10, rot=(30, -30, 0))


def street():
    town_scene()


# ------------------------------------------------------------------ cats and FX
def cat(coat, loc, rot=0.0, body="walk", s=CS):
    return cb.cat(coat, loc, rot, body, s)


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
    return s


def splash(name, loc, t, color=CYAN, n=14, seed=0, size=1.0):
    rnd = random.Random(seed)
    c = lin(color)
    Mw = mat("splash" + name, c, 0.2, emit=c, estr=1.2, alpha=0.85)
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        p0 = Vector(loc)
        ob = sphere(f"{name}_d{i}", rnd.uniform(0.18, 0.38) * size, tuple(p0), Mw, seg=10)
        ob.scale = (0.01,) * 3; ob.keyframe_insert("scale", frame=F(t - 0.03)); ob.keyframe_insert("location", frame=F(t - 0.03))
        ob.scale = (1, 1, 1); ob.keyframe_insert("scale", frame=F(t + 0.05))
        ob.location = tuple(p0 + Vector((math.cos(a) * rnd.uniform(1.0, 2.4), math.sin(a) * rnd.uniform(0.6, 1.6),
                                         rnd.uniform(2.0, 4.0))) * size)
        ob.keyframe_insert("location", frame=F(t + 0.3))
        ob.location = tuple(p0 + Vector((math.cos(a) * rnd.uniform(2.0, 3.4), math.sin(a) * rnd.uniform(1.0, 2.2), -0.4)) * size)
        ob.scale = (0.3,) * 3
        ob.keyframe_insert("location", frame=F(t + 0.7)); ob.keyframe_insert("scale", frame=F(t + 0.7))
    ring = cyl(name + "_ring", 0.6, 0.06, loc, mat("ring" + name, c, 0.3, emit=c, estr=2.0, alpha=0.6), 32)
    ring.scale = (0.2, 0.2, 1); ring.keyframe_insert("scale", frame=F(t))
    ring.scale = (4.5, 4.5, 1); ring.keyframe_insert("scale", frame=F(t + 0.6))
    sets.set_obj_visible(ring, t + 0.6, False)
    sfx(t, "splat", 0.8)
    sfx(t + 0.02, "whoosh", 0.4)


def coins(name, origin, t0, t1, every=0.18, seed=0):
    rnd = random.Random(seed)
    Mg = mat("coin_gold", hexc("#f2c14e"), 0.25, metal=0.7, emit=hexc("#f2a81e"), estr=0.6)
    t, i = t0, 0
    while t < t1 - 0.3:
        c = cyl(f"{name}{i}", 0.38, 0.1, origin, Mg, 20, rot=(90, 0, 0))
        sets.set_obj_visible(c, t - 0.02, False); sets.set_obj_visible(c, t, True)
        c.keyframe_insert("location", frame=F(t))
        c.location = (origin[0] + rnd.uniform(-2.5, 2.5), origin[1] + rnd.uniform(-1.5, 0), origin[2] + rnd.uniform(2.5, 4.0))
        c.keyframe_insert("location", frame=F(t + 0.5))
        noise(c, "rotation_euler", 2, 2.0, 4)
        sets.set_obj_visible(c, t + 0.6, False)
        if i % 2 == 0:
            sfx(t, "coin", 0.5)
        t += every; i += 1


def pillar(loc, color, t_on, t1, h=16):
    c = lin(color)
    p = cyl("pillar", 1.3, h, (loc[0], loc[1], loc[2] + h / 2), mat("pillar", c, 0.3, emit=c, estr=4.0, alpha=0.45), 32)
    p.scale = (0.05, 0.05, 1); p.keyframe_insert("scale", frame=F(t_on))
    p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=F(t_on + 0.2))
    noise(p, "scale", 0, 0.06, 5); noise(p, "scale", 1, 0.06, 5)
    sets.set_obj_visible(p, t_on - 0.04, False)
    sets.set_obj_visible(p, t_on, True)
    return p


def laugh_cat(rig, t0, t1, rate=0.22):
    t, i = t0, 0
    x, y, z = rig.root.location
    while t < t1:
        rig.root.location = (x, y, z + (0.35 if i % 2 == 0 else 0)); rig.root.keyframe_insert("location", frame=F(t))
        cb.bend(rig, "Head", [(t, (14 if i % 2 == 0 else -6, 0, 0))])
        t += rate; i += 1


def me(t0, t1, expr="neutral"):
    return story._live(chars.Char("Me", skin="#f1dfc6", shirt="#e46f8a", pants="#3d4a6a", hair="messy",
                                  hair_color="#5a3a22", face="kid"), t0, t1, expr)


# ================================================================== HOOK
@S(1, 0, 8, "HOOK: Biscuit mid-air over the Mystic Pool, about to splash")
def s01(t0, t1):
    pool, e = park(t0, t1)
    b = cat("Tabby", (POOL[0], POOL[1] - 5, 4.5), 0)
    ts = w(7) + 0.05
    cb.move(b.root, [(t0, (POOL[0], POOL[1] - 5, 4.0)), (ts - 0.35, (POOL[0], POOL[1] - 1.5, 3.2)), (ts, (POOL[0], POOL[1], 0.6))])
    b.root.rotation_euler = (math.radians(-20), 0, 0)
    for leg in ("LegF1", "LegF2", "LegB1", "LegB2"):
        cb.bend(b, leg, [(t0, (-40 if "F" in leg else 40, 0, 0))])
    splash("sp1", POOL, ts)
    for c in [b.root] + list(b.p.values()):
        sets.set_obj_visible(c, t0, True)
        sets.set_obj_visible(c, ts + 0.04, False)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1], 2.0), 12, 8.5, yaw=-15, pitch=12, lens=24, yaw1=0)
    cam.crash(ts, 24, 32, 0.08)
    cam.handheld(1.3)
    sfx(t0, "whoosh", 0.7)


@S(2, 8, 18, "...he came out glowing pink! Pool erupts pink, Biscuit bursts out")
def s02(t0, t1):
    tp = w(16)
    pool, e = park(t0, t1, keys=[(t0, CYAN, 5.0), (tp - 0.1, CYAN, 5.0), (tp, PINK, 12.0)])
    b = cat("Tabby", (POOL[0], POOL[1], 0.2), 0)
    cb.move(b.root, [(t0, (POOL[0], POOL[1], -1.2)), (tp - 0.05, (POOL[0], POOL[1], -1.2)),
                     (tp + 0.25, (POOL[0], POOL[1] - 2.5, 3.0)), (tp + 0.55, (POOL[0], POOL[1] - 4.5, 0.0))])
    aura(b, PINK, tp)
    splash("sp2", POOL, tp, PINK, 18, 2)
    confetti("cf2", (POOL[0], POOL[1] - 3, 2), (4, 2, 4), tp + 0.1, 1.2, 50, 2, 8)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 3, 1.8), 10, 7.0, yaw=8, pitch=10, lens=26)
    cam.crash(tp, 26, 36, 0.1)
    cam.handheld(1.2)
    sfx(tp, "sparkle")
    sfx(tp, "rise", 0.6)


# ================================================================== RULE
@S(3, 18, 36, "Rule: cats queue at the Mystic Pool, the Sage cat beside it")
def s03(t0, t1):
    pool, e = park(t0, t1)
    coats = ["Calico", "Siamese", "Tuxedo", "Persian", "Calico"]
    for i, ct in enumerate(coats):
        y = POOL[1] - 6 - i * 2.8
        c = cat(ct, (POOL[0] + (0.6 if i % 2 else -0.6), y, 0), 0, "walk")
        cb.wag(c, t0, t1, 0.5 + i * 0.05, 20)
    cam = Cam()
    cam.orbit(t0, t1, (POOL[0], POOL[1] - 5, 2.0), 22, -40, -10, pitch=22, lens=26, fstop=8)
    cam.handheld(0.8)


@S(4, 36, 43, "Most cats get Common: a Calico pops out grey and shrugs")
def s04(t0, t1):
    tg = w(39)
    pool, e = park(t0, t1, keys=[(t0, CYAN, 5.0), (tg - 0.1, CYAN, 5.0), (tg, GREY, 3.0)])
    c = cat("Calico", (POOL[0], POOL[1] - 4.5, 0), 0, "sit")
    aura(c, GREY, tg, power=120)
    splash("sp4", POOL, tg - 0.3, GREY, 10, 4, 0.8)
    cb.bend(c, "Head", [(tg + 0.3, (0, 0, 0)), (tg + 0.6, (10, 0, 18)), (t1, (12, 0, 20))])
    cb.bend(c, "EarL", [(tg + 0.5, (0, 0, 0)), (tg + 0.8, (0, -30, 0))])
    cb.bend(c, "EarR", [(tg + 0.5, (0, 0, 0)), (tg + 0.8, (0, 30, 0))])
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 4.5, 1.6), 7.5, 5.5, yaw=10, pitch=8, lens=30)
    cam.handheld(1.0)
    sfx(w(40), "crickets", 0.6)


@S(5, 43, 53, "Legendary cats strut down the street, gold glow")
def s05(t0, t1):
    street()
    c = cat("Siamese", (0, -20, 0), 0, "walk", 1.7)
    cb.walk(c, t0, t1, (0, -20, 0), (0, -32, 0), 0.2, 26)
    cb.wag(c, t0, t1, 0.6, 22)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=500)
    for i, (x, rot) in enumerate(((-5, 90), (5, -90), (-6, 80))):
        k = townie(i + 2, t0, t1, "gasp")
        k.pose(t0, loc=(x, -27 - i * 2, 0), rot=rot)
        look_at(k, t0 + 0.2, (0, -26, 2))
    cam = Cam()
    cam.track(c, t0, t1, offset=(2.2, -9.5, 1.2), look_up=1.6, lens=26)
    cam.handheld(1.0)
    sfx(t0, "sparkle", 0.5)
    sfx(t0, "footsteps", 0.5)


# ================================================================== BISCUIT
@S(6, 53, 61, "But my cat was Biscuit. A plain tabby: alone, close up")
def s06(t0, t1):
    cafe(t0, t1)
    b = cat("Tabby", (12, -8, 0), -10, "sit")
    cb.bend(b, "Head", [(t0, (12, 0, 0)), (t1, (16, 0, 6))])
    cb.bend(b, "Tail", [(t0, (0, 0, 0)), (t1, (0, 0, 10))])
    cam = Cam()
    cam.push(t0, t1, (12, -8, 1.6), 9, 4.5, yaw=-10, pitch=6, lens=32)
    cam.crash(w(57), 32, 38, 0.1)
    cam.handheld(0.8)
    sfx(w(57), "aww", 0.5)


@S(7, 61, 68, "Nobody wanted him: customers walk past Biscuit")
def s07(t0, t1):
    cafe(t0, t1)
    b = cat("Tabby", (12, -8, 0), -10, "sit")
    cb.bend(b, "Head", [(t0, (0, 0, -20)), (t1, (10, 0, 25))])
    for i, (nm, x0, x1, d) in enumerate((("A", 4, 20, 0.0), ("B", 2, 18, 0.5), ("C", 21, 5, 0.2))):
        y = -11 - i * 1.6
        c = cb.place(f"CatCafe_NPC_Customer_{nm}", (x0, y, 0), 90 if x1 > x0 else -90)
        cb.move(c.root, [(t0 + d, (x0, y, 0)), (t1, (x1 if d == 0 else x0 + (x1 - x0) * 0.8, y, 0))])
    cam = Cam()
    cam.push(t0, t1, (12, -9, 2.6), 14, 12, yaw=-8, pitch=10, lens=26)
    cam.handheld(0.9)
    sfx(t0, "footsteps", 0.6)


@S(8, 68, 75, "So I carried him to the pool: Biscuit trots up the path")
def s08(t0, t1):
    pool, e = park(t0, t1)
    b = cat("Tabby", (POOL[0], -24, 0), 180)
    cb.walk(b, t0, t1, (POOL[0], -22, 0), (POOL[0], -8, 0), 0.16, 30)
    cb.turn(b.root, [(t0, 180)])
    cam = Cam()
    cam.track(b, t0, t1, offset=(3.5, -7.5, 2.0), look_up=1.2, lens=24)
    cam.handheld(1.1)
    sfx(t0, "footsteps", 0.5)


@S(9, 75, 78, "Splash! Grey. Common.")
def s09(t0, t1):
    tg = w(76)
    pool, e = park(t0, t1, keys=[(t0, CYAN, 6.0), (tg - 0.05, CYAN, 6.0), (tg, GREY, 2.5)])
    b = cat("Tabby", (POOL[0], POOL[1] - 4.5, 0), 0, "sit")
    splash("sp9", POOL, t0 + 0.05, CYAN, 16, 9)
    aura(b, GREY, tg, power=120)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 3, 1.5), 9, 7, yaw=-12, pitch=10, lens=28)
    cam.crash(t0 + 0.05, 28, 34, 0.08)
    cam.handheld(1.3)
    sfx(w(77), "buzzer", 0.4)


@S(10, 78, 81, "Splash! Grey again.")
def s10(t0, t1):
    tg = w(79)
    pool, e = park(t0, t1, keys=[(t0, CYAN, 6.0), (tg - 0.05, CYAN, 6.0), (tg, GREY, 2.5)])
    b = cat("Tabby", (POOL[0], POOL[1] - 4.5, 0), 0, "sit")
    splash("sp10", POOL, t0 + 0.05, CYAN, 16, 10)
    aura(b, GREY, tg, power=120)
    cb.bend(b, "EarL", [(tg + 0.1, (0, 0, 0)), (tg + 0.4, (0, -35, 0))])
    cb.bend(b, "EarR", [(tg + 0.1, (0, 0, 0)), (tg + 0.4, (0, 35, 0))])
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 4.5, 1.4), 6, 4.5, yaw=15, pitch=6, lens=32)
    cam.handheld(1.3)
    sfx(w(80), "buzzer", 0.4)


@S(11, 81, 87, "The other cats laughed at him")
def s11(t0, t1):
    pool, e = park(t0, t1)
    for i, ct in enumerate(("Persian", "Calico", "Tuxedo")):
        c = cat(ct, (POOL[0] - 2.2 + i * 2.2, POOL[1] - 9, 0), 0, "sit")
        laugh_cat(c, t0 + i * 0.05, t1, 0.2 + i * 0.02)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 9, 1.6), 10, 8, yaw=0, pitch=5, lens=28)
    cam.handheld(1.2)
    sfx(w(84), "kids_laugh", 0.7)


@S(12, 87, 92, "I had one roll left: the pool, calm and waiting")
def s12(t0, t1):
    pool, e = park(t0, t1)
    b = cat("Tabby", (POOL[0], POOL[1] - 4.8, 0), 180, "sit")
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1], 2.5), 16, 11, yaw=200, pitch=14, lens=30, look=(POOL[0], POOL[1], 1.6))
    cam.handheld(0.7)
    sfx(w(89), "ding", 0.4)


@S(13, 92, 96, "Biscuit looked at me: POV, Biscuit looks up")
def s13(t0, t1):
    pool, e = park(t0, t1)
    b = cat("Tabby", (POOL[0], POOL[1] - 5, 0), 0, "sit")
    cb.bend(b, "Head", [(t0, (0, 0, 0)), (t0 + 0.3, (-22, 0, 0)), (t1, (-24, 0, -6))])
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 5, 1.6), 5.0, 4.0, yaw=0, pitch=38, lens=32)
    cam.handheld(0.6)
    sfx(t0 + 0.3, "meow", 0.6)


@S(14, 96, 100, "I looked at Biscuit: over the shoulder, Me looks down")
def s14(t0, t1):
    pool, e = park(t0, t1)
    b = cat("Tabby", (POOL[0], POOL[1] - 5, 0), 0, "sit")
    M = me(t0, t1, "determined")
    M.pose(t0, loc=(POOL[0] + 0.3, POOL[1] - 8, 0), rot=180, head=(0, 22, 0))
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 5.5, 1.2), 9, 7.5, yaw=200, pitch=30, lens=30)
    cam.handheld(0.6)


@S(15, 100, 105, "Splash! The water went quiet")
def s15(t0, t1):
    tq = w(102)
    pool, e = park(t0, t1, keys=[(t0, CYAN, 6.0), (tq, CYAN, 6.0), (tq + 0.5, (0.02, 0.03, 0.08), 0.4)])
    splash("sp15", POOL, t0 + 0.05, CYAN, 18, 15)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1], 1.0), 9, 6.5, yaw=-6, pitch=24, lens=28)
    cam.handheld(0.4)
    sfx(tq + 0.3, "crickets", 0.5)


@S(16, 105, 109, "Then it turned pink: pillar of pink light")
def s16(t0, t1):
    tp = w(108)
    pool, e = park(t0, t1, keys=[(t0, (0.02, 0.03, 0.08), 0.4), (tp - 0.2, PINK, 4.0), (tp, PINK, 16.0)])
    pillar(POOL, PINK, tp - 0.1, t1)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1], 3.0), 16, 12, yaw=-10, pitch=8, lens=24, pitch1=16)
    cam.crash(tp, 24, 30, 0.1)
    cam.handheld(1.0)
    sfx(tp - 0.2, "rise")


@S(17, 109, 116, "Mythic! 4.9%: Biscuit rises in the pink light, confetti")
def s17(t0, t1):
    pool, e = park(t0, t1, keys=[(t0, PINK, 14.0)])
    pillar(POOL, PINK, t0, t1)
    b = cat("Tabby", (POOL[0], POOL[1], 0.6), 0)
    cb.move(b.root, [(t0, (POOL[0], POOL[1], 0.4)), (t0 + 0.6, (POOL[0], POOL[1], 3.6)), (t1, (POOL[0], POOL[1], 4.0))])
    aura(b, PINK, t0 + 0.02, r=2.1, power=700)
    cb.wag(b, t0, t1, 0.35, 30)
    confetti("cf17", (POOL[0], POOL[1] - 2, 5), (6, 3, 4), t0 + 0.1, 1.6, 70, 17, 10)
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1], 4.0), 11, 7.5, yaw=8, pitch=4, lens=26)
    cam.crash(t0 + 0.05, 26, 34, 0.1)
    cam.handheld(1.4)
    sfx(t0, "cheer", 0.8)
    sfx(t0, "confetti")


@S(18, 116, 118, "Cosmic Fortune! stars spin around Biscuit")
def s18(t0, t1):
    pool, e = park(t0, t1, keys=[(t0, PINK, 10.0)])
    b = cat("Tabby", (POOL[0], POOL[1] - 4.5, 0), 0, "sit")
    aura(b, PINK, t0 + 0.01, power=500)
    piv = empty("stars", (0, 0, 3.2), parent=b.root)
    Ms = mat("star_yellow", hexc("#ffd23a"), 0.3, emit=hexc("#ffd23a"), estr=4.0)
    for i in range(5):
        a = i / 5 * math.tau
        sphere(f"st{i}", 0.2, (math.cos(a) * 1.6, math.sin(a) * 1.6, 0), Ms, (1, 1, 0.5), parent=piv)
    piv.keyframe_insert("rotation_euler", index=2, frame=F(t0))
    piv.rotation_euler[2] = math.tau * 1.5
    piv.keyframe_insert("rotation_euler", index=2, frame=F(t1))
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 4.5, 2.0), 6.5, 5.0, yaw=-10, pitch=8, lens=32)
    cam.crash(t0 + 0.05, 32, 40, 0.1)
    cam.handheld(1.0)
    sfx(t0, "sparkle")


# ================================================================== PAYOFF
@S(19, 118, 123, "Now Biscuit earns double coins: at the counter, coins fly")
def s19(t0, t1):
    cafe(t0, t1)
    b = cat("Tabby", (1.5, 7.2, 0), 180, "work")
    aura(b, PINK, t0 + 0.01, power=350)
    coins("coin", (1.5, 6.5, 3.0), w(121), t1, 0.14)
    cam = Cam()
    cam.push(t0, t1, (1.5, 7.2, 2.2), 11, 8, yaw=-20, pitch=12, lens=28)
    cam.crash(w(121), 28, 34, 0.1)
    cam.handheld(1.0)
    sfx(w(121), "cashier", 0.8)


@S(20, 123, 134, "Rare customers line up at the door to meet him")
def s20(t0, t1):
    cafe(t0, t1, tables=False)
    b = cat("Tabby", (0, -3, 0), 0, "sit")
    aura(b, PINK, t0 + 0.01, power=300)
    names = ["A", "B", "C", "D", "A", "B"]
    for i, nm in enumerate(names):
        x = -3.2 - i * 2.6
        y = -3.5 + 0.3 * (-1) ** i
        c = cb.place(f"CatCafe_NPC_Customer_{nm}", (x - 2.0, y, 0), 90)
        cb.move(c.root, [(t0 + i * 0.1, (x - 1.2, y, 0)), (t1, (x, y, 0))])
    cam = Cam()
    cam.push(t0, t1, (-1.8, -3.3, 1.5), 12, 9, yaw=62, pitch=12, lens=24, yaw1=56)
    cam.handheld(0.9)
    sfx(t0, "crowd", 0.6)
    sfx(w(129), "door", 0.6)


@S(21, 134, 139, "And the cats that laughed? Sheepish, ears down")
def s21(t0, t1):
    pool, e = park(t0, t1)
    for i, ct in enumerate(("Persian", "Calico", "Tuxedo")):
        c = cat(ct, (POOL[0] - 2.2 + i * 2.2, POOL[1] - 9, 0), 0, "sit")
        cb.bend(c, "EarL", [(t0, (0, -30, 0))]); cb.bend(c, "EarR", [(t0, (0, 30, 0))])
        cb.bend(c, "Head", [(t0, (18, 0, 0)), (t1, (22, 0, (-1) ** i * 8))])
    cam = Cam()
    cam.push(t0, t1, (POOL[0], POOL[1] - 9, 1.4), 9, 6.5, yaw=0, pitch=4, lens=30)
    cam.handheld(0.6)
    sfx(t0 + 0.2, "gasp", 0.4)


@S(22, 139, None, "They want his autograph: cats hold up cards to glowing Biscuit")
def s22(t0, t1):
    cafe(t0, t1, tables=False)
    b = cat("Tabby", (0, 1.5, 0.0), 0, "sit")
    aura(b, PINK, t0 + 0.01, power=400)
    Mp = mat("paper", hexc("#fbf6ea"), 0.8)
    for i, ct in enumerate(("Persian", "Calico", "Tuxedo")):
        x = -3.2 + i * 3.2
        c = cat(ct, (x, -2.5, 0), 0 if i == 1 else (25 if i == 0 else -25), "sit")
        cb.turn(c.root, [(t0, 180 + (20 if i == 0 else (-20 if i == 2 else 0)))])
        pc = box(f"paper{i}", (1.2, 0.05, 0.9), (0, -0.9, 2.8), Mp, 0.02, parent=c.root)
        pc.location[2] = 1.8; pc.keyframe_insert("location", frame=F(t0))
        pc.location[2] = 3.0; pc.keyframe_insert("location", frame=F(t0 + 0.3 + i * 0.1))
        cb.hop(c, t0 + 0.2 + i * 0.12, 0.5, 0.3)
    cam = Cam()
    cam.push(t0, t1, (0, -0.5, 1.6), 12, 10, yaw=76, pitch=20, lens=24, yaw1=70)
    cam.handheld(0.8)
    sfx(t0 + 0.2, "paper", 0.7)
    sfx(t0 + 0.4, "pop", 0.5)
