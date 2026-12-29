"""Objets et souvenirs de l'aventure (demande de Théo, 27/12/2026).
- Inventaire d'Elodie : hache, cahier, bois à livrer, pot de baume, pierre à affûter, gland du Sporien, livre de Tobie, carnet du médecin, en 64 x 64 -> plateforme/img/aventure/objets/<nom>.png
- Objets posés dans les scènes et « souvenirs » (petits tableaux encadrés de 108 x 76 qui montrent ce qu'on raconte) -> plateforme/img/aventure/gestes/<nom>.png
Usage : python3 outils/aventure/objets.py [nom…]"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from decors_dialogue import *
import gestes as G
from PIL import Image, ImageDraw
OBJ = f'{DEST}/objets'; h1 = lambda c: hexa(c)
IMG = lambda t: Image.fromarray(np.dstack([t.a[..., :3], t.a[..., 3]]).astype(np.uint8), 'RGBA')
def T(w, h, ox=0, oy=0): return Toile(w, h, ox, oy)


# ---------------- inventaire ----------------
def hache():
    """La hache d'Elodie en grand : les couleurs de son sprite, le manche en hêtre, le lien de cuir."""
    t = T(64, 64); m = rampe('5a3018 7a4a24 a06a34 c89250 e4b878')
    for i in range(47):
        x = 14 + i * .62 + 2 * math.sin(i / 15); y = 59 - i
        for d, c in ((-2, 3), (-1, 4), (0, 3), (1, 2), (2, 1)): t.pt(round(x + d), y, m[c])
    for y in (49, 51, 53, 55): t.ligne(round(14 + (59 - y) * .62) - 2, y + 1, round(14 + (59 - y) * .62) + 2, y, R['cuivre'][1])
    a = rampe('2a303c 444c58 66707a 8c969e b4bec4 dce8ee f8fcff'); f = [(30, 8), (38, 10), (47, 4), (57, 5), (61, 15), (59, 27), (52, 33), (46, 24), (38, 22), (30, 21)]
    q = t.poly(f); t.peindre(q, tons(a, np.clip(.62 - (t.Y - 6) * .02, .1, .8))); bord = q & (t.X > 53 + ((t.Y - 17) / 8.) ** 2 * -1.2); t.peindre(bord, a[5]); t.ligne(59, 8, 60, 22, a[6]); t.ligne(34, 11, 47, 8, a[5]); t.ligne(33, 20, 45, 22, a[1])
    t.rect(34, 9, 40, 22, a[2]); t.rect(35, 9, 36, 22, a[4]); [t.rect(33, y, 41, y + 1, h1('d8a044')) for y in (11, 18)]; [t.pt(35, y, h1('ffe9a8')) for y in (11, 18)]
    return t.contour(h1('1c1420'))


def cahier():
    t = T(64, 64); c = rampe('3a1a14 5e2a1c 86402a a85c3a c88454'); p = rampe('a89a78 d8c8a0 f0e4c4 fff8e4')
    t.peindre(t.poly([(14, 12), (48, 8), (54, 52), (20, 57)]), p[1]); [t.ligne(49 + i // 2, 12 + i * 2, 51 + i // 2, 12 + i * 2, p[0]) for i in range(8)]
    for i in range(4): t.ligne(20, 54 + i // 2, 53, 50 + i // 2, p[2 - i % 2])
    q = t.poly([(11, 11), (45, 7), (51, 48), (17, 53)]); t.peindre(q, tons(c, np.clip(.62 - (t.X + t.Y - 40) * .008 + (alea(t.X // 2, t.Y // 2, 4) - .5) * .12, 0, .9)))
    t.ligne(12, 12, 45, 8, c[4]); t.peindre(t.poly([(11, 11), (17, 10), (23, 52), (17, 53)]), c[1]); t.ligne(17, 11, 23, 52, c[0])
    t.peindre(ell(t, 34, 27, 8, 9), c[3]); t.peindre(ell(t, 34, 27, 7, 8), h1('e8d8a8'));                                              # une feuille de hêtre séchée
    f = ell(t, 34, 27, 3.6, 6); t.peindre(f, h1('7a9a3c')); t.peindre(f & (t.X > 34), h1('5c7c30')); t.ligne(34, 21, 34, 35, h1('3e5420')); [t.ligne(34, 25 + i, 34 + s * 3, 23 + i, h1('3e5420')) for i in (0, 4) for s in (-1, 1)]
    t.ligne(45, 8, 51, 48, c[1]); t.peindre(t.poly([(14, 34), (49, 30), (49, 33), (15, 37)]), c[0]); t.ligne(14, 34, 49, 30, c[4]); t.rect(45, 28, 50, 35, h1('d8a044')); t.rect(46, 29, 47, 34, h1('ffe9a8'))
    t.ligne(52, 60, 58, 14, h1('e8e0d0'), 2); t.peindre(t.poly([(55, 12), (61, 5), (62, 20), (56, 34)]), h1('dfe6ee')); t.ligne(61, 7, 56, 32, h1('8c98ac')); t.ligne(52, 61, 53, 57, h1('241812'))
    return t.contour(h1('1c1010'))


def bois():
    """Trois bûches fendues, liées pour la livraison."""
    t = T(64, 64); e = rampe('3a2418 5a3a26 7c5434 9c7048'); c = rampe('a06a34 c89250 e4b878 f8dca0')
    for x, y in ((18, 44), (45, 44), (32, 25)):
        q = ell(t, x, y, 14.5, 13); t.peindre(q, tons(e, np.clip(.7 - (t.Y - y + 8) * .03, 0, .9))); t.peindre(ell(t, x, y, 11.6, 10.2), c[1]); t.peindre(ell(t, x - .6, y - .8, 10.4, 9), c[2])
        for r in (7.6, 4.4): d = ell(t, x, y, r, r * .88) & ~ell(t, x, y, r - 1, (r - 1) * .88); t.peindre(d, c[1])
        t.peindre(ell(t, x, y, 1.6, 1.5), c[0]); t.ligne(x, y, x + 8, y - 5, c[0]); t.ligne(x - 6, y - 7, x - 2, y - 9, c[3])
    for i in range(0, 60): 
        x = 2 + i; y = 33 + round(4 * math.sin(i / 59 * math.pi)); t.rect(x, y, x, y + 2, h1('d8c08a') if i % 4 < 2 else h1('a8884e')); t.pt(x, y + 3, h1('5a3a26'))
    t.peindre(ell(t, 32, 38, 4, 3.4), h1('e8d4a0')); t.ligne(30, 41, 25, 50, h1('d8c08a'), 2); t.ligne(34, 41, 38, 50, h1('a8884e'), 2)
    return t.contour(h1('1c1010'))


def baume():
    t = T(64, 64); v = rampe('22402c 33603c 4c8450 74aa68 a8d08c dcf0bc'); l = R['lin']
    t.peindre(ell(t, 32, 53, 27, 7), l[3]); t.peindre(t.poly([(5, 52), (12, 44), (52, 43), (59, 52), (48, 58), (18, 59)]), l[5]); t.ligne(10, 53, 22, 48, l[3]); t.ligne(54, 53, 44, 48, l[3]); t.ligne(16, 57, 46, 57, l[4])
    q = ell(t, 32, 38, 18, 15) & (t.Y < 51); t.peindre(q, tons(v, np.clip(.6 - (t.X - 27) * .025 - (t.Y - 34) * .012, 0, .95))); t.peindre(ell(t, 24, 33, 2.4, 5), v[5]); t.rect(20, 41, 44, 42, v[1]); [t.rect(x, 38, x + 1, 40, v[4]) for x in range(20, 45, 5)]
    t.rect(20, 22, 44, 26, v[2]); t.rect(20, 22, 44, 22, v[4]); t.peindre(t.poly([(17, 21), (21, 9), (43, 8), (48, 21), (40, 24), (24, 24)]), l[5]); t.peindre(t.poly([(36, 10), (43, 9), (47, 21), (40, 23)]), l[4]); t.ligne(27, 11, 25, 22, l[3]); t.ligne(34, 11, 35, 23, l[3])
    t.rect(19, 20, 46, 22, R['rougeet'][3]); t.rect(20, 20, 30, 20, R['rougeet'][5]); t.ligne(44, 22, 50, 30, R['rougeet'][3], 2); t.ligne(42, 22, 43, 31, R['rougeet'][4], 2)
    for i in range(6): t.ligne(9 + i, 48 - i * 2, 6 + (i % 2) * 7, 45 - i * 2, h1('74aa4c'))                                       # un brin d'herbe de soin
    return t.contour(h1('141c18'))


def pierre():
    t = T(64, 64); g = rampe('2c3440 48525e 6a7480 8e98a2 b2bcc4 d8e0e4'); l = R['lin']
    t.peindre(t.poly([(4, 48), (14, 34), (52, 32), (61, 46), (46, 57), (16, 58)]), l[5]); t.ligne(8, 48, 20, 42, l[3]); t.ligne(56, 47, 46, 42, l[3]); t.ligne(20, 55, 44, 54, l[4])
    t.peindre(t.poly([(10, 35), (44, 20), (57, 28), (23, 44)]), tons(g, np.clip(.72 - (t.X - 30) * .006 + (alea(t.X, t.Y, 6) - .5) * .16, 0, .95)))
    t.peindre(t.poly([(10, 35), (23, 44), (23, 52), (10, 43)]), g[1]); t.peindre(t.poly([(23, 44), (57, 28), (57, 36), (23, 52)]), tons(g, .38 + (alea(t.X, t.Y, 7) - .5) * .14)); t.ligne(10, 35, 44, 20, g[5]); t.ligne(23, 44, 57, 28, g[4])
    t.peindre(t.poly([(24, 35), (42, 26), (47, 29), (29, 38)]), g[5]); [t.ligne(18 + i * 7, 37 - i * 3, 24 + i * 7, 40 - i * 3, g[2]) for i in range(5)]                 # creusée par l'usage
    return t.contour(h1('14181e'))


# ---------------- souvenirs encadrés ----------------
LS, HS = 108, 76
def tableau(k):
    """Cadre de parchemin, coins coupés ; k = Toile de 100 x 68."""
    t = T(LS, HS); t.rect(1, 0, LS - 2, HS - 1, h1('241812')); t.rect(0, 1, LS - 1, HS - 2, h1('241812')); t.rect(2, 2, LS - 3, HS - 3, h1('ecdcb0')); t.rect(3, 3, LS - 4, HS - 4, h1('6b2f1d')); t.a[4:HS - 4, 4:LS - 4] = k.a[:HS - 8, :LS - 8]; return IMG(t)
def vue(f, n): return [tableau(f(i)) for i in range(n)]


def trois_clous(t, x, y, k, c, s):
    for i, (dx, dy) in enumerate(((0, -9), (-10, 7), (10, 7))):
        if i < k: t.peindre(ell(t, x + dx, y + dy, 4.2, 3.4), h1(s)); t.peindre(ell(t, x + dx, y + dy, 3, 2.3), h1(c)); t.ligne(x + dx - 2, y + dy + 3, x + dx + 2, y + dy + 3, R['neuf'][5])


def clous():
    """Le plancher de l'auberge : les trois trous apparaissent l'un après l'autre, à chaque pas."""
    def f(i):
        t = T(100, 68)
        for y in range(0, 68, 17): bois_tex(t, t.boite(0, y, 99, y + 16), 'bois', y + 3, 17, False, .56); t.rect(0, y, 99, y, R['bois'][0]); t.rect(0, y + 1, 99, y + 1, R['bois'][5])
        trois_clous(t, 26, 44, i, '160a08', '4a2814'); trois_clous(t, 72, 24, i - 3, '160a08', '4a2814'); return t
    return vue(f, 7)


TERRE = rampe('3e2620 5a3a2c 7a5640 9a7454 b8946c')
def terre(t, g=5):
    t.peindre(t.X >= 0, tons(TERRE, np.clip(.5 + (alea(t.X // 3, t.Y // 2, g) - .5) * .28 + (alea(t.X, t.Y, g + 1) - .5) * .12, 0, .95)))


def semelle(t, x, y, k=1.):
    a = ell(t, x - 7 * k, y, 11 * k, 7.6 * k); b = ell(t, x + 11 * k, y, 5.4 * k, 5.6 * k)
    for m in (a, b): t.peindre(m, TERRE[0]); t.peindre(m & np.roll(m, 2, 0), TERRE[1]); t.peindre(np.roll(m, 1, 0) & ~m, TERRE[4])


def bottes():
    """Les empreintes dans la terre : deux semelles, et sur chacune les trois clous."""
    def f(i):
        t = T(100, 68); terre(t); semelle(t, 32, 46, 1.55); semelle(t, 70, 21, 1.55)
        for (x, y), n in (((21, 46), i - 1), ((59, 21), i - 3)):
            if n > 0: [t.peindre(ell(t, x + a, y + b, 2.6, 2.4), h1('140a0a')) or t.pt(x + a - 1, y + b - 1, TERRE[3]) for a, b in ((-9, 0), (4, -6), (4, 6))]
        for x, y in ((8, 10), (92, 58), (14, 62), (46, 6)): [t.ligne(x + d, y, x + d * 2, y - 5, R['herbe'][3 + abs(d) % 2]) for d in (-2, 0, 2)]
        return t
    return vue(f, 6)


NOIRE = rampe('08060e 14101e 241c34 3c3054 6a5c8c')
def brin(t, x, y, h, p, r=NOIRE, g=0):
    pts = [(x + p * (j / h) ** 2, y - j) for j in range(h + 1)]
    for j, (a, b) in enumerate(pts): c = r[min(len(r) - 1, 1 + int(j / h * 3.9))]; t.pt(round(a), round(b), c); j < h * .6 and t.pt(round(a) + 1, round(b), r[1])


def traces():
    """Les pas de Clem avancent dans la clairière, puis s'arrêtent net ; autour, l'herbe noircit."""
    def f(i):
        t = T(100, 68); v = rampe('1c4a2c 2f6e36 4a8c3e 74ac48'); t.peindre(t.X >= 0, tons(v, np.clip(.5 + (alea(t.X // 3, t.Y // 2, 3) - .5) * .4, 0, .95)))
        t.peindre(t.poly([(0, 40), (30, 34), (62, 26), (66, 42), (34, 54), (0, 62)]), tons(TERRE, .55 + (alea(t.X // 2, t.Y, 3) - .5) * .3)); u = max(0, i - 5) / 3
        if u: d = np.hypot((t.X - 76) / 1.5, t.Y - 32) + (alea(t.X // 2, t.Y // 2, 8) - .5) * 9; t.peindre((d < 24 * u) & (d > 7), tons(NOIRE, .35 + (alea(t.X, t.Y // 2, 9) - .5) * .5))
        rng = np.random.default_rng(4)
        for _ in range(46):
            x, y = rng.integers(2, 98), rng.integers(8, 68); n = math.hypot((x - 76) / 1.5, y - 32) < 24 * u; brin(t, x, y, 6, rng.integers(-3, 4), NOIRE if n else v)
        for k in range(min(i, 5)): semelle(t, 9 + k * 13, 54 - k * 5 - 8 * (k % 2), .42)
        return t
    return vue(f, 9)


def herbe_noire():
    """L'herbe noire de tout près : elle ondule, un froid pâle en monte."""
    def f(i):
        t = T(100, 68); t.peindre(t.X >= 0, tons(rampe('0c1420 16222e 22343c 30484a'), np.clip(.85 - t.Y / 80 + (alea(t.X // 4, t.Y // 3, 2) - .5) * .15, 0, .95))); rng = np.random.default_rng(7)
        for r in range(4):
            for x in range(-2, 102, 4): xx = x + int(rng.integers(-2, 3)); h = int(rng.integers(20, 34)) - r * 3; brin(t, xx, 48 + r * 8, h, 5 * math.sin(xx / 11 + i * math.pi / 3) + int(rng.integers(-3, 4)))
        for x, g in ((18, 0), (47, .4), (79, .7)):
            for j in range(18):
                u = (j / 18); y = round(42 - 30 * ((i / 6 + g + u * .3) % 1)); X = x + round(5 * math.sin(j / 3 + i)); t.pt(X, y, h1('9ab4cc'))
        return t
    return vue(f, 6)


def biche():
    """La biche au lavoir : elle boit (0-3), relève la tête (4-5), et regarde sans voir (6-7)."""
    B = rampe('3a2018 6e4228 9c6438 c08850 e0b47c f8e4c0')
    def f(i):
        t = T(100, 68); p = R['pierre']; t.peindre(t.X >= 0, tons('pierre', .60 + (alea((t.X + 9 * ((t.Y // 9) % 2)) // 18, t.Y // 9, 3) - .5) * .22)); t.peindre((t.Y % 9 == 0) | ((t.X + 9 * ((t.Y // 9) % 2)) % 18 == 0), p[2])
        t.rect(0, 45, 99, 67, h1('3a88a4')); t.rect(0, 43, 99, 45, p[5]); t.rect(0, 46, 99, 46, h1('1e5a74'))
        for y, d in ((50, 0), (56, 7), (62, 3)): [t.rect((x + d + i * 2) % 100, y, (x + d + i * 2) % 100 + 6, y, h1('8cd0dc')) for x in range(0, 100, 21)]
        boit = i < 4; k = [0, 0, 0, 0, .5, 1, 1, 1][i]; L = lambda a, b: a + (b - a) * k
        for x0, x1 in ((80, 82), (70, 69)): t.ligne(x0, 32, x1, 43, B[2], 3)                                                     # pattes, derrière la margelle
        t.peindre(ell(t, 78, 24, 21, 11), tons(B, np.clip(.62 - (t.Y - 18) * .03, .2, .8))); [t.rect(x, y, x + 1, y, B[5]) for x, y in ((72, 17), (78, 15), (84, 18), (90, 17), (80, 20), (68, 20))]
        hx_, hy = L(38, 44), L(38, 13); nx, ny = 62, 22                                                                             # tête, naissance du cou
        q = t.poly([(nx - 3, ny - 8), (nx + 4, ny + 9), (hx_ + 6, hy + 6), (hx_ + 2, hy - 4)]); t.peindre(q, tons(B, np.clip(.6 - (t.Y - ny) * .012, .2, .8))); t.peindre(q & (t.Y > np.interp(t.X, [hx_, nx + 4], [hy + 4, ny + 6])), B[4])
        a = L(.95, .18); c, s = math.cos(a), math.sin(a); U, V = -(t.X - hx_) * c + (t.Y - hy) * s, (t.X - hx_) * s + (t.Y - hy) * c
        for e, (ux, uy) in ((1, (-8, -9)), (0, (-4, -11))): vx, vy = hx_ - (ux * c) + uy * s * .4, hy + ux * s + uy * c; t.ligne(hx_ + 3, hy - 3, vx, vy, B[1 + e * 2], 4); t.ligne(hx_ + 3, hy - 4, vx, vy + 1, B[4], 1)
        m = ((U - 3) / 12) ** 2 + (V / (6.4 - np.clip(U, 0, 14) * .24)) ** 2 < 1; t.peindre(m, tons(B, np.clip(.62 - V * .05, .2, .85))); t.peindre(m & (V > 2.4), B[5]); t.peindre(m & (U > 12.4), B[0])
        ex, ey = hx_ - 1 * c - 2 * s, hy + 1 * s - 2 * c
        if boit: t.peindre(ell(t, ex, ey, 1.8, 1.5), B[0]); [t.ligne(27 - r, 49, 27 + r, 49, h1('d8f4f4')) for r in (3 + i % 4 * 2,)]
        else: t.peindre(ell(t, ex, ey, 3, 2.7), B[0]); t.peindre(ell(t, ex, ey, 2, 1.8), h1('2a2030' if i < 6 else 'c8d0dc')); i >= 6 and t.pt(ex, ey, h1('ffffff' if i == 7 else 'e4ecf4'))
        if 3 < i < 6: [t.rect(30 + d, 26 + d * 2 + i * 3, 30 + d, 27 + d * 2 + i * 3, h1('8cd0dc')) for d in (0, 3)]
        if i >= 6: t.a[..., :3] = np.where(np.hypot(t.X - ex, t.Y - ey)[..., None] > 26, t.a[..., :3] * .72, t.a[..., :3])
        return t
    return vue(f, 8)


def oeil():
    """L'œil du loup : la colère s'éteint comme une bougie, il ne reste qu'un loup."""
    F = rampe('1c0e0a 3a1e12 5e341c 86502a b07a44 d8ac74')
    def f(i):
        t = T(100, 68); d = (t.X * .9 + t.Y * .5 + 5 * np.sin(t.Y / 5.)); t.peindre(t.X >= 0, tons(F, np.clip(.46 + .16 * np.sin(d / 3.1) + (alea(t.X // 2, t.Y // 3, 3) - .5) * .3 - np.abs(t.Y - 34) * .003, .05, .95)))
        u = max(0, 1 - i / 6); o = 15 - (0 if i < 7 else 4)
        q = t.poly([(17, 36), (32, 34 - o), (52, 32 - o), (74, 33), (84, 40), (64, 34 + o), (40, 36 + o)]); g = np.zeros_like(q)
        for a in range(-3, 4): g |= np.roll(q, a, 0) | np.roll(q, a, 1)
        t.peindre(g, F[0]); vif = rampe('a83010 e86818 ffb020 ffe880'); doux = rampe('6a4a20 96702e b89448 d4b870'); C0 = np.array([[a[j] * u + b[j] * (1 - u) for j in range(3)] for a, b in zip([list(x)[:3] for x in vif], [list(x)[:3] for x in doux])])
        r = np.hypot((t.X - 51) / 1.1, t.Y - 35); idx = np.clip((3.6 - r / 5.2), 0, 3).astype(int); m = q; t.a[..., :3][m] = C0[idx][m]; t.a[..., 3][m] = 255
        p = 3 + 4.5 * (1 - u); t.peindre(q & (np.hypot((t.X - 51) / p * 1., (t.Y - 35) / 12.) < 1), h1('0c0608')); t.peindre(ell(t, 45, 27, 2.4, 2) & q, h1('fff8e0'))
        if u: [t.ligne(51 + math.cos(a) * 9, 35 + math.sin(a) * 9, 51 + math.cos(a) * (12 + 5 * u), 35 + math.sin(a) * (12 + 5 * u), h1('ffe880')) for a in np.arange(0, 6.28, .9 + (i % 2) * .06) if u > .3]
        if 3 < i < 7:                                          # un fil de fumée, comme au bout d'une mèche
            for j in range(16): t.pt(51 + round(2.4 * math.sin(j / 2.6 + i)), 20 - j, h1('b8b0b0'))
        return t
    return vue(f, 9)


def ranch(loup=False):
    def f(i):
        t = T(100, 68); t.peindre(t.X >= 0, tons(rampe('46406e 7c5c8c c08494 f0b498 ffdca8'), np.clip(t.Y / 46, 0, .98))); v = rampe('16222e 20343a 2e4a44 426450')
        for x in range(-4, 104, 9): t.peindre(ell(t, x, 40 + 3 * math.sin(x), 8, 9), v[1])
        c = np.minimum(45, 44 - 5 * np.cos((t.X - 34) / 20.)); t.peindre(t.Y > c, tons(v, np.clip(.62 - (t.Y - 44) * .008 + (alea(t.X // 3, t.Y // 2, 2) - .5) * .25, 0, .95)))
        t.peindre(t.poly([(66, 42), (66, 27), (78, 17), (91, 27), (91, 43)]), h1('2c2430')); t.peindre(t.poly([(63, 28), (78, 15), (94, 28), (91, 29), (78, 19), (66, 29)]), h1('4a3a44')); t.rect(76, 32, 82, 43, h1('16121c'))
        for x in range(4, 100, 15): t.rect(x, 48, x + 2, 62, h1('4a3428')); t.rect(x, 48, x, 62, h1('7a5a40'))
        for y in (51, 57): t.rect(0, y, 99, y + 1, h1('5e4432')); t.rect(0, y, 99, y, h1('8a6848'))
        if loup:
            n = h1('140e18'); ouvre = (0, 1, 1, 1, 0)[i % 5]; t.peindre(t.poly([(22, 40), (24, 28), (31, 21), (37, 24), (39, 40)]), n); t.peindre(ell(t, 27, 36, 8, 6), n); t.ligne(36, 25, 37, 41, n, 3); t.ligne(20, 38, 12, 41, n, 3)      # assis, la tête au ciel
            t.peindre(t.poly([(30, 24), (32, 14), (43, 5 if ouvre else 8), (44, 8 if ouvre else 10), (38, 20), (37, 26)]), n); t.ligne(32, 16, 27, 14, n, 2); ouvre and t.ligne(39, 17, 45, 12, n, 2)
            for r in range(1, 1 + (i % 5) * ouvre): [t.pt(45 + r * 6 * math.cos(a), 7 + r * 6 * math.sin(a) * .8, h1('fff0d0')) for a in np.arange(-.9, .5, .09)]
        return t
    return vue(f, 5 if loup else 1)
def hurle(): return ranch(True)


# ---------------- objets posés dans les scènes (origine : milieu du bas) ----------------
def pile(): return [IMG((lambda t: (t.coller(tas_buches(4, 3), 32, 38), t)[1])(T(64, 40)))]


def froid():
    """Un souffle froid s'échappe du bois."""
    out = []
    for i in range(6):
        t = T(40, 40)
        for g in range(5):
            u = (i / 6 + g / 5) % 1; r = 1 + 3 * u; t.peindre(ell(t, 20 + 8 * math.sin(g * 2.3) * (.4 + u), 38 - 30 * u, r + 1, r * .7), h1('8cb0cc' if u > .5 else 'cfe6f4')) if u < .85 else None
        t.a[..., 3] = np.where(t.a[..., 3] > 0, 150, 0); out.append(IMG(t))
    return out


def terre_():
    """La terre ramenée sur la fissure, un peu plus à chaque coup de botte."""
    out = []
    for n in (0, 9, 15, 20):
        t = T(48, 20)
        if n: m = ell(t, 24, 14, n, 2 + n * .16) & ((alea(t.X, t.Y, 3) > .12) | (abs(t.X - 24) < n * .7)); t.peindre(m, tons(TERRE, np.clip(.62 - (t.Y - 13) * .06 + (alea(t.X // 2, t.Y, 5) - .5) * .4, 0, .95)))
        out.append(IMG(t))
    return out


def grince():
    """La marche qui grince : trois petits traits qui vibrent."""
    out = []
    for i in range(4):
        t = T(32, 24)
        for k, x in enumerate((8, 16, 24)): t.ligne(x + (i % 2), 18, x + (k - 1) * 4 - (i % 2), 6 + abs(k - 1) * 3, h1('fff4d0'), 2)
        out.append(IMG(t.contour(h1('3a2418'))))
    return out


def filet():
    """La lumière sous la porte : allumée, puis elle baisse et s'éteint."""
    out = []
    for u in (1, .92, .6, .25, 0):
        a = np.zeros((20, 48, 4), np.uint8); y, x = np.mgrid[0:20, 0:48]; a[3:5, 11:37] = (255, 224, 140, round(255 * u))
        d = np.clip(1 - np.abs(x - 23.5) / (13 + (y - 4) * .6), 0, 1) ** .4 * np.clip(1 - (y - 5) / 13, 0, 1); m = y > 4; a[m] = np.dstack([np.full_like(d, 255), np.full_like(d, 196), np.full_like(d, 96), d * 165 * u])[m]; out.append(Image.fromarray(a, 'RGBA'))
    return out


def brins(n=10):
    """Les brins d'herbe noirs : images 0-2 un seul, 3-5 dix, qui suivent le chemin."""
    out = []
    for i in range(6):
        t = T(140, 40); l = [(12, 33)] if i < 3 else [(12, 33), (34, 29), (43, 35), (56, 27), (66, 34), (78, 24), (88, 31), (99, 21), (111, 28), (124, 19), (131, 25)]
        for k, (x, y) in enumerate(l):
            t.peindre(ell(t, x, y, 6, 2), h1('0c1a18')); [brin(t, x + d, y, 9 + (d * 3 + k) % 5, d * 1.3 + 1.6 * math.sin(i * 2.1 + k + d)) for d in ((0,) if not k else (-3, -1, 1, 3))]
            if (i + k) % 3 == 0: t.pt(x + 2, y - 13, h1('8c7cc0')); t.pt(x - 2, y - 11, h1('6a5c8c'))
        out.append(IMG(t))
    return out


def charrette():
    """La charrette du ranch, assez longue pour un grand loup ; paille au fond."""
    t = T(216, 60, 108, 56); b = R['bois']; paille = t.boite(-84, -29, 78, -24); t.peindre(t.boite(-84, -30, 78, -24), tons('or', .55 + (alea(t.X, t.Y // 2, 2) - .5) * .6))
    bois_tex(t, t.boite(-88, -25, 82, -14), 'bois', 2, 6, False, .56); t.rect(-88, -25, 82, -25, b[5]); t.rect(-88, -14, 82, -13, b[0]); [t.rect(x, -26, x + 3, -13, b[2]) or t.rect(x, -26, x, -13, b[5]) for x in (-88, -46, -4, 38, 79)]
    t.ligne(82, -18, 106, -8, b[3], 3)
    for cx in (-52, 46):
        d = np.hypot(t.X - cx, t.Y + 14); t.peindre((d < 15) & (d > 11), b[2]); t.peindre((d < 15) & (d > 14), R['fer'][3]); t.peindre((d < 12) & (d > 11), b[5])
        for a in np.arange(0, math.pi, math.pi / 4): t.ligne(cx - 11 * math.cos(a), -14 - 11 * math.sin(a), cx + 11 * math.cos(a), -14 + 11 * math.sin(a), b[4], 2)
        t.peindre(d < 3.4, R['fer'][4])
    return [IMG(t.contour())]


def loup():
    """Le grand loup, un bandage au flanc : il dort (0-1), ouvre un œil (2), relève la tête (3), se lève (4), saute (5)."""
    P = G.CL.P
    def une(n, bas=0, **q):
        a, r = P.pose(**{**P.POSES[n], **q}); im = Image.new('RGBA', (230, 120)); im.paste(Image.fromarray(a).crop((0, 20, 230, 140)), (0, bas)); m = im.copy().load(); x, y = r['flanc'][1][:2]
        for i in range(-3, 6):                                 # bande de tissu serrée autour du flanc
            for j in range(-44, 44):
                X, Y = round(x + i + 8 + j * .12), round(y - 20 + j)
                if 0 <= X < 230 and 0 <= Y < 120 and m[X, Y][3] and sum(m[X, Y][:3]) > 60: im.putpixel((X, Y), tuple(int(c) for c in h1(('b8a8a4', 'ded2c0', 'f6eedc')[1 + (i % 4 == 0) - (i == 5 or j % 7 == 0)]))[:3] + (255,))
        return im
    return [une('gisant'), une('gisant', epaule=(P.POSES['gisant']['epaule'][0], P.POSES['gisant']['epaule'][1] + 1)), une('gisant_oeil'), une('releve', gueule=.05), une('guette'), une('bond1', gueule=.05)]


# ---------- objets et souvenirs du chapitre 2 ----------
def gland():
    """Le gland du Sporien : sa cupule tressée, une feuille de chêne."""
    t = T(64, 64)
    f = rampe('1e3a20 2e5a2c 4a7e3a 74a850 a8d078')
    q = t.poly([(6, 50), (10, 41), (8, 35), (17, 36), (19, 28), (27, 34), (34, 30), (36, 40), (45, 43), (39, 49), (42, 57), (32, 55), (25, 60), (21, 54), (12, 57), (13, 51)]); t.peindre(q, tons(f, np.clip(.62 - (t.Y - 34) * .014 + (alea(t.X // 2, t.Y // 2, 8) - .5) * .12, 0, .95))); t.ligne(9, 50, 38, 42, f[4])
    for x in (16, 23, 30): t.ligne(x, 49 - (x - 16) // 4, x + 4, 39 - (x - 16) // 5, f[1]); t.ligne(x, 49 - (x - 16) // 4, x + 5, 55 - (x - 16) // 4, f[1])
    g = rampe('4a2814 7c4a1e b07a30 dca84c f4d488 fff4c8'); u, v = (t.X - 36) * .86 + (t.Y - 34) * .5, -(t.X - 36) * .5 + (t.Y - 34) * .86
    c = (np.hypot(u / 12.5, (v - 3) / 17.) < 1) | ((np.abs(u) < 1.8) & (v > 18) & (v < 23)); t.peindre(c, tons(g, np.clip(.66 - u * .032 - np.abs(v) * .006, .02, .95))); t.peindre((np.hypot((u + 5) / 2.2, (v - 6) / 6.) < 1) & c, g[5])
    k = rampe('2c1a12 4e3220 7a5230 a87a48 d0a870'); m = (np.hypot(u / 15., (v + 8) / 9.5) < 1) & (v < -2); t.peindre(m, tons(k, np.clip(.6 - u * .03 + .22 * (((u + 60) // 3 + (v + 60) // 3) % 2 - .5), 0, .95))); t.peindre((np.abs(u) < 1.9) & (v < -16) & (v > -24), k[1]); t.peindre((np.abs(v + 2) < 1.2) & (np.abs(u) < 14.6), k[0])
    return t.contour(h1('1c1010'))


def livre_tobie():
    """« L'histoire d'un vieil homme et de la mer » : couverture usée, une barque dorée, le fil rouge entre deux pages."""
    t = T(64, 64); c = rampe('38121a 5c2024 7a342e 9c4c3c c06e50'); p = rampe('a89a78 d8c8a0 f0e4c4 fff8e4'); o = rampe('8a5a24 d8a044 ffe9a8')
    t.peindre(t.poly([(13, 11), (50, 7), (56, 53), (19, 58)]), p[1]); [t.ligne(51 + i // 3, 11 + i * 3, 53 + i // 3, 11 + i * 3, p[0]) for i in range(13)]; [t.ligne(20, 55 + i // 2, 55, 51 + i // 2, p[2 - i % 2]) for i in range(4)]
    t.peindre(t.poly([(10, 10), (47, 6), (53, 49), (16, 54)]), tons(c, np.clip(.6 - (t.X + t.Y - 40) * .007 + (alea(t.X // 2, t.Y // 2, 14) - .5) * .14, 0, .9))); t.ligne(11, 11, 47, 7, c[4]); t.peindre(t.poly([(10, 10), (16, 9), (22, 53), (16, 54)]), c[0]); t.ligne(16, 10, 22, 52, c[1])
    for y in (17, 41): t.ligne(11 + (y - 10) // 7, y, 17 + (y - 10) // 7, y - 1, o[1], 2)
    for a, b in (((21, 13), (44, 11)), ((44, 11), (48, 44)), ((48, 44), (26, 47)), ((26, 47), (21, 13))): t.ligne(*a, *b, o[0])
    t.peindre(ell(t, 38, 19, 4, 4), o[1]); t.peindre(ell(t, 37, 18, 2.4, 2.4), o[2])                                       # le soleil bas
    t.peindre(t.poly([(26, 32), (43, 30), (39, 36), (30, 37)]), o[1]); t.ligne(26, 32, 43, 30, o[2]); t.ligne(34, 31, 33, 18, o[1]); t.peindre(t.poly([(32, 19), (32, 29), (25, 30)]), o[2]); t.peindre(t.poly([(35, 20), (40, 28), (36, 29)]), o[1])      # la barque
    for y, d in ((39, 0), (42, 2)): [t.pt(x, round(y - (x - 26) * .1 + (0, 0, 1, 1)[(x + d) % 4]), o[1 if y < 41 else 0]) for x in range(27, 46)]                 # la mer
    f = rampe('8c1420 d62830 f46a60'); t.ligne(41, 7, 42, 2, f[1], 2); t.ligne(46, 51, 48, 60, f[1], 2); t.ligne(48, 60, 45, 63, f[1]); t.ligne(48, 60, 52, 62, f[0]); t.pt(46, 53, f[2])
    return t.contour(h1('1c1010'))


def carnet():
    """Le vrai carnet du médecin : toile grise, coins de cuir, une serrure, des feuillets qui dépassent."""
    t = T(64, 64); c = rampe('262c3a 3c4658 56647a 74869c 98aabc'); p = rampe('a89a78 d8c8a0 f0e4c4 fff8e4'); k = rampe('3a1e14 5e3220 86502e a87444')
    t.peindre(t.poly([(16, 9), (52, 12), (49, 57), (13, 54)]), p[1]); [t.ligne(50, 14 + i * 3, 53, 14 + i * 3, p[0]) for i in range(13)]
    t.peindre(t.poly([(40, 5), (56, 9), (53, 22), (38, 18)]), p[3]); t.ligne(43, 9, 52, 11, p[0]); t.ligne(42, 13, 51, 15, p[0])                                                # un feuillet glissé dedans
    t.peindre(t.poly([(12, 8), (48, 11), (45, 55), (9, 52)]), tons(c, np.clip(.62 - (t.X + t.Y - 40) * .007 + ((t.X + t.Y) % 3 == 0) * .05 + (alea(t.X // 2, t.Y // 2, 24) - .5) * .1, 0, .9))); t.ligne(12, 8, 48, 11, c[4]); t.peindre(t.poly([(12, 8), (18, 9), (15, 53), (9, 52)]), k[1]); t.ligne(18, 9, 15, 53, k[0])
    t.peindre(t.poly([(39, 10), (48, 11), (47, 20)]), k[2]); t.peindre(t.poly([(46, 45), (45, 55), (36, 54)]), k[2])
    d = np.hypot((t.X - 31) / 9., (t.Y - 26) / 8.); t.peindre(t.boite(21, 17, 41, 35), p[2]); t.peindre(np.abs(d - .72) < .13, p[3]); t.peindre((np.abs(d - .72) < .1), h1('8c98ac'))                          # l'étiquette : un cercle
    for a in np.arange(0, 6.3, .7): t.ligne(31 + 8.5 * math.cos(a), 26 + 7.5 * math.sin(a), 31 + 10 * math.cos(a + .3), 26 + 9 * math.sin(a + .3), h1('241c34'))
    t.peindre(t.poly([(11, 39), (47, 42), (47, 46), (11, 43)]), k[0]); t.ligne(11, 39, 47, 42, k[3]); t.rect(39, 37, 48, 48, h1('d8a044')); t.rect(40, 38, 41, 47, h1('ffe9a8')); t.rect(43, 41, 45, 43, h1('241812')); t.rect(44, 43, 44, 46, h1('241812'))
    return t.contour(h1('141018'))


def bottes_creuses():
    """Les pas sur la crête : deux devant, deux derrière ; ceux de derrière et de devant s'enfoncent plus que ceux d'un homme seul."""
    def f(i):
        t = T(100, 68); terre(t, 12)
        for k, (x, y) in enumerate(((76, 20), (74, 50), (28, 19), (26, 50))):
            if i <= k: continue
            semelle(t, x, y, 1.5); a = ell(t, x - 10.5, y, 13.5, 9); t.peindre(a, h1('2a1812')); t.peindre(a & ~np.roll(a, 3, 0), h1('160c0a')); t.peindre(np.roll(a, 2, 0) & ~a & ~ell(t, x + 16.5, y, 8, 8.4), TERRE[4])
            [t.peindre(ell(t, x - 10.5 + u, y + v, 2.2, 2), h1('080404')) for u, v in ((-6, 0), (4, -4), (4, 4))]
        if i > 4: g = h1('ffe9a8' if i % 2 else 'd8a044'); [t.ligne(x, 35, x + 5, 35, g) for x in range(20 + i % 2 * 3, 82, 11)]
        return t
    return vue(f, 7)


OBJETS = {'gland': gland, 'livre-tobie': livre_tobie, 'carnet': carnet} | dict(hache=hache, cahier=cahier, bois=bois, baume=baume, pierre=pierre)
SCENES_ = {f.__name__.strip('_').replace('_', '-'): f for f in (clous, bottes, traces, herbe_noire, biche, oeil, hurle, ranch, pile, froid, terre_, grince, filet, brins, charrette, loup, bottes_creuses)}
if __name__ == '__main__':
    os.makedirs(OBJ, exist_ok=True)
    for n in sys.argv[1:] or [*OBJETS, *SCENES_]:
        if n in OBJETS: IMG(OBJETS[n]()).save(f'{OBJ}/{n}.png'); print(n)
        else: G.ecrire(n, SCENES_[n]())
