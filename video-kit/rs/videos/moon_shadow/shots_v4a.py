"""moon_shadow v4: "In this town, there's a cat that only walks the woods under a full moon."
Real game facts: Moonstag is a Secret cat; its in-game text says it only walks the woods under a full moon and its
antlers glow; a Secret stray walks three times as fast as other strays. Outside the game a Secret is shown ONLY as a
dark shape (silhouette(): near black, faint eyes and antlers). Never caught on screen.
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand, run), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
import math, random

V = Video(__file__)
story.bind(V)

MOON = (-26, 80, 34)
CAM_SIDE = 0


def shadow(loc, look=None, body="walk", s=1.45):
    c = cat("Moonstag", loc, look=look, body=body, s=s)
    silhouette(c)
    antlers(c)
    return c


def dash(rig, t0, t1, p0, p1):
    """The Secret's run: faster legs, facing the way it goes."""
    return stroll(rig, t0, t1, p0, p1, 0.07, 38)


def woods(fire_out=True):
    woods_night(MOON)
    if fire_out:
        Mk = mat("logs", hexc("#4a3424"), 0.9)
        for i in range(3):
            cyl(f"fl{i}", 0.22, 2.2, (0, -2, 0.25), Mk, 10, rot=(90, 0, i * 60))
        box("fstones", (0.01, 0.01, 0.01), (0, -2, 0), None, 0)


# ================================================================== HOOK
@S(1, 0, 15, "HOOK: full moon, dark woods, the dark shape on a rise with faint glowing antlers looks at us")
def s01(t0, t1):
    woods(False)
    c = shadow((0, 6, 0), look=(0, -20, 2), body="sit")
    cb.bend(c, "Head", [(t0, (0, 0, -10)), (t0 + 0.8, (0, 0, 0)), (t1, (-6, 0, 4))])
    cb.wag(c, t0, t1, 0.9, 18)
    box("rise", (8, 6, 1.2), (0, 6, -0.3), mat("rise", hexc("#24402e"), 0.95), 0.4)
    c.root.location[2] = 0.3
    cam = Cam()
    cam.push(t0, t1, (0, 6, 3.0), 16, 10.5, yaw=-6, pitch=-2, lens=26, yaw1=4)
    cam.handheld(0.7)
    sfx(t0, "wind", 0.6)
    sfx(t0 + 0.6, "sparkle", 0.3)


@S(2, 15, 23, "Nobody in my server has ever caught it: three players walk out of the woods toward us, heads down")
def s02(t0, t1):
    woods(False)
    for i, x in enumerate((-2.6, 0, 2.6)):
        k = townie(i + 2, t0, t1, "bored")
        k.walk(t0, t1, (x, 8 + i * 0.6, 0), (x * 0.9, -1.5 + i * 0.6, 0), rate=1.8)
        k.pose(t0, head=(0, 18, 0))
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.0), 15, 13, yaw=4, pitch=6, lens=26)
    cam.handheld(0.7)
    sfx(t0, "footsteps", 0.5)
    sfx(t0, "crickets", 0.5)


@S(3, 23, 27, "It's a Secret cat: close on the dark shape, SECRET label")
def s03(t0, t1):
    woods(False)
    c = shadow((0, 0, 0), look=(0, -20, 2), body="sit")
    label("t_secret", "SECRET", (0, 0.5, 4.4), 0.6, SECRET_GLOW, 0, t_on=w(25), estr=2.5)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.6), 11, 9, yaw=8, pitch=6, lens=30)
    cam.crash(w(25), 30, 36, 0.1)
    cam.handheld(0.8)
    sfx(w(25), "rise", 0.5)


@S(4, 27, 37, "It runs three times faster: a Tabby trots left to right, the shape streaks past it")
def s04(t0, t1):
    woods(False)
    walker("Tabby", t0, t1, (-5, -1.5, 0), (1.5, -1.5, 0), 0.18, 24)
    c = shadow((-12, 1.5, 0))
    dash(c, t0 + 0.4, t1, (-12, 1.5, 0), (9, 1.5, 0))
    label("t_3x", "3x FASTER", (0, 3, 6.0), 0.9, SECRET_GLOW, 0, t_on=w(30), estr=2.0)
    cam = Cam()
    cam.push(t0, t1, (-1, 0, 2.0), 18, 17, yaw=0, pitch=6, lens=24)
    cam.handheld(0.8)
    sfx(t0 + 0.6, "whoosh", 0.7)


# ================================================================== THE NIGHT
@S(5, 37, 45, "Last night, I went into the woods alone: Me walks in toward us between the pines")
def s05(t0, t1):
    woods(False)
    M = me(t0, t1, "worried")
    M.walk(t0, t1, (0, 10, 0), (0, 1, 0), rate=1.8)
    lt = light("me_moonrim", "SPOT", (6, 14, 10), 600, (0.6, 0.7, 1.0), 1, target=(0, 4, 2))
    cam = Cam()
    cam.push(t0, t1, (0, 3, 3.0), 13, 10.5, yaw=-6, pitch=6, lens=26)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.5)
    sfx(t0, "crickets", 0.5)


@S(6, 45, 52, "The campfire was out. Everything was quiet: cold logs, a wisp of smoke, Me looks around")
def s06(t0, t1):
    woods(True)
    M = me(t0, t1, "worried")
    stand(M, t0, (1.8, 0.6, 0), (0, -2, 0))
    look_at(M, t0 + 0.4, (-6, -4, 3))
    look_at(M, t0 + 1.2, (6, -4, 3))
    cam = Cam()
    cam.push(t0, t1, (0.6, -1.0, 2.2), 14, 12, yaw=-25, pitch=12, lens=26)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.8)


@S(7, 52, 61, "Then I saw its antlers glow behind the trees: over Me's shoulder, glowing antlers between trunks")
def s07(t0, t1):
    woods(False)
    M = me(t0, t1, "gasp")
    stand(M, t0, (-2.8, 1.0, 0), (2, 8, 0))
    c = shadow((2, 8, 0), look=(0, -3, 3), body="sit")
    Mk = mat("trunk_n2", hexc("#2a1e16"), 0.9)
    for x in (0.6, 3.6):
        cyl(f"front_trunk{x}", 0.55, 9, (x, 6.6, 4.5), Mk, 12)
    cb.bend(c, "Head", [(t0, (0, 0, 30)), (w(56), (0, 0, 0))])
    cam = Cam()
    cam = Cam()
    cam.push(t0, t1, (1.0, 6.5, 2.8), 17, 14, yaw=-12, pitch=10, lens=28)
    cam.handheld(0.7)
    sfx(w(56), "sparkle", 0.5)
    sfx(w(58), "gasp", 0.5)


# ================================================================== CHASE
@S(8, 61, 66, "I ran. It ran faster: Me sprints left to right, the shape pulls away ahead")
def s08(t0, t1):
    woods(False)
    M = me(t0, t1, "determined")
    run(M, t0, t1, (-12, -1, 0), (2, -1, 0))
    c = shadow((-4, 0.5, 0))
    dash(c, t0, t1, (-4, 0.5, 0), (16, 0.5, 0))
    cam = Cam()
    cam.track(M, t0, t1, offset=(2.5, -12.0, 1.6), look_up=2.6, lens=24)
    cam.handheld(1.4)
    sfx(t0, "footsteps", 0.8)
    sfx(w(64), "whoosh", 0.7)


@S(9, 66, 71, "I jumped over a log: Me hops a fallen log going right")
def s09(t0, t1):
    woods(False)
    cyl("log", 0.7, 6, (0, 0, 0.7), mat("logs", hexc("#4a3424"), 0.9), 14, rot=(90, 0, 0))
    M = me(t0, t1, "determined")
    tj = t0 + (t1 - t0) * 7 / 13           # Me is over the log at x = 0
    run(M, t0, t1, (-7, 0, 0), (6, 0, 0))
    M.pose(tj - 0.15, hipz=0.0); M.pose(tj + 0.15, hipz=1.8); M.pose(tj + 0.45, hipz=0.0)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.0), 13, 12, yaw=-4, pitch=4, lens=26)
    cam.handheld(1.2)
    sfx(tj, "boing", 0.5)


@S(10, 71, 77, "It jumped right over the stream: the shape leaps a glowing stream in one arc")
def s10(t0, t1):
    woods(False)
    Mw = mat("stream", hexc("#24467a"), 0.7, emit=hexc("#1d3866"), estr=0.15)
    box("stream", (5.5, 40, 0.1), (0, 4, 0.02), Mw, 0)
    c = shadow((-8, 0, 0))
    tj = t0 + (t1 - t0) * 8 / 17           # the arc peaks over the stream at x = 0
    dash(c, t0, t1, (-8, 0, 0), (9, 0, 0))
    r = c.root
    for t, z in ((t0, 0.0), (tj - 0.3, 0.0), (tj, 2.6), (tj + 0.3, 0.0), (t1, 0.0)):
        r.location[2] = z
        r.keyframe_insert("location", index=2, frame=F(t))
    for leg in ("LegF1", "LegF2"):
        cb.bend(c, leg, [(tj - 0.2, (-50, 0, 0)), (tj + 0.3, (0, 0, 0))])
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.2), 11, 10, yaw=20, pitch=6, lens=26)
    cam.handheld(1.0)
    sfx(tj - 0.2, "whoosh", 0.7)


@S(11, 77, 85, "Then it stopped, and looked right at me: on a rock, the shape turns its head to the camera")
def s11(t0, t1):
    woods(False)
    box("rock", (3, 2.4, 1.4), (0, 2, 0.4), mat("rock", hexc("#4b5160"), 0.9), 0.5)
    c = shadow((0, 2, 1.4), look=(10, 2, 1.4), body="sit")
    tl = w(81)
    turn_to(c, tl - 0.1, (0, -14, 1.4), 0.35)
    cb.bend(c, "Head", [(tl, (0, 0, 0)), (t1, (-6, 0, 0))])
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.2), 9.5, 6.5, yaw=0, pitch=4, lens=32)
    cam.crash(tl + 0.3, 32, 38, 0.15)
    cam.handheld(0.5)
    sfx(tl + 0.2, "sparkle", 0.4)


@S(12, 85, 89, "And it was gone: dark sparkle puff, the rock is empty")
def s12(t0, t1):
    woods(False)
    box("rock", (3, 2.4, 1.4), (0, 2, 0.4), mat("rock", hexc("#4b5160"), 0.9), 0.5)
    c = shadow((0, 2, 1.4), look=(0, -14, 1.4), body="sit")
    tg = w(88)
    hide_rig(c, tg)
    for p in ("ant1_a", "ant1_b", "ant1_c", "ant-1_a", "ant-1_b", "ant-1_c"):
        ob = bpy.data.objects.get(p)
        if ob:
            sets.set_obj_visible(ob, tg - 0.04, True); sets.set_obj_visible(ob, tg, False)
    sparkle("gone", (0, 2, 2.6), tg, SECRET_GLOW, 22, 4, 1.6)
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.0), 8.0, 7.2, yaw=0, pitch=4, lens=32)
    cam.handheld(0.4)
    sfx(tg, "poof", 0.6)


# ================================================================== NEXT TIME
@S(13, 89, 97, "Next full moon, I'm bringing my biggest net: Me holds up the top net, the moon behind")
def s13(t0, t1):
    woods(False)
    M = me(t0, t1, "determined")
    stand(M, t0, (0, 0, 0), (0, -14, 0))
    M.pose(t0, armR=(40, -10)); M.pose(w(95), armR=(165, -10))
    n = cb.place("CatCafe_Item_Net_L6", (0, 0, 0), 0, 0.9)
    n.root.parent = M.shR
    n.root.location = (0, 0, -2.3)
    n.root.rotation_euler = (math.radians(90), 0, 0)
    tn = w(95)
    label("t_net", "BIGGEST NET", (0, 0, 9.6), 0.8, GOLD, 0, t_on=tn + 0.1)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 5.0), 17, 14, yaw=4, pitch=-4, lens=24)
    cam.handheld(0.6)
    sfx(tn, "sparkle", 0.5)


@S(14, 97, None, "Have you ever seen it?: two faint eyes and antlers between dark trees, a question mark")
def s14(t0, t1):
    woods(False)
    c = shadow((1.5, 9, 0), look=(0, -12, 2), body="sit")
    Mk = mat("trunk_n2", hexc("#2a1e16"), 0.9)
    for x in (-0.6, 3.4):
        cyl(f"front_trunk{x}", 0.6, 9, (x, 7.5, 4.5), Mk, 12)
    label("t_q", "?", (1.5, 9, 6.4), 1.6, SECRET_GLOW, 0, t_on=w(100), estr=2.0)
    cam = Cam()
    cam.push(t0, t1, (1.5, 9, 2.4), 16, 13, yaw=0, pitch=4, lens=28)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.6)
