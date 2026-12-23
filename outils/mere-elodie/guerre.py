"""Christine, la mère d'Elodie, version évoluée : son ancien équipement de guerre et sa masse à deux mains (sprite 96x96, même échelle que la base).
Villageoise engagée, soldat du peuple (Théo, 23/12/2026) : gambison matelassé, plastron de fer simple, une seule épaulière, ni or ni cape.
Rien n'a servi depuis longtemps : rouille, bosse, toile passée, pièce recousue, bronze terni.
Tête, natte, pantalon et bottes : ceux de la version de base (mere_elodie.py).
Usage : python3 outils/mere-elodie/guerre.py [dossier]   (par défaut : outils/sprites-ia)
        -> mere-elodie-guerre.png, mere-elodie-masse.png (objet 64x64)"""
import math, os, sys
from PIL import Image
import mere_elodie as M
hx, forme, membre, grille = M.hx, M.forme, M.membre, M.grille
N = 96
ACIER = [hx(c) for c in ('1f1d21', '413f43', '666364', '8d8983', 'b6b1a6')]     # fer terne, jamais poli
NOIR = [hx(c) for c in ('17161a', '29272b', '3b393c', '514e4f', '6c6866')]
OR = [hx(c) for c in ('2e1e10', '574024', '826638', 'a68c50', 'c8b47c')]           # bronze terni
GAMBISON = [hx(c) for c in ('2f281c', '5b5038', '857853', 'a99b70', 'c9bd94')]     # toile matelassée passée
ROUILLE = [hx(c) for c in ('5a2814', '94502a')]
C = {'l': hx('8a4030'), 'm': hx('b86a4c'), 'u': hx('d98c68'), 'd': hx('f0bc94'), 'c': hx('f8d2ae')}                 # mains nues
VERDET = hx('5f8f78')                                                             # vert-de-gris
VERT, CUIR = M.VERT, M.BOTTE


def masse(im, x0, y0, manche, e=1.0, ep=1.6):
    """Masse à deux têtes de frappe, à 45°, manche vers le bas à gauche. (x0, y0) = milieu de la tête ; e = échelle de la tête.
    u = le long du manche (vers le haut à droite), v = en travers (vers le bas à droite)."""
    p = im.load(); T, r2 = im.width, math.sqrt(2); f = {}
    for x in range(T):
        for y in range(T):
            dx, dy = x - x0, y - y0; u, v = (dx - dy) / r2 / e, (dx + dy) / r2 / e; a = abs(v); w = v * e; c = None
            if a <= 8.6 and abs(u) <= 6.6:                                             # corps d'acier sombre, cadre d'or
                c = NOIR[3] if u > 3 else NOIR[2] if u > -3 else NOIR[1]
                if abs(u) > 5.2: c = OR[3] if u > 0 else OR[1]
                if a > 7.4: c = OR[3] if v < 0 else OR[2]
                if a < 7 and abs(abs(u) - a * .72) < .75: c = OR[3] if u > 0 else OR[2]     # croisillon
            elif 8.6 < a <= 9.9 and abs(u) <= 5: c = NOIR[2] if u > 0 else NOIR[0]        # gorge sombre
            elif 9.9 < a <= 15 and abs(u) <= 8 - max(0, a - 14) * 1.2:                   # têtes de frappe : deux blocs épais, pas des lames
                c = ACIER[4] if u > 6.4 else ACIER[3] if u > 1.5 else ACIER[2] if u > -4.5 else ACIER[1]
                if 11.6 < a <= 12.6: c = NOIR[1] if u < 1.5 else NOIR[3]                      # rainure qui cercle le bloc
                if a > 14: c = ACIER[4] if u > -2 else ACIER[3]
            elif 6.6 < u <= 10 and a <= 3 - (u - 6.6) * .8: c = OR[4] if v < 0 else OR[3]   # pointe
            elif -11.5 <= u < -6.6 and a <= 3.4 - (-6.6 - u) * .22:                       # douille d'or
                c = OR[3] if v < -.5 else OR[2] if v < 1.4 else OR[1]
                if abs(u + 9) < .7: c = OR[1]
            if c is None and u * e < -11 * e and u * e > -manche and abs(w) <= ep:       # manche : cuir en spirale, deux viroles, pommeau
                k = (-u * e - 11 * e) / (manche - 11 * e)
                c = M.CUIR[1] if w > .6 else M.CUIR[3 if int(-u * e + w) % 5 < 3 else 2]
                if .45 < k < .55 or k > .86: c = ACIER[1] if w > .6 else ACIER[3]
            t = -u * e - manche
            if 0 <= t <= 2.8 * ep and abs(w) <= ep + (t * .8 if t < ep else ep * .9 - (t - ep) * .7): c = OR[3] if w < 0 else OR[1] if w > 1.4 else OR[2]
            if a * a + u * u < 7.5: c = VERT[4] if u > .8 and v < .6 else VERT[3] if u > -1 else VERT[2]      # émail vert au centre
            elif a * a + u * u < 14: c = OR[4] if u > 1 else OR[2]
            if c: f[x, y] = c
    for (x, y), c in list(f.items()):                                                   # contour coloré, d'un pixel, à l'extérieur
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if q not in f and 0 <= q[0] < T and 0 <= q[1] < T: p[q] = OR[0] if c in OR else CUIR[0] if c in M.CUIR else ACIER[0]
    for i, (q, c) in enumerate(sorted(f.items())):                                     # rouille et vert-de-gris, en petits paquets
        a, b = q[0] - x0, q[1] - y0; k = (a // 2 * 7 + b // 2 * 13) % 23
        if c in ACIER[1:4] and k in (3, 4): c = ROUILLE[k - 3]
        elif c in OR[1:3] and k == 5 and a > -20: c = VERDET
        p[q] = c


# Dessiné au pixel. 0-4 : fer ; r R : rouille ; q Q w W x : gambison ; k K j : cuir ; G H : pièce de tissu vert
BUSTE = """
...qQwWWWWWxxq....
..qQwKjWWWWKjxxq..
.qQwwKj22233KjWxq.
.qQw01122233340Wq.
.qQ0112223333440q.
..q011rR22333440q.
..q01rRr22333340q.
..q0112221233340q.
..qq01122113330qq.
...qQ011222330Wq..
...qQ011222330Wq..
...qQ00r122300xq..
....qQ0000000xq...
....qQwWQWWQWxq...
....qQwWQWWQWxq...
...kKKKKKKKKKKKk..
...kKjjj343jjjKk..
...kkkkk141kkkkk..
...qQwWQwWWQWWxq..
..qQwWQwwWWQWWWxq.
..qQwWQwwWWQWWWxq.
..qQwWQwwWWQWWWxq.
.qQwwQwwwWWWQWWWxq
.qQwwQwwwWWWGHGHxq
.qQwwQwwwWWWHHHGxq
.qQwwQwwwWWWGHHHxq
.qQQwQwwwwWWQWWwxq
.qQQwwQwwwWWWQWwxq
.qQqQwwQwwwWWqWwqq
..q.qQQq.qQwWq.qq.
.....qq...qqq.....
"""
JAMBIERE = """
.00000.
0122330
kKjjjKk
0112330
01r2330
0rR2230
.011230
kKjjjKk
.01120.
..000..
"""
EPAULIERE = """
..00000...
.0122230..
012233330.
0112233340
01r2223330
0rRr222330
0111r22110
.00000000.
.012r2330.
..000000..
"""


def pixels(im, x0, y0, g, r):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch not in '. ': p[x0 + i, y0 + j] = r[ch]


# main avant, vue de dos : le poignet sort du brassard, les doigts basculent par-dessus le manche (fentes verticales, donc continues)
MAIN_DOS = """
.ddd...
lddccl.
ludddcl
lcmcmcl
lcmcmul
.lumul.
..lll..
"""
# main du fond : elle vient de dessous, les doigts s'enroulent vers nous (fentes horizontales), bouts à gauche
MAIN_DOIGTS = """
...lll.
..lccdl
..lmmul
.lccddl
.lmmmul
lccdddl
.luuul.
..lll..
"""


def adoucir(im):
    """Traits intérieurs plus clairs que le contour : seules les limites de la silhouette restent sombres."""
    p = im.load(); src = im.copy().load()
    for x in range(1, N - 1):
        for y in range(1, N - 1):
            if src[x, y] in (ACIER[0], GAMBISON[0]) and all(src[q][3] for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))): p[x, y] = hx('322f33' if src[x, y] == ACIER[0] else '40382a')


def matelas(im, xa, ya, xb, yb, l):
    """Coutures du gambison en travers d'une manche."""
    p = im.load(); n = int(math.hypot(xb - xa, yb - ya)); ux, uy = (xb - xa) / n, (yb - ya) / n
    for d in range(1, n, 3):
        for k in range(-l, l + 1):
            q = round(xa + ux * d - uy * k), round(ya + uy * d + ux * k)
            if p[q] in GAMBISON[1:]: p[q] = GAMBISON[max(1, GAMBISON.index(p[q]) - 1)]


def dessine():
    im = Image.new('RGBA', (N, N))
    r = dict(zip('01234', ACIER)) | dict(zip('qQwWx', GAMBISON)) | dict(zip('rR', ROUILLE)) | {'k': CUIR[0], 'K': CUIR[2], 'j': CUIR[3], 'G': VERT[1], 'H': VERT[2]}
    # pantalon et bottes de la version de base ; une seule jambière de fer, bouclée sur la jambe avant
    M.N = 64; bas = Image.new('RGBA', (64, 64))
    membre(bas, [(38, 38, 4.4), (42, 46, 3.9), (42, 50, 2.6)], M.TOILE); membre(bas, [(30, 38, 4.4), (28, 46, 3.9), (28, 50, 3)], M.TOILE); M.bottes(bas)
    im.alpha_composite(bas, (14, 30)); M.N = N; p = im.load()
    pixels(im, 53, 76, JAMBIERE, r)
    # bras du fond : manche matelassée ; buste ; masse ; avant-bras de cuir et main nue
    membre(im, [(58, 54, 3.7), (63, 62, 3.4)], GAMBISON); matelas(im, 58, 52, 63, 63, 4)
    pixels(im, 41, 48, BUSTE, r)
    masse(im, 79, 41, 55, .72, 1.1)
    membre(im, [(66, 64, 3.3), (67, 58, 2.4)], CUIR)
    for x, y in ((65, 61), (66, 61), (67, 62), (68, 62), (64, 64), (65, 64), (66, 65), (67, 65)): p[x, y] = GAMBISON[3]
    pixels(im, 63, 50, MAIN_DOIGTS, C)
    # bras de devant
    membre(im, [(38, 54, 3.4), (38, 61, 3.2)], GAMBISON); matelas(im, 38, 53, 38, 63, 4)
    membre(im, [(39, 64, 3), (44, 70, 2.4)], CUIR)
    for x, y in ((39, 66), (40, 65), (41, 64), (41, 69), (42, 68), (43, 67)): p[x, y] = GAMBISON[3]     # deux lanières qui ferment le brassard
    pixels(im, 44, 70, MAIN_DOS, C)
    pixels(im, 33, 48, EPAULIERE, r)
    adoucir(im)
    forme(im, [(44, 48), (54, 48), (55, 51), (50, 54), (45, 52)], VERT, 2, [(3, (47, 50), (53, 50), (50, 52))])
    grille(im, 39, 32, M.TETE); grille(im, 40, 47, M.NATTE)
    return im


def pieces():
    """Les pièces réutilisables de l'équipement, chacune sur son calque."""
    r = dict(zip('01234', ACIER)) | dict(zip('qQwWx', GAMBISON)) | dict(zip('rR', ROUILLE)) | {'k': CUIR[0], 'K': CUIR[2], 'j': CUIR[3], 'G': VERT[1], 'H': VERT[2]}
    P = {}
    for nom, g, pal in (('plastron', BUSTE, r), ('epauliere', EPAULIERE, r), ('jambiere', JAMBIERE, r), ('main-dos', MAIN_DOS, C), ('main-doigts', MAIN_DOIGTS, C)):
        P[nom] = Image.new('RGBA', (N, N)); pixels(P[nom], 30, 30, g, pal)
    im = P['bras'] = Image.new('RGBA', (N, N)); p = im.load()
    membre(im, [(38, 54, 3.4), (38, 61, 3.2)], GAMBISON); matelas(im, 38, 53, 38, 63, 4)
    membre(im, [(39, 64, 3), (44, 70, 2.4)], CUIR)
    for q in ((39, 66), (40, 65), (41, 64), (41, 69), (42, 68), (43, 67)): p[q] = GAMBISON[3]
    pixels(im, 44, 70, MAIN_DOS, C); adoucir(im)
    return P


def objet():
    im = Image.new('RGBA', (64, 64)); masse(im, 44, 19, 49, 1.1); return im


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else M.SPR
    dessine().save(os.path.join(d, 'mere-elodie-guerre.png')); objet().save(os.path.join(d, 'mere-elodie-masse.png'))
    os.makedirs(os.path.join(d, 'mere-elodie-guerre-pieces'), exist_ok=True)
    for nom, im in pieces().items(): im.save(os.path.join(d, 'mere-elodie-guerre-pieces', nom + '.png'))
