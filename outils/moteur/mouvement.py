"""Moteur commun, 2/4 : ce qui bouge. Tout est écrit pour une boucle : u va de 0 à 1, et l'image 1 est l'image 0.
- `Vent` : une seule rafale qui TRAVERSE le décor. Tout le monde l'écoute (herbe, feuillages, linge, lanterne, feuilles mortes), chacun à son heure ;
- `ressort_boucle` : ce qui est souple répond en retard, dépasse, puis revient (cheveux, cape, lanterne pendue) ;
- `bruit_boucle` : hasard lisse qui se referme (flammes, reflets) ; `vacille` : force d'une flamme, par petits crans ;
- `plier`, `tourner` : déformer un sprite sans flou ni pixel perdu.
Règles et sources : GUIDE-MOTEUR.md."""
import math
import numpy as np

TAU = 2 * math.pi


def bruit_boucle(u, graine=0, rayon=.6, n=6):
    """Hasard lisse entre -1 et 1 qui reprend à l'identique en u = 1 : un petit cercle parcouru dans un champ de vagues (« boucle circulaire »).
    u : nombre ou tableau. rayon : agitation (0,3 calme, 1,5 nerveux)."""
    r = np.random.default_rng(graine); s = 0.; u = np.asarray(u, float); x, y = rayon * np.cos(TAU * u), rayon * np.sin(TAU * u)
    for _ in range(n): f, a, p = r.uniform(.6, 2.6), r.uniform(0, TAU), r.uniform(0, TAU); s = s + np.sin(f * (x * math.cos(a) + y * math.sin(a)) * 2 + p)
    return s / n ** .5 / 1.3


def ressort_boucle(cible, f=1.6, amorti=.35, elan=0., duree=6., tours=4):
    """Suit `cible` (une valeur par image de la boucle) comme un objet souple.
    f : vivacité en Hz (lanterne lourde 0,8 ; mèche 2,5). amorti : < 1 dépasse et revient, 1 suit sans dépasser. elan : < 0 part d'abord à l'opposé.
    Tourne plusieurs fois à vide pour que la boucle se referme."""
    c = np.asarray(cible, float); n = len(c); sous = 8; dt = duree / n / sous
    k1, k2, k3 = amorti / (math.pi * f), 1 / (TAU * f) ** 2, elan * amorti / (TAU * f); k2 = max(k2, dt * dt / 2 + dt * k1 / 2, dt * k1)
    y, v, sortie = c[0], 0., np.zeros(n)
    for _ in range(tours):
        for i in range(n):
            a, b = c[i - 1], c[i]
            for j in range(sous): x = a + (b - a) * (j + 1) / sous; y += dt * v; v += dt * (x + k3 * (b - a) / sous / dt - y - k1 * v) / k2
            sortie[i] = y
    return sortie


class Vent:
    """Une rafale par boucle. force : 0 (aucun vent) à 1,5 (fort). sens : 1 vers la droite, -1 vers la gauche.
    large : largeur du décor en pixels. La rafale met `passe` (part de la boucle) à le traverser, puis tout se calme."""
    def __init__(s, large, force=.8, sens=1, passe=.5, epais=.16, fond=.16):
        s.large, s.force, s.sens, s.passe, s.epais, s.fond = large, force, sens, passe, epais, fond

    def __call__(s, x, u, graine=0):
        """Poussée au point x, à l'instant u. Attaque rapide, fin lente ; entre deux rafales il reste un souffle (`fond`)."""
        q = np.asarray(x, float) / s.large; q = q if s.sens > 0 else 1 - q; t = np.mod(u - q * s.passe, 1.)
        rafale = np.where(t < s.epais, np.sin(np.minimum(1, t / s.epais) * math.pi / 2) ** 2, np.exp(-(t - s.epais) / (1.1 * s.epais))) - math.exp(-(1 - s.epais) / (1.1 * s.epais))
        return s.sens * s.force * (np.maximum(0, rafale) + s.fond * bruit_boucle(u - q * s.passe, 7 + graine))

    def reponse(s, x, n, f=1.6, amorti=.35, graine=0, duree=6.):
        """Mouvement, image par image, d'un objet souple planté en x."""
        return ressort_boucle([float(s(x, i / n, graine)) for i in range(n)], f, amorti, duree=duree)


def vacille(n, graine=0, crans=3):
    """Force d'une flamme sur n images : entre 0 et crans - 1, jamais plus d'un cran d'écart entre deux images (sinon elle clignote)."""
    v = .5 + .5 * np.clip(.7 * bruit_boucle(np.arange(n) / n, graine, 1.6) + .5 * bruit_boucle(np.arange(n) / n, graine + 9, 4.), -1, 1)
    k = np.clip(np.floor(v * crans), 0, crans - 1).astype(int)
    for _ in range(2 * n):
        for i in range(n):
            if k[i] - k[i - 1] > 1: k[i] = k[i - 1] + 1
            if k[i - 1] - k[i] > 1: k[i] = k[i - 1] - 1
    return k


def plier(a, d, pied=0, souplesse=1.7):
    """Penche un sprite de d pixels au sommet ; le pied ne bouge pas. Rend (image élargie, marge ajoutée à gauche). a : 2D (indices) ou RVBA."""
    h = a.shape[0]; m = 1 + int(abs(d) + 1); b = np.zeros((h, a.shape[1] + 2 * m, *a.shape[2:]), a.dtype); haut = max(1, h - pied)
    for y in range(h):
        k = int(round(d * max(0, (h - pied - y) / haut) ** souplesse)); b[y, m + k:m + k + a.shape[1]] = a[y]
    return b, m


def _double(a):
    """Agrandit deux fois en suivant les diagonales (Scale2x) : sert à `tourner`."""
    p = np.pad(a, 1, mode='edge'); C, H, B, G, D = p[1:-1, 1:-1], p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]; ok = (H != B) & (G != D)
    r = np.zeros((a.shape[0] * 2, a.shape[1] * 2), a.dtype)
    r[::2, ::2] = np.where(ok & (G == H), G, C); r[::2, 1::2] = np.where(ok & (H == D), D, C); r[1::2, ::2] = np.where(ok & (G == B), G, C); r[1::2, 1::2] = np.where(ok & (B == D), D, C); return r


def tourner(a, degres, centre=None, marge=0):
    """Tourne un sprite d'indices sans pixel perdu ni couleur nouvelle (méthode RotSprite : agrandir ×8 en suivant les diagonales, tourner, puis voter).
    centre = (x, y) reste à la même place. Garder les angles par pas de 5 à 10° : en dessous, le contour frémit d'une image à l'autre."""
    a = np.pad(a, marge); h, l = a.shape; cx, cy = [q + marge for q in centre] if centre else ((l - 1) / 2, (h - 1) / 2); g = _double(_double(_double(a)))
    t = math.radians(degres); co, si = math.cos(t), math.sin(t); y, x = np.mgrid[0:h, 0:l]; votes = []
    for dy in (-.31, 0, .31):
        for dx in (-.31, 0, .31):
            X, Y = x + dx - cx, y + dy - cy; i = np.floor((cx + X * co + Y * si + .5) * 8).astype(int); j = np.floor((cy - X * si + Y * co + .5) * 8).astype(int)
            ok = (i >= 0) & (j >= 0) & (i < l * 8) & (j < h * 8); votes.append(np.where(ok, g[np.clip(j, 0, h * 8 - 1), np.clip(i, 0, l * 8 - 1)], 0))
    v = np.sort(np.array(votes), 0); n = np.array([(v == q).sum(0) for q in v]); return np.take_along_axis(v, n.argmax(0)[None], 0)[0]
