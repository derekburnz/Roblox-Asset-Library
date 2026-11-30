"""moon_shadow v4b (Nov 23 polish): hook first, for viewers who never played.
"Last night, a cat with glowing antlers ran right past me in the dark woods!"
Real game facts: Moonstag is a Secret cat; its in-game text says it only walks the woods under a full moon and its
antlers glow; a Secret stray walks three times as fast as other strays. Outside the game a Secret is shown ONLY as a
dark shape (silhouette(): near black, faint eyes and antlers). Never caught on screen.
Derek's notes fixed here: nets held forward (v4b.hold_net), a real stream with banks and water and a real leap
(v4b.stream, v4b.leap, v4b.splash), a later game cat (Wisp) instead of the Tabby.
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand, run), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
from rbx.v4b import *
import math, random

V = Video(__file__)
story.bind(V)

MOON = (-26, 80, 34)


def ix(word, n=1, after=0):
    return V.find(word, n, after)


def shadow(loc, look=None, body="walk", s=1.45, eyes_at=None, glow=0.9):
    c = cat("Moonstag", loc, look=look, body=body, s=s)
    silhouette(c)
    antlers(c, estr=glow)
    if eyes_at is not None:
        for e in ("Eye1", "Eye2"):
            p = c.p.get(e)
            if p:
                sets.set_obj_visible(p, eyes_at - 0.04, False); sets.set_obj_visible(p, eyes_at, True)
    return c


def dash(rig, t0, t1, p0, p1):
    """The Secret's run: fast legs, facing the way it goes."""
    return stroll(rig, t0, t1, p0, p1, 0.07, 38)


def woods(fire_out=False, clear=None):
    woods2(MOON, clear_x=clear)
    if fire_out:
        Mk = mat("logs", hexc("#4a3424"), 0.9)
        for i in range(3):
            cyl(f"fl{i}", 0.22, 2.2, (0, -2, 0.25), Mk, 10, rot=(90, 0, i * 60))
        Ms = mat("firestone", hexc("#5b6270"), 0.85)
        for i in range(8):
            a = i / 8 * math.tau
            sphere(f"fst{i}", 0.35, (math.cos(a) * 1.5, -2 + math.sin(a) * 1.5, 0.15), Ms, (1, 0.8, 0.6), seg=8)


def rim(name, target, loc=(6, 14, 10), e=700):
    light(name, "SPOT", loc, e, (0.6, 0.7, 1.0), 1, target=target)


def run_path(M, t0, t1, p0, p1, jumps=(), rate=3.6):
    """Run p0 -> p1 facing the way, with jumps = [(t_jump_peak, height, half_width_s)]; root keyed every 0.08 s."""
    run(M, t0, t1, p0, p1, rate=rate)
    M.pose(t0, torso=(0, 10, 0)); M.pose(t1, torso=(0, 10, 0))
    r = M.root
    t = t0
    while t <= t1 + 1e-6:
        u = (t - t0) / (t1 - t0)
        z = 0.0
        for tp, h, hw in jumps:
            d = (t - tp) / hw
            if abs(d) < 1:
                z = max(z, h * (1 - d * d))
        r.location = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u, p0[2] + (p1[2] - p0[2]) * u + z)
        r.keyframe_insert("location", frame=F(t))
        t += 0.08
    for tp, h, hw in jumps:
        M.pose(tp - hw - 0.08, hipz=-0.35)
        M.pose(tp - hw * 0.4, hipz=0.0, armL=(120, 25), armR=(120, 25), legL=(45, 0), legR=(-25, 0))
        M.pose(tp + hw * 0.5, armL=(100, 30), armR=(100, 30), legL=(25, 0), legR=(-10, 0))
        M.pose(tp + hw + 0.02, hipz=-0.3)
        M.pose(tp + hw + 0.16, hipz=0.0)
    return M


# ================================================================== HOOK (first 3 s: 3 cuts, mid action)
@S(1, 0, ix("only"), "In this town, a Secret cat with glowing antlers: the dark shape streaks across close to camera, antlers glowing")
def s01(t0, t1):
    woods()
    c = shadow((3.5, 0, 0), glow=2.2)
    dash(c, t0, t1 + 0.3, (3.0, 0, 0), (-1.2, 0, 0))
    rim("rim1", (0, 0, 1.5), (0, 10, 5), 1600)
    light("hookfill", "AREA", (0, -8, 6), 500, (0.6, 0.7, 1.0), 6, rot=(60, 0, 0))
    cam = Cam()
    cam.push(t0, t1, (1.0, 0, 1.4), 7.5, 6.0, yaw=-6, pitch=6, lens=24, yaw1=6)
    cam.handheld(1.3)
    sfx(t0, "whoosh", 0.8)
    sfx(t0 + 0.3, "sparkle", 0.4)


@S(3, ix("last"), ix("in", 1, ix("past")), "Last night, it ran right past me: Me's shocked face close, the shape whips past in front")
def s02(t0, t1):
    woods()
    M = me(t0, t1, "shock")
    stand(M, t0, (0, 0, 0), (0, -10, 0))
    M.pose(t0, armL=(10, 10), armR=(10, 10)); M.pose(t0 + 0.2, armL=(70, 75), armR=(70, 75), torso=(0, -12, 0))
    look_at(M, t0 + 0.15, (-8, -3, 1))
    c = shadow((7, -3.2, 0))
    dash(c, t0, t1, (7, -3.2, 0), (-9, -3.2, 0))
    rim("rim2", (0, 0, 4), (5, 8, 9))
    cam = Cam()
    cam.push(t0, t1, (0, 0, 4.4), 8.5, 6.5, yaw=6, pitch=2, lens=30)
    cam.crash(t0 + 0.2, 30, 38, 0.1)
    cam.handheld(1.6)
    sfx(t0 + 0.1, "whoosh", 0.9)
    sfx(t0 + 0.2, "gasp", 0.6)


@S(4, ix("in", 1, ix("past")), ix("and"), "in the dark woods!: low wide, the shape races away between pines toward the moon")
def s03(t0, t1):
    woods()
    c = shadow((0, -2, 0), glow=1.8)
    dash(c, t0, t1 + 0.3, (0, -2, 0), (-4, 14, 0))
    rim("rim3", (-1, 4, 1.5), (-2, 20, 8), 1200)
    cam = Cam()
    cam.push(t0, t1, (-1, 2, 2.0), 9, 11, yaw=-8, pitch=2, lens=22)
    cam.handheld(1.0)
    sfx(t0, "wind", 0.6)


@S(5, ix("and"), ix("nobody"), "three times faster than me: Me runs, a Wisp trots, the shape streaks past both, 3x FASTER")
def s04(t0, t1):
    woods()
    M = me(t0, t1, "determined")
    run_path(M, t0, t1, (-10, -2.2, 0), (-1, -2.2, 0), rate=3.2)
    walker("Wisp", t0, t1, (-6, 0.6, 0), (0.5, 0.6, 0), 0.12, 30)
    c = shadow((-16, 3.2, 0))
    dash(c, t0 + 0.25, t1, (-16, 3.2, 0), (14, 3.2, 0))
    label("t_3x", "3x FASTER", (-1, 3, 7.0), 1.0, SECRET_GLOW, 0, t_on=w(ix("three")), estr=2.2)
    cam = Cam()
    cam.push(t0, t1, (-3, 0, 2.4), 18, 16, yaw=0, pitch=6, lens=24, yaw1=6)
    cam.handheld(0.9)
    sfx(w(ix("three")), "whoosh", 0.8)


# ================================================================== THE RULE
@S(2, ix("only"), ix("last"), "only comes out under a full moon: the shape on a rise, moon behind, SECRET")
def s05(t0, t1):
    woods()
    box("rise", (8, 6, 1.2), (0, 6, -0.3), mat("rise", hexc("#24402e"), 0.95), 0.4)
    c = shadow((0, 6, 0.3), look=(0, -20, 2), body="sit")
    cb.bend(c, "Head", [(t0, (0, 0, -14)), (t0 + 0.8, (0, 0, 0)), (t1, (-6, 0, 4))])
    cb.wag(c, t0, t1, 0.9, 18)
    ts = t0 + 0.15
    label("t_secret", "SECRET", (0, 6.5, 5.0), 0.7, SECRET_GLOW, 0, t_on=ts, estr=2.6)
    tm = w(ix("full"))
    cam = Cam()
    cam.push(t0, t1, (0, 6, 3.4), 13, 10, yaw=-8, pitch=-2, lens=26, yaw1=-14, pitch1=-12)
    cam.crash(ts, 28, 34, 0.1)
    cam.handheld(0.6)
    sfx(ts, "rise", 0.6)
    sfx(t0, "wind", 0.5)


@S(6, ix("nobody"), ix("so"), "Nobody in my server has ever caught it: three players with nets walk out of the woods, heads down")
def s06(t0, t1):
    woods()
    for i, x in enumerate((-2.8, 0, 2.8)):
        k = townie(i + 2, t0, t1, "bored")
        p0, p1 = (x, 8 + i * 0.6, 0), (x * 0.9, -1.0 + i * 0.6, 0)
        k.walk(t0, t1, p0, p1, rate=1.8)
        k.pose(t0, head=(0, 20, 0))
        hold_net(k, t0, 1 + i, 0.75, "low")
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.0), 15, 12.5, yaw=4, pitch=6, lens=26)
    cam.handheld(0.7)
    sfx(t0, "footsteps", 0.5)
    sfx(t0, "crickets", 0.5)


# ================================================================== THE NIGHT
@S(7, ix("so"), ix("the", 1, ix("alone")), "So I went into the woods alone: Me walks in between the pines, net ready")
def s07(t0, t1):
    woods()
    M = me(t0, t1, "worried")
    M.walk(t0, t1, (0, 10, 0), (0, 1.5, 0), rate=1.8)
    hold_net(M, t0, 3, 0.8, "ready")
    rim("me_moonrim", (0, 4, 2), (6, 14, 10), 650)
    cam = Cam()
    cam.push(t0, t1, (0, 3, 3.0), 13, 10.5, yaw=-6, pitch=6, lens=26)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.5)
    sfx(t0, "crickets", 0.5)


@S(8, ix("the", 1, ix("alone")), ix("then"), "The campfire was out: a cold ring of stones and logs, Me looks around")
def s08(t0, t1):
    woods(True)
    M = me(t0, t1, "worried")
    stand(M, t0, (2.2, 0.6, 0), (0, -2, 0))
    hold_net(M, t0, 3, 0.8, "low")
    look_at(M, t0 + 0.3, (-6, -4, 3))
    rim("rim8", (1, 0, 2), (6, 10, 9), 500)
    cam = Cam()
    cam.push(t0, t1, (0.6, -1.0, 2.0), 13, 11, yaw=-25, pitch=14, lens=26)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.8)


@S(9, ix("then"), ix("i", 1, ix("trees")), "Then two eyes opened behind the trees: over Me's shoulder, the eyes switch on between trunks")
def s09(t0, t1):
    woods()
    M = me(t0, t1, "gasp")
    stand(M, t0, (-2.8, 1.0, 0), (2, 8, 0))
    hold_net(M, t0, 3, 0.8, "ready")
    te = w(ix("opened"))
    c = shadow((2, 8, 0), look=(-2.8, 1.0, 2), body="sit", eyes_at=te)
    Mk = mat("trunk_n2", hexc("#2a1e16"), 0.9)
    for x in (0.4, 3.8):
        cyl(f"front_trunk{x}", 0.55, 9, (x, 6.6, 4.5), Mk, 12)
    cam = Cam()
    cam.push(t0, t1, (1.0, 6.5, 2.8), 17, 13, yaw=-12, pitch=10, lens=28)
    cam.crash(te + 0.05, 28, 34, 0.1)
    cam.handheld(0.7)
    sfx(te, "sparkle", 0.6)
    sfx(te + 0.25, "gasp", 0.5)


# ================================================================== CHASE
@S(10, ix("i", 1, ix("trees")), ix("i", 1, ix("faster", 1, ix("trees"))), "I ran. It ran faster: tracking, Me sprints, the shape pulls away ahead")
def s10(t0, t1):
    woods()
    M = me(t0, t1, "determined")
    run_path(M, t0, t1, (-12, -1, 0), (3, -1, 0))
    hold_net(M, t0, 3, 0.8, "low")
    c = shadow((-4, 0.6, 0))
    dash(c, t0, t1, (-4, 0.6, 0), (18, 0.6, 0))
    cam = Cam()
    cam.track(M, t0, t1, offset=(2.5, -12.0, 1.6), look_up=2.6, lens=24)
    cam.handheld(1.4)
    sfx(t0, "footsteps", 0.8)
    sfx(w(ix("it", 1, ix("ran"))), "whoosh", 0.7)


@S(11, ix("i", 1, ix("faster", 1, ix("trees"))), ix("it", 1, ix("log")), "I jumped the log: Me runs and leaps a fallen log, legs tucked, arms up")
def s11(t0, t1):
    woods()
    Ml = mat("logs", hexc("#4a3424"), 0.9)
    cyl("log", 0.75, 7, (0, 0, 0.75), Ml, 14, rot=(90, 0, 0))
    for e in (-3.5, 3.5):
        cyl(f"logend{e}", 0.62, 0.05, (0, e, 0.75), mat("logend", hexc("#b98a5a"), 0.8), 14, rot=(90, 0, 0))
    M = me(t0, t1, "determined")
    span = t1 - t0
    tj = t0 + span * 0.5
    run_path(M, t0 - 0.1, t1 + 0.1, (-8, 0, 0), (7, 0, 0), jumps=[(tj, 2.4, 0.3)])
    M.face(tj - 0.3, "joy")
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.6), 15, 14, yaw=-4, pitch=4, lens=19, yaw1=4)
    cam.handheld(1.0)
    sfx(tj - 0.3, "whoosh", 0.5)
    sfx(tj + 0.3, "thud", 0.5)


@S(12, ix("it", 1, ix("log")), ix("i", 1, ix("stream")), "It leaped clean over the stream: side on, the shape leaps a real stream in one big arc")
def s12(t0, t1):
    woods(clear=6)
    stream(t0 - 1, t1 + 1)
    c = shadow((-9, 0, 0.5))
    tu = w(ix("leaped")) + 0.05
    td = tu + 0.75
    dash(c, t0, tu - 0.1, (-9, 0, 0.5), (-4.8, 0, 0.5))
    leap(c, tu, td, (-4.6, 0, 0.5), (4.6, 0, 0.5), h=2.4, stretch=1.1)
    dash(c, td + 0.2, t1 + 0.3, (4.6, 0, 0.5), (12, 0, 0.5))
    cb.k(c.root, "location", td + 0.2, (4.6, 0, 0.5))
    rim("rim12", (0, 0, 2), (0, 12, 10), 900)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.4), 11, 10, yaw=-10, pitch=16, lens=20, yaw1=-2)
    cam.handheld(0.8)
    sfx(tu - 0.05, "whoosh", 0.8)
    sfx(td + 0.05, "thud", 0.4)


@S(13, ix("i", 1, ix("stream")), ix("then", 1, ix("splash")), "I didn't. Splash!: Me jumps short and lands in the stream, water flies, soaked and shocked")
def s13(t0, t1):
    woods(clear=6)
    stream(t0 - 1, t1 + 1)
    M = me(t0, t1, "determined")
    hold_net(M, t0, 3, 0.8, "low")
    tsp = w(ix("splash"))
    tu = tsp - 0.45
    run_path(M, t0 - 0.2, tu, (-10, 0, 0.0), (-4.4, 0, 0.4))
    r = M.root
    for u in range(6):
        tt = tu + (tsp - tu) * u / 5
        x = -4.4 + 4.4 * u / 5
        z = 0.5 + 2.2 * 4 * (u / 5) * (1 - u / 5) * 0.9 - (1.0 if u == 5 else 0.0) * (u / 5)
        cb.k(r, "location", tt, (x, 0, z))
    cb.k(r, "location", tsp + 0.12, (0.0, 0, -2.1))
    cb.k(r, "location", t1 + 0.2, (0.0, 0, -1.9))
    M.pose(tu, armL=(150, 25), armR=(150, 25), legL=(60, 0), legR=(-30, 0))
    M.pose(tsp, armL=(170, 40), armR=(170, 40), legL=(0, 0), legR=(0, 0))
    M.pose(tsp + 0.4, armL=(60, 55), armR=(60, 55))
    M.face(tsp, "shock")
    splash("sp_me", (0, 0, 0.1), tsp, 34, 2, 1.5)
    cam = Cam()
    cam.push(t0, t1, (-1.5, 0, 2.2), 13, 10, yaw=-14, pitch=6, lens=26)
    cam.crash(tsp + 0.02, 26, 33, 0.1)
    cam.handheld(1.2)
    sfx(tu, "whoosh", 0.5)


@S(14, ix("then", 1, ix("splash")), ix("poof"), "Then it stopped on a rock, and looked right at me: the shape on a rock turns its head to camera")
def s14(t0, t1):
    woods()
    box("rock", (3, 2.4, 1.4), (0, 2, 0.4), mat("rock", hexc("#4b5160"), 0.9), 0.5)
    c = shadow((0, 2, 1.4), look=(10, 2, 1.4), body="sit")
    tl = w(ix("looked"))
    turn_to(c, tl - 0.1, (0, -14, 1.4), 0.35)
    cb.bend(c, "Head", [(tl, (0, 0, 0)), (t1, (-6, 0, 0))])
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.2), 10, 6.5, yaw=0, pitch=4, lens=32)
    cam.crash(tl + 0.3, 32, 38, 0.15)
    cam.handheld(0.5)
    sfx(tl + 0.2, "sparkle", 0.4)


@S(15, ix("poof"), ix("next"), "Poof. Gone.: dark sparkle puff, the rock is empty")
def s15(t0, t1):
    woods()
    box("rock", (3, 2.4, 1.4), (0, 2, 0.4), mat("rock", hexc("#4b5160"), 0.9), 0.5)
    c = shadow((0, 2, 1.4), look=(0, -14, 1.4), body="sit")
    tg = w(ix("poof")) + 0.1
    hide_rig(c, tg)
    for p in ("ant1_a", "ant1_b", "ant1_c", "ant-1_a", "ant-1_b", "ant-1_c"):
        ob = bpy.data.objects.get(p)
        if ob:
            sets.set_obj_visible(ob, tg - 0.04, True); sets.set_obj_visible(ob, tg, False)
    sparkle("gone", (0, 2, 2.6), tg, SECRET_GLOW, 24, 4, 1.7)
    cam = Cam()
    cam.push(t0, t1, (0, 2, 3.0), 8.0, 7.0, yaw=0, pitch=4, lens=32)
    cam.handheld(0.4)
    sfx(tg, "poof", 0.7)


# ================================================================== NEXT TIME
@S(16, ix("next"), ix("would"), "Next full moon, I'm bringing my biggest net: Me lifts the top net straight up, the moon behind")
def s16(t0, t1):
    woods()
    M = me(t0, t1, "determined")
    stand(M, t0, (0, 0, 0), (0, -14, 0))
    tn = w(ix("biggest"))
    hold_net(M, t0, 6, 0.9, "low")
    net_pose(M, tn - 0.3, "low")
    net_pose(M, tn, "raised")
    M.face(tn, "smug")
    rim("rim16", (0, 0, 4), (4, 10, 10), 700)
    label("t_net", "BIGGEST NET", (0, 0, 10.6), 0.8, GOLD, 0, t_on=tn + 0.1)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 5.2), 18, 15, yaw=4, pitch=-6, lens=24)
    cam.handheld(0.6)
    sfx(tn, "sparkle", 0.5)


@S(17, ix("would"), None, "Would you go in the woods?: two faint eyes and antlers between dark trees, a question mark")
def s17(t0, t1):
    woods()
    c = shadow((1.5, 9, 0), look=(0, -12, 2), body="sit")
    Mk = mat("trunk_n2", hexc("#2a1e16"), 0.9)
    for x in (-0.6, 3.4):
        cyl(f"front_trunk{x}", 0.6, 9, (x, 7.5, 4.5), Mk, 12)
    label("t_q", "?", (1.5, 9, 6.4), 1.6, SECRET_GLOW, 0, t_on=w(ix("woods", 1, ix("would"))), estr=2.0)
    cam = Cam()
    cam.push(t0, t1, (1.5, 9, 2.4), 16, 13, yaw=0, pitch=4, lens=28)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.6)
