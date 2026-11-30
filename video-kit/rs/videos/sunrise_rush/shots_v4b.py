"""sunrise_rush v4b (Nov 23 polish): hook first, for viewers who never played.
"I caught the two rarest cats in town before anyone else even woke up!"
Real game facts: at sunrise every area's new cats are rolled; the rarest two are there at once and the rest follow
within 30 seconds; areas close at night. Alley cats: Neon (Mythical #FF5E7E), Taxi (Epic #C07CFF).
Derek's notes fixed here: Me holds the net forward and catches with a real swing (v4b.hold_net, swing_poses, scoop);
later game cats (Neon, Taxi; Pipes, Puddle, Soot, Binbag for the rest) instead of Persian and Siamese.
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

NIGHT = (0.03, 0.04, 0.13)
DAWN = (1.0, 0.5, 0.26)
MORNING = (0.98, 0.66, 0.45)
MYTH = cb.hexrgb("#FF5E7E")
MYTH_SPOT = (1.7, -1.4, 0)
EPIC_SPOT = (-1.7, -1.6, 0)
ME_SPOT = (0, -6.5, 0)
TOP, SECOND = "Neon", "Taxi"


def alley(sky=None, lamps_off=None):
    """The Alleyway at dawn. sky = [(t, rgb, strength)] keys for the sky; lamps_off = time the streetlights go off."""
    bg = world(*(sky[0][1:] if sky else (MORNING, 0.7)))
    if sky:
        for t, c, st in sky:
            bg.inputs[0].default_value = (*c, 1); bg.inputs[0].keyframe_insert("default_value", frame=F(t))
            bg.inputs[1].default_value = st; bg.inputs[1].keyframe_insert("default_value", frame=F(t))
    sun = light("sun", "SUN", (0, 0, 50), 2.6, (1.0, 0.72, 0.5), 2, rot=(68, 0, 160))
    if sky:
        night_first = sky[0][1] == NIGHT
        sun.data.energy = 0.25 if night_first else 2.6
        sun.data.keyframe_insert("energy", frame=F(sky[0][0]))
        sun.data.energy = 2.6; sun.data.keyframe_insert("energy", frame=F(sky[-1][0]))
    box("alley_ground", (90, 90, 0.4), (0, 0, -0.2), mat("asphalt", hexc("#6a6470"), 0.9), 0)
    box("alley_walk", (90, 5, 0.5), (0, 8.5, -0.15), mat("sidewalk", hexc("#b9b0a6"), 0.9), 0)
    cb.place("CatCafe_Alley_Building_Bakery", (-16.5, 17, 0), 0)
    cb.place("CatCafe_Alley_Building_Grocer", (16.5, 17, 0), 0)
    cb.place("CatCafe_Alley_Dumpster", (-9, 6.5, 0), 0)
    cb.place("CatCafe_Alley_CrateStack", (9.5, 6.8, 0), 0)
    for i, x in enumerate((-4.5, 5.0)):
        lp = cb.place("CatCafe_Alley_StreetLamp", (x, 6.0, 0), 0)
        lt = light(f"lamp{i}", "POINT", (x, 4.4, 8.6), 900, (1.0, 0.8, 0.5), 0.6)
        if lamps_off is not None:
            lt.data.keyframe_insert("energy", frame=F(lamps_off - 0.02))
            lt.data.energy = 0; lt.data.keyframe_insert("energy", frame=F(lamps_off + 0.02))
            b = lp.p.get("Bulb")
            if b:
                sets.set_obj_visible(b, lamps_off, False)
        elif sky is None:
            lt.data.energy = 0
    if sky is None or sky[0][1] == NIGHT:
        light("night_fill", "AREA", (2, -22, 7), 1400, (0.7, 0.78, 1.0), 10, rot=(75, 0, 0))
    return bg


def me_net(t0, t1, expr="determined", loc=ME_SPOT, look=(0, 8, 0), pose="ready"):
    M = me(t0, t1, expr)
    stand(M, t0, loc, look)
    hold_net(M, t0, 3, 0.8, pose)
    return M


def turn(M, t, look, dur=0.2):
    p = tuple(M.root.location)
    M.pose(t, rot=math.degrees(M.root.rotation_euler[2]))
    M.pose(t + dur, rot=yaw_to(p, look))


# ================================================================== HOOK (3 cuts in the first 3 s)
@S(1, 0, 4, "I caught the two: dawn alley, Me mid swing slams the net on the glowing Neon")
def s01(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me_net(t0, t1, "determined", loc=(0, -3.5, 0), look=(0, 8, 0))
    tc = t0 + 0.45
    c, spot = swing_catch(M, tc, TOP, look=(0, 30, 0), color=MYTH, name="h1", caught_label="MYTHICAL", cam_yaw=160)
    aura(c, MYTH, t0, t_off=tc + 0.3, power=450)
    cam = Cam()
    cam.push(t0, t1, (spot[0] * 0.5, spot[1] * 0.5 - 1.5, 2.2), 12, 10, yaw=160, pitch=12, lens=24, yaw1=172)
    cam.crash(tc, 24, 30, 0.1)
    cam.handheld(1.2)


@S(2, 4, 8, "rarest cats in town: second swing on the Taxi cat, other side")
def s02(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me_net(t0, t1, "determined", loc=(0, -3.5, 0), look=(-8, 4, 0))
    tc = t0 + 0.5
    c, spot = swing_catch(M, tc, SECOND, look=(-20, 30, 0), color=EPIC, name="h2", caught_label="EPIC", cam_yaw=-150)
    aura(c, EPIC, t0, t_off=tc + 0.3, power=450)
    cam = Cam()
    cam.push(t0, t1, (spot[0] * 0.5, spot[1] * 0.5 - 1.5, 2.2), 12, 10, yaw=-115, pitch=12, lens=24, yaw1=-125)
    cam.crash(tc, 24, 30, 0.1)
    cam.handheld(1.2)


@S(3, 8, 14, "before anyone else even woke up!: Me holds the net up to the rising sun, the alley still empty")
def s03(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me_net(t0, t1, "joy", loc=(0, -2, 0), look=(0, -20, 0), pose="show")
    mini = bag_cat(M, TOP)
    aura(mini, MYTH, t0 + 0.01, r=1.0, z=0.8, power=250)
    c2 = cat(SECOND, (2.4, -3.4, 0), look=(0, -20, 1)); aura(c2, EPIC, t0 + 0.01, power=300); cb.wag(c2, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0, -2, 4.0), 14, 11, yaw=-8, pitch=4, lens=26, yaw1=6)
    cam.handheld(0.8)
    sfx(t0, "cheer", 0.4)


# ================================================================== THE RULE
@S(4, 14, 31, "new cats appear every sunrise, and the rarest ones show up first: sky warms, two glowing cats pop in first")
def s04(t0, t1):
    alley([(t0, (0.12, 0.08, 0.18), 0.45), (w(23), DAWN, 0.9)], lamps_off=t0 - 1)
    tp1, tp2 = w(26), w(26) + 0.3
    e = cat(SECOND, EPIC_SPOT, look=(0, -20, 1)); pop_in(e, tp1); aura(e, EPIC, tp1, power=450)
    r = cat(TOP, MYTH_SPOT, look=(0, -20, 1)); pop_in(r, tp2); aura(r, MYTH, tp2, power=450)
    for ob in [e.root] + list(e.p.values()):
        sets.set_obj_visible(ob, tp1 - 0.06, False); sets.set_obj_visible(ob, tp1 - 0.02, True)
    for ob in [r.root] + list(r.p.values()):
        sets.set_obj_visible(ob, tp2 - 0.06, False); sets.set_obj_visible(ob, tp2 - 0.02, True)
    sparkle("r1", (EPIC_SPOT[0], EPIC_SPOT[1], 1.2), tp1, EPIC, 14, 1, 1.4)
    sparkle("r2", (MYTH_SPOT[0], MYTH_SPOT[1], 1.2), tp2, MYTH, 14, 2, 1.4)
    label("t_first", "RAREST FIRST", (0, -1.5, 5.6), 0.8, GOLD, 0, t_on=w(28))
    cam = Cam()
    cam.push(t0, t1, (0, -1.5, 4.0), 22, 13, yaw=0, pitch=-6, lens=24, pitch1=8)
    cam.handheld(0.7)
    sfx(w(23), "rise", 0.5)
    sfx(tp1, "pop", 0.8); sfx(tp2, "pop", 0.8)


# ================================================================== WAITING
@S(5, 31, 39, "Everyone else was still asleep in their cafe: players dozing at a cafe table, night in the window")
def s05(t0, t1):
    cafe_room(t0, t1, tables=((0, -1),))
    box("window", (8, 0.2, 5), (0, 8.6, 6), mat("night_win", NIGHT, 0.2, emit=(0.05, 0.07, 0.2), estr=1.0), 0.05)
    for i, x in enumerate((-3.0, 3.0)):
        k = townie(i + 2, t0, t1, "sleepy")
        stand(k, t0, (x, -2.4, 0), (x * 0.2, -14, 0))
        k.pose(t0, head=(0, 22, 0)); k.pose(t0 + 0.6, head=(0, 30, 6))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 3.2), 13, 11, yaw=4, pitch=8, lens=26)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.5)


@S(6, 39, 41, "Not me: Me close up, smug, in the dark alley")
def s06(t0, t1):
    alley([(t0, NIGHT, 0.35)])
    me_net(t0, t1, "smug", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -6.5, 4.4), 7, 5.5, yaw=0, pitch=2, lens=30)
    cam.crash(t0 + 0.05, 30, 35, 0.1)
    cam.handheld(0.6)
    sfx(t0, "whoosh", 0.4)


@S(7, 41, 48, "I waited in the alley, net ready: wide, Me alone under the streetlights, net forward")
def s07(t0, t1):
    alley([(t0, NIGHT, 0.35)])
    me_net(t0, t1, "determined", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 4.0), 24, 19, yaw=-12, pitch=10, lens=24, yaw1=-4)
    cam.handheld(0.6)
    sfx(t0, "crickets", 0.5)


@S(8, 48, 52, "The streetlights clicked off: the lamps go dark")
def s08(t0, t1):
    toff = w(50) + 0.1
    alley([(t0, NIGHT, 0.35), (t1, (0.12, 0.08, 0.18), 0.45)], lamps_off=toff)
    me_net(t0, t1, "determined", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (5.0, 4.4, 7.0), 11, 10, yaw=-25, pitch=-14, lens=28)
    cam.handheld(0.5)
    sfx(toff, "click", 0.8)


@S(9, 52, 55, "Three. Two. One.: a big countdown over the empty alley, the sky orange")
def s09(t0, t1):
    alley([(t0, (0.12, 0.08, 0.18), 0.45), (t1, DAWN, 0.9)], lamps_off=t0 - 1)
    me_net(t0, t1, "determined", loc=(-4.2, -4.6, 0), look=(0, -1.5, 0))
    for n, wi in (("3", 52), ("2", 53), ("1", 54)):
        ta = w(wi)
        tb = w(wi + 1)
        label(f"cd{n}", n, (0, -1.5, 5.0), 2.4, (1, 1, 1), 0, t_on=ta, t_off=tb)
        sfx(ta, "click", 0.7)
    cam = Cam()
    cam.push(t0, t1, (0.6, -2, 3.4), 14, 12, yaw=0, pitch=8, lens=24)
    cam.handheld(0.7)


# ================================================================== POP POP
@S(10, 55, 62, "Pop! Pop! A Mythical and an Epic!: two glowing cats pop in, labels")
def s10(t0, t1):
    alley([(t0, DAWN, 0.9)], lamps_off=t0 - 1)
    me_net(t0, t1, "gasp", loc=(-4.2, -4.6, 0), look=(0, -1.5, 0))
    tp1, tp2 = w(55), w(56)
    r = cat(TOP, MYTH_SPOT, look=(-4.2, -4.6, 0)); pop_in(r, tp1); aura(r, MYTH, tp1, power=500)
    e = cat(SECOND, EPIC_SPOT, look=(-4.2, -4.6, 0)); pop_in(e, tp2); aura(e, EPIC, tp2, power=500)
    sparkle("p1", (MYTH_SPOT[0], MYTH_SPOT[1], 1.2), tp1, MYTH, 16, 3, 1.5)
    sparkle("p2", (EPIC_SPOT[0], EPIC_SPOT[1], 1.2), tp2, EPIC, 16, 4, 1.5)
    label("lb_myth", "MYTHICAL", (MYTH_SPOT[0] + 0.3, MYTH_SPOT[1], 4.0), 0.5, MYTH, 0, t_on=w(58))
    label("lb_epic", "EPIC", (EPIC_SPOT[0] - 0.3, EPIC_SPOT[1], 4.0), 0.55, EPIC, 0, t_on=w(61))
    cb.wag(e, t0, t1, 0.5, 22); cb.wag(r, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0.2, -2, 2.2), 15, 12.5, yaw=0, pitch=10, lens=24)
    cam.crash(tp1, 26, 30, 0.1); cam.crash(tp2, 30, 33, 0.1)
    cam.handheld(1.0)
    sfx(tp1, "pop", 0.9); sfx(tp2, "pop", 0.9)
    sfx(tp1, "sparkle", 0.6); sfx(tp2, "sparkle", 0.6)


@S(11, 62, 66, "Swoosh! Swoosh! Caught both.: Me swings on the Neon, turns, swings on the Taxi, 2/2")
def s11(t0, t1):
    alley([(t0, DAWN, 0.9)], lamps_off=t0 - 1)
    M = me_net(t0, t1, "determined", loc=(0, -4.5, 0), look=(3, 2, 0))
    t1c = w(62) + 0.15
    t2c = t1c + 0.85
    sp1 = swing_poses(M, t1c, show=False)
    turn(M, t1c + 0.3, (-3, 2, 0), 0.15)
    sp2 = swing_poses(M, t2c)
    r = cat(TOP, sp1, look=(sp1[0], 20, 0)); aura(r, MYTH, t0 + 0.01, t_off=t1c + 0.3, power=400)
    e = cat(SECOND, sp2, look=(sp2[0], 20, 0)); aura(e, EPIC, t0 + 0.01, t_off=t2c + 0.3, power=400)
    scoop(M, r, t1c, sp1, MYTH, "c1")
    scoop(M, e, t2c, sp2, EPIC, "c2")
    M.face(t2c + 0.3, "joy")
    label("lb_two", "2/2", (0, 0, 6.6), 1.2, GOLD, 200, t_on=t2c + 0.35)
    cam = Cam()
    cam.push(t0, t1, (0, -1.5, 2.4), 14, 12, yaw=200, pitch=18, lens=26, yaw1=190)
    cam.handheld(1.0)
    sfx(t2c + 0.35, "ding", 0.6)


# ================================================================== THE REST
@S(12, 66, 76, "Thirty seconds later, the rest of the cats showed up: plain cats pop in all over the alley")
def s12(t0, t1):
    alley([(t0, MORNING, 0.8)], lamps_off=t0 - 1)
    label("lb_30", "0:30", (0, 6, 9.5), 1.4, (1, 1, 1), 0, t_on=t0 + 0.05)
    rnd = random.Random(6)
    coats = ["Pipes", "Puddle", "Soot", "Pipes", "Puddle", "Soot"]
    ta = w(74) - 0.4
    for i, ct in enumerate(coats):
        x0 = -12 + i * 4.6
        y0 = rnd.uniform(-4, 2)
        x1 = x0 + rnd.choice((-2.5, 2.5)); y1 = y0 + rnd.uniform(-1.5, 1.5)
        tp = ta + i * 0.12
        c = walker(ct, tp, t1, (x0, y0, 0), (x1, y1, 0), 0.17, 24)
        pop_in(c, tp)
        for ob in [c.root] + list(c.p.values()):
            sets.set_obj_visible(ob, tp - 0.06, False); sets.set_obj_visible(ob, tp - 0.02, True)
        sfx(tp, "pop", 0.4)
    cam = Cam()
    cam.push(t0, t1, (0, -1, 2.6), 26, 22, yaw=0, pitch=14, lens=24)
    cam.handheld(0.7)


@S(13, 76, 82, "The other players got the leftovers: players run in with nets, find only plain cats, one shrugs")
def s13(t0, t1):
    alley([(t0, MORNING, 0.8)], lamps_off=t0 - 1)
    tstop = w(79)
    ks = []
    for i, (p0, p1) in enumerate((((-14, -12, 0), (-3, -3, 0)), ((14, -12, 0), (3.2, -3.4, 0)))):
        k = townie(i + 4, t0, t1, "happy")
        run(k, t0, tstop, p0, p1)
        hold_net(k, t0, 2, 0.75, "low")
        look_at(k, tstop + 0.1, (0, 1.5, 1))
        ks.append(k)
    ks[0].face(tstop + 0.2, "bored")
    ks[1].face(tstop + 0.2, "confused")
    ks[1].pose(tstop + 0.3, armL=(20, 30)); ks[1].pose(tstop + 0.6, armL=(60, 70))
    for i, (ct, x) in enumerate((("Pipes", -1.4), ("Puddle", 1.4))):
        c = cat(ct, (x, 1.5, 0), look=(0, -14, 0)); cb.wag(c, t0, t1, 0.5, 20)
    label("lb_left", "LEFTOVERS", (0, 1.5, 4.6), 0.7, (0.6, 0.62, 0.66), 0, t_on=w(81))
    cam = Cam()
    cam.push(t0, t1, (0, -1.5, 2.6), 17, 14, yaw=0, pitch=10, lens=24)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.6)
    sfx(w(81), "buzzer", 0.3)


@S(14, 82, 88, "Now I'm never late for sunrise: Me walks toward us, the two glowing cats following")
def s14(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me(t0, t1, "smug")
    M.walk(t0, t1, (0, 4, 0), (0, -6, 0), rate=2.2)
    hold_net(M, t0, 3, 0.8, "low")
    e = walker(SECOND, t0, t1, (-2.2, 6.5, 0), (-2.2, -3.5, 0), 0.15, 26); aura(e, EPIC, t0 + 0.01, power=350)
    r = walker(TOP, t0, t1, (2.2, 6.8, 0), (2.2, -3.2, 0), 0.15, 26); aura(r, MYTH, t0 + 0.01, power=350)
    cam = Cam()
    cam.track(M, t0, t1, offset=(1.2, -10.0, 1.0), look_up=2.4, lens=24)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.5)


@S(15, 88, None, "Would you wake up for this?: Me and the two glowing cats at sunrise, a question mark")
def s15(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me(t0, t1, "joy")
    stand(M, t0, (0, -2, 0), (0, -20, 0))
    hold_net(M, t0, 3, 0.8, "raised")
    e = cat(SECOND, (-2.2, -3.6, 0), look=(0, -20, 1)); aura(e, EPIC, t0 + 0.01, power=400); cb.wag(e, t0, t1, 0.5, 22)
    r = cat(TOP, (2.2, -3.6, 0), look=(0, -20, 1)); aura(r, MYTH, t0 + 0.01, power=400); cb.wag(r, t0, t1, 0.45, 22)
    label("lb_q", "?", (-2.0, -2, 7.6), 1.6, GOLD, 0, t_on=w(93))
    cam = Cam()
    cam.push(t0, t1, (0, -3, 2.8), 14, 12, yaw=-6, pitch=8, lens=26, yaw1=4)
    cam.handheld(0.7)
    sfx(w(93), "ding", 0.5)
