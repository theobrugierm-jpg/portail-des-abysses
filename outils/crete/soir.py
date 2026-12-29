"""La crête au soir (chapitre 2, fin de la scène 6) : Clem tire sur sa manche, Lisa lui prend le poignet, Elodie se retourne, la cloche sonne.
Décor de crete.py. 560 x 308, 15 images par seconde. Les noms en -tobie : il est venu, il se tient à l'écart, face au sud.
Usage : python3 soir.py DOSSIER [nom ...]   |   python3 soir.py DOSSIER voir nom@ms ..."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'rive')]
import math, random
import numpy as np
import aube as A, crete as K_
from aube import El, Li, To, Cl, lisse, bat, clin, C, T, M, AC, Q, L, H, X0, Y0, SX, SY
px = A.px
AC.POSES_L.update({**{f'serre{k}': dict(bassin=(-1, 12 + k), penche=5, pieds=((46, 0, 0), (18, 0, 50)), arc=(56, 36), tire=(52, 38), nue=True, vent=.12, phase=k * .8) for k in (0, 1)}, **{f'gant{k}': dict(bassin=(-1, 12 + k), penche=4, pieds=((46, 0, 0), (18, 0, 50)), arc=(48 + 2 * k, 38), tire=(44, 38), nue=True, vent=.12, phase=k * .8) for k in (0, 1)}})
M.POSES.update({'loin0': dict(pieds=((42, 0, 0), (29, 0, 0)), bout=(38, 39), libre=(46, 38), angle=0, tete=(0, -1), cheveux=(105, 24, 0)), 'loin1': dict(pieds=((42, 0, 0), (29, 0, 0)), bout=(38, 39), libre=(46, 38), angle=0, tete=(0, -1), cheveux=(99, 26, .9))}); Q.SANS |= {'loin0', 'loin1'}; Q.B.NUES |= Q.SANS
ROC = 214, 166                                               # le rocher où Clem s'assoit
def eclaire(i):
    """Le couchant vient de la gauche : liseré d'or à gauche, corps chauds."""
    i = i.astype(float); o = i[..., 3] > 0; b = o & ~np.roll(o, 1, 1); b[-14:] = False; h = o & ~np.roll(o, 1, 0); i[..., :3] = i[..., :3] * (.94, .80, .82) + (10, 4, 14)
    i[b, :3] = i[b, :3] * .42 + np.array((255, 190, 120)) * .58; i[h & ~b, :3] = i[h & ~b, :3] * .75 + np.array((250, 176, 130)) * .25; return np.uint8(np.clip(i, 0, 255))
_D = {}
def fond(t):
    n = int(t / 133.34) % 16
    if n not in _D:
        a = K_.crete(n, 'soir')
        if 'roc' not in _D:
            u = K_.Toile(L, H); u.op[:] = False; u.px[:] = 0; K_.B.planter(u, rochers=((ROC[0], ROC[1], 15, 11, 14), (ROC[0] - 17, ROC[1] + 2, 6, 5, 3)), fougeres=()); _D['roc'] = u.px.copy(), u.op | (u.px.sum(2) > 0)
        p, o = _D['roc']; q = p * np.array([.95, .80, .86]); e = o & ~np.roll(o, 1, 0); q[e] = q[e] * .4 + np.array((248, 180, 120)) * .6; a = a.copy(); a[o] = np.uint8(np.clip(q[o], 0, 255)); _D[n] = a
    return _D[n].astype(float)
VI = K_.VILLAGE
def onde(a, t, f=1.):
    """La cloche du village : des ronds de son qui s'élargissent, au rythme du battant."""
    for i in range(3):
        u = (t / 2133 + i / 3) % 1; r = 4 + 44 * u; d = np.hypot(SX - VI[0], (SY - VI[1] + 5) * 1.7); m = (np.abs(d - r) < .8) & (((SX + SY) % 3) < 2); k = (1 - u) * .75 * f; a[m] = a[m] * (1 - k) + np.array((255, 240, 200)) * k
def gagne(a, t):
    """L'herbe noire avance sur les champs : des touffes naissent, violettes, puis s'éteignent."""
    r = random.Random(4)
    for i in range(34):
        x = VI[0] + 8 + r.random() * 20; y = VI[1] - 3 + r.random() * 8; u = (t / 2133 + r.random()) % 1
        if math.hypot((x - VI[0]) / 28, (y - VI[1]) / 5) > 1.05: continue
        c = (190, 130, 236) if u < .12 else (110, 70, 150) if u < .3 else (24, 16, 34); px(a, x, y, c); px(a, x + 1, y, c if u < .3 else (40, 28, 56))
def scene(t, persos, tobie=False, son=0., dessus=None):
    a = fond(t); gagne(a, t)
    if son > 0: onde(a, t, son)
    if tobie: persos = persos + [To(f'nu{bat(t, 710)}', 312, 182, None, True)]
    persos = sorted([p for p in persos if p], key=lambda p: p[4])
    for im, ax, ay, x, y, o in persos: C.ombre(a, round(x) + X0, round(y) + Y0, o)
    for im, ax, ay, x, y, o in persos: C.poser(a, eclaire(im), round(x) + X0 - ax, round(y) + Y0 - ay)
    if dessus: dessus(a)
    return np.uint8(np.clip(a, 0, 255))
XC, YC = ROC[0] + 2, ROC[1] + 3
clem = lambda n: Cl(n, XC, YC)
def elo(t): return El(f'feu{bat(t, 640)}', 158, 178, clin(t % 4267, 1400))
def repos(t, tobie=False):
    """Clem s'est assis et tire sur sa manche ; Lisa le remarque."""
    c = clem(f'assis{bat(t, 533)}' if t < 800 or 1500 < t < 2100 else f'manche{int(t / 300) % 2}')
    return scene(t, [c, elo(t), Li(f'pose{bat(t)}', 262, 175, True) if t > 1100 else Li(f'pose{bat(t)}', 262, 175)], tobie)
def montre(t, tobie=False):
    """« Clem. Tes mains. » Elle s'agenouille ; il tend le poignet, sans la regarder."""
    if t < 700: l = Li(f'pose{bat(t)}', 262, 175, True)
    else: l = Li(f'serre{bat(t)}' if t > 1900 else f'gant{0}', 253, 175, True)
    c = clem('manche2' if t < 1500 else 'montre2' if 1500 <= t < 1900 else f'montre{bat(t, 533)}')
    def noir(a):
        if t >= 1500: [px(a, XC + 12 + i, YC - 18 + j, k) for i, j, k in ((0, 0, (20, 14, 30)), (1, 0, (52, 36, 78)), (0, 1, (20, 14, 30)), (2, -1, (20, 14, 30)))]
    return scene(t, [c, elo(t), l], tobie)
def vue(t, tobie=False):
    """Elodie se lève et marche jusqu'au bord. Elle regarde enfin vers le nord."""
    if t < 500: e = elo(t)
    elif t < 800: e = El('souleve' if False else 'recoit0', 156, 178)
    elif t < 2700: u = (t - 800) / 1900; e = El(f'courtnu{int(t / 150) % 6}' if False else f'marche{int(t / 140) % 4}', 156 - 34 * u, 178 - 24 * u, None, True)
    else: e = El(f'loin{bat(t, 533)}', 122, 154, clin(t, 4100, 6300), True)
    l = Li(f'serre{bat(t)}', 253, 175, True); return scene(t, [clem(f'montre{bat(t, 533)}'), e, l], tobie)
def cloche(t, tobie=False):
    """La cloche se met à sonner. Tous les regards vont vers le village."""
    f = lisse((t - 500) / 500); l = Li(f'serre{bat(t)}', 253, 175, True) if t < 1100 else Li('gant0', 251, 175, True) if t < 1350 else Li(f'pose{bat(t)}', 248, 175, True)
    def vol(a):                                              # des oiseaux s'enfuient du village
        if t > 700:
            for i in range(9):
                u = (t - 700) / 2600 - i * .05
                if 0 < u < 1: X = VI[0] + (i - 3) * 3 + (60 + 14 * i) * u; Y = VI[1] - 8 - 58 * u + 6 * math.sin(i * 2 + 5 * u); s = (int(t / 100) + i) % 3 - 1; [px(a, X + d, Y - abs(d) * s * .7, (44, 32, 62)) for d in ((-2, -1, 0, 1, 2) if u > .3 else (-1, 0, 1))]
    return scene(t, [clem(f'montre{bat(t, 533)}' if t < 1300 else f'assis{bat(t, 533)}') if t < 1300 else Cl(f'assis{bat(t, 533)}', XC, YC, True), El(f'loin{bat(t, 533)}', 122, 154, clin(t, 2500), True), l], tobie, f, vol)
M.POSES.update({f'marche{k}': dict(bassin=(0, (1, 0, 1, 0)[k]), penche=1, pieds=[((44, 0, -10), (24, 0, 25)), ((37, 0, 0), (31, 4, 25)), ((26, 0, 25), (43, 0, -10)), ((32, 4, 25), (36, 0, 0))][k], bout=((44, 38), (41, 39), (37, 38), (41, 39))[k], libre=((36, 38), (40, 39), (46, 37), (40, 39))[k], angle=0, cheveux=(125, 20, k * 1.4)) for k in range(4)}); Q.SANS |= {f'marche{k}' for k in range(4)}; Q.B.NUES |= Q.SANS
S = {}
for n, f, d, b in (('repos', repos, 4400, 2267), ('montre', montre, 4133, 2000), ('vue', vue, 7067, 2800), ('cloche', cloche, 5667, 3533)): S[n] = (f, d, b); S[n + '-tobie'] = ((lambda f: lambda t: f(t, True))(f), d, b)
import mains as MA, combe as CO
S.update({'poignet': (MA.poignet, 4400, 2267), 'deux-mains': (MA.deux_mains, 3600, 1467), 'combe': (CO.combe, 12800, 8533)})
if __name__ == '__main__': A.lancer(S)
