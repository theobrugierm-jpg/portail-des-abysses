"""L'étranger (X) de « Tobie et l'étranger » : manteau ample noir et violet, capuche, cheveux noirs, yeux bleus.
Visage et bottes : pixels de Tobie forme 1 (tobie-f1.png) recoloriés ; capuche, cheveux, manteau et manches dessinés ici.
Usage : python3 outils/etranger/etranger.py [dossier]   (par défaut : outils/sprites-ia)
Validé par Théo le 22/12/2026. Trois poses, avec et sans capuche : 'geste' (la main gantée qui suit la lame), 'clos' (mains dans les manches), 'depart' (il s'en va, manteau au vent).
Portrait du site depuis le 30/12/2026 (Théo) : 'geste', tête nue."""
import os, sys
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); SPR = os.path.join(ICI, '..', 'sprites-ia')
sys.path.insert(0, SPR)
import style64
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
C = {
    # manteau : noir violacé, du contour au reflet
    'K': '0f0a1a', '0': '191227', '1': '231a38', '2': '30244c', '3': '433366', '4': '5e4a8a',
    # doublure, liseré et ceinture : violet franc
    'u': '34175c', 'v': '54288e', 'V': '7c44c0', 'W': 'ac78e4',
    # cheveux noirs à reflet bleuté
    'h': '0c0b14', 'H': '1d1e30', 'G': '3a4060', 'L': '66709a',
    # peau pâle, yeux bleus
    'S': '9c5c66', 't': 'd8a09c', 's': 'f2d6ca', 'e': '100c18', 'w': 'f6faff', 'b': '9cdcff', 'B': '1f78f0',
    # argent (fermoir, boucle) et gants
    'a': '5c647c', 'A': 'a8b4cc', 'Z': 'eef4fc', 'g': '14121e', 'j': '2c2a3e', 'J': '4c4a66',
}
C = {k: hx(v) for k, v in C.items()}
VIDE = (0, 0, 0, 0)

TETE = """
....KKKKKK..........
...K4433333KKK......
...K344333333KK.....
...KK33443333332K...
....K133343333322K..
....K1333322vvvvvvK.
...K433332vVVVWWVVK.
..K4333332vVhhhhhhVK
..K433332vVhHGGHhhhK
..K33332vVhHGHhHGHhK
.K433322vhHGhhHhhHhK
.K43332vVhHhsssssshK
.K33332vVhhtseeesthK
.K33322vhHhssebssHhK
.K33222vhhhsseBssthK
..K3322vhGhtsssssth.
..K3221vhHhSssssssh.
...K322vuHhhtssst...
...K3321vHhKKKKKK...
..K433211vhK12332K..
.K44333211vK11221K..
"""


# tête nue : cheveux mi-longs, front dégagé, pointes sur la nuque (choix de Théo, 22/12) ; joue dégagée (retouche de Théo dans le labo, 30/12)
TETE_NUE = """
....................
...........K.K......
........KKKhKHKKK...
.......KHHHhHHHhhK..
......KHGGHHhGHHHhK.
.....KHGLGHHhHGGHHhK
....KhGLGHHhHHHGGHhK
....KHGGHHhHHHhHGHhK
...KhHGHHhHHHhhHHhHK
...KHHHHhHGHhHHHhhhK
..KhHHHhHGHhsssssHK.
...KHHhHHGhsssssth..
...KHhHHHhtsseeest..
..KhHhHHhSttsebsst..
.KhHhHHhHhtsseBsst..
..KKhHHhHhhtssssst..
...KhHhHhKhSssssss..
..KhKHhKHhKhtssst...
"""
# capuche rabattue, en bourrelet derrière la nuque, doublure visible
CAPUCHE_BAS = """
...KKKK.............
.KK4433KK...........
K4443332vK..........
K4433332vVKKKKKKK...
K43333221vVVv12332K.
K333222111vv211221K.
.K3322111111........
..KK221111..........
....KKKK............
"""


# Pièces pour la bibliothèque : chaque élément est aussi dessiné seul, donc entier même là où un autre le recouvre
PIECES, ICI_PIECE = {}, [None]


def piece(nom): ICI_PIECE[0] = nom


def seul(f):
    """Le dessin va sur le personnage et, si une pièce est en cours, sur l'image de cette pièce."""
    def g(im, *a, **k):
        f(im, *a, **k); nom = ICI_PIECE[0]
        if nom: f(PIECES.setdefault(nom, Image.new('RGBA', (N, N))), *a, **k)
    return g


@seul
def grille(im, x0, y0, g):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch == '_': p[x0 + i, y0 + j] = VIDE
            elif ch != '.': p[x0 + i, y0 + j] = C[ch]


@seul
def forme(im, pts, ton, plis=(), bord='K'):
    """Pièce de tissu : aplat, plis (ton, points), puis contour sur tout le pourtour."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), C[ton]); d = ImageDraw.Draw(t)
    for k, *pl in plis:
        if len(pl) > 2 and pl[0] == pl[-1]: d.polygon(pl, fill=C[k])
        else: d.line(pl, fill=C[k])
    r = t.load(); p = im.load()
    dedans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]: p[x, y] = r[x, y] if all(dedans(*v) for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))) else C[bord]


@seul
def lisere(im, pts, tons='vV'):
    """Galon d'un pixel : ton clair, coupé de petites ombres pour suivre le pli."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).line(pts, fill=255); q = m.load(); p = im.load(); i = 0
    for y in range(N):
        for x in range(N):
            if q[x, y]: p[x, y] = C[tons[1 if (x + y) % 5 else 0]]


@seul
def bottes(im, dx=0):
    """Bottes de Tobie forme 1, en cuir noir."""
    s = Image.open(os.path.join(SPR, 'tobie-f1.png')).convert('RGBA').load(); p = im.load()
    for y in range(50, 62):
        for x in range(24, 41):
            c = s[x, y]
            if c[3]:
                l = sum(c[:3]) / 3
                p[x + dx, y] = C['K' if l < 24 else 'g' if l < 42 else 'j' if l < 66 else 'J']


def pelerine(im):
    """Large col de la capuche, posé sur les épaules."""
    piece('pelerine')
    forme(im, [(24, 23), (33, 24), (39, 27), (38, 30), (33, 31), (29, 34), (24, 35), (19, 33), (21, 27)], '2',
          [('4', (24, 25), (22, 29), (21, 32)), ('3', (25, 26), (23, 33)), ('3', (28, 26), (26, 33)), ('1', (26, 27), (24, 34)),
           ('1', (30, 26), (28, 33)), ('3', (33, 26), (31, 31)), ('1', (35, 27), (34, 30))])
    for x, y in ((20, 32), (21, 33), (22, 33), (23, 34), (24, 34), (25, 34), (26, 33), (27, 33), (28, 33), (29, 32), (30, 31), (31, 31), (32, 30), (33, 30), (34, 30), (35, 29), (36, 29), (37, 29)):
        grille(im, x, y, 'v' if x % 4 == 0 else 'V')


def robe(im):
    """Robe noire fendue, ceinture violette à boucle d'argent."""
    piece('robe')
    forme(im, [(27, 24), (37, 24), (38, 38), (40, 47), (40, 54), (36, 55), (33, 53), (30, 55), (26, 54)], '1',
          [('0', (30, 40), (28, 54)), ('2', (32, 40), (31, 46), (30, 53)), ('0', (35, 41), (36, 54)), ('2', (36, 40), (38, 47), (38, 53)), ('3', (37, 42), (38, 46)), ('0', (33, 40), (33, 52)),
           ('2', (35, 31), (36, 36))])
    lisere(im, [(31, 54), (33, 52), (36, 54), (39, 53)], 'uv')
    piece('ceinture'); grille(im, 31, 37, 'vVVVVVK\nuvAZvuK\n.uAauK.\n..uvK..\n..vVK..\n..uvK..\n...vK..\n...uK..')


def finir(im, broche=(31, 25), nue=False):
    if nue:
        piece('capuche_rabattue'); grille(im, 20, 20, CAPUCHE_BAS)
        piece('tete_nue'); grille(im, 21, 5, TETE_NUE)
    else: piece('tete_capuche'); grille(im, 21, 5, TETE)
    piece('fermoir'); grille(im, broche[0], broche[1], '.aA.\naAZa\n.aa.')
    return im


def contour(im):
    """Contour coloré du guide, sauf devant le visage : la mèche noire y prendrait la couleur de la peau."""
    o = style64.contour_selectif(im, 'droite')
    o.paste(im.crop((36, 12, 42, 26)), (36, 12))
    return o


def geste(nue=False):
    """La main gantée suit dans le vide les contours de la lame, sans toucher le verre."""
    im = Image.new('RGBA', (N, N)); piece(None)
    forme(im, [(25, 30), (37, 30), (43, 57), (38, 58), (19, 57)], 'u', [('v', (40, 47), (42, 56)), ('v', (39, 46), (40, 57))])
    piece('bottes'); bottes(im); robe(im)
    piece('manteau')
    # manteau : trois grands plis qui s'évasent jusqu'aux chevilles, ourlet en vagues
    forme(im, [(23, 28), (31, 28), (32, 36), (30, 44), (30, 52), (28, 58), (24, 57), (20, 60), (15, 58), (10, 60), (13, 51), (17, 42), (19, 33)], '2',
          [('3', (21, 33), (19, 43), (16, 51), (13, 58), (17, 57), (20, 50), (22, 42), (23, 33), (21, 33)), ('4', (21, 34), (19, 43), (16, 51), (13, 57)),
           ('1', (24, 33), (23, 43), (21, 51), (19, 58)), ('0', (25, 34), (24, 43), (22, 51), (20, 58)),
           ('3', (28, 34), (26, 43), (25, 51), (23, 56)), ('3', (29, 34), (27, 43), (26, 51), (24, 56)),
           ('1', (30, 36), (28, 45), (27, 56)), ('1', (17, 45), (14, 52), (12, 58))])
    lisere(im, [(31, 30), (31, 36), (29, 44), (29, 52), (27, 57), (24, 56), (20, 59), (15, 57), (11, 59)])
    piece('manche_large')
    # manche large du bras levé, doublure visible à l'ouverture
    forme(im, [(32, 27), (38, 27), (46, 24), (49, 29), (48, 36), (44, 43), (41, 39), (37, 36), (33, 34)], '2',
          [('3', (34, 29), (40, 29), (45, 27)), ('4', (35, 28), (39, 28), (45, 25)), ('4', (40, 28), (44, 26)), ('1', (35, 33), (40, 34), (44, 40)), ('0', (37, 35), (41, 37), (43, 41)),
           ('1', (40, 31), (44, 35)), ('3', (43, 29), (44, 35))])
    forme(im, [(47, 24), (49, 27), (49, 33), (47, 38), (44, 43), (45, 35)], 'u', [('0', (47, 28), (47, 34))], 'V')
    piece('main_gantee')
    grille(im, 46, 20, """
......K...K.
.....KJKKKJK
....KJJKJJJK
...KjJJJJJK.
..KjjJJjjK..
.KgjjjjjJK..
.KggjjgKK...
..KggKK.....
""")
    pelerine(im)
    return contour(finir(im, nue=nue))


def clos(nue=False):
    """Couvert de la tête aux pieds : manteau refermé, mains cachées dans les manches."""
    im = Image.new('RGBA', (N, N))
    piece('bottes'); bottes(im); robe(im)
    piece('manteau_ferme')
    forme(im, [(23, 28), (31, 28), (32, 38), (30, 45), (29, 52), (27, 58), (23, 57), (19, 60), (15, 58), (12, 60), (15, 50), (18, 41), (19, 33)], '2',
          [('3', (21, 34), (19, 43), (17, 51), (15, 57), (18, 57), (21, 50), (23, 42), (23, 34), (21, 34)), ('4', (21, 34), (19, 43), (17, 51), (15, 56)),
           ('1', (24, 33), (23, 43), (21, 51), (19, 58)), ('0', (25, 34), (24, 43), (22, 51), (20, 58)),
           ('3', (28, 34), (26, 43), (25, 51), (23, 56)), ('1', (30, 38), (28, 45), (26, 56))])
    lisere(im, [(31, 40), (29, 45), (28, 52), (26, 57), (23, 56), (19, 59), (15, 57), (13, 59)])
    forme(im, [(37, 29), (41, 36), (43, 46), (45, 57), (41, 59), (38, 57), (38, 46), (37, 38)], '2',
          [('3', (40, 36), (42, 47), (43, 57)), ('1', (39, 38), (40, 47), (40, 57)), ('4', (41, 40), (43, 50))])
    lisere(im, [(37, 38), (39, 46), (39, 56), (41, 58), (44, 56)])
    piece('manches_jointes')
    # manches jointes devant lui
    forme(im, [(23, 31), (30, 32), (36, 35), (39, 34), (40, 38), (38, 43), (33, 45), (29, 42), (24, 39)], '2',
          [('4', (25, 33), (30, 35), (34, 37)), ('3', (25, 35), (30, 37), (34, 39)), ('3', (26, 34), (31, 37)), ('1', (27, 39), (31, 42)), ('0', (28, 41), (32, 43))])
    forme(im, [(34, 36), (37, 36), (37, 43), (33, 45), (33, 40)], 'u', [('0', (35, 38), (35, 42))], 'V')
    pelerine(im)
    return contour(finir(im, nue=nue))


def depart(nue=False):
    """Il s'en va déjà : le vent soulève le manteau et montre toute la doublure."""
    im = Image.new('RGBA', (N, N)); piece('manteau_vent')
    forme(im, [(25, 28), (32, 28), (33, 42), (28, 50), (22, 54), (15, 53), (10, 57), (6, 53), (1, 54), (7, 46), (14, 40), (19, 33)], 'v',
          [('u', (24, 38), (18, 46), (11, 55)), ('u', (25, 39), (19, 47), (12, 54)), ('V', (28, 40), (23, 48), (18, 52)), ('u', (30, 40), (26, 48), (21, 53)), ('u', (17, 40), (9, 48), (5, 53))])
    piece('bottes'); bottes(im); robe(im)
    piece('manteau_vent')
    forme(im, [(23, 28), (31, 28), (31, 35), (28, 42), (21, 45), (15, 44), (9, 49), (4, 47), (1, 49), (6, 41), (12, 36), (18, 31)], '2',
          [('3', (21, 32), (14, 37), (7, 43), (4, 46), (9, 46), (15, 41), (22, 36), (21, 32)), ('4', (20, 32), (13, 37), (7, 42), (4, 46)),
           ('1', (24, 35), (16, 41), (9, 47)), ('0', (25, 36), (18, 42), (11, 47)), ('3', (28, 34), (24, 40), (18, 43)), ('1', (30, 34), (26, 41), (21, 44))])
    lisere(im, [(30, 35), (27, 41), (21, 44), (15, 43), (9, 48), (4, 46), (2, 48)])
    piece('bras_baisse')
    # bras le long du corps, main gantée qui dépasse
    grille(im, 35, 46, '.KJJK\n.KJjK\n.KJJK\n..KK.')
    forme(im, [(31, 29), (37, 29), (40, 36), (41, 44), (36, 46), (32, 43), (32, 36)], '2',
          [('4', (37, 32), (39, 38), (39, 42)), ('3', (36, 32), (38, 38), (38, 43)), ('1', (34, 33), (34, 43)), ('0', (35, 36), (35, 44))])
    lisere(im, [(32, 43), (36, 45), (40, 43)])
    pelerine(im)
    return contour(finir(im, nue=nue))


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else SPR; os.makedirs(d, exist_ok=True)
    for f in (geste, clos, depart):
        for nue in (False, True):
            im = f(nue); piece(None); nom = os.path.join(d, 'etranger-%s%s' % (f.__name__, '-sans-capuche' if nue else '')); im.save(nom + '.png')
            if f is depart: style64.sauver_gif(style64.attente(im, 45), [12] * 4, nom + '-attente.gif', 6)

    os.makedirs(os.path.join(d, 'etranger-pieces'), exist_ok=True)
    for nom, im in PIECES.items(): im.save(os.path.join(d, 'etranger-pieces', nom + '.png'))


if __name__ == '__main__': main()
