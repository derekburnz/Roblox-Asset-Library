"""A cat's walking model posed as the game holds it in the arms (shared/Catching.luau HELD_TURNS and HELD_EYES):
legs tucked, head down, tail curled round, eyes shut. Writes a posed model.json for cut.py.
python3 held_pose.py <in.model.json> <out.model.json>"""
import json, math, sys
import numpy as np

TURNS = {"LegF1": (-90, 0, -30), "LegF2": (-90, 0, 30), "LegB1": (90, 0, -26), "LegB2": (90, 0, 26),
         "Head": (-40, 0, 0), "Tail": (71.7, 49.6, -66.5)}
EYES = 0.12


def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def cf(p):
    c = p["CFrame"]; c = c.get("CFrame", c)
    return c


def pivot(n):
    c = n["properties"]["WorldPivotData"]["OptionalCFrame"]
    return np.array(c["position"], float), np.array(c["orientation"], float)


def parts(n, out):
    if n.get("className") in ("Part", "WedgePart"):
        out.append(n)
    for c in n.get("children", []):
        parts(c, out)
    return out


def move(n, f):
    """f(pos, rot) -> (pos, rot) on every part under n."""
    for p in parts(n, []):
        c = cf(p["properties"])
        pos, rot = f(np.array(c["position"], float), np.array(c["orientation"], float))
        c["position"], c["orientation"] = pos.tolist(), rot.tolist()


def walk(n, fn):
    fn(n)
    for c in n.get("children", []):
        walk(c, fn)


def pose(tree):
    def eyes(n):
        name = n.get("name", "")
        if n.get("className") == "Model" and name.rsplit("_", 1)[-1] in ("Eye1", "Eye2"):
            P, _ = pivot(n)
            for p in parts(n, []):
                pr = p["properties"]; c = cf(pr)
                c["position"][1] = P[1] + (c["position"][1] - P[1]) * EYES
                s = pr["Size"]; s = s["Vector3"] if isinstance(s, dict) else s
                s[1] *= EYES
    walk(tree, eyes)

    def turn(n):
        name = n.get("name", "")
        piece = name.rsplit("_", 1)[-1]
        if n.get("className") == "Model" and piece in TURNS and name.count("_") == 3:
            P, PR = pivot(n)
            x, y, z = (math.radians(a) for a in TURNS[piece])
            R = PR @ (rx(x) @ ry(y) @ rz(z)) @ PR.T          # piece:PivotTo(pivot * CFrame.Angles(x, y, z))
            move(n, lambda pos, rot: (P + R @ (pos - P), R @ rot))
    for c in tree.get("children", []):
        walk(c, turn)
    return tree


if __name__ == "__main__":
    t = pose(json.load(open(sys.argv[1])))
    json.dump(t, open(sys.argv[2], "w"))
    print("ok", sys.argv[2])
