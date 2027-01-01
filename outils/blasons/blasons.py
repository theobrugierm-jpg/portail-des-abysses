"""Blasons des royaumes de Varennes, en pixel art 64×64 : écu, bannière et petit emblème pour les drapeaux.
Deux versions par royaume (A et B) ; RETENUS = celles choisies par Théo le 01/01/2027, écrites aussi sans lettre (blason-ardance.png).
Usage : python3 blasons.py DOSSIER      (demande numpy, scipy, Pillow)"""
import math, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
T, E = 64, 6                                                   # taille, finesse du calcul
rvb = lambda s: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], np.uint8)
OR = rvb('5a2e1a 96581e c8882c ecb848 fce088 fff8d0'); CARMIN = rvb('3c0c1c 5c1222 7e1a26 9c2630 b83a38 d45848'); SAPIN = rvb('0c2420 12342c 1a483a 245c48 347456 50906a')
ARDOISE = rvb('1e2640 2c3858 3e5074 546a90 7088ac 98b0cc'); PIERRE = rvb('343a50 565e78 8088a0 aab2c2 d4dae0 ffffff'); FER = rvb('201a28 383040 5a5060 847a88 b4acb4 e8e2e0'); FEU = rvb('7a1c1c b82c1c e85820 fc9030 ffc850 fff4b0')
SUIE = rvb('180e18 261822 3a2630 523640 704c50 946a66'); CHENE = rvb('5a2e1a 96581e c8882c ecb848 fce088 fff8d0')
_y, _x = (np.mgrid[0:T * E, 0:T * E] + .5) / E
yy, xx = np.mgrid[0:T, 0:T]
px = lambda m: m.reshape(T, E, T, E).mean((1, 3)) >= .5         # un pixel est plein si la moitié de sa surface l'est
def poly(p):
    m = np.zeros(_x.shape, bool)
    for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
        if b != d: m ^= ((b > _y) != (d > _y)) & (_x < (c - a) * (_y - b) / (d - b) + a)
    return m
def lisse(p, n=10):
    """Contour arrondi qui passe par les points."""
    q = []
    for i in range(len(p)):
        a, b, c, d = (np.array(p[(i + k) % len(p)], float) for k in (-1, 0, 1, 2))
        for u in np.arange(n) / n: q.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return poly(q)
rond = lambda x, y, r, s=1.: np.hypot(_x - x, (_y - y) * s) < r
def trait(a, b, e0, e1=None):
    e1 = e0 if e1 is None else e1; d = np.array(b, float) - a; u = np.clip(((_x - a[0]) * d[0] + (_y - a[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(_x - a[0] - u * d[0], _y - a[1] - u * d[1]) < e0 + (e1 - e0) * u
vu = lambda m, dy, dx: np.roll(m, (dy, dx), (0, 1))


def meuble(im, m, c, ton=3., contour=None, pente=.0, lim=None):
    """Pose une figure : contour sombre, arête claire en haut à gauche, ombre en bas à droite."""
    m = px(m) if m.shape[0] != T else m
    if lim is not None: m = m & lim
    o = nd.binary_dilation(m) & ~m
    if lim is not None: o &= lim
    im[o, :3] = c[0] if contour is None else contour; im[o, 3] = 255
    t = np.full(m.shape, float(ton)) - pente * (yy - T / 2) / T; t += 1. * (m & ~vu(m, 1, 0)) + .6 * (m & ~vu(m, 0, 1)) - 1. * (m & ~vu(m, -1, 0)) - .8 * (m & ~vu(m, 0, -1))
    im[m, :3] = c[np.clip(np.round(t), 1, 5).astype(int)][m]; im[m, 3] = 255; return m


ECU = lambda d=0.: lisse_ecu(d)
def lisse_ecu(d):
    """Écu à chef plat et pointe en ogive ; d = retrait vers l'intérieur."""
    a, b, h = 7 + d, 57 - d, 4 + d; p = [(a, h), (b, h), (b, 31)]
    for u in np.linspace(0, 1, 14)[1:]: p.append((32 + (25 - d) * math.cos(u * math.pi / 2) ** .92, 31 + (30 - d * 1.15) * math.sin(u * math.pi / 2)))
    return poly(p + [(64 - x, y) for x, y in p[::-1] if x != 32][:-2] + [(a, 31)])
def banniere(d):
    a, b = 11 + d, 53 - d; return poly([(a, 3 + d), (b, 3 + d), (b, 54 - d), (32, 62 - d * 1.5), (a, 54 - d)])


def support(forme, champ):
    """Bordure d'or en relief et champ travaillé ; champ(im, intérieur) pose les couleurs du fond."""
    im = np.zeros((T, T, 4), np.uint8); f, g, h = px(forme(0)), px(forme(1)), px(forme(4)); im[f] = [*rvb('1c0e18')[0], 255]; t = 3 + (~vu(g, 1, 1) & g) * 2. - (~vu(g, -1, -1) & g) * 1.6 + (vu(h, -1, -1) & ~h) * -1. + (vu(h, 1, 1) & ~h) * 1.
    k = g & ~h; im[k, :3] = OR[np.clip(np.round(t), 1, 5).astype(int)][k]; o = px(forme(3.2)) & ~h; im[o, :3] = OR[0]
    champ(im, h); omb = h & ~(vu(h, 2, 2) & vu(h, 1, 1) & vu(h, 2, 0) & vu(h, 0, 2)); im[omb, :3] = np.uint8(im[omb, :3] * .68); return im, h


def uni(c, motif):
    def f(im, h):
        t = 2.7 - 1.1 * (xx + yy - 64) / 64.; t = np.round(t) + 0; im[h, :3] = c[np.clip(t, 1, 4).astype(int)][h]
        k = h & motif; im[k, :3] = c[np.clip(t + 1, 1, 5).astype(int)][k]
    return f
losange = ((xx + yy) % 10 == 1) & ((xx - yy) % 10 == 1)
def parti(cg, cd, lim):
    def f(im, h):
        g = px(lim); uni(cg, losange)(im, h & g); uni(cd, losange)(im, h & ~g)
    return f


def flamme(x, y, k=1.):
    p = [(0, -17), (3, -11), (9, -4), (10.5, 3), (7, 9.5), (0, 11), (-7, 9.5), (-10.5, 3), (-9.5, -3), (-6.5, -7.5), (-5.4, -2), (-2.6, -6), (-2, -11)]; return lisse([(x + a * k, y + b * k) for a, b in p])
def feu(im, x, y, k, lim, c=OR):
    m = meuble(im, flamme(x, y, k), FEU, 3, lim=lim, contour=rvb('3c0c1c')[0]); n = px(flamme(x + .3, y + 3.2 * k, k * .66)) & m; im[n, :3] = FEU[4]; n = px(flamme(x + .2, y + 5.4 * k, k * .36)) & m; im[n, :3] = FEU[5]


# ---------- Ardance ----------
def ardance_a(im, h):
    """La flamme et l'enclume : l'Empire des maîtres du feu."""
    feu(im, 32, 23, 1.0, h)
    cor = poly([(12.5, 36), (19, 35), (48, 35), (48, 40), (41, 41.5), (37, 45), (37, 48), (43, 51), (43, 54), (21, 54), (21, 51), (27, 48), (27, 45), (24, 42), (17, 40)]); meuble(im, cor, FER, 3, lim=h, contour=rvb('1c0e18')[0], pente=1.5)
    for x in (32,): im[44:48, x, :3] = OR[3]; im[45:47, x - 1:x + 2, :3] = OR[4]
def ardance_b(im, h):
    """Le Mont Ardent couronné de soleil, le marteau du forgeron au pied."""
    for i in range(13):
        a = math.pi + math.pi * i / 12; r = 21 if i % 2 == 0 else 17; meuble(im, trait((32 + 9 * math.cos(a), 29 + 9 * math.sin(a)), (32 + r * math.cos(a), 29 + r * math.sin(a)), 1.9, .5), OR, 3, lim=h)
    meuble(im, rond(32, 28, 10.5), OR, 4, lim=h)
    m = meuble(im, poly([(27, 25), (30, 26.5), (33, 25.3), (37, 25), (45, 38), (60, 52), (60, 64), (4, 64), (4, 52), (19, 38)]), SUIE, 2, lim=h, contour=rvb('180e18')[0]); k = m & (xx < 32 - (yy - 25) * .25 + 2 * np.sin(yy * .7)); im[k, :3] = SUIE[3]
    for p in (((30, 26), (29, 32), (25, 38), (22, 46)), ((34, 26), (36, 32), (40, 39), (44, 46))):
        for a, b in zip(p, p[1:]): k = px(trait(a, b, 1.15)) & m; im[k, :3] = FEU[3]; k &= ~vu(k, 0, 1); im[k, :3] = FEU[4]
    meuble(im, trait((32, 42), (32, 57), 1.5), OR, 2.6, lim=h, contour=SUIE[0]); meuble(im, poly([(24, 37), (38, 37), (41, 39), (41, 42), (38, 44), (24, 44)]), FER, 4, lim=h, contour=SUIE[0])


# ---------- Erigne ----------
def chene(im, x, y, k, lim, c=CHENE, fo=None):
    """Arbre à racines : tronc, cinq masses de feuilles."""
    q = lambda a, b: (x + a * k, y + b * k); tr = lisse([q(-2.4, -6), q(2.4, -6), q(2.6, 3), q(4.5, 7), q(11, 10.5), q(5, 10), q(3.4, 13), q(0, 9.5), q(-3.4, 13), q(-5, 10), q(-11, 10.5), q(-4.5, 7), q(-2.6, 3)])
    meuble(im, tr, c, 2.4, lim=lim, contour=fo); f = np.zeros(_x.shape, bool)
    G = [(0, -17, 5), (-6, -15.5, 4.6), (6, -15.5, 4.6), (-10.5, -11, 4.4), (10.5, -11, 4.4), (-8.5, -6, 4), (8.5, -6, 4), (-3.5, -5.5, 4), (3.5, -5.5, 4)]
    for a, b, r in G + [(0, -11, 7)]: f |= rond(*q(a, b), r * k)
    m = meuble(im, f, c, 3, lim=lim, contour=fo)
    for a, b, r in [(0, -10.5, 4.6)] + G[::-1]:                # une petite masse de feuilles à la fois, éclairée en haut à gauche
        X, Y = q(a, b); d = np.hypot(xx + .5 - X, yy + .5 - Y); s = (xx + .5 - X) + (yy + .5 - Y); e = m & (d < r * k); im[e, :3] = c[3]; im[e & (s < -1.6 * k), :3] = c[4]; im[e & (s > 2.4 * k) & (d > (r - 1.9) * k), :3] = c[2]; im[e & (s > 3.4 * k) & (d > (r - 1.05) * k), :3] = c[1]
    for a, b in ((-7, -17), (-11.5, -12), (-1, -18.5), (5, -17), (-1.5, -12), (-4.5, -7)): X, Y = (int(round(v)) for v in q(a, b)); m[Y, X] and im.__setitem__((Y, slice(X, X + 2), slice(0, 3)), c[5])
def mont(im, p, lim, neige, c=ARDOISE, n=PIERRE, arete=None):
    m = meuble(im, poly(p), c, 3, lim=lim, contour=c[0]); s = min(p, key=lambda q: q[1]); z = yy - s[1]; ar = s[0] + 1.6 * np.sin(z * .55) + z * .06; k = m & (xx > ar); im[k, :3] = c[2]; k = m & (xx <= ar); im[k, :3] = c[4]
    bas = neige + 2.6 * np.abs(((xx - s[0]) % 7) - 3.5) - 3; k = m & (z < bas); im[k & (xx <= ar), :3] = n[5]; im[k & (xx > ar), :3] = n[3]; return m
def eclair(im, x, y, k, lim, c=OR): return meuble(im, poly([(x + a * k, y + b * k) for a, b in ((4, -12), (-5, 1), (-.6, 1), (-4, 12), (6, -3), (1.4, -3), (7.5, -12))]), c, 4, lim=lim, contour=rvb('2a1a14')[0])
def erigne_a(im, h):
    """Racine et Cime : le chêne dont la couronne touche la montagne, et l'éclair d'or."""
    mont(im, [(32, 9), (37, 15), (41, 21), (46, 25), (60, 44), (60, 52), (4, 52), (4, 44), (16, 28), (22, 23), (26, 15)], h, 11); k = h & (yy >= 44); im[k, :3] = SAPIN[1]; k = h & (yy == 44); im[k, :3] = SAPIN[4]
    chene(im, 32, 43, 1.0, h, fo=rvb('2a1a14')[0]); eclair(im, 45, 16.5, .55, h)
def erigne_b(im, h):
    """Deux peuples, une couronne : la forêt à gauche, la montagne à droite, l'éclair pour couture."""
    mont(im, [(43.5, 25), (47, 31), (60, 47), (60, 70), (30, 70), (30, 44), (38, 33)], h & ~px(COUTURE), 10, ARDOISE); g = h & px(COUTURE)
    chene(im, 22.2, 39, .6, g, fo=SAPIN[0])
    k = nd.binary_dilation(px(COUTURE)) & ~px(COUTURE) & h; k |= vu(k, 0, 1) & h; o = nd.binary_dilation(k, np.ones((1, 3))) & h; im[o, :3] = rvb('2a1a14')[0]; im[k, :3] = OR[3]; k &= ~vu(k, 0, 1); im[k, :3] = OR[5]
    co = poly([(19, 20), (17, 9.5), (23.5, 14.5), (27, 8), (32, 13), (37, 8), (40.5, 14.5), (47, 9.5), (45, 20)]); n = nd.binary_dilation(px(co), iterations=2) & h; meuble(im, co, OR, 4, lim=h, contour=rvb('2a1a14')[0]); im[18, 20:44, :3] = OR[2]
    for x, c in ((25, SAPIN[5]), (32, FEU[2]), (38, ARDOISE[5])): im[16:18, x:x + 2, :3] = c
COUTURE = poly([(0, 0), (34, 0), (34, 22), (28.5, 36), (34.5, 36), (29, 50), (33, 50), (31.5, 64), (0, 64)])
CHAMPS = {'ardance-a': uni(CARMIN, losange), 'ardance-b': uni(CARMIN, losange), 'erigne-a': uni(SAPIN, losange), 'erigne-b': parti(SAPIN, ARDOISE, COUTURE)}
FIGURES = {'ardance-a': ardance_a, 'ardance-b': ardance_b, 'erigne-a': erigne_a, 'erigne-b': erigne_b}
RETENUS = {'ardance': 'ardance-b', 'erigne': 'erigne-a'}
def ecu(nom): im, h = support(ECU, CHAMPS[nom]); FIGURES[nom](im, h); return im
def drapeau(nom): im, h = support(banniere, CHAMPS[nom]); FIGURES[nom](im, h); return im


if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); z = Image.new('RGB', (4 * 400, 2 * 400), (226, 216, 196))
    for i, n in enumerate(FIGURES):
        for j, (s, f) in enumerate((('', ecu), ('-banniere', drapeau))):
            a = Image.fromarray(f(n)); a.save(f'{d}/blason-{n}{s}.png'); a.resize((512, 512), 0).save(f'{d}/blason-{n}{s}-x8.png'); b = a.resize((384, 384), 0); z.paste(b, (i * 400 + 8, j * 400 + 8), b); z.paste(a, (i * 400 + 2, j * 400 + 334), a)
    z.save(f'{d}/blasons-apercu.png')
    for r, n in RETENUS.items():
        for s, f in (('', ecu), ('-banniere', drapeau)): a = Image.fromarray(f(n)); a.save(f'{d}/blason-{r}{s}.png'); a.resize((512, 512), 0).save(f'{d}/blason-{r}{s}-x8.png')
