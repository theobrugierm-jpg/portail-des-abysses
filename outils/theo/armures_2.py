"""Forme 3 de Théo, deuxième série de tenues au choix (D manteau de capitaine, E carapace de homard bleu, F chasseur de squales). À trancher par Théo.
Usage : python3 outils/theo/armures_2.py dossier -> theo-f3-D.png, theo-f3-E.png, theo-f3-F.png et leurs attentes"""
import os, sys
from PIL import Image, ImageDraw
import theo as T, lignee as L, armures as A
from theo import N, R, C, grille, membre, EAU, LIN, TOILE, CUIR, CORAIL, PEAU
from lignee import OR, change, BOTTES
HOMARD = R('0e1636 1e3474 2e5cb0 5a96dc b4dcf8')
SQUALE = R('1c2634 3c5068 64809a 98b4c4 dce8ec')
NOIR = R('120f1c 262336 403c54 6a6680')
C.update(zip('@#$%&', HOMARD)); C.update(zip('GIOXY', SQUALE)); C.update(zip('+-=~', NOIR))

EPAULETTE = """
...BBBBBB..
.BBEEPPPEB.
BNEEPPPPEEB
BBBBBBBBBBB
BENPNEPNEPB
BNBENBENBNB
.B.B.BB.B..
"""
EP_HOMARD = """
x....x.......
zy...zy......
.zy@@@zy@@...
..@$%@%&&%@@.
.@#$$%%&&&%%@
@#$$$%%%%&%%@
@@@@@@@@@@@@@
@#$$%%&&%%%$@
.@@@@@@@@@@@.
..@#$%%&%%@..
...@@@@@@@...
"""
PINCE = """
....@@@@@....
...@#$%&%@...
..@#$%%&&%@..
..@#$$%%&%@..
.@#$$$%%%%$@.
.@#$$$%%%&%@.
@#$$$$%%%%%$@
@#$$$%@@$%%$@
@#$$%@.@$%%$@
@#$$@..@#%%$@
@##$@.@W#$%$@
.@#$@..@#$$@.
.@#$%@@W$$%@.
..@#zy.@#$z@.
...@yx.@zy@..
....x...xx...
"""
TORSE = """
...llluuuuullll....
.llmuuCCCCCuCCCll..
lmuuCCCCCCuuCCCCCul.
lmuuCCCCCCuuCCCCCCul
lmuuCCCCCuumCCCCCCul
lmmuuuuuummmmuuuuuml
lmmmmuuCuumuCCuummml
.lmmuCCCuumCCCuuuml.
.lmmmuuummmmuuummml.
..lmuCCCumCCCCuuml..
..lmmuuummmuuuumml..
...lmuCCumCCCuuml...
...llmuuumuuuumll...
"""
REQUIN = """
......GG......
.....GIOG.....
....GIOOXG....
..GGOOOXXXGGG.
.GIOOXXXXXYXXG
GIOxnOXXXYYXXG
GIIOOOOXOXXOXG
GIxWxxWxxWxWOG
.GWWxWWxWWxWG.
..W..W..W..G..
"""
PAGNE = """
..GOOXXXXXXXXXOG...
.GIOOXXIXXXXIXXOG..
.GIOXXXIXXXXIXXXOG.
GIOOXXIOXXXXOIXXXG.
GIOOXXIOXXXXOIXXXOG
GIOXXIOOXGGXXOIXXXG
GIOXXIOXG..GXXOIXXG
GWIWIWOWG..GWXWOWXG
.G.G.G.G....G.G.G..
"""
ORDRE = A.ORDRE[:3] + ('jupe',) + A.ORDRE[3:]


def pan(im, pts, r, ourlet):
    """Pan de manteau : pli large, liseré au bord."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q, p = m.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if dans(x, y):
                k = 1 + ((x * 3 + y) // 7) % 3 // 2 + ((x * 3 + y) // 7 % 5 == 0)
                bord = not dans(x - 1, y) or not dans(x + 1, y)
                p[x, y] = r[0] if bord or not dans(x, y + 1) else ourlet if not dans(x, y + 2) else r[min(k, 3)]


def buste(im, m):
    grille(im, 16, 24, T.BUSTE); p = im.load(); g = T.BUSTE.strip('\n').split('\n')
    if m == 'F':
        for y in range(24, 37):
            for x in range(16, 37): p[x, y] = (0, 0, 0, 0)
        grille(im, 16, 24, TORSE)
        for j in range(13):                                       # baudrier de cuir
            for d, c in enumerate((0, 2, 3, 0)):
                x = 19 + j + d
                if p[x, 24 + j][3]: p[x, 24 + j] = OR[2] if j == 6 and d in (1, 2) else CUIR[c]
    else:
        for j, l in enumerate(g[:13]):
            a, b = len(l) - len(l.lstrip('.')), len(l.rstrip('.')) - 1
            for i in range(a, b + 1):
                bord = i in (a, b) or j == 0; x, y = 16 + i, 24 + j
                if m == 'D':                                      # revers ouverts sur la chemise, deux rangs de boutons
                    g1, g2 = 8 + j // 5, 14 - j // 6
                    if g1 < i < g2: continue
                    c = OR[2 if i == g2 else 1] if i in (g1, g2) else TOILE[0 if bord else 1 if i < 5 or i > 17 else 2]
                    if j % 3 == 1 and i in (g1 - 2, g2 + 2): c = OR[3]
                else:                                             # anneaux de carapace, courbes
                    k = (j + abs(i - 11) // 3) % 4
                    c = HOMARD[0 if bord or k == 3 else (4 if 9 < i < 15 else 3) if k == 0 else 3 if k == 1 and i > 6 else 2 if i > 4 else 1]
                    if k == 3 and i in (10, 11, 12) and not bord: c = CORAIL[1]
                p[x, y] = c
    grille(im, 24, 37, L.BOUCLE)


def couche(m, quoi):
    im = Image.new('RGBA', (N, N)); p = im.load()
    if quoi == 'cape':
        if m == 'D': pan(im, [(15, 38), (37, 38), (40, 56), (32, 58), (24, 56), (12, 60), (3, 58), (9, 47)], [TOILE[0], TOILE[0], TOILE[1], TOILE[1]], OR[1])
        if m == 'F': A.cape(im, A.COURTE, SQUALE, (SQUALE[0], SQUALE[3], SQUALE[4]))
    if quoi == 'jambes':
        g = '\n'.join(T.JAMBES.strip('\n').split('\n')[:12]); grille(im, 14, 40, change(g, 'RSMK', '+-=~') if m == 'D' else change(g, 'SMK', 'RSM'))
        grille(im, 14, 52, change(BOTTES, 'qQjJ', '+-=~') if m == 'D' else change(BOTTES, 'qQjJ', '@#$&') if m == 'E' else BOTTES)
        if m == 'D':
            for x in (15, 29): grille(im, x, 52, 'BNEEEPEEB')
        if m == 'E':
            for x in (16, 30): grille(im, x, 49, '...y..\n..yzy.\n.@$%@.\n@$%&%@\n.@$%@.\n..@@..')
            for x, y in ((17, 57), (18, 57), (32, 57), (33, 57)): p[x, y] = HOMARD[0]
    if quoi == 'jupe':
        if m == 'D':
            pan(im, [(16, 39), (24, 39), (22, 49), (19, 56), (5, 57), (12, 47)], TOILE, OR[2]); pan(im, [(30, 39), (36, 39), (40, 47), (43, 55), (36, 57), (33, 48)], TOILE, OR[2])
        if m == 'E': grille(im, 16, 40, change(A.TASSETTE, 'rspkBNEP', '@#$%@y%&')); grille(im, 29, 40, change(A.TASSETTE, 'rspkBNEP', '@#$%@y%&'))
        if m == 'F': grille(im, 16, 40, PAGNE)
    if quoi == 'bras_loin':
        av, ma = {'D': (TOILE, TOILE), 'E': ([HOMARD[i] for i in (0, 2, 3, 4)], HOMARD[:4]), 'F': (CUIR, PEAU)}[m]
        membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], av); membre(im, [(33, 28.5, 3.8), (38, 34, 3.7 if m != 'F' else 3)], ma)
        if m == 'D':
            for y in range(32, 37): p[43, y] = OR[2]; p[42, y] = OR[1]
    if quoi == 'epaule_loin':
        if m == 'D': grille(im, 30, 23, EPAULETTE)
        if m == 'E': grille(im, 29, 23, '...@@@@@...\n.@@%%&&&@@.\n@#$%%&&&%%@\n@@@@@@@@@@@\n@#$%%&%%%$@\n.@@@@@@@@@.')
    if quoi == 'buste': buste(im, m)
    if quoi == 'bras_pres':
        if m == 'E':                                              # bras armé d'une pince-bouclier
            membre(im, [(19, 28.5, 3.9), (13, 36, 3.4)], HOMARD[:4]); grille(im, 6, 34, PINCE)
        else:
            membre(im, [(19, 28.5, 3.9), (13.5, 34.5, 3.5 if m == 'D' else 3.1)], TOILE if m == 'D' else PEAU)
            membre(im, [(13.5, 35.5, 3.2 if m == 'D' else 2.9), (19, 38.5, 2.6)], TOILE if m == 'D' else CUIR)
            for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = OR[2] if m == 'D' else CUIR[0]
            if m == 'D':
                for x, y in ((16, 35), (16, 37), (17, 37), (15, 38)): p[x, y] = OR[1]
            grille(im, 19, 36, T.POING)
    if quoi == 'epaule': grille(im, *{'D': (13, 24, EPAULETTE), 'E': (10, 21, EP_HOMARD), 'F': (9, 21, REQUIN)}[m])
    if quoi in ('lance', 'main_loin', 'foulard', 'tete'): L.couches(im, quoi, 3)
    return im


def dessine(m, tete=0, retard=0):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE: im.alpha_composite(couche(m, c), (0, tete if c in ('tete', 'foulard') else retard if c == 'cape' else 0))
    return im


if __name__ == '__main__':
    d = sys.argv[1]
    for m in 'DEF':
        dessine(m).save(os.path.join(d, 'theo-f3-%s.png' % m)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(m, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f3-%s-attente.png' % m))
