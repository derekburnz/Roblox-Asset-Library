"""picnic_party v4: "In this town, when you step onto the picnic blanket, cats come and sit with you."
Real game facts: the Park's Picnic Party; step in for +100% money for 3 minutes; three cats sit down one after
another as you catch them; the third is a Rare the first time; ready again 20 minutes later.
Facing: rig rotations come from rbx.v4 (stroll, walker, cat(look=), stand, run), never typed by hand."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
import math, random

V = Video(__file__)
story.bind(V)

ME_SPOT = (0, 2.4, 0)        # Me sits at the back of the blanket, facing the camera side (-Y)
SPOTS = [(1.6, -0.4, 0), (-1.6, -0.4, 0), (0, -1.3, 0)]   # where the three picnic cats sit


def blanket_scene(t_ring=None, ready=True):
    park_set()
    blanket_set(ready, t_ring)


def me_on_blanket(t0, t1, expr="happy"):
    M = me(t0, t1, expr)
    stand(M, t0, ME_SPOT, (0, -12, 0))
    return M


# ================================================================== HOOK
@S(1, 0, 16, "HOOK: the full picnic, Me in the middle, two cats and a glowing Rare on the blanket")
def s01(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy")
    M.pose(t0, armL=(150, 30), armR=(150, -30))
    M.pose(t0 + 0.4, armL=(165, 20), armR=(165, -20))
    a = cat("Tabby", SPOTS[0], look=(0, -12, 1)); cb.wag(a, t0, t1, 0.5, 22)
    b = cat("Calico", SPOTS[1], look=(0, -12, 1)); cb.wag(b, t0, t1, 0.45, 22)
    r = cat("Siamese", SPOTS[2], look=(0, -12, 1)); cb.wag(r, t0, t1, 0.4, 28)
    aura(r, RARE, t0 + 0.02, power=450)
    label("t_title", "PICNIC PARTY", (0, 1.0, 7.4), 1.15, GOLD, 0, t_on=t0 + 0.1)
    confetti("cf1", (0, 0, 6), (5, 3, 3), t0 + 0.05, 1.4, 50, 1, 9)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.2), 17, 12, yaw=-8, pitch=16, lens=24, yaw1=6)
    cam.handheld(1.0)
    sfx(t0, "sparkle", 0.7)
    sfx(t0 + 0.05, "confetti", 0.6)


# ================================================================== FIND IT
@S(2, 16, 25, "I almost walked past it: Me strolls along the park path, stops and looks at the blanket")
def s02(t0, t1):
    blanket_scene()
    M = me(t0, t1, "neutral")
    tstop = w(24)
    M.walk(t0, tstop, (-12, -9, 0), (-1, -9, 0), rate=2.4)
    look_at(M, tstop + 0.05, (0, 0, 1.5))
    cam = Cam()
    cam.push(t0, t1, (-4, -9, 2.6), 16, 14, yaw=-35, pitch=10, lens=26, yaw1=-15)
    cam.handheld(0.9)
    sfx(t0, "footsteps", 0.5)
    sfx(tstop, "ding", 0.4)


@S(3, 25, 29, "Then I stepped on: Me walks onto the blanket, the gold ring lights up")
def s03(t0, t1):
    tr = w(27) + 0.1
    blanket_scene(t_ring=tr)
    M = me(t0, t1, "happy")
    M.walk(t0, tr + 0.2, (-1, -6.5, 0), (0, -1.0, 0), rate=2.6)
    sparkle("stepsp", (0, -1, 0.4), tr, GOLD, 16, 3, 1.4)
    cam = Cam()
    cam.push(t0, t1, (0, -2, 2.4), 17, 15, yaw=-55, pitch=14, lens=26)
    cam.crash(tr, 26, 30, 0.1)
    cam.handheld(0.9)
    sfx(tr, "rise", 0.6)
    sfx(tr + 0.05, "sparkle", 0.6)


# ================================================================== ONE, TWO
def counter(n, t_on, t_off=None, cam_yaw=0, loc=(0, 0.5, 6.6), color=GOLD):
    label(f"cnt{n}", f"{n}/3", loc, 1.2, color, cam_yaw, t_on=t_on, t_off=t_off)


@S(4, 29, 36, "One cat sat down. I caught it: a Tabby walks in, sits facing Me, the net swoops")
def s04(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "happy")
    tsit = w(31) + 0.35
    c = walker("Tabby", t0, tsit, (7, -2.5, 0), SPOTS[0], 0.15, 30)
    sit_down(c, tsit, ME_SPOT)
    tc = w(34) + 0.05
    net_catch("n4", c, tc, CYAN, 3, 1)
    counter(0, t0, tc + 0.2, 0)
    counter(1, tc + 0.2, None, 0)
    look_at(M, t0 + 0.2, (5, -2, 1))
    look_at(M, tsit, (1.6, -0.4, 1))
    cam = Cam()
    cam.push(t0, t1, (0.8, 0, 2.0), 15, 12, yaw=10, pitch=16, lens=26)
    cam.handheld(1.0)
    sfx(t0, "footsteps", 0.4)
    sfx(tsit, "meow", 0.5)


@S(5, 36, 40, "Then another one. Two!: a Calico walks in from the other side, caught")
def s05(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "happy")
    tsit = w(38) + 0.1
    c = walker("Calico", t0, tsit, (-6.5, -2.5, 0), SPOTS[1], 0.13, 30)
    sit_down(c, tsit, ME_SPOT)
    tc = w(39)
    net_catch("n5", c, tc, CYAN, 3, -1)
    counter(1, t0, tc + 0.2, -5)
    counter(2, tc + 0.2, None, -5)
    look_at(M, t0 + 0.1, (-4, -2, 1))
    cam = Cam()
    cam.push(t0, t1, (-0.8, 0, 2.0), 13, 10.5, yaw=-5, pitch=16, lens=26)
    cam.crash(tc + 0.15, 26, 31, 0.1)
    cam.handheld(1.1)
    sfx(tc + 0.2, "ding", 0.5)


# ================================================================== THE THIRD
@S(6, 40, 49, "Everyone said the third cat is just a Common: two players beside the blanket shrug at it")
def s06(t0, t1):
    blanket_scene()
    ks = []
    for i, (x, y) in enumerate(((-7.0, -1.0), (-6.4, -4.0))):
        k = townie(i + 3, t0, t1, "smug")
        stand(k, t0, (x, y, 0), (0, 0, 0))
        ks.append(k)
    ks[0].pose(t0 + 0.3, armL=(20, 30), armR=(20, -30))
    ks[0].pose(t0 + 0.6, armL=(60, 70), armR=(60, -70))
    ks[1].pose(t0 + 0.5, armL=(10, 10), armR=(10, -10))
    ks[1].pose(t0 + 0.8, armL=(55, 65), armR=(55, -65))
    label("t_common", "COMMON?", (-6.6, -2.5, 7.4), 0.9, (0.6, 0.62, 0.66), 75, t_on=w(48))
    cam = Cam()
    cam.push(t0, t1, (-6.7, -2.5, 3.4), 17, 14.5, yaw=75, pitch=8, lens=26, yaw1=68)
    cam.handheld(0.8)
    sfx(w(48), "buzzer", 0.3)


@S(7, 49, 60, "But the first time, the third cat is always a Rare: a Siamese walks in, blue light")
def s07(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "gasp")
    tsit = w(55)
    c = walker("Siamese", t0, tsit, (5.5, -6, 0), SPOTS[2], 0.15, 28)
    sit_down(c, tsit, (0, -14, 1))
    tr = w(59)
    aura(c, RARE, tr, power=600)
    pillar(SPOTS[2], RARE, tr - 0.05, 14, 1.2, name="rare_pillar")
    sparkle("rsp", (0, -1.3, 1.5), tr, RARE, 18, 7, 1.5)
    counter(2, t0, tr, 0)
    counter(3, tr, None, 0, color=RARE)
    label("t_rare", "RARE!", (0, -1.3, 4.6), 1.1, RARE, 0, t_on=tr + 0.1)
    look_at(M, t0 + 0.2, (4, -5, 1))
    look_at(M, tsit, (0, -1.3, 1))
    cam = Cam()
    cam.push(t0, t1, (0, -1, 1.8), 14, 9.5, yaw=6, pitch=14, lens=26)
    cam.crash(tr, 26, 33, 0.1)
    cam.handheld(1.1)
    sfx(tr, "rise", 0.6)
    sfx(tr + 0.05, "sparkle", 0.8)
    sfx(tr + 0.1, "cheer", 0.6)


@S(8, 60, 64, "And it gets better: close on Me, grinning, the Rare beside")
def s08(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy")
    M.pose(t0, head=(0, -8, 0))
    r = cat("Siamese", SPOTS[2], look=(0, -14, 1))
    aura(r, RARE, t0 + 0.01, power=450)
    cb.wag(r, t0, t1, 0.4, 28)
    cam = Cam()
    cam.push(t0, t1, (0, 0.6, 2.9), 11, 8.5, yaw=-4, pitch=8, lens=30)
    cam.handheld(0.8)
    sfx(t0, "ding", 0.4)


# ================================================================== DOUBLED
@S(9, 64, 74, "For three whole minutes, every coin is doubled: 2x MONEY and a 3:00 timer over the blanket")
def s09(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy")
    M.pose(t0, armL=(150, 30), armR=(150, -30))
    for i, ct in enumerate(("Tabby", "Calico", "Siamese")):
        c = cat(ct, SPOTS[i], look=(0, -14, 1)); cb.wag(c, t0, t1, 0.45 + i * 0.05, 24)
        if ct == "Siamese":
            aura(c, RARE, t0 + 0.01, power=350)
    tx = w(73)
    label("t_2x", "2x MONEY", (0, 1.0, 9.4), 1.25, GOLD, 0, t_on=tx)
    ticks = ["3:00", "2:59", "2:58", "2:57"]
    ta = w(65)
    step = (t1 - ta) / len(ticks)
    for j, s in enumerate(ticks):
        label(f"t_tm{j}", s, (0, 1.0, 7.9), 0.95, (1, 1, 1), 0,
              t_on=ta + j * step, t_off=ta + (j + 1) * step if j < len(ticks) - 1 else None, pop=j == 0)
    Mg = mat("coin_gold", hexc("#f2c14e"), 0.25, metal=0.7, emit=hexc("#f2a81e"), estr=0.6)
    rnd = random.Random(9)
    for i in range(18):
        a = i / 18 * math.tau
        c = cyl(f"orb{i}", 0.36, 0.1, (math.cos(a) * 4.6, math.sin(a) * 4.6, 0.3), Mg, 20, rot=(90, 0, math.degrees(a)))
        sets.set_obj_visible(c, tx - 0.04, False); sets.set_obj_visible(c, tx, True)
        c.keyframe_insert("location", frame=F(tx))
        c.location = (math.cos(a) * 4.6, math.sin(a) * 4.6, 2.0 + rnd.uniform(0, 2.5))
        c.keyframe_insert("location", frame=F(t1))
        noise(c, "rotation_euler", 2, 2.0, 4)
    cam = Cam()
    cam.push(t0, t1, (0, 0.5, 4.4), 21, 17, yaw=0, pitch=12, lens=24)
    cam.crash(tx, 24, 29, 0.1)
    cam.handheld(1.0)
    sfx(ta, "ding", 0.5)
    sfx(tx, "cashier", 0.8)


# ================================================================== CAFE
@S(10, 74, 80, "I ran back to my cafe: Me runs toward the camera down the park path")
def s10(t0, t1):
    park_set()
    M = me(t0, t1, "joy")
    run(M, t0, t1, (0, 4, 0), (0, -14, 0))
    cam = Cam()
    cam.track(M, t0, t1, offset=(1.5, -9.0, 1.2), look_up=2.6, lens=26)
    cam.handheld(1.3)
    sfx(t0, "footsteps", 0.7)
    sfx(t0, "whoosh", 0.4)


@S(11, 80, 86, "Coins piled up on every table: cats serve, coin stacks grow on six tables")
def s11(t0, t1):
    tables = cafe_room(t0, t1)
    spots = [(x + (0.5 if i % 2 else -0.5), y + 0.4, 2.62, 14 + (i * 3) % 7) for i, (x, y) in enumerate(tables)]
    coin_stacks("st", spots, w(81), t1, 11)
    walker("Tabby", t0, t1, (-11, -4.5, 0), (9, -4.5, 0), 0.16, 26)
    walker("Calico", t0, t1, (10, -11.5, 0), (-9, -11.5, 0), 0.16, 26)
    label("t_2xb", "2x", (0, 0, 7.0), 1.3, GOLD, 15, t_on=w(81))
    cam = Cam()
    cam.push(t0, t1, (0, -4.5, 2.6), 22, 17, yaw=15, pitch=28, lens=24, yaw1=5)
    cam.handheld(0.8)
    sfx(t0, "crowd", 0.4)


# ================================================================== AGAIN
@S(12, 86, 94, "Twenty minutes later, the party was ready again: 20:00 ticks to READY, the ring pops back")
def s12(t0, t1):
    tr = w(92)
    blanket_scene(t_ring=tr)
    ticks = ["20:00", "12:00", "5:00", "0:01"]
    step = (tr - t0) / len(ticks)
    for j, s in enumerate(ticks):
        label(f"t_rt{j}", s, (0, 1.0, 6.4), 1.0, (1, 1, 1), 15, t_on=t0 + j * step, t_off=t0 + (j + 1) * step,
              pop=False)
    label("t_ready", "READY!", (0, 1.0, 6.6), 1.2, GOLD, 15, t_on=tr)
    sparkle("rdy", (0, 0, 1), tr, GOLD, 18, 12, 1.8)
    cam = Cam()
    cam.push(t0, t1, (0, 0.5, 2.6), 16, 13, yaw=15, pitch=18, lens=24)
    cam.crash(tr, 24, 28, 0.1)
    cam.handheld(0.8)
    sfx(t0, "click", 0.5)
    sfx(tr, "ding", 0.8)
    sfx(tr + 0.05, "sparkle", 0.6)


@S(13, 94, None, "So who are you bringing to your picnic?: Me waves friends onto the blanket")
def s13(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy")
    M.pose(t0, armR=(160, -20)); M.pose(t0 + 0.25, armR=(150, -45)); M.pose(t0 + 0.5, armR=(160, -20))
    M.pose(t0 + 0.75, armR=(150, -45))
    for i, (p0, p1) in enumerate((((-9, -7, 0), (-2.4, -0.8, 0)), ((9, -6, 0), (2.4, -0.6, 0)), ((11, 2, 0), (3.8, 1.4, 0)))):
        k = townie(i + 5, t0, t1, "happy")
        k.walk(t0, t1 - 0.3, p0, p1, rate=2.6)
        look_at(k, t1 - 0.25, (0, 2.4, 4))
    for i, ct in enumerate(("Tabby", "Calico")):
        c = cat(ct, (1.4 if i == 0 else -1.4, -1.2, 0), look=(0, -14, 1)); cb.wag(c, t0, t1, 0.5, 22)
    cam = Cam()
    cam.push(t0, t1, (0, -1, 2.4), 17, 15, yaw=-10, pitch=16, lens=24, yaw1=8)
    cam.handheld(0.9)
    sfx(t0, "footsteps", 0.6)
    sfx(t0 + 0.3, "kids_laugh", 0.4)
