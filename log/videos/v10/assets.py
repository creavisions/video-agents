"""v10 drawings. assets.py <folder with fasti.jpg and p108.jpg>
Sources:
- fasti.jpg: Wikimedia Commons File:Museo_del_Teatro_Romano_de_Caesaraugusta.43.jpg, reproduction of the Fasti Antiates
  Maiores (84-55 BC) in the Museo del Teatro Romano de Caesaraugusta, photo by Bauglir, CC BY-SA 4.0. Adapted here
  (cut out, converted to ink); the adaptation fasti.png is shared under CC BY-SA 4.0.
- p108.jpg: Censorinus, Liber de die natali, ed. Havercamp (Leiden, 1767), p. 108 (chapter 20.8), archive.org
  bub_gb_CvJmNK-R7v4C leaf n159, Public Domain Mark. Shown as an object, never re-typed.
Our own illustrations: seasons (sun and wheat), lyra (the constellation), wallcal (a January 2027 wall calendar)."""
import cv2, numpy as np, sys, os, math, calendar
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
Wr = lambda n, i: cv2.imwrite(OUT + n + '.png', i)
A = cv2.LINE_AA
def clean(i, lo=120, hi=215):
    i = i.astype(np.float32); return np.clip((i - lo) / (hi - lo) * 255, 0, 255).astype(np.uint8)
def flat(i, lo=110, hi=215):
    bg = cv2.dilate(i, np.ones((25, 25), np.uint8)); bg = cv2.GaussianBlur(bg, (0, 0), 15).astype(np.float32)
    return clean(np.clip(i.astype(np.float32) / np.maximum(bg, 1) * 235, 0, 255), lo, hi)
def specks(i, dim=7):
    c, l, s, _ = cv2.connectedComponentsWithStats((i < 160).astype(np.uint8), connectivity=8)
    bad = np.maximum(s[:, 2], s[:, 3]) < dim; bad[0] = False
    i = i.copy(); i[bad[l]] = 255; return i
def trim(i, p=20):
    y, x = np.where(i < 150); return cv2.copyMakeBorder(i[y.min():y.max()+1, x.min():x.max()+1], p, p, p, p, cv2.BORDER_CONSTANT, value=255)

# --- Fasti Antiates: cut the plaster slab out of the museum photo, letters (red paint) -> ink, slab edge as an ink line
f = cv2.imread(SRC + '/fasti.jpg'); b, g, r = cv2.split(f)
m = ((r > 120) & (g > 60)).astype(np.uint8) | (r > 150).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); m = (lab == k).astype(np.uint8)
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, cs, -1, 1, -1)
m = cv2.erode(m, np.ones((9, 9), np.uint8))
letters = flat(g, 90, 200)                       # red paint is dark in the green channel
out = np.where(m > 0, letters, 255).astype(np.uint8)
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cv2.drawContours(out, cs, -1, 40, 6, A)
Wr('fasti', trim(specks(out, 4), 30))

# --- Censorinus 20.8, the passage from "ut C. Caesar" to "futurum"
p = cv2.imread(SRC + '/p108.jpg', 0)
Wr('censorinus', trim(specks(flat(p[585:1028, 200:1460]), 5), 40))

# --- our illustrations
def seasons():          # a summer sun over a wheat sheaf
    g = np.full((1100, 1100), 255, np.uint8); cx, cy = 760, 280
    cv2.circle(g, (cx, cy), 120, 0, 12, A)
    for k in range(12):
        a = k * math.pi / 6; cv2.line(g, (int(cx + 160 * math.cos(a)), int(cy + 160 * math.sin(a))), (int(cx + 225 * math.cos(a)), int(cy + 225 * math.sin(a))), 0, 12, A)
    bx, by = 420, 1000
    for k in range(-5, 6):
        tx, ty = bx + k * 48, 420 + abs(k) * 22
        cv2.line(g, (bx + k * 6, by), (tx, ty), 0, 8, A)
        for j in range(5):                       # grains up the ear
            ex, ey = tx + (bx - tx) * j * 0.05, ty + 30 * j + 10
            cv2.ellipse(g, (int(ex - 14), int(ey)), (18, 9), -40, 0, 360, 0, 6, A)
            cv2.ellipse(g, (int(ex + 14), int(ey)), (18, 9), 40, 0, 360, 0, 6, A)
    cv2.ellipse(g, (bx, 820), (95, 28), 0, 0, 360, 0, 10, A)   # the band round the sheaf
    return g
Wr('seasons', trim(seasons(), 30))

def lyra():             # the constellation Lyra: Vega and the parallelogram, stars as ink points with fine lines
    g = np.full((1200, 900), 255, np.uint8)
    S = {'vega': (450, 220), 'e': (620, 300), 'z': (380, 470), 'd': (560, 560), 'g': (300, 900), 'b': (500, 960)}
    for a, b2 in [('vega', 'e'), ('vega', 'z'), ('z', 'd'), ('e', 'd'), ('z', 'g'), ('d', 'b'), ('g', 'b')]:
        cv2.line(g, S[a], S[b2], 0, 4, A)
    for k, (x, y) in S.items():
        r = 34 if k == 'vega' else 18
        cv2.circle(g, (x, y), r, 0, -1, A)
        for a in range(4):
            an = a * math.pi / 2 + math.pi / 4 * (k == 'vega')
            cv2.line(g, (int(x + (r + 8) * math.cos(an)), int(y + (r + 8) * math.sin(an))), (int(x + (r + 40) * math.cos(an)), int(y + (r + 40) * math.sin(an))), 0, 5, A)
    rng = np.random.default_rng(5)
    for _ in range(40):
        cv2.circle(g, (int(rng.uniform(40, 860)), int(rng.uniform(40, 1160))), int(rng.uniform(3, 7)), 0, -1, A)
    return g
Wr('lyra', trim(lyra(), 30))

def wallcal():          # a wall calendar for January 2027, hanging from a nail
    g = np.full((1250, 1000), 255, np.uint8)
    cv2.circle(g, (500, 40), 16, 0, -1, A); cv2.line(g, (500, 40), (330, 150), 0, 5, A); cv2.line(g, (500, 40), (670, 150), 0, 5, A)
    cv2.rectangle(g, (100, 150), (900, 1200), 0, 10, A)
    for x in range(160, 860, 70): cv2.circle(g, (x, 150), 14, 0, 6, A)           # spiral binding
    F = cv2.FONT_HERSHEY_DUPLEX
    def ctext(t, y, s, th):
        (w, h), _ = cv2.getTextSize(t, F, s, th); cv2.putText(g, t, (500 - w // 2, y), F, s, 0, th, A)
    ctext('JANUARY', 300, 2.6, 7); ctext('2027', 400, 2.0, 5)
    cv2.line(g, (140, 440), (860, 440), 0, 5, A)
    for i, d in enumerate('MTWTFSS'):
        cv2.putText(g, d, (165 + i * 102, 500), F, 1.2, 0, 3, A)
    first, nd = calendar.monthrange(2027, 1)
    for d in range(1, nd + 1):
        cell = first + d - 1; x, y = 150 + (cell % 7) * 102, 580 + (cell // 7) * 120
        cv2.putText(g, str(d), (x + 8, y), F, 1.3, 0, 3, A)
        if d == 1: cv2.circle(g, (x + 30, y - 18), 42, 0, 5, A)
    return g
Wr('wallcal', trim(wallcal(), 30))
