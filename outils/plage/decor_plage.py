"""La plage de l'Anse-aux-Mouettes au soleil couchant : ciel, mer, vagues, sable mouillé qui reflète, dune et herbes au vent.
Tout est calculé à l'instant t (en secondes), pour n'importe quel cadrage (classe Plan). Règles de paysage : GUIDE-LIEUX.md section 12, vallée validée par Théo (outils/moteur/essai_vallee.py).
Demande numpy, scipy, Pillow."""
import math, os, random, sys
import numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, '..', 'moteur'))
import essai_vallee as V, nature as N, mouvement as M
rvb = V.rvb; TABLE = V.table('dore')
CIEL = rvb(V.HEURES['dore']['ciel']); NUAGE = rvb(V.HEURES['dore']['nuage'])
MER = rvb('2b3f66 35557a 4a6c8c 71809c a58c9e d09a94 eeb68c fbd494 fff3c4')
SABLE = rvb('5c4052 855a5c ad7a62 cc986e e4b680 f4d29a fde8b8')
MOUILLE = rvb('54486a 6e5876 916c80 b58688 d8a48c f0c496')
ECUME = rvb('c9a6b0 f3d8c8 fffbea')
doux = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))


def souffle(t, x=0.):
    """Brise du large : elle vient de la mer (de la droite), par bouffées de 7 secondes. Négatif = pousse vers la gauche."""
    q = (t + x / 160.) * math.tau
    return -(.38 + .34 * np.sin(q / 7.) + .18 * np.sin(q / 2.9 + 1.) + .08 * np.sin(q / 1.3))


def ressac(t, x=0.):
    """Avancée de la nappe d'eau sur le sable, 0 à 1 : elle monte vite, hésite, redescend lentement. Une vague toutes les 6 secondes."""
    p = np.mod(t / 6. + .06 * np.sin(np.asarray(x) / 47.) + .03 * np.sin(np.asarray(x) / 19. + 2), 1.)
    return np.where(p < .34, np.sin(np.minimum(1, p / .34) * math.pi / 2) ** 1.4, np.cos(np.clip((p - .34) / .66, 0, 1) * math.pi / 2) ** 1.6)


class Plan:
    """l, h : taille ; hz : horizon ; soleil : (x, y) ; rive : hauteur du bord de l'eau pour chaque x ; nappe : course du ressac en pixels ;
    dune : hauteur de la crête pour chaque x (ou None) ; cap : (x0, x1, haut) des falaises au loin."""
    def __init__(s, l, h, hz, soleil, rive, nappe=14, dune=None, caps=(), nuages=(), graine=1, touffes=60, ech=1., creux=0.):
        s.creux = creux
        s.l, s.h, s.hz, s.sx, s.sy, s.nappe, s.ech = l, h, hz, *soleil, nappe, ech
        s.yy, s.xx = np.mgrid[0:h, 0:l]; x = np.arange(l); s.rive = np.array([rive(i) for i in x], float); s.dune = None if dune is None else np.array([dune(i) for i in x], float) + .8 * N.bruit(1, l, 5, 9)[0]
        s.gr = N.bruit(h, l, graine, 16, 3); s.fin = N.bruit(h, l, graine + 1, 5, 1.); s.caps = caps; s.ciel0 = s._ciel(); s.nuees = s._nuages(nuages); s.r = random.Random(graine)
        s.herbes = s._herbes(touffes); s.sol = s._sable(); s.etincelle = np.random.default_rng(3).random((h, l)); s.z = 1. / np.maximum(1.5, s.yy - hz + 1.5)

    # ---------- ciel ----------
    def _ciel(s):
        onde = N.bruit(s.h, s.l, 3, 60, 2.2); k = s.l / 480
        v = 7.0 * np.clip(s.yy / s.hz, 0, 1) ** 1.2 + 1.8 * (s.xx / s.l - .5) + 3.6 * np.exp(-np.hypot((s.xx - s.sx) / (115 * k), (s.yy - s.sy) / (60 * k)) ** 1.3) + .22 * onde
        im = CIEL[np.clip(np.floor(v + .8), 0, 11).astype(int)].copy(); r = 15 * k ** .5; d = np.hypot(s.xx - s.sx, s.yy - s.sy); im[d < r + 2] = CIEL[11]; im[d < r] = (255, 253, 236); return im

    def _nuages(s, liste):
        W = 2 * s.l; im = np.zeros((s.hz + 4, W, 4), np.uint8); r = random.Random(12)
        def coller(A, x, y):
            for j in range(A.shape[0]):
                if 0 <= y + j < s.hz: k = np.nonzero(A[j])[0]; im[y + j, (x + k) % W, :3] = NUAGE[A[j, k]]; im[y + j, (x + k) % W, 3] = 255
        for _ in range(26):
            x, y, n = r.randrange(W), r.randint(int(s.hz * .66), s.hz - 5), r.randint(20, 90)
            for j in range(r.choice((1, 2, 2))): a = x + r.randint(0, 12); im[y + j, np.arange(a, a + max(6, n - 12 * j)) % W] = [*NUAGE[3 + (j == 0)], 255]
        for x, y, l, h, g in liste: coller(V.cumulus(l, h, g), x, y - h)
        return im

    # ---------- sable ----------
    def _sable(s):
        v = 3.1 + .55 * s.gr + .30 * s.fin + .9 * np.clip((s.yy - s.rive[None] - 14) / 60, -.5, 1); im = SABLE[N.taches(v, (1.5, 2.4, 3.3, 4.3), 10) + 1]; r = random.Random(8)
        for _ in range(int(s.l * s.h / 900)):                    # petits coquillages et grains sombres, loin de l'eau
            x, y = r.randrange(2, s.l - 2), r.randrange(s.hz, s.h - 1)
            if y > s.rive[x] + s.nappe + 6: im[y, x:x + r.choice((1, 2))] = r.choice((SABLE[1], SABLE[6], (240, 226, 220)))
        return im

    def _herbes(s, n):
        """Oyats : longues touffes pâles, plus grandes vers nous."""
        H = []
        if s.dune is None: return H
        r = random.Random(21)
        for _ in range(n * 6):
            if len(H) >= n: break
            x = r.randrange(-4, s.l + 4); c = s.dune[min(s.l - 1, max(0, x))]
            if c > s.h - 3: continue
            y = int(c + abs(r.gauss(0, .3)) * (s.h - c)) + 1
            if y > s.h + 14 or getattr(s, 'vide', None) and abs(x - s.vide) < 16: continue
            g = max(4, round((5 + 11 * (y - s.hz) / (s.h - s.hz)) * r.uniform(.7, 1.3) * s.ech)); H.append((y, x, N.touffe(V.P, g, r.randrange(999), r.choice(('ble', 'ble', 'herbe')), 3, r.randint(6, 10)), .2 * g))
        return sorted(H, key=lambda q: q[0])

    # ---------- une image ----------
    def fond(s, t, calme=0.):
        """Ciel, mer, plage à l'instant t. calme : 0 = mer vivante, 1 = la mer retient son souffle. Garde s.mouille et s.eau (masques) pour les reflets."""
        im = s.ciel0.copy(); d = int(t * .9); b = np.roll(s.nuees, d, 1)[:, :s.l]; k = b[..., 3] > 0; im[:b.shape[0]][k] = b[..., :3][k]
        yy, xx, z = s.yy, s.xx, s.z; prof = np.clip((yy - s.hz) / np.maximum(1, s.rive[None] - s.hz), 0, 1.3)
        # la houle : trois trains de vagues en perspective, de plus en plus larges vers nous
        X, Z = (xx - s.l / 2) * z * 9 * s.ech ** .5, 60 * np.log(np.maximum(1.5, yy - s.hz + 1.5)); a = 1 - .55 * calme
        hou = np.sin(.62 * Z + 1.5 * np.sin(X * .7 + .3 * t) + .85 * t) + .7 * np.sin(1.13 * Z - X * 1.1 + 1.25 * t + 1) + .5 * np.sin(1.9 * Z + X * 2.3 + 1.7 * t); hou *= a
        ton = 6.2 - 5.2 * prof ** .55 + .62 * hou * np.clip(prof * 5, .25, 1) + 1.5 * np.exp(-((xx - s.sx) / (26 + 60 * prof)) ** 2) * (1 - .4 * prof)
        mer = MER[np.clip(np.round(ton), 0, 7).astype(int)]
        # le chemin de soleil : des traits couchés qui s'allument et s'éteignent
        cli = np.sin(2.6 * Z + 2.2 * np.sin(xx / (3 + 8 * prof) + s.etincelle[:, :1] * 40) + 2.4 * t * a + 9 * s.etincelle[:, :1]); larg = (7 + 34 * prof) * (s.l / 480) ** .5
        mer[cli > .15 + 1.5 * (np.abs(xx - s.sx + 3 * np.sin(yy * .9)) / larg) ** 1.4] = MER[8]
        # la vague qui vient se rouler sur le bord
        nap = s.nappe * (1 - calme) * ressac(t, np.arange(s.l)); bord = s.rive + nap; dist = s.rive[None] - yy
        for dec in (0., .5):
            p = np.mod(t / 6. + .06 * np.sin(xx / 47.) + dec * .5 - .02, .5) / .5; loin_ = (1 - p) * np.minimum(30, .42 * (s.rive - s.hz)) + 1; m = np.abs(dist - loin_); f = np.sin(xx / 5. + 3 * np.sin(xx / 23.) + t * 1.2) * .5 + s.fin * .5; haut = (.6 + 1.6 * p) * (1 - calme)
            mer[(dist - loin_ < 0) & (dist - loin_ > -3.2 * haut)] = MER[1]; cr = (m < haut * .62) & (f > .75 - 1.3 * p); mer[cr] = ECUME[1]; mer[cr & (p > .4)] = ECUME[2]
        k = (yy >= s.hz) & (yy < bord[None]); im[yy >= s.hz] = s.sol[yy >= s.hz]
        # sable mouillé : il garde le ciel un moment après l'eau
        reste = s.nappe * (1.05 - .25 * np.mod(t / 6. - .34, 1.)); s.mouille = (yy >= s.rive[None]) & (yy < s.rive[None] + reste + 2 + .8 * s.gr); q = 3.1 - 2.2 * (yy - s.rive[None]) / (s.nappe + 4) + .45 * s.gr + 1.5 * np.exp(-((xx - s.sx) / 40) ** 2)
        im[s.mouille] = MOUILLE[np.clip(np.round(q), 0, 5).astype(int)][s.mouille]
        im[k] = mer[k]; nappe = k & (yy >= s.rive[None] - 1); s.eau = k          # la nappe, mince : on devine le sable dessous
        im[nappe] = np.uint8(im[nappe] * .45 + MOUILLE[4] * .55); den = bord[None] - yy; dent = .9 * np.sin(xx / 3.1 + 2 * np.sin(xx / 13.)) + .6 * s.fin
        if calme < 1: im[nappe & (den < 2.0 + .7 * dent)] = ECUME[2]; im[nappe & (np.abs(den - 5 - 1.5 * dent) < .6)] = ECUME[1]; im[nappe & (np.abs(den - 9.5 - 2.4 * dent) < .5) & (s.fin > -.2)] = ECUME[0]
        for c in s.caps: s._cap(im, *c)
        return im

    def _cap(s, im, x0, x1, haut, village):
        """Bras de la crique, au loin, dans l'air doré ; les premières fenêtres du village sont allumées."""
        r = random.Random(x0 + 7); x = np.arange(max(0, x0), min(s.l, x1)); u = (x - x0) / (x1 - x0); u = u if village >= 0 else 1 - u
        y = haut * np.clip((1 - u) * 1.5, 0, 1) ** .7 * (.86 + .10 * np.sin(x / 9.) + .06 * np.sin(x / 3.7)); C = rvb('8a6284 a4738a c08a8e dba690')
        for i, a in zip(x, y):
            a = int(round(a)); im[s.hz - a:s.hz + 1, i] = C[1]
            if a > 3: im[s.hz - a:s.hz - a + 2, i] = C[2]; im[s.hz - a + 2:s.hz, i][::3] = C[0 if (i // 4) % 3 else 1]
            im[s.hz, i] = MER[6]
        if village > 0:
            for q in range(village):
                i = int(x0 + (x1 - x0) * (.10 + .62 * (q + r.random() * .5) / village)); a = y[min(len(y) - 1, max(0, i - x[0] + 2))] if len(y) else 0; b = s.hz - int(a * r.uniform(.72, 1.02)); g = r.choice((4, 5, 6))
                if i < 0 or i > s.l - 8 or a < 6: continue
                im[b - 3:b + 1, i:i + g] = (236, 200, 176); im[b - 3:b + 1, i:i + 1] = (190, 146, 150); im[b - 5:b - 3, i:i + g] = (168, 92, 92); im[b - 1, i + 2] = (255, 240, 170)

    def avant(s, im, t):
        """La dune et ses oyats, devant."""
        if s.dune is None: return im
        c = s.dune[None]; k = s.yy >= np.round(c); pente = np.gradient(V.nd.gaussian_filter1d(s.dune, 5)); v = 2.6 + .5 * s.gr - np.clip(1.3 * pente[None], -1, .9) + .8 * np.exp(-(s.yy - c) / 5) - .012 * (s.yy - c) + s.creux + .08 * np.sin((s.yy - c) * .8 + 1.6 * np.sin(s.xx / 21.) + 2 * s.gr)
        im[k] = SABLE[np.clip(np.round(v), 0, 6).astype(int)][k]; im[k & (s.yy < c + 1)] = SABLE[5]; return s.oyats(im, t, lambda y: True)

    def oyats(s, im, t, choix):
        for y, x, sp, sou in s.herbes:
            if not choix(y): continue
            z, g = M.plier(sp.a, sou * 3.4 * float(souffle(t - .02 * sp.a.shape[0], x))); h, l = z.shape; x0, y0 = x - sp.ox - g, y - sp.oy; a, b, c, d = max(0, x0), max(0, y0), min(s.l, x0 + l), min(s.h, y0 + h)
            if a < c and b < d: q = z[b - y0:d - y0, a - x0:c - x0]; m = q > 0; im[b:d, a:c][m] = TABLE[q[m]]
        return im
