"""La rive à l'aube (chapitre 2, scène 6) : on regarde de sous les saules, par-dessus la rivière embrumée. En face, le fort se découpe
sur le ciel et les cavaliers de Samson arrivent à contre-jour par la route du sud. Mêmes repères que ../gue/gue.py (320 x 180 dans 560 x 308).
Usage : python3 rive.py dossier -> image de contrôle ; `rive(n)` = image n (0 à 15) de la boucle ; `sol(x)` = où poser les pieds. Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'crete'), os.path.join(ICI, '..', 'gue')]
import crete as C, pin as A
from camp import B, D, Toile, X0, Y0, L, H, SX, SY
rgb = C.rgb
CIEL = rgb('2c3060 3e3c74 5a4a88 805a94 aa6c98 d08494 eca08c f8c08c fcdc9c fff0c0')
NOIR = rgb('1c1a34 28244a 383060 544478')                   # le contre-jour : jamais noir, un violet profond
EAU = rgb('2a3260 3e4478 5c5c90 8c78a4 c494a4 f0b89c fce4b0')
BRUME = rgb('d8b4c0')[0]
SAULE = rgb('161c34 20304a 2e4a58 4c6c60 8c9468 d8bc7c')
HERBE = rgb('141a30 1e2c42 2c4450 44605a 7c8464 c8a870')
BOIS = rgb('18142a 2c2238 483448 6c4c54 9c7064 e0a87c')
SOLEIL = (251, 68); HOR = 100; EAU_H = 112
sol = lambda x: 160 + 2 * math.sin(x / 31)
_s = {}


def forme(polys, x, y, l, h, ech=8):
    """Une silhouette nette : polygones ou ('t', points, épaisseur), dessinés en grand puis réduits. Rend un masque du décor."""
    im = Image.new('L', (l * ech, h * ech)); d = ImageDraw.Draw(im)
    for p in polys:
        if p[0] == 't': q = [(a * ech, b * ech) for a, b in p[1]]; d.line(q, fill=255, width=round(p[2] * ech), joint='curve'); [d.ellipse([a - p[2] * ech / 2, b - p[2] * ech / 2, a + p[2] * ech / 2, b + p[2] * ech / 2], fill=255) for a, b in q]
        else: d.polygon([(a * ech, b * ech) for a, b in p], fill=255)
    m = np.array(im.resize((l, h), Image.BOX)) > 118; g = np.zeros((H, L), bool); X, Y = round(x) + X0, round(y) + Y0; x1, y1, x2, y2 = max(0, X), max(0, Y), min(L, X + l), min(H, Y + h)
    if x2 > x1 and y2 > y1: g[y1:y2, x1:x2] = m[y1 - Y:y2 - Y, x1 - X:x2 - X]
    return g


def courbe(pts, k=6):
    """Contour fermé et souple qui passe par les points."""
    n = len(pts); o = []
    for i in range(n):
        a, b, c, d = (np.array(pts[(i + j) % n], float) for j in (-1, 0, 1, 2))
        for u in np.arange(k) / k: o.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return o


def membre(pts):
    """Membre qui s'affine : (x, y, épaisseur) successifs."""
    o = []
    for (xa, ya, a), (xb, yb, b) in zip(pts, pts[1:]): o += [('t', [(xa + (xb - xa) * u, ya + (yb - ya) * u)] * 2, a + (b - a) * u) for u in np.linspace(0, 1, 14)]
    return o


def cavalier(a, x, y, n, g=0, qui='lance', ech=.62, pas=None):
    """Un cavalier à contre-jour, tourné vers le fort. Dessin sur 100 de haut (les sabots à 100), en couches : chacune garde un ton, le soleil souligne les bords.
    qui = 'samson' (d'après son sprite : cheveux en épis, épaulières, grande cape, l'épée géante sur l'épaule), 'lance', 'etendard' ou 'casque'."""
    w = 2 * math.pi * n / 16 + g; t = 1.8 * math.sin(w); q = 2.4 * math.sin(w + 1); v = math.sin(w + 2); s = .7 * math.sin(w); chef = qui == 'samson'; f = max(0, math.sin(w)) * 3; e = lambda px, py: (px + t * .25, py + t * (1 if px < 12 else .6 if px < 24 else .25))
    C = []                                                  # (formes, ton)
    def patte(hx_, l, ph, ton):
        """Une jambe au pas : posée, elle recule sous le corps ; levée, elle plie et revient vers l'avant."""
        u = (pas + ph) % 1; av = u >= .6; k = (u - .6) / .4 if av else u / .6; d = (9 - 18 * k) if not av else (-9 + 18 * k); lv = 9 * math.sin(math.pi * k) if av else 0; hx2 = hx_ - d; g_ = 3.5 * math.sin(math.pi * k) if av else 0
        C.append((membre([(hx_, 60, l), ((hx_ * 1.2 + hx2 * .8) / 2 - g_, 71 - lv * .3, l * .6), ((hx_ * .6 + hx2 * 1.4) / 2 + (4 if hx_ > 50 else 0), 81 - lv * .6, 4.6), (hx2 + (3 if av else 0), 92 - lv, 3.2)]) + [[(hx2 - 3, 93 - lv), (hx2 + 3, 93 - lv), (hx2 + 3.5, 100 - lv), (hx2 - 4.5, 100 - lv)]], ton))
    if pas is not None: patte(67, 13, .0, 0); patte(29, 9, .75, 0)
    else:
        C.append((membre([(66, 60, 13), (63, 71, 7.5), (69, 80, 4.6), (66, 92, 3.2)]) + [[(63, 93), (68, 93), (69, 100), (61.5, 100)]], 0))                       # jambes du côté caché
        if qui in ('etendard', 'lance'): C.append((membre([(29, 60, 9), (25, 70, 5.8), (26, 80, 4.2), (24.5, 92, 3)]) + [[(22, 93), (27, 93), (27.5, 100), (20.5, 100)]], 0))                # posé
        else: C.append((membre([(30, 60, 9), (20, 69 - f, 5.6), (22.5, 80 - f, 3.6), (18.5, 85 - f, 3)]) + [[(19, 83 - f), (21, 87 - f), (16.5, 91 - f), (13.5, 88 - f)]], 0))    # un antérieur levé : il gratte le sol
    C.append((membre([(79, 47, 4), (86, 53, 5.5), (88 + q * .5, 67, 6), (86 + q, 80, 4), (88 + q * 1.4, 88, 1.4)]), 0))                                         # queue
    C.append(([courbe([(38, 43), (52, 46), (69, 41), (79, 47), (80, 58), (71, 65), (56, 69), (42, 69), (30, 64), (25, 53)])], 1))                                # corps
    if pas is not None: patte(71, 15, .5, 1); patte(33, 11, .25, 1)
    else:
        C.append((membre([(72, 57, 15), (70, 69, 8.5), (77.5, 79, 5), (74, 92, 3.4)]) + [[(71, 93), (76, 93), (77.5, 100), (69.5, 100)]], 1))
        C.append((membre([(33, 59, 11), (33.5, 70, 6.6), (32.5, 80, 5), (32.5, 92, 3.4)]) + [[(30, 93), (35, 93), (36, 100), (28.5, 100)]], 1))
    C.append(([courbe([(44, 45), (36, 33), (27, 21), e(17, 14), e(14, 20), e(18, 29), (23, 42), (26, 57), (36, 60)])], 1))                                      # encolure
    C.append(([courbe([e(17, 13), e(10, 16), e(4, 25), e(-1, 32), e(0, 36.5), e(5, 37), e(9, 32), e(15, 29), e(19, 23)]), [e(13, 15), e(14, 6), e(18, 14)]], 1))     # tête, oreille
    C.append(([[e(17, 10), (26 + v, 16), (24.5, 22), (33 + v, 25), (31, 30), (40 + v, 37), (38, 42), (30, 34), (24, 25), e(17, 17)]], 0))                          # crinière
    C.append(([('t', [e(3, 33), e(10, 24)], 1.2), ('t', [e(10, 24), e(16, 27)], 1.2), ('t', [e(4, 34), (22, 40), (31, 35)], 1.1), ('t', [(26, 55), (34, 53), (43, 50)], 1.8)], 2))   # bride, rênes, poitrail
    C.append(([courbe([(43, 44), (52, 46), (64, 43), (67, 56), (62, 62), (52, 62), (44, 60)])], 2 if chef else 0))                                                  # tapis de selle
    if chef:
        C.append(([courbe([(47, 8 + s), (61, 9 + s), (70, 24), (80 + v, 42), (91 + 2 * v, 58 + v), (87 + v, 68 - v), (79 + v, 60), (74 + v, 66 + v), (68, 56), (60, 50), (52, 40)])], 0))    # la cape, ourlet déchiré, posée sur la croupe
        C.append((membre([(52, 45, 11), (43, 57, 8), (46.5, 71, 6)]) + [[(43, 70), (50, 70), (50, 76), (38, 76), (39.5, 73)]], 1))
        C.append(([courbe([(40, 10 + s), (50, 6 + s), (61, 10 + s), (61, 25 + s), (58, 46), (46, 46), (41, 28 + s)])], 1)); C.append(([('t', [(43, 39), (60, 39)], 2.2)], 2))              # buste, ceinture
        C.append(([courbe([(43, 7 + s), (50, 4 + s), (57, 7 + s), (56, 12 + s), (47, 13 + s), (41, 12 + s)])], 0))                                                # foulard
        C.append(([courbe([(43.5, -7 + s), (50, -12 + s), (56, -7 + s), (55.5, 2 + s), (50, 6 + s), (45, 4 + s), (43, -1 + s)]), [(42, -4 + s), (40, -9 + s), (43.5, -9 + s), (43, -15 + s), (47, -12 + s), (49, -18 + s), (51.5, -13 + s), (56, -17 + s), (56, -11 + s), (60, -11 + s), (57.5, -6 + s), (60, -2 + s), (56, 0 + s), (50, -6 + s)]], 1))   # tête, cheveux en épis
        C.append(([[(27, 33.5 + s), (30.5, 38 + s), (84, -10 + s), (88, -17 + s), (80, -15 + s)]], 3)); C.append(([('t', [(24, 41 + s), (30, 34 + s)], 2.4), ('t', [(26, 30.5 + s), (34, 37.5 + s)], 2.4)], 1))      # l'épée géante sur l'épaule
        C.append((membre([(42, 15 + s, 8), (35, 26 + s, 6.5), (27.5, 36 + s, 5.5)]), 1)); C.append(([courbe([(35, 14 + s), (39, 7 + s), (46, 8 + s), (48, 15 + s), (43, 20 + s), (36, 20 + s)]), courbe([(56, 9 + s), (62, 7 + s), (67, 13 + s), (65, 20 + s), (58, 18 + s)])], 2))   # bras, épaulières
    else:
        C.append(([courbe([(50, 16 + s), (59, 17 + s), (66 + v, 34), (72 + 1.5 * v, 49), (65 + v, 52), (57, 45)])], 0))
        C.append((membre([(52, 46, 8.5), (44, 57, 6.4), (47, 70, 5)]) + [[(44, 69), (50, 69), (50, 74), (39.5, 74), (41, 71)]], 1)); C.append(([courbe([(45, 17 + s), (52, 14 + s), (59, 17 + s), (58, 32 + s), (57, 47), (47, 47), (45, 32 + s)])], 1))
        C.append(([courbe([(46.5, 5 + s), (51, 1.5 + s), (56.5, 5 + s), (57, 12 + s), (52, 15 + s), (47, 12.5 + s)])], 1)); C.append(([('t', [(45.5, 7.5 + s), (57.5, 7.5 + s)], 1.4), ('t', [(46.6, 8 + s), (46.6, 13 + s)], 1.2)], 2))       # casque à nasal
        if qui != 'lance': C.append(([[(47, 3 + s), (50, -4 + s), (57, -5 + s), (64 + v, 2 + s), (65 + v, 10 + s), (59, 4 + s)]], 0))                                 # plumet
        C.append((membre([(48, 20 + s, 6), (40, 29 + s, 5), (33, 34, 4.4)]), 1)); C.append(([courbe([(43, 19 + s), (47, 15 + s), (52, 19 + s), (49, 25 + s), (43, 24 + s)])], 2))
        if qui == 'casque': C.append(([courbe([(50, 29 + s), (59, 26 + s), (67, 30 + s), (66, 42 + s), (58, 52 + s), (51, 42 + s)])], 0)); C.append(([('t', [(58.5, 31 + s), (58.5, 45 + s)], 1.3), ('t', [(53, 36 + s), (64, 36 + s)], 1.3)], 3))        # écu
        else:
            C.append(([('t', [(34, 60), (31.5 + s * .4, -40)], 1.7)], 0)); C.append(([[(29, -40), (31.5, -51), (34, -40), (31.5, -37)]], 2))
            if qui == 'lance': C.append(([[(32, -36), (47 + v, -34 + 1.5 * v), (56 + 2 * v, -29 - v), (46 + v, -27 + v), (32, -24)]], 1))
            else: C.append(([courbe([(32, -36), (42, -35 + 2 * v), (54, -37 - v), (62 + v, -34 + v), (58, -24), (62 + v, -13 - v), (50, -11 + v), (40, -12 - v), (32, -10)])], 1)); C.append(([[(46, -31 + v), (51, -24 + v), (46, -16 + v), (41, -24 + v)]], 3))          # l'étendard
    T = rgb('17152e 25224a 3a3462 5c4c7e'); l, h = int(118 * ech) + 2, int(166 * ech) + 2; ox, oy = x - 54 * ech, y - 160 * ech; tout = np.zeros((H, L), bool); r = lambda p: ('t', [((c + 8) * ech, (d + 60) * ech) for c, d in p[1]], max(1.05, p[2] * ech)) if p[0] == 't' else [((c + 8) * ech, (d + 60) * ech) for c, d in p]
    for l_, ton in C:
        m = forme([r(p) for p in l_], ox, oy, l, h); a[m] = T[ton]; b = m & ~np.roll(m, 1, 0) & tout; a[b] = T[min(3, ton + 1)]; tout |= m
    lum = np.exp(-np.hypot(SX - SOLEIL[0], (SY - SOLEIL[1]) * .8) / 42); bord = tout & ~(np.roll(tout, 1, 0) & np.roll(tout, -1 if x < SOLEIL[0] - 8 else 1, 1)); jambe = SY > y - 32 * ech
    a[bord & ~jambe] = rgb('a8646e')[0]; a[bord & (lum > .32) & ~jambe] = rgb('e8987c')[0]; a[bord & (lum > .60) & ~jambe] = rgb('fcd09c')[0]
    for i in range(5):                                      # le souffle du cheval, dans le froid du matin
        u = (n / 16 + g / 6 + i * .06) % 1
        if u < .6: X, Y = x - (57 + 16 * u + i) * ech, y - (66 - 7 * u - i % 2 * 3) * ech; C_ = rgb('f0ccc0')[0]; X_, Y_ = round(X) + X0, round(Y) + Y0; a[Y_:Y_ + 1 + (i % 2), X_:X_ + 2] = a[Y_:Y_ + 1 + (i % 2), X_:X_ + 2] * (.35 + u) + C_ * (.65 - u)
    o = (SY > y - 1) & (SY < y + 5) & (np.abs(SX - x - 4 + (SY - y) * .8) < 26 * ech * (1 - (SY - y) * .06) + 3 * np.sin(SY * 2.3)); a[o] = a[o] * .55 + T[0] * .45


def fort():
    """Le fort sur sa butte : muraille, trois tours inégales, bastion de la porte, échafaudage (il est encore en chantier). Rend (masque, faces éclairées, créneaux)."""
    m = np.zeros((H, L), bool); r = lambda a, b, c, d: (SX >= a) & (SX < c) & (SY >= b) & (SY < d)
    for a, h, b in ((38, 62, 188), (52, 40, 78), (108, 50, 132), (160, 30, 184)):
        m |= r(a, h, b, HOR + 14); m |= r(a - 2, h, b + 2, h + 5) if b - a < 40 else False; m |= r(a - 2, h - 4, b + 2, h) & (((SX - a) % 7) < 4)
    m |= forme([[(0, 14), (15, 0), (30, 14)]], 157, 12, 30, 15); m |= r(171, 0, 172, 14)                                    # toit pointu et hampe
    for x in range(8, 38, 9): m |= r(x, 58, x + 1, HOR + 14)                                                             # échafaudage au nord
    for y in (58, 70, 82, 94): m |= r(6, y, 40, y + 1)
    m |= forme([('t', [(9, 24), (17, 12)], 1), ('t', [(18, 12), (26, 0)], 1)], 0, 58, 40, 26); m |= forme([('t', [(2, 40), (2, 4), (24, 4)], 1.5), ('t', [(2, 12), (10, 4)], 1)], 26, 34, 28, 42) ; m |= r(47, 39, 48, 50)
    return m


def fond():
    """Tout ce qui ne bouge pas : ciel, soleil bas, nuages, monts, butte, fort."""
    dx, dy = SX - SOLEIL[0], SY - SOLEIL[1]; d = np.hypot(dx * .62, dy * 1.25); v = 1.2 + (SY + 18) / 118. * 5.2 + 3.4 * np.exp(-d / 46.) - .7 * np.clip(-dx / 260, 0, 1); tr = ((SX.astype(int) + SY.astype(int)) % 2) * .34 - .17
    a = CIEL[np.clip(np.round(v + tr * (np.abs(v % 1 - .5) < .2)), 0, 9).astype(int)].copy()
    for i, (y, h, x, l) in enumerate(((2, 5, 60, 150), (20, 4, 250, 130), (38, 3, 90, 110), (48, 3, 330, 120), (60, 2.4, 230, 90), (-12, 6, 330, 170))):     # bancs de nuages, le ventre rosi par le soleil
        e = np.clip(1 - ((SX - x) / l) ** 2, 0, 1); q = np.abs(SY - y - 2 * np.sin(SX / 31. + i)) < h * e * (.75 + .4 * np.sin(SX / 13. + i * 2) + .22 * np.sin(SX / 5.3 + i)); bas = q & ~np.roll(q, -1, 0); k = np.clip(np.round(v), 0, 9).astype(int); a[q] = CIEL[np.clip(k - 1, 0, 9)][q]; a[bas] = CIEL[np.clip(k + 2, 0, 9)][bas]
    s = np.hypot(dx, dy) < 23; a[s] = rgb('fce0a0')[0]; s = np.hypot(dx, dy) < 20; a[s] = rgb('fff8dc')[0]
    r = random.Random(3); _s['et'] = [(r.randrange(-118, 438), r.randrange(-22, 26), r.random()) for _ in range(46)]
    for j, (b, am, c) in enumerate(((84, 9, (.30, 6)), (93, 5, (.16, 4)))):                                                # monts lointains
        cr = b - am * (np.sin(SX / 37. + j * 2) + .5 * np.sin(SX / 15. + j) + .2 * np.sin(SX / 5.)); m = SY > cr; t = np.exp(-np.abs(dx) / 80)[..., None]; a[m] = (rgb('6c5490 54487e')[j] * (1 - .5 * t) + rgb('e89c90')[0] * .5 * t)[m]
    butte = HOR - 3 * np.exp(-((SX - 112) / 90) ** 2) - 2 * np.exp(-((SX - 265) / 60) ** 2) + 1.2 * np.sin(SX / 19.) + .5 * np.sin(SX / 4.); f = fort(); _s['fort'] = f
    g = f & ~np.roll(f, -1, 1); a[f] = NOIR[1]; q = f & (D.bruit(41, 5, 1.6) > .8); a[q] = NOIR[2]; a[g] = rgb('a86c80')[0]; a[f & ~np.roll(f, 1, 0) & (SX > 100)] = NOIR[3]
    for x, y in ((64, 54), (120, 62), (172, 44), (172, 58)): z = (np.abs(SX - x) < 1.5) & (np.abs(SY - y) < 2.5); a[z] = rgb('f8b060')[0]
    m = SY > butte; v = 1.0 + .6 * D.bruit(42, 9, 2) - .5 * (SY - butte) / 12; a[m] = NOIR[np.clip(np.round(v), 0, 2).astype(int)][m]; cr = m & ~np.roll(m, 1, 0); a[cr & (np.abs(dx) < 120)] = rgb('b0727c')[0]
    ro = m & (np.abs(SY - butte - 3 - np.clip((230 - SX) / 40, 0, 2)) < 1.4) & (SX > 188); a[ro] = NOIR[3]                                      # la route du sud
    r = random.Random(5)
    for i in range(30):                                       # buissons et arbres de la rive d'en face
        x = r.choice((r.uniform(-120, 0), r.uniform(408, 440))); R = r.uniform(5, 13); y = HOR + 4 - R * .6; w = np.hypot(SX - x, (SY - y) * 1.05) < R * (1 + .12 * np.sin(np.arctan2(SY - y, SX - x) * 7 + i)); a[w] = NOIR[1]; a[w & ~np.roll(w, 1, 0) & (SX < 268)] = NOIR[2]; a[w & ~np.roll(w, 1, 0) & ~np.roll(w, -1 if x < 268 else 1, 1)] = rgb('8c5c78')[0]
    return a


def eau(a, n):
    """La rivière : miroir du ciel et du fort, chemin de lumière du soleil, lignes de courant."""
    w = 2 * np.pi * n / 16; m = SY >= EAU_H; k = np.clip((SY - EAU_H) / 60, 0, 1); src = np.clip(np.round(2 * EAU_H - SY - 10 * k + Y0 + 1.2 * np.sin(SY * 1.1 + w)), 0, H - 1).astype(int); xs = np.clip(np.round(SX + X0 + (1 + 3 * k) * np.sin(SY / 1.7 + w)), 0, L - 1).astype(int)
    c = a[src, xs] * .72 + EAU[1] * .28; e = np.sin(SX / (5 + 14 * k) + 2.7 * np.sin(np.floor(SY) * 2.4) + w) + np.sin(np.floor(SY) * 1.9 - 2 * w + .6 * np.sin(SX / 23.)); c = np.where((e > 1.5)[..., None], c * .55 + EAU[4] * .45, c); c = np.where((e < -1.6)[..., None], c * .6 + EAU[0] * .4, c)
    d = np.abs(SX - SOLEIL[0] - 3 * np.sin(SY / 2.3 + w)); z = m & (d < (5 + 15 * k) * (.6 + .5 * np.sin(SY * 2.1 + w))) & (np.sin(SY * 1.57 + np.sin(w)) > -.6); c[z] = EAU[5]; z &= d < 4 + 5 * k; c[z] = EAU[6]; a[m] = c[m]


def brume(a, n, l, g=0):
    """Nappes de brume qui glissent : (y, demi-hauteur, force). Trois paliers, sans dégradé lisse."""
    w = 2 * np.pi * n / 16
    for i, (y, h, f) in enumerate(l):
        o = .5 + .34 * np.sin(SX / 41. + i * 2 + g + .6 * np.sin(w)) + .26 * np.sin(SX / 17. - w * (1 if i % 2 else -1) + i) + .14 * np.sin(SX / 8. + i * 3 + w); v = np.clip(1 - np.abs(SY - y - 1.5 * np.sin(SX / 27. + i)) / (h * np.clip(o + .35, .15, 1.4)), 0, 1); p = np.ceil(v * 3) / 3 * f; t = np.exp(-np.abs(SX - SOLEIL[0]) / 90)[..., None]; a[:] = a * (1 - p[..., None]) + (BRUME * (1 - .5 * t) + rgb('ffdcac')[0] * .5 * t) * p[..., None]


def berge():
    """Notre rive : herbe haute dans l'ombre des saules, terre humide, racines, galets, liseré de soleil."""
    t = Toile(L, H); t.op[:] = False; haut = 144 + 3 * np.sin(SX / 23.) + 1.5 * np.sin(SX / 7.) + 9 * np.clip((SX - 190) / 130, 0, 1.6) ** 1.4; m = SY > haut; v = 2.3 - .010 * (SY - 150) + .55 * D.bruit(51, 12, 3) + .2 * D.bruit(52, 3, 1.2) + .5 * np.clip((SX - 60) / 200, 0, 1) * (SY < 200); k = np.clip(np.round(v), 0, 3).astype(int); t.px[m] = np.uint8(HERBE)[k][m]
    vase = m & (SY < haut + 3.5 + 1.5 * D.bruit(53, 6, 2)); t.px[vase] = np.uint8(BOIS[2]); t.px[m & ~np.roll(m, 1, 0)] = np.uint8(rgb('b8848c')[0]); r = random.Random(8)
    chemin = m & (np.abs(SY - 165 - 2 * np.sin(SX / 31.)) < 5 + 2.2 * D.bruit(54, 9, 2)) & (D.bruit(55, 6, 2) > -.8); t.px[chemin] = np.uint8(HERBE[2]); t.px[chemin & (D.bruit(56, 4, 1.3) > .5)] = np.uint8(HERBE[3])
    for i in range(1500):                                     # brins : plus hauts vers le bas de l'image, la pointe prise dans la lumière
        x, y = r.uniform(-122, 440), 150 + 156 * r.random() ** .8; X, Y = round(x) + X0, round(y) + Y0
        if not (0 <= X < L and 0 <= Y < H) or not m[Y, X] or chemin[Y, X]: continue
        h = r.randrange(2, 5) + int((y - 150) / 22); c = r.randrange(1, 3); p = r.uniform(-1.6, 1.6)
        for j in range(h): u = j / h; t.pt(round(X + p * u * u * 2), Y - j, np.uint8(HERBE[min(5, c + (u > .5) + (u > .8) * (1 + (r.random() < .25)))]))
    for i in range(26):
        x, y = r.uniform(-116, 434), r.uniform(150, 276); X, Y = round(x) + X0, round(y) + Y0
        if m[Y, X] and not chemin[Y, X]: q = r.choice(('b8a4d8', 'e8b4b0', 'd8d0e8')); [t.pt(X + a, Y - 4 - b, np.uint8(rgb(q)[0])) for a, b in ((0, 0), (3, 2), (-3, 1))]; [t.pt(X + a, Y - 3 - b, np.uint8(HERBE[1])) for a, b in ((0, 0), (3, 2), (-3, 1))]
    u = Toile(L, H); u.op[:] = False; u.px[:] = 0; B.planter(u, rochers=((-30, 206, 17, 12, 5), (-12, 216, 9, 6, 7), (214, 172, 10, 7, 8), (300, 214, 24, 16, 9), (328, 226, 12, 8, 11), (120, 262, 13, 8, 4)), fougeres=((-46, 214, 8, 17), (330, 216, 9, 20), (180, 270, 7, 16), (20, 286, 9, 20), (286, 288, 8, 18)))
    q = u.op | (u.px.sum(2) > 0); t.px[q] = np.uint8(np.clip(u.px * np.array([.50, .47, .70]) + np.array([8, 4, 18]), 0, 255))[q]; t.op = m | (t.px.sum(2) > 0); return t


def saules(n):
    """Deux vieux saules : le grand à gauche fait un rideau au-dessus de la cachette, le petit ferme la droite. Les rameaux ondulent."""
    if 'b' not in _s:
        a = np.zeros((H, L, 3)); o = np.zeros((H, L), bool)
        for q in (((-60, 84, 9), (-30, 52, 7), (4, 32, 5), (46, 20, 3.4), (96, 12, 2.4), (150, 14, 1.2)), ((-70, 78, 8), (-88, 40, 6), (-108, 10, 4)), ((-58, 70, 7), (-46, 30, 5), (-34, -6, 3.5), (-26, -24, 2)), ((-6, 36, 4), (14, 10, 3), (30, -14, 2)), ((436, 60, 8), (410, 30, 6), (380, 10, 4), (350, -2, 2.4))): A._bois(a, o, q, BOIS, 3)
        A._bois(a, o, ((-92, 166, 24), (-88, 152, 19), (-80, 130, 16), (-72, 108, 14), (-64, 86, 12.5), (-60, 74, 9)), BOIS, 1); A._bois(a, o, ((452, 170, 18), (450, 130, 13), (442, 90, 11), (434, 56, 9)), BOIS, 2)
        for q in (((-84, 156, 9), (-64, 165, 6), (-46, 168, 2.4)), ((-94, 158, 10), (-110, 168, 6), (-124, 172, 3)), ((-90, 160, 10), (-80, 173, 6), (-66, 180, 2))): A._bois(a, o, q, BOIS, 4)
        r = random.Random(9); l = []
        for i in range(620):
            x = r.uniform(-124, 118); e = max(0, 1 - ((x + 30) / 150) ** 2) ** .5; l.append((x, 30 - 58 * e + r.uniform(0, 34), r.uniform(26, 60) * (1.35 if x < -78 else 1.0 if x < -20 else .80 - .5 * max(0, x + 20) / 138), r.random(), r.random()))
        for i in range(120): x = r.gauss(143, 7); l.append((x, 12 + r.uniform(0, 30), r.uniform(40, 96) * (1 - abs(x - 143) / 40), r.random(), r.random()))       # le rideau derrière lequel on se cache
        for i in range(260): x = r.uniform(66, 164); u = (x - 66) / 98; l.append((x, -6 + 20 * u + r.uniform(-12, 22), r.uniform(24, 50) * (1 - .35 * max(0, u - .8) / .2), r.random(), r.random()))       # la couronne rejoint le rideau, sans trou
        for i in range(230): x = r.uniform(338, 442); l.append((x, 6 - 30 * (x - 338) / 100 + r.uniform(0, 34), r.uniform(26, 58) * (.6 + .8 * (x - 338) / 100), r.random(), r.random()))
        l.sort(key=lambda q: q[1] + q[2] * .5 - 22 * q[3]); _s['b'] = a, o, l
    b, ob, l = _s['b']; a, o = b.copy(), ob.copy(); w = 2 * math.pi * n / 16
    for x, y, h, p, q in l:
        j = np.arange(int(h)); u = j / h; X = np.round(x + 2.2 * np.sin(u * 2 + p * 6) + 2.6 * u * u * np.sin(w + x / 26 + p * 1.4)).astype(int) + X0; Y = np.round(y + j).astype(int) + Y0; to = np.sin(x / 7.5) * .8 + np.sin(x / 19 + 1) * .5; k = np.clip(np.round(2.1 - 1.3 * u - 1.3 * (p < .5) + to + (x > 60) * .5 + .35 * np.sin(j * 1.1 + q * 6)), 0, 4).astype(int); k[-2:] = np.minimum(5, k[-2:] + 1 + (p > .8)); g = (X >= 1) & (X < L - 1) & (Y >= 0) & (Y < H); a[Y[g], X[g]] = SAULE[k[g]]; o[Y[g], X[g]] = True
        f = g & (j % 3 == int(q * 3)); s = X + np.where(j % 2, 1, -1); s = np.clip(s, 0, L - 1); a[Y[f], s[f]] = SAULE[np.minimum(4, k[f] + (q > .6))]; o[Y[f], s[f]] = True
    return a, o


def roseaux(a, n, l, g=3):
    r = random.Random(g); w = 2 * math.pi * n / 16
    for x, y, nb, ht in l:
        for i in range(nb):
            X, h, p, ph = x + r.gauss(0, nb * .42), ht * r.uniform(.6, 1.12), r.uniform(-5, 5), r.random(); Y = y + r.uniform(-3, 3); c = r.randrange(0, 3); v = 1.8 * math.sin(w + X / 21 + ph)
            for j in range(int(h)): u = j / h; C.px(a, X + (p + v) * u * u, Y - j, HERBE[min(5, c + (u > .4) + (u > .85) * 2)], 2 if u < .5 and c else 1)
            if i % 4 == 0: [C.px(a, X + p + v, Y - h - j + 3, BOIS[2 + 2 * (j > 3)], 2) for j in range(6)]


CAVALIERS = ((369, 101, 2.4, 'lance', .41), (331, 101, 5.1, 'casque', .42), (293, 100, 1.1, 'etendard', .43), (247, 100, .4, 'samson', .56))
def rive(n=0, cav=None, avant=None):
    """cav : cavaliers (x, y, décalage, qui, taille[, phase du pas]) ; avant(a) dessine sur l'autre rive, pris dans le reflet et la brume."""
    if 'f' not in _s: _s['f'] = fond(); _s['r'] = berge()
    w = 2 * math.pi * n / 16; a = _s['f'].copy()
    for x, y, z in _s['et']:                                  # dernières étoiles, loin du soleil
        if x < 200 and not _s['fort'][y + Y0, x + X0] and .5 + .5 * math.sin(w + z * 40) > z: C.px(a, x, y, rgb('b8a8dc e8dcf0')[int(z < .25)])
    for j in range(16): h = round(1.6 * math.sin(j / 3 - w) * j / 12); a[Y0 + 1 + h:Y0 + 8 + h, X0 + 172 + j] = rgb('7c2c4c a8405c')[int(math.sin(j / 3 - w) > .2)]       # l'étendard d'Ardance
    if avant: avant(a)
    for x, y, g, qui, e, *m in cav or CAVALIERS: cavalier(a, x, y, n, g, qui, e, *m)
    eau(a, n); brume(a, n, ((108, 6, .55), (116, 7, .62), (130, 6, .42)))
    for i in range(3):                                        # trois canards passent dans la brume
        X = 206 + i * 13 + 2 * math.sin(w + i); Y = 133 + i * 2 + .6 * math.sin(2 * w + i); [C.px(a, X + j, Y, NOIR[1]) for j in range(7)]; [C.px(a, X + j, Y - 1, NOIR[1]) for j in range(2, 8)]; [C.px(a, X - 1, Y - 2 - j, NOIR[1]) for j in range(2)]; C.px(a, X - 2, Y - 3, rgb('e8a070')[0]); [C.px(a, X + 2 + j, Y + 2, EAU[5]) for j in range(6)]
    t = _s['r']; p = B.vent(t.px, n); a[t.op] = p[t.op]; brume(a, n, ((146, 5, .30),), 4)
    roseaux(a, n, ((206, 153, 14, 28), (226, 156, 20, 36), (250, 160, 14, 26), (330, 168, 24, 42), (356, 174, 20, 48), (-24, 148, 8, 18), (30, 150, 9, 26), (66, 149, 8, 22), (104, 150, 9, 26)))
    s, o = saules(n); a[o] = s[o]; roseaux(a, n, ((-104, 300, 30, 60), (-70, 306, 22, 44), (404, 304, 30, 64), (372, 308, 20, 40)), 9)
    return np.uint8(np.clip(a, 0, 255))


if __name__ == '__main__': Image.fromarray(rive(int(sys.argv[2]) if len(sys.argv) > 2 else 0)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/rive.png')
