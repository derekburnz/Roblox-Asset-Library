"""Christmas Event banner (#5153; Dec 1 date for #5287). Needs a_scene.png (scene.py cut-out) beside it. python3 poster.py [scene.png]"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, random, sys
S = os.path.dirname(os.path.abspath(__file__)) + "/"
FD = "/home/claude/Cat-cafe-library/library/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg = lambda s: ImageFont.truetype(FD + "LuckiestGuy-Regular.ttf", int(s))
lo = lambda s: ImageFont.truetype(FD + "LilitaOne-Regular.ttf", int(s))
SCENE = sys.argv[1] if len(sys.argv) > 1 else S + "a_scene.png"
RED, DRED, CREAM, GOLD = (214, 48, 58), (120, 18, 30), (255, 248, 232), (255, 210, 90)


def make(W, H, name):
    wide = W > H
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(int(22 + 30 * t), int(36 + 50 * t), int(82 + 60 * t)))
    # warm room glow behind the scene
    g = Image.new("L", (W, H), 0); cy = H * (0.62 if wide else 0.6)
    ImageDraw.Draw(g).ellipse((W * 0.5 - H * 0.75, cy - H * 0.42, W * 0.5 + H * 0.75, cy + H * 0.42), fill=170)
    im.paste(Image.new("RGB", (W, H), (255, 190, 120)), (0, 0), g.filter(ImageFilter.GaussianBlur(H * 0.14)))
    # snow: soft back flakes then sharp front flakes
    rnd = random.Random(12)
    for layer, (n, rmin, rmax, blur, a) in enumerate(((260, 2, 5, 2, 150), (90, 4, 9, 0, 230))):
        sl = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sl)
        for _ in range(int(n * W * H / (1920 * 1080))):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(rmin, rmax) * W / 1920
            sd.ellipse((x - r, y - r, x + r, y + r), fill=a)
        if blur: sl = sl.filter(ImageFilter.GaussianBlur(blur))
        im.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), sl)
    # string lights across the top
    d = ImageDraw.Draw(im)
    bulbs = [(255, 90, 90), (255, 214, 90), (110, 220, 140), (110, 170, 255), (255, 150, 220)]
    for row, (y0, sag) in enumerate(((H * 0.0, H * 0.06),)):
        pts = [(x, y0 + sag * math.sin(math.pi * ((x % (W / 3)) / (W / 3)))) for x in range(0, W + 1, 4)]
        d.line(pts, fill=(30, 50, 40), width=max(3, W // 600))
        gl = Image.new("RGB", (W, H), (0, 0, 0)); gm = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(gm)
        n = 18 if wide else 12
        for i in range(n):
            x = (i + 0.5) * W / n; y = y0 + sag * math.sin(math.pi * ((x % (W / 3)) / (W / 3))) + W * 0.012
            r = W * 0.03; gd.ellipse((x - r, y - r, x + r, y + r), fill=120)
        im.paste(Image.new("RGB", (W, H), (255, 220, 160)), (0, 0), gm.filter(ImageFilter.GaussianBlur(W * 0.012)))
        d = ImageDraw.Draw(im)
        for i in range(n):
            x = (i + 0.5) * W / n; y = y0 + sag * math.sin(math.pi * ((x % (W / 3)) / (W / 3))) + W * 0.012
            rw, rh = W * 0.0075, W * 0.011
            d.rectangle((x - rw * 0.6, y - rh * 1.25, x + rw * 0.6, y - rh * 0.7), fill=(90, 100, 90))
            d.ellipse((x - rw, y - rh, x + rw, y + rh), fill=bulbs[i % len(bulbs)])
    # the scene
    a = Image.open(SCENE).convert("RGBA"); a = a.crop(a.getbbox())
    k = min(W * (0.8 if wide else 0.96) / a.width, H * (0.66 if wide else 0.58) / a.height)
    a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
    ax = (W - a.width) // 2; ay = int(H * 0.935 - a.height) if wide else int((H * 0.27 + H * 0.87 - a.height) / 2)
    sh = Image.new("L", (W, H), 0); sh.paste(a.getchannel("A"), (ax, ay + int(H * 0.015)))
    im.paste(Image.new("RGB", (W, H), (10, 15, 40)), (0, 0), sh.filter(ImageFilter.GaussianBlur(H * 0.02)).point(lambda v: int(v * 0.55)))
    im.paste(a, (ax, ay), a)
    d = ImageDraw.Draw(im)
    # title
    ts = W * (0.098 if wide else 0.122); T = lg(ts); title = "CHRISTMAS EVENT"
    tw = d.textlength(title, font=T)
    if tw > W * 0.76: ts *= W * 0.76 / tw; T = lg(ts); tw = d.textlength(title, font=T)
    ty = H * (0.085 if wide else 0.085)
    d.text(((W - tw) / 2 + ts * 0.05, ty + ts * 0.07), title, font=T, fill=(10, 15, 40), stroke_width=int(ts * 0.09), stroke_fill=(10, 15, 40))
    d.text(((W - tw) / 2, ty), title, font=T, fill=CREAM, stroke_width=int(ts * 0.085), stroke_fill=RED)
    sub = "Holiday update"; Sf = lo(ts * 0.42); sw = d.textlength(sub, font=Sf)
    d.text(((W - sw) / 2, ty + ts * 1.0), sub, font=Sf, fill=(255, 255, 255), stroke_width=int(ts * 0.045), stroke_fill=(20, 30, 70))
    # date pill over the floor front, clear of the bottom 5%
    f = lo(ts * (0.36 if wide else 0.44)); t = os.environ.get("XMAS_DATES", "DEC 1 TO JAN 3"); tw = d.textlength(t, font=f)
    px = f.size * 0.7; bx = (W - tw) / 2; by = H * (0.875 if wide else 0.885)
    d.rounded_rectangle((bx - px, by - f.size * 0.3, bx + tw + px, by + f.size * 1.25), f.size * 0.75, fill=RED, outline=GOLD, width=max(4, int(W / 380)))
    d.text((bx, by), t, font=f, fill=(255, 255, 255))
    im.save(name); print(name)


OUT = os.path.dirname(S.rstrip("/")) + "/"
make(1920, 1080, OUT + "CatCafe_Event_Christmas_1920x1080.png")
make(1200, 1200, OUT + "CatCafe_Event_Christmas_1200x1200.png")
make(1024, 576, OUT + "UpdatePoster_Christmas_1024x576.png")
Image.open(OUT + "CatCafe_Event_Christmas_1920x1080.png").resize((300, 169), Image.LANCZOS).save(OUT + "check_300w.png")
