"""Essai du moteur : un ruisseau sous les hêtres (hors histoire, affiché nulle part sur la plateforme). Un seul dessin, quatre ambiances.
Usage : python3 outils/moteur/essai_ruisseau.py DOSSIER [matin|couchant|nuit|pluie …]     → <ambiance>.png, <ambiance>-planche.webp (48 images sur 4 colonnes, 8 par seconde)
        … DOSSIER --image matin 12      une seule image, pour régler. Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import couleurs as C, mouvement as M, nature as N

L, H, NB, IPS = 560, 308, 48, 8; DUREE = NB / IPS; SOL = 92      # SOL : lisière, là où commence le sol
CIEL = 'c4e08c'
P = C.Palette({
    'herbe': '16403c 1f5a42 2f7a40 519a42 7dba4a b0d862', 'mousse': '14342c 1f5236 34743a 5a983e 8cbc4c b8dc6a', 'feuille': '0c2a24 14402c 205a32 34763a 5a9a44 94c454',
    'ecorce': '141c28 243240 364850 50666a 74887e 9caa94', 'roche': '20262e 3c4850 5c6c70 84948e aebaa6 d6dcc0', 'terre': '3e2620 60402e 805a3c a07a50 bc986a d8bc8c',
    'eau': '12303c 1c4a56 2a6a74 459094 86c4b4 dcf4dc', 'jour': '4e8e5a 74ac60 9cc870 c4e08c dcec9c f0f6bc', 'fleur': '3a2a50 7a5a9a b48ad0 e0b8ec f4e4f8 fffaf0', 'morte': '4a2c1c 6e4424 8a5a2c a8743a c89850 e4c070',
    'bois': '2a1a1c 432a26 5c4030 7c583c 9e764e bc9464', 'fer': '14161e 262a36 3c4252 5a6274 868ea0 b8c0cc', 'feu': '8a3a1c c8622a f0943a ffc45a ffe48c fff8d8'}, brille=('feu',))
_l = lambda y: .34 + .66 * np.clip((y - SOL) / (H - 40 - SOL), 0, 1.1)       # taille des choses selon la profondeur


def planche_fond():
    """Le lointain : la lumière au bout du bois, puis trois rangs de troncs de plus en plus sombres."""
    yy, xx = np.mgrid[0:H, 0:L]; k = np.clip(4.4 - np.hypot((xx - 330) / 150, (yy - 62) / 60) * 2.1 + .22 * N.bruit(H, L, 1, 9, 5), 0, 4); im = P.tons('jour', np.round(k)); r = random.Random(4)
    for rang, (d, n, e, pied) in enumerate(((.62, 30, 3.2, SOL - 12), (.40, 20, 6, SOL - 6), (.20, 12, 9, SOL + 1))):
        f, m = P.loin('feuille', d, CIEL), P.loin('ecorce', d, '6aa060'); x = -6.
        while x < L:                                            # troncs par petits groupes, écarts inégaux
            w = e * r.uniform(.7, 1.35); q = r.uniform(-3, 3); y1 = pied + r.randint(-2, 3)
            for y in range(y1): c = round(x + q * (1 - y / y1)); g = w * (1 + 1.1 * max(0, (y - y1 + 7) / 7) ** 2) / 2; a, b = max(0, int(c - g)), max(0, int(c + g) + 1); im[y, a:b] = P.i(m, 1); im[y, a:min(b, a + max(1, int(g * .6)))] = P.i(m, 2)
            if rang and r.random() < .7:
                y = r.randint(20, 46); s = r.choice((-1, 1))
                for j in range(15 + 4 * rang): im[max(0, y - int(j ** 1.25 * .7)):max(0, y - int(j ** 1.25 * .7)) + 1 + rang // 2, min(L - 1, max(0, int(x + s * j)))] = P.i(m, 1)
            x += r.choice((.45, .7, 1.2, 1.9)) * L / n
        for i in range(int(L / (15 + 5 * rang)) + 2):          # broussailles au pied du rang
            s = N.buisson(P, r.randint(20, 34) + 5 * rang, 9 + 4 * rang, 40 * rang + i, f, -.5); N.poser(im, s.a, round(i * (15 + 5 * rang) - 8 + r.uniform(-5, 5)) - s.ox, pied + 2 - s.oy + r.randint(-2, 1))
    return im


RUIS = N.trace([(392, 84, 3), (372, 98, 6), (300, 116, 11), (268, 138, 17), (330, 168, 27), (352, 206, 38), (250, 256, 54), (150, 330, 72)])
U, V = N.repere(RUIS, H, L)
CHEMIN = N.trace([(150, 86, 3), (160, 100, 6), (132, 122, 11), (92, 150, 19), (62, 196, 30), (-30, 252, 44)]); _, VC = N.repere(CHEMIN, H, L)
LANTERNE = (208, 176)


def planche_sol():
    yy, xx = np.mgrid[0:H, 0:L]; bord = SOL + np.round(2 * N.bruit(H, L, 21, 6, 200)[0])
    # lumière : des flaques sous les trouées, couchées dans le sens du sol ; l'ombre des grands troncs part vers la droite
    flaques = np.zeros((H, L))
    for x, y, a in ((330, 120, 60), (430, 150, 74), (190, 132, 54), (90, 182, 70), (430, 236, 86), (238, 226, 58), (520, 196, 48)): flaques = np.maximum(flaques, 1.25 - np.hypot((xx - x) / a, (yy - y) / (a * .27)))
    v = 1.35 + 1.35 * np.clip(flaques, 0, 1) + .34 * N.bruit(H, L, 22, 15, 4) + .15 * N.bruit(H, L, 23, 4, 1.4) - .9 * (yy < SOL + 9 + 3 * N.bruit(H, L, 24, 8, 200)[0]) - .5 * np.clip((yy - 262) / 46, 0, 1); T = N.taches(v, (1.05, 2.0, 2.75), 18) + 1; im = P.tons('herbe', T)
    c = np.abs(VC) + .12 * N.bruit(H, L, 25, 4, 1.6) + .16 * (N.bruit(H, L, 27, 9, 3) > 1.1); t = c < 1; im[t] = P.tons('terre', N.taches(np.clip(v * .8 + .5 + .35 * N.bruit(H, L, 26, 7, 2), 0, 4), (1.2, 2.3, 3.2), 14) + 1)[t]; rive = t & ~np.roll(t, 1, 0); im[rive] = P.i('terre', 1); im[t & (c > .86) & ~rive] = P.i('terre', 2)
    a = np.abs(V) + .05 * N.bruit(H, L, 30, 3, 1.2)            # berge : herbe qui surplombe, terre, galets
    m = (a < 1.24) & (yy > SOL - 6); im[m] = P.tons('mousse', np.where(V < 0, 2, 3))[m]; m = (a < 1.13) & (yy > SOL - 6); im[m] = P.tons('terre', np.where(V < 0, 1, 3))[m]; im[(a < 1.04) & (yy > SOL - 6)] = P.i('terre', 1); im[yy < bord] = 0; return im, T


def sprites(T):
    """Tout ce qui est planté : [(y du pied, x, sprite, nature)], du fond vers l'avant. nature règle la réponse au vent."""
    eau = lambda x, y, m=1.3: abs(V[int(min(H - 1, max(0, y))), int(min(L - 1, max(0, x)))]) < m; chemin = lambda x, y, m=1.1: abs(VC[int(min(H - 1, max(0, y))), int(min(L - 1, max(0, x)))]) < m; O = []; r = random.Random(11)
    for x, y, w, g in ((22, 118, 27, 61), (118, 100, 13, 65), (236, 101, 15, 62), (272, 97, 10, 64), (440, 104, 19, 67), (478, 98, 12, 63), (548, 130, 31, 68)): O.append((y, x, N.tronc(P, w, y + 4, g, penche=r.uniform(-5, 5)), 'tronc'))
    pris = [(x, y) for y, x, *_ in O]
    pose = N.semis([('buisson', 60, 34, 9, .5), ('fougere', 30, 17, 22, .8), ('pierre', 46, 15, 10, 0), ('fleur', 17, 8, 34, .55), ('touffe', 9, 5, 210, .35)], (4, SOL + 8, L - 4, H - 4), 6, echelle=_l,
                   interdit=lambda x, y: eau(x, y) or chemin(x, y) or any(math.hypot(x - a, (y - b) / .42) < 24 for a, b in pris) or math.hypot(x - LANTERNE[0], (y - LANTERNE[1]) / .42) < 16)
    for i, (n, x, y) in enumerate(pose):
        e = _l(y); t = int(T[y, x])
        if n == 'buisson': s = N.buisson(P, round(r.uniform(34, 50) * e), round(r.uniform(20, 28) * e), 100 + i, 'feuille', .35 * (t - 2))
        elif n == 'fougere': s = N.fougere(P, max(7, round(r.uniform(17, 23) * e)), i, 'mousse')
        elif n == 'pierre': s = N.pierre(P, max(3, round(r.uniform(9, 19) * e)), max(3, round(r.uniform(8, 13) * e)), i)
        elif n == 'fleur': s = N.fleur(P, max(3, round(9 * e)), i, r.choice((2, 3, 4)))
        else: s = N.touffe(P, max(2, round(r.uniform(6, 11) * e)), i, 'herbe', min(4, max(2, t + r.choice((0, 1, 1)))))
        O.append((y, x, s, n))
    for i in range(120):                                       # l'herbe des berges, penchée sur l'eau
        k = r.randrange(40, len(RUIS)); x, y, w = RUIS[k]; s_ = r.choice((-1, 1)); a, b = RUIS[min(k + 1, len(RUIS) - 1)][:2] - RUIS[k - 1][:2]; n = math.hypot(a, b / .42) or 1; X, Y = x - s_ * (b / .42) / n * w * 1.2, y + s_ * a / n * w * 1.2 * .42
        if 2 < X < L - 2 and SOL + 3 < Y < H + 5: O.append((round(Y), round(X), N.touffe(P, max(3, round(r.uniform(7, 13) * _l(Y))), 900 + i, 'mousse', r.choice((3, 4))), 'touffe'))
    for x, y, w, h, g in ((300, 178, 13, 10, 3), (352, 191, 8, 6, 4), (284, 140, 7, 5, 5), (268, 250, 17, 13, 6), (200, 268, 10, 7, 8), (330, 224, 9, 7, 9)): O.append((y, x, N.pierre(P, w, h, 70 + g), 'gue'))
    return sorted(O, key=lambda q: q[0])


def poteau():
    """Une lanterne pendue à sa perche : elle se balance après la rafale, elle n'éclaire que la nuit et sous la pluie."""
    a = np.zeros((66, 34), np.uint8); a[8:66, 5:9] = P.i('bois', 3); a[8:66, 5] = P.i('bois', 5); a[8:66, 8] = P.i('bois', 1); a[10:13, 5:28] = P.i('bois', 3); a[10, 5:28] = P.i('bois', 5); a[12, 9:28] = P.i('bois', 1)
    for j in range(9): a[13 + j, 17 - j:19 - j] = P.i('bois', 2)
    return N.Sprite(N.cerner(a, P.i('bois', 0)), 8, 66)
def lanterne(k):
    a = np.zeros((19, 11), np.uint8); a[0:4, 5] = P.i('fer', 3); a[4, 3:8] = P.i('fer', 4); a[5, 2:9] = P.i('fer', 2); a[6:14, 2:9] = P.i('fer', 2); a[7:13, 3:8] = P.i('feu', 3 + (k > 0)) if k is not None else P.i('eau', 2); a[14, 2:9] = P.i('fer', 1); a[15, 3:8] = P.i('fer', 3)
    if k is not None: a[9 - (k > 1):13, 4:7] = P.i('feu', 5)
    else: a[7:10, 3] = P.i('eau', 4)
    a[7:13, 5] = P.i('fer', 2) if k is None else a[7:13, 5]; return N.cerner(a, P.i('fer', 0))


VOUTE = [(-10, 4, 120, 60, .1), (90, -8, 110, 44, -.4), (176, -12, 90, 38, -.2), (252, -16, 90, 36, .2), (420, -14, 100, 40, .1), (500, -2, 130, 58, -.3), (560, 14, 90, 66, -.5), (330, -22, 90, 34, .5)]


class Scene:
    def __init__(s, heure='matin'):
        s.heure = heure; s.pluie = heure == 'pluie'; s.allume = heure in ('nuit', 'pluie'); s.fond = planche_fond(); s.sol, T = planche_sol(); s.O = sprites(T); yy, xx = np.mgrid[0:H, 0:L]; s.yy, s.xx = yy, xx
        s.vent = M.Vent(L, dict(matin=1.0, couchant=.7, nuit=.35, pluie=1.15)[heure]); souple = dict(tronc=(0, 1, 1), buisson=(1.5, 1.3, .4), fougere=(3.2, 1.5, .3), touffe=(2.6, 1.9, .35), fleur=(2.8, 1.6, .28), pierre=(0, 1, 1), gue=(0, 1, 1))
        s.rep = [None if not souple[n][0] else souple[n][0] * _l(y) * s.vent.reponse(x, NB, *souple[n][1:], graine=i % 7, duree=DUREE) for i, (y, x, _, n) in enumerate(s.O)]
        s.voute = [(x, y, N.feuillage(P, l, h, 300 + i, 'feuille', c, .35, 10), 3.4 * s.vent.reponse(x, NB, .75, .45, i, DUREE)) for i, (x, y, l, h, c) in enumerate(VOUTE)]
        s.pot = poteau(); s.bal = 5.5 * s.vent.reponse(LANTERNE[0], NB, .8, .10, 3, DUREE); s.feu = M.vacille(NB, 5); s.table = P.table(heure)
        # ombres portées, une fois pour toutes : couchées vers la droite, plus longues au couchant ; aucune la nuit ni sous la pluie
        s.ombre = np.zeros((H, L), int); f = dict(matin=.95, couchant=1.9, nuit=0, pluie=0)[heure]
        for y, x, q, n in s.O:
            w = q.larg * (.18 if n == 'tronc' else .40); e = _l(y)
            if n == 'tronc' and f: d = yy - y; s.ombre |= (np.abs(d - (xx - x) * .20) < w * .34 * (1 - (xx - x) / (150 * f * e + 1)) + 1) & (xx > x) & (xx < x + 150 * f * e)
            elif n not in ('touffe', 'fleur'): s.ombre |= np.hypot((xx - x - 2 * f) / w, (yy - y) / (w * .24 + 1)) < 1
        s.ombre &= s.yy > SOL
        # rais de lumière : le matin et au couchant seulement
        s.rais = np.zeros((H, L), int)
        if heure in ('matin', 'couchant'):
            for x, w, h in ((286, 34, 190), (352, 18, 170), (428, 46, 214), (166, 24, 176)): q = xx + yy * .46 - x; s.rais |= (q > 0) & (q < w) & (yy < h + 6 * np.sin(xx * .35)) & (yy > 16)
        r = random.Random(8); s.mortes = [(r.uniform(-80, L), r.uniform(20, 150), r.random(), r.uniform(60, 150), r.choice((1, 1, 2)), r.randint(2, 4)) for _ in range(9)]
        s.gouttes = [(r.uniform(-60, L), r.random(), r.uniform(.6, 1.), r.random()) for _ in range(230)]; s.ronds = [(r.randrange(L), r.randrange(SOL + 6, H), r.random()) for _ in range(150)]
        s.lucioles = [(r.uniform(20, L - 20), r.uniform(SOL + 10, 250), r.randrange(99), r.randint(1, 3)) for _ in range(16)]

    def image(s, n):
        t = n / NB; im = s.fond.copy(); m = s.sol > 0; im[m] = s.sol[m]; yy, xx = s.yy, s.xx; pique = []
        e = N.courant(P, U, V, t, 3, 3); q = (e > 0) & (yy > SOL - 6); im[q] = e[q]
        ecl = q & (((V * 9).astype(int) + (U * 7).astype(int)) % 11 == 0) & (np.sin(6.28 * (2 * t) + U * 4 + V * 9) > .82); im[ecl & (s.heure != 'nuit')] = P.i('eau', 5)
        im = C.eclairer(im, -s.ombre.astype(int), 1)
        for (y, x, o, nat), rep in zip(s.O, s.rep):
            if nat == 'gue':                                   # écume : un collier qui se défait vers l'aval
                w = o.larg * .5; dd = np.hypot((xx - x) / (w + 1), (yy - y - 1) / (w * .30 + 2)); k = (dd < 1.05 + .12 * np.sin(np.arctan2(yy - y, xx - x) * 5 + 6.28 * 2 * t)) & (dd > .86) & (e > 0); im[k] = P.i('eau', 4)
            a, ox = (o.a, o.ox) if rep is None else (lambda b, g: (b, o.ox + g))(*M.plier(o.a, rep[n], max(0, o.a.shape[0] - o.oy)))
            N.poser(im, a, x - ox, y - o.oy)
        x, y = LANTERNE; N.poser(im, s.pot.a, x - s.pot.ox, y - s.pot.oy); l = lanterne(int(s.feu[n]) if s.allume else None); d = float(np.clip(s.bal[n], -9, 9)); lx, ly = x + 19, y - 53
        b2 = np.zeros((l.shape[0], l.shape[1] + 20), np.uint8)   # elle pend : l'attache ne bouge pas, le bas se balance
        for j in range(l.shape[0]): k = 10 + int(round(d * j / l.shape[0])); b2[j, k:k + l.shape[1]] = l[j]
        N.poser(im, b2, lx - 16, ly); lx = lx + int(round(d * .6)); ly += 11
        for vx, vy, o, rep in s.voute: a, g = M.plier(o.a[::-1], rep[n], 0, 1.2); a = a[::-1]; N.poser(im, a, vx - o.ox - g, vy - o.oy)
        lum = np.zeros((H, L), int)
        if s.rais.any(): lum += s.rais * (im > 0)
        im = C.eclairer(im, lum, 1, 4)
        if s.heure != 'pluie':                                 # feuilles mortes : elles partent avec la rafale, planent, se posent
            for x0, y0, dec, v, tours, ton in s.mortes:
                k = (t + dec) % 1; X, Y = x0 + v * (k + .9 * k * k), y0 + 128 * k + 7 * math.sin(6.28 * k * 3); f = int(k * 14) % 3
                if .03 < k < .97 and s.heure != 'nuit':
                    for i, j in (((0, 0), (1, 0), (1, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 0), (0, 0)))[f]:
                        if 0 <= int(Y) + j < H and 0 <= int(X) + i < L: im[int(Y) + j, int(X) + i] = P.i('morte', ton + (j == 0))
        if s.allume:                                           # lumière de la lanterne : des crans dans la matière, bord grignoté par paquets
            r = 74 + 4 * s.feu[n]; sol = np.hypot(xx - lx + 6, (yy - LANTERNE[1] - 4) * 2.3) / r; pres = np.hypot(xx - lx, yy - ly) / 30   # une flaque couchée au sol, un halo court autour du verre
            q = np.floor(np.clip(1 - np.minimum(sol, pres) + .07 * M_BRUIT, 0, .999) * 4).astype(int); q[(np.abs(xx - x) < 6) & (yy > ly - 14) & (yy < y + 1)] = 2; im = C.eclairer(im, np.minimum(q, 2), 0, 5); s.chaud = q
        rvb = s.table[im].astype(np.uint8)
        if s.allume:                                           # et sa couleur : la même matière, vue à la table du jour, réchauffée
            for c in (1, 2, 3): q = s.chaud >= c; rvb[q] = s.chaude[c - 1][im][q]
            if s.heure == 'nuit':
                for x, y, g, f in s.lucioles:
                    v = float(M.bruit_boucle(t, g, 1.2)); X, Y = int(x + 14 * M.bruit_boucle(t, g + 1, .5)), int(y + 7 * M.bruit_boucle(t, g + 2, .5))
                    if v > .15 and 0 < X < L - 1 and 0 < Y < H - 1: rvb[Y, X] = (236, 250, 150); 
                    if v > .6 and 0 < X < L - 1 and 0 < Y < H - 1: rvb[Y, X - 1:X + 2] = np.maximum(rvb[Y, X - 1:X + 2], (150, 180, 84)); rvb[Y - 1:Y + 2, X] = np.maximum(rvb[Y - 1:Y + 2, X], (150, 180, 84)); rvb[Y, X] = (250, 255, 200)
        if s.pluie:
            incl = .22 + .2 * float(s.vent(L / 2, t))
            for x, dec, v, prof in s.gouttes:
                k = (t * 6 + dec) % 1; yb = SOL + (H - SOL) * prof ** .7; yh = -20 + (yb + 20) * k; lon = 5 + 7 * prof; X = x + 60 + incl * yh
                for j in range(int(lon)):
                    a, b = int(yh - j), int(X - incl * j)
                    if 0 <= a < H and 0 <= b < L: rvb[a, b] = np.uint8(rvb[a, b] * .45 + np.array((168, 196, 204)) * .55)
            for x, y, dec in s.ronds:
                k = (t * 6 + dec) % 1; e_ = e[y, x] > 0; c = (150, 184, 184)
                if k < .5:
                    w = 1 + int(k * (10 if e_ else 5) * _l(y))
                    for i, j in ((-w, 0), (w, 0), (-w // 2, -1), (w // 2, 1 if e_ else -1)):
                        if 0 <= y + j < H and 0 <= x + i < L: rvb[y + j, x + i] = c
        return rvb


M_BRUIT = N.bruit(H, L, 77, 3, 2)


def preparer(heure):
    s = Scene(heure)
    if s.allume: h = C.HEURES[heure]; s.chaude = [P.table(dict(clarte=(.12 - .02 * c, a), vif=v, ombre=(.030 + .008 * c, -.012 + .006 * c), lumiere=(.034 + .014 * c, .004 + .010 * c))) for c, a, v in ((1, .56, .50), (2, .70, .58), (3, .84, .66))]
    return s


if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); reste = sys.argv[2:]
    if '--image' in reste: h, n = reste[1], int(reste[2]); Image.fromarray(preparer(h).image(n)).resize((L * 2, H * 2), 0).save(f'{D}/{h}-{n}.png'); sys.exit()
    for h in reste or list(C.HEURES):
        s = preparer(h); F = [s.image(i) for i in range(NB)]; Image.fromarray(F[0]).save(f'{D}/{h}.png'); pl = np.zeros((H * NB // 4, L * 4, 3), np.uint8)
        for i, f in enumerate(F): pl[i // 4 * H:i // 4 * H + H, i % 4 * L:i % 4 * L + L] = f
        Image.fromarray(pl).save(f'{D}/{h}-planche.webp', lossless=True, quality=80, method=4); print(h, os.path.getsize(f'{D}/{h}-planche.webp') // 1024, 'Ko')
