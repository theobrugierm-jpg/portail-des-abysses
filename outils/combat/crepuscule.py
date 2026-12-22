"""Décor : une clairière au crépuscule. Le soleil se couche derrière les arbres, au milieu : les combattants sont à contre-jour, liseré d'or.
Lieu volontairement sans repère (ni maison ni village) : la scène ne dit pas où elle se passe.
Plans : ciel et étoiles, nuages, trois rideaux de forêt dans la brume, clairière, brins au vent, lucioles, branches et fougères du premier plan.
Usage : python3 outils/combat/crepuscule.py decor.png"""
import math, os, random, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'village')]
import scene as C, clairiere as D, pinceaux_foret as P
LARGE, HAUT, SOL, MARGE = 480, 202, 160, 11                    # monde ; la caméra en montre 320 x 180
MILIEU, SOLEIL, HORIZON = 80, 246, 112                         # caméra au repos ; place du soleil ; lisière au fond
CIEL = P.rampe('1c1840 2a2054 402765 5f2f72 87397a b04a74 d5606a ee8058 fba652 ffca6a ffe698')
HERBE = P.rampe('16203a 1f2f45 2c4450 41604f 6d7c4c a8984e e0b95e ffe08a')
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


_F = None
def _monter():
    F = {}; r = random.Random(31); yy, xx = np.mgrid[0:HAUT, 0:LARGE]
    d = np.hypot((xx - SOLEIL) / 2.4, yy - HORIZON + 6)
    v = np.clip(yy / (HORIZON + 6), 0, 1) ** 1.25 * .84 + .30 * np.exp(-(d / 42) ** 2) + (P.alea(xx, yy, 1) - .5) * .045; F['ciel'] = P.tons(CIEL, np.clip(v, 0, .999))
    F['etoiles'] = [(r.randrange(LARGE), int(52 * r.random() ** 1.5) + 4, r.random()) for _ in range(46)]
    F['nuages'] = [(r.randrange(LARGE), 26 + 11 * i + r.randrange(5), r.randrange(34, 86), i) for i in range(6)]
    # Rideaux de forêt : silhouettes noyées dans la brume, plus sombres en approchant ; une trouée laisse passer le soleil.
    def rideau(n, y0, rmin, rmax, ram, teinte, k, trou, g):
        t = P.Toile(LARGE, HAUT, 0, 0); q = random.Random(g)
        for i in range(n):
            x = i * LARGE / n + q.uniform(-4, 4); creux = math.exp(-((x - SOLEIL) / trou) ** 2)
            P.touffe(t, x, y0 + 26 * creux + 5 * math.sin(x / 37 + g) + q.uniform(-4, 4), q.uniform(rmin, rmax) * (1 - .4 * creux), ram, i, -.05)
        haut = np.argmax(t.a[..., 3] > 0, 0); haut[~t.a[..., 3].any(0)] = HORIZON; t.peindre((t.Y > haut[None] + 6), P.R[ram][1]); a = t.a
        D.teinter(a, P.hexa(teinte), k); lum = np.exp(-np.abs(xx - SOLEIL) / 90.); bord = (yy - haut[None] < 2) & (a[..., 3] > 0)
        a[bord, :3] = (a[bord, :3] * (1 - .75 * lum[bord])[:, None] + np.array((255, 190, 110)) * (.75 * lum[bord])[:, None]).astype(np.uint8); return a
    F['rideaux'] = [(rideau(76, 84, 9, 14, 'hetre', 'b8566e', .80, 60, 1), .15), (rideau(62, 90, 10, 17, 'fonce', '6e3668', .80, 66, 2), .3), (rideau(50, 94, 12, 20, 'sapin', '3a2350', .78, 74, 3), .5)]
    T = []
    for x, y, q, g in ((186, 114, 11, 7), (312, 114, 12, 8), (160, 115, 15, 9), (338, 115, 16, 10), (128, 116, 20, 3), (368, 116, 21, 4), (52, 117, 24, 11), (446, 117, 24, 12), (90, 118, 27, 2), (408, 118, 28, 5), (14, 119, 32, 1), (474, 119, 32, 6)):
        t = P.arbre(q, 'fonce', g, 18); D.teinter(t.a, P.hexa('2a1c44'), .66); t.a[:] = au_couchant(t.a, 1 if x < SOLEIL else -1); T.append(D.Plante(t, x, y, 2.5, .5))
    for i in range(24):
        x = i * 21
        if abs(x - SOLEIL) > 34: t = P.buisson(8 + i % 4, 'fonce', 60 + i); D.teinter(t.a, P.hexa('2e2048'), .62); t.a[:] = au_couchant(t.a, 1 if x < SOLEIL else -1); T.append(D.Plante(t, x, 118 + i % 3, 1, .4))
    F['lisiere'] = T
    # Clairière : ombre froide sur les bords, traînée de lumière rasante au milieu.
    sol = np.zeros((HAUT, LARGE, 4), np.uint8); bord = 112 + 2 * np.sin(xx / 19.) + 1.2 * np.sin(xx / 7. + 1); m = yy >= bord
    val = .30 + .06 * np.sin(xx / 33. + yy / 9.) + .05 * np.sin(xx / 13. - yy / 5.) + (P.alea(xx // 3, yy // 2, 3) - .5) * .07 + (P.alea(xx, yy, 4) - .5) * .06
    large = 34 + (yy - 112) * 1.9; val += .33 * np.exp(-((xx - SOLEIL) / large) ** 2) * np.clip(1.25 - (yy - 112) / 82, .25, 1) * (.86 + .3 * bruit(xx / 7., yy / 2.5, 8)) + .16 * np.exp(-(yy - bord) / 4.) * np.exp(-((xx - SOLEIL) / 130.) ** 2)
    val -= .16 * np.clip((yy - 172) / 26, 0, 1); sol[m, :3] = P.tons(HERBE, np.clip(val, .02, .98))[m]; sol[m, 3] = 255; F['sol'], F['masque_sol'] = sol, m
    pl = []
    for x, y, g in ((30, 134, 1), (66, 128, 2), (108, 124, 3), (384, 125, 4), (430, 131, 5), (462, 138, 6)): t = D.fougere(g, 9, 13 + (y - 118) // 2, 'sapin'); D.teinter(t.a, P.hexa('2a2444'), .55); pl.append(D.Plante(t, x, y, 5))
    F['derriere'] = pl
    F['troncs'] = []
    for x, y, l, g in ((34, 142, 25, 1), (452, 139, 22, 2)):       # deux grands fûts sombres qui encadrent la scène
        t = D.tronc(l, 142, g); D.teinter(t.a, P.hexa('1c1534'), .78); t.a[:] = au_couchant(t.a, 1 if x < SOLEIL else -1); F['troncs'].append((t, x, y))
    eclat = lambda x, y: 1.9 * math.exp(-((x - SOLEIL) / (40 + (y - 112) * 1.7)) ** 2)
    F['brins'] = [(x, y, q.randrange(4, 8) + (y > 168) * 2, min(7, 1 + q.randrange(3) + eclat(x, y) + (q.random() < .12)), q.random()) for q in (random.Random(5),) for y in range(118, 198, 3) for x in (q.randrange(LARGE) for _ in range(13))]
    F['voute'] = [D.Plante(D.feuillage(150, 58, 5, 'fonce', lambda x: 40 - 38 * (x / 140) ** 1.1, 40), 0, 0, 3.5, .7), D.Plante(D.feuillage(150, 58, 9, 'fonce', lambda x: 2 + 40 * (x / 150) ** 1.4, 40, gauche=False), LARGE - 150, 0, 3.5, .7)]
    for q in F['voute']: D.teinter(q.im, P.hexa('140f2c'), .74); q.oy = 0; q.h = np.linspace(.25, 1, q.im.shape[0])
    av = [D.Plante(D.fougere(30 + i, 11, 22 + 3 * (i % 2), 'fonce'), x, y, 7, k=1.3) for i, (x, y) in enumerate(((40, 199), (84, 204), (128, 206), (352, 206), (398, 203), (444, 199)))]
    for q in av: D.teinter(q.im, P.hexa('0e0c26'), .8)
    F['avant'] = av; F['lucioles'] = [(r.randrange(LARGE), r.randrange(112, 182), r.random() * 6.3, r.uniform(.6, 1.4)) for _ in range(26)]
    return F


def brin(a, x, y, h, c, plie):
    plie = max(-1.1 * h, min(1.1 * h, plie))
    for k in range(h): C._pt(a, x + plie * (k / h) ** 1.6, y - k + abs(plie) * .45 * (k / h) ** 2, HERBE[int(min(7, c + (k > h * .55)))])


def fond(t, cam, souffle, soir=0.):
    """Tout ce qui est derrière les combattants. souffle(x) : force du vent signée ; soir (0 à 1) : le soleil descend et la nuit gagne."""
    global _F
    _F = _F or _monter(); F = _F; a = F['ciel'].astype(float); d = lambda k: round((cam - MILIEU) * (1 - k)); td = t // 100 * 100
    yy, xx = np.ogrid[:HAUT, :LARGE]; ys = HORIZON - 14 + round(20 * soir); s = np.hypot(xx - SOLEIL, yy - ys)
    for r, c in ((23, 'ffd878'), (20, 'fff0b0'), (15, 'fffbe0')): a[s < r] = P.hexa(c)
    if d(.02): a = a[:, np.clip(np.arange(LARGE) - d(.02), 0, LARGE - 1)]
    for x, y, g in F['etoiles']:
        if (t / 700 + 9 * g) % 5 > .5: C._pt(a, x + d(.02), y, (250, 226, 240) if g > .6 else (170, 130, 190))
    for x, y, l, g in F['nuages']:
        x0 = (x + t * .0025) % (LARGE + 90) - 60 + d(.06); q = max(0, min(1, (y - 20) / 60)); dessus, dessous = np.array((110, 52, 116)) * (1 - q) + np.array((214, 100, 110)) * q, np.array((190, 78, 116)) * (1 - q) + np.array((255, 190, 110)) * q
        for j, (u, w) in enumerate(((.3, .4), (.1, .75), (0, 1), (.2, .55))):
            c = dessus if j < 2 else dessous; C.poser(a, np.full((2 if j < 3 else 1, int(l * w), 4), (*c, 255), np.uint8), round(x0 + l * u), y + 2 * j)
    for im, k in F['rideaux']: C.poser(a, im, d(k), 0)
    for q in F['lisiere']: q.dessiner(a, d(.62), souffle(q.x), td)
    C.poser(a, F['sol'], 0, 0)
    for q in F['derriere']: q.dessiner(a, 0, souffle(q.x), td)
    for t_, x, y in F['troncs']: C.poser(a, t_.a, x - t_.ox, y - t_.oy)
    for x, y, h, c, g in F['brins']:
        if y <= SOL: brin(a, x, y, h, c, souffle(x) * (1.5 + h * .28) + .7 * math.sin(td / 330 + 9 * g))
    e = np.hypot((xx - SOLEIL - d(.02)) / 1.5, yy - ys - 4)       # halo du soleil, en paliers
    a += (np.floor(np.clip(1 - e / 96, 0, 1) * 5) / 5)[..., None] * np.array((52, 26, 8)) * (1 - .6 * soir)
    if soir: a *= 1 - soir * np.array((.34, .36, .16))
    return np.minimum(a, 255, out=a)


def devant(a, t, cam, souffle):
    F = _F; td = t // 100 * 100
    for x, y, h, c, g in F['brins']:
        if y > SOL: brin(a, x, y, h, c, souffle(x) * (1.5 + h * .28) + .7 * math.sin(td / 330 + 9 * g))
    for l, k in ((F['voute'], .15), (F['avant'], .35)):
        for q in l: q.dessiner(a, -round((cam - MILIEU) * k), souffle(q.x + 60), td)


def vie(a, t, calme=1.):
    """Lucioles : elles s'allument et s'éteignent, et se font discrètes pendant les coups."""
    for i, (x, y, p, v) in enumerate(_F['lucioles']):
        f = math.sin(t / 520 * v + p) * calme
        if f > .1:
            u, w = x + 9 * math.sin(t / 1300 * v + p), y + 5 * math.sin(t / 900 + 2 * p); C._pt(a, u, w, (255, 246, 160) if f > .5 else (196, 190, 90))
            if f > .75:
                for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)): C._pt(a, u + i, w + j, (150, 150, 74))


if __name__ == '__main__':
    from PIL import Image
    s = lambda x: .35; a = fond(1000, MILIEU, s); devant(a, 1000, MILIEU, s); vie(a, 1000)
    Image.fromarray(np.uint8(a[MARGE:MARGE + 180, MILIEU:MILIEU + 320])).resize((1280, 720), 0).save(sys.argv[1])
