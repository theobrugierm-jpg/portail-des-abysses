"""Scène animée « Théo face à la mer » (demande de Théo, 30/12/2026) : seul sur la plage, il se vide la tête en faisant danser l'eau ; Elodie le regarde de loin. Sans parole.
Partition (secondes) : 0 la plage, 7 il respire, 10 le premier filet, 14 l'eau tourne autour de lui, 24 Elodie sur la dune, 30 les poissons, 35 la baleine,
45,6 tout s'arrête, 53 l'eau retombe, 60 Elodie et une goutte, 66 dernière image. Trois tailles de plan, pixels toujours entiers : 480x270 (x2), 320x180 (x3), 160x90 (x6).
Usage : python3 scene_plage.py IMAGE.png 12 26.5 40      planche d'images aux instants donnés
        python3 scene_plage.py FILM.mp4 [images par s]    film muet 960x540 (demande ffmpeg)
Demande numpy, scipy, Pillow."""
import math, os, random, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image
import decor_plage as D, theo_plage as T, courant as C
IPS, FIN = 30, 74.
COUPES = [(0, 'large'), (7, 'pres'), (24, 'dune'), (30, 'large'), (46.6, 'serre'), (53.4, 'large'), (60, 'dune'), (66, 'large')]
ARRET, CHUTE = 45.6, 54.2
sig = lambda x, a, b: 1 / (1 + math.exp(-(x - a) / b)); doux = lambda x: float(D.doux(x)); mel = lambda a, b, k: a + (b - a) * k


@lru_cache(None)
def plan(nom, soir=False):
    if nom == 'large':
        N1 = [(330, 88, 150, 38, 41), (60, 66, 190, 50, 34), (640, 76, 160, 40, 48), (216, 34, 110, 20, 52)]
        return D.Plan(480, 270, 130, (345, 124 if soir else 112), lambda x: 186 + 44 * sig(x, 170, 70) + 2 * math.sin(x / 31), 14, lambda x: 152 + 130 * sig(x, 95, 26) - 6 * math.exp(-((x - 55) / 30) ** 2), [(-30, 222, 24, 10), (438, 520, 12, -1)], N1)
    if nom == 'pres': return D.Plan(320, 180, 96, (252, 80), lambda x: 146 + 16 * sig(x, 170, 45) + 1.5 * math.sin(x / 23), 12, None, [(-60, 104, 17, 5), (300, 380, 8, -1)], [(20, 56, 150, 38, 34), (250, 40, 100, 22, 52), (470, 60, 130, 32, 48)])
    p = D.Plan(320, 180, 64, (236, 60 if soir else 50), lambda x: 92 + 34 * sig(x, 210, 62) + 1.5 * math.sin(x / 27), 7, lambda x: 141 + 34 * sig(x, 128, 22) + 7 * sig(x, 250, 30) - 3 * math.exp(-((x - 62) / 28) ** 2), [(-40, 96, 13, 6), (296, 360, 7, -1)], [(120, 40, 130, 30, 34), (10, 26, 84, 18, 52), (400, 42, 110, 24, 48)], touffes=56, ech=1.15, creux=-1.1); return p


VUES = {'large': C.Vue(238, 226), 'pres': C.Vue(146, 164), 'dune': C.Vue(214, 128, .27)}

# ------------------------------------------------------------------ le jeu de Théo : (instant, bras près, bras loin, mains, yeux, tête, écart)
R0 = ((100, 78), (80, 62)); JEU = [
    (0, *R0, (0, 0), 'ouvert', (0, 1), 0), (5.0, *R0, (0, 0), 'ouvert', (0, 1), 0), (8.2, *R0, (0, 0), 'clos', (0, 1), 0), (9.6, *R0, (0, 0), 'clos', (0, 0), 0), (11.2, (100, 78), (46, 6), (0, 1), 'clos', (0, 0), 0), (13.4, (100, 78), (24, -14), (0, 1), 'mi', (0, 0), 0),
    (15.2, (96, 60), (30, -34), (0, 1), 'ouvert', (0, 0), 0), (17.0, (72, 6), (52, 12), (1, 1), 'mi', (0, 0), 0), (18.8, (110, 24), (10, -46), (1, 1), 'clos', (0, 0), 0), (20.6, (64, -28), (44, 24), (1, 1), 'clos', (0, 0), 0), (22.4, (124, 60), (8, -30), (1, 1), 'clos', (0, 0), 0), (24., (70, -10), (36, -20), (1, 1), 'clos', (0, 0), 0),
    (27., (130, 100), (0, -50), (1, 1), 'clos', (0, 0), 0), (30.0, (120, 90), (40, 10), (1, 1), 'mi', (0, 0), 0), (32.0, (150, 150), (10, -30), (1, 1), 'ouvert', (0, 0), 2), (34.5, (120, 60), (40, -4), (1, 1), 'ouvert', (0, 0), 2), (36.8, (160, 200), (-14, -60), (1, 1), 'haut', (0, 0), 2), (41.0, (190, 236), (-34, -76), (1, 1), 'haut', (-1, 0), 2),
    (44.0, (176, 210), (-20, -52), (1, 1), 'haut', (-1, 0), 2), (45.6, (150, 180), (10, -20), (1, 1), 'haut', (0, 0), 2), (49.0, (130, 130), (30, -8), (1, 1), 'haut', (0, 0), 0), (50.4, (130, 130), (30, -8), (1, 1), 'mi', (0, 0), 0), (51.0, (128, 126), (32, -6), (1, 1), 'clos', (0, 0), 0), (54.0, (128, 126), (32, -6), (1, 1), 'clos', (0, 0), 0),
    (56.0, *R0, (0, 0), 'clos', (0, 1), 0), (58.0, *R0, (0, 0), 'mi', (0, 1), 0), (59.0, *R0, (0, 0), 'ouvert', (0, 0), 0), (FIN, *R0, (0, 0), 'ouvert', (0, 0), 0)]


def jeu(t):
    t = math.floor(t * 15) / 15; i = max(0, min(len(JEU) - 2, sum(k[0] <= t for k in JEU) - 1)); a, b = JEU[i], JEU[i + 1]; k = doux((t - a[0]) / (b[0] - a[0])); m = a if k < .5 else b
    f = 1.5 * math.sin(t * 1.7); pres, loin = ([mel(p, q, k) + f * (j + 1) for j, (p, q) in enumerate(zip(a[n], b[n]))] for n in (1, 2)); yeux = m[4]
    if yeux == 'ouvert' and (t % 4.7) < .12: yeux = 'clos'                     # clignement
    res = 1 if (t % 4.2) > 2.3 else 0; return dict(pres=pres, loin=loin, ouvert=m[3], yeux=yeux, tete=m[5], ecart=round(mel(a[6], b[6], k)), souffle=res, vent=float(D.souffle(t)), t=t)


# ------------------------------------------------------------------ les lits
MER = np.array((112., 2., -26.))
def lit_spirale(sens=1, rayon=30., haut=-30., ampl=7., tours=.30, dep=0., mer=MER, pente=12.):
    """De la mer jusqu'à sa main, puis des tours autour de lui. pente : le cercle est penché, il passe bas devant lui et haut derrière, jamais devant son visage."""
    def orbite(u): an = dep + sens * math.tau * tours * (u - U1); r = rayon + 5 * np.sin(u * .9); z = np.sin(an); return np.stack([r * np.cos(an) + 2, haut + pente * z + ampl * np.sin(u * .83 + dep) + 2 * np.sin(u * 2.1), r * z], 1)
    U1 = 1.9; p1 = orbite(np.array([U1]))[0]; v1 = (orbite(np.array([U1 + .01]))[0] - p1) / .01; v0 = np.array(((p1[0] - mer[0]) * .35, -62., 4.))
    def f(u):
        u = np.atleast_1d(np.asarray(u, float)); q = np.clip(u / U1, 0, 1)[:, None]; h = mer * (2 * q ** 3 - 3 * q ** 2 + 1) + v0 * U1 * (q ** 3 - 2 * q ** 2 + q) + p1 * (3 * q ** 2 - 2 * q ** 3) + v1 * U1 * (q ** 3 - q ** 2); return np.where(u[:, None] < U1, h, orbite(np.maximum(u, U1)))
    return f
LIT_A, LIT_B = lit_spirale(dep=.35), lit_spirale(-1, 38., -36., 8., .23, .6, np.array((128., 4., -34.)), 15.)
LIT_C, LIT_D = lit_spirale(1, 74., -54., 14., .15, -.5, np.array((150., 4., -36.)), 26.), lit_spirale(-1, 94., -66., 14., .12, .3, np.array((176., 2., -50.)), 30.)
def lit_banc(i):
    r = random.Random(40 + i); R, h, d = r.uniform(48, 98), r.uniform(-90, -52), r.uniform(-.8, .3); m = np.array((r.uniform(80, 190), 4., r.uniform(-60, -26))); return lit_spirale(1, R, h, r.uniform(5, 12), .17 + .02 * r.random(), d, m, 24.)
BANC = [(lit_banc(i), 30.4 + .33 * i, random.Random(i).choice((15, 18, 21, 24))) for i in range(13)]


from scipy.interpolate import CubicSpline
_B = np.array([(-3., 232, 74, -60), (0, 206, 34, -60), (1.6, 178, -26, -56), (3.4, 128, -82, -50), (5.4, 58, -118, -40), (7.4, -26, -124, -20), (9.2, -92, -96, 0), (10.8, -112, -52, 6), (12.4, -84, -10, 10)]); _cb = CubicSpline(_B[:, 0], _B[:, 1:]); lit_baleine = lambda u: _cb(np.atleast_1d(u))
BAL = 35.6                                                     # la baleine sort de l'eau


# ------------------------------------------------------------------ dessins du loin
def _petit(g, pal): return [(i, j, pal[c]) for j, l in enumerate(g) for i, c in enumerate(l) if c in pal]
PALE = {k: tuple(int(v[i:i + 2], 16) for i in (0, 2, 4)) for k, v in dict(n='231c34', v='4a7a3e', V='2c5236', b='5c3a34', p='d89a78', o='ffcf86', m='6a4a3c', f='9aa0b4').items()}
ELODIE = [['..nnn..', '.nnnnn.', '.nnppo.', 'nnnppo.', 'nnvvo..', '.nvbvo.', '..vbvp.', '..bbo..', '..VvV..', '.VvvvV.', '..p.p..', '..b.bo.', '..b.b..', '..bb.bb'], ['..nnn..', '.nnnnn.', '.nnppo.', '.nnppo.', 'nnvvo..', 'n.vbvo.', '..vbvp.', '..bbo..', '..VvV..', '.VvvvV.', '..p.p..', '..b.bo.', '..b.b..', '..bb.bb']]
def poser_petit(im, g, x, y):
    for i, j, c in _petit(g, PALE):
        if 0 <= y - len(g) + 1 + j < im.shape[0]: im[y - len(g) + 1 + j, x + i] = c


def coller(im, a, x, y, k=1.):
    h, l = a.shape[:2]; H, L = im.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(L, x + l), min(H, y + h)
    if x0 >= x1 or y0 >= y1: return
    s = a[y0 - y:y1 - y, x0 - x:x1 - x]; m = s[..., 3] > 0; im[y0:y1, x0:x1][m] = s[..., :3][m] if k >= 1 else np.uint8(im[y0:y1, x0:x1][m] * (1 - k) + s[..., :3][m] * k)


CANNE, FILET = [T.au_soir(a) for a in T.affaires()]
_G = Image.open(os.path.join(D.ICI, '..', '..', 'plateforme/img/aventure/gestes/elodie-touche.png')).convert('RGBA')
_AN = Image.open(os.path.join(D.ICI, '..', 'sprites-ia', 'elodie-f2.png')).convert('RGBA')
ELO = [T.au_soir(np.array(_G.crop((96 * i, 0, 96 * i + 96, 80)))) for i in (3, 4)]


def reduit(a, e):
    """Réduit un personnage sans flou : couleur la plus fréquente de chaque case."""
    h, l = a.shape[:2]; H, L = int(h * e), int(l * e); o = np.zeros((H, L, 4), np.uint8)
    for j in range(H):
        for i in range(L):
            b = a[int(j / e):max(int(j / e) + 1, int((j + 1) / e)), int(i / e):max(int(i / e) + 1, int((i + 1) / e))].reshape(-1, 4); v = b[b[:, 3] > 0]
            if len(v) * 2 >= len(b): o[j, i] = (*np.uint8(v[np.argsort(v[:, :3].astype(int).sum(1))[len(v) // 2], :3]), 255)
    return o


# ------------------------------------------------------------------ gouttes suspendues, puis rendues à la mer
def _gouttes():
    im = np.zeros((270, 480, 3), np.uint8); v = VUES['large']; y, x = C.baleine(im, v, lit_baleine, ARRET - BAL, ARRET); r = np.random.default_rng(4); k = r.choice(len(y), 330, replace=False); P = np.stack([x[k] - v.x, y[k] - v.y], 1).astype(float)
    im[:] = 0; [eau(im, v, ARRET - .02, q) for q in (False, True)]; y, x = np.nonzero(im.any(2)); k = r.choice(len(y), 300, replace=False); P = np.concatenate([P, np.stack([x[k] - v.x, y[k] - v.y], 1)]); c = np.array((-10, -60)); d = P - c; l = np.hypot(*d.T)[:, None] + 1
    arr = P + d / l * r.uniform(4, 34, len(P))[:, None] + r.normal(0, 7, P.shape); arr[:, 1] = np.minimum(arr[:, 1], -4); return P, arr, r.choice((1, 1, 1, 2, 2, 3), len(P)), r.uniform(0, 1, len(P)), r.uniform(-118, 8, len(P))


def gouttes(im, vue, t, fond=None):
    """De l'éclatement (ARRET) à la chute (CHUTE) : elles s'écartent, s'arrêtent dans l'air, puis tombent comme une pluie lente."""
    if t < ARRET or t > CHUTE + 5: return
    a = t - ARRET; k = 1 - math.exp(-a * 2.6); q = GP + (GA - GP) * k; q = q + np.stack([.7 * np.sin(t * .9 + GH * 40), 1.1 * np.sin(t * .7 + GH * 60)], 1) * min(1, a); ch = np.maximum(0, t - CHUTE - GH * 1.5 - (100 + GA[:, 1]) * .004); q[:, 1] += 60 * ch ** 2; q[:, 0] -= 5 * ch; sol = GZ * C.PENTE
    for i in range(len(q)):
        x, y = vue.x + vue.e * q[i, 0], vue.y + vue.e * q[i, 1]; ys = vue.y + vue.e * sol[i]
        if y >= ys:
            tb = math.sqrt(max(0, sol[i] - GA[i, 1]) / 60); b = (ch[i] - tb) / .7
            if 0 <= b < 1: C.rond(im, x, ys, b, (3 + 2.4 * GR[i]) * vue.e ** .7)
            continue
        ecl = math.sin(t * 2.2 + GH[i] * 50) > .55
        if ch[i] > .12 and vue.e == 1: y0 = int(max(0, y - min(5, ch[i] * 9))); im[y0:int(y), int(x)] = np.uint8(im[y0:int(y), int(x)] * .45 + C.EAU[3] * .55)
        C.goutte(im, x, y, max(1, int(GR[i] * vue.e ** .5)), ecl)


_r = np.random.default_rng(9); CHAMP = [(x, y, z) for x, y, z in zip(_r.uniform(0, 160, 74), _r.uniform(0, 90, 74), _r.random(74))]


def eau(im, vue, t, devant, faible=1.):
    """Toute l'eau qu'il conduit, d'un côté ou de l'autre de lui."""
    fin = lambda a, b: doux((t - a) / (b - a)); monte = 1 + .55 * fin(30, 36)
    for lit, dep, lon, la, g in ((LIT_A, 10.4, 2.7, 2.9, 0), (LIT_B, 16.2, 2.9, 2.5, 3), (LIT_C, 30., 3.4, 3.3, 5), (LIT_D, 32.2, 3.4, 2.9, 8)):
        if dep <= t < ARRET: u = (t - dep) * (.62 if lit is LIT_A and t < 14 else 1) if lit is not LIT_A else (min(t, 14) - dep) * .62 + max(0, t - 14) * .9; C.ruban(im, vue, lit, max(0, u - lon), u, la * min(1, .5 + u / 3), t, g, devant)
    for i, (lit, dep, lo) in enumerate(BANC):
        if dep + .25 <= t < ARRET: C.poisson(im, vue, lit, t - dep, t, lo, i, devant=devant)


GP, GA, GR, GH, GZ = _gouttes(); GA[:, 1] = np.minimum(GA[:, 1], GZ * C.PENTE - 5)


def semees(im, vue, t):
    """Petites gouttes que l'eau perd en route."""
    if not 11 < t < ARRET + .6: return
    for n in range(int((t - 1.1) * 9), int(t * 9)):
        r = random.Random(n); t0 = n / 9; a = t - t0
        if not 11 < t0 < ARRET or a < 0: continue
        lit, dep = r.choice([(LIT_A, 10.4), (LIT_B, 16.2), (LIT_C, 30.), (LIT_D, 32.2)][:1 + (t0 > 18) + (t0 > 32) + (t0 > 34)]); u = (min(t0, 14) - dep) * .62 + max(0, t0 - 14) * .9 if lit is LIT_A else t0 - dep; p = lit(np.array([max(0, u - r.random() * 2)]))[0]; x, y = vue(p); y2 = y + (52 * a * a - 12 * a) * vue.e; ys = vue.y + vue.e * C.PENTE * p[2]
        if y2 < ys: C.goutte(im, x + r.uniform(-7, 7) * a, y2, 1 if vue.e < 1 else r.choice((1, 1, 2)), r.random() < .4)
        elif (a2 := a - math.sqrt(max(0, ys - y) / vue.e / 52)) < .45 and vue.e == 1: C.rond(im, x, ys, max(0, a2) / .45, 5)
    if BAL + .8 < t < ARRET:                                   # la baleine ruisselle
        for n in range(int((t - .9) * 34), int(t * 34)):
            r = random.Random(7000 + n); a = t - n / 34; p = lit_baleine(n / 34 - BAL - r.random() * 2.0)[0]; x, y = vue(p); y2 = y + (6 + 60 * a * a) * vue.e
            if a > 0 and n / 34 > BAL + .8 and y2 < vue.y - 8 * vue.e: C.goutte(im, x + r.uniform(-9, 9) * vue.e, y2, 1 if vue.e < 1 else r.choice((1, 1, 2)), r.random() < .5)


def ronds_de_depart(im, vue, t):
    """Là où l'eau quitte la mer, la surface s'ouvre en ronds."""
    for x, z, a, b in ((112, -26, 9.8, 13.4), (128, -34, 15.8, 19), (150, -36, 29.6, 33.4), (176, -50, 31.8, 35.4)):
        for n in range(int(a * 2.2), int(b * 2.2)):
            u = (t - n / 2.2) / 1.1
            if 0 <= u < 1: q = vue((x, 3, z)); C.rond(im, q[0], q[1], u, 15 * vue.e)
    for i, (lit, dep, lo) in enumerate(BANC):
        u = (t - dep - .1) / .8
        if 0 <= u < 1: q = vue(lit(np.array([0.]))[0]); C.rond(im, *q, u, 10 * vue.e)
    for d in (0, .3, .7, 1.2, 1.8, 2.5):
        u = (t - BAL - .1 - d) / 1.6
        if 0 <= u < 1: q = vue((194, 2, -60)); C.rond(im, *q, u, 46 * vue.e)
    if BAL < t < BAL + 1.7:                                    # la gerbe, quand elle perce la surface
        for n in range(80):
            r = random.Random(n); a = t - BAL - .15 - r.random() * .5
            if a > 0: x, y = vue((196 + r.uniform(-14, 14) + r.uniform(-34, 30) * a, -r.uniform(30, 92) * a + 74 * a * a, -58)); (y < vue.y - 14 * vue.e) and C.goutte(im, x, y, 1 if vue.e < 1 else r.choice((1, 2, 2)), r.random() < .5)


def oiseaux(im, t, l, hz):
    for x0, y0, ph, v in ((.60, .36, 0, 5.), (.66, .29, 1.7, 5.4)):
        x, y = int(l * x0 - v * t * .5 + 6 * math.sin(t * .3 + ph)) % l, int(hz * y0 + 4 * math.sin(t * .42 + ph)); b = math.sin(t * 7 + ph) if (t + ph * 2) % 7 < 1.6 else .55
        for e in (-1, 1):
            for j in range(1, 6): w = y - round(2.2 * b * math.sin(math.pi * j / 5.5)); (0 < x + e * j < l) and im.__setitem__((w, x + e * j), (84, 60, 98))
        im[y, x] = (84, 60, 98)


# ------------------------------------------------------------------ une image
def image(t, nom=None, sans_eau=False):
    nom = nom or [n for a, n in COUPES if a <= t][-1]; serre = nom == 'serre'; nom = 'pres' if serre else nom; soir = t >= 53; p, vue = plan(nom, soir), VUES[nom]; calme = doux((t - 44.6) / 1.6) * (1 - doux((t - 54) / 3)); tm = t - .8 * max(0, min(t, 54) - 46) if t > 46 else t
    im = p.fond(tm, calme); oiseaux(im, tm, p.l, p.hz); ronds_de_depart(im, vue, t); lueur = doux((t - 13) / 5) * (1 - doux((t - 54) / 2))
    if nom == 'dune':
        th = reduit(T.pose(**jeu(t)), .27); x, y = round(vue.x - T.PIED[0] * .27), round(vue.y - T.PIED[1] * .27) + 1; eau(im, vue, t, False); coller(im, T.au_soir(th, 1.2, .5), x, y); eau(im, vue, t, True); semees(im, vue, t); gouttes(im, vue, t)
        c = reduit(CANNE, .27); coller(im, c, round(vue.x - 26), round(vue.y - 62 * .27)); im = p.avant(im, t); ex = 62; ey = int(round(p.dune[ex])) + 2
        im[ey - 1:ey + 2, ex - 26:ex + 9] = D.SABLE[1]; e = ELO[1 if (t % 3.8) > 2.1 else 0]; v = e[..., 3] > 0; pied = np.nonzero(v.any(1))[0].max(); coller(im, meches(e, t), ex - 46, ey - pied); p.oyats(im, t, lambda q: q > ey + 1)
        if t > 60: goutte_elodie(im, t, ex, ey)
        return im
    # ombre et reflet : tout ce qui est debout se renverse dans le sable mouillé
    debout = np.zeros((*im.shape[:2], 4), np.uint8); a = T.au_soir(T.pose(**jeu(t)), 1., .55 * lueur); px, py = round(vue.x) - T.PIED[0], round(vue.y) - T.PIED[1] + 1; coller4(debout, a, px, py); cx = round(vue.x) - (74 if nom == 'large' else 92); cy = round(vue.y) - 62 + (8 if nom == 'large' else 6)
    ombre(im, debout, round(vue.y)); ombre_douce(im, cx + 42, cy + 62, 22)
    if not sans_eau: eau(im, vue, t, False)
    if BAL < t < ARRET and not sans_eau: baleine_et_mer(im, p, vue, t)
    reflet(im, p, round(vue.y), t); coller(im, FILET, cx + 40, cy + 11); coller(im, CANNE, cx, cy); im[cy + 61:cy + 63, cx + 38:cx + 47] = D.SABLE[2]
    coller(im, a, px, py); fy = round(vue.y); bord = p.rive + p.nappe * (1 - calme) * D.ressac(tm, np.arange(p.l))       # la nappe passe sur ses pieds
    for x in range(px + 34, px + 80):
        if bord[x] > fy - 1:
            im[fy - 1:fy + 1, x] = np.uint8(im[fy - 1:fy + 1, x] * .4 + D.MOUILLE[4] * .6)
            if a[-3:, x - px, 3].any() and x % 3: im[fy - 2, x] = D.ECUME[2]
    if not sans_eau: eau(im, vue, t, True); semees(im, vue, t)
    if serre: im = im[62:152, 74:234].copy(); suspendues(im, t); return im
    gouttes(im, vue, t)
    if nom == 'large': im = p.avant(im, t); y = int(p.dune[52]); poser_petit(im, ELODIE[int(t * 2.5) % 5 == 0], 48, y + 1)
    return im


def coller4(im, a, x, y): m = a[..., 3] > 0; im[y:y + a.shape[0], x:x + a.shape[1]][m] = a[m]


def ombre(im, deb, fy):
    """Ombre longue, vers nous et vers la gauche : le soleil est en face, à droite."""
    y, x = np.nonzero(deb[..., 3]); h = fy - y; X, Y = np.round(x - h * .42).astype(int), np.round(fy + h * .30).astype(int); k = (h > 0) & (X >= 0) & (Y < im.shape[0]); m = np.zeros(im.shape[:2], bool); m[Y[k], X[k]] = True; m[1:] |= m[:-1]; m[:fy] = False; im[m] = np.uint8(im[m] * (.70, .62, .74))
def ombre_douce(im, x, y, l):
    for j, q in ((-1, 5), (0, 0), (1, 4)): im[y + j, x - l + q:x + 10 - q] = np.uint8(im[y + j, x - l + q:x + 10 - q] * (.72, .64, .76))


def reflet(im, p, fy, t):
    """Le sable mouillé et la nappe renvoient les couleurs vives d'au-dessus, brisées en traits."""
    for y in range(max(int(p.rive.min()), p.hz + 4), im.shape[0]):
        k = p.mouille[y] | (p.eau[y] & (y > p.rive - 1)); s = 2 * fy - y
        if k.any() and y > fy: src = np.roll(im[s], round(1.4 * math.sin(y * 1.9 + t * 3))); im[y][k] = np.uint8(im[y][k] * .62 + src[k] * .38)


def baleine_et_mer(im, p, vue, t):
    """Elle n'existe qu'au-dessus de la surface."""
    ys = int(vue((0, 2, -60))[1]); garde = im[ys:].copy(); C.baleine(im, vue, lit_baleine, t - BAL, t); im[ys:] = np.where((t - BAL) < 5, garde, im[ys:])


def meches(e, t):
    """Ses cheveux et sa cape, côté gauche, suivent la brise."""
    o = e.copy(); f = float(D.souffle(t))
    for j in range(e.shape[0]):
        x = np.nonzero(e[j, :, 3])[0]
        if len(x) and 14 < x.min() < 46 and j < 52:
            d = round(f * 1.6 + .6 * math.sin(t * 5 - j * .5)); n = 7; a = x.min()
            if d < 0: o[j, a + d:a + n + d] = e[j, a:a + n]; o[j, a + n + d:a + n] = e[j, a + n - 1]
    return o


def suspendues(im, t):
    """Gros plan : l'eau arrêtée autour de lui. Une goutte se pose sur sa joue et descend."""
    for x, y, z in CHAMP:
        X, Y = x + .8 * math.sin(t * .6 + z * 30) - (t - 46.6) * (z - .3) * 1.1, y + 1.0 * math.sin(t * .5 + z * 50); r = 1 + (z > .45) + (z > .78) + (z > .9) + (z > .96)
        if 60 < X < 84 and 40 < Y < 70: continue                # le visage reste dégagé
        C.goutte(im, X, Y, r, math.sin(t * 1.5 + z * 70) > .2)
    # la joue : sous l'œil gauche du visage, de haut en bas
    jx, jy = JOUE; a = t - 49.2
    if a > 0:
        if a < 1.2: q = doux(a / 1.2); C.goutte(im, mel(jx - 30, jx, q), mel(jy - 24, jy, q), 2, True)
        else:
            b = min(1, max(0, (a - 1.7) / 2.0)); d = b * b * 5; y = int(jy + d); x = jx - (b > .75)
            for j in range(int(jy), y): im[j, x] = np.uint8(im[j, x] * .6 + np.array((255, 232, 206)) * .4)
            im[y:y + 2, x] = (214, 246, 240); im[y, x] = (255, 255, 240)
JOUE = (70, 58)


def goutte_elodie(im, t, ex, ey):
    """Une seule goutte a dérivé jusqu'à la dune. Elle flotte devant Elodie, puis se pose sur un brin d'herbe."""
    a = (t - 60.4) / 4.2; b = min(1, max(0, a))
    if a > 0:
        q = doux(b); x, y = mel(ex + 92, ex + 13, q) , mel(ey - 66, ey - 29, q) + 4 * math.sin(b * 6) * (1 - b); y += .8 * math.sin(t * 1.6) * (a > 1); C.goutte(im, x, y, 3, True)
        if int(t * 2) % 3 == 0: x, y = int(x) + 1, int(y) + 1; im[y - 3, x] = im[y + 3, x] = im[y, x - 3] = im[y, x + 3] = (255, 240, 190)


def finale(im, t):
    """Rend l'image agrandie en 960x540, avec l'ouverture et la fermeture au noir."""
    s = 0 if t < 60 else .5 if t < 66 else 1.; im = im if not s else np.uint8(im * (1 - s * np.array((.13, .22, .12)) * (1 - (im.min(2, keepdims=True) / 255.) ** 2)))         # le jour baisse d'un cran à chaque retour
    k = 540 // im.shape[0]; im = im.repeat(k, 0).repeat(k, 1); f = min(1, t / 1.6, max(0, (FIN - .3 - t) / 2.4)); return im if f >= 1 else np.uint8(im * f)


if __name__ == '__main__':
    ou = sys.argv[1]
    if ou.endswith('.png'):
        I = [finale(image(float(q)), max(3, min(71, float(q)))) for q in sys.argv[2:]]; c = 2; I += [np.zeros_like(I[0])] * (-len(I) % c); Image.fromarray(np.concatenate([np.concatenate(I[i:i + c], 1) for i in range(0, len(I), c)], 0)).save(ou)
    else:
        from multiprocessing import Pool
        ips = int(sys.argv[2]) if len(sys.argv) > 2 else IPS; f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(ips), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '60', '-movflags', '+faststart', ou], stdin=subprocess.PIPE)
        def une(i): return finale(image(i / ips), i / ips).tobytes()
        with Pool() as P:
            for b in P.imap(une, range(int(FIN * ips)), 8): f.stdin.write(b)
        f.stdin.close(); f.wait()
