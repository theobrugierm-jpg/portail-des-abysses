"""Eris, gardienne du Phare des Brumes, sprite de combat 64x64 (validé par Théo le 23/12/2026 ; mêmes codes que Lisa, Elodie, Tobie : outils/sprites-ia/GUIDE-STYLE.md).
Tout est dessiné ici, visage compris.
Construite par couches (lanterne, cheveux, jambes, manteau, ancre, bras, tête) pour pouvoir l'animer ensuite.
Usage : python3 outils/eris/eris.py [dossier, par défaut outils/sprites-ia] -> eris.png, eris-ancre.png et eris-pieces/*.png"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CIRE = R('16263c 294764 3f6c8a 6098b0 a4d0d8')
LAINE = R('5a4652 a08c8a d4c6b4 f4ecdc')
FER = R('24243c 4a4c6c 7c82a4 b0b8d4 eef2ff')
CUIR = R('2c1410 532c20 7e4a30 aa7044 d8a468')
NUIT = R('12131e 23283a 3a4358')
CHEV = R('34141c 642a2a 96452f c46c40 eca468')
CUIRF = R('2c1410 3c2018 532c20 7e4a30 aa7044')
CIREF = R('121e30 1f364e 2f546e 47788e 6098b0')
C = {}
for r, l in ((R('6e3a16 8c4e18 c4822a eab044 fcdc80'), '12345'), (CHEV, 'oabhH'), (R('7a3428 c07050 eaa886 fcdcc0'), 'lmuC'), (R('201420 1f5a5c f8fcfc 58b0a0 9a5038'), 'nTWtr'), (NUIT, 'RSM'), (CIRE, 'vVewi'),
             (R('6e3a16 b8741c f0b838 fce890 fffbe0'), 'BNEPG'), (FER, 'xyzZX'), (CUIR, 'qQjJk'), (LAINE, 'LADF')):
    C.update(zip(l, r))

# Dessins au pixel. Contours plus clairs côté lumière, mailles, plis, mèches libres.
TETE = """
...................
...................
...................
......1111111......
....1123344511.....
...122334455441....
..12332344554541...
..133233445422221..
.12332334422455431.
.12322332245543431.
.12322224554322221.
.12223444322hbahbo.
.1334433221bChbhho.
.1233222hhbCCCbhbo.
.1122hbhaCCCCCabo..
.o11hhbnnnnCCnnno..
.oabhhaunWTCCCWTl..
.oabbhauCTtCCuTtl..
.oabhhauuCCCuCCul..
..obbhbauCCCCCul...
..oabhha.luuuul.ho.
...oabho..lll...o..
"""
MECHES = """
..............oahh
...........oaahhHb
.oo.....oaabhhHhbb
..obaaabbhhHHhbbba
....oobbhhhhbbbaab
.......oabbbbabhba
...ooaabbhhbaabhba
.oabbhhhhbbaabhhbo
oobhoobbbaaobbhbo.
.oo..oboo.oabhbo..
........ooabbho...
.......obbhoo.....
......oboo........
"""
COL = """
..LLLLLLLL..
.LADFDFFDAL.
LADFDAFFDFAL
LAADFDDFFDDL
.LLAAADDAALL
...LLLLLLL..
"""
LANTERNE = """
...xzx...
..x...x..
...xNx...
..BNEPB..
.BNNEEPB.
BBBBBBBBB
.BEPBPEB.
.BPGBGPB.
.BPGBGPB.
.BEPBPEB.
BBBBBBBBB
BNEPEENNB
.BBBBBBB.
"""
MANTEAU = """
............vwwwvLFFALv.......
...........vewwevADFFDAwv.....
...........veewevAFDFFAeev....
...........vVeevQADFFDFLev....
...........vVeevjQDFDFFLVv....
...........vVeevLjQFFDFLVv....
............vVevADjQDFDLVv....
............vVeevADjQFDLv.....
............vVewvADFjQDLv.....
.............vewvLADDjQLv.....
.............qQJjkjJJjQq.......
.............qqQjJjjjQqq.......
............vVewvLAAAvVv......
...........vVeewvSSMSvVev.....
..........vVVeewevSSMSvVev....
.........vVVeewwevSSMSvVeev...
........vVVeVewwievSSSvVVev...
.......vVVeeVeewwevSSS.vVVev..
.....vvVVeevVeewwievSS.vVVev..
...vvVVeeevVVeewwievSS..vVVev.
.vvVVeewevVVeeewwiev....vvVev.
vVeeewwevvVVeeVwwiwev....vVvv.
.vvveevv.vVVeVeewwiev.....vv..
....vv..vVVeevVeewwev.........
.......vVeeev.vVeewwev........
......vVeevv...vVeevv.........
......vvvv......vvv...........
"""
BRAS = """
.vVewv......
.vVewwv.....
vVVewwv.....
vVeewwv.....
vVeevwev....
vVVewwwevv..
.vVVeewwiwF.
.vvVVeewwiFD
..vvVVeveeDA
...vvvVVveDA
.....vvvvvLL
"""
BOTTE = """
.qqqqqqq.
qJkJjjQq.
qQQQQQqq.
.qQjJkq..
.qQjJjq..
..qQJjq..
..qQjkq..
..qQJjqq.
.qQjjJkJq
.qQQjjjjq
.qqqqqqqq
"""
EPAULIERE = """
..xyyyy..
.xyzZXZy.
xyzZXZzzy
xyyzZzEzx
.xxyyyyx.
.xyzZZzy.
.xyyzEyx.
..xxxxx..
"""
ANNEAU = """
..xyyyy..
.xzXZzyy.
xzZxxxyzy
xzx...xzy
xyx...xzy
xyyxxyzyx
.xyyzyyx.
..xxxxx..
"""
MAIN = """
.lllll.
lCCCCCl
lCuCuCu
lCuCuCu
.mumumu
"""
# main du fond : elle serre la verge, doigts enroulés autour, dans le prolongement de l'avant-bras
MAIN_LOIN = """
..llll..
.lCCCCl.
lCCummCl
lCCCCCul
FCCummCl
FFCCCCl.
LFFlll..
"""
SACOCHE = """
.qqqqqq.
qJkJJjQq
qQjJjjQq
qqqqEqqq
qQjjPjQq
.qqqqqq.
"""


def forme(im, pts, r, ton=2, plis=()):
    """Pièce : aplat, zones claires ou sombres (ton, points), puis contour d'un pixel."""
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


def grille(im, x0, y0, g, sombre=None):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch in '. ': continue
            p[x0 + i, y0 + j] = sombre['qQjJk'.index(ch)] if sombre else C[ch]


def ancre(im):
    """Ancre inclinée comme les armes des autres personnages. Repère local : t = largeur, s = le long de la verge (0 = jas)."""
    o = lambda *pts: [(round(50 + .995 * a - .1 * b), round(37 + .1 * a + .995 * b)) for a, b in pts]
    x, y = o((0, -18))[0]; grille(im, x - 4, y - 3, ANNEAU)
    forme(im, o((-11, 11), (-8, 11), (-5, 17), (0, 20), (5, 17), (8, 11), (11, 11), (8, 20), (0, 25), (-8, 20)), FER, 2, [(3, *o((-8, 14), (-4, 19), (0, 21), (4, 19), (8, 13), (5, 19), (0, 22), (-5, 20))), (1, *o((-8, 19), (0, 23), (8, 19)))])
    forme(im, o((-10, 4), (-6, 9), (-5, 13), (-12, 13), (-12, 8)), FER, 2, [(3, *o((-9, 6), (-7, 9), (-7, 11))), (4, *o((-9, 7), (-8, 9))), (1, *o((-11, 8), (-11, 12)))])
    forme(im, o((10, 3), (12, 8), (12, 13), (5, 13), (6, 8)), FER, 2, [(3, *o((9, 5), (7, 9), (6, 12), (10, 12))), (4, *o((9, 6), (7, 11))), (1, *o((11, 7), (11, 12)))])
    forme(im, o((-2, -14), (2, -14), (3, 20), (0, 23), (-3, 20)), FER, 2, [(3, *o((0, -13), (1, -13), (1, 20), (0, 20))), (4, *o((0, -12), (0, -4))), (4, *o((0, 8), (0, 14))), (1, *o((-1, 13), (-1, 20)))])
    forme(im, [(38, 40), (57, 33), (60, 33), (60, 36), (40, 44), (38, 43)], CUIR, 2, [(3, (40, 41), (58, 34)), (4, (42, 41), (46, 39)), (4, (54, 35), (57, 34)), (1, (41, 43), (59, 36))])
    p = im.load()
    for q, c in {(39, 41): 'E', (39, 42): 'N', (40, 41): 'P', (58, 34): 'P', (58, 35): 'N', (59, 34): 'E'}.items(): p[q] = C[c]
    for i in range(5):                                           # ligature : tours de corde serrés autour du jas
        for k, c in enumerate(('LADDL', 'LDFDL', 'AAAAL', 'LDFDL', 'LADFL')[i]): p[48 + i, 35 - i // 2 + k] = C[c]
    for y in (42, 44):                                           # deux tours sur la verge
        for i, c in enumerate('ADFFDL'): p[47 + i, y + (i in (1, 2, 3, 4))] = C[c]
    for x, y in ((46, 54), (47, 55), (55, 49), (48, 56), (51, 28)): p[x, y] = C['r']    # rouille


def couches(im, quoi):
    """Pose les couches demandées, de l'arrière vers l'avant."""
    if 'lanterne' in quoi: grille(im, 11, 31, LANTERNE)
    if 'meches' in quoi: grille(im, 7, 18, MECHES)
    if 'jambes' in quoi:
        membre(im, [(34, 43, 3), (35, 49, 2.7), (34, 54, 2.2)], NUIT); grille(im, 31, 50, BOTTE, CUIRF)
        membre(im, [(29, 43, 3.2), (26, 50, 2.9), (24, 55, 2.3)], NUIT); grille(im, 20, 51, BOTTE)
    if 'bras_loin' in quoi: membre(im, [(37, 32, 2.7), (40, 36, 2.4), (43, 32, 2)], CIREF)
    if 'manteau' in quoi: grille(im, 12, 29, MANTEAU); grille(im, 20, 42, SACOCHE)
    if 'ancre' in quoi:                                          # tenue près du corps : bras courts
        a = Image.new('RGBA', (N, N)); ancre(a); im.alpha_composite(a.crop((4, 0, N, N)))
    if 'mains' in quoi: grille(im, 42, 26, MAIN_LOIN)
    if 'col' in quoi: grille(im, 26, 27, COL)
    if 'bras_pres' in quoi: grille(im, 21, 34, BRAS); grille(im, 20, 29, EPAULIERE); grille(im, 33, 39, MAIN)
    if 'tete' in quoi: grille(im, 21, 7, TETE)
    return im


def attente():
    """Respiration en 4 images de 0,2 s : la tête, le col et la lanterne descendent d'un pixel, les mèches suivent une image plus tard."""
    images = []
    for tete, meche in ((0, 0), (1, 0), (1, 1), (0, 1)):
        im = Image.new('RGBA', (N, N))
        for c in ORDRE:
            k = dessine((c,)); im.alpha_composite(k, (0, meche if c == 'meches' else tete if c in ('lanterne', 'col', 'tete') else 0))
        images.append(im)
    return images


ORDRE = ('lanterne', 'meches', 'jambes', 'bras_loin', 'manteau', 'ancre', 'mains', 'col', 'bras_pres', 'tete')
def dessine(quoi=ORDRE): return couches(Image.new('RGBA', (N, N)), quoi)


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    dessine().save(os.path.join(d, 'eris.png')); dessine(('ancre',)).save(os.path.join(d, 'eris-ancre.png'))
    os.makedirs(os.path.join(d, 'eris-pieces'), exist_ok=True)
    for c in ORDRE: dessine((c,)).save(os.path.join(d, 'eris-pieces', c + '.png'))
    p = Image.new('RGBA', (4 * N, N))
    for i, im in enumerate(attente()): p.paste(im, (i * N, 0))
    p.save(os.path.join(d, 'eris-attente.png'))
