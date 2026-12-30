"""Forme 3 de Théo : trois modèles d'armure au choix (A cuir et cordages, B nacre et corail, C plates de garde-côte). À trancher par Théo.
Usage : python3 outils/theo/armures.py dossier -> theo-f3-A.png, theo-f3-B.png, theo-f3-C.png et leurs attentes"""
import math, os, sys
from PIL import Image, ImageDraw
import theo as T, lignee as L
from theo import N, R, C, grille, membre, EAU, LIN, TOILE, CUIR, CORAIL
from lignee import OR, change, BOTTES
PLATE = R('141a34 2c3c6c 4a68a0 84a8d0 dcecf8')
C.update(zip('rspkU', PLATE))

EP_CUIR = """
...qqqqqq..
.qqjJJJJjq.
qQjjJJEJjjq
qqqqqqqqqqq
qQjjjJJEjjq
.qqqqqqqqq.
..qQjjEjq..
...qqqqq...
"""
EP_NACRE = """
....LLLLLL...
..LLFFDFFFLL.
.LDFFDFFDFFFL
LDFFDFFDFFDFL
LDFDFFDFFDFFL
LADDADDADDADL
LxyyyyzzzzyyL
.LLAALAALAAL.
..LDFDFFDFFDL
..LADDADDADDL
...LAAALAALL.
....LLLLLLL..
"""
EP_PLATE = """
...rrrrrrr..
.rrsppkkkkr.
rsspppkkUUkr
rssppppkkkkr
BNNEEEPPEENB
.BBBBBBBBBB.
.rssppkkkpr.
.BNNEEEEENB.
..BBBBBBBB..
"""
ANCRE = """
..E..
.EPE.
..E..
E.E.E
.EEE.
"""
TASSETTE = """
rrrrrrr
rsppkkr
rsppkkr
BNEEPEB
rsppkkr
.rspkr.
..BBB..
"""


def buste(im, m):
    grille(im, 16, 24, T.BUSTE); p = im.load(); g = T.BUSTE.strip('\n').split('\n')
    for j, l in enumerate(g[:13]):
        a, b = len(l) - len(l.lstrip('.')), len(l.rstrip('.')) - 1
        for i in range(a, b + 1):
            bord = i in (a, b) or j == 0; u = (i - 10) / 9; x, y = 16 + i, 24 + j
            if m == 'A':                                          # brigandine : lames de cuir rivetées, cordage en travers
                k = (3, 2, 1)[j % 3] - (i < 6); c = CUIR[0 if bord else max(1, k)] if j % 3 != 2 or bord else CUIR[0]
                if j % 3 == 1 and i % 4 == 2 and not bord: c = OR[2]
                d = i - (4 + j)
                if not bord and 0 <= d <= 2: c = LIN[0] if d == 2 else LIN[3 if (j + d) % 3 else 1]
            elif m == 'B':                                        # grande coquille : côtes qui partent de la ceinture
                r = math.cos(math.atan2(i - 11, 15 - j) * 11)
                k = 3 if r > .1 else 2 if r > -.6 else 1
                c = LIN[0 if bord else max(1, k - (i < 6))]
                if not bord and j in (11, 12): c = CORAIL[1 if i < 7 or j == 12 else 2]
            else:                                                 # plastron lisse, arête au centre, deux lames au ventre
                k = 3 if -.1 < u < .55 and j < 7 else 2 if u > -.5 else 1
                if j < 5 and .15 < u < .4: k = 4
                if j in (8, 11): k = 0
                elif j > 8: k = 3 if 0 < u < .4 else 2 if u > -.5 else 1
                c = PLATE[0 if bord else k]
                if not bord and j == 7: c = OR[1 if u < -.4 else 3 if 0 < u < .4 else 2]
            p[x, y] = c
    grille(im, 24, 37, L.BOUCLE)


def cape(im, pts, r, ourlet):
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q, p = m.load(), im.load()
    dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if not dans(x, y): continue
            pli = math.sin((x + (y - 25) * .42 - 15) * .95); k = (2 if pli > .45 else 1) if x < 23 else 1 if pli > .3 else 0
            c = r[0] if not dans(x - 1, y) or not dans(x + 1, y) else r[k]
            if y > 42 and (not dans(x, y + 1) or not dans(x, y + 2) or not dans(x - 1, y + 1)): c = ourlet[(2 if pli > 0 else 1) if dans(x, y + 1) else 0]
            p[x, y] = c


LONGUE = [(16, 25), (38, 25), (38, 40), (36, 56), (30, 53), (25, 58), (17, 56), (12, 61), (1, 59), (6, 48), (10, 36)]
COURTE = [(16, 25), (24, 25), (22, 44), (17, 49), (12, 47), (6, 52), (2, 48), (7, 40), (10, 33)]
ORDRE = ('cape', 'lance', 'jambes', 'bras_loin', 'main_loin', 'epaule_loin', 'buste', 'bras_pres', 'epaule', 'foulard', 'tete')
def couche(m, quoi):
    im = Image.new('RGBA', (N, N)); p = im.load()
    manche = {'A': EAU[:4], 'B': TOILE, 'C': PLATE[:4]}[m]; bras = {'A': CUIR, 'B': LIN, 'C': [PLATE[0]] + PLATE[2:5]}[m]
    if quoi == 'cape':
        if m == 'A': cape(im, COURTE, EAU, CUIR)
        else: cape(im, LONGUE, EAU if m == 'B' else TOILE, CORAIL if m == 'B' else OR)
    if quoi == 'jambes':
        g = '\n'.join(T.JAMBES.strip('\n').split('\n')[:12]); grille(im, 14, 40, change(g, 'SMK', 'RSM'))
        grille(im, 14, 52, BOTTES if m == 'A' else change(BOTTES, 'qQjJ', 'LADF' if m == 'B' else 'rspU'))
        if m == 'A':                                              # genouillères de fer, sangles
            for x in (17, 31): grille(im, x, 50, '.000.\n03440\n02330\n.000.')
        else:
            for x in (16, 30):
                k = '.BBBB.\nBEPPEB\nBNEENB\n.BNNB.\n..BB..'; grille(im, x, 50, change(k, 'BNEP', 'xyyz') if m == 'B' else k)
        if m == 'C': grille(im, 17, 41, TASSETTE); grille(im, 29, 41, TASSETTE)
    if quoi == 'bras_loin': membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], bras); membre(im, [(33, 28.5, 3.8), (38, 34, 3.7)], manche)
    if quoi == 'epaule_loin' and m != 'A':
        if m == 'B': grille(im, 30, 23, L.COQUILLE)
        else: grille(im, 29, 22, EP_PLATE)
    if quoi == 'buste':
        buste(im, m)
        if m == 'C': grille(im, 25, 30, ANCRE)
    if quoi == 'bras_pres':
        membre(im, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)], manche); membre(im, [(13.5, 35.5, 3.2), (19, 38.5, 2.6)], bras)
        for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = {'A': CUIR[0], 'B': CORAIL[1], 'C': OR[2]}[m]
        grille(im, 19, 36, T.POING)
    if quoi == 'epaule': grille(im, *{'A': (13, 24, EP_CUIR), 'B': (11, 22, EP_NACRE), 'C': (12, 22, EP_PLATE)}[m])
    if quoi in ('lance', 'main_loin', 'foulard', 'tete'): L.couches(im, quoi, 3)
    return im


def dessine(m, tete=0, retard=0):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE: im.alpha_composite(couche(m, c), (0, tete if c in ('tete', 'foulard') else retard if c == 'cape' else 0))
    return im


if __name__ == '__main__':
    d = sys.argv[1]
    for m in 'ABC':
        dessine(m).save(os.path.join(d, 'theo-f3-%s.png' % m)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(m, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f3-%s-attente.png' % m))
