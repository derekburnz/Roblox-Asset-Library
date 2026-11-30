"""Backup Home picture (Growth #5699): the first catch in the Alleyway, the net coming down over a Tabby, GOT ONE!
Real renders: the Alleyway's town buildings (scene.py), the Tabby (cut.py), the real avatar with the net.
python3 gotone.py"""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, "/mnt/project-files/Model-Agent/home-set-2026-11-21/src")
import home21 as H
T = H.T
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
B = "/mnt/project-files/Model-Agent/home-thumbs-2026-11-17/bacon-real/"
W, Hh = 1920, 1080

img = Image.open(os.path.join(HERE, "bg_alley.png")).convert("RGBA").filter(ImageFilter.GaussianBlur(6))
warm = H.burst((0.42, 0.42), (255, 236, 170), (240, 140, 60), n=18, alpha=50)
img = Image.blend(img, warm, 0.45)
H.glow(img, 1080, 600, 470, (255, 248, 210), 220)
cat = H.cut("/mnt/project-files/Model-Agent/home-thumbs-2026-11-16/src/cut/cat_Tabby.png", h=640, sat=1.2, con=1.06)
cat = cat.resize((int(cat.width * 1.08), int(cat.height * 0.94)), Image.LANCZOS)   # a squash as the net lands
H.hero(img, cat, 1090, 1010, rim=16, glow_rgb=(255, 230, 150), tilt=-6)
# the swoop: the hoop's path down onto the cat's head
from PIL import ImageDraw
lay = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
def bez(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]
# motion arcs on the hoop's leading side (the hoop swings down and right onto the cat)
for r, w, a, a0, a1 in ((185, 14, 190, -10, 55), (225, 10, 150, 0, 48), (262, 7, 110, 8, 40)):
    d.arc([785 - r, 130 - r, 785 + r, 130 + r], a0, a1, fill=(255, 255, 255, a), width=w)
img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))
H.hero(img, H.cut(B + "real_net.png", h=1250, flip=True), 330, 1230, rim=12, tilt=-10)
for x, y, s in ((1530, 420, 64), (770, 520, 40), (1500, 760, 44), (1380, 930, 28)):
    H.sparkle(img, x, y, s, (255, 252, 220))
T.word(img, "GOT ONE!", int(T.fit("GOT ONE!", 800, T.GOLD, start=260)), 1470, 165, T.GOLD, -4)
img.convert("RGB").save(os.path.join(OUT, "CatCafe_HomeBackup_GotOne_1920x1080.png"))
img.convert("RGB").resize((300, 169), Image.LANCZOS).save(os.path.join(OUT, "check_300w.png"))
img.convert("RGB").resize((150, 84), Image.LANCZOS).save(os.path.join(OUT, "check_150w.png"))
print("ok")
