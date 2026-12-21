"""Lignée de Lisa (validée par Théo le 21/12/2026) : formes 2 à 4 habillées par-dessus la forme 1,
sans toucher au visage ni aux cheveux, avec l'arc « Branche vivante » (arc_lisa.py).
Usage (depuis la racine du dépôt) : python3 outils/lisa/lignee_lisa.py
-> outils/sprites-ia/lisa-f2..f4.png, lisa-f4-anim.png (6 images côte à côte) et lisa-pieces/ (une image par pièce de tenue)
Ensuite : python3 outils/sprites/integrer_da.py et python3 outils/pieces/decouper_sprites.py"""
import os, math
from PIL import Image
import arc_lisa as R
M, RUNE, N = R.M, R.RUNE, 64
SPR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
BASE = Image.open(os.path.join(SPR, 'lisa-f1.png')).convert('RGBA')
PIECES = {}      # nom -> image 64x64 de la pièce seule, pour la bibliothèque
C = {**dict(zip('koOYA', M['or_'])), **dict(zip('12345', M['vert'])), **dict(zip('abcde', M['if_'])),
     **dict(zip('vwxyz', M['noyer'])), **dict(zip('pqstu', M['cuir'])), 'r': RUNE[1], 'R': RUNE[2], 'W': RUNE[3]}
lum = lambda c: .3 * c[0] + .59 * c[1] + .11 * c[2]

def pose(im, x0, y0, grille, nom=None):
    if nom: pose(PIECES.setdefault(nom, Image.new('RGBA', (N, N))), x0, y0, grille)
    p = im.load()
    for j, l in enumerate(grille.split()):
        for i, ch in enumerate(l):
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = C[ch]
def teinte(im, boite, source, cible):
    """Change une matière en gardant l'ombrage d'origine (ton pour ton)."""
    p = im.load(); src = {M[source][i]: M[cible][i] for i in range(5)}
    for y in range(boite[1], boite[3] + 1):
        for x in range(boite[0], boite[2] + 1): p[x, y] = src.get(p[x, y], p[x, y])

def cape(pans, ton, ourlet=None):
    """Cape derrière le corps : pans de tissu effilés, du plus lointain au plus proche."""
    T = R.Toile(); R.PROJ = lambda x, y: (x, y)
    try:
        for i, pts in enumerate(pans): T.trait(pts, 'vert', lum=ton[i])
    finally: R.PROJ = None
    im = Image.new('RGBA', (N, N)); p = im.load(); m = set(T.c)
    for (x, y), c in T.c.items():
        if 0 <= x < N and 0 <= y < N: p[x, y] = c
    for x, y in m:
        if not (0 <= x < N and 0 <= y < N): continue
        bas = (x, y + 1) not in m; bord = bas or any(q not in m for q in ((x - 1, y), (x + 1, y), (x, y - 1)))
        if bord: p[x, y] = M['vert'][0] if bas or (x - 1, y) not in m else M['vert'][1]
    if ourlet:
        for x, y in m:
            if y > ourlet and (x, y + 1) in m and (x, y + 2) not in m and 0 <= x < N and y < N: p[x, y] = M['or_'][3 if (x + y) % 4 else 4]
    return im

def couronne(im):
    """Couronne de laurier : feuilles nettes cernées de sombre, plantées derrière le diadème."""
    T = R.Toile(); R.PROJ = lambda x, y: (x, y); p = im.load()
    try:
        for x, y, a, L, w, l in ((33, 14, -165, 6, 1.4, 0), (36, 13, -145, 6, 1.4, 0), (39, 13, -138, 6, 1.4, 1), (42.5, 13.5, -128, 6, 1.4, 1)):
            T.feuille(x, y, a, L, w, lum=l)
    finally: R.PROJ = None
    for (x, y) in T.c:
        for q in ((x + 1, y), (x - 1, y), (x, y - 1)):
            if q not in T.c and q[1] < 13: p[q] = M['vert'][0]
    for (x, y), c in T.c.items():
        if y < 13: p[x, y] = c
FEUILLE = '2343 2454 2343 1342 .132 ..1.'
def tenue(f, t=0):
    im = BASE.copy()
    if f == 2:
        pose(im, 32, 25, '.2333 23443', 'f2-foulard')                                    # col remonté
        pose(im, 34, 26, '.3443221. 23333321 .1222111', 'f2-foulard')                     # foulard de pisteuse
        pose(im, 39, 28, '.qtus. qtuutp qsttsp psqsqp .p..p.', 'f2-epauliere')              # épaulière de cuir
        pose(im, 32, 45, '34432 23321 .12..', 'f2-tunique'); pose(im, 39, 45, '3443 2332 .12.', 'f2-tunique')   # tunique plus longue
        pose(im, 27, 50, '233443 .1221.', 'f2-revers'); pose(im, 37, 50, '233443 .1221.', 'f2-revers')        # revers verts des bottes
        fond = cape([[(30, 32, 2), (25, 41, 3), (15, 47, 2.4), (9, 48, .5)], [(30, 33, 2), (27, 44, 3), (19, 51, 2.6), (14, 54, .5)],
                     [(31, 33, 2), (30, 45, 3.2), (25, 53, 2.4), (22, 57, .5)]], (-1, 0, -1))
    elif f == 3:
        pose(im, 35, 26, '.234432. 2OAYYO1. .1oRo1..', 'f3-fermoir')                      # fermoir d'or et gemme
        teinte(im, (33, 31, 42, 40), 'cuir', 'if_')                        # corselet en bois d'if
        pose(im, 34, 38, '..OYAYO. ..oYRYo.', 'f3-ceinture')
        pose(im, 31, 43, FEUILLE, 'f3-jupe'); pose(im, 35, 44, FEUILLE, 'f3-jupe'); pose(im, 39, 43, FEUILLE, 'f3-jupe')     # jupe de feuilles
        pose(im, 28, 30, '.bdc. bdedc OYAYo .a.a.', 'f3-epaulieres')                         # épaulière arrière
        pose(im, 39, 26, '...4... .4353.. .bded4. bdeddca OYAYYOo acbbca. .a..a..', 'f3-epaulieres')
        pose(im, 27, 50, 'oOYAYO .3443. 43...', 'f3-revers'); pose(im, 37, 50, 'oOYAYO .3443. ...43.', 'f3-revers')
        pose(im, 27, 55, '.34. 43..', 'f3-lierre'); pose(im, 38, 55, '.43. ..34', 'f3-lierre')         # lierre sur les bottes
        pose(im, 32, 12, '..YAYYYYA.... YAooooooYYA. ........o.RY', 'f3-diademe')          # diadème fin
        fond = cape([[(30, 31, 2), (24, 40, 3.4), (13, 45, 2.8), (5, 45, .5)], [(30, 32, 2), (26, 43, 3.4), (16, 51, 3), (9, 53, .5)],
                     [(31, 33, 2), (30, 45, 3.6), (23, 55, 2.8), (18, 58, .5)]], (-1, 0, -1), 40)
    else:
        teinte(im, (33, 31, 42, 40), 'cuir', 'noyer')
        pose(im, 34, 26, '.23YY321. 23YRWY321 .2oYYo21. ..xoox..', 'f4-plastron')           # plastron, grande gemme
        pose(im, 35, 32, 'wxyyxw .xyzx. .wyzw.', 'f4-plastron')
        pose(im, 33, 37, '..oYYYYO.. .OYAWRAYO. ..oOYYOo..', 'f4-ceinture')
        pose(im, 30, 43, FEUILLE, 'f4-jupe'); pose(im, 34, 43, '2343 2454 2354 2343 1342 .132 ..Y.', 'f4-jupe'); pose(im, 39, 43, FEUILLE, 'f4-jupe')
        pose(im, 31, 49, 'Y', 'f4-jupe'); pose(im, 40, 49, 'Y', 'f4-jupe')
        pose(im, 26, 28, '..45... .4354.. .xzy42. wyzyxv. oOYYOo. .vxwv..', 'f4-epaulieres')
        pose(im, 39, 25, '....5.. ..4.45. .453542 .xzzy43 wyzyxwv oOYYYOo vxwxwv.', 'f4-epaulieres')
        pose(im, 43, 39, 'OY. YAO .oO', 'f4-brassard')                                    # brassard
        pose(im, 27, 50, 'oOAYYo wyzyxv wyRyv. .wzxv. ..Yo..', 'f4-jambieres'); pose(im, 37, 50, 'oOAYYo wyzyxv .wyRyv .wzxv. ..Yo..', 'f4-jambieres')
        pose(im, 32, 12, '..YAYYYYA.... YAooooooYYA. ........o.RY', 'f4-couronne')
        couronne(im); couronne(PIECES['f4-couronne'])
        fond = cape([[(30, 30, 2), (22, 37, 3.8), (10, 40, 3.2), (2, 37, .5)], [(30, 31, 2), (24, 42, 4), (13, 48, 3.4), (4, 50, .5)],
                     [(31, 33, 2), (28, 46, 4), (19, 55, 3.4), (11, 59, .5)]], (-1, 0, 0), 38)
        p = fond.load()
        for k, (x, y) in enumerate(((9, 38), (15, 38), (12, 47), (18, 44), (18, 53))):      # runes brodées, l'éclat remonte vers l'arc
            G = R.GLYPHES[k].split('|')
            for j in range(-1, 5):                                               # creux sombre pour la lisibilité
                for i in range(-1, 4):
                    if 0 <= x + i and p[x + i, y + j] in M['vert'][2:]: p[x + i, y + j] = M['vert'][1]
            for j, l in enumerate(G):
                for i, ch in enumerate(l):
                    if ch == '#' and p[x + i, y + j][3]: p[x + i, y + j] = RUNE[3 if t == k else 2]
    PIECES[f'f{f}-cape'] = fond.copy()
    fond.alpha_composite(im); return fond

def lisa(f, t=0):
    if f == 1: return BASE.copy()
    im = R.dans_la_main(f, tenue(f, t), t)
    if f == 4:                                                              # feuilles et lueurs portées par le vent
        p = im.load()
        for k, (x0, y0) in enumerate(((56, 58), (60, 30), (50, 12), (22, 8), (8, 28), (58, 46), (12, 62))):
            u = (t + k * 2) % 6; x, y = x0 - u, y0 - u - (u > 3)
            for q, c in (((x, y), C['5']), ((x + 1, y), C['4']), ((x + 1, y - 1), C['R'])) if k % 2 == 0 else (((x, y), C['W' if u % 2 else 'R']),):
                if 0 <= q[0] < N and 0 <= q[1] < N and not p[q][3]: p[q] = c
    return im

if __name__ == '__main__':
    for f in (2, 3, 4): lisa(f).save(os.path.join(SPR, f'lisa-f{f}.png'))
    pl = Image.new('RGBA', (6 * N, N))
    for t in range(6): pl.paste(lisa(4, t), (t * N, 0))
    pl.save(os.path.join(SPR, 'lisa-f4-anim.png'))
    PIECES.clear()
    for f in (2, 3, 4): tenue(f)
    os.makedirs(os.path.join(SPR, 'lisa-pieces'), exist_ok=True)
    for nom, im in PIECES.items(): im.save(os.path.join(SPR, 'lisa-pieces', nom + '.png'))
    print(len(PIECES), 'pièces')
