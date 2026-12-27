"""Les quatre villageois du prologue (aubergiste, scieur, marchand de peaux, lavandière), sprites 64x64 tournés vers la droite.
Portraits provisoires, en attente de l'avis de Théo. Même méthode que Gérard (outils/gerard/gerard.py) : couches, formes et têtes au pixel.
Usage : python3 outils/villageois/villageois.py -> outils/sprites-ia/<nom>.png et plateforme/img/persos/<nom>.png (x3)"""
import os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); SPR = os.path.join(ICI, '..', 'sprites-ia')
sys.path.insert(0, os.path.join(ICI, '..', 'gerard'))
from gerard import forme, membre, R, N
# rampes, du contour au reflet
PEAU = R('6e3028 b0614a dc9672 f4c8a0 ffe2c4')
LIN = R('565066 8c8698 bcb6bc e2dcd4 fcf8ee')
CUIR = R('2c1812 54301e 7e4c2c a8703e d0a066')
SOMBRE = R('1c1620 322a34 4a404a 685c60 887a78')
VIN = R('34121e 5e1e2c 883038 b04a48 d07a68')
MOUSSE = R('1e2a1e 34482c 50683a 748c4c a0b46c')
BLEU = R('1a2038 2c3a5c 465c84 6c88ac a0b8cc')
OCRE = R('40240f 7a4a1c ac7428 d8a044 f4d088')
PRUNE = R('281a34 46305a 684a7c 8c6c9c b89cc0')
ARDOISE = R('24283a 40465c 626a80 8c94a4 bcc2cc')
PLANCHE = R('4a2c18 8a5a30 b88448 dcb070 f4d8a0')
BASE = dict(zip('lmuCp', PEAU)) | dict(zip('gGhHW', LIN)) | dict(zip('nNoO', R('201420 3a2420 5a3a2c 8a5c40'))) | {'r': R('d8765e')[0]}


def grille(im, x0, y0, g, **rampes):
    """Dessin au pixel ; lettres de BASE, ou chiffres 1 à 5 = rampe « t »."""
    pal = BASE | dict(zip('12345', rampes.get('t', LIN))) | dict(zip('67890', rampes.get('s', CUIR))); p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch not in '. ' and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = pal[ch]


# mains au pixel, doigts séparés (jamais une boule) : poing fermé vu de côté, main ouverte qui montre, main au repos pouce en avant
POING = """
.llll.
lpCCCl
lCCCml
lCCCCl
lCuCml
.lmuCl
...ll.
"""
OFFRE = """
.....ll.
.lllpCCl
lpCCCll.
lCCCCCCl
.lmuCll.
..llll..
"""
REPOS = """
lCCul..
lpCCul.
lCCCCul
lCuCulu
lCuCul.
.luul..
"""


BOTTE = """
1111111..
1343221..
1332221..
.13221...
.134221..
.1334331.
.12333441
.11111111
"""


def bottes(im, a, b, r=CUIR):
    grille(im, *b, BOTTE, t=r); grille(im, *a, BOTTE, t=r)


def aubergiste(geste=None):
    """Costaud, chauve, grosse moustache : épaules larges, ventre en avant, tablier noué, chope levée et torchon à la main."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(37, 47, 4), (39, 55, 3.2)], SOMBRE); membre(im, [(28, 47, 4.2), (27, 56, 3.4)], SOMBRE)
    bottes(im, (22, 56), (35, 55))
    if not geste: membre(im, [(40, 32, 3.6), (45, 39, 3.2)], LIN); membre(im, [(46, 39, 2.7), (48, 32, 2.2)], PEAU)          # bras levé, manche roulée
    forme(im, [(24, 28), (39, 28), (43, 32), (44, 39), (45, 44), (42, 50), (25, 50), (23, 43), (21, 34)], VIN, 2,
          [(3, (36, 29), (40, 31), (42, 37), (40, 38), (37, 34)), (1, (22, 34), (26, 33), (27, 49), (24, 48))])
    forme(im, [(30, 28), (38, 28), (37, 34), (34, 36)], LIN, 3)                                              # chemise au col
    forme(im, [(31, 36), (40, 35), (43, 40), (44, 45), (42, 54), (27, 54), (27, 44)], LIN, 3,
          [(4, (36, 37), (40, 37), (42, 42), (41, 45), (37, 44)), (4, (36, 48), (40, 48), (40, 53), (37, 53)), (2, (28, 45), (31, 43), (30, 53), (28, 53)), (2, (34, 47), (33, 53))])
    for a, b in (((31, 36), (27, 29)), ((40, 35), (39, 29))):                                                # bretelles du tablier
        for i in range(8): im.putpixel((round(a[0] + (b[0] - a[0]) * i / 7), round(a[1] + (b[1] - a[1]) * i / 7)), LIN[2])
    for x in range(24, 45): im.putpixel((x, 46), LIN[0 if x < 28 else 1])                                    # cordon noué à la taille
    if not geste:
        grille(im, 48, 20, """
...WWpWW..
..WWWWWWW.
..144W4431
1113345431
1.13345431
1.13344431
1.13344431
1113344431
..12334431
..11111111
""", t=OCRE)
        grille(im, 45, 25, POING)
    else: (cx, cy), (mx, my) = geste; membre(im, [(40, 32, 3.6), (cx, cy, 3.2)], LIN); membre(im, [(cx, cy, 2.7), (mx, my, 2.2)], PEAU); grille(im, mx - 1, my - 3, OFFRE)      # il montre du doigt
    grille(im, 25, 9, """
......llllll.....
....llCCCppCll...
...lCCCCppppCCl..
..lCCCCCpppCCCCl.
..lCCCCCCpCCCCCl.
.11uCCCCCCCCCCCl.
.121muCCCCCCCCCl.
1231muC122CC122l.
1231muCCCCCCCCCl.
1221CmCnnuCCnnCl.
.11uCuCWnuCCWnCl.
..lmuuCCCCuCCCCl.
..lmurrCCuuCCrrl.
...lmr1111u1111l.
...l1123433234321
...12344343443441
....11221uu12211.
.....lmuCCCuul...
......lmuuuul....
.......lllll.....
""", t=R('3a1c16 7c3c24 ac5c30 d08848 ecb470'))
    membre(im, [(25, 33, 4), (21, 39, 3.6)], LIN); membre(im, [(21, 40, 2.8), (22, 45, 2.3)], PEAU)            # bras au repos
    forme(im, [(18, 48), (25, 48), (26, 54), (24, 60), (21, 57), (18, 59), (17, 53)], BLEU, 3,
          [(4, (22, 50), (24, 50), (24, 56)), (2, (19, 50), (20, 57)), (1, (21, 51), (21, 55))])             # torchon
    for x in (18, 19, 20, 22, 23, 24): im.putpixel((x, 54), LIN[3])
    grille(im, 19, 44, POING)
    return im


def scieur(geste=None):
    """Grand et large, bonnet de laine, favoris, tablier de cuir, une planche portée en biais sur l'épaule."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(27, 46, 4), (25, 55, 3.4)], SOMBRE); membre(im, [(37, 46, 4), (39, 54, 3.4)], SOMBRE)
    bottes(im, (21, 56), (35, 55), SOMBRE)
    bras = geste or ((46, 39), (46, 44)); membre(im, [(42, 32, 4), (*bras[0], 3.4), (*bras[1], 2.8)], ARDOISE); grille(im, *((bras[1][0], bras[1][1] - 3, OFFRE) if geste else (44, 45, REPOS)))               # bras au repos
    forme(im, [(23, 27), (39, 27), (45, 31), (43, 40), (42, 48), (23, 48), (22, 40), (19, 32)], ARDOISE, 2,
          [(3, (36, 28), (43, 31), (41, 40), (37, 40)), (1, (22, 30), (22, 47)), (1, (20, 35), (43, 35)), (3, (30, 28), (30, 47)), (1, (40, 28), (40, 46))])
    forme(im, [(27, 34), (39, 34), (43, 41), (44, 55), (24, 55), (24, 41)], CUIR, 2,
          [(3, (35, 36), (39, 36), (41, 42), (41, 52), (37, 52)), (1, (26, 42), (29, 41), (28, 54), (25, 54))])
    for a, b in (((28, 33), (25, 28)), ((38, 33), (40, 28))):
        for i in range(6): im.putpixel((round(a[0] + (b[0] - a[0]) * i / 5), round(a[1] + (b[1] - a[1]) * i / 5)), CUIR[1])
    grille(im, 24, 7, """
......1111111....
....1123334431...
...122333444431..
..1223334444431..
..12233344444331.
..12233334443331.
.1111111111111111
.1234343434343431
.1111111111111111
.67muCCCCCCCCCCl.
.677mC677CC677Cl.
6787muCCCCCCCCCl.
6787mCCnnuCCnnCl.
678CuCCWnuCCWnCl.
6787uuCCCCuCCCCl.
67887rrCCuuCCrrl.
.6787uCCCCCCCCul.
.67887uCCCCCuul..
..6787uuCCCuul...
...667lmuuull....
.....6lllll......
""", t=MOUSSE, s=R('2a2224 54464a 85766f b8aca0'))
    # la planche repose sur l'épaule et monte derrière lui : elle passe loin de la tête et du cou
    forme(im, [(8, 4), (38, 44), (33, 48), (2, 8)], PLANCHE, 3,
          [(4, (9, 6), (36, 43), (35, 44), (8, 8)), (2, (4, 9), (33, 46), (33, 44), (6, 9)), (1, (13, 16), (16, 20)), (1, (22, 26), (24, 29))])
    for a, b in (((8, 4), (2, 8)),):                                                                          # bout scié
        for i in range(7): im.putpixel((round(a[0] + (b[0] - a[0]) * i / 6), round(a[1] + (b[1] - a[1]) * i / 6) + 1), PLANCHE[4])
    membre(im, [(21, 33, 4.2), (20, 42, 3.6), (27, 42, 2.8)], ARDOISE); grille(im, 28, 39, POING)
    for x, y in ((39, 38), (34, 52), (29, 50), (41, 46), (19, 36)): im.putpixel((x, y), PLANCHE[4])           # sciure
    return im


def marchand(geste=None, peau=False):
    """Mince, chapeau à plume, barbiche, long manteau bleu, des peaux sur le bras."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(29, 48, 3), (28, 56, 2.8)], SOMBRE); membre(im, [(36, 48, 3), (38, 55, 2.8)], SOMBRE)
    bottes(im, (24, 56), (34, 55))
    (cx, cy), (mx, my) = geste or ((45, 40), (50, 37))
    if peau: forme(im, [(mx - 3, my), (mx + 9, my - 1), (mx + 8, my + 9), (mx + 5, my + 7), (mx + 3, my + 12), (mx, my + 8), (mx - 4, my + 10)], CUIR, 2, [(3, (mx + 3, my), (mx + 7, my), (mx + 6, my + 6), (mx + 3, my + 6))])
    membre(im, [(39, 34, 3.4), (cx, cy, 3), (mx, my, 2.4)], BLEU); grille(im, mx - 1, my - 5, OFFRE)
    forme(im, [(27, 30), (38, 30), (42, 34), (40, 42), (43, 57), (36, 58), (34, 46), (31, 58), (20, 57), (24, 42), (23, 34)], BLEU, 2,
          [(3, (37, 34), (40, 34), (39, 42), (41, 55), (38, 55), (36, 43)), (1, (25, 43), (28, 43), (25, 56), (22, 56)), (3, (30, 45), (28, 56))])
    forme(im, [(31, 31), (36, 31), (36, 42), (32, 42)], OCRE, 2, [(3, (34, 33), (34, 41))])
    for y in (34, 37, 40): im.putpixel((33, y), OCRE[4])
    for x in range(25, 41): im.putpixel((x, 42), CUIR[1]); im.putpixel((x, 43), CUIR[0 if x < 27 else 2])
    grille(im, 37, 43, """
.1221.
123431
134441
123331
.1111.
""", t=OCRE)
    grille(im, 25, 28, """
..111111111111...
.12343243234321..
1234343434343431.
12323434343432321
.111212121212111.
""", t=ARDOISE)                                                                                             # col de fourrure
    grille(im, 20, 4, """
...55..................
..5445.................
..54445................
...54445.111111........
....54441234441........
.....54412344431.......
......5412334431.......
......1512334431.......
......16666666661......
......17999999971......
..1111122233333211111..
.122333333444444433321.
..11111111111111111111.
.....6muCCCCCCCCCl.....
.....67mC677CC677l.....
.....67uCCCCCCCCCl.....
.....67CCnnuCCnnCl.....
.....6uCCWnuCCWnCl.....
.....6muCCCCuCCCCl.....
......lmuCCCuuCCul.....
......lmu6777777ul.....
.......lmu6uuu6ul......
........lmu777ul.......
.........lm787l........
..........l676.........
""", t=BLEU, s=R('241a1c 4a3430 745448 e8c870'))
    # la plume est claire : elle doit se détacher du feutre
    p = im.load()
    for y in range(4, 12):
        for x in range(20, 28):
            if p[x, y] == BLEU[4]: p[x, y] = LIN[4]
            elif p[x, y] == BLEU[3]: p[x, y] = LIN[2]
    membre(im, [(25, 35, 3.6), (21, 42, 3.2), (28, 45, 2.6)], BLEU)
    forme(im, [(16, 43), (29, 43), (30, 48), (28, 57), (25, 54), (23, 60), (20, 55), (17, 57), (15, 49)], CUIR, 2,
          [(3, (24, 44), (28, 45), (27, 53), (24, 51)), (1, (18, 46), (18, 55)), (4, (26, 46), (26, 50)), (1, (22, 47), (22, 56))])
    forme(im, [(13, 42), (22, 41), (22, 47), (20, 53), (17, 50), (14, 54), (12, 48)], ARDOISE, 3, [(4, (18, 43), (18, 48)), (2, (14, 44), (14, 51))])
    grille(im, 26, 42, POING)
    return im


def panier(im):
    membre(im, [(40, 38, 3), (46, 43, 2.6)], PRUNE)
    forme(im, [(37, 36), (41, 32), (46, 33), (50, 30), (55, 33), (58, 38), (57, 42), (37, 42)], LIN, 3,
          [(4, (42, 34), (46, 35), (44, 39)), (4, (50, 32), (54, 34), (53, 38)), (2, (47, 35), (48, 41)), (2, (39, 38), (42, 41)), (1, (55, 36), (54, 41))])
    forme(im, [(36, 41), (59, 41), (56, 51), (39, 51)], PLANCHE, 2)
    p = im.load()
    for y in range(42, 51):
        for x in range(37, 59):
            if p[x, y] == PLANCHE[2]: p[x, y] = PLANCHE[1 if y % 3 == 0 else 3 if (x // 2 + y // 3) % 2 else 2]
    for x in range(36, 60): p[x, 41] = PLANCHE[3 if x % 3 else 1]; p[x, 42] = PLANCHE[2 if x % 3 else 1]


def essorer(im, k):
    """Le drap tordu entre ses deux poings ; k = 0 à 3, les plis tournent."""
    membre(im, [(40, 37, 3), (47, 41, 2.6), (54, 38, 2.4)], PRUNE)
    p = im.load()
    for x in range(38, 60):
        e = 3.4 - 1.1 * abs(((x + k * 2) % 8) - 4) / 4
        for y in range(34, 46):
            d = y - 40
            if abs(d) <= e: p[x, y] = LIN[1] if abs(d) > e - 1 else LIN[4 if (x + d + k * 2) % 8 < 3 else 2 if (x + d + k * 2) % 8 > 6 else 3]
    for i, x in enumerate((42, 47, 52)):                                                                   # l'eau goutte
        y = 45 + (k * 4 + i * 5) % 16
        for j in (0, 1): p[x, y + j] = BLEU[4 - j]
    forme(im, [(57, 37), (61, 39), (62, 48), (59, 53), (57, 46)], LIN, 3, [(2, (59, 41), (59, 50))]); grille(im, 53, 36 + (k + 1) % 2, POING)


def lavandiere(tord=None):
    """Petite, voûtée, fichu blanc et châle, un panier de linge dans les bras."""
    im = Image.new('RGBA', (N, N))
    bottes(im, (25, 56), (34, 56), SOMBRE)
    forme(im, [(25, 42), (39, 42), (44, 50), (46, 59), (20, 59), (21, 50)], BLEU, 2,
          [(3, (38, 45), (41, 50), (43, 57), (38, 57)), (1, (24, 47), (27, 46), (25, 58), (22, 58)), (1, (31, 47), (30, 58)), (3, (35, 47), (35, 58))])
    forme(im, [(31, 43), (40, 43), (44, 56), (32, 56)], LIN, 3, [(2, (33, 46), (34, 55)), (4, (39, 46), (41, 54))])
    forme(im, [(25, 31), (37, 31), (43, 36), (43, 45), (33, 47), (21, 46), (20, 37)], PRUNE, 2,
          [(3, (36, 33), (41, 37), (41, 42), (37, 43)), (1, (22, 38), (25, 36), (25, 45), (22, 44)), (1, (29, 34), (33, 46))])
    for i, x in enumerate(range(21, 43)):                                                                    # franges du châle
        if i % 2: im.putpixel((x, 47 if x < 36 else 46), PRUNE[1 + i % 3])
    if tord is None: panier(im)
    else: essorer(im, tord)
    grille(im, 24, 14, """
......1111111.....
....1123444431....
...122344555431...
..12233455554431..
..122334455544431.
.1222334444444441.
.12223331111111331
.1222331hHHhHHh11.
.122231hHuCCCCHl..
..12231GmuCCCCCCl.
..12231muhhCCuhhl.
..1223muuCuCCuCCl.
...122muCnnuCCnnl.
...1221muCuuCCuCl.
....121mrrCCCuCrCl
....1221muCCCCuul.
...12331muCuuuuCl.
..123321lmuuCCCl..
..1331.11lmuuul...
...11...12llll....
.........1231.....
..........11......
""", t=LIN)
    if tord is None: membre(im, [(24, 37, 3.6), (27, 44, 3.2), (37, 47, 2.6)], PRUNE); grille(im, 36, 43, POING)
    else: membre(im, [(24, 37, 3.6), (28, 44, 3.2), (36, 41, 2.6)], PRUNE); grille(im, 35, 37 + tord % 2, POING)
    return im


TOUS = {'aubergiste': aubergiste, 'scieur': scieur, 'marchand': marchand, 'lavandiere': lavandiere}
if __name__ == '__main__':
    for n, f in TOUS.items():
        s = f(); s.save(f'{SPR}/{n}.png'); s.resize((192, 192), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/{n}.png')
