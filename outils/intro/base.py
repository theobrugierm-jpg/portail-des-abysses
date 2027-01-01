"""Introduction du jeu, 1/4 : outils communs. Un plan = des couches d'indices (moteur des décors) posées à des vitesses différentes, sur une image de 480×270.
Ajoute au moteur les matières et les heures des royaumes, l'hirondelle qui relie tous les plans, les silhouettes de soldats (jamais un personnage connu) et les flammes.
Demande numpy, scipy, Pillow."""
import math, os, random, sys
import numpy as np
from scipy import ndimage as nd
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'moteur')]
import essai_vallee as V, nature as N, mouvement as M, couleurs as C
P = V.P; rvb = V.rvb; W, H = 480, 270; LARGE = 620             # LARGE : largeur d'une couche, pour que la caméra glisse
V.L, V.H = LARGE, H
doux = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
rampe = lambda t, a, b: float(doux((t - a) / (b - a)))


def matiere(nom, tons): P.rang[nom] = len(P.noms); P.noms.append(nom); P.base = np.concatenate([P.base, rvb(tons)[None]])
for n, t in {'neige': '4a5a80 7088a8 9cb4cc c4d8e4 e4f0f4 ffffff', 'rouge': '3c1a22 6a2c2a 94422e b85e38 d4824a eeb070', 'cendre': '1c161e 2e242c 44363c 5e4a4c 7c6460 a08478',
             'craie': '6a7068 98a080 bcc096 d4d4a8 e6e2c0 f8f4dc', 'blanc': '6e6a84 9a94a8 c4bcc4 e2dad4 f4eee2 fffdf4', 'or': '5c3420 8c5626 b87c30 dca444 f2cc6c fff0b4',
             'granit': '2a2a3c 484658 6e6a7a 94909a b8b0b2 dcd4cc', 'lave': 'b82c1c d8401c f06420 fc9030 ffc050 fff0a0', 'sapin': '0c1c26 12302e 1c443a 2c5c48 447a58 6c9c70'}.items(): matiere(n, t)

V.HEURES.update({
    'empire': dict(clarte=(.0, .97), vif=.98, ombre=(.026, -.020), lumiere=(.030, .030), brume='e0a07c', monts='a86870', eau=None,
                   ciel='54425e 6c4c64 84586a 9c666c b4766e c88870 d89a74 e4ac7a ecbe84 f2ce92 f8dea8 fff0c8', nuage='7c5060 9c6468 bc7c70 d89c7c ecbe90 fce4b4'),
    'guerre': dict(clarte=(-.05, .86), vif=.80, ombre=(.030, -.030), lumiere=(.060, .030), brume='a84c40', monts='74384a', eau=None,
                   ciel='241a34 34203c 482642 5e2c44 783444 923e44 ac4a42 c45c42 d87446 e89050 f4b064 ffd88c', nuage='2c1c34 44243e 642e44 8c3c44 b85446 ec8c54'),
    'hiver': dict(clarte=(.02, .90), vif=.58, ombre=(-.004, -.034), lumiere=(-.004, -.010), brume='aebccc', monts='8c9cb8', eau=None,
                  ciel='5c6c88 66788f 708498 7c90a2 889cac 94a8b6 a0b2be acbcc6 b8c6ce c4d0d6 d0dade dce4e6', nuage='6c7c94 8494a8 9cacbc b4c2cc ccd6dc e4eaec'),
    'hiver-nuit': dict(clarte=(.01, .50), vif=.46, ombre=(.000, -.050), lumiere=(-.008, -.044), brume='34466c', monts='2c3c62', eau=None,
                  ciel='0c1228 101832 161f3c 1c2746 222f50 28375a 2e3f62 34476a 3a4e70 405676 465c7a 4c627e', nuage='182038 222c48 2c3858 384668 485878 5c6c8a'),
    'morne': dict(clarte=(-.02, .50), vif=.50, ombre=(.020, -.050), lumiere=(.016, -.046), brume='4a3868', monts='38284e', eau='120e20 1e1832 302648 44365e 5c4c78 8878a0',
                  ciel='0c0a18 120e22 18122c 201836 281e40 30244a 382a52 42325c 4c3a66 564470 604e7a 6c5a86', nuage='161024 221a34 302644 403456 52446a 6a5a84'),
})


class Table:
    """Couleurs d'une heure, refaites quand une matière s'ajoute en cours de route ; garde = matières qui brillent et ne changent pas."""
    def __init__(s, h, garde=()): s.h, s.garde, s.n, s.t = h, garde, 0, None
    def __getitem__(s, k):
        if s.n != len(P.noms):
            s.n = len(P.noms); s.t = V.table(s.h)
            for g in s.garde: r = P.rang[g]; s.t[1 + 6 * r:7 + 6 * r] = P.base[r]
        return s.t[k]
table = Table
def ciel(h, hz, soleil=(424, 97)):
    """Ciel du moteur, à la taille d'une couche."""
    V.HORIZON = hz; V.SOLEIL = soleil; return V.ciel(h)


class Couche:
    """Image d'indices (0 = vide) plus large que l'écran ; v = part du mouvement de caméra (0 = ciel, 1 = premier plan)."""
    def __init__(s, im, v, x=0, y=0): s.im, s.v, s.x, s.y = im, v, x, y
    def rvb(s, T): return T[s.im], s.im > 0


def coller(dst, src, x, y=0, m=None):
    """Colle une image de couleurs (masque m) en (x, y), coupée aux bords."""
    h, l = dst.shape[:2]; a, b = max(0, x), max(0, y); c, d = min(l, x + src.shape[1]), min(h, y + src.shape[0])
    if a >= c or b >= d: return
    q = src[b - y:d - y, a - x:c - x]; k = m[b - y:d - y, a - x:c - x] if m is not None else q[..., 3] > 0 if q.shape[2] == 4 else None
    if k is None: dst[b:d, a:c] = q[..., :3]
    else: dst[b:d, a:c][k] = q[..., :3][k]


def montage(fond, couches, T, cam, avant=None):
    """fond : ciel (H × LARGE) ; couches : du plus loin au plus près."""
    im = fond[:, :W].copy()
    for c in couches: x = -int(round(c.v * cam)) + c.x; t, m = c.rvb(T); coller(im, t, x, c.y, m)
    return im


def nuees(h, hz, liste, graine=12):
    """Bande de nuages (RVBA, 2 × LARGE) qui défile sans fin. liste : (x, pied, large, haut, graine)."""
    w = 2 * LARGE; im = np.zeros((hz + 4, w, 4), np.uint8); c = rvb(V.HEURES[h]['nuage']); r = random.Random(graine)
    for _ in range(22):
        x, y, n = r.randrange(w), r.randint(int(hz * .62), hz - 6), r.randint(24, 90)
        for j in range(r.choice((1, 2, 2))): a = x + r.randint(0, 12); im[y + j, np.arange(a, a + max(6, n - 12 * j)) % w] = [*c[2 + (j == 0)], 255]
    for x, y, l, hh, g in liste:
        A = V.cumulus(l, hh, g)
        for j in range(A.shape[0]):
            b = y - hh + j
            if 0 <= b < hz: k = np.nonzero(A[j])[0]; im[b, (x + k) % w, :3] = c[A[j, k]]; im[b, (x + k) % w, 3] = 255
    return im


def defile(im, bande, d): b = np.roll(bande, -int(d), 1)[:, :W]; coller(im, b, 0, 0)


# ---------- l'hirondelle : elle passe d'un royaume à l'autre et sert de fil au film ----------
DOS, VENTRE, GORGE = (24, 30, 58), (244, 236, 222), (178, 78, 56)
def _oiseau(pose):
    """Profil tourné à droite, 25 × 19 : corps fuselé, queue en deux brins, aile en faux. pose : -1 (ailes hautes) à 1 (ailes basses)."""
    e = 4; g = np.zeros((19 * e, 27 * e), np.uint8); yy, xx = np.mgrid[0:19 * e, 0:27 * e]; x, y = xx / e, yy / e
    def poly(p, c):
        m = np.zeros(g.shape, bool)
        for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
            k = (y0 > y) != (y1 > y); m ^= k & (x < (x1 - x0) * (y - y0) / ((y1 - y0) or 1e-6) + x0)
        g[m] = c
    w = lambda d, q: 9 + pose * (9 - q) * d
    if pose: poly([(14, 9), (18, 9), (13 + 1, 9 + 4.5 * pose), (6, 9 + 8.5 * pose), (10, 9 + 4 * pose)], 4)
    poly([(9, 8.3), (0, 6.4), (6, 9.2), (1, 11.6), (10, 10.6)], 1); c = ((x - 15.5) / 7.2) ** 2 + ((y - 9.4) / 2.1) ** 2 < 1; g[c] = 1; g[c & (y > 9.9 + .0 * x)] = 2; g[(x - 21) ** 2 + (y - 8.9) ** 2 < 3.3] = 1; g[((x - 21.4) ** 2 + (y - 9.9) ** 2 < 1.5)] = 3; poly([(22.4, 8.6), (24.4, 9.2), (22.4, 9.7)], 1)
    if pose: poly([(12, 9), (18.5, 8.6), (13, 9 + 4.6 * pose), (4, 9 + 8.8 * pose), (9, 9 + 4.6 * pose)], 1)
    else: poly([(9, 8.6), (18, 8.0), (16, 10), (4, 11.2)], 4)
    a = np.zeros((19, 27, 4), np.uint8); C_ = (0, DOS, VENTRE, GORGE, (52, 66, 112))
    for j in range(19):
        for i in range(27):
            n = np.bincount(g[j * e:j * e + e, i * e:i * e + e].ravel(), minlength=5)
            if n[0] < 9: n[0] = 0; a[j, i] = [*C_[n.argmax()], 255]
    return a
_A = {k: _oiseau(p) for k, p in {0: -1, 1: -.7, 2: 0, 3: .55, 4: .95}.items()}
def hirondelle(pose, sens=1, petit=False):
    a = _A[pose]; a = a[::2, ::2] if petit else a; return (a[:, ::-1] if sens < 0 else a), 9 // (2 if petit else 1)


def vol(im, t, x, y, sens=1, petit=False, phase=0.):
    """Vol d'hirondelle : quelques battements vifs, puis elle plane."""
    u = (t + phase) % 1.7; pose = (0, 1, 2, 3, 4, 3, 2, 1)[int(u * 24) % 8] if u < 1. else 1 if u < 1.5 else 2; a, o = hirondelle(pose, sens, petit); y = y + (0, 1.5, 0, -1, -2)[pose] * (.5 if petit else 1)
    coller(im, a, int(round(x)) - a.shape[1] // 2, int(round(y)) - o)


# ---------- silhouettes : des soldats sans visage ----------
def soldat(h, pas, arme='lance', sens=1, bras=0., clair=None, graine=0):
    """Silhouette de h pixels de haut. pas : 0 à 1 (cycle de marche) ou None (debout). Rend (masque, x du pied, y du pied)."""
    k = h / 24.; w, hh = int(54 * k) + 8, int(50 * k) + 6; m = np.zeros((hh, w), bool); yy, xx = np.mgrid[0:hh, 0:w]; cx, sol = w // 2, hh - 2
    def os_(a, b, e0, e1):
        d = np.array(b, float) - a; n = max(1e-6, d @ d); u = np.clip(((xx - a[0]) * d[0] + (yy - a[1]) * d[1]) / n, 0, 1); m[np.hypot(xx - a[0] - u * d[0], yy - a[1] - u * d[1]) <= e0 + (e1 - e0) * u] = True
    q = lambda x, y: (cx + x * k * sens, sol - y * k); s = 0 if pas is None else math.sin(math.tau * pas); c = 0 if pas is None else math.cos(math.tau * pas); dy = 0 if pas is None else .5 * abs(s)
    for a, l in ((s, max(0, c)), (-s, max(0, -c))): g = q(2.9 * a + .6, 5.2 + l); os_(q(0, 10 - dy), g, 1.7 * k, 1.3 * k); os_(g, q(4.2 * a - .5 * l, .3 + 1.6 * l), 1.3 * k, 1.1 * k)
    if pas is None: os_(q(-1.5, 9), q(-2.2, .2), 1.6 * k, 1.2 * k); os_(q(1.5, 9), q(2.2, .2), 1.6 * k, 1.2 * k)
    os_(q(0, 10 - dy), q(.5, 17 - dy), 2.9 * k, 3.1 * k); os_(q(-1, 16 - dy), q(-3.2 - .5 * s, 7), 1.8 * k, 2.3 * k)              # buste et cape
    os_(q(.9, 20.8 - dy), q(1.1, 21.4 - dy), 2.2 * k, 2.1 * k); os_(q(-1.6, 20.4 - dy), q(3.4, 20.4 - dy), .7 * k, .6 * k); os_(q(.8, 23 - dy), q(-.8, 25 - dy), .8 * k, .5 * k)     # casque à rebord et cimier
    e = q(2, 16 - dy); mn = q(5.2, 12.5 + 5 * bras - dy); os_(e, mn, 1.2 * k, 1. * k)
    if arme == 'lance': os_((mn[0] - .3 * sens * k, sol - 2 * k), (mn[0] + 1.2 * sens * k, mn[1] - 27 * k), .55, .5); p = (mn[0] + 1.2 * sens * k, mn[1] - 27 * k); os_(p, (p[0], p[1] - 3 * k), 1.1 * k, .3)
    if arme == 'bouclier': os_(q(4.6, 10), q(4.6, 16), 2.7 * k, 2.9 * k)
    if arme == 'hampe': os_((mn[0], sol - 3 * k), (mn[0], mn[1] - 24 * k), .6, .55)
    return m, cx, sol, (mn[0], mn[1] - 24 * k)


def etendard(im, x, y, t, l, h, c, sens=-1, graine=0, nom=None):
    """Drapeau au vent, accroché en (x, y) ; c = trois tons."""
    for i in range(l):
        u = i / l; o = (1.6 + 2.2 * u) * u * math.sin(t * 5.5 - i * .42 + graine); a = int(round(y + o + 1.5 * u * u * 4)); hh = int(h * (1 - .12 * u)); X = int(x + sens * i); pente = math.cos(t * 5.5 - i * .42 + graine)
        if u > .78: coupe = int((u - .78) / .22 * h * .5)
        else: coupe = 0
        if 0 <= X < im.shape[1]:
            for j in range(hh):
                if abs(j - hh / 2) < coupe: continue
                sg = nom and SIGNES[nom]; u_, v_ = i - (l * .46 - 3.5), j - (hh / 2 - 4.5); or_ = sg and 0 <= u_ < 7 and 0 <= v_ < 9 and sg[int(v_)][int(u_)] == '#'
                if 0 <= a + j < im.shape[0]: im[a + j, X] = (246, 200, 92) if or_ else c[1 + (pente > .35) - (pente < -.5)]


# petits signes des drapeaux et des voiles, tirés des blasons (outils/blasons/) : le volcan devant le soleil d'Ardance, le chêne d'Erigne
SIGNES = {'ardance': ('#..#..#', '.#...#.', '..###..', '.#####.', '.##.##.', '##.#.##', '..###..', '.#####.', '#######'), 'erigne': ('..###..', '.#####.', '#######', '#######', '.#####.', '...#...', '...#...', '..###..', '.#.#.#.')}
def signe(im, nom, x, y, c, sens=1):
    """Pose un signe de 7 × 9 centré en (x, y)."""
    for j, l in enumerate(SIGNES[nom]):
        for i, q in enumerate(l[::sens]):
            if q == '#' and 0 <= y - 4 + j < im.shape[0] and 0 <= x - 3 + i < im.shape[1]: im[y - 4 + j, x - 3 + i] = c


FEU = rvb('7a1c1c c8341c f06a20 fca434 ffdc74 fffbe0')
def flamme(im, x, y, h, t, graine=0, l=None):
    """Flamme qui monte de (x, y) : langues découpées dans un bruit qui défile vers le haut."""
    l = l or max(5, int(h * .7)); r = np.random.default_rng(graine); ph = r.uniform(0, 6.28, 4); yy, xx = np.mgrid[0:h, -l:l + 1]; u = 1 - yy / h
    b = .5 * np.sin(xx * .55 + 3 * np.sin(yy * .16 + t * 7 + ph[0]) + ph[1]) + .5 * np.sin(yy * .33 + t * 10 + ph[2] + xx * .25); larg = l * (1 - u) ** .62 * (.72 + .22 * np.sin(t * 6 + ph[3] - u * 5)); d = np.abs(xx + 2.4 * u * np.sin(t * 5 + ph[0] + u * 4)) / np.maximum(.4, larg)
    v = 1.18 - d - .62 * u + .30 * b; k = v > .1; c = FEU[np.clip((v * 5.4).astype(int), 0, 5)]; coller(im, c, x - l, y - h, k)


def texte_flocons(im, t, n, graine, vent=14., chute=26., grand=False):
    """Neige qui tombe : trois profondeurs, chacune à sa vitesse."""
    r = np.random.default_rng(graine)
    for p in (0, 1, 2):
        q = n // (p + 1); x, y, f = r.uniform(0, W, q), r.uniform(0, H, q), r.uniform(0, 6.28, q); v = (.55, .9, 1.5)[p]
        X = np.mod(x - vent * v * t + 4 * np.sin(t * 1.3 + f), W).astype(int); Y = np.mod(y + chute * v * t, H).astype(int); c = ((196, 210, 226), (226, 236, 244), (255, 255, 255))[p]; im[Y, X] = c
        if p == 2: im[Y, np.minimum(W - 1, X + 1)] = c; im[np.minimum(H - 1, Y + 1), X] = c; im[np.minimum(H - 1, Y + 1), np.minimum(W - 1, X + 1)] = c


def monts(y0, ampl, graine, d, pas=(20, 58), neige=0., pied=None, matiere_='mont', bas=None):
    """Chaîne de montagnes sur une couche : versant droit au soleil ; neige = part du haut qui est blanche."""
    im = np.zeros((H, LARGE), C.INDICE); r = random.Random(graine); nom = V.loin(matiere_, d); ng = V.loin('neige', d); x = -40; S = []; bas = bas or H
    while x < LARGE + 50: S.append((x, y0 - ampl * (r.uniform(.5, 1) if len(S) % 2 else r.uniform(.05, .42)))); x += r.uniform(*pas)
    xx = np.arange(LARGE); y = np.interp(xx, *zip(*S)) + np.round(1.1 * N.bruit(1, LARGE, graine, 1.7)[0]); som = [q for q in range(1, len(S) - 1) if S[q][1] < S[q - 1][1] and S[q][1] < S[q + 1][1]]
    gr = N.bruit(H, LARGE, graine + 3, 2.2, 3.4)
    for i in range(LARGE):
        a = max(0, int(y[i])); k = min(som, key=lambda q: abs(S[q][0] - i)); dx = i - S[k][0]; j = np.arange(a, bas); t = j - S[k][1]; ar = 4 * np.sin(t * .30 + k) + 2.4 * np.sin(t * .83 + 2 * k); lum = dx > ar * .7 + t * .1
        ton = np.where(lum, np.where(dx < t * .62 + ar, 4, 3), np.where(dx < -t * .55 + ar, 1, 2)); im[j, i] = P.tons(nom, ton)
        if neige: k2 = t < ampl * neige * (1 + .22 * np.sin(i * .9 + k) + .16 * gr[j, i]) + 2; im[j[k2], i] = P.tons(ng, np.where(lum, 5, 2) - (dx > t * .62 + ar))[k2]
    return im


def texte(im2, lignes, f, opac):
    """Texte du conteur, en bas de l'image agrandie (960×540) : bande qui s'assombrit, lettres crème."""
    from PIL import Image, ImageDraw
    if opac <= 0: return im2
    y0 = 400; g = np.clip((np.arange(540) - y0) / 90., 0, 1)[:, None, None] * .66 * opac; im2 = np.uint8(im2 * (1 - g) + np.array((14, 14, 28)) * g); z = Image.new('L', (960, 540)); d = ImageDraw.Draw(z); o = Image.new('L', (960, 540)); e = ImageDraw.Draw(o)
    for i, l in enumerate(lignes):
        y = 494 - 34 * (len(lignes) - 1) + 34 * i; w = d.textlength(l, font=f); d.text((480 - w / 2, y), l, font=f, fill=255, anchor='lm'); e.text((480 - w / 2, y + 2), l, font=f, fill=255, anchor='lm')
    for c, k in (((12, 12, 24), o), ((250, 240, 214), z)): a = np.asarray(k, float)[..., None] / 255 * opac; im2 = np.uint8(im2 * (1 - a) + np.array(c) * a)
    return im2
