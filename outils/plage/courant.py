"""La magie de courant de Théo : une eau qui ne tombe pas, elle suit un lit invisible. Rubans, poissons, baleine, gouttes.
Un « lit » est un chemin dans l'espace (x, y, z) autour des pieds de Théo : x vers la droite, y vers le bas (négatif = en l'air), z vers nous.
L'eau occupe un morceau du lit, de la queue à la tête, et le parcourt : c'est ce qui la fait couler. Demande numpy et scipy."""
import math
import numpy as np
from scipy.spatial import cKDTree
hx = lambda t: np.array([[int(c[k:k + 2], 16) for k in (0, 2, 4)] for c in t.split()], float)
EAU = hx('1d5674 2f86a0 56b2be 9adfd8 e6fbf0 ffe7a6'); FORCE = np.array((.86, .66, .60, .80, 1., 1.))     # tons, et part du ton sur le fond (l'eau laisse voir derrière)
PENTE = .30                                                    # le sol est vu un peu de haut : z descend dans l'image


class Vue:
    """Où sont les pieds de Théo dans l'image, et à quelle échelle."""
    def __init__(s, x, y, e=1.): s.x, s.y, s.e = x, y, e
    def __call__(s, p): p = np.asarray(p, float); return np.stack([s.x + s.e * p[..., 0], s.y + s.e * (p[..., 1] + PENTE * p[..., 2])], -1)


def _corps(q, wu, wd, forme):
    """Pixels d'un corps souple le long des points q (n, 2). wu, wd : largeur du dos et du ventre. Rend (forme, position le long, travers de -1 à 1, distance au bord en px)."""
    h, l = forme; m = max(wu.max(), wd.max()) + 1; x0, x1 = int(max(0, q[:, 0].min() - m)), int(min(l, q[:, 0].max() + m + 1)); y0, y1 = int(max(0, q[:, 1].min() - m)), int(min(h, q[:, 1].max() + m + 1))
    if x0 >= x1 or y0 >= y1 or len(q) < 3: return None
    yy, xx = np.mgrid[y0:y1, x0:x1]; d, i = cKDTree(q).query(np.stack([xx.ravel(), yy.ravel()], 1), distance_upper_bound=m); ok = i < len(q); i = np.where(ok, i, 0)
    t = np.gradient(q, axis=0); t /= np.maximum(1e-6, np.hypot(*t.T))[:, None]; dx, dy = xx.ravel() - q[i, 0], yy.ravel() - q[i, 1]; cote = dx * -t[i, 1] + dy * t[i, 0]
    lon = dx * t[i, 0] + dy * t[i, 1]; w = np.where(cote > 0, wd[i], wu[i]); k = ok & (d <= w) & (np.abs(lon) < 1.5); return yy.ravel()[k], xx.ravel()[k], i[k], (np.sign(cote) * d / np.maximum(.5, w))[k], (w - d)[k], t[i[k]]


def _peindre(im, y, x, ton, voile=1.):
    f = (FORCE[ton] * voile)[:, None]; im[y, x] = np.uint8(im[y, x] * (1 - f) + EAU[ton] * f)


def ruban(im, vue, lit, queue, tete, larg, t, graine=0, devant=None, voile=1.):
    """Un filet d'eau vive : larg = demi-largeur au plus fort. devant : True, False (seulement la part devant ou derrière Théo) ou None (tout)."""
    if tete - queue < .04: return
    n = max(8, int((tete - queue) * 90)); u = np.linspace(queue, tete, n); p = lit(u); q = vue(p); s = np.linspace(0, 1, n); L = tete - queue
    w = larg * np.minimum(1, (s * L / .5)) ** .7 * np.minimum(1, (1 - s) * L / .16) ** .5 * (1 + .30 * np.sin(u * 9 - t * 5 + graine) + .14 * np.sin(u * 23 - t * 11)); w = np.maximum(.55, w * vue.e ** .6 * (1 + p[:, 2] / 260))
    k = np.ones(n, bool) if devant is None else (p[:, 2] >= 0) == devant
    for a, b in _suites(k):
        c = _corps(q[a:b], w[a:b], w[a:b], im.shape[:2])
        if c is None: continue
        y, x, i, v, bord, tg = c; uu = u[a:b][i]; haut = (v * np.stack([-tg[:, 1], tg[:, 0]], 1).T)          # vers où regarde la surface
        lum = -.7 * haut[1] + .55 * haut[0]; gros = w[a:b][i] > 1.5
        filet = np.sin(uu * 21 - t * 15 + 4 * v + graine); ton = np.where(lum > .42, 3, np.where(lum < -.45, 0, np.where(filet > .1, 2, 1))); ton = np.where((filet > .72) & (np.abs(v) < .6), 4, ton)
        ton = np.where((lum > .62) & (haut[0] > .25), 5, ton); ton = np.where(gros, ton, np.where(filet > .55, 4, np.where(filet > -.3, 3, 2))); _peindre(im, y, x, ton, voile)


def _suites(k):
    d = np.flatnonzero(np.diff(np.concatenate([[0], k.astype(int), [0]]))); return [(max(0, a - 1), min(len(k), b + 1)) for a, b in zip(d[::2], d[1::2]) if b - a > 1]


def poisson(im, vue, lit, u, t, long=20, graine=0, voile=1., devant=None):
    """Petit poisson d'eau : u = où est son nez sur le lit (en secondes de parcours)."""
    n = 30; e = .25; v = float(np.linalg.norm(lit(np.array([u + e]))[0] - lit(np.array([u - e]))[0]) / 2 / e) or 1; s = np.linspace(0, 1, n); p = lit(u - s[::-1] * long / v)
    if devant is not None and (p[n // 2, 2] >= 0) != devant: return
    q = vue(p); tg = np.gradient(q, axis=0); tg /= np.maximum(1e-6, np.hypot(*tg.T))[:, None]; r = 1 - s; q = q + np.stack([-tg[:, 1], tg[:, 0]], 1) * (1.8 * vue.e * r ** 2 * np.sin(t * 13 - r * 5 + graine))[:, None]
    w = np.interp(r, (0, .1, .3, .6, .8, .86, 1), (.6, 2.2, 3.1, 1.9, .8, 1.2, 3.4)) * vue.e * long / 20; c = _corps(q, w, w, im.shape[:2])
    if c is None: return
    y, x, i, v, bord, tg = c; rr = r[i]; k = ~((rr > .9) & (np.abs(v) < .45)); ton = np.where(tg[:, 0] * v > .35, 1, np.where(tg[:, 0] * v < -.35, 4, 3)); ton = np.where(bord < .7, np.where(tg[:, 0] * v > 0, 0, 4), ton)
    ton = np.where((rr > .10) & (rr < .17) & (np.abs(v + .2 * np.sign(tg[:, 0])) < .3), 0, ton); _peindre(im, y[k], x[k], ton[k], voile)


def baleine(im, vue, lit, u, t, long=124, voile=1.):
    """La baleine d'eau. Dos vers l'extérieur du virage. Rend ses pixels (y, x) : ils deviendront des gouttes."""
    n = 150; du = np.linspace(-4, 0, 400); pp = lit(u + du); ab = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(vue(pp) / vue.e, axis=0), axis=1))]); ab = ab[-1] - ab; s = np.linspace(1, 0, n)           # s : 0 au nez, 1 à la queue
    pu = np.interp(-s * long, -ab, du); q = vue(lit(u + pu)); tg = np.gradient(q, axis=0); tg /= np.maximum(1e-6, np.hypot(*tg.T))[:, None]; nor = np.stack([-tg[:, 1], tg[:, 0]], 1)
    q = q + nor * (6.5 * vue.e * s ** 1.8 * np.sin(1.9 * t - 2.6 * s))[:, None]; g = vue.e * long / 124; S = (0, .03, .09, .2, .36, .52, .68, .82, .92, 1)
    dos = np.interp(s, S, (1.5, 5.5, 8.5, 11, 12, 10.5, 7.2, 3.8, 1.9, 1.3)) * g; ventre = np.interp(s, S, (2.5, 7.5, 11, 14, 13.5, 9, 4.8, 2.6, 1.6, 1.3)) * g
    gauche = tg[:, 0].mean() < 0; wu, wd = (ventre, dos) if gauche else (dos, ventre); out = [[], []]            # cote > 0 = à droite du sens de marche
    tg = np.gradient(q, axis=0); tg /= np.maximum(1e-6, np.hypot(*tg.T))[:, None]; nor = np.stack([-tg[:, 1], tg[:, 0]], 1); sg = -1 if gauche else 1
    def aile(i, long_, large, angle, ton_haut):
        """Nageoire : une feuille qui part du point i du corps. angle : par rapport à l'arrière, positif vers le ventre."""
        a = -tg[i]; c, z = math.cos(angle), math.sin(angle) * sg; d = a * c + nor[i] * z; m = 22; f = np.linspace(0, 1, m); arc = np.linspace(0, 1, m) ** 2 * long_ * .22; pts = q[i] + nor[i] * sg * (ventre[i] * .55 if ton_haut else 0) + d * (f * long_)[:, None] + a * arc[:, None]
        w = np.maximum(.6, large * np.sin(math.pi * np.clip(.12 + .88 * f, 0, 1)) ** .7); return _corps(pts, w, w, im.shape[:2])
    bat = math.sin(1.9 * t - 2.2); plume = math.sin(1.9 * t - .6)
    for i, lo, la, an, th in ((2, 21 * g, 4.2 * g, .95 + .28 * bat, 0), (2, 21 * g, 4.2 * g, -.95 + .28 * bat, 0), (int(n * .73), 27 * g, 4.0 * g, .75 + .30 * plume, 1)):
        c = aile(i, lo, la, an, th)
        if c is None: continue
        y, x, _, v, bord, _t = c; _peindre(im, y, x, np.where(bord < .8, 3, np.where(np.abs(v) < .16, 2, 1)), voile); out[0].append(y); out[1].append(x)
        if th: aile_c = c
    c = _corps(q, wu, wd, im.shape[:2])
    if c is not None:
        y, x, i, v, bord, _t = c; v = v * sg; ss = s[i]; pos = ss * long                                          # v : -1 au dos, 1 au ventre
        f1 = np.sin(pos * .16 + 2.2 * np.sin(v * 3 + pos * .05) + t * 3.2); ton = np.where(v < -.45, 2, 1); ton = np.where(f1 > .78, 2 + (v < 0), ton); ton = np.where(v > .32, 2, ton)
        ton = np.where((v > .30) & (ss > .05) & (ss < .50) & (np.mod(v * 5.2, 1) < .30), 3, ton); ton = np.where((bord < 1.0), np.where(v < 0, 4, 0), ton); ton = np.where((bord < 2.1) & (bord >= 1.) & (v < -.2), 3, ton)
        gu = .30 + .5 * ss * 3; ton = np.where((ss < .17) & (np.abs(v - gu) < .06), 0, ton); _peindre(im, y, x, ton, voile); out[0].append(y); out[1].append(x)
        o = q[int(n * .84)] + nor[int(n * .84)] * sg * 2.6 * g; ex, ey = int(round(o[0])), int(round(o[1]))
        if 1 < ex < im.shape[1] - 3 and 1 < ey < im.shape[0] - 3: im[ey:ey + 2, ex:ex + 2] = (18, 46, 74); im[ey, ex] = (255, 246, 214)
        y, x, _, v, bord, _t = aile_c; _peindre(im, y, x, np.where(bord < .8, 4, np.where(np.abs(v) < .2, 3, 2)), voile)
    return np.concatenate(out[0]), np.concatenate(out[1])


def goutte(im, x, y, r, eclat=False):
    """Une goutte : r = 1 à 4 pixels de large, reflet d'or du côté du soleil."""
    x, y = int(round(x)), int(round(y)); h, l = im.shape[:2]
    if not (4 <= x < l - 5 and 4 <= y < h - 5): return
    if r <= 1: im[y, x] = EAU[5 if eclat else 3]; return
    if r == 2: im[y:y + 2, x:x + 2] = EAU[2]; im[y, x + 1] = EAU[5 if eclat else 4]; im[y + 1, x] = EAU[1]; return
    k = r / 2; j, i = np.mgrid[0:r, 0:r]; d = np.hypot(i - k + .5, j - k + .5); m = d <= k; v = (i - j) / r; ton = np.where(v < -.3, 1, np.where(v > .45, 3, 2)); ton[(d > k - 1) & (v < 0)] = 0 if r > 3 else 1; im[y:y + r, x:x + r][m] = EAU[ton[m]]
    c = max(1, r // 4); im[y + c, x + r - 1 - c] = EAU[5 if eclat else 4]
    if r > 4: im[y + r - 1 - c, x + c] = EAU[3]; im[y + c, x + r - 2 - c] = EAU[4]


def rond(im, x, y, a, l=9., doux=False):
    """Onde sur l'eau, a de 0 (naissance) à 1 (disparue)."""
    r = 2.4 + l * a; an = np.linspace(0, math.tau, int(8 + r * 7)); X, Y = np.round(x + r * np.cos(an)).astype(int), np.round(y + r * .32 * np.sin(an)).astype(int); k = (X >= 0) & (X < im.shape[1]) & (Y >= 0) & (Y < im.shape[0]); k &= (np.arange(len(an)) % 5 > a * 6 - 1.5); f = .85 * (1 - a) + .1
    im[Y[k], X[k]] = np.uint8(im[Y[k], X[k]] * (1 - f) + np.array((255, 236, 200)) * f)
