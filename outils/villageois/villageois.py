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


MAIN = """
.lll.
lCCul
lCuCl
lCCul
.lll.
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


def aubergiste():
    """Rond, chauve, grosse moustache, tablier blanc, chope levée."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(27, 50, 4), (26, 56, 3.4)], SOMBRE); membre(im, [(38, 50, 4), (39, 55, 3.4)], SOMBRE)
    bottes(im, (22, 56), (35, 55))
    membre(im, [(42, 35, 4), (49, 41, 3.4)], LIN); membre(im, [(49, 41, 2.6), (52, 36, 2.2)], PEAU)          # bras levé
    forme(im, [(25, 31), (39, 31), (45, 36), (47, 44), (45, 52), (40, 55), (24, 55), (19, 51), (18, 43), (20, 35)], VIN, 2,
          [(3, (36, 32), (42, 35), (44, 43), (42, 50), (39, 46)), (1, (20, 40), (24, 38), (24, 53), (20, 49))])
    forme(im, [(29, 31), (38, 31), (36, 37), (32, 37)], LIN, 3)                                              # chemise au col
    forme(im, [(27, 38), (41, 38), (45, 44), (46, 58), (25, 58), (23, 45)], LIN, 3,
          [(4, (36, 40), (41, 40), (43, 46), (43, 55), (38, 55)), (2, (25, 46), (29, 44), (28, 57), (26, 57)), (2, (34, 47), (33, 56))])
    for x in range(22, 47): im.putpixel((x, 45), LIN[1 if x % 5 else 2])                                     # cordon du tablier
    grille(im, 47, 24, """
..WWpWW....
.WWWWWWW...
.144W4431..
.13345431.1
.133454311.
.13344431.1
.13344431.1
.133444311.
.12334431..
.11111111..
""", t=OCRE)
    grille(im, 49, 30, MAIN)
    grille(im, 25, 12, """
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
    membre(im, [(23, 36, 4.2), (18, 43, 3.6)], LIN); membre(im, [(18, 43, 2.8), (24, 48, 2.3)], PEAU); grille(im, 23, 46, MAIN)
    forme(im, [(20, 32), (27, 31), (28, 34), (27, 42), (22, 42), (20, 36)], BLEU, 3, [(4, (22, 34), (26, 34)), (2, (21, 37), (27, 37)), (4, (22, 40), (26, 40))])   # torchon
    return im


def scieur():
    """Grand et large, bonnet de laine, favoris, tablier de cuir, une planche sur l'épaule."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(27, 46, 4), (25, 55, 3.4)], SOMBRE); membre(im, [(37, 46, 4), (39, 54, 3.4)], SOMBRE)
    bottes(im, (21, 56), (35, 55), SOMBRE)
    forme(im, [(23, 27), (39, 27), (46, 31), (43, 40), (42, 48), (23, 48), (22, 40), (18, 32)], ARDOISE, 2,
          [(3, (36, 28), (43, 31), (41, 40), (37, 40)), (1, (22, 30), (22, 47)), (1, (20, 35), (43, 35)), (3, (30, 28), (30, 47)), (1, (40, 28), (40, 46))])
    forme(im, [(27, 34), (39, 34), (43, 41), (44, 55), (24, 55), (24, 41)], CUIR, 2,
          [(3, (35, 36), (39, 36), (41, 42), (41, 52), (37, 52)), (1, (26, 42), (29, 41), (28, 54), (25, 54))])
    for a, b in (((28, 33), (25, 28)), ((38, 33), (40, 28))):
        for i in range(6): im.putpixel((round(a[0] + (b[0] - a[0]) * i / 5), round(a[1] + (b[1] - a[1]) * i / 5)), CUIR[1])
    grille(im, 31, 43, """
11111111
13344431
11111111
12333321
12233321
.111111.
""", t=CUIR)
    forme(im, [(1, 20), (60, 26), (61, 33), (1, 27)], PLANCHE, 3, [(4, (3, 21), (58, 27)), (2, (4, 25), (30, 28)), (2, (36, 27), (57, 30)), (1, (44, 29), (47, 29))])
    for q, (x, y) in enumerate(((58, 28), (59, 30), (58, 31))): im.putpixel((x, y), PLANCHE[1 + q % 2])
    membre(im, [(43, 32, 4), (49, 38, 3.4), (50, 33, 2.6)], ARDOISE)
    grille(im, 47, 28, MAIN)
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
.67887uCCnnnuul..
..6787uuCCCuul...
...667lmuuull....
.....6lllll......
""", t=MOUSSE, s=R('2a2224 54464a 85766f b8aca0'))
    membre(im, [(21, 32, 4.4), (15, 40, 3.8), (21, 46, 3)], ARDOISE); grille(im, 21, 43, MAIN)
    for x, y in ((30, 38), (34, 51), (27, 47), (38, 45), (24, 33), (17, 37)): im.putpixel((x, y), PLANCHE[4])      # sciure
    return im


def marchand():
    """Mince, chapeau à plume, barbiche, long manteau bleu, des peaux sur le bras."""
    im = Image.new('RGBA', (N, N))
    membre(im, [(29, 48, 3), (28, 56, 2.8)], SOMBRE); membre(im, [(36, 48, 3), (38, 55, 2.8)], SOMBRE)
    bottes(im, (24, 56), (34, 55))
    membre(im, [(39, 34, 3.4), (45, 40, 3), (50, 37, 2.4)], BLEU); grille(im, 50, 33, MAIN)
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
    grille(im, 27, 43, MAIN)
    return im


def lavandiere():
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
    membre(im, [(40, 38, 3), (46, 43, 2.6)], PRUNE)
    forme(im, [(37, 36), (41, 32), (46, 33), (50, 30), (55, 33), (58, 38), (57, 42), (37, 42)], LIN, 3,
          [(4, (42, 34), (46, 35), (44, 39)), (4, (50, 32), (54, 34), (53, 38)), (2, (47, 35), (48, 41)), (2, (39, 38), (42, 41)), (1, (55, 36), (54, 41))])
    forme(im, [(36, 41), (59, 41), (56, 51), (39, 51)], PLANCHE, 2)
    p = im.load()
    for y in range(42, 51):
        for x in range(37, 59):
            if p[x, y] == PLANCHE[2]: p[x, y] = PLANCHE[1 if y % 3 == 0 else 3 if (x // 2 + y // 3) % 2 else 2]
    for x in range(36, 60): p[x, 41] = PLANCHE[3 if x % 3 else 1]; p[x, 42] = PLANCHE[2 if x % 3 else 1]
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
    membre(im, [(24, 37, 3.6), (27, 44, 3.2), (37, 47, 2.6)], PRUNE); grille(im, 37, 44, MAIN)
    return im


TOUS = {'aubergiste': aubergiste, 'scieur': scieur, 'marchand': marchand, 'lavandiere': lavandiere}
if __name__ == '__main__':
    for n, f in TOUS.items():
        s = f(); s.save(f'{SPR}/{n}.png'); s.resize((192, 192), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/{n}.png')
