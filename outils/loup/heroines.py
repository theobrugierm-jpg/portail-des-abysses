"""Lisa et Elodie en garde, fidèles à leurs sprites de combat (forme 2, demande de Théo du 23/12/2026).
Tête, cheveux, buste, tenue et cape sont les pixels des sprites validés. Seuls les bras et l'arc bandé de Lisa sont redessinés ;
Elodie est la pose de garde du duel au crépuscule (../combat/elodie_combat.py), déjà validée.
Usage : python3 heroines.py lisa.png elodie.png"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from pinceau import Toile, hx
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, '..', 'combat'))
import elodie_combat as EC, variantes as V

SPR = os.path.join(ICI, '..', 'sprites-ia')
MODELE = os.path.join(ICI, '..', 'lisa', 'modele')          # Lisa avant la cendre : mêmes pixels, autres couleurs. Sert à reconnaître tenue, cape et arc
ENCRE = hx('140a10')
BOIS = [hx(c) for c in ('260e0a', '4c2016', '7a3a20', 'a65c30', 'd08c52')]           # arc de forme 2
VERT = [hx(c) for c in ('041a18', '08362a', '105c3c', '26884a', '66bc58')]
CHARBON = [hx(c) for c in ('160e12', '2c2226', '463a3c', '6a5a58', '9c8a84')]        # bouts de l'arc brûlés
SAUGE = [hx(c) for c in ('0c201c', '26443a', '4c6650', '7c8f70', 'b4bc9c')]          # feuilles fanées
DOIGTS = hx('b9b2ac')                                                              # cendre au bout des doigts
CORDE, CORDE2 = hx('f4ecd0'), hx('c0b090')
PEAU = V.Matiere('7a3428', 'a04c3c', 'e08c70', 'f4a07c', 'fde4cc', 'fde4cc', 'fde4cc')
CUIR = V.Matiere('180c10', '38201e', '4a2820', '643828', '945a34', 'c48a4c', 'c48a4c')


def en_toile(im):
    a = np.array(im); t = Toile(im.width, im.height); t.px[:] = a[..., :3]; t.op[:] = a[..., 3] > 0; return t


def cerner(t):
    """Contour sombre comme celui du loup, posé dehors et seulement là où le bord du sprite est clair : aucun pixel d'origine n'est touché."""
    clair = t.op & (t.px @ np.array([.3, .59, .11]) > 52) & ~(t.px == CORDE).all(2) & ~(t.px == CORDE2).all(2); b = nd.binary_dilation(clair) & ~t.op
    t.px[b] = ENCRE; t.op |= b; return t


def bruler(b, haut, bas, axe=None):
    """Les deux bouts de l'arc passent du bois au charbon, ton pour ton, avec une rangée de trame au passage."""
    y, x = np.mgrid[0:b.op.shape[0], 0:b.op.shape[1]]; v = y if axe is None else axe(x, y); t = (x + y) % 2
    m = b.op & ((v < haut - t) | (v > bas + t)); avant = b.px.copy()
    for i, c in enumerate(BOIS): b.px[m & (avant == np.array(c)).all(2)] = CHARBON[i]


def lisa():
    """Toile 88x72 ; le sprite 64x64 est posé en (OX, OY). Sol à y = 65."""
    OX, OY = 6, 6; f2, f1, neuf = (Image.open(f).convert('RGBA').load() for f in (f'{MODELE}/lisa-f2.png', f'{SPR}/lisa-f1.png', f'{SPR}/lisa-f2.png'))
    im = Image.new('RGBA', (88, 72)); p = im.load(); P = lambda x, y, c: p.__setitem__((x + OX, y + OY), tuple(c[:3]) + (255,))
    bois = {'%02x%02x%02x' % c[1][:3] for c in Image.open(f'{MODELE}/arc-lisa-f2.png').convert('RGBA').getcolors() if c[1][3]} - {'%02x%02x%02x' % c for c in VERT}
    for y in range(64):
        for x in range(64):
            c = f2[x, y]; k = '%02x%02x%02x' % c[:3]
            if not c[3] or (x >= 45 and y >= 23) or (x >= 42 and 23 < y and k in ('e4dcc0', 'c0b090')): continue
            if x >= 40 and 32 <= y <= 40 or x >= 43 and 41 <= y <= 43: continue               # bras du fond, redessiné
            if x >= 40 and y >= 49:                                                          # bas de l'arc devant la jambe : la jambe de la forme 1
                if k in bois or k not in ('38201e', '643828', '945a34', '180c10', 'fde4cc', 'f4a07c', '7a3428', '041a18', '08362a', '105c3c', '26884a'):
                    if not f1[x, y][3]: continue
                    c = f1[x, y]
            P(x, y, neuf[x, y] if c == f2[x, y] else c)
    # l'ancien bras proche s'efface : la cape et la tunique continuent dessous
    for y in range(32, 47):
        for x in range(28, 33):
            k = '%02x%02x%02x' % f2[x, y][:3]
            if k in ('c86a52', 'fde4cc', '7a3428', '180c10', '38201e', '945a34') and not (y > 43 and x > 30): P(x, y, VERT[1 if (x + y // 3) % 4 else 0])
    q = lambda *l: [(x + OX, y + OY, r) for x, y, r in l]
    # bras du fond, tendu vers l'arc
    V.membre(im, q((41, 32, 2.2), (48, 30, 1.9)), PEAU); V.membre(im, q((47, 30.2, 2.2), (55, 28.6, 1.7)), CUIR)
    # arc de forme 2, bandé
    arc = [(47, 4), (49, 5), (53, 8), (56, 13), (58, 19), (58.6, 25), (58.6, 31), (58, 37), (56, 43), (53, 48), (49, 51), (47, 52)]
    b = Toile(88, 72); pts = [(x + OX, y + OY) for x, y in arc]; b.trait(pts, BOIS[2], 2)
    m = b.op.copy(); clair = m & ~np.roll(m, 1, 0) | m & ~np.roll(m, -1, 1); b.px[clair] = BOIS[3]; b.px[m & ~np.roll(m, 1, 1)] = BOIS[1]
    b.trait([(56 + OX, 13 + OY), (57 + OX, 16 + OY)], BOIS[4]); b.trait([(46 + OX, 2 + OY), (47 + OX, 4 + OY)], BOIS[3]); b.trait([(46 + OX, 54 + OY), (47 + OX, 52 + OY)], BOIS[3])
    b.contour(BOIS[0]); bruler(b, 13 + OY, 45 + OY)
    for x, y, d in ((58, 12, 1), (60, 38, 1), (54, 48, 1)):                               # feuilles
        for i, j, c in ((0, 0, 2), (1, -1, 3), (2, -1, 3), (2, -2, 4), (3, -2, 2), (1, 0, 1), (3, -1, 1)): b.pt(x + i + OX, y + j + OY, SAUGE[c])
    for y in range(23, 34): b.trait([(58 + OX, y + OY), (60 + OX, y + OY)], VERT[3 if y % 3 else 1]); b.pt(60 + OX, y + OY, VERT[4 if y % 3 else 2])
    for y, x in zip(*np.nonzero(b.op)): p[int(x), int(y)] = tuple(int(v) for v in b.px[y, x]) + (255,)
    # corde tirée jusqu'au menton, flèche encochée
    def ligne(x0, y0, x1, y1, c, c2=None):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1): P(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c2 if c2 and i % 5 == 4 else c)
    ligne(47, 5, 43, 27, CORDE, CORDE2); ligne(47, 51, 43, 28, CORDE, CORDE2)
    ligne(43, 28, 65, 27, BOIS[0]); ligne(43, 27, 65, 26, hx('dcb074')); ligne(44, 26, 47, 26, VERT[3]); ligne(44, 28, 47, 28, VERT[2])
    for j, l in enumerate(('0......', '0b00...', '0bba000', '0bbbbb0', '0bba000', '0b00...', '0......')):
        for i, c in enumerate(l):
            if c != '.': P(65 + i, 23 + j, {'0': ENCRE, 'a': hx('a6b6c6'), 'b': hx('eef4f8')}[c])
    for j, l in enumerate(('0110', '1331', '1331', '0110')):                              # main du fond sur la poignée
        for i, c in enumerate(l): P(56 + i, 27 + j, PEAU[int(c) + (c == '3')])
    # bras proche : coude haut vers l'arrière, main au menton
    V.membre(im, q((32, 31.5, 2.4), (29, 32, 2.2)), PEAU); V.membre(im, q((29, 32, 2.4), (40, 29, 1.8)), CUIR)
    for j, l in enumerate(('.00.', '0440', '0430', '0330', '.00.')):
        for i, c in enumerate(l):
            if c != '.': P(40 + i, 26 + j, PEAU[int(c)])
    for i, j, c in ((-2, -1, 2), (-1, -2, 3), (0, -2, 4), (1, -2, 3), (-2, 0, 1), (-1, -1, 3), (0, -1, 3), (1, -1, 3), (2, -1, 2), (-1, 0, 2), (0, 0, 3), (1, 0, 2), (-1, 1, 1), (0, 1, 1), (1, 1, 1)): P(33 + i, 30 + j, VERT[c])
    return cerner(en_toile(im))


def elodie():
    """Toile 100x72, sol à y = 65."""
    return cerner(en_toile(EC.pose(**EC.POSES['combat0'])[0].crop((42, 33, 142, 105))))


if __name__ == '__main__':
    lisa().image().save(sys.argv[1]); elodie().image().save(sys.argv[2])
