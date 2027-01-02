"""Elise, mage de la Lumière à Lumen, sprite de combat 64x64 (fiche de Théo et photo d'inspiration, 02/01/2027).
Trois traits : ondulations brunes et frange rideau, médaillon d'or qu'elle touche quand elle est tendue, tenue taillée.
Pose : une main sur la hanche (assurance), l'autre au médaillon (pression). Trois tenues au choix : 'manteau', 'robe', 'tailleur'.
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Usage : python3 outils/elise/elise.py dossier -> elise-<tenue>.png"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CHEV = R('1e1014 3a2020 563226 7c4e34 b48454')
PEAU = R('74303a b8664e e8a480 fad0ae ffeeda')
IVOIRE = R('5c4a4e a8988e dcd0bc f6f0e0 ffffff')
NUIT = R('0c1028 1a2450 2c3c7c 4c64ac')
ANTHRA = R('101018 23242e 383a48 5a5e70')
CUIR = R('140e14 2e1e22 50342e 805640')
OR = R('7a4a14 e0a83c fce49c')
C = {}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (OR, 'xyz'), (IVOIRE, 'LADFX'), (CUIR, 'wvVk'), (ANTHRA, 'RSMK'),
             (R('1e1418 47604e 9cc0a0 fcfcfc e89888'), 'nTtWr')):
    C.update(zip(l, r))

TETE = """
......ooooo.......
....oobhhbboo.....
...obbhhhhhbbbo...
..obbhHHhhbhhbbo..
.oabhHHhhbbhHhbbo.
.oabhHhhbhbbhHhbo.
oabhhhbhbbhbbhhbo.
oabhhbhbCbCbabhbo.
oabhbhbCCbCCbbhbo.
oabhbbbCcCCCCbbbo.
oabhbbmmCCCCmmbbo.
oabhbbnnnCCCnnnbo.
oabhhuWTtCCCWTabo.
oabhbuCTtCCCTtabo.
obhhbhuCCCCuCCabo.
obhbbhrCCCCCrhabo.
oabhbbhCCCCClbhbo.
.oabbbo.uCCl.obbo.
..oabo...ll...oo..
"""
CLIN = {11: 'oabhbbCCCCCCCCCbo.', 12: 'oabhhunnnCCCnnabo.', 13: 'oabhbuCCCCCCCCabo.'}
COU = """
.lmml.
.lmmul
.lCCul
.lCCCl
lCCCCu
"""
# longueurs ondulées : elles s'arrêtent aux épaules, pointes vers l'extérieur
MECHE_PRES = """
.oabhbbo.
oabhhbao.
oabhHbao.
oabbhhbo.
.oabhhbbo
.oabbhHbo
..oabhhbo
.oabhhbo.
.oabHbo..
..oabbo..
...ooo...
"""
MECHE_LOIN = """
.oabbo.
..oabho
..oabHo
.oabhbo
.oabho.
.oabbo.
..oabo.
...oo..
"""
NUQUE = """
oaaaaaaaaaaao
oaaaaaaaaaaao
.oaaaaaaaaaao
.oaaaaaaaaaao
.oaaaaaaaaao.
..oaaoaaaao..
"""
MAIN_HANCHE = """
.lll..
lCCCul
lCcCCl
.lCuCl
..lCuC
...lll
"""
MAIN_COEUR = """
.lll..
lCCCl.
lCcCCl
.lCuCl
..lll.
"""
BOTTE = """
.wvVk..
.wvVk..
.wvVk..
.wvVw..
.wvVVw.
.wvVVkw
.wvwVVw
.ww.www
"""


def grille(im, x0, y0, g, c=C):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch in c and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = c[ch]


def forme(im, pts, r, zones=()):
    """Tissu : aplat, zones (ton, points...) posées au pixel, contour d'un pixel."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), r[2]); d = ImageDraw.Draw(t)
    for k, *pl in zones:
        c = k if isinstance(k, tuple) else r[k]
        d.polygon(pl, fill=c) if len(pl) > 2 else d.line(pl * (2 if len(pl) == 1 else 1), fill=c)
    c, p = t.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]: p[x, y] = c[x, y] if dans(x - 1, y) and dans(x + 1, y) and dans(x, y - 1) and dans(x, y + 1) else r[0]


def membre(im, pts, r):
    """Membre en tronçons (x, y, rayon) : clair en haut à droite, sombre en bas à gauche, contour."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya) or 1
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / g ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray:
                    v = (dx * .8 - dy * .6) / ray; val[x, y] = 3 if v > .3 else 1 if v < -.45 else 2
    p = im.load()
    for (x, y), k in val.items():
        p[x, y] = r[k] if all((x + a, y + b) in val for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) else r[0]


def ourlet(im, xa, xb, c=OR):
    """Liseré d'or au bas d'un vêtement : juste au-dessus du contour, colonne par colonne."""
    p = im.load()
    for x in range(xa, xb + 1):
        y = max((y for y in range(N) if p[x, y][3]), default=0)
        if y and p[x, y - 1][3]: p[x, y - 1] = c[2 if x % 4 == 1 else 1]


def ligne(im, pts, c): ImageDraw.Draw(im).line(pts, fill=c)


BRAS_PRES = [(26, 30, 2.3), (20, 36.5, 2), (23.5, 41, 1.7)]
BRAS_LOIN = [(36.5, 30, 2.1), (39.5, 36.5, 2.1), (36, 35.5, 1.7)]
TISSU = {'manteau': IVOIRE, 'robe': NUIT, 'tailleur': ANTHRA}


def jambes(im, r):
    membre(im, [(33.5, 43, 2.8), (35.5, 49, 2.3), (35.5, 56, 1.7)], r); grille(im, 33, 54, BOTTE)
    membre(im, [(28.5, 43, 2.9), (27.5, 49, 2.3), (26.5, 56, 1.8)], r); grille(im, 23, 54, BOTTE)


def couches(im, quoi, tenue, clin=False):
    p = im.load(); T = TISSU[tenue]; I = IVOIRE
    if quoi == 'nuque': grille(im, 25, 21, NUQUE)
    if quoi == 'pan':                                                            # ce qui passe derrière les jambes
        if tenue == 'manteau':
            forme(im, [(26, 38), (37, 38), (41, 47), (43, 56), (38, 57), (24, 57), (18, 56), (21, 47)], [I[0], hx('2e2430'), I[1], I[2]], [(1, (28, 42), (35, 42), (40, 56), (22, 56)), (0, (30, 44), (29, 56)), (0, (33, 44), (34, 56))])
        if tenue == 'tailleur':
            forme(im, [(26, 38), (36, 38), (37, 46), (34, 48), (27, 48), (23, 47)], [T[0], T[0], T[1], T[2]])
    if quoi == 'jambes':
        if tenue == 'robe': grille(im, 32, 54, BOTTE); grille(im, 25, 54, BOTTE)
        else: jambes(im, ANTHRA if tenue == 'manteau' else T)
    if quoi == 'cou': grille(im, 29, 24, COU)
    if quoi == 'buste':
        if tenue == 'manteau':
            forme(im, [(28, 28), (35, 28), (35, 42), (27, 42)], ANTHRA, [(3, (33, 31), (33, 40)), (1, (29, 31), (29, 41))])   # gilet
            for y in (36, 38, 40): p[32, y] = OR[1]
            grille(im, 29, 27, 'LFXL\n.LFF\n..L.')
        if tenue == 'robe':
            forme(im, [(25, 29), (28, 28), (34, 28), (37, 29), (37, 34), (34, 38), (35, 40), (27, 40), (28, 38), (25, 34)], T, [(1, (26, 30), (28, 39)), (3, (36, 31), (34, 38)), (1, (31, 35), (31, 39))])
            grille(im, 29, 27, 'lCCul\n.lCl.\n..l..')
        if tenue == 'tailleur':
            forme(im, [(25, 29), (28, 28), (34, 28), (37, 29), (37, 34), (34, 38), (35, 41), (27, 41), (28, 38), (25, 34)], T, [(1, (26, 30), (28, 40)), (3, (36, 31), (34, 38))])
            grille(im, 28, 27, 'LFXXFL\n.LFXL.\n.LFDL.\n..LL..')                    # lavallière ivoire
    if quoi == 'jupe':
        if tenue == 'manteau':                                                   # deux pans cintrés, ouverts devant
            forme(im, [(24, 29), (28, 28), (30, 33), (30, 40), (28, 48), (26, 56), (17, 55), (21, 46), (27, 39), (25, 34)], I,
                  [(1, (25, 31), (28, 39)), (3, (28, 30), (29, 38)), (1, (26, 41), (22, 54), (19, 54), (23, 46)), (3, (28, 42), (25, 54)), (3, (24, 48), (22, 54))])
            forme(im, [(35, 28), (38, 29), (37, 34), (35, 39), (40, 46), (43, 55), (37, 56), (35, 48), (34, 40), (33, 33)], I,
                  [(3, (36, 30), (35, 38)), (3, (37, 43), (41, 54), (39, 54), (36, 46)), (1, (36, 46), (38, 55)), (1, (35, 39), (37, 41))])
            for pts in ([(28, 29), (30, 33), (30, 40), (28, 48), (26, 56)], [(35, 29), (33, 33), (34, 40), (35, 48), (37, 56)]): ligne(im, pts, OR[1])
            ourlet(im, 18, 26); ourlet(im, 37, 42)
            for q in ((29, 31), (29, 44), (27, 52), (34, 31), (34, 44), (36, 52)): p[q] = OR[2]
        if tenue == 'robe':
            forme(im, [(27, 39), (35, 39), (38, 45), (40, 52), (42, 58), (36, 59), (29, 59), (22, 58), (23, 50), (24, 44)], T,
                  [(1, (26, 42), (24, 57), (27, 57), (28, 44)), (3, (35, 41), (38, 50), (40, 57), (38, 57), (36, 48)), (1, (32, 43), (33, 58)), (3, (30, 46), (29, 57)), (1, (35, 48), (36, 58))])
            ourlet(im, 23, 41); ligne(im, [(27, 40), (35, 40)], OR[1]); p[31, 40] = p[32, 40] = OR[2]; p[31, 41] = OR[1]
        if tenue == 'tailleur':                                                  # basque courte, double boutonnage
            forme(im, [(27, 39), (31, 39), (30, 47), (22, 46), (24, 42)], T, [(1, (25, 42), (24, 45)), (3, (29, 41), (28, 46))])
            forme(im, [(31, 39), (35, 39), (38, 42), (39, 46), (33, 47)], T, [(3, (36, 42), (37, 45)), (1, (33, 42), (34, 46))])
            ourlet(im, 23, 29); ourlet(im, 34, 38); ligne(im, [(28, 39), (34, 39)], CUIR[2]); p[31, 39] = p[32, 39] = OR[2]
            for y in (34, 36, 38): p[29, y] = p[33, y] = OR[1]
            ligne(im, [(28, 30), (30, 33), (31, 37)], T[3]); ligne(im, [(35, 30), (33, 33)], T[3])
    if quoi == 'bras_loin':
        membre(im, BRAS_LOIN, T)
        if tenue != 'robe': ligne(im, [(37, 34), (37, 37)], OR[1])
        else: ligne(im, [(37, 34), (37, 37)], I[3])
    if quoi == 'bras_pres':
        membre(im, BRAS_PRES, T); ligne(im, [(21, 40), (22, 38)], OR[1]); grille(im, 22, 39, MAIN_HANCHE)
    if quoi == 'cape':
        if tenue == 'robe':
            forme(im, [(25, 28), (29, 28), (30, 31), (29, 35), (26, 38), (21, 39), (16, 37), (19, 32)], I, [(1, (21, 32), (18, 36)), (3, (26, 29), (23, 37)), (1, (28, 31), (26, 37))])
            forme(im, [(34, 28), (38, 28), (42, 32), (44, 37), (40, 38), (36, 35), (34, 31)], I, [(3, (38, 30), (42, 36)), (1, (36, 31), (39, 36))])
            ourlet(im, 17, 28); ourlet(im, 36, 43); p[30, 29] = p[33, 29] = OR[2]; p[31, 30] = p[32, 30] = OR[1]
        elif tenue == 'manteau':                                                 # col haut, ouvert en V
            forme(im, [(26, 24), (28, 25), (30, 31), (26, 30)], I, [(3, (28, 27), (28, 29))]); forme(im, [(36, 24), (38, 25), (37, 30), (34, 31)], I, [(3, (36, 26), (36, 29))])
            ligne(im, [(28, 25), (30, 31)], OR[1]); ligne(im, [(36, 24), (34, 31)], OR[1])
    if quoi == 'medaillon':
        
        if tenue != 'robe': p[30, 31] = p[34, 31] = OR[0]; p[31, 32] = p[33, 32] = OR[1]
    if quoi == 'main_loin': grille(im, 32, 33, MAIN_COEUR); grille(im, 30, 34, 'zy\nyx')
    if quoi == 'meches': grille(im, 20, 23, MECHE_PRES); grille(im, 35, 23, MECHE_LOIN)
    if quoi == 'tete':
        g = TETE.strip('\n').split('\n')
        if clin: g = [CLIN.get(i, l) for i, l in enumerate(g)]
        grille(im, 22, 8, '\n'.join(g))
    return im


ORDRE = ('nuque', 'pan', 'jambes', 'cou', 'buste', 'jupe', 'bras_loin', 'bras_pres', 'cape', 'medaillon', 'main_loin', 'meches', 'tete')
def dessine(tenue='manteau', quoi=ORDRE, clin=False):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi: im.alpha_composite(couches(Image.new('RGBA', (N, N)), c, tenue, clin))
    return im


if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for t in TISSU: dessine(t).save(os.path.join(d, f'elise-{t}.png'))
