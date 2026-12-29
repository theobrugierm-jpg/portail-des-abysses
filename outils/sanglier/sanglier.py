"""Le grand sanglier corrompu du gué (chapitre 2, scène 2), articulé, de profil. Il regarde à gauche. Même méthode que ../loup/loup_profil.py :
un squelette (épaule, bassin, quatre pattes, tête) habillé de masses de soies ; pose() rend (tableau RGBA, repères).
Son dos est couvert de veines noires (`veine` : lueur de 0 à 1), ses yeux sont vides.
Usage : python3 sanglier.py planche.png   -> toutes les poses, pour contrôle. Demande numpy, Pillow et scipy."""
import math, os, random, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'loup'))
from pinceau import Toile, rampe, hx

L, H, SOL, CX = 220, 150, 128, 116                       # toile, ligne des sabots, aplomb du milieu du corps
yy, xx = np.mgrid[0:H, 0:L]
NOIR = hx('140c12')
SOIE = rampe('20151a 3e2a28 5e4336 805e48 a67e5e cca680')
DOS = rampe('170f16 2a1c20 41302e 5c463e 7c6252 a08670')            # crinière et échine
PATTE = rampe('170f16 2c1e20 42302c 5a443a 765c4c 947a62')
LOIN = [tuple(int(v * k) for v, k in zip(c, (.68, .64, .76))) for c in PATTE]
CLAIR = rampe('3a2826 6e5444 927460 b49478 d0b496 e8d4b8')          # joue et gorge
GROIN = rampe('2a161c 6a3c40 96585a bc7a74 dca49a')
IVOIRE = rampe('5a4838 b49c78 e8dcb8 fffbe8')
MAL = rampe('060410 120a22 2c1650 5a2c9c 9c64e4 e0c0ff')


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
    c, s = math.cos(a), math.sin(a); R = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    t.aplat([R(-5, -3), R(-5, 3.2), R(1, 4.6), R(1, -3)], NOIR); t.trait([R(-3, 1), R(0, 2.4)], hx('6a5a5c')); t.aplat([R(-9, -3.5), R(-6, -5), R(-5, -2.6)], NOIR)


def patte(t, ep, pied, r, loin, arriere=False):
    """Pattes courtes et fines sous un corps lourd. pied = (x, y, angle du canon ; 90 = droit)."""
    x, y, ang = pied; a = math.radians(ang); g = (x - 14 * math.cos(a), y - 14 * math.sin(a)); c = pli(ep, g, 17, 15, 1 if arriere else -1)
    m = os_([(*ep, 15 if arriere else 13), (*c, 8 if arriere else 7.5), (*g, 4), ((g[0] + x) / 2, (g[1] + y) / 2, 3), (x, y - 1, 3.2)])
    if arriere: m |= t.masque([(g[0], g[1] - 6), (g[0] + 6, g[1] - 2), (g[0] + 1, g[1] + 5)], doux=False)
    t.masse(m, r, 7, 92, 4 + loin + 5 * arriere, .07, .04 if not loin else 0, 0); sabot(t, x, y, a)


def tete(t, X, Y, ang, gueule, oeil, veine):
    """Hure : long groin, boutoir, défenses recourbées, petites oreilles. ang : + = groin vers le bas."""
    b = -math.radians(ang); ca, sa = math.cos(b), math.sin(b); R = lambda x, y: (X + x * ca - y * sa, Y + x * sa + y * ca)
    A = lambda pts, c, **k: t.aplat([R(*q) for q in pts], c, **k); T = lambda pts, c, e=1: t.trait([R(*q) for q in pts], c, e)
    A([(3, -15), (6, -23), (12, -27), (16, -22), (15, -13)], NOIR, doux=True); A([(6, -16), (8, -22), (12, -24), (13, -15)], DOS[2])                                     # oreille du fond
    o = -gueule * .5; h = (2, 9); J = lambda x, y: (h[0] + (x - h[0]) * math.cos(o) - (y - h[1]) * math.sin(o), h[1] + (x - h[0]) * math.sin(o) + (y - h[1]) * math.cos(o))
    A([J(*q) for q in ((8, 8), (-14, 9), (-33, 9), (-35, 13), (-29, 17), (-8, 22), (10, 22))], NOIR)                           # mâchoire du bas
    if gueule > .15: A([(4, 8), (-34, 8), J(-31, 11), J(0, 13)], hx('4a141c')); A([(0, 9), (-26, 9), J(-24, 11), J(0, 12)], hx('1c0810')); A([J(-4, 10), J(-25, 9), J(-27, 11.5), J(-6, 13)], hx('b04c54'))
    A([J(*q) for q in ((6, 12), (-14, 12), (-32, 11.5), (-33, 13), (-28, 15), (-8, 20), (9, 20))], CLAIR[2]); T([J(-28, 15), J(-8, 19)], CLAIR[1])
    for x in range(-22, -2, 5): T([J(x, 17), J(x + 1, 21 + (x % 2))], DOS[1])                                                # barbe
    # crâne et groin
    A([(18, -13), (8, -19), (-3, -17), (-13, -9), (-27, -3), (-40, -2), (-42, 2), (-41, 8), (-36, 11), (-14, 12), (2, 17), (18, 18)], NOIR)
    A([(17, -12), (8, -17), (-3, -15), (-13, -7), (-27, -1), (-36, 0), (-36, 8), (-14, 10), (2, 15), (17, 16)], SOIE[3])
    A([(8, -17), (-3, -15), (-13, -7), (-27, -1), (-35, 0), (-26, 2), (-12, -3), (-3, -9), (10, -11)], SOIE[4]); T([(2, -16), (-4, -14), (-13, -6), (-27, 0)], SOIE[5])
    A([(-34, 5), (-14, 6), (-3, 9), (-14, 10), (-34, 8)], SOIE[2]); T([(-35, 9), (-14, 11), (0, 15)], NOIR)
    for i in range(5): T([(-30 + 5 * i, 1 - i * .6), (-28 + 5 * i, 4 - i * .4)], SOIE[2])                                       # plis du groin
    A([(-37, -4), (-42, -3), (-44, 2), (-42, 9), (-37, 10), (-35, 4)], NOIR); A([(-38, -3), (-41, -2), (-42.5, 2), (-41, 7), (-38, 8), (-37, 3)], GROIN[3]); A([(-37, -3), (-38, 8), (-36, 8), (-35, 0)], GROIN[2]); T([(-41, -1), (-41, 1)], GROIN[4]); T([(-40, 2), (-40, 4)], NOIR, 2)
    # joue : favoris clairs en pointes
    A([(-4, 2), (6, -2), (18, 0), (13, 5), (21, 10), (12, 11), (15, 20), (5, 15), (0, 21), (-4, 13), (-10, 14)], NOIR); A([(-3, 3), (6, 0), (16, 1), (11, 5), (18, 10), (10, 10), (12, 17), (5, 13), (1, 18), (-3, 11), (-8, 12)], CLAIR[2]); A([(-2, 3), (6, 1), (12, 2), (7, 5), (3, 8), (-4, 8)], CLAIR[3])
    # défenses : la grande sort de la mâchoire, la petite la touche
    def dent(p, l1): t.aplat(p, NOIR, doux=False); 
    for pts, l in (((J(-22, 12), (-27, 6), (-28, -2), (-25, -9)), 2.6), (((-19, 9), (-22, 5), (-21, 0)), 1.7)):
        q = [R(*v) for v in pts]; n = len(q) - 1; f = lambda k: os_([(*v, max(.5, l * (1 - i / n * .75)) + k) for i, v in enumerate(q)]); m = f(1.1); t.px[m] = NOIR; t.op |= m; m = f(0); t.px[m] = IVOIRE[2]; s = m & ~np.roll(m, 1, 1); t.px[s] = IVOIRE[3]; s = m & ~np.roll(m, -1, 1); t.px[s] = IVOIRE[1]
    # œil vide, sous une arcade lourde
    A([(-10, -9), (0, -11), (3, -6), (-2, -2), (-9, -3)], NOIR)
    if oeil == 'clos': T([(-8, -5), (0, -6)], SOIE[1], 2)
    else:
        A([(-8, -7), (0, -8.5), (1, -5.5), (-2, -3.5), (-8, -4)], hx('dcd4ec')); A([(-7, -6.4), (-1, -7.4), (-1, -5.6), (-7, -5)], hx('ffffff')); T([(-8, -4), (-2, -3)], MAL[4])
    T([(-12, -9), (-1, -13), (4, -9)], DOS[1], 2)
    # veines qui descendent du front
    for q in (((8, -16), (1, -13), (-5, -9), (-11, -5), (-16, 0), (-22, 2)), ((-5, -9), (-14, -4), (-24, -1)), ((4, -10), (7, -4), (5, 3), (8, 9))): T(q, MAL[1], 2); T([(x, y - .6) for x, y in q[1:-1]], MAL[3 if veine > .5 else 2])
    A([(4, -11), (7, -19), (15, -26), (23, -27), (23, -18), (18, -9), (10, -6)], NOIR, doux=True); A([(6, -11), (9, -18), (15, -24), (21, -25), (21, -18), (17, -10), (10, -8)], SOIE[2], doux=True); A([(9, -11), (12, -17), (18, -21), (18, -16), (14, -10)], GROIN[1], doux=True)       # oreille proche, ronde et velue, couchée en arrière
    T([(7, -14), (10, -19), (15, -24), (20, -25)], SOIE[4]); T([(12, -9), (14, -14)], SOIE[1]); T([(20, -26), (25, -29)], DOS[1], 2); T([(22, -22), (26, -23)], DOS[1])


def pose(epaule=(-26, 48), bassin=(34, 46), tete_=(-27, -6), ang=14, gueule=.1, av=((-32, 0, 90), (-20, 0, 90)), ar=((34, 0, 90), (46, 0, 90)), queue=-30, oeil='ouvert', veine=.5, herisse=1.):
    """Hauteurs comptées depuis le sol, x depuis le milieu du corps. av, ar : (patte proche, patte du fond) = (x, hauteur, angle du canon)."""
    t = Toile(L, H); W = lambda q: (CX + q[0], SOL - q[1]); e, b = W(epaule), W(bassin); P = lambda q: (CX + q[0], SOL - q[1], q[2])
    a = math.radians(queue); q = [(b[0] + 17, b[1] - 8)]                                                                     # queue : un fouet et sa touffe
    for i in range(4): q.append((q[-1][0] + 5 * math.cos(a), q[-1][1] - 5 * math.sin(a))); a -= .35
    t.trait(q, NOIR, 3); t.trait(q, DOS[3], 1); t.aplat([(q[-1][0] - 3, q[-1][1] - 1), (q[-1][0] + 3, q[-1][1] - 1), (q[-1][0] + 4, q[-1][1] + 9), (q[-1][0], q[-1][1] + 6), (q[-1][0] - 3, q[-1][1] + 8)], DOS[1])
    patte(t, (e[0] + 7, e[1] + 9), P(av[1]), LOIN, 1); patte(t, (b[0] + 3, b[1] + 6), P(ar[1]), LOIN, 1, True)
    ux, uy = b[0] - e[0], b[1] - e[1]; M = lambda u, d=0: (e[0] + u * ux, e[1] + u * uy + d)
    m = os_([(e[0] + 1, e[1] - 1, 25), (*M(.5, 1), 22), (b[0], b[1], 19)])                                                    # tronc : garrot énorme, croupe basse
    for k in (.05, .2, .36, .52, .68, .84): q = M(k, 23 - 5 * k); m |= t.masque([(q[0] - 6, q[1] - 7), (q[0] + 5, q[1] + 5), (q[0] + 7, q[1] - 7)], doux=False)
    t.masse(m, SOIE, 20, 20, 7, .11, .02)
    patte(t, (b[0], b[1] + 2), P(ar[0]), PATTE, 0, True)
    hd = (e[0] + tete_[0], e[1] - tete_[1]); n = (hd[0] + 8, hd[1] + 1); vx, vy = n[0] - e[0], n[1] - e[1]
    m = os_([(e[0] + 2, e[1] + 1, 22), (n[0] + 4, n[1] + 2, 18)])                                                              # encolure
    for k in (.0, .35, .7): q = (e[0] + k * vx, e[1] + k * vy + 20); m |= t.masque([(q[0] - 5, q[1] - 6), (q[0] + 1, q[1] + 8), (q[0] + 8, q[1] - 6)], doux=False)
    t.masse(m, SOIE, 14, 40, 13, .12, -.08)
    patte(t, (e[0] + 1, e[1] + 8), P(av[0]), PATTE, 0)
    # crinière dressée, de la nuque à la croupe
    dos = [(n[0] + 5, n[1] - 15), (e[0] - 4, e[1] - 23), (e[0] + 12, e[1] - 22), M(.45, -20), M(.75, -18), (b[0] + 8, b[1] - 15)]; S = []
    for i in range(23): u = i / 22 * 5; k = min(4, int(u)); f = u - k; S.append((dos[k][0] * (1 - f) + dos[k + 1][0] * f, dos[k][1] * (1 - f) + dos[k + 1][1] * f))
    m = os_([(x, y + 5, (6, 8, 8, 7, 6, 4)[min(5, int(i / 22 * 5.99))]) for i, (x, y) in enumerate(S)])
    for i, (x, y) in enumerate(S):
        h = (9, 13, 10, 15, 12, 16, 11, 14, 12, 14, 10, 12, 9, 11, 8, 9, 7, 8, 6, 6, 5, 4, 3)[i] * (.55 + .45 * herisse); m |= t.masque([(x - 4, y + 4), (x + 4 + 3 * (1 - herisse), y - h), (x + 5, y + 5)], doux=False)
    t.masse(m, DOS, 9, 118, 11, .16, .06)
    # veines noires : un tronc le long de l'échine, des branches qui descendent sur les flancs
    corps = t.op.copy()
    def V(q, w, i0=0):
        for i, ((x, y), (x2, y2)) in enumerate(zip(q, q[1:])):
            e = 3 if w > 2 and i < len(q) * .6 else 2 if i < len(q) * .75 else 1; t.trait([(x, y), (x2, y2)], MAL[0], e)
        for i, ((x, y), (x2, y2)) in enumerate(zip(q, q[1:])):
            if (i + i0) % 4 < (3 if veine > .8 else 2 if veine > .4 else 1) and i < len(q) - 2: t.trait([(x + (w > 2), y), (x2 + (w > 2), y2)], MAL[(3 if veine > .8 else 2) if (i + i0) % 4 else 4 if veine > .8 else 3])
    V([(x + 1, y + 6 + 2.2 * math.sin(i * 1.1) + .6 * math.sin(i * 2.7)) for i, (x, y) in enumerate(S[2:22])], 3)
    r = random.Random(4)
    for u, l, s, w in ((-.06, 30, -1, 3), (.13, 17, 1, 2), (.3, 37, -1, 3), (.5, 15, 1, 2), (.62, 30, 1, 3), (.86, 22, -1, 2), (1.04, 27, 1, 2)):      # inégales, comme des racines
        x, y = M(u, -15 + 3 * u); q = [(x, y)]; g = math.pi / 2 - s * .25
        for k in range(int(l / 3.2)):
            g += r.uniform(-.55, .55) - .25 * (g - math.pi / 2); x += 3.2 * math.cos(g); y += 3.2 * math.sin(g); q.append((x, y))
            if k > 1 and r.random() < .42:
                h_ = g + r.choice((-1, 1)) * r.uniform(.7, 1.2); x2, y2 = x, y; z = [(x2, y2)]
                for _ in range(r.randrange(2, 5)): x2 += 2.8 * math.cos(h_); y2 += 2.8 * math.sin(h_); h_ += r.uniform(-.4, .5); z.append((x2, y2))
                V(z, 1, k)
        V(q, w, int(u * 10))
    t.px[~corps] = 0; t.op = corps
    tete(t, *hd, ang, gueule, oeil, veine)
    t.contour(NOIR); b_ = -math.radians(ang); R = lambda x, y: (hd[0] + x * math.cos(b_) - y * math.sin(b_), hd[1] + x * math.sin(b_) + y * math.cos(b_))
    return np.dstack([t.px, t.op * np.uint8(255)]), dict(groin=R(-41, 3), front=R(-16, -5), flanc=(e[0] + 10, e[1] + 6), ventre=M(.35, 20), dos=M(.4, -18))


POSES = {
    'guette0': dict(tete_=(-28, -12), ang=16), 'guette1': dict(tete_=(-28, -14), ang=18, veine=1, gueule=.2),
    'gratte': dict(epaule=(-26, 46), tete_=(-28, -14), ang=22, gueule=.15, av=((-22, 7, 60), (-20, 0, 90)), veine=1),
    'bond': dict(epaule=(-26, 62), bassin=(32, 46), tete_=(-29, 4), ang=2, gueule=.7, av=((-52, 40, 40), (-40, 46, 40)), ar=((52, 4, 50), (62, 8, 45)), queue=20, veine=1),
    'charge0': dict(epaule=(-30, 52), bassin=(34, 50), tete_=(-30, -4), ang=10, gueule=.35, av=((-64, 14, 40), (-52, 20, 45)), ar=((62, 12, 40), (70, 18, 35)), queue=20, veine=1),
    'charge1': dict(epaule=(-28, 44), bassin=(32, 53), tete_=(-30, -8), ang=16, gueule=.3, av=((-38, 0, 80), (-26, 0, 90)), ar=((48, 22, 30), (56, 26, 30)), queue=30, veine=.6),
    'charge2': dict(epaule=(-24, 48), bassin=(28, 50), tete_=(-29, -6), ang=12, gueule=.4, av=((-10, 12, 130), (-16, 17, 130)), ar=((6, 6, 90), (14, 0, 90)), queue=10, veine=1),
    'charge3': dict(epaule=(-27, 55), bassin=(29, 45), tete_=(-29, 0), ang=4, gueule=.45, av=((-44, 26, 50), (-34, 30, 50)), ar=((36, 0, 70), (46, 0, 70)), queue=0, veine=.6),
    'nage0': dict(epaule=(-27, 50), bassin=(32, 42), tete_=(-30, 2), ang=2, gueule=.35, queue=20, veine=1), 'nage1': dict(epaule=(-28, 43), bassin=(32, 47), tete_=(-30, -4), ang=10, gueule=.25, queue=10, veine=.6),
    'frappe': dict(epaule=(-32, 48), bassin=(28, 46), tete_=(-32, 8), ang=-14, gueule=.8, av=((-48, 8, 60), (-34, 0, 90)), ar=((40, 0, 70), (50, 0, 70)), queue=30, veine=1),
    'bute': dict(epaule=(-22, 46), bassin=(32, 46), tete_=(-24, 2), ang=-6, gueule=.6, oeil='clos', av=((-38, 0, 75), (-26, 0, 80)), ar=((28, 0, 100), (40, 0, 100)), veine=1, herisse=.6),
    'touche': dict(epaule=(-24, 58), bassin=(30, 44), tete_=(-22, 16), ang=-34, gueule=1., oeil='clos', av=((-46, 26, 40), (-32, 18, 60)), ar=((38, 0, 80), (50, 0, 80)), queue=-60, veine=1, herisse=.4),
    'vole': dict(epaule=(-28, 48), bassin=(30, 48), tete_=(-26, 6), ang=-20, gueule=.8, oeil='clos', av=((-46, 16, 50), (-30, 10, 70)), ar=((44, 12, 60), (54, 18, 50)), queue=-60, veine=.3, herisse=.2),
    'releve': dict(epaule=(-28, 34), bassin=(32, 40), tete_=(-29, -10), ang=18, gueule=.2, oeil='clos', veine=.2, herisse=0),
    'secoue': dict(epaule=(-27, 46), bassin=(32, 44), tete_=(-28, 0), ang=-4, gueule=.4, veine=.3, herisse=.5),
}

if __name__ == '__main__':
    n = 4; c = Image.new('RGB', (L * n, H * math.ceil(len(POSES) / n)), (72, 140, 150))
    for k, q in enumerate(POSES.values()): im = Image.fromarray(pose(**q)[0]); c.paste(im, (k % n * L, k // n * H), im)
    c.resize((c.width * 2, c.height * 2), 0).save(sys.argv[1])
