"""Décors du Bosquet pour le chapitre 1 de l'aventure : le seuil (ligne d'herbe noire entre les troncs), la trouée du grand cerf
(terre creusée en rond par ses pas), la même trouée après le choc (terre fendue en étoile), et la course (les troncs défilent).
Pinceaux de ../loup/scene_loup.py, avec une lumière verte. La scène garde ses repères de 320 x 180 ; le décor déborde de 120 de chaque côté, de 24 au-dessus et de 104 dessous, pour que le grand cerf tienne en entier dans une fenêtre large.
Usage : python3 bosquet.py dossier   -> une image de contrôle par décor. Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'loup')]
import scene_loup as D
from pinceau import Toile, rampe, hx
# Toile du décor : scène de 320 x 180 et ses débords. BOSQUET=course : 320 de large, sans débord (les bandes défilent en boucle).
X0 = 0 if os.environ.get('BOSQUET') == 'course' else 120
Y0 = X0 // 5
L, H = 320 + 2 * X0, 284 + Y0
yy, xx = np.mgrid[0:H, 0:L]; D.L, D.H, D.xx, D.yy, D.LISIERE = L, H, xx, yy, 62 + Y0; D.bruit_fin = D.bruit(9, 1.1, 1.1)
vx = xx[Y0:, X0:] - X0; vy = yy[Y0:, X0:] - Y0             # les mêmes, en repères de la scène, bords gauche et haut exclus
def vue(a): return a[Y0:, X0:]
VERT_ = rampe('c8e88c a4d078 7cb468 549458 34744c 205840')         # lumière du sous-bois, du plus clair au plus sombre
NOIRE = rampe('08060e 14101e 241c34 3c3054 6a5c8c')
FEUILLE = rampe('0c2a24 14402c 205a32 34763a 5a9a44 94c454')


HOULE = None                                               # creux des feuillages du haut, une valeur par colonne : posé par ../faille/souffle.py quand le vent passe
def fond(t, clair=(170, 34), g=4):
    """Troncs serrés dans une lumière verte ; clair = d'où elle vient."""
    k = np.clip(np.hypot((xx - X0 - clair[0]) / 120, (yy - Y0 - clair[1]) / 52) * 3 + D.bruit(1, 9, 5) * .22, 0, 5).astype(int); t.px[:] = np.array(VERT_, np.uint8)[k]; t.op[:] = True
    r = random.Random(g)
    for rang, (c, n, e, pied) in enumerate((('4e8e62', 17, 3, 50), ('2e6a50', 12, 6, 56), ('1a4a3e', 8, 9, 62))):
        n = round(n * L / 320)
        c = hx(c); pied += Y0
        for i in range(n):
            x = (i + .5) * L / n + r.uniform(-7, 7); w = e * r.uniform(.8, 1.3); d = r.uniform(-4, 4)
            t.aplat([(x + d - w * .4, 0), (x + d + w * .4, 0), (x + w * .5, pied - 8), (x + w, pied + 3), (x - w, pied + 3), (x - w * .5, pied - 8)], c)
            y = r.uniform(12, 34); s = r.choice((-1, 1)); t.trait([(x, y), (x + s * 9, y - 9), (x + s * 13, y - 18)], c, 1 + rang // 2)
    for g2, bas, c in ((11, 24, FEUILLE[2]), (12, 16, FEUILLE[1]), (13, 8, FEUILLE[0])):
        b = bas + Y0 * .7 + 5 * D.bruit(g2, 5, 200)[0] + 2 * D.bruit(g2 + 5, 1.6, 200)[0] + 9 * np.clip((np.abs(np.arange(L) - X0 - clair[0]) - 50) / 120, 0, 1); t.px[yy < (b if HOULE is None else b + np.round(HOULE * bas / 24))] = c


def rais(t, places):
    """Rais de lumière obliques, un cran plus clairs, par bandes nettes."""
    m = np.zeros((H, L), bool)
    for x, w, h in places: u = xx - X0 + (yy - Y0) * .42 - x; m |= (u > 0) & (u < w) & (yy < Y0 + h + 5 * np.sin(xx * .4))
    m &= t.px.sum(2) > 130                                  # l'herbe noire ne prend pas la lumière
    t.px[m] = np.uint8(np.clip(t.px[m] * .84 + np.array((210, 236, 130)) * .16, 0, 255))


def brin(t, x, y, h, p, r=NOIRE):
    for j in range(h + 1): t.pt(round(x + p * (j / h) ** 2), y - j, r[min(4, 1 + int(j / h * 3.6))], 1)


def ligne_noire(t, pts, large, g=5):
    """L'herbe noire : une traînée sombre au sol, puis des brins serrés. pts = [(x, y)…], large = demi-largeur en bas et en haut."""
    pts = [(x + X0, y + Y0) for x, y in pts]; a = random.Random(g); d = np.full((H, L), 9e9)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for i in range(41):
            u = i / 40; x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; w = large[1] + (large[0] - large[1]) * (y - Y0 - 62) / 118; d = np.minimum(d, np.hypot((xx - x) / w, (yy - y) / max(1.6, w * .34)))
    d += .16 * D.bruit(41, 3, 1.4); ok = yy > D.LISIERE; bord = ok & (d < 1.25); t.px[bord] = np.uint8(t.px[bord] * .62 + np.array(hx('1c1a30')) * .2); m = ok & (d < .95); t.px[m] = hx('14141e'); t.px[ok & (d < .55)] = NOIRE[1]
    pl = [(x, y) for y in range(D.LISIERE + 2, H, 2) for x in range(0, L) if d[y, x] < 1 and a.random() < .17]
    for x, y in pl: h = round((3 + 9 * (y - Y0 - 62) / 118) * a.uniform(.7, 1.25)); brin(t, x, y, max(3, h), a.uniform(-3, 3))
    for _ in range(26):                                     # quelques brins isolés tout autour : elle gagne du terrain
        x, y = a.choice(pl); x += a.randrange(-16, 17); y += a.randrange(-4, 5)
        if D.LISIERE + 4 < y < H - 1 and 2 < x < L - 2: brin(t, x, y, 3 + round(5 * (y - Y0 - 62) / 118), a.uniform(-2, 2))
    return d < 1


def base(t, clair, buissons=True):
    D.TERRES.clear(); fond(t, clair); t.px[D.LISIERE - 9 + (2 * D.bruit(33, 4, 300)[0]).astype(int)[None] < yy] = FEUILLE[1]
    if buissons:
        for i in range(L // 29 + 2): D.buisson(t, i * 29 + 4, D.LISIERE + 1, 17, 10 + 5 * (i % 3 == 0), 50 + i, FEUILLE)


def sol(t, centre=(160, 138), g=22):
    b = D.LISIERE + np.round(2 * D.bruit(21, 6, 300)[0]); m = yy >= b
    v = 2.7 - 1.7 * np.clip(np.hypot((xx - X0 - centre[0]) / 170, (yy - Y0 - centre[1]) / 60) - .3, 0, 2) + .36 * D.bruit(g, 13, 4) + .16 * D.bruit(23, 3, 1.2) - 1.1 * (yy < Y0 + 72 + 3 * D.bruit(24, 8, 300)[0])
    k = np.clip(np.round(v), 1, 3).astype(int); t.px[m] = np.array(D.HERBE, np.uint8)[k][m]; return k


def feuilles_mortes(t, g=9, n=90):
    a = random.Random(g)
    for _ in range(round(n * L / 320 * 1.6)):
        x, y = a.randrange(2, L - 4), a.randrange(D.LISIERE + 8, H - 2); c = hx(a.choice(('8a5a2c', 'a8743a', '6e4424'))); t.pt(x, y, c); t.pt(x + 1, y, c)
        if a.random() < .4: t.pt(x + 1, y - 1, hx('c89850'))


def planter(t, hetres=(), fougeres=(), rochers=()):
    """Arbres, fougères et rochers, en repères de la scène."""
    for x, y, w, g in hetres: D.hetre(t, x + X0, y + Y0, w, g)
    for x, y, g, l in fougeres: D.fougere(t, x + X0, y + Y0, g, l)
    for x, y, *q in rochers: D.rocher(t, x + X0, y + Y0, *q)
def herber(t, k, vides): D.herbes(t, k, [(x + X0, y + Y0, *q) for x, y, *q in vides])


def seuil():
    """Le Bosquet, au seuil : de grands hêtres, la ligne noire file entre eux."""
    t = Toile(L, H); base(t, (196, 36)); k = sol(t, (150, 146)); feuilles_mortes(t)
    ligne_noire(t, [(-140, 150), (-70, 139), (-10, 128), (60, 119), (130, 112), (196, 98), (232, 82), (214, 70), (228, 62)], (17, 6))
    planter(t, hetres=((-58, 80, 17, 62), (388, 78, 16, 64), (178, 70, 11, 66), (122, 73, 14, 65), (34, 84, 23, 61), (-104, 104, 28, 67), (268, 90, 27, 63), (348, 116, 31, 68)))
    rais(t, ((-60, 20, 140), (120, 26, 150), (190, 40, 158), (262, 18, 140), (400, 24, 150)))
    herber(t, k, ((130, 112, 190, 26), (34, 84, 40, 14), (268, 90, 46, 14), (200, 158, 60, 16)))
    # la boue où restent les empreintes, au bord de l'herbe noire
    D.terre(t, (np.hypot((xx - X0 - 216) / 34, (yy - Y0 - 141) / 8) + .14 * D.bruit(28, 5, 2) < 1))
    for x, y in ((196 + X0, 143 + Y0), (212 + X0, 138 + Y0), (228 + X0, 143 + Y0)):
        m = np.hypot((xx - x) / 5.4, (yy - y) / 2.4) < 1; t.px[m] = D.TERRE[1]; t.px[np.hypot((xx - x - 7) / 2.6, (yy - y) / 2) < 1] = D.TERRE[1]
        for i, j in ((-3, 0), (1, -1), (1, 1)): t.pt(x + i, y + j, hx('140a0a'))
    planter(t, fougeres=((66, 88, 2, 11), (8, 92, 3, 15), (302, 104, 5, 14), (-40, 100, 4, 14), (420, 112, 6, 15), (-82, 186, 8, 16), (390, 194, 9, 17), (60, 262, 10, 18), (250, 270, 11, 18), (-60, 274, 12, 18), (376, 272, 14, 18)),
            rochers=((296, 172, 15, 13, 8), (278, 175, 7, 6, 9, False), (-96, 226, 17, 14, 10), (160, 250, 14, 11, 12)))
    return t.px.copy()


CENTRE, RX, RY = (222, 138), 80, 23                       # le rond creusé par le cerf
def trouee(fendue=False):
    t = Toile(L, H); base(t, (212, 30)); k = sol(t, (214, 140), 26); feuilles_mortes(t, 12, 60)
    ligne_noire(t, [(460, 104), (390, 98), (330, 92), (262, 84), (196, 82), (150, 72), (158, 60)], (22, 7), 8)
    planter(t, hetres=((-14, 74, 14, 62), (146, 72, 13, 65), (300, 80, 21, 63), (366, 74, 14, 66), (-74, 92, 22, 64), (412, 104, 27, 67), (96, 122, 25, 61)))
    rais(t, ((-40, 22, 150), (190, 30, 160), (246, 46, 166), (322, 18, 150), (400, 26, 150)))
    e = np.hypot((xx - X0 - CENTRE[0]) / RX, (yy - Y0 - CENTRE[1]) / RY) + .035 * D.bruit(71, 6, 3); D.terre(t, (e > .80) & (e < 1.12))
    a = random.Random(3)
    for i in range(46):                                    # empreintes de sabots, toujours dans la même trace
        g = i / 46 * 2 * math.pi + a.uniform(-.05, .05); q = a.uniform(.88, 1.05); x, y = round(X0 + CENTRE[0] + RX * q * math.cos(g)), round(Y0 + CENTRE[1] + RY * q * math.sin(g))
        t.pt(x, y, D.TERRE[1], 2); t.pt(x + 2, y, D.TERRE[1]); t.pt(x, y + 2, D.TERRE[4])
    herber(t, k, ((222, 138, 96, 32), (96, 124, 42, 12), (300, 82, 40, 14), (230, 84, 90, 14), (97, 90, 17, 46)))
    planter(t, fougeres=((126, 128, 2, 11), (8, 104, 3, 15), (40, 102, 4, 11), (-46, 106, 5, 14), (352, 112, 6, 14), (-88, 190, 7, 17), (398, 188, 8, 17), (40, 246, 9, 18), (300, 254, 10, 18), (-50, 272, 11, 18), (390, 274, 13, 18)),
            rochers=((24, 100, 12, 10, 5), (366, 196, 16, 13, 8), (170, 262, 15, 12, 12), (-20, 218, 13, 10, 9)))
    a = t.px.copy()
    if fendue: fendre(vue(a), 1., 1.)
    return a


FX, FY = 206, 158                                         # là où il s'abat
def fissure(a, pts, w=1):
    for x, y in pts:
        x, y = round(x), round(y)
        for j in range(-w, w + 1):
            if 0 <= x < a.shape[1] and 0 <= y + j < a.shape[0]: a[y + j, x] = hx('140a10') if abs(j) < w or w == 0 else D.TERRE[1]
        if 0 <= x < a.shape[1] and 0 <= y + w + 1 < a.shape[0]: a[y + w + 1, x] = D.TERRE[4]
def chemin(g, x, y, an, n):
    r = random.Random(g); out = []; d = 0
    for j in range(n):
        if j % 7 == 0: d = r.uniform(-.5, .5)
        x += math.cos(an + d); y += math.sin(an + d) * .42; out.append((x, y))
    return out
ETOILE = [chemin(20 + i, FX + 16 * math.cos(g), FY + 5 * math.sin(g), g, n) for i, (g, n) in enumerate(((.25, 62), (.85, 44), (1.5, 40), (2.2, 46), (-.5, 60), (-1.2, 44), (-2., 46), (-2.6, 58)))]
_l = random.Random(5); LONGUE = []; _y = float(FY)
for _i in range(200):                                      # la longue : des sabots jusqu'aux pieds d'Elodie, entre ses jambes, et derrière elle
    _x = FX - 14 - _i; _y += (_l.uniform(-.9, .9) + (163 - _y) * .1) if _i % 3 == 0 else 0; LONGUE.append((_x, _y))
def fendre(a, u, v):
    """La terre se fend (a = le décor en repères de la scène) : u = l'étoile (0 à 1), v = la longue fissure (0 à 1, puis un pas de plus)."""
    if u > 0:
        d = np.hypot((vx - FX) / 58, (vy - FY) / 13) + .05 * np.sin(np.arctan2((vy - FY) * 4, vx - FX) * 9); a[d < .95 * min(1, u * 2)] = D.TERRE[2]; a[d < .72 * min(1, u * 2)] = D.TERRE[1]; b = (d > .86) & (d < .95) & (vy > FY) & (u >= .5); a[b] = D.TERRE[4]
        for p in ETOILE: fissure(a, p[:round(len(p) * u)], 1 if u > .6 else 0); fissure(a, p[round(len(p) * .6):round(len(p) * u)], 0)
    if v > 0: n = round(len(LONGUE) * .86 * v); fissure(a, LONGUE[:n], 1); fissure(a, LONGUE[n:n + 6], 0)


def vent(px, n, devant=None):
    """Une image de vent : touffes et feuillages décalés d'un pixel, par vagues ; poussières de lumière qui dérivent. n = 0 à 15, en boucle."""
    veg = np.zeros((H, L), bool)
    for c in D.HERBE + D.FEUILLE + FEUILLE: veg |= (px == c).all(2)
    champ = D.bruit(90, 7, 4); dx = np.round(.8 * np.sin(n * math.pi / 8 + xx / 23 + yy / 11 + champ * .5)).astype(int) * veg; X = np.clip(xx + dx, 0, L - 1); ok = veg[yy, X] & (champ > .5); o = px.copy(); o[ok] = px[yy, X][ok]
    r = random.Random(6)
    for i in range(16):
        x0, y0, f = r.uniform(110, 300), r.uniform(34, 130), r.randrange(16); u = ((n + f) % 16) / 16; x, y = x0 + 5 * math.sin(u * 2 * math.pi), y0 - 9 * u
        if math.sin(u * math.pi) > .35: o[int(y) + Y0, int(x) + X0] = (232, 246, 170)
    return o


if __name__ == '__main__':
    for n, f in (('seuil', seuil), ('trouee', trouee), ('fendue', lambda: trouee(True))): Image.fromarray(f()).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/{n}.png')
