"""Mâchefer, gardien des Cimes : la forme évoluée. Même pose et même tête que la forme de base (machefer.py) ;
la roche, l'or et les runes ardentes s'ajoutent par-dessus. Toile 96x96, sol à y = 94.
Validé par Théo le 23/12/2026. Ensuite : python3 outils/pieces/decouper_sprites.py
Usage : python3 gardien.py [dossier_de_sortie]
"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
import machefer as M
from machefer import masque, Ours, CLE, R, hx

OX, OY = 20, 32                       # place de l'ours de base (64x64) dans la toile 96x96
CLE = {**CLE, **{c: R['pierre'][i] for i, c in enumerate('ABCDEF')}, **{c: R['or'][i] for i, c in enumerate('GHIJK')}}


def poly(pts):
    im = Image.new('L', (M.N * M.Z,) * 2)
    ImageDraw.Draw(im).polygon([((x + M.ORIGINE[0]) * M.Z, (y + M.ORIGINE[1]) * M.Z) for x, y in pts], fill=255)
    return np.array(im.resize((M.N, M.N), Image.BOX)) > 120


def eclat(o, base, pointe, l, cote=1, braise=False):
    """Un bloc de roche taillé : pointe décentrée, deux facettes, arête claire au sommet, pied sombre (et une fissure d'ambre)."""
    b, p = np.array(base, float), np.array(pointe, float); a = p - b; n = np.array([-a[1], a[0]]) / np.hypot(*a)
    if n[0] < 0: n = -n                                            # n : côté lumière
    g, d, m1, m2 = b - n * l, b + n * l, b + a * .72 - n * l * .72, b + a * .62 + n * l * .85
    ar = b + n * l * .15 * cote; coude = b + a * .6 + n * l * .25 * cote
    tout = poly([g, d, m2, p, m1]); clair = poly([ar, d, m2, p, coude]) & tout; haut = poly([coude, m2, p]) & tout
    P = R['pierre']; pied = poly([g - n, d + n, b + a * .22 + n * l * 1.3, b + a * .36 - n * l * 1.3]) & tout
    avant, dessous = o.px.copy(), o.op.copy()
    o.px[tout] = P[2]; o.px[clair] = P[3]; o.px[haut] = P[4]; o.px[pied] = P[1]; o.px[pied & clair] = P[2]
    trait = lambda u, v: np.array(trace(u, v)) > 0
    o.px[trait(coude, p) & tout] = P[5]
    bord = tout & ~M.nd.binary_erosion(tout) & M.nd.binary_dilation(o.op & ~tout)
    o.px[bord] = P[0]
    o.op |= tout; o.qui[tout] = o.nom
    if braise:                                                     # fissure qui rougeoie, du pied vers le coude
        f = trait(b + a * .12, coude) & tout & ~bord; o.px[f] = R['ambre'][2]
        o.px[trait(b + a * .25, b + a * .42 + n * l * .17 * cote) & f] = R['ambre'][3]
        pelage_au_pied(o, avant, dessous, tout, b, a, n)


def pelage_au_pied(o, avant, dessous, tout, b, a, n):
    """Le poil remonte en touffes sur le pied du bloc : la roche sort de la bête au lieu d'être posée dessus."""
    y, x = np.mgrid[:M.N, :M.N]; q = np.dstack([x + .5, y + .5]) - (b + M.ORIGINE)
    long, large = q @ (a / np.hypot(*a)), q @ n
    touffe = np.abs((large + 20) % 3 - 1.5) * 2.6 + .6              # dents de 3 px de large
    m = tout & dessous & (long < touffe)
    o.px[m] = avant[m]
    lisere = m & M.nd.binary_dilation(tout & ~m); o.px[lisere] = R['poil'][1]


def trace(u, v):
    im = Image.new('L', (M.N, M.N)); O = np.array(M.ORIGINE)
    ImageDraw.Draw(im).line([tuple(np.round(q + O - .5)) for q in (u, v)], fill=255)
    return im


def gardien():
    M.N = 96; Ours.gris_sombre = True; M.ORIGINE[:] = [OX, OY]
    o = Ours(); d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    # crête du fond : trois grands blocs derrière le dos
    o.nom = 'crete'
    for b, p, l, c in [((9, 47), (-5, 37), 4.2, 1), ((14, 34), (-2, 17), 5.4, -1), ((23, 22), (12, 0), 5.8, 1)]: eclat(o, b, p, l, c)
    o.nom = 'corps'; M.corps(o)
    # crête de devant : blocs plus bas, enracinés dans le pelage, fissurés d'ambre
    o.nom = 'crete'
    for b, p, l, c in [((8, 53), (-1, 48), 2.8, 1), ((13, 43), (2, 31), 4, 1), ((20, 31), (8, 14), 4.4, -1), ((28, 21), (22, 4), 4.2, 1)]: eclat(o, b, p, l, c, True)
    # plaque d'épaule sombre, liseré d'or
    o.nom = 'plaque'
    m = masque([(28, 27), (26, 35), (29, 43), (38, 49.5), (47, 43), (49, 35), (47, 27)])
    o.piece(m, 'pierre', 9, 30, 12, .04, -.24)
    lig = np.arange(M.N)[:, None] > OY + 33
    bas = m & (~np.roll(m, -1, 0) | (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1)) & lig)
    haut = M.nd.binary_dilation(bas) & m & ~bas
    o.px[haut] = R['or'][2]; o.px[bas] = R['or'][0]
    M.tete(o)
    o.contour(); M.traits(o, rune=False)
    # runes ardentes
    d(35, 5, '...x...', '..xyx..', '.xw.wx.', 'xw.y.wx')
    d(33, 36, '.....y.....', '....xyx....', '...xx.xx...', '..xw...wx..', '.ww..y..ww.', 'wv..xyx..vw', 'v....y....v')
    d(14, 43, '...x...', '..xyx..', '.xw.wx.', 'xw...wx', 'w..y..w', '..xyx..', '...x...')
    # cailloux en lévitation, fissurés d'ambre
    o.nom = 'cailloux'
    for x, y in [(-14, 24), (65, 30)]: d(x, y, '..ED.', '.EDCB', 'EDwCB', 'DCCvA', '.BBA.')
    d(-15, 48, '.ED..', 'EDCB.', 'DwCCB', '.BvA.')
    for x, y in [(-7, 4), (67, 10), (68, 48)]: d(x, y, '.EC', 'DwB', 'CBA')
    gros, _ = M.nd.label(o.op, np.ones((3, 3))); o.qui[o.op & (gros != np.bincount(gros[o.op]).argmax())] = o.nom
    return o


def aura(im):
    """Liseré de lumière de terre, en pointillé, comme celui d'Ormond évolué. Le sprite reste intact."""
    a = np.array(im); op = a[..., 3] > 0
    gros, n = M.nd.label(op, np.ones((3, 3))); corps = gros == np.bincount(gros[op]).argmax()
    b1 = M.nd.binary_dilation(corps) & ~op; b2 = M.nd.binary_dilation(b1 | corps, np.ones((3, 3))) & ~op & ~b1
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; sol = yy < 94
    a[b1 & sol] = (230, 150, 60, 105); a[b2 & sol & ((xx + yy) % 2 == 0)] = (200, 170, 110, 55)
    return Image.fromarray(a, 'RGBA')


if __name__ == '__main__':
    s = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(s, exist_ok=True); o = gardien(); aura(o.image()).save(f'{s}/machefer-gardien.png')
    os.makedirs(f'{s}/machefer-pieces', exist_ok=True)
    for partie, im in o.parties().items():
        if partie in ('crete', 'plaque', 'cailloux'): im.save(f'{s}/machefer-pieces/gardien_{partie}.png')
