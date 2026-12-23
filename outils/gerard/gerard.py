"""Gérard, vieux marin et sonneur de brume du Phare des Brumes, sprite de combat 64x64 (validé par Théo le 23/12/2026 ; mêmes codes qu'Eris, Lisa, Elodie : outils/sprites-ia/GUIDE-STYLE.md).
Tout est dessiné ici, visage compris. Construit par couches (mouette, maillet, bottes, ciré, cloche, bras, tête) pour pouvoir l'animer.
Usage : python3 outils/gerard/gerard.py [dossier, par défaut outils/sprites-ia] -> gerard.png, gerard-cloche.png, gerard-maillet.png, gerard-attente.png et gerard-pieces/*.png"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CIRE = R('43240f 8a5420 c08030 e0a844 f8d880')
CIREF = R('43240f 6c3e18 9a6226 c08030 e0a844')
CLOCHE = R('16302e 2c5a54 4c8c80 84bca8 d0f0dc')
BRONZE = R('4a2a14 8c5a22 d09c3c f8dc88')
BOIS = R('2c1810 5c3420 8c5c34 b8824c e0b47c')
FER = R('1c2434 44586c 7c94a8 c4d8e0')
NUIT = R('15131e 2b2a38 48485c 74748c')
C = {}
for r, l in ((R('141c34 26365a 3c5280 5c7cac 98b8dc'), '12345'), (R('565470 8c8ca4 b8bccc e0e2e8 fcfcf8'), 'gGhHW'), (R('7a3428 b0614a dc9672 f4c8a0 d87860'), 'lmuCr'),
             (CIRE, 'vVewi'), (R('201420 4878a0'), 'nT'), (NUIT, 'ROMK'), (CLOCHE, 'xyzZX'), (BRONZE, 'BNEP'), (BOIS, 'qQjJk'), (R('4c3420 94744c c8a470 f0dca8'), 'LADF'), (FER, 'sStU')):
    C.update(zip(l, r))

TETE = """
..........11111.......
........112334411.....
.......12233345421....
......1223323345431...
......1223323345431...
.....12223323334432...
.....122233233334421..
....11122233222222211.
...1223322223334455421
..12233221111111111112
.1223321gGlmmmmmmmm11.
.122321GhHmhHWmuWWHm..
1222321GhHmnnnuCnnnl..
122221gGhGuWTuCCWTul..
11111.gGhHCCCuCCrCCl..
......gGhHWrrCurrrrl..
......gGhWWWHHWWHWWHg.
......gGhHWWWHHHHWWWHg
.....gGhHHgWHHllHHWgg.
.....gGhHHWgHWWWHgHg..
.....gGhhHWWHWWWHHhg..
......gGhHHWHHWWHhg...
......gGGhHHHhWWHhg...
.......gGGhHHhHHhg....
........ggGhHhHhg.....
..........gGhhHg......
...........ggGg.......
.............g........
"""
PIPE = """
....qrkq
....qJkq
qqq.qjJq
.qqqqjq.
....qq..
"""
MANTEAU = """
..........vvwwwwwwwwwvv.....
........vvVewwwwiwwwewwvv...
.......vVeewwwwwiwwwVwwwwv..
......vVVeewwwwiiwwwVeewwwv.
......vVeeewwwwiwwwwVeeewwv.
......vVeeewwwwiwwwwVeeewwv.
......vVeeVwwwwwwwwDqkDeewv.
......vVVeVewwwwwweVeeeVewv.
......vVVeeVewwwwweVeeeeVev.
......LLAAALLLDDDDLLDDDDLL..
......LDDFLDDFLDDFLDFDLDDL..
.......LLLLDDDLLLLFLLLLLL...
.......vVeeewwVwwwFDVeeewv..
......vVVeeewwVwwiLDVewewv..
......vVeeVewwVwwiwFqkDwwv..
......vVeeVewwVwwiwLVeewwv..
.....vVVeeVewwVwwiwwVeewwwv.
....vVVeVeewwVewiiwwVeeewwv.
..vvVVeeVeewweVwwiwwVeeVewv.
vvVeeVVeVeewweVwwiwwVeeVewwv
vVeewevVVeeewweVwwwvVVeeVewv
.vvVeevVVeeeeweVewwvvVVeVeev
...vvv.vVVeeeeeVeev..vVVeevv
........vvvveeevvv....vvvv..
...........vvvv.............
"""
BRAS = """
...vvwwv.....
.vvVewwwv....
vVeeewwiwv...
vVeewwwiwv...
vVeeewwwwv...
vVVeeewwwv...
vVVeeewwwvv..
vVVVeeewwwv12
.vVVeeeewww34
.vvVVVeeeww34
...vvvVVeee23
......vvvvv11
"""
MAIN = """
.lllll.
lCCCCul
lCuuCCl
lCCCCml
lCuuCCl
.lmmml.
"""
MAIN_LOIN = """
..lllll..
.lCCCCCl.
lCCuCuCul
mCCuCuCul
.muCuCuCl
..lmlmlm.
"""
BOTTE = """
RRRRRRRR..
RMKMMOOR..
ROOOOOOR..
.ROMKOR...
.ROMMOR...
.ROMMORR..
.ROOMMKMR.
.ROOOMMMMR
.RRRRRRRRR
"""
MOUETTE = """
......ggg....
.....gHWWg...
.....gWWnWEE.
.....gHWWgEN.
gg..gGHWWg...
.gGggGGHWWg..
..gGhhGGHWg..
...ggGhhHWg..
.....gggggg..
......N.N....
"""


def forme(im, pts, r, ton=2, plis=()):
    """Pièce : aplat, zones claires ou sombres (ton, points), puis contour d'un pixel, plus clair en haut et à droite."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), r[ton]); d = ImageDraw.Draw(t)
    for k, *pl in plis: d.polygon(pl, fill=r[k]) if len(pl) > 2 else d.line(pl, fill=r[k])
    c, p = t.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]:
                sombre = not dans(x - 1, y) or not dans(x, y + 1)
                p[x, y] = r[0] if sombre else r[1] if not dans(x + 1, y) or not dans(x, y - 1) else c[x, y]


def membre(im, pts, r):
    """Bras ou jambe : pts = [(x, y, demi-largeur)...], lumière en haut à droite."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya) or 1
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / g ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray:
                    e = (dx * .5 - dy * .85) / ray; val[x, y] = min(len(r) - 1, 4 if e > .6 else 3 if e > 0 else 2 if e > -.55 else 1)
    p = im.load()
    for (x, y), k in val.items(): p[x, y] = r[0 if (x - 1, y) not in val or (x, y + 1) not in val else 1 if (x + 1, y) not in val or (x, y - 1) not in val else k]


def grille(im, x0, y0, g):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch not in '. ' and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = C[ch]


def maillet(im):
    """Maillet de sonneur porté sur l'épaule : tête de bois cerclée de fer, manche vers la main."""
    p = im.load()
    for y in range(24, 50):                                      # manche : arête claire à droite
        x = round(12 + (y - 21) * .56)
        for i, c in enumerate('qjkQ'): p[x - 1 + i, y] = C[c if y < 49 else 'q']
    tete = {}
    for y in range(N):
        for x in range(N):
            a, b = .87 * (x - 12) - .49 * (y - 20), .49 * (x - 12) + .87 * (y - 20)      # a : long de la tête, b : épaisseur
            if abs(a) <= 8.6 and abs(b) <= 4.9: tete[x, y] = a, b
            elif abs(abs(a) - 5) <= 1 and abs(b) <= 5.6: tete[x, y] = a, b
    tete = {(x, y): v for (x, y), v in tete.items() if sum(q in tete for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))) > 1}
    for (x, y), (a, b) in tete.items():
        fer = abs(abs(a) - 5) <= 1; r = FER if fer else BOIS
        k = (3 if b < -1.5 else 2 if b < 2 else 1) if fer else 4 if -3.4 < b < -2 and abs(a) < 3 else 3 if b < -.6 or a < -6 else 2 if b < 2.6 else 1
        if not fer and 0.3 < b < 1.2 and -2 < a < 3: k = 1       # fil du bois
        p[x, y] = r[0] if (x - 1, y) not in tete or (x, y + 1) not in tete else r[1] if (x + 1, y) not in tete or (x, y - 1) not in tete else r[k]


LARG = (5, 7, 8, 9, 9, 9, 9, 9, 9, 10, 10, 10, 10, 11, 11, 11, 12, 13, 13, 13, 13, 11)
def cloche(im):
    """Cloche de brume posée au sol : bronze vert-de-gris, deux cercles polis, phare gravé."""
    cx, y0, p = 49, 40, im.load()
    dans = lambda x, y: 0 <= y - y0 < len(LARG) and abs(x - cx) <= LARG[y - y0]
    for j, l in enumerate(LARG):
        y = y0 + j
        for x in range(cx - l, cx + l + 1):
            u = (x - cx) / l; b = j - 1.6 * math.sqrt(max(0, 1 - u * u))          # b : hauteur ramenée au plat (cercles courbes)
            k = 1 if u < -.62 else 2 if u < -.05 else 3 if u < .2 else 4 if u < .42 else 3 if u < .55 else 2 if u < .85 else 1
            r = CLOCHE
            if 2.4 <= b < 4.2 or 13 <= b < 14.6 or b >= 17: r, k = BRONZE, (0, 1, 1, 2, 3)[k] if u < .6 else 1
            if j > 18 and k > 1: k -= 1
            p[x, y] = r[0] if not dans(x - 1, y) or not dans(x, y + 1) else r[1] if not dans(x + 1, y) or not dans(x, y - 1) else r[k]
    for j, l in enumerate(('..y..', '.yXy.', '..y..', '.yZy.', '.yZy.', '.yZy.', 'yyyyy')):       # phare gravé
        for i, c in enumerate(l):
            if c != '.': p[43 + i, 45 + j] = C['x' if c == 'y' else c]


def couches(im, quoi):
    if 'maillet' in quoi: maillet(im)
    if 'mouette' in quoi: grille(im, 5, 5, MOUETTE)
    if 'jambes' in quoi: grille(im, 26, 53, BOTTE); grille(im, 15, 54, BOTTE)
    if 'manteau' in quoi: grille(im, 9, 31, MANTEAU)
    if 'bras_loin' in quoi: membre(im, [(34, 35, 3), (39, 39, 2.8), (43, 37, 2.2)], CIREF)
    if 'cloche' in quoi: cloche(im)
    if 'main_loin' in quoi: grille(im, 43, 35, MAIN_LOIN)
    if 'tete' in quoi: grille(im, 17, 9, TETE); grille(im, 35, 26, PIPE)
    if 'bras_pres' in quoi: grille(im, 11, 32, BRAS); grille(im, 23, 38, MAIN)
    return im


ORDRE = ('mouette', 'jambes', 'manteau', 'bras_loin', 'cloche', 'main_loin', 'maillet', 'tete', 'bras_pres')
def dessine(quoi=ORDRE):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi: im.alpha_composite(couches(Image.new('RGBA', (N, N)), (c,)))
    return im


def attente():
    """Respiration en 4 images de 0,2 s : la tête descend d'un pixel, la mouette suit une image plus tard."""
    images = []
    for tete, oiseau in ((0, 0), (1, 0), (1, 1), (0, 1)):
        im = Image.new('RGBA', (N, N))
        for c in ORDRE: im.alpha_composite(dessine((c,)), (0, tete if c == 'tete' else oiseau if c == 'mouette' else 0))
        images.append(im)
    return images


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    dessine().save(os.path.join(d, 'gerard.png'))
    for c in ('cloche', 'maillet'): dessine((c,)).save(os.path.join(d, 'gerard-%s.png' % c))
    os.makedirs(os.path.join(d, 'gerard-pieces'), exist_ok=True)
    for c in ORDRE: dessine((c,)).save(os.path.join(d, 'gerard-pieces', c + '.png'))
    p = Image.new('RGBA', (4 * N, N))
    for i, im in enumerate(attente()): p.paste(im, (i * N, 0))
    p.save(os.path.join(d, 'gerard-attente.png'))
