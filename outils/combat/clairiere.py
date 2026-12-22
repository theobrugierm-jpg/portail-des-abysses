"""Décor : une petite clairière de Combe-aux-Hêtres, un beau jour. La maison d'Elodie se devine derrière.
Style « forêt » de ../village (mêmes palettes et mêmes pinceaux), vu de côté. Six plans : ciel, hêtraie lointaine, lisière et maison, clairière, grands hêtres, feuillages du premier plan.
Le vent est une seule fonction : souffle(x, t). Il plie l'herbe, les fougères et les feuillages, et reçoit l'onde du grand coup.
Usage : python3 outils/combat/clairiere.py decor.png"""
import math, os, random, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'village')]
import scene as C, pinceaux_foret as P, batiments_foret as B
LARGE, HAUT, SOL = 384, 184, 142                               # monde ; la caméra en montre 288 x 162
MILIEU = 48                                                    # bord gauche de la caméra au repos


def teinter(a, c, k):
    v = a[..., 3] > 0; a[v, :3] = (a[v, :3] * (1 - k) + np.array(c) * k).astype(np.uint8); return a


def plier(im, dx):
    """Décale chaque pixel de dx (tableau d'entiers, ou un par ligne) : feuillage et tiges au vent."""
    h, l = im.shape[:2]; m = 10; g = np.zeros((h, l + 2 * m, 4), np.uint8); g[:, m:-m] = im
    dx = np.clip(np.broadcast_to(dx if dx.ndim == 2 else dx[:, None], (h, l + 2 * m)), -m, m); i = np.clip(np.arange(l + 2 * m)[None] - dx, 0, l + 2 * m - 1)
    return np.take_along_axis(g, i[..., None], 1), m


class Plante:
    """Un sprite planté en (x, y) qui se plie : `souplesse` px au sommet pour un vent de 1 ; frémit : les feuilles bougent aussi entre elles."""
    def __init__(s, toile, x, y, souplesse, fremit=0, k=1.):
        s.im, s.x, s.y, s.ox, s.oy, s.so, s.fr, s.k = toile.a, x, y, toile.ox, toile.oy, souplesse, fremit, k
        s.h = np.clip((s.oy - np.arange(s.im.shape[0])) / max(1, s.oy), 0, 1) ** 1.5
        yy, xx = np.mgrid[0:s.im.shape[0], 0:s.im.shape[1] + 20]; s.champ = yy / 9 + xx / 13 + x

    def dessiner(s, a, dx, vent, t):
        d = np.round(s.h * s.so * vent)
        if s.fr: d = np.round((s.h * s.so * vent)[:, None] + s.fr * (.6 + .5 * abs(vent)) * np.sin(s.champ - t / 420) * (s.h[:, None] > .12))
        im, m = plier(s.im, d.astype(int)); C.poser(a, im, round(s.x - s.ox - m + dx), s.y - s.oy)


def fougere(g, n=9, l=17, ramp='lierre'):
    t = P.Toile(56, 34, 28, 30); r = random.Random(g)
    for k in range(n):
        an = -math.pi / 2 + (k - (n - 1) / 2) * .3 + r.uniform(-.1, .1); x = y = 0.; lon = l * r.uniform(.75, 1.1); q = 0
        while q < lon:
            u = q / lon; x += math.cos(an); y += math.sin(an); an += (.075 if math.cos(an) > 0 else -.075) * (1 + u); q += 1; f = 3.4 * math.sin(math.pi * min(1, u + .22)) ** .7
            t.pt(x, y, P.R[ramp][1])
            if q % 2 < 1:
                for s in (-1, 1):
                    for i in range(1, int(f) + 1): t.pt(x - s * math.sin(an) * i + i * .4 * math.cos(an), y + s * math.cos(an) * i + .3 * i, P.R[ramp][min(5, 2 + (s * math.cos(an) < 0) + (i > 1) + (k % 3 == 0))])
    return t


def feuillage(l, h, g, ramp, bas, n, lum=0., rmin=9, rmax=17, gauche=True):
    """Grande masse de feuilles : touffes de l'arrière (sombres) vers l'avant. bas(x) : bord inférieur."""
    t = P.Toile(l, h, 0, 0); r = random.Random(g); T = []
    for _ in range(n):
        x = r.uniform(-8 if gauche else 24, l - 24 if gauche else l + 8); b = bas(min(l, max(0, x))); T.append((x, r.uniform(-6, max(-4, b)), r.uniform(rmin, rmax)))
    T.sort(key=lambda q: -q[1])
    for x, y, q in T: P.touffe(t, x + 1, y + 3, q * 1.1, ramp, g, -.36 + lum)
    for i, (x, y, q) in enumerate(T): P.touffe(t, x, y, q * .92, ramp, g + i, -.06 + lum - .1 * y / h)
    return t.contour(tuple(int(v * .6) for v in P.R[ramp][0]))


def fleurs(g, c):
    t = P.Toile(12, 16, 6, 15); r = random.Random(g)
    for k in range(3):
        x, h = -3 + 3 * k, r.randrange(6, 12); t.ligne(0, 0, x, -h, P.R['herbe'][1]); f = P.FLEURS[c]
        for i, j in ((0, -1), (-1, 0), (1, 0), (0, 1)): t.pt(x + i, -h + j, f if j < 1 else tuple(int(v * .8) for v in f))
        t.pt(x, -h, P.hexa('ffe79c') if c != 2 else P.hexa('9a5c1f'))
    return t


def tronc(l, h, g):
    """Fût de grand hêtre : écorce grise et lisse, mousse au pied, lierre."""
    t = P.Toile(l * 3, h + 14, l * 3 // 2, h); n = l / 2 + np.clip(t.Y + 16, 0, 40) ** 1.7 / 14 + np.sin(t.Y / 23 + g) * 1.2; u = t.X / n
    m = (np.abs(u) <= 1) & (t.Y <= 3 - np.abs(t.X) * .12)
    ecorce = .62 - u * .36 - .2 * u * u + (P.alea(t.X // 2, t.Y // 7, g) - .5) * .13 + (P.alea(t.X // 5, t.Y // 2, g + 1) > .93) * -.2
    t.peindre(m, P.tons('pierre', np.clip(ecorce, 0, .99)))
    mo = m & (P.alea(t.X // 3, t.Y // 3, g + 2) < np.clip((t.Y + 34) / 40, 0, .9) * (1.1 - .6 * u)); t.peindre(mo, P.tons('mousse', np.clip(.55 - u * .35 + (P.alea(t.X, t.Y, g) - .5) * .3, 0, .99)))
    for y in (-60, -95):
        t.peindre(m & (((t.X - 2) / 4) ** 2 + ((t.Y - y) / 3) ** 2 < 1), P.R['pierre'][1]); t.peindre(m & (((t.X - 2) / 2.4) ** 2 + ((t.Y - y) / 1.6) ** 2 < 1), P.R['pierre'][0])
    P.lierre(t, -l // 2, -78, l // 6, -8, g, .5)
    return t.contour(P.hexa('241c2c'))


def pile(g=1):
    """Bois déjà fendu : le travail de la matinée."""
    t = P.Toile(70, 40, 35, 34); r = random.Random(g)
    t.peindre(t.poly([(-28, 0), (29, 0), (18, -24), (-14, -24)]), P.R['bois'][0])
    for j in range(5):                                           # bouts ronds, demi-bûches et quartiers, serrés
        for i in range(8 - j):
            x, y, k = -24.5 + i * 7 + j * 3.5, -3 - j * 5.2, r.randrange(4); u, v = (t.X - x) / 3.7, (t.Y - y) / 3.2; d = np.hypot(u, v)
            m = (d < 1) & ((k > 1) | (v > -.25 if k else u + v > -.35)); t.peindre(m, P.R['bois'][1]); t.peindre(m & (d < .82), P.R['neuf'][3 + (i + j) % 2]); t.peindre(m & (d < .82) & (u + v > .55), P.R['neuf'][2]); t.peindre(m & (d < .3), P.R['neuf'][2])
    for x in (-32, 30): t.rect(x, -22, x + 2, 1, P.R['bois'][3]); t.rect(x + 2, -22, x + 2, 1, P.R['bois'][1])
    return t.contour()


def grume():
    t = P.Toile(80, 30, 40, 24); m = t.boite(-32, -13, 30, 0); v = (t.Y + 13) / 13
    t.peindre(m, P.tons('pierre', np.clip(.8 - v * .75 + (P.alea(t.X // 6, t.Y, 3) - .5) * .2, 0, .99)))
    t.peindre(m & (P.alea(t.X // 3, t.Y // 2, 8) < .5 - v * .8), P.R['mousse'][3])
    for q, c in ((1, 2), (.86, 4), (.55, 3), (.4, 4), (.15, 2)): t.peindre((((t.X + 32) / (4.5 * q)) ** 2 + ((t.Y + 6.5) / (6.8 * q)) ** 2) < 1, P.R['neuf'][c])
    return t.contour()


OISEAU = {k: P.hexa(v) for k, v in {'n': '2a2230', 'b': '6a4a3a', 'c': '94694a', 'r': 'e8733a', 'o': 'ffa85a', 'w': 'f4e6d0', 'y': 'e0a028'}.items()}
OISEAUX = {'pose': ('.ccb...', 'cnccb..', 'yrrcbb.', '.orrcbb', '..wwb.b', '...n...'), 'guette': ('..cc...', '.cncb..', 'yccrb..', '.orrbb.', '..rwcbb', '..wwb.b', '...n...'),
           'vol0': ('b....b.', '.bc.cb.', '..bccb.', '.cnccbb', '.yrrww.'), 'vol1': ('.......', '.cnccbb', '.yrrcw.', '..cbbc.', '.b...b.')}


def oiseau(a, x, y, nom, miroir=False):
    for j, l in enumerate(OISEAUX[nom]):
        for i, c in enumerate(l[::-1] if miroir else l):
            if c != '.': C._pt(a, x + i, y - len(OISEAUX[nom]) + j, OISEAU[c])


_F = None
def _monter():
    F = {}; r = random.Random(12); yy, xx = np.mgrid[0:HAUT, 0:LARGE]
    ciel = np.zeros((HAUT, LARGE, 3), np.uint8); G = P.rampe('5fb2e0 74bfe6 8accea a2d9ee bce5f0 d6f0f0 ecf7ea'); v = np.clip(yy / 88 + (P.alea(xx, yy, 1) - .5) * .07, 0, .999); ciel[:] = G[(v * 7).astype(int)]; F['ciel'] = ciel
    loin = P.Toile(LARGE, HAUT, 0, 0)
    for ram, y0, teinte, k in (('hetre', 60, 'a8d8dc', .62), ('hetre', 72, '9ad0c0', .44)):
        t = P.Toile(LARGE, HAUT, 0, 0)
        for i in range(70):
            x = i * 5.7 + r.uniform(-3, 3); P.touffe(t, x, y0 + 7 * math.sin(x / 41 + y0) + r.uniform(-3, 5), r.uniform(8, 14), ram, i, -.05)
        t.peindre(t.Y > y0 + 12, P.R[ram][2]); teinter(t.a, P.hexa(teinte), k); loin.coller(t, 0, 0)
    F['loin'] = loin.a
    # Lisière : hêtres serrés, une trouée où l'on voit la maison d'Elodie.
    L = []
    for x, y, q, ram, k in ((14, 104, 27, 'fonce', .16), (66, 101, 25, 'hetre', .16), (108, 99, 22, 'fonce', .2), (150, 98, 20, 'hetre', .22), (186, 97, 15, 'tendre', .24), (322, 99, 21, 'tendre', .2), (356, 103, 27, 'fonce', .16), (40, 107, 21, 'tendre', .1), (128, 102, 15, 'tendre', .14)):
        t = P.arbre(q, ram, x, 14); teinter(t.a, P.hexa('a6dccb'), k); L.append(Plante(t, x, y, 2.5, .55))
    for i in range(15): t = P.buisson(9 + i % 3, 'fonce', 40 + i); teinter(t.a, P.hexa('8ccab4'), .2); L.insert(0, Plante(t, 6 + i * 16, 99 + i % 2, 1, .4))
    F['lisiere'] = L; m = B.maison_elodie(); teinter(m.a, P.hexa('bfe2dc'), .30); F['maison'] = m
    # Clairière : herbe grasse, taches de soleil, chemin vers la maison.
    sol = np.zeros((HAUT, LARGE, 4), np.uint8); bord = 97 + 2.5 * np.sin(xx / 17.) + 1.5 * np.sin(xx / 7. + 1); m = yy >= bord
    val = .50 + .10 * np.sin(xx / 31. + yy / 9.) + .08 * np.sin(xx / 13. - yy / 5.) + (P.alea(xx // 3, yy // 2, 3) - .5) * .22 + (P.alea(xx, yy, 4) - .5) * .12
    tache = np.sin(xx / 21. + 1.3) * np.sin(yy / 6.5 + xx / 47.) + .5 * np.sin(xx / 9. + yy / 4.); val += .15 * (tache > .62) - .11 * (tache < -.55) - .16 * np.clip((yy - 160) / 24, 0, 1) - .14 * (yy < bord + 5)
    val += .10 * np.exp(-((xx - 205) / 85.) ** 2 - ((yy - 143) / 13.) ** 2)
    sol[m, :3] = P.tons('herbe', np.clip(val, .02, .97))[m]; sol[m, 3] = 255
    cx = 268 - (yy - 98) * 1.15 + 6 * np.sin(yy / 6.); w = 3.5 + (yy - 98) * .32; ch = m & (np.abs(xx - cx) < w + (P.alea(xx // 2, yy, 6) - .5) * 5) & (yy < 128) & (P.alea(xx // 2, yy // 2, 7) > np.clip((yy - 112) / 18, 0, 1))
    sol[ch, :3] = P.tons('chemin', np.clip(.62 + (P.alea(xx // 2, yy, 8) - .5) * .4, 0, .99))[ch]
    ec = (np.hypot((xx - 208) / 46., (yy - 147) / 9.) < 1) & (P.alea(xx // 2, yy, 9) > .70 + .28 * np.hypot((xx - 208) / 46., (yy - 147) / 9.)); sol[ec, :3] = P.tons('neuf', .45 + .5 * P.alea(xx, yy, 10))[ec]   # copeaux
    F['sol'] = sol; F['masque_sol'] = m
    D = []
    for x, y, g in ((22, 121, 1), (52, 116, 2), (90, 112, 3), (330, 117, 4), (356, 123, 5), (306, 112, 6), (150, 107, 7)): D.append(Plante(fougere(g, 9, 13 + (y - 105) // 2, 'lierre' if g % 2 else 'hetre'), x, y, 5))
    for x, y, q, g, ram in ((70, 107, 9, 1, 'hetre'), (4, 113, 13, 2, 'fonce'), (318, 107, 9, 3, 'lierre'), (376, 115, 13, 4, 'hetre'), (170, 103, 6, 5, 'tendre'), (118, 104, 8, 6, 'fonce')): D.append(Plante(P.buisson(q, ram, g, P.FLEURS[1] if g in (1, 6) else None), x, y, 2, .4))
    for i in range(46):
        x, y = r.randrange(LARGE), r.choice((104, 107, 110, 114, 119, 125)) + r.randrange(3)
        if abs(x - 205) > 62 or y < 112: D.append(Plante(fleurs(i, r.randrange(5)), x, y, 4))
    F['pile'], F['grume'] = pile(), grume(); D.sort(key=lambda p: p.y); F['derriere'] = D
    F['troncs'] = [(tronc(27, 140, 1), 42, 127), (tronc(23, 140, 2), 341, 124)]
    F['voute'] = [Plante(feuillage(212, 74, 5, 'hetre', lambda x: 46 - 34 * (x / 188) ** 1.3, 62), 0, 74, 0, .75), Plante(feuillage(190, 70, 9, 'fonce', lambda x: 4 + 38 * (x / 190) ** 1.5, 54, .06, gauche=False), 202, 70, 0, .75)]
    for q in F['voute']: q.oy, q.y = 0, 0; q.h = np.linspace(.25, 1, q.im.shape[0]); q.so = 3.5
    av = [Plante(fougere(31, 11, 24, 'fonce'), 78, 178, 7, k=1.3), Plante(fougere(32, 11, 26, 'fonce'), 108, 184, 7, k=1.3), Plante(fougere(33, 11, 25, 'fonce'), 312, 179, 7, k=1.3), Plante(fougere(34, 9, 22, 'fonce'), 284, 185, 7, k=1.3), Plante(P.buisson(17, 'fonce', 7), 50, 184, 4, .5, 1.3), Plante(P.buisson(18, 'fonce', 8), 340, 186, 4, .5, 1.3)]
    for q in av: teinter(q.im, (10, 40, 44), .38)
    F['avant'] = av
    B_ = [(r.randrange(LARGE), y, r.randrange(4, 8) + (y > 150) * 2, r.randrange(1, 6), r.random()) for y in range(102, 176, 2) for _ in range(13)]; F['brins'] = [b for b in B_ if not (176 < b[0] < 244 and SOL - 4 < b[1] < SOL + 6)]
    F['touffes'] = sorted((r.randrange(LARGE), r.randrange(SOL + 7, 172), r.randrange(8, 14), r.random()) for _ in range(38))
    F['nuages'] = [(r.randrange(420), 8 + 13 * i, r.randrange(16, 30), i) for i in range(4)]
    return F


def brin(a, x, y, h, c, plie):
    plie = max(-1.1 * h, min(1.1 * h, plie))
    for k in range(h): C._pt(a, x + plie * (k / h) ** 1.6, y - k + abs(plie) * .45 * (k / h) ** 2, P.R['herbe'][min(5, c - 1 + (k > h * .55))])


def fond(t, cam, souffle, dessus=None):
    """Tout ce qui est derrière Elodie, dans le repère du monde. souffle(x) -> force du vent signée (0,3 : brise ; 3 : onde de choc)."""
    global _F
    _F = _F or _monter(); F = _F; a = F['ciel'].astype(float); d = lambda k: round((cam - MILIEU) * (1 - k)); td = t // 100 * 100
    for x, y, l, g in F['nuages']:
        x0 = (x + t * .004) % 440 - 30 + d(.05)
        for j, (u, w) in enumerate(((.3, .4), (.12, .72), (0, 1))): C.poser(a, np.full((3, int(l * w), 4), (250 - 6 * j, 253, 252 - 3 * j, 255), np.uint8), round(x0 + l * u), y + 3 * j)
    C.poser(a, F['loin'], d(.2), 0); k = d(.55); m = F['maison']
    for q in F['lisiere'][:22]: q.dessiner(a, k, souffle(q.x), td)
    C.poser(a, m.a, 262 - m.ox + k, 101 - m.oy)
    for i in range(5):                                           # fumée de la cheminée
        u = ((t / 3200 + i / 5) % 1); fx, fy = m.fumees[0] if m.fumees else (20, -50); R = 1.5 + 3 * u
        for q in range(-5, 6):
            for p in range(-5, 6):
                if math.hypot(p, q) < R and (p + q) % 2 == 0 and u < .9: C._pt(a, 262 + fx + k + p + 9 * u + 2 * math.sin(6 * u + i), 101 + fy - 24 * u + q, (236, 244, 240))
    for q in F['lisiere'][22:]: q.dessiner(a, k, souffle(q.x), td)
    C.poser(a, F['sol'], 0, 0)
    for q in F['derriere']: q.dessiner(a, 0, souffle(q.x), td)
    for t_, x, y in F['troncs']: C.poser(a, t_.a, x - t_.ox, y - t_.oy)
    C.poser(a, F['pile'].a, 112 - 35, 124 - 34); C.poser(a, F['grume'].a, 292 - 40, 121 - 24)
    for x, y, h, c, g in F['brins']:
        if y <= SOL: brin(a, x, y, h, c, souffle(x) * (1.5 + h * .28) + .7 * math.sin(td / 330 + 9 * g))
    # Rais de soleil, en deux paliers, qui respirent lentement.
    yy, xx = np.ogrid[:HAUT, :LARGE]; u = (xx - yy * .62) + 0.; f = .8 + .2 * math.sin(t / 900)
    for c0, w in ((58, 15), (104, 8), (152, 21), (236, 10)):
        e = np.abs(u - c0 - 3 * math.sin(t / 2100 + c0)); a += (np.where(e < w * .5, 1., np.where(e < w, .5, 0)) * np.clip(1.15 - yy / 165., 0, 1).round(1) * f)[..., None] * np.array((34, 32, 12))
    np.minimum(a, 255, out=a); return a


def devant(a, t, cam, souffle, trous=()):
    """Herbes devant ses pieds, voûte de feuilles et premier plan sombre."""
    F = _F; td = t // 100 * 100
    for x, y, h, c, g in F['brins']:
        if y > SOL: brin(a, x, y, h, c, souffle(x) * (1.5 + h * .28) + .7 * math.sin(td / 330 + 9 * g))
    for x, y, h, g in F['touffes']:
        for i in range(7): brin(a, x + i * 1.3 - 4, y, h - abs(i - 3) * 2, 2 + (i * 3 + x) % 4, souffle(x) * h * .42 + (i - 3) * .9 + .6 * math.sin(td / 300 + g * 9))
    k = -round((cam - MILIEU) * .15)
    for q in F['voute']: q.dessiner(a, k, souffle(q.x + 90), td)
    k = -round((cam - MILIEU) * .35)
    for q in F['avant']: q.dessiner(a, k, souffle(q.x), td)


def vie(a, t, vent):
    """Pollen dans la lumière et deux papillons."""
    r = random.Random(3)
    for i in range(30):
        x = (r.random() * LARGE + t * (.004 + .008 * r.random()) * (1 + vent)) % LARGE; y = 40 + 110 * r.random() + 5 * math.sin(t / 700 + i)
        if (t // 260 + i) % 4: C._pt(a, x, y, (255, 250, 190) if i % 3 else (232, 250, 210))


if __name__ == '__main__':
    from PIL import Image
    s = lambda x: .35; a = fond(1000, MILIEU, s); oiseau(a, 285, 109, 'pose'); devant(a, 1000, MILIEU, s); vie(a, 1000, 0)
    Image.fromarray(np.uint8(a[11:173, MILIEU:MILIEU + 288])).resize((1152, 648), 0).save(sys.argv[1])
