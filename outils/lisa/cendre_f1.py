"""Lisa, forme 1, un peu de cendre (décision de Théo, 29/12/2026) : le sprite validé, retouché ton pour ton.
Trois dosages : A discret, B une mèche (choisi par Théo), C marqué. Voir lignee_finale.py."""
import os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
BASE = Image.open(os.path.join(ICI, 'modele', 'lisa-f1.png')).convert('RGBA')
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
GRIS = [h(c) for c in ('2e282c', '4e474b', '757071', 'a09b98', 'cbc6bf', 'ece8df')]        # cendre claire, un peu chaude : jamais le noir bleuté de l'herbe
CHEVEUX = {h('1e0e0c'): 0, h('38201e'): 1, h('46241a'): 2, h('643828'): 2, h('74442a'): 3, h('945a34'): 4, h('a46c3c'): 4, h('c48a4c'): 5, h('d8a464'): 5}
PEAU = {h('fde4cc'): h('b9b2ac'), h('f4a07c'): h('a09b98'), h('c86a52'): h('757071')}
VERT = {h('08362a'): GRIS[0], h('105c3c'): GRIS[1], h('26884a'): GRIS[3], h('66bc58'): GRIS[4]}
BRAISE, VIVE = h('d8602c'), h('ffb45a')

def meches(p, limite):
    """Pointes des mèches de derrière : gris au bout, châtain vers la tête."""
    for y in range(11, 39):
        for x in range(0, 33):
            c = p[x, y]
            if c not in CHEVEUX or (y > 30 and x > 24): continue
            d = x + max(0, y - 24) * .5 * -1 + (y % 3) * .7          # bord irrégulier, pas une ligne droite
            if d < limite: p[x, y] = GRIS[CHEVEUX[c]]
            elif d < limite + 2 and c in (h('74442a'), h('945a34'), h('a46c3c')): p[x, y] = h('8a6a58')
def meche_claire(p):
    """Une mèche grise suivie de la raie jusqu'à la nuque."""
    coeur = [(35, 13), (34, 14), (33, 15), (32, 16), (31, 17), (31, 18), (30, 19), (30, 20), (29, 21), (28, 22), (27, 23), (26, 24), (25, 25), (24, 26), (23, 26), (22, 27), (21, 27), (20, 28), (19, 29)]
    for x, y in coeur:
        for dx, ton in ((-1, 2), (0, 4)):                                  # deux pixels de large : une ombre, un clair
            if p[x + dx, y] in CHEVEUX: p[x + dx, y] = GRIS[ton - (1 if y % 5 == 0 and dx == 0 else 0)]
# Retouche de Théo dans le labo (30/12/2026), forme 1 seulement : les pointes de derrière redeviennent châtain, seule la mèche grise reste. ton : pixels (x, y)
RETOUCHE = {
    '74442a': [(17, 24), (18, 24), (17, 25), (15, 26), (15, 27), (19, 33), (18, 34), (18, 35), (20, 35), (19, 36), (17, 37)],
    'a46c3c': [(16, 25), (16, 26), (14, 28), (21, 32), (20, 33), (18, 36)],
    '46241a': [(20, 31), (20, 32), (21, 33), (22, 33), (19, 34), (20, 34), (22, 34), (19, 35)],
}
def retouche(p):
    for ton, pts in RETOUCHE.items():
        for q in pts: p[q] = h(ton)
def doigts(p, bras=False):
    for y in range(42, 46):
        for x in range(47, 52):
            if p[x, y] in PEAU: p[x, y] = PEAU[p[x, y]]
    if bras:
        for y in range(40, 46):
            for x in range(28, 32):
                if p[x, y] in PEAU: p[x, y] = PEAU[p[x, y]]
def ourlet(p):
    """Bas du mantelet et de la tunique, passés à la cendre."""
    for y in range(20, 50):
        for x in range(20, 48):
            if p[x, y] in VERT and (y in (37, 38) and x < 29 or y >= 45 or (y == 44 and x % 2)): p[x, y] = VERT[p[x, y]]
def flocons(p, pts):
    for x, y, c in pts: p[x, y] = c
def dosage(k):
    im = BASE.copy(); p = im.load()
    meches(p, {'A': 17, 'B': 18, 'C': 24}[k]); doigts(p, k == 'C')
    if k != 'A': meche_claire(p)
    if k == 'C':
        ourlet(p); flocons(p, ((9, 30, GRIS[4]), (14, 41, GRIS[3]), (7, 38, BRAISE), (18, 9, GRIS[4]), (11, 20, VIVE), (55, 38, GRIS[4]), (54, 47, BRAISE)))
    return im
