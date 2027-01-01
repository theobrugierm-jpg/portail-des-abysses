"""Introduction du jeu : l'Île du Serment et deux navires qui ne se ressemblent pas (Théo, 01/01/2027).
Ardance : vaisseau de guerre ferré, éperon de bronze, rames et voiles rouges au volcan. Erigne : long bateau de chêne à clins, cerf de proue, boucliers des deux peuples, voile au chêne.
Un navire se dessine tourné vers la droite sur une toile de 150 × 140, flottaison à la rangée EAU ; `soleil` = côté éclairé. Essai : python3 navires.py SORTIE.png"""
from base import *
LT, HT, EAU = 150, 140, 118
NOIRCI = rvb('140e18 241822 3a2630 523440 704a4e 9a6c60'); FERB = rvb('2a2430 463e4c 686070 8e8690 b8aeb0 e8dcd4'); ORB = rvb('5a2e1a 96581e c8882c ecb848 fce088 fff8d0'); ROUGE = rvb('4a0e1c 701824 981f2a b83034 d44c40 f08060')
CHENE_ = rvb('2e1a1c 54301f 7c4a28 a66a36 cc9048 f0c078'); LIN = rvb('7c8470 a4a88c c8c8a4 e2dcb8 f4eed0 fffcec'); VERT = rvb('0e2a24 184034 245a42 347652 549668 88bc84'); BLEU = rvb('1c2844 2e4268 466090 6c88b4 98b0cc c8d8e4')
yt, xt = np.mgrid[0:HT, 0:LT]


class Toile:
    def __init__(s): s.a = np.zeros((HT, LT, 4), np.uint8)
    def pose(s, m, c, t):
        t = np.broadcast_to(np.asarray(t, float), m.shape); s.a[m, :3] = c[np.clip(np.round(t), 0, 5).astype(int)][m]; s.a[m, 3] = 255
    def trait(s, a, b, e, c, t=3):
        d = np.array(b, float) - a; u = np.clip(((xt - a[0]) * d[0] + (yt - a[1]) * d[1]) / max(1e-6, d @ d), 0, 1); s.pose(np.hypot(xt - a[0] - u * d[0], yt - a[1] - u * d[1]) <= e, c, t)
    def cerne(s, c=(28, 16, 28)):
        """Contour sombre, sauf sous la flottaison."""
        m = s.a[..., 3] > 0; o = nd.binary_dilation(m) & ~m & (yt < EAU); s.a[o] = [*c, 255]


def embleme(nom):
    """Figure du blason en 17 × 17, pour une voile : True là où l'on peint."""
    y, x = np.mgrid[0:17, 0:17] - 8.
    if nom == 'ardance':
        a = np.arctan2(-(y + .0), x); r = np.hypot(x, y); ray = (y < 0) & (r < 8.6) & (r > 5.4) & (np.abs(np.mod(a / math.pi * 6 + .5, 1) - .5) < .24 + .10 * (r < 7)); so = (r < 4.6) & (y < 2); mo = (y > -2.4) & (np.abs(x) < (y + 4) * .72) & (y < 8); tr = (y > -3.6) & (np.abs(x) < (y + 4) * .72 + 1.2) & (y < 8); co = mo & (np.abs(np.abs(x) - (y + 3) * .24 - .4) < .55) & (y < 5); return (ray | so) & ~tr | mo & ~co
    f = np.zeros(x.shape, bool)
    for a, b, r in ((0, -5, 3.4), (-4, -3, 3.3), (4, -3, 3.3), (-3.4, 0, 2.6), (3.4, 0, 2.6), (0, -1.4, 3.)): f |= np.hypot(x - a, y - b) < r
    f &= ~((np.abs(x + y * .6) < .5) & (y > -3) & (y < 1) & (x != 0)); return f | (np.abs(x) < 1.3) & (y > 0) & (y < 7) | (y >= 5) & (y < 8) & (np.abs(np.abs(x) - (y - 4) * 1.35) < 1.1)


def voile(s, cx, y0, l0, l1, h, gonfle, raies, emb, c_emb, ourlet, soleil, t, phase=0.):
    """Voile carrée gonflée : raies verticales, plis, ourlet et emblème. raies = [(matière, largeur)…]."""
    f = .5 + .5 * math.sin(t * 1.3 + phase); E = embleme(emb) if emb else None; total = sum(w for _, w in raies)
    for j in range(h):
        v = j / (h - 1); l = l0 + (l1 - l0) * v + gonfle * math.sin(math.pi * min(1, v * 1.05)) ** .8; dx = (1.5 + 1.2 * f) * math.sin(math.pi * v) * .9
        for i in range(int(round(cx - l + dx)), int(round(cx + l + dx)) + 1):
            u = (i - cx - dx) / l; y = y0 + j + int(round((2.2 + 1.4 * f) * (1 - u * u) * v ** 2)) - int(round(1.5 * v * u * u))
            if not (0 <= i < LT and 0 <= y < HT): continue
            p = (u * .5 + .5) * total * .999
            for m, w in raies:
                if p < w: break
                p -= w
            ton = 3.1 + 1.25 * soleil * u - .9 * (v < .07) + .7 * math.sin(math.pi * v) * (1 - abs(u)) + .45 * math.sin(u * 9 + v * 3 + t * .9 + phase) - .8 * (v > .9)
            c = m[int(np.clip(round(ton), 1, 5))]
            if j < 2 or j > h - 3 or abs(u) > 1 - 1.4 / l: c = ourlet[int(np.clip(round(ton), 1, 5))]
            s.a[y:y + 1 + (j < h - 1), i] = [*c, 255]        # deux rangées : pas de trou dans l'arrondi
    if E is not None:
        ey, ex = y0 + int(h * .50) - 8, int(round(cx + 1.8 * .9)) - 8
        for j in range(17):
            for i in range(17):
                if E[j, i]: s.a[ey + j, ex + i] = [*c_emb[3 + int(j < 8) - int((i > 8) == (soleil < 0) and i != 8)], 255]


def coque(s, x0, x1, pont, quille, c, rangs, lum, decal=1.4):
    """Coque en bordages : pont(x) et quille(x) donnent le haut et le bas ; chaque rang a son arête claire et son joint sombre."""
    for x in range(x0, x1 + 1):
        a, b = pont(x), quille(x)
        for y in range(int(round(a)), min(EAU, int(round(b)) + 1)):
            v = (y - a) / max(1., b - a) * rangs; q = v % 1; s.a[y, x] = [*c[int(np.clip(round(lum(x) + .9 * (q < .34) - 1.3 * (q > .78) - .28 * v + .35 * math.sin(x * .7 + int(v) * 5) ** 3), 0, 5))], 255]


def navire_ardance(t, soleil=1):
    s = Toile(); pont = lambda x: 95 - 15 * (x < 42) - 7 * (x > 108) - 3 * max(0, (x - 84) / 40) ** 2 - 2.5 * max(0, (42 - x) / 30); quille = lambda x: 130 - max(0, (x - 106)) ** 1.55 * .62 - max(0, (18 - x)) * 2.2
    for x, y0 in ((26, 46), (66, 10), (100, 26)): s.trait((x, y0), (x, 96), 1.15, NOIRCI, 3 + (soleil > 0)); s.a[y0 + 8:96, x + soleil, :3] = NOIRCI[5]
    for a, b in (((66, 12), (126, 88)), ((100, 28), (138, 84)), ((66, 12), (32, 80)), ((26, 48), (12, 78)), ((66, 40), (52, 94)), ((66, 40), (82, 94)), ((100, 48), (90, 92)), ((100, 48), (112, 88))): s.trait(a, b, .42, NOIRCI, 2)      # haubans
    R1, R2 = ROUGE, rvb('2e0c1a 4c1420 681a26 86262c a43a36 c85c4c')
    voile(s, 26, 50, 9, 11, 24, 2, [(R1, 3), (R2, 2), (R1, 3)], None, None, ORB, soleil, t, 1.)
    voile(s, 66, 15, 15, 18, 17, 2, [(R2, 2), (R1, 3), (R2, 2), (R1, 3), (R2, 2)], None, None, ORB, soleil, t, .4)
    voile(s, 66, 36, 20, 23, 44, 4, [(R2, 3), (R1, 3), (R2, 2), (R1, 8), (R2, 2), (R1, 3), (R2, 3)], 'ardance', ORB, ORB, soleil, t); voile(s, 100, 32, 12, 16, 46, 3, [(R1, 3), (R2, 2), (R1, 4), (R2, 2), (R1, 3)], None, None, ORB, soleil, t, 2.2)
    for x, y, l in ((66, 14, 17), (66, 35, 22), (100, 31, 14), (26, 49, 11)): s.trait((x - l, y), (x + l, y), .9, NOIRCI, 4)
    s.trait((112, 88), (140, 80), 1.3, NOIRCI, 4)                                                         # beaupré
    lum = lambda x: 2.6 + .9 * soleil * (x - 66) / 50.
    coque(s, 12, 126, pont, quille, NOIRCI, 6, lum)
    for x in range(12, 127):                                   # lisse dorée, ceinture de fer et rivets
        y = int(round(pont(x))); s.a[y - 1:y + 1, x] = [[*ORB[4], 255], [*ORB[2], 255]]
        for w, e in ((99, 2), (109, 2)):
            if quille(x) > w + 2 and w > y + 2: s.a[w:w + e, x] = [[*FERB[int(np.clip(round(lum(x) + .8), 1, 5))], 255], [*FERB[1], 255]]; x % 5 == 0 and s.a.__setitem__((w, x), [*FERB[5], 255])
    for x in range(22, 124, 17): m = (np.abs(xt - x) < 1.5) & (yt > pont(x) + 1) & (yt < min(EAU, quille(x))); s.pose(m, FERB, lum(x) + .6 - (xt > x))      # membrures de fer
    for x0, x1 in ((12, 42), (108, 126)):                      # créneaux des deux châteaux
        for x in range(x0, x1, 5): y = int(round(pont(x + 1))); s.a[y - 5:y - 1, x:x + 3] = [*NOIRCI[3], 255]; s.a[y - 5, x:x + 3] = [*NOIRCI[5], 255]
    for x in (17, 24, 31, 38): s.a[86:91, x - 1:x + 2] = [*ORB[1], 255]; s.a[87:91, x - 1:x + 1] = [*FEU[4], 255]; s.a[87, x] = [*FEU[5], 255]
    for i, x in enumerate(range(50, 104, 9)): s.a[103:107, x - 1:x + 3] = [*NOIRCI[0], 255]; s.a[104:106, x:x + 2] = [*FEU[2 + int(math.sin(t * 5 + i * 2) > 0)], 255]           # sabords : la braise dedans
    for j in range(7): w = 15 - j * 2; s.a[EAU - 7 + j, 118 - j:118 - j + w + j] = [*ORB[4 if j < 2 else 3 if j < 4 else 2], 255]                    # éperon de bronze
    s.trait((10, 79), (8, 70), .8, NOIRCI, 3); s.a[63:71, 5:11] = [*ORB[1], 255]; s.a[64:70, 6:10] = [*FEU[4], 255]; s.a[65:68, 7:9] = [*FEU[5], 255]; s.a[62, 6:10] = [*ORB[3], 255]       # fanal
    s.cerne(); rame = math.sin(t * 2.0)
    for i, x in enumerate(range(46, 108, 7)): a = (x, 110); b = (x - 7 - 4 * rame, EAU + 1 + max(0, -2.5 * math.cos(t * 2.))); s.trait(a, b, .7, CHENE_, 4); s.trait((b[0] + 1, b[1] - 2), b, 1.3, CHENE_, 3)
    return s.a


def navire_erigne(t, soleil=1):
    s = Toile(); cx = 70.; u_ = lambda x: (x - cx) / 56.; pont = lambda x: 102 - 9 * abs(u_(x)) ** 2 - 22 * abs(u_(x)) ** 7; quille = lambda x: 131 - 39 * abs(u_(x)) ** 5 - 8 * abs(u_(x)) ** 12
    s.trait((70, 12), (70, 104), 1.4, CHENE_, 3); s.a[16:104, 70 + soleil, :3] = CHENE_[5]
    for a, b in (((70, 16), (122, 84)), ((70, 16), (18, 84)), ((70, 22), (46, 100)), ((70, 22), (94, 100))): s.trait(a, b, .42, CHENE_, 1)
    voile(s, 70, 26, 29, 32, 56, 5, [(LIN, 3), (VERT, 4), (LIN, 3), (VERT, 3), (LIN, 12), (VERT, 3), (LIN, 3), (VERT, 4), (LIN, 3)], 'erigne', VERT[[0, 0, 1, 2, 3, 3]], CHENE_, soleil, t)
    s.trait((38, 25), (102, 25), 1.2, CHENE_, 4)
    lum = lambda x: 3.1 + .9 * soleil * u_(x); coque(s, 14, 126, pont, quille, CHENE_, 6, lum)
    for d in (-1, 1):                                          # étrave et étambot recourbés
        P_ = [(cx + d * (55 + 4.5 * math.sin(k * 1.9)) + d * k * 1.5, 76 - 20 * k) for k in np.linspace(0, 1, 9)]
        for a, b in zip(P_, P_[1:]): s.trait(a, b, 2.2 - .5 * (76 - a[1]) / 20, CHENE_, 4 if d == soleil else 2)
        for a, b in zip(P_, P_[1:]): s.trait((a[0] - d * 1.2, a[1]), (b[0] - d * 1.2, b[1]), .4, ORB, 3)
    for k in np.linspace(0, 1, 26): a = k * 5.6; r = 6.2 * (1 - k * .78); s.trait((9.5 + r * math.cos(a), 54 + r * math.sin(a) * .95), (9.5 + r * math.cos(a), 54 + r * math.sin(a) * .95), 1.2, CHENE_, 4)          # volute de poupe
    hx, hy = 131, 56                                           # tête de cerf à la proue, bois dorés
    s.trait((hx - 2, hy + 5), (hx, hy), 2.8, CHENE_, 4); s.trait((hx, hy - .5), (hx + 7, hy + 2.5), 2.3, CHENE_, 4); s.trait((hx + 6, hy + 2.5), (hx + 8, hy + 3), 1.4, CHENE_, 2); s.trait((hx - 2, hy - 2), (hx - 6, hy - 3), 1., CHENE_, 3); s.a[hy - 1, hx + 2] = [*ORB[5], 255]; s.a[hy, hx + 2] = [*CHENE_[0], 255]
    for a, b in (((0, -3), (-3, -9)), ((-3, -9), (-1, -16)), ((-2, -8), (3, -12)), ((-2.4, -12), (-7, -15)), ((2, -3), (4, -8)), ((4, -8), (9, -13)), ((4, -8), (8, -8))): s.trait((hx + a[0], hy + a[1]), (hx + b[0], hy + b[1]), .7, ORB, 4)
    for x in range(14, 127): y = int(round(pont(x))); s.a[y - 1:y + 1, x] = [[*CHENE_[5], 255], [*CHENE_[1], 255]]
    for i, x in enumerate(range(30, 114, 9)):                  # boucliers ronds : verts pour la Forêt, bleus pour la Montagne
        y = pont(x) + 3.5; d = np.hypot(xt - x, yt - y); c = (VERT, BLEU)[i % 2]; s.pose(d < 4.6, CHENE_, 0); s.pose(d < 3.9, c, 3 + .24 * ((xt - x) * soleil - (yt - y))); s.pose((d < 3.9) & (d > 3.), c, 4.4); s.pose(d < 1.2, ORB, 4)
    s.trait((24, 90), (17, EAU + 3), 1., CHENE_, 3); s.trait((18.5, 110), (16, EAU + 3), 2.1, CHENE_, 2)                # gouvernail de côté
    s.cerne(); return s.a


def flotter(im, a, x, y, t, s, ferme):
    """Pose un navire sur l'eau : reflet brisé, balancement, écume à la flottaison. (x, y) = milieu de la flottaison."""
    y = int(round(y + 1.1 * math.sin(t * 1.1 + s))); x0 = int(round(x)) - LT // 2; h = 46
    for j in range(1, h):                                      # reflet : la coque et le bas des voiles, écrasés
        sy = EAU - 1 - int(j * 1.75); q = int(round((1 + j * .07) * math.sin(j * .9 + t * 2.3 + s))); yy = y + j
        if sy < 0 or yy >= im.shape[0] or (j % 7 == 6 and j > 8): continue
        L = a[sy]; i = np.nonzero(L[:, 3])[0]; X = i + x0 + q; k = (X >= 0) & (X < im.shape[1]); f = .50 * (1 - j / h) + .04; im[yy, X[k]] = np.uint8(im[yy, X[k]] * (1 - f) + (L[i[k], :3] * .62 + np.array((30, 34, 66)) * .38) * f)
    coller(im, a[:EAU + 4], x0, y - EAU, (a[:EAU + 4, :, 3] > 0) & ((yt[:EAU + 4] < EAU) | (a[:EAU + 4, :, 3] > 0)))
    b = np.nonzero(a[EAU - 1, :, 3])[0]
    for i in range(b.min() - 3, b.max() + 5):
        X = i + x0; z = y + int(round(.8 * math.sin(i * .5 + t * 2.4)))
        if 0 <= X < im.shape[1] and 0 <= z < im.shape[0] - 2 and math.sin(i * 1.3 + t * 1.1) > -.55: im[z, X] = (255, 246, 234); (i > b.max() - 9) == ferme and im.__setitem__((z + 1, X), (222, 216, 226))


def ile(T_, graine=7):
    """Île du Serment, sur une couche d'indices : falaises de granit, prairie, cercle de pierres levées, escalier et deux pontons, un pour chaque camp."""
    im = np.zeros((H, LARGE), C.INDICE); yy, xx = np.mgrid[0:H, 0:LARGE]; cx, cy, rx, ry, mer = 300, 157, 82, 11, 187; X = np.arange(LARGE); b1 = N.bruit(1, LARGE, graine, 11)[0]; b2 = N.bruit(1, LARGE, graine + 1, 3.5)[0]; r = random.Random(graine)
    def rocher(x, y, l, h, g=0):
        for i in range(-l, l + 1):
            hh = h * (1 - abs(i / l) ** 1.8) * (1 + .18 * math.sin(i * 1.3 + x))
            for j in range(int(hh)): yj = y - j; (0 <= x + i < LARGE) and im.__setitem__((yj, x + i), P.i('granit', int(np.clip(3 - 1.5 * i / l + (j > hh - 2) - (j < 2), 0, 5))))
    u = (X - cx) / (rx + 15.); haut = cy + ry * np.sqrt(np.clip(1 - ((X - cx) / rx) ** 2, 0, 1)) + 1.2 * b2; dehors = np.abs(X - cx) > rx - 3; haut = np.where(dehors, cy + 2 + np.maximum(0, np.abs(X - cx) - rx + 3) ** 1.18 * 1.35 + 1.5 * b2, haut); bas = mer - 5 * np.clip(np.abs(u), 0, 1) ** 3 + 1.5 * b1
    m = (yy >= haut) & (yy < bas); W_ = xx + 7 * N.bruit(H, LARGE, graine + 4, 9, 9); col = np.sin(W_ * .36) + .6 * np.sin(W_ * .83 + 1.3); g = np.cos(W_ * .36) + .6 * np.cos(W_ * .83 + 1.3)                         # falaise en colonnes
    ton = 2.7 - .8 * g + .5 * col - .022 * (yy - 165) + .25 * N.bruit(H, LARGE, graine + 5, 3, 2) - 1.5 * (col < -1.15) - .7 * (np.mod(yy + 2 * np.sin(W_ * .1), 9) < 1.2); im[m] = P.tons('granit', np.clip(np.round(ton), 0, 5).astype(int))[m]
    k = m & (yy > bas - 4); im[k] = P.tons('granit', 1 + (np.sin(xx * .8) > .4))[k]; k = m & (yy > bas - 6) & (yy <= bas - 4) & (np.sin(xx * .5) > -.3); im[k] = P.i('pre', 1)
    fond_ = cy - ry * np.sqrt(np.clip(1 - ((X - cx) / rx) ** 2, 0, 1)) + .8 * b2 - 5 * np.exp(-((X - cx + 10) / 44.) ** 2); pl = (yy >= fond_) & (yy <= haut + 1) & (np.abs(xx - cx) < rx)            # la prairie, vue d'un peu plus haut
    v = (yy - fond_) / np.maximum(1, haut - fond_); q = N.bruit(H, LARGE, graine + 8, 12, 3); im[pl] = P.tons('pre', np.clip(np.round(3.2 + .9 * q + .8 * (v < .12) - .5 * (v > .85)), 1, 5).astype(int))[pl]
    pend = haut + 2.5 + 2.2 * np.abs(np.sin(X * .31)) + 2.6 * np.clip(b1, 0, 2); k = (yy > haut - 1) & (yy < pend) & (np.abs(xx - cx) < rx + 9) & m; im[k] = P.tons('pre', np.clip(np.round(3.4 - (yy - haut) * .5), 1, 4).astype(int))[k]
    ch = pl & (np.hypot((xx - cx) / 60., (yy - cy - 1) / 6.4) < 1) & (np.hypot((xx - cx) / 52., (yy - cy - 1) / 4.9) > 1); im[ch] = P.tons('craie', 3 + (q > .2))[ch]                    # le sentier qui fait le tour du cercle
    def ombre(x, y, l): k = pl & (np.hypot((xx - x - 4) / l, (yy - y - 1) / 1.9) < 1); im[k] = P.i('pre', 1)
    def pierre(x, y, l, h, pen=0., s=0):
        ombre(x, y, l + 5)
        for j in range(h):
            w = l * (1 - .30 * (j / h) ** 2) * (1 if j < h - 2 else .72); c0 = x + pen * j
            for i in range(int(round(c0 - w)), int(round(c0 + w)) + 1):
                e = (i - c0) / w; n = 2.6 + 1.5 * (-e) * (1 if x > cx else -1) - .6 * (math.sin(j * .55 + s * 3 + i * .8) > .78) + .9 * (j > h - 3); im[y - j, i] = P.i('granit', int(np.clip(round(n), 0, 5)))
            if j < 3 + s % 3: im[y - j, int(c0 - w):int(c0 - w) + 2 + s % 2] = P.i('pre', 2)
            im[y - j, int(round(c0 + (w if x < cx else -w)))] = P.i('granit', 5 if j > h * .3 else 4)
    pin = lambda x, y, h: [im.__setitem__((y - j, x + int(h * .10 * (j / h) ** 2)), P.i('poutre', 1)) for j in range(h)] and [im.__setitem__((slice(y - h + dy, y - h + dy + 2 + (abs(i) < w * .6)), x + dx + i), P.i('sapin', 2 + (i * (1 if x < cx else -1) > 0) + (dy < 1))) for dx, dy, w in ((2, 0, 7), (-3, 5, 7), (5, 6, 6), (0, 10, 5)) for i in range(-w, w + 1)]
    pin(234, 156, 25); pin(247, 153, 19); pin(366, 156, 23)
    A = [(x, y, l, h, p) for x, y, l, h, p in ((272, 151, 3.4, 22, 0), (287, 150, 3.2, 23, 0), (313, 150, 3.2, 23, 0), (328, 151, 3.4, 22, 0), (257, 154, 3.6, 21, .05), (343, 154, 3.6, 22, -.04))]
    for i, (x, y, l, h, p) in enumerate(A): pierre(x, y, l, h, p, i)
    for x0, x1, y in ((267, 292, 128), (308, 333, 128)):       # deux linteaux
        for x in range(x0, x1): im[y - 1 + (x in (x0, x1 - 1)):y + 4, x] = [P.i('granit', k) for k in (5, 4, 3, 2, 1)][(x in (x0, x1 - 1)):]
    ombre(300, 158, 15); im[152:159, 292:296] = P.i('granit', 2); im[152:159, 305:309] = P.i('granit', 2); im[152:159, 292] = P.i('granit', 4); im[152:159, 308] = P.i('granit', 4)     # la table du serment
    for j, (a, b, n) in enumerate(((288, 313, 5), (287, 314, 4), (287, 314, 2), (289, 312, 1))): im[148 + j, a:b] = P.i('granit', n)
    im[146:148, 297:304] = P.i('craie', 5); im[147, 297:304] = P.i('craie', 3)
    for i, (x, y, l, h, p) in enumerate(((244, 159, 4.2, 26, .05), (356, 159, 4.2, 27, -.06), (264, 165, 4.4, 15, -.10), (337, 165, 4.4, 17, .05))): pierre(x, y, l, h, p, i + 7)
    for i in range(19):                                        # l'escalier taillé dans la falaise, face au spectateur
        y, x = 168 + i, int(300 + 5 * math.sin(i * .33)); w = 5 + i // 7
        if y < bas[300]: im[y, x - w:x + w + 1] = P.i('craie' if i % 3 == 0 else 'granit', 4 if i % 3 == 0 else 3 - (i % 3 == 2)); im[y, x - w - 1] = P.i('granit', 1); im[y, x + w + 1] = P.i('granit', 0)
    for d in (-1, 1):                                          # les pontons
        x0 = cx + d * 86
        for i in range(25): x = x0 + d * i; im[181, x] = P.i('poutre', 5); im[182, x] = P.i('poutre', 4 if i % 4 else 2); im[183, x] = P.i('poutre', 1)
        for i in (3, 12, 23): im[177 if i == 23 else 181:189, x0 + d * i] = P.i('poutre', 3); im[183:189, x0 + d * i + 1] = P.i('poutre', 1)
    for x, y, l, h in ((208, 190, 7, 8), (222, 192, 5, 5), (392, 190, 8, 9), (378, 193, 5, 5), (262, 191, 6, 5), (338, 191, 7, 6)): rocher(x, y, l, h)
    return im


if __name__ == '__main__':
    from PIL import Image
    z = np.zeros((HT, 2 * LT, 3), np.uint8) + np.array((170, 180, 214), np.uint8); coller(z, navire_ardance(.4, 1), 0, 0); coller(z, navire_erigne(.4, 1)[:, ::-1], LT, 0); Image.fromarray(z).resize((8 * LT, 4 * HT), 0).save(sys.argv[1])
