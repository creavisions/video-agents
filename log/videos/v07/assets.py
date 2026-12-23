"""v07 drawings. assets.py <folder with prev-1.png / prev-2.png, the US 1,505,592 pages at 2416 px wide>
Patent figures are shown whole, with reference numerals and leader lines removed.
Our own illustrations, never called patent drawings: the glass on a cold night, and the crowd of lollies."""
import cv2, numpy as np, sys, os, math
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
W = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
F = 1.775
P1 = cv2.imread(SRC + '/prev-1.png', 0); P2 = cv2.imread(SRC + '/prev-2.png', 0)
def cut(img, x0, y0, x1, y1): return img[int(y0*F):int(y1*F), int(x0*F):int(x1*F)].copy()
def wipe(i, *b):
    for x0, y0, x1, y1 in b: i[y0:y1, x0:x1] = 255
    return i
def specks(i, dim=7):
    c, l, s, _ = cv2.connectedComponentsWithStats((i < 160).astype(np.uint8), connectivity=8)
    bad = np.maximum(s[:, 2], s[:, 3]) < dim; bad[0] = False
    i = i.copy(); i[bad[l]] = 255; return i
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)

# Fig. 3: the finished lolly on its stick
l = cut(P1, 760, 905, 1015, 1480)
wipe(l, (180, 0, 452, 145), (238, 145, 452, 305), (250, 300, 452, 400), (0, 470, 40, 640), (248, 470, 452, 640))
lolly = trim(specks(l))
wipe(lolly, (207, 255, 245, 285), (226, 336, 245, 350), (160, 105, 180, 145), (225, 522, 260, 552), (250, 0, lolly.shape[1], lolly.shape[0]))   # leader stubs (in trimmed coords)
lolly = trim(lolly); W('lolly', lolly)
# Fig. 1: syrup and stick in a test tube
t = cut(P1, 315, 900, 520, 1470)
wipe(t, (268, 0, 364, 1020), (172, 50, 364, 128))
t = trim(specks(t))
wipe(t, (262, 200, t.shape[1], t.shape[0]), (142, 481, 151, 495)); cv2.line(t, (180, 486), (262, 471), 255, 9)   # leader stubs and the inner leader to the stick
W('tube', trim(t))
# Fig. 2: a row of tubes in the refrigerating chamber
r = cut(P1, 440, 610, 870, 870)
wipe(r, (0, 0, 763, 86), (610, 215, 763, 330), (0, 388, 763, 462))
W('rack', trim(specks(r)))
# document text: the printed header (name, title, number) and the inventor's signature, never re-typed
HI = cv2.imread(SRC + '/h-1.png', 0) if os.path.exists(SRC + '/h-1.png') else None   # the full-resolution page, for sharp document text
def hcut(x0, y0, x1, y1):   # same coordinates as cut(), taken from the 4x page and halved
    if HI is None: return cv2.resize(cut(P1, x0, y0, x1, y1), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    return cv2.resize(HI[int(y0*F*4):int(y1*F*4), int(x0*F*4):int(x1*F*4)], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
h = hcut(200, 270, 1100, 420)[:, 1040:]; W('header', trim(specks(h[:, :1320], 8), 60)); W('number', trim(specks(h[:, 1520:], 8), 80))
s = hcut(580, 1630, 1100, 1775)[0:224, 660:]; W('signature', trim(specks(s, 8), 60))
x = cut(P2, 110, 930, 650, 1320)[0:215, 30:]; W('text', trim(specks(x, 4), 30))

# our illustration: a tumbler with a stirrer on a cold night (crescent moon, stars)
g = np.full((1000, 900), 255, np.uint8); A = cv2.LINE_AA
cv2.line(g, (250, 330), (300, 900), 0, 9, A); cv2.line(g, (650, 330), (600, 900), 0, 9, A)
cv2.ellipse(g, (450, 330), (200, 34), 0, 0, 360, 0, 8, A); cv2.ellipse(g, (450, 900), (150, 26), 0, 0, 180, 0, 9, A)
cv2.ellipse(g, (450, 470), (188, 30), 0, 0, 360, 0, 5, A)                          # drink surface
for k, y in enumerate(range(520, 880, 34)):                                         # liquid dashes, as in Fig. 1
    for xx in range(300 + (k % 2) * 14, 590, 46):
        if 262 + (y - 330) * 50 / 570 < xx < 630 - (y - 330) * 50 / 570: cv2.line(g, (xx, y), (xx + 22, y), 0, 4, A)
cv2.line(g, (430, 880), (560, 140), 0, 14, A); cv2.line(g, (452, 884), (582, 144), 255, 4, A)   # the stirrer
cv2.ellipse(g, (150, 140), (70, 70), 0, 0, 360, 0, 8, A); cv2.circle(g, (185, 120), 64, 255, -1)  # crescent moon
for (sx, sy, r_) in ((330, 70, 22), (760, 110, 28), (690, 260, 18), (90, 330, 18)):
    for a in range(4):
        q = a * math.pi / 4; cv2.line(g, (int(sx - r_ * math.cos(q)), int(sy - r_ * math.sin(q))), (int(sx + r_ * math.cos(q)), int(sy + r_ * math.sin(q))), 0, 5, A)
W('glass', trim(g))

# our illustration: a crowd of Fig. 3 lollies (the Coney Island stand)
sm = cv2.resize(lolly, None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA)
hh, ww = sm.shape; cols, rows = 6, 3
c = np.full((rows * (hh + 10) + 40, cols * (ww - 30) + 60 + ww // 2), 255, np.uint8)
for rr in range(rows):
    for cc in range(cols):
        x0 = 20 + cc * (ww - 30) + (ww // 2 if rr % 2 else 0); y0 = 20 + rr * (hh + 10)
        c[y0:y0+hh, x0:x0+ww] = np.minimum(c[y0:y0+hh, x0:x0+ww], sm)
W('crowd', trim(c))
