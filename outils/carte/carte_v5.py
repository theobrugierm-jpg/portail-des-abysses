# Carte de Varennes v5 : rendu détaillé (falaises, forêts denses, montagnes en relief, bâtiments)
# Même forme et mêmes lieux que la v4 (atlas v2 validé par Théo le 20/12/2026).
# Usage : python3 carte_v5.py DOSSIER_SORTIE [POLICES]
#   POLICES = dossier contenant p400.woff et p700.woff (Pixelify Sans, paquet npm @fontsource/pixelify-sans)
import numpy as np, random, math, sys, json, os
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
FONTS = sys.argv[2] if len(sys.argv) > 2 else '/tmp/carte'
K = 3                      # pixels fins par pixel de la v3
W0, H0 = 240, 170          # repère de la v3 (toutes les coordonnées ci-dessous)
W, H = W0 * K, H0 * K
random.seed(11)

def vnoise(cell, seed, k=K):
    r = np.random.default_rng(seed); c = cell * k
    gw, gh = int(W // c) + 2, int(H // c) + 2
    g = r.random((gh, gw)); ys, xs = np.mgrid[0:H, 0:W]
    fx, fy = xs / c, ys / c; x0, y0 = fx.astype(int), fy.astype(int); tx, ty = fx - x0, fy - y0
    tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty)
    a = g[y0, x0]; b = g[y0, x0 + 1]; c_ = g[y0 + 1, x0]; d = g[y0 + 1, x0 + 1]
    return a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c_ * (1 - tx) * ty + d * tx * ty
def fbm(seed): return vnoise(32, seed) * 0.55 + vnoise(14, seed + 1) * 0.3 + vnoise(6, seed + 2) * 0.15

ys, xs = np.mgrid[0:H, 0:W]
X, Y = xs / K, ys / K

# ---------- terres (même forme que la v3/v4) ----------
d = np.sqrt(((X - 128) / 108) ** 2 + ((Y - 86) / 76) ** 2)
land = (d + (fbm(11) - 0.5) * 0.55) < 0.93
land &= ~(X < 22 + fbm(12) * 18)
for (ix, iy, r) in [(14, 60, 5), (10, 110, 4), (20, 140, 3)]:
    land |= ((X - ix) ** 2 + (Y - iy) ** 2) < r * r * (0.6 + fbm(13) * 0.8)
rng = np.random.default_rng(5)
for _ in range(34):
    if rng.random() < 0.5: ix, iy = rng.uniform(3, 22), rng.uniform(30, 78)
    else: ix, iy = rng.uniform(4, 26), rng.uniform(104, 136)
    r = rng.uniform(0.9, 2.6)
    land |= ((X - ix) ** 2 + ((Y - iy) * 1.2) ** 2) < r * r * (0.7 + fbm(14) * 0.6)
seeds = {'erigne': (122, 84, 1.15), 'salvene': (38, 90, 0.58), 'ardance': (126, 152, 0.72),
         'lumen': (218, 92, 0.6), 'morne': (124, 8, 0.66)}
n1 = (fbm(21) - 0.5) * 34; n2 = (fbm(22) - 0.5) * 34
keys = list(seeds)
stack = np.stack([np.sqrt((X + n1 - sx) ** 2 + (Y + n2 - sy) ** 2) / wt for (sx, sy, wt) in seeds.values()])
REG = np.array(keys)[stack.argmin(0)]
REG[~land] = 'sea'
REG[land & (X < 27)] = 'salvene'
E, SA, A, LU, M = (REG == k for k in ['erigne', 'salvene', 'ardance', 'lumen', 'morne'])
SEA = ~land
NORD = SA & (Y < 70 + (fbm(51) - 0.5) * 6); SUD = SA & ~NORD
CEND = A & (((X - 98) / 22) ** 2 + ((Y - 152) / 12) ** 2 < 1 + (fbm(52) - 0.5) * 0.8)
nz = fbm(31); grain = vnoise(2, 41); fine = np.random.default_rng(3).random((H, W))

COL_COURONNE = (141, 71)
ECHINE = [(146, 58), (143, 66), (140, 74), (139, 82), (136, 92), (131, 100), (126, 106)]
ORBE = [(124, 50), (114, 54), (100, 58), (86, 62), (72, 66), (58, 67), (46, 66), (34, 66), (20, 66)]
VERVONNE = [(97, 147), (95, 138), (92, 128), (88, 118), (80, 110), (68, 104), (56, 100), (44, 98), (34, 98), (20, 98)]

def fv(x, y): return int(round(x * K)), int(round(y * K))
def dil(m, k=1):
    o = m.copy()
    for _ in range(k):
        o = o | np.roll(o, 1, 0) | np.roll(o, -1, 0) | np.roll(o, 1, 1) | np.roll(o, -1, 1)
    return o
def dist_poly_arr(PX, PY, poly):
    best = np.full(PX.shape, 1e9)
    for (a, b) in zip(poly, poly[1:]):
        ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay
        t = np.clip(((PX - ax) * dx + (PY - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        best = np.minimum(best, np.hypot(PX - ax - t * dx, PY - ay - t * dy))
    return best
def mix(c1, c2, t): return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))

img = np.zeros((H, W, 3), np.uint8)

# ---------- zones de relief et de forêt ----------
dE = dist_poly_arr(X, Y, ECHINE)
dCol = np.hypot(X - COL_COURONNE[0], Y - COL_COURONNE[1])
CIMES = E & (Y < 58 + (fbm(71) - 0.5) * 10) & (nz > 0.3)
ECH = E & (dE < 6.5) & (dCol > 4.5)
LEV = E & (((X - 122) / 15) ** 2 + ((Y - 112) / 11) ** 2 < 1)
MZ = CIMES | ECH | LEV
ALPES = E & (X > 146) & (Y < 92) & ~MZ
MHILL = M & (fbm(73) > 0.5)
AHILL = A & ~CEND & (fbm(72) > 0.6) & (X < 160)
fz = fbm(81)
VERV = E & (X < 114) & (Y > 60) & ~MZ
FOREST = (VERV & (fz > 0.33)) | (E & ~VERV & ~MZ & ~ALPES & (fz > 0.56)) | (ALPES & (fz > 0.66))
FOREST |= NORD & (fz > 0.62)
DEADF = M & ~MHILL & (fz > 0.42)
ORCH = (LU & (fz > 0.55)) | (SUD & (fz > 0.58))

# zones dégagées autour des lieux, des rivières et des routes
CLEAR = np.zeros((H, W), bool)

# ---------- sol ----------
t = nz * 0.7 + grain * 0.3 + (fine - 0.5) * 0.18
def sol(mask, c3, seuils=(0.45, 0.6)):
    lo, hi = seuils
    img[mask & (t <= lo)] = c3[2]; img[mask & (t > lo) & (t <= hi)] = c3[1]; img[mask & (t > hi)] = c3[0]
sol(E & ~VERV, [(132, 184, 78), (112, 166, 66), (94, 146, 58)])
sol(VERV, [(116, 170, 70), (98, 152, 60), (82, 134, 54)])
sol(ALPES, [(156, 198, 98), (136, 184, 86), (118, 166, 76)])
sol(NORD, [(128, 158, 104), (112, 142, 94), (98, 128, 86)])
HEATH = NORD & (vnoise(4, 55) > 0.6)
sol(HEATH, [(160, 124, 160), (140, 106, 142), (120, 92, 124)])
sol(SUD, [(206, 196, 120), (192, 180, 104), (176, 162, 92)])
sol(A, [(214, 146, 76), (198, 124, 62), (178, 106, 54)])
sol(CEND, [(104, 86, 80), (88, 72, 68), (72, 58, 58)])
sol(LU, [(232, 224, 178), (220, 210, 160), (204, 196, 146)])
LUG = LU & (vnoise(5, 57) > 0.62)
sol(LUG, [(200, 214, 140), (186, 202, 126), (170, 188, 114)])
sol(M, [(84, 70, 102), (72, 60, 90), (60, 50, 76)])
SABLES = A & (Y > 156) & (X > 140)
sol(SABLES, [(232, 186, 112), (220, 168, 98), (204, 150, 86)])
# petites touffes et fleurs
for _ in range(9000):
    x, y = random.randrange(2, W - 2), random.randrange(2, H - 2)
    if not land[y, x]: continue
    r = REG[y, x]
    if r == 'erigne':
        c = img[y, x]; img[y, x] = (max(0, c[0] - 22), max(0, c[1] - 26), max(0, c[2] - 16))
        if random.random() < 0.08 and not VERV[y, x]: img[y, x] = random.choice([(250, 240, 150), (246, 246, 240), (236, 150, 170)])
    elif r == 'ardance' and random.random() < 0.4:
        img[y, x] = (160, 96, 50)
    elif r == 'lumen' and random.random() < 0.3:
        img[y, x] = random.choice([(250, 248, 230), (240, 220, 140)])
# dunes des Sables Rouges
for yy in range(0, H, 5):
    for xx in range(0, W):
        if SABLES[yy, xx] and math.sin(xx * 0.18 + yy * 0.5) > 0.85: img[yy, xx] = (186, 130, 74)

# ---------- mer, hauts-fonds, falaises ----------
dist = np.full((H, W), 99, np.int32); cur = land.copy()
for k in range(1, 10):
    nxt = dil(cur, 1); dist[nxt & ~cur] = k; cur = nxt
deep, mid, sh1, sh2 = (30, 78, 108), (38, 94, 124), (58, 128, 146), (86, 160, 160)
img[SEA] = mid
img[SEA & (vnoise(10, 91) < 0.42)] = deep
img[SEA & (dist <= 7)] = sh1
img[SEA & (dist <= 3)] = sh2
CLIFF = {'erigne': [(150, 112, 70), (122, 88, 56), (96, 68, 46)], 'salvene_n': [(156, 150, 160), (124, 118, 130), (96, 92, 104)],
         'salvene_s': [(232, 220, 176), (204, 188, 140), (170, 152, 110)], 'ardance': [(190, 96, 52), (156, 72, 40), (122, 54, 32)],
         'lumen': [(244, 240, 222), (218, 210, 186), (186, 178, 154)], 'morne': [(86, 70, 104), (64, 52, 80), (46, 38, 60)]}
def cliff_cols(x, y):
    r = REG[y, x]
    if r == 'salvene': return CLIFF['salvene_n' if NORD[y, x] else 'salvene_s']
    return CLIFF.get(r, CLIFF['erigne'])
top = land & np.roll(SEA, -1, 0)
cliffm = np.zeros((H, W), bool)
for (y, x) in zip(*np.nonzero(top)):
    cols = cliff_cols(x, y); hgt = 4 if REG[y, x] != 'sea' else 0
    if (x // 3 + y) % 7 == 0: hgt = 3
    for k in range(1, hgt + 1):
        if y + k >= H or land[y + k, x]: break
        img[y + k, x] = cols[0] if k == 1 else (cols[1] if k < hgt else cols[2]); cliffm[y + k, x] = True
        if (x + k) % 5 == 0 and k > 1: img[y + k, x] = cols[2]
# bord de terre assombri + écume claire autour des côtes
edge = land & dil(SEA & ~cliffm, 1)
img[edge] = (img[edge] * 0.78).astype(np.uint8)
foam = SEA & ~cliffm & dil(land | cliffm, 1)
img[foam] = (214, 238, 222)
# vaguelettes
for _ in range(1100):
    x, y = random.randrange(4, W - 8), random.randrange(4, H - 4)
    if SEA[y, x] and dist[y, x] > 5 and SEA[y, x + 5]:
        img[y, x + 1] = img[y, x + 2] = (84, 146, 170); img[y - 1, x + 3] = (84, 146, 170); img[y, x + 4] = (84, 146, 170)

# ---------- rivières ----------
def courbe(points, wob=0.7):
    pts = []
    for (a, b) in zip(points, points[1:]):
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * K * 2) + 1
        for i in range(n):
            tt = i / n; x = a[0] + (b[0] - a[0]) * tt; y = a[1] + (b[1] - a[1]) * tt
            pts.append((x + math.sin(y * 0.9) * wob, y + math.sin(x * 0.8) * wob))
    return pts
def disque(px, py, r, col, mask=None):
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + r and 0 <= py + dy < H and 0 <= px + dx < W:
                if mask is None or mask[py + dy, px + dx]: img[py + dy, px + dx] = col
RIV = np.zeros((H, W), bool)
for riv in (ORBE, VERVONNE):
    pts = courbe(riv)
    for (x, y) in pts:
        px, py = fv(x, y); disque(px, py, 3, (56, 104, 92), land)
    for i, (x, y) in enumerate(pts):
        px, py = fv(x, y); disque(px, py, 2, (64, 132, 184), land)
        RIV[max(0, py - 6):py + 7, max(0, px - 6):px + 7] = True
    for i, (x, y) in enumerate(pts):
        px, py = fv(x, y)
        if i % 9 < 3 and land[py, px]: img[py - 1, px] = (150, 204, 230)
CLEAR |= RIV

# ---------- routes ----------
ROUTES = [[(119, 72), (130, 72), COL_COURONNE, (152, 70), (160, 68), (174, 74), (186, 78), (200, 80), (214, 80)],
          [(119, 72), (104, 64), (86, 60), (60, 66), (34, 68), (26, 70)],
          [(119, 72), (108, 84), (90, 96), (66, 100), (32, 100)],
          [(119, 72), (124, 58), (128, 49)],
          [(90, 96), (104, 106), (120, 112)],
          [(124, 146), (118, 138), (112, 132)], [(124, 146), (140, 145), (152, 143)],
          [(214, 80), (206, 92), (200, 104)], [(32, 100), (36, 112), (40, 124)], [(26, 70), (30, 60), (34, 56)]]
for rt in ROUTES:
    pts = courbe(rt, wob=0.5)
    for (x, y) in pts:
        px, py = fv(x, y)
        if 0 <= py < H - 1 and land[py, px] and not RIV[py, px]:
            img[py, px] = (214, 182, 126)
            if not RIV[py + 1, px]: img[py + 1, px] = (168, 132, 88)
        CLEAR[max(0, py - 3):py + 4, max(0, px - 3):px + 4] = True

# ---------- vignes (Côte Dorée) ----------
VIGNE = SUD & (vnoise(4, 58) > 0.64) & ~CLEAR
img[VIGNE & (ys % 3 == 0)] = (112, 132, 60)
img[VIGNE & (ys % 3 == 0) & (xs % 4 == 0)] = (120, 70, 104)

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
PAL_SO = ((90, 46, 20), (246, 178, 74), (255, 214, 120), (196, 112, 44), (0, 0, 0), (0, 0, 0))

TREE_E = ((28, 62, 36), (42, 96, 50), (60, 124, 60), (96, 160, 78))
TREE_V = ((24, 54, 32), (36, 84, 44), (52, 110, 54), (86, 146, 70))
PINE_E = ((22, 48, 36), (34, 74, 52), (46, 96, 62), (74, 130, 84))
PINE_N = ((34, 56, 46), (52, 82, 66), (70, 104, 80), (104, 138, 108))
OLIVE = ((70, 80, 50), (110, 122, 74), (136, 150, 92), (170, 182, 120))
ORCHARD = ((88, 110, 60), (130, 156, 84), (160, 184, 104), (206, 222, 150))

# ---------- lieux ----------
LIEUX = []   # (id, nom, royaume, région, type, x, y, visible)
def L_(i, nom, roy, reg, typ, x, y, vis=True): LIEUX.append(dict(id=i, nom=nom, royaume=roy, region=reg, type=typ, x=x, y=y, visible=vis))
# Erigne
L_('garde-des-cimes', 'Garde des Cimes', 'Erigne', 'Les Cimes-Grises', 'forteresse', 128, 49)
L_('mines-orage', "Mines d'Orage", 'Erigne', 'Les Cimes-Grises', 'mine', 100, 47)
L_('col-des-orages', 'Col des Orages', 'Erigne', 'Les Cimes-Grises', 'col', 113, 45)
L_('haute-roche', 'Haute-Roche', 'Erigne', "L'Échine", 'citadelle', 139, 84)
L_('lac-miroir', 'Lac Miroir', 'Erigne', "L'Échine", 'lac', 128, 89)
L_('col-couronne', 'Col de la Couronne', 'Erigne', "L'Échine", 'col', *COL_COURONNE)
L_('val-caille', 'Val-Caillé', 'Erigne', 'Les Alpages', 'village', 160, 68)
L_('pont-aube', "Pont-de-l'Aube", 'Erigne', 'Les Alpages', 'pont', 186, 78)
L_('pre-foudres', 'Pré des Foudres', 'Erigne', 'Les Alpages', 'remarquable', 168, 56)
L_('champirault', 'Champirault', 'Erigne', 'Les Alpages', 'village', 150, 90)
L_('sylvemont', 'Sylvemont', 'Erigne', "Le Val de l'Orbe", 'capitale', 119, 72)
L_('loge-ordre', "Loge de l'Ordre", 'Erigne', "Le Val de l'Orbe", 'dans-ville', 119, 72)
L_('gue-orbe', "Gué-l'Orbe", 'Erigne', "Le Val de l'Orbe", 'village', 86, 60)
L_('combe', 'Combe-aux-Hêtres', 'Erigne', 'La Forêt de Vervaille', 'village', 90, 96)
L_('ranch', 'Le Ranch', 'Erigne', 'La Forêt de Vervaille', 'ranch', 82, 90)
L_('bosquet', 'Le Bosquet', 'Erigne', 'La Forêt de Vervaille', 'faille', 104, 106)
L_('chene-premier', 'Chêne-Premier', 'Erigne', 'La Forêt de Vervaille', 'arbre', 64, 82)
L_('clairiere-couchant', 'Clairière du Couchant', 'Erigne', 'La Forêt de Vervaille', 'clairiere', 87.5, 130)
L_('roc-aux-cerfs', 'Roc-aux-Cerfs', 'Erigne', 'Les Monts du Levant', 'village', 120, 112)
L_('col-levant', 'Col du Levant', 'Erigne', 'Les Monts du Levant', 'memorial', 130, 116)
L_('clairiere-grise', 'Clairière Grise', 'Erigne', 'Les Monts du Levant', 'clairiere', 99.5, 125.5)
L_('fort-veneur', 'Fort-Veneur', 'Erigne', 'Les Monts du Levant', 'fort', 93, 124, False)   # caché
# Salvène
L_('port-salvene', 'Port-Salvène', 'Salvène', 'La Côte Dorée', 'capitale', 32, 100)
L_('anse-mouettes', 'Anse-aux-Mouettes', 'Salvène', 'La Côte Dorée', 'village', 40, 124)
L_('atelier-marees', 'Atelier des Marées', 'Salvène', 'La Côte Dorée', 'atelier', 30, 113)
L_('salines', 'Les Salines', 'Salvène', 'Le Pays des Brumes', 'salines', 34, 56)
L_('bouche-orbe', "Bouche-d'Orbe", 'Salvène', 'Le Pays des Brumes', 'ville', 26, 70)
L_('pierres-levees', 'Pierres-Levées', 'Salvène', 'Le Pays des Brumes', 'menhirs', 46, 46)
L_('phare-brumes', 'Phare des Brumes', 'Salvène', 'Les Archipels', 'phare', 12, 52)
L_('iles-blanches', 'Îles Blanches', 'Salvène', 'Les Archipels', 'zone', 15, 106)
L_('ile-contrebandiers', 'Île aux Contrebandiers', 'Salvène', 'Les Archipels', 'repaire', 8, 118)
# Ardance
L_('hautbrasier', 'Hautbrasier', "Ardance", 'Le Cœur impérial', 'capitale', 124, 146)
L_('academie', 'Académie des Cadets', "Ardance", 'Le Cœur impérial', 'academie', 134, 150)
L_('mont-ardent', 'Mont Ardent', "Ardance", 'Le Mont Ardent', 'volcan', 99, 152)
L_('terres-cendrees', 'Terres Cendrées', "Ardance", 'Le Mont Ardent', 'zone', 92, 160)
L_('fondebraise', 'Fondebraise', "Ardance", 'Les Monts Solaires', 'ville', 152, 143)
L_('reliquaire', 'Reliquaire des Cinq', "Ardance", 'Les Monts Solaires', 'dans-ville', 152, 143)
L_('rougecol', 'Rougecol', "Ardance", 'Les Marches du Nord', 'forteresse', 112, 132)
# Lumen
L_('lumen', 'Lumen', 'Lumen', 'La Cité de Lumen', 'capitale', 214, 80)
L_('tour-sceaux', 'Tour des Sceaux', 'Lumen', 'La Cité de Lumen', 'dans-ville', 214, 80)
L_('bibliotheque', 'Grande Bibliothèque', 'Lumen', 'La Cité de Lumen', 'dans-ville', 214, 80)
L_('clairval', 'Clairval', 'Lumen', 'Les Plaines de Craie', 'village', 200, 104)
L_('observatoire', "Observatoire de l'Aube", 'Lumen', "La Côte de l'Aube", 'tour', 234, 92)
# Morne
L_('portail', 'Portail des Abysses', 'Morne', 'Le Voile', 'portail', 118, 15)
L_('cite-engloutie', '?', 'Morne', 'Le Voile', 'inconnu', 152, 20)
L_('camp-exiles', 'Camp des Exilés', 'Morne', 'Les Marches de Morne', 'camp', 104, 31)


RAYON = {'lac': 7, 'capitale': 9, 'citadelle': 5, 'forteresse': 6, 'ville': 7, 'village': 6, 'clairiere': 0, 'volcan': 0, 'zone': 0, 'inconnu': 0, 'dans-ville': 0}
for l in LIEUX:
    rv = RAYON.get(l['type'], 4)
    if rv and l['visible']:
        px, py = fv(l['x'], l['y']); CLEAR[(xs - px) ** 2 + ((ys - py + 6) * 1.2) ** 2 < (rv * K) ** 2] = True
VOLC = fv(99, 152)
CLEAR[(xs - VOLC[0]) ** 2 + ((ys - VOLC[1] + 20) * 1.1) ** 2 < 40 ** 2] = True
SOL_PICS = [(166, 146), (172, 145), (177, 148), (164, 151), (170, 152), (176, 153), (182, 150)]
for (sx, sy) in SOL_PICS:
    px, py = fv(sx, sy); CLEAR[(xs - px) ** 2 + (ys - py) ** 2 < 10 ** 2] = True

OBJ = []   # (y de base, fonction, arguments)
def grille(mask, pas, seed):
    r = random.Random(seed); pts = []
    for gy in range(0, H, pas):
        for gx in range(0, W, pas):
            x = gx + r.randint(0, pas - 1); y = gy + r.randint(0, pas - 1)
            if 0 <= x < W and 0 <= y < H and mask[y, x]: pts.append((x, y))
    return pts
# montagnes
for (x, y) in grille(MZ & ~CLEAR, 11, 1):
    vx, vy = x / K, y / K
    if ECH[y, x]: OBJ.append((y, montagne, (x, y, random.randint(11, 16), random.randint(20, 30), PAL_E, True, x * 31 + y)))
    elif LEV[y, x]: OBJ.append((y, montagne, (x, y, random.randint(9, 13), random.randint(13, 20), PAL_L, random.random() < 0.3, x * 31 + y)))
    else: OBJ.append((y, montagne, (x, y, random.randint(10, 15), random.randint(16, 26), PAL_M, True, x * 31 + y)))
for (x, y) in grille(MHILL & ~CLEAR, 12, 2):
    OBJ.append((y, montagne, (x, y, random.randint(9, 13), random.randint(12, 20), PAL_MO, False, x * 31 + y)))
for (x, y) in grille(AHILL & ~CLEAR, 14, 3):
    OBJ.append((y, montagne, (x, y, random.randint(8, 12), random.randint(9, 14), PAL_AR, False, x * 31 + y)))
# forêts
for (x, y) in grille(FOREST & ~CLEAR, 6, 4):
    vy = y / K
    if NORD[y, x]: OBJ.append((y, sapin, (x, y, random.randint(7, 10), PINE_N)))
    elif ALPES[y, x] or vy < 66: OBJ.append((y, sapin, (x, y, random.randint(8, 11), PINE_E)))
    elif VERV[y, x]: OBJ.append((y, arbre, (x, y, 3, TREE_V)))
    else: OBJ.append((y, arbre, (x, y, 3, TREE_E)))
# sapins épars sur les pentes et dans les alpages
for (x, y) in grille(((dil(MZ, 8) & E) | ALPES) & ~FOREST & ~CLEAR, 9, 5):
    if random.random() < 0.45: OBJ.append((y, sapin, (x, y, random.randint(7, 10), PINE_E)))
# arbres isolés en Erigne
for (x, y) in grille(E & ~FOREST & ~MZ & ~CLEAR & ~ALPES, 14, 6):
    if random.random() < 0.5: OBJ.append((y, arbre, (x, y, 2, TREE_E)))
# Morne : forêt morte
for (x, y) in grille(DEADF & ~CLEAR, 7, 7): OBJ.append((y, arbre_mort, (x, y, random.randint(6, 9))))
# vergers (Lumen) et oliveraies (Côte Dorée), en rangées
for gy in range(0, H, 7):
    for gx in range(gy % 14 // 2, W, 7):
        if ORCH[gy, gx] and not CLEAR[gy, gx]:
            OBJ.append((gy, arbre, (gx, gy, 2, OLIVE if SUD[gy, gx] else ORCHARD)))
# Salvène nord : rochers de granit
for (x, y) in grille(NORD & ~FOREST & ~CLEAR, 11, 8):
    if random.random() < 0.4:
        OBJ.append((y, lambda x, y: (rect(x - 2, y - 2, x + 1, y, (150, 144, 156)), put(x - 2, y - 2, (190, 184, 196)), rect(x - 2, y + 1, x + 1, y + 1, (90, 84, 96))), (x, y)))
# Ardance : buissons secs
for (x, y) in grille(A & ~CEND & ~CLEAR & ~SABLES, 12, 9):
    if random.random() < 0.35: OBJ.append((y, arbre, (x, y, 1, ((96, 70, 40), (126, 104, 56), (150, 128, 70), (176, 156, 90)))))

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

# clairières : on retire les arbres après coup, pour ne pas décaler le hasard du reste de la carte
for l in LIEUX:
    if l['type'] == 'clairiere':
        px, py = fv(l['x'], l['y']); OBJ = [o for o in OBJ if not (o[1] is arbre and (o[0] - py - 1) ** 2 * 1.7 + (o[2][0] - px) ** 2 < 14 ** 2)]
for l in LIEUX:
    if l['visible'] and l['type'] not in ('dans-ville', 'volcan', 'zone', 'inconnu'):
        OBJ.append((fv(l['x'], l['y'])[1] + 0.5, lambda l=l: lieu_icone(l), ()))
# Monts Solaires et Mont Ardent
for (sx, sy) in SOL_PICS:
    px, py = fv(sx, sy); OBJ.append((py, montagne, (px, py, random.randint(8, 11), random.randint(16, 22), PAL_SO, False, px)))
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
OBJ.append((VOLC[1], volcan, VOLC))

OBJ.sort(key=lambda o: o[0])
for (_, f, a) in OBJ: f(*a)

# ---------- Morne voilé ----------
fa = (0.22 + 0.42 * vnoise(9, 61) + 0.08 * ((xs + ys) % 2)) * M
img[:] = (img * (1 - fa[..., None]) + np.array([112, 86, 144]) * fa[..., None]).astype(np.uint8)
for _ in range(60):   # veines de corruption
    x, y = random.randrange(W), random.randrange(H)
    if M[y, x]:
        for i in range(random.randint(4, 12)):
            x += random.choice([-1, 0, 1]); y += random.choice([0, 1])
            if 0 <= x < W and 0 <= y < H and M[y, x]: img[y, x] = (170, 90, 220)
# frontières en pointillés
B = np.zeros((H, W), bool)
for dy, dx in [(0, 1), (1, 0)]:
    b = np.roll(np.roll(REG, -dy, 0), -dx, 1)
    B |= (REG != b) & (REG != 'sea') & (b != 'sea')
B = dil(B, 1) & land
img[B & (((xs + ys) // 3) % 3 == 0)] = (74, 40, 30)

lieu_icone([l for l in LIEUX if l['id'] == 'portail'][0])   # le Portail brille à travers la brume
base = Image.fromarray(img)
os.makedirs(OUT, exist_ok=True)
base.resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, 'carte-varennes-v5-sans-noms.png'))

# ---------- noms ----------
S = 2
big = base.resize((W * S, H * S), Image.NEAREST)
dd = ImageDraw.Draw(big); dd.fontmode = "1"
def police(t, gras): return ImageFont.truetype(os.path.join(FONTS, 'p700.woff' if gras else 'p400.woff'), t)
fT = police(56, True); fB = police(26, True); fG = police(20, True); fL = police(18, False); fP = police(16, False)
U = K * S
def label(x, y, t, f, fill=(255, 246, 220), anchor='mm', sw=3):
    dd.text((x * U, y * U), t, font=f, fill=fill, stroke_width=sw, stroke_fill=(36, 22, 18), anchor=anchor)
def bandeau(x, y, t, ink=(70, 36, 24), fond=(238, 220, 172)):
    cx, cy = x * U, y * U
    l, tp, r, b = dd.textbbox((cx, cy), t, font=fB, anchor='mm')
    l -= 14; r += 14; tp -= 7; b += 7; h = b - tp
    for sgn, ex in [(-1, l), (1, r)]:                       # queues repliées
        x0 = ex + sgn * 2; x1 = ex + sgn * 22
        dd.polygon([(x0, tp + 8), (x1, tp + 8), (x1 - sgn * 8, tp + 8 + h // 2), (x1, b + 8), (x0, b + 8)], fill=mix(fond, (0, 0, 0), 0.25), outline=(40, 24, 18))
        dd.polygon([(ex, b), (x0, b + 8), (x0, b)], fill=mix(fond, (0, 0, 0), 0.5))
    dd.rectangle((l, tp, r, b), fill=fond, outline=(40, 24, 18), width=3)
    dd.line((l + 4, tp + 4, r - 4, tp + 4), fill=mix(fond, (255, 255, 255), 0.4), width=2)
    dd.text((cx, cy), t, font=fB, fill=ink, anchor='mm')

bandeau(164, 102, 'ROYAUME D\'ERIGNE')
bandeau(40, 82, 'SALVÈNE')
bandeau(136, 164, "EMPIRE D'ARDANCE")
bandeau(214, 116, 'LUMEN')
bandeau(150, 8, 'MORNE', ink=(60, 30, 80), fond=(214, 196, 230))
REL = (232, 234, 244)
for (x, y, t, f, c) in [(76, 51, 'Cimes-Grises', fG, REL), (146, 98, "L'Échine", fG, REL), (110, 122, 'Monts du Levant', fG, REL),
                         (166, 61, 'Les Alpages', fG, (236, 246, 200)), (76, 123, 'Forêt de Vervaille', fG, (200, 244, 180)),
                         (64, 63, "l'Orbe", fP, (176, 220, 255)), (62, 108, 'la Vervonne', fP, (176, 220, 255)),
                         (38, 41, 'Pays des Brumes', fG, (220, 226, 240)), (40, 141, 'Côte Dorée', fG, (255, 236, 160)),
                         (13, 83, 'Archipel', fP, (220, 226, 240)), (13, 87, 'des Brumes', fP, (220, 226, 240)),
                         (188, 140, 'Monts Solaires', fG, (255, 226, 140)), (172, 159, 'Sables Rouges', fG, (255, 214, 176)),
                         (208, 131, 'Plaines de Craie', fG, (255, 250, 214)), (228, 104, "Côte de l'Aube", fP, (255, 250, 214)),
                         (118, 27, 'Le Voile', fG, (220, 186, 255)), (28, 160, 'Mer des Brumes', fG, (170, 206, 236)),
                         (221, 148, "Mer de l'Aube", fG, (170, 206, 236)), (214, 162, 'Mer Ardente', fG, (170, 206, 236))]:
    label(x, y, t, f, fill=c)
OFF = {  # décalage du nom par rapport à l'icône (en unités v3) et ancrage
    'garde-des-cimes': (5, -3, 'lm'), 'mines-orage': (0, 3, 'mt'), 'col-des-orages': (3, -3, 'lm'),
    'haute-roche': (5, -3, 'lm'), 'lac-miroir': (-5, 2, 'rm'), 'col-couronne': (2, -6, 'mb'),
    'val-caille': (0, 3, 'mt'), 'champirault': (5, -2, 'lm'), 'pont-aube': (0, 2, 'mt'), 'pre-foudres': (0, -6, 'mb'),
    'sylvemont': (-5, 2, 'rt'), 'gue-orbe': (0, 3, 'mt'), 'combe': (0, 3, 'mt'), 'ranch': (4, -2, 'lm'),
    'bosquet': (4, -2, 'lm'), 'chene-premier': (4, -4, 'lm'), 'roc-aux-cerfs': (-4, 2, 'rt'), 'col-levant': (4, -1, 'lm'),
    'port-salvene': (4, 2, 'lt'), 'anse-mouettes': (4, 1, 'lm'), 'atelier-marees': (4, -1, 'lm'), 'salines': (5, -2, 'lm'),
    'bouche-orbe': (4, 3, 'lt'), 'pierres-levees': (4, -1, 'lm'), 'phare-brumes': (-9, 3, 'lt'), 'iles-blanches': (0, 0, 'mm'),
    'ile-contrebandiers': (-5, 3, 'lt'),
    'hautbrasier': (0, 2, 'mt'), 'academie': (5, -1, 'lm'), 'mont-ardent': (0, 2, 'mt'), 'terres-cendrees': (14, -3, 'mm'), 'clairiere-couchant': (-4, 0, 'rm'), 'clairiere-grise': (0, 2, 'mt'),
    'fondebraise': (4, -4, 'lm'), 'rougecol': (5, -2, 'lm'),
    'lumen': (0, 2, 'mt'), 'clairval': (0, 3, 'mt'), 'observatoire': (-2, 3, 'rt'),
    'portail': (8, 0, 'lm'), 'cite-engloutie': (0, 0, 'mm'), 'camp-exiles': (-4, -1, 'rm'),
}

OFF.update({'sylvemont': (-7, 1, 'rt'), 'hautbrasier': (0, 2, 'mt'), 'lumen': (0, 2, 'mt'), 'port-salvene': (5, 2, 'lt'),
            'haute-roche': (6, -4, 'lm'), 'garde-des-cimes': (5, -4, 'lm'), 'chene-premier': (5, -5, 'lm'),
            'fondebraise': (5, -6, 'lm'), 'rougecol': (5, -3, 'lm'), 'academie': (5, -2, 'lm'), 'mont-ardent': (-15, -2, 'rm'),
            'portail': (9, 0, 'lm'), 'bosquet': (4, -3, 'lm'), 'observatoire': (-2, 2, 'rt'), 'phare-brumes': (-9, 2, 'lt')})
for l in LIEUX:
    if not l['visible'] or l['type'] == 'dans-ville': continue
    dx, dy, an = OFF.get(l['id'], (0, 3, 'mt'))
    coul = (255, 214, 90) if l['type'] == 'faille' else ((232, 176, 255) if l['royaume'] == 'Morne' else (255, 246, 220))
    if l['id'] == 'ile-contrebandiers':
        label(l['x'] + dx, l['y'] + dy, 'Île aux', fP, anchor='lt'); label(l['x'] + dx, l['y'] + dy + 4, 'Contrebandiers', fP, anchor='lt'); continue
    if l['id'] == 'cite-engloutie': label(l['x'], l['y'], '?', fT, fill=coul); continue
    label(l['x'] + dx, l['y'] + dy, l['nom'], fG if l['type'] == 'capitale' else fL, fill=coul, anchor=an)

# cartouche, rose des vents, légende, cadre
dd.rectangle((22, 22, 400, 128), fill=(238, 220, 172), outline=(40, 24, 18), width=5)
dd.rectangle((30, 30, 392, 120), outline=(150, 110, 70), width=2)
dd.text((211, 62), 'VARENNES', font=fT, fill=(80, 40, 30), anchor='mm')
dd.text((211, 104), 'le continent', font=fL, fill=(110, 70, 50), anchor='mm')
cx, cy = W * S - 100, 130
for (ang, ln, c) in [(0, 58, (250, 226, 150)), (180, 58, (250, 226, 150)), (90, 58, (214, 184, 110)), (270, 58, (214, 184, 110)),
                     (45, 30, (190, 160, 100)), (135, 30, (190, 160, 100)), (225, 30, (190, 160, 100)), (315, 30, (190, 160, 100))]:
    a = math.radians(ang - 90); p = (cx + ln * math.cos(a), cy + ln * math.sin(a))
    a1 = a + math.pi / 2; q1 = (cx + 9 * math.cos(a1), cy + 9 * math.sin(a1)); q2 = (cx - 9 * math.cos(a1), cy - 9 * math.sin(a1))
    dd.polygon([p, q1, (cx, cy)], fill=c, outline=(40, 24, 18)); dd.polygon([p, q2, (cx, cy)], fill=mix(c, (0, 0, 0), 0.3), outline=(40, 24, 18))
dd.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=(250, 226, 150), outline=(40, 24, 18), width=2)
for (t, dx, dy) in [('N', 0, -76), ('S', 0, 76), ('E', 76, 0), ('O', -76, 0)]:
    dd.text((cx + dx, cy + dy), t, font=fB, fill=(255, 246, 220), stroke_width=3, stroke_fill=(36, 22, 18), anchor='mm')
lx, ly = 22, H * S - 190
dd.rectangle((lx, ly, lx + 290, ly + 168), fill=(238, 220, 172), outline=(40, 24, 18), width=5)
items = [((226, 216, 196), 'Capitale'), ((226, 206, 168), 'Ville, village'), ((160, 160, 170), 'Forteresse'),
         ((255, 214, 90), 'Faille (donjon)'), ((214, 182, 126), 'Route'), ((74, 40, 30), 'Frontière')]
for i, (c, t) in enumerate(items):
    yy = ly + 16 + i * 25; dd.rectangle((lx + 16, yy, lx + 34, yy + 18), fill=c, outline=(40, 24, 18), width=2)
    dd.text((lx + 48, yy + 9), t, font=fL, fill=(60, 36, 26), anchor='lm')
dd.rectangle((0, 0, W * S - 1, H * S - 1), outline=(40, 24, 18), width=10)
dd.rectangle((10, 10, W * S - 11, H * S - 11), outline=(196, 160, 100), width=3)
big.save(os.path.join(OUT, 'carte-varennes-v5.png'))
for l in LIEUX:
    l['x_pct'] = round(l['x'] / W0 * 100, 2); l['y_pct'] = round(l['y'] / H0 * 100, 2)
with open(os.path.join(OUT, 'lieux-v5.json'), 'w', encoding='utf-8') as f:
    json.dump(LIEUX, f, ensure_ascii=False, indent=1)
print('ok', len(LIEUX), 'lieux')

# ---------- pièces du décor pour la bibliothèque (3e argument : dossier de sortie) ----------
if len(sys.argv) > 3:
    PDIR = sys.argv[3]; os.makedirs(PDIR, exist_ok=True)
    CLE = np.array([255, 0, 255], np.uint8)
    def piece(nom, f, args=(), cx=60, cy=70):
        global img
        img = np.zeros((H, W, 3), np.uint8); img[:] = CLE
        f(*args) if args else f(cx, cy)
        a = np.any(img != CLE, axis=2); yy, xx = np.nonzero(a)
        sub = img[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
        alpha = (np.any(sub != CLE, axis=2) * 255).astype(np.uint8)
        Image.fromarray(np.dstack([sub, alpha]), 'RGBA').save(os.path.join(PDIR, nom + '.png'))
        return nom, sub.shape[1], sub.shape[0]
    def ic(t, roy='Erigne', iid=''):
        return lambda x, y: lieu_icone(dict(type=t, royaume=roy, id=iid, x=x / K, y=y / K))
    out = []
    for (nom, f, args, usage) in [
        ('carte_capitale_erigne', ic('capitale', 'Erigne'), (), 'Capitale d\'Erigne (Sylvemont) : château, toits verts'),
        ('carte_capitale_salvene', ic('capitale', 'Salvène'), (), 'Capitale de Salvène (Port-Salvène) : château blanc, toits bleus'),
        ('carte_capitale_ardance', ic('capitale', 'Ardance'), (), 'Capitale d\'Ardance (Hautbrasier) : pierre ocre, toits rouges'),
        ('carte_capitale_lumen', ic('capitale', 'Lumen'), (), 'Cité de Lumen : pierre blanche, toits dorés'),
        ('carte_citadelle', ic('citadelle'), (), 'Citadelle dans la montagne (Haute-Roche)'),
        ('carte_forteresse', ic('forteresse'), (), 'Forteresse (Garde des Cimes, Rougecol)'),
        ('carte_ville_ardance', ic('ville', 'Ardance', 'fondebraise'), (), 'Ville de forge (Fondebraise) avec cheminée'),
        ('carte_ville_cote', ic('ville', 'Salvène'), (), 'Ville côtière (Bouche-d\'Orbe)'),
        ('carte_village', ic('village'), (), 'Village d\'Erigne : colombages, toits rouges'),
        ('carte_village_lumen', ic('village', 'Lumen'), (), 'Village de Lumen : toits dorés'),
        ('carte_village_salvene', ic('village', 'Salvène'), (), 'Village blanc de Salvène'),
        ('carte_ranch', ic('ranch'), (), 'Ranch de la mère d\'Elodie : maison, enclos, bêtes'),
        ('carte_faille', ic('faille'), (), 'Faille / donjon (le Bosquet)'),
        ('carte_tour_lumen', ic('tour'), (), 'Tour blanche (Observatoire de l\'Aube)'),
        ('carte_phare', ic('phare'), (), 'Phare (Phare des Brumes)'),
        ('carte_academie', ic('academie'), (), 'Académie des Cadets d\'Ardance'),
        ('carte_atelier', ic('atelier'), (), 'Atelier des Marées'),
        ('carte_pont', ic('pont'), (), 'Pont de pierre (Pont-de-l\'Aube)'),
        ('carte_lac', ic('lac'), (), 'Lac (Lac Miroir)'),
        ('carte_chene_premier', ic('arbre'), (), 'Chêne-Premier, arbre sacré'),
        ('carte_menhirs', ic('menhirs'), (), 'Pierres-Levées (menhirs)'),
        ('carte_salines', ic('salines'), (), 'Marais salants (les Salines)'),
        ('carte_mine', ic('mine'), (), 'Entrée de mine (Mines d\'Orage)'),
        ('carte_memorial', ic('memorial'), (), 'Mémorial de pierres levées (Col du Levant)'),
        ('carte_col', ic('col'), (), 'Col (drapeau sur un passage)'),
        ('carte_camp', ic('camp', 'Morne'), (), 'Camp de tentes (Camp des Exilés)'),
        ('carte_repaire', ic('repaire'), (), 'Repaire de contrebandiers'),
        ('carte_portail', ic('portail'), (), 'Portail des Abysses'),
        ('carte_volcan', volcan, (100, 120), 'Mont Ardent : volcan, lave et fumée'),
        ('carte_montagne_cimes', montagne, (60, 70, 13, 24, PAL_M, True, 1), 'Montagne enneigée (Cimes-Grises)'),
        ('carte_montagne_echine', montagne, (60, 70, 14, 28, PAL_E, True, 2), 'Montagne de granit (l\'Échine)'),
        ('carte_montagne_levant', montagne, (60, 70, 11, 17, PAL_L, False, 3), 'Colline rocheuse (Monts du Levant)'),
        ('carte_montagne_solaire', montagne, (60, 70, 10, 20, PAL_SO, False, 4), 'Pic doré (Monts Solaires)'),
        ('carte_montagne_ardance', montagne, (60, 70, 10, 12, PAL_AR, False, 5), 'Colline ocre d\'Ardance'),
        ('carte_montagne_morne', montagne, (60, 70, 11, 16, PAL_MO, False, 6), 'Montagne de Morne'),
        ('carte_arbre_erigne', arbre, (60, 70, 3, TREE_E), 'Arbre rond (forêts d\'Erigne)'),
        ('carte_arbre_vervaille', arbre, (60, 70, 3, TREE_V), 'Arbre sombre (Vervaille)'),
        ('carte_sapin', sapin, (60, 70, 10, PINE_E), 'Sapin de montagne'),
        ('carte_sapin_brumes', sapin, (60, 70, 9, PINE_N), 'Sapin du Pays des Brumes'),
        ('carte_olivier', arbre, (60, 70, 2, OLIVE), 'Olivier (Côte Dorée)'),
        ('carte_verger', arbre, (60, 70, 2, ORCHARD), 'Arbre fruitier (Lumen)'),
        ('carte_arbre_mort', arbre_mort, (60, 70, 8), 'Arbre mort (Morne)')]:
        n, w_, h_ = piece(nom, f, args)
        out.append(dict(nom=nom, famille='décor de carte', source='carte', forme='objet', fichier='nos-sprites/carte/' + nom + '.png', largeur=w_, hauteur=h_, usage=usage))
    with open(os.path.join(PDIR, 'pieces.json'), 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=1)
    print('pièces', len(out))
