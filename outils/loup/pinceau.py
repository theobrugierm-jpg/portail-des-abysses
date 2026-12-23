"""Pinceau commun à la scène du loup : masses ombrées par paquets, aplats, traits, contour sombre.
Même méthode que ../machefer/machefer.py, sur une toile rectangulaire. Demande numpy, Pillow et scipy."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

Z = 8                                                  # finesse du tracé avant réduction
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
rampe = lambda s: [hx(c) for c in s.split()]
LUM = np.array([-.42, -.72, .58])                      # soleil en haut à gauche, pour toute la scène


def courbe(pts, n=10):
    """Courbe fermée passant par les points (Catmull-Rom)."""
    p = np.array(pts, float); out = []
    for i in range(len(p)):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out


def meches(h, l, angle, graine, long=5, large=1.5):
    """Paquets de poils orientés : un bruit étiré dans le sens du poil."""
    b = np.random.default_rng(graine).normal(size=(h, l)); a = np.radians(angle); y, x = np.mgrid[-9:10, -9:10]
    u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
    k = np.exp(-(u / long) ** 2 - (v / large) ** 2); k -= k.mean()
    b = nd.convolve(b, k, mode='wrap'); return b / b.std()


class Toile:
    def __init__(s, l, h):
        s.l, s.h = l, h; s.px = np.zeros((h, l, 3), np.uint8); s.op = np.zeros((h, l), bool)

    def masque(s, pts, touffes=(), doux=True):
        im = Image.new('L', (s.l * Z, s.h * Z)); d = ImageDraw.Draw(im)
        d.polygon([(x * Z, y * Z) for x, y in (courbe(pts) if doux else pts)], fill=255)
        for t in touffes: d.polygon([(x * Z, y * Z) for x, y in t], fill=255)
        return np.array(im.resize((s.l, s.h), Image.BOX)) > 120

    def aplat(s, pts, c, doux=False, dans=None):
        """Forme unie. dans : ne peint qu'à l'intérieur de ce masque."""
        m = s.masque(pts, doux=doux)
        if dans is not None: m &= dans
        s.px[m] = c; s.op |= m; return m

    def masse(s, m, r, rond=9, angle=100, graine=1, poil=.07, biais=0, trait=0, seuils=(.30, .56, .80, .955)):
        """Masse bombée : r = rampe de 6 tons (contour, puis de l'ombre au reflet). trait : ligne sombre devant une autre pièce."""
        d = np.minimum(nd.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1], rond)
        z = nd.gaussian_filter(np.sqrt(np.maximum(0, rond ** 2 - (rond - d) ** 2)), 1.4); gy, gx = np.gradient(z)
        n = np.dstack([-gx, -gy, np.ones_like(z)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        L = n @ (LUM / np.linalg.norm(LUM)) + biais + (poil * meches(s.h, s.l, angle, graine) if poil else 0)
        T = np.where(m, np.digitize(L, seuils) + 1, 0)
        for _ in range(2):                             # aucun pixel seul : il prend le ton majoritaire
            T2 = T.copy()
            for y, x in zip(*np.nonzero(m)):
                v = T[max(0, y - 1):y + 2, max(0, x - 1):x + 2]; c = np.bincount(v[v > 0], minlength=7)
                if c[T[y, x]] <= 2: T2[y, x] = c.argmax()
            T = T2
        s.px[m] = np.array(r, np.uint8)[np.clip(T[m], 1, 5)]
        if trait is not None:
            bord = m & ~nd.binary_erosion(m) & nd.binary_dilation(s.op & ~m); s.px[bord] = r[trait]
        s.op |= m; return m

    def trait(s, pts, c, e=1):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, round(max(abs(x1 - x0), abs(y1 - y0))))
            for i in range(n + 1): s.pt(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c, e)

    def pt(s, x, y, c, e=1):
        if 0 <= x < s.l and 0 <= y < s.h: s.px[y:y + e, x:x + e] = c; s.op[y:y + e, x:x + e] = True

    def dessin(s, x0, y0, lignes, cle):
        for j, l in enumerate(lignes):
            for i, c in enumerate(l):
                if c in cle: s.pt(x0 + i, y0 + j, cle[c])

    def contour(s, c):
        """Contour extérieur d'un pixel, posé dehors pour ne rien manger du dessin."""
        b = nd.binary_dilation(s.op) & ~s.op; s.px[b] = c; s.op |= b; return s

    def image(s): return Image.fromarray(np.dstack([s.px, s.op * np.uint8(255)]), 'RGBA')
