"""Le vent dans les décors de jour du chapitre 1 : camp, carrefour, montée (Théo, 29/12/2026 : ils étaient figés alors qu'on y entend du vent).
L'ancienne méthode cherchait l'herbe à sa couleur exacte, or la lumière du soir l'avait déjà changée. Ici, le décor est redessiné à chaque image et ce sont
les plantes elles-mêmes qui penchent, avant la lumière : tout reste à sa place dans la profondeur. Une seule rafale traverse l'image (../moteur/mouvement.py).
L'herbe noire, elle, ne bouge pas : le vent ne la touche pas. Au repos, le décor est exactement celui validé par Théo.
Usage : voir decors_faille.py."""
import functools, math, os, random, sys
import numpy as np
from scipy import ndimage as nd
import camp as K
from camp import B, D, Toile, hx, X0, Y0, L, H, P, SX, SY, xx, yy
sys.path.append(os.path.join(K.ICI, '..', 'moteur'))
from mouvement import Vent, ressort_boucle
N, DUREE = 32, 32 / 7                                       # images, et secondes au rythme de tableau.js (7 images par seconde)
VIDE = np.array((1, 254, 3), np.uint8)
@functools.lru_cache(400)
def _bruit(*a): q = _fin(*a); q.flags.writeable = False; return q
_fin = D.bruit; D.bruit = _bruit                            # les mêmes hasards servent à toutes les images : calculés une seule fois
_brut = {n: getattr(D, n) for n in ('fougere', 'herbes', 'buisson', 'hetre', 'rocher')}; _drapeau = K.drapeau


class Souffle:
    """Remplace, le temps d'un dessin, les pinceaux des plantes par les mêmes, poussés par le vent. force : 0 (repos) à 1,3."""
    def __init__(s, force): s.vent, s.n, s.memo, s.faits, s.force = Vent(L, force, -1, .5, .16, .4), 0, {}, {}, force
    def penche(s, x, f, amorti=.4):
        """Poussée à l'endroit x, image s.n : raide = vif, souple = lent."""
        q = int(np.clip(x, 0, L)) // 8 * 8; c = (q, f)
        if c not in s.memo: s.memo[c] = s.vent.reponse(q, N, f, amorti, 0, DUREE)
        return s.memo[c][s.n]

    def seul(s, nom, *a):
        """Un pinceau joué sur une toile vide : (image, ce qu'il a peint)."""
        cle = (nom, *[q if np.isscalar(q) else str(np.shape(q)) for q in a])
        if cle not in s.faits: c = Toile(L, H); c.px[:] = VIDE; _brut[nom](c, *a); s.faits[cle] = c.px, (c.px != VIDE).any(2)
        return s.faits[cle]

    def pousser(s, t, px, m, d):
        """Pose px là où m, chaque pixel décalé de d colonnes."""
        y, x = np.nonzero(m); X = x + np.round(d[y, x]).astype(int); ok = (X >= 0) & (X < L); t.px[y[ok], X[ok]] = px[y[ok], x[ok]]

    def fougere(s, t, x, y, g, l=13):
        px, m = s.seul('fougere', x, y, g, l); s.pousser(t, px, m, s.penche(x, 1.5) * 5. * l / 14 * np.clip((y - yy) / (l * .8), 0, 1.3) ** 1.5)

    def buisson(s, t, x, y, w, h, g, *r):
        px, m = s.seul('buisson', x, y, w, h, g, *r); s.pousser(t, px, m, s.penche(x, .9) * 2.2 * np.clip((y - yy) / h, 0, 1))

    def herbes(s, t, k, vides):
        px, m = s.seul('herbes', k, vides); lab, _ = nd.label(m, np.ones((3, 3))); d = np.zeros((H, L))
        for i, (sy, sx) in enumerate(nd.find_objects(lab), 1):
            if sy.stop - sy.start > 1: d[sy, sx] += (lab[sy, sx] == i) * (yy[sy, sx] < sy.stop - 1) * s.penche(sx.start, 2.2) * (1.4 + 1.2 * (sy.start - 62 - Y0) / 220)
        s.pousser(t, px, m, d)

    def hetre(s, t, *a): px, m = s.seul('hetre', *a); t.px[m] = px[m]
    def rocher(s, t, *a): px, m = s.seul('rocher', *a); t.px[m] = px[m]

    def drapeau(s, t, x, y, n, k=1.):
        """Le même petit drapeau, dont le tissu ondule depuis la hampe. Les traits à l'encre suivent."""
        K.ombre(t, x + 3, y, 7 * k, 2); c = Toile(L, H); K.ligne(c, x, y - 30 * k, x, y, K.BOIS[4]); K.ligne(c, x + 1, y - 30 * k, x + 1, y, K.BOIS[2])
        f = Toile(L, H); f.aplat(P((x + 2, y - 30 * k), (x + 20 * k, y - 27 * k), (x + 17 * k, y - 21 * k), (x + 20 * k, y - 15 * k), (x + 2, y - 17 * k)), K.TOILE[4]); K.ligne(f, x + 2, y - 17 * k, x + 20 * k, y - 15 * k, K.TOILE[2])
        for i in range(n): K.ligne(f, x + (4 + 2.4 * i) * k, y - 26 * k, x + (4 + 2.4 * i) * k, y - 20 * k, hx('1c1a24'))
        p = s.penche(x + X0, 2.); j, i = np.nonzero(f.op); u = np.clip((i - X0 - x - 2) / (18 * k), 0, 1.1)
        J = j + np.round(u * (.4 + 1.6 * min(1, abs(p))) * np.sin(2 * math.pi * (3 * s.n / N - u * .8) + x) * (s.force > 0)).astype(int); c.px[J, i] = f.px[j, i]; c.op[J, i] = True
        c.contour(hx('14101a')); t.px[c.op] = c.px[c.op]

    def image(s, dessin, n):
        s.n = n; v = np.array([s.penche(x, .8) for x in range(L)]); B.HOULE = 3.4 * nd.gaussian_filter1d(v, 5) * np.sin(np.arange(L) / 7. + 2 * math.pi * n / N) if s.force else None
        try:
            K.drapeau = s.drapeau; [setattr(D, q, getattr(s, q)) for q in _brut]; return dessin()
        finally: K.drapeau = _drapeau; [setattr(D, q, v) for q, v in _brut.items()]; B.HOULE = None


def envol(a, n, force, g=3, combien=7):
    """Quelques feuilles sèches que la rafale emporte, et les poussières de lumière d'avant."""
    r = random.Random(g); u0 = n / N
    for i in range(combien):
        x0, y0, h, dep = r.uniform(120, L + 60), r.uniform(Y0 + 96, H - 26), r.uniform(10, 34), r.uniform(.05, .6); u = (u0 - dep) % 1 / .42
        if u >= 1: continue
        x = round(x0 - (60 + 90 * force) * u ** .9); y = round(y0 - h * math.sin(math.pi * u) ** .8 + 3 * math.sin(u * 14 + i)); c = hx(('c08038', 'd8a048', '9c6430')[i % 3])
        if 1 <= x < L - 2 and 0 <= y < H - 1: a[y, x] = c; a[y, x + 1] = c; a[y + (1 if int(u * 12) % 2 else 0), x + 1 - int(u * 12) % 2] = c
    r = random.Random(6)
    for i in range(16):
        x0, y0, f = r.uniform(110, 300), r.uniform(34, 130), r.randrange(16); u = (u0 + f / 16) % 1; x, y = x0 + 5 * math.sin(u * 2 * math.pi) - 6 * u, y0 - 11 * u
        if math.sin(u * math.pi) > .35: a[int(y) + Y0, int(x) + X0] = (232, 246, 170)
    return a


def boucle(dessin, force):
    s = Souffle(force); return lambda n: envol(s.image(dessin, n), n, force)
