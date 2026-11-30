"""Christmas take on the live Moonstag icon (K7b orange): same picture, plus falling snow and a string of lights at the
top. Option for Growth's Dec 1 swap (#5646). python3 icon_xmas.py"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter
K = "/mnt/project-files/Model-Agent/icon-k2-fullbacon-2026-11-20/"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "icon")
sys.path.insert(0, "/mnt/project-files/Model-Agent/home-set-2026-11-21/src")
import home21 as H
S = 1024
img = Image.open(K + "CatCafe_GameIcon_K7b_Moonstag_orange_Plain_1024.png").convert("RGBA")
rnd = random.Random(8); lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
px = img.load(); n = 0
while n < 55:
    x, y, r = rnd.uniform(0, S), rnd.uniform(90, S), rnd.choice((6, 8, 10, 13))
    ok = all((lambda p: p[0] > 200 and p[2] < 175 and p[1] > 100)(px[min(S - 1, max(0, int(x + dx))), min(S - 1, max(0, int(y + dy)))])
             for dx in (-r - 8, 0, r + 8) for dy in (-r - 8, 0, r + 8))
    if not ok: continue
    n += 1
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(170, 240)))
img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
yy = lambda x: 18 + 34 * math.sin(x / S * math.pi * 2) ** 2
d.line([(x, yy(x)) for x in range(-10, S + 20, 6)], fill=(30, 45, 30, 255), width=7)
cols = [(240, 50, 50), (255, 210, 50), (60, 200, 100), (70, 150, 255)]
H.W = H.H = S
for i, x in enumerate(range(50, S, 125)):
    y = yy(x) + 8; c = cols[i % 4]
    H.glow(img, x, int(y + 30), 46, c, 140)
    d.rounded_rectangle([x - 19, y, x + 19, y + 58], 18, fill=c + (255,)); d.rectangle([x - 11, y - 10, x + 11, y + 6], fill=(90, 90, 90, 255))
img.alpha_composite(lay)
os.makedirs(OUT, exist_ok=True)
img.convert("RGB").save(os.path.join(OUT, "CatCafe_GameIcon_K7b_Moonstag_Xmas_1024.png"))
img.convert("RGB").resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "CatCafe_GameIcon_K7b_Moonstag_Xmas_512.png"))
img.convert("RGB").resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, "check_150.png"))
print("ok")
