# Ce qui bouge dans Roc-aux-Cerfs. IMAGE va de 0 à NB - 1 ; tout est périodique, donc la boucle n'a pas de coupure.
# P = phase rapide (deux tours par boucle, comme batiments_ardance.py), L = phase lente (un seul tour : bêtes, vent, eau, brume).
import os, math
import numpy as np

NB = 32
IMAGE = int(os.environ.get('IMAGE', 0)) % NB; P, L = IMAGE % 16 / 16, IMAGE / NB


def vite(k=1, dec=0.0): return math.sin(2 * math.pi * (k * P + dec))
def lent(k=1, dec=0.0): return math.sin(2 * math.pi * (k * L + dec))


def glisse(u, pas, cases, dec=0):
    """Numéro de case d'un motif qui avance de `cases` cases par boucle : écume, courant. dec décale chaque filet."""
    return np.mod(np.floor(np.asarray(u, float) / pas - L * cases + dec), cases)


def tete(k, haut=0, bas=8):
    """Une bête broute, relève la tête, recommence ; k décale chaque animal."""
    return round(haut + (bas - haut) * min(1, max(0, .5 + 1.6 * lent(1, k * .37))))


def respirer(t, dec=0.0, coupe=.45):
    """Le haut du sprite descend d'un pixel à l'expiration (coupe = part de la hauteur, depuis le haut, qui bouge)."""
    if lent(1, dec) > 0: return t
    ys = np.nonzero(t.a[..., 3].any(1))[0]; y0, y1 = ys[0], ys[0] + int((ys[-1] - ys[0]) * coupe); a = t.a.copy(); a[y0 + 1:y1 + 1] = t.a[y0:y1]; a[y0] = 0; t.a = a; return t


def vent(t, force=1.0, dec=0.0, bas=8):
    """Un arbre se penche : décalage par rangées, nul au pied, plus fort à la cime."""
    ys = np.nonzero(t.a[..., 3].any(1))[0]; h = t.oy - bas - ys[0]; a = t.a.copy(); o = force * (.6 * lent(1, dec) + .4 * lent(2, dec * 1.7))
    for y in range(ys[0], t.oy - bas):
        d = round(o * ((t.oy - bas - y) / h) ** 1.4)
        if d: a[y] = np.roll(t.a[y], d, 0)
    t.a = a; return t


def flotter(t, x0, y0, x1, y1, amp=1.6, dec=0.0):
    """Une étoffe pendue ondule entre ces bornes (coordonnées du sprite) : le haut reste fixe, le bas suit avec retard."""
    a = t.a.copy(); A, B = t.ox + x0, t.ox + x1 + 1
    for y in range(y0, y1 + 1):
        k = (y - y0) / max(1, y1 - y0); d = round(amp * k * vite(1, dec - k * .5)); r = t.a[t.oy + y, A:B]
        if d: a[t.oy + y, A:B] = np.where(r[:, 3:] > 0, np.roll(r, d, 0), r) if abs(d) else r
    t.a = a; return t


def feuilles(d, n, graine, larg, haut, coul, y0=0):
    """Aiguilles de mélèze emportées par le vent : chacune fait son petit trajet puis recommence."""
    r = np.random.default_rng(graine)
    for _ in range(n):
        x, y, dec, v, s = r.uniform(-30, larg), r.uniform(y0, haut), r.random(), r.uniform(26, 60), r.uniform(1, 4); c = tuple(int(q) for q in coul[int(r.integers(len(coul)))]); k = (L + dec) % 1
        if .04 < k < .96: X, Y = round(x + v * k), round(y + v * .8 * k + s * math.sin(k * 12)); d.line([(X, Y), (X + int(k * 20) % 2, Y)], fill=c)
