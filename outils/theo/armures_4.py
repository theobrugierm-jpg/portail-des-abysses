"""Forme 3 de Théo, quatrième série : déclinaisons de la H « argent et nageoires », sa préférée (30/12/2026). À trancher par Théo.
H1 épurée, H2 nageoires corail, H3 haubert d'argent, H4 grand voilier (dos bleu nuit, haute nageoire).
Usage : python3 outils/theo/armures_4.py dossier -> theo-f3-H1..H4.png et leurs attentes"""
import math, os, sys
from PIL import Image, ImageDraw
import theo as T, lignee as L, armures as A, armures_3 as S
from theo import N, R, C, grille, membre, EAU, TOILE
from lignee import OR, change, BOTTES
ARG = S.ARGENT
CORAL = R('5a1822 8c2c34 d05048 f08468 fcc8a4')
NUITB = R('101c3c 1e3464 34589c 5c8ccc a8d0f0')
DOS = R('24304c 2c4a78 4470a0 6c9cc0 a4cce0')
NB = R('101c3c 1c3058 2c4a80 4470a8 80acd4')
# nageoires, dos des écailles, manches, cape (points), nageoire d'épaule : centre, angles, longueurs des rayons
MOD = {
    'H1': dict(n=EAU, dos=DOS, manche=TOILE, ep=((20, 30), (118, 184), (13, 17, 17, 14)), loin=None, chev=False, jupe=None),
    'H2': dict(n=CORAL, dos=DOS, manche=TOILE, ep=((20, 30), (108, 198), (15, 18, 17, 15, 11)), loin=None, chev=True, jupe=None),
    'H3': dict(n=EAU, dos=ARG, manche=None, ep=((20, 30), (112, 188), (14, 17, 16, 12)), loin=((35, 30), (72, 12), (9, 11, 8)), chev=False, jupe=[(17, 39), (35, 39), (38, 50), (30, 51), (26, 45), (22, 51), (13, 50)]),
    'H4': dict(n=NUITB, dos=NB, manche=NB, ep=((20, 31), (108, 200), (13, 18, 19, 18, 15, 11)), loin=None, chev=True, jupe=[(17, 39), (35, 39), (37, 45), (30, 45), (26, 49), (22, 45), (15, 45)]),
}
CAPES = {'H1': [(16, 25), (38, 25), (38, 42), (36, 54), (30, 55), (24, 53), (18, 58), (12, 55), (4, 58), (4, 50), (8, 41), (12, 33)],
         'H2': [(16, 25), (38, 25), (38, 42), (37, 56), (32, 50), (28, 59), (23, 52), (17, 61), (13, 54), (4, 61), (4, 53), (0, 52), (6, 42), (11, 33)],
         'H3': [(16, 25), (38, 25), (39, 42), (38, 57), (33, 54), (28, 59), (22, 55), (15, 61), (10, 56), (1, 59), (3, 50), (7, 42), (11, 33)],
         'H4': [(16, 27), (24, 27), (22, 42), (18, 52), (14, 47), (9, 55), (7, 47), (1, 50), (5, 41), (10, 33)]}


def nageoire(im, centre, angles, longs, r):
    """Nageoire en éventail : rayons sombres, membrane claire vers le bord, pointes entre des creux."""
    cx, cy = centre; a0, a1 = angles; n = len(longs) - 1; val = {}
    for x in range(N):
        for y in range(N):
            d = math.hypot(x - cx, y - cy); a = math.degrees(math.atan2(cy - y, x - cx)) % 360
            if a > 300: a -= 360
            t = (a - a0) / (a1 - a0) * n
            if d < 1 or not -.06 <= t <= n + .06: continue
            t = max(0, min(n, t)); i = min(n - 1, int(t)); s = t - i; lim = longs[i] * (1 - s) + longs[i + 1] * s - 2.2 * math.sin(math.pi * s)
            if d <= lim: val[x, y] = d, lim, min(s, 1 - s) * math.radians(abs(a1 - a0) / n) * d
    p = im.load()
    for (x, y), (d, lim, ecart) in val.items():
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        p[x, y] = r[0] if bord else r[1] if ecart < .55 else r[4] if d > lim - 2.2 else r[3] if d > lim * .55 else r[2]


def cape(im, m):
    q0 = Image.new('L', (N, N)); ImageDraw.Draw(q0).polygon(CAPES[m], fill=255); q, p = q0.load(), im.load(); r = MOD[m]['n']
    dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if not dans(x, y): continue
            s = (math.atan2(x - 24, y - 8) * (6 if m == 'H1' else 8)) % 1
            bas = not dans(x, y + 1) or not dans(x, y + 2)
            if not dans(x - 1, y) or not dans(x + 1, y): c = r[0]
            elif bas and y > 40: c = r[4] if dans(x, y + 1) else r[3]
            else: c = r[1 if s < .2 else 3 if s > .7 and y > 42 else 2] if x < 24 else r[0 if s < .3 else 1]
            p[x, y] = c


ORDRE = S.ORDRE
def couche(m, quoi):
    im = Image.new('RGBA', (N, N)); p = im.load(); M = MOD[m]; r = M['n']
    argent = [ARG[0]] + ARG[2:]
    ventre = lambda x, y: ARG if x > 23 else M['dos']
    if quoi == 'cape': cape(im, m)
    if quoi == 'jambes':
        g = '\n'.join(T.JAMBES.strip('\n').split('\n')[:12]); grille(im, 14, 40, change(g, 'SMK', 'RSM'))
        grille(im, 14, 52, change(BOTTES, 'qQjJ', 'GOXY'))
        k = '.BBBB.\nBEPPEB\nBNEENB\n.BNNB.\n..BB..'
        for x in (16, 30): grille(im, x, 50, change(k, 'BNEP', 'GOXY') if m == 'H1' else k)
        if M['chev']:                                             # petites nageoires au mollet
            c = Image.new('RGBA', (N, N))
            for x in (18, 33): nageoire(c, (x, 59), (120, 190), (6, 7, 5), r)
            c.alpha_composite(im); im = c
    if quoi == 'jupe' and M['jupe']:
        im = S.masque(M['jupe']); S.ecailles(im, ARG, 16, 39, 20, False, ventre); S.ourlet(im, OR)
    if quoi == 'bras_loin':
        h = Image.new('RGBA', (N, N)); membre(h, [(33, 28.5, 3.8), (38, 34, 3.7)], (M['manche'] or ARG)[:4])
        if not M['manche'] or m == 'H4': S.ecailles(h, ARG if m == 'H3' else NB, 30, 24, 0)
        membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], argent); im.alpha_composite(h)
    if quoi == 'epaule_loin':
        if M['loin']: nageoire(im, *M['loin'], r)
        if m == 'H4': S.dome(im, 30, 24, 9, 7, NB, sombre=1)
        else: grille(im, 30, 24, 'GGGGGGG...\nGXXYYXXGG.\nGOXXYYXXXG\nGBNNEEENBG\n.BBBBBBBB.')
    if quoi == 'buste':
        grille(im, 16, 24, T.BUSTE); b = Image.new('RGBA', (N, N)); b.paste(im.crop((0, 0, N, 37)), (0, 0))
        S.ecailles(b, ARG, 16, 24, 21, False, ventre); im.alpha_composite(b); p = im.load()
        if m != 'H1':
            for x in range(20, 34): p[x, 36] = OR[1 if x < 22 else 3 if 25 < x < 30 else 2]
        grille(im, 24, 37, L.BOUCLE)
    if quoi == 'bras_pres':
        h = Image.new('RGBA', (N, N)); membre(h, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)], (M['manche'] or ARG)[:4])
        if not M['manche'] or m == 'H4': S.ecailles(h, M['dos'], 9, 24, 12)
        nageoire(im, (15, 37), (120, 195), (6, 8, 7), r)          # aileron du brassard
        im.alpha_composite(h); membre(im, [(13.5, 35.5, 3.2), (19, 38.5, 2.6)], argent); p = im.load()
        for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = OR[2]
        grille(im, 19, 36, T.POING)
    if quoi == 'epaule':
        nageoire(im, *M['ep'], r)
        grille(im, 12, 27, '..GGGGGGGG..\n.GOXXYYYXXG.\nGOXXXYYXXXXG\nGBNNEEPPEEBG\n.BBBBBBBBBB.')
    if quoi in ('lance', 'main_loin', 'foulard', 'tete'): L.couches(im, quoi, 3)
    return im


def dessine(m, tete=0, retard=0):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE: im.alpha_composite(couche(m, c), (0, tete if c in ('tete', 'foulard') else retard if c == 'cape' else 0))
    return im


if __name__ == '__main__':
    d = sys.argv[1]
    for m in MOD:
        dessine(m).save(os.path.join(d, 'theo-f3-%s.png' % m)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(m, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f3-%s-attente.png' % m))
