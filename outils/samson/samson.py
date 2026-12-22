"""Samson, frère de Tobie, commandant d'Ardance : sprite de combat 80x80 (même taille de pixel que Tobie, toile plus grande
car il est plus grand et tient une longue épée). Armure bleu nuit gravée de runes, or, cape cramoisie, lame fendue en main.
Usage : python3 outils/samson/samson.py [dossier de sortie]  -> outils/sprites-ia/samson-f1.png"""
import os, sys, math
from PIL import Image, ImageDraw
N = 80
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = {k: [hx(c) for c in v.split()] for k, v in dict(          # contour, ombre, moyen, clair, reflet
    nuit='15131f 272b40 3f4864 65728f b4c4d6',
    or_='3a1c00 945008 d89018 fcc83c fff2b0',
    rouge='2c0812 5c0f1e 8e1a28 bc2c34 e8604c',
    cuir='14080c 34181a 5a2822 84402c b46a40',
    noir='100c14 1e1a26 2e2836 463e50 6a6076',
    cheveux='2a0c0a 5c1c10 96341a c4501e ee8a3c').items()}
PEAU = dict(s=hx('f8d2ae'), t=hx('e2a27c'), u=hx('c0684e'), w=hx('fff8ec'), a=hx('e88a10'), k=hx('24100e'), l=hx('fde4c8'))
LUM = (.45, -.89)

class Toile:
    def __init__(self): self.c = {}; self.m = {}
    def pose(self, f, separe=True):
        if separe:
            for x, y in f:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in self.c and q not in f: self.c[q] = R[self.m[q]][0]
        for q, (c, m) in f.items(): self.c[q] = c; self.m[q] = m
    def plaque(self, pts, mat, relief=3, lum=0, separe=True, ton=None):
        """Plaque bombée : claire vers la lumière, sombre à l'opposé."""
        im = Image.new('1', (N * 4, N * 4)); ImageDraw.Draw(im).polygon([(x * 4 + 2, y * 4 + 2) for x, y in pts], fill=1)
        z = im.load(); g = {(x, y) for y in range(N) for x in range(N) if sum(z[x * 4 + i, y * 4 + j] > 0 for i in range(4) for j in range(4)) >= 8}
        f = {}
        for x, y in g:
            e = 0
            for dx in range(-relief, relief + 1):
                for dy in range(-relief, relief + 1):
                    if (dx or dy) and (x + dx, y + dy) not in g: e += (dx * LUM[0] + dy * LUM[1]) / (dx * dx + dy * dy)
            k = 4 if e > 2.6 else 3 if e > .9 else 2 if e > -1.2 else 1
            f[x, y] = (R[mat][ton(x, y, k) if ton else max(1, min(4, k + lum))], mat)
        self.pose(f, separe); return g
    def membre(self, pts, mat, lum=0, separe=True):
        """Forme arrondie passant par des points (x, y, demi-largeur)."""
        cv = [[a[i] + (b[i] - a[i]) * k / 12 for i in range(3)] for a, b in zip(pts, pts[1:]) for k in range(12)] + [list(pts[-1])]; f = {}
        for y in range(N):
            for x in range(N):
                b = min(((math.hypot(x - a, y - q) - w, x - a, y - q, w) for a, q, w in cv), key=lambda e: e[0])
                if b[0] > 0: continue
                e = (LUM[0] * b[1] + LUM[1] * b[2]) / max(b[3], .8)
                if b[3] > 1: e = max(e, b[1] / b[3] * .75) if b[1] > 0 else min(e, b[1] / b[3] * .75)
                f[x, y] = (R[mat][max(1, min(4, (4 if e > .72 else 3 if e > .2 else 2 if e > -.45 else 1) + lum))], mat)
        self.pose(f, separe); return set(f)
    def pts(self, l, c, m=None):
        c = R[c[0]][c[1]] if isinstance(c, tuple) and isinstance(c[0], str) else c
        for q in l: self.c[q] = c; self.m[q] = m or self.m.get(q, 'or_')
    def trait(self, pts, mat, k=3, k2=None):
        """Filet d'un pixel (dorure), ton k, k2 un pixel sur deux."""
        l = []
        for (a, b), (c, d) in zip(pts, pts[1:]):
            n = max(abs(c - a), abs(d - b), 1); l += [(round(a + (c - a) * i / n), round(b + (d - b) * i / n)) for i in range(n + 1)]
        for i, q in enumerate(dict.fromkeys(l)): self.c[q] = R[mat][k2 if k2 and i % 3 == 2 else k]; self.m[q] = mat
    def grille(self, x0, y0, lignes, pal, mat):
        f = {(x0 + i, y0 + j): (pal[ch], mat) for j, l in enumerate(lignes) for i, ch in enumerate(l) if ch in pal}
        self.pose(f)

TETE = '''
.........JJ.....
....JJ.JJJKJJ...
..HJJKJJKJJKJJ..
.HHJJJKJJJJJJKJ.
hHHJHHJJKJHHJJHJ
.hHHHhHHJJHhHH.H
hHhHhhHHHhshh...
.hhhhhhlssssss..
..hhtsskkksss...
..hhutssskwst...
...hutssskass...
...bbttssssss...
....bbtsssst....
.....bbbttb.....'''.strip('\n').split('\n')

RUNE = dict(eteinte=[hx('7a2c10'), hx('d8641c'), hx('ff9a34')])

def cape(T):
    def ton(x, y, k):
        o = math.sin((x + (y - 26) * .42) * .95) + .3 * math.sin(y * .22)
        return 1 if o < -.45 else 3 if o > .85 and y < 70 else 2
    g = T.plaque([(20, 25), (42, 25), (44, 50), (40, 70), (30, 73), (22, 74), (12, 76), (6, 74), (9, 66), (13, 55), (16, 42)], 'rouge', ton=ton)
    bas = {q for q in g if (q[0], q[1] + 1) not in g or (q[0] - 1, q[1]) not in g}
    for q in bas: T.c[q] = R['or_'][3 if q[1] > 60 or q[0] % 2 else 2]; T.m[q] = 'or_'
    for q in {(x, y - 1) for x, y in bas if (x, y + 1) not in g and y > 66} & g: T.c[q] = R['or_'][2]; T.m[q] = 'or_'

def jambe(T, h, g, c, pied, arriere):
    l = -1 if arriere else 0
    T.membre([(*h, 3.7), (*g, 2.9)], 'nuit', l)                                    # cuissard
    T.membre([(g[0], g[1] + 2, 2.7), ((g[0] + c[0]) / 2 - .4, (g[1] + c[1]) / 2, 2.9), (*c, 2.1)], 'nuit', l)        # grève
    T.plaque(pied, 'nuit', 2, l)
    x, y = g
    T.plaque([(x - 3, y - 1), (x, y - 3.4), (x + 3.4, y - 1), (x + 2.6, y + 1.8), (x, y + 3.4), (x - 2.6, y + 1.8)], 'or_', 2, l)   # genouillère d'or
    T.pts([(round(x) + 1, round(y))], hx('d8641c'), 'or_'); T.pts([(round(x), round(y))], hx('8a1c14'), 'or_')

def epauliere(T, x, y, l=0):
    """Épaulière bombée bordée d'or, posée sur une lame plus étroite."""
    for w, h, yy in ((4.2, 3, y + 4), (5.4, 5, y)):
        g = T.plaque([(x - w, yy + 2.4), (x - w + .6, yy - h * .4), (x - w * .45, yy - h), (x + w * .45, yy - h), (x + w - .6, yy - h * .4), (x + w, yy + 2.4), (x, yy + 3.6)], 'nuit', 3, l)
        for q in g:
            if (q[0], q[1] + 1) not in g: T.c[q] = R['or_'][(4 if q[0] == round(x) + 1 else 3) if not l else 2]; T.m[q] = 'or_'

def epee(T, x0, y0, n):
    """Lame fendue réduite, tenue poing en (x0, y0), pointe vers le haut à droite. n = longueur de lame (diagonale)."""
    f = {}
    def p(i, d, c, m):                                         # i le long, d en travers (demi-pas)
        a = i + d; f[x0 + (a + 1) // 2 if a % 2 else x0 + a // 2, y0 - (i - d) // 2] = (c, m)
    for i in range(6, 2 * n):
        r = 2 * n - i; w = 2 if r > 12 else 1 if r > 4 else 0
        for d in range(-w, w + 1):
            fente = 12 <= i <= n + 4
            if (i + d) % 2: continue
            c, m = (('b4c4d6', 'nuit') if d == -w else ('fcc83c', 'or_') if fente and abs(d) == 1 else ('4a1c08' if i % 12 else 'fff2b0', 'or_') if d == 0 and fente
                    else ('d8641c', 'nuit') if d == 0 and i % 8 < 4 and r > 10 else ('65728f', 'nuit') if d < 0 else ('3f4864', 'nuit'))
            x, y = x0 + (i + d) // 2, y0 - (i - d) // 2
            f[x, y] = (hx(c), m)
    T.pose(f)
    for i in range(-10, 6, 2): T.pts([(x0 + i // 2, y0 - i // 2)], ('cuir', 3 if i % 4 else 2), 'cuir')
    T.pts([(x0 - 5, y0 + 5), (x0 - 6, y0 + 6)], ('or_', 3), 'or_'); T.pts([(x0 - 6, y0 + 5), (x0 - 5, y0 + 6)], ('or_', 2), 'or_')
    gx = x0 + 3; gy = y0 - 3
    aile = [(0, 0), (-1, -1), (-2, -2), (-2, -3), (-2, -4), (-1, -5), (0, -6)]
    T.pts([(gx + a, gy + b) for a, b in aile], ('or_', 3), 'or_'); T.pts([(gx - b, gy - a) for a, b in aile], ('or_', 2), 'or_')
    T.pts([(gx - 1, gy - 2), (gx - 1, gy - 3)], ('or_', 4), 'or_'); T.pts([(gx, gy)], hx('ec5040'), 'or_')

def samson():
    T = Toile(); ru = RUNE['eteinte']
    cape(T)
    T.membre([(23.5, 33, 3), (20.5, 41, 2.7)], 'nuit', -1)                          # bras arrière
    T.membre([(20.5, 42, 2.8), (22, 49, 2.1)], 'nuit', -1); T.trait([(18, 43), (22, 42)], 'or_', 2)
    T.membre([(22.3, 51.5, 2.2), (23, 53, 1.8)], 'nuit', 0)
    jambe(T, (30.5, 50), (28.5, 60), (27, 71), [(24.6, 71), (29.6, 71), (33, 75), (33, 77.4), (24, 77.4)], True)
    jambe(T, (38, 50), (41, 60), (43, 71), [(40.4, 71), (45.4, 71), (50, 75), (50, 77.4), (40, 77.4)], False)
    # jupe d'armes et tassettes
    T.plaque([(29, 42), (40, 42), (41, 52), (37, 59), (33, 59), (29, 53)], 'rouge', ton=lambda x, y, k: 1 if x in (31, 32, 37) else 3 if x in (34, 35, 39) else 2)
    T.trait([(33, 58), (37, 58)], 'or_', 3)
    for p, l in (([(26.5, 43), (32, 43), (31.5, 51), (28.5, 53.4), (24.6, 50)], -1), ([(37, 43), (41.5, 43), (45, 50), (42, 53.4), (38, 51)], 0)):
        g = T.plaque(p, 'nuit', 3, l)
        for q in g:
            if (q[0], q[1] + 1) not in g: T.c[q] = R['or_'][3 if l == 0 else 2]; T.m[q] = 'or_'
    # torse : taille serrée, plastron bombé
    T.plaque([(28, 34), (41, 34), (40, 43), (29, 43)], 'nuit', 2, -1); T.trait([(29, 39), (39, 39)], 'nuit', 0)
    T.plaque([(26, 25), (42, 25), (43.4, 30), (41, 35.6), (35, 37.6), (28, 35.6), (25.4, 30)], 'nuit', 4)
    T.trait([(28, 35), (35, 37), (40, 35)], 'or_', 3, 4)
    T.trait([(28, 42), (40, 42)], 'or_', 3); T.trait([(28, 43), (40, 43)], 'or_', 2)
    T.pts([(35, 42), (36, 42)], hx('ec5040'), 'or_'); T.pts([(35, 43), (36, 43)], hx('b01c2c'), 'or_')
    T.trait([(29, 27), (31, 30), (35, 33), (39, 30), (41, 27)], 'or_', 2, 3)         # filigrane du plastron
    T.pts([(35, 28), (35, 29), (35, 30), (35, 31), (34, 29), (36, 30), (36, 28)], ru[1]); T.pts([(35, 30)], ru[2])
    for x in (29, 40): T.pts([(x, 32), (x, 34), (x + (1 if x < 35 else -1), 33)], ru[1])
    # col : gorgerin cramoisi bordé d'or
    T.plaque([(28, 21), (41, 21), (42, 25), (35, 27.4), (27, 25)], 'rouge', 2)
    T.trait([(28, 25), (35, 27), (41, 25)], 'or_', 3)
    pal = dict(PEAU, o=R['cheveux'][0], h=R['cheveux'][1], H=R['cheveux'][2], J=R['cheveux'][3], K=R['cheveux'][4], b=hx('a65a3c'))
    T.grille(26, 8, TETE, pal, 'cheveux')
    epauliere(T, 23.6, 29, -1)
    # bras avant et épée
    T.membre([(44.5, 33, 3.2), (47, 40, 2.8)], 'nuit')
    epee(T, 51, 46, 29)
    T.membre([(47.4, 40.6, 2.8), (50, 44, 2.3)], 'nuit'); T.trait([(45, 42), (49, 38)], 'or_', 3)
    T.pts([(48, 42), (49, 43), (48, 44)], ru[1])
    T.membre([(51.3, 46, 2.3), (52.3, 46.4, 2)], 'nuit', 0)
    epauliere(T, 44, 28.6)
    T.pts([(43, 26), (44, 27), (45, 26), (45, 28), (43, 28)], ru[1])
    T.trait([(41, 72), (45, 72)], 'or_', 3); T.trait([(25, 72), (29, 72)], 'or_', 2)
    for x, y in ((28, 45), (29, 46), (28, 47), (29, 48), (28, 49)): T.pts([(x, y)], ru[0])
    # runes des grèves et des tassettes
    for x, y in ((42, 66), (42, 67), (43, 68), (42, 69), (43, 70)): T.pts([(x, y)], ru[1])
    for x, y in ((28, 66), (28, 67), (27, 68), (28, 69)): T.pts([(x, y)], ru[0])
    for x, y in ((41, 45), (42, 46), (41, 47), (42, 48), (41, 49)): T.pts([(x, y)], ru[1])
    return T

def rendu(T):
    im = Image.new('RGBA', (N, N)); p = im.load()
    for (x, y), m in T.m.items():                               # contour coloré, plus clair en haut et côté regard
        for dx, dy in ((0, -1), (1, 0), (-1, 0), (0, 1)):
            q = (x + dx, y + dy)
            if q not in T.c and 0 <= q[0] < N and 0 <= q[1] < N: p[q] = R[m][0] if dy == 1 or dx == -1 else tuple((3 * u + 2 * v) // 5 for u, v in zip(R[m][0], R[m][1]))
    for (x, y), c in T.c.items():
        if 0 <= x < N and 0 <= y < N: p[x, y] = c
        else: print('hors cadre', x, y)
    return im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(out, exist_ok=True); rendu(samson()).save(os.path.join(out, 'samson-f1.png'))
