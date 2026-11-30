"""Rainbow coat for video renders, the same rule as the game (games/cat-cafe/src/client/Effects/Rainbow.luau,
Presets.rainbow, Logic.rainbow*). Six hues flow nose to tail, one lap every 3 s; stripes and patches show as darker
bands, pale marks as paler bands; eyes, nose, mouth, blush, props and outfits keep their own colours.

Two ways to use it:
1. A still rainbow model (the game's "still bands", t = 0), as a new model.json any pipeline can load:
     python3 rainbow_coat.py <in.model.json> <out.model.json> [t]
2. Flowing bands in Blender, on the objects rbx_preview.build() made from the same model.json (same part order):
     import rainbow_coat as RC
     objs = rbx_preview.build(path, "cat")
     RC.keyframe_flow(objs, RC.plan(path), fps=30, start=1, end=150)
   Each coat object gets its own material copy; its Base Color is keyframed every 2 frames.
The model's front is -Z in Roblox space (the nose), which is what the game reads from the pivot."""
import json
import sys

HUES = [(255, 72, 88), (255, 150, 48), (255, 222, 60), (84, 214, 112), (72, 182, 255), (168, 108, 255)]
HUES = [tuple(c / 255 for c in h) for h in HUES]
PERIOD, SPREAD, LEAST, LIFT, KEEP = 3.0, 1.0, 0.7, 0.5, 0.2
PIECES = {"Body", "Head", "EarL", "EarR", "Tail", "LegF1", "LegF2", "LegB1", "LegB2"}


def _walk(node, out):
    if node.get("className") in ("Part", "WedgePart"):
        out.append(node)
    for c in node.get("children", []):
        _walk(c, out)


def _cf(p):
    cf = p["CFrame"]
    return cf.get("CFrame", cf)


def _size(p):
    s = p["Size"]
    return s["Vector3"] if isinstance(s, dict) else s


def _col(p):
    c = p["Color"]
    return c["Color3"] if isinstance(c, dict) else c


def _light(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def plan(path_or_tree):
    """One entry per part in walk order: None for a part the coat leaves alone, else (phase, shade, lift)."""
    tree = path_or_tree if isinstance(path_or_tree, dict) else json.load(open(path_or_tree))
    parts = []
    _walk(tree, parts)
    piece_of = []
    biggest = {}
    for n in parts:
        tail = n.get("name", "").rsplit("_", 1)[-1]
        piece = tail if tail in PIECES else None
        piece_of.append(piece)
        if piece:
            biggest[piece] = max(biggest.get(piece, 0), max(_size(n["properties"])))
    coat, zs, body, body_len, lightest = [], [], None, -1, 0
    for n, piece in zip(parts, piece_of):
        p = n["properties"]
        if piece is None or max(_size(p)) < biggest[piece] * KEEP:
            coat.append(False)
            continue
        coat.append(True)
        zs.append(_cf(p)["position"][2])
        lightest = max(lightest, _light(_col(p)))
        if piece == "Body" and max(_size(p)) > body_len:
            body, body_len = n, max(_size(p))
    front, back = (min(zs), max(zs)) if zs else (0, 0)
    main = _light(_col(body["properties"])) if body else lightest
    out = []
    for n, on in zip(parts, coat):
        if not on:
            out.append(None)
            continue
        p = n["properties"]
        light, z = _light(_col(p)), _cf(p)["position"][2]
        phase = 0 if back - front <= 1e-6 else min(1, max(0, (z - front) / (back - front)))
        shade = 1 if main <= 1e-6 else LEAST + (1 - LEAST) * min(1, max(0, light / main))
        lift = 0 if (light <= main or main >= 1) else LIFT * min(1, max(0, (light - main) / (1 - main)))
        out.append((phase, shade, lift))
    return out


def colour(entry, t=0.0):
    """sRGB 0 to 1 colour of a coat part `t` seconds in."""
    phase, s, w = entry
    u = (phase * SPREAD - t / PERIOD) % 1 * len(HUES)
    i = int(u)
    a, b = HUES[i % 6], HUES[(i + 1) % 6]
    h = [a[k] + (b[k] - a[k]) * (u - i) for k in range(3)]
    return [h[k] * s + (1 - h[k] * s) * w for k in range(3)]


def paint_json(src, dst, t=0.0):
    tree = json.load(open(src))
    parts = []
    _walk(tree, parts)
    for n, e in zip(parts, plan(tree)):
        if e is not None:
            p = n["properties"]
            c = colour(e, t)
            if isinstance(p["Color"], dict):
                p["Color"]["Color3"] = c
            else:
                p["Color"] = c
    json.dump(tree, open(dst, "w"))


def _lin(c):
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def keyframe_flow(objs, entries, fps=30, start=1, end=150, step=2):
    for ob, e in zip(objs, entries):
        if e is None:
            continue
        mat = ob.data.materials[0].copy()
        ob.data.materials[0] = mat
        sock = mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        for f in range(start, end + 1, step):
            sock.default_value = (*_lin(colour(e, (f - start) / fps)), 1)
            sock.keyframe_insert("default_value", frame=f)


if __name__ == "__main__":
    paint_json(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.0)
    print("ok", sys.argv[2])
