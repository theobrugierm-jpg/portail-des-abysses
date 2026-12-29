"""Perrin, dix-sept ans, soldat d'Ardance : malade, le bras droit pris par l'herbe noire, puis soigné. Sprites 64x64 tournés vers la droite.
Même méthode que Clem. Usage : python3 perrin.py dossier -> perrin-malade.png, perrin-soigne.png et leurs attentes (16 images)"""
import os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', 'clem')]
import clem as K
from clem import forme, membre, grille, trait, R, N, V, LIN, CUIR, OCRE, VIN, OMBRE
BLOND = R('4a2c20 8a5a30 bc8c48 e0bc70 f8e4a8')
ROUGE = R('38101c 6c1828 a42c30 cc4c40 e88464')
NOIR = R('0a0812 1c142c 34244c 54407c 8468b0')
PALE = R('5c3440 a4707c d0a4a0 ecd0c0 fcece0'); SAIN = V.PEAU
TETE = """
....1111.1....
..1123321211..
.112344323321.
.1234443343321
112343332332321
12332233223121.
.12321CC1CC11..
.1221lCCCCCCl..
..11CCxxxCxx..
..1lmCWBCCBl..
..1muCWbCCbl..
...1lCrCrCCul..
....lmuCCrCl...
.....lmuuCl....
......llll.....
"""
COL = '..1111111111..\n.123443343321.\n12334332343321\n.1122222222211\n...1111111....'


def perrin(soigne=False, n=0):
    """n = image de l'attente (0 à 15) : quatre respirations, un clignement. Yeux bleus sur deux pixels de haut, pour que la couleur se lise (Théo)."""
    peau = SAIN if soigne else PALE; garde = {k: V.BASE[k] for k in 'lmuCpbr' if k in V.BASE}
    V.BASE.update(zip('lmuCp', peau)); V.BASE['b'] = R('5a9cd0')[0]; V.BASE['B'] = R('2c5c9c')[0]; V.BASE['x'] = R('3a2028')[0]; V.BASE['r'] = R('d8765e' if soigne else 'b48c98')[0]
    im = Image.new('RGBA', (N, N)); p = im.load()
    # couverture rouge d'Ardance sur les épaules, pan de derrière
    if not soigne: forme(im, [(25, 28), (35, 28), (38, 40), (37, 52), (21, 54), (21, 40)], ROUGE, 1)
    membre(im, [(33, 46, 2.2), (34, 52, 2), (34, 58, 1.7)], OMBRE); membre(im, [(28, 46, 2.3), (27, 52, 2.1), (27, 58, 1.8)], OMBRE)
    grille(im, 32, 56, K.BOTTE, t=CUIR); grille(im, 24, 57, K.BOTTE, t=CUIR)
    # chemise de lin trop grande, col ouvert, ceinture de soldat
    forme(im, [(26, 27), (34, 27), (36, 31), (35, 40), (37, 49), (24, 50), (26, 40), (25, 31)], LIN, 3,
          [(4, (33, 30), (34, 38), (35, 46), (33, 46), (32, 36)), (2, (27, 32), (29, 32), (28, 48), (25, 48)), (2, (31, 42), (30, 49)), (2, (33, 42), (34, 48))])
    for y, w in ((27, 3), (28, 3), (29, 2), (30, 1)):
        for x in range(31, 31 + w): p[x, y] = peau[3 if x > 31 else 2]
    for x in range(26, 36): p[x, 41] = CUIR[2]; p[x, 42] = CUIR[0]
    p[33, 41] = OCRE[4]; p[34, 41] = OCRE[2]
    if soigne:                                              # debout, il regarde ses doigts bouger
        membre(im, [(33, 31, 2.2), (37, 36, 2)], LIN); membre(im, [(37, 36, 1.5), (40, 32, 1.3)], peau); grille(im, 38, 26, ".l.ll.\nlClCCl\nlClClC\nlCCCul\n.lCul.\n.lll..")
        for x, y in ((38, 35), (39, 33)): p[x, y] = NOIR[4]                                                  # une cicatrice violette, très fine
        membre(im, [(25, 31, 2.3), (23, 37, 2.1), (25, 42, 1.6)], LIN); grille(im, 24, 41, K.MAIN)
        for x, y in ((29, 36), (30, 37), (32, 45), (27, 45)): p[x, y] = LIN[1]
        forme(im, [(24, 30), (27, 31), (25, 38), (21, 39), (22, 33)], ROUGE, 2, [(3, (25, 32), (23, 37))]); grille(im, 23, 25, COL, t=ROUGE)   # écharpe d'uniforme
    else:
        # bandes de lin défaites par le froid : le bras noir pend, l'autre main le tient au coude
        membre(im, [(34, 31, 2.1), (36, 34, 2)], LIN); membre(im, [(36, 34, 1.8), (37, 39, 1.8), (39, 43, 1.5)], NOIR)
        grille(im, 37, 42, ".11..\n1231.\n12241\n13231\n12121\n.1.1.", t=NOIR)
        for x, y in ((36, 35), (37, 36), (36, 37), (37, 38), (38, 39), (37, 40), (38, 41)): p[x, y] = NOIR[4]
        for x, y, c in ((35, 38, 3), (36, 39, 4), (37, 38, 2), (38, 37, 3), (39, 45, 2), (40, 44, 3)): p[x, y] = LIN[c]
        for x, y in ((35, 32), (35, 31), (34, 30), (36, 33), (33, 29)): p[x, y] = NOIR[3]                    # les veines montent vers l'épaule
        forme(im, [(25, 27), (33, 27), (31, 33), (29, 41), (30, 52), (20, 55), (18, 45), (21, 33)], ROUGE, 2,
              [(3, (28, 30), (31, 30), (28, 40), (28, 50), (26, 50), (26, 38)), (1, (21, 42), (23, 39), (22, 53), (20, 53)), (1, (25, 42), (25, 53)), (3, (23, 36), (21, 46))])
        for x in range(20, 30): p[x, 52 - (x - 20) // 5 + 1] = OCRE[2 if x % 3 else 4]
        for y in range(34, 52):
            x = round(30.4 - 1.7 * min(1, (y - 32) / 8))
            if y % 2: p[x, y] = OCRE[2]
        membre(im, [(26, 36, 1.9), (31, 39, 1.7)], LIN); grille(im, 32, 35, K.MAIN)
        grille(im, 23, 25, COL, t=ROUGE)
    grille(im, 23, 11, TETE, t=BLOND)
    if not soigne: p[29, 22] = p[30, 23] = peau[1]                                                         # cernes
    if n % 16 == (11 if soigne else 6):                     # paupières baissées : les deux yeux entiers deviennent un trait plus bas
        for x in (29, 30, 31, 33, 34): p[x, 19] = p[x, 20] = peau[3]; p[x, 21] = V.BASE['x']
    if n % 4 in (1, 2): h = im.crop((0, 0, N, 41)); b = im.crop((0, 40, N, N)); im = Image.new('RGBA', (N, N)); im.paste(b, (0, 40)); im.alpha_composite(h, (0, 0), (0, 1))
    V.BASE.update(garde); return im


if __name__ == '__main__':
    perrin().save(f'{sys.argv[1]}/perrin-malade.png'); perrin(True).save(f'{sys.argv[1]}/perrin-soigne.png')
    for s, nom in ((False, 'malade'), (True, 'soigne')):
        a = Image.new('RGBA', (16 * N, N)); [a.paste(perrin(s, n), (n * N, 0)) for n in range(16)]; a.save(f'{sys.argv[1]}/perrin-{nom}-attente.png')
