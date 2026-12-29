"""Le vieux pin de la crête : tronc vrillé par le vent, écorce en plaques, racines agrippées à la roche, aiguilles en touffes.
`pin(n, soir)` donne l'image n (0 à 15) sur fond transparent : le bout des branches bouge un peu. Mêmes repères que crete.py."""
import math, random
import numpy as np
from camp import D, rampe, X0, Y0, L, H, SX, SY
ECORCE = np.array(rampe('1c1220 3a2430 5c3a38 86563e b07c50 d8a870'), float)
AIGUILLES = np.array(rampe('0a1e2a 10303a 1a4a42 2e6a4a 54904e 90b858'), float)
HERBE = np.array(D.HERBE, float)
BOIS_MORT = np.array(rampe('2c2430 54464c 84747a b4a49c dcd0bc d8d0c0'), float)
# points (x, y, largeur) : le tronc, puis les branches de l'arrière vers l'avant
TRONC = ((369, 172, 17), (368, 166, 14.5), (366, 156, 12.5), (371, 143, 12), (375, 131, 11), (370, 118, 10), (358, 107, 9), (348, 96, 7), (345, 84, 5), (338, 74, 3))
BRANCHES = (((372, 128, 7), (386, 119, 5.5), (396, 108, 4), (412, 103, 2.5), (424, 98, 1.5)), ((390, 116, 4), (394, 100, 3), (390, 88, 2)),
            ((357, 107, 6), (340, 107, 5), (324, 101, 3.5), (306, 102, 2.2), (292, 98, 1.4)), ((347, 94, 4), (332, 88, 3), (314, 84, 2), (302, 80, 1.2)),
            ((350, 98, 4.5), (364, 88, 3.5), (374, 77, 2.4), (384, 72, 1.4)), ((324, 101, 2.6), (314, 93, 1.6)))
RACINES = (((367, 164, 9), (358, 172, 7), (347, 175, 4), (337, 180, 1.4)), ((373, 164, 9), (384, 173, 7), (396, 175, 4), (406, 180, 1.4)), ((366, 167, 9), (361, 176, 6), (352, 183, 2)),
           ((371, 167, 9), (376, 177, 6), (386, 183, 2)), ((369, 168, 8), (368, 178, 4), (370, 184, 1.4)))
MORTE = (((369, 146, 5), (358, 139, 3.6), (349, 139, 2.6), (341, 133, 1.6), (337, 126, 1)), ((349, 139, 2), (343, 143, 1)))
# masses d'aiguilles : centre, demi-largeur, demi-hauteur, profondeur (0 derrière, 1 devant)
MASSES = ((392, 84, 21, 9, 0), (356, 74, 19, 9, 0), (418, 95, 19, 8, .5), (380, 68, 18, 8, .6), (301, 78, 19, 7, .5), (332, 70, 20, 9, .7), (398, 104, 13, 6, .8), (326, 85, 16, 6, .8), (293, 97, 20, 7.5, 1), (317, 95, 15, 6.5, 1))


def _courbe(p, pas=.35):
    """Courbe lisse passant par les points, avec sa largeur."""
    p = np.array(p, float); q = np.vstack((2 * p[0] - p[1], p, 2 * p[-1] - p[-2])); s = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for t in np.arange(0, 1, pas / max(1, np.hypot(*(c - b)[:2]))): s.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3))
    return np.array(s + [q[-2]])


def _bois(a, o, pts, pal, graine):
    """Un tronçon de bois rond : lumière à droite, écorce qui tourne avec le fil du bois."""
    c = _courbe(pts); long = np.concatenate(([0], np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T)))); tan = np.gradient(c[:, :2], axis=0); tan /= np.maximum(np.hypot(*tan.T)[:, None], 1e-6)
    x0, y0 = np.floor(c[:, :2].min(0) - 13).astype(int); x1, y1 = np.ceil(c[:, :2].max(0) + 13).astype(int)
    for y in range(y0, y1):
        for x in range(x0, x1):
            X, Y = x + X0, y + Y0
            if not (0 <= X < L and 0 <= Y < H): continue
            e = np.hypot(c[:, 0] - x, c[:, 1] - y) - c[:, 2] / 2; i = int(e.argmin())
            if e[i] > .1: continue
            w = max(.8, c[i, 2] / 2); nx, ny = -tan[i, 1], tan[i, 0]; u = ((x - c[i, 0]) * nx + (y - c[i, 1]) * ny) / w; l = long[i]
            jour = ((x - c[i, 0]) * .85 - (y - c[i, 1]) * .5) / w; v = 2.35 + 1.55 * jour
            if w > 2.4:                                     # plaques d'écorce, séparées par des sillons qui s'enroulent
                f = u * 2.3 + l * .085 + .5 * math.sin(l * .21 + graine); g = f % 1; z = math.floor(f); h = (l * .13 + z * .37 + .12 * math.sin(l + z)) % 1
                v += -1.3 if g < .2 else .55 if g > .72 else 0
                if h < .10 and g > .45: v -= .8
            a[Y, X] = pal[int(np.clip(round(v), 0 if w > 1.4 else 1, 5))]; o[Y, X] = True
    return c


def _touffe(a, o, x, y, R, ton, r):
    """Une touffe d'aiguilles en éventail, plus claire au bout."""
    for i in range(13):
        g = math.pi * (1.10 - 1.20 * i / 12) + r.uniform(-.1, .1); l = R * r.uniform(.75, 1.12) * (.72 + .28 * abs(math.cos(g)))
        for j in range(int(l * 1.6) + 1):
            q = j / 1.6; X, Y = round(x + q * math.cos(g)) + X0, round(y - q * math.sin(g) * .82) + Y0
            if 0 <= X < L and 0 <= Y < H: a[Y, X] = AIGUILLES[int(np.clip(round(ton + (.9 if q > l * .62 else -.5 if q < l * .25 else 0) + .45 * math.cos(g)), 0, 5))]; o[Y, X] = True


def _masse(a, o, m, n, graine):
    cx, cy, rx, ry, pr = m; r = random.Random(graine); f = 2 * math.pi * n / 16
    t = [(u, v, r.uniform(-.35, .35)) for u, v in ((r.uniform(-1, 1), r.uniform(-1, 1)) for _ in range(int(rx * ry * .75))) if u * u + (v if v < 0 else v * 1.5) ** 2 < 1]
    for u, v, e in sorted(t, key=lambda q: -q[1]):              # du dessous, sombre, vers le dessus, éclairé
        s = (.9 if abs(u) > .45 else .35) * math.sin(f - cx / 40 - u) ; _touffe(a, o, cx + u * rx * .86 + s, cy + v * ry * .78 + 2.2 * u * u, r.uniform(3.6, 5.2), 1.75 - 1.9 * v + .55 * u + e + .5 * (pr - .7), r)


_bois_fixe = {}
def pin(n=0):
    """Couleurs (H, L, 3) et masque de l'arbre."""
    if not _bois_fixe:
        a = np.zeros((H, L, 3)); o = np.zeros((H, L), bool); herbe = np.zeros((H, L), bool)
        for i, b in enumerate(BRANCHES): _bois(a, o, b, ECORCE, i)
        for b in MORTE: _bois(a, o, b, BOIS_MORT, 2)
        _bois(a, o, TRONC, ECORCE, 1)
        for i, b in enumerate(RACINES): _bois(a, o, b, ECORCE, i + 3)
        r = random.Random(5)
        for i in range(34):                                 # l'herbe remonte entre les racines
            x, y = r.uniform(342, 402), 0; y = 178 + 3.5 * math.cos((x - 370) / 18) + r.uniform(-1, 1)
            for j in range(r.randrange(2, 5)): X, Y = round(x + j * .35 * r.choice((-1, 1))) + X0, round(y - j) + Y0; a[Y, X] = HERBE[1 + min(j, 2)]; o[Y, X] = True; herbe[Y, X] = True
        for x, y, w, h in ((371, 137, 1.7, 2.6),):       # deux nœuds du bois
            d = np.hypot((SX - x) / w, (SY - y) / h); a[(d < 1.8) & o] = ECORCE[4]; a[(d < 1) & o] = ECORCE[0]
        _bois_fixe['b'] = a, o, herbe
    b, ob, herbe = _bois_fixe['b']; a = np.zeros_like(b); o = np.zeros_like(ob)
    for i, m in enumerate(MASSES):
        if m[4] < .3: _masse(a, o, m, n, i)
    a[ob] = b[ob]; o |= ob
    for i, m in enumerate(MASSES):
        if m[4] >= .3: _masse(a, o, m, n, i)
    v = np.zeros_like(o); v[1:] |= o[:-1]; v[:-1] |= o[1:]; v[:, 1:] |= o[:, :-1]; v[:, :-1] |= o[:, 1:]; v &= ~o & ~np.roll(herbe, 1, 1) & ~np.roll(herbe, -1, 1) & ~np.roll(herbe, 1, 0) & ~np.roll(herbe, -1, 0)     # contour teinté selon la matière
    vert = np.roll(ob, 1, 0) | np.roll(ob, -1, 0) | np.roll(ob, 1, 1) | np.roll(ob, -1, 1); a[v] = AIGUILLES[0]; a[v & vert] = ECORCE[0]; return a, o | v
