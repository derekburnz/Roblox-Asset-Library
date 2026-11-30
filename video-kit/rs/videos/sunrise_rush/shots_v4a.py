"""sunrise_rush v4: "In this town, when the sun comes up, new cats appear in every area, and the rarest ones show up first."
Real game facts: at sunrise every area's new cats are rolled; the rarest two are there at once and the rest follow
within 30 seconds; areas close at night. Rare #5FA8FF, Epic #C07CFF.
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand, run), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
import math, random

V = Video(__file__)
story.bind(V)

NIGHT = (0.03, 0.04, 0.13)
DAWN = (1.0, 0.5, 0.26)
MORNING = (0.98, 0.66, 0.45)
RARE_SPOT = (1.7, -1.4, 0)
EPIC_SPOT = (-1.7, -1.6, 0)
ME_SPOT = (0, -6.5, 0)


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


def me_net(t0, t1, expr="determined", loc=ME_SPOT, look=(0, 8, 0), raised=False):
    M = me(t0, t1, expr)
    stand(M, t0, loc, look)
    M.pose(t0, armR=(120 if raised else 55, -8))
    n = cb.place("CatCafe_Item_Net_L3", (0, 0, 0), 0, 0.8)
    n.root.parent = M.shR
    n.root.location = (0, 0, -2.3)
    n.root.rotation_euler = (math.radians(90), 0, 0)
    return M


# ================================================================== HOOK
@S(1, 0, 21, "HOOK: orange sunrise over the alley, two glowing cats pop in, Me with the net between them")
def s01(t0, t1):
    alley([(t0, DAWN, 0.8)])
    me_net(t0, t1, "joy", loc=(0, 1.8, 0), look=(0, -20, 0), raised=True)
    tp1, tp2 = t0 + 0.25, t0 + 0.6
    e = cat("Persian", EPIC_SPOT, look=(0, -20, 1)); pop_in(e, tp1); aura(e, EPIC, tp1, power=450)
    r = cat("Siamese", RARE_SPOT, look=(0, -20, 1)); pop_in(r, tp2); aura(r, RARE, tp2, power=450)
    sparkle("h1", (EPIC_SPOT[0], EPIC_SPOT[1], 1.2), tp1, EPIC, 14, 1, 1.4)
    sparkle("h2", (RARE_SPOT[0], RARE_SPOT[1], 1.2), tp2, RARE, 14, 2, 1.4)
    cb.wag(e, t0, t1, 0.5, 22); cb.wag(r, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0, -0.5, 2.6), 15, 12, yaw=-8, pitch=8, lens=24, yaw1=6)
    cam.handheld(0.9)
    sfx(tp1, "pop", 0.8); sfx(tp2, "pop", 0.8)
    sfx(tp1, "sparkle", 0.6)


# ================================================================== WAITING
@S(2, 21, 28, "Everyone else was still in their cafe: players yawning at a cafe table, night in the window")
def s02(t0, t1):
    cafe_room(t0, t1, tables=((0, -1),))
    box("window", (8, 0.2, 5), (0, 8.6, 6), mat("night_win", NIGHT, 0.2, emit=(0.05, 0.07, 0.2), estr=1.0), 0.05)
    for i, (x, look) in enumerate(((-3.0, (0, -1, 3)), (3.0, (0, -1, 3)))):
        k = townie(i + 2, t0, t1, "sleepy")
        stand(k, t0, (x, -2.4, 0), (x * 0.2, -14, 0))
        k.pose(t0, head=(0, 22, 0)); k.pose(t0 + 0.6, head=(0, 30, 6))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 3.2), 13, 11, yaw=4, pitch=8, lens=26)
    cam.handheld(0.5)
    sfx(t0, "crickets", 0.5)


@S(3, 28, 30, "Not me: Me close up, determined, in the dark alley")
def s03(t0, t1):
    alley([(t0, NIGHT, 0.35)])
    me_net(t0, t1, "smug", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -6.5, 4.4), 7, 5.5, yaw=0, pitch=2, lens=30)
    cam.crash(t0 + 0.05, 30, 35, 0.1)
    cam.handheld(0.6)
    sfx(t0, "whoosh", 0.4)


@S(4, 30, 40, "I was already waiting in the alley, net in hand: wide, Me alone under the streetlights")
def s04(t0, t1):
    alley([(t0, NIGHT, 0.35)])
    me_net(t0, t1, "determined", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -2, 4.0), 24, 19, yaw=-12, pitch=10, lens=24, yaw1=-4)
    cam.handheld(0.6)
    sfx(t0, "crickets", 0.5)


@S(5, 40, 44, "The streetlights clicked off: the lamps go dark")
def s05(t0, t1):
    toff = w(42) + 0.1
    alley([(t0, NIGHT, 0.35), (t1, (0.12, 0.08, 0.18), 0.45)], lamps_off=toff)
    me_net(t0, t1, "determined", look=(0, -20, 0))
    cam = Cam()
    cam.push(t0, t1, (5.0, 4.4, 7.0), 11, 10, yaw=-25, pitch=-14, lens=28)
    cam.handheld(0.5)
    sfx(toff, "click", 0.8)


@S(6, 44, 48, "The sky turned orange: low angle over the rooftops, the sky warms up")
def s06(t0, t1):
    alley([(t0, (0.12, 0.08, 0.18), 0.45), (t1 - 0.2, DAWN, 0.9)], lamps_off=t0 - 1)
    me_net(t0, t1, "happy", look=(0, 20, 6))
    cam = Cam()
    cam.push(t0, t1, (0, -6.5, 6.0), 9, 8, yaw=10, pitch=-28, lens=22)
    cam.handheld(0.5)
    sfx(t0, "rise", 0.5)


@S(7, 48, 51, "Three. Two. One.: a big countdown over the empty alley")
def s07(t0, t1):
    alley([(t0, DAWN, 0.9)], lamps_off=t0 - 1)
    me_net(t0, t1, "determined", loc=(-4.2, -4.6, 0), look=(0, -1.5, 0))
    for j, (n, wi) in enumerate((("3", 48), ("2", 49), ("1", 50))):
        ta = w(wi)
        tb = w(wi + 1) if wi < 50 else None
        label(f"cd{n}", n, (0, -1.5, 5.0), 2.4, (1, 1, 1), 0, t_on=ta, t_off=tb)
        sfx(ta, "click", 0.7)
    cam = Cam()
    cam.push(t0, t1, (0.6, -2, 3.4), 14, 12, yaw=0, pitch=8, lens=24)
    cam.handheld(0.7)


# ================================================================== POP POP
@S(8, 51, 60, "Pop! Pop! The two rarest cats of the morning: an Epic and a Rare pop in")
def s08(t0, t1):
    alley([(t0, DAWN, 0.9)], lamps_off=t0 - 1)
    M = me_net(t0, t1, "gasp", loc=(-4.2, -4.6, 0), look=(0, -1.5, 0))
    tp1, tp2 = w(51), w(52)
    e = cat("Persian", EPIC_SPOT, look=(-4.2, -4.6, 0)); pop_in(e, tp1); aura(e, EPIC, tp1, power=500)
    r = cat("Siamese", RARE_SPOT, look=(-4.2, -4.6, 0)); pop_in(r, tp2); aura(r, RARE, tp2, power=500)
    sparkle("p1", (EPIC_SPOT[0], EPIC_SPOT[1], 1.2), tp1, EPIC, 16, 3, 1.5)
    sparkle("p2", (RARE_SPOT[0], RARE_SPOT[1], 1.2), tp2, RARE, 16, 4, 1.5)
    label("lb_epic", "EPIC", (EPIC_SPOT[0] - 0.3, EPIC_SPOT[1], 4.0), 0.55, EPIC, 0, t_on=tp1 + 0.1)
    label("lb_rare", "RARE", (RARE_SPOT[0] + 0.3, RARE_SPOT[1], 4.0), 0.55, RARE, 0, t_on=tp2 + 0.1)
    cb.wag(e, t0, t1, 0.5, 22); cb.wag(r, t0, t1, 0.45, 22)
    cam = Cam()
    cam.push(t0, t1, (0.2, -2, 2.2), 15, 12.5, yaw=0, pitch=10, lens=24)
    cam.crash(tp1, 26, 30, 0.1); cam.crash(tp2, 30, 33, 0.1)
    cam.handheld(1.0)
    sfx(tp1, "pop", 0.9); sfx(tp2, "pop", 0.9)
    sfx(tp1, "sparkle", 0.6); sfx(tp2, "sparkle", 0.6)


@S(9, 60, 68, "I caught both before anyone else showed up: the net swoops on each")
def s09(t0, t1):
    alley([(t0, DAWN, 0.9)], lamps_off=t0 - 1)
    M = me(t0, t1, "joy")
    stand(M, t0, (0, -4.5, 0), (0, 8, 0))
    e = cat("Persian", EPIC_SPOT, look=(0, -4.5, 0)); aura(e, EPIC, t0 + 0.01, power=400)
    r = cat("Siamese", RARE_SPOT, look=(0, -4.5, 0)); aura(r, RARE, t0 + 0.01, power=400)
    t1c, t2c = w(61) + 0.15, w(64)
    net_catch("c1", e, t1c, EPIC, 3, -1)
    net_catch("c2", r, t2c, RARE, 3, 1)
    look_at(M, t0, (EPIC_SPOT[0], EPIC_SPOT[1], 1))
    look_at(M, t1c + 0.3, (RARE_SPOT[0], RARE_SPOT[1], 1))
    label("lb_two", "2/2", (0, 0, 6.4), 1.2, GOLD, 200, t_on=t2c + 0.3)
    cam = Cam()
    cam.push(t0, t1, (0, -1.8, 2.4), 13, 11, yaw=200, pitch=18, lens=26, yaw1=190)
    cam.handheld(1.0)


# ================================================================== THE REST
@S(10, 68, 77, "Thirty seconds later, the rest of the cats arrived: commons pop in all over the alley")
def s10(t0, t1):
    alley([(t0, MORNING, 0.8)], lamps_off=t0 - 1)
    label("lb_30", "0:30", (0, 6, 9.5), 1.4, (1, 1, 1), 0, t_on=t0 + 0.05)
    rnd = random.Random(6)
    coats = ["Tabby", "Calico", "Tuxedo", "Tabby", "Calico", "Tuxedo"]
    ta = w(76) - 0.6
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


@S(11, 77, 85, "And the other players? They got the leftovers: players run in, find only commons, one shrugs")
def s11(t0, t1):
    alley([(t0, MORNING, 0.8)], lamps_off=t0 - 1)
    tstop = w(80)
    ks = []
    for i, (p0, p1) in enumerate((((-14, -12, 0), (-3, -3, 0)), ((14, -12, 0), (3.2, -3.4, 0)))):
        k = townie(i + 4, t0, t1, "happy")
        run(k, t0, tstop, p0, p1)
        look_at(k, tstop + 0.1, (0, 1.5, 1))
        ks.append(k)
    ks[0].face(tstop + 0.2, "bored")
    ks[1].face(tstop + 0.2, "confused")
    ks[1].pose(tstop + 0.3, armL=(20, 30), armR=(20, -30)); ks[1].pose(tstop + 0.6, armL=(60, 70), armR=(60, -70))
    for i, (ct, x) in enumerate((("Tabby", -1.4), ("Calico", 1.4))):
        c = cat(ct, (x, 1.5, 0), look=(0, -14, 0)); cb.wag(c, t0, t1, 0.5, 20)
    label("lb_left", "COMMON", (0, 1.5, 4.6), 0.8, (0.6, 0.62, 0.66), 0, t_on=w(84))
    cam = Cam()
    cam.push(t0, t1, (0, -1.5, 2.6), 17, 14, yaw=0, pitch=10, lens=24)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.6)
    sfx(w(84), "buzzer", 0.3)


@S(12, 85, 91, "Now I'm never late for sunrise: Me walks toward us, the Epic and the Rare following")
def s12(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me(t0, t1, "smug")
    M.walk(t0, t1, (0, 4, 0), (0, -6, 0), rate=2.2)
    e = walker("Persian", t0, t1, (-2.2, 6.5, 0), (-2.2, -3.5, 0), 0.15, 26); aura(e, EPIC, t0 + 0.01, power=350)
    r = walker("Siamese", t0, t1, (2.2, 6.8, 0), (2.2, -3.2, 0), 0.15, 26); aura(r, RARE, t0 + 0.01, power=350)
    cam = Cam()
    cam.track(M, t0, t1, offset=(1.2, -10.0, 1.0), look_up=2.4, lens=24)
    cam.handheld(0.8)
    sfx(t0, "footsteps", 0.5)


@S(13, 91, None, "What's the rarest cat you've ever caught?: Me and the two glowing cats look at us")
def s13(t0, t1):
    alley([(t0, DAWN, 0.85)], lamps_off=t0 - 1)
    M = me(t0, t1, "joy")
    stand(M, t0, (0, -2, 0), (0, -20, 0))
    M.pose(t0, armR=(150, -20)); M.pose(t0 + 0.3, armR=(160, -35))
    e = cat("Persian", (-2.2, -3.6, 0), look=(0, -20, 1)); aura(e, EPIC, t0 + 0.01, power=400); cb.wag(e, t0, t1, 0.5, 22)
    r = cat("Siamese", (2.2, -3.6, 0), look=(0, -20, 1)); aura(r, RARE, t0 + 0.01, power=400); cb.wag(r, t0, t1, 0.45, 22)
    label("lb_q", "?", (0, -2, 7.6), 1.6, GOLD, 0, t_on=w(94))
    cam = Cam()
    cam.push(t0, t1, (0, -3, 2.6), 13, 11, yaw=-6, pitch=8, lens=26, yaw1=4)
    cam.handheld(0.7)
    sfx(w(94), "ding", 0.5)
