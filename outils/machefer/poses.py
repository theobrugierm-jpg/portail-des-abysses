"""Trois autres poses de Mâchefer, même tête et mêmes matières que machefer.py. Toile 96x96, sol à y = 94.
Écrit les quatre poses et leurs pièces dans outils/sprites-ia/. Ensuite : python3 outils/pieces/decouper_sprites.py
Usage : python3 poses.py [dossier_de_sortie]
"""
import sys, os
import numpy as np
from PIL import Image
import machefer as M
from machefer import masque, Ours, CLE, RUNE, RUNE_BRAISE

M.N = 96
Ours.gris_sombre = True


def ici(x, y): M.ORIGINE[:] = [x, y]


def dresse():
    """Debout sur les pattes arrière, il rugit."""
    ici(0, 0); o = Ours(); d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    # au fond : patte arrière puis patte avant levée
    o.piece(masque([(48, 68), (50, 80), (52, 88), (52, 92), (62, 92.4), (71, 91.4), (70, 88), (64, 84), (66, 72), (60, 64)]), 'patte', 7, 95, 4, .05, -.16)
    o.nom = 'patte_levee'
    o.piece(masque([(56, 34), (62, 43), (72, 41), (80, 31), (87, 22), (86, 14), (79, 12), (75, 18), (72, 26), (66, 30)],
                   [[(68, 40), (70, 46), (75, 37)]]), 'patte', 6, 40, 9, .06, -.10)
    # torse en poire
    o.nom = 'corps'
    o.piece(masque([(38, 18), (30, 28), (25, 42), (22, 58), (23, 74), (32, 84), (48, 85), (60, 80), (67, 66), (67, 48), (63, 32), (54, 20)],
                   [[(28, 34), (24, 40), (29, 41)], [(25, 47), (20.5, 53), (26, 55)], [(23, 60), (18, 65), (24, 68)], [(66, 52), (69.5, 58), (66, 61)]]),
            'poil', 17, 100, 7, .09, .0)
    # cuisse et patte arrière proches
    o.piece(masque([(24, 64), (20, 76), (24, 86), (25, 92), (36, 92.4), (47, 92), (46, 88), (42, 85), (47, 76), (44, 65), (34, 59)],
                   [[(46, 74), (49, 79), (43, 82)]]), 'patte', 11, 80, 15, .08, .0)
    return o


def dresse_fin(o):
    d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    ici(11, 3); M.tete(o, 'ouverte'); ici(0, 0)
    o.nom = 'patte_tendue'
    # patte avant proche, levée devant le torse
    o.piece(masque([(36, 37), (34, 47), (39, 57), (50, 62), (62, 61), (73, 60), (80, 55), (80, 48), (73, 45), (65, 48), (56, 49), (48, 39)],
                   [[(39, 53), (38, 61), (46, 57)], [(47, 59), (49, 66), (54, 60)], [(56, 59), (60, 66), (63, 59)]]), 'patte', 9, 60, 21, .07, .09)
    o.contour(); ici(11, 3); M.visage(o, 'ouverte'); ici(0, 0)
    d(26, 89, '....1...1...1..', '....0...0...0..', '...0...0...0..e', '......e...e..dd')
    d(56, 89, '..1...1....', '..0...0...e', '.....e...dd', '....dd.....')
    # griffes levées
    # griffes crochues, plantées dans le bord de la patte
    for x, y in [(77, 44), (79, 48), (79, 52), (77, 56)]: d(x, y, '00ff.', '000fe', '...ee')
    for x, y in [(77, 8), (81, 8), (85, 10), (87, 14)]: d(x, y, '..f', '.ff', '.fe', '.0.')
    for x, y in [(74, 48), (75, 52), (74, 56)]: d(x, y, '000')         # doigts
    for x, y in [(79, 14), (83, 15)]: d(x, y, '0', '0', '0')
    d(40, 42, *RUNE)
    return o


def marche():
    """Au pas : la tête basse, la bosse d'épaule au plus haut."""
    ici(0, 0); o = Ours(); d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    o.piece(masque([(20, 70), (24, 80), (25, 87), (26, 92.4), (39, 92.4), (39, 88), (35, 84), (38, 72), (32, 66)]), 'patte', 6, 95, 4, .05, -.20)
    o.piece(masque([(46, 70), (46, 78), (43, 83), (41, 88), (45, 90.4), (51, 88.6), (55, 83), (58, 76), (58, 68)]), 'patte', 6, 95, 5, .05, -.20)
    o.piece(masque([(9, 56), (7, 66), (12, 76), (26, 79), (44, 80), (60, 78), (70, 66), (66, 50), (56, 43), (46, 42), (36, 47), (24, 47), (14, 49)],
                   [[(9, 58), (4.5, 62), (8, 66)], [(20, 76), (24, 81.5), (28, 77)], [(30, 77), (35, 83), (39, 78)], [(41, 78), (45, 83), (48, 78)], [(40, 45), (35, 44.5), (38, 49)]]),
            'poil', 16, 20, 7, .09, -.08)
    # cuisse et patte arrière proches, en poussée
    o.piece(masque([(9, 55), (7, 66), (9, 76), (8, 84), (6, 89), (8, 92.4), (20, 92.4), (22, 88), (21, 83), (28, 75), (30, 62), (22, 52)],
                   [[(28, 70), (31, 76), (25, 78)]]), 'patte', 10, 80, 15, .08, .03)
    o.nom = 'patte_avant'
    # épaule et patte avant proches, posées loin devant
    o.piece(masque([(42, 52), (41, 64), (47, 74), (55, 81), (58, 87), (59, 92.4), (70, 92.4), (76, 91.6), (75, 88), (69, 85), (67, 77), (66, 64), (60, 50), (50, 46)],
                   [[(43, 68), (42, 75), (49, 76)], [(48, 74), (49, 80), (54, 80)]]), 'patte', 11, 95, 21, .08, .05)
    ici(29, 39); M.tete(o); ici(0, 0)
    o.contour(); ici(29, 39); M.visage(o); ici(0, 0)
    d(7, 88, '......1...1..', '.....0...0...', '.....0...0..e', '....e...e..dd')
    d(60, 88, '......1...1....', '......0...0....', '.....0...0...e.', '....e...e...dd.')
    d(29, 90, '...0...0..', '..0...0..e', '.e...e..dd')
    d(41, 86, '.0..0.', '0..0..', 'e..e.0', 'd..d.e', '.....d')
    d(45, 57, *RUNE)
    return o


def endormi():
    """Couché, le menton sur les pattes, runes en veilleuse."""
    ici(0, 0); o = Ours(); d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    o.piece(masque([(6, 76), (4, 86), (8, 93), (34, 93.4), (60, 93), (68, 84), (64, 68), (54, 59), (42, 56), (28, 59), (14, 65)],
                   [[(8, 73), (2.5, 78), (5, 82)], [(17, 63), (11, 66), (14, 69)], [(33, 57.5), (27, 57), (28, 61)]]), 'poil', 18, 25, 7, .09, -.11)
    o.piece(masque([(8, 74), (5, 84), (9, 93), (30, 93.4), (38, 88), (38, 77), (29, 69), (16, 69)],
                   [[(36, 78), (40.5, 82), (37, 86)]]), 'poil', 12, 60, 15, .10, -.12)
    o.piece(masque([(20, 91), (26, 88), (34, 86.4), (41, 88), (42, 91.6), (40, 93.6), (22, 93.6)]), 'patte', 5, 170, 3, .04, .05)
    ici(26, 60); M.tete(o); ici(0, 0)
    o.nom = 'pattes_croisees'
    # pattes avant croisées sous le menton
    o.piece(masque([(66, 87), (76, 86), (88, 87), (93, 90), (92, 93.4), (70, 93.6)]), 'patte', 5, 175, 5, .04, -.05)
    o.piece(masque([(46, 87), (50, 84), (62, 86), (76, 87.4), (82, 90), (81, 93.6), (60, 93.6), (47, 93)],
                   [[(48, 85), (44, 90), (49, 92)]]), 'patte', 5, 175, 6, .05, .08)
    o.op[94:] = False
    o.contour(); ici(26, 60); M.visage(o, yeux='clos'); ici(0, 0)
    d(30, 89, '...1...1...', '...0...0...', '..0...0...e', '.....e...dd', )
    d(72, 89, '..1...1...', '..0...0...', '.0...0...e', '....e...dd')
    d(84, 89, '.1...1...', '.0...0..e', '0...0..dd')
    d(43, 68, *RUNE_BRAISE)
    return o


PIECES = {   # (pose, partie) -> nom dans la bibliothèque
    ('assis', 'tete'): 'tete_calme', ('dresse', 'tete'): 'tete_rugissante', ('endormi', 'tete'): 'tete_endormie',
    ('assis', 'patte_avant'): 'patte_appui', ('marche', 'patte_avant'): 'patte_au_pas', ('dresse', 'patte_levee'): 'patte_levee',
    ('dresse', 'patte_tendue'): 'patte_tendue', ('endormi', 'pattes_croisees'): 'pattes_croisees'}


def rune(motif):
    im = Image.new('RGBA', (len(motif[0]), len(motif)))
    for y, l in enumerate(motif):
        for x, c in enumerate(l):
            if c in CLE: im.putpixel((x, y), tuple(CLE[c]) + (255,))
    return im


if __name__ == '__main__':
    s = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(f'{s}/machefer-pieces', exist_ok=True)
    poses = {'dresse': dresse_fin(dresse()), 'marche': marche(), 'endormi': endormi()}
    M.N = 64; Ours.gris_sombre = False; ici(0, 0); poses['assis'] = M.assis()
    for n, o in poses.items():
        o.image().save(f'{s}/machefer-{n}.png')
        for partie, im in o.parties().items():
            if (n, partie) in PIECES: im.save(f'{s}/machefer-pieces/{PIECES[n, partie]}.png')
    rune(RUNE).save(f'{s}/machefer-pieces/rune_montagne.png'); rune(RUNE_BRAISE).save(f'{s}/machefer-pieces/rune_montagne_braise.png')
