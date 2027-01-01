#!/usr/bin/env python3
"""sheets.py: draw every Part model of the pack on picture sheets, one sheet per family, so a model can be picked by eye.

    python3 clean-a-cat/_pack/sheets.py            every family
    python3 clean-a-cat/_pack/sheets.py pets npcs   only these

It reads the `.model.json` files themselves (no Blender, no Studio), so it covers every model, also the ones that
have no preview picture. It is a plain drawing: flat colours, one light, no see-through parts, a three-quarter view
from the front. The real previews from Blender are in each family's `previews/` folder.

Writes `clean-a-cat/models/<family>/sheet*.jpg`. Needs numpy and Pillow.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
MODELS = HERE.parent / "models"
SS = 2  # draw at twice the size, then shrink: smooth edges
BG = (246, 243, 238)


def unit_box():
    v = np.array([[x, y, z] for x in (-0.5, 0.5) for y in (-0.5, 0.5) for z in (-0.5, 0.5)], float)
    quads = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    tris = [t for a, b, c, d in quads for t in ((a, b, c), (a, c, d))]
    return v, np.array(tris)


def unit_wedge():
    # Roblox wedge: full height at the back (+Z), nothing at the front (-Z)
    v = np.array([[-0.5, -0.5, -0.5], [0.5, -0.5, -0.5], [-0.5, -0.5, 0.5], [0.5, -0.5, 0.5], [-0.5, 0.5, 0.5], [0.5, 0.5, 0.5]], float)
    tris = [(0, 1, 3), (0, 3, 2), (2, 3, 5), (2, 5, 4), (0, 4, 5), (0, 5, 1), (0, 2, 4), (1, 5, 3)]
    return v, np.array(tris)


def unit_cylinder(n=14):
    # Roblox cylinder: its axis is X
    ring = [(0.5 * math.cos(2 * math.pi * i / n), 0.5 * math.sin(2 * math.pi * i / n)) for i in range(n)]
    v = [[-0.5, y, z] for y, z in ring] + [[0.5, y, z] for y, z in ring] + [[-0.5, 0, 0], [0.5, 0, 0]]
    tris = []
    for i in range(n):
        j = (i + 1) % n
        tris += [(i, j, n + j), (i, n + j, n + i), (2 * n, j, i), (2 * n + 1, n + i, n + j)]
    return np.array(v, float), np.array(tris)


def unit_ball(n=12, m=7):
    v = [[0, 0.5, 0]]
    for a in range(1, m):
        th = math.pi * a / m
        for b in range(n):
            ph = 2 * math.pi * b / n
            v.append([0.5 * math.sin(th) * math.cos(ph), 0.5 * math.cos(th), 0.5 * math.sin(th) * math.sin(ph)])
    v.append([0, -0.5, 0])
    last = len(v) - 1
    tris = []
    for b in range(n):
        tris.append((0, 1 + b, 1 + (b + 1) % n))
        tris.append((last, 1 + (m - 2) * n + (b + 1) % n, 1 + (m - 2) * n + b))
    for a in range(m - 2):
        for b in range(n):
            p, q = 1 + a * n + b, 1 + a * n + (b + 1) % n
            tris += [(p, p + n, q + n), (p, q + n, q)]
    return np.array(v, float), np.array(tris)


SHAPES = {"Block": unit_box(), "Wedge": unit_wedge(), "Cylinder": unit_cylinder(), "Ball": unit_ball()}
MESH_TO_SHAPE = {"Sphere": "Ball", "Cylinder": "Cylinder", "Brick": "Block", "Wedge": "Wedge", "Head": "Ball"}


def colour(props) -> tuple[float, float, float]:
    c = props.get("Color") or props.get("Color3uint8")
    if isinstance(c, dict):
        c = next(iter(c.values()))
    if not c:
        return (0.64, 0.64, 0.64)
    c = [float(x) for x in c]
    return tuple(x / 255 if max(c) > 1.0 else x for x in c)  # type: ignore[return-value]


# child Models the game keeps hidden until a pet is starred up: leave them out of the drawing
HIDDEN = ("_Star2", "_Star3")


def parts(node, out):
    cls = node.get("className")
    props = node.get("properties", {})
    if cls in ("Part", "WedgePart") and "CFrame" in props and float(props.get("Transparency", 0) or 0) < 0.6:
        cf = props["CFrame"].get("CFrame", props["CFrame"])
        size = np.array(props.get("Size", [1, 1, 1]), float)
        shape = "Wedge" if cls == "WedgePart" else str(props.get("Shape", "Block"))
        for child in node.get("children", []):
            if child.get("className") == "SpecialMesh":
                cp = child.get("properties", {})
                shape = MESH_TO_SHAPE.get(str(cp.get("MeshType", "Head")), shape)
                size = size * np.array(cp.get("Scale", [1, 1, 1]), float)
        if shape == "Ball" and cls == "Part" and "Shape" in props:
            size = np.full(3, size.min())  # a Ball part is as wide as its smallest side
        if shape not in SHAPES:
            shape = "Block"
        # Rojo writes the rotation as three rows; a point goes to world with R @ p
        out.append((shape, size, np.array(cf["position"], float), np.array(cf["orientation"], float), colour(props)))
    for child in node.get("children", []):
        if str(child.get("name", "")).endswith(HIDDEN):
            continue
        parts(child, out)
    return out


# the camera: in front of the model (Roblox front is -Z), a little to the side and above
YAW, PITCH = math.radians(32), math.radians(22)
_cy, _sy, _cp, _sp = math.cos(YAW), math.sin(YAW), math.cos(PITCH), math.sin(PITCH)
VIEW = np.array([[_cy, 0, _sy], [0, 1, 0], [-_sy, 0, _cy]]).T @ np.array([[1, 0, 0], [0, _cp, _sp], [0, -_sp, _cp]]).T
# screen x is right, screen y is up, depth grows away from the eye. The eye is on the model's front side (-Z), where
# world +X is on the left, so X is flipped.
FLIP = np.diag([-1.0, 1.0, 1.0])
LIGHT = np.array([-0.35, 0.8, -0.5])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def render(path: Path, px: int) -> Image.Image:
    model = json.loads(path.read_text(encoding="utf-8"))
    tri_xyz, tri_col = [], []
    for shape, size, pos, rot, col in parts(model, []):
        v, t = SHAPES[shape]
        world = (v * size) @ rot.T + pos
        cam = (world @ FLIP) @ VIEW
        a, b, c = cam[t[:, 0]], cam[t[:, 1]], cam[t[:, 2]]
        n = np.cross(b - a, c - a)
        ln = np.linalg.norm(n, axis=1)
        keep = ln > 1e-9
        n = n[keep] / ln[keep, None]
        flip = n[:, 2] > 0  # make every normal face the eye, so winding does not matter
        n[flip] *= -1
        shade = 0.55 + 0.45 * np.clip(n @ LIGHT, 0, 1)
        tri_xyz.append(np.stack([a[keep], b[keep], c[keep]], axis=1))
        tri_col.append(np.clip(np.outer(shade, np.array(col)) * 255, 0, 255))
    size = px * SS
    img = np.empty((size, size, 3), np.uint8)
    img[:] = BG
    if not tri_xyz:
        return Image.fromarray(img).resize((px, px), Image.LANCZOS)
    xyz = np.concatenate(tri_xyz)
    col = np.concatenate(tri_col)
    lo, hi = xyz[..., :2].reshape(-1, 2).min(0), xyz[..., :2].reshape(-1, 2).max(0)
    scale = 0.9 * size / max(float((hi - lo).max()), 1e-6)
    mid = (lo + hi) / 2
    sx = (xyz[..., 0] - mid[0]) * scale + size / 2
    sy = size / 2 - (xyz[..., 1] - mid[1]) * scale
    sz = xyz[..., 2]
    zbuf = np.full((size, size), np.inf)
    for i in range(len(xyz)):
        x0, x1, x2 = sx[i]
        y0, y1, y2 = sy[i]
        minx, maxx = max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, size - 1)
        miny, maxy = max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, size - 1)
        if minx > maxx or miny > maxy:
            continue
        den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(den) < 1e-9:
            continue
        gx, gy = np.meshgrid(np.arange(minx, maxx + 1) + 0.5, np.arange(miny, maxy + 1) + 0.5)
        w0 = ((y1 - y2) * (gx - x2) + (x2 - x1) * (gy - y2)) / den
        w1 = ((y2 - y0) * (gx - x2) + (x0 - x2) * (gy - y2)) / den
        w2 = 1 - w0 - w1
        z = w0 * sz[i, 0] + w1 * sz[i, 1] + w2 * sz[i, 2]
        zwin = zbuf[miny : maxy + 1, minx : maxx + 1]
        hit = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & (z < zwin)
        zwin[hit] = z[hit]
        img[miny : maxy + 1, minx : maxx + 1][hit] = col[i]
    return Image.fromarray(img).resize((px, px), Image.LANCZOS)


def font(size: int):
    for name in ("DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def sheet(files: list[Path], out: Path, title: str, cell: int, cols: int, strip: str) -> None:
    rows = math.ceil(len(files) / cols)
    label, head = 18, 34
    img = Image.new("RGB", (cols * cell, head + rows * (cell + label)), BG)
    draw = ImageDraw.Draw(img)
    draw.text((8, 8), title, fill=(60, 50, 45), font=font(17))
    small = font(11)
    for i, f in enumerate(files):
        x, y = (i % cols) * cell, head + (i // cols) * (cell + label)
        img.paste(render(f, cell), (x, y))
        name = f.name.replace(".model.json", "").replace(strip, "")
        width = draw.textlength(name, font=small)
        draw.text((x + max((cell - width) / 2, 2), y + cell + 2), name, fill=(60, 50, 45), font=small)
    img.save(out, quality=82, optimize=True)
    print(f"sheets.py: {out.relative_to(MODELS.parent.parent)}  {len(files)} models")


CAT_POSES = [("", "walking"), ("_Dirty", "dirty, walking"), ("_Sit", "sitting"), ("_Loaf", "held as a loaf")]


def main() -> int:
    want = set(sys.argv[1:])
    for fam in sorted(p.name for p in MODELS.iterdir() if p.is_dir()):
        files = sorted((MODELS / fam).glob("*.model.json"))
        if not files or (want and fam not in want):
            continue
        strip = files[0].name.split("_")[0] + "_" + files[0].name.split("_")[1] + "_"
        if fam == "cats":
            names = sorted({f.name.replace(".model.json", "").split("_")[2] for f in files})
            for suffix, words in CAT_POSES:
                picked = [MODELS / fam / f"CleanACat_Cat_{n}{suffix}.model.json" for n in names]
                picked = [p for p in picked if p.exists()]
                sheet(picked, MODELS / fam / f"sheet{suffix.lower().replace('_', '-') or '-walk'}.jpg",
                      f"Clean a Cat cats, {words}: {len(picked)} models (drawn from the Part models by sheets.py)", 150, 12, strip)
        else:
            big = fam in ("areas",)
            sheet(files, MODELS / fam / "sheet.jpg",
                  f"Clean a Cat {fam}: {len(files)} models (drawn from the Part models by sheets.py)", 300 if big else 190, 6 if big else 8, strip)
    return 0


if __name__ == "__main__":
    sys.exit(main())
