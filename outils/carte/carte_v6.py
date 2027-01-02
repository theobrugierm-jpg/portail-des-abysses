# Carte de Varennes v6 : le continent agrandi, « Les Deux Rives ». La géographie est dans varennes_v6.py.
# Usage (depuis la racine du dépôt, demande numpy, pillow et scipy, environ 25 s) : python3 outils/carte/carte_v6.py
#   -> plateforme/img/carte-varennes-v6.png, plateforme/sources/lieux-v6.json, plateforme/sources/zones-v6.json
# Puis : python3 outils/plateforme/generer_atlas.py
import numpy as np, random, math, sys, json, os
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import varennes_v6 as V
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PPD, W, H, OX, OY = 52, 1440, 1020, V.OX, V.OY      # PPD = pixels par jour de marche
random.seed(11)
ys, xs = np.mgrid[0:H, 0:W]
X, Y = xs / PPD - OX, ys / PPD - OY      # en jours de marche

def bruit(fx, fy, seed):
    g = np.random.default_rng(seed).random((257, 257))
    x0, y0 = np.floor(fx).astype(int), np.floor(fy).astype(int); tx, ty = fx - x0, fy - y0
    tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty); x0 %= 256; y0 %= 256
    return g[y0, x0] * (1 - tx) * (1 - ty) + g[y0, x0 + 1] * tx * (1 - ty) + g[y0 + 1, x0] * (1 - tx) * ty + g[y0 + 1, x0 + 1] * tx * ty
def bj(cell, seed): return bruit((X + 60) / cell, (Y + 60) / cell, seed)          # bruit en jours (même relief à toutes les échelles)
def bp(cell, seed): return bruit(xs / cell, ys / cell, seed)                      # bruit en pixels (matière)
def fbj(seed, c=1.8): return bj(c, seed) * .52 + bj(c / 2.3, seed + 1) * .3 + bj(c / 5.5, seed + 2) * .18

# ---------- terres ----------
def capsule(ax, ay, bx, by, r):
    dx, dy = bx - ax, by - ay; t = np.clip(((X - ax) * dx + (Y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(X - ax - t * dx, Y - ay - t * dy) - r
def ell(cx, cy, rx, ry): return (np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2) - 1) * min(rx, ry)
sd = np.full(X.shape, 99.)
for f in V.TERRES: sd = np.minimum(sd, ell(*f[1:]) if f[0] == 'e' else capsule(*f[1:]))
for (cx, cy, r) in V.GOLFES: sd = np.maximum(sd, r - np.hypot(X - cx, Y - cy))
for (cx, cy, rx, ry) in V.MERS_INTERIEURES: sd = np.maximum(sd, -ell(cx, cy, rx, ry))
land = sd + (fbj(11, 2.2) - .5) * 2.7 + (bj(.28, 17) - .5) * .35 < 0
rng = np.random.default_rng(5); iles = list(V.ILES)
for _ in range(46): iles.append((rng.uniform(-10, -8.1), rng.choice([rng.uniform(-6.2, -3.4), rng.uniform(1.8, 5.2)]), rng.uniform(.07, .2)))
for (ix, iy, r) in iles: land |= np.hypot(X - ix, (Y - iy) * 1.15) < r * (.65 + fbj(13, .7) * .8)
def nettoie(m):   # retire miettes de terre et petits trous de mer
    for cible, mini in ((True, 40), (False, 900)):
        lab, n = nd.label(m == cible); t = nd.sum(m == cible, lab, range(n + 1)); m = np.where((lab > 0) & (t[lab] < mini), not cible, m)
    return m
land = nettoie(land)
nx, ny = (fbj(21, 1.1) - .5) * 1.1 + (bj(3.1, 27) - .5) * 1.9, (fbj(22, 1.1) - .5) * 1.1 + (bj(3.1, 28) - .5) * 1.9
calme = np.clip((np.hypot(X - .4, Y - 1.0) - .5) / 2.5, 0, 1)      # frontière exacte près du fort
NOMS = ['erigne', 'salvene', 'ardance', 'lumen', 'morne', 'cites']; R = 26
pl = Image.new('L', (40 * R, 30 * R), 0); dp = ImageDraw.Draw(pl)
for (n, p) in V.PAYS.items(): dp.polygon([((x + 15) * R, (y + 15) * R) for (x, y) in p], fill=NOMS.index(n))
pl = np.array(pl); REG = np.array(NOMS, dtype=object)[pl[np.clip(((Y + ny * calme + 15) * R).astype(int), 0, 30 * R - 1), np.clip(((X + nx * calme + 15) * R).astype(int), 0, 40 * R - 1)]].astype('U8')
REG[land & (np.hypot(X + 9.4, Y + 10) < 2.6)] = 'morne'; REG[land & (X > 11.8) & (Y < -7)] = 'lumen'
REG[(REG == 'erigne') & (X < -5)] = 'salvene'
# Erigne reste sans accès à la mer : la bande côtière va au royaume voisin
cote = land & (REG == 'erigne') & (nd.distance_transform_edt(land) < .55 * PPD + (fbj(23, 1) - .5) * 40)
autre = land & ~np.isin(REG, ['erigne']); idx = nd.distance_transform_edt(~autre, return_indices=True)[1]; R2 = REG[idx[0], idx[1]]; REG[cote] = R2[cote]
lab, n = nd.label(land & (REG == 'erigne')); t_ = nd.sum(lab > 0, lab, range(n + 1)); petit = (lab > 0) & (t_[lab] < t_.max()); REG[petit] = R2[petit]
lab, n = nd.label(land)      # une île appartient à un seul royaume
for k in range(1, n + 1):
    m = lab == k
    if m.sum() < 9000: v, c = np.unique(REG[m], return_counts=True); REG[m] = v[c.argmax()]
CONT = lab == lab[int(OY * PPD), int(OX * PPD)]
REG[~land] = 'sea'; SEA = ~land
E, SA, A, LU, M, CI = (REG == k for k in NOMS)
def pres(m, k):
    return nd.binary_dilation(m, iterations=k)
print('Erigne touche la mer :', int((E & pres(SEA, 2)).sum()), 'px')
NORD = SA & (Y < -2.6 + (fbj(51) - .5)); SUD = SA & ~NORD
CEND = A & (((X + 1.0) / 1.7) ** 2 + ((Y - 5.1) / 1.15) ** 2 < 1 + (fbj(52, 1) - .5) * 2.2)
nz = fbj(31); grain = bp(6, 41); fine = np.random.default_rng(3).random((H + 60, W + 60))[:H, :W]
ORBE, VERVONNE = V.ORBE, V.VERVONNE; COL = V.COL_COURONNE
def fv(x, y): return int(round((x + OX) * PPD)), int(round((y + OY) * PPD))
def dil(m, k=1):
    return pres(m, k)
def dist_poly(poly):
    best = np.full(X.shape, 1e9)
    for (a, b) in zip(poly, poly[1:]): best = np.minimum(best, capsule(*a, *b, 0))
    return best
def mix(c1, c2, t): return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
img = np.zeros((H, W, 3), np.uint8)

# ---------- relief et forêts ----------
ONDE = (fbj(71, 1.4) - .5)
CIMES = E & (Y < -4.35 + ONDE * 1.6) & (nz > .3) & (np.hypot(X - 2.9, Y + 5.2) > .3)
ECH = E & (dist_poly(V.ECHINE) < .52 + ONDE * .5) & (np.hypot(X - COL[0], Y - COL[1]) > .26)
LEV = E & (((X - 1.75) / .85) ** 2 + ((Y - .92) / .62) ** 2 < 1 + ONDE)
HAUTS = E & (((X - .85) / .5) ** 2 + ((Y + .33) / .26) ** 2 < 1 + ONDE)
CROCS = A & (dist_poly(V.CROCS) < .30 + ONDE * .3) & (np.hypot(X - 1.55, Y - 2.65) > .22)
MZ = CIMES | ECH | LEV
a0, a1, a2, a3 = V.ALPAGES
ALPES = E & (X > a0) & (X < a1 + .5) & (Y > a2 - 1) & (Y < a3 + ONDE) & ~MZ
MHILL = M & (fbj(73) > .54); AHILL = A & ~CEND & (fbj(72) > .62) & ~CROCS
fz = fbj(81, 1.1)
VERV = E & (X < 4.6) & (Y > -2.75 + ONDE * 2) & (X + Y * .4 < 3.4) & ~MZ
LANDES = E & (X > 4.8) & (Y > .2) & ~MZ
FOREST = (VERV & (fz > .37)) | (E & ~VERV & ~MZ & ~ALPES & (fz > .57)) | (ALPES & (fz > .6)) | (NORD & (fz > .6)) | (CI & (fz > .62))
DEADF = M & ~MHILL & (fz > .42); ORCH = (LU & (fz > .56)) | (SUD & (fz > .58))
CLEAR = np.zeros((H, W), bool)

# ---------- sol ----------
t = nz * .7 + grain * .3 + (fine - .5) * .18
def sol(mask, c3, s=(.45, .6)):
    img[mask & (t <= s[0])] = c3[2]; img[mask & (t > s[0]) & (t <= s[1])] = c3[1]; img[mask & (t > s[1])] = c3[0]
sol(E & ~VERV, [(132, 184, 78), (112, 166, 66), (94, 146, 58)]); sol(VERV, [(116, 170, 70), (98, 152, 60), (82, 134, 54)])
sol(ALPES, [(156, 198, 98), (136, 184, 86), (118, 166, 76)])
sol(LANDES & (bp(13, 56) > .52), [(168, 150, 110), (150, 134, 92), (136, 120, 90)])
sol(NORD, [(128, 158, 104), (112, 142, 94), (98, 128, 86)]); sol(NORD & (bp(12, 55) > .6), [(160, 124, 160), (140, 106, 142), (120, 92, 124)])
sol(SUD, [(206, 196, 120), (192, 180, 104), (176, 162, 92)]); sol(A, [(214, 146, 76), (198, 124, 62), (178, 106, 54)])
sol(CEND, [(104, 86, 80), (88, 72, 68), (72, 58, 58)]); sol(LU, [(232, 224, 178), (220, 210, 160), (204, 196, 146)])
sol(LU & (bp(15, 57) > .62), [(200, 214, 140), (186, 202, 126), (170, 188, 114)]); sol(M, [(84, 70, 102), (72, 60, 90), (60, 50, 76)])
sol(CI, [(176, 206, 132), (158, 190, 118), (142, 172, 106)])
s0, s1, s2 = V.SABLES; SABLES = A & (X > s0 + ONDE * 3) & (X < s1 + ONDE * 3) & (Y > s2 + ONDE * 2); AHILL &= ~SABLES
sol(SABLES, [(232, 186, 112), (220, 168, 98), (204, 150, 86)])
for _ in range(W * H // 42):
    x, y = random.randrange(2, W - 2), random.randrange(2, H - 2); r = REG[y, x]
    if r in ('erigne', 'cites'):
        c = img[y, x]; img[y, x] = (max(0, int(c[0]) - 22), max(0, int(c[1]) - 26), max(0, int(c[2]) - 16))
        if random.random() < .08 and not VERV[y, x]: img[y, x] = random.choice([(250, 240, 150), (246, 246, 240), (236, 150, 170)])
    elif r == 'ardance' and random.random() < .4: img[y, x] = (160, 96, 50)
    elif r == 'lumen' and random.random() < .3: img[y, x] = random.choice([(250, 248, 230), (240, 220, 140)])
dune = SABLES & (ys % 5 == 0) & (np.sin(xs * .18 + ys * .5) > .85); img[dune] = (186, 130, 74)

# ---------- mer et falaises ----------
dist = np.full((H, W), 99); cur = land.copy()
for k in range(1, 13):
    n = dil(cur); dist[n & ~cur] = k; cur = n
img[SEA] = (38, 94, 124); img[SEA & (bp(34, 91) < .42)] = (30, 78, 108)
img[SEA & (dist <= 9)] = (58, 128, 146); img[SEA & (dist <= 4)] = (86, 160, 160)
close = SEA & (ell(11.2, .95, 4.4, 2.6) < 0); img[close & (dist > 9)] = (46, 112, 138); img[close & (dist > 9) & (bp(34, 91) < .42)] = (40, 100, 128)
CLIFF = {'erigne': [(150, 112, 70), (122, 88, 56), (96, 68, 46)], 'salvene_n': [(156, 150, 160), (124, 118, 130), (96, 92, 104)], 'salvene': [(232, 220, 176), (204, 188, 140), (170, 152, 110)],
         'ardance': [(190, 96, 52), (156, 72, 40), (122, 54, 32)], 'lumen': [(244, 240, 222), (218, 210, 186), (186, 178, 154)], 'morne': [(86, 70, 104), (64, 52, 80), (46, 38, 60)], 'cites': [(214, 200, 170), (184, 166, 134), (150, 132, 104)]}
cliffm = np.zeros((H, W), bool)
for (y, x) in zip(*np.nonzero(land & np.roll(SEA, -1, 0))):
    cols = CLIFF['salvene_n' if NORD[y, x] else REG[y, x]]; hgt = 3 if (x // 3 + y) % 7 == 0 else 4
    for k in range(1, hgt + 1):
        if y + k >= H or land[y + k, x]: break
        img[y + k, x] = cols[0] if k == 1 else (cols[1] if k < hgt and (x + k) % 5 else cols[2]); cliffm[y + k, x] = True
edge = land & dil(SEA & ~cliffm); img[edge] = (img[edge] * .78).astype(np.uint8)
img[SEA & ~cliffm & dil(land | cliffm)] = (214, 238, 222)
for _ in range(W * H // 330):
    x, y = random.randrange(4, W - 8), random.randrange(4, H - 4)
    if SEA[y, x] and dist[y, x] > 5 and SEA[y, x + 5]: img[y, x + 1] = img[y, x + 2] = img[y - 1, x + 3] = img[y, x + 4] = (84, 146, 170)

# ---------- rivières, routes ----------
def courbe(points, wob=2.0):
    pts = []
    for (a, b) in zip(points, points[1:]):
        (ax, ay), (bx, by) = fv(*a), fv(*b); n = int(max(abs(bx - ax), abs(by - ay)) * 2) + 1
        for i in range(n):
            x, y = ax + (bx - ax) * i / n, ay + (by - ay) * i / n; pts.append((x + math.sin(y * .11) * wob, y + math.sin(x * .1) * wob))
    return pts
def disque(px, py, r, col, mask):
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + r and 0 <= py + dy < H and 0 <= px + dx < W and mask[py + dy, px + dx]: img[py + dy, px + dx] = col
RIV = np.zeros((H, W), bool); EP = 2
for riv in [ORBE, VERVONNE] + V.RIVIERES:
    e = EP if riv in (ORBE, VERVONNE) else 1; pts = [(int(x), int(y)) for (x, y) in courbe(riv)]
    for (px, py) in pts: disque(px, py, e + 1, (56, 104, 92), land)
    for (px, py) in pts: disque(px, py, e, (64, 132, 184), land); RIV[max(0, py - e - 4):max(0, py + e + 5), max(0, px - e - 4):max(0, px + e + 5)] = True
    for i, (px, py) in enumerate(pts):
        if i % 11 < 4 and 1 <= py < H and 0 <= px < W and land[py, px]: img[py - 1, px] = (150, 204, 230)
CLEAR |= RIV
# étangs de Vervaille
r = random.Random(8)
for _ in range(26):
    x, y = fv(r.uniform(-3.6, -1.1), r.uniform(1.15, 1.9)); w = r.randint(3, 7)
    if 0 < x < W and 0 < y < H and E[y, x]:
        for dy in range(-3, 4):
            for dx in range(-w, w + 1):
                q = (dx / w) ** 2 + (dy / 3) ** 2
                if q <= 1: img[y + dy, x + dx] = (56, 104, 92) if q > .7 else ((120, 180, 210) if dy < -1 else (70, 134, 178)); CLEAR[y + dy, x + dx] = True
for rt in V.ROUTES:
    for (x, y) in courbe(rt, 1.5):
        px, py = int(x), int(y)
        if 0 <= py < H - 2 and 0 <= px < W - 2 and land[py, px]:
            if not RIV[py, px]:
                img[py, px] = (222, 192, 138); img[py + 1, px] = (168, 132, 88)
            CLEAR[max(0, py - 3):py + 6, max(0, px - 4):px + 5] = True
VIGNE = SUD & (bp(12, 58) > .64) & ~CLEAR; img[VIGNE & (ys % 3 == 0)] = (112, 132, 60); img[VIGNE & (ys % 3 == 0) & (xs % 4 == 0)] = (120, 70, 104)

# ---------- sprites repris de carte_v5.py ----------
INK = (40, 28, 26)
def put(x, y, c):
    if 0 <= x < W and 0 <= y < H: img[y, x] = c
def rect(x0, y0, x1, y1, c):
    for yy in range(y0, y1 + 1):
        for xx in range(x0, x1 + 1): put(xx, yy, c)

# ---------- sprites du décor ----------
def arbre(x, y, r, pal):
    o, s, b, l = pal
    cx, cy = x, y - r - 1
    for dy in range(-r - 1, r + 2):
        for dx in range(-r - 1, r + 2):
            d2 = dx * dx + dy * dy
            if d2 > (r + 0.6) ** 2: continue
            if d2 > (r - 0.5) ** 2:
                c = o if (dx + dy) > -r * 0.4 else s
            elif dx + dy <= -r and d2 > 1: c = l
            elif dx + dy >= r - 1: c = s
            else: c = b
            put(cx + dx, cy + dy, c)
    put(cx - 1, cy - 1, l)
    put(x, y, mix(o, (0, 0, 0), 0.2))
def sapin(x, y, h, pal):
    o, s, b, l = pal
    put(x, y, (70, 46, 30)); put(x, y - 1, (70, 46, 30))
    for i in range(h):
        yy = y - 2 - i; half = (h - i) // 2 + (1 if i % 3 == 0 else 0)
        for dx in range(-half - 1, half + 2):
            if abs(dx) == half + 1: c = o
            elif dx < 0: c = l if dx == -half else b
            else: c = s
            put(x + dx, yy, c)
    put(x, y - h - 2, o)
def arbre_mort(x, y, h):
    for i in range(h): put(x, y - i, (52, 40, 60))
    for (dx, dy) in [(-1, -h + 3), (-2, -h + 2), (1, -h + 4), (2, -h + 3), (3, -h + 2), (-1, -h + 6), (-2, -h + 5)]: put(x + dx, y + dy, (66, 52, 76))
    put(x, y - h, (140, 80, 190))
def montagne(x, y, w, h, pal, neige=True, seed=0):
    o, l, b, s, sl, ss = pal          # contour, face éclairée, arête, face ombrée, neige éclairée, neige ombrée
    rr = random.Random(seed)
    px = x + rr.randint(-w // 4, w // 4)
    ligne_neige = y - h + int(h * rr.uniform(0.32, 0.45))
    rows = []
    for i in range(h + 1):
        yy = y - h + i; f = i / h
        left = int(round(px - (px - (x - w)) * f)) + (rr.randint(-1, 0) if i > 2 else 0)
        right = int(round(px + ((x + w) - px) * f)) + (rr.randint(0, 1) if i > 2 else 0)
        ridge = int(round(px + (rr.uniform(-0.15, 0.25)) * (right - left) * f))
        rows.append((yy, left, right, ridge))
    for (yy, left, right, ridge) in rows:
        jag = rr.randint(-1, 1)
        for xx in range(left, right + 1):
            snow = neige and yy < ligne_neige + (jag if (xx % 3) else 0)
            if xx < ridge: c = sl if snow else l
            elif xx == ridge: c = sl if snow else b
            else: c = ss if snow else s
            if not snow and (xx * 7 + yy * 13) % 17 == 0: c = mix(c, o, 0.35)
            put(xx, yy, c)
        put(left - 1, yy, o); put(right + 1, yy, o)
    put(px, y - h - 1, o)
    for (yy, left, right, ridge) in rows[::3]:
        if yy > ligne_neige + 2: put(ridge + 1, yy, mix(s, o, 0.4))
PAL_M = ((52, 44, 44), (170, 160, 146), (198, 190, 176), (112, 104, 98), (246, 248, 252), (196, 206, 224))
PAL_E = ((44, 44, 54), (156, 156, 168), (190, 190, 204), (98, 98, 114), (246, 248, 252), (192, 204, 226))
PAL_L = ((58, 46, 38), (170, 150, 118), (196, 178, 146), (118, 100, 80), (246, 248, 252), (196, 206, 224))
PAL_MO = ((30, 22, 40), (110, 92, 128), (130, 112, 150), (70, 56, 88), (150, 130, 170), (110, 96, 130))
PAL_AR = ((70, 34, 22), (214, 132, 70), (232, 160, 88), (160, 84, 44), (0, 0, 0), (0, 0, 0))
PAL_ROC = ((84, 34, 30), (206, 108, 78), (232, 142, 104), (146, 66, 54), (0, 0, 0), (0, 0, 0))
PAL_SO = ((90, 46, 20), (246, 178, 74), (255, 214, 120), (196, 112, 44), (0, 0, 0), (0, 0, 0))

TREE_E = ((28, 62, 36), (42, 96, 50), (60, 124, 60), (96, 160, 78))
TREE_V = ((24, 54, 32), (36, 84, 44), (52, 110, 54), (86, 146, 70))
PINE_E = ((22, 48, 36), (34, 74, 52), (46, 96, 62), (74, 130, 84))
PINE_N = ((34, 56, 46), (52, 82, 66), (70, 104, 80), (104, 138, 108))
OLIVE = ((70, 80, 50), (110, 122, 74), (136, 150, 92), (170, 182, 120))
ORCHARD = ((88, 110, 60), (130, 156, 84), (160, 184, 104), (206, 222, 150))
def grille(mask, pas, seed):
    r = random.Random(seed); pts = []
    for gy in range(0, H, pas):
        for gx in range(0, W, pas):
            x = gx + r.randint(0, pas - 1); y = gy + r.randint(0, pas - 1)
            if 0 <= x < W and 0 <= y < H and mask[y, x]: pts.append((x, y))
    return pts
# ---------- bâtiments ----------
def contour_rect(x0, y0, x1, y1):
    for xx in range(x0 - 1, x1 + 2): put(xx, y0 - 1, INK); put(xx, y1 + 1, INK)
    for yy in range(y0 - 1, y1 + 2): put(x0 - 1, yy, INK); put(x1 + 1, yy, INK)
def toit_pointu(x, y, half, h, c):
    for i in range(h):
        w_ = round(half * (i + 1) / h)
        for dx in range(-w_, w_ + 1): put(x + dx, y - h + i, mix(c, (255, 255, 255), 0.25) if dx < 0 else c)
        put(x - w_ - 1, y - h + i, INK); put(x + w_ + 1, y - h + i, INK)
    put(x, y - h - 1, INK)
def tour_b(x, y, w, h, mur, toit, toit_h=6):
    contour_rect(x - w, y - h, x + w, y)
    for yy in range(y - h, y + 1):
        for xx in range(x - w, x + w + 1): put(xx, yy, mix(mur, (0, 0, 0), 0.18) if xx > x else mur)
    put(x, y - h + 3, INK); put(x, y - h + 4, INK)
    toit_pointu(x, y - h - 1, w + 1, toit_h, toit)
def muraille(x0, x1, y, h, mur):
    contour_rect(x0, y - h, x1, y)
    for yy in range(y - h, y + 1):
        for xx in range(x0, x1 + 1): put(xx, yy, mur if (xx + (yy // 2)) % 5 else mix(mur, (0, 0, 0), 0.15))
    for xx in range(x0, x1 + 1, 2): put(xx, y - h - 1, mur); put(xx, y - h - 2, INK)
def chateau(x, y, mur, toit, grand=True, drapeau=(200, 40, 40)):
    s = 1 if grand else 0
    muraille(x - 10 - 2 * s, x + 10 + 2 * s, y, 6, mur)
    tour_b(x - 11 - 2 * s, y, 3, 11 + s * 2, mur, toit)
    tour_b(x + 11 + 2 * s, y, 3, 11 + s * 2, mur, toit)
    tour_b(x, y - 3, 5, 15 + s * 4, mur, toit, 8)
    for i in range(5): put(x, y - 3 - 15 - s * 4 - 9 - i, INK)
    rect(x + 1, y - 3 - 15 - s * 4 - 13, x + 4, y - 3 - 15 - s * 4 - 11, drapeau)
    rect(x - 2, y - 4, x + 2, y, (54, 36, 30)); put(x - 1, y - 5, (54, 36, 30)); put(x, y - 5, (54, 36, 30)); put(x + 1, y - 5, (54, 36, 30))
    for xx in (x - 6, x + 6): put(xx, y - 3, (255, 220, 120))
def maison(x, y, mur=(226, 206, 168), toit=(178, 72, 52), bois=(110, 72, 44)):
    contour_rect(x - 4, y - 4, x + 4, y)
    rect(x - 4, y - 4, x + 4, y, mur); rect(x + 1, y - 4, x + 4, y, mix(mur, (0, 0, 0), 0.15))
    for xx in (x - 4, x, x + 4):
        for yy in range(y - 4, y + 1): put(xx, yy, bois)
    rect(x - 4, y - 2, x + 4, y - 2, bois)
    put(x - 2, y - 1, (60, 40, 30)); put(x - 2, y, (60, 40, 30)); put(x + 2, y - 3, (255, 226, 140))
    for i in range(5):
        for dx in range(-5 + i, 6 - i): put(x + dx, y - 5 - i, mix(toit, (255, 255, 255), 0.2) if dx < 0 else toit)
        put(x - 6 + i, y - 5 - i, INK); put(x + 6 - i, y - 5 - i, INK)
    put(x, y - 10, INK)
def village(x, y, toit=(178, 72, 52), mur=(226, 206, 168)):
    maison(x - 6, y - 3, mur, toit); maison(x + 5, y - 4, mur, toit); maison(x, y + 2, mur, toit)
def ville(x, y, mur, toit, tourc):
    maison(x - 9, y - 2, mur, toit); maison(x + 9, y - 1, mur, toit)
    tour_b(x, y - 2, 3, 12, tourc, toit); maison(x - 3, y + 3, mur, toit); maison(x + 5, y + 4, mur, toit)
def faille(x, y):
    for i in range(16):
        yy = y - 16 + i; w_ = int(6 * math.sin(i / 16 * math.pi))
        for dx in range(-w_ - 1, w_ + 2):
            c = (255, 214, 90) if abs(dx) == w_ + 1 else ((90, 20, 130) if abs(dx) < w_ - 1 else (170, 70, 220))
            put(x + dx, yy, c)
    for (dx, dy) in [(-9, -10), (9, -6), (-7, -2), (8, -14), (0, -19)]: put(x + dx, y + dy, (230, 170, 255))
def lieu_icone(l):
    x, y = fv(l['x'], l['y']); t = l['type']; roy = l['royaume']
    if t == 'capitale':
        col = {'Erigne': ((226, 216, 196), (54, 124, 66), (60, 140, 70)), 'Salvène': ((248, 246, 238), (52, 110, 180), (60, 120, 200)),
               'Ardance': ((222, 170, 120), (160, 36, 26), (240, 180, 40)), 'Lumen': ((255, 252, 238), (230, 190, 70), (255, 236, 140))}[roy]
        chateau(x, y, col[0], col[1], True, col[2])
    elif t == 'citadelle':
        montagne(x - 4, y + 2, 14, 20, PAL_E, True, 99); chateau(x, y - 4, (160, 156, 150), (46, 92, 150), False, (60, 110, 180))
    elif t == 'forteresse':
        muraille(x - 8, x + 8, y, 7, (150, 150, 160)); tour_b(x, y - 2, 4, 14, (164, 164, 174), (64, 64, 76), 7)
        tour_b(x - 8, y, 2, 10, (150, 150, 160), (64, 64, 76), 5); tour_b(x + 8, y, 2, 10, (150, 150, 160), (64, 64, 76), 5)
    elif t == 'ville':
        if roy == 'Ardance':
            ville(x, y, (230, 190, 140), (160, 52, 36), (214, 160, 110))
            for i, c in enumerate([(96, 86, 82)] * 3 + [(170, 160, 150), (200, 192, 184), (220, 214, 208)]): put(x + 4 + i // 2, y - 18 - i, c)
        else: ville(x, y, (236, 232, 222), (60, 92, 140), (200, 196, 186))
    elif t == 'village':
        if roy == 'Lumen': village(x, y, (220, 180, 70), (250, 246, 230))
        elif roy == 'Salvène': village(x, y, (196, 96, 60), (250, 248, 240))
        else: village(x, y)
    elif t == 'ranch':
        maison(x, y, toit=(130, 86, 44))
        for xx in range(x + 6, x + 20): put(xx, y, (120, 84, 50)); put(xx, y - 3, (120, 84, 50))
        for xx in range(x + 6, x + 21, 4): put(xx, y - 1, (120, 84, 50)); put(xx, y - 2, (120, 84, 50)); put(xx, y - 4, (120, 84, 50))
        for (dx, c) in [(10, (240, 240, 236)), (15, (150, 100, 60))]: rect(x + dx, y - 2, x + dx + 2, y - 1, c); put(x + dx + 3, y - 2, c)
    elif t == 'faille': faille(x, y)
    elif t == 'tour': tour_b(x, y, 3, 16, (248, 246, 236), (230, 190, 70), 7); put(x, y - 30, (255, 250, 200))
    elif t == 'phare':
        tour_b(x, y, 3, 16, (246, 246, 246), (200, 46, 46), 5)
        for yy in (y - 5, y - 11): rect(x - 3, yy, x + 3, yy + 1, (200, 46, 46))
        for dx in range(-6, 7): put(x + dx, y - 20, (255, 240, 150)) if abs(dx) > 3 else None
    elif t == 'academie':
        muraille(x - 7, x + 7, y, 7, (220, 168, 118)); tour_b(x - 7, y, 2, 12, (220, 168, 118), (160, 36, 26), 5); tour_b(x + 7, y, 2, 12, (220, 168, 118), (160, 36, 26), 5)
        rect(x - 3, y - 4, x + 3, y - 4, (250, 220, 120))
    elif t == 'atelier':
        maison(x, y, (244, 240, 228), (50, 120, 180), (90, 110, 130)); put(x + 6, y - 2, (120, 200, 230)); put(x + 7, y - 3, (180, 230, 250))
    elif t == 'pont':
        for dx in range(-9, 10):
            yy = y - int(3 * math.cos(dx / 9 * math.pi / 2)); put(x + dx, yy, (176, 168, 156)); put(x + dx, yy + 1, (130, 122, 112)); put(x + dx, yy - 1, INK)
        for dx in (-5, 0, 5): rect(x + dx, y - 1, x + dx, y + 2, (110, 102, 94))
    elif t == 'lac':
        for dy in range(-5, 6):
            w_ = int(10 * math.sqrt(max(0, 1 - (dy / 5.6) ** 2)))
            for dx in range(-w_, w_ + 1): put(x + dx, y + dy, (120, 190, 220) if dy < -2 else (70, 140, 190))
            put(x - w_ - 1, y + dy, (60, 90, 70)); put(x + w_ + 1, y + dy, (60, 90, 70))
        put(x - 3, y - 2, (240, 250, 255)); put(x - 2, y - 2, (240, 250, 255))
    elif t == 'arbre':
        arbre(x, y - 4, 8, ((26, 60, 34), (40, 104, 48), (60, 140, 60), (120, 190, 90)))
        rect(x - 1, y - 4, x + 1, y, (96, 64, 36))
        for (dx, dy) in [(-6, -14), (5, -18), (8, -9), (-9, -8), (0, -22)]: put(x + dx, y + dy, (255, 236, 140))
    elif t == 'menhirs':
        for (dx, h) in [(-8, 6), (-4, 9), (0, 7), (4, 10), (8, 5)]:
            rect(x + dx, y - h, x + dx + 1, y, (176, 172, 182)); rect(x + dx + 2, y - h + 1, x + dx + 2, y, (120, 116, 128))
            put(x + dx, y - h - 1, INK); put(x + dx + 1, y - h - 1, INK)
    elif t == 'salines':
        for j in range(3):
            for i in range(4):
                c = (246, 246, 242) if (i + j) % 2 else (170, 210, 226)
                rect(x - 12 + i * 6, y - 8 + j * 4, x - 8 + i * 6, y - 6 + j * 4, c)
        for i in range(3): rect(x - 9 + i * 7, y - 12, x - 7 + i * 7, y - 10, (250, 250, 250))
    elif t == 'mine':
        montagne(x, y, 9, 10, PAL_M, False, 7); rect(x - 2, y - 4, x + 2, y, (24, 20, 20))
        rect(x - 3, y - 5, x + 3, y - 5, (110, 76, 46)); rect(x - 3, y - 4, x - 3, y, (110, 76, 46)); rect(x + 3, y - 4, x + 3, y, (110, 76, 46))
        for (dx, dy) in [(-6, -12), (5, -14), (7, -6)]: put(x + dx, y + dy, (170, 220, 255))
    elif t == 'clairiere':                                       # herbe claire, et au milieu une tache d'herbe roussie
        for dy in range(-7, 5):
            for dx in range(-11, 12):
                e = (dx / 11) ** 2 + ((dy + 1.5) / 6) ** 2 + (fine[y + dy, x + dx] - .5) * .5; b = (dx / 6) ** 2 + ((dy + 1) / 2.6) ** 2 + (fine[y + dy + 40, x + dx] - .5) * .7
                if b < .45: put(x + dx, y + dy, (92, 66, 40))
                elif b < 1: put(x + dx, y + dy, (150, 118, 58))
                elif e < .9: put(x + dx, y + dy, (142, 190, 84) if (dx * 3 + dy * 5) % 7 else (176, 212, 104))
        for dx, dy in ((-8, -2), (8, -3), (-5, 3), (6, 3)): put(x + dx, y + dy, (62, 110, 48)); put(x + dx, y + dy - 1, (100, 156, 62))
    elif t == 'memorial':
        for (dx, h) in [(-6, 7), (-2, 9), (2, 9), (6, 7)]: rect(x + dx, y - h, x + dx + 1, y, (186, 182, 176)); put(x + dx, y - h - 1, INK)
        rect(x - 6, y - 10, x + 7, y - 10, (150, 146, 140))
    elif t == 'col':
        for i in range(9): put(x, y - i, INK)
        rect(x + 1, y - 9, x + 5, y - 6, (220, 60, 50) if roy == 'Erigne' else (120, 60, 160))
    elif t == 'camp':
        for (cx, cc) in [(-5, (160, 130, 96)), (4, (136, 110, 84))]:
            for i in range(6): rect(x + cx - i, y - 5 + i, x + cx + i, y - 5 + i, cc)
        put(x, y, (255, 170, 60)); put(x, y - 1, (255, 220, 120))
    elif t == 'repaire':
        rect(x - 3, y - 5, x + 3, y, (40, 34, 34)); put(x + 6, y + 1, (110, 76, 46)); rect(x + 4, y + 2, x + 9, y + 2, (110, 76, 46)); rect(x + 6, y - 4, x + 6, y + 1, (230, 226, 214))
    elif t == 'portail':
        for a in range(0, 360, 3):
            for rr in range(3, 16, 2):
                tt = math.radians(a + rr * 25)
                put(int(x + rr * 1.5 * math.cos(tt)), int(y + rr * math.sin(tt)), (190, 90, 240) if rr < 9 else ((120, 50, 170) if rr < 13 else (70, 30, 100)))
        rect(x - 1, y - 1, x + 1, y + 1, (255, 236, 255))

def volcan(x, y):
    montagne(x, y, 30, 34, ((40, 26, 24), (120, 76, 60), (140, 92, 72), (78, 48, 40), (0, 0, 0), (0, 0, 0)), False, 5)
    rect(x - 4, y - 34, x + 4, y - 33, (250, 110, 40)); rect(x - 2, y - 35, x + 2, y - 35, (255, 200, 80))
    for (sx, sgn) in [(-1, -1), (1, 1), (0, -1)]:
        xx = x + sx
        for i in range(30):
            xx += sgn * (1 if i % 3 == 0 else 0); put(xx, y - 33 + i, (250, 110 + (i % 3) * 30, 40))
    for (dx, dy, r) in [(0, -42, 4), (5, -48, 5), (-3, -55, 4), (6, -60, 3)]:
        for ddy in range(-r, r + 1):
            for ddx in range(-r, r + 1):
                if ddx * ddx + ddy * ddy <= r * r: put(x + dx + ddx, y + dy + ddy, (150, 140, 140) if ddx + ddy < 0 else (110, 100, 104))
# ---------- sprites ajoutés ----------
_v5 = lieu_icone
def barque(x, y):
    for dx in range(-4, 5): put(x + dx, y, (110, 72, 44)); put(x + dx, y + 1, INK if abs(dx) == 4 else (84, 54, 34))
    for i in range(7): put(x, y - 1 - i, INK)
    for i in range(5):
        for dx in range(1, 5 - i // 2): put(x + dx, y - 6 + i, (244, 238, 220))
def rade(x, y):      # deux barques sur l'eau la plus proche
    c = [((a - x) ** 2 + (b - y) ** 2, a, b) for b in range(max(9, y - 40), min(H - 9, y + 40), 3) for a in range(max(9, x - 40), min(W - 9, x + 40), 3) if SEA[b - 7:b + 3, a - 6:a + 7].all() and dist[b, a] > 5]
    if c:
        c.sort(); _, a, b = c[0]; barque(a, b); o = [k for k in c if abs(k[1] - a) > 13 or abs(k[2] - b) > 11]
        if o: barque(o[0][1], o[0][2])
def lieu_icone(l):
    x, y = fv(l['x'], l['y']); t, roy = l['type'], l['royaume']
    TOIT = {'erigne': (178, 72, 52), 'salvene': (196, 96, 60), 'ardance': (160, 52, 36), 'lumen': (220, 180, 70), 'cites': (44, 128, 128), 'morne': (70, 60, 84)}
    if t == 'capitale' and roy == 'cites': ville(x, y, (240, 230, 206), (44, 128, 128), (224, 206, 170)); chateau(x + 1, y - 6, (240, 230, 206), (44, 128, 128), False, (230, 120, 60)); maison(x - 12, y + 4, (240, 230, 206), (44, 128, 128)); maison(x + 13, y + 5, (240, 230, 206), (206, 104, 66))
    elif t == 'port': ville(x, y, (236, 226, 204), TOIT[roy], (214, 200, 176)); rade(x, y)
    elif t == 'ruine':
        for (dx, h) in ((-8, 12), (0, 17), (8, 9)):
            contour_rect(x + dx - 2, y - h, x + dx + 2, y); rect(x + dx - 2, y - h, x + dx + 2, y, (112, 100, 126)); rect(x + dx + 1, y - h, x + dx + 2, y, (80, 70, 96)); put(x + dx - 1, y - h, INK); put(x + dx, y - h + 4, (30, 22, 40)); put(x + dx, y - h + 5, (30, 22, 40))
    elif t == 'abbaye': maison(x - 7, y, (250, 246, 230), (220, 180, 70)); maison(x + 7, y, (250, 246, 230), (220, 180, 70)); tour_b(x, y - 1, 3, 14, (250, 246, 230), (230, 190, 70), 7)
    elif l['id'] == 'roc-argens':      # le grand rocher rouge à trois pointes, le village blanc à son pied
        montagne(x - 8, y - 5, 9, 17, PAL_ROC, False, 3); montagne(x + 14, y - 4, 9, 14, PAL_ROC, False, 8); montagne(x + 3, y - 4, 13, 25, PAL_ROC, False, 5)
        village(x, y, (196, 96, 60), (250, 248, 240))
    elif t == 'inconnu': pass
    else: _v5(dict(l, royaume={'erigne': 'Erigne', 'salvene': 'Salvène', 'ardance': 'Ardance', 'lumen': 'Lumen', 'morne': 'Morne'}.get(roy, 'Erigne')))
COTE = {'port-salvene', 'port-franc', 'observatoire', 'atelier-marees', 'anse-mouettes', 'salines', 'phare-brumes', 'verrou', 'iles-blanches', 'ile-contrebandiers', 'grande-ile', 'ile-serment'}
V.lieux = [dict(id=i, nom=n, royaume=p, type=t, x=x, y=y) for (i, n, p, t, x, y) in V.LIEUX]
# ports et phares ramenés juste au bord de l'eau
dm = nd.distance_transform_edt(land)
for l in V.lieux:
    if l['type'] == 'port' or l['id'] in COTE:
        px, py = fv(l['x'], l['y']); c = 13 if l['type'] in ('port', 'capitale') else 9
        ok = (dm > c - 4) & (dm < c + 6) & (REG == l['royaume']); ok[:30] = ok[-30:] = False
        if l['id'] in ('iles-blanches', 'ile-contrebandiers', 'phare-brumes'): ok &= ~CONT
        yy, xx = np.nonzero(ok); i = ((xx - px) ** 2 + (yy - py) ** 2).argmin(); l['x'], l['y'] = xx[i] / PPD - OX, yy[i] / PPD - OY
dr = nd.distance_transform_edt
for l in V.lieux:      # aucun lieu du mauvais côté d'une frontière
    px, py = fv(l['x'], l['y'])
    if l['type'] != 'zone' and l['royaume'] in NOMS and REG[py, px] != l['royaume']:
        yy, xx = np.nonzero(dr(REG == l['royaume']) > 9); i = ((xx - px) ** 2 + 4 * (yy - py) ** 2).argmin(); l['x'], l['y'] = xx[i] / PPD - OX, yy[i] / PPD - OY
LIEUX = [l for l in V.lieux if -OX < l['x'] < W / PPD - OX and -OY < l['y'] < H / PPD - OY]
RAY = {'lac': 20, 'capitale': 30, 'citadelle': 16, 'forteresse': 18, 'ville': 22, 'port': 24, 'village': 17, 'volcan': 0, 'zone': 0, 'inconnu': 0, 'dans-ville': 0, 'clairiere': 0}
CACHE = {'dans-ville', 'volcan', 'zone', 'inconnu'}
for l in LIEUX:
    rv = RAY.get(l['type'], 13)
    if l['type'] in CACHE or not rv: continue
    if l['id'] in ('ranch', 'bosquet'): rv = 9
    if l['id'] == 'roc-argens': rv = 27
    px, py = fv(l['x'], l['y']); CLEAR[(xs - px) ** 2 + ((ys - py + 6) * 1.2) ** 2 < rv ** 2] = True
VOLC = fv(-.95, 5.35); CLEAR[(xs - VOLC[0]) ** 2 + ((ys - VOLC[1] + 20) * 1.1) ** 2 < 42 ** 2] = True
for (sx, sy) in V.SOLAIRES: px, py = fv(sx, sy); CLEAR[(xs - px) ** 2 + (ys - py) ** 2 < 12 ** 2] = True
OBJ = []; ri = random.randint
libre = ~CLEAR
def semer(m, pas, seed, f, p=1):
    r = random.Random(seed + 500)
    for (x, y) in grille(m & libre, pas, seed):
        if r.random() < p: OBJ.append((y, f, (x, y)))
def mont(w0, w1, h0, h1, pal, n): return lambda x, y: montagne(x, y, ri(w0, w1), ri(h0, h1), pal, random.random() < n, x * 31 + y)
semer(ECH, 11, 1, mont(11, 16, 20, 31, PAL_E, 1)); semer(LEV & ~ECH, 11, 2, mont(9, 13, 13, 20, PAL_L, .25)); semer(CIMES & ~ECH, 12, 3, mont(10, 15, 16, 27, PAL_M, 1))
semer(HAUTS & ~MZ, 11, 4, mont(7, 10, 8, 12, PAL_L, 0)); semer(CROCS, 10, 5, mont(9, 13, 17, 26, PAL_AR, 0)); semer(MHILL, 13, 6, mont(9, 13, 12, 22, PAL_MO, 0)); semer(AHILL, 15, 7, mont(8, 12, 9, 14, PAL_AR, 0))
RT = 3; pf = 6
semer(FOREST & NORD, 6, 11, lambda x, y: sapin(x, y, ri(7, 10), PINE_N)); semer(FOREST & (ALPES | (E & (Y < -3.2))), 6, 12, lambda x, y: sapin(x, y, ri(8, 11), PINE_E))
semer(FOREST & VERV & (Y >= -3.2) & ~HAUTS, pf, 13, lambda x, y: arbre(x, y, RT, TREE_V)); semer(FOREST & E & ~VERV & ~ALPES & (Y >= -3.2), pf, 14, lambda x, y: arbre(x, y, RT, TREE_E)); semer(FOREST & CI, 7, 15, lambda x, y: arbre(x, y, 3, TREE_E))
semer(((dil(MZ | HAUTS, 9) & E) | ALPES) & ~FOREST, 9, 16, lambda x, y: sapin(x, y, ri(7, 10), PINE_E), .4); semer(E & ~FOREST & ~MZ & ~ALPES, 14, 17, lambda x, y: arbre(x, y, 2, TREE_E), .5)
semer(DEADF, 7, 18, lambda x, y: arbre_mort(x, y, ri(6, 9)))
for gy in range(0, H, 7):
    for gx in range(gy % 14 // 2, W, 7):
        if ORCH[gy, gx] and libre[gy, gx]: OBJ.append((gy, arbre, (gx, gy, 2, OLIVE if SUD[gy, gx] else ORCHARD)))
def roc(x, y): rect(x - 2, y - 2, x + 1, y, (150, 144, 156)); put(x - 2, y - 2, (190, 184, 196)); rect(x - 2, y + 1, x + 1, y + 1, (90, 84, 96))
semer((NORD | LANDES) & ~FOREST, 12, 19, roc, .35); semer(A & ~CEND & ~SABLES & ~CROCS, 12, 20, lambda x, y: arbre(x, y, 1, ((96, 70, 40), (126, 104, 56), (150, 128, 70), (176, 156, 90))), .35)
# hameaux sans nom : ils donnent l'échelle
murs = {'erigne': ((226, 206, 168), (178, 72, 52)), 'salvene': ((250, 248, 240), (196, 96, 60)), 'ardance': ((230, 190, 140), (160, 52, 36)), 'lumen': ((250, 246, 230), (220, 180, 70)), 'cites': ((240, 230, 206), (44, 128, 128))}
r = random.Random(77); pts = [fv(l['x'], l['y']) for l in LIEUX]
for _ in range(4000):
    x, y = r.randrange(20, W - 20), r.randrange(20, H - 20); reg = REG[y, x]
    if reg not in murs or MZ[y, x] or CROCS[y, x] or CEND[y, x] or SABLES[y, x] or RIV[y, x] or not land[y - 12:y + 13, x - 12:x + 13].all() or any(abs(x - a) < 46 and abs(y - b) < 38 for (a, b) in pts): continue
    if math.hypot(X[y, x] - .5, Y[y, x] - .7) < 1.7: continue
    if len(pts) > len(LIEUX) + 46: break
    pts.append((x, y)); m, to = murs[reg]
    OBJ = [o for o in OBJ if not (abs(o[2][0] - x) < 13 and -8 < o[0] - y < 11)]
    OBJ.append((y, lambda x, y, m=m, to=to: (maison(x, y, m, to), maison(x + 9, y + 3, m, to) if (x + y) % 2 else None), (x, y)))
for l in LIEUX:
    if l['type'] == 'clairiere': px, py = fv(l['x'], l['y']); OBJ = [o for o in OBJ if not ((o[0] - py - 1) ** 2 * 1.7 + (o[2][0] - px) ** 2 < (14) ** 2)]
    if l['type'] == 'inconnu' or l['type'] in CACHE: continue
    OBJ.append((fv(l['x'], l['y'])[1] + .5, lambda *a, l=l: lieu_icone(l), (fv(l['x'], l['y']))))
for (sx, sy) in V.SOLAIRES: px, py = fv(sx, sy); OBJ.append((py, lambda x, y: montagne(x, y, ri(8, 11), ri(16, 22), PAL_SO, False, x), (px, py)))
OBJ.append((VOLC[1], volcan, VOLC))
OBJ.sort(key=lambda o: o[0])
for (_, f, a) in OBJ: f(*a)

# ---------- voile de Morne, frontières ----------
fa = (.14 + .40 * bp(27, 61) + .08 * ((xs + ys) % 2)) * M
img[:] = (img * (1 - fa[..., None]) + np.array([112, 86, 144]) * fa[..., None]).astype(np.uint8)
for _ in range(110):
    x, y = random.randrange(W), random.randrange(H)
    for i in range(ri(4, 12)):
        x += random.choice([-1, 0, 1]); y += random.choice([0, 1])
        if 0 <= x < W and 0 <= y < H and M[y, x]: img[y, x] = (170, 90, 220)
# Outre-Brume : silhouette mangée par la brume
f = np.clip(1.25 - np.hypot(X + 9.2, Y + 10.0) / 3.0, 0, .85)[..., None]; img[:] = (img * (1 - f) + np.array([150, 176, 196]) * f).astype(np.uint8)
F = np.zeros((H, W), bool)
for ax in (0, 1): b = np.roll(REG, -1, ax); F |= (REG != b) & (REG != 'sea') & (b != 'sea')
F[-1] = F[:, -1] = False; F = dil(F) & land; img[F & (((xs + ys) // 3) % 3 == 0)] = (74, 40, 30)
for l in LIEUX:
    if l['type'] == 'portail': lieu_icone(l)
Image.fromarray(img).save(os.path.join(RACINE, 'plateforme/img/carte-varennes-v6.png'), optimize=True)

# ---------- régions et zones cliquables ----------
m1, m2 = (fbj(61, 1.3) - .5) * 1.1, (fbj(62, 1.3) - .5) * 1.1
ZONE = np.full((H, W), '', dtype=object)
for (n, gr) in V.GRAINES.items():
    noms = list(gr); dz = np.stack([np.min(np.stack([np.hypot(X + m1 * calme - a, Y + m2 * calme - b) for (a, b) in gr[z]]), 0) for z in noms])
    ZONE[REG == n] = np.array(noms, dtype=object)[dz.argmin(0)][REG == n]
ZONE[ECH] = "L'Échine"; ZONE[CEND] = 'Le Mont Ardent'
ZONE[NORD] = 'Le Pays des Brumes'; ZONE[SUD] = 'La Côte Dorée'; ZONE[SA & ~CONT] = 'Les Archipels'
VOILE = Y + (fbj(64) - .5) * 1.2 < -6.95; ZONE[M & VOILE] = 'Le Voile'; ZONE[M & ~VOILE] = 'Les Marches de Morne'
ZONE[CI & CONT] = 'La Rive Franche'; ZONE[CI & ~CONT] = 'Les Îles de la Mer Close'
ZONE[np.hypot(X + 9.4, Y + 10) < 2.6] = ''      # Outre-Brume : on la voit, on ne peut pas y aller
ZONE[~CONT & (A | LU | E)] = ''      # îlots sans histoire : ils ne doivent pas élargir le cadrage de leur région
PAS = 6; zr, zz = REG[3::PAS, 3::PAS], ZONE[3::PAS, 3::PAS]      # grille de 240 x 170
faux = []
for l in V.lieux:
    px, py = fv(l['x'], l['y']); l['region'] = ZONE[py, px]
    if REG[py, px] != l['royaume'] or not l['region']: faux.append(l['id'])
assert not faux, faux
cles = sorted({(a, b) for (a, b) in zip(zr[zz != ''], zz[zz != ''])}); num = {c: i + 1 for i, c in enumerate(cles)}
json.dump(dict(largeur=W // PAS, hauteur=H // PAS, zones=[None] + [list(c) for c in cles], grille=[' '.join(str(num[(a, b)] if b else 0) for (a, b) in zip(ra, rb)) for (ra, rb) in zip(zr, zz)]),
          open(os.path.join(RACINE, 'plateforme/sources/zones-v6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump([dict(id=l['id'], nom=l['nom'], royaume=l['royaume'], region=l['region'], type=l['type'], x_pct=round(fv(l['x'], l['y'])[0] / W * 100, 2), y_pct=round(fv(l['x'], l['y'])[1] / H * 100, 2)) for l in V.lieux],
          open(os.path.join(RACINE, 'plateforme/sources/lieux-v6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for z in cles: print(z[0], '/', z[1], ':', ', '.join(l['nom'] for l in V.lieux if l['region'] == z[1] and l['royaume'] == z[0]))
