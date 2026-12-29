"""Le fort (chapitre 2, scène 5) : la porte de la rivière, l'infirmerie et la salle des cages, la nuit, à la lumière des torches.
Mêmes repères que ../crete/crete.py : scène de 320 x 180 dans un décor de 560 x 308. Chaque décor est peint en couleurs franches, puis éclairé
par `eclairer` (nuit bleue, halos en paliers qui tremblent). Demande numpy, Pillow et scipy.
Usage : python3 fort.py dossier -> images de contrôle ; porte(n), infirmerie(n), cages(n) donnent l'image n (0 à 15) de la boucle."""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'crete'), os.path.join(ICI, '..', 'perrin')]
import crete as C, perrin as PE, barque as BA
import camp as K
from camp import B, D, Toile, rampe, hx, X0, Y0, L, H, SX, SY, P, rect, ligne, point, ombre, BOIS, FER, PAILLE, LIN, VERRE, TOILE, NOIRE
rgb = C.rgb


def piece(t, f): return K.piece(t, f)


MUR = rgb('2c2a34 4a4854 686672 868490 a4a2a8 c0beba')
CHAUX = rgb('4c4448 8c8078 b4a694 d0c4ac e4dac4 f2ecdc')
ROUGE = rampe('38101c 6c1828 a42c30 cc4c40 e88464')
OR = rampe('6a4a24 a87c38 dcb868 f4e4b0')
FEU = rgb('a83818 e06c20 f8a838 fce080 fffbe0')
EAU = rgb('0c1c34 14304c 1e4866 32708a 66a8b4')


def mur(a, m, R, hb, lb, g, y0=0, ton=3., contraste=.8):
    """Pierres de taille en rangées décalées, chacune avec sa nuance, joint sombre et arête claire."""
    r = np.random.default_rng(g); h1 = r.random((128, 128)); rang = np.floor((SY - y0) / hb).astype(int); vy = SY - y0 - rang * hb; k = rang % 128
    u = SX + 400 + (rang % 2) * lb * .5 + h1[k, 0] * lb * .3; c = np.floor(u / lb).astype(int); c = c - (u - c * lb < h1[k, c % 128] * lb * .35); vx = u - c * lb - h1[k, c % 128] * lb * .35; fin = lb + (h1[k, (c + 1) % 128] - h1[k, c % 128]) * lb * .35
    v = ton + contraste * 2 * (h1[(k + 7) % 128, c % 128] - .5) + .35 * D.bruit(g + 1, 3, 1.5); v = np.where(vy < 1, v + .8, v); v = np.where(vy >= hb - 2, v - .7, v); q = R[np.clip(np.round(v), 1, len(R) - 1).astype(int)]
    q[(vy >= hb - 1) | (vx < 1)] = R[0] * .6 + R[1] * .4; coin = ((vx < 2) | (vx >= fin - 1.2)) & ((vy < 1) | (vy >= hb - 2)); q[coin] = R[1]; a[m] = q[m]


def eclairer(a, nuit, feux, n, pas=9):
    """nuit : couleur de l'ombre (0 à 1). feux : (x, y, rayon x, rayon y, couleur, force, tremblement)."""
    e = np.ones((H, L, 3)) * np.array(nuit); w = .035 * np.sin(SX / 7. + 3 * np.sin(SY / 9.)) + .03 * np.sin(SY / 5. + SX / 13.)
    for i, (x, y, rx, ry, c, f, tr) in enumerate(feux):
        t = 2 * math.pi * n / 16; z = 1 + tr * (.6 * math.sin(3 * t + i * 2) + .4 * math.sin(5 * t + i)); d = np.hypot((SX - x) / (rx * z), (SY - y) / (ry * z)) + w; e += np.array(c)[None, None] * (f * np.clip(np.round((1 - d) * pas) / pas, 0, 1) ** 1.25)[..., None]
    return a * np.clip(e, 0, 1.28)


def flamme(a, x, y, n, k=1., g=0):
    """Une flamme en langues : cœur clair, bords rouges, deux étincelles."""
    t = 2 * math.pi * n / 16 + g; h = 11 * k * (1 + .13 * math.sin(3 * t) + .07 * math.sin(5 * t + 1)); v = (y - SY) / h; pen = (2.2 * math.sin(2 * t) + 1.2 * math.sin(3 * t + 1)) * k * np.clip(v, 0, 1) ** 1.6
    lar = 4.2 * k * np.sqrt(np.clip(v + .16, 0, 1.2)) * np.clip(1 - v, 0, 1) ** .8 * 1.7 + .6 * np.sin(SY * 1.3 - 4 * t) * (v > .3); d = np.abs(SX - x - pen) / np.maximum(.3, lar); m = (v > -.15) & (v < 1) & (d < 1)
    q = 4.4 - 2.6 * d - 2.4 * np.clip(v, 0, 1); a[m] = FEU[np.clip(np.round(q), 0, 4).astype(int)][m]
    for i in range(2):
        u = ((n + 8 * i + 5 * g) % 16) / 16; C.px(a, x + 4 * k * math.sin(u * 7 + i * 3 + g), y - h - 13 * k * u, FEU[2 if u < .5 else 0])


def torche(t, x, y, bas=9):
    piece(t, lambda c: (ligne(c, x, y, x, y + bas, BOIS[2], 2), rect(c, x - 2, y - 1, x + 3, y + 2, FER[2]), ligne(c, x - 2, y - 1, x + 3, y - 1, FER[4])))


def sur(a, t): a[t.op] = t.px[t.op]


K.piece = lambda t, f, bord='14101a', _p=K.piece: (lambda m: (t.op.__ior__(m), m)[1])(_p(t, f, bord))


# ------------------------------------------------------------------ 1. la porte de la rivière
def soldat(t, x, y):
    """La sentinelle sur le chemin de ronde : casque, cape rouge, lance ; les merlons cachent ses jambes."""
    def f(c):
        c.aplat(P((x - 5, y - 15), (x + 4, y - 15), (x + 6, y), (x - 8, y)), ROUGE[2]); c.aplat(P((x - 5, y - 15), (x - 2, y - 15), (x - 4, y), (x - 8, y)), ROUGE[1]); rect(c, x + 1, y - 13, x + 5, y - 2, FER[3]); ligne(c, x + 5, y - 13, x + 5, y - 2, FER[5])
        rect(c, x - 2, y - 21, x + 3, y - 16, hx('dc9672')); rect(c, x - 3, y - 24, x + 4, y - 19, FER[3]); ligne(c, x - 3, y - 24, x + 4, y - 24, FER[5]); ligne(c, x + 5, y - 20, x + 5, y - 17, FER[2]); [point(c, x - 3 - i, y - 26 + i, ROUGE[3], 2) for i in range(3)]
        point(c, x + 6, y - 9, hx('dc9672'), 2)
    piece(t, f); piece(t, lambda c: (ligne(c, x + 8, y - 33, x + 8, y, BOIS[3]), c.aplat(P((x + 8, y - 41), (x + 10, y - 34), (x + 8, y - 31), (x + 6, y - 34)), FER[4]), point(c, x + 8, y - 38, FER[5])))


def banniere(a, x, y, l, h, n):
    """Bannière rouge d'Ardance à galon d'or, qui ondule."""
    t = 2 * math.pi * n / 16; R, O = np.array(ROUGE, float), np.array(OR, float)
    for j in range(h):
        s = 1.6 * (j / h) * math.sin(j / 9 - t)
        for i in range(-l, l + 1):
            if j > h - 9 + abs(i) * .9 and j > h - 9: continue
            q = 2.2 + .9 * math.sin(i * .55 + j / 13 - t) + .5 * (i < 0); c = R[int(np.clip(round(q), 0, 3))]
            if abs(i) >= l - 1: c = O[1 + (j % 5 == 0)]
            u, v = i, j - h * .42                              # une flamme d'or, au centre
            if abs(u) < 5.2 * (1 - abs(v + 1) / 12) * (1 if v > -3 else .75) and abs(v) < 12: c = O[2 if u <= 0 else 1]
            if abs(u) < 1.7 and 1 < v < 7: c = R[2]
            C.px(a, x + i + s, y + j, c)
    for i in range(-l - 3, l + 4): C.px(a, x + i, y - 2, np.array(BOIS[4], float)); C.px(a, x + i, y - 1, np.array(BOIS[2], float))


_s = {}
PORTE = 212
def fond_porte():
    a = np.zeros((H, L, 3)); r = random.Random(3); ciel = rgb('0c1230 121c40 1a2a54 263c68 38547c')
    q = (SY + Y0) / 34 + .25 * np.sin(SX / 40.); a[:] = ciel[np.clip(np.floor(q), 0, 4).astype(int)]
    et = [(r.uniform(-118, 438), r.uniform(-22, 74), r.random()) for _ in range(120)]
    d = np.hypot(SX + 62, SY - 14); m = d < 13; a[(d < 19) & ~m] = a[(d < 19) & ~m] * .75 + rgb('5878a0')[0] * .25; a[m] = rgb('e8ecdc')[0]; a[m & (np.hypot(SX + 58, SY - 11) > 13)] = rgb('b4c4cc')[0]
    for x, y, s in ((-66, 10, 3), (-57, 19, 2), (-60, 8, 1.6)): a[np.hypot(SX - x, SY - y) < s] = rgb('bccad0')[0]
    for y0, h, c in ((92, 24, '20365c'), (104, 20, '182a48'), (120, 24, '101e36')): e = y0 - h * (.5 + .3 * np.sin(SX / 31. + y0) + .15 * np.sin(SX / 11. + y0 * 2)) - 2.4 * np.abs(np.sin(SX / 3.7 + y0)); a[SY > e] = rgb(c)[0]
    # le rempart : merlons, corniche, pierres ; une tour ronde ferme l'angle au-dessus de l'eau
    haut = 22; mm = (SX > 66) & (SY > haut); mer = (SX > 66) & (SY > haut - 13) & (SY <= haut) & (((SX - 78) % 26) < 16); mur(a, mm, MUR, 10, 21, 11, haut, 2.3, .45); mur(a, mer, MUR, 13, 40, 12, haut - 13, 3.2); a[mer & (SY < haut - 11)] = MUR[5]
    for y, c in ((haut + 1, 5), (haut + 2, 4), (haut + 3, 4), (haut + 4, 1), (haut + 5, 0)): a[(SX > 66) & (SY == y)] = MUR[c]
    for x in range(84, 440, 26): m = (np.abs(SX - x) < 3) & (SY > haut + 3) & (SY < haut + 10 - np.abs(SX - x)); a[m] = MUR[3]; a[m & (SX > x)] = MUR[1]
    pied = (SX > 66) & (SY > 136) & (SY < 152); mur(a, pied, MUR, 8, 30, 13, 136, 2.2); a[(SX > 66) & (SY == 136)] = MUR[4]
    tx, tr = 60, 38; m = (np.abs(SX - tx) < tr) & (SY > 2); mur(a, m, MUR, 10, 17, 14, 2, 3); f = np.clip(1.15 - .75 * np.abs((SX - tx + 9) / tr) ** 2.2, .3, 1.1); a[m] *= f[m][:, None]
    m2 = (np.abs(SX - tx) < tr + 4) & (SY > -8) & (SY < 3); mur(a, m2, MUR, 11, 22, 15, -8, 3.4); m3 = (np.abs(SX - tx) < tr + 4) & (SY > -20) & (SY <= -8) & (((SX - tx + 8) % 20) < 13); mur(a, m3, MUR, 12, 40, 16, -20, 3.3); a[m3 & (SY < -18)] = MUR[5]; a[(np.abs(SX - tx) < tr + 4) & (SY == 3)] = MUR[0]; a[(np.abs(SX - tx) < tr + 2) & (SY == 4)] = MUR[1]
    for x, y in ((tx - 4, 44), (tx - 4, 92)): m = (np.abs(SX - x) < 2) & (np.abs(SY - y) < 9); a[m] = rgb('0c0a14')[0]; a[(np.abs(SX - x - 3) < 1) & (np.abs(SY - y) < 10)] = MUR[5]
    for x in (346, 402): m = (np.abs(SX - x) < 2) & (np.abs(SY - 76) < 10); a[m] = rgb('0c0a14')[0]; a[(np.abs(SX - x) < 4) & (SY == 87)] = MUR[5]
    G = np.array(D.HERBE, float)
    for i in range(420):                                      # lierre et mousse au pied du rempart, feuille par feuille
        x = r.choice((86, 104, 172, 300, 318, 402, 424)) + r.gauss(0, 9); y = 149 - abs(r.gauss(0, 17)) * (1 - min(1, abs(x - round(x / 40) * 40) / 40) * .5)
        if abs(x - PORTE) > 32 and x > 26: C.px(a, x, y, G[r.choice((1, 1, 2, 2, 3))], 2, 1); C.px(a, x + 1, y + 1, G[1])
    _s['ciel'] = ((SY < 150) & (SX < tx - tr)) | ((SY <= -20) | ((SY <= -8) & ~m3 & (SX < 440))) & (np.abs(SX - tx) < tr + 4) | (SX >= tx + tr + 4) & (SY <= haut) & ~mer | (SX < tx - tr) & (SY < 150)
    # la rive : terre battue et dalles, puis la berge et l'eau
    t = Toile(L, H); t.op[:] = False; b = 182 + 2.5 * np.sin(SX / 17.) + 1.5 * np.sin(SX / 5.3) - 30 * np.clip((-SX + 14) / 90, 0, 1) ** 1.4; g = (SY >= 150 - 14 * np.clip((22 - SX) / 40, 0, 1)) & (SY < b); T = np.array(D.TERRE, float)
    v = 2.4 + .5 * D.bruit(18, 9, 3) + .3 * D.bruit(19, 3, 1.2); a[g] = T[np.clip(np.round(v), 1, 4).astype(int)][g]; he = g & ((D.bruit(20, 12, 4) + np.clip((60 - SX) / 50, -1, 1.6) + .8 * (SY > b - 6) > .75)); a[he] = G[np.clip(np.round(2.2 + .6 * D.bruit(21, 5, 2)), 1, 4).astype(int)][he]
    pv = g & (SY > 160) & (np.abs(SX - PORTE - (SY - 160) * -.5) < 40 + (SY - 160) * 1.2 + 4 * D.bruit(25, 3, 3)); mur(a, pv, rgb('4c3c34 6c584a 8c7660 a8907a c0a88c d0bc9c'), 5, 13, 26, 161, 2.4, .6)
    bord = (SY >= b) & (SY < b + 5 + 1.5 * np.sin(SX / 4.)); mur(a, bord, MUR, 3, 12, 22, 180, 1.6); a[(SY >= b) & (SY < b + 1)] = MUR[3]; _s['b'] = b + 5 + 1.5 * np.sin(SX / 4.)
    # la porte : arc de pierres claires, chêne ferré, lucarne grillagée
    # un avant-corps de pierre claire porte la porte et la détache du rempart ; son ombre tombe à droite
    CL = rgb('5a4c44 847264 ac9880 ccb898 e4d4b0 f8ecc8'); X = np.abs(SX - PORTE)
    om = (SX > PORTE + 40) & (SX < PORTE + 50) & (SY > 62) & (SY < 151); a[om] *= .5; om = (X < 47) & (SY > 48) & (SY < 58); a[om] *= .55
    co = (X < 41) & (SY > 57) & (SY < 151); mur(a, co, CL, 9, 16, 24, 57, 3.2, .5); a[co & (X > 39)] = CL[1]; a[co & (SX < PORTE - 37)] = CL[4]
    for y0, y1, l, c in ((50, 53, 46, 5), (53, 57, 46, 3), (57, 59, 43, 1)): a[(X < l) & (SY >= y0) & (SY < y1)] = CL[c]
    for i in range(-3, 4): m = (np.abs(SX - PORTE - i * 13) < 3) & (SY >= 57) & (SY < 63 - np.abs(SX - PORTE - i * 13) * .6); a[m] = CL[2]; a[m & (SX > PORTE + i * 13)] = CL[1]
    cy = 104; d = np.where(SY < cy, np.hypot(SX - PORTE, SY - cy), X); arc = (d < 32) & (SY < 151); ang = np.arctan2(SY - cy, SX - PORTE); u = np.where(SY < cy, (ang + math.pi) * 28 / 9.77, (SY - cy) / 9.); bl = np.floor(u).astype(int)
    a[arc] = CL[np.where(bl % 2 == 0, 5, 4)][arc]; a[arc & ((u % 1 < .12) | (d > 30.8))] = CL[0]; a[arc & (d < 26)] = CL[1]; a[arc & (d < 24.5)] = rgb('100c14')[0]                      # voussoirs clairs, puis l'embrasure sombre
    cle = (X < 5 + (cy - 24 - SY) * .18) & (SY > cy - 37) & (SY < cy - 23); a[cle] = CL[5]; a[cle & (X > 3.6 + (cy - 24 - SY) * .18)] = CL[1]
    BP = rgb('2c1210 5c2818 8c4224 b8622e dc8a44 f4b468'); po = (np.where(SY < cy, np.hypot(SX - PORTE, SY - cy), X) < 21) & (SY < 151) & (SY > cy - 19); lame = (SX - PORTE + 42) % 7; v = 2.9 + .6 * np.sin(np.floor((SX - PORTE + 42) / 7) * 2.7) + .3 * D.bruit(23, 1.2, 9)
    a[po] = BP[np.clip(np.round(v), 2, 4).astype(int)][po]; a[po & (lame < 1)] = BP[0]; a[po & (lame == 1)] = BP[4]; a[po & (SY < cy - 13)] *= .72; a[po & (SX < PORTE - 18)] *= .6
    c = Toile(L, H); c.op[:] = False
    for y in (103, 137):                                      # pentures en fer, terminées en fer de lance
        piece(c, lambda q: (rect(q, PORTE - 20, y - 2, PORTE + 10, y + 2, FER[1]), ligne(q, PORTE - 20, y - 2, PORTE + 10, y - 2, FER[3]), q.aplat(P((PORTE + 9, y - 5), (PORTE + 17, y), (PORTE + 9, y + 5)), FER[1]), [point(q, PORTE - 17 + 7 * i, y - 1, FER[5], 2) for i in range(4)]))
    piece(c, lambda q: (rect(q, PORTE - 8, 110, PORTE + 8, 125, FER[1]), rect(q, PORTE - 6, 112, PORTE + 6, 123, hx('ffc458')), rect(q, PORTE - 6, 119, PORTE + 6, 123, hx('f09030')), [ligne(q, PORTE - 4 + 4 * i, 112, PORTE - 4 + 4 * i, 123, FER[1]) for i in range(3)])); piece(c, lambda q: (rect(q, PORTE + 13, 122, PORTE + 17, 130, FER[3]), point(q, PORTE + 14, 125, hx('0c0a14'), 2), np.hypot(SX - PORTE - 15, SY - 133) < 0))
    piece(c, lambda q: q.trait([(PORTE + 15 + 3.4 * math.cos(k) + X0, 133 + 3.4 * math.sin(k) + Y0) for k in np.linspace(0, 6.3, 12)], FER[4]))
    # le seuil : une borne de frontière couchée, tête arrondie à gauche, signes presque effacés
    BR = rampe('3a322c 5c5044 7c6c58 9a886c b4a080 ccb894')
    def f(q):
        q.aplat(P((PORTE - 50, 157), (PORTE - 49, 151), (PORTE - 44, 147), (PORTE - 36, 146), (PORTE + 40, 146), (PORTE + 47, 148), (PORTE + 45, 152), (PORTE + 49, 157), (PORTE + 46, 163), (PORTE - 36, 163), (PORTE - 45, 162)), BR[3])
        q.aplat(P((PORTE - 46, 149), (PORTE - 36, 146), (PORTE + 40, 146), (PORTE + 46, 149)), BR[5]); m = q.op & (SY > 160 + np.sin(SX / 5)); q.px[m] = BR[1]; m = q.op & (D.bruit(27, 4, 2) > 1.0) & (SY > 149); q.px[m] = BR[2]
        m = q.op & (SX > PORTE + 30 + 3 * np.sin(SY)); q.px[m] = np.uint8(q.px[m] * np.array([.62, .54, .5]))                                                  # la partie qui était en terre
        for d in (0, 3): ligne(q, PORTE - 33 + d, 147, PORTE - 33 + d, 162, BR[1 if d == 0 else 4])                                                             # le collier taillé sous la tête
        for k in (-1, 1):                                     # la ramure d'Erigne, couchée avec la pierre
            q.trait(P((PORTE - 37, 155), (PORTE - 41, 155 + 3 * k), (PORTE - 46, 155 + 3 * k)), BR[0]); ligne(q, PORTE - 42, 155 + 3 * k, PORTE - 44, 155 + k, BR[0])
        for x, w in ((-26, 4), (-18, 2), (-13, 5), (-4, 3), (3, 4), (11, 2), (17, 5)): [ligne(q, PORTE + x, y, PORTE + x + w, y, BR[1 + (x > 5)]) for y in (153, 157)[:1 + (x % 2)]]; ligne(q, PORTE + x, 153, PORTE + x, 158, BR[1 + (x > 5)])
        q.trait(P((PORTE + 24, 147), (PORTE + 21, 153), (PORTE + 25, 158), (PORTE + 22, 162)), BR[0])
    ombre(c, PORTE, 163, 52, 3); piece(c, f); G_ = D.HERBE; [ligne(c, PORTE + x, 164, PORTE + x + i % 3 - 1, 158 + i % 3, G_[1 + i % 3]) for i, x in enumerate((-52, -49, -47, -34, 43, 46, 49, 51))]; [c.px.__setitem__((slice(147 + Y0, 149 + Y0), slice(PORTE + x + X0, PORTE + x + w + X0)), G_[2]) for x, w in ((-41, 6), (6, 8), (12, 5))]
    # au mur : torchères, anneau, tonneaux ; une barque amarrée
    for x in (156, 268): piece(c, lambda q: (rect(q, x - 2, 96, x + 2, 104, FER[2]), ligne(q, x, 98, x, 86, BOIS[3], 2), rect(q, x - 3, 82, x + 4, 86, FER[3]), ligne(q, x - 3, 82, x + 4, 82, FER[5])))
    for x, y, k in ((318, 158, 1.), (338, 160, 1.1), (328, 168, 1.05)):
        def f(q):
            rect(q, x - 8 * k, y - 21 * k, x + 8 * k, y, BOIS[3]); rect(q, x - 9 * k, y - 17 * k, x + 9 * k, y - 5 * k, BOIS[3]); rect(q, x - 9 * k, y - 17 * k, x - 5 * k, y - 5 * k, BOIS[4]); rect(q, x + 4 * k, y - 20 * k, x + 8 * k, y - 1, BOIS[2]); [ligne(q, x + i * k, y - 19 * k, x + i * k, y - 2, BOIS[2]) for i in (-3, 1)]
            for v in (16, 6): rect(q, x - 9 * k, y - v * k, x + 9 * k, y - (v - 2) * k, FER[2]); ligne(q, x - 7 * k, y - v * k, x - 2 * k, y - v * k, FER[4])
            rect(q, x - 7 * k, y - 22 * k, x + 7 * k, y - 20 * k, BOIS[4])
        ombre(c, x, y, 13, 3); piece(c, f)
    for x in (392, 412): piece(c, lambda q: (rect(q, x, 132, x + 18, 158, BOIS[3]), rect(q, x, 132, x + 18, 135, BOIS[5]), [rect(q, x, v, x + 18, v + 2, BOIS[4]) for v in (143, 155)], ligne(q, x + 1, 156, x + 17, 136, BOIS[2], 2)))
    sur(a, c); _s['et'] = [(x, y, z) for x, y, z in et if a[int(y) + Y0, int(x) + X0].sum() < 260 and not (x > 16 and y > -22 and (x > 66 and y > 7 or x < 106 and y > -22)) and math.hypot(x + 62, y - 14) > 24 and y < 74]; return a


FEUX_PORTE = ((112, 6), (190, 6), (268, 6), (346, 6), (424, 6)); MURAUX = ((156, 82), (268, 82))
def porte(n=0):
    if 'p' not in _s:
        _s['p'] = fond_porte(); t = Toile(L, H); t.op[:] = False; soldat(t, 312, 14); [torche(t, x, y) for x, y in FEUX_PORTE]; _s['t'] = t
    a = _s['p'].copy(); banniere(a, 126, 40, 12, 66, n); banniere(a, 298, 40, 12, 66, (n + 5) % 16); t = _s['t']; m = t.op & ~((SY > 9) & (SY < 22) & (((SX - 78) % 26) < 16) & (SX > 66)) & ~((SY > 22) & (SX > 66)); a[m] = t.px[m]
    chaud = (1.0, .62, .30); w = 2 * math.pi * n / 16
    e = eclairer(a, (.40, .47, .74), [(x, y - 4, 58, 62, chaud, .95, .03) for x, y in FEUX_PORTE] + [(x, y, 74, 84, chaud, 1.25, .03) for x, y in MURAUX] + [(PORTE, 150, 100, 34, chaud, .45, .02), (-62, 14, 230, 170, (.30, .42, .62), .38, 0)], n)
    ci = _s['ciel'] & ~m & (SY < 124); e[ci] = _s['p'][ci]
    b = _s['b']; ea = SY >= b; k = np.clip((SY - b) / 100, 0, 1); v = 1.1 + .5 * np.sin(SX / 23. + SY / 6. + w) + .4 * np.sin(SX / 9. - SY / 3. - w) + .7 * k; q = EAU[np.clip(np.round(v), 0, 2).astype(int)]
    f = np.sin(SX / 6. + 2.7 * np.sin(SY * 2.4) + w) + np.sin(SY * 1.9 - 2 * w + .6 * np.sin(SX / 23.)); q[f > 1.72] = EAU[3]; q[f > 1.92] = EAU[4]
    for x, fo in [(x, .7) for x, _ in FEUX_PORTE] + [(x, 1.) for x, _ in MURAUX] + [(PORTE, .8)]:                                  # reflets des torches, en traits brisés
        d = np.abs(SX - x - 3 * np.sin(SY / 2.3 + w) - 2 * np.sin(SY / 5. - 2 * w)); lim = (3 + 9 * k * 2) * fo * (np.sin(SY * 2.1 + x + w) * .5 + .75); z = (d < lim) & (SY < b + 92 * fo) & (np.sin(SY * 1.57 + x) > -.55); q[z] = (q * .35 + FEU[1] * .65)[z]; z &= d < lim * .45; q[z] = FEU[2] * .9
    d = np.abs(SX + 62 - 3 * np.sin(SY / 2.1 + w) - 3 * np.sin(SY / 5.3 - w)); z = (d < (4 + 7 * k) * (.6 + .5 * np.sin(SY * 2.3 + w))) & (np.sin(SY * 1.57) > -.5) & (SY < 262); q[z] = rgb('8cb0c0')[0]; ec = (SY < b + 1.3 + np.sin(SX / 5 - w)); q[ec] = EAU[4]; e[ea] = q[ea]
    for x, y, z in _s['et']: C.px(e, x, y, rgb('f4f4e4 a8bcd4 6888b0')[int(np.clip(z * 2 + .9 * math.sin(w + z * 40), 0, 2))])
    [flamme(e, x, y - 1, n, .8, i * 1.7) for i, (x, y) in enumerate(FEUX_PORTE)]; [flamme(e, x, y, n, 1.05, 2 + i * 3) for i, (x, y) in enumerate(MURAUX)]
    t = BA.barque(352, 212, n); BA.amarre(t, 352, 212, 292, 180, n); xs = np.abs(SX - 352) < 50                                                          # la barque : son ombre sur l'eau, puis elle, éclairée par le mur
    om = (np.hypot((SX - 352) / 58, (SY - 231) / 6) < 1 + .06 * np.sin(SX / 2. + w)) & (SY > 222); e[om] = e[om] * .45 + EAU[0] * .3
    lum = np.array([.70, .61, .66])[None, None] * np.clip(1.12 - (SX - 300) / 420, .8, 1.1)[..., None]; e[t.op] = (t.px * lum)[t.op]
    for x in range(300, 405):                                 # l'eau clapote contre la coque
        k = 212 + round(.8 * math.sin(w)) + 2 + 17 * max(0, 1 - (abs(x - 352) / 56) ** 2.3) ** .5 - 2 + math.sin(x / 4 - w)
        if (x * 3 + n) % 11 < 8: C.px(e, x, k, EAU[4])
        if (x * 5 + n) % 13 < 5: C.px(e, x, k + 2, EAU[3])
    roseaux(e, n, ((-104, 176, 22, 46), (-76, 180, 18, 38), (-46, 186, 12, 28), (-92, 296, 26, 60), (420, 300, 26, 58))); return np.uint8(np.clip(e, 0, 255))


def roseaux(a, n, l, g=3):
    r = random.Random(g); f = 2 * math.pi * n / 16; V = rgb('0c1c2c 14302e 24483c 3c6848 648c64')
    for x, y, nb, ht in l:
        for i in range(nb):
            X, h, p, ph = x + r.gauss(0, nb * .42), ht * r.uniform(.6, 1.12), r.uniform(-5, 5), r.random(); Y = y + r.uniform(-3, 3); c = r.randrange(0, 3); v = 1.8 * math.sin(f + X / 21 + ph)
            for j in range(int(h)): u = j / h; C.px(a, X + (p + v) * u * u, Y - j, V[min(4, c + (u > .4) + (u > .85))], 2 if u < .5 and c else 1)
            if i % 4 == 0: [C.px(a, X + p + v, Y - h - j + 3, rgb('2c1c24 4a3030')[int(j > 2)], 2) for j in range(6)]


# ------------------------------------------------------------------ le dedans : murs, plancher, poutres
def piece_basse(g, pied=112, dalles=False):
    """Une salle du fort : mur chaulé sur un soubassement de pierre, poutres, plancher en fuite."""
    a = np.zeros((H, L, 3)); mur(a, SY < pied, CHAUX, 12, 26, g, 0, 3.3, .45); u = SY < 78 + 4 * D.bruit(g + 3, 12, 5); e = D.bruit(g + 4, 26, 12); lisse = u & (e < .9); v = 3.5 + .22 * D.bruit(g + 5, 16, 16) + .16 * D.bruit(g + 6, 2, 2); a[lisse] = CHAUX[np.clip(np.round(v), 2, 5).astype(int)][lisse]; bo = lisse & ~np.roll(lisse, -1, 0); a[bo] = CHAUX[1]
    s = (SY >= pied - 4) & (SY < pied); BO = np.array(BOIS, float); a[s] = BO[2]; a[SY == pied - 4] = BO[4]
    f = SY >= pied; z = np.maximum(1, SY - pied + 46) / 46; X = (SX - 160) / z; k = np.floor(X / 17); fr = X / 17 - k; r = np.random.default_rng(g).random(200); v = 2.8 + .9 * (r[(k.astype(int) + 60) % 200] - .5) + .13 * D.bruit(g + 7, 1.6, 9); a[f] = BO[np.clip(np.round(v), 1, 4).astype(int)][f]; a[f & (fr < .055 + .02 / z)] = BO[0]
    prof = np.log(z) * 5 + r[(k.astype(int) + 90) % 200] * 1.4; ab = f & ((prof % 1.4) < .06 / z + .02); a[ab] = BO[1]
    if dalles:                                                # sol de pierre : grandes dalles en quinconce
        SO = rgb('24222c 3c3a44 54505a 6c6870 848088'); w = np.log(z) * 9; rg = np.floor(w).astype(int); u = X / 34 + (rg % 2) * .5; co = np.floor(u).astype(int); al = np.random.default_rng(g + 9).random((64, 64)); v = 2.2 + 1.1 * (al[rg % 64, co % 64] - .5) + .3 * D.bruit(g + 8, 5, 2)
        a[f] = SO[np.clip(np.round(v), 1, 4).astype(int)][f]; hau = f & (w - rg < .1); a[hau] = SO[4]; a[f & ((w - rg > .9) | (u - co < .02 + .02 / z))] = SO[0]
    t = Toile(L, H); t.op[:] = False; piece(t, lambda c: (rect(c, -120, -24, 440, -9, BOIS[2]), ligne(c, -120, -9, 440, -9, BOIS[1]), rect(c, -120, -24, 440, -21, BOIS[3])))
    for x in range(-98, 440, 86):
        def f_(c): rect(c, x - 6, -24, x + 6, 4, BOIS[3]); rect(c, x - 6, -24, x - 3, 4, BOIS[4]); rect(c, x + 4, -24, x + 6, 4, BOIS[1]); rect(c, x - 6, 0, x + 6, 4, BOIS[2]); [ligne(c, x - 2 + i * 3, -22 + i * 5, x - 2 + i * 3, -8 + i * 3, BOIS[2]) for i in range(2)]
        piece(t, f_)
    sur(a, t); return a


def fenetre(t, x, y):
    """La fenêtre de l'infirmerie : cintrée, à petits carreaux et volets de bois, un bouquet de Clem sur l'appui."""
    V = lambda q, m, c: (q.px.__setitem__(m, hx(c)), q.op.__ior__(m))
    def f(c):
        o = lambda g: (np.abs(SX - x) < g) & (SY < y + 17) & (np.hypot(SX - x, (SY - y + 6)) < g) | (np.abs(SX - x) < g) & (SY >= y - 6) & (SY < y + 17)
        V(c, o(15), '8c5c38'); V(c, o(14) & (SX < x - 11), 'b87c4c'); V(c, o(12), '1a2c58'); V(c, o(12) & (SY > y + 5), '26407c'); V(c, o(12) & (np.hypot(SX - x - 5, SY - y + 6) < 4.5), 'f0f0dc'); [point(c, x + u, y + v, hx('c8d8e8')) for u, v in ((-7, -9), (-4, 1), (-9, 6), (4, 7))]
        V(c, o(12) & ((np.abs(SX - x) < 1) | (np.abs(SY - y + 5) < .6) | (np.abs(SY - y - 5) < .6)), 'a87044'); rect(c, x - 18, y + 16, x + 18, y + 19, hx('b87c4c')); ligne(c, x - 18, y + 16, x + 18, y + 16, hx('e0b078'))
    piece(t, f)
    for k in (-1, 1): piece(t, lambda c: (c.aplat(P((x + k * 16, y - 14), (x + k * 27, y - 17), (x + k * 27, y + 18), (x + k * 16, y + 15)), hx('5c7c6c')), [ligne(c, x + k * 17, y + v, x + k * 26, y + v - (1 if v < 0 else -1), hx('3c5448')) for v in (-9, -4, 1, 6, 11)], ligne(c, x + k * 27, y - 17, x + k * 27, y + 18, hx('8cac94'))))
    piece(t, lambda c: (rect(c, x - 11, y + 9, x - 4, y + 16, hx('b86440')), [c.trait(P((x - 8, y + 9), (x - 8 + d, y + 2 - abs(d) % 3)), hx('5c9450')) for d in (-5, -2, 2, 5)], [point(c, x - 9 + d, y + 1 - abs(d) % 3, hx(q), 2) for d, q in ((-5, 'f0d070'), (-2, 'f4e8f0'), (2, 'd8a0c0'), (5, 'f0d070'))]))


def soupirail(t, x, y):
    """Le soupirail des cages : large, bas, au ras du plafond, gros barreaux de fer dans une pierre épaisse. Pas de lune, juste un rai pâle."""
    def f(c):
        c.aplat(P((x - 34, y - 11), (x + 34, y - 11), (x + 38, y + 14), (x - 38, y + 14)), hx('6c6468')); [ligne(c, x + u, y - 11, x + u * 1.12, y + 14, hx('4c464e')) for u in (-22, 0, 22)]; c.aplat(P((x - 26, y - 6), (x + 26, y - 6), (x + 26, y + 6), (x - 26, y + 6)), hx('0e1834')); c.aplat(P((x - 26, y + 6), (x + 26, y + 6), (x + 32, y + 12), (x - 32, y + 12)), hx('b0a89c')); ligne(c, x - 34, y - 11, x + 34, y - 11, hx('a49c98'))
        [point(c, x + u, y + v, hx('8ca4c8')) for u, v in ((-20, -3), (-8, 1), (5, -2), (17, 2))]
        for u in (-19, -9, 1, 11, 21): rect(c, x + u - 2, y - 6, x + u, y + 7, FER[2]); ligne(c, x + u - 2, y - 6, x + u - 2, y + 7, FER[4])
        [ligne(c, x + u, y + 6, x + u + d, y + 1, D.HERBE[2]) for u, d in ((-24, 2), (-22, -1), (14, 1), (16, 3), (24, -2))]
    piece(t, f)


def lampe(t, x, y):
    piece(t, lambda c: (rect(c, x - 5, y - 3, x + 5, y, OR[1]), ligne(c, x - 5, y - 3, x + 5, y - 3, OR[3]), rect(c, x - 4, y - 14, x + 4, y - 4, hx('f4d088')), rect(c, x - 3, y - 17, x + 3, y - 15, OR[1]), ligne(c, x - 4, y - 14, x - 4, y - 4, OR[2]), ligne(c, x + 4, y - 14, x + 4, y - 4, OR[0]), ligne(c, x - 2, y - 20, x + 2, y - 20, OR[2]), ligne(c, x - 3, y - 19, x - 3, y - 17, OR[1]), ligne(c, x + 3, y - 19, x + 3, y - 17, OR[1])))


def perrin_assis(malade=True, ferme=False):
    """La tête de Perrin, droite, adossée aux oreillers ; ferme : paupières baissées."""
    return np.array(PE.perrin(not malade, 6 if malade and ferme else 11 if ferme else 0).crop((23, 10 if ferme else 11, 37, 25 if ferme else 26)))


def fond_infirmerie(souffle=0):
    a = piece_basse(31); t = Toile(L, H); t.op[:] = False; r = random.Random(7); fenetre(t, 284, 36)
    # la carte au mur, couverte de lignes à l'encre
    def f(c):
        rect(c, 34, 14, 108, 72, LIN[3]); c.px[c.op & (D.bruit(40, 7, 4) > .9)] = LIN[2]; rect(c, 32, 12, 110, 15, BOIS[3]); rect(c, 32, 71, 110, 74, BOIS[3]); K_ = hx('3a3040')
        for i in range(9): y = 20 + i * 4.6; c.trait(P(*[(102 - j * 7, y + 3 * math.sin(j * .9 + i * .6) + (j - 4) * (i - 3) * .18) for j in range(8 if i % 3 else 9)]), hx('6c5c5c') if i % 2 else K_)
        c.trait(P((38, 61), (52, 63), (66, 60), (82, 64), (104, 60)), hx('4878a0'), 2); [c.aplat(P((x, y), (x + 3, y - 5), (x + 6, y)), hx('8c7c64')) for x, y in ((92, 26), (86, 28), (46, 24), (98, 29), (50, 56))]
        [ligne(c, 64 - 3 * i, 30 + 2 * i, 63 - 3 * i, 31 + 2 * i, hx('a42c30')) for i in range(5)]; m = np.abs(np.hypot((SX - 46) / 1.3, SY - 42) - 5) < .8; c.px[m] = hx('a42c30')
        for x, y in ((38, 17), (104, 17), (38, 68), (104, 68)): point(c, x, y, FER[3], 2)
    piece(t, f)
    # étagère : fioles, bocaux d'herbe noire, linges ; herbes qui sèchent à la poutre
    piece(t, lambda c: (rect(c, 146, 44, 250, 47, BOIS[3]), ligne(c, 146, 44, 250, 44, BOIS[5]), [rect(c, x, 47, x + 3, 53, BOIS[2]) for x in (154, 240)]))
    for i, x in enumerate((152, 162, 171, 183, 194, 222, 233, 243)):
        q = i % 4; h = (12, 9, 15, 10)[q]; co = (hx('6c9c5c'), hx('b05858'), hx('24182c'), hx('d8a848'))[q]
        piece(t, lambda c: (rect(c, x - 3, 44 - h, x + 3, 43, VERRE[2]), rect(c, x - 3, 44 - h * .65, x + 3, 43, co), ligne(c, x - 3, 44 - h, x - 3, 42, VERRE[4]), rect(c, x - 2, 41 - h, x + 2, 43 - h, BOIS[4])))
    K.linge(t, 209, 43, .8)
    for i, x in enumerate((120, 134, 146, 322)):
        co = (rampe('24402c 3c6840 64904c'), rampe('5c3c5c 8c5c8c c094bc'), rampe('6c5424 a4843c d8bc60'))[i % 3]; piece(t, lambda c: (ligne(c, x, -8, x, 2, LIN[1]), rect(c, x - 2, 2, x + 2, 5, BOIS[4]), [c.trait(P((x, 5), (x + d * .6, 12), (x + d, 20 - abs(d) * .4)), co[(d + 9) % 3], 2) for d in (-6, -4, -2, 0, 2, 4, 6)]))
    # au fond, un second lit, vide et fait au carré ; le meuble aux quatre tiroirs
    lit(t, -78, 122, .9, False)
    def f(c):
        rect(c, 2, 84, 34, 126, BOIS[3]); rect(c, 0, 81, 36, 85, BOIS[4]); ligne(c, 0, 81, 36, 81, BOIS[5]); rect(c, 30, 85, 34, 126, BOIS[2])
        for i in range(4): y = 87 + i * 9.6; rect(c, 5, y, 29, y + 7, BOIS[4] if i < 3 else BOIS[3]); ligne(c, 5, y + 7, 29, y + 7, BOIS[1]); rect(c, 15, y + 2, 19, y + 4, OR[1]); point(c, 15, y + 2, OR[3])
    ombre(t, 18, 126, 26, 5); piece(t, f); K.bol(t, 24, 81, .9); K.linge(t, 10, 81, .55)
    # la table et le carnet, sous la carte
    def f(c): [rect(c, x, 110, x + 4, 134, BOIS[1 + j]) for j, x in enumerate((50, 104))]; c.aplat(P((50, 104), (106, 104), (112, 112), (44, 112)), BOIS[4]); rect(c, 44, 112, 112, 116, BOIS[2]); ligne(c, 50, 107, 107, 107, BOIS[3]); c.aplat(P((68, 103), (79, 105), (90, 103), (92, 109), (79, 111), (66, 109)), LIN[4]); ligne(c, 79, 105, 79, 110, LIN[1]); [ligne(c, 70 + d, 105 + 2 * j, 76 + d, 106 + 2 * j, hx('5c585c')) for j in range(2) for d in (0, 12)]
    ombre(t, 78, 133, 42, 6); piece(t, f); piece(t, lambda c: (rect(c, 98, 97, 104, 106, FER[2]), ligne(c, 100, 97, 107, 84, LIN[4]), ligne(c, 101, 97, 108, 85, LIN[2]))); piece(t, lambda c: (rect(c, 50, 95, 57, 106, VERRE[2]), [ligne(c, 51 + j, 105, 50 + j * 1.6, 98, NOIRE[1 + j % 3]) for j in range(5)], rect(c, 50, 92, 57, 95, BOIS[4])))
    # la cloison de planches : derrière, les cages ; une porte entrouverte
    def f(c):
        rect(c, 338, 4, 440, 124, BOIS[3]); [(rect(c, x, 4, x + 1, 124, BOIS[1]), ligne(c, x + 2, 4, x + 2, 124, BOIS[4])) for x in range(338, 440, 12)]; rect(c, 334, 2, 341, 126, BOIS[2]); ligne(c, 334, 2, 334, 126, BOIS[4]); [rect(c, 341, y, 440, y + 5, BOIS[2]) or ligne(c, 341, y, 440, y, BOIS[4]) for y in (22, 100)]
        rect(c, 366, 34, 420, 126, hx('d8a468')); ligne(c, 366, 34, 420, 34, hx('f4cc8c')); [ligne(c, x, 36, x, 126, hx('8c5c34')) for x in (371, 414)]; rect(c, 372, 40, 414, 126, hx('10101c')); rect(c, 386, 118, 414, 126, hx('3c2c28'))
        rect(c, 386, 74, 414, 120, hx('1c2030')); [rect(c, x, 78, x + 1, 120, hx('8c6444')) for x in range(388, 414, 6)]; rect(c, 386, 74, 414, 77, hx('a87c50')); rect(c, 386, 117, 414, 120, hx('a87c50')); [point(c, x, 104, hx('f8cc58'), 2) for x in (395, 401)]
        c.aplat(P((372, 40), (387, 47), (387, 134), (372, 126)), hx('b87840')); [ligne(c, x, 41 + (x - 372) * .47, x, 126 + (x - 372) * .5, hx('6c4024')) for x in (372, 377, 382, 387)]; [c.aplat(P((372, y), (386, y + 3), (386, y + 6), (372, y + 3)), FER[2]) for y in (56, 108)]; point(c, 383, 92, FER[5], 2)
    piece(t, f)
    # son uniforme d'Ardance, pendu, trop grand
    def f(c): rect(c, 350, 44, 364, 46, FER[3]); c.aplat(P((349, 48), (365, 48), (368, 62), (365, 84), (349, 84), (346, 62)), ROUGE[2]); c.aplat(P((349, 48), (353, 48), (351, 84), (349, 84), (346, 62)), ROUGE[1]); ligne(c, 357, 48, 357, 84, OR[1]); [point(c, 359, y, OR[3]) for y in (54, 61, 68)]; rect(c, 349, 72, 365, 74, BOIS[1])
    piece(t, f); lit(t, *LIT, 1.12, True, souffle)
    piece(t, lambda c: (rect(c, 268, 108, 292, 134, BOIS[3]), rect(c, 266, 105, 294, 109, BOIS[5]), rect(c, 272, 114, 288, 122, BOIS[4]), point(c, 280, 118, OR[2], 2), rect(c, 289, 109, 292, 134, BOIS[2]))); lampe(t, 280, 105); K.bol(t, 271, 105, .7)
    def f(c): c.aplat(P((300, 127), (322, 127), (324, 131), (298, 131)), BOIS[4]); [rect(c, x, 131, x + 3, 142, BOIS[2]) for x in (301, 318)]                   # le tabouret où Clem s'assoit
    ombre(t, 311, 142, 15, 3); piece(t, f); K.seau(t, 134, 140, .8); sur(a, t); return a


def lit(t, x, y, k, occupe, souffle=0):
    """Lit de bois vu de côté, oreiller à gauche. occupe : Perrin à demi assis ; souffle = 1 quand sa poitrine se soulève."""
    l = 88 if occupe else 104 * k; ombre(t, x + l / 2, y + 1, l * .6, 7); X = lambda u: x + u * k; Y = lambda v: y - v * k
    def f(c):
        [rect(c, x + u, y - 10 * k, x + u + 4, y, BOIS[2]) for u in (1, l - 5)]; rect(c, x, y - 14 * k, x + l, y - 7 * k, BOIS[3]); ligne(c, x, y - 14 * k, x + l, y - 14 * k, BOIS[5]); rect(c, x - 3, y - 38 * k, x + 2, y, BOIS[4]); rect(c, x + l - 2, y - 27 * k, x + l + 3, y, BOIS[3]); ligne(c, x - 3, y - 38 * k, x + 2, y - 38 * k, BOIS[5])
        c.aplat(P((x + 2, y - 21 * k), (x + l - 2, y - 21 * k), (x + l - 2, y - 13 * k), (x + 2, y - 13 * k)), LIN[4]); ligne(c, x + 2, y - 14 * k, x + l - 2, y - 14 * k, LIN[2])
        if not occupe:
            c.aplat(P((X(26), Y(22)), (X(101), Y(22)), (X(101), Y(10)), (X(26), Y(10))), ROUGE[2]); c.px[(np.abs(SX - X(30)) < 4 * k) & (SY < Y(10)) & (SY > Y(24)) & c.op] = LIN[3]; [ligne(c, X(u), Y(20), X(u - 3), Y(11), ROUGE[1]) for u in range(38, 100, 9)]; ligne(c, X(27), Y(10), X(100), Y(10), OR[1])
    piece(t, f)
    if not occupe: piece(t, lambda c: (c.aplat(P((x + 3, y - 27 * k), (x + 22 * k, y - 25 * k), (x + 24 * k, y - 20 * k), (x + 3, y - 19 * k)), LIN[4]), ligne(c, x + 5, y - 21 * k, x + 21 * k, y - 21 * k, LIN[2]))); return
    perrin_au_lit(t, x, y, l, souffle)


def perrin_au_lit(t, x, y, l, s):
    """Mêmes mesures que perrin.py debout : tête 14 px, buste 12 x 14, bras 17 px de long et 3 d'épais, jambes 24 px sous la couverture."""
    CH = rampe('2c3c50 44607c 6484a0 8cacc0 b4ccd4'); PA = rampe('5c3440 a4707c d0a4a0 ecd0c0'); NO = rampe('5c3440 a4707c b88a90 d0a4a0 ecd0c0' if GUERI else '0a0812 1c142c 34244c 54407c 8468b0'); Q = lambda *g: P(*[(x + a, y - b) for a, b in g]); T = lambda *g: P(*[(x + a, y - b - s) for a, b in g])
    def oreiller(c): c.aplat(Q((2, 50), (9, 48), (16, 50), (18, 38), (18, 24), (2, 23), (3, 36)), hx('e4d4b4')); [ligne(c, x + a, y - 47, x + a, y - 25, hx('b89c74')) for a in (6, 11)]; c.px[c.op & (SY > y - 27)] = hx('a48c70')
    piece(t, oreiller)
    def buste(c):
        c.aplat(T((18, 39), (25, 39), (28, 36), (29, 30)) + Q((29, 23), (15, 23)) + T((15, 34)), CH[2]); c.aplat(T((18, 39), (19, 36)) + Q((18, 23), (15, 23)) + T((15, 34)), CH[1]); c.aplat(T((20, 40), (25, 40), (23, 35)), PA[2]); c.trait(T((19, 39), (23, 34), (26, 39)), CH[4]); point(c, x + 24, y - 30 - s, hx('e8dcc0'))
    piece(t, buste)
    def couverture(c):                                       # hanches, genoux un peu relevés, pieds : le lit continue, plat, au-delà
        c.aplat(Q((24, 26), (31, 28), (38, 31), (44, 29), (51, 28), (54, 30), (58, 28), (61, 25), (l - 3, 24), (l - 2, 11), (24, 11)), ROUGE[2]); c.px[c.op & (SX < x + 29)] = LIN[4]; c.trait(Q((30, 28), (38, 30.5), (44, 28.4), (51, 27.4), (54, 29.4), (58, 27.4), (61, 24.4), (l - 4, 23.4)), ROUGE[3], 2)
        [ligne(c, x + a, y - b, x + a - 2, y - 13, ROUGE[1]) for a, b in ((36, 24), (43, 25), (49, 22), (60, 21), (68, 20), (77, 20))]; ligne(c, x + 29, y - 11, x + l - 2, y - 11, OR[1])
    piece(t, couverture)
    def bras_noir(c):                                        # épaule, coude, main posée sur le genou ; la peau pâle noircit vers les doigts
        c.trait(T((27, 35), (28, 32)) + Q((29, 30)), NO[3], 3); c.trait(Q((29, 30), (34, 31.4), (38, 33)), NO[2], 3); c.trait(Q((39, 34), (42, 33)), NO[1], 2); point(c, x + 43, y - 31, NO[1]); point(c, x + 40, y - 36, NO[1])
        [point(c, x + a, y - b, NO[4]) for a, b in ((29, 31), (31, 31), (33, 32), (36, 32), (38, 34), (41, 34))]
    piece(t, bras_noir); piece(t, lambda c: (c.trait(T((26, 37), (28, 34)), CH[3], 3), point(c, x + 28, y - 33 - s, CH[4], 2)))
    def bras_sain(c): c.trait(T((18, 36)) + Q((18, 30), (22, 27)), CH[2], 3); c.trait(T((17, 36)) + Q((17, 31)), CH[3]); c.trait(Q((24, 27), (26, 27)), PA[3], 2); point(c, x + 27, y - 26, PA[2])
    piece(t, bras_sain); poser_tete(t, x, y - s)


def poser_tete(t, x, y, ferme=False):
    q = perrin_assis(True, ferme); u, v = round(x + 13) + X0, round(y - 54) + Y0; m = q[..., 3] > 0; z = t.px[v:v + q.shape[0], u:u + q.shape[1]]; z[m] = q[..., :3][m]; t.op[v:v + q.shape[0], u:u + q.shape[1]] |= m


LIT = (166, 134); GUERI = False                               # GUERI : le bras de Perrin a retrouvé sa peau
def infirmerie(n=0):
    s = int(n % 16 in range(5, 11))                           # Perrin respire
    if ('i', s, GUERI) not in _s: _s['i', s, GUERI] = fond_infirmerie(s)
    a = _s['i', s, GUERI].copy(); c = Toile(L, H); c.op[:] = False
    if n % 16 == 13: poser_tete(c, *LIT, True); sur(a, c)
    chaud = (1., .74, .42)
    e = eclairer(a, (.34, .38, .60), [(280, 96, 210, 150, chaud, 1.05, .015), (280, 96, 70, 60, chaud, .45, .03), (286, 60, 60, 120, (.25, .35, .55), .35, 0), (78, 60, 120, 90, chaud, .28, .02), (394, 90, 40, 60, (.9, .5, .25), .12, .03)], n)
    x, y = 280, 100; t = 2 * math.pi * n / 16; [C.px(e, x + u, y - v - (n % 4 == 1), FEU[c]) for u, v, c in ((0, 1, 4), (0, 2, 4), (-1, 1, 3), (1, 1, 3), (0, 3, 3), (0, 4 + (n % 3 == 0), 2))]
    for i in range(14):                                      # poussière dans la lumière
        p = (i * .37 + n / 16) % 1; X, Y = 214 + (i * 47) % 130 + 4 * math.sin(t + i), 98 - 60 * p + (i * 13) % 20
        if .1 < p < .9: C.px(e, X, Y, rgb('f8dca0')[0])
    if (n // 2) % 8 in (3, 5): C.px(e, 395, 104, rgb('10121c')[0], 8, 2)                        # derrière la cloison, une bête cligne des yeux
    return np.uint8(np.clip(e, 0, 255))


# ------------------------------------------------------------------ la salle des cages
RENARD = """
.1.....1........
141...141.......
13311133 1......
1343333431......
1311331131......
14n4334n41..111.
.14433441..13331
..1ww1w1..133331
...11113331333w1
...1333333133ww1
..13w3333313ww1.
..13w33333311 1.
..13w1333331.1..
..1ww113331111..
..11..1111......
"""
BICHE = """
.11...11..............
1331.1331.............
.13313331.............
..1333331.............
..13n33n1.............
..1333331......111....
...13331.....113331...
...1ww331111133343311.
....11333333333433333w
.....133333343333333ww
.....1333333333333331.
....1w33333333333331..
....1ww3331113333331..
....11221w1.1222w11...
.....1111....11111....
"""
HULOTTE = """
..11111..
.1343431.
134343431
1wwn3nww1
1wnn4nnw1
.1ww4ww1.
134343431
133w3w331
13w3w3w31
133w3w331
13w3w3w31
.1333331.
..13.31..
..o1.1o..
"""
def bete(t, dessin, x, y, R, k=1, miroir=False, yeux=True):
    """Pose une petite bête derrière les barreaux : elle ne recouvre que l'intérieur de la cage. (x, y) = coin bas gauche."""
    lig = dessin.strip('\n').split('\n'); dedans = np.zeros((H, L), bool)
    for c in (hx('1e1a22'), *PAILLE, BOIS[1]): dedans |= (t.px == np.uint8(c)).all(2)
    for j, l in enumerate(lig):
        l = l[::-1] if miroir else l
        for i, c in enumerate(l):
            if c in '. ': continue
            col = {'n': hx('f4c850') if yeux else R[1], 'w': hx('f0e4cc'), 'o': hx('d8a040')}.get(c) or R[int(c) - 1]
            for u in range(k):
                for v in range(k):
                    X, Y = round(x) + X0 + i * k + u, round(y) + Y0 - (len(lig) - j) * k + v
                    if dedans[Y, X]: t.px[Y, X] = col


R_REN, R_BI, R_HU = rampe('5c2414 b44c20 f08838 ffb868'), rampe('54301f a06c44 d8a06c f8cc94'), rampe('3c2824 7c5c44 b48c64 e8c898')
CAGES = ((-12, 128, 58, 50), (62, 128, 66, 50), (150, 132, 92, 62), (268, 132, 92, 62)); HAUTES = ((-2, 78, 54, 34),)
def boite(t, x, y, l, h): rect(t, x - l / 2, y - h, x + l / 2, y - 1, hx('1e1a22')); t.op |= (np.abs(SX - x) <= l / 2) & (SY >= y - h) & (SY < y)


def fond_cages():
    a = piece_basse(51, 108, True); t = Toile(L, H); t.op[:] = False; m = SY >= 108; r = random.Random(4); PL = np.array(PAILLE, float)
    for i in range(1500):
        x, y = r.uniform(-118, 436), 112 + abs(r.gauss(0, 34)); k = 1 + (y - 110) / 90
        if D.bruit(52, 14, 5)[min(H - 1, int(y) + Y0), int(x) + X0] < .25 + (y - 112) / 90: continue
        w_, g_, c_ = r.uniform(3, 8) * k, r.uniform(-.35, .35), PL[r.choice((0, 1, 1, 2, 2, 3))]
        for q in range(int(w_)): C.px(a, x + q, y + q * g_, c_)
    soupirail(t, 224, 18)
    piece(t, lambda c: (rect(c, -48, 78, 84, 82, BOIS[3]), ligne(c, -48, 78, 84, 78, BOIS[5]), [rect(c, x, 82, x + 4, 128, BOIS[2]) for x in (-48, 80)]))                     # l'étagère qui porte la cage de la chouette
    boite(t, -2, 78, 54, 34); K.cage(t, -2, 78, 54, 34, .7); K.linge(t, 54, 78, .9); K.linge(t, 74, 78, .8)
    for q in CAGES: boite(t, *q); K.cage(t, *q)
    _s['c0'] = t.px.copy(), t.op.copy(); t2 = t
    K.bocaux(t, 366, 124, 1.); K.seau(t, 100, 140, .95); K.seau(t, 208, 142, .9); K.linge(t, 326, 144, 1.); K.bol(t, -40 + 44, 140, 1.1)
    # la porte vers l'infirmerie, ouverte : sa lumière entre
    def f(c):
        rect(c, -118, 14, -62, 124, hx('6c6068')); [(rect(c, x, y, x + 6, y + 11, hx('a89c94' if (y // 12) % 2 else '8c8280')), ligne(c, x, y, x + 6, y, hx('ccc0b0'))) for x in (-118, -68) for y in range(16, 124, 12)]; rect(c, -118, 12, -62, 20, hx('b4a89c')); ligne(c, -118, 12, -62, 12, hx('dcd0bc')); [ligne(c, x, 12, x, 20, hx('6c6068')) for x in (-104, -90, -76)]
        rect(c, -111, 21, -69, 124, hx('e8b868')); rect(c, -111, 21, -69, 40, hx('b88448')); rect(c, -111, 98, -69, 124, hx('8c5430')); ligne(c, -111, 98, -69, 98, hx('4c2c1c')); [ligne(c, -90 + d, 98, -90 + d * 1.9, 124, hx('5c3420')) for d in (-12, -4, 4, 12)]
        rect(c, -108, 50, -84, 53, hx('5c3420')); [(rect(c, x, 42, x + 4, 49, hx(q)), ligne(c, x, 42, x, 49, hx('f8ecc8'))) for x, q in ((-106, '4c8c4c'), (-99, 'b03c44'), (-92, '34243c'))]
        rect(c, -106, 78, -102, 108, hx('5c3420')); rect(c, -102, 96, -69, 102, hx('5c3420')); c.aplat(P((-102, 88), (-84, 86), (-69, 88), (-69, 96), (-102, 96)), hx('b02c34')); ligne(c, -92, 87, -69, 88, hx('e8584c')); rect(c, -102, 83, -93, 90, hx('fff4dc')); ligne(c, -102, 90, -93, 90, hx('b8a48c'))
        c.aplat(P((-69, 21), (-50, 13), (-50, 136), (-69, 124)), hx('7c4c2c')); [ligne(c, x, 21 - (x + 69) * .42, x, 124 + (x + 69) * .63, hx('3c2018')) for x in (-69, -63, -57, -50)]; [ligne(c, x + 1, 22 - (x + 69) * .42, x + 1, 123 + (x + 69) * .63, hx('a87040')) for x in (-69, -63, -57)]; [c.aplat(P((-69, y), (-52, y - s), (-52, y - s + 4), (-69, y + 4)), FER[2]) for y, s in ((40, 5), (100, -6))]; point(c, -55, 78, FER[5], 2)
    piece(t, f); piece(t, lambda c: (rect(c, 300, 14, 366, 17, BOIS[3]), [ligne(c, x, 17, x, 22, FER[3]) for x in (308, 326, 344, 360)], c.trait(P((308, 22), (304, 34), (308, 44), (312, 34), (308, 24)), LIN[2], 2), c.trait(P((326, 22), (326, 46)), CUIR_, 3), c.trait(P((344, 22), (338, 36), (344, 48), (350, 36), (344, 24)), CUIR_, 2), rect(c, 357, 22, 363, 42, LIN[3])))
    return a, t


CUIR_ = K.CUIR[2]
def sporien_en_cage(t, allure, n):
    """Le Sporien derrière les barreaux de la première cage, celle qui était vide."""
    import warnings; warnings.simplefilter('ignore'); sys.path.append(os.path.join(ICI, '..', 'sporien')); import sporien as SP
    q = np.array(SP.reduit(SP.ALLURES[allure](n))); q = q[:45]; X, Y = -31 + X0, 127 + Y0 - q.shape[0]; z = t.px[Y:Y + q.shape[0], X:X + q.shape[1]]; dedans = np.zeros(z.shape[:2], bool)
    for c in (hx('1e1a22'), *PAILLE, BOIS[1]): dedans |= (z == np.uint8(c)).all(2)
    m = dedans & (q[..., 3] > 0); z[m] = q[..., :3][m]


def cages(n=0, sporien='petit'):
    if 'c' not in _s: _s['c'] = fond_cages()
    f, t0 = _s['c']; t = Toile(L, H); t.px[:] = t0.px; t.op[:] = t0.op; w = 2 * math.pi * n / 16; res = int(n % 16 in range(4, 11))
    bete(t, RENARD, 53, 126, R_REN, 2, yeux=n not in (12, 13)); bete(t, BICHE, 118 + 4, 127 + 1 - 0, R_BI, 2, yeux=n not in (5, 6)); bete(t, BICHE, 246, 128, rampe('4c2c24 946448 c89468 ecbc8c'), 2, True, yeux=n not in (9, 10)); bete(t, HULOTTE, -4, 75, R_HU, 2, yeux=n not in (2, 3, 4))
    if sporien: sporien_en_cage(t, sporien, n)
    a = f.copy(); sur(a, t); chaud = (1., .72, .40)
    e = eclairer(a, (.36, .41, .64), [(-92, 90, 170, 110, chaud, 1.0, 0), (110, 26, 190, 150, chaud, 1.0, .02), (110, 30, 60, 56, chaud, .4, .03), (236, 96, 74, 70, (.25, .40, .70), .7, 0), (330, 60, 140, 110, chaud, .3, .02)], n)
    x = 110 + round(1.4 * math.sin(w)); c = Toile(L, H); c.op[:] = False; ligne(c, 110, -9, x, 14, FER[3]); lampe(c, x, 34); e[c.op] = c.px[c.op]; [C.px(e, x + u, 29 - v, FEU[q]) for u, v, q in ((0, 0, 4), (0, 1, 4), (-1, 0, 3), (1, 0, 3), (0, 2, 3), (0, 3 + (n % 3 == 0), 2))]
    for i in range(16):
        p = (i * .37 + n / 16) % 1; X, Y = 40 + (i * 53) % 210 + 4 * math.sin(w + i), 110 - 70 * p + (i * 13) % 20
        if .1 < p < .9: C.px(e, X, Y, rgb('f8dca0')[0])
    return np.uint8(np.clip(e, 0, 255))


if __name__ == '__main__':
    for nom, f in (('porte', porte), ('infirmerie', infirmerie), ('cages', cages)): Image.fromarray(f(0)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/f-{nom}.png')
