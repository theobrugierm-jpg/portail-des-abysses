"""Lignée de Théo, le pêcheur de Salvène : formes 2, 3 et 4, à partir de la forme 1 (theo.py). Pas encore validée par Théo.
Forme 2 : gilet de cuir, coquille d'épaule, bottes. Forme 3 : cheveux rasés à ras, cuirasse d'écailles, cape, lance qui s'éveille.
Forme 4 : cheveux rasés à ras, or et nacre, cape d'eau, lance éveillée, halo.
Usage : python3 outils/theo/lignee.py [dossier, par défaut outils/sprites-ia] -> theo-f1..f4.png et theo-f1..f4-attente.png"""
import math, os, sys
from PIL import Image, ImageDraw
import theo as T
from theo import N, R, C, grille, membre, ACIER, EAU, LIN, PEAU, TOILE, CUIR
OR = R('5c2c10 a8641c e8a830 fce48c')
C.update(zip('BNEP', OR)); C.update(zip('6789', R('4e2a1c 7c5038 98694a b88860')))

RASE = """
.................
.................
.......66666.....
.....667788866...
....67778899986..
...67777889999l..
...677777888999l.
..67777778888uCl.
..67777778uuCCCCl
..6777788uCCCCCCl
...678lCunnnCCnnl.
...67lumCtWCCtWl.
....6lmuCTtCuTtl.
....lEuuuCCCuCCl.
.....lmuCCCCCul..
......lmuuCuuul..
......lmmuuuul...
......lmmmlll....
"""
COQUILLE = """
...LLLLLL..
.LLFDFFDFL.
LDFFDFFDFFL
LDFFDFFDFFL
LADDADDADDL
LAADADDADAL
.LLAALAALL.
...LLLLL...
"""
BOTTES = """
.QjjjjjjQq.....QjjjjjjQq.
.qQjjjjJq......qQjjjjJq..
..qQjjJq........qQjjJq...
..qQjjJq........qQjjJq...
..qQjjJq........qQjjJq...
...qQjJq.........qQjJq...
...qQjJq.........qQjJq...
...qQjjQq........qQjjQq..
...qQjjjjqq......qQjjjjqq
...qQQjjjJJq.....qQQjjjJJ
....qqqqqqqq......qqqqqqq
"""
BOUCLE = """
.BBBB.
BEPPEB
BEVVEB
BNEENB
.BBBB.
"""
change = lambda g, a, b: g.translate(str.maketrans(a, b))
FER = lambda g: change(g, 'qQjJ', '0134')


def buste(im, f):
    """Forme 2 : gilet de cuir ouvert sur la chemise. Formes 3 et 4 : cuirasse d'écailles bordée d'or."""
    grille(im, 16, 24, T.BUSTE); p = im.load(); g = T.BUSTE.strip('\n').split('\n')
    for j, l in enumerate(g[:13]):
        a, b = len(l) - len(l.lstrip('.')), len(l.rstrip('.')) - 1
        for i in range(a, b + 1):
            x, y = 16 + i, 24 + j; bord = i in (a, b) or j == 0
            if f == 2:
                ouvert = 8 + j // 6, 14 - j // 5
                if i <= ouvert[0] or i >= ouvert[1]:
                    k = 0 if bord else 3 if i in ouvert else 1 if i < 5 else 2
                    p[x, y] = CUIR[k]
            else:
                r = j // 3; u = (i + 2 * (r % 2)) % 4; v = j % 3
                k = (3, 4, 4, 2)[u] if v == 0 else (2, 3, 4, 1)[u] if v == 1 else (1, 2, 2, 1)[u]
                if i < 6: k -= 1
                if f == 4 and k >= 3: k += 1
                p[x, y] = ACIER[0 if bord else max(1, min(5, k))]
                if not bord and (j == 12 or f == 4 and j == 9 - abs(i - 11) // 2): p[x, y] = OR[1 if i < 6 else 3 if 9 < i < 14 else 2]
    if f >= 2: grille(im, 24, 37, BOUCLE)


def cape(im, f):
    """Cape de toile bordée d'or (3) ; à la forme 4 le bas devient une vague bordée d'écume."""
    m = Image.new('L', (N, N))
    pts = [(16, 25), (38, 25), (38, 40), (36, 56), (30, 53), (25, 58), (17, 56), (12, 61), (1, 59), (6, 48), (10, 36)]
    if f == 4: pts = [(16, 25), (39, 25), (39, 40), (38, 57), (33, 54), (28, 60), (20, 56), (15, 62), (9, 58), (3, 60), (5, 52), (3, 46), (8, 43), (9, 34)]
    ImageDraw.Draw(m).polygon(pts, fill=255); q, p = m.load(), im.load()
    dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if not dans(x, y): continue
            pli = math.sin((x + (y - 25) * .42 - 15) * .95)
            k = 2 if pli > .45 else 1
            if x > 22: k = 1 if pli > .3 else 0
            bas = not dans(x, y + 1) or not dans(x, y + 2) or not dans(x - 1, y + 1)
            c = TOILE[k]
            if f == 4 and y > 40 + 3 * math.sin(x * .7): c = EAU[k + 1 + (y > 50 + 2 * math.sin(x * .9))]
            if not dans(x - 1, y) or not dans(x + 1, y): c = TOILE[0] if f == 3 else EAU[0 if y < 44 else 1]
            if bas and y > 42: c = (OR[2 if pli > 0 else 1] if dans(x, y + 1) else OR[0]) if f == 3 else (C['W'] if pli > -.2 else EAU[4])
            p[x, y] = c


def filet_hanche(im):
    """Le filet, désormais roulé à la ceinture, avec deux flotteurs."""
    val = {(x, y) for x in range(N) for y in range(N) if ((x - 14) / 5) ** 2 + ((y - 45) / 7) ** 2 <= 1}; p = im.load()
    for x, y in val:
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        p[x, y] = C['d' if bord else 'g' if (x + y) % 5 == 0 or (x - y) % 5 == 0 else 'c']
    grille(im, 8, 47, T.FLOTTEUR); grille(im, 13, 50, T.FLOTTEUR)


def lance(im, f):
    """La lance s'éveille : quelques runes (3), puis toute la hampe et la lame (4)."""
    T.lance(im); p = im.load(); clair, vif = T.hx('b0f8fc'), T.hx('38c8e8')
    for t in range(5, 41):
        if 14 <= t <= 30 or (f == 3 and t % 4 > 1): continue
        x, y = T.sur(t); x, y = round(x), round(y)
        if p[x, y][3]: p[x, y] = clair if t % 3 else vif
    for t in range(47, 58, 1 if f == 4 else 3):
        x, y = T.sur(t); d = (0, 1, 0, -1)[t % 4]; p[round(x) + d, round(y)] = T.hx('fcfcfc') if t % 2 else clair


def eau_lance(im):
    """Ruban d'eau enroulé autour de la lance (seule la partie devant est dessinée) et gouttes."""
    p = im.load()
    for i in range(0, 600):
        t = i / 10
        if 27 < t < 38: continue                                  # la main reste dégagée
        a = t * .42; x, y = T.sur(t)
        if math.cos(a) > -.1:
            x, y = round(x + 5.2 * math.sin(a)), round(y)
            if 0 <= x < N and 0 <= y < N:
                p[x, y] = EAU[4]
                if y + 1 < N: p[x, y + 1] = EAU[3]
    for x, y in ((41, 8), (60, 20), (59, 44), (38, 15), (61, 52), (4, 30), (7, 22), (2, 38)):
        p[x, y] = C['W']; p[x, y + 1] = EAU[3]


def couches(im, quoi, f):
    if f == 2 and quoi in ('filet', 'lance', 'foulard', 'tete'): return T.couches(im, quoi)
    if quoi == 'cape' and f > 2: cape(im, f)
    if quoi == 'lance': lance(im, f)
    if quoi == 'jambes':
        g = '\n'.join(T.JAMBES.strip('\n').split('\n')[:12]); grille(im, 14, 40, change(g, 'SMK', 'RSM') if f > 2 else g)
        grille(im, 14, 52, BOTTES if f == 2 else FER(BOTTES))
        if f > 2:
            for x in (16, 30): grille(im, x, 50, '.BBBB.\nBEPPEB\nBNEENB\n.BNNB.\n..BB..')          # genouillères
            if f == 4:
                p = im.load()
                for x, y in ((18, 57), (18, 58), (33, 57), (33, 58)): p[x, y] = OR[2]
    if quoi == 'filet' and f == 3: filet_hanche(im)
    if quoi == 'bras_loin':
        membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], CUIR if f == 2 else ACIER[:2] + ACIER[3:5])
        membre(im, [(33, 28.5, 3.8), (38, 34, 3.7)], LIN if f == 2 else EAU[:4])
    if quoi == 'main_loin': grille(im, 44, 30, T.POING_LANCE)
    if quoi == 'epaule_loin' and f > 2:
        grille(im, 30, 23, change(COQUILLE, 'LADF', 'BNEP' if f == 4 else '0134'))
    if quoi == 'buste': buste(im, f)
    if quoi == 'pan': grille(im, 10, 37, T.PAN)
    if quoi == 'bras_pres':
        if f == 2:
            T.couches(im, quoi); membre(im, [(17.5, 36, 3), (21.5, 34, 2.7)], CUIR); grille(im, 24, 29, T.POING)
        else:                                                     # poing sur la hanche
            membre(im, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)], EAU[:4]); membre(im, [(13.5, 35.5, 3.2), (19, 38.5, 2.6)], ACIER[:2] + ACIER[3:5])
            p = im.load()
            for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = OR[2]
            grille(im, 19, 36, T.POING)
    if quoi == 'epaule':
        grille(im, 13, 24, COQUILLE if f == 2 else change(COQUILLE, 'LADF', 'BNEP' if f == 4 else '0134'))
        if f == 3: grille(im, 13, 31, '.BNNENB\n...BBB')
    if quoi == 'foulard': T.couches(im, quoi)
    if quoi == 'tete': grille(im, 18, 4, RASE)
    if quoi == 'eau' and f == 4: eau_lance(im)
    return im


ORDRE = ('cape', 'filet', 'lance', 'jambes', 'bras_loin', 'main_loin', 'epaule_loin', 'buste', 'pan', 'bras_pres', 'epaule', 'foulard', 'tete', 'eau')
def halo(im):
    """Halo d'eau en aplats transparents, sans tramage, derrière le personnage."""
    a = im.getchannel('A').load(); h = Image.new('RGBA', (N, N)); p = h.load()
    for y in range(N):
        for x in range(N):
            d = min((max(abs(i), abs(j)) + (abs(i) == abs(j) == 2) for i in range(-2, 3) for j in range(-2, 3) if 0 <= x + i < N and 0 <= y + j < N and a[x + i, y + j]), default=9)
            if d <= 2: p[x, y] = (124, 220, 232, 150 if d == 1 else 70)
    h.alpha_composite(im); return h


def dessine(f, tete=0, retard=0):
    if f == 1:
        im = Image.new('RGBA', (N, N))
        for c in T.ORDRE: im.alpha_composite(T.dessine((c,)), (0, tete if c in ('tete', 'foulard') else retard if c == 'filet' else 0))
        return im
    im = Image.new('RGBA', (N, N)); eau = Image.new('RGBA', (N, N))
    for c in ORDRE:
        l = couches(Image.new('RGBA', (N, N)), c, f); dy = tete if c in ('tete', 'foulard') else retard if c in ('filet', 'cape', 'eau') else 0
        (eau if c == 'eau' else im).alpha_composite(l, (0, dy))
    if f == 4: im = halo(im); im.alpha_composite(eau)
    return im


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    for f in (1, 2, 3, 4):
        dessine(f).save(os.path.join(d, 'theo-f%d.png' % f)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(f, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f%d-attente.png' % f))
