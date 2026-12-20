# Village de Champirault (Erigne, Les Alpages, pied de l'Échine) : vue de dessus en 3/4,
# hiver, fin de journée. Bâtiments construits par des fonctions réutilisables (maison, taverne,
# atelier de mage, école, entrée de mine) qui renvoient chacune un sprite RGBA.
# Usage : python3 champirault_hiver.py DOSSIER_SORTIE [POLICES]
import numpy as np, random, math, sys, os, unicodedata
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
FONTS = sys.argv[2] if len(sys.argv) > 2 else '/tmp/carte'
W, H = 288, 360
S = 3                       # agrandissement final
random.seed(7)
os.makedirs(OUT, exist_ok=True)

def mix(c1, c2, t): return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1[:3], c2[:3]))
def vnoise(cell, seed, w=W, h=H):
    r = np.random.default_rng(seed)
    gw, gh = int(w // cell) + 2, int(h // cell) + 2
    g = r.random((gh, gw)); ys, xs = np.mgrid[0:h, 0:w]
    fx, fy = xs / cell, ys / cell; x0, y0 = fx.astype(int), fy.astype(int); tx, ty = fx - x0, fy - y0
    tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty)
    a = g[y0, x0]; b = g[y0, x0 + 1]; c = g[y0 + 1, x0]; d = g[y0 + 1, x0 + 1]
    return a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c * (1 - tx) * ty + d * tx * ty
def dist_poly(PX, PY, poly):
    best = np.full(PX.shape, 1e9)
    for (a, b) in zip(poly, poly[1:]):
        ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay
        t = np.clip(((PX - ax) * dx + (PY - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        best = np.minimum(best, np.hypot(PX - ax - t * dx, PY - ay - t * dy))
    return best

# ---------------- palette (hiver, crépuscule) ----------------
INK = (36, 30, 50)
SN1, SN2, SN3, SN4 = (228, 234, 250), (200, 208, 236), (172, 180, 220), (142, 146, 196)
SHADOW = (150, 152, 196)
PATH1, PATH2, PATH3 = (196, 188, 204), (172, 162, 182), (140, 128, 150)
LIT, LIT2, LIT3 = (255, 214, 112), (255, 242, 190), (214, 140, 60)
DARKWIN = (56, 58, 92)
WOOD, WOOD2, WOOD3 = (120, 80, 56), (92, 60, 44), (66, 44, 36)
STONE, STONE2, STONE3 = (156, 150, 162), (124, 118, 136), (96, 90, 110)
TOITS = {'tuile': ((166, 76, 58), (118, 52, 46)), 'chaume': ((176, 136, 78), (126, 92, 56)),
         'ardoise': ((88, 96, 132), (62, 66, 100)), 'bardeau': ((128, 90, 70), (92, 64, 54))}
MURS = {'torchis': ((226, 210, 182), (196, 178, 154)), 'pierre': ((170, 164, 172), (138, 132, 148)),
        'bois': ((150, 104, 72), (118, 80, 58))}

SMOKE, GROUND_GLOW, HALO = [], [], []        # coordonnées monde, remplies par les sprites

# ---------------- outils de sprite ----------------
class Spr:
    """Petit canevas RGBA ; origine (ox, oy) = pied du bâtiment, au centre de la façade."""
    def __init__(s, w, h, ox, oy):
        s.a = np.zeros((h, w, 4), np.uint8); s.w, s.h, s.ox, s.oy = w, h, ox, oy
        s.smoke, s.glow, s.halo = [], [], []
    def put(s, x, y, c):
        X, Y = x + s.ox, y + s.oy
        if 0 <= X < s.w and 0 <= Y < s.h: s.a[Y, X] = (*c[:3], 255)
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): s.put(x, y, c)
    def poly(s, pts, c):
        im = Image.new('L', (s.w, s.h), 0)
        ImageDraw.Draw(im).polygon([(x + s.ox, y + s.oy) for x, y in pts], fill=255)
        m = np.array(im) > 0; s.a[m] = (*c[:3], 255)
    def get(s, x, y):
        X, Y = x + s.ox, y + s.oy
        return s.a[Y, X] if (0 <= X < s.w and 0 <= Y < s.h) else None
    def contour(s):
        al = s.a[..., 3] > 0
        n = np.zeros_like(al)
        n[1:] |= al[:-1]; n[:-1] |= al[1:]; n[:, 1:] |= al[:, :-1]; n[:, :-1] |= al[:, 1:]
        s.a[n & ~al] = (*INK, 255)
        return s
    def img(s): return Image.fromarray(s.a, 'RGBA')

def fenetre(sp, x, y, allumee=True, w=2, h=3):
    sp.rect(x - 1, y - 1, x + w, y + h, WOOD3)
    if allumee:
        sp.rect(x, y, x + w - 1, y + h - 1, LIT)
        sp.put(x, y, LIT2)
        if h >= 3: sp.rect(x, y + h // 2, x + w - 1, y + h // 2, LIT3)   # croisillon
        sp.halo.append((x + w / 2, y + h / 2)); sp.glow.append((x + w / 2, 0))
    else:
        sp.rect(x, y, x + w - 1, y + h - 1, DARKWIN); sp.put(x, y, (84, 88, 126))
    sp.rect(x - 1, y + h, x + w, y + h, SN2)          # neige sur l'appui

def porte(sp, x, w=3, h=5, c=WOOD2, allumee=False):
    sp.rect(x - 1, -h - 1, x + w, -1, WOOD3)
    sp.rect(x, -h, x + w - 1, -1, LIT if allumee else c)
    if not allumee:
        for yy in range(-h, 0, 2): sp.put(x + w - 1, yy, WOOD3)
        sp.put(x, -h // 2 - 1, (210, 180, 90))
    else:
        sp.glow.append((x + w / 2, 1)); sp.halo.append((x + w / 2, -h / 2))

def mur_facade(sp, x0, x1, yt, mur, colombage=True, etages=1, socle=True):
    c, cs = MURS[mur]
    sp.rect(x0, yt, x1, -1, c)
    for x in range(x0, x1 + 1):                      # léger dégradé : plus sombre à droite
        if x > (x0 + x1) // 2 + (x1 - x0) // 4: sp.rect(x, yt, x, -1, mix(c, cs, 0.5))
    if mur == 'pierre':
        for y in range(yt, 0):
            for x in range(x0, x1 + 1):
                if (x * 3 + (y // 2) * 5) % 7 == 0 or y % 3 == 0 and (x + y) % 4 == 0: sp.put(x, y, cs)
    if mur == 'bois':
        for y in range(yt, 0, 2): sp.rect(x0, y, x1, y, cs)
    if colombage and mur == 'torchis':
        for x in range(x0, x1 + 1, 6): sp.rect(x, yt, x, -1, WOOD2)
        sp.rect(x1, yt, x1, -1, WOOD2)
        sp.rect(x0, yt, x1, yt, WOOD2)
        if etages > 1:
            ym = yt + (-yt) // 2
            sp.rect(x0, ym, x1, ym, WOOD2)
            for x in range(x0, x1 - 5, 6):        # croix de Saint-André à l'étage
                for i in range(1, 5):
                    if yt + i < ym: sp.put(x + i, yt + i, WOOD2); sp.put(x + 6 - i, yt + i, WOOD2)
    if socle: sp.rect(x0, -2, x1, -1, STONE2); sp.rect(x0, -1, x1, -1, STONE3)

def cheminee(sp, x, y, h=5):
    sp.rect(x, y - h, x + 2, y, STONE2); sp.rect(x + 2, y - h, x + 2, y, STONE3)
    sp.rect(x - 1, y - h - 1, x + 3, y - h - 1, STONE3); sp.rect(x, y - h - 2, x + 2, y - h - 2, SN1)
    sp.smoke.append((x + 1, y - h - 3))

def toit_long(sp, x0, x1, yt, d, toit, glacons=True):
    """Faîtage horizontal : on voit le versant avant (plus long) et un peu du versant arrière."""
    c, cs = TOITS[toit]
    rf = max(3, round(d * 0.62)); rb = d - rf
    yr = yt - rf
    for y in range(yr - rb, yt + 1):
        for x in range(x0 - 2, x1 + 3):
            if y < yr: col = SN1
            elif y == yr: col = (248, 250, 255)
            elif y >= yt: col = c if (x + y) % 3 else cs          # bord du toit (tuiles visibles)
            elif y >= yr + max(2, rf // 2):
                h_ = (x * 13 + y * 7) % 9
                col = SN2 if h_ == 0 else (c if (x + 2 * y) % 5 else cs)
            else: col = SN2 if (x * 13 + y * 7) % 11 else SN3
            sp.put(x, y, col)
    for y in range(yr - rb, yt + 1):                    # pignons latéraux (épaisseur du toit)
        sp.put(x0 - 2, y, cs if y > yr else SN3); sp.put(x1 + 2, y, cs if y > yr else SN3)
    if glacons:
        for x in range(x0 - 1, x1 + 2):
            if (x * 5 + 3) % 7 == 0: sp.put(x, yt + 1, (200, 226, 246));
            if (x * 5 + 3) % 14 == 0: sp.put(x, yt + 2, (176, 206, 236))
    return yr

def toit_pignon(sp, x0, x1, yt, d, toit):
    """Faîtage vers le fond : pignon triangulaire en façade, deux versants enneigés."""
    c, cs = TOITS[toit]
    cx = (x0 + x1) / 2; gh = max(3, round((x1 - x0) * 0.45))
    L = (x0 - 2, yt + 1); A = (cx, yt - gh - 1); R = (x1 + 2, yt + 1)
    sp.poly([L, A, (A[0], A[1] - d), (L[0], L[1] - d)], SN1)
    sp.poly([A, R, (R[0], R[1] - d), (A[0], A[1] - d)], cs)
    for (x_, y_) in [(int(A[0]) + i, int(A[1]) - d + j) for i in range(1, int(R[0] - A[0])) for j in range(0, d + gh)]:
        g = sp.get(x_, y_)
        if g is not None and tuple(g[:3]) == cs:
            if (x_ * 7 + y_ * 3) % 5 == 0 or y_ < A[1] - d + 3: sp.put(x_, y_, SN3)
            elif (x_ + y_) % 4 == 0: sp.put(x_, y_, c)
    # rive du toit (planche) en couleur du toit, neige au-dessus
    for i in range(int(R[0] - L[0]) + 1):
        x = L[0] + i
        t = (x - L[0]) / (cx - L[0]) if x <= cx else (R[0] - x) / (R[0] - cx)
        y = round(L[1] - t * (gh + 2))
        sp.put(int(x), y, c if x <= cx else cs); sp.put(int(x), y + 1, cs)
        sp.put(int(x), y - 1, SN1 if x <= cx else SN2)
    return gh

def pignon_mur(sp, x0, x1, yt, gh, mur):
    c, cs = MURS[mur]; cx = (x0 + x1) / 2
    for i in range(gh + 1):
        half = (x1 - x0) / 2 * (1 - i / (gh + 1))
        for x in range(round(cx - half), round(cx + half) + 1): sp.put(x, yt - i, c if x <= cx + 2 else cs)

# ---------------- bâtiments réutilisables ----------------
def maison(w=20, h=9, d=9, toit='tuile', mur='torchis', forme='long', fen=(True, False), chem=True, seed=0):
    rr = random.Random(seed)
    sp = Spr(w + 16, h + d + 30, (w + 16) // 2, h + d + 24)
    x0, x1 = -w // 2, w // 2; yt = -h
    if forme == 'long':
        mur_facade(sp, x0, x1, yt, mur)
        yr = toit_long(sp, x0, x1, yt - 1, d, toit)
        if chem: cheminee(sp, x0 + 3 + rr.randint(0, max(1, w // 3)), yr - 1)
    else:
        mur_facade(sp, x0, x1, yt, mur)
        gh = toit_pignon(sp, x0, x1, yt - 1, d, toit)
        pignon_mur(sp, x0, x1, yt - 1, gh - 1, mur)
        fenetre(sp, -1, yt - gh // 2 - 1, allumee=fen[1] if len(fen) > 1 else False, w=2, h=2)
        if chem: cheminee(sp, x1 - 4, yt - gh - d + 3)
    px = rr.choice([x0 + 3, x1 - 6, -1])
    porte(sp, px)
    xs = [x for x in range(x0 + 3, x1 - 3, 6) if abs(x - px) > 3]
    for i, x in enumerate(xs[:3]): fenetre(sp, x, yt + 2, allumee=fen[i % len(fen)])
    return sp.contour()

def taverne():
    w, h, d = 46, 17, 13
    sp = Spr(w + 30, h + d + 34, (w + 30) // 2, h + d + 26)
    x0, x1 = -w // 2, w // 2; yt = -h
    mur_facade(sp, x0, x1, yt, 'torchis', etages=2)
    sp.rect(x0, -8, x1, -1, MURS['pierre'][0]); sp.rect(x0, -1, x1, -1, STONE3)    # rez-de-chaussée en pierre
    for x in range(x0, x1 + 1, 3): sp.put(x, -5, MURS['pierre'][1])
    sp.rect(x0, -9, x1, -9, WOOD2)
    yr = toit_long(sp, x0, x1, yt - 1, d, 'chaume')
    # lucarne au milieu du toit
    for i in range(6):
        sp.rect(-4 + i // 2, yt - 6 - i, 4 - i // 2, yt - 6 - i, SN1 if i else SN2)
    sp.rect(-2, yt - 5, 1, yt - 3, LIT); sp.rect(-3, yt - 6, 2, yt - 6, WOOD3); sp.halo.append((0, yt - 4))
    sp.rect(-3, yt - 2, 2, yt - 2, WOOD3)
    cheminee(sp, x0 + 5, yr - 1, 6); cheminee(sp, x1 - 7, yr - 1, 5)
    for x in (x0 + 3, x0 + 10, x1 - 12, x1 - 5): fenetre(sp, x, yt + 2, True)          # étage
    for x in (x0 + 3, x0 + 9, x1 - 11, x1 - 5): fenetre(sp, x, -7, True, w=3, h=3)     # salle
    porte(sp, -2, w=4, h=6, allumee=True)
    sp.rect(-3, -8, 2, -8, WOOD3)
    # enseigne : potence + panneau avec une chope
    sp.rect(x1 + 1, -12, x1 + 5, -12, WOOD3); sp.rect(x1 + 5, -11, x1 + 5, -11, WOOD3)
    sp.rect(x1 + 2, -10, x1 + 7, -6, WOOD); sp.rect(x1 + 2, -10, x1 + 7, -10, SN1)
    sp.rect(x1 + 4, -9, x1 + 5, -7, (226, 170, 70)); sp.put(x1 + 6, -8, (226, 170, 70))
    # tonneaux et banc
    for bx in (x0 - 5, x0 - 2):
        sp.rect(bx, -4, bx + 2, -1, WOOD); sp.rect(bx, -3, bx + 2, -3, WOOD3); sp.rect(bx, -5, bx + 2, -5, SN1)
    sp.rect(x0 + 13, -3, x0 + 19, -3, WOOD); sp.put(x0 + 13, -2, WOOD3); sp.put(x0 + 19, -2, WOOD3); sp.rect(x0 + 13, -4, x0 + 19, -4, SN1)
    return sp.contour()

def atelier_mage():
    """Atelier d'Abel : maison à pignon + tour ronde à toit d'ardoise, fenêtre runique bleue."""
    sp = Spr(56, 70, 22, 60)
    w, h, d = 22, 10, 10
    x0, x1 = -w // 2, w // 2; yt = -h
    mur_facade(sp, x0, x1, yt, 'pierre', colombage=False)
    gh = toit_pignon(sp, x0, x1, yt - 1, d, 'ardoise')
    pignon_mur(sp, x0, x1, yt - 1, gh - 1, 'pierre')
    fenetre(sp, -1, yt - gh // 2 - 1, True, 2, 2)
    porte(sp, -6, w=3, h=6, c=(70, 76, 120))
    fenetre(sp, 3, yt + 3, True, 3, 3)
    cheminee(sp, x0 + 2, yt - gh - d + 4, 4)
    # tour ronde à droite
    tx, r, th = x1 + 6, 5, 22
    for x in range(tx - r, tx + r + 1):
        t = (x - (tx - r)) / (2 * r)
        col = mix(MURS['pierre'][0], MURS['pierre'][1], min(1, t * 1.4))
        for y in range(-th, 0):
            sp.put(x, y, col if (y + (x % 2)) % 4 else mix(col, STONE3, 0.5))
        sp.put(x, -1, STONE3)
    # toit conique
    ch = 12
    for i in range(ch):
        half = round((r + 2) * (i + 1) / ch)
        for dx in range(-half, half + 1):
            col = SN1 if dx < -half // 3 and i % 3 != 2 else (TOITS['ardoise'][0] if dx < 1 else TOITS['ardoise'][1])
            if dx < -half // 2: col = SN1
            sp.put(tx + dx, -th - ch + i, col)
    sp.rect(tx, -th - ch - 3, tx, -th - ch - 1, (90, 90, 110)); sp.put(tx, -th - ch - 4, (150, 200, 255))
    # fenêtre runique (lueur bleue)
    sp.rect(tx - 2, -th + 4, tx + 1, -th + 9, WOOD3)
    sp.rect(tx - 1, -th + 5, tx, -th + 8, (120, 200, 255)); sp.put(tx - 1, -th + 5, (220, 246, 255)); sp.put(tx, -th + 7, (80, 150, 240))
    sp.halo.append((tx - 0.5, -th + 6.5, 'bleu'))
    fenetre(sp, tx - 1, -9, True, 2, 3)
    # bannière de l'Ordre
    sp.rect(x0 + 2, yt + 2, x0 + 4, yt + 7, (64, 86, 170)); sp.put(x0 + 3, yt + 4, (230, 200, 110)); sp.put(x0 + 3, yt + 8, (64, 86, 170))
    # établi et pioche dehors
    sp.rect(tx - 3, -3, tx + 4, -3, WOOD); sp.put(tx - 3, -2, WOOD3); sp.put(tx + 4, -2, WOOD3)
    sp.put(tx + 1, -4, (120, 200, 255))
    return sp.contour()

def ecole():
    w, h, d = 34, 10, 10
    sp = Spr(w + 20, h + d + 40, (w + 20) // 2, h + d + 34)
    x0, x1 = -w // 2, w // 2; yt = -h
    mur_facade(sp, x0, x1, yt, 'bois', colombage=False)
    yr = toit_long(sp, x0, x1, yt - 1, d, 'bardeau')
    for x in (x0 + 3, x0 + 9, x1 - 10, x1 - 4): fenetre(sp, x, yt + 2, x in (x0 + 3, x1 - 4), w=3, h=3)
    porte(sp, -1, w=3, h=6)
    sp.rect(-3, -8, 3, -8, WOOD3)
    # clocheton
    bx = 0; by = yr + 2
    sp.rect(bx - 3, by - 7, bx + 3, by, (210, 196, 170)); sp.rect(bx + 1, by - 7, bx + 3, by, (180, 166, 146))
    sp.rect(bx - 1, by - 5, bx + 1, by - 2, (40, 34, 50)); sp.rect(bx - 1, by - 4, bx, by - 3, (226, 186, 80))
    for i in range(5):
        sp.rect(bx - 4 + i, by - 8 - i, bx + 4 - i, by - 8 - i, SN1 if i < 2 else TOITS['bardeau'][0])
    sp.put(bx, by - 13, INK)
    sp.rect(bx - 4, by - 8, bx + 4, by - 8, SN1)
    cheminee(sp, x1 - 6, yr - 1, 4)
    return sp.contour()

def baraque_mine():
    sp = Spr(30, 34, 15, 28)
    mur_facade(sp, -6, 6, -7, 'bois', colombage=False)
    toit_long(sp, -6, 6, -8, 6, 'bardeau', glacons=False)
    porte(sp, -4); fenetre(sp, 2, -5, True, 2, 2)
    return sp.contour()

def entree_mine():
    sp = Spr(24, 22, 12, 18)
    for y in range(-11, 0):                                    # bouche sombre en arche
        half = 5 if y > -9 else (4 if y > -11 else 3)
        sp.rect(-half, y, half, y, (22, 18, 32))
    sp.rect(-6, -10, -6, 0, WOOD); sp.rect(-5, -10, -5, 0, WOOD3)
    sp.rect(5, -10, 5, 0, WOOD); sp.rect(6, -10, 6, 0, WOOD3)
    sp.rect(-7, -11, 7, -11, WOOD); sp.rect(-7, -12, 7, -12, SN1); sp.rect(-7, -10, 7, -10, WOOD2)
    sp.rect(-1, -4, 0, -1, (60, 56, 70)); sp.put(-1, -3, (70, 66, 80))
    sp.rect(-9, -8, -8, -6, LIT); sp.put(-8, -9, WOOD3); sp.halo.append((-8.5, -7)); sp.glow.append((-8, 1))
    return sp.contour()

def sapin(h=12, seed=0):
    rr = random.Random(seed)
    sp = Spr(h + 6, h + 6, (h + 6) // 2, h + 4)
    sp.rect(0, -2, 0, 0, WOOD3)
    G1, G2, G3 = (40, 86, 78), (28, 62, 62), (20, 42, 50)
    for i in range(h):
        y = -3 - i; half = (h - i) // 2 + (1 if i % 3 == 0 else 0)
        for dx in range(-half, half + 1):
            col = G2 if dx > 0 else G1
            if i % 3 == 0 and dx < half - 1: col = SN1 if dx < 0 else SN2     # neige sur chaque étage
            if dx == half: col = G3
            sp.put(dx, y, col)
    sp.put(0, -h - 3, SN1)
    return sp.contour()

def arbre_nu(h=11, seed=0):
    rr = random.Random(seed)
    sp = Spr(h + 8, h + 6, (h + 8) // 2, h + 4)
    B = (88, 66, 70)
    for i in range(h): sp.put(0, -i, B)
    for k in range(5):
        y = -h + 2 + k * 2; dirx = -1 if k % 2 else 1; L = 2 + rr.randint(1, 3)
        for j in range(1, L + 1):
            sp.put(dirx * j, y - j // 2, B)
            if j == L: sp.put(dirx * j, y - j // 2 - 1, SN1)
    sp.put(0, -h, SN1)
    return sp.contour()

def buisson(seed=0):
    sp = Spr(10, 8, 5, 6)
    sp.rect(-3, -3, 3, 0, (36, 70, 64)); sp.rect(-2, -4, 2, -4, (36, 70, 64))
    sp.rect(-3, -4, 1, -3, SN1); sp.rect(-2, -5, 1, -5, SN1)
    return sp.contour()

def mat_fete():
    sp = Spr(20, 34, 10, 30)
    sp.rect(0, -24, 0, 0, WOOD); sp.rect(1, -24, 1, 0, WOOD3)
    for dx in range(-3, 4): sp.put(dx, -25 - (3 - abs(dx)) // 2, (40, 92, 70))       # couronne de sapin
    sp.rect(-2, -27, 2, -26, (40, 92, 70)); sp.put(-1, -27, SN1); sp.put(0, -28, (220, 60, 60))
    for i, y in enumerate(range(-22, -2, 4)): sp.put(-1 + (i % 2) * 3, y, (200, 60, 60) if i % 2 else (230, 190, 80))
    return sp.contour()

def puits():
    sp = Spr(14, 16, 7, 12)
    sp.rect(-4, -4, 4, 0, STONE); sp.rect(1, -4, 4, 0, STONE2); sp.rect(-4, -5, 4, -5, SN1)
    sp.rect(-3, -4, 3, -4, (40, 44, 70))
    sp.rect(-4, -10, -4, -5, WOOD); sp.rect(4, -10, 4, -5, WOOD3); sp.rect(-5, -11, 5, -11, WOOD2); sp.rect(-5, -12, 5, -12, SN1)
    return sp.contour()

def tas_bois():
    sp = Spr(12, 8, 6, 6)
    for y in (-1, -3):
        for x in range(-4, 4, 2): sp.put(x, y, WOOD); sp.put(x + 1, y, (186, 140, 96))
    sp.rect(-4, -4, 3, -4, SN1)
    return sp.contour()

def chariot():
    sp = Spr(12, 8, 6, 6)
    sp.rect(-3, -4, 3, -2, (100, 96, 110)); sp.rect(-3, -5, 3, -5, (70, 64, 60)); sp.rect(-2, -4, 2, -4, (60, 56, 70))
    sp.put(-2, -1, INK); sp.put(2, -1, INK)
    return sp.contour()

def lanterne_poteau():
    sp = Spr(6, 12, 3, 10)
    sp.rect(0, -7, 0, 0, WOOD3); sp.rect(-1, -9, 1, -8, LIT); sp.put(0, -10, WOOD3)
    sp.halo.append((0, -8.5)); sp.glow.append((0, 0))
    return sp.contour()

def bonhomme_neige():
    sp = Spr(8, 10, 4, 8)
    sp.rect(-2, -3, 2, 0, SN1); sp.rect(-1, -6, 1, -4, SN1); sp.put(1, -5, (230, 130, 50)); sp.put(-1, -5, INK)
    sp.rect(-1, -7, 1, -7, (60, 50, 60))
    return sp.contour()

def villageois(c=(150, 60, 50), seed=0):
    sp = Spr(5, 7, 2, 6)
    sp.rect(-1, -3, 0, 0, c); sp.put(-1, -4, (236, 196, 160)); sp.put(0, -4, (90, 60, 50)); sp.put(-1, -5, (90, 60, 50))
    return sp

# ---------------- sol : neige, relief, chemins ----------------
ys, xs = np.mgrid[0:H, 0:W]
X, Y = xs.astype(float), ys.astype(float)
n1, n2, n3 = vnoise(24, 1), vnoise(9, 2), vnoise(3, 3)
img = np.zeros((H, W, 3), np.float32)
lum = n1 * 0.6 + n2 * 0.3 + n3 * 0.1
snow = np.array(SN2, np.float32)
img[:] = snow
img[lum > 0.66] = SN1
img[(lum < 0.3) & (n3 > 0.35)] = SN3
# grain de neige
sp_ = (np.random.default_rng(4).random((H, W)) < 0.025)
img[sp_] = SN1

# falaise de l'Échine (haut de l'image)
col_n = vnoise(14, 21, W, 1)[0]
top_edge = 18 + (vnoise(20, 22, W, 1)[0] - 0.5) * 16
bot_edge = 62 + (col_n - 0.5) * 22 + 10 * np.exp(-((np.arange(W) - 60) / 40) ** 2) - 6 * np.exp(-((np.arange(W) - 210) / 30) ** 2)
CL = (Y > top_edge[None, :]) & (Y < bot_edge[None, :])
face = (Y - top_edge[None, :]) / (bot_edge - top_edge)[None, :]
ROCK = [(126, 122, 152), (104, 100, 132), (82, 78, 110), (62, 58, 88)]
rid = (X + vnoise(8, 26) * 14 + np.sin(Y * 0.25) * 1.5) % 11 / 11
k = np.where(rid < 0.35, 0, np.where(rid < 0.75, 1, 2)) + (face > 0.72) + ((vnoise(3, 23) > 0.75) & (rid > 0.6))
k = np.clip(k, 0, 3)
for i in range(4): img[CL & (k == i)] = ROCK[i]
ledge = CL & ((((Y - top_edge[None, :]) * 1.0 + vnoise(6, 24) * 6) % 11) < 1.2) & (vnoise(4, 25) > 0.5) & (rid < 0.6)
img[ledge] = SN2
img[ledge & (X < W * 0.6)] = SN1
edgeTop = CL & ~np.roll(CL, 1, 0); img[edgeTop] = SN1; img[np.roll(edgeTop, 1, 0) & (n3 > 0.3)] = SN1; img[np.roll(edgeTop, 2, 0) & (n3 > 0.65)] = SN2
edgeBot = CL & ~np.roll(CL, -1, 0)
img[edgeBot] = INK
img[np.roll(edgeBot, 1, 0)] = SN4                          # ombre au pied de la falaise
img[np.roll(edgeBot, 2, 0) & (n3 > 0.4)] = SN3
plateau = Y <= top_edge[None, :]
img[plateau] = np.where((n2[plateau] > 0.55)[:, None], SN1, SN2)

# ruisseau gelé
STREAM = [(4, 70), (12, 104), (22, 140), (24, 176), (18, 214), (30, 252), (52, 292), (70, 326), (82, 362)]
ds = dist_poly(X, Y, STREAM)
wid = 3.2 + n2 * 1.6
WATER = (ds < wid) & ~CL & ~plateau
BANK = (ds < wid + 1.3) & ~CL & ~plateau & ~WATER
img[BANK] = SN4
img[WATER] = (150, 186, 214)
img[WATER & (n3 > 0.62)] = (196, 222, 240)
img[WATER & (((X + Y * 0.6) % 9) < 1)] = (226, 240, 250)
img[WATER & (ds > wid - 1)] = (112, 146, 184)

# chemins de neige tassée
P_MINE = [(208, 56), (204, 84), (192, 104), (178, 128), (162, 150), (150, 170)]
P_SUD = [(146, 196), (142, 228), (132, 262), (114, 300), (96, 334), (86, 362)]
P_OUEST = [(118, 196), (92, 204), (66, 214)]
P_EST = [(172, 192), (204, 198), (226, 206)]
P_NORD_O = [(122, 178), (100, 160), (78, 138), (62, 126)]
P_NORD_E = [(156, 168), (176, 150), (176, 136)]
P_HAMEAU = [(128, 270), (176, 276), (214, 290), (244, 300)]
P_O2 = [(104, 300), (84, 292), (70, 288)]
dp = np.full((H, W), 99.0)
for p, w_ in [(P_MINE, 3.2), (P_SUD, 4.0), (P_OUEST, 2.8), (P_EST, 2.8), (P_NORD_O, 2.4), (P_NORD_E, 2.4), (P_HAMEAU, 2.6), (P_O2, 2.4)]:
    dp = np.minimum(dp, dist_poly(X, Y, p) / w_)
PLACE = ((X - 140) / 40) ** 2 + ((Y - 188) / 22) ** 2 < 1 + (n3 - 0.5) * 0.12
PATH = ((dp < 1) | PLACE) & ~CL & ~plateau
PATHE = ((dp < 1.35) | (((X - 140) / 42) ** 2 + ((Y - 188) / 23.5) ** 2 < 1)) & ~CL & ~plateau & ~PATH
img[PATHE & ~WATER] = SN3
img[PATH] = PATH1
img[PATH & (n3 > 0.66)] = PATH2
img[PATH & (n2 < 0.3)] = PATH2
rng = np.random.default_rng(9)
foot = PATH & (rng.random((H, W)) < 0.05)
img[foot] = PATH3
img[PATH & (n3 > 0.82)] = SN2                               # plaques de neige fraîche
# pont : chemin au-dessus du ruisseau
BR = PATH & (ds < wid + 1.6)
img[BR] = (140, 98, 70)
img[BR & (Y % 2 == 0)] = (116, 80, 60)
BRE = (dp < 1.5) & (dp >= 1) & (ds < wid + 2.2) & ~CL
img[BRE] = WOOD3
# rails de la mine
dr = dist_poly(X, Y, [(208, 50), (206, 82), (200, 94)])
RAIL = (Y < 95) & ~CL
img[(dr < 2.4) & (Y % 3 == 0) & RAIL] = WOOD2
img[(np.abs(dr - 1.8) < 0.5) & RAIL] = (64, 60, 76)
# déblais de la mine
DEB = ((X - 232) / 14) ** 2 + ((Y - 86) / 7) ** 2 < 1 + (n3 - 0.5) * 0.6
img[DEB & ~CL] = (110, 104, 124)
img[DEB & ~CL & (n3 > 0.55)] = (140, 134, 152)
img[DEB & ~CL & (n2 > 0.6)] = SN2

# champs enneigés avec clôtures (bas droite) et enclos
FIELDS = [(196, 312, 286, 359), (232, 236, 286, 280)]
for (a, b, c, d) in FIELDS:
    m = (X >= a) & (X <= c) & (Y >= b) & (Y <= d)
    img[m & ((Y - b) % 4 == 0) & (n3 > 0.35)] = SN3            # sillons sous la neige
    img[m & ((Y - b) % 4 == 0) & (n3 > 0.8)] = (150, 134, 120)  # chaume qui dépasse
FENCE = []
for (a, b, c, d) in FIELDS:
    for x in range(a, c + 1, 4): FENCE += [(x, b), (x, d)]
    for y in range(b, d + 1, 4): FENCE += [(a, y), (c, y)]
    img[b - 1, a:c + 1] = WOOD2; img[d - 1, a:c + 1] = WOOD2
    img[b - 1:d, a] = WOOD2; img[b - 1:d, c] = WOOD2

# ---------------- objets (triés par y) ----------------
OBJ = []
def add(sp, x, y): OBJ.append((y, sp, x, y))

TAV = (126, 168); ATL = (234, 206); ECO = (54, 216)
add(taverne(), *TAV)
add(atelier_mage(), *ATL)
add(ecole(), *ECO)
add(baraque_mine(), 184, 82)
MINE_Y = int(bot_edge[208]) + 1
add(entree_mine(), 208, MINE_Y)
add(mat_fete(), 142, 194)
add(puits(), 166, 200)
for (x, y) in [(112, 190), (172, 182), (130, 206), (152, 208)]: add(lanterne_poteau(), x, y)
add(bonhomme_neige(), 34, 228)
add(chariot(), 202, 94)
add(tas_bois(), 98, 170); add(tas_bois(), 214, 210); add(tas_bois(), 80, 132)

MAISONS = [
    (60, 128, dict(w=18, forme='pignon', toit='chaume', fen=(True, True), seed=1)),
    (176, 134, dict(w=22, forme='long', toit='tuile', fen=(True, False), seed=2)),
    (248, 150, dict(w=18, forme='pignon', toit='tuile', mur='pierre', fen=(False, True), seed=3)),
    (86, 252, dict(w=20, forme='long', toit='chaume', fen=(True,), seed=4)),
    (180, 244, dict(w=18, forme='pignon', toit='bardeau', mur='bois', fen=(True, False), seed=5)),
    (66, 284, dict(w=20, forme='long', toit='tuile', fen=(False, True), seed=6)),
    (164, 300, dict(w=20, forme='long', toit='chaume', mur='pierre', fen=(True,), seed=7)),
    (118, 330, dict(w=16, forme='pignon', toit='tuile', fen=(True, True), seed=8)),
    (230, 296, dict(w=16, forme='pignon', toit='chaume', mur='bois', fen=(True,), seed=9, chem=False)),
    (224, 116, dict(w=18, forme='long', toit='tuile', mur='pierre', fen=(True, True), seed=11)),
    (98, 108, dict(w=16, forme='long', toit='bardeau', mur='bois', fen=(False,), seed=10)),
]
for x, y, kw in MAISONS: add(maison(**kw), x, y)

# villageois
for (x, y, c) in [(122, 176, (150, 60, 50)), (128, 178, (60, 80, 140)), (150, 186, (90, 110, 70)), (196, 92, (120, 90, 60)),
                  (230, 214, (64, 86, 170)), (60, 224, (170, 120, 60)), (138, 250, (110, 70, 110))]:
    add(villageois(c), x, y)

# arbres
def libre(x, y, marge=3):
    if not (0 <= x < W and 0 <= y < H): return False
    if CL[y, x] or WATER[y, x] or BANK[y, x]: return False
    if dp[max(0, y - 1):y + 2, max(0, x - 2):x + 3].min() < 1.6 or PLACE[y, x]: return False
    for (oy, sp, ox, _) in OBJ:
        if abs(ox - x) < sp.w // 2 + marge and oy - sp.oy - 2 < y < oy + 8: return False
    for (a, b, c, d) in FIELDS:
        if a - 3 <= x <= c + 3 and b - 3 <= y <= d + 4: return False
    return True
rr = random.Random(3)
# sapins sur le plateau et bordure de la forêt
for i in range(900):
    x, y = rr.randint(-4, W + 4), rr.randint(-6, H + 8)
    dens = 0
    if y < top_edge[min(max(x, 0), W - 1)] - 1: dens = 0.55
    elif x < 16 or x > W - 14: dens = 0.4
    elif y > 340 and x < 70: dens = 0.3
    elif 60 < y < 120 and (x < 50 or 120 < x < 160): dens = 0.25
    else: dens = 0.035
    if rr.random() < dens and (y < top_edge[min(max(x, 0), W - 1)] - 1 or libre(x, y)):
        add(sapin(rr.choice([9, 11, 13, 15]), i), x, y)
for i in range(60):
    x, y = rr.randint(20, W - 20), rr.randint(90, H - 10)
    if libre(x, y, 5):
        add(arbre_nu(rr.choice([9, 11, 13]), i) if rr.random() < 0.6 else buisson(i), x, y)

# ---------------- rendu ----------------
canvas = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
# ombres portées (vers la droite et le bas : le soleil couchant est à gauche)
shadow_layer = np.zeros((H, W), bool)
for (y, sp, x, _) in OBJ:
    al = sp.a[..., 3] > 0
    if sp.w < 8: continue
    hh, ww = al.shape
    for dy in range(hh):
        for dx in range(ww):
            if al[dy, dx]:
                # ombre courte : décalage horizontal proportionnel à la hauteur au-dessus du pied
                hgt = sp.oy - dy
                if hgt < 0: continue
                X0 = x - sp.ox + dx + int(hgt * 0.45) + 1; Y0 = y - sp.oy + dy + int(hgt * 0.55) + 1
                if 0 <= X0 < W and 0 <= Y0 < H: shadow_layer[Y0, X0] = True
base = np.array(canvas).astype(np.float32)
base[shadow_layer & ~CL, :3] = base[shadow_layer & ~CL, :3] * 0.72 + np.array(SHADOW) * 0.28 - 8
# lueurs au sol (devant les fenêtres et portes)
glow = np.zeros((H, W), np.float32)
for (y, sp, x, _) in OBJ:
    for g in sp.glow:
        gx, gy = x + g[0], y + g[1] + 3
        glow += np.exp(-(((X - gx) / 8.0) ** 2 + ((Y - gy) / 4.0) ** 2)) * 1.0
for (y, sp, x, _) in OBJ:
    for s in sp.smoke: SMOKE.append((x + s[0], y + s[1]))
    for h_ in sp.halo: HALO.append((x + h_[0], y + h_[1], h_[2] if len(h_) > 2 else 'or'))
glow = np.clip(glow, 0, 1.4)
base[..., :3] = base[..., :3] * (1 - 0.45 * glow[..., None]) + np.array([255, 196, 120]) * 0.45 * glow[..., None]
canvas = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), 'RGBA')
for (y, sp, x, _) in sorted(OBJ, key=lambda o: (o[0], o[2])):
    canvas.alpha_composite(sp.img(), (int(x - sp.ox), int(y - sp.oy)))

# fumée des cheminées (dérive vers la droite)
sm = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sm)
for (sx, sy) in SMOKE:
    for i in range(7):
        r = 1 + i * 0.45
        px = sx + i * 1.6 + math.sin(i * 1.3 + sx) * 1.2; py = sy - i * 3.2
        a = int(255 * (1 - i / 9))
        sd.ellipse([px - r, py - r, px + r, py + r], fill=(92, 88, 120, a))
        sd.ellipse([px - r, py - r, px + r - 0.8, py + r - 0.8], fill=(150, 146, 178, a))
canvas.alpha_composite(sm)

# teinte de crépuscule : haut plus froid, léger dégradé violet
arr = np.array(canvas).astype(np.float32)
t = (Y / H)[..., None]
cold = np.array([0.70, 0.75, 0.97]); warm = np.array([0.86, 0.82, 0.95])
arr[..., :3] *= cold * (1 - t) * 0.6 + warm * (0.4 + t * 0.6)
arr[..., :3] += np.array([10, 4, 22]) * (1 - t)
vig = np.clip(1 - 0.32 * (((X - W * 0.5) / (W * 0.62)) ** 2 + ((Y - H * 0.52) / (H * 0.62)) ** 2), 0.6, 1)
arr[..., :3] *= vig[..., None]
# halos autour des fenêtres allumées (après la teinte, pour qu'ils restent chauds)
hal = np.zeros((H, W, 3), np.float32)
for (hx, hy, kind) in HALO:
    c = np.array([255, 180, 90]) if kind == 'or' else np.array([110, 180, 255])
    s_ = 3.0 if kind == 'or' else 5.0
    hal += np.exp(-(((X - hx) ** 2 + (Y - hy) ** 2) / (2 * s_ * s_)))[..., None] * c * (0.28 if kind == 'or' else 0.5)
arr[..., :3] += hal
# rehausser les vitres (garder les couleurs vives)
fin = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA').convert('RGB')
f = np.array(fin)
# quelques flocons
rf = np.random.default_rng(12)
for _ in range(140):
    x, y = rf.integers(0, W), rf.integers(0, H)
    f[y, x] = (250, 250, 255)
fin = Image.fromarray(f)

big = fin.resize((W * S, H * S), Image.NEAREST)
big.save(os.path.join(OUT, 'champirault-sans-noms.png'))
fin.save(os.path.join(OUT, 'champirault-x1.png'))

# ---------------- étiquettes ----------------
dd = ImageDraw.Draw(big); dd.fontmode = '1'
fB = ImageFont.truetype(os.path.join(FONTS, 'p700.woff'), 22)
fT = ImageFont.truetype(os.path.join(FONTS, 'p700.woff'), 40)
def bandeau(x, y, t, f=fB, ink=(70, 36, 24), fond=(238, 220, 172)):
    cx, cy = x * S, y * S
    l, tp, r, b = dd.textbbox((cx, cy), t, font=f, anchor='mm')
    l -= 10; r += 10; tp -= 6; b += 6
    dd.rectangle([l - 3, tp - 3, r + 3, b + 3], fill=(36, 22, 18))
    dd.rectangle([l, tp, r, b], fill=fond)
    dd.rectangle([l, b - 3, r, b], fill=mix(fond, (120, 80, 40), 0.3))
    dd.text((cx, cy), t, font=f, fill=ink, anchor='mm')
bandeau(W / 2, 12, 'Champirault', fT)
for (x, y, t) in [(TAV[0], TAV[1] + 8, 'Taverne'), (ATL[0] - 2, ATL[1] + 8, "Atelier d'Abel"), (ECO[0], ECO[1] + 8, 'École'),
                  (232, 52, 'Mine'), (132, 226, 'Place de la fête')]:
    bandeau(x, y, t)
big.save(os.path.join(OUT, 'champirault.png'))
print('ok', len(OBJ), 'objets')

# ---------------- planche des bâtiments réutilisables ----------------
pieces = [('Taverne', taverne()), ("Atelier de mage", atelier_mage()), ('École', ecole()), ('Entrée de mine', entree_mine()),
          ('Baraque de mine', baraque_mine()), ('Maison longue', maison(w=20, seed=2)), ('Maison à pignon', maison(w=18, forme='pignon', toit='chaume', fen=(True, True), seed=1)),
          ('Maison de pierre', maison(w=18, forme='pignon', mur='pierre', seed=3)), ('Maison de bois', maison(w=18, forme='long', toit='bardeau', mur='bois', seed=5)),
          ('Mât de fête', mat_fete()), ('Puits', puits()), ('Sapin', sapin(13, 1)), ('Arbre nu', arbre_nu(12, 2)),
          ('Lanterne', lanterne_poteau()), ('Bûches', tas_bois()), ('Wagonnet', chariot()), ('Bonhomme', bonhomme_neige())]
Z, CW, CH, COLS = 3, 84, 78, 5
rows = (len(pieces) + COLS - 1) // COLS
pl = Image.new('RGB', (COLS * CW * Z, rows * CH * Z), (200, 208, 236))
dp_ = ImageDraw.Draw(pl); dp_.fontmode = '1'
fP = ImageFont.truetype(os.path.join(FONTS, 'p400.woff'), 18)
os.makedirs(os.path.join(OUT, 'pieces'), exist_ok=True)
for i, (nom, sp) in enumerate(pieces):
    cx, cy = (i % COLS) * CW, (i // COLS) * CH
    im = sp.img(); bb = im.getbbox(); im = im.crop(bb)
    nf = unicodedata.normalize('NFKD', nom.lower()).encode('ascii', 'ignore').decode().replace(' ', '_').replace("'", '')
    im.save(os.path.join(OUT, 'pieces', 'hiver_' + nf + '.png'))
    big_ = im.resize((im.width * Z, im.height * Z), Image.NEAREST)
    px = cx * Z + (CW * Z - big_.width) // 2; py = (cy + CH - 16) * Z - big_.height
    pl.paste(big_, (px, py), big_)
    dp_.text(((cx + CW / 2) * Z, (cy + CH - 8) * Z), nom, font=fP, fill=(50, 40, 70), anchor='mm')
pl.save(os.path.join(OUT, 'champirault-batiments.png'))
