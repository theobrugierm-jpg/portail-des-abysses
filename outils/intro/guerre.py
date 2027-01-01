"""Introduction du jeu, 3/4 : la guerre, l'Armistice, l'après, puis l'arrivée à Combe-aux-Hêtres. Même principe que plans.py.
Aucun personnage de l'histoire n'est montré, seulement des silhouettes ; Morne reste muette (Théo, 01/01/2027)."""
from plans import *
from PIL import Image
IMG = os.path.join(RACINE, 'plateforme', 'img')
ERI, ARD = rvb('1c3a34 1f4636 7cac84'), rvb('581c28 7a1a20 e07858')


def silhouette(im, m, x, y, c, bord):
    z = np.zeros((*m.shape, 3), np.uint8) + np.array(c, np.uint8); z[m & ~np.roll(m, 1, 1) & ~np.roll(m, 1, 0)] = bord; coller(im, z, int(x) - m.shape[1] // 2, int(y) - m.shape[0] + 2, m)


# ---------- L'Empire passe la frontière ----------
@plan
def marche():
    h = 'guerre'; T = table(h); hz = 176; sky = ciel(h, hz, (300, 150)); yy, xx = np.mgrid[0:H, 0:LARGE]; d = np.hypot(xx - 300, yy - 140); sky[d < 47] = (255, 176, 96); sky[d < 43] = (255, 208, 128)
    for y, e in ((120, 3), (133, 4), (150, 5), (164, 6)): k = (np.abs(yy - y) < e / 2) & (d < 47); sky[k] = (232, 138, 76)
    nu = nuees(h, hz, ((40, 60, 230, 44, 34), (400, 44, 190, 34, 41), (760, 74, 200, 40, 48), (1040, 40, 140, 26, 21)), 7); m1, m2 = monts(182, 54, 91, .5, (20, 50)), monts(196, 34, 92, .26, (22, 60))
    y1 = 196 + 9 * np.sin(X_ / 70. + 1) + onde(61, 16, 1.5); y2 = 226 - 12 * np.sin(X_ / 110. + .6) + onde(62, 22, 2); y3 = 256 + onde(63, 14, 3)
    def masse(y, c, b): z = np.zeros((H, LARGE, 4), np.uint8); z[yy >= y] = [*c, 255]; z[(yy >= y) & (yy < y + 1.6)] = [*b, 255]; return z
    A1, A2, A3 = masse(y1, (84, 34, 56), (190, 84, 64)), masse(y2, (52, 22, 42), (150, 60, 54)), masse(y3, (24, 12, 26), (70, 30, 40))
    r = random.Random(2)
    for _ in range(170):
        x = r.randrange(LARGE); n = r.randint(5, 15); k = r.uniform(-.5, .5)
        for j in range(n): a, b = int(y3[x]) - j, int(x + k * j * j / 9)
        for j in range(n):
            a, b = int(y3[x]) - j, int(x + k * j * j / 9)
            if 0 <= b < LARGE: A3[a, b] = (24, 12, 26, 255)
    bx = 452; A3[196:262, bx - 9:bx + 10] = (30, 16, 32, 255)                                         # la borne de la frontière, aux armes d'Erigne : un arbre sur une montagne
    for j in range(9): A3[187 + j, bx - j:bx + j + 1] = (30, 16, 32, 255)
    A3[196:262, bx - 9] = (150, 60, 54, 255)
    for j in range(7): A3[222 + j, bx - j:bx + j + 1] = (176, 92, 66, 255)
    for j in range(8): w = (1, 2, 3, 4, 4, 3, 2, 0)[j]; A3[210 + j, bx - w:bx + w + 1] = (176, 92, 66, 255)
    S1 = [soldat(19, p / 8)[0] for p in range(8)]; S2 = [soldat(34, p / 8)[0] for p in range(8)]; S2b = [soldat(34, p / 8, 'bouclier')[0] for p in range(8)]; HA = [soldat(36, p / 8, 'hampe') for p in range(8)]; DRAP = rvb('5e1420 a02424 e0603a')
    def image(t):
        cam = 24 + 9 * t; im = sky[:, 20:20 + W].copy(); defile(im, nu, 6 * t); coller(im, T[m1], -int(cam * .08), 0, m1 > 0); coller(im, T[m2], -int(cam * .16), 0, m2 > 0); c = int(cam * .35); coller(im, A1, -c)
        for i in range(46):
            x = 268 + 30 * t - i * 11
            if -9 < x < W + 9: silhouette(im, S1[int(t * 10 + i % 2 * 4) % 8], x, y1[int(np.clip(x + c, 0, LARGE - 1))] + 1, (66, 26, 46), (212, 96, 66))
        c = int(cam * .7); coller(im, A2, -c)
        for i in range(24):
            x = 210 + 40 * t - i * 24 + 3 * math.sin(i * 5); q = int(t * 10 + i * 3) % 8; y = y2[int(np.clip(x + c, 0, LARGE - 1))] + 2
            if not -40 < x < W + 40: continue
            if i % 7 == 2: m, a, b, p = HA[q]; silhouette(im, m, x, y, (36, 16, 32), (200, 84, 60)); etendard(im, int(x - a + p[0]), int(y + 2 - m.shape[0] + p[1]), t, 30, 17, DRAP, -1, i, 'ardance')
            else: silhouette(im, (S2 if i % 3 else S2b)[q], x, y, (36, 16, 32), (200, 84, 60))
        coller(im, A3, -int(cam * 1.0) + 30)
        for j in range(26): a = (j * .137 + t * .16) % 1; x = (j * 83 + 90 * t * (.5 + j % 3 * .3)) % W; y = 262 - 130 * a; im[int(y), int(x)] = (255, 150 + j % 3 * 30, 80)
        vol(im, t, 120 + 84 * t, 92 - 5 * t + 10 * math.sin(t * 1.8)); return im
    return image


def voile(im, x, y, r, c, op):
    x, y, r = int(x), int(y), int(r); a, b, e, f = max(0, y - r), min(im.shape[0], y + r + 1), max(0, x - r), min(im.shape[1], x + r + 1)
    if a < b and e < f: q, p = np.ogrid[a:b, e:f]; k = (q - y) ** 2 + (p - x) ** 2 <= r * r + r * .6; z = im[a:b, e:f]; z[k] = np.uint8(z[k] * (1 - op) + np.array(c) * op)


# ---------- La lisière brûle ----------
@plan
def brule():
    b = np.asarray(Image.open(os.path.join(IMG, 'lieux', 'combe-aux-hetres.png')).convert('RGB').resize((960, 540), 0)); x0, y0 = 0, 120; h, l = 330, 540; b = b[y0:y0 + h, x0:x0 + l]
    lab = C.vers_oklab(b); nuit = lab.copy(); nuit[..., 0] = .05 + .46 * lab[..., 0]; nuit[..., 1] = lab[..., 1] * .35 + .004; nuit[..., 2] = lab[..., 2] * .30 - .040
    chaud = lab.copy(); chaud[..., 0] = .10 + .78 * lab[..., 0]; chaud[..., 1] = lab[..., 1] * .4 + .078; chaud[..., 2] = lab[..., 2] * .45 + .056
    et = [C.vers_rvb(nuit * (1 - k) + chaud * k).astype(np.uint8) for k in (0, .22, .45, .72, 1.)]; yy, xx = np.mgrid[0:h, 0:l]
    # toits qui brûlent : (x, y du faîte, taille, départ du feu)
    F = [(167, 125, 30, -2), (188, 132, 24, -1), (97, 52, 26, .6), (72, 60, 20, 1.2), (266, 262, 30, 1.8), (246, 268, 22, 2.2), (160, 198, 26, 3.2), (142, 52 + 150, 18, 3.6), (67, 290, 34, -2), (50, 296, 24, -1), (356, 128, 22, 2.6), (395, 255, 28, 4.0), (416, 262, 22, 4.4)]
    br = .10 * N.bruit(h, l, 9, 7); G = [soldat(15, p / 8, None)[0] for p in range(8)]
    def image(t):
        L_ = np.zeros((h, l))
        for i, (x, y, g, d) in enumerate(F): k = rampe(t, d, d + 1.6); L_ = np.maximum(L_, k * (1.08 - np.hypot(xx - x, (yy - y - 8) * 1.25) / (g * 4.0 + 3 * math.sin(t * 6 + i))))
        q = np.clip(np.floor(np.clip(L_ + br * (L_ > .05), 0, 1) * 5.2), 0, 4).astype(int); im = np.choose(q[..., None], et)
        for i in range(7):                                     # des villageois s'enfuient par le pont, sans visage
            x = 210 + 26 * t + i * 24 + (i % 2) * 7; y = 186 + 3 * math.sin(i * 2) + (4 if x > 250 else 0)
            if x < l - 10: silhouette(im, G[int(t * 15 + i * 3) % 8], x, y, (22, 16, 32), (224, 120, 70))
        for i, (x, y, g, d) in enumerate(F):
            k = rampe(t, d, d + 1.4)
            if k > .08: flamme(im, x - 7, y + 14, int(g * k * .8) + 4, t + i, i + 20); flamme(im, x + 8, y + 15, int(g * k * .72) + 4, t + i * .7, i + 40); flamme(im, x, y + 12, int(g * 1.25 * k) + 4, t, i)
        for j in range(120):                                   # fumée puis braises
            x, y, g, d = F[j % len(F)]; a = (j * .0717 + t * .17) % 1
            if t < d + .5: continue
            if j % 2: voile(im, x + 80 * a ** 1.4 + 9 * math.sin(j), y - 14 - 120 * a, 5 + 20 * a, (40, 32, 48), .42 * (1 - a) ** .6) if a > .1 else None
            else: X, Y = int(x + 60 * a + 10 * math.sin(a * 9 + j)), int(y - 130 * a); (0 <= Y < h and 0 <= X < l) and im.__setitem__((Y, X), (255, 190 - int(90 * a), 90))
        a, b_ = int(round(6 + 46 * doux(t / 8.))), int(round(56 - 44 * doux(t / 8.))); return im[b_:b_ + H, a:a + W].copy()
    return image


# ---------- Le col : sept hivers, puis dix-huit ans plus tard ----------
class Col:
    def __init__(s):
        s.J, s.N_, s.E = table('hiver'), table('hiver-nuit'), table('jour'); s.hz = 150; so = (430, 70); s.cj, s.cn, s.ce = ciel('hiver', s.hz, so), ciel('hiver-nuit', s.hz, so), ciel('jour', s.hz, so); l = ((60, 84, 190, 44, 34), (420, 60, 170, 40, 41), (800, 90, 180, 46, 48))
        s.nj, s.nn, s.ne = nuees('hiver', s.hz, l), nuees('hiver-nuit', s.hz, l), nuees('jour', s.hz, l); yy, xx = np.mgrid[0:H, 0:LARGE]
        s.m1 = monts(172, 108, 301, .46, (34, 70), .62); s.m2 = np.zeros((H, LARGE), C.INDICE)       # deux versants qui se referment sur le col
        e = 196 - 150 * np.clip((150 - X_) / 170., 0, 1) ** .9 - 158 * np.clip((X_ - 352) / 170., 0, 1) ** .9 + onde(9, 7, 3.4) + onde(10, 2, 1.); g = N.bruit(H, LARGE, 12, 4, 9); k = (yy >= e[None]) & (yy < 214); px = np.gradient(nd.gaussian_filter1d(e, 9))[None]
        ar = np.sin((xx + .55 * yy * np.sign(xx - 250)) * .16 + 1.3 * g); ton = 3.0 + .9 * ar + .4 * g - 1.1 * (px < -.2); s.m2[k] = P.tons(V.loin('granit', .10), N.taches(ton, (1, 2, 3, 4), 8))[k]; nei = k & ((ar + .5 * g > .25) | (yy < e[None] + 7 + 3 * g)); s.m2[nei] = P.tons(V.loin('neige', .08), np.where(px < -.2, 3, 5) - (ar < .5))[nei]
        y = 196 + onde(20, 40, 3) + 5 * np.cos((X_ - 250) / 80.); s.ysol = y; rel = N.bruit(H, LARGE, 22, 34, 6); so_ = yy >= y[None]; v = 3.7 + .55 * rel + .25 * N.bruit(H, LARGE, 23, 9, 2) - .009 * (yy - 196); t = N.taches(v, (2.2, 3.1, 4.0), 26) + 2; s.sol = np.zeros((H, LARGE), C.INDICE); s.sol[so_] = P.tons('neige', t)[so_]; s.vert = s.sol.copy(); s.vert[so_] = P.tons('pre', t)[so_]
        s.fonte = N.bruit(H, LARGE, 30, 12, 4); s.fonte = (s.fonte - s.fonte.min()) / np.ptp(s.fonte); r = random.Random(8); s.places = []
        for cote in (0, 1):
            for i in range(24): s.places.append((cote, (202 - 22 * (i % 8) - 11 * (i // 8 % 2) - r.randint(0, 5)) if cote == 0 else (292 + 22 * (i % 8) + 11 * (i // 8 % 2) + r.randint(0, 5)), 212 + 19 * (i // 8) + r.randint(-1, 2), r.random()))
        s.S = {(c, h_): [soldat(h_, None, a, 1 if c == 0 else -1)[0] for a in ('lance', 'bouclier', 'lance')] for c in (0, 1) for h_ in (23, 26, 29)}
        s.tombes = sorted([(r.randint(30, 470), r.randint(206, 262), r.random()) for _ in range(74)], key=lambda q: q[1])
        s.F = herbes(y + 4, 260, 5, 'herbe', 4, (4, 15), .55); s.pierres = []
        for i, (x, yb, q) in enumerate(((118, 222, 30), (160, 214, 24), (203, 210, 34), (247, 208, 44), (292, 211, 32), (334, 215, 26), (378, 224, 31), (74, 240, 36), (424, 242, 38))):
            w = q // 3 + 1; a = np.zeros((q + 4, 2 * w + 7), C.INDICE); Y, Xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; c = a.shape[1] / 2 + .05 * (i % 3 - 1) * (q - Y); ww = w * (.62 + .38 * np.sqrt(np.clip(Y / 6., 0, 1))) * (.86 + .14 * Y / q); m = (np.abs(Xx - c) < ww) & (Y > 1 + i % 2); u = (Xx - c) / w
            a[m] = P.tons('granit', np.clip(np.round(3.2 + 1.5 * u + .5 * N.bruit(*a.shape, i, 2, 3)), 1, 5))[m]; bo = m & ~nd.binary_erosion(m); a[bo] = P.i('granit', 0); mo = m & (Y < 5 + 2 * np.sin(Xx)) ; a[mo & ~bo] = P.i('pre', 3); s.pierres.append((x, yb, a))
    def decor(s, T, cl, nu, sol, cam, t): im = cl[:, 60:60 + W].copy(); defile(im, nu, 20 + 4 * t); coller(im, T[s.m1], -40, 0, s.m1 > 0); coller(im, T[s.m2], -10, 0, s.m2 > 0); coller(im, T[sol], -10, 0, sol > 0); return im
    def tombe(s, im, x, y, q, f=1.):
        """Une lance plantée, un casque posé dessus : personne n'est nommé."""
        h = int(15 * (y - 150) / 70); c = np.array((40, 42, 62)) * f; k = np.array((120, 128, 150)) * f
        for j in range(h): X = int(x + (q - .5) * .5 * j); im[y - j, X] = c
        im[y - h - 2:y - h + 1, X - 2:X + 3] = c; im[y - h - 3, X - 1:X + 2] = k; im[y - h, X - 3:X + 4] = c; im[y, x - 2:x + 3] = k
    def hiver(s, t):
        AN = 1.55; n = min(6, int(t / AN)); u = np.clip(t / AN - n, 0, 1); nuit = (.5 - .5 * math.cos(math.tau * min(1, max(0, (u - .5) / .5)))) if n < 6 and u > .5 else 0.; nuit = round(nuit * 20) / 20
        im = s.decor(s.J, s.cj, s.nj, s.sol, 0, t * 3)
        if nuit: im = np.uint8(im * (1 - nuit) + s.decor(s.N_, s.cn, s.nn, s.sol, 0, t * 3) * nuit)
        an = n + (u > .75); f = 1 - .55 * nuit; E = [(y, 0, x, y, q) for x, y, q in s.tombes[:] if q < an / 7.6]
        for i, (c, x, y, q) in enumerate(s.places):
            if q > 1.04 - an * .135: continue
            E.append((y, 1, x, y, (c, i)))
        for e in sorted(E, key=lambda q: (q[0], q[1])):
            if e[1] == 0: s.tombe(im, e[2], e[3], e[4] * 7.6 % 1, f)
            else: c, i = e[4]; hh = 23 if e[3] < 222 else 26 if e[3] < 241 else 29; co = (ERI, ARD)[c]; silhouette(im, s.S[c, hh][i % 3], e[2] + (round(math.sin(t * 2 + i)) if i % 5 == 0 else 0), e[3], co[0] * f, co[2] * f)
        texte_flocons(im, t, 420, 3, 30 + 10 * math.sin(t), 46); return im
    def printemps(s, t):
        k = rampe(t, .2, 3.2); seuil = s.fonte < k * 1.02; sol = np.where(seuil, s.vert, s.sol); a = round(rampe(t, 0, 2.4) * 8) / 8; im = s.decor(s.J, s.cj, s.nj, sol, 0, t + 30)
        if a: im = np.uint8(im * (1 - a) + s.decor(s.E, s.ce, s.ne, sol, 0, t + 30) * a)
        if a < .6:
            for x, y, q in s.tombes:
                if q < 1 - a * 1.7: s.tombe(im, x, y, q * 7.6 % 1)
        g = rampe(t, 1.0, 2.6)
        if g:
            for x, y, p in s.pierres: h = int(p.shape[0] * g); coller(im, s.E[p[:h]], x - p.shape[1] // 2, y - h, p[:h] > 0); im[y:y + 2, max(0, x - p.shape[1] // 2 - 4):x + 4] = np.uint8(im[y:y + 2, max(0, x - p.shape[1] // 2 - 4):x + 4] * .7)
        g = rampe(t, 2., 4.2)
        if g: poser_herbes(im, [q for i, q in enumerate(s.F) if (i * .618) % 1 < g], s.E, 10, t, 1.2)
        if t < 2: texte_flocons(im, t + 11, int(300 * (1 - t / 2)) + 3, 3, 30, 46)
        if t > 2.2: vol(im, t, -20 + 92 * (t - 2.2), 120 - 26 * math.sin((t - 2.2) * .9)); 
        return im
_col = []
def col_():
    if not _col: _col.append(Col())
    return _col[0]
@plan
def hivers(): return col_().hiver
@plan
def printemps(): return col_().printemps


# ---------- L'Île du Serment ----------
@plan
def serment():
    import importlib; importlib.reload(D); h = 'aube'; T = table(h); D.CIEL, D.NUAGE, D.TABLE = rvb(V.HEURES[h]['ciel']), rvb(V.HEURES[h]['nuage']), T; D.MER = rvb('3c4a74 4c6088 6678a0 8890b0 a8a4bc c4b8c8 dccad0 f2dad0 fff4e4'); hz = 128; p = D.Plan(LARGE, H, hz, (300, 102), lambda x: H + 40, 0, nuages=((90, 110, 150, 34, 34), (420, 92, 190, 44, 41), (860, 108, 160, 38, 48)))
    yy, xx = np.mgrid[0:H, 0:LARGE]; il = np.zeros((H, LARGE), C.INDICE); y = 172 - 26 * np.exp(-(np.abs(X_ - 300) / 104.) ** 2.4) + onde(3, 9, 1.3) + onde(4, 2, .5) + 30 * (np.abs(X_ - 300) > 126); bas = 182 + 2 * np.sin(X_ / 9.) - 8 * np.clip((np.abs(X_ - 300) - 70) / 60., 0, 1); m = (yy >= y) & (yy < bas); g = N.bruit(H, LARGE, 7, 5, 3)
    il[m] = P.tons('granit', N.taches(2.8 + .7 * g, (1.4, 2.4, 3.4), 7) + 1)[m]; k = m & (yy < y + 12 + 3 * g); il[k] = P.tons('pre', N.taches(3.3 + .6 * g, (2, 3, 4), 8) + 1)[k]
    for i, a in enumerate(np.linspace(0, math.tau, 12)[:-1] + .2):      # le cercle de pierres
        x, b, q = int(300 + 52 * math.cos(a)), int(158 + 7 * math.sin(a)), 22 + (i * 7) % 9; w = 4 + i % 2; il[b - q:b, x - w:x + w] = P.i('granit', 2); il[b - q:b, x + 1:x + w] = P.i('granit', 4); il[b - q:b, x - w] = P.i('granit', 0); il[b - q - 1, x - w + 1:x + w - 1] = P.i('granit', 3)
    il[150:158, 292:309] = P.i('granit', 4); il[149, 290:311] = P.i('granit', 5); il[154:158, 292:309] = P.i('granit', 1)                   # la table de pierre
    def navire(im, x, y, t, c, s):
        y = int(y + 1.2 * math.sin(t * 1.1 + s)); x = int(x); co = rvb('2e1e2c 5a3a3c 845648'); d = 1 if s == 0 else -1
        for j in range(11): w = 44 - int(j * 1.5); im[y - 11 + j, x - w + (3 if d > 0 else 0):x + w] = co[2 if j < 2 else 1 if j < 7 else 0]
        for j in range(9): q = x + d * 38; im[y - 20 + j, min(q, q + d * (9 - j)):max(q, q + d * (9 - j)) + 1] = co[1]
        for mx, mh in ((-18, 62), (12, 74)):
            im[y - 11 - mh:y - 11, x + mx:x + mx + 2] = co[0]
            for j in range(mh - 22): b = 15 + int(5 * math.sin(math.pi * (j + 4) / (mh - 14))); z = y - 16 - mh + 14 + j; im[z, x + mx - b:x + mx + b] = c[2]; im[z, x + mx - b:x + mx - b + 7] = c[1]; j == (mh - 22) // 2 + 5 and signe(im, 'ardance' if s == 0 else 'erigne', x + mx + 2, z - 4, c[3])
            etendard(im, x + mx, y - 11 - mh, t, 15, 7, [c[0], c[3], c[3]], -1, mx)
        for j in range(1, 20): w = 34 - j; q = int(3 * math.sin(j * 1.1 + t * 2.2)); im[y + j, x - w + q:x + w + q] = np.uint8(im[y + j, x - w + q:x + w + q] * .68 + co[1] * .32)
    a, b = rvb('5e1420 c8a49c ecd0bc a82a28'), rvb('16382e a8b8a4 dce4cc 2c6a44')
    def image(t):
        im = p.fond(t * .6 + 2, .55)[:, 60:60 + W].copy(); q = int(4 * t); navire(im, 74 + 3.2 * t, 186, t, a, 0); navire(im, 418 - 3.2 * t, 190, t, b, 1); coller(im, T[il], -60, 0, il > 0)
        for i in range(W):
            if y[i + 60] < bas[i + 60]: z = int(bas[i + 60] + .9 * math.sin(t * 1.2 + i * .25)); im[z, i] = (255, 244, 232)
        vol(im, t, -20 + 62 * t, 84 + 10 * math.sin(t * 1.3)); return im
    return image


# ---------- L'acte : les armes des deux royaumes en tête, deux sceaux, et une place vide ----------
@plan
def acte():
    yy, xx = np.mgrid[0:H, 0:W]; g = N.bruit(H, W, 3, 22, 3); f = N.bruit(H, W, 4, 3, 1.5); PI, PA, EN = rvb('2a2634 3a3644 4e4856 645c68 7a707a 92868a'), rvb('a8845a c8a474 dcbc8a ead0a0 f2dcb2 f8e8c8'), (92, 62, 54)
    im0 = PI[np.clip(np.round(2.3 + .6 * g + .3 * f), 0, 5).astype(int)]; x0, x1, y0, y1 = 66, 414, 14, 250; bo = 2.2 * N.bruit(1, W, 7, 5)[0]; bv = 2.2 * N.bruit(1, H, 8, 5)[0]; k = (yy > y0 + bo + 7) & (yy < y1 + bo + 7) & (xx > x0 + bv[:, None] + 6) & (xx < x1 + bv[:, None] + 6); im0[k] = PI[0]
    pa = (yy > y0 + bo) & (yy < y1 + bo) & (xx > x0 + bv[:, None]) & (xx < x1 + bv[:, None]); e = np.minimum.reduce([yy - y0 - bo, y1 + bo - yy, xx - x0 - bv[:, None], x1 + bv[:, None] - xx]); im0[pa] = PA[np.clip(np.round(3.6 + .35 * g + .12 * f - 2.2 * np.exp(-np.maximum(e, 0) / 5)), 0, 5).astype(int)][pa]
    r = random.Random(6)
    for i, y in enumerate(range(52, 124, 9)):                  # écriture illisible : des mots, pas des lettres
        x = 150 if i < 3 else 104; fin = 334 if i < 3 else 376 if i < 7 else 250
        while x < fin:
            n = r.randint(7, 24)
            for q in range(x, min(fin, x + n)): a = int(round(1.1 * math.sin(q * 1.7) + .6 * math.sin(q * .7 + i))); im0[y + a, q] = EN; (q * 7 + i) % 11 == 0 and im0.__setitem__((slice(y - 4, y), q), EN)
            x += n + 4
    for x in range(150, 330): im0[36 + int(1.5 * math.sin(x * .09)), x] = (150, 52, 46)
    for x in range(196, 284): im0[30:34, x] = (150, 52, 46) if (x * 5) % 9 < 5 else im0[30, x]
    im0[134, 92:388] = (168, 120, 88)
    sys.path.insert(0, os.path.join(ICI, '..', 'blasons')); import blasons
    for n, x in ((blasons.RETENUS['ardance'], 76), (blasons.RETENUS['erigne'], 348)): coller(im0, blasons.ecu(n), x, 18)
    CI = {'or': rvb('6a3c14 a86a1c d89a2c f0c050 fce08c'), 'verte': rvb('10302a 1c5040 2c7050 4c9468 84c08c'), 'grise': rvb('6e6a70 8c888c')}; LX = {'or': 150, 'verte': 240, 'grise': 330}; CY = 168; R = 23
    EMB = {'or': lambda a, b: (np.abs(b - 6) < 2.2) & (np.abs(a) < 10.5) | (b <= 4) & (b > -9) & (np.minimum(np.minimum(np.abs(a), np.abs(a + 9)), np.abs(a - 9)) < (b + 9) * .36) & (np.abs(a) < 10.5), 'verte': lambda a, b: (np.hypot(a, b + 3) < 7.5) | ((np.abs(a) < 1.7) & (b > 3) & (b < 11)) | ((np.abs(b - 11) < 1.1) & (np.abs(a) < 5)), 'grise': lambda a, b: (b < 8) & (b > -9) & (np.abs(a + 2) < (b + 9) * .72) | ((b < 8) & (b > -2) & (np.abs(a - 7) < (b + 3) * .6))}
    def vide(im, n, op=1.):
        a, b = xx - LX[n], yy - CY; d = np.hypot(a, b); k = (np.abs(d - R) < .7) & (np.mod(np.arctan2(b, a) * R / 4, 1) < .6); im[k] = (176, 136, 100); z = EMB[n](a, b); c = z & ~nd.binary_erosion(z); im[c] = (190, 150, 112)
    def cire(im, n, s, marque):
        a, b = xx - LX[n], yy - CY; an = np.arctan2(b, a); rr = s * (R + 1.8 * np.sin(an * 5 + LX[n]) + 1.3 * np.sin(an * 9 + 1)); d = np.hypot(a, b); c = CI[n]; im[(np.hypot(a - 3, b - 3) < rr) & (d >= rr)] = PA[1]; k = d < rr; lum = 2.0 - (a + b) / 26. ; bord = d > rr - 4; im[k] = c[np.clip(np.round(lum + bord * np.where(a + b < 0, 1.1, -1.)), 0, 4).astype(int)][k]
        if marque: q = (np.abs(d - 16.5) < 1) & k; im[q] = c[1]; z = EMB[n](a, b) & (d < 16); im[z] = c[1]; im[z & ~np.roll(z, 1, 0)] = c[0]; im[np.roll(z, 1, 0) & ~z & (d < 16)] = c[4]
    def sceau(im, n, hh):
        """Matrice de bronze tenue par personne : elle descend, appuie, remonte."""
        c = rvb('3a2418 6e4422 a87034 d8a04c f4d48c'); x, y = LX[n], int(CY - hh); o = (np.hypot((xx - x - hh * .5) / 1.3, (yy - CY - 5)) < 16); im[o] = np.uint8(im[o] * .72)
        def cyl(w, a, b):
            q = (np.abs(xx - x) < w) & (yy > y + a) & (yy <= y + b); u = (xx - x) / w; im[q] = c[np.clip(np.round(2.4 - 1.5 * u - 1.2 * (np.abs(u) > .8)), 0, 4).astype(int)][q]
        cyl(17, -7, 2); cyl(14, -10, -7); cyl(5.5, -40, -10); cyl(8, -24, -21); q = np.hypot(xx - x, yy - y + 46) < 9; u = (xx - x + yy - y + 46) / 12; im[q] = c[np.clip(np.round(2.2 - 1.5 * u), 0, 4).astype(int)][q]
    DEP = {'or': 1.2, 'verte': 3.6}
    def image(t):
        im = im0.copy(); [vide(im, n) for n in LX if t < DEP.get(n, 99) - .4]
        for n, d in DEP.items():
            if t > d - .7: cire(im, n, rampe(t, d - .7, d - .1) * .82 + .18 * rampe(t, d + .25, d + .4), t > d + .5)
        for n, d in DEP.items():
            u = t - d
            if 0 < u < 1.5: sceau(im, n, 190 * (1 - u / .3) ** 2 if u < .3 else 0 if u < .85 else 190 * ((u - .85) / .65) ** 2)
        k = rampe(t, 5.6, 7.2); fl = .5 + .5 * math.sin(t * 5) * math.sin(t * 3.1); cx, cy = 200 + 130 * k, 120 + 48 * k; d = np.hypot(xx - cx, (yy - cy) * 1.25); l = np.clip(1.06 - np.maximum(0, d - (190 - 128 * k) - 3 * fl) / (210 - 90 * k), .34, 1); l = np.round(l * 14) / 14
        im = np.uint8(np.clip(im * l[..., None] * np.array((1.04, .97, .84)), 0, 255)); return im
    return image


# ---------- Morne s'éteint ----------
@plan
def morne():
    h = 'morne'; T = table(h, ('vitre',)); hz = 164; sky = ciel(h, hz, (200, 150)); nu = nuees(h, hz, ((40, 74, 230, 48, 34), (360, 50, 210, 40, 41), (700, 84, 220, 50, 48), (1000, 52, 180, 36, 21)), 9); m1, m2 = monts(180, 92, 401, .5, (22, 50)), monts(200, 66, 402, .24, (26, 64)); yy, xx = np.mgrid[0:H, 0:LARGE]
    tv = np.zeros((H, LARGE), C.INDICE); y = 206 - 30 * np.exp(-((X_ - 130) / 50.) ** 2) - 42 * np.exp(-((X_ - 300) / 60.) ** 2) - 26 * np.exp(-((X_ - 452) / 44.) ** 2) + onde(3, 7, 2); k = yy >= y; tv[k] = P.tons('granit', N.taches(1.7 + .6 * N.bruit(H, LARGE, 5, 12, 5) + 1.2 * np.exp(-(yy - y) / 4), (1, 2, 3), 12))[k]; FE = []; r = random.Random(9)
    for i, (x, ht, l) in enumerate(((130, 78, 17), (300, 104, 21), (452, 70, 16))):
        b = int(y[x]) + 4
        for j in range(ht): w = l / 2 + 2.5 * (j < 8) ; a = int(x - w); z = int(x + w); tv[b - j, a:z] = P.i('granit', 2); tv[b - j, a:a + 4] = P.i('granit', 1); tv[b - j, z - 3:z] = P.i('granit', 3 + (j % 6 == 0))
        tv[b - ht - 9:b - ht, x - l // 2 - 3:x + l // 2 + 3] = P.i('granit', 1); tv[b - ht - 7:b - ht - 1, x - l // 2:x + l // 2] = P.i('granit', 0)
        for j in range(int(l * 1.5)): w = (l / 2 + 4) * (1 - j / (l * 1.5)); tv[b - ht - 10 - j, int(x - w):int(x + w) + 1] = P.i('cendre', 1 + (j % 5 == 0))
        FE += [(x - l // 2 + 1, b - ht - 7, l - 3, 6, 1.6 + 1.25 * i, 1)] + [(x - 1, b - q, 2, 4, 1.5 + 1.25 * i, 0) for q in (20, 42)]
    for i in range(64):                                        # un bourg au pied des tours
        x, b = r.randint(34, 560), 0; b = int(y[x]) + r.randint(10, 34); l, ht = r.randint(8, 14), r.randint(5, 9)
        if b > 246: continue
        tv[b - ht:b, x:x + l] = P.i('granit', 2); tv[b - ht:b, x + l - 3:x + l] = P.i('granit', 3)
        for j in range(5): tv[b - ht - 1 - j, x - 1 + j:x + l + 1 - j] = P.i('cendre', 1 + (j == 0))
        if r.random() < .75: FE.append((x + 2 + r.randint(0, 3), b - ht + 2, 2, 2, 1.0 + 3.2 * r.random(), 0))
    y3 = 250 + onde(8, 18, 3); av = np.zeros((H, LARGE), C.INDICE); av[yy >= y3] = P.i('cendre', 0)
    for _ in range(26):                                        # arbres nus
        x = r.randrange(LARGE); ht = r.randint(16, 46)
        for j in range(ht):
            X = int(x + 2 * math.sin(j * .16 + x)); av[int(y3[x]) - j, max(0, X):X + 1 + (j < ht * .4)] = P.i('cendre', 0)
            if j > 8 and j % 7 == x % 7: s = 1 if j % 2 else -1; [av.__setitem__((int(y3[x]) - j - q // 2 - q // 3, int(np.clip(X + s * q, 0, LARGE - 1))), P.i('cendre', 0)) for q in range(1, 5 + (ht - j) // 4)]
    def image(t):
        cam = 30 + 5 * t; im = sky[:, 30:30 + W].copy(); defile(im, nu, 5 * t); coller(im, T[m1], -int(cam * .15), 0, m1 > 0); coller(im, T[m2], -int(cam * .3), 0, m2 > 0); c = int(cam * .5); coller(im, T[tv], -c, 0, tv > 0)
        for x, y_, l, hh, fin, gr in FE:
            u = t - fin; on = u < 0 or (u < .28 and int(u * 14) % 2 == 0)
            if on:
                X = x - c; im[y_:y_ + hh, max(0, X):max(0, X + l)] = (255, 214, 126) if gr else (244, 178, 92)
                if gr:
                    q = np.hypot(np.arange(W)[None] - X - l / 2, (np.arange(H)[:, None] - y_ - 3) * 1.2)
                    for rr, kk in ((34, .10), (20, .16)): z = q < rr; im[z] = np.uint8(im[z] * (1 - kk) + np.array((255, 196, 110)) * kk)
        v = rampe(t, 4.0, 6.6); m = N_voile(t); k = m > 1.5 - 2.6 * v; im[k] = np.uint8(im[k] * .45 + np.array((20, 14, 36)) * .55); k = m > 2.3 - 2.6 * v; im[k] = np.uint8(im[k] * .4 + np.array((12, 9, 24)) * .6)
        coller(im, T[av], -int(cam), 0, av > 0); return im
    return image
_vo = N.bruit(H, 1400, 70, 46, 11) + .5 * N.bruit(H, 1400, 71, 15, 5) + np.linspace(-1.0, 1.0, H)[:, None]
def N_voile(t): d = int(16 * t); return _vo[:, d:d + W]


# ---------- La carte, vue du ciel ----------
def nuees_haut(graine):
    a = N.bruit(H, W * 2, graine, 34, 20) + .55 * N.bruit(H, W * 2, graine + 1, 12, 8) + .2 * N.bruit(H, W * 2, graine + 2, 4, 3); return a / a.std()
def poser_nuees(im2, a, d, seuil, nord=0.):
    """Nuages vus d'en haut, sur une image 960×540 : ombre portée, puis trois blancs."""
    a = np.roll(a, -int(d), 1)[:, :W]; a = a + nord * (np.exp(-np.hypot((np.arange(W)[None] - 246) / 105., (np.arange(H)[:, None] - 14) / 62.) ** 2.6)); z = np.repeat(np.repeat(a, 2, 0), 2, 1); o = np.roll(z, (16, 12), (0, 1)) > seuil; im2[o] = np.uint8(im2[o] * .74)
    for i, (s, c) in enumerate(((0, (176, 196, 220)), (.16, (212, 224, 238)), (.42, (238, 244, 250)), (.9, (250, 252, 254)))): im2[z > max(seuil + s, (-9, -1.3, -.5, .4)[i])] = c
    return im2
def cadre(im, x, y, l):
    """Extrait centré en (x, y), large de l, rendu en 960×540 : pixels nets même quand la caméra s'approche."""
    h = l * 9 / 16; x0, y0 = min(max(0, x - l / 2), im.width - l), min(max(0, y - h / 2), im.height - h)
    if l >= 960: return np.asarray(im.resize((960, 540), Image.BOX, (x0, y0, x0 + l, y0 + h)))
    a, b, c, d = int(x0), int(y0), min(im.width, int(x0 + l) + 2), min(im.height, int(y0 + h) + 2); k = 4 if l > 480 else 6; z = im.crop((a, b, c, d)).resize(((c - a) * k, (d - b) * k), 0); return np.asarray(z.resize((960, 540), Image.BOX, ((x0 - a) * k, (y0 - b) * k, (x0 - a + l) * k, (y0 - b + h) * k)))
def sans_portail(ca):
    a = np.asarray(ca).copy()
    for x, y, l, h, dx in ((708, 135, 26, 20, 74), (567, 584, 11, 13, -24)): a[y - h:y + h, x - l:x + l] = a[y - h:y + h, x - l + dx:x + l + dx]
    return Image.fromarray(a)
COMBE = (528, 571)                                             # Combe-aux-Hêtres sur la carte en ligne
@plan
def carte():
    ca = sans_portail(Image.open(os.path.join(IMG, 'carte-varennes-v6.png')).convert('RGB')); A, B = nuees_haut(5), nuees_haut(15)
    def image(t):
        u = doux(t / 8.6); im = cadre(ca, 420 + 300 * u, 330 + 150 * u, 620 + 790 * u).copy(); poser_nuees(im, B, 14 * t + 90, -1.6 + 4.9 * rampe(t, .6, 7.), 4.3 * rampe(t, 3, 7)); poser_nuees(im, A, 26 * t, -3.2 + 7.4 * rampe(t, .2, 6.))
        b = im[::2, ::2].copy(); vol(b, t, 40 + 50 * t, 190 - 12 * t + 9 * math.sin(t * 1.4)); k = (b != im[::2, ::2]).any(-1); k2 = np.repeat(np.repeat(k, 2, 0), 2, 1); o = np.roll(k2, (34, 22), (0, 1)); im[o] = np.uint8(im[o] * .7); im[k2] = np.repeat(np.repeat(b, 2, 0), 2, 1)[k2]; return im
    return image


def personne(im):
    """Retire du village les petites figures devant la maison d'Elodie : on ne montre aucun personnage de l'histoire."""
    a = np.asarray(im).copy()
    for x, y, l, h, dx, dy in DEVANT: a[y:y + h, x:x + l] = a[y + dy:y + dy + h, x + dx:x + dx + l]
    return Image.fromarray(a)
DEVANT = ((770, 169, 16, 17, 78, 0), (766, 181, 6, 5, 82, 0), (826, 165, 21, 17, 22, 0))


# ---------- Le retour à Combe-aux-Hêtres ----------
@plan
def combe():
    ca = sans_portail(Image.open(os.path.join(IMG, 'carte-varennes-v6.png')).convert('RGB')); v = Image.open(os.path.join(IMG, 'lieux', 'combe-aux-hetres-animee.webp')); I = []
    for i in range(v.n_frames): v.seek(i); I.append(personne(v.convert('RGB'))); I[i].paste(I[0].crop((764, 160, 788, 188)), (764, 160))      # coin fixe : sinon la hache repasse
    A, B = nuees_haut(5), nuees_haut(25); CH, TOIT = (800, 124), (793, 91)     # la maison d'Elodie et son faîte, dans l'image du village
    def image(t):
        if t < 3.1: u = doux(t / 3.3); l = 1410 * (300 / 1410) ** u; k = (1410 - l) / 1110; im = cadre(ca, 720 + (COMBE[0] - 720) * k, 480 + (COMBE[1] - 480) * k, l).copy()
        else: u = doux((t - 4.2) / 8.); l = 960 * (240 / 960) ** u; k = (960 - l) / 720; im = cadre(I[int(t * 8) % len(I)], 480 + (CH[0] - 480) * k, 270 + (CH[1] - 270) * k, l).copy()
        s = abs(t - 3.1); q = 6. * rampe(s, .05, 1.5) - 3.1
        if s < 1.5: poser_nuees(im, A, 20 * t, q); poser_nuees(im, B, 50 * t, q + .5)
        # l'hirondelle rentre : elle traverse le village et se pose sur le toit
        if t > 4.6:
            x = np.array((120., 400.)) ; f = doux((t - 4.6) / 6.6); px = -30 + (TOIT[0] + 30) * f; py = 470 - (470 - TOIT[1] + 5) * f - 46 * math.sin(math.pi * f); l = 960 * (240 / 960) ** doux((t - 4.2) / 8.); h = l * 9 / 16; k = (960 - l) / 720; x0 = min(max(0, 480 + (CH[0] - 480) * k - l / 2), 960 - l); y0 = min(max(0, 270 + (CH[1] - 270) * k - h / 2), 540 - h); X, Y = (px - x0) * 480 / l, (py - y0) * 480 / l
            b = np.zeros((H, W, 3), np.uint8); 
            if f < 1: vol(b, t, X, Y)
            else: a = POSEE; coller(b, a, int(X) - 9, int(Y) - 12)
            m = b.any(-1); m2 = np.repeat(np.repeat(m, 2, 0), 2, 1); im[m2] = np.repeat(np.repeat(b, 2, 0), 2, 1)[m2]
        return im
    return image
def _posee():
    g = ['.............dddd...', '............dddddd..', '...........ddddgggd.', '..........dddddggg..', '........dddddvvgg...', '.......dddddvvvv....', '.....ddddddvvvvv....', '...dddddddvvvvv.....', '.ddddddd.vvvvv......', 'dddddd....vvv.......', 'dd.ddd.....o.o......', '...dd......o.o......']
    a = np.zeros((12, 20, 4), np.uint8)
    for y, l in enumerate(g):
        for x, c in enumerate(l):
            if c != '.': a[y, x] = [*{'d': DOS, 'v': VENTRE, 'g': GORGE, 'o': (60, 44, 48)}[c], 255]
    a[2, 15, :3] = 250, 246, 236; return a
POSEE = _posee()
