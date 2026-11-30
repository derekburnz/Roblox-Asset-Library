"""The Town Square poster's safe fit (#5461 layout): the 1024x576 poster at 0.61 scale, placed at (200, 55), so the
dates sit 40 px above the face's bottom name bar; round it the same art blurred, with fresh snow. python3 safe.py"""
import os, random
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
src = Image.open(OUT + "UpdatePoster_Christmas_1024x576.png").convert("RGB")
W, H = src.size
bg = src.filter(ImageFilter.GaussianBlur(28))
bg = Image.blend(bg, Image.new("RGB", (W, H), (28, 44, 96)), 0.72)
k, x0, y0 = 0.61, 200, 55
fg = src.resize((int(W * k), int(H * k)), Image.LANCZOS)
m = Image.new("L", fg.size, 0)
ImageDraw.Draw(m).rounded_rectangle((14, 14, fg.width - 14, fg.height - 14), 30, fill=255)
bg.paste(fg, (x0, y0), m.filter(ImageFilter.GaussianBlur(10)))
rnd = random.Random(7); sl = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sl)
for _ in range(110):
    x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4)
    if x0 < x < x0 + fg.width and y0 < y < y0 + fg.height:
        continue
    sd.ellipse((x - r, y - r, x + r, y + r), fill=230)
bg.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), sl)
bg.save(OUT + "UpdatePoster_Christmas_Nov29_Safe_1024x576.png"); print("ok")
