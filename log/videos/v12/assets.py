"""v12 drawings. assets.py <folder with hogarth.jpg and act_view.png>
Sources:
- hogarth.jpg: William Hogarth, An Election Entertainment (Humours of an Election I), oil on canvas, 1754-55,
  Sir John Soane's Museum, London. Wikimedia Commons File:William_Hogarth_028.jpg, licence on the file page:
  {{PD-old-100-1923}} {{PD-Art-YorckProject}}. The "Give us our Eleven Days" banner lies on the floor, lower right
  (Commons image note x=1391 y=1438 w=129 h=105 of 2024x1607). Converted here to an ink sketch, whole.
- act_view.png: the Calendar (New Style) Act 1750 (24 Geo. II c. 23), preamble, as printed by the Irish Statute Book
  (https://www.irishstatutebook.ie/1750/en/act/pub/0023/print.html). Shown as an object, never re-typed.
Our own illustrations: cal1751 (the 1751 calendar, March to December), calfall (the January and February pages falling away; 1751 began on 25 March),
jan1752 (a 1 January 1752 page), sept_0..3 (September 1752, days 3-13 torn out), taxform (a form dated 6 April)."""
import cv2, numpy as np, sys, os, math
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
Wr = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
A = cv2.LINE_AA; F = cv2.FONT_HERSHEY_DUPLEX
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)
def canvas(w, h): return np.full((h, w), 255, np.uint8)
def ctext(g, t, cx, y, s, th):
    (w, h), _ = cv2.getTextSize(t, F, s, th); cv2.putText(g, t, (int(cx - w / 2), int(y)), F, s, 0, th, A)
def rot(img, ang):
    h, w = img.shape; d = int(math.hypot(w, h)); c = cv2.copyMakeBorder(img, (d-h)//2, (d-h)//2, (d-w)//2, (d-w)//2, cv2.BORDER_CONSTANT, value=255)
    M = cv2.getRotationMatrix2D((c.shape[1]/2, c.shape[0]/2), ang, 1); return cv2.warpAffine(c, M, (c.shape[1], c.shape[0]), borderValue=255)
def paste(g, img, x, y):
    h, w = img.shape; x0, y0 = max(0, x), max(0, y); x1, y1 = min(g.shape[1], x + w), min(g.shape[0], y + h)
    g[y0:y1, x0:x1] = np.minimum(g[y0:y1, x0:x1], img[y0-y:y1-y, x0-x:x1-x])

# --- Hogarth: painting -> ink sketch (XDoG lines + hatching in the darks), whole
f = cv2.imread(SRC + '/hogarth.jpg', 0)
f = cv2.resize(f, None, fx=1400 / f.shape[1], fy=1400 / f.shape[1], interpolation=cv2.INTER_AREA)
eq = cv2.createCLAHE(2.0, (8, 8)).apply(f).astype(np.float32) / 255
g1 = cv2.GaussianBlur(eq, (0, 0), 1.4); g2 = cv2.GaussianBlur(eq, (0, 0), 1.4 * 1.6)
d = g1 - 0.985 * g2
lines = np.where(d >= -0.007, 1.0, 1 + np.tanh(110 * (d + 0.007)))
tone = np.clip((eq - 0.08) / 0.45, 0, 1)
yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]
hatch = ((xx + yy) % 8 < 2).astype(np.float32)
shade = np.where((tone < 0.06) & (hatch > 0), 0.55, 1.0)      # hatching only in the deepest shadows
out = (np.minimum(lines, shade) * 255).astype(np.uint8)
cv2.rectangle(out, (3, 3), (out.shape[1] - 4, out.shape[0] - 4), 30, 7, A)      # the canvas edge as an ink frame
Wr('hogarth', cv2.copyMakeBorder(out, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255))

# --- the Act's preamble, first lines (page render -> ink)
p = cv2.imread(SRC + '/act_view.png', 0)
p = p[0:482, 300:1170]                                                    # preamble, first nine lines (page rendered 400 px wide at 3x)
p = np.clip((p.astype(np.float32) - 60) / (200 - 60) * 255, 0, 255).astype(np.uint8)
pg = cv2.copyMakeBorder(p, 50, 50, 50, 50, cv2.BORDER_CONSTANT, value=255)
cv2.rectangle(pg, (8, 8), (pg.shape[1] - 9, pg.shape[0] - 9), 40, 5, A)          # sheet edge
Wr('act', pg)

# --- our illustrations
MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
def page(label, w=150, h=190, day=None):
    g = canvas(w, h); cv2.rectangle(g, (4, 4), (w - 5, h - 5), 0, 6, A)
    cv2.line(g, (4, 56), (w - 5, 56), 0, 4, A); ctext(g, label, w / 2, 44, 1.05, 3)
    if day: ctext(g, day, w / 2, 150, 2.6, 7)
    else:
        for r in range(4):
            for c in range(4): cv2.circle(g, (28 + c * 31, 82 + r * 28), 4, 0, -1, A)
    return g
def wallframe(g, title, y0=170):
    W = g.shape[1]
    cv2.circle(g, (W // 2, 40), 16, 0, -1, A); cv2.line(g, (W // 2, 40), (W // 2 - 200, y0), 0, 5, A); cv2.line(g, (W // 2, 40), (W // 2 + 200, y0), 0, 5, A)
    cv2.rectangle(g, (60, y0), (W - 60, y0 + 90), 0, 10, A); ctext(g, title, W / 2, y0 + 72, 2.2, 7)
def cal(fall):
    g = canvas(1000, 1120); wallframe(g, '1751')
    months = MON if fall else MON[2:]
    cols = 4 if fall else 4
    for i, m in enumerate(months):
        r, c = divmod(i, cols); x, y = 110 + c * 200, 300 + r * 230
        pg_ = page(m, day='25' if m == 'MAR' else None)
        if fall and i < 3:
            paste(g, rot(pg_, [25, -32, 18][i]), x - 110 + [0, 20, -10][i], y + 560 + [40, 0, 70][i])   # falling away
        else:
            if fall: x, y = 110 + ((i - 3 + 2) % 4) * 200, 300 + ((i - 3 + 2) // 4) * 230
            paste(g, pg_, x, y)
    return g
Wr('cal1751', trim(cal(False), 30))
def calfall():
    g = canvas(1000, 1500); wallframe(g, '1751')
    for i, m in enumerate(MON):
        r, c = divmod(i, 4); x, y = 110 + c * 200, 300 + r * 230
        if i < 2: cv2.rectangle(g, (x + 10, y), (x + 140, y + 8), 0, 3, A)     # torn edge where the page hung
        else: paste(g, page(m, day='25' if m == 'MAR' else None), x, y)
    for m, a, x, y in (('JAN', 24, 80, 1080), ('FEB', -30, 380, 1160)):
        paste(g, rot(page(m), a), x, y)
    for x0 in (170, 440):
        for k in range(3): cv2.line(g, (x0 + k * 34, 980), (x0 + k * 34 + 8, 1040), 0, 5, A)   # falling ticks
    return g
Wr('calfall', trim(calfall(), 30))
def jan1752():
    g = canvas(760, 900)
    cv2.rectangle(g, (60, 60), (700, 860), 0, 10, A)
    for x in range(110, 680, 60): cv2.circle(g, (x, 60), 12, 0, 6, A)
    cv2.line(g, (60, 230), (700, 230), 0, 6, A); ctext(g, 'JANUARY', 380, 190, 3.0, 8)
    ctext(g, '1', 380, 620, 13, 30); ctext(g, '1752', 380, 790, 2.8, 7)
    return g
Wr('jan1752', trim(jan1752(), 30))
def torn(g, x, y, w, h, seed):
    rng = np.random.default_rng(seed); pts = [(x, y)]
    for k in range(9): pts.append((x + w * k / 8, y + 18 + rng.integers(-12, 12)))
    pts.append((x + w, y)); cv2.polylines(g, [np.array(pts, np.int32).reshape(-1, 1, 2)], False, 0, 4, A)
def sept(gone):
    g = canvas(1000, 760)
    ctext(g, 'SEPTEMBER 1752', 500, 90, 2.4, 7); cv2.line(g, (40, 125), (960, 125), 0, 6, A)
    cw, ch = 132, 230
    for d in range(1, 15):
        r, c = divmod(d - 1, 7); x, y = 38 + c * cw, 170 + r * (ch + 60)
        if d in gone:
            cv2.line(g, (x + 8, y), (x + cw - 8, y), 0, 4, A); torn(g, x + 8, y, cw - 16, ch, d)     # torn-off stub
        else:
            cv2.rectangle(g, (x + 8, y), (x + cw - 8, y + ch), 0, 6, A); ctext(g, str(d), x + cw / 2, y + 140, 2.1, 6)
            if d == 2: ctext(g, 'WED', x + cw / 2, y + 205, 1.0, 3)
            if d == 14: ctext(g, 'THU', x + cw / 2, y + 205, 1.0, 3)
    return g
for k, gone in enumerate([[], list(range(3, 7)), list(range(3, 11)), list(range(3, 14))]):
    Wr(f'sept_{k}', sept(gone))
def taxform():
    g = canvas(820, 1000)
    cv2.rectangle(g, (60, 40), (760, 960), 0, 10, A)
    cv2.rectangle(g, (110, 90), (710, 250), 0, 5, A)
    ctext(g, 'TAX YEAR', 410, 190, 2.6, 7)
    for y in range(330, 620, 70):
        cv2.line(g, (110, y), (560, y), 0, 4, A); cv2.rectangle(g, (600, y - 45), (710, y), 0, 4, A)
    ctext(g, 'FROM 6 APRIL', 410, 760, 2.2, 7)
    cv2.line(g, (150, 800), (670, 800), 0, 5, A)
    for y in (870, 910): cv2.line(g, (110, y), (710, y), 0, 3, A)
    # a quill across the corner
    cv2.line(g, (560, 980), (800, 640), 0, 8, A); cv2.ellipse(g, (720, 740), (150, 40), -55, 0, 360, 0, 6, A)
    return g
Wr('taxform', trim(taxform(), 30))
