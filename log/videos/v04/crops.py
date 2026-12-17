"""2:3 portrait shots for v04, tinted to the brand paper. Usage: crops.py <dir with pg-1.png, pg-2.png (300 dpi pages of US121992.pdf); ../lock/pg-1.png is US122038 page 1> <out dir>
Coordinates are in page pixels / 1.7047 (a 1361 px wide view of the page)."""
import os, sys
from PIL import Image, ImageDraw, ImageChops, ImageFont
src, out = sys.argv[1:3]
RED, HL, PAPER, INK = (230, 59, 46), (255, 210, 63), (243, 237, 224), (22, 22, 22)
K = 2320 / 1361
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../brand/fonts")
p1, p2 = (Image.open(f"{src}/pg-{n}.png").convert("RGB") for n in (1, 2))
W, H = 1400, 2100
def cut(p, b): return p.crop(tuple(int(v * K) for v in b))
def fit(im, w): return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def page(parts, name):
    """parts: (image, x, y)"""
    pg = Image.new("RGB", (W, H), "white")
    for im, x, y in parts: pg.paste(im, (x, y))
    ImageChops.multiply(pg, Image.new("RGB", pg.size, PAPER)).save(f"{out}/{name}.png")
def mark(name, *boxes, w=20):
    im = Image.open(f"{out}/{name}.png"); d = ImageDraw.Draw(im)
    for b in boxes: d.ellipse(b, outline=RED, width=w)
    im.save(f"{out}/{name}.png")
def glow(im, boxes):
    m = Image.new("RGB", im.size, "white"); d = ImageDraw.Draw(m)
    for b in boxes: d.rectangle(b, fill=HL)
    return ImageChops.multiply(im, m)
F1, F2 = (478, 960, 1003, 1070), (420, 1122, 1058, 1250)
def wipe(im, *bs):
    d = ImageDraw.Draw(im)
    for b in bs: d.rectangle([v * K for v in b], fill="white")
    return im
f1 = wipe(cut(p1, F1), (200, 0, 270, 13)); f2 = wipe(cut(p1, F2), (300, 0, 345, 18))
def turned(deg, w):
    r = f1.rotate(deg, expand=True, fillcolor="white", resample=Image.BICUBIC)
    return fit(r, w)
def label(name, *ts):
    """red Bitter labels: (text, centre y)"""
    im = Image.open(f"{out}/{name}.png"); d = ImageDraw.Draw(im); f = ImageFont.truetype(f"{FONTS}/Bitter-Bold.ttf", 64)
    for t, y in ts: d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=RED)
    im.save(f"{out}/{name}.png")
t = turned(28, 1390); page([(t, 5, 640)], "strap_hook")
turned(52, 1000).save(f"{out}/cover_strap.png")  # for make_cover.py
t = turned(-40, 1390); page([(t, 5, 1480 - t.height)], "strap_turn")
b = fit(wipe(cut(p1, (655, 968, 795, 1068)), (40, 0, 85, 7)), 1400); page([(b, 0, 360)], "buckle")
h = fit(cut(p1, (484, 960, 600, 1065)), 1400); page([(h, 0, 180)], "buttonhole")
mark("buttonhole", (170, 480, 760, 1100))
page([(fit(cut(p1, (728, 1124, 890, 1250)), 1400), 0, 280)], "hooks")
page([(fit(f2, 1390), 5, 420), (fit(f1, 1390), 5, 900)], "both")
page([(fit(cut(p1, (572, 255, 750, 293)), 1300), 50, 380), (fit(cut(p1, (758, 255, 930, 293)), 1300), 50, 720), (fit(f1, 1390), 5, 1090)], "name")
# word boxes (x0, x1, top, bottom) measured with tesseract on 2x crops of page 2; gap-safe, rows lie between text lines
def w(oy, x0, x1, y0, y1): return p2.crop((int(630 * K + x0 / 2) - 5, int(oy * K + y0 / 2) - 4, int(630 * K + x1 / 2) + 5, int(oy * K + y1 / 2) + 2))
def stacked(name, rows, top, gap=44, size=84):
    """rows: (image, highlighted). One scale for every plain row, so it reads as one sentence."""
    parts, y = [], top
    for im, hl, width in rows:
        im = fit(im, width)
        if hl: im = glow(im, [(0, 0, im.width, im.height)])
        parts.append((im, (W - im.width) // 2, y)); y += im.height + gap
    page(parts, name)
Z = 1.62
def r(oy, x0, x1, y0, y1, hl=False, z=Z):
    im = w(oy, x0, x1, y0, y1)
    for x in range(im.width):  # bits of neighbouring lines touch the edge: paint them out
        for y in (0, im.height - 1):
            if im.getpixel((x, y))[0] < 128: ImageDraw.floodfill(im, (x, y), (255, 255, 255), thresh=200)
    return im, hl, min(1380, int(im.width * z * 2))
stacked("applied", [r(1392, 23, 924, 88, 160), r(1392, 943, 1318, 84, 165, True, 3), r(1392, 1334, 1730, 84, 165, True, 3), r(1392, 25, 197, 164, 228, True, 3)], 330)
lk = Image.open(f"{src}/../lock/pg-1.png").convert("RGB")
r1 = cut(lk, (244, 478, 1106, 782)); page([(fit(r1, 1390), 5, 620)], "rival"); label("rival", ("THE RIVAL’S STRAP, PATENT 122,038", 490))
rz = cut(lk, (515, 478, 835, 782)); page([(fit(rz, 1390), 5, 160)], "rival_zoom")
page([(fit(f1, 1390), 5, 400), (fit(r1, 1390), 5, 920)], "versus"); label("versus", ("TWAIN: APPLIED 9 SEPTEMBER", 290), ("RIVAL: APPLIED 15 SEPTEMBER", 800))
# big quotes, set in the brand font from text checked against the sources
def quote(name, lines, hl, small, top=300):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    y = top
    for l in lines:
        s = 300
        while True:
            f = ImageFont.truetype(f"{FONTS}/Anton-Regular.ttf", s)
            if d.textlength(l, font=f) <= 1180: break
            s -= 4
        x = (W - d.textlength(l, font=f)) / 2; bb = d.textbbox((x, y), l, font=f)
        if l in hl: d.rectangle([bb[0] - 26, bb[1] - 18, bb[2] + 26, bb[3] + 18], fill=HL)
        d.text((x, y), l, font=f, fill=INK); y = bb[3] + 30
    f = ImageFont.truetype(f"{FONTS}/Bitter-Bold.ttf", 46)
    d.text(((W - d.textlength(small, font=f)) / 2, y + 20), small, font=f, fill=RED)
    im.save(f"{out}/{name}.png")
quote("quote_bed", ["“INVENT THAT STRAP", "BEFORE", "I GOT UP”"], ["BEFORE", "I GOT UP”"], "Sworn statement, 6 October 1871")
quote("twain", ["MARK", "TWAIN"], ["TWAIN"], "born Samuel Langhorne Clemens", 420)
quote("oath", ["“STATEMENT", "UNDER", "OATH”"], ["OATH”"], "To the Commissioner of Patents, October 1871", 190)
# real patent sentence, re-flowed line by line to full width, last words highlighted
stacked("patent_line", [r(1135, 105, 775, 14, 94, z=2), r(1135, 791, 1468, 14, 94, z=2), r(1135, 1482, 1738, 14, 94, z=2), r(1135, 25, 795, 96, 188, z=1.75), r(1135, 819, 1350, 96, 160, z=2), r(1135, 1390, 1740, 96, 174, z=2)], 190, 14)
stacked("patent_hl", [r(1135, 25, 303, 175, 246, True, 3), r(1135, 320, 772, 175, 258, True, 3)], 520, 60)
