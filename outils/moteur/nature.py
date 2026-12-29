"""Moteur commun, 3/4 : la nature vue de côté. Sprites d'indices (couleurs.py) avec leur pied : `Sprite(a, ox, oy)`.
- `semis` : place arbres, buissons, fougères, touffes et fleurs comme ils poussent (distances propres à chaque espèce, bosquets, clairières), plus serrés au loin ;
- `feuillage`, `tronc`, `buisson`, `fougere`, `touffe`, `pierre` : dessinés par paquets, éclairés d'un seul côté ;
- `taches` : grandes zones calmes (sol, mousse), sans pixel isolé ; `courant` : eau qui coule le long d'un tracé, en boucle.
Règles et sources : GUIDE-MOTEUR.md. Demande numpy, Pillow et scipy."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from couleurs import TONS, propre

SOLEIL = (-.45, -.75)                                          # d'où vient la lumière : en haut à gauche


class Sprite:
    def __init__(s, a, ox, oy): s.a, s.ox, s.oy = a, ox, oy
    @property
    def larg(s): return s.a.shape[1]


def poser(im, a, x, y):
    """Colle une image d'indices, coin en (x, y) ; le 0 laisse voir le fond."""
    h, l = im.shape; hh, ll = a.shape; x0, y0, x1, y1 = max(0, x), max(0, y), min(l, x + ll), min(h, y + hh)
    if x0 < x1 and y0 < y1: q = a[y0 - y:y1 - y, x0 - x:x1 - x]; v = im[y0:y1, x0:x1]; v[q > 0] = q[q > 0]


def bruit(h, l, graine, sx, sy=None):
    b = nd.gaussian_filter(np.random.default_rng(graine).normal(size=(h, l)), (sy or sx, sx), mode='wrap'); return b / b.std()


def cerner(a, c):
    """Contour d'un pixel, dehors."""
    a = np.pad(a, 1); m = a > 0; b = nd.binary_dilation(m) & ~m; a[b] = c; return a


# ---------- où poussent les choses ----------
def semis(especes, zone, graine=0, essais=9000, interdit=None, echelle=lambda y: 1., aplati=.42):
    """especes = [(nom, écart entre deux de la même espèce, écart avec les autres, nombre voulu, attirance)], de la plus grande à la plus petite.
    Les grandes passent d'abord ; attirance > 0 : pousse près des plantes déjà là (bosquet), < 0 : préfère le vide, 0 : au hasard.
    zone = (x0, y0, x1, y1), interdit(x, y) → vrai là où rien ne pousse. echelle(y) rétrécit les écarts au loin ; aplati : le sol est vu en biais.
    Rend [(nom, x, y)] trié du fond vers l'avant."""
    r = random.Random(graine); x0, y0, x1, y1 = zone; P = []
    for nom, memes, autres, voulu, attire in especes:
        n = 0
        for _ in range(essais):
            if n >= voulu: break
            x, y = r.uniform(x0, x1), r.uniform(y0, y1); e = echelle(y)
            if interdit and interdit(x, y): continue
            pres = 9e9; libre = True
            for m, a, b, k in P:
                d = math.hypot(x - a, (y - b) / aplati); pres = min(pres, d / e)
                if d < (memes if m == nom else max(autres, k)) * e: libre = False; break
            if not libre: continue
            if attire > 0 and P and r.random() < attire and pres > 2.6 * max(autres, 6): continue
            if attire < 0 and pres < -attire * 40: continue
            P.append((nom, x, y, autres)); n += 1
    return sorted([(m, round(x), round(y)) for m, x, y, _ in P], key=lambda q: q[2])


# ---------- plantes ----------
FEUILLES = [np.array(q) for q in ([[1, 1, 0], [0, 1, 1]], [[0, 1, 1], [1, 1, 0]], [[1, 1, 1]], [[1, 1], [1, 0]], [[0, 1, 0], [1, 1, 1]], [[1, 1], [0, 1]])]


def feuillage(p, l, h, graine, matiere='feuille', clair=0, trous=0., boule=9):
    """Masse de feuilles : des boules empilées du fond vers l'avant ; le relief est dit par de petits paquets en forme de feuille, posés à la limite des tons."""
    r = random.Random(graine); L, H = l + 16, h + 16; T = np.full((H, L), -1); yy, xx = np.mgrid[0:H, 0:L]; f = bruit(H, L, graine, 1.3); n = max(4, int(1.9 * l * h / boule ** 2)); B = []
    for _ in range(n):
        a = r.uniform(0, math.tau); q = r.random() ** .55; B.append((L / 2 + math.cos(a) * q * (l / 2 - boule * .6), H / 2 + math.sin(a) * q * (h / 2 - boule * .5), boule * r.uniform(.6, 1.15)))
    B.sort(key=lambda b: -b[1] * .4 - b[2] * .5 + r.uniform(0, 4)); B.sort(key=lambda b: abs(b[0] - L / 2) / l + abs(b[1] - H / 2) / h, reverse=True)
    for i, (x, y, q) in enumerate(B):
        dx, dy = (xx - x) / q, (yy - y) / (q * .84); d = np.hypot(dx, dy) + .10 * f; m = d < 1; z = SOLEIL[0] * dx + SOLEIL[1] * dy + .28 * np.sqrt(np.clip(1 - d * d, 0, 1))
        base = 2.15 + clair - 1.5 * (y - H / 2) / h - .7 * (x - L / 2) / l; T[m] = np.clip(np.round(base + 1.25 * z - .25), 1, 4)[m]
    m = T >= 0; bord = nd.binary_dilation(T != np.roll(T, 1, 0)) & m
    for y, x in np.argwhere(bord):                              # les feuilles : au bord d'un ton, un petit paquet du ton voisin
        if r.random() < .16:
            q = r.choice(FEUILLES); a, b = q.shape; v = T[y:y + a, x:x + b]
            if v.shape == q.shape and (v >= 0).all(): v[q > 0] = min(4, max(1, T[y, x] + r.choice((1, 1, -1))))
    bord = m & ~nd.binary_erosion(m)
    for y, x in np.argwhere(bord):                              # silhouette dentelée, par paquets
        if r.random() < .13:
            q = r.choice(FEUILLES); a, b = q.shape; v = T[y - 1:y - 1 + a, x - 1:x - 1 + b]
            if v.shape == q.shape: v[(q > 0) & (v < 0)] = T[y, x]
    if trous: T[(bruit(H, L, graine + 5, 2.2) > 3 - 2.2 * trous) & (np.hypot((xx - L / 2) / l, (yy - H / 2) / h) > .2)] = -1
    a = np.where(T >= 0, p.tons(matiere, T), 0).astype(np.uint8); a = propre(a, 3); return Sprite(cerner(a, p.i(matiere, 0)), L // 2 + 1, H // 2 + 1)


def tronc(p, large, haut, graine, matiere='ecorce', mousse='mousse', penche=0.):
    """Tronc de hêtre : lisse, éclairé à gauche, racines, mousse du côté frais. haut = longueur visible au-dessus du pied."""
    r = random.Random(graine); m0 = int(large * 1.9) + 6; L, H = 2 * m0, haut + 8; w = large / 2; cx = lambda y: m0 + penche * (haut - y) / haut
    g = [(cx(0) - w * .92, -2), (cx(0) + w * .92, -2), (cx(haut * .8) + w, haut * .8), (m0 + w * 1.35, haut * .93)]; d = [(m0 - w * 1.35, haut * .93), (cx(haut * .8) - w, haut * .8)]
    rac = []; n = 4 if large > 9 else 3
    for i in range(n): x = m0 + w * (1.5 - 3. * i / (n - 1)) * r.uniform(1.1, 1.65); rac += [(x, haut + r.randint(0, 3)), (m0 + w * (1.0 - 2. * (i + .5) / (n - 1)), haut - 1)] if i < n - 1 else [(x, haut + 1)]
    im = Image.new('1', (L, H)); ImageDraw.Draw(im).polygon(g + rac + d, fill=1); m = np.array(im); yy, xx = np.mgrid[0:H, 0:L]
    v = (xx - (m0 + penche * (haut - yy) / haut)) / w; strie = bruit(H, L, graine, .7, 9); T = np.round(np.interp(v, (-1.2, -.75, -.3, .2, .7, 1.1), (3, 4.4, 3.5, 2.5, 1.6, 1)) + .42 * strie * (large > 8))
    a = np.where(m, p.tons(matiere, np.clip(T, 1, 5)), 0).astype(np.uint8)
    for _ in range(max(1, int(haut / 26))):                     # cernes et vieilles branches tombées
        y = r.randint(6, max(8, int(haut * .8))); x = int(m0 + penche * (haut - y) / haut - w * .4 + r.uniform(0, w * .6)); k = max(2, large // 4)
        a[y, x:x + k] = p.i(matiere, 1); a[y + 1, x + 1:x + k + 1] = p.i(matiere, 4) if large > 8 else a[y + 1, x + 1:x + k + 1]
    a[~m] = 0; a = propre(a, 4)
    f = m & (yy - haut + large * 1.0 + 3 * bruit(H, L, graine + 1, 2) - v * 4 * -1 * .5 > 0); a[f] = p.tons(mousse, np.clip(np.round(3.2 - 1.5 * v), 1, 4))[f]
    return Sprite(cerner(a, p.i(matiere, 0)), m0 + 1, haut + 1)


def fougere(p, l, graine, matiere='mousse'):
    r = random.Random(graine); S = 2 * l + 14; a = np.zeros((l + 12, S), np.uint8); b = l + 8
    for i, an in enumerate((-162, -18, -140, -40, -118, -62, -92)):
        X, Y, q = S / 2, float(b), math.radians(an + r.uniform(-8, 8)); lon = l * r.uniform(.8, 1.05); j = 0.
        while j < lon:
            X += math.cos(q); Y += math.sin(q) * .9; q += (.075 if math.cos(q) > 0 else -.075) * 14 / l; j += 1; f = round(l * .22 * math.sin(math.pi * min(1, (j + 2) / lon)))
            for u in range(-f, f + 1):
                y, x = round(Y + u), round(X); c = 4 if u == 0 else 1 if int(j) % 3 == 0 else 2 + (u < 0) + (i > 3 and u < 0)
                if 0 <= y < a.shape[0] and 0 <= x < S: a[y, x] = p.i(matiere, min(4, c))
    return Sprite(cerner(a, p.i(matiere, 0)), S // 2 + 1, b + 1)


def touffe(p, h, graine, matiere='herbe', ton=3, brins=None, epi=None):
    """Touffe d'herbe : des brins courbes qui partent d'un même pied. epi = indice de couleur d'une fleur au bout de quelques brins."""
    r = random.Random(graine); L = 2 * h + 8; a = np.zeros((h + 4, L), np.uint8); n = brins or r.randint(4, 7)
    for k in range(n):
        e = (k - (n - 1) / 2) / n; x0 = L / 2 + e * n * 1.15; p1 = e * h * 1.15 + r.uniform(-1, 1); hh = h * r.uniform(.6, 1) * (1 - .35 * abs(e)); x = x0
        for j in range(int(hh) + 1): u = j / max(1, hh); x = round(x0 + p1 * u * u); y = h + 2 - j; a[y, min(L - 1, max(0, x))] = p.i(matiere, ton - 1 + round(1.7 * u))
        if epi and k % 3 == 1: a[max(0, y - 1):y + 1, max(0, x - 1):x + 1] = epi
    return Sprite(a, L // 2, h + 2)


def fleur(p, h, graine, ton=3, coeur=('feu', 3)):
    """Deux ou trois corolles de quatre pétales sur leurs tiges ; au loin (h < 6), une corolle de deux pixels."""
    s = touffe(p, h, graine, 'herbe', 3, 4); a = np.pad(s.a, ((4, 0), (3, 3))); r = random.Random(graine)
    for x in ((s.ox - 3, s.ox + 2, s.ox + 6)[:r.randint(2, 3)] if h > 5 else (s.ox,)):
        x += 3; y = a.shape[0] - round(h * r.uniform(.75, 1.05)) - 1; a[y + 1:-2, x] = p.i('herbe', 2)
        if h > 5: a[y - 1:y + 2, x] = p.i('fleur', ton); a[y, x - 1:x + 2] = p.i('fleur', ton); a[y + 1, x] = p.i('fleur', ton - 1); a[y, x] = p.i(*coeur)
        else: a[y, x:x + 2] = p.i('fleur', ton)
    return Sprite(a, s.ox + 3, s.oy + 4)


def buisson(p, l, h, graine, matiere='feuille', clair=0):
    s = feuillage(p, l, h, graine, matiere, clair, boule=max(4, h * .42)); b = min(s.a.shape[0], s.oy + h // 3); a = s.a[:b]; a[-1][a[-1] > 0] = p.i(matiere, 0); return Sprite(a, s.ox, b - 2)


def pierre(p, w, h, graine, matiere='roche', mousse='mousse'):
    """Caillou à trois faces : dessus clair, face, côté à l'ombre."""
    r = random.Random(graine); L, H = 2 * w + 6, h + 6; q = lambda k: r.uniform(-k, k); x, y = L / 2, h + 3
    P = [(x - w, y), (x - w * .86, y - h * .5 + q(1)), (x - w * .4 + q(1), y - h * .95), (x + w * .3 + q(1), y - h), (x + w * .82, y - h * .55 + q(1)), (x + w, y), (x + w * .4, y + 1), (x - w * .5, y + 1)]
    im = Image.new('L', (L, H)); d = ImageDraw.Draw(im); d.polygon(P, fill=3); d.polygon([P[1], P[2], P[3], (x + w * .35, y - h * .58), (x - w * .45, y - h * .42)], fill=5); d.polygon([(x + w * .35, y - h * .58), P[3], P[4], P[5], P[6]], fill=2); T = np.array(im)
    a = np.where(T > 0, p.tons(matiere, T - 1), 0).astype(np.uint8)
    if mousse and w > 5: f = (T == 5) & (bruit(H, L, graine, 2) > -.2); a[f] = p.i(mousse, 3); a[f & ~np.roll(f, 1, 0)] = p.i(mousse, 4)
    return Sprite(cerner(a, p.i(matiere, 0)), L // 2 + 1, h + 4)


# ---------- sol et eau ----------
def taches(v, seuils, mini=14):
    """Champ continu → grandes taches calmes : au-dessous de `mini` pixels, une tache rejoint sa voisine."""
    return propre(np.digitize(v, seuils).astype(np.uint8), mini)


def trace(pts, n=60):
    """Courbe souple (Catmull-Rom) passant par pts = [(x, y, demi-largeur)…]."""
    P = [pts[0], *pts, pts[-1]]; out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        a, b, c, d = map(np.array, (a, b, c, d)); t = np.linspace(0, 1, n, endpoint=False)[:, None]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.concatenate(out + [np.array(pts[-1:], float)])


def repere(courbe, h, l, aplati=.42):
    """Pour chaque pixel : distance le long du tracé (u, en pixels vus de près) et écart au milieu (v, 1 = la rive)."""
    from scipy.spatial import cKDTree
    c = courbe * np.array([1, 1 / aplati, 1]); pas = np.hypot(*np.diff(c[:, :2], axis=0).T) / np.maximum(1, (c[1:, 2] + c[:-1, 2]) / 2); s = np.concatenate([[0], np.cumsum(pas)])
    yy, xx = np.mgrid[0:h, 0:l]; d, i = cKDTree(c[:, :2]).query(np.stack([xx.ravel(), yy.ravel() / aplati], 1)); i = i.reshape(h, l); t = np.gradient(c[:, :2], axis=0); t /= np.maximum(1e-6, np.linalg.norm(t, axis=1))[:, None]
    dx, dy = xx - c[i, 0], yy / aplati - c[i, 1]; w = np.maximum(1, c[i, 2]); u, v = s[i] + (dx * t[i, 0] + dy * t[i, 1]) / w, (dx * -t[i, 1] + dy * t[i, 0]) / w
    return nd.gaussian_filter(u, 2), nd.gaussian_filter(v, 1)      # sans ce lissage, les filets d'eau se brisent là où le tracé tourne


def courant(p, u, v, t, graine=0, vitesse=2, pas=1.6, matiere='eau'):
    """Une image d'eau qui coule (t de 0 à 1, en boucle) : lit sombre au milieu, filets clairs étirés dans le sens du courant, plus rapides au centre.
    vitesse = nombre ENTIER de motifs qui défilent par boucle ; pas = longueur d'un motif, en largeurs de ruisseau."""
    T = np.full(u.shape, 2); T[np.abs(v) > .62] = 3; T[np.abs(v + .1) < .3] = 1; r = random.Random(graine); filets = 9
    for k in range(filets):                                    # chaque filet a sa voie, sa longueur et sa vitesse
        voie = -.82 + 1.64 * (k + .5) / filets; vit = vitesse if abs(voie) < .5 else max(1, vitesse - 1); q = np.mod(u / pas - vit * t + r.random(), 1); lon = r.uniform(.16, .42); onde = .05 * np.sin(6.28 * (u / pas * 2 + r.random()))
        m = (q < lon) & (np.abs(v - voie - onde) < .055 * np.sin(math.pi * np.clip(q / lon, 0, 1)) ** .6); T[m] = 4 if k % 3 else 5
    return np.where(np.abs(v) < 1, p.tons(matiere, T), 0).astype(np.uint8)
