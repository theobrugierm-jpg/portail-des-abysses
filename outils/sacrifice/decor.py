"""Décor de « Et si... le sacrifice de Lisa » : une clairière un jour gris, les montagnes d'Ardance au fond (un volcan fume). Deux états : avant et après l'explosion.
Plans : nuages, volcan et chaînes d'Ardance, brume, rideaux de forêt, lisière, herbe au vent, fougères du premier plan.
Le monde fait 640 pixels de large, la caméra en montre 320 x 180. souffle(x) : force du vent signée, comme dans ../combat/crepuscule.py.
Usage : python3 decor.py decor.png"""
import math, os, random, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', d) for d in ('combat', 'village')]
import scene as C, clairiere as D, pinceaux_foret as P, crepuscule as N
from scipy import ndimage as nd
LARGE, HAUT, SOL, MARGE, MILIEU = 640, 202, 160, 11, 160
CENTRE = 300                                                  # là où les deux lames se heurtent
bruit, hexa = N.bruit, P.hexa
CIEL = P.rampe('4c5464 5b6474 6d7785 818b97 98a2aa afb8bc c4cbcb d8dcd8')
HERBE = P.rampe('18241f 22332a 304637 415c43 587350 74895f 97a478 bcc49a')
CENDRE = P.rampe('14110f 211a18 352a26 4c3d36 675548 857261 a7947c cbb99c')
PALE = P.rampe('3a3436 554e50 706866 8a827d a39b94 bab2a9 d2cac0 e8e2d8')                    # la terre du côté de Lisa : couverte de cendre claire
ROCHE = P.rampe('2c2430 3a2e38 4c3b42 62494c 7a5a56 957064 b08a78')
yy, xx = np.mgrid[0:HAUT, 0:LARGE]


def crete(g, base, haut, pas, large=LARGE + 120):
    """Ligne de crête en dents : grands sommets puis cassures plus petites."""
    r = random.Random(g); x, pts = -40, []
    while x < large + 60: pts.append((x, base - haut * r.uniform(.45, 1))); x += pas * r.uniform(.5, .9); pts.append((x, base - haut * r.uniform(0, .35))); x += pas * r.uniform(.4, .8)
    X = np.arange(large); l = np.interp(X, *zip(*pts)); return l + 3 * (bruit(X / 5., 0 * X, g) - .5) + 1.6 * (bruit(X / 2., 0 * X, g + 1) - .5)


def montagne(ligne, brume, k, g, bas=124):
    """Relief éclairé par la gauche : versants clairs, versants à l'ombre, ravines ; se perd dans la brume vers le bas."""
    l = len(ligne); Y, X = np.mgrid[0:HAUT, 0:l]; m = Y >= ligne[None]; d = Y - ligne[None]; pente = np.gradient(nd.gaussian_filter1d(ligne, 2.2)); ombre = np.cumsum(np.random.default_rng(g).normal(size=(HAUT, 1)), 0) * .35
    X2 = np.clip(X + (ombre + d * .28 * np.sign(pente)[None]).astype(int) * 0 + np.round(4 * bruit(X / 13., Y / 9., g)).astype(int), 0, l - 1); v = .50 - .42 * np.tanh(-pente[X2] * -1.4) + .28 * (bruit((X + d * .7) / 5., (Y - d * .2) / 13., g + 3) - .5) + .10 * (P.alea(X, Y, g) - .5) + .18 * np.exp(-d / 3.)
    a = np.zeros((HAUT, l, 4), np.uint8); a[..., :3] = P.tons(ROCHE, np.clip(v, .02, .98)); a[..., 3] = 255 * m; f = np.clip((Y - (bas - 52)) / 50., 0, 1); f = np.floor(f * 6 + P.alea(X, Y, g + 9) * .9) / 6 * .8
    q = np.clip(k + (1 - k) * f, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - q) + np.array(hexa(brume)) * q; return a


class Arbre_casse:
    """Fût brisé, couché par le souffle : penche à l'opposé du centre."""
    def __init__(s, x, y, h, l, inc, g):
        s.x, s.y = x, y; t = P.Toile(120, 90, 60, 80); r = random.Random(g); a = math.radians(-90 + inc); n = int(h)
        for i in range(n):
            u = i / n; w = l * (1 - .35 * u) / 2 + (1.6 * (1 - u) ** 9); cx, cy = math.cos(a) * i, math.sin(a) * i; e = r.random() * 3 * (u > .86)
            for q in np.arange(-w + e, w + .1 - e * r.random(), .5): X, Y = cx - math.sin(a) * q, cy + math.cos(a) * q; v = q / max(w, .5); t.pt(X, Y, CENDRE[int(np.clip(3.2 - 2 * v + 1.3 * (P.alea(np.int64(X * 2), np.int64(Y // 3), g) - .5), 1, 6))])
            if u > .3 and r.random() < .10:                       # moignons de branches
                sg = r.choice((-1, 1)); [t.pt(cx + sg * j * .8, cy - j * .7, CENDRE[2]) for j in range(r.randrange(3, 8))]
        t.contour(CENDRE[0]); s.t = t


_F = None
def monter():
    global _F
    if _F: return _F
    F = {}; r = random.Random(41); L2 = LARGE + 120; Y, X = np.mgrid[0:HAUT, 0:2 * LARGE]
    # nuages : deux nappes qui glissent à des vitesses différentes ; la répétition se fait sur la largeur
    per = lambda sx, sy, g: (lambda w: bruit(X / sx, Y / sy, g) * (1 - w) + bruit((X - LARGE) / sx, Y / sy, g) * w)(np.clip((X - LARGE) / LARGE + 0., 0, 1))
    n = .55 * per(74., 17., 1) + .30 * per(29., 9., 2) + .15 * per(11., 5., 3); v = .30 + .62 * n + .20 * np.clip(Y / 105., 0, 1) + (P.alea(X, Y, 1) - .5) * .05; F['ciel'] = P.tons(CIEL, np.clip(v, .02, .98)).astype(np.uint8)
    n2 = .6 * per(58., 11., 7) + .4 * per(17., 6., 8); F['nuees'] = (n2 > .60 - .10 * np.clip(1 - Y / 60., 0, 1)) & (Y < 84), P.tons(CIEL, np.clip(.05 + .95 * (n2 - .45) * 1.7 + Y / 400., .04, .6)).astype(np.uint8)
    # Ardance : une chaîne lointaine et pâle, puis le grand volcan et ses contreforts
    loin = montagne(crete(5, 94, 60, 40), '98a2aa', .52, 5); xl = np.arange(L2); xv = 446; F['volcan'] = xv
    cone = 100 - 66 * np.clip(1 - np.abs(xl - xv) / 84., 0, 1) ** 1.3; cone = np.where(np.abs(xl - xv) < 7, 40 + 2.5 * np.cos((xl - xv) / 2.), cone); cone += 2.4 * (bruit(xl / 6., 0 * xl, 3) - .5)
    pres = montagne(np.minimum(crete(12, 104, 62, 44), cone), '8d959e', .24, 9); F['monts'] = [(loin, .04), (pres, .09)]
    v_ = [(446, 42)]; x, y, q = 446., 42., random.Random(3)          # coulée ancienne, encore tiède
    while y < 72: x += q.uniform(-1.6, 2.1); y += 1; v_.append((x, y))
    F['lave'] = v_
    # rideaux de forêt dans la brume
    def rideau(n, y0, rmin, rmax, ram, teinte, k, g, trou):
        t = P.Toile(LARGE, HAUT, 0, 0); q = random.Random(g)
        for i in range(n):
            x = i * LARGE / n + q.uniform(-4, 4); c = trou * math.exp(-((x - CENTRE) / 130) ** 2); P.touffe(t, x, y0 + c + 5 * math.sin(x / 37 + g) + q.uniform(-4, 4), q.uniform(rmin, rmax), ram, i, -.05)
        haut = np.argmax(t.a[..., 3] > 0, 0); haut[~t.a[..., 3].any(0)] = 112; t.peindre(t.Y > haut[None] + 6, P.R[ram][1]); D.teinter(t.a, hexa(teinte), k); return t.a
    F['rideaux'] = [(rideau(100, 97, 8, 12, 'hetre', '8b9a9c', .72, 1, 4), .2), (rideau(84, 100, 9, 15, 'sapin', '5e7070', .62, 2, 6), .34)]
    F['rideaux2'] = [(rideau(100, 101, 7, 10, 'hetre', '8b8f90', .78, 1, 7), .2), (rideau(60, 110, 5, 9, 'sapin', '564f4e', .72, 2, 9), .34)]
    T = []
    for x, y, q, g in ((150, 116, 15, 9), (214, 114, 12, 7), (446, 114, 12, 8), (506, 116, 16, 10), (108, 117, 20, 3), (548, 117, 21, 4), (60, 118, 25, 11), (594, 118, 24, 12), (14, 120, 30, 1), (632, 120, 30, 6), (178, 118, 17, 21), (478, 118, 17, 22), (262, 114, 10, 23), (404, 114, 10, 24)):
        t = P.arbre(q, 'fonce' if g % 3 else 'hetre', g, 17); D.teinter(t.a, hexa('46565a'), .56); T.append(D.Plante(t, x, y, 2.6, .55))
    for i in range(31): t = P.buisson(7 + i % 4, 'fonce', 60 + i); D.teinter(t.a, hexa('44545a'), .52); T.append(D.Plante(t, i * 21, 118 + i % 3, 1, .4))
    F['lisiere'] = T; q = random.Random(8); C2 = []
    for i in range(26):
        x = 12 + i * 25 + q.uniform(-8, 8); e = (x - CENTRE) / 320; inc = (1 if e > 0 else -1) * q.uniform(18, 62) * (1.15 - .5 * abs(e)); C2.append(Arbre_casse(x, 118 + q.uniform(-2, 5), q.uniform(26, 56) * (.55 + .6 * abs(e)), q.uniform(3.4, 6), inc, 70 + i))
    F['casses'] = sorted(C2, key=lambda k: k.y)
    # sol : herbe mate, chemin de terre piétiné, quelques rochers
    m = yy >= 113 + 2 * np.sin(xx / 19.) + 1.2 * np.sin(xx / 7. + 1); val = .44 + .07 * np.sin(xx / 33. + yy / 9.) + .06 * np.sin(xx / 13. - yy / 5.) + (P.alea(xx // 3, yy // 2, 3) - .5) * .09 + (P.alea(xx, yy, 4) - .5) * .07 + .18 * np.exp(-(yy - 113) / 7.) - .20 * np.clip((yy - 170) / 28, 0, 1)
    sol = np.zeros((HAUT, LARGE, 4), np.uint8); sol[m, :3] = P.tons(HERBE, np.clip(val, .02, .98))[m]; sol[m, 3] = 255; e = np.abs(yy - 161 - 5 * np.sin(xx / 61.)) / (7 + 4 * bruit(xx / 23., yy / 9., 6)); usee = m & (e < 1) & (P.alea(xx // 2, yy, 7) > .25 + .7 * e); sol[usee, :3] = P.tons(CENDRE, np.clip(val * .8 + .30, 0, .98))[usee]
    F['sol'], F['masque_sol'], F['val'] = sol, m, val
    # après : cratère au centre, herbe rase soufflée en rayons ; cendre à droite (le feu), herbe neuve à gauche (la terre)
    d = np.hypot(xx - CENTRE, (yy - SOL - 2) * 3.1) * (.82 + .36 * bruit(xx / 11., yy / 4., 9)); s2 = sol.copy(); an = np.arctan2((yy - SOL - 2) * 3.1, xx - CENTRE); ray = .10 * np.sin(an * 37 + 3 * bruit(xx / 9., yy / 9., 2)); v2 = np.clip(val * .82 + ray + .05, .02, .98)
    cote = xx - CENTRE + 26 * (bruit(xx / 15., yy / 6., 12) - .5) > 0; g1 = P.alea(xx, yy, 31); sec = m & (g1 < np.clip(1.35 - d / 300., .15, 1)); s2[sec, :3] = P.tons(CENDRE, v2)[sec]; tr = m & ~cote & (g1 < np.clip(1.05 - d / 190., 0, .72)); s2[tr, :3] = P.tons(PALE, np.clip(v2 * .8, .02, .9))[tr]
    d3 = d * (.8 + .5 * bruit(xx / 5., yy / 2.5, 19)); cr = m & (d3 < 66); s2[cr, :3] = P.tons(CENDRE, np.clip(.16 + .26 * (d3 / 66.) ** 3 + .5 * ray + .24 * (yy > SOL + 5) * (d3 > 54) + (P.alea(xx // 2, yy, 17) - .5) * .16, .02, .98))[cr]; F['sol2'] = s2; F['dist'] = d; F['cote'] = cote; F['grain'] = g1
    q = random.Random(5); F['brins'] = [(x, y, q.randrange(4, 8) + (y > 170) * 2, min(7, 2 + q.randrange(3) + (q.random() < .15)), q.random()) for y in range(119, 199, 3) for x in (q.randrange(LARGE) for _ in range(17))]
    F['brins'] = [(x, y, h, c, g, d[min(HAUT - 1, y), x], bool(cote[min(HAUT - 1, y), x])) for x, y, h, c, g in F['brins']]
    pl = []
    for x, y, g in ((36, 134, 1), (86, 128, 2), (140, 124, 3), (228, 121, 7), (430, 122, 8), (520, 125, 4), (572, 131, 5), (612, 138, 6)): t = D.fougere(g, 9, 13 + (y - 118) // 2, 'sapin'); D.teinter(t.a, hexa('3c4a46'), .35); pl.append(D.Plante(t, x, y, 5))
    F['derriere'] = pl; F['rocs'] = []
    for x, y, l, h, g in ((118, 137, 15, 11, 1), (133, 140, 8, 6, 2), (498, 135, 18, 13, 3), (515, 139, 9, 7, 4), (280, 124, 8, 5, 5)):
        t = P.Toile(60, 40, 30, 32); e = np.hypot(t.X / l, np.where(t.Y < 0, t.Y / h, t.Y / 3.)) + .22 * (bruit((t.X + 40) / 4., (t.Y + 40) / 4., g) - .5); k = np.clip(.52 - t.X / l * .28 - t.Y / h * .30 + .3 * (bruit((t.X + 60) / 3., (t.Y + 60) / 5., g + 5) - .5), .05, .97); t.peindre(e < 1, P.tons('pierre', k)); mo = (e < 1) & (t.Y < -h * .45) & (P.alea(t.X // 2, t.Y // 2, g) < .55); t.peindre(mo, P.tons('mousse', np.clip(k * .8, 0, .9))); t.contour(hexa('231f28')); D.teinter(t.a, hexa('5a6468'), .18); F['rocs'].append((t, x, y))
    av = [D.Plante(D.fougere(30 + i, 11, 22 + 3 * (i % 2), 'fonce'), x, y, 7, k=1.3) for i, (x, y) in enumerate(((20, 200), (72, 205), (560, 204), (612, 200), (150, 208), (500, 208)))]
    for q_ in av: D.teinter(q_.im, hexa('16201f'), .74)
    F['avant'] = av
    F['voute'] = [D.Plante(D.feuillage(150, 58, 5, 'fonce', lambda x: 36 - 34 * (x / 140) ** 1.1, 38), 0, 0, 3.5, .7), D.Plante(D.feuillage(150, 58, 9, 'fonce', lambda x: 2 + 36 * (x / 150) ** 1.4, 38, gauche=False), LARGE - 150, 0, 3.5, .7)]
    for q_ in F['voute']: D.teinter(q_.im, hexa('1a2625'), .66); q_.oy = 0; q_.h = np.linspace(.25, 1, q_.im.shape[0])
    _F = F; return F


def fond(t, cam, souffle, apres=False, trouee=0., marques=()):
    """Tout ce qui est derrière les combattants. trouee 0 à 1 : l'explosion a déchiré les nuages. marques : trous et sillons, fonctions (a, F)."""
    F = monter(); d = lambda k: round((cam - MILIEU) * (1 - k)); td = t // 100 * 100; g = int(t * .006) % LARGE; a = F['ciel'][:, g:g + LARGE].astype(float); m, c = F['nuees']; g = int(t * .013) % LARGE; m, c = m[:, g:g + LARGE], c[:, g:g + LARGE]; a[m] = c[m]
    if trouee:                                                 # ciel ouvert au-dessus du cratère : bleu pâle, bords de nuages éclairés
        X = CENTRE + d(.02); e = np.hypot((xx - X) / 1.7, yy - 8) * (.72 + .56 * bruit((xx + t * .004) / 17., yy / 8., 14)); R = 40 * trouee; i = (e < R) & (yy < 110); q = np.clip(yy / 90., 0, .99); a[i] = P.tons(P.rampe('9cc0d2 aeccd8 c0d8dc d4e2de e8ecdc f8f2dc'), q)[i]; i = (e >= R) & (e < R + 9) & (yy < 110); a[i] = a[i] * .35 + np.array((255, 246, 220)) * .65 * np.where(e < R + 4, 1, .86)[i][:, None]
    for im, k in F['monts']:
        s = 60 - d(k); C.poser(a, im[:, max(0, s):max(0, s) + LARGE], 0, 0)
        if k == .09:
            for i, (x, y) in enumerate(F['lave']):
                if (i + int(t / 260)) % 5 and i % 3 != 2: C._pt(a, x - s, y, (224, 112, 58) if i < 9 else (176, 82, 60) if i < 20 else (128, 74, 66))
            for i in range(-4, 5): C._pt(a, F['volcan'] - s + i, 41 + (abs(i) > 3), (240, 140, 74) if (i + int(t / 180)) % 3 else (255, 188, 104))
    X = F['volcan'] - (60 - d(.09))
    for i in range(13):                                       # panache du volcan, poussé par le vent
        u = (t / 15000 + i / 13) % 1; px, py = X + 110 * u ** 1.5 + 3 * math.sin(i * 2 + t / 2500), 39 - 34 * u ** .65; R = 3 + 13 * u
        r0 = int(R) + 2; Y0, Y1, X0, X1 = max(0, int(py) - r0), max(0, int(py) + r0), max(0, int(px) - r0), max(0, min(LARGE, int(px) + r0))
        if X1 <= X0 or Y1 <= Y0 or u > .93: continue
        w = a[Y0:Y1, X0:X1]; e = np.hypot((xx[Y0:Y1, X0:X1] - px) / 1.25, yy[Y0:Y1, X0:X1] - py) / R + .35 * (bruit((xx[Y0:Y1, X0:X1] - int(px) + 60) / 4., (yy[Y0:Y1, X0:X1] - int(py) + 60) / 3., i) - .5); k = (e < 1) & ((P.alea(xx, yy, 5)[Y0:Y1, X0:X1] > u * 1.05)); w[k] = np.where((e + (yy[Y0:Y1, X0:X1] - py) / R * .5 < .35)[k][:, None], (122, 118, 126), (92, 88, 100))
    for im, k in F['rideaux2' if apres else 'rideaux']: C.poser(a, im, d(k), 0)
    if apres:
        for q in F['casses'][:9]: C.poser(a, q.t.a, round(q.x - q.t.ox + d(.72)), round(q.y - q.t.oy))
    else:
        for q in F['lisiere']:
            if cam - 70 < q.x + d(.62) < cam + 390: q.dessiner(a, d(.62), souffle(q.x), td)
    C.poser(a, F['sol2' if apres else 'sol'], 0, 0)
    for f in marques: f(a, F)
    if apres:
        for q in F['casses'][9:]:
            if cam - 70 < q.x < cam + 390: C.poser(a, q.t.a, round(q.x - q.t.ox), round(q.y - q.t.oy))
        for q in F['derriere'][:3]: q.dessiner(a, 0, souffle(q.x), td)
    else:
        for q in F['derriere']: q.dessiner(a, 0, souffle(q.x), td)
    for t_, x, y in F['rocs']: C.poser(a, t_.a, x - t_.ox, y - t_.oy)
    herbes(a, t, cam, souffle, apres, lambda y: y <= SOL); return a


def herbes(a, t, cam, souffle, apres, choix):
    td = t // 100 * 100
    for x, y, h, c, g, dist, droite in _F['brins']:
        if not choix(y) or not cam - 12 < x < cam + 332: continue
        plie = souffle(x) * (1.5 + h * .28) + .7 * math.sin(td / 330 + 9 * g)
        if not apres: N.brin(a, x, y, h, c, plie, HERBE); continue
        if dist < 66 or g < 1.1 - dist / 210: continue               # rasée autour du choc
        N.brin(a, x, y, h if not droite else max(3, h - 2), c if not droite else max(1, c - 1), plie + (2.5 if droite else -2.5), CENDRE if droite and dist < 230 else PALE if not droite and dist < 200 else HERBE)


def devant(a, t, cam, souffle, apres=False):
    herbes(a, t, cam, souffle, apres, lambda y: y > SOL); td = t // 100 * 100
    for l, k in (((), .15) if apres else (_F['voute'], .15), (_F['avant'][:4] if apres else _F['avant'], .35)):
        for q in l: q.dessiner(a, -round((cam - MILIEU) * k), souffle(q.x + 60 if q.x < 600 else 580), td)


if __name__ == '__main__':
    from PIL import Image
    s = lambda x: .35; l = []
    for cam, ap, tr in ((160, False, 0), (40, False, 0), (170, True, 1.)): a = fond(1000, cam, s, ap, tr); devant(a, 1000, cam, s, ap); l.append(np.uint8(np.clip(a, 0, 255))[MARGE:MARGE + 180, cam:cam + 320])
    Image.fromarray(np.concatenate(l)).resize((960, 1620), 0).save(sys.argv[1])
