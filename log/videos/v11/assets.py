"""v11 drawings. assets.py <folder with franklin.jpg>
Sources:
- franklin.jpg: Joseph Siffred Duplessis, Benjamin Franklin, oil on canvas, c. 1785, National Portrait Gallery,
  Smithsonian Institution (NPG.87.43). Wikimedia Commons
  File:Joseph_Siffrein_Duplessis_-_Benjamin_Franklin_-_Google_Art_Project.jpg, licence on the file page:
  {{PD-Art|PD-old-100-expired}} (painter died 1802). Converted here to an ink sketch.
Our own illustrations: the rooftop cannon at sunrise, the sunlit window, the sun, the shuttered window, the candle,
the church bell, the cannon going off (a comic puff, no battle), and the clock moved forward (daylight saving)."""
import cv2, numpy as np, sys, os, math
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
Wr = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
A = cv2.LINE_AA
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)
def canvas(w, h): return np.full((h, w), 255, np.uint8)
P = lambda pts: np.array(pts, np.int32).reshape(-1, 1, 2)

# --- Franklin portrait: painting -> ink sketch (XDoG-style lines plus soft hatching for the dark coat)
f = cv2.imread(SRC + '/franklin.jpg', 0)
h, w = f.shape
f = f[int(h * 0.04):int(h * 0.80), int(w * 0.10):int(w * 0.90)]       # head and shoulders, whole, with room
f = cv2.resize(f, None, fx=1000 / f.shape[1], fy=1000 / f.shape[1], interpolation=cv2.INTER_AREA)
eq = cv2.createCLAHE(2.0, (8, 8)).apply(f).astype(np.float32) / 255
g1 = cv2.GaussianBlur(eq, (0, 0), 1.6); g2 = cv2.GaussianBlur(eq, (0, 0), 1.6 * 1.6)
d = g1 - 0.985 * g2
lines = np.where(d >= -0.004, 1.0, 1 + np.tanh(160 * (d + 0.004)))
tone = np.clip((eq - 0.10) / 0.45, 0, 1)                                 # darks -> hatching
yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]
hatch = ((xx + yy) % 9 < 2).astype(np.float32)
shade = np.where((tone < 0.35) & (hatch > 0), 0.25, 1.0)
out = np.minimum(lines, shade)
mask = np.zeros_like(out); cv2.ellipse(mask, (500, out.shape[0] // 2), (470, int(out.shape[0] * 0.48)), 0, 0, 360, 1, -1)
mask = cv2.GaussianBlur(mask, (0, 0), 25)
out = 1 - (1 - out) * mask                                                # oval vignette like an engraved medallion
port = (out * 255).astype(np.uint8)
cv2.ellipse(port, (500, port.shape[0] // 2), (480, int(port.shape[0] * 0.49)), 0, 0, 360, 30, 6, A)
Wr('franklin', trim(port, 30))

# --- our illustrations
def roof(g, y0, x0, x1):          # a Paris mansard roof line with chimney pots
    cv2.line(g, (x0, y0), (x1, y0), 0, 10, A)
    for x in range(x0 + 40, x1 - 40, 90):
        cv2.line(g, (x, y0), (x + 30, y0 + 60), 0, 5, A)
    for cx in (x0 + 120, x1 - 160):
        cv2.rectangle(g, (cx, y0 - 110), (cx + 70, y0), 0, 8, A)
        for k in range(3): cv2.rectangle(g, (cx + 6 + k * 21, y0 - 140), (cx + 20 + k * 21, y0 - 110), 0, 5, A)

def cannon(g, cx, cy, s=1.0, ang=-20):
    a = math.radians(ang); L, R = 330 * s, 55 * s
    ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    bx, by = cx - ux * 120 * s, cy - uy * 120 * s
    pts = [(bx + nx * R, by + ny * R), (bx + ux * L + nx * R * .7, by + uy * L + ny * R * .7),
           (bx + ux * L - nx * R * .7, by + uy * L - ny * R * .7), (bx - nx * R, by - ny * R)]
    cv2.polylines(g, [P(pts)], True, 0, int(10 * s), A)
    for t in (0.3, 0.6): cv2.line(g, (int(bx + ux * L * t + nx * R * .9), int(by + uy * L * t + ny * R * .9)), (int(bx + ux * L * t - nx * R * .9), int(by + uy * L * t - ny * R * .9)), 0, int(7 * s), A)
    cv2.ellipse(g, (int(bx + ux * L), int(by + uy * L)), (int(14 * s), int(R * .75)), ang, 0, 360, 0, int(8 * s), A)
    cv2.circle(g, (int(bx - ux * 18 * s), int(by - uy * 18 * s)), int(R * .35), 0, -1, A)   # breech knob
    wx, wy = int(cx - 40 * s), int(cy + 70 * s)                                                  # carriage wheel
    cv2.circle(g, (wx, wy), int(85 * s), 0, int(10 * s), A); cv2.circle(g, (wx, wy), int(14 * s), 0, -1, A)
    for k in range(8):
        an = k * math.pi / 4; cv2.line(g, (wx, wy), (int(wx + 80 * s * math.cos(an)), int(wy + 80 * s * math.sin(an))), 0, int(5 * s), A)
    cv2.line(g, (int(cx - 200 * s), int(cy + 150 * s)), (int(cx + 120 * s), int(cy + 30 * s)), 0, int(10 * s), A)    # trail
    return int(bx + ux * L), int(by + uy * L)

def sun(g, cx, cy, r, rays=12, face=False):
    cv2.circle(g, (cx, cy), r, 0, 10, A)
    for k in range(rays):
        an = k * 2 * math.pi / rays
        cv2.line(g, (int(cx + (r + 25) * math.cos(an)), int(cy + (r + 25) * math.sin(an))), (int(cx + (r + 25 + r * .55) * math.cos(an)), int(cy + (r + 25 + r * .55) * math.sin(an))), 0, 10, A)
    if face:
        for ex in (-r // 3, r // 3): cv2.circle(g, (cx + ex, cy - r // 6), r // 10, 0, -1, A)
        cv2.ellipse(g, (cx, cy + r // 8), (r // 2, r // 3), 0, 20, 160, 0, 8, A)

def rooftop():                   # hero: cannon on a Paris roof, sun rising behind the chimneys
    g = canvas(1100, 1000)
    cv2.ellipse(g, (780, 470), (190, 190), 0, 180, 360, 0, 10, A)          # half sun on the horizon
    for k in range(7):
        an = math.pi + (k + 0.5) * math.pi / 7
        cv2.line(g, (int(780 + 215 * math.cos(an)), int(470 + 215 * math.sin(an))), (int(780 + 300 * math.cos(an)), int(470 + 300 * math.sin(an))), 0, 10, A)
    cv2.line(g, (40, 470), (1060, 470), 0, 5, A)
    for x0, x1, top in ((60, 300, 330), (330, 520, 380), (1000, 1060, 400)):      # distant houses, behind the sun line
        cv2.polylines(g, [P([(x0, 470), (x0, top), ((x0 + x1) // 2, top - 50), (x1, top), (x1, 470)])], False, 0, 5, A)
        for wx in range(x0 + 25, x1 - 30, 55): cv2.rectangle(g, (wx, top + 30), (wx + 24, top + 70), 0, 4, A)
    roof(g, 760, 40, 1060)
    cannon(g, 520, 640, 1.0, -22)
    return g
Wr('rooftop', trim(rooftop(), 30))

def window(shut=False):          # tall Paris window; open = sun pouring in, shut = shutters closed with a louis coin
    g = canvas(900, 1200)
    cv2.rectangle(g, (150, 120), (750, 1080), 0, 12, A)
    cv2.line(g, (450, 120), (450, 1080), 0, 8, A)
    if not shut:
        for y in (440, 760): cv2.line(g, (150, y), (750, y), 0, 6, A)
        sun(g, 600, 290, 80)
        for k in range(6):                                                  # light beams falling into the room
            cv2.line(g, (220 + k * 95, 1080), (120 + k * 120, 1180), 0, 6, A)
        cv2.polylines(g, [P([(150, 120), (40, 60), (40, 1140), (150, 1080)])], True, 0, 8, A)   # open shutter left
        cv2.polylines(g, [P([(750, 120), (860, 60), (860, 1140), (750, 1080)])], True, 0, 8, A)
    else:
        for x0 in (150, 450):
            for y in range(170, 1060, 55): cv2.line(g, (x0 + 25, y), (x0 + 275, y + 18), 0, 7, A)   # louvres
        cv2.circle(g, (450, 600), 22, 0, -1, A)                                                      # latch
    return g
Wr('window_open', trim(window(False), 30)); Wr('window_shut', trim(window(True), 30))

def bigsun():
    g = canvas(1000, 1000); sun(g, 500, 500, 230, 16, face=True); return g
Wr('sun', trim(bigsun(), 30))

def candle():                    # one candle in a holder, with a "1 LB" label-free scale beside it
    g = canvas(1000, 1100)
    cv2.rectangle(g, (420, 330), (580, 900), 0, 10, A)
    cv2.ellipse(g, (500, 330), (80, 22), 0, 0, 360, 0, 8, A)
    cv2.polylines(g, [P([(580, 420), (600, 470), (590, 520)])], False, 0, 8, A)         # a drip
    cv2.line(g, (500, 310), (500, 260), 0, 6, A)
    cv2.ellipse(g, (500, 200), (34, 70), 0, 0, 360, 0, 8, A)                             # flame
    cv2.ellipse(g, (500, 220), (14, 34), 0, 0, 360, 0, 6, A)
    cv2.ellipse(g, (500, 930), (230, 50), 0, 0, 360, 0, 10, A)                           # holder dish
    cv2.ellipse(g, (760, 930), (70, 50), 0, -90, 90, 0, 10, A)                           # handle
    return g
Wr('candle', trim(candle(), 30))

def bell():
    g = canvas(1000, 1100)
    cv2.line(g, (200, 140), (800, 140), 0, 14, A)                                        # yoke
    cv2.rectangle(g, (470, 140), (530, 230), 0, 8, A)
    cv2.polylines(g, [P([(380, 260), (620, 260), (660, 500), (700, 720), (820, 820), (180, 820), (300, 720), (340, 500), (380, 260)])], True, 0, 12, A)
    cv2.ellipse(g, (500, 260), (120, 40), 0, 180, 360, 0, 10, A)
    cv2.line(g, (220, 760), (780, 760), 0, 6, A)
    cv2.circle(g, (560, 900), 50, 0, -1, A); cv2.line(g, (500, 700), (550, 860), 0, 10, A)  # clapper, swung
    for k, (x, y) in enumerate([(130, 560), (100, 680), (870, 560), (900, 680)]):          # ringing marks
        cv2.ellipse(g, (x, y), (30, 50), 0, 90 if x < 500 else -90, 270 if x < 500 else 90, 0, 7, A)
    return g
Wr('bell', trim(bell(), 30))

def bang():                      # the cannon goes off: a comic puff and a startled nightcap
    g = canvas(1200, 1000)
    mx, my = cannon(g, 330, 650, 0.9, -18)
    rng = np.random.default_rng(4)
    for k in range(9):                                                                   # cartoon smoke puff
        an = k * 2 * math.pi / 9; r = 70 + rng.uniform(0, 25)
        cv2.circle(g, (int(mx + 170 + 120 * math.cos(an)), int(my - 60 + 95 * math.sin(an))), int(r), 0, 8, A)
    cv2.circle(g, (mx + 170, my - 60), 120, 255, -1, A)
    for k in range(5):
        an = -0.9 + k * 0.45
        cv2.line(g, (int(mx + 170 + 220 * math.cos(an)), int(my - 60 + 200 * math.sin(an))), (int(mx + 170 + 300 * math.cos(an)), int(my - 60 + 270 * math.sin(an))), 0, 8, A)
    nx, ny = 980, 230                                                                    # a nightcap leaping off a head
    cv2.polylines(g, [P([(nx - 90, ny + 60), (nx + 70, ny + 60), (nx + 10, ny - 120)])], True, 0, 8, A)
    cv2.circle(g, (nx + 10, ny - 135), 18, 0, -1, A)
    for k in range(3): cv2.line(g, (nx - 40 + k * 40, ny + 90), (nx - 50 + k * 40, ny + 140), 0, 6, A)
    return g
Wr('bang', trim(bang(), 30))

def clock():                     # daylight saving: a clock with a red-free curved arrow moving the hand forward
    g = canvas(1000, 1000)
    cv2.circle(g, (500, 520), 330, 0, 12, A); cv2.circle(g, (500, 520), 300, 0, 4, A)
    for k in range(12):
        an = k * math.pi / 6
        cv2.line(g, (int(500 + 255 * math.cos(an)), int(520 + 255 * math.sin(an))), (int(500 + 290 * math.cos(an)), int(520 + 290 * math.sin(an))), 0, 10 if k % 3 == 0 else 6, A)
    cv2.line(g, (500, 520), (500, 320), 0, 14, A)                                        # minute hand at 12
    cv2.line(g, (500, 520), (500 + int(150 * math.cos(-math.pi / 2 + math.pi / 3)), 520 + int(150 * math.sin(-math.pi / 2 + math.pi / 3))), 0, 18, A)   # hour hand at 2
    cv2.circle(g, (500, 520), 20, 0, -1, A)
    cv2.ellipse(g, (500, 520), (380, 380), 0, -80, -40, 0, 10, A)                       # "spring forward" arc
    tip = (500 + int(380 * math.cos(math.radians(-40))), 520 + int(380 * math.sin(math.radians(-40))))
    cv2.line(g, tip, (tip[0] - 50, tip[1] - 20), 0, 10, A); cv2.line(g, tip, (tip[0] + 5, tip[1] - 55), 0, 10, A)
    cv2.rectangle(g, (470, 140), (530, 190), 0, 8, A)
    return g
Wr('clock', trim(clock(), 30))
