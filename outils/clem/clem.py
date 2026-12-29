"""Clem, de la famille de Lisa, de Roc-aux-Cerfs, qui chasse et qui soigne. Sprite 64x64 tourné vers la droite.
Même méthode que les villageois (couches, têtes et mains au pixel), corps plus élancé pour aller avec Lisa.
Usage : python3 clem.py dossier -> clem.png et clem-attente.png (16 images : quatre respirations, un clignement)"""
import os, sys
from PIL import Image, ImageChops
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', 'villageois'), os.path.join(ICI, '..', 'gerard')]
import villageois as V
from villageois import forme, membre, R, N, POING, REPOS, LIN, CUIR, SOMBRE, ARDOISE, OCRE, MOUSSE, VIN, BLEU
CHEVEUX = R('231310 45261a 704228 9c6638 cc9854')
LAINE = R('2c2a30 55504e 857c72 b4a994 dccfb4')
SAPIN = R('122420 1f3e36 31604e 4c826a 80aa8c')
MOUTON = R('5c4838 94785a c4ab88 e8d8bc fcf4e0')
V.BASE['a'] = R('b07a2c')[0]
OMBRE = R('17141c 2c2630 443a42 5c5058 746870')
grille = V.grille
BOTTE = """
.1111...
.13321..
.12221..
.134321.
.1233431
.1111111
"""
MAIN = """
.ll.
lpCl
lCCl
lCul
.ll.
"""
def tete(im, x, y, g): grille(im, x, y, g, t=CHEVEUX)
def cou(im, x, y): forme(im, [(x, y), (x + 4, y), (x + 4, y + 5), (x, y + 5)], V.PEAU, 1)
def jambes(im, r, b=CUIR):
    membre(im, [(33, 44, 2.3), (35, 50, 2.1), (35, 57, 1.8)], r); membre(im, [(28, 44, 2.4), (27, 50, 2.2), (26, 57, 1.9)], r)
    grille(im, 32, 55, BOTTE, t=b); grille(im, 23, 57, BOTTE, t=b)
def trait(im, a, b, c):
    n = max(abs(b[0] - a[0]), abs(b[1] - a[1]))
    for i in range(n + 1): im.putpixel((round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)), c)


TETE_M = """
......1111.1....
....11234211....
..112344543311..
.12234554332221.
.123454433232331
1234443221321221
12343321321C1231
1243321231CCC121
12343213lCCCCC21
1234321lCnnnCnn1
1332321lCCnWCCn1
1243231uCCnaCCa1
1234321uCCCCCCul
12343211muCCCCu.
.1233211lmuuCCl.
.124321311mmml..
.123212321lll...
..12312431ml....
..11.12321ml....
......131.......
"""
FOURRURE = """
....1111.1111....
.111234312343111.
12342344234423431
.123443234432344 1
12344234423443231
.112332234233221.
...111211211211..
"""
CAPE_BORD = R('6a4a24 a87c38 dcb868 f4e4b0')


def _genou(h, f, avance):
    """Genou entre la hanche et la cheville, plié vers l'avant."""
    dx, dy = f[0] - h[0], f[1] - h[1]; d = max(.1, (dx * dx + dy * dy) ** .5); plie = max(0, 13.4 ** 2 - d * d) ** .5 / 2; return (h[0] + f[0]) / 2 + dy / d * plie * avance, (h[1] + f[1]) / 2 - dx / d * plie * avance


PANIER = """
......111......
....1133311....
...13311.331...
..131.....131..
.131.......131.
131111111111131
124343434343421
134343434343431
.1232323232321.
.1343434343431.
.1232323232321.
..12321232121..
...111111111...
"""
OSIER = R('2c1a12 6a4426 a07038 c89c54 ecd08c')
def panier(plein=True):
    """Panier d'osier, 15 x 17 : des plantes et des fleurs blanches en dépassent."""
    im = Image.new('RGBA', (N, N)); grille(im, 0, 4, PANIER, t=OSIER); p = im.load()
    if plein:
        for x, h, c in ((2, 4, 1), (3, 6, 2), (5, 5, 3), (6, 7, 2), (8, 6, 1), (9, 7, 3), (11, 5, 2), (12, 4, 3)):
            for j in range(h): p[x + (j > 3) * (1 if x > 7 else -1), 9 - j] = MOUSSE[c if j % 3 else min(4, c + 1)]
        for x, y in ((2, 5), (5, 3), (9, 2), (12, 5), (7, 6)): fleur(p, x, y)
        for x in range(1, 14): p[x, 9] = MOUSSE[1 + x % 3]
    return im.crop((0, 0, 15, 17))
def fleur(p, x, y, petite=False):
    """Fleur blanche au cœur jaune, trois pixels."""
    b, o, j = R('fffaf0 c8c4d8 f0c840')
    for i, k, c in ((0, 0, j), (-1, 0, b), (1, 0, b), (0, -1, b), (0, 1, o)):
        if not (petite and k): p[x + i, y + k] = c


MARCHE = [((40, 1, 0), (24, 0, 1)), ((37, 0, 1), (23, 3, 1)), ((33, 0, 0), (28, 5, 0)), ((29, 0, 0), (34, 4, 0)), ((25, 0, 1), (39, 1, 0)), ((23, 3, 1), (37, 0, 1)), ((28, 5, 0), (32, 0, 0)), ((35, 4, 0), (28, 0, 0))]
_M = dict(bras='panier', baton=(0, 0), tete=(0, 0))
POSES = {**{f'marche{k}': dict(_M, pieds=(a, b), bas=a[2], baton=(1 if k % 4 < 2 else 0, -3 - (k % 4 in (2, 3))), vent=k % 3) for k, (a, b) in enumerate(MARCHE)},
    'freine': dict(_M, pieds=((40, 0, 0), (25, 0, 0)), bas=1, vent=2, baton=(0, 0), tete=(1, 1)), 'fige': dict(_M, pieds=((38, 0, 0), (26, 0, 0)), bas=0, vent=1), 'effroi': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=1, vent=2, bras='ouvre', baton=(0, 0), tete=(-1, 0), yeux='grand'),
    'tend': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=0, vent=1, bras='tend', baton=(0, 0), tete=(0, 0), yeux='grand'), 'tend1': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=1, vent=2, bras='tend', baton=(0, 0), tete=(0, 0), yeux='grand'),
    'baisse': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=0, vent=1, bras='baisse', baton=(0, 0), tete=(0, 0)), 'baisse1': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=1, vent=2, bras='baisse', baton=(0, 0), tete=(0, 0)), 'baisse2': dict(pieds=((38, 0, 0), (25, 0, 0)), bas=1, vent=0, bras='baisse', baton=(0, 0), tete=(0, 0), yeux='clos')}
POSES.update({'mains0': dict(pieds=((38, 0, 0), (26, 0, 0)), bas=0, vent=1, bras='offre', baton=None, tete=(0, 0)), 'mains1': dict(pieds=((38, 0, 0), (26, 0, 0)), bas=1, vent=2, bras='offre', baton=None, tete=(0, 0)),
    'mains2': dict(pieds=((38, 0, 0), (26, 0, 0)), bas=0, vent=1, bras='offre', baton=None, tete=(0, 1), yeux='clos'), 'mains3': dict(pieds=((38, 0, 0), (26, 0, 0)), bas=1, vent=2, bras='offre', baton=None, tete=(0, 1), yeux='clos'),
    'assis0': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='genou', vent=1), 'assis1': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='genou', vent=2), 'assis2': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='genou', vent=1, yeux='clos'), 'trie0': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='trie0', vent=1, tete=(0, 1)), 'trie1': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='trie1', vent=2, tete=(0, 1)), 'soigne0': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='soigne0', vent=1, tete=(1, 1)), 'soigne1': dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None, bras='soigne1', vent=2, tete=(1, 1))})
_as = dict(assis=1, pieds=((38, 0, 0), (26, 0, 0)), bas=0, baton=None)
POSES.update({'manche0': dict(_as, bras='manche0', vent=1, tete=(0, 1)), 'manche1': dict(_as, bras='manche1', vent=2, tete=(0, 1)), 'manche2': dict(_as, bras='manche1', vent=1, tete=(0, 1), yeux='clos'), 'montre0': dict(_as, bras='montre', vent=1), 'montre1': dict(_as, bras='montre', vent=2), 'montre2': dict(_as, bras='montre', vent=1, yeux='clos')})
PAUME = """
.l.l.
lClCl
lCCCl
ulCCl
.lll.
"""


def bras_pres(im, quoi):
    """Le bras proche sort de la cape : sous le panier, qui s'ouvre et lâche, tendu paume ouverte, ou qui retombe."""
    if quoi in ('offre', 'genou', 'trie0', 'trie1', 'soigne0', 'soigne1', 'manche0', 'manche1', 'montre'):       # les deux mains devant : offertes, sur les genoux, qui trient des fleurs, qui serrent un linge
        (c1, m1), (c2, m2) = {'offre': (((40, 38), (47, 34)), ((33, 39), (42, 37))), 'genou': (((40, 37), (44, 38)), ((31, 40), (39, 41))), 'trie0': (((40, 37), (45, 38)), ((32, 40), (40, 39))), 'trie1': (((40, 37), (44, 35)), ((32, 40), (40, 39))), 'soigne0': (((42, 35), (49, 32)), ((34, 38), (43, 36))), 'soigne1': (((42, 35), (49, 34)), ((34, 38), (43, 34))), 'manche0': (((40, 37), (46, 39)), ((32, 40), (41, 37))), 'manche1': (((40, 37), (46, 39)), ((33, 40), (43, 38))), 'montre': (((41, 35), (49, 33)), ((31, 40), (39, 41)))}[quoi]
        for e, c, m, r1 in (((36, 31), c1, m1, LAINE), ((28, 31), c2, m2, SAPIN)): membre(im, [(*e, 2.4), (*c, 2.1)], r1); membre(im, [(*c, 2.1), (c[0] + (m[0] - c[0]) * .8, c[1] + (m[1] - c[1]) * .8, 1.7)], CUIR); grille(im, m[0] - 1, m[1] - 2, PAUME if quoi == 'offre' or (quoi == 'montre' and m is m1) else MAIN, t=LIN)
        if quoi[:4] == 'trie': p = im.load(); x, y = m1; [p.__setitem__((x + 1, y - 2 - j), MOUSSE[2 + j % 2]) for j in range(4)]; fleur(p, x + 1, y - 7)
        return
    if quoi == 'panier': im.alpha_composite(panier(), (25, 29))
    c, m = {'panier': ((27, 40), (35, 44)), 'ouvre': ((31, 38), (39, 38)), 'tend': ((34, 36), (42, 32)), 'baisse': ((29, 39), (34, 44))}[quoi]
    membre(im, [(28, 31, 2.6), (*c, 2.2)], SAPIN); membre(im, [(*c, 2.2), (c[0] + (m[0] - c[0]) * .8, c[1] + (m[1] - c[1]) * .8, 1.8)], CUIR); grille(im, m[0] - 1, m[1] - 2, PAUME if quoi in ('ouvre', 'tend') else MAIN, t=LIN)


def clem(n=0, pose=None):
    """Clem, le montagnard (choisi par Théo le 28/12/2026) : cape brodée fermée par une broche en bois de cerf, visage sans barbe
    (personnage non genré, Théo), besace d'herbes, fourreau vide (il a laissé son couteau au camp), bandes aux jambes, bâton sculpté."""
    q = POSES[pose] if pose else None; ferme, n = (n % 16 == 11, n % 4) if not q else (q.get('yeux') == 'clos', q['vent'] + 1); leve = n in (1, 2) and not q; im = Image.new('RGBA', (N, N)); p = im.load()
    # pan arrière de la cape
    forme(im, [(26, 26), (35, 26), (38, 40), (36, 53), (20, 56), (20, 40)], SAPIN, 1, [(0, (29, 30), (33, 30), (34, 52), (27, 53))])
    # jambes : culotte sombre, bandes de laine croisées, bottes à revers de mouton
    F1, F2 = (32, 55), (23, 57)
    if not q: jambes(im, OMBRE)
    else:
        F1, F2 = (q['pieds'][0][0] - 3, 55 - q['pieds'][0][1]), (q['pieds'][1][0] - 3, 57 - q['pieds'][1][1])
        for h, f, e in (((33, 43), F1, 2.2), ((28, 43), F2, 2.3)): k = (f[0] + 3.4, f[1] + 1.5); g = _genou(h, k, 1); membre(im, [(*h, e), (*g, e - .2), (*k, e - .5)], OMBRE); grille(im, *f, BOTTE, t=CUIR)
    for x0, y0 in ((F2[0] + 2, F2[1] - 7), (F1[0] + 1, F1[1] - 6)):
        for y in range(y0, y0 + 7):
            for x in range(x0 - 1, x0 + 6):
                if p[x, y][3] and p[x, y] in OMBRE and p[x, y] != OMBRE[0]: p[x, y] = LAINE[1 + ((x + y) % 3 != 0) + ((x - y) % 5 == 0)]
    grille(im, *F1, BOTTE, t=CUIR); grille(im, *F2, BOTTE, t=CUIR)
    for x0, y0 in ((F1[0], F1[1] - 1), (F2[0], F2[1] - 1)): grille(im, x0, y0, ".12121.\n1343431", t=MOUTON)
    for x, y in ((F1[0] + 3, F1[1] + 3), (F2[0] + 3, F2[1] + 3)): p[x, y] = CUIR[4]
    # tunique de laine : col lacé, plis, ourlet brodé
    forme(im, [(27, 26), (36, 26), (38, 30), (37, 41), (39, 49), (25, 49), (26, 38)], LAINE, 2,
          [(3, (35, 29), (36, 40), (37, 47), (35, 47), (34, 35)), (1, (27, 33), (30, 33), (30, 48), (26, 48)), (1, (33, 43), (33, 48)), (4, (36, 31), (36, 36)), (3, (31, 44), (31, 48))])
    for y, c in ((29, 3), (31, 2), (33, 3)): p[33, y] = p[35, y] = CUIR[1]; p[34, y] = CUIR[c + 1]
    for y in range(28, 35): p[34, y] = LAINE[0] if y % 2 == 0 else p[34, y]
    for x in range(26, 38): p[x, 47] = VIN[2 if x % 3 else 4]; p[x, 48] = CAPE_BORD[1 if x % 3 else 3]
    # ceinture, boucle, fourreau vide, besace d'où sortent des herbes
    for x in range(26, 38): p[x, 39] = CUIR[3 if x > 31 else 2]; p[x, 40] = CUIR[1]; p[x, 41] = CUIR[0]
    for x, y, c in ((33, 39, 4), (34, 39, 3), (33, 40, 3), (34, 40, 1), (33, 38, 2), (34, 38, 2)): p[x, y] = OCRE[c]
    grille(im, 36, 40, ".11.\n1431\n1321\n1321\n.121\n..1.", t=CUIR)
    trait(im, (30, 43), (29, 37), MOUSSE[2]); trait(im, (32, 43), (32, 38), MOUSSE[3]); trait(im, (28, 43), (27, 39), MOUSSE[1])
    for x, y, c in ((28, 37, 4), (30, 38, 3), (33, 39, 4), (31, 40, 4), (26, 39, 3)): p[x, y] = MOUSSE[c]
    p[32, 37] = R('f4e8f0')[0]; p[33, 38] = R('d8a0c0')[0]; p[29, 36] = R('f4d868')[0]
    grille(im, 27, 41, ".111111.\n13444431\n12333321\n11144111\n12233221\n12222221\n.111111.", t=CUIR)
    corps, im = im, Image.new('RGBA', (N, N)); p = im.load()
    # bâton : branche écorcée, nœuds, poignée de cuir, ruban rouge et bouquet qui sèche
    B = R('2c1c18 6a4830 94704c b8956a dcbc90')
    for y in range(16, 63):
        x = 43 + (22 < y < 34); prise = 27 < y < 36; c = CUIR if prise else B; noeud = y in (18, 41, 52)
        p[x, y] = c[2 if y % 9 < 5 else 1]; p[x + 1, y] = c[3 if y % 13 else 4]; p[x + 2, y] = c[0]
        if noeud: p[x - 1, y] = B[1]; p[x, y] = B[0]; p[x + 1, y] = B[1]; p[x + 1, y - 1] = B[4]
        if prise: p[x, y] = c[1 + y % 2]; p[x + 1, y] = c[3 if y % 2 else 1]
    grille(im, 40, 10, "...111..\n.114441.\n1344331.\n131.1231\n131..131\n.1.1341.\n..1341..", t=R('2c1c18 6a4830 94704c c09c70 e4c89c'))
    for y in (22, 23, 24): trait(im, (43, y), (47, y), VIN[(3, 2, 1)[y - 22]])
    v = (0, 0, 1, 1)[n]; trait(im, (47, 25), (49 + v, 32), VIN[3]); trait(im, (48, 25), (50 + v, 30 - v), VIN[2]); p[49 + v, 33] = VIN[1]
    for x, y, c in ((47, 26, 1), (47, 28, 2), (46, 27, 2)): p[x, y] = MOUSSE[c]
    baton, im = im, Image.new('RGBA', (N, N)); p = im.load()
    # bras avant : manche de laine, brassard de cuir lacé, main sur la poignée
    if not q or q.get('baton'):
        membre(im, [(36, 30, 2.1), (38, 35, 1.9)], LAINE); membre(im, [(38, 35, 1.9), (41, 32, 1.6)], CUIR); p[39, 34] = CUIR[4]; p[40, 33] = LIN[3]; p[39, 33] = CUIR[3]
        grille(im, 41, 29, MAIN); p[45, 31] = V.PEAU[0]
    # cape : grands plis, galon brodé, bord usé
    forme(im, [(25, 26), (33, 26), (32, 32), (29, 40), (29, 54), (22, 57), (16, 57), (18, 44), (21, 32)], SAPIN, 2,
          [(3, (27, 29), (31, 29), (28, 37), (26, 50), (24, 50), (25, 36)), (4, (28, 30), (26, 38)), (4, (25, 42), (24, 48)), (1, (20, 41), (22, 37), (21, 55), (18, 55)), (1, (25, 44), (23, 55)), (3, (22, 36), (20, 46)), (0, (19, 48), (18, 54)), (1, (27, 41), (27, 53))])
    for x in range(17, 29):
        y = 55 - (x - 17) // 7
        if p[x, y][3]: p[x, y] = CAPE_BORD[2 if x % 4 else 3]; p[x, y - 1] = CAPE_BORD[0 if x % 4 else 2]; p[x, y - 2] = CAPE_BORD[1] if x % 4 == 0 else p[x, y - 2]
    for y in range(31, 53):                                 # galon le long du bord ouvert
        x = round(31.6 - 3 * min(1, max(0, y - 32) / 8)); p[x, y] = CAPE_BORD[0]; p[x - 1, y] = CAPE_BORD[2 if y % 3 else 3]
    # col de mouton et broche en ramure de cerf
    grille(im, 22, 23, FOURRURE.replace(' ', ''), t=MOUTON)
    grille(im, 23, 7, TETE_M, t=CHEVEUX)
    grille(im, 30, 27, "1.111.1\n1414141\n.14441.\n..141..\n...1...", t=[CUIR[0]] + [CAPE_BORD[3]] * 4); p[33, 29] = OCRE[3]
    for x, y in ((25, 21), (26, 21), (25, 22), (26, 22)): p[x, y] = VIN[3 if y == 21 else 2]                                        # un fil rouge dans les cheveux, comme sur le bâton
    if q and q.get('yeux') == 'grand':                      # les yeux s'agrandissent : du blanc au-dessus et au-dessous de l'iris
        for x in (32, 33, 34, 36, 37): p[x, 15] = V.BASE['n']
        for x, y, c in ((32, 16, 'C'), (33, 16, 'n'), (34, 16, 'W'), (36, 16, 'n'), (37, 16, 'W'), (34, 17, 'a'), (37, 17, 'a'), (33, 18, 'n'), (34, 18, 'W')): p[x, y] = V.BASE[c]
    if ferme:                                               # les paupières se ferment : les deux yeux entiers, cils compris, deviennent un trait plus bas
        for x in (32, 33, 34, 36, 37):
            p[x, 16] = p[x, 17] = V.PEAU[3]; p[x, 18] = V.BASE['n']
    if n in (2, 3):                                         # le bas de la cape suit le vent, un pixel
        for y in range(50, 58):
            for x in range(14, 25): p[x, y] = p[x + 1, y]
    r = Image.new('RGBA', (N, N))
    if q and q.get('assis'):                                # assis par terre : le buste descend, les genoux remontent, la cape s'étale
        v = q['vent'] - 1; tx, ty = q.get('tete', (0, 0)); d = 14; haut = Image.new('RGBA', (N, N)); haut.paste(corps.crop((0, 0, N, 45)), (0, 0)); r.alpha_composite(ImageChops.offset(haut, 0, d + v), (0, 0))
        for h, g, f, e in (((34, 57), (42, 50), (45, 59), 2.2), ((31, 58), (39, 52), (41, 60), 2.4)): membre(r, [(*h, e), (*g, e), (f[0] - 1, f[1] - 1, 1.8)], OMBRE); grille(r, f[0] - 3, f[1] - 3, BOTTE, t=CUIR); grille(r, f[0] - 3, f[1] - 4, ".12121.\n1343431", t=MOUTON)
        c = Image.new('RGBA', (N, N)); bas = im.crop((0, 41, N, 58)).resize((N, 9), 0); buste = im.crop((0, 0, N, 42)); c.paste(buste, (0, 0)); z = Image.new('RGBA', (N, N)); z.paste(bas, (0, 41 + d)); t = Image.new('RGBA', (N, N)); t.paste(c.crop((0, 0, N, 24)), (0, 0)); c.paste((0, 0, 0, 0), (0, 0, N, 23))
        r.alpha_composite(z); r.alpha_composite(ImageChops.offset(c, 0, d + v)); b = Image.new('RGBA', (N, N)); bras_pres(b, q['bras']); r.alpha_composite(ImageChops.offset(b, 0, d + v)); r.alpha_composite(ImageChops.offset(t, tx, ty + d + v)); return r
    if q:
        bras_pres(im, q['bras']); b = q['bas']; bx, by = q['baton'] or (0, 0)
        jb, ht = corps.crop((0, 44, N, N)), corps.crop((0, 0, N, 49)); ht2 = Image.new('RGBA', (N, N)); ht2.paste(ht, (0, 0)); jb2 = Image.new('RGBA', (N, N)); jb2.paste(jb, (0, 44))
        r.alpha_composite(jb2)
        for c, d in ((ht2, (0, b)), (baton, (bx, by)), (im, (0, b))):
            if c is baton and not q['baton']: continue
            if c is im and q['tete'] != (0, 0):             # la tête seule bouge : tout ce qui est au-dessus du col
                t = im.crop((0, 0, N, 24)); reste = im.copy(); reste.paste((0, 0, 0, 0), (0, 0, N, 23)); tx, ty = q['tete']; r.alpha_composite(ImageChops.offset(reste, 0, b)); v = Image.new('RGBA', (N, N)); v.paste(t, (tx, ty + b)); r.alpha_composite(v); continue
            r.alpha_composite(ImageChops.offset(c, *d))
        return r
    for c in (corps, baton, im):                            # la respiration : le buste monte d'un pixel, le bâton et les pieds ne bougent pas
        if leve and c is not baton: h = c.crop((0, 0, N, 41)); b = c.crop((0, 40, N, N)); c = Image.new('RGBA', (N, N)); c.paste(b, (0, 40)); c.alpha_composite(h, (0, 0), (0, 1)); 
        r.alpha_composite(c)
    return r


if __name__ == '__main__':
    clem().save(f'{sys.argv[1]}/clem.png'); a = Image.new('RGBA', (16 * N, N))
    for n in range(16): a.paste(clem(n), (n * N, 0))
    a.save(f'{sys.argv[1]}/clem-attente.png')
