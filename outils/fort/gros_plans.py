"""Deux gros plans du fort (chapitre 2, scène 5) : la carte au mur, où la ligne noire tourne autour du vieux hêtre puis file vers Combe-aux-Hêtres ;
la page du vrai carnet, un cercle de sel que les lignes contournent. Mêmes repères que fort.py (scène 320 x 180 dans un décor de 560 x 308).
carte(u, n) : u de 0 à 1 = avancée de la ligne ; carnet(u, n) ; n = image de la boucle (flamme de la lampe, veines qui bougent).
Usage : python3 gros_plans.py dossier   -> carte.png, carnet.png, carte.webp (planche)"""
import math, random, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
L, H, X0, Y0 = 560, 308, 120, 24
SY, SX = np.mgrid[0:H, 0:L].astype(float); SX -= X0; SY -= Y0
rgb = lambda s: np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in s.split()], float)
PARCH = rgb('6e4a2c 9c7446 c49c64 dcbc84 ecd4a0 f6e6bc'); PIERRE = rgb('1c1a26 2c2a38 403c4c 565060 6e6674'); BOIS = rgb('1c1014 34201a 4e3022 6a442c 865a38')
ENCRE, SEPIA, ROUGE, NOIR = rgb('30243a')[0], rgb('7a5434')[0], rgb('a8382c')[0], rgb('140a1e')[0]
VIOLET = rgb('140a1e 2c1448 5a2c94 9858d8')
LAPIS = rgb('5c7c8c 8cacb0')


def bruit(g, sx, sy):
    b = nd.gaussian_filter(np.random.default_rng(g).normal(size=(H, L)), (sy, sx), mode='wrap'); return b / b.std()


def tons(v, pal): return pal[np.clip(np.round(v), 0, len(pal) - 1).astype(int)]


class Plume:
    """Dessin à l'encre : traits d'un ou deux pixels, sans flou."""
    def __init__(s, a): s.a = a
    def pt(s, x, y, c, e=1):
        x, y = round(x) + X0, round(y) + Y0; s.a[max(0, y):y + e, max(0, x):x + e] = c
    def trait(s, pts, c, e=1):
        for (x, y), (p, q) in zip(pts, pts[1:]):
            n = max(1, round(max(abs(p - x), abs(q - y)))); [s.pt(x + (p - x) * i / n, y + (q - y) * i / n, c, e) for i in range(n + 1)]
    def aplat(s, pts, c):
        im = Image.new('1', (L, H)); ImageDraw.Draw(im).polygon([(x + X0, y + Y0) for x, y in pts], fill=1); m = np.array(im); s.a[m] = c; return m


def lampe(a, x, y, r, n, bas=.30):
    """Halo chaud en paliers, qui respire avec la flamme."""
    f = 1 + .035 * math.sin(2 * math.pi * n / 16) + .02 * math.sin(6 * math.pi * n / 16 + 1); d = np.hypot((SX - x) / (r * f), (SY - y) / (r * .8 * f)) + .035 * bruit_('h', 91, 5, 5)
    k = np.clip(1.22 - .85 * d, 0, 1); k = np.round(k * 9) / 9; return a * (bas * np.array([.8, .8, 1.25]) + (1.1 - bas) * k[..., None] * np.array([1.08, .96, .78]))


_b = {}
def bruit_(cle, *q):
    if cle not in _b: _b[cle] = bruit(*q)
    return _b[cle]


# ---------- la carte ----------
ouest = lambda x: 316 - x                   # carte v6 : les monts à l'est, Combe-aux-Hêtres à l'ouest du vieux hêtre, le fleuve au sud du village
HETRE, COMBE = (94, 74), (268, 108)         # repères du tracé de la ligne, retournés juste après
def ligne_noire():
    """La ligne, point par point : un départ dans les monts, trois tours autour du hêtre, puis tout droit."""
    p = []
    for i in range(24): u = i / 23; p.append((20 + 26 * u + 3 * math.sin(u * 7), 18 + 22 * u + 2 * math.sin(u * 9)))
    a0 = math.atan2((40 - HETRE[1]) / .8, 46 - HETRE[0]); r0 = math.hypot(46 - HETRE[0], (40 - HETRE[1]) / .8)
    for i in range(1, 221):
        u = i / 220; g = a0 - u * (2 * math.pi * 2.52); r = r0 - 24 * u + 3.2 * math.sin(g * 3 + 1) + 1.8 * math.sin(g * 7); p.append((HETRE[0] + r * math.cos(g), HETRE[1] + .8 * r * math.sin(g)))
    x, y = p[-1]; n0 = len(p)
    for i in range(1, 80): u = i / 79; p.append((x + (COMBE[0] - 22 - x) * u, y + (COMBE[1] - 3 - y) * u + 2.2 * math.sin(u * 8) * (1 - u) + 1.2 * math.sin(u * 23)))
    return p, n0
LIGNE, FILE = ligne_noire(); LIGNE = [(ouest(x), y) for x, y in LIGNE]; HETRE, COMBE = (ouest(HETRE[0]), HETRE[1]), (ouest(COMBE[0]), COMBE[1])
DATE = [9, 22] + [round(24 + (FILE - 24) * (i + .7) / 14) for i in range(14)] + [FILE + i for i in (6, 12, 18, 24, 30, 57)]; PLEIN = FILE + 57        # une encoche par nuit ; ensuite, le pointillé


def fond_carte():
    a = np.zeros((H, L, 3))                                                                             # mur de grosses pierres
    r = random.Random(4); a[:] = PIERRE[0]
    for j, y in enumerate(range(-40, 300, 34)):
        x = -140 - r.randrange(30)
        while x < 450:
            w = r.randrange(44, 74); u, v = (SX - x) / w, (SY - y) / 32; m = (np.abs(u - .5) < .5 - 1.6 / w + .012 * np.sin(SY / 3 + j)) & (np.abs(v - .5) < .46 + .012 * np.sin(SX / 4 + x))
            t = 2.1 + r.uniform(-.35, .35) - 1.3 * (v - .5) - .4 * (u - .5) + .4 * bruit_('m', 11, 3, 2) + .35 * bruit_('m2', 12, 12, 6); a[m] = tons(t, PIERRE)[m]; x += w
    pl = Plume(a)
    # panneau de bois : cinq planches, clous, ombre sur le mur
    a[(SX > -6) & (SX < 338) & (SY > -4) & (SY < 176)] *= .5
    m = (SX > -14) & (SX < 330) & (SY > -14) & (SY < 168); y = np.floor((SY + 14) / 37); g = 2.3 + .55 * np.sin(SY * 1.15 + 3.2 * np.sin(SX / 41 + y * 5) + 1.2 * np.sin(SX / 17 + y)) + .3 * bruit_('b', 13, 9, 1); a[m] = tons(g, BOIS)[m]
    f = (SY + 14) % 37; a[m & (f < 1.1)] = BOIS[0]; a[m & (f >= 1.1) & (f < 2.1)] = BOIS[4]; b = m & ~nd.binary_erosion(m, iterations=2); a[b] = BOIS[0]
    for x in (-8, 322):
        for q in range(5): pl.pt(x, 2 + 37 * q, BOIS[0], 4); pl.pt(x, 2 + 37 * q, rgb('8c8c9c')[0], 2)
    # parchemin : bords mangés, roulé au bas
    an = 2.4 * np.sin(SX / 13.) + 1.5 * np.sin(SX / 4.7) ; ay = 2 * np.sin(SY / 11.) + 1.3 * np.sin(SY / 4.1)
    m = (SX > 3 + ay) & (SX < 313 - ay) & (SY > 1 + .6 * an) & (SY < 154 + .7 * an); m &= ~((SX > 296) & (SY < 14) & (SX - 296 + 14 - SY > 14)); m &= ~(np.hypot((SX - 150) / 3, (SY - 154) / 9) < 1)
    s = np.roll(np.roll(m, 4, 0), 4, 1) & ~m; a[s] *= .42
    d = nd.distance_transform_edt(m); v = 4.05 + .33 * bruit_('p', 21, 16, 9) + .22 * bruit_('p2', 22, 3, 1.4) - 1.5 * np.clip(1 - d / 11, 0, 1); a[m] = tons(v, PARCH)[m]
    for x in (107, 210): q = m & (np.abs(SX - x) < .7); a[q] = PARCH[2]; q = m & (np.abs(SX - x - 1) < .6); a[q] = PARCH[5]                       # deux plis
    q = m & (np.abs(SY - 78) < .6); a[q] = PARCH[2]; a[np.roll(q, 1, 0) & m] = PARCH[5]
    a[m & (d < 1.5)] = PARCH[0]
    t = m & (np.abs(np.hypot((SX - 30) / 13, (SY - 30) / 11) - 1) < .07) & (np.sin(np.arctan2(SY - 30, SX - 30) * 2) > -.6); a[t] = PARCH[2]        # rond laissé par un gobelet
    for x, y in ((9, 7), (290, 8), (9, 147), (306, 147)): pl.pt(x + 1, y + 2, PARCH[1], 4); pl.pt(x, y, rgb('2c2c3c')[0], 4); pl.pt(x, y, rgb('c0c8d4')[0], 2)
    return a


def sapin(p, x, y, h, c=SEPIA):
    for k in range(3): w = 1.5 + k * h / 9; yy = y - h + k * h / 3.2; p.trait([(x - w, yy + h / 3), (x, yy), (x + w, yy + h / 3)], c)
    p.trait([(x, y - h), (x, y + 2)], c)


def feuillu(p, x, y, r, c=SEPIA):
    p.trait([(x, y), (x, y - r)], c); q = [(x + r * .9 * math.cos(g) * (1 + .15 * math.sin(g * 5)), y - r * 1.7 + r * .8 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 13)]; p.trait(q, c)
    p.trait([(x + r * .3, y - r * 1.2), (x + r * .6, y - r * 1.6)], c)


def mont(p, x, y, h, w):
    p.trait([(x - w, y), (x - w * .35, y - h * .62), (x, y - h), (x + w * .3, y - h * .55), (x + w, y)], SEPIA)
    for i in range(1, 5): u = i / 5; p.trait([(x + w * u * .75 - 1, y - h * (1 - u) + 1), (x + w * u * .45, y - h * (1 - u) + h * .26)], SEPIA)


def pays(a):
    """Le dessin de la carte : monts, forêts, rivière, sentiers, le vieux hêtre, le village."""
    p = Plume(a); r = random.Random(9)
    for x, y, h, w in ((40, 24, 13, 13), (66, 20, 15, 13), (88, 25, 11, 12), (118, 21, 14, 14), (142, 25, 11, 12), (166, 20, 13, 13), (28, 38, 10, 10)): mont(p, ouest(x), y, h, w)
    # la rivière, deux rives et des vagues
    fleuve = lambda x: 142 + 4.5 * math.sin(x / 27 + .6) - x * .012
    R = [(x, fleuve(x)) for x in range(8, 308)]
    for x, y in R: q = slice(round(y) + Y0 - 3, round(y) + Y0 + 4); a[q, x + X0] = a[q, x + X0] * .55 + LAPIS[1] * .45
    for s in (-4, 4): p.trait([(x, y + s) for x, y in R], LAPIS[0])
    for i in range(6, 296, 13): x, y = R[i]; p.trait([(x - 2, y), (x - 1, y - 1), (x + 1, y), (x + 2, y - 1)], LAPIS[0])
    chemin = [(166 - 96 * i / 69, 133 - 14 * i / 69 + 3 * math.sin(i / 69 * 6)) for i in range(70)]             # du fleuve au village
    libre = lambda x, y: math.hypot((x - HETRE[0]) / 62, (y - HETRE[1]) / 50) > 1 and math.hypot((x - COMBE[0]) / 36, (y - COMBE[1]) / 24) > 1 and y < fleuve(x) - 6 and abs(y - (80 + (186 - x) * .2)) > 9 and all(abs(x - u) > 5 or abs(y - 3 - v) > 7 for u, v in chemin)
    pris = []
    for i in range(900):
        x, y = r.uniform(12, 304), r.uniform(38, 148)
        if not libre(x, y) or any(abs(x - u) < 11 and abs(y - v) < 8 for u, v in pris) or (x < 46 and y < 60): continue
        pris.append((x, y))
    for x, y in sorted(pris, key=lambda q: q[1]): (sapin(p, x, y, r.uniform(9, 12)) if y < 70 or x < 86 and y < 90 else feuillu(p, x, y, r.uniform(3.6, 5)))
    for i, (x, y) in enumerate(chemin):                                                                # sentier en tirets
        if i % 4 < 2: p.pt(x, y, SEPIA, 1)
    # le vieux hêtre : tronc noueux, racines, branches, boules de feuilles
    x, y = HETRE; p.aplat([(x - 4, y + 13), (x - 3, y), (x - 6, y - 7), (x + 5, y - 7), (x + 3, y), (x + 5, y + 13)], PARCH[3])
    for q in (((-4, 13), (-3, 1), (-9, -7)), ((5, 13), (3, 1), (8, -7)), ((-4, 13), (-9, 16)), ((5, 13), (10, 16)), ((0, 15), (1, 9)), ((0, 8), (-1, -6)), ((2, 3), (3, -5))): p.trait([(x + i, y + j) for i, j in q], ENCRE)
    for i, j, R_ in ((-10, -9, 8), (10, -10, 8), (0, -17, 10), (-6, -13, 7), (7, -16, 7)):
        q = [(x + i + R_ * math.cos(g) * (1 + .1 * math.sin(g * 6 + i)), y + j + R_ * .78 * math.sin(g) * (1 + .1 * math.sin(g * 6 + i))) for g in np.linspace(0, 2 * math.pi, 22)]; p.aplat(q, PARCH[3]); p.trait(q, ENCRE)
        for k in range(4): g = .2 + k * .45; p.pt(x + i + R_ * .55 * math.cos(g), y + j + R_ * .5 * math.sin(g), SEPIA, 2)
    # Combe : cinq maisons, un puits, des champs
    for x, y, w in ((-15, 1, 9), (-2, -5, 10), (12, 0, 9), (-8, 9, 10), (7, 10, 10)):
        x += COMBE[0]; y += COMBE[1]; p.aplat([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - 5), (x, y - 10), (x - w / 2, y - 5)], PARCH[5]); p.aplat([(x - w / 2 - 1, y - 5), (x, y - 10), (x + w / 2 + 1, y - 5)], rgb('c48858')[0])
        p.trait([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - 5), (x, y - 10), (x - w / 2, y - 5), (x - w / 2, y)], ENCRE); p.trait([(x, y), (x, y - 3)], ENCRE)
    # rose des vents
    x, y = 30, 30
    for k in range(8): g = k * math.pi / 4; l = 15 if k % 2 == 0 else 8; p.trait([(x, y), (x + l * math.cos(g), y + l * math.sin(g))], SEPIA)
    p.aplat([(x - 3, y), (x, y - 16), (x + 3, y)], ROUGE); p.trait([(x + 6 * math.cos(g), y + 6 * math.sin(g)) for g in np.linspace(0, 6.3, 20)], SEPIA)


def lune(p, x, y, c, plein):
    m = np.hypot(SX - x, SY - y) < 4.3; n = np.hypot(SX - x - 2.2, SY - y + .8) < 3.6; p.a[m & ~n] = c


def carte(u=1., n=0):
    if 'carte' not in _b: a = fond_carte(); pays(a); _b['carte'] = a
    a = _b['carte'].copy(); p = Plume(a); f = 2 * math.pi * n / 16; tot = len(LIGNE) + 26; k = u * tot; q = min(PLEIN, int(k))
    halo = np.zeros((H, L), bool)
    for i in range(q): x, y = LIGNE[i]; halo[round(y) + Y0 - 1:round(y) + Y0 + 4, round(x) + X0 - 1:round(x) + X0 + 4] = True
    a[halo] = a[halo] * np.array([.74, .66, .78])                                                      # l'encre a bu dans la peau
    for i in range(q):
        x, y = LIGNE[i]; e = 3 if i > FILE or i % 19 < 7 else 2; p.trait([LIGNE[max(0, i - 1)], (x, y)], NOIR, e)
        if i % 13 == 5: g = i * 1.7; [p.pt(x + j * math.cos(g), y + j * math.sin(g), NOIR) for j in range(3 + i % 5)]
    for j, i in enumerate(DATE):                                                                       # une encoche rouge par nuit
        if i < q:
            (x, y), (x2, y2) = LIGNE[max(0, i - 2)], LIGNE[min(len(LIGNE) - 1, i + 2)]; d = math.hypot(x2 - x, y2 - y) or 1; nx, ny = -(y2 - y) / d, (x2 - x) / d; x, y = LIGNE[i]; p.trait([(x + 1 + 4 * nx, y + 1 + 4 * ny), (x + 1 - 4 * nx, y + 1 - 4 * ny)], ROUGE, 2)
    for i in range(PLEIN, min(len(LIGNE), int(k))):                                                    # ce qui reste à venir
        if (i - PLEIN) % 5 < 3: p.pt(*LIGNE[i], ROUGE, 2)
    if k > PLEIN:                                                                                      # quatre nuits
        for j in range(4):
            if k > PLEIN + 5 * j: lune(p, 84 + 11 * (3 - j), 90 - (j in (1, 2)), ROUGE, 1)
    v = min(1, max(0, (k - len(LIGNE)) / 24)); m = [(COMBE[0] + (29 + .9 * math.sin(3 * g)) * math.cos(g), COMBE[1] + (20 + math.sin(2 * g)) * math.sin(g)) for g in np.linspace(-2.8, -2.8 + 6.7 * v, 60)]
    if v > 0: p.trait(m, ROUGE, 2)                                                                      # le village entouré
    return np.uint8(np.clip(lampe(a, 170, 84, 215, n), 0, 255))


# ---------- la page du carnet ----------
def fond_carnet():
    a = np.zeros((H, L, 3)); y = np.floor((SY + 30) / 44); g = 2.1 + .6 * np.sin(SY * .9 + 3.4 * np.sin(SX / 47 + y * 4) + np.sin(SX / 15 + y)) + .3 * bruit_('t', 31, 10, 1); a[:] = tons(g, BOIS); f = (SY + 30) % 44; a[f < 1.2] = BOIS[0]; a[(f >= 1.2) & (f < 2.2)] = BOIS[4]
    p = Plume(a); s = (SX > 24) & (SX < 306) & (SY > 6) & (SY < 168); a[s] *= .42
    m = p.aplat([(16, 2), (304, 2), (307, 162), (13, 162)], rgb('4a2028')[0]); a[m & ~nd.binary_erosion(m, iterations=2)] = rgb('240e18')[0]; a[m & nd.binary_erosion(m, iterations=2) & ~nd.binary_erosion(m, iterations=3)] = rgb('7c3a3c')[0]
    for x, sx in ((16, 1), (304, -1)):                                                                 # coins de laiton
        for y_, sy in ((3, 1), (161, -1)): p.aplat([(x, y_), (x + 13 * sx, y_), (x, y_ + 13 * sy)], rgb('b88438')[0]); p.trait([(x + 11 * sx, y_ + sy), (x + sx, y_ + 11 * sy)], rgb('ecc868')[0])
    for i in range(6): q = (SX > 21 - i * .4) & (SX < 299 + i * .4) & (SY > 150) & (SY < 152 + 1.3 * i); a[q & (SY > 150 + 1.3 * i)] = PARCH[3 if i % 2 else 1]
    c = np.abs(SX - 160); bas = 151 - 3 * np.exp(-c / 7) ; haut = 6 + 4 * np.exp(-c / 9) + 1.2 * np.sin(SX / 31); pg = (SX > 22 + .8 * np.sin(SY / 9)) & (SX < 298 - .8 * np.sin(SY / 7)) & (SY > haut) & (SY < bas)
    d = nd.distance_transform_edt(pg); v = 4.5 + .3 * bruit_('q', 41, 14, 9) + .2 * bruit_('q2', 42, 3, 1.2) - 2.6 * np.exp(-c / 7) + .5 * np.exp(-((c - 26) / 14) ** 2) - .9 * np.clip(1 - d / 6, 0, 1); a[pg] = tons(v, PARCH)[pg]
    a[pg & (c < 1.2)] = PARCH[0]; [p.trait([(159, y), (161, y + 4)], rgb('dcc8a0')[0]) for y in range(18, 146, 21)]; a[pg & (d < 1.4)] = PARCH[1]
    # feuillet corné, ruban
    p.aplat([(284, 6), (298, 6), (298, 20)], rgb('4a2028')[0]); p.aplat([(284, 7), (297, 20), (285, 19)], PARCH[3]); p.trait([(284, 7), (297, 20), (285, 19), (284, 7)], PARCH[1])
    for j in range(28): w = 2 * math.sin(j / 5); p.aplat([(168 + w, 150 + j), (174 + w, 150 + j), (174 + w, 151 + j), (168 + w, 151 + j)], rgb('a83438 c85048')[int(j % 9 > 5)])
    # page de droite : un trait de titre, vingt-deux encoches, l'écriture de plus en plus petite, puis une phrase soulignée
    r = random.Random(3); p.trait([(180, 22), (222, 22)], ENCRE, 2)
    for i in range(22): x = 180 + (i % 11) * 6 + (i % 11 // 5) * 4; y = 29 + 10 * (i // 11); p.trait([(x, y), (x + r.choice((0, 0, 1)), y + 6)], ROUGE, 2)
    for i in range(2):
        for k in range(2): x = 178 + k * 34; p.trait([(x, 36 + 10 * i), (x + 29, 30 + 10 * i)], ROUGE)
    for j in range(9):
        x = 180 + r.randrange(3); y = 58 + 9 * j + (j > 6) * 3; fin = (284, 278, 286, 262, 282, 288, 240, 270, 0)[j]; e = 1 if j < 6 else 0
        while x < fin:
            l = r.randrange(5, 15); q = [(x + i, y + round(.022 * j * (x - 180) * .4) + (0, -2, 0, -3 + r.randrange(2), 0, -1)[(i + l) % 6] * (1 if i % 2 else .5)) for i in range(0, l)]; p.trait(q, ENCRE)
            if r.random() < .4: p.trait([(x + l // 2, y - 5), (x + l // 2 - 1, y)], ENCRE)
            if r.random() < .25: p.trait([(x + 2, y), (x + 1, y + 4)], ENCRE)
            x += l + 4
    p.trait([(180, 131), (268, 133)], ROUGE, 1); p.trait([(182, 133), (252, 134)], ROUGE, 1)
    for x, y, R_ in ((274, 126, 3), (281, 121, 1.6), (278, 132, 1.2)): a[np.hypot(SX - x, SY - y) < R_] = ENCRE
    # la table : encrier, plume, vraie pincée de sel tombée du sac
    x, y = 340, 60; a[np.hypot((SX - x - 5) / 19, (SY - y - 5) / 17) < 1] *= .5
    for R_, c_ in ((17, '1c2434'), (15, '3c5068'), (12.5, '5c7890'), (10, '1c2434'), (8.5, '140a1e')): a[np.hypot(SX - x, (SY - y) / .92) < R_] = rgb(c_)[0]
    a[(np.abs(np.hypot(SX - x, (SY - y) / .92) - 13.5) < 1) & (SX < x - 3) & (SY < y)] = rgb('b4d0dc')[0]; p.trait([(x - 4, y - 3), (x - 1, y - 5)], VIOLET[2], 2)
    for i in range(90):                                                                                # plume : barbes de part et d'autre du tuyau
        u = i / 89; X, Y = 322 + 62 * u, 146 - 80 * u + 9 * math.sin(u * 3); tx, ty = .62, -.8 + .27 * math.cos(u * 3); w = 0 if u < .24 else 9 * math.sin(min(1, (u - .24) / .76) * math.pi) ** .55
        for c in (1, -1):
            for k in range(int(w * (1 if c > 0 else .7))):
                if (i // 2 + k // 3 * (i % 23 == 0)) % 13 != 5 or k < 3: p.pt(X - c * ty * k + tx * k * .5, Y + c * tx * k + ty * k * .5, rgb('8c3830 b8543c d87850 f0a878')[min(3, (1 if c > 0 else 0) + (k < 3) + (i % 5 == 0))], 2)
        p.pt(X, Y, rgb('f4e8cc')[0], 2 if u < .6 else 1)
    # sac de sel crevé, à gauche
    x, y = -46, 96; a[np.hypot((SX - x - 5) / 40, (SY - y - 9) / 36) < 1] *= .5; g = np.arctan2(SY - y, SX - x); d = np.hypot((SX - x) / 34, (SY - y) / 31) / (1 + .05 * np.sin(g * 5) + .03 * np.sin(g * 11)); LIN = rgb('3c2c28 6e5440 987a58 bc9c74 d8bc90'); m = d < 1
    v = 2.6 - 1.5 * (d ** 3) + 1.1 * (-(SX - x) * .4 - (SY - y) * .7) / 34 * -1 * -1 + .5 * np.sin(g * 9 + d * 3) * d + .25 * ((SX + SY) % 4 < 1); a[m] = tons(v, LIN)[m]; a[m & (d > .965)] = LIN[0]
    o = np.hypot((SX - x - 13) / 13, (SY - y + 2) / 11) + .1 * np.sin(np.arctan2(SY - y + 2, SX - x - 13) * 6); a[o < 1.16] = LIN[0]; SEL = rgb('8c94ac b8c4d4 dce8ec ffffff'); a[o < 1] = tons(2.2 + .9 * bruit_('s', 51, 1, 1) - .5 * (SY - y) / 11, SEL)[o < 1]
    for i in range(210):
        u = abs(r.gauss(0, 1)); X, Y = x + 26 + 13 * u, y + r.gauss(4, 5 + 5 * u)
        if X < 15: p.pt(X + 1, Y + 1, BOIS[0]); p.pt(X, Y, SEL[r.choice((1, 2, 3))], r.choice((1, 1, 2)))
    return a


CERCLE = (91, 80, 27, 25)
def veines():
    """Les lignes venues du haut de la page : elles butent sur le cercle, le longent de chaque côté, se rejoignent dessous."""
    x0, y0, a_, b_ = CERCLE; l = []
    for i, (dep, ecart, cote) in enumerate(((60, 9, -1), (74, 5, -1), (87, 2.6, -1), (96, 2.6, 1), (110, 5.5, 1), (124, 10, 1))):
        p = []; g0 = -math.pi / 2 + cote * (.12 + .05 * ecart); X, Y = x0 + (a_ + ecart) * math.cos(g0), y0 + (b_ + ecart) * math.sin(g0)
        for k in range(26): u = k / 26; p.append((dep + (X - dep) * u ** 1.6 + 1.5 * math.sin(u * 9 + i), 12 + (Y - 12) * u))
        for k in range(60): g = g0 + cote * (math.pi - .3 - .05 * ecart) * k / 59; p.append((x0 + (a_ + ecart + .8 * math.sin(g * 9 + i)) * math.cos(g), y0 + (b_ + ecart + .8 * math.sin(g * 7 + i)) * math.sin(g)))
        X, Y = p[-1]; f = x0 + (dep - x0) * .55
        for k in range(1, 30): u = k / 29; p.append((X + (f - X) * u ** 1.4 + 1.4 * math.sin(u * 8 + i * 2), Y + (145 - Y) * u))
        l.append(p)
    return l
VEINES = veines()


def carnet(u=1., n=0):
    if 'carnet' not in _b: _b['carnet'] = fond_carnet()
    a = _b['carnet'].copy(); p = Plume(a); x0, y0, a_, b_ = CERCLE; f = 2 * math.pi * n / 16; r = random.Random(12)
    q = np.hypot((SX - x0) / (a_ - 4), (SY - y0) / (b_ - 4)) < 1; a[q] = a[q] * .4 + np.array([255, 252, 240]) * .6                                     # dedans, le papier est resté propre
    for y in range(12): x = x0 - 13 + 2.4 * y; p.trait([(x, y0 + 9), (x + 2 * math.sin(y * 2), y0 + 2 - (y * 5) % 7)], rgb('6c8c4c')[0])                         # de l'herbe verte dessinée au milieu
    p.trait([(x0 - 15, y0 + 9), (x0 + 15, y0 + 9)], SEPIA)
    for j, l in enumerate(VEINES):
        k = int(len(l) * min(1, max(0, u * 1.15 - .03 * j)))
        for i in range(k):
            x, y = l[i]; p.pt(x, y, NOIR, 2 if (i + j) % 7 else 3)
            if i % 17 == 9 + j and y > y0 + b_ or i % 13 == 4 and i < 24: g = 1.6 + 1.2 * (-1) ** (i + j); [p.pt(x + t * math.cos(g), y + t * math.sin(g), NOIR) for t in range(6)]
    for i in range(330):                                                                               # le sel, grain par grain, avec son ombre
        g = r.uniform(0, 2 * math.pi); d = r.gauss(0, 1.25); x, y = x0 + (a_ + d - 1.5) * math.cos(g), y0 + (b_ + d - 1.5) * math.sin(g); p.pt(x + 1, y + 1, rgb('9c8c8c')[0]); p.pt(x, y, rgb('d4dce8 ffffff f4f8ff')[i % 3], 2 if i % 4 == 0 else 1)
        if (i + n) % 16 == 0 and i % 5 == 0: [p.pt(x + s, y + t, rgb('ffffff')[0]) for s, t in ((-1, 0), (1, 0), (0, -1), (0, 1), (-2, 0), (2, 0), (0, -2), (0, 2))]
    return np.uint8(np.clip(lampe(a, 150, 74, 220, n, .32), 0, 255))


def planche(f, n=80, a=64):
    """Images 0 à a-1 : la ligne avance ; le reste : boucle de la lampe. Huit colonnes, comme le demande films_chapitre_2.py."""
    c = Image.new('RGB', (8 * L, -(-n // 8) * H)); [c.paste(Image.fromarray(f(min(1, k / (a - 1)), k % 16)), (k % 8 * L, k // 8 * H)) for k in range(n)]; return c


if __name__ == '__main__':
    d = sys.argv[1]
    for nom, f in (('carte', carte), ('carnet', carnet)): Image.fromarray(f(1., 0)).resize((L * 2, H * 2), 0).save(f'{d}/{nom}.png')
    planche(carte).save(f'{d}/carte.webp', lossless=True, method=4)
