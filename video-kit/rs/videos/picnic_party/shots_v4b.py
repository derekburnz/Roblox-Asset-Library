"""picnic_party v4b (Nov 23 polish): hook first, for viewers who never played.
"I stepped onto one picnic blanket, and cats started lining up to sit with me!"
Real game facts: the Park's Picnic Party; step in for +100% money for 3 minutes; three cats sit down one after
another as you catch them; the third is a Rare the first time; ready again 20 minutes later.
Derek's notes fixed here: Me holds the net forward and catches with a real swing (v4b.hold_net, swing_poses,
scoop); later game cats (Duckling, Gardener, Birdwatch the Rare) instead of Tabby, Calico, Siamese.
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

ME_SPOT = (0, 2.4, 0)        # Me stands at the back of the blanket, facing the camera side (-Y)
SPOTS = [(1.8, -0.6, 0), (-1.8, -0.6, 0), (0, -1.4, 0)]   # where the three picnic cats sit
COATS = ("Duckling", "Gardener", "Birdwatch")             # Epic, Epic, then the Rare


def blanket_scene(t_ring=None, ready=True):
    park_set()
    blanket_set(ready, t_ring)


def me_on_blanket(t0, t1, expr="happy", net=True, pose="ready"):
    M = me(t0, t1, expr)
    stand(M, t0, ME_SPOT, (0, -12, 0))
    if net:
        hold_net(M, t0, 3, 0.8, pose)
    return M


def counter(n, t_on, t_off=None, cam_yaw=0, loc=(0, 0.5, 6.4), color=GOLD):
    label(f"cnt{n}", f"{n}/3", loc, 1.2, color, cam_yaw, t_on=t_on, t_off=t_off)


# ================================================================== HOOK (3 cuts in the first 3 s)
@S(1, 0, 6, "I stepped onto one picnic blanket: Me's foot lands, the gold ring bursts on")
def s01(t0, t1):
    tr = t0 + 0.35
    blanket_scene(t_ring=tr)
    M = me(t0, t1, "happy")
    M.walk(t0, tr + 0.25, (0, -4.0, 0), (0, -0.6, 0), rate=2.8)
    hold_net(M, t0, 3, 0.8, "low")
    sparkle("stepsp", (0, -0.6, 0.4), tr, GOLD, 18, 3, 1.5)
    confetti("cf0", (0, 0, 5), (4, 3, 2), tr, 1.2, 40, 2, 9)
    cam = Cam()
    cam.push(t0, t1, (0, -1, 1.6), 11, 8.5, yaw=-30, pitch=22, lens=24, yaw1=-14)
    cam.crash(tr, 24, 30, 0.1)
    cam.handheld(1.2)
    sfx(tr, "rise", 0.6)
    sfx(tr + 0.05, "sparkle", 0.7)


@S(2, 6, 12, "and cats started lining up: three later game cats trot toward the blanket in a line")
def s02(t0, t1):
    blanket_scene()
    for i, ct in enumerate(COATS):
        walker(ct, t0, t1 + 0.4, (8 + i * 2.8, -4.0, 0), (2.5 + i * 2.8, -2.0, 0), 0.13, 30)
    cam = Cam()
    cam.push(t0, t1, (5, -3, 1.0), 11, 9, yaw=-15, pitch=10, lens=22, yaw1=-5)
    cam.handheld(1.0)
    sfx(t0, "meow", 0.5)
    sfx(t0 + 0.2, "footsteps", 0.4)


@S(3, 12, 15, "to sit with me!: Me's joy face close, cats sitting around on the blanket")
def s03(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy", pose="raised")
    for i, ct in enumerate(COATS):
        c = cat(ct, SPOTS[i], look=(SPOTS[i][0] * 2, -14, 0)); cb.wag(c, t0, t1, 0.45 + i * 0.05, 24)
    cam = Cam()
    cam.push(t0, t1, (0, 0.8, 3.6), 9.5, 7.5, yaw=-6, pitch=10, lens=28)
    cam.crash(t0 + 0.1, 28, 34, 0.1)
    cam.handheld(0.9)
    sfx(t0, "kids_laugh", 0.4)


# ================================================================== THE RULE
@S(4, 15, 27, "You see, in this town, there's a magic blanket in the park: wide park, the blanket glows, PICNIC PARTY")
def s04(t0, t1):
    blanket_scene()
    tl = w(22)
    label("t_title", "PICNIC PARTY", (0, 1.0, 5.8), 1.1, GOLD, 0, t_on=tl)
    sparkle("glow4", (0, 0, 0.6), tl, GOLD, 18, 4, 1.8)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.6), 30, 15, yaw=-20, pitch=26, lens=24, yaw1=0, pitch1=18)
    cam.handheld(0.7)
    sfx(tl, "sparkle", 0.6)


@S(5, 27, 39, "Step on it, and cats come to you, one at a time: Me steps on, the first cat walks in")
def s05(t0, t1):
    tr = w(28) + 0.1
    blanket_scene(t_ring=tr)
    M = me(t0, t1, "happy")
    M.walk(t0, tr + 0.25, (-1, -6.5, 0), ME_SPOT, rate=2.6)
    hold_net(M, t0, 3, 0.8, "ready")
    look_at(M, tr + 0.3, (6, -2, 1))
    walker(COATS[0], w(31), t1 + 0.6, (9, -3, 0), SPOTS[0], 0.13, 30)
    cam = Cam()
    cam.push(t0, t1, (1, -1, 2.0), 17, 13, yaw=-40, pitch=16, lens=26, yaw1=-20)
    cam.handheld(0.9)
    sfx(tr, "rise", 0.6)


# ================================================================== ONE, TWO
@S(6, 39, 47, "The first one sat down. Swoosh! Caught it.: the Duckling sits, Me swings the net down on it")
def s06(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "determined")
    tc = w(44) + 0.1
    look_at(M, t0, SPOTS[0])
    spot = swing_poses(M, tc)
    tsit = w(42)
    c = walker(COATS[0], t0 - 0.4, tsit, (spot[0] + 4.5, spot[1] - 1.5, 0), spot, 0.13, 30)
    sit_down(c, tsit, ME_SPOT)
    scoop(M, c, tc, spot, CYAN, "c1")
    M.face(tc + 0.3, "joy")
    counter(0, t0, tc + 0.3, 10)
    counter(1, tc + 0.3, None, 10)
    cam = Cam()
    cam.push(t0, t1, (0.4, -0.4, 2.2), 15, 12, yaw=24, pitch=14, lens=26)
    cam.crash(tc, 26, 31, 0.1)
    cam.handheld(1.0)
    sfx(tsit, "meow", 0.5)
    sfx(tc + 0.3, "ding", 0.5)


@S(7, 47, 51, "Then another one. Two!: the Gardener sits, swing and scoop, 2/3")
def s07(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "determined")
    tc = w(50)
    spot = swing_poses(M, tc)
    tsit = tc - 0.35
    c = walker(COATS[1], t0 - 0.3, tsit, (spot[0] + 5.0, spot[1] - 2.5, 0), spot, 0.12, 30)
    sit_down(c, tsit, ME_SPOT)
    scoop(M, c, tc, spot, CYAN, "c2")
    M.face(tc + 0.3, "joy")
    counter(1, t0, tc + 0.3, -8)
    counter(2, tc + 0.3, None, -8)
    cam = Cam()
    cam.push(t0, t1, (0.4, -0.6, 2.2), 13, 10.5, yaw=-8, pitch=14, lens=26)
    cam.crash(tc + 0.05, 26, 31, 0.1)
    cam.handheld(1.1)
    sfx(tc + 0.3, "ding", 0.5)


# ================================================================== THE THIRD
@S(8, 51, 60, "Everyone told me the third cat would be boring: two players beside the blanket shrug, BORING?")
def s08(t0, t1):
    blanket_scene()
    ks = []
    for i, (x, y) in enumerate(((-7.0, -1.0), (-6.4, -4.0))):
        k = townie(i + 3, t0, t1, "smug")
        stand(k, t0, (x, y, 0), (0, 0, 0))
        hold_net(k, t0, 2, 0.75, "low")
        ks.append(k)
    ks[0].pose(t0 + 0.3, armL=(20, 30)); ks[0].pose(t0 + 0.6, armL=(60, 70))
    ks[1].pose(t0 + 0.5, armL=(10, 10)); ks[1].pose(t0 + 0.8, armL=(55, 65))
    label("t_boring", "BORING?", (-6.6, -2.5, 7.4), 0.9, (0.6, 0.62, 0.66), 75, t_on=w(58))
    cam = Cam()
    cam.push(t0, t1, (-6.7, -2.5, 3.4), 17, 14.5, yaw=75, pitch=8, lens=26, yaw1=68)
    cam.handheld(0.8)
    sfx(w(58), "buzzer", 0.3)


@S(9, 60, 70, "But the first time, the third cat is a Rare!: Birdwatch walks in, blue pillar, swing, RARE! 3/3")
def s09(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "gasp")
    tc = min(t1 - 0.2, w(69) + 0.55)
    spot = swing_poses(M, tc)
    tsit = w(66)
    c = walker(COATS[2], t0, tsit, (spot[0] + 6, spot[1] - 5, 0), spot, 0.14, 28)
    sit_down(c, tsit, ME_SPOT)
    tr = w(69)
    aura(c, RARE, tr - 0.1, t_off=tc + 0.3, power=600)
    sparkle("rsp", (spot[0], spot[1], 1.5), tr, RARE, 18, 7, 1.5)
    label("t_rare", "RARE!", (0, spot[1], 4.2), 0.95, RARE, 0, t_on=tr)
    scoop(M, c, tc, spot, RARE, "c3")
    M.face(tr, "shock"); M.face(tc + 0.3, "joy")
    counter(2, t0, tc + 0.3, 0)
    counter(3, tc + 0.3, None, 0, color=RARE)
    look_at(M, t0 + 0.2, (4, -5, 1))
    cam = Cam()
    cam.push(t0, t1, (0, -0.6, 2.6), 16, 13, yaw=6, pitch=12, lens=24)
    cam.crash(tr, 24, 27, 0.1)
    cam.handheld(1.1)
    sfx(tr - 0.1, "rise", 0.6)
    sfx(tr, "sparkle", 0.8)
    sfx(tr + 0.1, "cheer", 0.6)


@S(10, 70, 76, "And then it got even better: close on Me, grinning, the Rare in the net held up")
def s10(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "smug", pose="show")
    mini = bag_cat(M, COATS[2])
    aura(mini, RARE, t0 + 0.01, r=1.0, z=0.8, power=200)
    cam = Cam()
    cam.push(t0, t1, (0, 0.6, 4.2), 12, 9.5, yaw=-14, pitch=6, lens=28)
    cam.handheld(0.8)
    sfx(t0, "ding", 0.4)


# ================================================================== DOUBLED
@S(11, 76, 86, "For three whole minutes, every coin I made was doubled: 2x MONEY and a 3:00 timer over the blanket")
def s11(t0, t1):
    blanket_scene()
    M = me_on_blanket(t0, t1, "joy", pose="raised")
    M.pose(t0, armL=(150, 30))
    for i, ct in enumerate(COATS):
        c = cat(ct, SPOTS[i], look=(0, -14, 1)); cb.wag(c, t0, t1, 0.45 + i * 0.05, 24)
        if i == 2:
            aura(c, RARE, t0 + 0.01, power=350)
    tx = w(85)
    label("t_2x", "2x MONEY", (0, 1.0, 9.8), 1.25, GOLD, 0, t_on=tx)
    ticks = ["3:00", "2:59", "2:58", "2:57"]
    ta = w(77)
    step = (t1 - ta) / len(ticks)
    for j, s in enumerate(ticks):
        label(f"t_tm{j}", s, (0, 1.0, 8.3), 0.95, (1, 1, 1), 0,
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
    cam.push(t0, t1, (0, 0.5, 4.6), 22, 18, yaw=0, pitch=12, lens=24)
    cam.crash(tx, 24, 29, 0.1)
    cam.handheld(1.0)
    sfx(ta, "ding", 0.5)
    sfx(tx, "cashier", 0.8)


# ================================================================== CAFE
@S(12, 86, 92, "I ran back to my cafe: Me runs toward the camera down the park path")
def s12(t0, t1):
    park_set()
    M = me(t0, t1, "joy")
    run(M, t0, t1, (0, 4, 0), (0, -14, 0))
    hold_net(M, t0, 3, 0.8, "low")
    cam = Cam()
    cam.track(M, t0, t1, offset=(1.5, -9.0, 1.2), look_up=2.6, lens=26)
    cam.handheld(1.3)
    sfx(t0, "footsteps", 0.7)
    sfx(t0, "whoosh", 0.4)


@S(13, 92, 96, "Coins on every table!: cats serve, coin stacks grow on six tables")
def s13(t0, t1):
    tables = cafe_room(t0, t1)
    spots = [(x + (0.5 if i % 2 else -0.5), y + 0.4, 2.62, 14 + (i * 3) % 7) for i, (x, y) in enumerate(tables)]
    coin_stacks("st", spots, t0 + 0.05, t1, 11)
    walker(COATS[0], t0, t1, (-11, -4.5, 0), (9, -4.5, 0), 0.16, 26)
    walker(COATS[1], t0, t1, (10, -11.5, 0), (-9, -11.5, 0), 0.16, 26)
    label("t_2xb", "2x", (0, 0, 7.0), 1.3, GOLD, 15, t_on=t0 + 0.1)
    cam = Cam()
    cam.push(t0, t1, (0, -4.5, 2.6), 22, 17, yaw=15, pitch=28, lens=24, yaw1=5)
    cam.handheld(0.8)
    sfx(t0, "crowd", 0.4)


# ================================================================== AGAIN
@S(14, 96, 104, "Twenty minutes later, the blanket was ready again: 20:00 ticks to READY, the ring pops back")
def s14(t0, t1):
    tr = w(102)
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


@S(15, 104, None, "Would you step on?: the empty glowing blanket, a cat peeks in, camera pushes in")
def s15(t0, t1):
    blanket_scene(t_ring=t0 + 0.01)
    c = walker(COATS[2], t0, t0 + 1.0, (6, -2, 0), (2.2, -0.4, 0), 0.13, 28)
    sit_down(c, t0 + 1.0, (0, -14, 1))
    label("t_q", "?", (0, 0.6, 5.2), 1.6, GOLD, 0, t_on=w(107))
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.4), 15, 10, yaw=-6, pitch=20, lens=24)
    cam.handheld(0.7)
    sfx(w(107), "ding", 0.5)
