"""Elodie et Lisa face au grand loup brun : clairière de hêtres, image fixe de 320x180, héroïnes à l'échelle de leurs sprites.
Écrit la scène (x1 et x4) et les trois sprites détourés. Usage : python3 scene_loup.py dossier_de_sortie"""
import math, os, random, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from pinceau import Toile, rampe, hx
from loup import loup, NOIR
import heroines

L, H, LISIERE = 320, 180, 62
yy, xx = np.mgrid[0:H, 0:L]
HERBE = rampe('16403c 1f5a42 2f7a40 519a42 7dba4a b0d862')
TERRE = rampe('3e2620 60402e 805a3c a07a50 bc986a d8bc8c')
ROCHE = rampe('20262e 3c4850 5c6c70 84948e aebaa6 d6dcc0')
MOUSSE = rampe('14342c 1f5236 34743a 5a983e 8cbc4c b8dc6a')
ECORCE = rampe('141c28 243240 364850 50666a 74887e 9caa94')
FEUILLE = rampe('0e2a30 164038 20583e 327644 56984a 8cc05a')


def bruit(g, sx, sy):
    b = nd.gaussian_filter(np.random.default_rng(g).normal(size=(H, L)), (sy, sx), mode='wrap'); return b / b.std()


def fond(t):
    """Sous-bois dans la brume : trois rangs de troncs, du plus clair au plus sombre."""
    ciel = rampe('9ad4c0 7cc0b4 5ca6a4 428a90 306e7a 245864')
    k = np.clip(np.hypot((xx - 118) / 105, (yy - 40) / 48) * 3.2 + bruit(1, 9, 5) * .22, 0, 5).astype(int); t.px[:] = np.array(ciel, np.uint8)[k]; t.op[:] = True
    r = random.Random(4)
    for rang, (c, n, e, pied) in enumerate((('4c9697', 15, 3, 50), ('2f6c76', 11, 5, 56), ('1e4a56', 8, 7, 62))):
        c = hx(c)
        for i in range(n):
            x = (i + .5) * L / n + r.uniform(-7, 7); w = e * r.uniform(.8, 1.3); d = r.uniform(-4, 4)
            t.aplat([(x + d - w * .4, 0), (x + d + w * .4, 0), (x + w * .5, pied - 8), (x + w, pied + 3), (x - w, pied + 3), (x - w * .5, pied - 8)], c)
            y = r.uniform(12, 34); s = r.choice((-1, 1)); t.trait([(x, y), (x + s * 9, y - 9), (x + s * 13, y - 18)], c, 1 + rang // 2)
    # voûte de feuilles
    for g, bas, c in ((11, 17, FEUILLE[2]), (12, 11, FEUILLE[1]), (13, 5, FEUILLE[0])):
        b = bas + 5 * bruit(g, 5, 200)[0] + 2 * bruit(g + 5, 1.6, 200)[0] + 11 * np.clip((np.abs(np.arange(L) - 135) - 60) / 120, 0, 1); t.px[yy < b] = c


def buisson(t, x, y, w, h, g, r=FEUILLE):
    """Touffes empilées, du fond vers l'avant."""
    a = random.Random(g); P = sorted(((a.uniform(-.8, .8), a.random()) for _ in range(int(w * h / 45) + 4)), key=lambda q: -q[1])
    for u, v in P:
        cx, cy, q = x + u * w, y - v * h * (1 - u * u * .6), a.uniform(4, 7)
        d = np.hypot(xx - cx, (yy - cy) * 1.15) + bruit_fin * 1.1; m = (d < q) & (yy <= y + 2)
        l = -(xx - cx) * .45 - (yy - cy) * .9; ton = np.digitize(l / q + (v - .5) * .7, [-.45, .1, .62]) + 1
        t.px[m] = np.array(r, np.uint8)[np.clip(ton, 0, 5)][m]
        bas = m & (d > q - 1.2) & (l < 0); t.px[bas] = r[0]


def hetre(t, x, y, w, g):
    """Grand tronc du second plan, racines et mousse."""
    c = Toile(L, H); m = c.masque([(x - w * .5, -2), (x + w * .5, -2), (x + w * .5, y - 22), (x + w * .75, y - 7), (x + w * 1.5, y + 2), (x + w * .6, y), (x + w * .2, y + 4), (x - w * .3, y), (x - w * 1.3, y + 3), (x - w * .75, y - 8), (x - w * .5, y - 24)], doux=False)
    v = -(xx - x) / w + .1 * bruit(g, .8, 7) + .1; c.px[m] = np.array(ECORCE, np.uint8)[np.clip(np.digitize(v, [-.3, 0, .22, .42]) + 1, 1, 5)][m]; c.op |= m
    f = m & (bruit(g + 1, 3, 2) * 4 + (yy - y + 16) - (xx - x) * .8 > 0); c.px[f] = np.array(MOUSSE, np.uint8)[np.clip(np.digitize(v, [-.4, -.05, .3]) + 1, 1, 4)][f]
    for q in (.35, .58): Y = int(y * q); c.trait([(x - 3, Y), (x + 1, Y - 1), (x + 4, Y)], ECORCE[1]); c.trait([(x - 2, Y + 1), (x + 3, Y + 1)], ECORCE[4])
    c.contour(ECORCE[0]); t.px[c.op] = c.px[c.op]


def rocher(t, x, y, w, h, g, mousse=True):
    a = random.Random(g); c = Toile(L, H); s = lambda k: a.uniform(-k, k)
    P = [(x - w, y), (x - w * .9, y - h * .5 + s(1)), (x - w * .45, y - h * .95 + s(1)), (x + w * .25, y - h), (x + w * .8, y - h * .6 + s(1)), (x + w, y), (x + w * .5, y + 2), (x - w * .5, y + 2)]
    m = c.aplat(P, ROCHE[2]); c.aplat([P[1], P[2], P[3], (x + w * .3, y - h * .55), (x - w * .5, y - h * .4)], ROCHE[4], dans=m); c.aplat([(x + w * .3, y - h * .55), P[3], P[4], P[5], P[6], (x + w * .2, y)], ROCHE[1], dans=m)
    c.trait([(x - w * .5, y - h * .4), (x - w * .3, y)], ROCHE[1]); c.trait([P[1], P[2], P[3]], ROCHE[5])
    if mousse: f = m & (yy < y - h * .62 + 1.5 * bruit(g, 2, 2)) & (xx > x - w * .4); c.px[f] = MOUSSE[3]; f2 = f & ~np.roll(f, 1, 0); c.px[f2] = MOUSSE[4]
    c.contour(NOIR); t.px[c.op] = c.px[c.op]


def sol(t):
    b = LISIERE + np.round(2 * bruit(21, 6, 300)[0]); m = yy >= b
    # lumière : une large flaque de soleil au milieu, bords à l'ombre des arbres
    v = 3.0 - 1.75 * np.clip(np.hypot((xx - 150) / 190, (yy - 138) / 70) - .35, 0, 2) + .34 * bruit(22, 13, 4) + .16 * bruit(23, 3, 1.2) - 1.1 * (yy < 72 + 3 * bruit(24, 8, 300)[0])
    k = np.clip(np.round(v), 1, 3).astype(int); t.px[m] = np.array(HERBE, np.uint8)[k][m]
    # chemin de terre qui traverse en biais
    cx = 30 + (yy - 176) * -1.9 + 6 * np.sin(yy / 9); w = 24 + (yy - 120) * .22
    d = np.abs(xx - cx + 40) / w + .16 * bruit(25, 5, 2) + .05 * bruit(26, 1.3, 1); p = m & (d < 1) & (yy > 126 + 3 * bruit(27, 6, 2)); terre(t, p)
    p = m & (np.hypot((xx - 268) / 58, (yy - 170) / 13) + .14 * bruit(28, 5, 2) < 1); terre(t, p)
    return k


def terre(t, p):
    p = nd.binary_closing(nd.binary_opening(np.pad(p, 12, mode='edge'), iterations=2), iterations=6)[12:-12, 12:-12]; v = bruit(29, 9, 2.5); t.px[p] = TERRE[3]; t.px[p & (v > .75)] = TERRE[4]; t.px[p & (v < -.9)] = TERRE[2]
    haut = p & ~np.roll(p, 1, 0); t.px[haut] = TERRE[1]; t.px[p & np.roll(haut, 1, 0)] = TERRE[2]; e = nd.binary_dilation(p) & ~p; t.px[e] = HERBE[2]
    TERRES.append(p)


def herbes(t, k, vides):
    a = random.Random(7); nu = np.zeros((H, L), bool)
    for p in TERRES: nu |= p
    def libre(x, y): return 3 < x < L - 9 and not nu[min(H - 1, y), x] and not nu[min(H - 1, y), min(L - 1, x + 6)] and not any(np.hypot((x - X) / R, (y - Y) / S) < 1 for X, Y, R, S in vides)
    for _ in range(230):                                         # touffes : trois brins, par petits groupes
        x, y = a.randrange(4, L - 10), a.randrange(LISIERE + 6, H - 2)
        if not libre(x, y): continue
        n = k[y, x]; c = HERBE[min(5, n + 1)] if a.random() < .62 else HERBE[max(0, n - 1)]
        for j in range(a.choice((1, 2, 3))):
            X = x + j * 4; t.pt(X, y, c); t.pt(X + 1, y + 1, c); t.pt(X + 2, y, c); t.pt(X + 2, y - 1, c) if a.random() < .5 else None
    for _ in range(26):                                          # fleurs par deux ou trois
        x, y = a.randrange(6, L - 12), a.randrange(LISIERE + 14, H - 5)
        if not libre(x, y): continue
        co, ce = a.choice(((hx('f8f0dc'), hx('f0b030')), (hx('f8f0dc'), hx('f0b030')), (hx('c88ae0'), hx('f8e080')), (hx('f0c838'), hx('b06818'))))
        for j in range(a.choice((1, 2, 2, 3))):
            X, Y = x + j * 5, y + a.choice((0, 2, -1))
            t.pt(X, Y + 2, HERBE[1]); t.pt(X + 1, Y + 2, HERBE[1])
            for i, l in ((-1, 0), (1, 0), (0, -1), (0, 1)): t.pt(X + i, Y + l, co)
            t.pt(X, Y, ce)
    for p in TERRES:                                             # cailloux
        q = np.argwhere(nd.binary_erosion(p, iterations=4))
        for _ in range(max(3, len(q) // 260)):
            y, x = q[a.randrange(len(q))]; t.aplat([(x, y), (x + 4, y), (x + 5, y + 2), (x, y + 2)], TERRE[5]); t.trait([(x, y + 2), (x + 4, y + 2)], TERRE[1])


def fougere(t, x, y, g, l=13):
    c = Toile(L, H); a = random.Random(g)
    for i, an in enumerate((-160, -20, -138, -42, -115, -65, -90)):
        X, Y, q = float(x), float(y), math.radians(an + a.uniform(-6, 6)); r = MOUSSE[2 + i // 3]
        for j in range(l):
            X += math.cos(q); Y += math.sin(q) * .9; q += .075 if math.cos(q) > 0 else -.075; f = int(3 * math.sin(math.pi * min(1, (j + 3) / l)))
            c.pt(round(X), round(Y), MOUSSE[4])
            for u in range(1, f + 1):                            # folioles pleines, une fente d'ombre tous les trois pas
                q2 = r if j % 3 else MOUSSE[1]; c.pt(round(X), round(Y + u), q2); c.pt(round(X), round(Y - u), MOUSSE[min(4, 3 + i // 4)] if j % 3 else q2)
            c.pt(round(X), round(Y), MOUSSE[4])
    c.contour(MOUSSE[0]); t.px[c.op] = c.px[c.op]


def souche(t, x, y):
    """Tronc couché, moussu : ferme la composition à droite."""
    c = Toile(L, H); m = c.masse(c.masque([(x, y - 15), (x + 62, y - 24), (x + 62, y - 4), (x, y + 2)], doux=False), rampe('22181c 3e2a26 5c4030 7c583c 9e764e bc9464'), 9, 172, 3, .14, 0)
    f = m & (yy < y - 9 - (xx - x) * .14 + 2 * bruit(31, 3, 2)); c.px[f] = MOUSSE[3]; h = f & ~np.roll(f, 1, 0); c.px[h] = MOUSSE[4]; c.px[f & ~np.roll(f, -1, 0)] = MOUSSE[1]
    for q, col in ((1, TERRE[1]), (.82, TERRE[4]), (.58, TERRE[3]), (.42, TERRE[4]), (.18, TERRE[2])):
        e = np.hypot((xx - x) / (6 * q), (yy - y + 6.5) / (9 * q)) < 1; c.px[e] = col; c.op |= e
    c.contour(NOIR); t.px[c.op] = c.px[c.op]
    for X, Y in ((x + 18, y - 19), (x + 24, y - 20)): t.aplat([(X - 2, Y - 2), (X + 3, Y - 2), (X + 2, Y - 4), (X - 1, Y - 4)], hx('d86a3a')); t.pt(X, Y - 4, hx('f8d8b0')); t.trait([(X, Y - 1), (X, Y + 1)], hx('ecd8b8'))


def ombre(t, *E):
    """Ombre portée d'un seul tenant : chaque pixel descend d'un cran dans sa rampe."""
    m = np.zeros((H, L), bool)
    for x, y, a, b in E: m |= np.hypot((xx - x) / a, (yy - y) / b) < 1
    for r in (HERBE, TERRE):
        o = t.px.copy()
        for i in range(1, 6): t.px[m & (o == r[i]).all(2)] = r[max(0, i - 2)]


def poser(t, s, x, y):
    ys, xs = np.nonzero(s.op); Y, X = ys + y, xs + x; v = (Y >= 0) & (Y < H) & (X >= 0) & (X < L); t.px[Y[v], X[v]] = s.px[ys[v], xs[v]]


def scene(W, A, E):
    t = Toile(L, H); fond(t)
    t.px[LISIERE - 9 + (2 * bruit(33, 4, 300)[0]).astype(int)[None] < yy] = FEUILLE[1]
    for i in range(12): buisson(t, i * 29 + 4, LISIERE + 1, 17, 13 + 5 * (i % 3 == 0) + 4 * (i in (0, 11)), 50 + i)
    k = sol(t)
    hetre(t, 26, 74, 19, 61); hetre(t, 303, 78, 22, 63)
    for x, y, w, h, g in ((90, 75, 9, 8, 1), (102, 78, 5, 4, 2), (120, 70, 5, 4, 3)): ombre(t, (x + 3, y + 1, w + 3, 3)); rocher(t, x, y, w, h, g)
    ombre(t, (292, 108, 36, 5)); souche(t, 274, 107)
    fougere(t, 50, 78, 2, 11); fougere(t, 8, 84, 3, 15); fougere(t, 276, 84, 4, 12); fougere(t, 314, 122, 5, 14)
    herbes(t, k, ((100, 74, 28, 11), (292, 100, 44, 14), (213, 128, 70, 20), (52, 112, 40, 36), (100, 150, 36, 28), (26, 68, 30, 14), (303, 72, 32, 14)))
    ombre(t, (213, 124, 62, 11), (192, 138, 26, 6), (140, 122, 17, 5), (256, 130, 22, 6)); poser(t, W, 126, 24)
    ombre(t, (45, 134, 20, 5)); poser(t, A, 10, 69)
    ombre(t, (100, 171, 24, 5)); poser(t, E, 59, 106)
    # premier plan : rochers et fougères dans les coins
    ombre(t, (303, 174, 24, 5)); rocher(t, 304, 172, 14, 13, 8); rocher(t, 287, 175, 7, 6, 9, False); fougere(t, 318, 176, 6, 15); fougere(t, 4, 178, 7, 17); fougere(t, 26, 182, 8, 13)
    return t


TERRES = []; bruit_fin = bruit(3, .8, .8)
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    W, A, E = loup(), heroines.lisa(), heroines.elodie(); im = scene(W, A, E).image().convert('RGB')
    im.save(f'{d}/combat-loup-x1.png'); im.resize((L * 6, H * 6), Image.NEAREST).save(f'{d}/combat-loup.png')
    for n, s in (('grand-loup-brun', W), ('lisa-combat', A), ('elodie-combat', E)): s.image().save(f'{d}/{n}.png')
