"""v08 drawings. assets.py <folder with hi-004.png, hi-005.png, hi-176.png: pages 4, 5 and 176 of
The Autobiography of Levi Hutchins (Riverside Press, Cambridge, 1865), archive.org autobiographyofl00hutc, rendered at 300 dpi grey>
Book pages are shown as objects, never re-typed.
Our own illustrations, never called the real clock: the cabinet clock at 4:00, its dial, the row of 4 a.m. clocks
and a generic later twin-bell alarm clock."""
import cv2, numpy as np, sys, os, math
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
FONT = os.path.join(OUT, '..', '..', '..', 'brand', 'fonts', 'Bitter-Variable.ttf')
Wr = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
A = cv2.LINE_AA

def specks(i, dim=7):
    c, l, s, _ = cv2.connectedComponentsWithStats((i < 160).astype(np.uint8), connectivity=8)
    bad = np.maximum(s[:, 2], s[:, 3]) < dim; bad[0] = False
    i = i.copy(); i[bad[l]] = 255; return i
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)
def clean(i, lo=120, hi=215):   # paper tone -> white, ink kept
    i = i.astype(np.float32); return np.clip((i - lo) / (hi - lo) * 255, 0, 255).astype(np.uint8)
def flat(i):                     # even out page shading and gutter shadow, then clean
    bg = cv2.dilate(i, np.ones((25, 25), np.uint8)); bg = cv2.GaussianBlur(bg, (0, 0), 15).astype(np.float32)
    return clean(np.clip(i.astype(np.float32) / np.maximum(bg, 1) * 235, 0, 255), 110, 215)

# --- book pages (1865) ---
p4 = cv2.imread(SRC + '/hi-004.png', 0); p5 = cv2.imread(SRC + '/hi-005.png', 0); p176 = cv2.imread(SRC + '/hi-176.png', 0)
por = clean(p4[420:1620, 100:1300], 100, 205); Wr('portrait', trim(specks(por, 3), 30))       # frontispiece portrait and signature
t = flat(p5[40:965, 60:1340])
Wr('titlepage', trim(specks(t, 6), 40))                                                        # title page
Wr('page168', trim(specks(flat(p176[760:1345, 60:1340]), 5), 40))                            # "In winter he arose at four o'clock"

# --- our illustrations ---
def numerals(img, cx, cy, r, size):
    im = Image.fromarray(img); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    for k, n in enumerate(['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']):
        a = math.radians(k * 30 - 90); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b = d.textbbox((0, 0), n, font=f); d.text((x - (b[2] + b[0]) / 2, y - (b[3] + b[1]) / 2), n, font=f, fill=0)
    return np.array(im)

def dial(img, cx, cy, R, hour=4, minute=0, th=1.0):
    t = lambda v: max(1, int(v * th))
    cv2.circle(img, (cx, cy), R, 0, t(10), A); cv2.circle(img, (cx, cy), int(R * .93), 0, t(4), A)
    for k in range(60):
        a = math.radians(k * 6); r0 = R * (.80 if k % 5 == 0 else .85)
        cv2.line(img, (int(cx + r0 * math.cos(a)), int(cy + r0 * math.sin(a))), (int(cx + R * .9 * math.cos(a)), int(cy + R * .9 * math.sin(a))), 0, t(5 if k % 5 == 0 else 2), A)
    img[:] = numerals(img, cx, cy, R * .64, int(R * .2))
    ha = math.radians((hour % 12 + minute / 60) * 30 - 90); ma = math.radians(minute * 6 - 90)
    cv2.line(img, (cx, cy), (int(cx + R * .45 * math.cos(ha)), int(cy + R * .45 * math.sin(ha))), 0, t(16), A)
    cv2.line(img, (cx, cy), (int(cx + R * .78 * math.cos(ma)), int(cy + R * .78 * math.sin(ma))), 0, t(9), A)
    cv2.circle(img, (cx, cy), int(R * .06), 0, -1, A)
    return img

# the cabinet clock: wooden case (about 29 x 14 in), mirrored doors open, brass dial at 4:00, bell and hammer on top
def cabinet():
    g = np.full((1500, 900), 255, np.uint8)
    x0, x1, y0, y1 = 250, 650, 420, 1240
    cv2.rectangle(g, (x0, y0), (x1, y1), 0, 12, A); cv2.rectangle(g, (x0 + 22, y0 + 22), (x1 - 22, y1 - 22), 0, 4, A)
    cv2.rectangle(g, (x0 - 30, y1), (x1 + 30, y1 + 50), 0, 10, A); cv2.rectangle(g, (x0 - 25, y0 - 40), (x1 + 25, y0), 0, 10, A)   # base and cornice
    for k in range(0, 400, 26): cv2.line(g, (x0 + k, y1 + 50), (x0 + k + 14, y1 + 50), 0, 3, A)
    # doors swung open, with mirror glints
    for side in (-1, 1):
        xe = x0 if side < 0 else x1; xo = xe + side * 170
        pts = np.array([(xe, y0 + 10), (xo, y0 + 60), (xo, y1 - 60), (xe, y1 - 10)], np.int32)
        cv2.polylines(g, [pts], True, 0, 9, A)
        cv2.polylines(g, [np.array([(xe + side * 22, y0 + 40), (xo - side * 20, y0 + 82), (xo - side * 20, y1 - 82), (xe + side * 22, y1 - 40)], np.int32)], True, 0, 3, A)
        for j in range(3):
            yy = y0 + 230 + j * 70; cv2.line(g, (xe + side * 50, yy + 90), (xe + side * 120, yy), 0, 4, A)
        cv2.circle(g, (xo - side * 36, (y0 + y1) // 2), 9, 0, -1, A)
    dial(g, 450, 640, 165)
    cv2.line(g, (450, 1240), (450, 900), 0, 5, A); cv2.circle(g, (450, 1080), 48, 0, 7, A)      # pendulum
    cv2.line(g, (360, 880), (360, 1180), 0, 3, A); cv2.line(g, (540, 880), (540, 1100), 0, 3, A)  # weights' cords
    cv2.rectangle(g, (345, 1180), (375, 1230), 0, -1); cv2.rectangle(g, (525, 1100), (555, 1150), 0, -1)
    # bell on top, with its hammer
    cv2.line(g, (450, y0 - 40), (450, 250), 0, 9, A)
    bell = np.array([(330, 300), (350, 220), (390, 160), (450, 140), (510, 160), (550, 220), (570, 300)], np.int32)
    cv2.polylines(g, [bell], False, 0, 11, A); cv2.line(g, (320, 300), (580, 300), 0, 11, A)
    cv2.circle(g, (450, 128), 16, 0, -1, A)
    cv2.line(g, (620, 380), (585, 270), 0, 8, A); cv2.circle(g, (580, 258), 20, 0, -1, A)          # hammer
    for k, (a, b) in enumerate(((610, 160), (650, 210), (660, 270))): cv2.line(g, (a, b), (a + 50, b - 25 + k * 12), 0, 6, A)   # ring lines
    for k, (a, b) in enumerate(((290, 160), (250, 210), (240, 270))): cv2.line(g, (a, b), (a - 50, b - 25 + k * 12), 0, 6, A)
    return trim(g)

clock = cabinet(); Wr('clock', clock)
d = np.full((900, 900), 255, np.uint8); dial(d, 450, 450, 400, th=1.6); Wr('dial', trim(d))

# the clocks we were spared: a row of 4 a.m. cabinets
sm = cv2.resize(clock, None, fx=.3, fy=.3, interpolation=cv2.INTER_AREA); hh, ww = sm.shape
c = np.full((3 * (hh + 10) + 40, 5 * (ww - 20) + 60 + ww // 2), 255, np.uint8)
for rr in range(3):
    for cc in range(5):
        x0 = 20 + cc * (ww - 20) + (ww // 2 if rr % 2 else 0); y0 = 20 + rr * (hh + 10)
        c[y0:y0 + hh, x0:x0 + ww] = np.minimum(c[y0:y0 + hh, x0:x0 + ww], sm)
Wr('crowd', trim(c))

# a later wind-up alarm clock with twin bells (generic, not any patented design)
g = np.full((1000, 900), 255, np.uint8)
dial(g, 450, 560, 260, hour=7, minute=0, th=1.1)
cv2.circle(g, (450, 560), 300, 0, 14, A)
for s in (-1, 1):
    bx = 450 + s * 210
    cv2.ellipse(g, (bx, 215), (95, 95), 0, 180, 360, 0, 12, A); cv2.line(g, (bx - 95, 215), (bx + 95, 215), 0, 12, A)
    cv2.line(g, (450 + s * 100, 300), (bx, 215), 0, 8, A)
    cv2.line(g, (450 + s * 190, 830), (450 + s * 260, 940), 0, 14, A)                           # legs
cv2.line(g, (450, 260), (450, 150), 0, 8, A); cv2.circle(g, (450, 140), 22, 0, -1, A)            # hammer between the bells
cv2.ellipse(g, (450, 260), (40, 20), 0, 180, 360, 0, 8, A)
Wr('twinbell', trim(g))
