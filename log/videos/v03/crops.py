"""2:3 portrait crops for v03, tinted to the brand paper so drawings fill the frame.
Usage: crops.py <src dir with drawings-page-N.png and pg-8.png (300 dpi claims page)> <out dir>"""
import glob, sys
from PIL import Image, ImageDraw, ImageChops, ImageFilter
src, out = sys.argv[1:3]
RED, HL, PAPER = (230, 59, 46), (255, 210, 63), (243, 237, 224)
def load(n, rot=0):
    im = Image.open(max(glob.glob(f"{src}/*page-{n}.png"), key=lambda f: Image.open(f).size[0])).convert("RGB")
    return im.rotate(rot, expand=True) if rot else im
def white(im, *boxes, k):
    im = im.copy(); d = ImageDraw.Draw(im)
    for b in boxes: d.rectangle([v * k for v in b], fill="white")
    return im
f1a, f1b, s3, s4 = load(2, -90), load(3, -90), load(4), load(5)
K1, K3 = 3408 / 810, 2320 / 405
fig2 = white(s3, (0, 155, 196, 181), (0, 0, 182, 225), (0, 225, 150, 255), (0, 375, 405, 595), (0, 0, 405, 60), k=K3)
def shot(name, im, cx, y0, w, k, marks=(), glow=()):
    """cx = centre x, y0 = top, w = width (preview units); height = 1.5 w"""
    h = w * 1.5; x0 = cx - w / 2
    c = Image.new("RGB", (int(w * k), int(h * k)), "white"); c.paste(im, (int(-x0 * k), int(-y0 * k)))
    c = c.resize((1400, 2100), Image.LANCZOS); z = 1400 / w
    if glow:
        g = Image.new("RGB", c.size, "white"); d = ImageDraw.Draw(g)
        for x, y, r in glow: d.ellipse([(x - x0 - r) * z, (y - y0 - r) * z, (x - x0 + r) * z, (y - y0 + r) * z], fill=HL)
        c = ImageChops.multiply(c, g.filter(ImageFilter.GaussianBlur(22)))
    c = ImageChops.multiply(c, Image.new("RGB", c.size, PAPER)); d = ImageDraw.Draw(c)
    for a, b, e, f in marks: d.ellipse([(a - x0) * z, (b - y0) * z, (e - x0) * z, (f - y0) * z], outline=RED, width=20)
    c.save(f"{out}/{name}.png")
STARS = [(226, 169, 17), (270, 169, 17), (315, 169, 17)]
shot("stocking_battery", fig2, 250, 95, 228, K3, marks=[(264, 258, 336, 304)])
shot("stocking", fig2, 250, 95, 228, K3)
shot("toe", fig2, 248, 190, 215, K3, marks=[(150, 310, 212, 344)])
shot("lights", fig2, 270, 75, 150, K3, glow=STARS)
shot("fire_empty", f1a, 443, 190, 190, K1)
shot("sheet", s3, 200, 5, 372, K3)
shot("fire_left", f1a, 375, 105, 250, K1)
shot("ribbon", f1a, 450, 120, 250, K1, marks=[(358, 190, 580, 368)])
shot("bow", f1a, 455, 225, 140, K1)
shot("two", f1b, 450, 110, 290, K1)
shot("santa", s4, 182, 70, 292, K3)
shot("santa_face", s4, 170, 80, 180, K3)
# claim 1, page 8 of the PDF (300 dpi); units = PDF points
p8, K = Image.open(f"{src}/pg-8.png").convert("RGB"), 300 / 72
col = p8.crop(tuple(int(v * K) for v in (48, 167.5, 273, 290)))
def claim(name, hl):
    c = col.copy()
    if hl:
        m = Image.new("RGB", c.size, "white"); d = ImageDraw.Draw(m)
        for x0, y0, x1, y1 in hl: d.rectangle([(x0 - 48) * K, (y0 - 167.5) * K, (x1 - 48) * K, (y1 - 167.5) * K], fill=HL)
        c = ImageChops.multiply(c, m)
    c = c.resize((1380, int(1380 * c.height / c.width)), Image.LANCZOS)
    pg = Image.new("RGB", (1400, 2100), "white"); pg.paste(c, (10, 470))
    ImageChops.multiply(pg, Image.new("RGB", pg.size, PAPER)).save(f"{out}/{name}.png")
claim("claim", []); claim("claim_hl", [(233, 177.5, 268, 188), (51.5, 188, 115, 198)])
