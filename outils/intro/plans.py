"""Introduction du jeu, 2/4 : les paysages des royaumes. Chaque plan est une fonction qui prépare ses couches et rend image(t), t en secondes depuis le début du plan."""
from base import *
sys.path.insert(0, os.path.join(ICI, '..', 'plage'))
import decor_plage as D
PLANS = {}
def plan(f): PLANS[f.__name__] = f; return f


def herbes(y, n, graine, mat='herbe', ton=3, haut=(6, 16), fleurs=0.):
    """Touffes d'un premier plan, avec leur souplesse."""
    r = random.Random(graine); S = []
    for _ in range(n):
        x = r.randrange(LARGE)
        if y[x] > H + 4: continue
        b = r.randint(int(y[x]) + 1, H + 8); k = (b - y.min()) / (H - y.min() + 8); h = max(4, round(haut[0] + (haut[1] - haut[0]) * k * r.uniform(.7, 1.2)))
        S.append((b, x, N.fleur(P, h, r.randrange(999), 4, ('vitre', 3)) if r.random() < fleurs else N.touffe(P, h, r.randrange(999), mat, ton), .17 * h))
    return sorted(S, key=lambda q: q[0])


def poser_herbes(im, S, T, cam, t, force=1., v=1.):
    for b, x, s, sou in S:
        X = x - int(round(v * cam))
        if -30 < X < W + 30: z, g = M.plier(s.a, sou * force * (.5 * math.sin(t * 2.1 - x * .035) + .3 * math.sin(t * 3.7 - x * .06) + .35)); coller(im, T[z], X - s.ox - g, b - s.oy, z > 0)


def butte(y, mat='herbe', graine=91, base=2.1, sombre=0.):
    """Premier plan sombre, d'où l'on regarde."""
    im = np.zeros((H, LARGE), C.INDICE); yy = np.mgrid[0:H, 0:LARGE][0]; v = base + .5 * N.bruit(H, LARGE, graine, 20, 5) + .9 * np.clip(1 - (yy - y) / 12, 0, 1) - sombre - .9 * np.clip((yy - y - 26) / 24, 0, 1); m = yy >= np.round(y)
    im[m] = P.tons(mat, N.taches(v, (1.2, 2.0, 2.9), 20) + 1)[m]; return im


X_ = np.arange(LARGE)
onde = lambda g, e, a: a * N.bruit(1, LARGE, g, e)[0]


# ---------- Salvène : le nord, granit, phare, mer ----------
@plan
def salvene():
    h = 'aube'; T = table(h); D.CIEL, D.NUAGE, D.TABLE = rvb(V.HEURES[h]['ciel']), rvb(V.HEURES[h]['nuage']), T; D.MER = rvb('34486e 42608a 587ca0 7898b2 98aac0 bcbccc dccdd2 f6dcd2 fff8ea'); hz = 118
    p = D.Plan(LARGE, H, hz, (236, 88), lambda x: H + 40, 0, nuages=((60, 100, 110, 30, 34), (330, 84, 160, 44, 48), (560, 104, 90, 22, 25), (760, 76, 150, 40, 41), (980, 96, 100, 26, 23)))
    il = np.zeros((H, LARGE), C.INDICE); yy, xx = np.mgrid[0:H, 0:LARGE]                                  # l'îlot du phare
    cr = 196 - 64 * np.exp(-(np.abs(X_ - 400) / 62.) ** 2.6) - 20 * np.exp(-((X_ - 470) / 34.) ** 2) - 12 * np.exp(-((X_ - 318) / 22.) ** 2) + onde(5, 3, 2.) + onde(6, 9, 2.5)
    MA = ((420, 24, 11), (344, 15, 8))                          # les deux maisons : chacune a sa terrasse, plus large qu'elle
    for x, l, _ in MA: cr = np.minimum(cr, cr[x:x + l].min() + 1.15 * np.maximum(0, np.maximum(x - 5 - X_, X_ - x - l - 4)) ** 1.08)
    m = (yy >= cr[None]) & (yy < 190 + 3 * np.sin(xx / 7.))
    relief = nd.gaussian_filter(np.random.default_rng(4).normal(size=(H, LARGE)), (7, 3.4)); relief /= relief.std(); g = np.gradient(relief, axis=1); g /= g.std(); il[m] = P.tons('granit', N.taches(2.6 - .75 * g + .5 * np.sin(yy * .55 + xx * .06) - .012 * (xx - 400) - .02 * (yy - 140), (1, 1.9, 2.9, 3.9), 9) + 0)[m]
    la = m & (yy < cr[None] + 4 + 2 * np.sin(xx / 5.)) & (yy < 168); il[la] = P.tons('pre', 2 + (yy < cr[None] + 1.5) * 2)[la]
    px, py, bh = 396, int(cr[396]) + 2, 66                                                                  # le phare : blanc à bandes rouges, lanterne
    for j in range(bh):
        w = 8.5 - 3.3 * j / bh; a = py - j; x0, x1 = int(round(px - w)), int(round(px + w)); mat = 'toit' if (j // 13) % 2 == 1 else 'blanc'; u = (np.arange(x0, x1 + 1) - px) / w; il[a, x0:x1 + 1] = P.tons(mat, np.where(u < -.35, 4, np.where(u < .45, 3, 2 - (u > .8))))
    a = py - bh; il[a - 1:a + 1, px - 8:px + 9] = P.i('granit', 1); il[a - 10:a - 1, px - 4:px + 5] = P.i('vitre', 3); il[a - 10:a - 1, [px - 4, px, px + 4]] = P.i('granit', 1)
    for j in range(6): w = 6 - j; il[a - 11 - j, px - w:px + w + 1] = P.i('toit', 2 + (j < 2))
    il[a - 20:a - 16, px] = P.i('granit', 0); il[py - 8:py, px - 2:px + 2] = P.i('granit', 1); il[py - 34:py - 30, px - 1:px + 1] = P.i('vitre', 2)
    for x, l, q in MA: V.maison(il, x, int(cr[x + l // 2]) + 2, l, q, 0)
    loin_ = np.zeros((H, LARGE), C.INDICE); y2 = hz - 20 * np.exp(-((X_ - 40) / 90.) ** 2) - 9 * np.exp(-((X_ - 600) / 60.) ** 2) + onde(8, 6, 1.6) + 4; k = (yy >= y2[None]) & (yy < hz + 2); loin_[k] = P.tons(V.loin('granit', .55), 3 - (yy > y2[None] + 5))[k]
    y3 = 236 - 26 * np.exp(-((X_ - 20) / 110.) ** 2) + onde(12, 14, 3) + 22 * np.clip((X_ - 230) / 120., 0, 2); av = butte(y3, 'herbe', 17, 2.3); S = herbes(y3, 150, 3, 'herbe', 3, (6, 15), .3)
    lx, ly = px, a - 6
    def bateau(im, x, y, t, s):
        x, y = int(x), int(y + .8 * math.sin(t * 1.4 + s)); c = rvb('4a3040 6c4850 f4e6d4 d8bcb4 a8485a')
        for j in range(3): im[y + j, max(0, x - 8 + j):x + 9 - j] = c[int(j > 0)]
        im[y - 20:y, x - 1] = c[0]
        for j in range(16): im[y - 18 + j, x:x + 2 + int(j * .62)] = c[2]; im[y - 16 + j, x - 2 - int(j * .36):x - 2] = c[3]
        for j in range(1, 7): im[y + 2 + j, x - 5 + int(2 * math.sin(j * 2 + t * 3)):x + 5 + int(2 * math.sin(j * 2 + t * 3))] = np.uint8(im[y + 2 + j, x - 5 + int(2 * math.sin(j * 2 + t * 3)):x + 5 + int(2 * math.sin(j * 2 + t * 3))] * .55 + np.array(c[2]) * .30)
    def image(t):
        cam = 30 + 11 * t; mer = p.fond(t + 3); im = mer[:, 10 + int(cam * .25):10 + int(cam * .25) + W].copy(); coller(im, T[loin_], -int(cam * .35), 0, loin_ > 0)
        bateau(im, 92 + 4.5 * t - cam * .1, 158, t, 0); bateau(im, 190 - 2.5 * t, 134, t, 2)
        c = int(round(cam * .6)); coller(im, T[il], -c, 0, il > 0)
        for i in range(W):                                     # ressac blanc au pied de l'îlot
            q = i + c
            if q < LARGE and cr[q] < 184: y = int(189 + 3 * math.sin(q / 7.) + 1.3 * math.sin(t * 1.3 + q * .2)); im[y:y + 2, i] = (255, 248, 238); im[y + 3 + int(1.5 * math.sin(t + q * .33)), i] = (216, 214, 226)
        f = .5 + .5 * math.sin(t * 1.5)                         # la lampe tourne
        yy2, xx2 = np.mgrid[0:H, 0:W]; dx, dy = xx2 - (lx - c), yy2 - ly; r = np.hypot(dx, dy); k = (np.abs(dy - dx * .05) < 2 + np.abs(dx) * .09) & (r < 180) & (r > 5); g = (.34 * (1 - r / 180) * f)[..., None]; im[k] = np.uint8(im[k] * (1 - g[k]) + np.array((255, 246, 206)) * g[k])
        coller(im, T[av], -int(cam), 0, av > 0); poser_herbes(im, S, T, cam, t, 1.5)
        for q, (x, y, s) in enumerate(((300, 52, 1), (322, 62, 1), (346, 46, 1))): vol_blanc(im, t + q * .5, x - 9 * t + 3 * q, y + 3 * math.sin(t + q))
        vol(im, t, -20 + 74 * t, 118 - 9 * t + 12 * math.sin(t * 1.1)); return im
    return image


def vol_blanc(im, t, x, y):
    """Mouette au loin."""
    a = (0, 1, 2, 1)[int(t * 5) % 4]; x, y = int(x), int(y)
    for s in (-1, 1):
        for j in range(1, 5):
            Y = y + (-j if a == 0 and j < 3 else -2 if a == 0 else j // 2 if a == 2 else 0)
            if 0 <= Y < H and 0 <= x + s * j < W: im[Y, x + s * j] = (255, 252, 246) if j < 4 else (120, 120, 150)


# ---------- Lumen : la cité blanche sur les plaines de craie ----------
@plan
def lumen():
    h = 'jour'; T = table(h); hz = 138; sky = ciel(h, hz, (470, 60)); nu = nuees(h, hz, ((30, 92, 190, 52, 34), (380, 66, 150, 40, 41), (640, 98, 170, 46, 48), (900, 60, 130, 34, 21), (250, 112, 80, 18, 22), (820, 116, 100, 20, 25)))
    yy, xx = np.mgrid[0:H, 0:LARGE]; c1 = np.zeros((H, LARGE), C.INDICE); V.colline(c1, 130 + onde(3, 40, 4), .6, 5, 'craie', 3.3); c1[200:] = 0
    V.HORIZON = hz; pl = np.zeros((H, LARGE), C.INDICE); n, bord, VV, z = V.champs(yy, xx, 1, 15)
    for y0, y1, d in ((hz, 148, .5), (148, 160, .36), (160, 178, .24), (178, 206, .12), (206, H, .03)):
        q = (yy >= y0) & (yy < y1)
        for m, ks, t in (('craie', range(0, 50), 4), ('ble', range(50, 74), 4), ('pre', range(74, 97), 4)): k = q & np.isin(n, ks); pl[k] = P.tons(V.loin(m, d), t - (np.sin(VV * 2.6) > .5) * (m != 'craie') * (z < 22))[k]
        k = q & (bord < .04) & (yy > 156); pl[k] = P.i(V.loin('bois', d), 3)
    ch = N.trace([(330, 150, 1), (352, 160, 2), (318, 174, 4), (372, 196, 8), (330, 232, 15), (290, 280, 26)]); u, v = N.repere(ch, H, LARGE); k = (np.abs(v) < 1) & (yy > 150); pl[k] = P.tons(V.loin('craie', .05), 5 - (np.abs(v) > .7))[k]
    ci = np.zeros((H, LARGE), C.INDICE); r = random.Random(6); bx = 340; d = .10; bl, og = V.loin('blanc', d), V.loin('or', d)        # la cité : remparts, maisons en gradins, tours à toits d'or
    def tour(x, y, l, ht, dome=False, fl=True):
        ci[y - ht:y, x:x + l] = P.i(bl, 4); ci[y - ht:y, x:x + max(1, l // 4)] = P.i(bl, 2); ci[y - ht:y, x + l - max(1, l // 3):x + l] = P.i(bl, 5); ci[y - ht, x - 1:x + l + 1] = P.i(bl, 2)
        for j in range(5, ht - 2, 7):
            for q in range(x + 2, x + l - 2, 4): ci[y - ht + j:y - ht + j + 3, q] = P.i(bl, 1)
        t = l if dome else int(l * 1.5)
        for j in range(t):
            w = l / 2 * (math.sqrt(max(0, 1 - (j / t) ** 2)) if dome else 1 - j / t) + .6; a, b = int(round(x + l / 2 - w)), int(round(x + l / 2 + w)); ci[y - ht - 1 - j, a:b] = P.i(og, 2); ci[y - ht - 1 - j, a + (b - a) // 2:b] = P.i(og, 4)
        if fl: ci[y - ht - t - 4:y - ht - t, x + l // 2] = P.i(og, 1)
    for x, y, l, ht, dm in ((-6, 128, 18, 62, 0), (-34, 130, 12, 40, 0), (26, 130, 13, 46, 0), (-62, 134, 11, 28, 1), (50, 134, 14, 30, 1), (8, 132, 24, 34, 1)): tour(bx + x, y, l, ht, dm)
    for rg, (y, e) in enumerate(((134, 62), (141, 84), (148, 104))):
        x = bx - e
        while x < bx + e:
            l, ht = r.randint(9, 15), r.randint(6, 10); ci[y - ht:y + 4, x:x + l] = P.i(bl, 3); ci[y - ht:y + 4, x + l - 4:x + l] = P.i(bl, 5); q = r.choice((og, og, V.loin('toit', .25)))
            for j in range(5): ci[y - ht - 1 - j, x - 1 + j:x + l + 1 - j] = P.i(q, 2); ci[y - ht - 1 - j, x + l - 4:x + l + 1 - j] = P.i(q, 4)
            ci[y - ht + 3:y - ht + 5, x + 3] = P.i(bl, 0); x += l - r.randint(0, 2)
    ci[146:158, bx - 116:bx + 117] = P.i(bl, 3); ci[146, bx - 116:bx + 117] = P.i(bl, 5); ci[157, bx - 116:bx + 117] = P.i(bl, 1); ci[143:146, bx - 116:bx + 117:4] = P.i(bl, 4); ci[143:146, bx - 115:bx + 117:4] = P.i(bl, 4)
    for q in range(-112, 117, 38): tour(bx + q - 4, 158, 9, 18, 0, False)
    ci[149:158, bx - 5:bx + 5] = P.i(bl, 0)
    for x in list(range(18, 210, 11)) + list(range(470, 610, 12)):          # cyprès et vergers
        y = 168 + (x * 7) % 13; s = N.feuillage(P, 5, 15, x, V.loin('sapin', .12), 0, boule=3.0); N.poser(pl, s.a, x - s.ox, y - s.oy)
    for x in range(20, 620, 26):
        y = 206 + (x * 5) % 17
        if abs(x - 340) > 50: V.bosquet(pl, x, y, 1, 13, .06, r)
    y3 = 238 + onde(33, 30, 4) - 20 * np.exp(-((X_ - 590) / 90.) ** 2); av = butte(y3, 'herbe', 23, 2.6); S = herbes(y3, 200, 8, 'ble', 4, (9, 24), .12)
    def image(t):
        cam = 20 + 12 * t; im = sky[:, 40:40 + W].copy(); defile(im, nu, 30 + 3 * t + cam * .05)
        for a, v in ((c1, .12), (pl, .38), (ci, .38)): coller(im, T[a], -int(round(cam * v)) - 20, 0, a > 0)
        for q in range(7): x = 250 + 17 * q + 5 * math.sin(q * 3) + 3 * t; y = 60 + (q * 13) % 22 + 2 * math.sin(t * 2 + q); vol_blanc(im, t * 1.3 + q * .31, x, y)
        coller(im, T[av], -int(cam), 0, av > 0); poser_herbes(im, S, T, cam, t, 1.4); vol(im, t, -20 + 72 * t, 190 - 60 * doux(t / 5) + 8 * math.sin(t * 1.3)); return im
    return image


def sapin(im, x, y, h, d):
    n = V.loin('sapin', d)
    for j in range(h):
        w = (j % 4) * .5 + j * .30
        if 0 <= y - h + j < im.shape[0]:
            for i in range(-int(w), int(w) + 1):
                if 0 <= x + i < im.shape[1]: im[y - h + j, x + i] = P.i(n, 2 + (i > 0) + (i > w * .5))


# ---------- Erigne : la vallée validée par Théo (moteur), montagnes et forêt ----------
@plan
def erigne():
    import importlib.util
    sp = importlib.util.spec_from_file_location('vallee', os.path.join(ICI, '..', 'moteur', 'essai_vallee.py')); A = importlib.util.module_from_spec(sp); sp.loader.exec_module(A)
    I = A.images(); T = A.table('jour'); B = Table('jour'); mo = monts(150, 132, 211, .20, (30, 54), .42, bas=158)[:, :560]; mo2 = monts(152, 74, 33, .38, (18, 40), .36, bas=158)[:, :560]; r = random.Random(4)
    fo = np.zeros((308, 560), C.INDICE); fo[24:182] = np.where(mo > 0, mo, mo2)[0:158]; lim = np.zeros((308, 560), bool)
    for q in range(620): x = r.randrange(560); y = 133 + int(4 * math.sin(x * .03)) + r.randint(-9, 6); g = r.randint(9, 16); sapin(fo, x, y + 6, g, .12 if y > 133 else .22)
    masque = np.isin(I[0], [i for n, q in A.P.rang.items() if n.startswith(('mont', 'bois~0.58')) for i in range(1 + 6 * q, 7 + 6 * q)]) & (np.mgrid[0:308, 0:560][0] < 142)
    sky = A.ciel('jour'); nu = A.nuages('jour')
    def image(t):
        k = I[int(t * 8) % len(I)]; f = sky.copy(); b = np.roll(nu, -int(t * 4), 1)[:, :560]; m = b[..., 3] > 0; f[m] = b[..., :3][m]; f[k > 0] = T[k[k > 0]]; f[masque] = sky[masque]; m = masque & (b[..., 3] > 0); f[m] = b[..., :3][m]; m = (fo > 0) & (masque | ((k == 0) & (np.arange(308)[:, None] < 140))); f[m] = B[fo[m]]; x = int(round(6 + 64 * doux(t / 7.2) * .98 + 0)); im = f[24:294, x:x + W].copy()
        vol(im, t, -24 + 70 * t, 70 + 52 * math.sin(t * .62) + 8 * math.sin(t * 1.9)); return im
    return image


# ---------- Ardance : le Mont Ardent, la ville des forges, le forgeron et la souffleuse de verre ----------
def membre(im, a, b, e0, e1, c, clair=None, cote=1):
    """Un membre ou un outil, de a à b ; clair : liseré du côté du feu."""
    a, b = np.array(a, float), np.array(b, float); m_ = int(max(e0, e1)) + 2; x0, y0 = np.maximum(0, np.minimum(a, b).astype(int) - m_); x1, y1 = np.minimum((im.shape[1], im.shape[0]), np.maximum(a, b).astype(int) + m_ + 1)
    if x0 >= x1 or y0 >= y1: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; d = b - a; u = np.clip(((xx - a[0]) * d[0] + (yy - a[1]) * d[1]) / max(1e-6, d @ d), 0, 1); k = np.hypot(xx - a[0] - u * d[0], yy - a[1] - u * d[1]) <= e0 + (e1 - e0) * u; z = im[y0:y1, x0:x1]; z[k] = c
    if clair is not None: z[k & ~np.roll(k, -cote, 1)] = clair


def artisan(im, x, y, sens, mains, tenue, penche=0., feu=1., foulard=False):
    """Artisan sans visage, 46 pixels de haut, éclairé par son feu. mains : deux points par rapport aux épaules. Rend les mains à l'écran."""
    ta, tc, pe, pc, cu, ch = tenue; L = lambda c, d: tuple(int(u + (v - u) * feu) for u, v in zip(c, d)); q = lambda a, b: (x + sens * a, y - b); ep = (2 + penche, 32.5)
    def bras(mn, c, cl):
        a = np.array(ep); b = a + mn; d = b - a; n = max(.1, np.hypot(*d)); k = math.sqrt(max(0, 8.2 ** 2 - (min(n, 16.2) / 2) ** 2)); co = a + d / 2 + np.array((d[1], -d[0])) / n * k * (1 if d[1] < 0 or d[0] > 0 else -1) * -1; co = co if co[1] < a[1] + 2 else a + d / 2 - (co - a - d / 2); membre(im, q(*a), q(*co), 2.8, 2.3, c, cl, sens); membre(im, q(*co), q(*b), 2.1, 1.7, pe, L(pe, pc), sens); return q(*b)
    m2 = bras(mains[1], ta, None)
    for a, b in ((-4.5, 0), (5, 1)): membre(im, q(a * .4, 17), q(a * .9, 8), 3.3, 2.5, (52, 32, 44), L((52, 32, 44), (150, 78, 54)), sens); membre(im, q(a * .9, 8), q(a, 1.5), 2.4, 2., (40, 24, 36), L((40, 24, 36), (120, 62, 48)), sens); membre(im, q(a - .4, .8), q(a + 3, .6), 1.5, 1.2, (28, 16, 28))
    membre(im, q(0, 18), q(penche * .9 + .8, 31), 4.9, 5.6, ta, L(ta, tc), sens); membre(im, q(2.4, 11), q(3 + penche * .5, 27), 3.4, 2.7, cu, L(cu, (214, 128, 74)), sens)
    t = (3.4 + penche * 1.25, 41.2); membre(im, q(t[0] - .8, 36), q(t[0] - .3, 38), 2., 2., pe); membre(im, q(*t), q(t[0] + .7, t[1] - .8), 4.3, 3.9, pe, L(pe, pc), sens); membre(im, q(t[0] - 1.6, t[1] + 1.8), q(t[0] + 1.2, t[1] + 2.9), 3.7, 2.7, ch); foulard and membre(im, q(t[0] - 3.4, t[1]), q(t[0] - 7, t[1] - 6), 2.4, 1.4, ch)
    return bras(mains[0], ta, L(ta, tc)), m2


def halo(im, x, y, r, c, f):
    """Lueur ronde, par paliers."""
    x0, x1, y0, y1 = max(0, int(x - r)), min(W, int(x + r)), max(0, int(y - r)), min(H, int(y + r))
    if x0 >= x1 or y0 >= y1: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 2 * f; g = (np.round(g * 40) / 40)[..., None]; z = im[y0:y1, x0:x1]; z[:] = np.uint8(z + (255 - z) * g * np.array(c) / 255.)
matiere('poutre', '2c1822 4a2a2a 6c4030 8c583a b07848 d49c5c'); matiere('cuivre', '123c44 1c5c60 2c8480 48aca0 80d0bc c8f0dc')
COUP = 1.25                                                    # un coup de marteau toutes les 1,25 s

@plan
def ardance():
    h = 'empire'; T = table(h, ('lave',)); hz = 150; sky = ciel(h, hz, (150, 128)); nu = nuees(h, hz, ((60, 70, 200, 40, 34), (420, 96, 150, 30, 41), (700, 60, 170, 36, 48), (960, 104, 120, 22, 25)), 5)
    yy, xx = np.mgrid[0:H, 0:LARGE]; loin_ = monts(156, 44, 71, .55, (16, 40), 0, None, 'rouge', 170)
    vo = np.zeros((H, LARGE), C.INDICE); cx = 190; w = np.abs(X_ - cx); y = 52 + np.maximum(0, w - 17) ** .88 * 1.16 + onde(9, 2.4, 1.3) + 3 * (w < 17) * np.cos(X_ / 3.); m = (yy >= y[None]) & (yy < 176); g = N.bruit(H, LARGE, 44, 3, 9); t = 2.3 + .012 * (cx - xx) * 1.2 + .5 * g - .9 * ((xx - cx) > 4 * np.sin(yy * .2)) + .5 * ((xx - cx) < -w[None] * .5 - 8)
    vo[m] = P.tons(V.loin('cendre', .20), N.taches(t, (1, 2, 3, 4), 12))[m]
    coul = [N.trace([(190, 52, 2.4), (187, 70, 2), (194, 92, 2.6), (184, 116, 3), (176, 146, 4), (150, 172, 6)]), N.trace([(196, 54, 1.8), (208, 78, 1.6), (206, 100, 2.2), (226, 128, 2.6), (232, 170, 3.4)])]; LV = [N.repere(c, H, LARGE, 1.) for c in coul]
    pl = np.zeros((H, LARGE), C.INDICE); V.colline(pl, 160 + onde(4, 50, 3), .28, 6, 'rouge', 3.4)
    b = N.taches(3.1 + .7 * N.bruit(H, LARGE, 31, 50, 4) + .25 * N.bruit(H, LARGE, 32, 12, 2), (1.5, 2.4, 3.3, 4.2), 24) + 1; k = yy > 176; pl[k] = P.tons(V.loin('rouge', .14), b)[k]; k = yy > 200; pl[k] = P.tons('rouge', b)[k]
    r = random.Random(3)
    for _ in range(38): x, y = r.randrange(LARGE), r.randint(188, 236); s = N.pierre(P, max(2, (y - 160) // 9), max(2, (y - 160) // 11), x, 'rouge', 'rouge'); N.poser(pl, s.a, x - s.ox, y - s.oy)
    fo = np.zeros((H, LARGE), C.INDICE); ro, gr = V.loin('rouge', .10), V.loin('cendre', .08)                                   # la citadelle : murs ocre, toits de fer, pics
    def bloc(x, y, l, ht, cren=True):
        fo[y - ht:y, x:x + l] = P.i(ro, 2); fo[y - ht:y, x:x + max(2, l // 4)] = P.i(ro, 4); fo[y - ht:y, x + l - max(1, l // 4):x + l] = P.i(ro, 1); fo[y - ht, x:x + l] = P.i(ro, 5)
        for q in range(x, x + l - 1, 4):
            if cren: fo[y - ht - 3:y - ht, q:q + 2] = P.i(ro, 3)
        for q in range(x + 4, x + l - 3, 7):
            for j in range(7, ht - 4, 11): fo[y - ht + j:y - ht + j + 3, q] = P.i('vitre', 2)
    def pic(x, y, l, ht):
        for j in range(ht): w = l / 2 * (1 - j / ht); fo[y - j, int(x - w):int(x + w) + 1] = P.i(gr, 1); fo[y - j, int(x - w):int(x) + 1] = P.i(gr, 3)
    bx = 440
    for x, l, ht in ((-16, 34, 74), (-44, 22, 52), (26, 22, 58), (-70, 18, 36), (56, 20, 40)): bloc(bx + x, 186, l, ht); pic(bx + x + l // 2, 186 - ht - 3, l * .7, int(l * 1.0))
    bloc(bx - 100, 190, 206, 24); [bloc(bx + q, 192, 13, 33) for q in (-106, -58, 44, 96)]; fo[174:191, bx - 7:bx + 8] = P.i(gr, 0); fo[172:174, bx - 5:bx + 6] = P.i(gr, 0)
    dr = [(bx + 1, 186 - 74 - 40), (bx - 33, 186 - 52 - 25), (bx + 37, 186 - 58 - 25)]
    for x, y in dr: fo[y:y + 8, x] = P.i(gr, 0)
    r = random.Random(8); CH, FY = [], []                       # la ville au pied du volcan : maisons, coupoles de cuivre, cheminées et foyers
    def coupole(x, y, l):
        fo[y - 9:y, x - l:x + l] = P.i(V.loin('blanc', .34), 3); fo[y - 9:y, x + l // 3:x + l] = P.i(V.loin('blanc', .34), 2); fo[y - 9:y, x - l:x - l + 3] = P.i(V.loin('blanc', .34), 4); q = V.loin('cuivre', .26)
        for j in range(l): w = int(math.sqrt(l * l - j * j)); fo[y - 10 - j, x - w:x + w] = P.i(q, 2); fo[y - 10 - j, x - w + 1:x - w // 4] = P.i(q, 4); fo[y - 10 - j, x + w // 2:x + w] = P.i(q, 1)
        fo[y - 15 - l:y - 9 - l, x] = P.i('or', 3); fo[y - 6:y, x - 2:x + 2] = P.i('granit', 1)
    for y, d in ((186, .46), (196, .38), (206, .30)):
        x = 214 + (207 - y) * 2 + r.randint(0, 8)
        while x < LARGE - 20:
            l, q = r.randint(13, 21), r.randint(9, 14)
            V.maison(fo, x, y, l, q, d)
            if r.random() < .3: k = y - q - 7 - r.randint(6, 13); fo[k:y - q - 3, x + 3:x + 7] = P.i(V.loin('rouge', d), 2); fo[k:y - q - 3, x + 3] = P.i(V.loin('rouge', d), 4); fo[k - 1, x + 2:x + 8] = P.i(V.loin('granit', d), 1); CH.append((x + 5, k - 2))
            if r.random() < .45: FY.append((x + l // 2, y - 3, r.random() * 6)); fo[y - 6:y, x + l // 2 - 2:x + l // 2 + 3] = P.i('lave', 3); fo[y - 7, x + l // 2 - 1:x + l // 2 + 2] = P.i('lave', 2)
            elif y > 190 and r.random() < .4:
                for i in range(l): fo[y - 6 + (i % 4 == 0), x + i] = P.i(('toit', 'blanc')[i // 2 % 2], 4); fo[y - 5, x + i] = P.i(('toit', 'blanc')[i // 2 % 2], 3)
            x += l + r.randint(1, 5)
    for x, l in ((262, 13), (292, 8), (384, 12)): coupole(x, 200, l)
    y3 = 217 + onde(53, 40, 1.1) + np.maximum(0, 150 - X_) * .16; av = butte(y3, 'cendre', 29, 2.4)
    def pave(x0, x1, y):                                      # le sol dallé de l'atelier
        for x in range(x0, x1): av[y:y + 9, x] = [P.i('granit', k) for k in ((4, 3, 2, 2, 1, 3, 2, 2, 1) if (x // 13) % 2 else (4, 2, 2, 1, 1, 3, 3, 2, 1))]; x % 13 == 0 and av.__setitem__((slice(y + 1, y + 4), x), P.i('granit', 1))
    SOL = 218; pave(168, LARGE, SOL - 1)
    br = lambda x0, x1, y0, y1, m='rouge', s=0: [av.__setitem__((y, x), P.i(m, int(np.clip((1 if (y % 5 == 0) or (x + (y // 5 % 2) * 5) % 10 == 0 else 3) + (x < x0 + 3) - (x > x1 - 5) + s, 0, 5)))) for y in range(y0, y1) for x in range(x0, x1)]
    br(196, 240, 176, SOL); [br(203 + j // 3, 233 - j // 3, 176 - j, 177 - j) for j in range(0, 24)]; br(211, 225, 112, 153); av[109:113, 208:228] = P.i('granit', 2); av[109, 208:228] = P.i('granit', 4); av[174:177, 193:243] = P.i('granit', 3); av[174, 193:243] = P.i('granit', 5)     # le foyer et sa cheminée
    av[187:SOL - 7, 207:235] = P.i('lave', 0); av[190:SOL - 7, 209:233] = P.i('lave', 1)
    en = ('................########', '##################======', '.######=================', '....====================', '........==============..', '..........==========....', '..........=========.....', '.........==========.....', '........============....', '.......==============...')
    EX, EY = 283, SOL - 18                                    # l'enclume, sur son billot
    for j, l in enumerate(en):
        for i, q in enumerate(l): q != '.' and av.__setitem__((EY - 1 + j, EX - 12 + i), P.i('granit', 5 if q == '#' else 2 - (j > 4) + (i < 9)))
    for j in range(9): av[EY + 9 + j, EX - 9:EX + 10] = [P.i('poutre', k) for k in (4, 4, 3, 3, 2, 3, 3, 2, 3, 2, 2, 3, 2, 2, 1, 2, 1, 1, 1)]
    br(352, 392, 190, SOL, 'craie', -2); [br(352 + int(20 - math.sqrt(400 - min(19.9, j * 1.05) ** 2)), 392 - int(20 - math.sqrt(400 - min(19.9, j * 1.05) ** 2)), 190 - j, 191 - j, 'craie', -2) for j in range(19)]; br(367, 377, 158, 172, 'craie', -2); av[192:206, 365:380] = P.i('lave', 1); av[190:192, 367:378] = P.i('lave', 1)        # le four du verrier
    av[196:198, 452:520] = P.i('poutre', 4); av[198, 452:520] = P.i('poutre', 1); av[176:178, 452:520] = P.i('poutre', 4); av[178, 452:520] = P.i('poutre', 1)       # l'étagère des verres
    for x in (452, 484, 517): av[166:SOL, x:x + 3] = P.i('poutre', 2); av[166:SOL, x] = P.i('poutre', 4)
    VE = [rvb(c) for c in ('0c4c5c 1c8c94 7ce4d4', '6c2c14 d0701c fccc64', '4c1c50 9c3c84 f0a0cc', '14406c 2c80bc a4dcf8', '6c1c24 c83c34 fca490')]; VASES = [(462 + 11 * i + (i > 1) * 5, y, i + (y > 180) * 2, 7 + (i * 5 + y) % 6) for y in (175, 195) for i in range(4)]
    for i, x in enumerate((540, 560, 582)):                   # les cloches de bronze
        q = (9, 12, 8)[i]
        for j in range(q * 2): w = int(q * (.42 + .5 * (j / q / 2) ** 2.4)) + (j > q * 2 - 3); av[172 + j, x - w:x + w + 1] = P.i('or', 2); av[172 + j, x - w + 1:x - w // 3] = P.i('or', 4); av[172 + j, x + w // 2:x + w + 1] = P.i('or', 1)
        av[168:172, x] = P.i('granit', 1)
    av[163:168, 526:600] = P.i('poutre', 3); av[163, 526:600] = P.i('poutre', 5); av[163:SOL, 526:530] = P.i('poutre', 2); av[163:SOL, 596:600] = P.i('poutre', 2)
    DRAP = rvb('7a1a20 b02c26 dc5a34'); GARDE = soldat(26, None, 'lance', 1)[0]
    FORGE = ((86, 34, 44), (212, 92, 56), (132, 74, 58), (255, 190, 128), (96, 56, 44), (40, 22, 30)); VERRE = ((38, 74, 84), (96, 148, 140), (150, 88, 66), (255, 206, 150), (118, 78, 58), (74, 30, 32))
    def image(t):
        cam = 40 + 13 * t; im = sky[:, 30:30 + W].copy(); defile(im, nu, 3 * t); coller(im, T[loin_], -int(cam * .10), 0, loin_ > 0); c = -int(round(cam * .16)); coller(im, T[vo], c, 0, vo > 0)
        for q, (u, v) in enumerate(LV):
            k = (np.abs(v) < 1) & (yy > 50) & (yy < 174) & (vo > 0); z = P.tons('lave', np.clip(np.round(2.1 + 1.5 * np.sin(u * .9 - t * 2.4 + q) - 1.7 * v * v + .5 * g), 0, 5)); coller(im, T[z], c, 0, k)
        for j in range(60):                                    # panache du volcan
            a = (j / 60 + t * .035) % 1; rr = np.random.default_rng(j); x = cx + c + rr.normal() * (6 + 34 * a) + 120 * a ** 1.5; y = 50 - 74 * a + rr.normal() * 8 * a; q = int(4 + 13 * a * rr.uniform(.6, 1.2)); disque(im, x, y, q, V.HEURES and rvb('4c343e 64424a 845450 a86a58 cc8862')[min(4, int(1 + a * 2.2 + rr.random() * 1.2))])
        for a, v in ((pl, .42), (fo, .42)): coller(im, T[a], -int(round(cam * v)), 0, a > 0)
        for q, (x, y) in enumerate(dr): etendard(im, x - int(round(cam * .42)), y, t, 15, 8, DRAP, -1, q)
        c = -int(round(cam * .42))
        for q, (x, y) in enumerate(CH):                        # fumées des cheminées
            for j in range(7 if y else 0): a = (j / 7 + t * .11 + q * .37) % 1; disque(im, x + c + 16 * a ** 1.4 + 2 * math.sin(a * 9 + q), y - 26 * a, 1 + 2.6 * a, tuple(int(u * (1 - a) + v * a) for u, v in zip((166, 116, 106), (200, 142, 116))))
        for x, y, s in FY: halo(im, x + c, y, 9 + 1.5 * math.sin(t * 7 + s), (255, 150, 60), .42)
        z = np.zeros((*GARDE.shape, 3), np.uint8) + np.array((58, 26, 34), np.uint8); z[GARDE & ~np.roll(GARDE, 1, 1)] = (196, 96, 62)
        for x in (98, 138): coller(im, z, x + c - GARDE.shape[1] // 2, 214 - GARDE.shape[0], GARDE)       # deux sentinelles : l'Empire garde ses villes
        for q in (0, 1): etendard(im, (84, 124)[q] + c, 178, t, 17, 12, DRAP, -1, q, 'ardance'); im[174:212, max(0, (84, 124)[q] + c)] = (52, 26, 34)
        c = -int(cam); coller(im, T[av], c, 0, av > 0); fl = .5 + .5 * math.sin(t * 9) * math.sin(t * 5.3)
        # le foyer et le four respirent
        for i in range(4): flamme(im, 213 + 5 * i + c, SOL - 8, 15 + i % 2 * 5, t, i + 3, 5)
        for i in range(2): flamme(im, 369 + 6 * i + c, 205, 12, t, i + 9, 4)
        for x, y, i, h_ in VASES:
            b, m_, l_ = VE[i % 5]
            for j in range(h_): w = (1.4 + 2.4 * math.sin(math.pi * min(1, (j + 1.5) / h_) ** .8)) if j < h_ - 1 else 2.4; w = int(round(w)); X = x + c; 4 < X < W - 5 and (im.__setitem__((y - j, slice(X - w, X + w + 1)), m_), im.__setitem__((y - j, X + w), b), im.__setitem__((y - j, X - w + 1), l_))
        # le forgeron : il lève lentement, frappe d'un coup, le marteau rebondit
        u = (t % COUP) / COUP; fr = .80; a = float(doux(u / .62)) if u < .62 else 1. if u < .70 else 1 - ((u - .70) / (fr - .70)) ** 2 if u < fr else .16 * math.sin(math.pi * min(1, (u - fr) / .12)); ap = (u - fr) * COUP if u >= fr else (u + 1 - fr) * COUP; choc = math.exp(-ap * 7) if t > .3 else 0
        mx = np.array((12.5, -6)) * (1 - a) + np.array((-1, 12)) * a; mn, m2 = artisan(im, 262 + c, SOL, 1, (mx, (12, -9.5)), FORGE, 2.6 * (1 - a), .65 + .35 * max(fl, choc))
        an = math.radians(-8 + 128 * a); b = (mn[0] + 11 * math.cos(an), mn[1] - 11 * math.sin(an)); membre(im, mn, b, .9, .9, (150, 92, 56)); n = (-math.sin(an), -math.cos(an)); membre(im, (b[0] - 4 * n[0], b[1] - 4 * n[1]), (b[0] + 4 * n[0], b[1] + 4 * n[1]), 2.2, 2.2, (78, 74, 92), (190, 180, 190))
        membre(im, m2, (EX - 3 + c, EY - 2), .8, .8, (70, 62, 76)); ch = (255, 120 + int(110 * max(choc, .3)), 50 + int(150 * choc)); im[EY - 3:EY - 1, EX - 4 + c:EX + 8 + c] = ch; im[EY - 3, EX - 3 + c:EX + 7 + c] = (255, 226, 140)
        halo(im, 221 + c, SOL - 16, 50 + 4 * fl, (255, 140, 50), .34); halo(im, EX + 2 + c, EY - 3, 16 + 24 * choc, (255, 190, 90), .30 + .30 * choc); halo(im, 372 + c, 199, 30 + 2 * fl, (255, 160, 70), .34)
        if t > .3:                                             # gerbe d'étincelles
            rr = np.random.default_rng(int((t - fr * COUP) // COUP) + 50)
            for _ in range(26):
                vx, vy, d = rr.normal() * 46, -rr.uniform(30, 105), rr.uniform(.25, .75); X, Y = EX + 2 + c + vx * ap, EY - 4 + vy * ap + 150 * ap * ap
                if ap < d and 1 < X < W - 2 and 1 < Y < SOL: im[int(Y), int(X)] = FEU[5 if ap < d * .4 else 4 if ap < d * .7 else 3]; Y > 3 and im.__setitem__((int(Y - vy * .012), int(X - vx * .012)), FEU[3])
        # la souffleuse de verre : la bulle gonfle au bout de la canne, qu'elle fait tourner
        v = .5 - .5 * math.cos(t * 1.7); m1, m2 = artisan(im, 404 + c, SOL, 1, ((9.5, 5.5 + .5 * v), (14, 4)), VERRE, -.6, .6 + .3 * fl, True); b0 = (404 + c + 8.5, SOL - 39.6); b1 = (404 + c + 33, SOL - 33); membre(im, b0, b1, .8, .8, (92, 84, 100)); R = 4.2 + 2.8 * v; X, Y = b1[0] + R - 1, b1[1] + R * .3
        halo(im, X, Y, 20 + 3 * v, (255, 170, 80), .42); yy_, xx_ = np.mgrid[0:H, 0:W][0], np.mgrid[0:H, 0:W][1]; d = np.hypot((xx_ - X) / 1.12, yy_ - Y); k = d < R; im[k] = (252, 140, 52); im[k & (d < R * .8)] = (255, 186, 92); im[k & (d > R * .78) & (xx_ + yy_ > X + Y)] = (216, 84, 44); k = np.hypot(xx_ - X + R * .38, yy_ - Y + R * .38) < R * .28; im[k] = (255, 246, 206)
        for m in (m1, m2): membre(im, m, m, 1.7, 1.7, (150, 88, 66), (255, 206, 150))
        vol(im, t, 20 + 62 * t, 96 - 16 * t + 9 * math.sin(t * 1.5)); return im
    return image


def disque(im, x, y, r, c):
    x, y, r = int(x), int(y), int(r); a, b, e, f = max(0, y - r), min(im.shape[0], y + r + 1), max(0, x - r), min(im.shape[1], x + r + 1)
    if a < b and e < f: q, p = np.ogrid[a:b, e:f]; im[a:b, e:f][(q - y) ** 2 + (p - x) ** 2 <= r * r + r * .6] = c
