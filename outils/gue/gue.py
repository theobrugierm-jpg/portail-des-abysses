"""Le gué de la Vervonne (chapitre 2, scène 2), à midi. La rivière vient du fond vers nous ; on la traverse de gauche à droite sur de grandes pierres plates.
Mêmes repères que ../crete/crete.py : scène de 320 x 180 dans un décor de 560 x 308. Demande numpy, Pillow et scipy.
Usage : python3 gue.py dossier -> image de contrôle ; `gue(n)` donne l'image n (0 à 15) de la boucle ; PIERRES = où poser les pieds."""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'crete')]
import crete as C, pin as A
from camp import B, D, Toile, rampe, hx, X0, Y0, L, H, SX, SY, ombre

rgb = C.rgb
FOND = 70                                                   # là où la rivière disparaît entre les collines
EAU = rgb('123c54 1c5870 2c7c92 48a4b0 7cccc8 b8ece0 f8fffa')
GALET = rgb('4c4440 6e645a 94887a b8ac98 dcd0b8')
AULNE = rgb('143228 1f4c34 34703c 5c9844 94c454 ccE478'.lower())
SAULE = rgb('1c3a30 2e5c3e 508448 84ac54 bcd474')
# pierres du gué : x, y du dessus, demi-largeur
PIERRES = ((8, 160, 14), (40, 163, 13), (71, 160, 14), (103, 164, 13), (135, 161, 15), (168, 165, 13), (199, 161, 14), (230, 164, 13), (261, 160, 14), (290, 163, 13))
u_ = lambda y: np.clip((y - FOND) / 100, 0, 3)
milieu = lambda y: 158 + 26 * np.sin((y - FOND) / 17.) * np.clip(1 - (y - FOND) / 60, 0, 1)
demi = lambda y: 5 + 141 * u_(y) ** 1.25 - 46 * np.clip((y - 178) / 100, 0, 2) ** 1.0
gauche = lambda y: milieu(y) - demi(y) + 3 * np.sin(y / 6.3) * u_(y) + 5 * np.sin(y / 17. + 1) * u_(y)
droite = lambda y: milieu(y) + demi(y) + 3 * np.sin(y / 5.1 + 2) * u_(y) + 5 * np.sin(y / 14.) * u_(y)


def boules(a, l, pal, g, brume=0.):
    """Feuillage en boules, du fond vers l'avant : (x, y, rayon, ton)."""
    r = random.Random(g); ciel = rgb('b4d8e0')[0]
    for x, y, R, ton in l:
        q, e = r.random(), r.random(); X1, X2, Y1, Y2 = max(0, int(x - R * 1.3) + X0), min(L, int(x + R * 1.3) + X0 + 2), max(0, int(y - R * 1.3) + Y0), min(H, int(y + R * 1.3) + Y0 + 2)
        if X1 >= X2 or Y1 >= Y2: continue
        u, v = (SX[Y1:Y2, X1:X2] - x) / R, (SY[Y1:Y2, X1:X2] - y) / R; f = np.hypot(u, v * 1.08) < 1 + .11 * np.sin(np.arctan2(v, u) * 7 + q * 6) + .05 * np.sin(np.arctan2(v, u) * 15 + e * 6)
        s = 2 + ton + 1.35 * (u * .5 - v) + .4 * np.sin(u * 6 + q * 9) * np.sin(v * 6 + e * 9) * (R > 4); c = pal[np.clip(np.round(s), 0, len(pal) - 1).astype(int)] * (1 - brume) + ciel * brume; z = a[Y1:Y2, X1:X2]; z[f] = c[f]


def collines(a):
    """Les deux versants boisés, du plus loin au plus près."""
    r = random.Random(5)
    for d in range(8):                                      # d = 0 au fond ; les arbres s'écartent et grandissent vers nous
        k = d / 7; R = 3 + 8.5 * k; pied = FOND + 1 + 23 * k ** 1.5; haut = 6 + 40 * k ** 1.15
        for cote in (-1, 1):
            b = float(gauche(pied) if cote < 0 else droite(pied)); l = []
            for i in range(int(330 / R)):
                x = b + cote * (R * .9 + i * R * 1.02); monte = min(1, .35 + i * R / (46 + 60 * k)) * haut * (1 + .13 * math.sin(x / 19 + d) + .17 * math.sin(x / 7.3 + d * 2) * (d > 2))
                for j in range(int(monte / (R * .95)) + 1): l.append((x + r.uniform(-.3, .3) * R, pied - R * .5 - (monte - j * R * .95), R * r.uniform(.85, 1.2), .5 - .85 * j * R / max(8, monte) + r.uniform(-.3, .3)))
            l.sort(key=lambda q: q[1]); pal = C.ARBRES[(0, 1, 2, 1)[(d + (cote > 0)) % 4]] if d < 6 else AULNE[:5]; boules(a, l, pal, d * 2 + (cote > 0), .62 * (1 - k) ** 1.4)
            for i in range(0, int(300 / R), 3):               # quelques troncs dans l'ombre, au bord de l'eau
                x = b + cote * (R * 1.2 + i * R * 1.05 + r.uniform(-2, 2))
                if d > 3: C.px(a, x, pied - R * .7, rgb('2c2a30')[0] * (1 - .3 * (1 - k)) + 30 * (1 - k), max(1, round(R / 5)), int(R * .7))


def eau(a, n):
    """L'eau : fond de galets sur les bords, vert profond au milieu, courant vers nous, reflets et éclats."""
    y = SY; t = 2 * np.pi * n / 16; g, d = gauche(y), droite(y); m = (y > FOND) & (SX > g) & (SX < d); s = (SX - (g + d) / 2) / np.maximum(1, (d - g) / 2); pers = np.log(np.maximum(1, y - FOND + 6)); k = u_(y)
    prof = 1 - np.abs(s) ** 3
    v = 3.0 - 1.35 * prof * np.clip(k * 1.5, 0, 1) + .42 * np.sin(s * 5 + pers * 7 - t) + .30 * np.sin(s * 11 - pers * 12 - t + 1.3) + .26 * np.sin(SX / (4 + 9 * k) + np.sin(y / 3.1) * 1.2 + 2 * t)
    v += 1.0 * np.clip(1 - (y - FOND) / 26, 0, 1); vert = np.clip(1 - (y - FOND) / 44, 0, 1) * (np.abs(s) > .38 + .06 * np.sin(y * 1.3 + t))
    c = EAU[np.clip(np.round(v), 0, 4).astype(int)]
    ombre_ = vert > .02; c[ombre_] = (c * .45 + rgb('1f4c34')[0] * .55)[ombre_]                                             # reflet des arbres au fond
    bas = np.minimum(SX - g, d - SX) / (3 + 15 * k); q = D.bruit(61, 2.2, 1.3) + .4 * D.bruit(62, 5, 2); gal = (bas < 1.15 + .3 * D.bruit(63, 9, 3)) & (y > 92); z = GALET[np.clip(np.round(2 + 1.1 * q), 0, 4).astype(int)]; f = np.select([bas < .3, bas < .7], [.62, .42], .2)[..., None]; c = np.where(gal[..., None], c * (1 - f) + z * f, c)
    # traits de courant, plus longs près de nous
    e = np.sin(SX / (2.5 + 5.5 * k) + 2.7 * np.sin(np.floor(y) * 2.4) + 1.7 * np.sin(np.floor(y) * .77) + t) + np.sin(np.floor(y) * 1.9 - 2 * t + .6 * np.sin(SX / 23.)) * (.8 + .2 * np.sin(SX / 31. + y / 12.)); c[(e > 1.66) & (y > FOND + 4)] = EAU[5]; c[(e > 1.90) & (y > FOND + 4)] = EAU[6]; c[(e < -1.80) & (y > 100)] = EAU[1]
    rive = np.minimum(SX - g, d - SX); ec = (rive < 1.6 + 1.1 * np.sin(y / 2.3 + SX / 5 - t)) & (y > 84); c[ec] = EAU[5]
    a[m] = c[m]


def rapide(a, n):
    """Un petit seuil de pierres au second plan : l'eau y casse en blanc."""
    t = 2 * math.pi * n / 16; r = random.Random(8); y0 = 106
    g, d = int(gauche(y0)), int(droite(y0))
    for x in range(g + 1, d):
        y = y0 + round(2.2 * math.sin(x / 9) + 1.2 * math.sin(x / 3.7)); h = 3 + round(1.4 * math.sin(x * 1.7 + t) + 1.2 * math.sin(x / 2.9 - 2 * t))
        for j in range(max(1, h)): C.px(a, x, y + j, EAU[6 if j < h - 1 and (x + j + n) % 5 else 5])
        if (x * 7 + n * 3) % 11 == 0: C.px(a, x, y + h + 2, EAU[6])
        if (x * 5 + n) % 16 == 0: C.px(a, x, y - 1 - n % 3, EAU[6])
    for i in range(int((d - g) / 11)):
        x = g + 6 + i * 11 + r.uniform(-3, 3); caillou(a, x, y0 + r.uniform(-1, 3), r.uniform(2.6, 5), r.uniform(2, 3.4), i)


def caillou(a, x, y, w, h, g):
    d = np.hypot((SX - x) / w, (SY - y) / h) + .1 * np.sin(np.arctan2(SY - y, SX - x) * 5 + g); m = (d < 1) & (SY < y + h * .55); v = 2.4 + 1.5 * ((SX - x) / w * .4 - (SY - y) / h); R = np.array(D.ROCHE, float); a[m] = R[np.clip(np.round(v), 0, len(R) - 1).astype(int)][m]; b = m & (SY > y + h * .55 - 1.2); a[b] = R[0]


def pierres(a, n):
    """Les pierres plates du gué : dessus clair et sec, mousse, flanc mouillé, écume en amont et sillage en aval."""
    t = 2 * math.pi * n / 16; R = np.array(D.ROCHE, float); M = np.array(D.HERBE, float)
    for i, (x, y, w) in enumerate(PIERRES):
        ang = np.arctan2((SY - y) * 3, SX - x); f = 1 + .07 * np.sin(ang * 3 + i * 2) + .05 * np.sin(ang * 7 + i)
        s = np.hypot((SX - x) / (w + 5), (SY - y - 7) / 5.5); o = (s < f) & (SY > y); a[o] = a[o] * .55 + EAU[0] * .3                      # ombre dans l'eau
        for j in range(24):                                 # sillage en deux branches qui descend le courant
            for c in (-1, 1):
                X = x + c * (w * .9 + j * .35) + 1.3 * math.sin(j * .7 - 2 * t + i); Y = y + 6 + j * .95
                if (j - n + i * 3) % 8 < 5 - j // 7: C.px(a, X, Y, EAU[6 if j < 9 else 5], 2 if j < 12 else 1)
        dessus = np.hypot((SX - x) / w, (SY - y) / 4.2) < f; flanc = np.zeros_like(dessus)
        for j in range(1, 7): flanc |= np.roll(dessus, j, 0)
        flanc &= ~dessus; v = 1.1 + .9 * (SX - x) / w + .5 * np.sin(SX * .9 + i * 2) - .22 * (SY - y - 3); a[flanc] = R[np.clip(np.round(v), 0, 3).astype(int)][flanc]
        mouille = flanc & ~np.roll(flanc, -2, 0); a[mouille] = R[0] * .7 + EAU[0] * .3
        v = 3.6 + .5 * (SX - x) / w - .35 * (SY - y) / 4 + .5 * D.bruit(70 + i, 5, 1.6); a[dessus] = R[np.clip(np.round(v), 2, len(R) - 1).astype(int)][dessus]
        b = dessus & ~np.roll(dessus, 1, 0); a[b] = R[-1]; mo = dessus & (D.bruit(80 + i, 4, 1.4) + .9 * ((SX - x) / w * (1 if i % 2 else -1)) > .95); a[mo] = M[2]; a[mo & ~np.roll(mo, 1, 0)] = M[3]
        fe = dessus & (np.abs(SX - x + (3 if i % 2 else -4) + 2 * np.sin(SY * 1.1 + i)) < .6); a[fe] = R[1]
        pied = flanc | dessus; ec = (np.roll(pied, 1, 0) & ~pied) | ((np.roll(pied, 1, 1) | np.roll(pied, -1, 1)) & ~pied & (SY > y + 2)); ec &= np.sin(SX * .8 + t + i) + np.sin(SX * .33 - 2 * t) > -.9; a[ec] = EAU[6]


def rives():
    """Berges : herbe grasse, plage de galets, traces de bottes, saule à gauche, roseaux à droite."""
    t = Toile(L, H); r = random.Random(6); g, d = gauche(SY), droite(SY); terre = (SY > 92) & ((SX < g + .5) | (SX > d - .5)); t.op[:] = False; ec = np.where(SX < 160, g - SX, SX - d)
    haut = 92 + 3 * np.sin(SX / 13.) + 2 * np.sin(SX / 5.); terre &= SY > haut
    v = 2.5 - .8 * np.clip((SY - 200) / 70, 0, 1) + .42 * D.bruit(22, 13, 4) + .18 * D.bruit(23, 3, 1.2) - .9 * (SY < haut + 6 + 3 * D.bruit(24, 8, 3)); k = np.clip(np.round(v), 1, 3).astype(int); t.px[terre] = np.array(D.HERBE, np.uint8)[k][terre]
    plage = terre & (ec < 8 + 24 * np.clip((SY - 110) / 50, 0, 1) * np.exp(-((SY - 160) / 34.) ** 2) + 4 * D.bruit(26, 9, 3)); q = 2.4 + 1.2 * D.bruit(61, 2.2, 1.3) + .5 * D.bruit(62, 5, 2) - .8 * (ec < 3); t.px[plage] = np.uint8(GALET[np.clip(np.round(q), 0, 4).astype(int)])[plage]
    sable = plage & (np.abs(SY - 163 - 2 * np.sin(SX / 9.)) < 8 + 2 * D.bruit(27, 6, 2)) & (ec > 3); t.px[sable] = np.uint8(rgb('b89c70')[0]); t.px[sable & (D.bruit(28, 4, 1.4) > .5)] = np.uint8(rgb('cdb488')[0]); t.px[sable & (D.bruit(28, 4, 1.4) < -.7)] = np.uint8(rgb('9c8058')[0])
    sentier = terre & ~plage & (np.abs(SY - 164 - 2 * np.sin(SX / 17.)) < 6.5 + 2.2 * D.bruit(29, 7, 2.5)) & (ec > 0); sentier &= D.bruit(30, 5, 2) > -1.1
    t.px[sentier] = np.uint8(rgb('94764c')[0]); t.px[sentier & (D.bruit(28, 4, 1.4) > .6)] = np.uint8(rgb('a88a5c')[0]); t.px[sentier & ~np.roll(sentier, 1, 0)] = np.uint8(rgb('745a3c')[0]); plage |= sentier
    bord = terre & ~plage & (np.roll(plage, 1, 0) | np.roll(plage, 2, 1) | np.roll(plage, -2, 1)); t.px[bord] = D.HERBE[1]
    t.op = terre & ~plage; B.herber(t, np.where(t.op, k, 0), ((160, 160, 190, 30),)); t.op = terre.copy(); t.px[~terre] = 0
    for i, (x, y) in enumerate(((-66, 166), (-54, 160), (-42, 167), (-30, 161), (-18, 167), (312, 160), (323, 167), (335, 160), (347, 167), (359, 161))):      # les bottes entrent dans l'eau et ressortent en face
        for (ox, a_, b_) in ((0, 3.4, 1.7), (-4.6, 1.8, 1.4)): m = np.hypot((SX - x - ox) / a_, (SY - y) / b_) < 1; t.px[m & terre] = np.uint8(rgb('4c382c')[0]); t.px[m & terre & ~np.roll(m, -1, 0)] = np.uint8(rgb('cdb488')[0])
    for i in range(80):
        x, y = r.uniform(-118, 438), r.uniform(104, 280); X, Y = int(x) + X0, int(y) + Y0
        if terre[Y, X] and not plage[Y, X] and ec[Y, X] > 6:
            c = r.choice((('d8a028', 'fce468'), ('b85c98', 'f0a8d0'), ('c8d0e8', 'ffffff')))
            for j in range(r.randrange(2, 5)): u, w = round(x + r.uniform(-4, 4)) + X0, round(y + r.uniform(-2, 2)) + Y0; t.pt(u, w, hx(c[0])); t.pt(u, w - 1, hx(c[1])); t.pt(u, w + 1, D.HERBE[1])
    B.planter(t, rochers=((-20, 128, 13, 9, 5), (-46, 212, 24, 18, 6), (10, 232, 13, 9, 7), (345, 130, 15, 11, 8), (366, 226, 26, 19, 9), (332, 240, 12, 8, 11)), fougeres=((-92, 150, 5, 15), (-76, 236, 9, 18), (404, 150, 6, 15), (398, 250, 10, 18), (-104, 270, 11, 20)))
    t.op = terre | (t.px.sum(2) > 0); return t


def saule(n):
    """Le vieux saule penché sur l'eau, à gauche : tronc de pin.py, longs rameaux qui pendent et se balancent."""
    if 'b' not in _s:
        a = np.zeros((H, L, 3)); o = np.zeros((H, L), bool); E = np.array(rampe('1a1420 3c3034 625048 8a7058 b4987a d8c09c'), float)
        for q in (((-62, 96, 8), (-44, 66, 6), (-20, 48, 4), (10, 40, 2.5), (34, 44, 1.2)), ((-68, 90, 7), (-78, 58, 5), (-92, 34, 3)), ((-60, 84, 6), (-50, 50, 4.5), (-52, 22, 3), (-46, 4, 1.5)), ((-40, 62, 4), (-24, 30, 3), (-10, 18, 1.4))): A._bois(a, o, q, E, 2)
        A._bois(a, o, ((-88, 152, 20), (-84, 142, 16), (-80, 126, 14), (-72, 108, 13), (-62, 90, 10)), E, 1)
        for q in (((-84, 144, 8), (-70, 152, 5), (-58, 154, 2)), ((-88, 144, 9), (-102, 153, 5), (-114, 156, 2)), ((-86, 146, 9), (-82, 157, 5), (-76, 161, 1.6))): A._bois(a, o, q, E, 4)
        _s['b'] = a, o
    b, ob = _s['b']; a, o = b.copy(), ob.copy(); r = random.Random(4); f = 2 * math.pi * n / 16
    l = []
    for i in range(520):
        x = r.uniform(-122, 44); e = 1 - ((x + 45) / 92) ** 2
        if e <= 0: continue
        l.append((x, 46 - 46 * math.sqrt(e) + r.uniform(0, 40) * (1 if x < 0 else .6), r.uniform(26, 62) * (1 if x < 14 else .72), r.random(), r.random()))
    l.sort(key=lambda q: q[1] + q[2] * .5 - 20 * q[3])
    for x, y, h, p, q in l:
        for j in range(int(h)):
            u = j / h; X = x + 2.4 * math.sin(u * 2 + p * 6) + 2.6 * u * u * math.sin(f + x / 26 + p * 1.4); Y = y + j; k = int(np.clip(round(3.5 - 1.5 * u - 1.6 * (p < .4) + .8 * (x > -60) * (1 - u) + .9 * math.sin(j * 1.1 + q * 6)), 0, 4)); XX, YY = round(X) + X0, round(Y) + Y0
            if 0 <= XX < L - 1 and 0 <= YY < H and Y < 142:
                a[YY, XX] = SAULE[k]; o[YY, XX] = True
                if j % 3 == int(q * 3): s = XX + (1 if j % 2 else -1); s = min(L - 1, max(0, s)); a[YY, s] = SAULE[min(4, k + 1)]; o[YY, s] = True
    return a, o


def roseaux(a, n, l, g=3):
    """Touffes de roseaux et massettes, qui plient ensemble avec le vent. l = [(x, y, nombre, hauteur)]."""
    r = random.Random(g); f = 2 * math.pi * n / 16; V = rgb('1c3a2c 34603a 5c8c44 94b458 ccd884')
    for x, y, nb, ht in l:
        for i in range(nb):
            X, h, p, ph = x + r.gauss(0, nb * .42), ht * r.uniform(.6, 1.12), r.uniform(-5, 5), r.random(); Y = y + r.uniform(-3, 3); c = r.randrange(0, 3); v = 1.8 * math.sin(f + X / 21 + ph)
            for j in range(int(h)):
                u = j / h; C.px(a, X + (p + v) * u * u, Y - j, V[min(4, c + (u > .35) + (u > .8))], 2 if u < .5 and c else 1)
            if i % 4 == 0:
                for j in range(6): C.px(a, X + p + v, Y - h - j + 3, rgb('5c3420 7e4a2a')[int(j > 2)], 2)
                C.px(a, X + p + v, Y - h - 4, V[3])


_s = {}
def gue(n=0):
    if 'f' not in _s:
        m = C.MOMENTS['matin']; a = C.ciel(m, 0); h = C.HORIZON; C.monts(a, m); a = np.roll(a, 6, 0); a[:6] = a[6]; a[SY > FOND - 6] = C.ARBRES[2][1]; collines(a); _s['f'] = a; _s['r'] = rives()
        o = SY > 78; k = _s['r']; _s['v'] = k
    a = _s['f'].copy(); eau(a, n); rapide(a, n); t = _s['r']; p = B.vent(t.px, n); a[t.op] = p[t.op]
    pierres(a, n); roseaux(a, n, ((236, 127, 12, 30), (250, 136, 22, 40), (268, 145, 24, 45), (222, 118, 9, 22), (211, 110, 6, 15), (82, 126, 8, 19), (68, 134, 10, 24), (98, 113, 5, 12)))
    s, o = saule(n); a[o] = s[o]
    roseaux(a, n, ((-78, 290, 26, 44), (-108, 284, 20, 52), (420, 292, 26, 56), (384, 296, 18, 40)), 9)
    for i, (x, y, f) in enumerate(((112, 134, 0), (214, 140, 2.4))):                                                    # libellules bleues
        g = 2 * math.pi * n / 16 + f; X, Y = x + 13 * math.sin(g), y + 4 * math.sin(2 * g); s = 1 if math.cos(g) > 0 else -1
        for j in range(5): C.px(a, X - s * j, Y, rgb('1c4c9c 58b4e8')[int(j % 2 == 0)])
        w = -1 if n % 2 else 1; [C.px(a, X - s, Y + w * j, rgb('e4f8fc')[0]) for j in (1, 2)]; C.px(a, X - 2 * s, Y + w * 2, rgb('e4f8fc')[0])
    return np.uint8(np.clip(a, 0, 255))


if __name__ == '__main__': Image.fromarray(gue(0)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/gue.png')
