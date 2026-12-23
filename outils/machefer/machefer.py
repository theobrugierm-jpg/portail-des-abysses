"""Mâchefer, l'ours d'Ormond, dans la direction artistique 64x64 (validé par Théo le 23/12/2026).
Méthode : GUIDE-STYLE.md sections 12 à 14 (squelette, masses, aplats, ombres par paquets, contour coloré, tête au pixel).
Pose assise ici, les trois autres et les pièces dans poses.py (qui écrit tout).
Usage : python3 machefer.py dossier_de_sortie   (demande numpy, Pillow et scipy)
"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

N, Z = 64, 8                      # toile finale, finesse du tracé avant réduction
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
# Rampes, de l'ombre au reflet : l'ombre va vers le prune, la lumière vers le jaune
R = {
    'poil':   ['24100f', '431f1c', '673523', '8e5430', 'b57c46', 'd6a566'],
    'patte':  ['1c0d10', '301719', '4a2620', '69392a', '8a5236', 'a86f48'],   # membres : plus sombres que le buste
    'argent': ['2a2228', '4e484c', '7a7472', 'a6a098', 'd0cabc', 'f0eadc'],   # poil grisonnant
    'pierre': ['24221f', '46433d', '6a665c', '918b7d', 'bab3a0', 'e2dcc8'],
    'or':     ['5a3408', 'a8680e', 'e0a020', 'f8d050', 'fff4b4'],
    'ambre':  ['5a2408', 'a8500c', 'e8901c', 'ffc848', 'fff2b0'],
}
R = {k: [hx(c) for c in v] for k, v in R.items()}
ORIGINE = [0, 0]                  # décalage appliqué à tout ce qu'on dessine (tête réutilisée d'une pose à l'autre)
PIERRE = set(R['pierre'][1:])
LUM = np.array([.34, -.72, .60])   # en haut, côté regard


def courbe(pts, n=10):
    """Courbe fermée passant par les points (Catmull-Rom)."""
    p = np.array(pts, float); out = []
    for i in range(len(p)):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [tuple((q + ORIGINE) * Z) for q in np.array(out)]


def masque(pts, touffes=()):
    im = Image.new('L', (N * Z, N * Z)); d = ImageDraw.Draw(im)
    d.polygon(courbe(pts), fill=255)
    for t in touffes: d.polygon([((x + ORIGINE[0]) * Z, (y + ORIGINE[1]) * Z) for x, y in t], fill=255)
    return np.array(im.resize((N, N), Image.BOX)) > 120


def relief(m, rond):
    """Clarté d'une masse bombée éclairée par LUM."""
    d = np.minimum(nd.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1], rond)
    h = nd.gaussian_filter(np.sqrt(np.maximum(0, rond ** 2 - (rond - d) ** 2)), 1.6)
    gy, gx = np.gradient(h)
    n = np.dstack([-gx, -gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n @ (LUM / np.linalg.norm(LUM))


def meches(angle, graine, long=5, large=1.5):
    """Paquets de poils orientés : un bruit étiré dans le sens du poil."""
    b = np.random.default_rng(graine).normal(size=(N, N))
    a = np.radians(angle); y, x = np.mgrid[-9:10, -9:10]
    u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
    k = np.exp(-(u / long) ** 2 - (v / large) ** 2); k -= k.mean()
    b = nd.convolve(b, k, mode='wrap'); return b / b.std()


class Ours:
    gris_sombre = False                # vrai : les pointes sombres de la collerette gardent un contour gris

    def __init__(s):
        s.px = np.zeros((N, N, 3), int); s.op = np.zeros((N, N), bool)
        s.nom, s.qui = 'corps', np.full((N, N), '', object)      # quelle partie du corps possède chaque pixel

    def piece(s, m, mat, rond=9, angle=100, graine=1, poil=.07, biais=0, trait=1, clair=None, force=None):
        """Pose une masse : ombre par paquets, puis un trait sombre là où elle passe devant une autre."""
        L = relief(m, rond) + poil * meches(angle, graine) + biais
        if clair is not None: L = L + clair
        T = np.digitize(L, [.30, .56, .80, .955])      # 0 à 4
        T = np.where(m, T + 1, 0)
        for _ in range(2):                             # aucun pixel seul : il prend le ton majoritaire
            T2 = T.copy()
            for y in range(1, N - 1):
                for x in range(1, N - 1):
                    if not m[y, x]: continue
                    v = T[y - 1:y + 2, x - 1:x + 2]; c = np.bincount(v[v > 0], minlength=7)
                    if c[T[y, x]] <= 2: T2[y, x] = c.argmax()
            T = T2
        bord = m & ~nd.binary_erosion(m) if trait else np.zeros_like(m)
        devant = bord & nd.binary_dilation(s.op & ~m)
        rampe = np.array(R[mat])
        s.px[m] = rampe[np.clip(T[m], 1, 5)]
        s.px[devant] = rampe[1 if trait == 1 else 0]
        s.op |= m; s.qui[m] = s.nom
        return T

    def contour(s):
        """Contour extérieur : la matière voisine en plus sombre, plus clair en haut."""
        b = s.op & ~nd.binary_erosion(s.op, border_value=0)
        vide = lambda dy, dx: ~np.roll(np.pad(s.op, 1), (-dy, -dx), (0, 1))[1:-1, 1:-1]
        haut = vide(-1, 0) | vide(0, 1)
        gris = lambda c: max(c) - min(c) < 48 and max(c) > 90 or (s.gris_sombre and max(c) - min(c) < 8 and max(c) > 70)
        for y, x in zip(*np.nonzero(b)):
            r = R['pierre'] if tuple(s.px[y, x]) in PIERRE else R['argent'] if gris(s.px[y, x]) else R['poil']
            s.px[y, x] = r[1] if haut[y, x] and not vide(1, 0)[y, x] else r[0]

    def dessin(s, x0, y0, lignes, cle):
        x0, y0 = x0 + ORIGINE[0], y0 + ORIGINE[1]
        for j, l in enumerate(lignes):
            for i, c in enumerate(l):
                if c in cle:
                    s.px[y0 + j, x0 + i] = cle[c]; s.op[y0 + j, x0 + i] = True
                elif c == '_': s.op[y0 + j, x0 + i] = False

    def parties(s):
        """Découpe le sprite fini par partie du corps, pour la bibliothèque. Griffes et truffe suivent la partie la plus proche."""
        vide = s.qui == ''
        iy, ix = nd.distance_transform_edt(vide, return_distances=False, return_indices=True)
        q = s.qui[iy, ix]; im = np.array(s.image()); out = {}
        for n in sorted(set(q[s.op])):
            p = im.copy(); p[~((q == n) & s.op)] = 0; out[n] = Image.fromarray(p, 'RGBA')
        return out

    def image(s):
        return Image.fromarray(np.dstack([s.px, s.op * 255]).astype(np.uint8), 'RGBA')


def corps(o=None):
    o = o or Ours()
    # patte avant du fond, dans l'ombre
    o.piece(masque([(46, 32), (54, 33), (55, 44), (54, 54), (59, 57), (59, 60), (48, 60), (47, 46)]), 'patte', 6, 95, 4, .05, -.22)
    # dos, bosse d'épaule, ventre
    t = [[(4, 45), (2.5, 49.5), (7, 49)], [(7, 35), (4.5, 40.5), (9, 40)], [(12, 27), (9.5, 32), (14, 32)], [(20, 19), (16, 23.5), (22, 24)]]
    dos = masque([(25, 14), (18, 21), (11, 30), (6, 41), (5, 52), (9, 60), (28, 60), (44, 54), (50, 38), (46, 20), (36, 12)], t)
    o.piece(dos, 'poil', 15, 125, 7, .085, -.03)
    # poitrail et épaule
    o.piece(masque([(30, 17), (25, 27), (27, 39), (34, 46), (45, 47), (53, 39), (54, 28), (49, 18), (40, 14)],
                   [[(52, 38), (52.5, 44), (47, 43)], [(46, 42), (45, 49), (40, 44)]]), 'poil', 12, 100, 11, .09, .0)
    # cuisse repliée et pied arrière
    o.piece(masque([(9, 41), (5, 50), (7, 59), (17, 61), (28, 58), (31, 50), (27, 41), (18, 37)],
                   [[(29, 43), (32.5, 47), (29, 50)]]), 'poil', 11, 70, 15, .10, -.17)
    o.piece(masque([(13, 60), (17, 58.4), (23, 57), (29, 55), (34, 56.6), (35.4, 60), (34, 62.4), (22, 62.4), (14, 62.4)]), 'patte', 5, 170, 3, .04, .06)
    # patte avant, colonne d'appui
    o.nom = 'patte_avant'
    o.piece(masque([(33, 33), (32, 44), (35, 54), (35, 61), (42, 62.4), (52, 62), (52, 58), (47, 54), (47, 44), (48, 34), (41, 29)],
                   [[(33, 44), (30, 49), (34, 50)]]), 'patte', 8, 95, 21, .06, .02)
    return o


def museau_ouvert(o):
    # mâchoire du bas tombée, intérieur sombre, puis museau relevé
    o.piece(masque([(42, 20), (42, 27), (46, 32), (52, 33.4), (56, 31), (55, 27), (50, 25)]), 'argent', 5, 10, 5, .02, -.14)
    g = masque([(45, 19), (45.4, 25), (48.5, 29.6), (53.4, 30.6), (55, 28), (56, 19)])
    o.px[g] = hx('3a1018'); o.op |= g
    o.piece(masque([(44.6, 13), (43.4, 17), (46, 20), (52, 20.4), (58.4, 18.4), (60, 14), (57.6, 10.8), (50, 10.8)]), 'argent', 6, 10, 5, .03, .02)


def tete(o, gueule='fermee', col=True):
    o.nom = 'tete'
    # oreilles rondes, posées sur les côtés du crâne
    o.piece(masque([(27, 8), (26.6, 4.6), (29, 2.2), (32.4, 2.4), (34.4, 5), (34, 9), (30, 11)]), 'poil', 4, 90, 2, .03, -.06)
    o.piece(masque([(46.5, 5), (47.6, 2.6), (50, 2), (52.2, 3.6), (52.4, 6.6), (50, 9), (46, 8)]), 'poil', 4, 90, 2, .03, -.12)
    # collerette grisonnante sous la mâchoire
    if col:
        o.piece(masque([(29, 13), (25, 20), (28, 28), (36, 32), (46, 31), (51, 25), (48, 14), (38, 8)],
                       [[(26, 18), (22, 25), (29, 27)], [(27, 25), (26, 32), (34, 30)], [(34, 30), (35, 37), (40, 31)],
                        [(40, 30), (43, 37.5), (46, 30)], [(45, 29), (49, 33), (50, 25)]]),
                'argent', 7, 100, 33, .20, .27)
    # crâne large, joues en touffes
    o.piece(masque([(30, 9), (28, 16), (31, 22), (38, 25.5), (47, 25), (53, 18), (53, 10.5), (47.5, 5), (38, 4.4)],
                   [[(28.4, 14), (25.6, 20.5), (32, 21)], [(30, 20), (30, 26), (36, 24)], [(35, 24), (37, 28), (41, 25)]]), 'poil', 10, 115, 41, .05, .02)
    if gueule == 'ouverte': return museau_ouvert(o)
    # museau court et carré, menton dessous
    o.piece(masque([(45, 21), (46, 25), (51, 26.5), (56, 25), (57, 21)]), 'argent', 5, 10, 5, .02, -.22)
    o.piece(masque([(44.6, 16), (43.6, 20), (46, 23.4), (53, 23.6), (58.4, 22), (59.6, 18), (57.6, 14.6), (50, 13.6)]), 'argent', 6, 10, 5, .03, -.02)


CLE = {**{str(i): R['poil'][i] for i in range(6)}, **{c: R['argent'][i] for i, c in enumerate('abcdef')},
       **{c: R['ambre'][i] for i, c in enumerate('uvwxy')}, 'n': hx('1a1218'), 'm': hx('3c3040'), 'g': hx('8c8494'),
       'r': hx('c06a58'), 'q': hx('8c3a38')}


def visage(o, gueule='fermee', yeux='ouverts'):
    d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    d(29, 5, '.11.', '1221', '1221', '.11.')              # creux des oreilles
    d(49, 4, '.1', '12', '11')
    if gueule == 'fermee':
        d(55, 14, '.nnnn.', 'nmggnn', 'nnnnnn', '.nnnn.', '..nn..')   # truffe
        d(47, 22, '..........n', '.........n.', 'aaaaaaaaa..')
    else:
        d(55, 10, '.nnnn.', 'nmggnn', 'nnnnnn', '.nnnn.')
        d(47, 15, '..a..a', '.a..a.')                                 # babines plissées
        d(46, 19, '.......f..f', '.f.....f..e', '.f.....e...', '.e.........')          # crocs du haut
        d(47, 26, '...q......', '..qrrq....', '..qrrrqf..', '...qrrqe..')              # langue, croc du bas
    if yeux == 'clos':
        d(39, 13, '0....0', '.0000.')
        d(50, 13, '0..', '.00')
    elif gueule == 'ouverte':
        d(38, 9, '00....', '.0000.', '10xy00', '.1vw01', '..11..')
        d(49, 9, '..00', '000.', '0x0.', '1v..')
    else:
        d(39, 12, '.0000.', '10wx0.', '.1vw1.')                       # paupière droite, regard calme
        d(50, 12, '.00', '0x1', '1v1')
    d(44, 5 if gueule == 'ouverte' else 6, '..q', '.q.', '.q.', 'q..', *([] if gueule == 'ouverte' else ['q..']))   # vieille cicatrice
    # runes druidiques (un pic et un point : l'emblème de la Montagne)
    if yeux == 'clos': d(35, 5, '...v...', '..v.v..', '.u...u.', '...v...')
    else: d(35, 5, '...w...', '..wxw..', '.wv.vw.', '.v.x.v.')


RUNE = ('...x...', '..xwx..', '.ww.ww.', 'wv...vw', 'v..x..v', '..xyx..', '...x...')
RUNE_BRAISE = ('...w...', '..v.v..', '.v...v.', 'u..v..u', '..vwv..', '...v...')


def traits(o, rune=True):
    d = lambda x, y, *l: o.dessin(x, y, l, CLE)
    visage(o)
    # dos argenté : la bosse d'épaule grisonne par mèches
    d(18, 20, '......cc', '....cdd.', '...cd..c', '..cd..cc', '.cc..cc.', '.c..cc..', '....c...')
    # doigts et griffes
    d(36, 58, '....1...1...', '....0...0...', '...0...0...0', 'e..0e..0e..0', 'dd.0dd.0dd.0')
    d(24, 58, '..1...1...', '..0...0...', '.0...0...0', '.0e..0e..e', '.0dd.0dd.d')
    d(52, 58, '.0..0...', '0..0..e.', '0e.0e.dd')
    if rune: d(37, 40, *RUNE)


def assis():
    o = corps(); tete(o); o.contour(); traits(o)
    return o


if __name__ == '__main__':
    s = sys.argv[1]; os.makedirs(s, exist_ok=True)
    assis().image().save(f'{s}/machefer-assis.png')
