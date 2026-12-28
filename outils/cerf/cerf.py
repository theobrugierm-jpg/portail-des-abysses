"""Le grand cerf du Bosquet, articulé, de profil. Il regarde à gauche. Même méthode que ../loup/loup_profil.py :
un squelette (épaule, bassin, quatre pattes, tête) habillé de masses de poils ; pose() rend (tableau RGBA, repères).
mal : 1 = corde au cou, plaie noire et yeux voilés ; 0 = guéri ; entre les deux, le noir sèche et tombe.
Usage : python3 cerf.py planche.png   -> toutes les poses, pour contrôle. Demande numpy, Pillow et scipy."""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'loup'))
from pinceau import Toile, rampe, hx

L, H, SOL, CX = 240, 180, 166, 132                       # toile, ligne des sabots, aplomb du milieu du corps
yy, xx = np.mgrid[0:H, 0:L]
NOIR = hx('1a1016')
ROBE = rampe('2c1a18 55301f 7c4a2c a2683c c48a52 e2b47c')
CRIN = rampe('22141a 3c2420 583628 755038 94704e b8966c')          # cou et crinière, plus sombres
PATTE = rampe('22141a 40281f 5e3c2a 7c5438 9a704a bc9468')
LOIN = [tuple(int(v * k) for v, k in zip(c, (.66, .64, .76))) for c in PATTE]
CLAIR = rampe('4a3428 8a6a4c b89468 d8b88c ecd6b0 fbeed2')
BOIS = rampe('2e2018 5a4028 8a683e b8945c dcc08a f6e6bc')
BOISF = rampe('2a1e20 4a3630 6a5040 87694e a38660 bca07a')
CORDE = rampe('4a3420 8a6a3a b89454 dcc084')
MAL = rampe('08060e 14101e 241c34 3c3054 6a5c8c')


def os_(pts):
    m = np.zeros((H, L), bool)
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        d2 = (xb - xa) ** 2 + (yb - ya) ** 2 or 1; u = np.clip(((xx - xa) * (xb - xa) + (yy - ya) * (yb - ya)) / d2, 0, 1)
        m |= np.hypot(xx - xa - u * (xb - xa), yy - ya - u * (yb - ya)) <= ra + (rb - ra) * u
    return m


def pli(a, b, l1, l2, sens):
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; d = min(n, l1 + l2 - .1); k = (l1 ** 2 - l2 ** 2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 ** 2 - k * k))
    return a[0] + dx / n * k - dy / n * h * sens, a[1] + dy / n * k + dx / n * h * sens


def sabot(t, x, y, a):
    """Sabot fendu, dans l'axe du canon (a = direction en radians, 90° = droit)."""
    c, s = math.cos(a), math.sin(a); R = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    t.aplat([R(-4, -2.2), R(-4, 2.4), R(1, 3.6), R(1, -2.4)], NOIR); t.trait([R(-3, 1), R(0, 2)], hx('6a5a5c'))


def avant(t, ep, pied, r, loin):
    """Patte avant : épaule, coude, genou, sabot. pied = (x, y, angle du canon ; 90 = droit, moins = replié vers l'arrière)."""
    x, y, ang = pied; a = math.radians(ang); g = (x - 21 * math.cos(a), y - 21 * math.sin(a)); c = pli(ep, g, 16, 19, -1)
    m = os_([(*ep, 9), (*c, 5.6), (*g, 3.1), ((g[0] + x) / 2, (g[1] + y) / 2, 2.1), (x, y - 1, 2.5)])
    t.masse(m, r, 6, 92, 4 + loin, .05, .04 if not loin else 0, 0); sabot(t, x, y, a)


def arriere(t, ha, pied, r, loin):
    """Patte arrière : hanche, grasset vers l'avant, jarret vers l'arrière, sabot."""
    x, y, ang = pied; a = math.radians(ang); j = (x - 25 * math.cos(a), y - 25 * math.sin(a)); g = pli(ha, j, 20, 20, 1)
    m = os_([(*ha, 14), (*g, 8), (*j, 3.6), ((j[0] + x) / 2, (j[1] + y) / 2, 2.3), (x, y - 1, 2.6)]); m |= t.masque([(j[0], j[1] - 6), (j[0] + 5, j[1] - 2), (j[0] + 1, j[1] + 5)], doux=False)
    t.masse(m, r, 8, 85, 9 + loin, .06, .04 if not loin else 0, 0); sabot(t, x, y, a)


def bois(t, R, r, dx, dy):
    """Un bois à six cors : la perche monte en arrière puis revient vers l'avant, les andouillers pointent devant."""
    P = [(5, -9), (11, -17), (15, -27), (14, -38), (8, -47)]; P = [(x + dx, y + dy) for x, y in P]
    B = [(P[0], (-7, -14), (-12, -21)), (P[1], (0, -23), (-6, -31)), (P[2], (5, -34), (0, -42)), (P[3], (19, -46), (20, -53)), (P[4], (2, -51), (-1, -57)), (P[4], (9, -53), (9, -60))]
    b = Toile(L, H)
    def branche(q, r0, r1):
        q = [R(*v) for v in q]; n = len(q) - 1; m = os_([(*v, r0 + (r1 - r0) * i / n) for i, v in enumerate(q)]); b.op |= m
    branche(P, 2.3, 1.3)
    for p, u, v in B: branche([p, (u[0] + dx, u[1] + dy), (v[0] + dx, v[1] + dy)], 1.5, .55)
    m = b.op.copy(); b.px[m] = r[3]; h = m & ~np.roll(np.roll(m, 1, 0), 1, 1); b.px[h] = r[5]; o = m & ~np.roll(np.roll(m, -1, 0), -1, 1); b.px[o & ~h] = r[1]
    b.contour(NOIR); t.px[b.op] = b.px[b.op]; t.op |= b.op


def tete(t, X, Y, ang, mal, oeil, tourne):
    """Tête et bois. ang : + = museau vers le bas. tourne : il regarde derrière lui."""
    s = -1 if tourne else 1; b = -math.radians(ang); ca, sa = math.cos(b), math.sin(b); R = lambda x, y: (X + s * (x * ca - y * sa), Y + x * sa + y * ca)
    A = lambda pts, c, **k: t.aplat([R(*q) for q in pts], c, **k); T = lambda pts, c: t.trait([R(*q) for q in pts], c)
    bois(t, R, BOISF, 4, 1)
    A([(6, -5), (17, -13), (20, -10), (9, 0)], NOIR); A([(8, -5), (17, -11), (10, -2)], PATTE[2])                       # oreille du fond
    A([(11, -7), (4, -10), (-5, -8), (-13, -2), (-23, 1), (-26, 4), (-25, 8), (-21, 10), (-10, 11), (-1, 13), (10, 10)], NOIR)
    A([(10, -6), (4, -9), (-5, -7), (-13, -1), (-22, 2), (-24, 4), (-23, 7), (-10, 9), (-1, 11), (9, 9)], ROBE[3])
    A([(4, -9), (-5, -7), (-13, -1), (-20, 1), (-12, 1), (-3, -3), (5, -5)], ROBE[4]); T([(3, -8), (-5, -6), (-12, -1)], ROBE[5])
    A([(-13, 6), (-22, 6), (-20, 9), (-9, 10), (-1, 12), (6, 10), (-3, 8)], CLAIR[3]); A([(2, 2), (9, -1), (9, 8), (2, 10)], ROBE[2])
    A([(-26, 2), (-21, 1), (-20, 5), (-25, 7)], NOIR); T([(-24, 3), (-22, 2)], hx('7a6a70')); T([(-24, 8), (-14, 8)], ROBE[1])         # truffe et bouche
    A([(-9, -5), (-1, -6), (0, -1), (-7, 0)], CLAIR[2])                                                                     # œil
    if oeil == 'clos': T([(-7, -2), (-1, -2)], NOIR); T([(-6, -1), (-2, -1)], ROBE[1])
    elif mal > .4:
        A([(-8, -4), (-2, -5), (-1, -1), (-6, 0)], hx('b8c4d0')); A([(-6, -4), (-3, -4), (-3, -2), (-5, -1)], hx('eef4f8')); T([(-8, -5), (-1, -6)], NOIR)
    else:
        A([(-8, -4), (-2, -5), (-1, -1), (-6, 0)], NOIR); q = R(-6, -4); t.pt(round(q[0]), round(q[1]), hx('fff4d0'), 1); T([(-4, -1), (-3, -1)], hx('8a4a20')); T([(-8, -5), (-1, -6)], NOIR)
    A([(4, -6), (17, -15), (21, -11), (17, -5), (8, 1)], NOIR); A([(6, -5), (17, -13), (19, -10), (15, -5), (8, -1)], ROBE[3]); A([(9, -5), (16, -11), (16, -8), (10, -3)], CLAIR[3])      # oreille proche
    bois(t, R, BOIS, 0, 0); A([(1, -8), (7, -9), (8, -6), (2, -5)], ROBE[3])


def pose(epaule=(-27, 62), bassin=(27, 63), tete_=(-25, 32), ang=22, av=((-32, 0, 90), (-20, 0, 90)), ar=((24, 0, 88), (38, 0, 88)), mal=1., corde=None, oeil='ouvert', tourne=False, bout=0, bras=None):
    """Hauteurs comptées depuis le sol, x depuis le milieu du corps. av, ar : (patte proche, patte du fond) = (x, hauteur, angle du canon).
    corde : None = seulement s'il est malade. bout : balancement du bout de corde."""
    t = Toile(L, H); W = lambda q: (CX + q[0], SOL - q[1]); e, b = W(epaule), W(bassin); P = lambda q: (CX + q[0], SOL - q[1], q[2]); hd = (e[0] + tete_[0], e[1] - tete_[1])
    corde = mal > 0 if corde is None else corde
    t.masse(os_([(b[0] + 11, b[1] - 7, 4), (b[0] + 17, b[1] + 3, 3), (b[0] + 17, b[1] + 10, 1.5)]), CLAIR, 4, 80, 2, .05)                # queue
    avant(t, (e[0] + 5, e[1] + 5), P(av[1]), LOIN, 1); arriere(t, (b[0] + 4, b[1] + 3), P(ar[1]), LOIN, 1)
    ux, uy = b[0] - e[0], b[1] - e[1]; mil = (e[0] + .5 * ux, e[1] + .5 * uy)
    m = os_([(e[0], e[1] + 1, 17), (mil[0] - 6, mil[1] + 2, 15.5), (mil[0] + 9, mil[1] - 1, 13), (b[0], b[1] - 1, 14.5)]); t.masse(m, ROBE, 15, 12, 7, .06, 0)
    g = (xx - e[0]) / max(1, ux); bas = np.array([np.nonzero(m[:, x])[0].max() if m[:, x].any() else 0 for x in range(L)])[None]                       # ventre clair : un liseré qui s'amincit aux deux bouts
    v = m & (yy > bas - 5.5 * np.sin(np.pi * np.clip((g - .12) / .8, 0, 1)) + .9 * np.sin(xx * 1.3)); t.px[v] = CLAIR[2]; t.px[v & (yy >= bas)] = CLAIR[1]
    f = np.hypot((xx - b[0] - 13) / 5, (yy - b[1] - 1) / 11) < 1; t.px[f & m] = CLAIR[4]                                                              # miroir clair de la croupe
    arriere(t, b, P(ar[0]), PATTE[:2] + ROBE[2:], 0)
    # cou : crinière de vieux mâle, plus longue dessous
    s = -1 if tourne else 1; n = (hd[0] + 6 * s, hd[1] + 4); vx, vy = n[0] - e[0], n[1] - e[1]; d = math.hypot(vx, vy) or 1; nx, ny = -vy / d, vx / d
    if ny < 0: nx, ny = -nx, -ny
    avant(t, (e[0], e[1] + 4), P(av[0]), PATTE[:2] + ROBE[2:], 0)
    m = os_([(e[0] - 1, e[1] - 3, 15), (e[0] + .55 * vx, e[1] + .55 * vy, 11), (*n, 8)])
    for k, l in ((.0, 8), (.22, 11), (.44, 9), (.66, 6)):
        q = (e[0] - 1 + k * vx, e[1] + k * vy); o = 14 - 6 * k; m |= t.masque([(q[0] + nx * o - 5, q[1] + ny * o - 5), (q[0] + nx * (o + l) - 1, q[1] + ny * (o + l) + 3), (q[0] + nx * o + 5, q[1] + ny * o - 3)], doux=False)
    t.masse(m, CRIN, 11, math.degrees(math.atan2(vy, vx)) + 90, 11, .13, .05)
    # la corde coupée, et la plaie noire dessous
    k = .56; q = (e[0] + k * vx, e[1] + k * vy); cou = m.copy()
    A = lambda u, w: (q[0] + vx / d * u + nx * w, q[1] + vy / d * u + ny * w)
    if mal > 0:
        U, V = ((xx - q[0]) * vx + (yy - q[1]) * vy) / d, (xx - q[0]) * nx + (yy - q[1]) * ny
        bord = 8 * mal + 2.4 * np.sin(V * 1.1) + 1.6 * np.sin(V * .47 + 1); p = cou & (np.abs(U + 4) < bord) & (V > -9); gris = mal < .6
        t.px[p] = hx('6e686e') if gris else MAL[1]; t.px[p & (np.sin(xx * 1.7 + yy * 2.3) > .55)] = hx('9a9498') if gris else MAL[3]; t.px[p & (np.abs(U + 4) < bord * .45)] = hx('4a444c') if gris else MAL[0]
        if mal > .7:                                      # veines noires vers le poitrail et la joue
            for w0, sens, l in ((-3, -1, 17), (3, -1, 22), (8, -1, 15), (2, 1, 9), (6, 1, 8)):
                pts = [A(-4 + sens * (7 + j), w0 + 1.6 * math.sin(j * .9 + w0)) for j in range(0, l, 2)]; [t.pt(round(x), round(y), MAL[2]) for x, y in pts if 0 <= x < L and 0 <= y < H and t.op[round(y), round(x)]]
    if corde:
        for w in np.arange(-12.5, 14.5, .5):
            for u in (0, 1, 2, 3):
                x, y = A(u - 1 + .012 * w * w, w); x, y = round(x), round(y)
                if 0 <= x < L and 0 <= y < H and cou[y, x]: t.pt(x, y, CORDE[0] if u in (0, 3) else CORDE[3 if int(w + u * 1.5) % 4 < 2 else 1])
        x, y = A(1, 12); pts = [(x + math.sin(j / 6 + bout) * (j / 7) + j * .12 * math.sin(bout), y + j) for j in range(18)]                           # le bout effiloché
        for j, (X, Y) in enumerate(pts): c = CORDE[2 if j % 4 < 2 else 1]; t.pt(round(X), round(Y), c, 2); t.pt(round(X) - 1, round(Y), CORDE[0])
        X, Y = pts[-1]; [t.pt(round(X) + i, round(Y) + 2 + abs(i) % 2, CORDE[3]) for i in (-2, 0, 2)]
    tete(t, *hd, ang, mal, oeil, tourne)
    t.contour(NOIR); im = np.dstack([t.px, t.op * np.uint8(255)]); im[SOL + 2:, :, 3] = 0
    r = -math.radians(ang); F = lambda x, y: (hd[0] + s * (x * math.cos(r) - y * math.sin(r)), hd[1] + x * math.sin(r) + y * math.cos(r))
    return im, dict(front=F(-6, -7), museau=F(-24, 4), plaie=A(-3, 3), bois=F(-12, -21), tete=hd)


def _marche(k, bas=0):
    """Pas en quatre temps ; la tête balance."""
    a = k * math.pi / 4; p = lambda f, c: (lambda u: (c + 11 * math.cos(u), max(0, 8 * math.sin(u)) * (math.sin(u) > 0), 90 - 26 * max(0, math.sin(u)) - 12 * math.cos(u)))(a * -1 + f)
    s = math.sin(2 * a)
    return dict(epaule=(-27, 61 + .8 * s), bassin=(27, 62 - .8 * s), tete_=(-27 - 2 * bas, 26 - 14 * bas + 1.6 * s), ang=28 + 14 * bas, av=(p(0, -28), p(math.pi, -26)), ar=(p(math.pi * .5, 32), p(math.pi * 1.5, 34)), bout=.8 * math.sin(a))


_couche = dict(epaule=(-26, 28), bassin=(28, 25), av=((-44, 4, 178), (-34, 2, 178)), ar=((2, 3, 176), (12, 2, 176)))
POSES = {
    **{f'marche{k}': _marche(k, 1) for k in range(8)}, **{f'part{k}': _marche(k) for k in range(8)},
    'debout0': dict(), 'debout1': dict(epaule=(-27, 61), tete_=(-25, 31), bout=.4),
    'dresse': dict(tete_=(-21, 32), ang=9, bout=-.6),
    'baisse0': dict(epaule=(-27, 57), tete_=(-34, 4), ang=52, av=((-38, 0, 82), (-18, 0, 96)), bout=.3), 'baisse1': dict(epaule=(-27, 56), tete_=(-35, 0), ang=60, av=((-38, 0, 82), (-18, 0, 96)), bout=-.3),
    'racle0': dict(epaule=(-28, 53), tete_=(-34, -25), ang=110, av=((-38, 0, 80), (-18, 0, 98)), bout=.6), 'racle1': dict(epaule=(-28, 54), tete_=(-31, -23), ang=120, av=((-38, 0, 80), (-18, 0, 98)), bout=-.6),
    'charge0': dict(epaule=(-30, 58), bassin=(26, 64), tete_=(-34, 2), ang=56, av=((-58, 16, 118), (-50, 24, 110)), ar=((48, 4, 40), (56, 8, 36)), bout=1.2),
    'charge1': dict(epaule=(-28, 54), bassin=(26, 66), tete_=(-34, 0), ang=58, av=((-40, 0, 82), (-28, 0, 94)), ar=((44, 22, 30), (50, 28, 26)), bout=1.4),
    'charge2': dict(epaule=(-24, 60), bassin=(22, 60), tete_=(-34, 0), ang=58, av=((-16, 10, 20), (-8, 14, 10)), ar=((0, 6, 110), (10, 2, 108)), bout=1.),
    'charge3': dict(epaule=(-26, 64), bassin=(24, 57), tete_=(-33, 0), ang=56, av=((-44, 24, 60), (-34, 28, 50)), ar=((28, 0, 66), (38, 0, 62)), bout=1.1),
    'freine': dict(epaule=(-24, 54), bassin=(27, 52), tete_=(-28, 16), ang=36, av=((-46, 0, 112), (-34, 0, 110)), ar=((8, 0, 108), (22, 0, 106)), bout=-1),
    'plie0': dict(epaule=(-26, 42), bassin=(27, 54), tete_=(-32, 6), ang=34, av=((-34, 2, 150), (-22, 2, 146)), ar=((22, 0, 92), (36, 0, 90)), bout=0),
    'plie1': dict(epaule=(-26, 32), bassin=(27, 40), tete_=(-33, 4), ang=26, av=((-40, 3, 175), (-30, 2, 175)), ar=((14, 0, 120), (28, 0, 116)), bout=0),
    'ecrase0': dict(_couche, epaule=(-26, 23), bassin=(28, 20), tete_=(-36, -8), ang=6, bout=0), 'ecrase1': dict(_couche, epaule=(-26, 24), bassin=(28, 20), tete_=(-36, -6), ang=2, bout=0),
    'couche0': dict(_couche, tete_=(-28, 20), ang=24), 'couche1': dict(_couche, epaule=(-26, 27), tete_=(-28, 19), ang=26, bout=.2),
    'leve': dict(epaule=(-28, 40), bassin=(26, 58), tete_=(-30, 14), ang=26, av=((-34, 2, 160), (-18, 0, 100)), ar=((22, 0, 92), (36, 0, 90))),
    'secoue0': dict(epaule=(-28, 60), tete_=(-32, 14), ang=30, bout=1.2), 'secoue1': dict(epaule=(-29, 59), tete_=(-36, 9), ang=58, bout=-1.2), 'secoue2': dict(epaule=(-28, 60), tete_=(-30, 16), ang=14, bout=.8),
    'coup0': dict(epaule=(-29, 55), tete_=(-36, -10), ang=66, av=((-38, 0, 82), (-18, 0, 96)), bout=1.4), 'coup1': dict(epaule=(-30, 53), tete_=(-37, -16), ang=84, av=((-40, 0, 80), (-18, 0, 98)), bout=-1.4),
    'front0': dict(epaule=(-28, 56), tete_=(-35, -8), ang=56, av=((-36, 0, 86), (-20, 0, 92)), bout=.2), 'front1': dict(epaule=(-28, 55), tete_=(-35, -8), ang=56, av=((-36, 0, 86), (-20, 0, 92)), bout=0),
    'remonte0': dict(epaule=(-28, 58), tete_=(-33, 5), ang=46, bout=.2), 'remonte1': dict(epaule=(-27, 60), tete_=(-30, 19), ang=33, bout=.4),
    'retourne': dict(tete_=(-9, 37), ang=16, tourne=True), 'retourne1': dict(epaule=(-27, 61), tete_=(-9, 37), ang=16, tourne=True, bout=.3),
}


_P = {}
def cerf(nom, mal=1., oeil='ouvert', corde=None):
    if (nom, mal, oeil, corde) not in _P: _P[nom, mal, oeil, corde] = pose(**{**POSES[nom], 'mal': mal, 'oeil': oeil, 'corde': corde})
    return _P[nom, mal, oeil, corde]


if __name__ == '__main__':
    l = [n for n in POSES if not n.startswith(('marche', 'part')) or n[-1] in '0246']; n = 6; c = Image.new('RGB', (L * n, H * math.ceil(len(l) / n)), (74, 143, 66))
    for k, q in enumerate(l): im = Image.fromarray(cerf(q, 0. if q.startswith(('part', 'retourne')) else 1.)[0]); c.paste(im, (k % n * L, k // n * H), im)
    c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(sys.argv[1])
