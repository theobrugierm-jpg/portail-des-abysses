"""Théo articulé pour la scène de la plage : tête, buste et jambes du sprite validé (outils/theo/theo.py) ; bras, mains ouvertes et pan de ceinture redessinés à chaque pose.
pose(...) rend un tableau RVBA de 112 x 88, pieds en (56, 86). Angles en degrés : 0 = vers la droite, 90 = vers le bas, -90 = vers le haut."""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'theo'))
import theo as T
LA, HA, DX, DY = 112, 88, 28, 23                               # la case, et la place du sprite 64x64 dedans
PIED = (56, 86)
LIN, PEAU = (np.array([c[:3] for c in r], np.uint8) for r in (T.LIN, T.PEAU)); _Y, _X = np.mgrid[0:HA, 0:LA]

_t = T.TETE.strip('\n').split('\n')
TETES = {'ouvert': _t, 'mi': _t[:10] + ['...678lCCCCCCCCCl.', '...67lumCnnCCnnl.'] + _t[12:], 'clos': _t[:10] + ['...678lCCCCCCCCCl.', '...67lumCCCCCCCCl.', '....6lmuCnnCunnl.'] + _t[13:],
         'haut': _t[:10] + ['...678lCunnnCCnnl.', '...67lumCWtCCWtl.'] + _t[12:]}


def _grille(im, x0, y0, g):
    for j, l in enumerate(g if isinstance(g, list) else g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch not in '. ' and 0 <= y0 + j < HA and 0 <= x0 + i < LA: im[y0 + j, x0 + i] = T.C[ch]


def _membre(im, pts, r):
    val = np.full((HA, LA), -1)
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya) or 1; u = np.clip(((_X - xa) * (xb - xa) + (_Y - ya) * (yb - ya)) / g ** 2, 0, 1); ray = ra + (rb - ra) * u; dx, dy = _X - xa - u * (xb - xa), _Y - ya - u * (yb - ya); m = np.hypot(dx, dy) <= ray
        e = (dx * .6 - dy * .8) / ray; val[m] = np.where(e > .05, 3, np.where(e > -.5, 2, 1))[m]
    m = val >= 0; q = np.pad(m, 1); bord = m & ~(q[1:-1, 2:] & q[1:-1, :-2] & q[2:, 1:-1] & q[:-2, 1:-1]); val[bord] = 0; im[m, :3] = r[val[m]]; im[m, 3] = 255


def _main(im, x, y, a, ouverte):
    """Main vue de côté : paume ronde ; ouverte, trois doigts qui prolongent le bras et un pouce."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); pts = [[(x, y, 2.6), (x + c, y + s, 2.5)]]
    if ouverte: pts = [[(x, y, 2.5), (x + 1.5 * c, y + 1.5 * s, 2.3)]] + [[(x + 2 * c, y + 2 * s, 1.3), (x + 5.2 * math.cos(math.radians(a + d)), y + 5.2 * math.sin(math.radians(a + d)), 1.0)] for d in (-16, 14)] + [[(x, y - 1, 1.2), (x + 3.4 * math.cos(math.radians(a - 58)), y + 3.4 * math.sin(math.radians(a - 58)), .9)]]
    k = np.zeros((HA, LA), bool); val = np.full((HA, LA), 2)
    for (xa, ya, ra), (xb, yb, rb) in pts:
        g = math.hypot(xb - xa, yb - ya) or 1; u = np.clip(((_X - xa) * (xb - xa) + (_Y - ya) * (yb - ya)) / g ** 2, 0, 1); dx, dy = _X - xa - u * (xb - xa), _Y - ya - u * (yb - ya); m = np.hypot(dx, dy) <= ra + (rb - ra) * u; k |= m; val[m & (dx * .6 - dy * .8 > .3)] = 3
    q = np.pad(k, 1); bord = k & ~(q[1:-1, 2:] & q[1:-1, :-2] & q[2:, 1:-1] & q[:-2, 1:-1]); val[bord & (val == 2)] = 1; dehors = (q[1:-1, 2:] | q[1:-1, :-2] | q[2:, 1:-1] | q[:-2, 1:-1]) & ~k; im[dehors, :3] = PEAU[0]; im[k, :3] = PEAU[val[k]]; im[dehors | k, 3] = 255


HAUT_BRAS, AVANT = 7., 8.5
def bras(a, b, loin, dy=0, dx=0):
    """Épaule, coude, main dans la case."""
    x, y = (DX + 34 + dx, DY + 28.5 + dy) if loin else (DX + 19.5 + dx, DY + 28.5 + dy); ca, sa, cb, sb = (f(math.radians(q)) for q in (a, b) for f in (math.cos, math.sin)); cx, cy = x + HAUT_BRAS * ca, y + HAUT_BRAS * sa
    return (x, y), (cx, cy), (cx + AVANT * cb, cy + AVANT * sb)


def pose(pres=(100, 78), loin=(78, 62), ouvert=(0, 0), yeux='ouvert', tete=(0, 0), souffle=0, ecart=0, vent=0., t=0.):
    """pres, loin : angles (bras, avant-bras). ouvert : mains ouvertes ? souffle : 0 ou 1 px (poitrine gonflée = 0). ecart : jambes écartées de n px. vent : -1 à 1."""
    im = np.zeros((HA, LA, 4), np.uint8); J = T.JAMBES.strip('\n').split('\n'); c = 12
    _grille(im, DX + 14 - ecart, DY + 40, [l[:c] if j > 4 else l[:c + 1] for j, l in enumerate(J)]); _grille(im, DX + 14 + c, DY + 40, [l[c:] for l in J])
    if ecart: _grille(im, DX + 14 + c - ecart, DY + 40, [l[c - 4:c + 1] for l in J[:5]])
    def un(loin_, ang, o):
        e, cd, mn = bras(*ang, loin_, souffle); _membre(im, [(*cd, 2.8), (*mn, 2.1)], PEAU); _main(im, *mn, ang[1], o); _membre(im, [(*e, 3.9), (cd[0] + .8 * math.cos(math.radians(ang[1])), cd[1] + .8 * math.sin(math.radians(ang[1])), 3.5)], LIN)
    un(True, loin, ouvert[1]); _grille(im, DX + 16, DY + 24 + souffle, T.BUSTE)
    p = T.PAN.strip('\n').split('\n'); f = vent * 2.2                      # le pan de ceinture flotte, plus loin vers le bout
    for j, l in enumerate(p): _grille(im, DX + 10 + round(f * j / 3 + .8 * math.sin(t * 5 - j * .8)), DY + 37 + j, [l])
    fo = T.FOULARD.strip('\n').split('\n')
    for j, l in enumerate(fo): _grille(im, DX + 20 + (round(f * (j - 4) / 3 + .6 * math.sin(t * 6 - j)) if j > 4 else 0), DY + 21 + j + souffle, [l])
    _grille(im, DX + 18 + tete[0], DY + 4 + tete[1] + souffle, TETES[yeux])
    un(False, pres, ouvert[0]); return im


def mains(pres, loin, souffle=0):
    """Place des mains par rapport au pied (x, y vers le bas)."""
    return [(m[0] - PIED[0], m[1] - PIED[1]) for m in (bras(*pres, False, souffle)[2], bras(*loin, True, souffle)[2])]


def affaires():
    """Sa canne plantée dans le sable, son filet et sa pêche posés à côté."""
    a = Image.new('RGBA', (64, 64)); T.couches(a, 'canne'); b = Image.new('RGBA', (64, 64)); T.couches(b, 'filet'); return np.array(a), np.array(b)


def au_soir(a, k=1., eau=0.):
    """Lumière du couchant, soleil à droite et derrière : ombres violettes, liseré d'or. eau : lueur bleue de l'eau qui tourne."""
    f = a.astype(float); v = a[..., 3] > 0; r = np.pad(v, 1); f[..., :3] = f[..., :3] * (.90, .76, .84) + (10, 4, 16); f[..., :3] += np.array((-4, 12, 16)) * eau
    lat, haut = v & ~r[1:-1, 2:], v & ~r[:-2, 1:-1]
    for m, q in ((lat, .62), (haut & ~lat, .36)): f[m, :3] = f[m, :3] * (1 - q * k) + np.array((255, 206, 128)) * q * k
    return np.uint8(np.clip(f, 0, 255))


if __name__ == '__main__':
    P = [dict(), dict(yeux='clos', souffle=1), dict(loin=(40, 0), ouvert=(0, 1), yeux='mi'), dict(loin=(20, -30), pres=(70, 10), ouvert=(1, 1)), dict(pres=(170, -130), loin=(0, -50), ouvert=(1, 1), ecart=2, yeux='clos', tete=(-1, 0)), dict(pres=(-150, -110), loin=(-30, -70), ouvert=(1, 1), ecart=2, yeux='haut'), dict(pres=(60, -60), loin=(50, -40), ouvert=(1, 1), yeux='clos', tete=(0, 1))]
    o = np.full((HA, LA * len(P), 3), (150, 130, 150), np.uint8)
    for i, q in enumerate(P): a = au_soir(pose(**q)); m = a[..., 3] > 0; o[:, i * LA:(i + 1) * LA][m] = a[..., :3][m]
    Image.fromarray(o).resize((o.shape[1] * 2, HA * 2), 0).save(sys.argv[1])
