"""Le soin du grand cerf, en gros plan : la main d'Elodie étale le baume, le noir sèche, se craquelle et tombe comme de la suie,
la corde glisse, puis le voile quitte l'œil. 90 images à 15 par seconde, 320 x 180, prolongé de 104 rangées dessous pour les fenêtres hautes.
Usage : python3 soin.py dossier [images à contrôler...]   -> cerf-soin.webp"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'loup')]
import bosquet as B, cerf as K
from pinceau import Toile, rampe, hx
from scipy import ndimage as nd
L, H, N = 320, 284, 90; yy, xx = np.mgrid[0:H, 0:L]
PEAU = rampe('5a2e28 a0604a d08a64 eeb48c fcd4b0 ffeedc'); CUIR = rampe('2c1a18 4e2e22 74482e 9a6840 c08a58 e0b480'); BAUME = rampe('5c8c50 8cb878 c0dca0 e8f6d0')
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u))); entre = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))
Z, X0, Y0 = 4.5, 122, 74                                    # grossissement de la tête, et sa place


def capsule(pts):
    m = np.zeros((H, L), bool)
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        d2 = (xb - xa) ** 2 + (yb - ya) ** 2 or 1; u = np.clip(((xx - xa) * (xb - xa) + (yy - ya) * (yb - ya)) / d2, 0, 1); m |= np.hypot(xx - xa - u * (xb - xa), yy - ya - u * (yb - ya)) <= ra + (rb - ra) * u
    return m


_F = {}
def fixe():
    """Ce qui ne bouge pas : la forêt floue derrière, le cou, la tête sans l'œil."""
    if _F: return _F
    t = Toile(L, H); g = B.vue(B.trouee())[20:110, 170:330]; f = np.asarray(Image.fromarray(g).resize((L, 180), 0)); f = np.pad(f, ((0, H - 180), (0, 0), (0, 0)), mode='reflect'); f = nd.uniform_filter(f.astype(float), (9, 9, 1)); t.px[:] = np.uint8(np.round(f * .8 / 14) * 14); t.op[:] = True
    c = Toile(L, H); R = lambda x, y: (X0 + Z * x, Y0 + Z * y)
    for dx, r in ((26, K.BOISF), (0, K.BOIS)):             # la base des bois, qui sort du cadre
        for p in ([(146 + dx, 40, 8), (164 + dx, 14, 8), (178 + dx, -14, 8)], [(150 + dx, 32, 6), (118 + dx, 14, 5), (96 + dx, -8, 3)]): c.masse(capsule(p), r, 7, 60, 5, .1, 0, 0)
    c.masse(c.masque([R(8, -5), R(17, -12), R(21, -11), R(12, -1)]), K.LOIN, 9, 20, 3, .05, 0, 0)
    cou = c.masque([(150, 40), (190, 22), (250, 4), (340, -8), (340, 300), (262, 300), (238, 246), (214, 200), (196, 168), (178, 140), (160, 118), (146, 92)], doux=False)
    for x, y, l in ((166, 124, 18), (180, 144, 22), (196, 166, 24), (214, 200, 26), (236, 240, 28)): cou |= c.masque([(x - 6, y - 12), (x - 12, y + l), (x + 16, y + 4)], doux=False)
    c.masse(cou, K.CRIN, 34, 62, 11, .17, .03, 0, (.26, .5, .78, .97))
    te = c.masque([R(11, -7), R(4, -10), R(-5, -8), R(-13, -2.5), R(-22, 1), R(-26, 4), R(-25, 8), R(-20, 10), R(-10, 11), R(-1, 13), R(8, 11), R(13, 3)]); c.masse(te, K.ROBE, 26, 168, 4, .1, .08, 0)
    cl = c.masque([R(-14, 6), R(-24, 6.6), R(-21, 9.4), R(-10, 10.4), R(-1, 12.2), R(5, 10.4), R(-3, 8)]) & te; c.px[cl] = K.CLAIR[3]; c.px[cl & ~np.roll(cl, -1, 0)] = K.CLAIR[2]; c.px[cl & (nd.binary_dilation(~cl)) & (yy < 118) & ((xx + yy) % 3 > 0)] = K.CLAIR[2]
    tr = c.masque([R(-26.5, 2), R(-21, .6), R(-20, 4.6), R(-24.6, 7.4)]); c.px[tr] = K.NOIR; c.px[c.masque([R(-25, 2.6), R(-22, 1.8), R(-22, 2.8), R(-25, 3.6)]) & tr] = hx('6a5a62'); c.op |= tr
    c.trait([R(-24, 8.2), R(-18, 8.8), R(-11, 8.2)], K.ROBE[1], 2)
    c.masse(c.masque([R(7, -4), R(15, -13), R(21, -15), R(20, -8), R(14, -2)]), K.ROBE, 12, 30, 8, .08, 0, 0); q = c.masque([R(10, -4.6), R(16, -11), R(19, -12.4), R(17.6, -7.6), R(12.6, -3.4)]); c.px[q] = K.CLAIR[2]; c.px[q & (bruit(5) > .2)] = K.CLAIR[3]
    c.contour(K.NOIR); t.px[c.op] = c.px[c.op]
    _F.update(px=t.px.copy(), cou=cou & (xx > 176)); return _F


def bruit(g, s=2.2):
    b = nd.gaussian_filter(np.random.default_rng(g).normal(size=(H, L)), s); return b / b.std()
def oeil(t, mal, clos):
    """clos : 0 ouvert, 1 fermé."""
    R = lambda x, y: (X0 + Z * x, Y0 + Z * y); a = t.masque([R(-10, -3), R(-6.5, -5.8), R(-2, -5.6), R(1, -1.4), R(-3, .4), R(-7.6, .2)]); t.px[a] = K.CLAIR[2]
    b = t.masque([R(-8.8, -3), R(-6, -5), R(-2.4, -4.8), R(-.2, -1.6), R(-3.4, -.4), R(-7, -.6)]); t.px[b] = K.NOIR; h = Y0 + Z * (-5 + 4.4 * clos)
    if clos < .95:
        o = nd.binary_erosion(b, iterations=2) & (yy > h); t.px[o] = hx('3a1c14'); cx, cy = R(-4.6, -2.8); d = np.hypot(xx - cx, yy - cy)
        t.px[o & (d < 7.4)] = hx('7a4420'); t.px[o & (d < 7.4) & (yy > cy + 2)] = hx('b06a2c'); t.px[o & (np.hypot((xx - cx) / 1.5, yy - cy) < 2.8)] = hx('0e060a')
        if mal > 0:                                         # le voile : il s'éclaircit par plaques
            v = o & (bruit(8, 1.6) > 3.2 - 9 * mal); t.px[v] = hx('b8c4d0'); t.px[v & (yy < cy)] = hx('dfe8f0')
        for i, j in ((-3, -4), (-2, -4), (-3, -3), (-2, -3)): x, y = round(cx + i), round(cy + j); o[y, x] and t.pt(x, y, hx('fffaf0'))
    p = b & (yy <= h + 1) if clos > 0 else np.zeros_like(b); t.px[p] = K.ROBE[3]; t.trait([R(-8.8, -3), R(-7, -.6 if clos > .9 else -3), R(-3.4, -.2 if clos > .9 else -3), R(-.2, -1.6)], K.NOIR, 2) if clos > .9 else None
    for x, y in ((-1, -1.4), (0, -2.6)): t.trait([R(x, y), R(x + 1.8, y - .6)], K.NOIR)


def main(t, x, y, ouvre=0.):
    """La main d'Elodie, vue de dos, paume sur le poil. (x, y) = creux de la main."""
    c = Toile(L, H); a = (x + 34, y + 104); loin = (x + 72, y + 222, 24); c.masse(capsule([(x + 10, y + 26, 12), (*a, 19), loin]), CUIR, 13, 70, 6, .06, .05, 0)
    c.masse(capsule([(x + 15, y + 10, 5), (x + 20, y - 2, 4.4), (x + 21 + 2 * ouvre, y - 12, 3.8)]), PEAU, 5, 90, 2, 0, 0, 1)                             # pouce
    for i, (dx, l) in enumerate(((12, 24), (4.5, 29), (-3.5, 28), (-10.5, 22))): g = math.radians(-99 - 7 * i + 3 * ouvre * (i - 1)); c.masse(capsule([(x + dx * .82, y - 3, 5), (x + dx * .9 + l * .55 * math.cos(g), y - 5 + l * .55 * math.sin(g), 4.4), (x + dx * .9 + l * math.cos(g), y - 5 + l * math.sin(g), 3.7)]), PEAU, 5, 90, 3 + i, 0, 0, 1)
    c.masse(capsule([(x + 2, y + 1, 12), (x + 7, y + 20, 10)]), PEAU, 11, 90, 3, 0, .06, None); q = capsule([(x + 9, y + 24, 12), (*a, 19), loin]) & (yy > y + 22 - (xx - x - 9) * .3); c.masse(q, CUIR, 13, 70, 6, .05, .05, 0); z = q & (yy < y + 27 - (xx - x - 9) * .3); c.px[z] = CUIR[4]; c.px[z & ~np.roll(z, -1, 0)] = CUIR[1]
    for k in (.22, .36, .5): p, q = x + 10 + 24 * k, y + 26 + 78 * k; c.trait([(p - 13, q + 4), (p + 13, q - 3)], CUIR[1], 2); c.trait([(p - 12, q + 2), (p + 12, q - 5)], CUIR[4])
    c.contour(K.NOIR); t.px[c.op] = c.px[c.op]


PL = (246, 92)                                             # le milieu de la plaie
def image(n):
    f = fixe(); t = Toile(L, H); t.px[:] = f['px']; t.op[:] = True; cou = f['cou']
    mal = 1 - lisse(entre(n, 22, 54)); d = np.hypot((xx - PL[0]) / 42, (yy - PL[1]) / 60) + .13 * bruit(3, 5) + .08 * bruit(4, 1.3)
    p = cou & (d < 1)
    if mal > 0:
        ch = bruit(6, 2.6); reste = p & (ch < 4.2 * mal - 1.6 + (mal > .97) * 9); sec = 1 - entre(n, 14, 34); cr = np.abs(bruit(7, 1.7)) < .13 + .25 * (1 - sec)
        for i, c in ((None, K.MAL[1] if sec > .5 else hx('4a464e')),): t.px[reste] = c
        t.px[reste & (bruit(9, 1.2) > .8)] = K.MAL[3] if sec > .5 else hx('7a747c'); t.px[reste & (d < .55) & (sec > .5)] = K.MAL[0]
        if sec < .8: t.px[reste & cr] = hx('a8a0a4') if sec < .4 else hx('5a5460')
        if sec > .3:                                       # veines
            rd = random.Random(4)
            for i in range(9):
                g = i * .7 + .2; x, y = PL[0] + 38 * math.cos(g), PL[1] + 54 * math.sin(g)
                for j in range(int(26 * (sec - .3) / .7)):
                    x += math.cos(g) + rd.uniform(-.7, .7); y += math.sin(g) + rd.uniform(-.7, .7); X, Y = round(x), round(y)
                    if 0 <= X < L - 1 and 0 <= Y < H - 1 and cou[Y, X]: t.pt(X, Y, K.MAL[2], 2 if j < 12 else 1)
    # traces de baume, là où la main est passée
    bm = lisse(entre(n, 10, 30)) * (1 - lisse(entre(n, 56, 76)))
    if bm > 0:                                             # un voile gras et clair sur le poil, quelques reflets
        b = cou & (np.hypot((xx - PL[0]) / 42, (yy - PL[1]) / 56) + .16 * bruit(12, 4) < .25 + .75 * bm); k = .30 * bm; t.px[b] = np.uint8(t.px[b] * (1 - k) + np.array(BAUME[2]) * k); r = b & (bruit(13, 1.5) > 2.6 - .9 * bm); t.px[r] = BAUME[2]; t.px[r & ~np.roll(r, 1, 0)] = BAUME[3]
    # la corde coupée, qui glisse et tombe une fois la plaie sèche
    u = entre(n, 40, 56) ** 2; dy = 320 * u
    if u < 1:
        for w in np.arange(-8, 310, .5):
            cx = 206 + 11 * math.sin(w / 190 * math.pi) * (1 + u) - 4; y = w + dy
            for k in range(11):
                X, Y = round(cx + k - w * .02), round(y - k * .5)
                if 0 <= X < L and 0 <= Y < H and (cou[Y, X] or u > 0): t.px[Y, X] = K.NOIR if k in (0, 10) else K.CORDE[3 if (w * .5 + k * .8) % 7 < 2.4 else 2 if (w * .5 + k * .8) % 7 < 5.4 else 1]
    # suie qui tombe
    rd = random.Random(2)
    for i in range(130):
        t0 = rd.uniform(24, 58); g = rd.uniform(0, 6.3); q = math.sqrt(rd.random()); x, y = PL[0] + 38 * q * math.cos(g), PL[1] + 54 * q * math.sin(g); e = (n - t0) / 15; s = rd.choice((1, 2, 2, 3)); w = rd.uniform(0, 6)
        if e > 0: X, Y = round(x + 5 * math.sin(e * 4 + w)), round(y + 26 * e + 70 * e * e); Y < H - 3 and 0 < X < L - 3 and t.pt(X, Y, (K.MAL[2], hx('4a464e'), hx('7a747c'))[i % 3], s)
    clos = lisse(entre(n, 60, 63)) - lisse(entre(n, 67, 71)) + (lisse(entre(n, 80, 81)) - lisse(entre(n, 82, 84))); oeil(t, 1 if n < 65 else 0, max(0, clos))
    # la main : elle entre, étale en larges cercles, puis se retire
    if n < 66:
        e, s = lisse(entre(n, 0, 9)), lisse(entre(n, 52, 65)); g = (n - 9) * .30; w = entre(n, 9, 13); x = PL[0] + 2 + 17 * math.cos(g) * w; y = PL[1] + 22 + 24 * math.sin(g) * w; y += 210 * (1 - e) + 210 * s; x += 50 * (1 - e) + 50 * s; main(t, x, y, .5 + .5 * math.sin(g))
        if n < 30: [t.pt(round(x + i), round(y - 30 + j), BAUME[3 if j < 1 else 2], 2) for i, j in ((2, 0), (-4, 2), (-10, 5), (6, 3))] if e > .3 else None
    return t.px.copy()


if __name__ == '__main__':
    out = sys.argv[1]; l = [int(v) for v in sys.argv[2:]] or range(N)
    with Pool(4) as p: im = p.map(image, l)
    n = 3 if len(sys.argv) > 2 else 8; c = Image.new('RGB', (L * n, H * math.ceil(len(im) / n))); [c.paste(Image.fromarray(q), (k % n * L, k // n * H)) for k, q in enumerate(im)]
    if n == 3: c.resize((c.width * 2, c.height * 2), 0).save(f'{out}/soin-controle.png')
    else: c.save(f'{out}/cerf-soin.webp', lossless=True, quality=85, method=4); print(len(im), 'images')
