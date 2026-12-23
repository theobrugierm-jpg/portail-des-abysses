# Combe-aux-Hêtres (Erigne, forêt de Vervaille) : le village d'Elodie, un matin de printemps, vu de dessus en 3/4.
# 960 x 540 pixels dessinés, agrandis x2 = 1920 x 1080 (plein écran d'ordinateur).
# Usage : python3 combe_aux_hetres.py DOSSIER_SORTIE [POLICE.ttf]        (image fixe = première image de la boucle)
#         ANIMEE=1 python3 combe_aux_hetres.py DOSSIER_SORTIE         (ajoute combe-aux-hetres-animee.webp)
# Produit : combe-aux-hetres-sans-noms.png, combe-aux-hetres.png (avec noms), -x1.png et zones.json (bâtiments cliquables, en %).
import sys, os, json
from PIL import ImageFont
from batiments_foret import *

SORTIE = sys.argv[1] if len(sys.argv) > 1 else '.'
POLICE = sys.argv[2] if len(sys.argv) > 2 else '/mnt/skills/examples/canvas-design/canvas-fonts/PixelifySans-Medium.ttf'
W, H = 960, 540
NB_IMAGES, DUREE = 32, 110                                 # boucle de 3,5 s ; les décors immobiles ne sont dessinés qu'une fois
rng = random.Random(11); os.makedirs(SORTIE, exist_ok=True)
PY, PX = np.mgrid[0:H, 0:W]


def bruit(cell, g):
    r = np.random.default_rng(g).random((int(H // cell) + 2, int(W // cell) + 2))
    fx, fy = PX / cell, PY / cell; a, b = fx.astype(int), fy.astype(int); u, v = fx - a, fy - b
    u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v)
    return (r[b, a] * (1 - u) + r[b, a + 1] * u) * (1 - v) + (r[b + 1, a] * (1 - u) + r[b + 1, a + 1] * u) * v


def courbe(pts, n=14):
    """Ligne souple passant par les points (Catmull-Rom)."""
    p = [pts[0], *pts, pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n; out.append(tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t
                                        + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def distance(ligne):
    best = np.full((H, W), 1e9, np.float32)
    for (ax, ay), (bx, by) in zip(ligne, ligne[1:]):
        dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
        if L == 0: continue
        t = np.clip(((PX - ax) * dx + (PY - ay) * dy) / L, 0, 1); best = np.minimum(best, np.hypot(PX - ax - t * dx, PY - ay - t * dy))
    return best


# ---------------- plan du village ----------------
CX, CY = 482, 306                                          # la place
HX, HY = 532, 326                                          # le Grand Hêtre
RUISSEAU = courbe([(238, -20), (226, 50), (199, 120), (194, 180), (216, 250), (232, 318), (208, 400), (164, 470), (140, 570)])
CHEMINS = [(courbe(p), w) for p, w in [
    ([(395, 310), (310, 314), (232, 308), (130, 296), (60, 262), (-20, 268)], 9),          # route de l'ouest, par le pont
    ([(484, 350), (474, 420), (446, 480), (436, 570)], 10),                                 # route du sud
    ([(570, 300), (640, 322), (705, 300), (742, 244), (778, 200), (806, 172)], 8),          # vers la maison d'Elodie
    ([(778, 200), (850, 196), (910, 186), (985, 192)], 6),                                  # vers le ranch
    ([(705, 300), (780, 318), (850, 322), (900, 350)], 6),
    ([(640, 322), (668, 380), (738, 424), (820, 436)], 6),                                  # vers la cidrerie
    ([(420, 275), (372, 226), (318, 188), (262, 166)], 7),                                  # vers la scierie
    ([(372, 226), (392, 184), (440, 150), (520, 138), (610, 152), (668, 184), (690, 240), (705, 300)], 6),
    ([(310, 314), (296, 350), (262, 384)], 5),                                              # vers le lavoir
    ([(474, 420), (400, 436), (330, 474), (280, 486)], 6), ([(474, 420), (540, 430), (612, 470)], 6),
    ([(130, 296), (112, 350), (120, 410), (96, 470)], 5), ([(130, 296), (120, 240), (96, 214)], 5)]]

n1, n2, n3 = bruit(70, 1), bruit(23, 2), bruit(7, 3)
grain = alea(PX, PY, 1); grain2 = alea(PX // 2, PY // 2, 2)
d_eau = distance(RUISSEAU) + (n3 - .5) * 5
d_che = np.minimum.reduce([distance(l) - w for l, w in CHEMINS]) + (n3 - .5) * 5 + (grain2 - .5) * 2
d_pla = (np.hypot((PX - CX) / 104, (PY - CY) / 52) - 1) * 52 + (n3 - .5) * 5

# ---------------- sol ----------------
sol = tons('herbe', np.clip(.56 + (n1 - .5) * .34 + (n2 - .5) * .22 + (n3 - .5) * .12 + (grain2 - .5) * .10, .2, .9)).copy()
def peindre(m, c): sol[m] = c[m] if getattr(c, 'ndim', 1) == 3 else c
def assombrir(m, k, vers=(38, 38, 84)):
    k = int(k * 256); sol[m] = (sol[m].astype(int) * (256 - k) + np.array(vers) * k) >> 8

# potagers et champs : (x0, y0, x1, y1, culture)
POTAGERS = [(22, 356, 84, 398, 0), (30, 160, 66, 182, 1), (722, 122, 752, 152, 2), (868, 288, 922, 312, 1), (330, 330, 362, 350, 3), (650, 224, 672, 246, 0)]
for x0, y0, x1, y1, c in POTAGERS:
    m = (PX >= x0) & (PX <= x1) & (PY >= y0) & (PY <= y1); r = np.mod(PY - y0, 6)
    peindre(m, tons('labour', .5 + (r < 2) * .2 - (r == 5) * .25 + (grain2 - .5) * .25))
    pl = m & (r <= 3) & (np.mod(PX - x0 + 2, 6) < 4) & (np.abs(np.mod(PX - x0 + 2, 6) - 1.5) + np.abs(r - 1.5) < 2.6)
    peindre(pl, tons(['lierre', 'tendre', 'hetre', 'fonce'][c], .8 - r * .14 + (grain - .5) * .3))
    if c in (1, 3): peindre(pl & (alea((PX - x0) // 6, (PY - y0) // 6, 7) > .45) & (r == 1) & (np.mod(PX - x0 + 2, 6) < 2), np.array(FLEURS[2 if c == 1 else 0]))

peindre(d_che < 1.6, tons('herbe', .16 + grain2 * .2))                                     # chemins : bord d'herbe foulée, puis terre
ornieres = np.minimum.reduce([np.abs(np.abs(distance(l)) - w * .45) for l, w in CHEMINS[:3]])
m = d_che < 0; peindre(m, tons('chemin', np.clip(.66 + (n2 - .5) * .25 + (grain2 - .5) * .2 - (d_che > -2) * .2 - (ornieres < 1.3) * .12, 0, .99)))
peindre(m & (alea(PX // 3, PY // 2, 9) > .965), tons('pave', .55 + grain * .35))
peindre(m & (alea(PX // 2, PY // 3, 12) > .975), tons('herbe', .4 + grain * .3))

m = d_pla < 0                                                                              # place pavée : pavés en cercles autour du hêtre
an = np.arctan2((PY - HY) * 2, PX - HX); ray = np.hypot(PX - HX, (PY - HY) * 2); rg = (ray // 7).astype(int); nb = np.maximum(6, (rg * 6.28 * 7 / 9).astype(int))
sec = np.mod(an / 6.2832 * nb + (rg % 2) * .5, nb); sg = sec.astype(int); jo = (np.mod(ray, 7) < 1.5) | ((sec - sg) * 9 < 1.1)
peindre(m, tons('pave', np.clip(.68 + (alea(sg, rg, 3) - .5) * .36 - jo * .26 + (rg % 6 == 0) * .1, 0, .99)))
peindre(m & jo & (alea(PX // 3, PY // 3, 5) > .72), tons('mousse', .6 + grain * .2)); peindre((d_pla >= 0) & (d_pla < 1.5), tons('pierre', .35 + grain2 * .2))

# ruisseau : berge de terre, galets, eau et reflets
LE = 13; peindre(d_eau < LE + 5, tons('herbe', .12 + grain2 * .22)); peindre(d_eau < LE + 2.5, tons('labour', .35 + grain2 * .35))
m = d_eau < LE; prof = np.clip((LE - d_eau) / LE, 0, 1)
eau = d_eau < LE; EY, EX = np.nonzero(eau)
def amont(ligne, X, Y):
    """Distance parcourue le long du ruisseau et écart au milieu, pour chaque pixel d'eau."""
    best = np.full(X.shape, 1e9); s_, c_ = np.zeros(X.shape), np.zeros(X.shape); cumul = 0.0
    for (ax, ay), (bx, by) in zip(ligne, ligne[1:]):
        dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy)
        if L == 0: continue
        t = np.clip(((X - ax) * dx + (Y - ay) * dy) / (L * L), 0, 1); d = np.hypot(X - ax - t * dx, Y - ay - t * dy); k = d < best
        best[k] = d[k]; s_[k] = cumul + t[k] * L; c_[k] = (((X - ax) * dy - (Y - ay) * dx) / L)[k]; cumul += L
    return s_, c_
FIL, TRAV = amont(RUISSEAU, EX, EY); TRAV = TRAV + 20
def rides(u, v, n, g):
    """Bruit lisse qui se répète tous les n carreaux dans le sens du courant."""
    r = np.random.default_rng(g).random((n, 48)); a, b = np.floor(u).astype(int), np.floor(v).astype(int); x, y = u - a, v - b
    x = x * x * (3 - 2 * x); y = y * y * (3 - 2 * y); q = lambda i, j: r[(a + i) % n, (b + j) % 48]
    return (q(0, 0) * (1 - x) + q(1, 0) * x) * (1 - y) + (q(0, 1) * (1 - x) + q(1, 1) * x) * y
PROF = np.clip((LE - d_eau) / LE, 0, 1)[EY, EX]; N3 = n3[EY, EX]; RIVE = (d_eau > LE - 1.3)[EY, EX]
def courant(P):
    """Couleur de l'eau : de longs filets rapides et des remous plus lents glissent vers l'aval."""
    f = rides((FIL - 80 * P) / 10, TRAV / 2.6, 8, 5); m = rides((FIL - 40 * P) / 5, TRAV / 4, 8, 6); v = (f - .5) * 1.9 + (m - .5) * .9
    c = tons('eau', np.clip(.66 - PROF * .40 + np.clip(v, -.6, .9) * .16 + (N3 - .5) * .10, 0, .99)).copy()
    c[(v > .80)] = hexa('f2fffa'); c[RIVE & (m > .28)] = R['eau'][5]; return c
sol[eau] = R['eau'][3]
gal = (np.abs(d_eau - LE - .5) < 3) & (alea(PX // 4, PY // 3, 14) > .72); peindre(gal, tons('pierre', .75 - np.mod(PY, 3) * .14 + (grain - .5) * .1))

# talus de la combe : le terrain monte vers la forêt, soutenu par des murets
TALUS = [courbe([(560, 214), (610, 226), (650, 216)]), courbe([(706, 178), (730, 174), (748, 166)]), courbe([(884, 216), (910, 220), (938, 214)]), courbe([(40, 232), (78, 238), (108, 226)]), courbe([(268, 206), (300, 218), (330, 214)])]
for l in TALUS:
    d = distance(l); peindre(d < 5, tons('herbe', .10 + grain2 * .25)); lig = PY // 3
    peindre(d < 3.6, tons('pierre', np.clip(.6 + (alea((PX + (lig % 2) * 3) // 6, lig, 6) - .5) * .4 - (np.mod(PX + (lig % 2) * 3, 6) == 5) * .25 - (np.mod(PY, 3) == 2) * .22, 0, .99)))

libre = (d_che > 3) & (d_pla > 3) & (d_eau > LE + 5)
for x0, y0, x1, y1, _ in POTAGERS: libre &= ~((PX > x0 - 4) & (PX < x1 + 4) & (PY > y0 - 4) & (PY < y1 + 4))
for l in TALUS: libre &= distance(l) > 6
# brins d'herbe et fleurs des prés
taches = bruit(34, 41)
for _ in range(9000):
    x, y = rng.randrange(2, W - 2), rng.randrange(3, H - 2)
    if not libre[y, x]: continue
    k = rng.random()
    if k < .30:
        c = R['herbe'][rng.choice((1, 2, 4, 5))]
        for a, b in rng.choice((((0, 0), (0, -1), (-1, 0)), ((0, 0), (1, -1), (-1, -1)), ((0, 0), (0, -1), (0, -2), (1, 0)))): sol[y + b, x + a] = c
    elif taches[y, x] > .64 + (k - .3) * .25:
        c = FLEURS[(int(n1[y, x] * 8) + (rng.random() > .8)) % 5]; sol[y, x] = c; sol[y + 1, x] = R['herbe'][1]
        if k > .6: sol[y, x + 1] = c; sol[y - 1, x] = c; sol[y, x] = FLEURS[2] if c != FLEURS[2] else R['or'][2]

# ---------------- objets ----------------
OBJ, OMBRES, ZONES, FUMEES, LUEURS, OCC = [], [], {}, [], [], []
def poser(t, x, y, prof=0, haut=0, larg=None, nom=None, base=None, bouge=None):
    """Pose un sprite, son pied en (x, y). prof/haut servent à l'ombre portée ; nom = (id, étiquette).
    bouge(P, i) -> (dx, dy, sprite) : ce que l'objet devient à la phase P, image i."""
    OBJ.append((base if base is not None else y, x, y, t, bouge))
    if haut:
        a = np.nonzero(t.a[..., 3].any(0))[0]; l0, l1 = (a[0] - t.ox + 4, a[-1] - t.ox - 4) if larg is None else (-larg, larg)
        OMBRES.append(('b', x + l0, x + l1, y, prof, haut)); OCC.append((x + l0 - 6, y - prof - 14, x + l1 + 6, y + 9))
    FUMEES.extend((x + a, y + b) for a, b in t.fumees); LUEURS.extend((x + a, y + b, f) for a, b, f in t.lueurs)
    if nom:
        ys, xs = np.nonzero(t.a[..., 3]); ZONES[nom[0]] = (nom[1], x + int(xs.min()) - t.ox, y + int(ys.min()) - t.oy, x + int(xs.max()) - t.ox, y + int(ys.max()) - t.oy)
def vent(t, x, y, force=1.5, bas=6):
    """Balancement d'un arbre : la rafale traverse le village de gauche à droite, chaque arbre avec son petit retard."""
    dec = -(x + y * .4) / 420 + float(alea(x, y, 77)) * .22; poses = {}
    def f(P, i):
        k = round(force * onde(P, 1, dec), 1)
        if k not in poses: poses[k] = pencher(t, k, bas)
        return 0, 0, poses[k]
    return f
def planter(x, y, r, ramp, g, tronc=9, large=1.0, remue=True):
    t = arbre(r, ramp, g, tronc, large); poser(t, x, y, bouge=vent(t, x, y, 1.2 + r / 40, tronc - 2) if remue else None); OMBRES.append(('e', x + r * .75, y + 1, r * 1.05, r * .5))

B = lambda t, x, y, prof=20, haut=40, **k: poser(t, x, y, prof, haut, **k)
# lieux repérables
B(auberge(), 436, 246, 26, 52, nom=('auberge', 'Auberge'))
B(halle(), 652, 292, 22, 40, nom=('halle', 'Halle du marché'))
B(scierie(), 262, 156, 22, 38, larg=36, bouge=lambda P, i: (0, 0, scierie(P * math.pi / 2, i)), nom=('scierie', 'Scierie'))
B(four(), 344, 288, 14, 26, bouge=lambda P, i: (0, 0, four(i)), nom=('four', 'Four à pain'))
B(lavoir(), 270, 402, 14, 24, bouge=lambda P, i: (0, 0, lavoir(P)), nom=('lavoir', 'Lavoir'))
B(cidrerie(), 846, 428, 22, 40, nom=('cidrerie', 'Verger et cidrerie'))
B(maison_elodie(), 812, 160, 24, 44, nom=('elodie', "Maison d'Elodie"))
planter(HX, HY, 38, 'hetre', 3, 24, 1.2); ZONES['place'] = ('Grand Hêtre', HX - 50, HY - 100, HX + 50, HY + 10)
# maisons
for t, x, y in [
    (maison_pignon(40, toit='tuile', volet='bleu', g=2), 330, 150), (maison_longue(56, toit='brune', g=2, volet='vert', lierre_=True), 400, 132),
    (maison_aile(64, toit='ardoise', volet='bleu', g=6, cote=1, mur_='crepi'), 500, 122), (maison_pignon(38, toit='chaume', volet='rouge', balcon=True, g=5, mur_='ocre'), 580, 128),
    (maison_longue(58, toit='tuile', etage=True, lucarnes=2, volet='vert', g=4, chem=(16,)), 650, 162),
    (maison_longue(52, toit='chaume', mur_='rose', volet='rouge', g=6, croupe=8, appentis=-1), 96, 212), (maison_pignon(36, toit='brune', volet='jaune', g=8, mur_='pierre'), 40, 156),
    (maison_aile(60, toit='brune', volet='vert', g=9, mur_='ocre', cote=-1), 62, 338), (maison_pignon(40, toit='tuile', volet='vert', g=7, balcon=True), 160, 364),
    (maison_longue(50, toit='brune', volet='bleu', g=20, chem=(12,), mur_='crepi'), 140, 146), (grange(), 66, 462), (maison_longue(50, toit='tuile', g=8, volet='jaune', chem=(12,)), 168, 268),
    (maison_longue(56, toit='ardoise', mur_='pierre', volet='bleu', g=7, chem=(-18,)), 762, 298), (maison_pignon(40, toit='chaume', volet='vert', g=11, lierre_=True, mur_='crepi'), 838, 304),
    (maison_aile(64, toit='tuile', volet='jaune', g=12, cote=1, mur_='rose'), 744, 388), (maison_pignon(38, toit='brune', volet='rouge', g=13), 912, 382),
    (maison_longue(58, toit='brune', etage=True, volet='rouge', g=10, lucarnes=1, mur_='ocre', chem=(18,)), 398, 414), (maison_pignon(42, toit='ardoise', volet='bleu', g=14, balcon=True, mur_='rose'), 558, 410),
    (maison_longue(54, toit='chaume', volet='bleu', g=12, croupe=9, lierre_=True), 330, 462), (maison_aile(62, toit='tuile', volet='vert', g=15, cote=-1), 620, 458),
    (maison_pignon(38, toit='tuile', volet='jaune', g=16, mur_='ocre'), 382, 508), (maison_longue(52, toit='brune', volet='jaune', g=14, chem=(-16,), appentis=1), 536, 500),
    (maison_pignon(38, toit='chaume', volet='bleu', g=17), 236, 486), (maison_longue(50, toit='ardoise', volet='rouge', g=18, chem=(10,)), 700, 484)]: B(t, x, y)

# autour des maisons
def etendre(x, y): poser(linge(0, x / 90), x, y, bouge=lambda P, i: (0, 0, linge(P, x / 90)))
poser(souche(), 763, 180, bouge=lambda P, i: (0, 0, souche(1 if i < 13 or i > 27 else 2))); t = Toile(24, 16, None, 12); banc(t, -8, 0, 16); poser(t.contour(), 836, 172); poser(planches(), 338, 180); poser(grumes(4, 34, 1), 316, 172 + 14); poser(grumes(5, 40, 2), 262, 190)
poser(puits(), 408, 318, 4, 16); poser(puits(), 130, 322, 4, 16); poser(charrette(), 121, 476)
for x, y, a, b, g in ((586, 344, 'd8455a', 'fffaf4', 1), (424, 348, '44648a', 'fffaf4', 2), (484, 318, 'd9a84a', 'fffaf4', 3)): poser(etal(a, b, g), x, y, 6, 14)
for x, y in ((404, 266), (470, 266)): poser(table(), x, y, 2, 5)
poser(panneau(), 868, 214); etendre(797, 238); etendre(146, 416); etendre(590, 184)
for i in range(3): poser(ruche(), 746 + (i % 2) * 14, 490 + i * 10)
for x, y in ((392, 292), (572, 316), (456, 366), (510, 372), (444, 306), (300, 300), (700, 322), (240 + 10, 296), (724, 262)): poser(lanterne(), x, y)
b = Toile(60, 24, None, 16)                                                                # banc circulaire du Grand Hêtre
k = np.hypot(b.X / 22, b.Y / 9); b.peindre((k < 1) & (k > .62) & (b.Y > -3), tons('neuf', .62 + b.Y * .02 - (np.mod(b.X, 6) == 0) * .3)); b.peindre((k >= 1) & (np.hypot(b.X / 22, (b.Y - 3) / 9) < 1) & (b.Y > 0), R['bois'][1]); poser(b.contour(), HX, HY + 1, base=HY + 2)

# pont de bois sur la route de l'ouest
p = Toile(60, 50, None, 30)
for x in range(-21, 22): h = -round(4 * (1 - (x / 22) ** 2)); p.rect(x, h - 10, x, h + 10, tuple(int(v) for v in R['neuf'][1 if x % 5 == 0 else 2 + (x // 5) % 2])); p.rect(x, h + 11, x, h + 13, R['bois'][1])
for s in (-12, 11):
    for x in range(-22, 23): h = -round(4 * (1 - (x / 22) ** 2)); p.rect(x, h + s - 7, x, h + s - 6, R['bois'][4])
    for x in (-22, -11, 0, 11, 21): h = -round(4 * (1 - (x / 22) ** 2)); p.rect(x, h + s - 9, x + 1, h + s + 2, R['bois'][3])
poser(p.contour(), 230, 309, base=296)
# clôtures : lignes de poteaux et de lisses
def cloture(pts, fleurie=False):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, round(max(abs(x1 - x0) / 9, abs(y1 - y0) / 11)))
        for i in range(n):
            xa, ya, xb, yb = (round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), round(x0 + (x1 - x0) * (i + 1) / n), round(y0 + (y1 - y0) * (i + 1) / n))
            t = Toile(26, 34, 12, 20); t.rect(0, -8, 1, 0, R['bois'][3]); t.rect(0, -9, 1, -9, R['bois'][5])
            for h in (-6, -3): t.ligne(0, h, xb - xa, yb - ya + h, R['bois'][4 if h == -6 else 2])
            poser(t.contour(), xa, ya)
for x0, y0, x1, y1, _ in POTAGERS: cloture([(x0 - 4, y1 + 5), (x0 - 4, y0 - 3), (x1 + 4, y0 - 3), (x1 + 4, y1 + 5), (x0 + 12, y1 + 5)])
cloture([(884, 236), (932, 236), (932, 278), (884, 278)]); cloture([(18, 484), (112, 484), (112, 536)])
cloture([(774, 528), (774, 450), (930, 450)])
# massifs et haies fleuries au pied des maisons
for i, (x, y) in enumerate(((416, 252), (456, 252), (386, 250), (860, 164), (790, 167), (372, 136), (430, 136), (612, 170), (690, 170), (128, 216), (20, 340), (100, 342), (184, 368), (140, 368), (792, 302), (814, 308), (862, 308), (700, 392), (780, 392), (366, 418), (432, 418), (534, 414), (584, 414), (302, 466), (360, 466), (584, 462), (654, 462), (360, 512), (404, 512), (508, 504), (562, 504), (258, 490), (214, 490), (672, 488), (728, 488), (936, 386), (890, 386), (470, 126), (536, 130), (556, 132), (312, 154), (352, 154), (60, 160), (196, 272), (142, 272), (694, 296), (610, 296), (322, 292), (302, 404), (238, 402 + 6))):
    g = i * 7; poser(buisson(5 + i % 3, ('lierre', 'rosee', 'hetre', 'blanc', 'tendre')[i % 5], g, FLEURS[i % 5] if i % 5 in (0, 2, 4) else None), x, y)
# verger en fleurs
for j in range(3):
    for i in range(5):
        x, y = 796 + i * 30 + (j % 2) * 10, 474 + j * 27
        planter(x + rng.randint(-2, 2), y, 12, 'rosee' if (i + j * 2) % 3 == 0 else 'blanc', 60 + i + j * 5, 7)
# arbres du village
for i, (x, y, r, c) in enumerate(((338, 206, 14, 'blanc'), (470, 172, 14, 'hetre'), (546, 166, 13, 'rosee'), (296, 246, 15, 'tendre'), (150, 214, 15, 'hetre'), (24, 226, 14, 'blanc'), (700, 198, 14, 'rosee'), (884, 160, 17, 'hetre'), (736, 196, 13, 'blanc'),
        (612, 356, 16, 'hetre'), (694, 344, 13, 'rosee'), (800, 356, 15, 'tendre'), (870, 356, 14, 'blanc'), (306, 380, 15, 'hetre'), (442, 446, 14, 'blanc'), (500, 456, 15, 'tendre'), (664, 432, 14, 'blanc'), (290, 520, 16, 'tendre'),
        (200, 452, 13, 'hetre'), (128, 86, 15, 'blanc'), (176, 150, 11, 'rosee'), (290, 96, 14, 'tendre'), (560, 214, 13, 'blanc'), (112, 394, 13, 'rosee'), (590, 526, 16, 'hetre'), (660, 520, 14, 'rosee'), (476, 522, 13, 'blanc'), (170, 310, 10, 'blanc'), (924, 316, 15, 'pourpre'), (350, 392, 11, 'rosee'), (262, 244, 13, 'blanc'))): planter(x, y, r, c, 100 + i)

# ---------------- forêt de hêtres tout autour ----------------
f1 = bruit(60, 21)
def foret(x, y):
    X, Y = min(W - 1, max(0, int(x))), min(H - 1, max(0, int(y))); k = (f1[Y, X] - .5) * 44
    return y < 74 + k or x < 14 + k * .5 or x > W - 18 + k * .6 or y > H + 14 + k * .2 or (x > 890 and y < 172 + k) or (x < 60 and y < 118 + k)
n_f = 0
for j in range(-1, 46):
    for i in range(-1, 62):
        x, y = i * 16 + (j % 2) * 8 + rng.randint(-5, 5), j * 13 + rng.randint(-4, 4)
        if y < 2 or y > H + 40 or not foret(x, y): continue
        X, Y = min(W - 1, max(0, x)), min(H - 1, max(0, y))
        if d_che[Y, X] < 12 or d_eau[Y, X] < 20 and y < H or any(a - 6 < x < c + 6 and b - 4 < y < d + 8 for a, b, c, d in OCC): continue
        k = rng.random(); n_f += 1
        if k < .11: poser(sapin(rng.randint(36, 50), n_f), x, y); OMBRES.append(('e', x + 10, y, 13, 6))
        else:
            c = 'pourpre' if k > .975 else 'blanc' if k > .955 else rng.choice(('hetre', 'hetre', 'fonce', 'tendre') if y > 40 else ('hetre', 'fonce', 'fonce'))
            planter(x, y, rng.randint(13, 20), c, 300 + n_f, 8, remue=n_f % 3 == 0)

# ---------------- habitants et bêtes ----------------
elo = habitant('4a8a41', '2e1c26', jupe=True, tablier='7a5a34'); elo2 = Toile(38, 34, 20, 29); elo2.coller(elo, 0, 0); elo = elo2   # Elodie : robe verte, deux couettes noires, hache
for x in (-4, 4): elo.rect(x - (x > 0), -10, x, -7, hexa('2e1c26'))
def bucheronne(P, i):
    """Elodie fend sa bûche : elle lève la hache, l'abat (image 13), puis se redresse."""
    t = copie(elo, elo.a.copy()); M = R['neuf'][2]; A = R['ardoise'][5]; B_ = hexa('fffaf4')
    pose = 'haut' if 6 <= i < 12 else 'mi' if i in (4, 5, 12) or 25 <= i < 28 else 'bas' if 13 <= i < 21 else 'repos'
    if pose == 'bas': t = respirer(t); t.ligne(-3, -6, -12, -10, M); t.rect(-15, -12, -12, -8, A); t.rect(-15, -8, -12, -8, B_)
    elif pose == 'mi': t.ligne(-3, -8, -9, -16, M); t.rect(-12, -19, -8, -16, A); t.rect(-12, -19, -12, -16, B_)
    elif pose == 'haut': t.ligne(-3, -9, 1, -17, M); t.rect(-1, -19, 3, -16, A); t.rect(-1, -19, 3, -19, B_)
    else: t.ligne(-4, -6, -8, -1, M); t.rect(-11, -2, -8, 0, A); t.rect(-11, 0, -8, 0, B_)
    if 13 <= i < 18:
        q = i - 12
        for a, b in ((-2, 5), (-1, 7), (1, 6), (2, 5)): t.pt(-14 + a * q, round(-13 - b * q * .55 + q * q * .9), R['neuf'][4])
    return 0, 0, t
poser(elo, 778, 183, bouge=bucheronne)
pere = habitant('6e4734', '84797a'); pere.ligne(5, 0, 4, -6, R['bois'][4])
def vivre(t, x, y, k=1):
    """Respire k fois par boucle, chacun à son moment."""
    u = respirer(t); g = float(alea(x, y, 5)); poser(t, x, y, bouge=lambda P, i: (0, 0, u if onde(P, k, g) > .15 else t))
vivre(pere, 838, 179)   # son père, la canne à la main
G = [(habitant('85353a', chapeau='d3ab61'), 402, 272), (habitant('d9a84a', '7a4a34', jupe=True, tablier='fffaf4'), 372, 300), (habitant('44648a', '2e1c26'), 446, 330), (habitant('b05880', 'c58227', jupe=True), 504, 344),
     (habitant('6e4734', chapeau='5d402c'), 576, 296), (habitant('5a8560', '5a392e', jupe=True, tablier='f4ece0'), 540, 336), (habitant('8b5f42', '2e1c26'), 296, 172), (habitant('85353a', 'b58446'), 252, 172), (habitant('6488ac', '7a4a34', jupe=True, tablier='fffaf4'), 246, 412), (habitant('d57c9e', '5a392e', jupe=True), 292, 412),
     (habitant('44648a', chapeau='d3ab61'), 54, 372), (habitant('a94f48', '432a26', jupe=True), 640, 330), (habitant('4c566e', 'a09590'), 668, 306), (habitant('8b5f42', chapeau='d3ab61'), 806, 446), (habitant('6488ac', 'c58227'), 470, 398), (habitant('9a6f3c', '2e1c26'), 330, 312), (habitant('85353a', '5a392e', jupe=True, tablier='f4ece0'), 744, 312), (habitant('41664c', chapeau='5d402c'), 446, 500), (habitant('5a8560', 'b58446'), 152, 296)]
for t, x, y in G: vivre(t, x, y, 4 if (x, y) in ((246, 412), (292, 412)) else 3 if y == 172 or x == 54 else 1)   # lavandières, scieurs et jardinier s'activent
def courir(c, q, n):
    """Un enfant de la ronde : un tour par boucle autour de (467, 343)."""
    e = habitant(c, q); a = Toile(18, 22, 8, 17); a.a[:] = np.delete(e.a, (13, 17), 0); g, d = copie(a, a.a.copy()), copie(a, a.a.copy())
    for t, x in ((g, 0), (d, -2)): t.a[t.oy - 1:t.oy + 1, t.ox + x:t.ox + x + 2] = 0
    def f(P, i): an = 2 * math.pi * (P + n / 3); return round(15 * math.cos(an)), round(6.5 * math.sin(an)) - (i % 4 == 1), (g if i % 4 < 2 else d)
    poser(a, 467, 343, bouge=f)
for n, (c, q) in enumerate((('e8743a', '5a392e'), ('6db4c4', 'c58227'), ('f6d050', '2e1c26'))): courir(c, q, n)
for k, (x, y, c) in enumerate(((886, 178, 'f4ece0'), (878, 182, 'c67a4a'), (92, 484, 'f4ece0'), (84, 490, 'c67a4a'), (100, 488, 'f4ece0'), (346, 476, 'f4ece0'), (320, 472, 'c67a4a'))):
    poser(poule(c), x, y, bouge=lambda P, i, a=poule(c), b=poule(c, True), k=k: (0, 0, b if (i + k * 9) % 32 in (3, 4, 7, 8, 9, 13, 14) else a))
for k, (x, y) in enumerate(((896, 262), (916, 270), (906, 250), (56, 500), (90, 506), (66, 530), (32, 520), (94, 530))):
    poser(mouton(), x, y, bouge=lambda P, i, m=[mouton(b) for b in range(5)], k=k: (0, 0, m[round(4 * min(1, max(0, .5 + 1.4 * onde(P, 1, k * .37))))]))
for x, y, c, v in ((798, 184, 'a87b54', 4), (566, 334, '5a4a46', 2)):
    poser(chien(c), x, y, bouge=lambda P, i, a=chien(c), b=chien(c, 1), v=v: (0, 0, b if onde(P, v) > 0 else a))
for k, (x, y) in enumerate(((226, 344), (214, 352), (222, 236))):                          # canards, sur l'eau
    t = Toile(14, 10, 6, 8); t.rect(-3, -3, 2, -1, hexa('f4ece0')); t.rect(2, -5, 3, -3, hexa('f4ece0')); t.pt(4, -4, LUEUR[1]); t.pt(3, -5, ENCRE); t.rect(-4, 0, 3, 0, R['eau'][5])
    poser(t, x, y, bouge=lambda P, i, t=t, k=k: (round(2.4 * onde(P, 1, k * .3)), round(1.2 * onde(P, 1, k * .3 + .25)), t))
print(len(OBJ), 'objets')

# ---------------- assemblage ----------------
om = Image.new('L', (W, H)); D = ImageDraw.Draw(om)
for o in OMBRES:
    if o[0] == 'b':
        _, a, c, y, p, h = o; L, l = h * .55, h * .10
        D.polygon([(a, y - p), (c, y - p), (c + L, y - p + l), (c + L, y + l), (a + L * .3, y + l + 1), (a, y + 1)], fill=1)
    else: _, x, y, a, b = o; D.ellipse([x - a, y - b, x + a, y + b], fill=1)
om = np.array(om) > 0; bordure = om & (grain2 > .5); plein = om.copy()
plein[1:-1, 1:-1] = om[1:-1, 1:-1] & om[:-2, 1:-1] & om[2:, 1:-1] & om[1:-1, :-2] & om[1:-1, 2:]
assombrir(plein | bordure, .34); OMBRE_EAU = (plein | bordure)[EY, EX]
OBJ.sort(key=lambda o: o[0])
def ombre_pied(z0, x, y):                                  # petite ombre au pied de tout ce qui n'a pas d'ombre portée
    s_ = slice(max(0, y - 6), y + 4), slice(max(0, x - 9), x + 14); m = (np.hypot((PX[s_] - x - 2) / 6, (PY[s_] - y) / 2) < 1) & ~eau[s_]; z = z0[s_]; z[m] = z[m] * .68
for _, x, y, t, _ in OBJ:
    if (t.w <= 20 or t is elo) and (x, y) != (467, 343): ombre_pied(sol, x, y)

GUIRLANDES = (((HX - 34, HY - 44), (445, 282)), ((445, 282), (393, 268)), ((HX + 36, HY - 44), (573, 292)), ((HX - 18, HY - 30), (457, 342)), ((445, 282), (457, 342)))
FANIONS = [FLEURS[0], FLEURS[2], hexa('6db4c4'), hexa('fffaf4'), FLEURS[1]]
PETALES = [(rng.randrange(-40, W), rng.randrange(-20, H), tuple(int(v) for v in R[rng.choice(('blanc', 'rosee'))][rng.choice((4, 5))]), rng.random(), rng.uniform(34, 70), rng.uniform(22, 46), rng.random() > .5) for _ in range(230)]
PAPILLONS = [(604, 226, 0), (150, 390, 1), (700, 404, 3), (836, 232, 2), (300, 270, 3), (520, 440, 0), (228, 96, 2)]
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[PY % 4, PX % 4] / 16
# lumière du matin : air doré à gauche, rayons, brume légère à la lisière (paliers tramés, pour rester en pixel art)
u = PX * .80 + PY * .60; rais = np.clip(np.sin(u / 46) * .6 + np.sin(u / 17 + 1.3) * .4, 0, 1) * np.clip(1.15 - (PX + PY * .9) / 760, 0, 1)
K_RAIS = (np.floor(rais * 4 + BAY) / 4 * 51).astype(np.int32)[..., None]
br = np.clip(1 - PY / 74, 0, 1) * .8 + np.clip((bruit(90, 31) - .62) * 1.6, 0, .5) * np.clip(1 - PY / 260, 0, 1)
K_BRUME = (np.floor(np.clip(br, 0, 1) * 5 + BAY) / 5 * 92).astype(np.int32)[..., None]


def dessiner(i):
    """Image i de la boucle."""
    P = i / NB_IMAGES; z = sol.copy(); c = courant(P).astype(int); o = OMBRE_EAU
    c[o] = (c[o] * (256 - 87) + np.array((38, 38, 84)) * 87) >> 8; z[EY, EX] = c
    poses = []
    for b, x, y, t, f in OBJ:
        if f:
            dx, dy, t = f(P, i); x += dx; y += dy; b += dy
            if (dx or dy) and not eau[min(H - 1, y), min(W - 1, x)]: ombre_pied(z, x, y)
        poses.append((b, x, y, t))
    poses.sort(key=lambda q: q[0]); img = Image.fromarray(z)
    for _, x, y, t in poses: im = t.img(); img.paste(im, (x - t.ox, y - t.oy), im)
    d = ImageDraw.Draw(img, 'RGBA')
    # guirlandes de fanions entre le Grand Hêtre et les lanternes de la place
    for g, ((x0, y0), (x1, y1)) in enumerate(GUIRLANDES):
        n = int(math.hypot(x1 - x0, y1 - y0)); creux = 9 + 1.2 * onde(P, 1, g * .23)
        for k in range(n + 1):
            t = k / n; x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t + creux * 4 * t * (1 - t)); d.point((x, y), hexa('f4ece0'))
            if k % 6 in (2, 3, 4):
                c = FANIONS[k // 6 % 5]; v = onde(P, 2, g * .2 - k / 50); l = 4 if k % 6 == 3 else 2
                for q in range(1, l + 1): d.point((x + (round(v * .9) if q > 1 else 0), y + q), c)
    # fumées des cheminées : les bouffées montent, grossissent et s'effacent
    for k, (x, y) in enumerate(FUMEES):
        if k % 3 == 2: continue
        for j in range(9):
            e = (j + 4 * P + k * .37) % 9; q = e / 9; r = 1.5 + e * .62; cx = x + math.sin(e * .8 + k) * 1.6 + e * 1.7; cy = y - e * 3.6
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(244, 244, 248, int(150 * (1 - q) ** 1.1 * min(1, e * 2 + .3))))
    # pétales au vent, papillons, abeilles et oiseaux
    for x, y, c, g, vx, vy, double in PETALES:
        q = (P + g) % 1; x = round(x + vx * q + 2.5 * math.sin(6.28 * (q * 2 + g))); y = round(y + vy * q); d.point((x, y), c)
        if double: d.point((x + 1, y + (int(q * 8) % 2)), c)
    for k, (x, y, c) in enumerate(PAPILLONS):
        x += round(9 * onde(P, 1, k * .3)); y += round(5 * onde(P, 2, k * .3)); c = FANIONS[c]; d.point((x, y), ENCRE); d.point([(x - 1, y - 1), (x + 1, y - 1)] if (i + k) % 4 < 2 else [(x, y - 1)], c)
    for k in range(7): d.point((round(752 + 13 * onde(P, 1 + k % 2, k * .17)), round(494 + 11 * onde(P, 2 - k % 2, k * .29))), (LUEUR[2], ENCRE)[k % 3 == 0])
    for k, (x, y) in enumerate(((600, 60), (612, 66), (622, 58), (120, 118), (132, 112))):
        an = 2 * math.pi * P + (0 if k < 3 else 2); x += round(20 * math.cos(an)); y += round(6 * math.sin(an)); h = (-2, -1, 1, -1)[(i // 2 + k) % 4]; d.line([(x - 3, y + h), (x, y), (x + 3, y + h)], fill=ENCRE)
    a = np.array(img).astype(np.int32); a += ((np.array([255, 238, 170]) - a) * K_RAIS) >> 8; a += ((np.array([206, 226, 232]) - a) * K_BRUME) >> 8
    for x, y, f in LUEURS:                                 # fenêtres et four encore allumés (seul le four vacille)
        if f > 1.1: f *= 1 + .22 * onde(P, 3) + .12 * onde(P, 7, .3)
        x0, x1, y0, y1 = max(0, int(x) - 9), min(W, int(x) + 10), max(0, int(y) - 7), min(H, int(y) + 8)
        q = np.clip(1 - np.hypot((PX[y0:y1, x0:x1] - x) / 9, (PY[y0:y1, x0:x1] - y) / 7), 0, 1) * f; n = np.floor(q * 3 + BAY[y0:y1, x0:x1] * .8) / 3
        a[y0:y1, x0:x1] += ((np.array([255, 196, 96]) - a[y0:y1, x0:x1]) * (n * 90).astype(int)[..., None]) >> 8
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


img = dessiner(0)
if os.environ.get('ANIMEE'):
    suite = [dessiner(i) for i in range(1, NB_IMAGES)]
    img.save(f'{SORTIE}/combe-aux-hetres-animee.webp', save_all=True, append_images=suite, duration=DUREE, loop=0, lossless=True, quality=80, method=4)
img.save(f'{SORTIE}/combe-aux-hetres-x1.png'); grand = img.resize((W * 2, H * 2), Image.NEAREST); grand.save(f'{SORTIE}/combe-aux-hetres-sans-noms.png')
json.dump({k: {'nom': n, 'zone': [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((e - b) / H * 100, 1)]} for k, (n, a, b, c, e) in ZONES.items()}, open(f'{SORTIE}/zones.json', 'w'), ensure_ascii=False, indent=1)

# ---------------- version avec noms ----------------
d = ImageDraw.Draw(grand)
def etiquette(txt, x, y, taille=20):
    f = ImageFont.truetype(POLICE, taille); l, h_, r, b = d.textbbox((0, 0), txt, font=f); w, h = r - l, b - h_; x, y = int(x * 2 - w / 2), int(y * 2)
    d.rectangle([x - 10, y - 6, x + w + 9, y + h + 7], fill=ENCRE); d.rectangle([x - 8, y - 4, x + w + 7, y + h + 5], fill=hexa('f2dca8')); d.rectangle([x - 8, y + h + 2, x + w + 7, y + h + 5], fill=hexa('d9b878'))
    d.fontmode = '1'; d.text((x - l, y - h_), txt, font=f, fill=hexa('4a2418'))
etiquette('Combe-aux-Hêtres', W / 2, 9, 44)
for k, (n, x0, y0, x1, y1) in ZONES.items(): etiquette(n, *((HX, HY + 14) if k == 'place' else ((x0 + x1) / 2, y0 - 17 if k == 'elodie' else y1 + 5)))
etiquette('Vers le ranch', 918, 200, 16)
grand.save(f'{SORTIE}/combe-aux-hetres.png')
