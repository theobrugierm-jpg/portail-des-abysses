"""Moteur des sprites « grand format » (environ 100 px de haut, 5 têtes) pour les fiches et les scènes.

Un personnage = une liste de pièces, de l'arrière vers l'avant. Chaque pièce a une matière (rampe de tons, du plus
sombre au plus clair) et une forme lisse ; on pose dessus des taches d'ombre et de lumière, toujours à l'intérieur.
Le moteur dessine ensuite les lignes entre les pièces et le contour extérieur coloré (plus clair en haut).
"""
import numpy as np
from PIL import Image, ImageDraw

E = 8  # suréchantillonnage pour décider si un pixel appartient à la forme


def hexa(c): return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def lisse(pts, ferme=True, n=8):
    """Courbe de Catmull-Rom passant par les points. Un point (x, y, 1) reste un angle vif."""
    if len(pts) < 3: return [p[:2] for p in pts]
    out, N = [], len(pts)
    for i in range(N if ferme else N - 1):
        q = [np.array(pts[(i + k) % N][:2] if ferme else pts[min(max(i + k, 0), N - 1)][:2], float) for k in (-1, 0, 1, 2)]
        if len(pts[i]) > 2: q[0] = q[1]
        if len(pts[(i + 1) % N]) > 2: q[3] = q[2]
        for t in np.arange(n) / n:
            out.append(tuple(.5 * (2 * q[1] + (q[2] - q[0]) * t + (2 * q[0] - 5 * q[1] + 4 * q[2] - q[3]) * t * t
                                   + (3 * q[1] - q[0] - 3 * q[2] + q[3]) * t ** 3)))
    if not ferme: out.append(tuple(pts[-1][:2]))
    return out


class Sprite:
    def __init__(self, l, h, rampes):
        self.l, self.h = l, h
        self.R = {k: [hexa(c) for c in v.split()] for k, v in rampes.items()}
        self.ton = np.full((h, l), -1); self.mat = np.full((h, l), '', object); self.no = np.zeros((h, l), int)
        self.pieces, self.fixe = [], np.zeros((h, l), bool)

    def _masque(self, dessin):
        im = Image.new('L', (self.l * E, self.h * E)); dessin(ImageDraw.Draw(im))
        return np.asarray(im.resize((self.l, self.h), Image.BOX)) >= 127

    def forme(self, pts, vif=False):
        p = [q[:2] for q in pts] if vif else lisse(pts)
        return self._masque(lambda d: d.polygon([(x * E, y * E) for x, y in p], fill=255))

    def ruban(self, pts, l0, l1=None):
        """Forme allongée : mèche, manche, lanière. Largeur l0 au départ, l1 à l'arrivée."""
        l1 = l0 if l1 is None else l1; p = lisse(pts, False)
        def f(d):
            for i in range(len(p) - 1):
                for t in np.arange(0, 1.01, .5 if len(p) > 4 else .02):
                    x, y = (p[i][k] + (p[i + 1][k] - p[i][k]) * t for k in (0, 1)); r = (l0 + (l1 - l0) * (i + t) / len(p)) / 2 * E
                    d.ellipse([x * E - r, y * E - r, x * E + r, y * E + r], fill=255)
        return self._masque(f)

    def piece(self, nom, mat, m, ton=2):
        self.pieces.append((nom, mat)); n = len(self.pieces)
        self.ton[m] = ton; self.mat[m] = mat; self.no[m] = n; self.fixe[m] = False
        return n

    def tache(self, ton, m, n=None):
        """Ombre ou lumière : ne déborde jamais de la pièce (la dernière par défaut)."""
        self.ton[m & (self.no == (n or len(self.pieces)))] = ton

    def points(self, mat, ton, *xy):
        for x, y in xy: self.ton[y, x], self.mat[y, x], self.fixe[y, x] = ton, mat, True; self.no[y, x] = self.no[y, x] or 1

    def rendu(self, sans_ligne=()):
        """Lignes entre pièces (posées sur la pièce de derrière) puis contour extérieur."""
        h, l = self.h, self.l; t = self.ton.copy(); plein = self.no > 0
        for y, x in zip(*np.nonzero(plein)):
            if self.fixe[y, x]: continue
            n = self.no[y, x]
            for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= v < h and 0 <= u < l and self.no[v, u] > n:
                    a, b = self.pieces[self.no[v, u] - 1][0], self.pieces[n - 1][0]
                    if (a, b) in sans_ligne or (a, '*') in sans_ligne: continue
                    t[y, x] = 0
        out = np.zeros((h, l, 4), np.uint8)
        for y, x in zip(*np.nonzero(plein)):
            r = self.R[self.mat[y, x]]; out[y, x] = (*r[min(t[y, x], len(r) - 1)], 255)
        bord = out.copy()
        for y in range(h):
            for x in range(l):
                if plein[y, x]: continue
                for v, u, haut in ((y + 1, x, 1), (y, x - 1, 0), (y, x + 1, 0), (y - 1, x, 0)):
                    if 0 <= v < h and 0 <= u < l and plein[v, u]:
                        r = self.R[self.mat[v, u]]; c = np.array(r[0], float)
                        c = c * .8 + np.array(r[1], float) * .2 if haut else c * .82
                        bord[y, x] = (*c.astype(int), 255); break
        return Image.fromarray(bord)
