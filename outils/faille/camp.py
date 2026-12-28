"""Décors du camp vide (chapitre 1, scène 3) : le camp, puis ses quatre coins vus de près (tente, feu, cages, lisière) et l'arbre au couteau.
Pinceaux et repères de ../cerf/bosquet.py : scène de 320 x 180 dans un décor de 560 x 308. Lumière de fin d'après-midi posée en dernier (`soir`).
Usage : python3 camp.py dossier [nom…]   -> images de contrôle. Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'cerf'), os.path.join(ICI, '..', 'loup')]
import bosquet as B
from bosquet import D, Toile, rampe, hx, X0, Y0, L, H, xx, yy, NOIRE
SX, SY = xx - X0, yy - Y0                                  # repères de la scène
TOILE = rampe('24282f 444a54 666e78 88909a acb2b6 d2d4ce')
BOIS = rampe('24140e 4a2e1e 6e4a30 946a44 b88c5c dab484')
FER = rampe('14161c 2c3038 484e58 6c747e 98a2aa ccd4d8')
PAILLE = rampe('5e4420 8a6a30 b89444 dcbc64 f4dc90')
CUIR = rampe('2c1810 54321e 7c5030 a47248 c89a6c e8c498')
CENDRE = rampe('1a181c 38343a 5c585c 868284 b4b0ac')
LIN = rampe('5a5450 8c8478 bcb4a4 e0d8c4 f6f0e0')
VERRE = rampe('24343c 48646c 7c9ca0 b4d0cc e8f8f0')


def piece(t, f, bord='14101a'):
    """Dessine f sur une toile à part, la cerne, puis la pose. f reçoit la toile et une fonction de passage aux repères du décor."""
    c = Toile(L, H); f(c); c.contour(hx(bord)); t.px[c.op] = c.px[c.op]; return c.op
def P(*pts): return [(x + X0, y + Y0) for x, y in pts]
def rect(c, x0, y0, x1, y1, k): c.aplat(P((x0, y0), (x1, y0), (x1, y1), (x0, y1)), k)
def ligne(c, x0, y0, x1, y1, k, e=1): c.trait(P((x0, y0), (x1, y1)), k, e)
def point(c, x, y, k, e=1): c.pt(round(x) + X0, round(y) + Y0, k, e)
def ombre(t, x, y, a, b, f=.66): m = (np.hypot((SX - x) / a, (SY - y) / b) < 1); t.px[m] = np.uint8(t.px[m] * np.array([f, f, f + .12]))


def tente(t, x, y, k=1.):
    """La grande tente : la façade à gauche, le long pan à droite, piquets au cordeau."""
    q = lambda *l: [(x + a * k, y + b * k) for a, b in l]
    ombre(t, x + 50 * k, y + 1, 112 * k, 9 * k)
    def f(c):
        pan = c.aplat(P(*q((0, -84), (112, -80), (142, -3), (40, 2))), TOILE[3]); g = c.aplat(P(*q((0, -84), (40, 2), (-42, 2))), TOILE[4])
        u = (SX - x) / k; v = (SY - y) / k
        for i in range(1, 5): a = 40 + 25.5 * i; b = 28 * i; ligne(c, *q((b, -83.5 + i * .8))[0], *q((a, 1.5 - i))[0], TOILE[2]); ligne(c, *q((b + 1, -83 + i * .8))[0], *q((a + 1.4, 1.5 - i))[0], TOILE[4])
        c.px[pan & (v > -14 + 2 * np.sin(u / 7))] = TOILE[2]; c.px[pan & (v < -74 + 1.6 * np.sin(u / 9))] = TOILE[5]
        c.px[g & (u < -8) & (u * 1.9 + v < -66)] = TOILE[5]
        c.aplat(P(*q((0, -66), (15, 2), (-17, 2))), hx('16161e')); c.aplat(P(*q((0, -66), (-6, -20), (-19, 2), (-25, 2), (-10, -34))), TOILE[2]); c.aplat(P(*q((0, -66), (8, -24), (15, 2), (22, 2), (12, -34))), TOILE[3])
        ligne(c, *q((-9, -30))[0], *q((-4, -31))[0], LIN[2]); ligne(c, *q((9, -30))[0], *q((5, -31))[0], LIN[2])
        rect(c, x - 1, y - 92 * k, x + 1, y - 82 * k, BOIS[3])
    piece(t, f)
    for a, b, d in ((-42, 2, -60), (142, -3, 160), (105, 0, 114), (72, 1, 80)):
        x0, y0 = q((a * .55 if a < 0 else a - 9, -26))[0]; x1, y1 = q((d, 7))[0]; ligne(t, x0, y0, x1, y1, LIN[2]); [ligne(t, x1 + i, y1 - 4, x1 + i, y1 + 2, BOIS[1 + 2 * (i == 0)]) for i in (0, 1)]


def foyer(t, x, y, k=1., marmite=True):
    """Pierres en rond, cendres, bois noirci ; trépied et marmite pleine."""
    m = np.hypot((SX - x) / (26 * k), (SY - y) / (8 * k)) < 1; t.px[m] = CENDRE[1]; t.px[np.hypot((SX - x) / (20 * k), (SY - y) / (5.6 * k)) < 1] = CENDRE[3]
    a = random.Random(3)
    for _ in range(int(40 * k)): g, r = a.uniform(0, 6.28), a.random() ** .5; point(t, x + 19 * k * r * math.cos(g), y + 5 * k * r * math.sin(g), CENDRE[a.choice((1, 2, 4))])
    def pierres(l):
        for g in l:
            u, v = x + 25 * k * math.cos(g), y + 7.6 * k * math.sin(g); w = 5.4 * k * a.uniform(.8, 1.1)
            def f(c): c.aplat(P((u - w, v + 1), (u - w * .7, v - w * .8), (u + w * .3, v - w), (u + w, v - w * .2), (u + w * .8, v + 2)), D.ROCHE[2]); c.aplat(P((u - w * .7, v - w * .8), (u + w * .3, v - w), (u + w * .2, v - w * .4), (u - w * .5, v - w * .3)), D.ROCHE[4])
            piece(t, f)
    pierres([math.pi * (1 + i / 7) for i in range(1, 7)])
    piece(t, lambda c: [ligne(c, x - 14 * k, y + 2, x + 9 * k, y - 4 * k, hx('2a2024'), max(2, round(3 * k))), ligne(c, x + 14 * k, y + 3, x - 8 * k, y - 3 * k, hx('3a2c2c'), max(2, round(3 * k)))])
    if marmite:
        def f(c):
            for d in (-21, 21, 3): ligne(c, x + d * k, y + (4 if d != 3 else -4) * k, x, y - 46 * k, BOIS[2 if d > 0 else 3], 2 if k > .8 else 1)
        piece(t, f); ligne(t, x, y - 44 * k, x, y - 28 * k, FER[3])
        def g(c):
            m = c.masse(c.masque(P((x - 12 * k, y - 26 * k), (x + 12 * k, y - 26 * k), (x + 13 * k, y - 16 * k), (x + 7 * k, y - 8 * k), (x - 7 * k, y - 8 * k), (x - 13 * k, y - 16 * k))), FER, 7, poil=0); rect(c, x - 13 * k, y - 28 * k, x + 13 * k, y - 25 * k, FER[4]); rect(c, x - 10 * k, y - 28 * k, x + 10 * k, y - 26.5 * k, hx('b8763a'))
        piece(t, g)
        for d in (-1, 1): ligne(t, x + d * 12 * k, y - 27 * k, x, y - 33 * k, FER[3])
    pierres([math.pi * i / 7 for i in range(0, 8)])


def bol(t, x, y, k=1.):
    def f(c): c.aplat(P((x - 5 * k, y - 4 * k), (x + 5 * k, y - 4 * k), (x + 3 * k, y), (x - 3 * k, y)), BOIS[3]); ligne(c, x - 5 * k, y - 4 * k, x + 5 * k, y - 4 * k, BOIS[5]); ligne(c, x - 3 * k, y - 3.4 * k, x + 3 * k, y - 3.4 * k, hx('c88448')); ligne(c, x + 2 * k, y - 4 * k, x + 7 * k, y - 8 * k, BOIS[4])
    piece(t, f)


def buches(t, x, y, n, r):
    """Un tas de rondins, vu en bout, tous du même calibre."""
    def f(c):
        for j in range(n):
            for i in range(n + 1 - j):
                u, v = x + (i - (n - j) / 2) * r * 2.05, y - r - j * r * 1.8; d = np.hypot(SX - u, SY - v); m = d < r; c.px[m] = BOIS[4]; c.op |= m; c.px[m & (d > r - 1.1)] = BOIS[1]; r > 3 and c.px.__setitem__(np.abs(d - r * .45) < .5, BOIS[3])
    ombre(t, x, y, n * r * 1.7, 3); piece(t, f)


def cage(t, x, y, l, h, k=1., brisee=False, paille=True):
    """Cage de bois : fond, paille, barreaux. brisee : des barreaux arrachés de l'intérieur, éclats et poils."""
    dx, dy = 14 * k, 10 * k; ombre(t, x + dx / 2, y, l * .62 + dx, 7 * k); a = random.Random(round(x)); e = max(2, round(3 * k)); pas = 9 * k
    def f(c):
        rect(c, x - l / 2 + dx, y - h - dy, x + l / 2 + dx, y - dy, hx('1e1a22')); c.aplat(P((x - l / 2, y), (x + l / 2, y), (x + l / 2 + dx, y - dy), (x - l / 2 + dx, y - dy)), BOIS[1])
        if paille:
            m = (np.abs(SX - x - dx / 2) < l / 2 + 1) & (SY < y - 1) & (SY > y - dy - 4 * k + 2 * np.sin(SX / 5)); c.px[m] = PAILLE[2]; c.op |= m
            for _ in range(int(l * 1.4)): u, v = x + dx / 2 + a.uniform(-l / 2, l / 2), y - a.uniform(1, dy + 4 * k); ligne(c, u, v, u + a.uniform(-5, 5), v - a.uniform(-1, 2), PAILLE[a.choice((1, 3, 3, 4))])
        n = int(l / pas)
        for i in range(n + 1): u = x - l / 2 + dx + i * l / n; ligne(c, u, y - h - dy, u, y - dy, BOIS[1])                      # barreaux du fond
        c.aplat(P((x - l / 2, y - h), (x + l / 2, y - h), (x + l / 2 + dx, y - h - dy), (x - l / 2 + dx, y - h - dy)), BOIS[3]); [ligne(c, x - l / 2 + i * l / n, y - h, x - l / 2 + dx + i * l / n, y - h - dy, BOIS[2]) for i in range(1, n)]
        for i in range(n + 1):
            u = x - l / 2 + i * l / n
            if brisee and .28 < i / n < .8:
                q, s = a.uniform(.2, .36) * h, a.uniform(.1, .3) * h; c.trait(P((u, y), (u - 2 - a.uniform(0, 4), y - q)), BOIS[3], e); c.trait(P((u, y - h), (u - 3, y - h + s)), BOIS[3], e); point(c, u - 5, y - q - 2, BOIS[5], 2); continue
            rect(c, u - e / 2, y - h, u + e / 2, y, BOIS[3]); ligne(c, u - e / 2, y - h, u - e / 2, y, BOIS[4])
        for v in (y - h, y - e): rect(c, x - l / 2 - 1, v, x + l / 2 + 1, v + e, BOIS[3]); ligne(c, x - l / 2 - 1, v, x + l / 2 + 1, v, BOIS[5])
        if not brisee: rect(c, x - l / 2 - 1, y - h * .5, x + l / 2 + 1, y - h * .5 + e, BOIS[3])
        for s in (-1, 1): rect(c, x + s * l / 2 - 2, y - h - 1, x + s * l / 2 + 2, y + 1, BOIS[2]); [point(c, x + s * l / 2 - 1, v, FER[4], 2) for v in (y - h + 2, y - 5)]
    piece(t, f)
    if brisee:
        for i in range(9):                                 # les morceaux ont volé vers l'extérieur
            u, v, g = x - l * .5 + a.uniform(-10, l * .7), y + a.uniform(5, 17) * k, a.uniform(-.4, .4); w = a.uniform(6, 17) * k
            piece(t, lambda c: ligne(c, u, v, u + w * math.cos(g), v + w * math.sin(g) * .5, BOIS[4], 2)); point(t, u, v, BOIS[5])
        for i in range(5): u, v = x - l * .22 + i * l * .13, y - h * (.16 + .1 * (i % 2)); [ligne(t, u, v + j, u - 4, v + 2 + j * 1.6, hx(('c08850', 'e0b47c', '9c6438')[j])) for j in range(3)]


def bocaux(t, x, y, k=1.):
    """Une caisse ouverte, remplie de bocaux d'herbe noire étiquetés."""
    ombre(t, x, y, 34 * k, 5)
    def f(c):
        for i in range(4):
            u, v = x - 21 * k + i * 14 * k, y - 11 * k; w = 5.5 * k; rect(c, u - w, v - 19 * k, u + w, v, VERRE[1]); rect(c, u - w + 1, v - 17 * k, u + w - 1, v - 1, VERRE[2]); rect(c, u - w + 1, v - 22 * k, u + w - 1, v - 19 * k, BOIS[4])
            for j in range(5): ligne(c, u - 3 * k + j * 1.6 * k, v - 2, u - 4 * k + j * 2 * k, v - (10 + (j * 3 + i) % 5) * k, NOIRE[1 + j % 3])
            ligne(c, u - w + 2, v - 16 * k, u - w + 2, v - 9 * k, VERRE[4]); rect(c, u - 3 * k, v - 8 * k, u + 4 * k, v - 3 * k, LIN[3]); ligne(c, u - 2 * k, v - 5 * k, u + 2 * k, v - 5 * k, CENDRE[1])
        for v in (0, 7): rect(c, x - 30 * k, y - (14 - v) * k, x + 30 * k, y - (8 - v) * k, BOIS[3]); ligne(c, x - 30 * k, y - (14 - v) * k, x + 30 * k, y - (14 - v) * k, BOIS[5])
        for s in (-1, 1): rect(c, x + s * 27 * k - 2, y - 14 * k, x + s * 27 * k + 2, y, BOIS[2])
    piece(t, f)


def drapeau(t, x, y, n, k=1.):
    """Petit drapeau gris ; n traits à l'encre."""
    ombre(t, x + 3, y, 7 * k, 2)
    def f(c):
        ligne(c, x, y - 30 * k, x, y, BOIS[4]); ligne(c, x + 1, y - 30 * k, x + 1, y, BOIS[2]); c.aplat(P((x + 2, y - 30 * k), (x + 20 * k, y - 27 * k), (x + 17 * k, y - 21 * k), (x + 20 * k, y - 15 * k), (x + 2, y - 17 * k)), TOILE[4]); ligne(c, x + 2, y - 17 * k, x + 20 * k, y - 15 * k, TOILE[2])
        for i in range(n): ligne(c, x + (4 + 2.4 * i) * k, y - 26 * k, x + (4 + 2.4 * i) * k, y - 20 * k, hx('1c1a24'))
    piece(t, f)


def ballot(t, x, y, k=1.):
    """Dix peaux roulées, poil dehors, attachées par un nœud de montagne."""
    ombre(t, x, y, 27 * k, 5); P_ = [rampe(q) for q in ('2c1810 54321e 7c5030 a47248', '2a2624 4c4642 746c64 a09688', '3a2018 6e4228 9c6438 c89058')]; a = random.Random(2)
    def f(c):
        n = 0
        for j, l in enumerate((4, 3, 2, 1)):
            for i in range(l):
                u, v, q = x + (i - (l - 1) / 2) * 12 * k, y - 5.4 * k - j * 8.2 * k, P_[n % 3]; n += 1; g = np.arctan2(SY - v, SX - u); d = np.hypot((SX - u) / 1.2, SY - v) + .9 * np.sin(g * 11 + n); m = d < 5.8 * k; c.px[m] = q[2]; c.op |= m; c.px[m & (SY < v - 2 * k)] = q[3]; c.px[m & (d > 4.4 * k) & (SY > v)] = q[1]; c.px[m & (d < 2.7 * k)] = CUIR[5]; c.px[m & (d < 1.5 * k)] = q[0]
        for d in (-1, 1): ligne(c, x + d * 7 * k, y - 35 * k, x + d * 17 * k, y, LIN[1], 3); ligne(c, x + d * 7 * k, y - 35 * k, x + d * 17 * k, y, LIN[3], 2)
        ligne(c, x - 9 * k, y - 27 * k, x + 9 * k, y - 27 * k, LIN[3], 2); rect(c, x - 3, y - 30 * k, x + 3, y - 24 * k, LIN[4]); ligne(c, x + 3, y - 25 * k, x + 6, y - 17 * k, LIN[3], 2)
    piece(t, f)


def seau(t, x, y, k=1.):
    ombre(t, x, y, 11 * k, 3)
    def f(c): c.aplat(P((x - 8 * k, y - 14 * k), (x + 8 * k, y - 14 * k), (x + 6 * k, y), (x - 6 * k, y)), BOIS[3]); [ligne(c, x + d * k, y - 13 * k, x + d * .8 * k, y - 1, BOIS[2]) for d in (-4, 0, 4)]; [ligne(c, x - 8 * k + v * .1, y - v * k, x + 8 * k - v * .1, y - v * k, FER[3]) for v in (4, 11)]; rect(c, x - 7 * k, y - 15 * k, x + 7 * k, y - 13 * k, hx('5aa6b8')); ligne(c, x - 4 * k, y - 15 * k, x + 1, y - 15 * k, hx('c8ecec'))
    piece(t, f)
    [ligne(t, x + d * 8 * k, y - 14 * k, x + d * 5 * k, y - 21 * k, FER[4]) for d in (-1, 1)]; ligne(t, x - 5 * k, y - 21 * k, x + 5 * k, y - 21 * k, FER[4])


def linge(t, x, y, k=1.):
    def f(c): [rect(c, x - 9 * k, y - (3 + 3 * j) * k, x + 9 * k, y - 3 * j * k, LIN[3 + j % 2]) or ligne(c, x - 9 * k, y - 3 * j * k, x + 9 * k, y - 3 * j * k, LIN[1]) for j in range(3)]; rect(c, x - 2, y - 9 * k, x + 3, y - 7 * k, hx('b05858'))
    piece(t, f)


def pas_de_bottes(t, pts, lisse=()):
    """Empreintes : semelles à trois clous ; celles de `lisse` n'en ont pas."""
    for i, (x, y) in enumerate(pts):
        m = np.hypot((SX - x) / 4.6, (SY - y) / 2) < 1; t.px[m] = D.TERRE[1]; t.px[np.hypot((SX - x - 6) / 2.3, (SY - y) / 1.7) < 1] = D.TERRE[1]
        if i not in lisse: [point(t, x + a, y + b, hx('140a0a')) for a, b in ((-3, 0), (1, -1), (1, 1))]


def tasser(t, x, y, a, b): D.terre(t, np.hypot((SX - x) / a, (SY - y) / b) + .12 * D.bruit(28, 5, 2) < 1)
def soir(px, f=1.):
    """Le soleil baisse : lumières dorées, ombres un peu plus froides."""
    a = px.astype(float); l = a.mean(2, keepdims=True) / 255; return np.uint8(np.clip(a * (1 + f * (np.array([.14, .02, -.16]) * l + np.array([.02, -.05, -.02]))), 0, 255))


def bois(centre, clair, arbres, g=22, lignes=(), rai=((-40, 22, 150), (60, 30, 150), (210, 40, 158), (330, 20, 150))):
    t = Toile(L, H); B.base(t, clair); k = B.sol(t, centre, g); B.feuilles_mortes(t, 12, 60)
    for q in lignes: B.ligne_noire(t, *q)
    B.planter(t, hetres=arbres); B.rais(t, rai); return t, k
FOND_ = ((-88, 190, 7, 17), (398, 200, 8, 17), (40, 256, 9, 18), (300, 262, 10, 18), (-50, 272, 11, 18), (390, 276, 13, 18))


def camp():
    t, k = bois((160, 140), (150, 30), ((-96, 92, 22, 64), (-34, 76, 14, 62), (150, 71, 11, 66), (214, 73, 13, 65), (398, 90, 22, 67), (348, 78, 14, 63)), lignes=(([(460, 150), (404, 128), (362, 108), (334, 92), (318, 76), (330, 62)], (18, 7), 8),))
    tasser(t, 150, 146, 118, 20); B.herber(t, k, ((150, 146, 130, 28), (30, 100, 110, 34), (240, 100, 70, 20)))
    tente(t, 26, 106, .74); [buches(t, x, 104, n, r) for x, n, r in ((-52, 3, 5), (-84, 3, 3.4))]
    cage(t, 176, 98, 38, 26, .7); cage(t, 226, 100, 38, 26, .7); cage(t, 284, 108, 62, 48, .8, True)
    for i, (x, y) in enumerate(((306, 124), (320, 121), (334, 118), (348, 115))): drapeau(t, x, y, i + 1, .55)
    foyer(t, 154, 128, .72); [bol(t, 154 + 42 * math.cos(g), 130 + 11 * math.sin(g), .7) for g in [i * math.pi / 4 + .2 for i in range(8)]]
    B.planter(t, fougeres=((-66, 122, 3, 13), (376, 158, 6, 14), *FOND_), rochers=((366, 190, 15, 12, 8), (-20, 218, 13, 10, 9))); return soir(t.px)


def feu():
    t, k = bois((180, 140), (150, 30), ((-92, 96, 24, 64), (-20, 78, 15, 62), (330, 78, 15, 65), (404, 98, 24, 67)))
    tasser(t, 196, 146, 128, 24); B.herber(t, k, ((196, 146, 140, 32), (60, 90, 130, 30)))
    tente(t, 40, 92, .8); [buches(t, x, 96, n, r) for x, n, r in ((246, 3, 6), (288, 3, 4.4), (320, 3, 3))]
    g = [i * math.pi / 4 + .22 for i in range(8)]; [bol(t, 222 + 66 * math.cos(q), 146 + 15 * math.sin(q), 1.1) for q in g if math.sin(q) < 0]; foyer(t, 222, 142, 1.25); [bol(t, 222 + 66 * math.cos(q), 148 + 15 * math.sin(q), 1.1) for q in g if math.sin(q) >= 0]
    B.planter(t, fougeres=((-70, 128, 3, 13), (376, 150, 6, 14), *FOND_), rochers=((366, 196, 15, 12, 8), (-20, 218, 13, 10, 9))); return soir(t.px)


def cages():
    t, k = bois((180, 144), (120, 30), ((-92, 96, 24, 64), (-28, 76, 14, 62), (52, 74, 13, 66), (404, 98, 24, 67), (366, 76, 13, 63)))
    tasser(t, 190, 140, 128, 26); B.herber(t, k, ((190, 140, 140, 34), (60, 98, 90, 24)))
    cage(t, -40, 116, 58, 42); cage(t, 52, 112, 58, 42); cage(t, 226, 128, 118, 84, 1.15, True)
    seau(t, 128, 134); linge(t, 152, 137, .9); bocaux(t, 338, 148, 1.1)
    B.planter(t, fougeres=((-100, 150, 3, 13), *FOND_), rochers=((380, 214, 15, 12, 8), (-20, 218, 13, 10, 9))); return soir(t.px)


DRAPEAUX = [(300, 112), (277, 117), (254, 121), (224, 126), (201, 130), (78, 150)]          # du premier soir (en haut) au dernier : vingt pas d'un coup
def lisiere():
    """La pente remonte vers le nord (à droite) ; l'herbe noire vient d'en haut et a dépassé tous les drapeaux."""
    t, k = bois((120, 150), (250, 34), ((-92, 96, 24, 64), (-20, 78, 15, 62), (60, 74, 12, 66), (352, 82, 17, 65), (410, 96, 22, 67), (208, 72, 11, 63)))
    for i in range(2): B.ligne_noire(t, [(52 + 30 * i, 168 - 14 * i), (110, 152 - 12 * i), (180, 138 - 10 * i), (250, 122 - 8 * i), (310, 104 - 6 * i), (346, 84), (330, 72), (344, 62)], (30, 12), 8 + i)
    B.herber(t, k, ((150, 134, 170, 34), (320, 90, 60, 30)))
    for i, (x, y) in enumerate(DRAPEAUX): drapeau(t, x, y, i + 1, .72 + .04 * i)
    B.planter(t, fougeres=((-70, 128, 3, 13), *FOND_), rochers=((366, 196, 15, 12, 8), (-20, 218, 13, 10, 9), (-46, 112, 12, 10, 5))); return soir(t.px)


def arbre():
    """Le bord du camp : le hêtre aux encoches, le ballot, et les traces qui partent vers le sud (à gauche)."""
    t, k = bois((150, 146), (80, 30), ((-96, 90, 20, 64), (-40, 74, 13, 62), (84, 72, 12, 66), (300, 76, 14, 65), (400, 96, 24, 67)))
    D.terre(t, (np.abs(SY - 168 - (SX - 60) * -.03) + 1.5 * D.bruit(28, 9, 2) < 11) & (SX < 236) | (np.hypot((SX - 212) / 50, (SY - 160) / 13) < 1)); B.herber(t, k, ((60, 168, 190, 15), (214, 150, 70, 26)))
    B.planter(t, hetres=((226, 134, 38, 61),)); tente(t, 316, 102, .6)
    for i in range(4): ligne(t, 219, 92 + 5 * i, 229, 91 + 5 * i, D.ECORCE[0]); ligne(t, 220, 93 + 5 * i, 229, 92 + 5 * i, hx('f0e0b8' if i == 3 else 'b89c6c'))
    ballot(t, 268, 152); pas_de_bottes(t, [(196 - 27 * i, 166 + (i % 3 - 1) * 5) for i in range(12)], (1, 4, 7, 10))
    B.planter(t, fougeres=((180, 118, 3, 12), *FOND_), rochers=((366, 196, 15, 12, 8), (-20, 218, 13, 10, 9))); return soir(t.px)


def tente_dedans(manteaux=False):
    """L'intérieur de la tente : la toile, un lit de camp, une table et un carnet ouvert, des croquis épinglés."""
    t = Toile(L, H); t.op[:] = True; pied = 100; n = D.bruit(5, 4, 60) * .03
    v = .62 - np.abs(SX - 160) / 520 - np.clip(30 - SY, 0, 90) / 190 + n; t.px[:] = np.array(TOILE, np.uint8)[np.clip(np.round(v * 5 + .3 * np.sin(SX / 9 + SY / 60)), 1, 4).astype(int)]
    for x in range(-110, 440, 78): m = np.abs(SX - x - (SX - 160) * 0 - (SY - 60) * (x - 160) / 900) < .8; t.px[m & (SY < pied)] = TOILE[1]
    m = SY >= pied + 1.5 * D.bruit(9, 9, 200)[0]; q = np.clip(np.round(2.6 - np.abs(SX - 170) / 190 + .3 * D.bruit(8, 13, 4)), 1, 3).astype(int); t.px[m] = np.array(D.TERRE, np.uint8)[q][m]; t.px[(SY >= pied - 3) & ~m] = TOILE[1]
    m = (np.abs(SY - 146) < 27 + 1.2 * np.sin(SX / 7)) & (np.abs(SX - 150 - (146 - SY) * .3) < 150); t.px[m] = TOILE[2]; t.px[m & ((SX + SY * .3).astype(int) % 34 < 1)] = TOILE[1]; t.px[m & (np.abs(SY - 146) > 24)] = TOILE[1]                     # tapis de sol
    for x in (-60, 176, 372): piece(t, lambda c: (rect(c, x - 3, -24, x + 3, 104, BOIS[3]), ligne(c, x - 3, -24, x - 3, 104, BOIS[4]), ligne(c, x + 2, -24, x + 2, 104, BOIS[1])))
    piece(t, lambda c: (rect(c, -120, 4, 440, 9, BOIS[2]), ligne(c, -120, 4, 440, 4, BOIS[4])))
    # l'entrée, à gauche : le jour, le camp
    m = B.D.Toile(L, H).masque(P((-24, 104), (4, 14), (34, 104)), doux=False); t.px[m] = hx('a8b86c'); t.px[m & (SY < 70)] = hx('d8dc9c'); t.px[m & (SY < 62 + 4 * np.sin(SX / 5)) & (SY > 44 + 5 * np.sin(SX / 3))] = hx('54884c'); t.px[m & (SY > 94)] = hx('a07a50')
    piece(t, lambda c: (c.aplat(P((4, 12), (-26, 104), (-40, 104), (-20, 50)), TOILE[4]), c.aplat(P((4, 12), (34, 104), (48, 104), (26, 50)), TOILE[3])))
    # croquis épinglés
    a = random.Random(4)
    for i, (x, y) in enumerate(((84, 34), (110, 30), (136, 36), (200, 32), (228, 36), (96, 62), (124, 64), (212, 62))):
        def f(c):
            rect(c, x - 10, y - 12, x + 10, y + 12, LIN[3 + i % 2]); point(c, x, y - 11, hx('a83c30'), 2); K = hx('3a3444')
            if i % 3 == 0: [c.trait(P((x + d, y + 8), (x + d * 1.3, y), (x + d * 1.8 + 1, y - 6)), K) for d in (-5, -2, 1, 4)]
            elif i % 3 == 1: c.trait(P((x - 6, y + 7), (x - 6, y + 1), (x + 4, y), (x + 5, y + 7)), K); c.trait(P((x + 4, y), (x + 7, y - 5)), K); [c.trait(P((x + 6, y - 5), (x + 6 + d, y - 9)), K) for d in (-4, 0)]
            else: [c.trait(P((x - 6, y - 5 + 3 * j), (x + 6 - j % 2 * 3, y - 5 + 3 * j)), K) for j in range(4)]
        piece(t, f)
    # le lit de camp, couverture au carré
    ombre(t, 318, 134, 74, 8)
    def f(c):
        [rect(c, x, 116, x + 4, 134, BOIS[2]) for x in (256, 374)]; rect(c, 252, 106, 382, 118, TOILE[3]); rect(c, 252, 104, 382, 107, LIN[3]); rect(c, 282, 101, 382, 116, hx('7c3a34')); rect(c, 282, 101, 382, 103, hx('a85448')); [ligne(c, x, 103, x, 116, hx('5c2828')) for x in (314, 348)]; c.aplat(P((254, 104), (256, 96), (278, 96), (281, 104)), LIN[4]); ligne(c, 256, 104, 280, 104, LIN[1])
    piece(t, f); piece(t, lambda c: (rect(c, 300, 124, 344, 142, BOIS[3]), rect(c, 300, 124, 344, 127, BOIS[4]), rect(c, 318, 129, 326, 135, FER[4]), rect(c, 300, 134, 344, 135, FER[3])))
    # la table et le carnet
    ombre(t, 216, 140, 46, 7)
    def f(c):
        [rect(c, x, 116, x + 4, 141, BOIS[1 + j]) for j, x in enumerate((182, 246))]; c.aplat(P((180, 108), (252, 108), (258, 117), (174, 117)), BOIS[4]); rect(c, 174, 117, 258, 121, BOIS[2]); ligne(c, 180, 112, 254, 112, BOIS[3])
        c.aplat(P((200, 107), (215, 109), (230, 107), (233, 114), (216, 116), (197, 114)), LIN[4]); ligne(c, 215, 109, 216, 115, LIN[1]); [ligne(c, 201 + d, 109 + j * 2, 211 + d, 110 + j * 2, CENDRE[2]) for j in range(2) for d in (0, 17)]
        rect(c, 184, 101, 190, 110, FER[2]); ligne(c, 187, 101, 194, 88, LIN[4]); rect(c, 241, 97, 248, 111, VERRE[2]); [ligne(c, 242 + j, 110, 241 + j * 1.6, 100, NOIRE[1 + j % 3]) for j in range(5)]; rect(c, 241, 94, 248, 97, BOIS[4])
    piece(t, f)
    if manteaux:
        piece(t, lambda c: rect(c, 38, 48, 84, 51, BOIS[3]))
        for x, r in ((48, 0), (74, 1)):
            R_ = rampe('14201a 24402c 38603c 548450 78a868 a4cc88') if r else CUIR
            def f(c):
                for d in (-1, 1): c.aplat(P((x + d * 6, 56), (x + d * 10, 58), (x + d * 13, 84), (x + d * 9, 85)), R_[2 if d > 0 else 3]); rect(c, x + d * 11 - 2, 81, x + d * 11 + 2, 85, R_[1])
                c.aplat(P((x - 6, 54), (x + 6, 54), (x + 8, 62), (x + 6, 76), (x + 10, 99), (x + 2, 101), (x - 9, 99), (x - 6, 76), (x - 8, 62)), R_[3]); c.aplat(P((x + 2, 56), (x + 7, 58), (x + 6, 76), (x + 10, 99), (x + 3, 101)), R_[2]); ligne(c, x + 1, 58, x + 1, 100, R_[1]); rect(c, x - 7, 75, x + 6, 77, CUIR[1]); point(c, x, 75, hx('d8a044'), 2)
                c.aplat(P((x - 8, 56), (x - 4, 51), (x + 4, 51), (x + 8, 56), (x + 4, 60), (x - 4, 60)), LIN[2]); [point(c, x - 7 + 3 * i, 57 + i % 2 * 2, LIN[3 + i % 2], 2) for i in range(5)]
            piece(t, f)
    # une lanterne pendue, éteinte
    ligne(t, 160, 9, 160, 22, FER[3]); piece(t, lambda c: (rect(c, 154, 22, 166, 25, FER[3]), rect(c, 155, 25, 165, 37, VERRE[1]), rect(c, 157, 26, 159, 34, VERRE[3]), rect(c, 154, 37, 166, 40, FER[3])))
    d = np.hypot((SX - 30) / 210, (SY - 120) / 120); a = t.px.astype(float) * (.66 + .5 * np.clip(1 - np.floor(d * 6) / 6, 0, 1))[..., None]; t.px[:] = np.uint8(np.clip(a * np.array([1.04, 1., .92]), 0, 255)); return t.px.copy()


DECORS = {'camp': camp, 'camp-feu': feu, 'camp-cages': cages, 'camp-lisiere': lisiere, 'camp-arbre': arbre, 'camp-tente': tente_dedans, 'camp-tente-manteaux': lambda: tente_dedans(True)}
if __name__ == '__main__':
    for n in sys.argv[2:] or DECORS: Image.fromarray(DECORS[n]()).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/{n}.png')
