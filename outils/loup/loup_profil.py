"""Le grand loup brun de profil, articulé : mêmes matières que loup.py (vue de trois quarts). Il regarde à gauche.
Un squelette (épaule, bassin, quatre pattes, tête, queue) habillé de masses de poils ; pose() rend (tableau RGBA, repères).
Usage : python3 loup_profil.py planche.png   -> toutes les poses, pour contrôle."""
import math, sys
import numpy as np
from PIL import Image
from pinceau import Toile, courbe, hx
from loup import NOIR, POIL, DOS, PATTE, CREME, GUEULE, DENT, DENT2, OS

L, H, SOL, CX = 230, 150, 130, 118                       # toile, ligne des pattes, aplomb du milieu du corps
yy, xx = np.mgrid[0:H, 0:L]
LOIN = [tuple(int(v * k) for v, k in zip(c, (.68, .64, .74))) for c in PATTE]      # pattes du fond


def os_(pts):
    """Masque d'un membre : suite de points (x, y, rayon), effilé entre deux."""
    m = np.zeros((H, L), bool)
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        d2 = (xb - xa) ** 2 + (yb - ya) ** 2 or 1; u = np.clip(((xx - xa) * (xb - xa) + (yy - ya) * (yb - ya)) / d2, 0, 1)
        m |= np.hypot(xx - xa - u * (xb - xa), yy - ya - u * (yb - ya)) <= ra + (rb - ra) * u
    return m


def pli(a, b, l1, l2, sens):
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; d = min(n, l1 + l2 - .1); k = (l1 ** 2 - l2 ** 2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 ** 2 - k * k))
    return a[0] + dx / n * k - dy / n * h * sens, a[1] + dy / n * k + dx / n * h * sens


def griffes(t, x, y, a, longues=False):
    """Trois griffes au bout de la patte ; a : direction de la patte."""
    for i in (-1, 0, 1):
        px, py = x - i * 3.2 * math.sin(a), y + i * 3.2 * math.cos(a); n = 6 if longues else 3
        for k in range(n): t.pt(round(px + k * math.cos(a)), round(py + k * math.sin(a) + (k * k / 12 if longues else 0)), OS[5 if k > 1 else 3], 2 if k < n - 2 and longues else 1)


def avant(t, ep, pied, r, loin, trait=0, longues=False):
    """Patte avant : épaule, coude vers l'arrière, poignet, doigts. pied = (x, y, angle des doigts en degrés ; 180 = posée à plat)."""
    x, y, ang = pied; a = math.radians(ang); w = (x - 7 * math.cos(a), y - 7 * math.sin(a) - (3 if ang == 180 else 0)); c = pli(ep, w, 26, 27, -1)
    m = os_([(*ep, 11), (*c, 7.5), (*w, 5), (x, y - (2 if ang == 180 else 0), 6.5 if longues else 5)])
    m |= t.masque([(c[0] + 2, c[1] - 7), (c[0] + 11, c[1] + 5), (c[0] + 1, c[1] + 6)], doux=False)
    if ang == 180: m &= yy <= y + 2
    t.masse(m, r, 8, 95, 4 + loin, .06, .06 if not loin else .0, trait); griffes(t, x + 4 * math.cos(a), y - (0 if ang == 180 else 0), a, longues)
    return x, y


def arriere(t, ha, pied, r, loin, trait=0):
    """Patte arrière : hanche, genou vers l'avant, jarret vers l'arrière, doigts. pied = (x, y, angle du canon : 90 = droit, plus = couché)."""
    x, y, ang = pied; a = math.radians(ang); j = (x + 5 + 17 * math.cos(a) * -1, y - 17 * math.sin(a)); g = pli(ha, j, 25, 24, 1)
    m = os_([(*ha, 15), (*g, 9.5), (*j, 5), (x + 2, y - 3, 4.6), (x - 4, y - 2, 4.5)]); m |= t.masque([(j[0] - 1, j[1] - 6), (j[0] + 8, j[1] - 3), (j[0] + 1, j[1] + 5)], doux=False); m &= yy <= max(y + 2, 0)
    t.masse(m, r, 9, 80, 9 + loin, .07, .05 if not loin else 0, trait); griffes(t, x - 7, y - 1, math.pi)


def tete(t, X, Y, ang, gueule, oeil='ouvert'):
    """Tête au trait. ang : + = museau vers le bas. gueule : 0 fermée, 1 grande ouverte."""
    b = -math.radians(ang); ca, sa = math.cos(b), math.sin(b); R = lambda x, y: (X + x * ca - y * sa, Y + x * sa + y * ca)
    A = lambda pts, c, **k: t.aplat([R(*q) for q in pts], c, **k); T = lambda pts, c: t.trait([R(*q) for q in pts], c)
    o = -gueule * .62; h = (-3, 8); J = lambda x, y: (h[0] + (x - h[0]) * math.cos(o) - (y - h[1]) * math.sin(o), h[1] + (x - h[0]) * math.sin(o) + (y - h[1]) * math.cos(o))
    p, c, g = POIL, CREME, GUEULE
    # oreille du fond
    A([(-2, -11), (10, -27), (10, -9)], NOIR); A([(0, -11), (9, -24), (8, -9)], POIL[1])
    # mâchoire du bas
    A([J(*q) for q in ((-1, 5), (-27, 7), (-30, 11), (-24, 15), (-8, 18), (4, 14))], NOIR)
    if gueule > .2:
        A([(-1, 5), (-27, 6), J(-26, 9), J(-4, 11)], g[1]); A([(-3, 6), (-20, 7), J(-18, 9)], g[0])
        A([J(*q) for q in ((-6, 6), (-20, 5), (-24, 8), (-8, 10))], g[3]); T([J(-9, 6), J(-20, 6)], g[4])
    A([J(*q) for q in ((-2, 9), (-27, 9), (-28, 11), (-23, 13), (-8, 16), (2, 13))], c[2]); T([J(-24, 13), J(-9, 15)], c[1]); T([J(-26, 9), J(-10, 10)], c[4])
    if gueule > .2:
        for x, l in ((-25, 7), (-20, 3), (-17, 3), (-14, 3)): A([J(x - 1.5, 9), J(x + 1.5, 9), J(x - .4, 9 - l)], DENT)
    # crâne et museau
    m = A([(12, -7), (5, -15), (-7, -13), (-14, -6), (-27, -3), (-33, 0), (-33, 5), (-29, 8), (-14, 10), (-4, 14), (9, 13)], NOIR)
    A([(11, -6), (4, -13), (-7, -11), (-13, -5), (-26, -1), (-30, 2), (-28, 6), (-14, 8), (-4, 12), (8, 11)], p[3])
    A([(4, -13), (-7, -11), (-13, -5), (-24, -2), (-13, -2), (-5, -6), (6, -8)], p[4]); A([(10, -8), (5, -14), (-4, -13), (4, -10)], DOS[2])
    A([(-13, 0), (-26, 1), (-30, 3), (-28, 6), (-14, 8), (-6, 8), (-8, 3)], c[3]); A([(-14, 5), (-27, 5), (-14, 8), (-5, 9)], c[2]); T([(-25, 1), (-14, 0)], c[4])
    # joue en pointes
    A([(-8, 2), (2, 0), (14, 3), (9, 6), (17, 13), (8, 12), (10, 21), (1, 14), (-3, 18), (-6, 9)], NOIR); A([(-7, 3), (2, 1), (11, 4), (6, 6), (13, 11), (6, 10), (8, 17), (1, 12), (-3, 15), (-5, 8)], c[3]); A([(3, 6), (6, 10), (8, 17), (1, 12), (-3, 15), (-4, 10)], c[2])
    # truffe, narine, plis
    A([(-33, -2), (-28, -2), (-27, 2), (-31, 4), (-34, 2)], NOIR); T([(-32, -1), (-30, -1)], OS[3])
    for q in (0, 3): T([(-23 + q, 1), (-21 + q, 4)], c[1])
    # crocs du haut
    T([(-28, 7), (-14, 9), (-5, 10)], NOIR)
    if gueule > .05:
        for x, l in ((-26, 8 if gueule > .2 else 5), (-21, 3), (-18, 3), (-15, 3), (-12, 3)): A([(x - 1.8, 7), (x + 1.8, 7.4), (x + .3, 7 + l)], DENT)
    # œil sous l'arcade
    A([(-14, -7), (-4, -6), (-3, -2), (-7, 0), (-12, -2)], NOIR)
    if oeil == 'ouvert': A([(-12, -4), (-6, -3), (-6, -1), (-10, -1)], hx('ffc42e')); T([(-9, -3), (-9, -2)], NOIR); q = R(-11, -4); t.pt(round(q[0]), round(q[1]), hx('fff2a0'))
    else: T([(-12, -2), (-6, -2)], c[1])
    T([(-14, -8), (-4, -7)], p[5])
    # oreille proche, couchée
    A([(-1, -11), (15, -26), (13, -5)], NOIR); A([(1, -11), (13, -23), (11, -6)], p[3]); A([(4, -11), (11, -19), (10, -8)], g[1]); T([(1, -11), (13, -23)], p[5])


def pose(epaule=(-34, 62), bassin=(34, 60), tete_=(-34, -8), ang=8, gueule=.25, av=((-46, 0, 180), (-26, 0, 180)), ar=((24, 0, 80), (44, 0, 80)), queue=(20, 25), oeil='ouvert', longues=False, devant=False, fleches=0):
    """Hauteurs comptées depuis le sol, x depuis le milieu du corps. av, ar : (patte proche, patte du fond) = (x, hauteur, angle).
    tete_ : place de la tête par rapport à l'épaule. queue : (direction en degrés, courbure). devant : la patte avant proche passe devant la tête."""
    t = Toile(L, H); W = lambda q: (CX + q[0], SOL - q[1]); e, b = W(epaule), W(bassin); P = lambda q: (CX + q[0], SOL - q[1], q[2])
    # queue
    x, y, a = b[0] + 13, b[1] - 5, math.radians(-queue[0]); pts = [(x, y, 5)]
    for k in range(9): x += 5.4 * math.cos(a); y += 5.4 * math.sin(a); a -= math.radians(queue[1]) / 9; pts.append((x, y, (6, 7, 8, 9, 9, 8, 7, 5, 2.5)[k]))
    touffes = [[(pts[i][0] - 3, pts[i][1] + 5), (pts[i][0] + 9 * math.cos(a - .5) + 3, pts[i][1] + 13), (pts[i][0] + 6, pts[i][1])] for i in (3, 5, 7)]
    m = os_(pts)
    for f in touffes: m |= t.masque(f, doux=False)
    t.masse(m, DOS, 9, math.degrees(a), 3, .13, .12)
    avant(t, (e[0] + 7, e[1] + 6), P(av[1]), LOIN, 1); arriere(t, (b[0] + 5, b[1] + 4), P(ar[1]), LOIN, 1)
    # tronc : poitrail profond, ventre remonté
    ux, uy = b[0] - e[0], b[1] - e[1]; mil = (e[0] + .55 * ux, e[1] + .55 * uy)
    m = os_([(e[0], e[1] + 2, 20), (mil[0], mil[1] + 1, 15), (b[0], b[1], 16)])
    for k in (.12, .26, .4, .55): q = (e[0] + k * ux, e[1] + k * uy + 21 - 9 * k); m |= t.masque([(q[0] - 6, q[1] - 6), (q[0] + 5, q[1] + 6), (q[0] + 7, q[1] - 6)], doux=False)
    t.masse(m, POIL, 17, 15, 7, .09, 0)
    # cou et collerette
    hd = (e[0] + tete_[0], e[1] - tete_[1]); n = (hd[0] + 9, hd[1] + 3); vx, vy = n[0] - e[0], n[1] - e[1]; d = math.hypot(vx, vy) or 1; nx, ny = -vy / d, vx / d
    if ny < 0: nx, ny = -nx, -ny
    arriere(t, b, P(ar[0]), PATTE, 0)
    m = os_([(e[0] - 6, e[1] + 6, 17), (hd[0] + 8, hd[1] + 8, 12)])                       # poitrail clair
    for k in (.0, .3, .6): q = (e[0] - 6 + k * vx + nx * 16, e[1] + 6 + k * vy + ny * 15); m |= t.masque([(q[0] - 6, q[1] - 5), (q[0] - 1, q[1] + 10), (q[0] + 7, q[1] - 5)], doux=False)
    t.masse(m, CREME, 11, 95, 13, .15, -.22)
    if not devant: main = avant(t, (e[0], e[1] + 3), P(av[0]), PATTE, 0, longues=longues)
    m = os_([(e[0] + 4, e[1] - 6, 17), (n[0] + 2, n[1], 15)])
    dos = [(n[0] + 4, n[1] - 10), (e[0] + 2, e[1] - 18), (e[0] + .3 * ux, e[1] + .3 * uy - 15), (mil[0], mil[1] - 12), (b[0] - 4, b[1] - 13)]
    m |= os_([(e[0] + 4, e[1] - 8, 13), (mil[0], mil[1] - 8, 6), (b[0], b[1] - 12, 3)])
    for i in range(12):                                          # crinière couchée vers l'arrière
        u = i / 11 * 4; k = min(3, int(u)); f = u - k; x = dos[k][0] * (1 - f) + dos[k + 1][0] * f; y = dos[k][1] * (1 - f) + dos[k + 1][1] * f; h = (9, 12, 8, 13, 10, 12, 8, 9, 6, 7, 5, 4)[i]
        m |= t.masque([(x - 5, y + 5), (x + 7, y - h * .8), (x + 9, y - h * .8 + 2), (x + 7, y + 6)], doux=False)
    for k, l in ((.1, 13), (.45, 14), (.8, 12)): q = (e[0] + 4 + k * vx, e[1] - 4 + k * vy); m |= t.masque([(q[0] - 7, q[1] + 8), (q[0] + 6, q[1] + 12 + l), (q[0] + 9, q[1] + 6)], doux=False)
    t.masse(m, DOS, 11, 150, 11, .15, .06)
    tete(t, *hd, ang, gueule, oeil)
    if devant: main = avant(t, (e[0] - 1, e[1] + 3), P(av[0]), PATTE, 0, longues=longues)
    t.contour(NOIR); im = np.dstack([t.px, t.op * np.uint8(255)])
    flanc = [(e[0] + 13, e[1] + 4), (e[0] + .42 * ux, e[1] + .42 * uy - 2), (b[0] - 11, b[1] + 1)]
    return im, dict(patte=main, flanc=flanc, tete=hd, gueule=(hd[0] - 26, hd[1] + 6))


POSES = {
    'guette': dict(epaule=(-34, 50), bassin=(34, 56), tete_=(-34, -8), gueule=.05, av=((-44, 0, 180), (-24, 0, 180))),
    'bond1': dict(epaule=(-34, 74), bassin=(30, 58), tete_=(-32, 8), ang=0, gueule=.7, av=((-90, 58, 185), (-80, 44, 185)), ar=((66, 12, 30), (78, 20, 25)), queue=(-5, -10), longues=True),
    'bond2': dict(epaule=(-36, 62), bassin=(34, 72), tete_=(-34, 0), ang=14, gueule=.8, av=((-88, 26, 155), (-74, 18, 155)), ar=((68, 44, 20), (76, 54, 15)), queue=(12, 10), longues=True),
    'recoit': dict(epaule=(-34, 44), bassin=(30, 58), tete_=(-32, 4), ang=6, gueule=.4, av=((-52, 0, 180), (-36, 0, 180)), ar=((18, 0, 75), (36, 0, 75)), queue=(40, 30)),
    'arme': dict(epaule=(-24, 86), bassin=(30, 50), tete_=(-28, 12), ang=16, gueule=.9, av=((-50, 126, 215), (-52, 52, 160)), ar=((20, 0, 70), (44, 0, 70)), queue=(-10, 40), longues=True, devant=True),
    'frappe': dict(epaule=(-38, 68), bassin=(28, 52), tete_=(-30, 6), ang=12, gueule=1, av=((-84, 42, 165), (-40, 14, 150)), ar=((26, 0, 60), (48, 0, 55)), queue=(30, -10), longues=True, devant=True),
    'suite': dict(epaule=(-40, 50), bassin=(28, 56), tete_=(-32, 0), ang=14, gueule=.7, av=((-66, 0, 180), (-42, 0, 180)), ar=((26, 0, 65), (48, 0, 60)), queue=(35, 10)),
    'gronde0': dict(epaule=(-34, 52), bassin=(34, 58), tete_=(-34, -12), ang=10, gueule=.3),
    'gronde1': dict(epaule=(-34, 51), bassin=(34, 58), tete_=(-34, -14), ang=12, gueule=.45, queue=(24, 28)),
    'ramasse': dict(epaule=(-32, 42), bassin=(34, 52), tete_=(-34, -6), ang=8, gueule=.3, av=((-46, 0, 180), (-28, 0, 180)), ar=((14, 0, 75), (30, 0, 75)), queue=(8, 0)),
    'course0': dict(epaule=(-38, 60), bassin=(34, 62), tete_=(-34, 0), ang=4, gueule=.4, av=((-88, 20, 165), (-76, 30, 165)), ar=((66, 10, 30), (74, 16, 25)), queue=(4, 5)),
    'course1': dict(epaule=(-34, 52), bassin=(32, 64), tete_=(-34, -4), ang=8, gueule=.4, av=((-50, 0, 180), (-34, 0, 180)), ar=((40, 26, 40), (50, 30, 35)), queue=(14, 10)),
    'course2': dict(epaule=(-28, 58), bassin=(26, 60), tete_=(-34, -2), ang=6, gueule=.5, av=((-8, 12, 120), (-16, 18, 120)), ar=((-6, 4, 80), (6, 0, 80)), queue=(20, 20)),
    'course3': dict(epaule=(-34, 66), bassin=(28, 54), tete_=(-34, 2), ang=2, gueule=.5, av=((-52, 30, 200), (-40, 34, 200)), ar=((34, 0, 50), (46, 0, 50)), queue=(8, 10)),
    'touche': dict(epaule=(-28, 58), bassin=(30, 50), tete_=(-24, 18), ang=-32, gueule=.9, oeil='clos', av=((-50, 24, 170), (-28, 10, 160)), ar=((34, 0, 60), (50, 0, 60)), queue=(-20, -30)),
    'derape': dict(epaule=(-32, 36), bassin=(32, 46), tete_=(-30, 6), ang=-8, gueule=.6, oeil='clos', av=((-62, 0, 180), (-46, 0, 180)), ar=((12, 0, 60), (30, 0, 60)), queue=(-15, -10)),
    'boite0': dict(epaule=(-34, 52), bassin=(34, 58), tete_=(-32, -14), ang=12, gueule=.3, av=((-44, 14, 130), (-30, 0, 180)), ar=((28, 0, 80), (46, 0, 80)), queue=(-20, 10)),
    'boite1': dict(epaule=(-34, 48), bassin=(34, 58), tete_=(-32, -12), ang=10, gueule=.35, av=((-40, 9, 130), (-22, 0, 180)), ar=((36, 5, 70), (40, 0, 80)), queue=(-16, 12)),
}

if __name__ == '__main__':
    n = 4; c = Image.new('RGB', (L * n, H * math.ceil(len(POSES) / n)), (74, 143, 66))
    for k, q in enumerate(POSES.values()): im = Image.fromarray(pose(**q)[0]); c.paste(im, (k % n * L, k // n * H), im)
    c.resize((c.width * 2, c.height * 2), 0).save(sys.argv[1])
