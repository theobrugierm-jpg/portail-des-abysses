"""La Clairière du Couchant (chapitre 2, scènes 3 et 4), en grand : 560 x 308, scène de 320 x 180 en (120, 24), pieds en y = 174.
Même lieu que ../combat/crepuscule.py (le duel de la carte), redessiné : arbres à branches et bouquets de feuilles, collines, souche de Tobie et son livre,
fougères où se cachent Elodie et Lisa. `fond` et `devant` servent aux films (204 lignes) comme au décor des dialogues.
Usage : python3 couchant.py decor.png [soir de 0 à 1]"""
import math, os, random, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'combat'), os.path.join(ICI, '..', 'village')]
import scene as C, clairiere as D, pinceaux_foret as P
LARGE, HAUT, SOL, HF = 560, int(os.environ.get('COUCHANT_H', 308)), 174, 204                      # monde ; un film en montre les 204 premières lignes
MILIEU, SOLEIL, HORIZON = 0, 286, 126                          # caméra fixe ; place du soleil ; lisière au fond
LIVRE = True; SOUCHE = (486, 171)                                            # la souche où Tobie lit
CIEL = P.rampe('1c1840 2a2054 402765 5f2f72 87397a b04a74 d5606a ee8058 fba652 ffca6a ffe698')
HERBE = P.rampe('16203a 1f2f45 2c4450 41604f 6d7c4c a8984e e0b95e ffe08a')
ROUSSI = P.rampe('1c141c 2e1e20 4a3024 6c482a 8f6430 b2843c cfa250 e8c470')      # herbe roussie, du brûlé à la paille
LUNE = None                                                   # la nuit : 0 = la lune derrière les arbres, 1 = au-dessus ; None = le couchant
DERIVE = .0025                                                # vitesse des nuages (0 dans une boucle)
NUIT_CIEL = P.rampe('0e1230 121a3e 18244c 22345c 2e4668 3c5a74'); PALE = [(214, 224, 238), (250, 250, 244), (196, 208, 230)]
BOUCLE = None                                                 # durée d'une boucle en ms : vent, étoiles et lucioles y font un nombre entier de tours, le retour ne se voit pas
def tour(t, periode):
    """Angle à l'instant t d'un mouvement d'environ `periode` ms."""
    return 2 * math.pi * t / (periode if BOUCLE is None else BOUCLE / max(1, round(BOUCLE / periode)))
FEU_SOL = np.array([255, 176, 92])


def bruit(x, y, g=0):
    """Bruit doux entre 0 et 1 : hasard aux coins de chaque case, fondu entre eux."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); h = lambda a, b: P.alea(i + a, j + b, g)
    return (h(0, 0) * (1 - u) + h(1, 0) * u) * (1 - v) + (h(0, 1) * (1 - u) + h(1, 1) * u) * v


def au_couchant(im, cote):
    """Accorde un personnage (tableau RGBA) à la lumière du soir : teintes un peu refroidies, liseré chaud du côté du soleil et sur le dessus. cote : 1 = soleil à droite."""
    a = im.astype(float); v = im[..., 3] > 0; r = np.pad(v, 1); vide = ~r
    a[..., :3] = a[..., :3] * (.86, .74, .84) + (12, 4, 16)
    lat, haut = (vide[1:-1, 2:] if cote > 0 else vide[1:-1, :-2]) & v, vide[:-2, 1:-1] & v
    for m, k in ((lat, .58), (haut & ~lat, .34)): a[m, :3] = a[m, :3] * (1 - k) + FEU_SOL * k
    return np.uint8(np.clip(a, 0, 255))


def arbre(R, g, cote):
    """Grand arbre à contre-jour : fût, branches qui se voient dans les trouées, bouquets de feuilles bordés d'or du côté du soleil."""
    q = random.Random(g * 7); w, h = int(R * 3.4), int(R * 3.3); t = P.Toile(w, h, w // 2, h - 6); X, Y = t.X, t.Y; TR = P.rampe('140f28 20163a 33224a 4a3054 6e4454 b0704e'); FE = P.rampe('17142e 221c3e 2f2a4c 40395a 5a4a60 86605e')
    def bois(x0, y0, x1, y1, e0, e1):
        dx, dy = x1 - x0, y1 - y0; u = np.clip(((X - x0) * dx + (Y - y0) * dy) / (dx * dx + dy * dy), 0, 1); px, py = X - x0 - u * dx, Y - y0 - u * dy; e = e0 + (e1 - e0) * u; m = np.hypot(px, py) < e
        lum = .3 + .42 * cote * px / np.maximum(e, .6) + (P.alea(X // 2, Y // 4, g) - .5) * .22; t.peindre(m, P.tons(TR, np.clip(lum, 0, .99)))
    e = R * .13; pen = q.uniform(-.1, .1) * R; bois(0, 3, pen, -R * 1.0, e * 1.25, e * .8)
    for k in (-1, 1): bois(k * e * .4, 1, k * e * 2, 4, e * .8, e * .25)
    B = []
    for i in range(7):
        an = -math.pi / 2 + (i - 3) * .44 + q.uniform(-.1, .1); l = R * q.uniform(.95, 1.15); x0, y0 = pen * .8, -R * q.uniform(.62, 1.); x1, y1 = x0 + l * math.cos(an) * 1.05, y0 + l * math.sin(an) * .86 - R * .16; bois(x0, y0, x1, y1, e * .55, e * .2); B.append((x1, y1))
    L_ = [(x + q.uniform(-3, 3), y + q.uniform(-3, 3), R * q.uniform(.34, .46)) for x, y in B] + [(pen + R * q.uniform(-.78, .78), -R * q.uniform(1.0, 1.95), R * q.uniform(.24, .4)) for _ in range(9)]
    L_ = [(x, y, r) for x, y, r in L_ if math.hypot(x - pen, (y + R * 1.45) * 1.05) < R * 1.12]; L_.sort(key=lambda v: v[1] - cote * v[0] * .25)
    for i, (x, y, r) in enumerate(L_):                        # du haut vers le bas : chaque bouquet se pose sur le précédent
        u, v = (X - x) / r, (Y - y) / (r * .82); an = np.arctan2(v, u); d = np.hypot(u, v) + .10 * np.sin(an * 7 + i * 2 + g) + .07 * np.sin(an * 13 + i) + (P.alea(X // 2, Y // 2, g + i) - .5) * .26; m = d < 1
        lum = .36 + .30 * cote * u - .24 * v + (P.alea(X // 2, Y // 2, g + 30 + i) - .5) * .30; lum = np.where(d > .84, lum - .16, lum); t.peindre(m, P.tons(FE, np.clip(lum, 0, .82)))
        b = m & (d > .62) & (cote * u * .8 - v * .75 > .58) & (P.alea(X, Y, g + 60 + i) < .62); t.peindre(b, P.tons(P.rampe('9a5a58 d08450 f6b45c'), np.clip(.2 + .6 * P.alea(X // 2, Y, g + i), 0, .99)))        # feuilles prises par le soleil
    return t


def fougere(g, l, cote):
    """Fougère de près : longues frondes en arc, folioles de plus en plus courtes, pointes dorées du côté du soleil."""
    q = random.Random(g); t = P.Toile(int(l * 2.6), int(l * 1.5), int(l * 1.3), int(l * 1.5) - 4); V_ = P.rampe('10142a 162a36 20403c 34584a 567c50 98a458 e0b860'); n = 9
    for k in sorted(range(n), key=lambda k: -abs(k - (n - 1) / 2)):
        an = -math.pi / 2 + (k - (n - 1) / 2) * .29 + q.uniform(-.1, .1); lon = l * q.uniform(.8, 1.08) * (1 - .05 * abs(k - 4)); x = y = 0.; s0 = 1 if math.cos(an) > 0 else -1; pts = []
        for i in range(int(lon)): x += math.cos(an); y += math.sin(an); an += s0 * (.012 + .05 * (i / lon) ** 1.5); pts.append((x, y, an))
        clair = 1 if s0 == cote else 0
        for i, (x, y, an) in enumerate(pts):
            u = i / lon; f = l * .25 * min(1, u * 5) * (1 - u) ** .75 + .6
            if i % 3 == 0 and u > .12:
                for sg in (-1, 1):
                    b = an + sg * 1.05
                    for j in range(1, int(f) + 1):
                        c = 1 + (j > f * .35) + (sg * math.cos(an) < 0) + clair * (j > f * .7); t.pt(round(x + j * math.cos(b)), round(y + j * math.sin(b)), V_[min(6, c + (u > .7) * clair)])
                        if j < f * .6: t.pt(round(x + j * math.cos(b)), round(y + j * math.sin(b)) + 1, V_[1])
            t.pt(round(x), round(y), V_[2 + clair + (u > .85) * 2 * clair])
    return t


_S = None
def souche(a, livre=False):
    """Vieille souche de hêtre : écorce, racines, cernes à la lumière du soir ; le livre au fil rouge posé dessus pendant le duel."""
    global _S
    if _S is None:
        t = P.Toile(76, 44, 38, 34); X, Y = t.X, t.Y; EC_ = P.rampe('17112a 281c3a 402c48 5e4252 8a5c54 c88858'); q = 15 + np.clip(Y + 8, 0, 20) ** 1.5 / 9 + 1.2 * np.sin(X * .5); m = (np.abs(X) < q) & (Y > -16) & (Y < 5 - np.abs(X) * .10 + 1.3 * np.sin(X * .7))
        t.peindre(m, P.tons(EC_, np.clip(.36 - .026 * X + .20 * np.sin(X * .95 + 1.2 * np.sin(Y / 5.)) + (P.alea(X, Y // 3, 5) - .5) * .2, 0, .99)))
        mo = m & (P.alea(X // 2, Y // 2, 8) < np.clip((Y + 4) / 14, 0, .55)); t.peindre(mo, P.tons(P.rampe('24304a 34504c 56704e 8a8e50'), np.clip(.5 - .02 * X + (P.alea(X, Y, 9) - .5) * .4, 0, .99)))
        d = np.hypot(X / 15.5, (Y + 16) / 5.) + .04 * np.sin(np.arctan2(Y + 16, X) * 5); t.peindre(d < 1.08, EC_[1]); t.peindre(d < .97, P.tons(P.rampe('7a5450 a87458 d49c64 f0c47c'), np.clip(.62 - .016 * X + .16 * np.sin(d * 21), 0, .99))); t.peindre((np.abs(Y + 16 + .3 * X) < .6) & (X > -1) & (d < .9), P.hexa('6a4648'))
        t.contour(P.hexa('120d24')); _S = t.a
    C.poser(a, _S, SOUCHE[0] - 38, SOUCHE[1] - 34)
    if livre:
        for j, l in enumerate(('..kkkkkkkk..', '.kbbbbbbbbk.', 'kbBggggBbbk.', 'kBbbbbbbbbkr', 'kwwwwwwwwwkr', 'kkkkkkkkkkr.', '..........r.')):
            for i, c in enumerate(l):
                if c != '.': C._pt(a, SOUCHE[0] - 7 + i, SOUCHE[1] - 21 + j, {'k': (30, 14, 26), 'b': (122, 52, 46), 'B': (176, 84, 58), 'g': (236, 188, 96), 'w': (240, 222, 190), 'r': (214, 40, 48)}[c])


_F = None
def _monter():
    F = {}; r = random.Random(31); yy, xx = np.mgrid[0:HAUT, 0:LARGE]
    d = np.hypot((xx - SOLEIL) / 2.4, yy - HORIZON + 6)
    v = np.clip(yy / (HORIZON + 6), 0, 1) ** 1.25 * .84 + .30 * np.exp(-(d / 42) ** 2) + (P.alea(xx, yy, 1) - .5) * .045; F['ciel'] = P.tons(CIEL, np.clip(v, 0, .999))
    F['etoiles'] = [(r.randrange(LARGE), int(66 * r.random() ** 1.5) + 4, r.random()) for _ in range(60)]
    F['nuages'] = [(r.randrange(LARGE), 24 + 10 * i + r.randrange(5), r.randrange(34, 96), i) for i in range(8)]
    # Rideaux de forêt : silhouettes noyées dans la brume, plus sombres en approchant ; une trouée laisse passer le soleil.
    def rideau(n, y0, rmin, rmax, ram, teinte, k, trou, g):
        t = P.Toile(LARGE, HAUT, 0, 0); q = random.Random(g)
        for i in range(n):
            x = i * LARGE / n + q.uniform(-4, 4); creux = math.exp(-((x - SOLEIL) / trou) ** 2)
            P.touffe(t, x, y0 + 26 * creux + 5 * math.sin(x / 37 + g) + q.uniform(-4, 4), q.uniform(rmin, rmax) * (1 - .4 * creux), ram, i, -.05)
        haut = np.argmax(t.a[..., 3] > 0, 0); haut[~t.a[..., 3].any(0)] = HORIZON; t.peindre((t.Y > haut[None] + 6), P.R[ram][1]); a = t.a
        D.teinter(a, P.hexa(teinte), k); lum = np.exp(-np.abs(xx - SOLEIL) / 90.); bord = (yy - haut[None] < 2) & (a[..., 3] > 0)
        a[bord, :3] = (a[bord, :3] * (1 - .75 * lum[bord])[:, None] + np.array((255, 190, 110)) * (.75 * lum[bord])[:, None]).astype(np.uint8); return a
    F['rideaux'] = [(rideau(96, 97, 8, 13, 'hetre', 'c0607a', .80, 74, 1), .15), (rideau(82, 103, 9, 15, 'fonce', '7a3c70', .80, 74, 2), .3), (rideau(70, 108, 10, 17, 'sapin', '432857', .78, 80, 3), .5)]
    T = []
    for x, y, q, g in ((222, 128, 15, 7), (350, 128, 16, 8), (194, 129, 19, 9), (380, 129, 20, 10), (160, 130, 24, 3), (414, 130, 25, 4), (84, 131, 29, 11), (492, 131, 28, 12), (122, 132, 29, 2), (454, 132, 31, 5), (36, 134, 36, 1), (532, 134, 36, 6)): T.append(D.Plante(arbre(q, g, 1 if x < SOLEIL else -1), x, y, 2.5, .45))
    for i in range(32):
        x = i * 18
        if abs(x - SOLEIL) > 40: t = P.buisson(8 + i % 4, 'fonce', 60 + i); D.teinter(t.a, P.hexa('2e2048'), .62); t.a[:] = au_couchant(t.a, 1 if x < SOLEIL else -1); T.append(D.Plante(t, x, 132 + i % 3, 1, .4))
    F['lisiere'] = T
    # Clairière : ombre froide sur les bords, traînée de lumière rasante au milieu.
    sol = np.zeros((HAUT, LARGE, 4), np.uint8); bord = 126 + 2 * np.sin(xx / 19.) + 1.2 * np.sin(xx / 7. + 1); m = yy >= bord
    val = .30 + .06 * np.sin(xx / 33. + yy / 9.) + .05 * np.sin(xx / 13. - yy / 5.) + (P.alea(xx // 3, yy // 2, 3) - .5) * .07 + (P.alea(xx, yy, 4) - .5) * .06
    large = 36 + (yy - 126) * 1.9; val += .33 * np.exp(-((xx - SOLEIL) / large) ** 2) * np.clip(1.25 - (yy - 126) / 90, .12, 1) * (.86 + .3 * bruit(xx / 7., yy / 2.5, 8)) + .16 * np.exp(-(yy - bord) / 4.) * np.exp(-((xx - SOLEIL) / 130.) ** 2)
    val -= .16 * np.clip((yy - 188) / 60, 0, 1); sol[m, :3] = P.tons(HERBE, np.clip(val, .02, .98))[m]; sol[m, 3] = 255; F['sol'], F['masque_sol'] = sol, m
    F['paille'], F['brule'] = (P.tons(ROUSSI, np.clip(v, .02, .98)) for v in (val * .8 + .14, val * .55 - .02)); F['grain'] = .55 * P.alea(xx, yy, 21) + .45 * P.alea(xx // 2, yy, 22)
    pl = []
    for x, y, g in ((24, 150, 1), (62, 143, 2), (104, 139, 3), (140, 137, 7), (430, 139, 4), (466, 143, 8), (520, 147, 5), (548, 153, 6)): t = D.fougere(g, 9, 13 + (y - 132) // 2, 'sapin'); D.teinter(t.a, P.hexa('2a2444'), .55); pl.append(D.Plante(t, x, y, 5))
    F['derriere'] = pl
    F['troncs'] = []
    for x, y, l, g in ((14, 160, 30, 1), (546, 157, 28, 2)):       # deux grands fûts sombres qui encadrent la scène
        t = D.tronc(l, 162, g); D.teinter(t.a, P.hexa('1c1534'), .78); t.a[:] = au_couchant(t.a, 1 if x < SOLEIL else -1); F['troncs'].append((t, x, y))
    eclat = lambda x, y: 1.9 * math.exp(-((x - SOLEIL) / (40 + (y - 126) * 1.7)) ** 2)
    F['brins'] = [(x, y, q.randrange(4, 8) + (y > 182) * 2 + (y > 230) * 3, min(7, 1 + q.randrange(3) + eclat(x, y) + (q.random() < .12)), q.random()) for q in (random.Random(5),) for y in range(132, 304, 3) for x in (q.randrange(LARGE) for _ in range(16))]
    F['voute'] = [D.Plante(D.feuillage(190, 74, 5, 'fonce', lambda x: 58 - 56 * (x / 180) ** 1.0, 60), 0, 0, 3.5, .7), D.Plante(D.feuillage(190, 74, 9, 'fonce', lambda x: 2 + 56 * (x / 190) ** 1.3, 60, gauche=False), LARGE - 190, 0, 3.5, .7)]
    for q in F['voute']: D.teinter(q.im, P.hexa('140f2c'), .74); q.oy = 0; q.h = np.linspace(.25, 1, q.im.shape[0])
    av = [D.Plante(fougere(30 + i, l, 1 if x < SOLEIL else -1), x, y, 6, k=1.3) for i, (x, y, l) in enumerate(((22, 200, 34), (92, 204, 30), (56, 212, 40), (6, 226, 40), (112, 226, 34), (532, 206, 36), (556, 222, 40), (504, 226, 30), (30, 262, 44), (540, 270, 44), (74, 300, 40), (486, 304, 38), (300, 318, 36)))]
    F['avant'] = av; F['lucioles'] = [(r.randrange(LARGE), r.randrange(128, 270), r.random() * 6.3, r.uniform(.6, 1.4)) for _ in range(44)]
    return F


def rayon(x, y, x0):
    """Distance au centre d'un feu posé en x0, écrasée par la perspective, au bord irrégulier."""
    return np.hypot(x - x0, (y - SOL - 3) / .36) * (.78 + .44 * bruit(np.asarray(x) / 9., np.asarray(y) / 4., 23))


def roussir(a, feu, t):
    """L'herbe roussit pixel par pixel. feu = (centre x, rayon atteint, braises 0 à 1). La paille d'abord, le brûlé ensuite, plus près du centre."""
    x0, R, vif = feu; t = int(t); yy, xx = np.mgrid[124:HAUT, max(0, x0 - 90):min(LARGE, x0 + 90)]; d = rayon(xx, yy, x0); s = np.s_[124:HAUT, max(0, x0 - 90):min(LARGE, x0 + 90)]; g = _F['grain'][s]; m = _F['masque_sol'][s]; v = a[s]
    p, b = (R - d) / 20, (R - 26 - d) / 34; i = m & (p > .1 + 1.15 * g); v[i] = .62 * _F['paille'][s][i][:, :3] + .38 * v[i]; i = m & (b > .15 + 1.5 * g); v[i] = .7 * _F['brule'][s][i][:, :3] + .3 * v[i]      # trace légère : le vert reste dessous
    if vif > 0:                                                 # liseré de braise là où le feu avance
        i = m & (np.abs(p - .35) < .5) & (P.alea(xx, yy, 24 + t // 130 % 5) < .08 * vif); v[i] = (255, 150, 50); i = m & (b > 0) & (P.alea(xx, yy, 40 + t // 260 % 4) < .02 * vif); v[i] = (226, 84, 30)


def touffes(a, t, souffle, feu, choix):
    td = t // 100 * 100
    for x, y, h, c, g in _F['brins']:
        if not choix(y): continue
        p = 0 if not feu or g > .8 and abs(x - feu[0]) > 14 else (feu[1] - float(rayon(x, y, feu[0]))) / 26 - .5 * g; plie = souffle(x) * (1.5 + h * .28) + .7 * math.sin(tour(td, 660 * math.pi) + 9 * g)
        if p <= 0: brin(a, x, y, h, c, plie); continue
        q = min(1, p); h2 = max(2, round(h * (1 - .5 * q))); plie = plie * (1 - .6 * q) + (1 if x > feu[0] else -1) * 2.2 * q       # le brin raccourcit et se recroqueville
        brin(a, x, y, h2, max(0, min(5, c + 1.6 - 3.2 * q)), plie, ROUSSI)
        if feu[2] > 0 and p < .7 + .5 * g and (t // 90 + int(9 * g)) % 3: C._pt(a, x + plie, y - h2 + abs(plie) * .4, (255, 206, 96) if g > .5 else (255, 132, 40))


def brin(a, x, y, h, c, plie, teintes=HERBE):
    plie = max(-1.1 * h, min(1.1 * h, plie))
    for k in range(h): C._pt(a, x + plie * (k / h) ** 1.6, y - k + abs(plie) * .45 * (k / h) ** 2, teintes[int(min(7, c + (k > h * .55)))])


def fond(t, cam, souffle, soir=0., feu=None):
    """Tout ce qui est derrière les combattants. souffle(x) : force du vent signée ; soir (0 à 1) : le soleil descend et la nuit gagne ; feu : voir roussir."""
    global _F
    _F = _F or _monter(); F = _F; a = F['ciel'].astype(float); d = lambda k: round((cam - MILIEU) * (1 - k)); td = tour(t // 100 * 100, 840 * math.pi) * 420
    yy, xx = np.ogrid[:HAUT, :LARGE]; ys = HORIZON - 14 + round(20 * soir); s = np.hypot(xx - SOLEIL, yy - ys)
    if LUNE is None:
        for r, c in ((23, 'ffd878'), (20, 'fff0b0'), (15, 'fffbe0')): a[s < r] = P.hexa(c)
    else:
        lx, ly = 372, round(112 - 66 * LUNE); e = np.hypot(xx - lx, yy - ly); v = np.clip(yy / 132, 0, 1) * .62 + .34 * np.clip(1 - e / 74, 0, 1) ** 1.4 + (P.alea(np.arange(LARGE)[None] + 0 * yy, yy, 1) - .5) * .05; a[:] = P.tons(NUIT_CIEL, np.clip(np.floor(v * 14) / 14, 0, .99)); g = xx * 0. + yy * 0.
        for u, w, q in ((-3, -2, 3.2), (4, 3, 2.4), (-1, 5, 1.8), (5, -4, 1.5)): g += np.hypot(xx - lx - u, yy - ly - w) < q
        d_ = e < 11.5; a[d_] = PALE[0]; a[np.hypot(xx - lx + 1.4, yy - ly + 1.4) < 9.4] = PALE[1]; a[d_ & (g > 0)] = PALE[2]
    if d(.02): a = a[:, np.clip(np.arange(LARGE) - d(.02), 0, LARGE - 1)]
    for x, y, g in F['etoiles']:
        if (tour(t, 3500) / (2 * math.pi) * 5 + 9 * g) % 5 > .5: C._pt(a, x + d(.02), y, (250, 226, 240) if g > .6 else (170, 130, 190))
    for x, y, l, g in F['nuages'] if LUNE is None else ():
        x0 = (x + t * DERIVE) % (LARGE + 90) - 60 + d(.06); q = max(0, min(1, (y - 24) / 72)); dessus, dessous = np.array((110, 52, 116)) * (1 - q) + np.array((214, 100, 110)) * q, np.array((190, 78, 116)) * (1 - q) + np.array((255, 190, 110)) * q
        for j, (u, w) in enumerate(((.3, .4), (.1, .75), (0, 1), (.2, .55))):
            c = dessus if j < 2 else dessous; C.poser(a, np.full((2 if j < 3 else 1, int(l * w), 4), (*c, 255), np.uint8), round(x0 + l * u), y + 2 * j)
    for im, k in F['rideaux']: C.poser(a, im, d(k), 0)
    for q in F['lisiere']: q.dessiner(a, d(.62), souffle(q.x), td)
    C.poser(a, F['sol'], 0, 0)
    if feu: roussir(a, feu, t)
    for q in F['derriere']: q.dessiner(a, 0, souffle(q.x), td)
    souche(a, LIVRE)
    for t_, x, y in F['troncs']: C.poser(a, t_.a, x - t_.ox, y - t_.oy)
    touffes(a, t, souffle, feu, lambda y: y <= SOL)
    e = np.hypot((xx - SOLEIL - d(.02)) / 1.5, yy - ys - 4)       # halo du soleil, en paliers
    if LUNE is None: a += (np.floor(np.clip(1 - e / 96, 0, 1) * 5) / 5)[..., None] * np.array((52, 26, 8)) * (1 - .6 * soir)
    if soir and LUNE is None: a *= 1 - soir * np.array((.34, .36, .16))
    return np.minimum(a, 255, out=a)


def devant(a, t, cam, souffle, feu=None):
    F = _F; td = tour(t // 100 * 100, 840 * math.pi) * 420
    touffes(a, t, souffle, feu, lambda y: y > SOL)
    for l, k in ((F['voute'], .15), (F['avant'], .35)):
        for q in l: q.dessiner(a, -round((cam - MILIEU) * k), souffle(q.x + 60), td)


def vie(a, t, calme=1.):
    """Lucioles : elles s'allument et s'éteignent, et se font discrètes pendant les coups."""
    for i, (x, y, p, v) in enumerate(_F['lucioles']):
        f = math.sin(tour(t, 1040 * math.pi / v) + p) * calme
        if f > .1:
            u, w = x + 9 * math.sin(tour(t, 2600 * math.pi / v) + p), y + 5 * math.sin(tour(t, 1800 * math.pi) + 2 * p); C._pt(a, u, w, (255, 246, 160) if f > .5 else (196, 190, 90))
            if f > .75:
                for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)): C._pt(a, u + i, w + j, (150, 150, 74))


if __name__ == '__main__':
    from PIL import Image
    s = lambda x: .35; k = float(sys.argv[2]) if len(sys.argv) > 2 else 0; a = fond(1000, 0, s, k); souche(a, True); devant(a, 1000, 0, s); vie(a, 1000)
    Image.fromarray(np.uint8(a)).resize((LARGE * 3, HAUT * 3), 0).save(sys.argv[1])
