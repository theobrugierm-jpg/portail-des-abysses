"""Gros plan du gué (chapitre 2, scène 2, baume gardé) : la main de Lisa. Une ligne noire part de la paume et monte vers le poignet.
Décor de 560 x 308, scène de 320 x 180 en (120, 24). main(u, n) : u de 0 à 1 = avancée de la ligne ; n = image de la boucle (0 à 15).
Usage : python3 main_lisa.py dossier"""
import math, os, random, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'loup'))
import pinceau
from pinceau import Toile, rampe, hx, meches
L, H, X0, Y0 = 560, 308, 120, 24
yy, xx = np.mgrid[0:H, 0:L].astype(float)
PEAU = rampe('3a1c20 9c5a48 c88464 e8ac84 f8ccA4 ffe6c8'.lower()); PEAU2 = rampe('32181e 8c4c40 b87458 dc9c78 f0c098 fcdcbc')
CUIR = rampe('1c1014 3c2420 5c3a2c 7e543c a07450 c49a70'); LIN = rampe('10241c 1c4430 2c6440 448450 6ca864 a4cc84'); CUIR2 = rampe('20120f 4a2a1c 6e4228 905c38 b47e50 d4a878')
EAU = np.array([hx(c) for c in '0c2c40 123c54 1c5870 2c7c92 48a4b0 7cccc8 b8ece0 f8fffa'.split()], float); GAL = np.array([hx(c) for c in '2c3440 44505c 647078 8c9490 b0b0a0'.split()], float)
MAL = [hx(c) for c in '060410 120a22 2c1650 5a2c9c 9c64e4 e0c0ff'.split()]
NOIR = hx('1c0e14')
C = (212 + X0, 92 + Y0); d_ = np.array((-.95, -.312)); n_ = np.array((.312, -.95)); W = lambda u, v: (C[0] + u * d_[0] + v * n_[0], C[1] + u * d_[1] + v * n_[1])


def capsule(pts):
    m = np.zeros((H, L), bool)
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        q = (xb - xa) ** 2 + (yb - ya) ** 2 or 1; u = np.clip(((xx - xa) * (xb - xa) + (yy - ya) * (yb - ya)) / q, 0, 1); m |= np.hypot(xx - xa - u * (xb - xa), yy - ya - u * (yb - ya)) <= ra + (rb - ra) * u
    return m
O = lambda *q: capsule([(*W(u, v), r) for u, v, r in q])
def bruit(g, sx, sy): b = nd.gaussian_filter(np.random.default_rng(g).normal(size=(H, L)), (sy, sx), mode='wrap'); return b / b.std()


_f = {}
def fond():
    """Le lit de la rivière, sous vingt centimètres d'eau claire : des galets en vrac."""
    r = random.Random(3); a = np.zeros((H, L, 3)); a[:] = GAL[0]
    for i in range(420):
        x, y, w = r.uniform(-10, L + 10), r.uniform(-10, H + 10), r.uniform(9, 27); h = w * r.uniform(.55, .8); g = np.arctan2(yy - y, xx - x); d = np.hypot((xx - x) / w, (yy - y) / h) + .06 * np.sin(g * 3 + i); s = (np.hypot((xx - x - 3) / w, (yy - y - 4) / h) < 1.06); a[s] *= .6
        m = d < 1; v = 2.1 + r.uniform(-.7, .7) - .9 * (yy - y) / h - .5 * (xx - x) / w - .9 * (d > .88); t = np.array([r.uniform(.9, 1.1), 1, r.uniform(.88, 1.06)]); a[m] = (GAL[np.clip(np.round(v), 0, 4).astype(int)] * t)[m]
    return a


def eau(n):
    """L'eau par-dessus : une teinte, un réseau de lumière qui ondule."""
    a = _f.setdefault('fond', fond()) if 'fond' in _f else _f.setdefault('fond', fond()); t = 2 * math.pi * n / 16
    dx = np.round(1.6 * np.sin(yy / 9 + t) + 1.1 * np.sin(yy / 4.3 - t)).astype(int); a = a[yy.astype(int), np.clip(xx.astype(int) + dx, 0, L - 1)] * np.array([.42, .62, .66]) + EAU[2] * .42
    v = np.sin(xx / 17 + 2.1 * np.sin(yy / 15 + t) + t) + np.sin(yy / 11 + 2.3 * np.sin(xx / 21 - t)) + .8 * np.sin((xx + yy) / 13 + 1.7 * np.sin((xx - yy) / 19 + t)); k = np.abs(v) < .12; a[k] = a[k] * .7 + EAU[5] * .3; k = np.abs(v) < .045; a[k] = a[k] * .4 + EAU[5] * .6
    return a * np.clip(1.06 - .5 * np.hypot((xx - 290) / 330, (yy - 110) / 220) ** 2, .4, 1)[..., None]


def mains():
    """Les deux mains, dessinées une fois (mains_lisa.png, version choisie par Théo le 28/12) : Elodie soutient, Lisa montre."""
    t = Toile(L, H); im = np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mains_lisa.png')))
    t.px[:] = im[..., :3]; t.op[:] = im[..., 3] > 0; return t


LIGNE = [(40, -3), (34, 1), (29, -2), (23, 3), (17, 0), (11, 4), (5, 0), (-1, 5), (-7, 1), (-13, 5), (-18, 0), (-24, 4), (-31, 0)]
BR = ((2, ((29, -2), (25, -8), (19, -11), (15, -17))), (4, ((17, 0), (15, 7), (10, 11), (9, 17))), (1, ((34, 0), (39, 7), (46, 9), (50, 15))), (0, ((40, -3), (46, -8), (53, -8), (60, -9))), (7, ((-1, 4), (-5, 10), (-11, 11), (-15, 15))), (9, ((-13, 4), (-17, -4), (-23, -6), (-27, -11))), (0, ((40, -3), (42, -13), (38, -20))))
def fil(q):
    """Points serrés le long d'une ligne brisée, un peu tremblés."""
    p = []
    for (a, b), (c, e) in zip(q, q[1:]): p += [W(a + (c - a) * i / 9, b + (e - b) * i / 9 + .7 * math.sin((len(p) + i) * .8)) for i in range(9)]
    return p


def main(u=1., n=0):
    a = eau(n); t = _f.get('m') or _f.setdefault('m', mains()); om = np.zeros((H, L), bool); om[16:, 8:] = t.op[:-16, :-8]; om &= ~t.op; a[om] = a[om] * .5; a[t.op] = t.px[t.op].astype(float); peau = t.op
    p = fil(LIGNE); k = int(len(p) * lis(u)); o = np.zeros((H, L), bool)
    for x, y in p[:k]: o[round(y), round(x)] = True
    if k:                                                    # la peau pâlit et bleuit autour
        d = nd.distance_transform_edt(~o); z = (d < 9 + 2 * bruit_()) & peau; g = a[z] @ np.array([.3, .59, .11]); a[z] = a[z] * .55 + g[:, None] * np.array([.78, .74, .98]) * .45; z = (d < 4.5 + bruit_()) & peau; g = a[z] @ np.array([.3, .59, .11]); a[z] = a[z] * .4 + g[:, None] * np.array([.62, .54, .86]) * .6
    c = W(40, -3); r_ = 7.5 * min(1, u * 4); g = np.arctan2(yy - c[1], xx - c[0]); d = np.hypot(xx - c[0], yy - c[1]) + 2.2 * np.sin(g * 5 + 1) + 1.4 * np.sin(g * 9); a[d < r_] = MAL[1]; a[d < r_ - 3] = MAL[0]        # là où elle a touché la bête
    def noir(q, w, i0):
        for i, (x, y) in enumerate(q):
            e = max(1, round(w * (1 - .55 * i / max(1, len(p))) + .5 * math.sin(i * .7))); x, y = round(x), round(y); a[y - e // 2:y - e // 2 + e, x - e // 2:x - e // 2 + e] = MAL[0]
        for i, (x, y) in enumerate(q):
            s = (i + i0 - 3 * n) % 48
            if s < 7: a[round(y), round(x)] = MAL[4 if s in (2, 3, 4) else 3]                                                                          # une lueur remonte vers le poignet
            elif i % 3 == 0: a[round(y) - 1, round(x)] = MAL[2]
    for i, q in BR:
        f = fil(q); m = int(len(f) * min(1, max(0, (k - i * 9 - 6) / 26))); noir(f[:m], 2, i * 9)
    noir(p[:k], 5.6, 0)
    if k and u < 1: x, y = p[k - 1]; [a.__setitem__((round(y + j), round(x + i)), MAL[5]) for i in (0, 1) for j in (0, 1)]
    return np.uint8(np.clip(a, 0, 255))
lis = lambda u: max(0, min(1, u))
def bruit_(): return _f['b'] if 'b' in _f else _f.setdefault('b', bruit(8, 2, 2))


if __name__ == '__main__': Image.fromarray(main(1., 0)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/main.png')
