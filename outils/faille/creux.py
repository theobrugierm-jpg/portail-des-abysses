"""Décors de la nuit et du carrefour (chapitre 1, scènes 4 à 6) : le creux sous le rocher (feu, braises, froid, faille ouverte, aube),
la faille elle-même, ce qu'on voit derrière elle, le carrefour du vieux hêtre, la montée, et le carnet du soldat en gros plan.
Mêmes repères que camp.py. Usage : python3 creux.py dossier [nom…]"""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI]
import camp as K
from camp import B, D, Toile, rampe, hx, X0, Y0, L, H, SX, SY, NOIRE, P, piece, rect, ligne, point, ombre, bois, FOND_, LIN, BOIS, CUIR
FEU = (172, 156)                                           # le petit feu
CX, CY, RX, RY = 280, 128, 66, 17                          # la faille, à dix pas
VIOLET = rampe('120820 2a124c 4c2290 8040d0 b478f0 e4c4ff')
_c = {}


def rocher_creux(t):
    """Un grand rocher qui avance comme un toit, moussu dessus."""
    def f(c):
        m = c.aplat(P((-130, -30), (92, -30), (118, -6), (124, 18), (104, 34), (70, 42), (40, 60), (20, 96), (-20, 112), (-130, 118)), D.ROCHE[2])
        c.aplat(P((-130, -30), (92, -30), (118, -6), (60, 2), (-10, 14), (-130, 22)), D.ROCHE[3], dans=m); c.aplat(P((60, 2), (118, -6), (124, 18), (104, 34), (70, 42), (52, 24)), D.ROCHE[4], dans=m)
        c.aplat(P((70, 42), (40, 60), (20, 96), (-20, 112), (-60, 114), (-30, 70), (10, 44), (52, 30)), D.ROCHE[1], dans=m)
        for l in (((-60, 20), (-44, 60), (-70, 96)), ((10, 14), (20, 40)), ((60, 2), (66, 24), (58, 38)), ((-100, 40), (-84, 74))): c.trait(P(*l), D.ROCHE[0]); c.trait([(x + 1, y) for x, y in P(*l)], D.ROCHE[4])
        g = m & (SY < -4 + 10 * np.sin(SX / 23) + 3 * D.bruit(44, 3, 2)); c.px[g] = D.MOUSSE[2]; c.px[g & (D.bruit(45, 4, 2) > .3)] = D.MOUSSE[3]; h = g & ~np.roll(g, -1, 0); c.px[h] = D.MOUSSE[1]
    piece(t, f)
    m = (SY > 88) & (SY < 121 + 3 * np.sin(SX / 11) - np.clip(SX - 40, 0, 90) * .22) & (SX < 112 + 5 * np.sin(SY / 3)); dessus = piece_op(t); m &= ~dessus
    t.px[m] = np.uint8(t.px[m] * np.array([.62, .62, .72]))


def piece_op(t):
    """Ce qui est rocher (gris) : l'ombre n'y tombe pas deux fois."""
    o = np.zeros((H, L), bool)
    for c in D.ROCHE: o |= (t.px == c).all(2)
    return o


def base_creux():
    if 'b' not in _c:
        t, k = bois((190, 146), (290, 30), ((152, 73, 13, 66), (216, 75, 12, 65), (364, 80, 18, 63), (412, 94, 22, 67)), rai=(), lignes=(([(460, 104), (420, 90), (380, 84), (340, 80), (310, 74), (322, 62)], (14, 6), 8),))
        rocher_creux(t); m = np.hypot((SX - 128) / 82, (SY - 158) / 14) + .1 * D.bruit(28, 5, 2) < 1; D.terre(t, m)
        B.herber(t, k, ((130, 156, 92, 20), (CX, CY, RX + 14, RY + 12), (20, 100, 130, 30))); a = random.Random(5)
        for i in range(9):                                 # quelques pierres autour du feu
            g = i * .7; u, v = FEU[0] + 15 * math.cos(g), FEU[1] + 5 * math.sin(g); piece(t, lambda c: (rect(c, u - 3, v - 3, u + 2, v + 1, D.ROCHE[2]), rect(c, u - 3, v - 3, u + 1, v - 2, D.ROCHE[4])))
        m = np.hypot((SX - FEU[0]) / 11, (SY - FEU[1]) / 3.4) < 1; t.px[m] = K.CENDRE[1]
        B.planter(t, fougeres=((206, 104, 3, 12), (362, 104, 4, 13), *FOND_), rochers=((366, 202, 15, 12, 8), (-20, 226, 13, 10, 9))); _c['b'] = t.px.copy()
    return _c['b'].copy()


# ---------- la lumière ----------
def nuit(a, feu=0., lune=1., violet=0., n=0):
    """Nuit bleue ; feu : cercles de lumière chaude, par paliers ; violet : lueur de la faille."""
    a = a.astype(float); f = np.array([.37, .47, .68]) * (.78 + .22 * lune)
    k = np.broadcast_to(f, a.shape).copy()
    if feu:
        d = np.hypot((SX - FEU[0]) / 175, (SY - FEU[1] + 14) / 105) / (feu * (1 + .035 * math.sin(n * math.pi / 4) + .02 * math.sin(n * 3 * math.pi / 8))); q = np.clip(1 - np.floor(d * 7 + .3 * D.bruit(60, 2, 1) * .3) / 7, 0, 1)[..., None]; k = k * (1 - q) + q * np.array([1.12, .86, .56])
    if violet: d = np.hypot((SX - CX) / 150, (SY - CY) / 62); q = np.clip(1 - np.floor(d * 6) / 6, 0, 1)[..., None] * violet; k = k + q * np.array([.30, .10, .55])
    return np.uint8(np.clip(a * k, 0, 255))


def bord(g=0): return .16 * np.sin(SX * .42 + 1) + .12 * np.sin(SX * .97 + 2) + .07 * np.sin(SX * 1.9)
def forme(u, ecart=1.):
    """Rangées du haut et du bas de l'ouverture, pour une faille ouverte de u (0 à 1)."""
    s = (SX - CX - 3 * np.sin(SY / 5)) / (RX * min(1., .35 + u)); h = RY * u * np.clip(1 - np.abs(s) ** 1.7, 0, 1); return s, CY - h * (1 + bord()) * .9, CY + h * (1 - bord()) * .9, np.abs(s) < 1


def noircir(a, r, g=4):
    """L'herbe noire autour de la faille, sur un anneau de largeur r (0 à 1)."""
    if r <= 0: return
    d = np.hypot((SX - CX) / (RX + 44 * r), (SY - CY) / (RY + 19 * r)) + .10 * D.bruit(41, 3, 1.4); m = (d < 1) & (SY > 64); a[m] = np.uint8(a[m] * .25 + np.array(hx('14141e')) * .75); rd = random.Random(g)
    for _ in range(620):
        t, q = rd.uniform(0, 6.283), rd.uniform(.72, 1.0); x, y, h, p = CX + math.cos(t) * (RX + 44) * q, CY + math.sin(t) * (RY + 19) * q, rd.uniform(4, 9), rd.uniform(-3, 3)
        e = math.hypot((x - CX) / (RX + 44 * r), (y - CY) / (RY + 19 * r))
        if e < 1 and y > 68:
            for j in range(int(h * min(1, (1 - e) * 7)) + 1): X, Y = round(x + p * (j / h) ** 2) + X0, round(y - j) + Y0; a[Y, X] = NOIRE[min(4, 1 + int(j / h * 3.6))]


def faille(a, u, n=0):
    """La fente dans la terre : paroi du fond, noir, et tout en bas la lumière violette."""
    if u <= 0: return
    s, h, b, dans = forme(u); m = dans & (SY >= h) & (SY <= b); p = np.clip((SY - h) / np.maximum(1, 9 * u + 2), 0, 1)
    a[m] = hx('06040c'); mur = m & (SY - h < 3 + 6 * u + 1.5 * np.sin(SX * .7)); a[mur] = D.TERRE[0]; a[mur & (SY - h < 2)] = D.TERRE[1]; a[mur & ((SX * .6 + SY).astype(int) % 7 == 0)] = hx('241418')
    q = np.hypot((SX - CX) / (RX * .72), (SY - CY - 3 * u) / (RY * .62 * u + .1)) + .06 * np.sin(SX * .5 + n * math.pi / 8) + .05 * math.sin(n * math.pi / 8)
    for v, c in ((.95, 0), (.74, 1), (.52, 2), (.32, 3), (.15, 4)): a[m & ~mur & (q < v)] = VIOLET[c + (u > .75 and c > 2)]
    l = dans & (np.abs(SY - b) < 1); a[l] = D.TERRE[3]; l = dans & (np.abs(SY - h + 1) < 1); a[l] = VIOLET[2]


def glissent(a, n, u=1., N=16):
    """Cailloux et feuilles qui glissent vers la fente, en boucle."""
    r = random.Random(8)
    for i in range(26):
        g, f = r.uniform(0, 6.283), r.random(); q = (n / N + f) % 1; k = 1.75 - .95 * q * q; x, y = CX + RX * k * math.cos(g), CY + (RY + 7) * k * math.sin(g); c = hx(r.choice(('a8743a', '8a5a2c', '8c949c', 'c89850', '5c6c70')))
        if y > 66:
            for j in range(3): X, Y = round(x + j * math.cos(g) * 1.6) + X0, round(y + j * math.sin(g)) + Y0; a[Y, min(L - 1, X)] = np.uint8(np.array(c) * (.8 if j == 0 else .5 - .1 * j))
            a[Y - 1, min(L - 1, X)] = np.uint8(np.array(c) * .7)
    for i in range(12):                                    # grains de lumière qui montent
        x, f = CX + r.uniform(-RX, RX) * .7, r.random(); q = (n / N * (1 + i % 2) + f) % 1
        if u > .5: a[round(CY - 34 * q) + Y0, round(x + 3 * math.sin(q * 6 + i)) + X0] = VIOLET[5 if q < .4 else 4 if q < .75 else 3]


def cicatrice(a, noir=True):
    """La terre refermée : une couture de terre retournée, l'herbe grise autour."""
    if noir: noircir(a, .34)
    s = (SX - CX) / RX; y = CY + 2.4 * np.sin(SX * .3) + 1.6 * np.sin(SX * .8); d = np.abs(SY - y) / (5.5 * np.clip(1 - np.abs(s) ** 2, .02, 1) + .6); m = (np.abs(s) < 1) & (d < 1); a[m] = D.TERRE[1]; a[m & (d < .6)] = D.TERRE[2]; a[m & (d < .22)] = hx('140a10'); a[m & (SY < y) & (d > .7)] = D.TERRE[3]
    r = random.Random(2)
    for _ in range(16): u = r.uniform(-.9, .9); x, v = round(CX + RX * u) + X0, round(CY + r.uniform(-6, 6)) + Y0; a[v:v + 2, x:x + 3] = D.TERRE[4]; a[v + 2, x:x + 3] = D.TERRE[0]


def vent_nuit(n): 
    if ('v', n) not in _c: _c['v', n] = B.vent(base_creux(), n) if n is not None else base_creux(); 
    return _c['v', n].copy()
def lueurs(a, n):
    """L'herbe noire brille à peine, au loin."""
    r = random.Random(3)
    for i in range(16):
        x, y = r.uniform(316, 430), 0; y = 78 + (x - 316) * .16 + r.uniform(-4, 1); q = math.sin((n + i * 3) * math.pi / 8)
        if q > .1: a[round(y) + Y0, round(x) + X0] = VIOLET[4 if q > .8 else 3]
    return a


def creux(n, feu): return lueurs(nuit(vent_nuit(n), feu, n=n), n)
def creux_froid(n): return lueurs(nuit(vent_nuit(n), 0), n)
def creux_ouvert(n, u=1., noir=1.):
    a = vent_nuit(n); noircir(a, noir); a = nuit(a, 0, violet=.9 * u + .06 * math.sin(n * math.pi / 8)); faille(a, u, n); glissent(a, n, u); return a
def aube(a): a = a.astype(float); q = np.clip(1.1 - np.hypot((SX - 290) / 260, (SY - 20) / 190), 0, 1)[..., None]; return np.uint8(np.clip(a * (np.array([.66, .70, .84]) + q * np.array([.30, .22, .06])), 0, 255))
def creux_aube(n): a = vent_nuit(n); cicatrice(a); return aube(a)


# ---------- derrière la faille ----------
def derriere(n, u=1.):
    """Gros plan : entre deux bords de terre, une silhouette debout là où il n'y a pas de sol. u = ouverture."""
    a = np.zeros((H, L, 3), np.uint8); z = SY + 6; c0 = 160 + 7 * np.sin(z / 19) + 3 * np.sin(z / 7); w = 66 * u * np.clip(1 - np.abs((SY - 84) / 128) ** 2.4, 0, 1); j = 5 * np.sin(SY * .31) + 3 * np.sin(SY * .83 + 1); g, d = c0 - w - j * min(1, u * 2), c0 + w - j * .7 * min(1, u * 2)
    q = np.hypot((SX - 160) / 120, (SY - 60) / 120) + .05 * D.bruit(12, 14, 3) + .02 * math.sin(n * math.pi / 8); a[:] = np.array(VIOLET, np.uint8)[np.clip(5 - np.floor(q * 6.2), 0, 4).astype(int)]
    for i in range(5):                                     # brume qui passe
        y = 30 + 27 * i; m = np.abs(SY - y - 4 * np.sin(SX / 17 + n * math.pi / 8 + i * 2)) < 1.6 + math.sin(i * 2); a[m & (np.sin(SX / 23 - n * math.pi / 8 + i) > .1)] = VIOLET[3 if i % 2 else 2]
    s = np.array(Image.open(os.path.join(ICI, '..', 'sprites-ia', 'etranger-clos.png')).convert('RGBA')); s = s.repeat(2, 0).repeat(2, 1); ys, xs = np.nonzero(s[..., 3]); cx = (xs.min() + xs.max()) // 2; Y, X = ys + 140 - ys.max() + Y0, 160 - cx + xs + X0
    b = s[ys, xs, :3].astype(int); a[Y, X] = np.uint8(np.where(b.sum(1, keepdims=True) > 330, b * .16 + np.array([14, 8, 30]), b * .30 + np.array([6, 4, 14])))
    oeil = (np.abs(b - np.array((156, 220, 255))).sum(1) < 30) | (np.abs(b - np.array((31, 120, 240))).sum(1) < 30) | (np.abs(b - np.array((246, 250, 255))).sum(1) < 30); oeil &= Y < Y[oeil].min() + 8     # sans l'agrafe du manteau
    yy, xx = Y[oeil], X[oeil]; a[yy.min() - 5:yy.max() + 7, xx.min() - 5:xx.max() + 8] = np.minimum(a[yy.min() - 5:yy.max() + 7, xx.min() - 5:xx.max() + 8], np.uint8([26, 18, 44]))     # le visage reste dans l'ombre
    for dx in (-1, 4): a[yy, xx + dx] = hx('e8f4ff'); a[yy.max() + 1, xx + dx] = hx('8ea4e0')     # deux yeux très pâles
    t = (SX < g) | (SX > d); k = np.where(SX < g, g - SX, SX - d); R = D.TERRE; v = np.clip(np.floor(k / 11 + .5 * D.bruit(14, 4, 3)), 0, 3).astype(int); a[t] = np.array([hx('3a2230'), hx('24161e'), hx('170e16'), hx('0e080e')], np.uint8)[v][t]; a[t & (k < 2.2)] = VIOLET[3]; a[t & (k >= 2.2) & (k < 4)] = R[0]
    r = random.Random(6)
    for i in range(22):                                    # racines et cailloux pris dans la terre
        y = r.uniform(-20, 270); e = r.choice((-1, 1)); iy = int(np.clip(y + Y0, 0, H - 1)); x = (g if e < 0 else d)[iy, 0] + e * r.uniform(10, 70); c = R[r.choice((1, 1, 2))]
        X_, Y_ = round(x) + X0, round(y) + Y0
        if i % 2: a[max(0, Y_):Y_ + 4, max(0, X_):X_ + 6] = np.uint8(np.array(c) * .62); a[max(0, Y_):Y_ + 1, max(0, X_):X_ + 6] = np.uint8(np.array(c) * .9)
        else: 
            for j in range(16): yy_, xx_ = round(Y_ + j * .8), round(X_ + 3 * math.sin(j / 3)); a[min(H - 1, max(0, yy_)), min(L - 1, max(0, xx_))] = np.uint8(np.array(R[1]) * .8)
    return a


# ---------- le carrefour ----------
LETTRES = {'C': '.## #.. #.. #.. .##', 'O': '.#. #.# #.# #.# .#.', 'M': '#...# ##.## #.#.# #...# #...#', 'B': '##. #.# ##. #.# ##.', 'E': '### #.. ##. #.. ###'}
def panneau(a, x, y):
    """Vieux panneau de bois, pied en (x, y) : une flèche vers la gauche, « COMBE » gravé."""
    def bloc(x0, y0, x1, y1, c): a[Y0 + y0:Y0 + y1, X0 + x0:X0 + x1] = hx(c)
    bloc(x - 3, y - 36, x + 3, y + 1, '2c1a16'); bloc(x - 2, y - 35, x + 2, y, '7a5236'); bloc(x - 2, y - 35, x - 1, y, 'a87a50'); bloc(x + 1, y - 35, x + 2, y, '54362a')
    g, h, d = x - 17, y - 33, x + 17                        # la planche : pointe à gauche
    for j in range(13):
        r = abs(j - 6); bloc(g - 7 + r, h + j, d + 1, h + j + 1, '2c1a16')
        if 0 < j < 12: bloc(g - 6 + r, h + j, d, h + j + 1, 'dcb27c' if j == 1 else '94683f' if j == 11 else 'c0925c')
    u = g + 3
    for l in 'COMBE':
        q = LETTRES[l].split()
        for j, r in enumerate(q):
            for i, v in enumerate(r):
                if v == '#': a[Y0 + h + 4 + j, X0 + u + i] = hx('3a2018')
        u += len(q[0]) + 2


def carrefour():
    """Le vieux hêtre au milieu. À gauche l'herbe noire descend des hauts, quitte le chemin et file vers le village, là où montre le panneau ;
    à droite les bottes descendent vers le sud."""
    t, k = bois((190, 150), (250, 30), ((-104, 84, 18, 64), (66, 72, 12, 62), (236, 72, 11, 65), (290, 76, 14, 63), (414, 98, 24, 67)), rai=((40, 22, 140), (230, 40, 158), (330, 26, 150)))
    gauche = (SY > 70) & (SY < 160) & (np.abs(SX - np.interp(SY, (70, 88, 112, 158), (10, -36, 20, 150))) < np.interp(SY, (70, 158), (5, 30)) + 2 * D.bruit(28, 9, 3))
    droite = (SX > 146) & (np.abs(SY - np.interp(SX, (150, 220, 320, 440), (152, 152, 166, 206))) < np.interp(SX, (150, 440), (12, 26)) + 1.6 * D.bruit(29, 7, 2)); D.TERRES.clear(); D.terre(t, droite | gauche | (np.hypot((SX - 146) / 34, (SY - 152) / 12) < 1))
    B.ligne_noire(t, [(-130, 180), (-50, 168), (12, 157), (52, 147), (72, 135), (56, 124), (4, 106), (-22, 92), (-14, 80), (24, 70), (18, 62)], (17, 7), 8)
    K.pas_de_bottes(t, [(196 + 26 * i, float(np.interp(196 + 26 * i, (150, 220, 320, 440), (152, 152, 166, 206))) + (i % 3 - 1) * 5) for i in range(9)], (1, 4, 7))
    B.herber(t, k, ((60, 118, 130, 40), (290, 170, 150, 28), (160, 120, 46, 24)))
    B.planter(t, hetres=((160, 128, 44, 61), (322, 132, 22, 66)), rochers=((-74, 116, 20, 18, 5), (-50, 122, 10, 8, 6), (366, 226, 15, 12, 8), (-20, 218, 13, 10, 9)), fougeres=((226, 122, 3, 12), (-96, 134, 4, 14), (-88, 190, 7, 17), (40, 256, 9, 18), (300, 268, 10, 18), (-50, 272, 11, 18)))
    a = np.uint8(np.clip(t.px.astype(float) * np.array([1.05, 1.03, .98]) + 5, 0, 255)); panneau(a, 30, 143); return a


def montee():
    """Elodie seule : le chemin grimpe vers la gauche entre les hêtres, bordé d'herbe noire."""
    t, k = bois((150, 140), (-10, 28), ((-60, 78, 15, 62), (40, 72, 12, 65), (110, 74, 13, 63), (210, 80, 17, 66), (352, 90, 20, 64)), rai=((-70, 34, 150), (60, 30, 150), (250, 24, 150)))
    cy = np.interp(SX, (-120, -20, 100, 250, 440), (92, 104, 132, 158, 176)); D.terre(t, np.abs(SY - cy) < np.interp(SX, (-120, 440), (6, 19)) + 1.6 * D.bruit(29, 7, 2))
    B.ligne_noire(t, [(460, 150), (330, 136), (240, 124), (150, 108), (60, 90), (-20, 78), (-60, 68), (-50, 62)], (15, 7), 8); B.ligne_noire(t, [(460, 214), (330, 192), (230, 178), (130, 160), (30, 134), (-50, 114), (-140, 100)], (15, 8), 9)
    B.herber(t, k, ((150, 140, 330, 60),)); B.planter(t, hetres=((-96, 146, 28, 61), (296, 118, 26, 67)), rochers=((60, 196, 17, 14, 8), (350, 238, 13, 10, 9)), fougeres=((-20, 176, 3, 14), (180, 214, 4, 15), *FOND_))
    a = t.px.astype(float); return np.uint8(np.clip(a * np.array([.96, .98, 1.]) + 3, 0, 255))


# ---------- le carnet ----------
def carnet(page):
    """Gros plan : trois jours du carnet ; l'écriture se défait, puis s'arrête."""
    t = Toile(L, H); t.op[:] = True; v = np.floor((SY + 24) / 26).astype(int); g = np.sin(SX / 37 + v * 9) * 1.2 + np.sin(SY * 1.3 + 3 * np.sin(SX / 50 + v)) ; t.px[:] = np.array(BOIS, np.uint8)[np.clip(np.round(2.2 + .5 * g), 1, 3).astype(int)]; t.px[(SY + 24) % 26 < 1] = BOIS[0]
    ombre(t, 162, 88, 152, 92, .6)
    def f(c):
        rect(c, 34, 2, 288, 156, CUIR[1]); rect(c, 38, 4, 159, 151, LIN[3]); rect(c, 162, 4, 284, 151, LIN[4])
        for i in range(4): ligne(c, 36 - 0, 152 + i, 286, 152 + i, LIN[1 + i % 2])
        m = np.abs(SX - 160.5) < 7; m &= (SY > 4) & (SY < 151); c.px[m] = LIN[2]; c.px[m & (np.abs(SX - 160.5) < 2)] = LIN[1]
    piece(t, f, '1c100c'); K_ = hx('2c2838'); K2 = hx('5c5668'); r = random.Random(page * 7 + 1)
    ligne(t, 176, 18, 214 + 6 * page, 18, K_, 2); [ligne(t, 176 + 5 * i, 22, 176 + 5 * i, 27, hx('8c3028'), 2) for i in range((3, 6, 9)[page])]
    for j in range((11, 8, 3)[page]):                      # l'écriture : bien droite, puis penchée, puis presque rien
        y, x, e = 37 + 10 * j, 176, (0, 2, 4.2)[page]; fin = 270 - r.uniform(0, 26) - (60 if j == (10, 7, 2)[page] else 0)
        while x < fin:
            w = r.uniform(7, 17)
            for i in range(int(w)): q = y + (j * .5 * page) * (x - 176) / 90 + r.uniform(-e, e) * .4 + (1.4 + .5 * page) * math.sin((x + i) * 1.7); point(t, x + i, q, K_ if i % 4 else K2)
            if r.random() < .5: ligne(t, x + 2, y - 4 - e, x + 2 + page, y, K_)
            x += w + 5
    if page == 0:                                          # croquis de l'herbe, une main barrée
        for i in range(13): x = 62 + 6 * i; h = 34 + 18 * math.sin(i * 1.1); t.trait(P(*[(x + 9 * math.sin(i) * (u / 8) ** 2, 104 - h * u / 8) for u in range(9)]), K_, 1 + i % 2)
        ligne(t, 52, 105, 146, 105, K2); t.trait(P((66, 140), (66, 124), (70, 116), (72, 126), (76, 113), (79, 126), (84, 114), (86, 127), (91, 118), (91, 134), (86, 142)), K_); ligne(t, 60, 142, 98, 114, hx('a83c30'), 2); [ligne(t, 104, 122 + 7 * i, 142 - 9 * i, 122 + 7 * i, K2) for i in range(3)]
    elif page == 1:                                        # des bêtes, toutes tournées du même côté
        for x, y, s in ((60, 60, 1.), (104, 50, .8), (70, 104, 1.1), (116, 98, .9)):
            q = lambda *l: P(*[(x + a * s, y + b * s) for a, b in l]); t.trait(q((0, 26), (0, 10), (4, 4), (22, 3), (28, -8), (36, -9), (40, -4), (32, 0), (27, 10), (26, 26)), K_, 2); t.trait(q((9, 26), (9, 13)), K_); t.trait(q((20, 26), (20, 13)), K_); t.trait(q((29, -8), (25, -18)), K_); t.trait(q((31, -9), (33, -19)), K_); point(t, x + 34 * s, y - 6 * s, hx('a83c30'), 2)
        t.trait(P((52, 140), (142, 140), (134, 135)), hx('a83c30'), 2); ligne(t, 142, 140, 134, 145, hx('a83c30'), 2)
    else:                                                  # une tache d'encre, et plus rien
        m = np.hypot((SX - 100) / 17, (SY - 70) / 14) + .22 * np.sin(np.arctan2(SY - 70, SX - 100) * 7) < 1; t.px[m] = K_; [point(t, 100 + r.gauss(0, 24), 70 + r.gauss(0, 20), K_, 2) for _ in range(14)]
    d = np.hypot((SX - 150) / 260, (SY - 70) / 170); t.px[:] = np.uint8(t.px * np.clip(1.08 - .5 * np.floor(d * 6) / 6, .4, 1)[..., None]); return t.px.copy()


DECORS = {'creux': lambda: creux(0, 1.), 'creux-nuit': lambda: creux(0, .5), 'creux-froid': lambda: creux_froid(0), 'creux-ouvert': lambda: creux_ouvert(0), 'creux-aube': lambda: creux_aube(0), 'derriere': lambda: derriere(0), 'carrefour': carrefour, 'montee': montee, **{f'carnet-{i + 1}': (lambda i=i: carnet(i)) for i in range(3)}}
if __name__ == '__main__':
    for n in sys.argv[2:] or DECORS: Image.fromarray(DECORS[n]()).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/{n}.png')
