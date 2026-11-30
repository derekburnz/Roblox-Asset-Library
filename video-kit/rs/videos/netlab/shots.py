from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
from rbx.v4 import *
from rbx.v4b import *
import math, os
V = Video(__file__)
story.bind(V)
COATS = ["Firefly", "Wisp", "Comet", "Aurora", "Neon", "Taxi", "Eclipse", "Gnome", "Balloon", "Duckling", "Birdwatch", "OldOak", "Midnight", "Gears", "Glimmer", "Toadstool"]

@S(1, 0, 6, "lineup")
def s01(t0, t1):
    park_set()
    for i, c in enumerate(COATS):
        x = (i % 4) * 3.4 - 5.1; y = (i // 4) * 4.0
        cat(c, (x, y, 0), look=(x, -20, 0), body="sit")
        label(f"l{i}", c, (x, y - 1.5, 3.2), 0.45, GOLD, 0)
    cam = Cam()
    cam.push(t0, t1, (0, 2, 2), 34, 34, yaw=0, pitch=30, lens=16)

@S(2, 6, 12, "stream leap")
def s02(t0, t1):
    woods2(clear_x=6)
    stream(t0, t1)
    c = cat("Moonstag", (-6, 0, 0), body="walk", s=1.45)
    leap(c, t0 + 0.5, t0 + 1.3, (-5, 0, 0.5), (5, 0, 0.5), h=3.0)
    splash("sp", (1.5, -1, 0.1), t0 + 0.4)
    cam = Cam()
    cam.push(t0, t1, (0, 2, 1.5), 14, 14, yaw=-15, pitch=8, lens=26)

@S(3, 12, 20, "catch")
def s03(t0, t1):
    park_set()
    M = me(t0, t1, "determined")
    stand(M, t0, (0, 0, 0), (0, -10, 0))
    hold_net(M, t0, 3, 0.8)
    swing_catch(M, t0 + 1.0, "Comet", color=EPIC, caught_label="CAUGHT!", cam_yaw=70)
    cam = Cam()
    cam.push(t0, t1, (0, -3, 2.5), 16, 16, yaw=70, pitch=8, lens=26)

@S(4, 20, 32, "poses side")
def s04(t0, t1):
    park_set()
    M = me(t0, t1, "happy")
    stand(M, t0, (0, 0, 0), (0, -10, 0))
    hold_net(M, t0, 3, 0.8, "ready")
    for k, p in enumerate(["ready", "low", "raised", "show", "windup", "strike"]):
        net_pose(M, t0 + 1 + k * 1.5, p, interp="CONSTANT")
    cam = Cam()
    cam.push(t0, t1, (0, 0, 3), 15, 15, yaw=float(os.environ.get("CAMYAW", "90")), pitch=5, lens=30)
