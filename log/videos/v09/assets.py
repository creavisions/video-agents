"""v09 drawings. assets.py <folder with h1.jpg, h2.jpg, h4.jpg, h8.jpg, h34.jpg (archive.org b22390637 pages n1, n2, n4, n8, n34 at w2000)
 and mayhew.jpg (Wikimedia Commons File:Coldbath-fields-treadmill-mayhew-p306.jpg)>
Sources: Description of the Tread Mill for the Employment of Prisoners (Society for the Improvement of Prison Discipline,
London, T. Bensley, 1823), Royal College of Surgeons copy, archive.org b22390637, Public Domain Mark.
Mayhew & Binny, The Criminal Prisons of London (1862), p. 306, public domain by age.
Book pages are shown as objects, never re-typed. Our own illustrations: the wheel cross-section and the millstones."""
import cv2, numpy as np, sys, os, math
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
Wr = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
A = cv2.LINE_AA
def specks(i, dim=7):
    c, l, s, _ = cv2.connectedComponentsWithStats((i < 160).astype(np.uint8), connectivity=8)
    bad = np.maximum(s[:, 2], s[:, 3]) < dim; bad[0] = False
    i = i.copy(); i[bad[l]] = 255; return i
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)
def clean(i, lo=120, hi=215):
    i = i.astype(np.float32); return np.clip((i - lo) / (hi - lo) * 255, 0, 255).astype(np.uint8)
def flat(i, lo=110, hi=215):
    bg = cv2.dilate(i, np.ones((25, 25), np.uint8)); bg = cv2.GaussianBlur(bg, (0, 0), 15).astype(np.float32)
    return clean(np.clip(i.astype(np.float32) / np.maximum(bg, 1) * 235, 0, 255), lo, hi)
G = lambda n: cv2.imread(SRC + '/' + n, 0)
fr = G('h1.jpg'); Wr('_front_raw', fr)
os.remove(OUT + '_front_raw.png')
f = flat(fr[30:2560, 15:3030], 100, 215)
Wr('front', trim(specks(f, 5), 30))                                            # the Brixton tread-wheel plate with its caption
t = flat(G('h2.jpg')[180:800, 0:1535]); Wr('titlepage', trim(specks(t, 6), 40))      # "Description of the Tread Mill for the Employment of Prisoners"
Wr('cubittpage', trim(specks(flat(G('h4.jpg')[340:1160, 60:1500]), 5), 40))           # "invented by Mr. Cubitt, of Ipswich"
p6 = G('h7.jpg')
Wr('fortymin', trim(specks(flat(p6[350:975, 150:1570]), 5), 40))                      # "forty minutes labour, and twenty minutes rest in every hour"
Wr('airnote', trim(specks(flat(p6[2268:2650, 150:1570]), 4), 40))                     # Cold-bath Fields: power "expended in the air"
Wr('talking', trim(specks(flat(G('h34.jpg')[1100:1480, 40:1560]), 5), 40))           # Gloucester rule: talking costs the next rest
m = G('mayhew.jpg'); m = cv2.resize(m, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
Wr('mayhew', trim(specks(clean(m, 70, 225), 3), 30))                                    # Coldbath Fields, 1862

# --- our illustrations ---
def wheel(steps=24, rot=0.0):     # a tread-wheel in side view: drum, step boards round the rim, axle, frame, handrail
    g = np.full((1300, 1300), 255, np.uint8); cx, cy, R = 650, 620, 470
    cv2.circle(g, (cx, cy), R, 0, 12, A); cv2.circle(g, (cx, cy), int(R * .9), 0, 5, A)
    for k in range(steps):
        a = math.radians(k * 360 / steps + rot)
        p0 = (int(cx + R * math.cos(a)), int(cy + R * math.sin(a)))
        b = a + math.radians(360 / steps * .55)
        p1 = (int(cx + (R + 70) * math.cos(a)), int(cy + (R + 70) * math.sin(a)))
        p2 = (int(cx + (R + 70) * math.cos(b)), int(cy + (R + 70) * math.sin(b)))
        cv2.line(g, p0, p1, 0, 9, A); cv2.line(g, p1, p2, 0, 12, A)
        if k % 3 == 0:
            cv2.line(g, (cx, cy), (int(cx + R * .9 * math.cos(a)), int(cy + R * .9 * math.sin(a))), 0, 6, A)
    cv2.circle(g, (cx, cy), 55, 0, -1, A); cv2.circle(g, (cx, cy), 85, 0, 8, A)
    cv2.line(g, (cx - 300, 1260), (cx, cy), 0, 14, A); cv2.line(g, (cx + 300, 1260), (cx, cy), 0, 14, A)
    cv2.line(g, (60, 1270), (1240, 1270), 0, 12, A)
    cv2.line(g, (80, 130), (1220, 130), 0, 12, A)                     # handrail along the top
    for x in (120, 1180): cv2.line(g, (x, 130), (x, 1270), 0, 8, A)
    return trim(g)
Wr('wheel', wheel())

def millstones():                 # a pair of millstones with hopper and a heap of meal
    g = np.full((1100, 1300), 255, np.uint8); cx = 650
    for y, h in ((560, 150), (740, 150)):
        cv2.ellipse(g, (cx, y), (440, 90), 0, 180, 360, 0, 10, A)
        cv2.ellipse(g, (cx, y + h), (440, 90), 0, 0, 180, 0, 10, A)
        cv2.line(g, (cx - 440, y), (cx - 440, y + h), 0, 10, A); cv2.line(g, (cx + 440, y), (cx + 440, y + h), 0, 10, A)
        for k in range(-3, 4): cv2.line(g, (cx + k * 120, y + 70), (cx + k * 120 + 40, y + h + 60), 0, 3, A)
    cv2.ellipse(g, (cx, 560), (440, 90), 0, 0, 180, 0, 6, A)
    cv2.ellipse(g, (cx, 560), (70, 16), 0, 0, 360, 0, 6, A)
    cv2.polylines(g, [np.array([(cx - 220, 130), (cx + 220, 130), (cx + 40, 470), (cx - 40, 470)], np.int32)], True, 0, 10, A)   # hopper
    for k in range(9): cv2.circle(g, (cx - 160 + k * 40, 170 + (k % 2) * 25), 9, 0, -1, A)                                   # grain
    cv2.line(g, (cx, 470), (cx, 545), 0, 6, A)
    pile = np.array([(cx + 460, 1040), (cx + 560, 960), (cx + 610, 950), (cx + 640, 1040)], np.int32)
    cv2.polylines(g, [pile], False, 0, 8, A); cv2.line(g, (40, 1045), (1260, 1045), 0, 10, A)
    cv2.line(g, (cx + 440, 820), (cx + 560, 950), 0, 6, A)
    return trim(g)
Wr('millstones', millstones())
