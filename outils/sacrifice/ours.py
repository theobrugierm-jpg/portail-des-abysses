"""Mâchefer au galop, à l'arrêt et tête basse : mêmes masses, mêmes matières et même tête que ../machefer/poses.py, pattes articulées.
Toile 144x144, tourné vers la droite, sol en y = SOL, milieu du corps en CX. Usage : python3 ours.py planche.png"""
import math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', d) for d in ('machefer', 'samson')]
import machefer as M
M.N = 144; M.Ours.gris_sombre = True
X0, Y0 = 26, 30; SOL, CX = Y0 + 92, X0 + 40; CLE = M.CLE
from machefer import masque, Ours


def pli(a, b, l1, l2, sens):
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; d = min(n, l1 + l2 - .1); k = (l1 ** 2 - l2 ** 2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 ** 2 - k * k)); ux, uy = dx / n, dy / n
    return (a[0] + ux * k - uy * h * sens, a[1] + uy * k + ux * h * sens), (a[0] + ux * d, a[1] + uy * d)


def patte(o, hanche, pied, avant, proche, graine):
    """Un membre : cuisse épaisse, canon, puis le pied à plat ou basculé s'il quitte le sol."""
    g, p = pli(hanche, pied, 16, 17, 1 if avant else -1); pts = [hanche, g, p]; e = (9.5, 6.4, 5) if proche else (7.5, 5.6, 4.6); a, b = [], []
    for i, (x, y) in enumerate(pts):
        q0, q1 = pts[max(0, i - 1)], pts[min(2, i + 1)]; l = math.hypot(q1[0] - q0[0], q1[1] - q0[1]) or 1; nx, ny = -(q1[1] - q0[1]) / l, (q1[0] - q0[0]) / l; a.append((x + nx * e[i], y + ny * e[i])); b.append((x - nx * e[i], y - ny * e[i]))
    o.piece(masque([(hanche[0], hanche[1] - e[0])] + b + a[::-1]), 'patte', 9 if proche else 6, 95, graine, .06, .04 if proche else -.20)
    leve = pied[1] < 90; x, y = p; f = [(x - 5, y - 3), (x - 4, y + 1.6), (x + 9, y + 1.6), (x + 9.5, y - 2), (x + 3, y - 6)]
    if leve: c, s = math.cos(.5), math.sin(.5); f = [(x + (u - x) * c - (v - y) * s, y + (u - x) * s + (v - y) * c) for u, v in f]
    o.piece(masque(f), 'patte', 4, 170, graine + 3, .04, .04 if proche else -.16)
    for i in (5, 8, 10): u, v = (x + i, y + 1) if not leve else (x + i * .85 - 1, y + 1 + i * .45); o.griffes.append((round(u), round(v)))


def ours(corps=(0, 0), tete=(0, 0), av=((72, 92), (52, 90)), ar=((14, 92), (33, 92)), gueule='fermee', dos=0):
    """av, ar = (patte proche, patte du fond), positions du pied. dos > 0 : échine ramassée ; < 0 : étirée."""
    M.ORIGINE[:] = [X0, Y0]; o = Ours(); o.griffes = []; bx, by = corps; c = lambda *l: [(x + bx, y + by - dos * math.exp(-((x - 34) / 18) ** 2) * (y < 60)) for x, y in l]
    patte(o, (30 + bx, 66 + by), ar[1], False, False, 4); patte(o, (52 + bx, 66 + by), av[1], True, False, 5)
    o.piece(masque(c((9, 56), (7, 66), (12, 76), (26, 79), (44, 80), (60, 78), (70, 66), (66, 50), (56, 43), (46, 42), (36, 47), (24, 47), (14, 49)), [c((9, 58), (4.5, 62), (8, 66)), c((20, 76), (24, 81.5), (28, 77)), c((30, 77), (35, 83), (39, 78)), c((41, 78), (45, 83), (48, 78)), c((40, 45), (35, 44.5), (38, 49))]), 'poil', 16, 20, 7, .09, -.08)
    patte(o, (19 + bx, 64 + by), ar[0], False, True, 15); o.nom = 'patte_avant'; patte(o, (56 + bx, 63 + by), av[0], True, True, 21)
    M.ORIGINE[:] = [X0 + 29 + bx + tete[0], Y0 + 39 + by + tete[1]]; M.tete(o, gueule); sauve = list(M.ORIGINE); M.ORIGINE[:] = [X0, Y0]; o.contour(); M.ORIGINE[:] = sauve; M.visage(o, gueule); M.ORIGINE[:] = [X0, Y0]
    for x, y in o.griffes: o.dessin(x, y, ('e.', 'dd'), CLE)
    o.dessin(round(45 + bx), round(57 + by), M.RUNE, CLE)
    a = np.array(o.image()); a[SOL + 2:] = 0; return a


POSES = {
    'gal0': dict(corps=(0, -6), av=((88, 78), (80, 82)), ar=((-6, 84), (4, 87)), dos=-2, tete=(2, 0)), 'gal1': dict(corps=(1, -2), av=((82, 92), (72, 87)), ar=((0, 78), (10, 80)), dos=0, tete=(1, 3)),
    'gal2': dict(corps=(0, 0), av=((64, 92), (55, 92)), ar=((26, 85), (32, 81)), dos=3, tete=(0, 3)), 'gal3': dict(corps=(0, 1), av=((50, 85), (42, 83)), ar=((42, 92), (48, 91)), dos=5, tete=(-1, 1)),
    'gal4': dict(corps=(0, -2), av=((66, 80), (58, 82)), ar=((28, 92), (36, 92)), dos=2, tete=(0, -2)), 'gal5': dict(corps=(0, -5), av=((82, 76), (74, 78)), ar=((6, 92), (16, 92)), dos=0, tete=(1, -2)),
    'arret': dict(), 'arret1': dict(corps=(0, 1), tete=(0, 1)), 'freine': dict(corps=(-3, 3), av=((80, 92), (68, 92)), ar=((22, 92), (36, 92)), tete=(-2, 0)),
    'saisit': dict(corps=(1, 4), av=((76, 92), (56, 92)), tete=(7, 21)), 'saisit1': dict(corps=(1, 5), av=((76, 92), (56, 92)), tete=(9, 23)), 'lance': dict(corps=(-1, 0), av=((70, 92), (54, 92)), tete=(-3, -9)), 'gronde': dict(corps=(1, 1), av=((74, 92), (55, 92)), tete=(2, 2), gueule='ouverte'),
}
_O = {}
def machefer(nom):
    if nom not in _O: _O[nom] = ours(**POSES[nom])
    return _O[nom]
SELLE = lambda nom: (X0 + 34 + POSES[nom].get('corps', (0, 0))[0], Y0 + 48 + POSES[nom].get('corps', (0, 0))[1] - .6 * POSES[nom].get('dos', 0))          # où l'on s'assoit


if __name__ == '__main__':
    n = 5; c = Image.new('RGB', (144 * n, 110 * 3), (128, 134, 128))
    for k, q in enumerate(POSES): im = Image.fromarray(machefer(q)).crop((0, 24, 144, 134)); c.paste(im, (k % n * 144, k // n * 110), im)
    c.resize((c.width * 2, c.height * 2), 0).save(sys.argv[1])
