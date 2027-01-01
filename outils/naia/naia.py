"""Naïa, mage d'eau de Port-Salvène, sprite de combat 64x64 (01/01/2027, d'après une image d'inspiration de Théo).
Trois traits : longues oreilles, carré noir à raie, grandes manches blanches ; un ruban d'eau suit ses mains.
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Usage : python3 outils/naia/naia.py [dossier, par défaut outils/sprites-ia] -> naia.png, naia-attente.png, naia-pieces/*.png"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CHEV = R('0c0c16 191b2a 2a2f44 465070 8496b8')
PEAU = R('6a2c22 a65a3e d08c60 eeb482 fcd4a6')
BLANC = R('4a5a86 93a8d0 cddcf0 f8fcff')
NUIT = R('0c1022 1a2140 2b365e 48588a')
GALON = R('14344e 1f6288 3c9cc0 8cd4e4')
EAU = R('1a5490 3c94d4 7cccf0 c4f0fc ffffff')
C = {}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (BLANC, 'LADF'), (NUIT, 'RSMK'), (GALON, 'pPgG'), (EAU, '12345'),
             (R('7a4a14 e0a83c fce49c'), 'xyz'), (R('12101c 24527c 64b4dc fcfcfc'), 'nTtW')):
    C.update(zip(l, r))

TETE = """
......oooooo......
....ooabhhbboo....
...oabhhhHHhbbo...
..oabhhHHhhbabho..
.oabhhhbhhbabbhbo.
.oabhhbbhbbCabbho.
oabhhbabbbCCCabhbo
oabhbbabbCCcCCabbo
oabhbabbCCCccCCabo
oabbbabuCCCccCCabo
oabhbabnnuCCunnabo
oabhbannnnCCnnnnbo
oabbbaunWTCCCWTnbo
oabhbauCTtCCuTtCao
oabhbauCCCCuCCCCao
oabhhauuCCCCCCCuao
oabhba.muCCCCumaao
oabbba..mmuumm.abo
oabhba...llll..abo
oaobbao........aoo
.ooabao........oo.
..oaoo..........o.
..o.o.............
"""
OREILLE = """
lm........
lCmm......
.lCCm.....
.lmCCm....
..lmCCmm..
..lmuCCCm.
...lmuCCCm
....lmuuCu
.....lluum
.......ll.
"""
OREILLE_LOIN = """
....ml
...mCl
..mCCl
.mCCul
mCCul.
mCul..
mul...
.l....
"""
COU = """
oaaaaaaaaao
oaaaaaaaaao
oaalllllaao
oaallmmmaao
.oallmmuao.
..olmmuuo..
"""
PERLE = """
.y.
121
143
.1.
"""
BUSTE = """
....LDlmmmulDL....
..RpPLDlmuClDPpR..
.RSpgPLDluCDPgpSR.
.RSSpgPLDlDPgpSMR.
.RSMSpgPLDPgpSMMR.
.RSMMSpgPPgpSMMKR.
.RSMMMSpgPpSMMMKR.
..RSMMMSpgPpSMKR..
..RSSMMMSpgPpMMR..
..RSSSMMMSpgPpR...
...RSSSMMMSpgPR...
...LADDDFFFFDFL...
...LAADDDFFDDFL...
...pPPgyzygggPp...
...pPPPgyygggPp...
"""
MAIN_HAUT = """
.......m......
...mm.mClm....
...mCllClCl...
...mCllClCl.m.
....lCmCmCllCl
mm..lCmCmCmCl.
mCl.lCCCuCCCl.
.mClCccCCCul..
.mCCCcCCCuul..
..lCCCCuuul...
...lmCCuul....
....mCCul.....
....mCCul.....
"""
MAIN_BAS = """
........m.......
....mm.mCl......
....mCllCl......
.mm..lClCl......
.mCl.lClCl..mm..
..lCl.lCmCl.mCl.
...lCllCuCl.mCl.
.mmmlCuCCCumCl..
.mCClCCcCCCCCl..
..lluCCccCCCCl..
....lCCCcCCCul..
.....lCCCCCCu...
......llCCCu....
........ll......
"""
PIED = """
.RSSMR...
.RSMMRR..
RSSMMKMR.
RSSSMMMKR
.RRRRRRRR
"""


def grille(im, x0, y0, g):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch in C and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = C[ch]


def forme(im, pts, r, zones=()):
    """Tissu : aplat, zones (ton, points...) posées au pixel, contour d'un pixel, plus clair côté lumière (haut, droite)."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), r[2]); d = ImageDraw.Draw(t)
    for k, *pl in zones:
        c = k if isinstance(k, tuple) else r[k]
        d.polygon(pl, fill=c) if len(pl) > 2 else d.line(pl, fill=c)
    c, p = t.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]:
                bord = not (dans(x - 1, y) and dans(x + 1, y) and dans(x, y - 1) and dans(x, y + 1))
                p[x, y] = r[0] if bord else c[x, y]


def galon(im, pts):
    """Tresse bleue le long d'un ourlet : deux pixels d'épaisseur, maille claire un pixel sur trois."""
    p = im.load(); m = Image.new('L', (N, N)); ImageDraw.Draw(m).line(pts, fill=255, width=1); q = m.load()
    ici = [(x, y) for y in range(N) for x in range(N) if q[x, y]]
    for x, y in ici:
        p[x, y] = GALON[3 if (x + y) % 3 == 0 else 2]
        for dx, dy in ((0, 1),):
            if (x + dx, y + dy) not in ici and y + dy < N: p[x + dx, y + dy] = GALON[0]


def courbe(pts, n=40):
    """Catmull-Rom : (x, y, demi-largeur) le long du ruban."""
    P = [pts[0], *pts, pts[-1]]; s = []
    for i in range(1, len(P) - 2):
        for k in range(n):
            u = k / n
            s.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
                           for a, b, c, d in zip(P[i - 1], P[i], P[i + 1], P[i + 2])))
    return s


def ruban(im, pts, phase=0):
    """Ruban d'eau : bord bleu, corps clair, filet blanc brisé qui avance avec la phase (0 à 1)."""
    s = courbe(pts); val = {}; long = 0; prec = s[0]
    for i, (x, y, e) in enumerate(s):
        long += math.dist(prec[:2], (x, y)); prec = (x, y)
        a = s[min(i + 1, len(s) - 1)]; b = s[max(i - 1, 0)]; g = math.dist(a[:2], b[:2]) or 1
        nx, ny = -(a[1] - b[1]) / g, (a[0] - b[0]) / g
        if ny > 0: nx, ny = -nx, -ny                      # la normale regarde vers le haut : côté lumière
        k = -e
        while k <= e:
            q = (round(x + nx * k), round(y + ny * k)); u = k / max(e, .5)
            if q not in val or abs(u) < abs(val[q][0]): val[q] = (u, long)
            k += .4
    p = im.load()
    for (x, y), (u, t) in val.items():
        if not (0 <= x < N and 0 <= y < N): continue
        v = (t / 13 - phase + u * .3) % 1
        bas = (x, y + 1) not in val; haut = (x, y - 1) not in val
        p[x, y] = EAU[0 if bas and v < .6 else 1 if bas else 4 if haut and v < .4 else 3 if haut else 4 if v < .1 else 3 if v < .28 else 2 if v < .72 else 1]


BRAS = [(22, 30, 3.2), (19, 38, 2.9), (10, 34, 2.1)]
def membre(im, pts):
    """Bras nu : lumière en haut à droite, ombre dessous, contour brun."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya)
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / g ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray: val[x, y] = 3 if (-dx * .5 - dy * .85) / ray > -.35 else 2
    p = im.load()
    for (x, y), k in val.items():
        haut = (x, y - 1) not in val or (x - 1, y) not in val; bas = (x, y + 1) not in val or (x + 1, y) not in val
        p[x, y] = PEAU[0 if bas else 1 if haut else k]


# runes du bras, de l'épaule aux doigts :
# une tige suit l'axe du bras, de courtes branches partent d'un côté puis de l'autre
RUNES = [(21, 32), (21, 33), (21, 34), (20, 35), (20, 36), (19, 37), (18, 38), (17, 38), (16, 37), (15, 37), (14, 36), (13, 36), (12, 35), (11, 35), (10, 34), (9, 33), (9, 32), (8, 31), (7, 30)]
SIGNES = {2: [(22, 35), (22, 36)], 4: [(19, 35), (19, 34)], 8: [(16, 36), (17, 35)], 10: [(14, 37)], 12: [(12, 34), (13, 33)], 16: [(10, 31)], 17: [(6, 32), (7, 32)]}   # rang sur la tige : branche
RUNE = R('1450b4 2c8cf4 7cd8fc e4fcff')
def runes(im, ph):
    """La lumière descend le bras : un éclat blanc avance le long de la vague et fait un tour par boucle."""
    p = im.load(); n = len(RUNES)
    for i, q in enumerate(RUNES):
        d = (i / n - ph) % 1; d = min(d, 1 - d)
        for z in [q] + SIGNES.get(i, []): p[z] = RUNE[3 if d < .07 else 2 if d < .2 else 1 if z == q else 0]


def goutte(im, x, y, grosse=False):
    grille(im, x, y, '.1.\n153\n132\n.1.' if grosse else '5\n2')


# trajet de l'eau : une seule boucle, coupée en morceaux pour passer derrière ou devant le corps
ARRIERE = [(35, 41, 1.2), (46, 42, 1.6), (54, 38, 1.5), (55, 33, 1.3), (49, 31, 1.2), (44, 32, .9)]
DEVANT = [(1, 55, .3), (5, 51, .9), (12, 49.5, 1.5), (21, 49.5, 1.9), (31, 46.5, 1.7), (40, 43, 1.4), (47, 42, 1.5), (51, 40.3, 1.5)]
HAUT = [(44, 30, .8), (48, 30, 1.3), (54, 27, 1.5), (58, 21, 1.6), (57, 14, 1.7), (52.5, 10.5, 1.5), (49, 13, 1), (51, 15.5, .6)]


def couches(im, quoi, ph=0):
    if quoi == 'eau_loin': ruban(im, ARRIERE, ph)
    if quoi == 'traine':                                      # pan arrière du manteau blanc
        forme(im, [(23, 36), (30, 38), (30, 58), (22, 60), (15, 57), (9, 58), (14, 50), (19, 43)], BLANC,
              [(1, (20, 44), (16, 52), (13, 57), (18, 57), (22, 46)), (3, (24, 42), (21, 56), (24, 58), (26, 44)), (1, (27, 42), (26, 60))])
        galon(im, [(10, 57), (15, 56), (22, 59), (28, 57)])
    if quoi == 'pieds': grille(im, 34, 57, PIED); grille(im, 24, 58, PIED)
    if quoi == 'jupe':
        forme(im, [(25, 38), (36, 38), (40, 46), (43, 57), (37, 59), (32, 57), (26, 60), (21, 58), (22, 47)], NUIT,
              [(1, (26, 41), (24, 58), (28, 58), (28, 42)), (3, (35, 41), (38, 50), (39, 57), (37, 57), (36, 50)), (1, (32, 41), (33, 57)), (1, (33, 46), (35, 57)), (3, (30, 44), (29, 56))])
        galon(im, [(23, 57), (26, 58), (31, 56), (36, 57), (41, 56)])
        forme(im, [(28, 39), (32, 39), (33, 53), (30, 55), (27, 53)], BLANC, [(1, (29, 40), (28, 53)), (3, (31, 41), (31, 52))])   # pan de ceinture
        galon(im, [(28, 52), (30, 53), (32, 52)])
    if quoi == 'manche_loin':
        forme(im, [(34, 26), (38, 26), (42, 31), (46, 33), (48, 37), (48, 44), (45, 50), (40, 46), (37, 39), (34, 33)], BLANC,
              [(3, (37, 28), (42, 33), (46, 36), (46, 40), (41, 36)), (1, (36, 31), (41, 45), (38, 39)), (1, (41, 38), (44, 47))])
        forme(im, [(43, 32), (47, 33), (48, 38), (47, 45), (45, 48), (44, 41)], NUIT, [(1, (45, 35), (45, 46))])   # doublure sombre
        galon(im, [(47, 34), (48, 38), (47, 44), (45, 49)])
    if quoi == 'bras_loin':
        forme(im, [(43, 29), (47, 29), (47, 35), (45, 37), (42, 35)], PEAU[:4], [(1, (44, 30), (43, 35)), (3, (46, 29), (46, 35))])
        grille(im, 39, 17, MAIN_HAUT)
    if quoi == 'eau_haut':
        ruban(im, HAUT, ph)
    if quoi == 'buste': grille(im, 22, 25, BUSTE)
    if quoi == 'cou': grille(im, 25, 20, COU)
    if quoi == 'manche_pres':                                # manche fendue depuis l'épaule : elle tombe derrière le bras nu
        forme(im, [(22, 27), (27, 28), (27, 36), (25, 42), (22, 48), (19, 53), (15, 50), (14, 44), (17, 36)], BLANC,
              [(1, (20, 32), (16, 44), (17, 50), (20, 44), (23, 34)), (1, (26, 33), (21, 49)), (3, (24, 38), (20, 48))])
        galon(im, [(15, 46), (16, 50), (19, 52)])
    if quoi == 'bras_pres':                                  # bras nu, de l'épaule à la main
        membre(im, BRAS); grille(im, 0, 23, MAIN_BAS); im.load()[19, 41] = im.load()[20, 41] = PEAU[0]
        forme(im, [(20, 26), (24, 25), (27, 27), (27, 30), (24, 32), (20, 31), (18, 29)], BLANC, [(3, (21, 27), (25, 27), (24, 29), (21, 29)), (1, (20, 30), (24, 31))])
        galon(im, [(18, 29), (20, 31), (24, 32), (26, 30)])
    if quoi == 'runes': runes(im, ph)
    if quoi == 'eau_pres':
        ruban(im, DEVANT, ph)
    if quoi == 'gouttes':
        for i, (x, y, g) in enumerate(((3, 57, 0), (0, 47, 1), (61, 27, 0), (46, 8, 0), (53, 5, 1), (59, 8, 0), (55, 44, 1), (52, 47, 0), (61, 34, 0))):
            goutte(im, x, y + round(math.sin(2 * math.pi * (ph + i / 4))), g)
    if quoi == 'oreille_loin': grille(im, 37, 11, OREILLE_LOIN)
    if quoi == 'tete':
        grille(im, 21, 5, TETE); grille(im, 17, 10, OREILLE); grille(im, 25, 20, PERLE)
    return im


ORDRE = ('eau_loin', 'traine', 'pieds', 'jupe', 'manche_loin', 'bras_loin', 'eau_haut', 'cou', 'buste', 'manche_pres', 'bras_pres', 'runes', 'eau_pres', 'oreille_loin', 'tete', 'gouttes')
def dessine(quoi=ORDRE, ph=0):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi: im.alpha_composite(couches(Image.new('RGBA', (N, N)), c, ph))
    return im


def attente(n=8):
    """Boucle : la tête respire d'un pixel, l'eau glisse le long du ruban et fait un tour entier."""
    images = []
    for i in range(n):
        im = Image.new('RGBA', (N, N)); bas = 1 if n // 4 <= i < 3 * n // 4 else 0
        for c in ORDRE: im.alpha_composite(dessine((c,), i / n), (0, bas if c in ('tete', 'oreille_loin') else 0))
        images.append(im)
    return images


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(os.path.join(d, 'naia-pieces'), exist_ok=True)
    dessine().save(os.path.join(d, 'naia.png'))
    for c in ORDRE: dessine((c,)).save(os.path.join(d, 'naia-pieces', c + '.png'))
    im = attente(); p = Image.new('RGBA', (len(im) * N, N))
    for i, k in enumerate(im): p.paste(k, (i * N, 0))
    p.save(os.path.join(d, 'naia-attente.png'))
