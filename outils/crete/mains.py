"""Gros plans de la crête (chapitre 2, fin) : le poignet de Clem dans la main de Lisa, puis leurs deux mains l'une contre l'autre.
Part des mains validées par Théo (../sanglier/mains_lisa.png) : mêmes dessins, manches et teintes changées.
Usage : python3 mains.py DOSSIER   -> images de contrôle ; poignet(t) et deux_mains(t) rendent l'image à l'instant t (ms)."""
import os, sys, math
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'sanglier')]
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import main_lisa as G
H, L, yy, xx = G.H, G.L, G.yy, G.xx; rgb = lambda s: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], float)
SRC = np.array(Image.open(os.path.join(ICI, '..', 'sanglier', 'mains_lisa.png'))).astype(float)
def poly(p): i = Image.new('L', (L, H)); ImageDraw.Draw(i).polygon(p, fill=255); return np.array(i) > 0
_n, _k = nd.label(SRC[..., 3] > 0, np.ones((3, 3))); SRC[(np.bincount(_n.ravel())[_n] < 400), 3] = 0                                       # gouttes de la rivière
_g = (SRC[..., 3] > 0) & (SRC[..., 2] > SRC[..., 0] + 6) & (xx < 366) & (yy < 180)
for _y, _x in zip(*np.nonzero(_g)): SRC[_y, _x] = SRC[_y - 4, _x + 3] if not _g[_y - 4, _x + 3] else SRC[_y + 5, _x + 5]
OP = SRC[..., 3] > 0
def decale(z, dx, dy):
    r = np.zeros_like(z); r[max(0, dy):H + min(0, dy), max(0, dx):L + min(0, dx)] = z[max(0, -dy):H - max(0, dy), max(0, -dx):L - max(0, dx)]; return r
# la main qui soutient : le poignet et l'avant-bras du bas, le pouce posé devant, les quatre doigts derrière
SOUTIEN = OP & (poly([(180, 308), (180, 250), (262, 176), (284, 160), (300, 134), (308, 121), (325, 121), (330, 134), (360, 146), (368, 152), (330, 200), (290, 308)]) | poly([(346, 104), (346, 80), (400, 88), (400, 106), (376, 104), (366, 102)]))
HAUT = OP & ~SOUTIEN
def teinte(a, m, pal):
    """Refait la rampe d'une étoffe d'après sa clarté, en gardant le dessin."""
    g = a[m][:, :3] @ np.array([.3, .59, .11]); k = np.clip(np.searchsorted(np.quantile(g, np.linspace(0, 1, len(pal) + 1)[1:-1]), g), 0, len(pal) - 1); a[m, :3] = pal[k]
LAINE, SAPIN = rgb('2c2a30 6c6458 988c78 c0b098 dccfb4 ece2ca'), rgb('14301f 1f4c30 2c6a40 3c8450 58a068 86c088')
def couches():
    """(main du haut, main qui soutient) : tableaux RGBA."""
    h = SRC.copy(); h[~HAUT, 3] = 0; s = SRC.copy(); s[~SOUTIEN, 3] = 0
    j, _ = nd.label(h[..., 3] > 0); c = np.bincount(j.ravel()); c[0] = 0; h[j != c.argmax(), 3] = 0                                              # une seule main, sans miettes
    # le bord de la main, caché par le pouce de l'autre : on le complète d'après la paume voisine
    trou = poly([(284, 128), (300, 118), (330, 112), (366, 112), (358, 148), (330, 141), (300, 134)]) & (h[..., 3] == 0); ys, xs = np.nonzero(trou)
    for y, x in zip(ys, xs):
        for d in range(4, 40):
            if h[y - d, x - d // 4, 3] > 0 and h[y - d, x - d // 4, :3].sum() > 330: h[y, x] = h[y - d, x - d // 4]; h[y, x, :3] *= .90; break
    o = h[..., 3] > 0; b = trou & o & ~np.roll(o, -1, 0); h[b, :3] = (58, 26, 30)
    return h, s
_c = {}
def pierre():
    """Derrière les mains : l'herbe rase et la roche de la crête, dans la lumière du couchant."""
    v = 2.1 + .75 * G.bruit(31, 26, 9) + .30 * G.bruit(32, 7, 3) + .012 * (120 - yy) - .004 * (xx - 200); a = rgb('1c1830 2c2744 443a5c 625074 86688a b08894 dcac98')[np.clip(np.round(v), 0, 6).astype(int)]
    f = np.abs(np.sin(xx / 41 + 1.6 * np.sin(yy / 23) + .5 * G.bruit(33, 14, 6))) < .035; a[f] = rgb('14102a')[0]; a[np.roll(f, 1, 0) & ~f] = a[np.roll(f, 1, 0) & ~f] * .6 + rgb('e0a890')[0] * .4
    r = np.random.default_rng(5)
    for i in range(420):                                     # touffes d'herbe au bord de la dalle
        x = r.uniform(0, L); y = H - 4 + r.uniform(0, 6) - 34 * max(0, 1 - x / 190) * r.random() - 30 * max(0, (x - 400) / 160) * r.random(); h = r.integers(12, 34); p = r.uniform(-7, 7); c = rgb('1c3a34 2c5a40 4c7c48 8c9c54 e4b870')
        for j in range(h):
            u = j / h; X, Y = round(x + p * u * u), round(y - j)
            if 0 <= X < L - 1 and 0 <= Y < H: a[Y, X:X + (2 if u < .6 else 1)] = c[min(4, int(u * 3.2 + r.random() * .8 + (u > .85)))]
    return a
def fond(n):
    if 'p' not in _c: _c['p'] = pierre()
    a = _c['p'].copy(); w = 2 * math.pi * n / 16
    for i in range(22):                                      # graines et poussières d'or dans la lumière
        x = (i * 97 + 26 * math.sin(w + i) + n * (0 if i % 2 else 0)) % L; y = (i * 53 + 9 * math.sin(w * (1 + i % 2) + i * 2)) % (H - 20); k = .35 + .3 * math.sin(w + i * 1.7); X, Y = int(x), int(y); a[Y:Y + 1 + i % 2, X:X + 1 + i % 2] = a[Y:Y + 1 + i % 2, X:X + 1 + i % 2] * (1 - k) + rgb('ffdca0')[0] * k
    return a
MAL = G.MAL
def ligne(a, peau, pts, br, u, n, w0=5.2):
    """La ligne noire et ses branches ; u de 0 à 1 : jusqu'où elle est montée ; une lueur la parcourt."""
    k = int(len(pts) * max(0, min(1, u)))
    if not k: return
    o = np.zeros((H, L), bool)
    for x, y in pts[:k]: o[round(y), round(x)] = True
    d = nd.distance_transform_edt(~o)
    for r_, f, c in ((9 + 2 * G.bruit_(), .55, (.78, .74, .98)), (4.5 + G.bruit_(), .4, (.62, .54, .86))): z = (d < r_) & peau; g = a[z] @ np.array([.3, .59, .11]); a[z] = a[z] * f + g[:, None] * np.array(c) * (1 - f)
    def noir(q, w, i0):
        for i, (x, y) in enumerate(q):
            e = max(1, round(w * (1 - .6 * i / max(1, len(pts))) + .5 * math.sin(i * .7))); x, y = round(x), round(y); z = (slice(y - e // 2, y - e // 2 + e), slice(x - e // 2, x - e // 2 + e)); a[z] = np.where(peau[z][..., None], MAL[0], a[z])
        for i, (x, y) in enumerate(q):
            s = (i + i0 - 3 * n) % 48; x, y = round(x), round(y)
            if not peau[y, x]: continue
            if s < 7: a[y, x] = MAL[4 if s in (2, 3, 4) else 3]
            elif i % 3 == 0 and peau[y - 1, x]: a[y - 1, x] = MAL[2]
    for i, q in br:
        m = int(len(q) * min(1, max(0, (k - i * 9 - 6) / 26))); noir(q[:m], 2, i * 9)
    noir(pts[:k], w0, 0)
def poser(a, c, dx=0, dy=0, ombre=9):
    q = decale(c, dx, dy); o = q[..., 3] > 0; s = decale(o, -(ombre // 2), ombre) & ~o; s[:, L - ombre:] = False; a[s] *= .55; a[o] = q[o, :3]; return o
def couchant(c, haut=True):
    """Peau et étoffes au soleil du soir : liseré d'or sur le bord du haut."""
    q = c.copy(); q[..., :3] = q[..., :3] * np.array([1., .88, .84]); o = q[..., 3] > 0; b = o & ~np.roll(o, 2, 0) if haut else o & ~np.roll(o, -2, 0); q[b, :3] = q[b, :3] * .5 + rgb('ffd094')[0] * .5; q[..., :3] = np.clip(q[..., :3], 0, 255); return q
def prets():
    if 'h' in _c: return _c
    h, s = couches(); X = np.arange(L)[None]; etoffe = (h[..., 3] > 0) & (h[..., 1] > h[..., 0] + 4) & (X > 396)
    c = h.copy(); teinte(c, etoffe & (X > 396), LAINE); peau = (c[..., 3] > 0) & (X < 366); c[peau, :3] = np.clip(c[peau, :3] * np.array([.95, .90, .86]), 0, 255)      # Clem : laine écrue, peau hâlée par la montagne
    t = s.copy(); Y = np.arange(H)[:, None]; m = (t[..., 3] > 0) & (Y > 176); teinte(t, m & (Y > 196), SAPIN)                                                       # Lisa : sa manche verte
    _c.update(c0=c, h=couchant(h), c=couchant(c), s=couchant(t), peau_h=(h[..., 3] > 0) & (X < 366), peau_s=s[..., 3] > 0); return _c
def poignet(t):
    """Le poignet de Clem : la ligne sort de la manche et s'enroule jusqu'au creux de la paume."""
    q = prets(); n = int(t / 133.34) % 16; a = fond(n); mir = lambda z: z[:, ::-1]
    b = np.zeros((H, L, 3)); r = 1 if n % 16 in (4, 5, 6, 12, 13) else 0; tmp = a[:, ::-1].copy(); s = q['s'].copy(); dv = Image.fromarray(np.uint8(poly([(296, 176), (300, 134), (308, 121), (325, 121), (330, 134), (360, 146), (368, 152), (330, 200)]) * 255)); devant = np.array(dv) > 0
    der = s.copy(); poser(tmp, der, 0, 0); poser(tmp, q['c'], 0, 0, 4); peau = q['peau_h'] | (q['c'][..., 3] > 0) & (xx < 366)
    pts = file_((364, 116), (356, 121), (347, 112), (339, 119), (330, 110), (321, 114), (312, 106), (302, 110)); br = [(1, file_((352, 117), (350, 106), (343, 100))), (3, file_((339, 119), (333, 126), (324, 128))), (5, file_((321, 114), (316, 122), (308, 124))), (6, file_((312, 106), (308, 98), (301, 95)))]
    ligne(tmp, peau, pts, br, G.lis((t - 500) / 1700), n); av = s.copy(); av[~devant, 3] = 0; poser(tmp, av, 0, 0, 3)
    return np.uint8(np.clip(tmp[:, ::-1], 0, 255))
def file_(*q):
    p = []
    for (a, b), (c, e) in zip(q, q[1:]): p += [(a + (c - a) * i / 9, b + (e - b) * i / 9 + .7 * math.sin((len(p) + i) * .8)) for i in range(9)]
    return p
def deux_mains(t):
    """Lisa pose sa main contre la sienne : deux lignes de la même longueur, qui battent ensemble."""
    q = prets(); n = int(t / 133.34) % 16; a = fond(n); u = G.lis((t - 300) / 1100); u = u * u * (3 - 2 * u); dx, dy = round(150 * (1 - u)), round(-34 * (1 - u)) + (1 if n in (4, 5, 6, 12, 13) else 0)
    c = couchant(np.rot90(q['c0'], 2), False) if 'cr' not in _c else _c['cr']; _c['cr'] = c; DY = -38
    co = file_((364, 116), (355, 120), (346, 112), (336, 118), (326, 110), (316, 115), (306, 107), (296, 111), (286, 104)); bc = [(2, file_((346, 112), (341, 103), (333, 99))), (4, file_((326, 110), (320, 119), (311, 122))), (6, file_((306, 107), (300, 98), (292, 95)))]
    R_ = lambda p: [(L - 1 - x, H - 1 - y + DY) for x, y in p]
    o = poser(a, c, 0, DY); ligne(a, o & (xx > L - 366), R_(co), [(i, R_(p)) for i, p in bc], 1., n)
    b = a.copy(); oh = poser(b, q['h'], dx, dy, 7); li = file_((290, 113), (299, 108), (308, 114), (318, 107), (328, 113), (338, 106), (348, 112), (356, 107), (364, 111)); bl = [(1, file_((299, 108), (295, 99), (288, 94))), (4, file_((328, 113), (333, 121), (342, 123))), (6, file_((348, 112), (352, 103), (358, 100)))]
    T_ = lambda p: [(x + dx, y + dy) for x, y in p if x + dx < L - 3]; ligne(b, oh & (xx - dx < 366), T_(li), [(i, T_(p)) for i, p in bl], 1., n)
    return np.uint8(np.clip(b, 0, 255))
if __name__ == '__main__':
    c = Image.new('RGB', (L * 2, H * 2)); [c.paste(Image.fromarray(f(t)), (i % 2 * L, i // 2 * H)) for i, (f, t) in enumerate(((poignet, 900), (poignet, 3000), (deux_mains, 700), (deux_mains, 3000)))]; c.save(f'{sys.argv[1]}/mains.png')
