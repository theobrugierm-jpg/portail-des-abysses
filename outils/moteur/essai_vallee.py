"""Paysage d'essai de la veille du 29/12/2026 : une vallée vue d'une hauteur (hors histoire, affichée nulle part sur la plateforme).
Applique GUIDE-LIEUX.md, section 12 : valeurs de Carlson, ciel à deux dégradés, nuages en perspective, un seul point fort, premier plan sombre qui encadre.
Un seul dessin, quatre heures. Trois couches : le ciel, les nuages (bande qui défile sans fin), la terre (animée, transparente en haut).
Usage : python3 outils/moteur/essai_vallee.py DOSSIER [aube jour dore nuit]   → <heure>-ciel.png, <heure>-nuages.png, <heure>-terre.webp (32 images sur 4 colonnes, 8 par seconde), <heure>.png
Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import couleurs as C, mouvement as M, nature as N

L, H, NB = 560, 308, 32
HORIZON = 126
SOLEIL = (424, 97)                                             # à droite, au ras des collines : tout est éclairé depuis là
rvb = lambda t: np.array([[int(c[k:k + 2], 16) for k in (0, 2, 4)] for c in t.split()], np.uint8)
P = C.Palette({
    'pre': '1c3a34 2a5638 41763c 639642 90b64c c2d466', 'ble': '5a4430 84683a ac8c44 ceae52 e8cc70 f8e8a0', 'labour': '3c2a30 583c36 78523e 966c4a b28a5e ccac80',
    'bois': '10282a 1a4032 285a36 407840 649a48 98bc58', 'mont': '34465e 465c76 5c7690 7894a8 9cb4c0 c8d8d8', 'eau': '1c4460 2c6484 4488a4 70b0c0 a8d8dc eefaf4',
    'mur': '3a3038 5e4e50 867268 b09c84 d4c4a2 f2e8cc', 'toit': '34202a 582e30 804038 a65a42 c67c54 e2a472', 'ecorce': '16161e 282428 3e3634 584c42 786a56 a09070',
    'herbe': '12302e 1c4636 2c6238 488240 74a448 aecc5e', 'roche': '20262e 3a444c 586468 7c8a86 a4ae9e d0d4b8', 'chemin': '3a2a28 5a4236 7c6048 a0825e c4a67a e2cca0',
    'fleur': '5a3a5c 8c5a88 c088b4 e8b4d4 f8dcec ffffff', 'fumee': '7c8ca0 98a8b8 b0c0cc c8d4dc e0e8ec f4f8f8', 'vitre': 'e08c30 f0a840 ffc458 ffd878 ffeca4 fffbe0'})

# clarté = a + b × clarté ; vif = vivacité ; teinte ajoutée aux ombres, puis aux lumières (axes a et b d'OKLab) ; brume = couleur du lointain
HEURES = {
    'aube': dict(clarte=(.07, .84), vif=.72, ombre=(.012, -.030), lumiere=(.026, .012), brume='dcc6d4', monts='a49cc0', eau='5a6490 7a80a6 a098b8 c8b4c6 ecd2d2 fff4e8',
                 ciel='5e78ae 7088ba 8498c4 9aa8cc b0b6d2 c6c2d6 d8ccd8 e8d4d6 f4dcd2 fae4d0 fdeeda fff8ea', nuage='8c90b4 a8a6c4 c6bcd0 e2d0d8 f6e2dc fff4e8'),
    'jour': dict(clarte=(0, 1), vif=1, ombre=(-.004, -.012), lumiere=(.002, .012), brume='b4d4e4', monts='94bcd8', eau=None,
                 ciel='2e78bc 3a86c6 4894d0 58a2d8 6aaee0 7ebae4 92c6e8 a6d0ec b8daee c8e2ee d8eaee e8f2ee', nuage='7c9cbc 9cb6cc bccfdc dae6ea f0f5f3 ffffff'),
    'dore': dict(clarte=(-.01, .95), vif=.86, ombre=(.030, -.050), lumiere=(.050, .044), brume='eab08e', monts='b07c98', eau='5c4c7a 8a6690 bc8494 e4a48e f8cc92 fff4c8',
                 ciel='3c5290 526098 6c6e9e 887aa0 a4869e be929a d6a092 e8b08a f4c084 fad088 fee09a fff2c0', nuage='6c5c8a 946c90 c08490 e4a48c f8c88e fff0b8'),
    'nuit': dict(clarte=(.05, .50), vif=.42, ombre=(.004, -.050), lumiere=(-.010, -.046), brume='36507c', monts='30487a', eau='101c3c 1a2c54 2a4270 42608e 7c9ab8 dce8e4',
                 ciel='0e1836 121f42 17284e 1c315a 223b66 294672 32527e 3c5f8a 486c94 567a9e 688aa8 7e9cb4', nuage='1c2c50 263a60 344c72 486484 64809a 8ca4b4')}


def table(heure):
    h = HEURES[heure]; lab = C.vers_oklab(P.base); l = lab[..., :1]; k = np.clip((l - .25) / .55, 0, 1); brume, monts = (C.vers_oklab(rvb(h[q])[0]) for q in ('brume', 'monts'))
    neuf = np.concatenate([h['clarte'][0] + h['clarte'][1] * l, lab[..., 1:] * h['vif'] + (1 - k) * np.array(h['ombre']) + k * np.array(h['lumiere'])], -1)
    for nom, r in P.rang.items():
        base, _, d = nom.partition('~')
        if base == 'vitre' and heure in ('nuit', 'dore', 'aube'): neuf[r] = lab[r]; continue
        if base == 'vitre': neuf[r] = neuf[P.rang['mur']][1]
        if base == 'eau' and h['eau']: neuf[r] = C.vers_oklab(rvb(h['eau']))   # l'eau rend le ciel, pas sa propre couleur
        if d: q = float(d) * (.5 if base == 'eau' else 1); neuf[r] = neuf[r] * (1 - q) + (monts if base == 'mont' else brume) * q      # l'air mange le contraste, la vivacité et la teinte
    return np.concatenate([np.zeros((1, 3), np.uint8), C.vers_rvb(neuf).reshape(-1, 3)])


def loin(nom, d): return P.loin(nom, d, 'ffffff') if d else nom         # la couleur du ciel est mise plus tard, par `table`


# ---------- ciel : deux dégradés (du haut vers l'horizon, et vers le soleil), bandes franches, aucun tramage ----------
def ciel(heure):
    yy, xx = np.mgrid[0:H, 0:L]; onde = N.bruit(H, L, 3, 60, 2.2); sx, sy = SOLEIL
    v = 7.2 * np.clip(yy / HORIZON, 0, 1) ** 1.15 + 2.0 * (xx / L - .5) + 3.4 * np.exp(-np.hypot((xx - sx) / 120, (yy - sy) / 62) ** 1.3) + .22 * onde
    c = rvb(HEURES[heure]['ciel']); im = c[np.clip(np.floor(v + .8), 0, 11).astype(int)]; d = np.hypot(xx - sx, yy - sy)
    if heure in ('dore', 'aube'): im[d < 13.5] = c[11]; im[d < 11.5] = (255, 253, 236)
    if heure == 'nuit':
        r = random.Random(5); lx, ly = 408, 50; dl = np.hypot(xx - lx, yy - ly); im[dl < 11] = (232, 238, 226); im[(dl < 11) & (np.hypot(xx - lx + 4, yy - ly - 1) > 10.5)] = (190, 206, 214)
        for x, y, q in ((lx - 3, ly - 3, 2.4), (lx + 4, ly + 3, 1.8), (lx - 1, ly + 5, 1.4)): im[np.hypot(xx - x, yy - y) < q] = (204, 216, 214)
        for _ in range(110):
            x, y = r.randrange(L), int(r.random() ** 1.5 * 104)
            if math.hypot(x - lx, y - ly) > 26: im[y, x] = r.choice(((126, 152, 186), (170, 192, 214), (236, 240, 232)))
    return im


# ---------- nuages : boules posées sur une base plate ; grands et hauts près de nous, petits et serrés vers l'horizon ----------
def cumulus(l, h, graine):
    """Tons 1 à 5 (0 = vide), lumière venue de la droite. Trois tailles de boules, jamais deux pareilles côte à côte."""
    r = random.Random(graine); m = 6; A = np.zeros((h + 2 * m, l + 2 * m), int); yy, xx = np.mgrid[0:h + 2 * m, 0:l + 2 * m]; base = h + m - 2; pic = r.uniform(.5, .66); f = N.bruit(*A.shape, graine, 2.0); B = []
    for i in range(int(8 + l / 6)):
        t = r.random(); prof = math.exp(-((t - pic) / .23) ** 2) + .34 * math.exp(-((t - pic + .33) / .16) ** 2); q = h * r.uniform(.13, .27) * (.62 + .5 * prof); y = base - q * .4 - r.random() ** .7 * max(0, h * .86 * prof - q); B.append((m + q + t * (l - 2 * q), y, q))
    B.sort(key=lambda b: b[1] + r.uniform(-3, 3))
    for x, y, q in B:
        dx, dy = (xx - x) / q, (yy - y) / (q * .9); d = np.hypot(dx, dy) + .05 * f; z = np.sqrt(np.clip(1 - d * d, 0, 1)); lum = .62 * dx - .62 * dy + .42 * z; k = d < 1
        A[k] = np.clip(np.round(3.0 + 1.75 * lum - 1.5 * (yy - base + h * .42) / h), 1, 5)[k]
    A[base + 1 + np.round(.5 * f[0]).astype(int).max():] = 0; bas = (yy > base - max(2, h * .09)) & (A > 0); A[bas] = np.minimum(A[bas], 2)
    A = C.propre(A.astype(np.uint8), 5); e, n = nd.label(A > 0); t = np.bincount(e.ravel()); t[0] = 0; A[t[e] < t.max() * .12] = 0; return A


def nuages(heure):
    """Bande de 2 × la largeur, qui se raccorde : elle défile sans fin, à part de la boucle du décor."""
    W = 2 * L; im = np.zeros((H, W, 4), np.uint8); c = rvb(HEURES[heure]['nuage']); r = random.Random(12)
    def coller(A, x, y, pale=0):
        for j in range(A.shape[0]):
            if 0 <= y + j < H: k = np.nonzero(A[j])[0]; im[y + j, (x + k) % W, :3] = c[np.minimum(5, A[j, k] + pale)]; im[y + j, (x + k) % W, 3] = 255
    for i in range(20):                                        # voiles couchés au ras de l'horizon
        x, y, n = r.randrange(W), r.randint(80, 116), r.randint(24, 80)
        for j in range(r.choice((1, 2, 2))): a = x + r.randint(0, 12); im[y + j, np.arange(a, a + n - 12 * j) % W] = [*c[2 + (j == 0)], 255]
    for x, y, l, h, g in ((40, 98, 70, 15, 21), (170, 93, 96, 20, 22), (520, 96, 84, 17, 23), (700, 100, 60, 12, 24), (850, 92, 110, 22, 25), (1010, 98, 70, 14, 26), (330, 99, 56, 11, 27)): coller(cumulus(l, h, g), x, y - h, 0)
    for x, y, l, h, g in ((150, 78, 190, 54, 34), (640, 74, 150, 42, 41), (905, 70, 170, 46, 48)): coller(cumulus(l, h, g), x, y - h)
    for x, y, l, h, g in ((430, 34, 120, 24, 52), (20, 26, 84, 15, 53), (800, 24, 100, 18, 54)): coller(cumulus(l, h, g), x, y - h)
    return im


# ---------- la terre ----------
def crete(graine, y0, ampl, ech, pente=0.):
    x = np.arange(L); b = N.bruit(1, L * 2, graine, ech)[0][:L] + .35 * N.bruit(1, L * 2, graine + 1, ech / 3.2)[0][:L]; return y0 + ampl * b + pente * (x - L / 2)


def montagnes(im, y0, ampl, graine, d, neige=False):
    """Arêtes : versant droit au soleil, versant gauche à l'ombre ; le pied se perd dans la brume."""
    r = random.Random(graine); nom = loin('mont', d); pied = loin('mont', d + .14); x = -30; S = []
    while x < L + 40: S.append((x, y0 - ampl * r.uniform(.25, 1))); x += r.uniform(20, 58)
    xx = np.arange(L); y = np.interp(xx, *zip(*S)) + np.round(1.0 * N.bruit(1, L, graine, 1.6)[0]); som = [q for q in range(1, len(S) - 1) if S[q][1] < S[q - 1][1] and S[q][1] < S[q + 1][1]]
    for i in range(L):
        a = int(y[i]); im[a:HORIZON + 8, i] = P.i(nom, 2)
        k = min(som, key=lambda q: abs(S[q][0] - i)); dx = i - S[k][0]
        for j in range(a, HORIZON + 8):
            t = j - S[k][1]; ar = 4 * math.sin(t * .42 + k) + 2 * math.sin(t * 1.1 + 2 * k)
            if dx > ar * .7 + t * .1: im[j, i] = P.i(nom, 4 if dx < t * .9 + ar else 3)
        im[HORIZON - 5:HORIZON + 8, i] = P.i(pied, 3)


def champs(yy, xx, graine, taille):
    """Parcelles en perspective : numéro de parcelle et distance à la haie. Plus loin = plus plates et plus petites."""
    r = np.random.default_rng(graine); z = 900. / np.maximum(4, yy - HORIZON + 10); X, Y = (xx - 300) * z / 26, z * 8.4; a = .32; U, V = X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a)
    i = np.floor(U / taille + .35 * np.sin(V / taille * 1.3)).astype(int); w = V / (taille * 1.45) + .37 * (i % 3) + .12 * np.sin(U / taille); j = np.floor(w).astype(int); fu = U / taille + .35 * np.sin(V / taille * 1.3) - i; n = ((i * 7 + j * 13 + i * j * 3) % 97); return n, np.minimum(np.minimum(fu, 1 - fu), np.minimum(w - j, 1 - w + j)), V, z


RIV = N.trace([(486, 131, 1.2), (440, 135, 1.8), (478, 142, 2.6), (420, 150, 3.6), (322, 158, 5.2), (360, 172, 8), (420, 188, 11), (340, 214, 17), (214, 244, 26)])
VILLAGE = (252, 152)


def plaine():
    """La vallée : parcelles, haies, bosquets, rivière. Le sol à plat est la partie la plus claire de la terre (Carlson)."""
    im = np.zeros((H, L), C.INDICE); yy, xx = np.mgrid[0:H, 0:L]; n, bord, V, z = champs(yy, xx, 1, 15); relief = N.bruit(H, L, 8, 22, 6)
    for y0, y1, d in ((HORIZON, 134, .66), (134, 142, .52), (142, 154, .38), (154, 172, .26), (172, 200, .15), (200, H, .07)):
        q = (yy >= y0 + np.round(1.2 * N.bruit(1, L, y0, 14)[0])) & (yy < y1 + 4)
        for m, ks, t in (('pre', range(0, 58), 4), ('ble', range(58, 82), 4), ('labour', range(82, 90), 3), ('pre', range(90, 97), 3)):
            k = q & np.isin(n if y0 > 142 else np.where(N.bruit(H, L, 40, 26, 1.1) > .9, 60, 0), ks); im[k] = P.tons(loin(m, d), t + (relief > 1.0) * 1 - (relief < -.9) * 1 - (np.sin(V * 2.6) > .55) * (m != 'pre') * (z < 20))[k]     # tout au loin : de longues bandes, plus de parcelles
        k = q & (bord < .045) & (yy > 145); im[k] = P.i(loin('bois', d), 2)
    u, v = N.repere(RIV, H, L); return im, u, v


def colline(im, y, d, graine, matiere='pre', ton=3, pied=0):
    """Une masse qui avance : versant modelé par le relief, éclairé à droite, un cran plus sombre que la plaine."""
    yy, xx = np.mgrid[0:H, 0:L]; h = nd.gaussian_filter(np.random.default_rng(graine).normal(size=(H, L)), (11, 20), mode='wrap'); h /= h.std(); g = np.gradient(h, axis=1); g /= g.std(); py = np.gradient(nd.gaussian_filter1d(y, 6))
    t = ton + .42 * -g + np.clip(py * 3.2, -1.1, 1.1) - .010 * (yy - y); m = yy >= np.round(y); k = N.taches(t, (1.6, 2.5, 3.5, 4.4), 26) + 1; im[m] = P.tons(loin(matiere, d), k)[m]
    cr = (yy == np.round(y).astype(int)) & (py > -.12); im[cr] = P.i(loin(matiere, d), 5); return m


def arbre(l, h, graine, d, matiere='bois', clair=0): s = N.feuillage(P, l, h, graine, loin(matiere, d), clair, boule=max(3.2, l * .22)); return N.Sprite(s.a[:, ::-1], s.a.shape[1] - s.ox, s.oy + h // 2)


def bosquet(im, x, y, n, l, d, r):
    """Arbres serrés, tailles inégales ; une ombre longue part vers la gauche, à l'opposé du soleil."""
    for i in sorted(range(n), key=lambda q: r.random()):
        a, b = round(x + r.uniform(-1, 1) * n * l * .3), round(y + r.uniform(-.25, .25) * l); q = max(5, round(l * r.uniform(.7, 1.25))); o = P.i(loin('pre', d), 1)
        for j in range(max(1, q // 5)): im[min(H - 1, b + j - 1), max(0, a - int(q * 1.6) + 2 * j):max(0, a + q // 3)] = o
        s = arbre(q, max(5, round(q * r.uniform(.85, 1.1))), r.randrange(9999), d); N.poser(im, s.a, a - s.ox, b - s.oy)


def maison(im, x, y, l, h, d, eglise=False):
    mur, toit = loin('mur', d), loin('toit', d); t = max(2, round(l * .42)); im[y - h:y, x:x + l] = P.i(mur, 3); im[y - h:y, x + round(l * .62):x + l] = P.i(mur, 5)
    for j in range(t): a = round(j * .5); im[y - h - j - 1, x - 1 + a:x + l + 1 - a] = P.i(toit, 2 if j else 1); im[y - h - j - 1, x + round(l * .62):x + l + 1 - a] = P.i(toit, 4)
    V_ = [(y - h // 2 - 1, x + 2)] + ([(y - h // 2 - 1, x + l - 3)] if l > 8 else [])
    for a, b in V_: im[a:a + 2, b] = P.i('vitre', 2)
    if eglise:
        c = x + l; g = h * 2 + 3; im[y - g:y, c:c + 5] = P.i(mur, 3); im[y - g:y, c + 3:c + 5] = P.i(mur, 5); im[y - g + 3, c + 2] = P.i('vitre', 4)
        for j in range(11): w = round(3.2 * (1 - j / 11)); im[y - g - 1 - j, c + 2 - w:c + 3 + w] = P.i(toit, 2); im[y - g - 1 - j, c + 3:c + 3 + w] = P.i(toit, 4)


def village(im):
    x, y = VILLAGE; d = .16
    r = random.Random(3); bosquet(im, x - 46, y + 1, 5, 11, d, r); bosquet(im, x + 52, y + 1, 5, 10, d, r)
    for a, b, l, h, e in ((-34, -3, 9, 5, 0), (-20, -5, 8, 5, 0), (22, -4, 9, 5, 0), (35, -2, 8, 5, 0), (-9, -4, 12, 7, 1), (-27, 3, 11, 6, 0), (-12, 5, 10, 6, 0), (14, 4, 12, 7, 0), (30, 5, 10, 6, 0)): maison(im, x + a, y + b, l, h, d, e)
    for a, b, q in ((-38, 5, 7), (2, 7, 7), (43, 6, 8), (27, 7, 6)): s = arbre(q, q, a & 63, d); N.poser(im, s.a, x + a - s.ox, y + b - s.oy)


def fixe():
    """Tout ce qui ne bouge pas, du fond vers l'avant, jusqu'aux collines des côtés. Rend l'image et le repère de la rivière."""
    im = np.zeros((H, L), C.INDICE); r = random.Random(9); montagnes(im, 124, 54, 31, .72); montagnes(im, 128, 30, 47, .5)
    colline(im, crete(61, 119, 2.6, 30), .58, 5, 'bois', 3.2)
    p, u, v = plaine(); k = np.mgrid[0:H, 0:L][0] >= HORIZON; im[k] = p[k]
    a = np.abs(v) + .05 * N.bruit(H, L, 30, 3, 1); berge = (a < 1.35) & k; yy = np.mgrid[0:H, 0:L][0]
    im[berge] = P.i(loin('pre', .3), 2); im[berge & (yy > 160)] = P.i(loin('pre', .1), 1)
    for x, y, n, l, d in ((40, 134, 7, 6, .5), (130, 137, 6, 7, .5), (300, 134, 6, 6, .5), (380, 139, 5, 7, .45), (530, 136, 7, 7, .5), (96, 147, 6, 9, .34), (452, 147, 5, 9, .34), (520, 154, 6, 11, .28), (330, 148, 3, 8, .34), (166, 160, 4, 11, .24), (470, 168, 4, 13, .2), (292, 180, 3, 13, .16)): bosquet(im, x, y, n, l, d, r)
    village(im)
    x = np.arange(L); g = 150 + 62 / (1 + np.exp((196 - x) / -26.)) ; g = 142 + 96 / (1 + np.exp(-(x - 150) / 30.)) + 2.5 * N.bruit(1, L, 71, 12)[0]; colline(im, g, .12, 15, 'pre', 3.0)
    for q in ((28, 168, 6, 15), (92, 176, 5, 14), (134, 196, 4, 14), (20, 200, 4, 17), (170, 224, 3, 16)): bosquet(im, *q, .1, r)
    g = 244 - 92 / (1 + np.exp(-(x - 470) / 26.)) + 2.5 * N.bruit(1, L, 81, 12)[0]; colline(im, g, .10, 18, 'pre', 3.2)
    for q in ((520, 170, 5, 17), (472, 204, 5, 16), (548, 206, 4, 18), (430, 232, 4, 15)): bosquet(im, *q, .08, r)
    return im, u, v


def premier_plan():
    """La hauteur d'où l'on regarde : sombre, chaude, seule partie très détaillée. Rend le fond du sol et la liste de ce qui bouge."""
    im = np.zeros((H, L), C.INDICE); yy, xx = np.mgrid[0:H, 0:L]; x = np.arange(L); y = 246 + 9 * np.sin(x / 95. + 2.2) - 16 * np.exp(-((x - 60) / 90.) ** 2) - 7 * np.exp(-((x - 540) / 60.) ** 2) + 1.2 * N.bruit(1, L, 90, 9)[0]
    v = 2.1 + .5 * N.bruit(H, L, 91, 20, 5) + .9 * np.clip(1 - (yy - y) / 13, 0, 1) - 1.0 * np.clip((yy - 282) / 26, 0, 1); m = yy >= y; im[m] = P.tons('herbe', N.taches(v, (1.2, 2.0, 2.9), 20) + 1)[m]
    c = 272 + 4 * np.sin(x / 70.) + 1.0 * N.bruit(1, L, 92, 7)[0]; e = 8 + 1.2 * N.bruit(1, L, 93, 9)[0]; k = np.abs(yy - c) < e; im[k] = P.tons('chemin', N.taches(2.5 + .5 * N.bruit(H, L, 94, 12, 2), (1.5, 2.4, 3.3), 12) + 1)[k]; im[k & (yy - c < -e + 1.6)] = P.i('chemin', 1)
    r = random.Random(77); S = []
    for _ in range(230):                                       # touffes : plus grandes et plus sombres vers nous
        a, b = r.randrange(L), r.randint(int(y.min()), H + 6)
        if b < y[a] + 1 or abs(b - c[a]) < e[a] + 1: continue
        pr = (b - 232) / 76; h = round(4 + 9 * pr * r.uniform(.7, 1.2)); S.append((b, a, N.fleur(P, max(4, h), r.randrange(999), 4, ('vitre', 3)) if r.random() < .16 else N.touffe(P, max(4, h), r.randrange(999), 'herbe', 4 if pr < .35 else 3), .16 * h))
    for a, b, w, h in ((506, 262, 20, 20), (474, 266, 9, 8), (196, 300, 13, 11), (388, 296, 8, 6)): s = N.pierre(P, w, h, a, mousse='herbe'); S.append((b, a, N.Sprite(s.a[:, ::-1], s.a.shape[1] - s.ox, s.oy), 0))
    return im, sorted(S, key=lambda q: q[0])


def grand_arbre():
    """Un vieux chêne à gauche : il ferme le cadre, ses branches passent devant le ciel. Rend le tronc et les masses de feuilles, chacune avec sa souplesse."""
    t = N.tronc(P, 27, 214, 5, 'ecorce', 'herbe', penche=16); t = N.Sprite(t.a[:, ::-1], t.a.shape[1] - t.ox, t.oy); F = []; r = random.Random(4)
    for x, y, l, h, c in ((-8, 26, 96, 74, -1), (104, 12, 104, 54, -1), (30, 60, 84, 50, -.8), (170, 20, 72, 38, -.5), (74, 34, 96, 62, -.4), (0, 82, 60, 40, -.3), (128, 46, 66, 34, 0), (212, 12, 56, 28, 0)):
        s = N.feuillage(P, l, h, r.randrange(999), 'bois', c, trous=.25, boule=11); F.append((x, y, N.Sprite(s.a[:, ::-1], s.a.shape[1] - s.ox, s.oy)))
    return t, F


BRANCHES = [((52, 120), (92, 74), (150, 44), 6), ((50, 96), (22, 66), (-6, 44), 6)]


def branche(im, a, b, c, e):
    for t in np.linspace(0, 1, 140):
        x, y = [(1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * s for p, q, s in zip(a, b, c)]; w = e * (1 - .75 * t)
        for j in range(-round(w / 2), round(w / 2) + 1):
            if 0 <= round(x) < L and 0 <= round(y) + j < H: im[round(y) + j, round(x)] = P.i('ecorce', 3 if j < 0 else 1)


def images():
    fond, u, v = fixe(); sol, plantes = premier_plan(); tr, F = grand_arbre(); vent = M.Vent(L, .9, passe=.55); yy, xx = np.mgrid[0:H, 0:L]; r = random.Random(1); out = []
    vole = [(300, 66, 0), (314, 60, 3), (326, 71, 6)]
    rep = {i: vent.reponse(a, NB, 1.9, .4, i, NB / 8) for i, (b, a, s, q) in enumerate(plantes) if q}; repf = [vent.reponse(x, NB, .8, .5, 50 + i, NB / 8) for i, (x, y, s) in enumerate(F)]
    eau = lambda t: N.courant(P, u, v, t, 3, 1, 3.2)
    for i in range(NB):
        t = i / NB; im = fond.copy(); e = eau(t); k = (np.abs(v) < 1) & (yy > HORIZON + 9) & np.isin(fond, [P.i(loin('pre', .3), 2), P.i(loin('pre', .1), 1)])
        for y0, y1, d in ((0, 146, .4), (146, 166, .24), (166, H, .08)): z = k & (yy >= y0) & (yy < y1); im[z] = P.tons(loin('eau', d), np.maximum(3, (e.astype(int) - 1) % 6))[z]
        soleil = k & (np.abs(xx - SOLEIL[0] + 2) < 5 + (yy - HORIZON) * .16) & (yy % 2 == 0) & (N.bruit(H, L, 60 + i // 4 % 8, 3, .4) > .35); im[soleil] = P.i('eau', 5)     # le chemin de lumière
        for q, (a, b) in enumerate(((-15, -10), (20, -11))):    # deux fumées : elles montent, s'élargissent, puis se perdent
            for j in range(26):
                p = (j + t * 26 * 1) % 26; X = VILLAGE[0] + a + round(p * .34 + 1.6 * math.sin(p * .38 + q)); Y = VILLAGE[1] + b - round(p); g = 1 + (p > 8) + (p > 17)
                if (j * 5 + q) % 7 > p / 6: im[Y, X:X + g] = P.i(loin('fumee', .1), 4 if p < 14 else 3)
        for x, y, ph in vole:                                  # trois oiseaux qui planent sur place, battement rare
            a = (0, 0, 0, 0, 0, 0, 1, 2, 1, 0, 1, 2, 1, 0, 0, 0)[(i // 1 + ph) % 16]; y2 = y + round(1.4 * math.sin(math.tau * (t + ph / 9)))
            for s in (-1, 1):
                for j in range(1, 5): im[y2 - (j if a == 0 and j < 3 else 2 if a == 0 else -j // 2 if a == 2 else 0), x + s * j] = P.i('roche', 0)
            im[y2, x] = P.i('roche', 0)
        m = sol > 0; im[m] = sol[m]
        for b in BRANCHES: branche(im, *b)
        N.poser(im, tr.a, 50 - tr.ox, 262 - tr.oy)
        for q, (x, y, s) in enumerate(F): N.poser(im, s.a, x - s.ox + round(1.5 * repf[q][i]), y - s.oy + round(.7 * repf[q][i - 1]))
        for q, (b, a, s, sou) in enumerate(plantes):
            if sou: z, g = M.plier(s.a, sou * 1.7 * rep[q][i]); N.poser(im, z, a - s.ox - g, b - s.oy)
            else: N.poser(im, s.a, a - s.ox, b - s.oy)
        out.append(im)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    ou = sys.argv[1]; os.makedirs(ou, exist_ok=True); une = '--une' in sys.argv
    if une: NB = 1
    I = images()
    for h in [a for a in sys.argv[2:] if a in HEURES] or HEURES:
        c, n, t = ciel(h), nuages(h), table(h); Image.fromarray(c).save(f'{ou}/{h}-ciel.png'); Image.fromarray(n).save(f'{ou}/{h}-nuages.png')
        f = c.copy(); k = n[:, :L, 3] > 0; f[k] = n[:, :L, :3][k]; k = I[0] > 0; f[k] = t[I[0]][k]; Image.fromarray(f).save(f'{ou}/{h}.png'); print(h, len(np.unique(f.reshape(-1, 3), axis=0)), 'couleurs')
        if not une:
            pl = np.zeros((H * math.ceil(NB / 4), 4 * L, 4), np.uint8)
            for i, im in enumerate(I): y, x = i // 4 * H, i % 4 * L; pl[y:y + H, x:x + L, :3] = t[im]; pl[y:y + H, x:x + L, 3] = np.uint8(im > 0) * 255
            Image.fromarray(pl).save(f'{ou}/{h}-terre.webp', lossless=True, method=4)
