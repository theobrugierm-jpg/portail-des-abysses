"""Les Sporiens, peuple champignon de la forêt d'Erigne : trois allures proposées à Théo. Sprites 64 x 64 tournés vers la droite.
petit(n), veilleur(n), colonie(n) : n = image de l'attente (0 à 15), avec respiration, clignement et spores.
Usage : python3 sporien.py dossier -> une image fixe et une bande de 16 images par allure. Demande numpy et Pillow."""
import math, random, sys
import numpy as np
from PIL import Image
N = 64; YY, XX = np.mgrid[0:N, 0:N].astype(float)
def R(t): return np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in t.split()], float)
CEPE = R('3c1c14 6c3420 9c5428 c87c38 e8a850 f8d488'); PIED = R('5c4434 94745c c4a684 e4d0ac f8eccc'); LAME = R('6c4c34 a88458 d8bc88'); MOUSSE = R('1c3420 305c30 508440 84b054 b8d878')
ECORCE = R('2c1c18 503428 785440 a47c5c cca880'); MORILLE = R('2c1c10 54381c 86602c b88c44 e0bc70'); LICHEN = R('3c5048 648070 94b098 c4d8b8 e8f0d8'); AMBRE = R('8c4410 e08c20 fcd058 fff4c0'); POLY = R('5c2c1c 9c5028 d48840 f0bc74 fce8bc')
FIL = R('44405c 78749c b0acc8 dcdce8 fcfcfc'); BLEU = R('1c2c48 2c5070 4488a0 7cc4c8 c4f0e0'); PIERRE = R('343440 585868 84848c b0b0b0'); LUEUR = R('1c8478 48d0a0 b0fcd0 f8fff0'); NUIT = R('1c1014')[0]


# Trois terres, trois robes : chapeau, pied, feuilles (Théo, 28/12/2026 : une seule allure, des tailles et des coloris différents)
ROBES = {'humus': (CEPE, PIED, MOUSSE),
         'roc': (R('1c2030 363c54 586480 8492a8 b4c4d0 e4f0f4'), R('3c3840 706870 a09898 ccc4c0 ece8e4'), R('5c3414 94581c cc8428 ecb048 fce090')),
         'seve': (R('142c24 1c5038 34803c 6cac44 a8d458 e4f4a0'), R('54483c 8c7c58 bcb084 e0d8b0 f8f4dc'), R('4c1c34 842c4c c04c68 e8848c f8c4bc'))}
TAILLES = {'jeune': .56, 'adulte': .72, 'grand': 1.}


class Dessin:
    def __init__(self): self.p = np.zeros((N, N, 4))

    def poser(self, m, r, ton, bord=True):
        """Pose une masse : ton (0 à len - 1) par pixel, cernée par le ton le plus sombre de sa matière."""
        c = r[np.clip(np.round(ton), 1, len(r) - 1).astype(int)] if np.ndim(ton) else np.broadcast_to(r[int(ton)], (N, N, 3)); self.p[m, :3] = c[m]; self.p[m, 3] = 255
        if bord: b = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); self.p[b, :3] = r[0]
        return m
    def boule(self, x, y, rx, ry, r, t=2.6, k=1.5, coupe=None, bosse=0., g=0.):
        a = np.arctan2(YY - y, XX - x); u, v = (XX - x) / rx, (YY - y) / ry; m = np.hypot(u, v) < 1 + bosse * np.sin(a * 5 + g)
        if coupe is not None: m &= coupe
        return self.poser(m, r, t + k * (.45 * u - .9 * v))
    def tige(self, pts, r, t=2.5, bord=True):
        """Membre ou tige : (x, y, rayon) successifs."""
        m = np.zeros((N, N), bool); cx = np.zeros((N, N)); best = np.full((N, N), 9.)
        for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
            d2 = (xb - xa) ** 2 + (yb - ya) ** 2 or 1; q = np.clip(((XX - xa) * (xb - xa) + (YY - ya) * (yb - ya)) / d2, 0, 1); px, py, ra_ = xa + q * (xb - xa), ya + q * (yb - ya), ra + (rb - ra) * q
            d = np.hypot(XX - px, YY - py) / np.maximum(.5, ra_); z = d < 1; m |= z; w = z & (d < best); cx[w] = ((XX - px) / np.maximum(1, ra_) * .7 - (YY - py) / np.maximum(1, ra_) * .5)[w]; best[w] = d[w]
        return self.poser(m, r, t + 1.2 * cx, bord)
    def pt(self, x, y, c, w=1, h=1):
        x, y = round(x), round(y)
        if 0 <= x < N and 0 <= y < N: self.p[y:y + h, x:x + w, :3] = c; self.p[y:y + h, x:x + w, 3] = 255
    def image(self): return Image.fromarray(np.uint8(np.clip(self.p, 0, 255)), 'RGBA')


def souffle(n): return (0, 0, -1, -1, -1, -1, 0, 0)[n % 8]
def spores(d, n, l, r, g=0):
    """Quelques spores qui montent et s'éteignent."""
    a = random.Random(g)
    for i in range(l[4]):
        q = (a.random() + n / 16) % 1; x = l[0] + a.uniform(0, l[2]) + 2 * math.sin(q * 6 + i); y = l[1] - q * l[3]
        if q < .85: d.pt(x, y, r[-1 if q < .3 else -2])


def petit(n=0, robe='humus', geste=None):
    """1. Le Chapelin : jeune Sporien, chapeau de cèpe, corps rond, collerette de feuilles. Il serre un gland contre lui."""
    CEPE, PIED, MOUSSE = ROBES[robe]
    d = Dessin(); s = souffle(n); f = 2 * math.pi * n / 16
    for x, k in ((22, -1), (28, 0), (35, 0), (41, 1)): d.tige([(27 + (x > 30) * 8, 55, 3.4), (x, 59, 2.2), (x + 2 * k, 61, 1)], PIED, 2)                         # pieds en racines
    d.boule(31, 48 + s * .5, 11.5, 12, PIED, 2.9, 1.0, bosse=.02); m = d.p[..., 3] > 0
    for x, y, l in ((23, 48, 6), (25, 53, 4), (36, 55, 4), (40, 50, 5)):                                  # stries du pied
        for j in range(l): d.pt(x, y + j, PIED[2])
    for i, (x, y, t) in enumerate(((20, 43, -.5), (25, 45, -.2), (38, 45, .2), (43, 43, .5), (31, 46, 0))):  # collerette de feuilles de chêne
        d.boule(x, y + s, 4.4, 3.4, MOUSSE, 2.2 + (i % 2) * .7, 1.2, bosse=.18, g=i); [d.pt(x - 2 + j, y + s + 1 + (j > 2), MOUSSE[1]) for j in range(4)]
    # le visage, dans l'ombre du chapeau
    d.poser((np.hypot((XX - 34) / 9, (YY - 39 - s) / 6.4) < 1), PIED, 3.2 - .10 * np.abs(XX - 35) - .5 * (YY < 37 + s)); clos = n in (11,)
    for x, w in ((32, 3), (39, 2)):
        if clos: d.pt(x, 41 + s, NUIT, w)
        else: d.pt(x, 37 + s, NUIT, w, 5); d.pt(x + w - 1, 38 + s, R('fffdf0')[0], 1, 2); d.pt(x, 41 + s, CEPE[2], w)
    d.pt(29, 42 + s, R('e8a088')[0], 2); d.pt(42, 42 + s, R('e8a088')[0])
    # le chapeau : lamelles, bourrelet, peau luisante, mousse, un petit frère qui pousse dessus
    q = 1.2 * math.sin(f); bo = (np.hypot((XX - 32) / 20, (YY - 30 - s) / 6.4) < 1) & (YY > 29 + s); d.poser(bo, LAME, 1 + ((XX.astype(int) + (YY > 33 + s)) % 3 != 0)); d.p[bo & (YY > 34.6 + s), :3] = LAME[0]
    ch = d.boule(32, 31 + s, 21, 19, CEPE, 2.9, 1.7, coupe=YY < 32 + s + 1.5 * np.cos((XX - 32) / 7), bosse=.015, g=1)
    b = ch & (YY > 29.4 + s); d.p[b & ~(np.abs(XX - 32) > 19.4), :3] = CEPE[4]
    for x, y, w in ((38, 16, 6), (41, 18, 5), (44, 20, 3)): d.pt(x, y + s, CEPE[5], w)                      # reflet
    for x, y, r_ in ((19, 23, 2), (26, 27, 1.6), (33, 24, 2.2), (46, 26, 1.5), (24, 17, 1.4)): z = ch & (np.hypot(XX - x, (YY - y - s) * 1.3) < r_); d.p[z, :3] = PIED[3]; d.p[z & (YY > y + s), :3] = PIED[2]
    z = ch & (np.hypot((XX - 20) / 8, (YY - 17 - s) / 4) < 1 + .2 * np.sin(XX * 2)); d.p[z, :3] = MOUSSE[2]; d.p[z & ((XX * 3 + YY * 5).astype(int) % 4 == 0), :3] = MOUSSE[3]; d.p[z & (YY > 18.6 + s), :3] = MOUSSE[1]
    d.tige([(24, 14 + s, 1.6), (22 + q * .4, 9 + s, 1.4)], PIED, 3); d.boule(22 + q * .4, 8 + s, 4.4, 3.6, CEPE, 3.2, 1.3, coupe=YY < 9.6 + s)
    # les bras courts et le gland ; geste : 'sol' (une main à plat par terre), 'offre' (il tend son gland), 'vide' (mains libres)
    if geste:
        gl = {'sol': (28, 50), 'offre': (49, 48)}.get(geste)
        if gl: gx, gy = gl; d.boule(gx, gy + s, 3.2, 3.6, MORILLE, 3, 1.2); d.poser((np.abs(XX - gx) < 4) & (YY > gy - 5 + s) & (YY < gy - 1.5 + s), ECORCE, 2 + ((XX + YY).astype(int) % 2)); d.pt(gx, gy - 6 + s, ECORCE[1], 1, 2)
        d.tige([(24, 46 + s, 2.2), (27, 52 + s, 1.9), (32, 52 + s, 1.7)] if geste != 'offre' else [(26, 46 + s, 2.1), (37, 51 + s, 1.9), (47, 51 + s, 1.8)], PIED, 2.9)
        d.tige({'sol': [(43, 46 + s, 1.9), (48, 53 + s, 1.8), (51, 60, 1.9)], 'offre': [(43, 46 + s, 1.8), (48, 51 + s, 1.6), (52, 49 + s, 1.5)], 'vide': [(43, 46 + s, 1.8), (47, 51 + s, 1.6), (45, 55 + s, 1.6)]}[geste], PIED, 2.6); spores(d, n, (14, 26, 36, 22, 4), CEPE, 3); return d.image()
    d.boule(39, 50 + s, 3.2, 3.6, MORILLE, 3, 1.2); d.poser((np.abs(XX - 39) < 4) & (YY > 45 + s) & (YY < 48.5 + s), ECORCE, 2 + ((XX + YY).astype(int) % 2)); d.pt(39, 44 + s, ECORCE[1], 1, 2)
    d.tige([(24, 46 + s, 2.2), (28, 51 + s, 1.9), (36, 52 + s, 1.8)], PIED, 2.9); d.tige([(43, 46 + s, 1.8), (44, 50 + s, 1.6), (41, 52 + s, 1.5)], PIED, 2.6)
    spores(d, n, (14, 26, 36, 22, 4), CEPE, 3); return d.image()


def veilleur(n=0):
    """2. Le Veilleur : l'ancien. Tête de morille, barbe de lichen, étagères de polypores aux épaules, racine noueuse pour bâton."""
    d = Dessin(); s = souffle(n); f = 2 * math.pi * n / 16
    for x0, x1, k in ((27, 20, 0), (30, 27, 1), (35, 38, 0), (37, 45, 1)): d.tige([(x0, 52, 3), (x1, 58, 2), (x1 + (x1 - 31) * .25, 61, 1)], ECORCE, 2)
    d.tige([(24, 30 + s, 2.4), (19, 38 + s, 2), (20, 45 + s, 1.6)], ECORCE, 2); [d.tige([(20, 45 + s, 1.2), (20 + a, 50 + s, .8)], ECORCE, 2) for a in (-2, 0, 2)]                                                                            # bras arrière, doigts en racines
    d.tige([(31, 28 + s, 5.5), (32, 38 + s * .5, 5.5), (32, 47, 7.5), (32, 53, 8)], ECORCE, 2.6)
    for x, y, l in ((28, 34, 9), (31, 42, 9), (35, 36, 8), (37, 47, 6), (26, 47, 5)): [d.pt(x + (j % 5 == 2), y + j, ECORCE[1]) for j in range(l)]
    for i in range(9):                                       # un manteau de mousse qui pend
        x = 23 + i * 2.3; l = 7 + (i * 5) % 7; v = .8 * math.sin(f + i); d.tige([(x, 43, 1.8), (x - .5 + v * .3, 43 + l * .6, 1.6), (x - 1 + v, 44 + l, .7)], MOUSSE, 1.8 + (i % 3) * .6)
    for x, y, w, h in ((24, 40, 8, 3), (23, 34, 8.6, 3.2), (24, 28, 7.4, 3)):                                 # polypores en étagères, du plus bas au plus haut
        z = d.boule(x - 2, y + s, w, h, POLY, 3, 1, coupe=YY < y + s + 1.6); d.p[z & (YY > y + s), :3] = POLY[4]; z2 = z & (np.abs(np.hypot((XX - x + 2) / w, (YY - y - s) / h) - .62) < .12); d.p[z2, :3] = POLY[1]
    d.boule(42, 31 + s, 6, 2.8, POLY, 3.2, 1, coupe=YY < 32.6 + s); d.p[(d.p[..., 3] > 0) & (np.abs(XX - 42) < 4.5) & (np.abs(YY - 31 - s) < .6), :3] = POLY[4]
    # la tête : une morille haute, alvéoles, et le visage en creux dessous
    d.poser(np.hypot((XX - 34) / 7.4, (YY - 24 - s) / 6) < 1, ECORCE, 3.4 - .12 * np.abs(XX - 37)); d.p[(np.hypot((XX - 35) / 6, (YY - 21 - s) / 3) < 1), :3] = ECORCE[1]
    for x, w in ((34, 3), (39, 2)):
        if n == 12: d.pt(x, 24 + s, ECORCE[0], w)
        else: d.pt(x, 23 + s, AMBRE[1], w, 2); d.pt(x + w - 2, 23 + s, AMBRE[3], 1); d.pt(x, 22 + s, NUIT, w); d.pt(x, 25 + s, ECORCE[1], w)
    d.tige([(41, 26 + s, 1.5), (43, 27.5 + s, .8)], ECORCE, 3, False)
    for i, (x, l) in enumerate(((29, 11), (31, 15), (33, 18), (35, 20), (37, 17), (39, 13), (41, 8))): v = math.sin(f + i * .6); d.tige([(x, 28 + s, 1.6), (x + .4 + v * .4, 28 + l * .6 + s, 1.5), (x + v, 28 + l + s, .7)], LICHEN, 2.3 + (i % 3) * .55, bord=False)
    co = (YY > 1 + s) & (YY < 21.5 + s); la = 10.4 * np.sqrt(np.clip((YY - 1 - s) / 14, 0, 1)) - 1.6 * np.clip((YY - 16 - s) / 6, 0, 1); dx = XX - 33 + (YY - 12) * .10; m = co & (np.abs(dx) < la)
    g = np.array([(33 - 9 + i * 4.4 + (j % 2) * 2.2 - (j * 3.7 - 9) * .10, 3.4 + j * 3.7 + s) for j in range(6) for i in range(6)]); e = np.sort(np.hypot((XX[..., None] - g[:, 0]), (YY[..., None] - g[:, 1]) * 1.1), -1); creux = e[..., 1] - e[..., 0] > 1.5
    d.poser(m, MORILLE, 3.3 + 1.1 * dx / 10 - .5 * (YY - 10) / 10 - 2.0 * creux)
    # bras avant et bâton de racine où luit une goutte d'ambre
    d.tige([(51, 9, 1.6), (49, 20, 1.8), (51, 34, 1.6), (50, 48, 1.8), (51, 61, 1.3)], ECORCE, 2.8); d.tige([(51, 12, 1.4), (47, 7, 1.2), (49, 2, 1)], ECORCE, 2.6); d.tige([(51, 12, 1.4), (56, 8, 1.2), (54, 2.5, 1)], ECORCE, 3)
    k = .5 + .5 * math.sin(f); d.boule(51.5, 6.5, 2.7, 3, AMBRE, 1.8 + .6 * k, .8); d.pt(52, 5, AMBRE[3], 1, 2)
    d.tige([(39, 34 + s, 2.3), (43, 41 + s, 2), (49, 37 + s, 1.6)], ECORCE, 3); [d.tige([(48, 37 + s + a, .9), (52, 36 + s + a * 1.4, .8)], ECORCE, 3.2) for a in (-2, 0, 2)]
    spores(d, n, (20, 20, 26, 20, 4), MORILLE, 5); return d.image()


def colonie(n=0):
    """3. La Colonie : pas un être mais des centaines, tissés ensemble. Fils blancs, pierres prises dedans, bouquet de chapeaux bleus."""
    d = Dessin(); s = souffle(n); f = 2 * math.pi * n / 16; r = random.Random(8)
    for x0, x1 in ((25, 18), (28, 25), (31, 31), (35, 38), (38, 46)): d.tige([(x0, 48, 2.6), ((x0 + x1) / 2, 55, 1.8), (x1, 60, 1.2), (x1 + (x1 - 31) * .3, 61.5, .7)], FIL, 1.8 + (x0 % 2) * .5)
    d.tige([(26, 29 + s, 2.6), (18, 36 + s, 2.1), (16, 45 + s, 1.4)], FIL, 1.9)
    co = d.poser(np.hypot((XX - 32) / (11 - 2.2 * np.sin((YY - 30) / 6)), (YY - 39 - s * .5) / 14) < 1, FIL, 2.1 + .8 * (XX - 32) / 10 - .5 * (YY - 38) / 12)
    for i in range(26):                                     # le tissage des fils
        x, y, a = r.uniform(22, 42), r.uniform(26, 40), r.uniform(-.5, .5); c = FIL[r.choice((1, 1, 3, 4, 4))]
        for j in range(r.randrange(7, 15)):
            X, Y = x + a * j + 1.2 * math.sin(j * .5 + i), y + j + s
            if 0 <= round(X) < N and round(Y) < N and co[round(Y), round(X)]: d.pt(X, Y, c)
    for x, y, a, b in ((26, 34, 3.6, 2.8), (37, 46, 4, 3), (28, 48, 2.8, 2.2)): d.boule(x, y + s * .5, a, b, PIERRE, 2, 1)                      # des pierres qu'elle garde en elle
    k = .5 + .5 * math.sin(f); d.boule(34.5, 38 + s * .5, 4.6, 5.6, BLEU, 1, .3)
    for q, c in ((3.6, LUEUR[0]), (2.7 + .4 * k, LUEUR[1]), (1.5 + .5 * k, LUEUR[2]), (.8, LUEUR[3])): d.p[np.abs(XX - 34.5) / .8 + np.abs(YY - 38 - round(s * .5)) / 1.15 < q * 1.15, :3] = c
    [d.tige([(x, 32 + s, .8), (x + 1, 38 + s, .7), (x - .5, 44 + s, .8)], FIL, 3.4, False) for x in (31, 38)]
    d.tige([(39, 30 + s, 2.6), (47, 34 + s, 2.1), (51, 42 + s, 1.5)], FIL, 2.6)
    for x, y in ((14, 49), (17, 50), (20, 48), (49, 46), (52, 47), (54, 44)): bx, by = (17, 44) if x < 30 else (51, 41); d.tige([(bx, by + s, 1), (x, y + s, .8)], FIL, 3, False); d.pt(x - 1, y - 1 + s, BLEU[3], 3); d.pt(x - 1, y + s, BLEU[1], 3); d.pt(x, y - 2 + s, BLEU[2])
    # le bouquet qui sert de tête : chaque chapeau se penche à son tour
    l = ((20, 21, 5, 4), (45, 20, 5, 4), (25, 14, 6, 5), (41, 13, 6, 5.4), (33, 8, 7, 6.4), (29, 22, 5.6, 4.6), (38, 23, 6.4, 5))
    for i, (x, y, a, b) in enumerate(l): v = 1.1 * math.sin(f + i * .9); d.tige([(32 + (x - 32) * .4, 30 + s, 1.7), (x + v * .5, y + 4 + s, 1.4)], FIL, 2.8)
    for i, (x, y, a, b) in enumerate(l):
        v = 1.1 * math.sin(f + i * .9); X, Y = x + v, y + s; z = d.boule(X, Y + 1, a, b + 1, BLEU, 2.5 + .3 * (i % 2), 1.6, coupe=YY < Y + 2.2); d.p[z & (YY > Y + .8), :3] = BLEU[4]; d.pt(X + a * .35, Y - b * .45, BLEU[4], 2); d.pt(X - a * .4, Y - b * .1, BLEU[3])
    d.poser(np.hypot((XX - 34.5) / 8.6, (YY - 30 - s) / 3.4) < 1, BLEU, 1, False)
    for i, (x, y) in enumerate(((29, 29), (34, 30), (39, 29))):                                             # trois lueurs pour regard, qui s'éteignent l'une après l'autre
        if n not in (4 + 2 * i, 5 + 2 * i): d.pt(x, y + s, LUEUR[2], 2, 2); d.pt(x + 1, y + s, LUEUR[3])
        else: d.pt(x, y + 1 + s, LUEUR[0], 2)
    spores(d, n, (14, 24, 38, 22, 6), LUEUR, 7); return d.image()


def reduit(im, k=TAILLES['adulte']):
    """La taille réelle du jeune à côté d'Elodie (38 px de haut) : un pixel sur quatre retiré, sans flou."""
    a = np.array(im); i = np.minimum(N - 1, ((np.arange(int(N * k)) + .5) / k).astype(int)); return Image.fromarray(a[i][:, i], 'RGBA')


ALLURES = {'petit': petit, 'veilleur': veilleur, 'colonie': colonie}
if __name__ == '__main__':
    for nom, f in ALLURES.items():
        f(0).save(f'{sys.argv[1]}/sporien-{nom}.png'); a = Image.new('RGBA', (16 * N, N)); [a.paste(f(n), (n * N, 0)) for n in range(16)]; a.save(f'{sys.argv[1]}/sporien-{nom}-attente.png')
