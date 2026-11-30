"""Christmas launch Home set (#5646): four 1920x1080 tiles and a draft sheet, from real renders of the Snowglobe Village
set, portal globe and the eight event cats (scene.py, cut.py). python3 xmas.py <out dir>"""
import os, sys, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, "/mnt/project-files/Model-Agent/home-set-2026-11-21/src")
import home21 as H
T = H.T
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, "cut") + "/"
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
B = "/mnt/project-files/Model-Agent/home-thumbs-2026-11-17/bacon-real/"
W, Hh = 1920, 1080
CANDY = ((255, 255, 255), (255, 222, 222), (150, 12, 24))


def bg(name, blur, dark=1.0):
    im = Image.open(os.path.join(HERE, name)).convert("RGBA")
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0:
        im = Image.blend(Image.new("RGBA", im.size, (10, 16, 50, 255)), im, dark)
    return im


def snow(img, n=160, seed=3):
    rnd = random.Random(seed); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, Hh), rnd.choice((4, 5, 6, 8, 10))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(150, 235)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))


def lights(img, y0=26):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(x, y0 + 26 * math.sin(x / W * math.pi * 3) ** 2) for x in range(-20, W + 40, 8)]
    d.line(pts, fill=(30, 40, 30, 255), width=5)
    cols = [(240, 60, 60), (255, 210, 60), (70, 200, 110), (80, 160, 255), (255, 130, 200)]
    for i, x in enumerate(range(40, W, 108)):
        y = y0 + 26 * math.sin(x / W * math.pi * 3) ** 2 + 8; c = cols[i % 5]
        H.glow(img, x, int(y + 22), 34, c, 120)
        d.rounded_rectangle([x - 14, y, x + 14, y + 44], 13, fill=c + (255,)); d.rectangle([x - 8, y - 8, x + 8, y + 4], fill=(90, 90, 90, 255))
    img.alpha_composite(lay)


def word(img, s, cx, cy, style, max_w, tilt=-3):
    T.word(img, s, int(T.fit(s, max_w, style, start=230)), cx, cy, style, tilt)


def tile1():  # walk into the giant snow globe
    img = bg("bg_dusk.png", 7, 0.8)
    H.glow(img, 1220, 560, 520, (190, 225, 255), 200)
    H.hero(img, H.cut(C + "portal.png", h=900, sat=1.15), 1250, 1010, rim=16, glow_rgb=(170, 220, 255))
    H.hero(img, H.cut(B + "real_point.png", h=860), 400, 1160, rim=12, tilt=3)
    snow(img); lights(img)
    word(img, "WALK INSIDE!", 1190, 180, CANDY, 980)
    return img


def tile2():  # the Mythical star cat
    img = H.burst((0.63, 0.5), (255, 214, 110), (205, 35, 50), n=18, ray=(255, 240, 170), alpha=60)
    H.glow(img, 1220, 540, 470, (255, 240, 170), 230)
    H.hero(img, H.cut(C + "c_StarTopper.png", h=880, sat=1.2), 1230, 960, rim=18, glow_rgb=(255, 225, 110), tilt=-4)
    H.hero(img, H.cut(B + "real_cheer.png", h=900), 400, 1150, rim=12, tilt=4)
    for x, y, s in ((1700, 230, 80), (860, 560, 50), (1720, 720, 44), (1600, 870, 30)):
        H.sparkle(img, x, y, s, (255, 250, 210))
    snow(img, 90, 7)
    word(img, "STAR CAT!", 600, 170, T.GOLD, 860, tilt=-4)
    return img


def tile3():  # the village with the event cats lined up
    img = bg("bg_dusk.png", 3, 0.92)
    row = (("c_Gingerbread", 190, 900, 290), ("c_Snowball", 440, 915, 310), ("c_CandyCane", 700, 935, 330),
           ("c_Tinsel", 1740, 900, 290), ("c_Mistletoe", 1490, 915, 310), ("c_Jingle", 1230, 935, 330))
    for n, x, y, h in row:
        H.hero(img, H.cut(C + n + ".png", h=h), x, y, rim=10)
    H.hero(img, H.cut(C + "c_SugarPlum.png", h=430, sat=1.2), 965, 960, rim=12, glow_rgb=(255, 170, 230))
    snow(img, 140, 11); lights(img)
    word(img, "CHRISTMAS CATS!", 960, 200, CANDY, 1320, tilt=-2)
    return img


def tile4():  # catch one in the village
    img = bg("bg_dusk.png", 8, 0.85)
    H.glow(img, 1250, 520, 460, (255, 200, 240), 210)
    H.hero(img, H.cut(C + "c_SugarPlum.png", h=800, sat=1.2), 1260, 940, rim=16, glow_rgb=(255, 170, 230), tilt=-5)
    H.hero(img, H.cut(B + "real_net.png", h=980, flip=True), 330, 1200, rim=12, tilt=-6)
    H.sparkle(img, 1690, 260, 70); H.sparkle(img, 880, 420, 44); H.sparkle(img, 1660, 700, 36)
    snow(img, 140, 5)
    word(img, "CATCH CUTE CATS", 900, 170, T.WHITE, 1300)
    return img


def sheet(tiles, names):
    pad = 24; tw, th = 900, 506
    sh = Image.new("RGB", (pad + 2 * (tw + pad), 80 + 2 * (th + 60 + 190) + pad), (30, 28, 36)); d = ImageDraw.Draw(sh)
    f = ImageFont.truetype(T.FONT, 34); fs = ImageFont.truetype("/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/LilitaOne-Regular.ttf", 24)
    d.text((pad, 20), "Christmas launch Home set draft (Dec 1): nothing uploads before Derek's OK", font=f, fill=(255, 240, 200))
    for i, (t, n) in enumerate(zip(tiles, names)):
        x = pad + (i % 2) * (tw + pad); y = 80 + (i // 2) * (th + 60 + 190)
        sh.paste(t.convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 8), n, font=fs, fill=(230, 230, 240))
        sh.paste(t.convert("RGB").resize((300, 169), Image.LANCZOS), (x, y + th + 44))
        sh.paste(t.convert("RGB").resize((150, 84), Image.LANCZOS), (x + 320, y + th + 44))
    return sh


if __name__ == "__main__":
    names = ["1 Walk into the snow globe", "2 The Mythical star cat", "3 Christmas cats in the village", "4 Catch one (page thumb A look)"]
    files = ["CatCafe_Xmas_1_WalkInside", "CatCafe_Xmas_2_StarCat", "CatCafe_Xmas_3_ChristmasCats", "CatCafe_Xmas_4_CatchCuteCats"]
    tiles = [tile1(), tile2(), tile3(), tile4()]
    for t, n in zip(tiles, files):
        t.convert("RGB").save(os.path.join(OUT, n + "_1920x1080.png"))
    sheet(tiles, names).save(os.path.join(OUT, "DRAFT_SHEET_christmas_home_2026-12-01.png"))
    print("ok")
