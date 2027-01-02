"""Léna, peintre et voleuse d'ombre venue de Morne, sprite de combat 64x64 (02/01/2027, fiche de Théo).
Trois traits : chignon noir à frange, tenu par un pinceau, deux dagues-pinceaux, taches de peinture. Petite mais adulte : 48 px de haut, la taille d'Elodie (Théo).
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Usage : python3 outils/lena/lena.py [dossier]"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
CHEV = R('06050b 0e0d16 191823 2c2c3e 666c8c')
PEAU = R('6e2c34 b0604e e09a78 f6c8a4 fee6cc')
ACIER = R('1c1830 4a4470 8f8fc0 dcdcf4 ffffff')
OMBRE = R('140a26 2e1656 5a2c9c 9a5cdc d8b0fc')
CUIR = R('140e16 2c1c24 4c3030 7a5040')
OR = R('7a4a14 e0a83c fce49c')
BOIS = R('3c1a1c 8a4a30 c88450')
NOIR = R('0e0c18 211d33 363050 544c74')
TACHES = R('f0c030 30b8b0 f06048')
C = {'s': hx('a8b0c8'), '1': hx('146a68'), 'q': hx('14131e')}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (OR, 'xyz'), (TACHES, 'JQE'), (BOIS, '678'), (CUIR, 'wvVk'),
             (R('120c1e 1c4c9c 4ca8f0 fcfcfc ee9a86'), 'nTtWr')):
    C.update(zip(l, r))
TENUES = {  # manteau, accent (écharpe, ceinture), vêtement du dessous
    'route': dict(haut=R('1c1a2c 3c3a54 62627e 9698b4'), acc=R('6c2410 b0481c e88030 fcb860')),
    'cape': dict(haut=R('1e1424 42304c 684e70 9c80a0'), acc=R('5c0e1c 9c1c2c d43c40 f88070')),
    'doublure': dict(haut=R('0e1220 20283e 364460 62789a'), acc=R('0c3c44 14706c 2cb0a4 90e8d0')),
}
SIMPLES = ('chemise', 'tunique', 'veste')
TENUES.update({
    'chemise': dict(haut=R('08070e 16151f 262534 44445c'), acc=CUIR, bas=R('1c1a26 3a3644 58525e 7c7480')),
    'tunique': dict(haut=R('260e34 4a2060 6e3488 9c5cb4'), acc=CUIR, bas=NOIR),
    'veste': dict(haut=R('1e1c2c 403e56 666480 9a9ab6'), acc=R('6c2410 b0481c e88030 fcb860'), bas=NOIR),
})
POSES = {  # main (x, y, angle de la dague), épaule > coude > poignet, jambes : hanche > genou > cheville, coin de la botte
    'route': dict(loin=(47, 33, 66), bl=[(36, 31, 2.1), (40.5, 37, 1.9), (45, 34.5, 1.6)], pres=(16, 41, 206), bp=[(25, 31, 2.3), (21, 37, 2), (18, 40.5, 1.7)],
                  jl=[(33, 47, 3.2), (37.5, 52, 2.6), (37, 57, 2)], bo=(34, 54), jp=[(28, 47, 3.4), (25, 52, 2.7), (23.5, 57, 2)], bq=(20, 54)),
    'cape': dict(loin=(44, 29, 82), bl=[(36, 31, 2.1), (41, 36.5, 1.9), (43.5, 32, 1.6)], pres=(21, 43, 236), bp=[(25, 31, 2.3), (19.5, 37, 2), (21, 41.5, 1.7)],
                 jl=[(33, 47, 3.2), (36, 52, 2.6), (36, 57, 2)], bo=(33, 54), jp=[(28, 47, 3.4), (28, 52, 2.7), (26.5, 57, 2)], bq=(23, 54)),
    'doublure': dict(loin=(45, 42, -38), bl=[(36, 31, 2.1), (40, 37, 1.9), (43.5, 40.5, 1.6)], pres=(16, 41, 222), bp=[(25, 31, 2.3), (20.5, 36.5, 2), (17.5, 40.5, 1.7)],
                     jl=[(33, 47, 3.2), (36.5, 52, 2.6), (37.5, 57, 2)], bo=(34, 54), jp=[(28, 47, 3.4), (26, 52, 2.7), (25, 57, 2)], bq=(21, 54)),
}
_d = POSES['doublure']                                                        # épaules plus basses : le cou se voit
POSES.update(chemise=dict(_d, bl=[(36, 32.5, 1.9)] + _d['bl'][1:], bp=[(25, 32.5, 2.1)] + _d['bp'][1:]), tunique=POSES['cape'], veste=POSES['route'])
TETE = """
......qqqqqqq.......
....qqbhbbbhbqq.....
...qbhhbbhhhbhbq....
..qbhhbbhHHhhbhbq...
..qbhbbhHhhbhhhbqq..
..obhbabhhbbhbhhbbq.
..obbabbhbabhCbhbaqo
..obbbabhbaCbCabhbo.
..oabbbabaCbCCbabo.o
..oabllaunnnCCnnaoo.
...obmClbWnTCCWTo.o.
...oamCubCtTCCtTo...
....olmlbCCCCuCCl...
....oaslbCCCCCCCl...
....oWblCuCCCCCl....
....o..lmuCCCul.....
...o....lmmml.......
....o...............
"""
CLIN = {9: '..oabllaunnnCCCCaoo.', 10: '...obmClbWnTCCnCo.o.', 11: '...oamCubCtTCnCno...'}
CHIGNON = """
...qqq..
.qqbhhq.
qhHqbbhq
qhhbabbo
obbbaao.
.oabao..
..ooo...
"""
PINCEAU = """
.............8
............8.
...........87.
..........87..
.........87...
........87....
.......87.....
......87......
.....87.......
....87........
..zyy.........
.QyyJ.........
QQQy..........
1QQ...........
.1............
"""
POING = """
.mmm.
mCcCl
muCCl
mCcul
.lll.
"""
ENCOLURE = """
..lmmml...
..lmmml...
..lCCul...
..lCCul...
.lCCCCul..
lCCuCuCCul
.CCCCCCCu.
.uCCCCCCu.
"""
BOTTE = """
.yxyyz..
.wvVVk..
.wvVVw..
.wvVkw..
..wvVw..
..wvVVw.
.wvvVVkw
.wvvVVVkw
.wwwwwwww
"""


def grille(im, x0, y0, g, c=C):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch in c and 0 <= x0 + i < im.width and 0 <= y0 + j < im.height: p[x0 + i, y0 + j] = c[ch]


def forme(im, pts, r, zones=()):
    """Tissu : aplat, zones (ton, points...) posées au pixel, contour d'un pixel."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), r[2]); d = ImageDraw.Draw(t)
    for k, *pl in zones:
        c = k if isinstance(k, tuple) else r[k]
        d.polygon(pl, fill=c) if len(pl) > 2 else d.line(pl * (2 if len(pl) == 1 else 1), fill=c)
    c, p = t.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]: p[x, y] = c[x, y] if dans(x - 1, y) and dans(x + 1, y) and dans(x, y - 1) and dans(x, y + 1) else r[0]


def membre(im, pts, r):
    """Membre en tronçons (x, y, rayon) : clair en haut à droite, sombre en bas à gauche, contour."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya) or 1
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / g ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray:
                    v = (dx * .8 - dy * .6) / ray; val[x, y] = 3 if v > .3 else 1 if v < -.45 else 2
    p = im.load()
    for (x, y), k in val.items():
        p[x, y] = r[k] if all((x + a, y + b) in val for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) else r[0]


def dague(im, x, y, ang, encre=2, pommeau=True):
    """Dague-pinceau : lame d'encre à fil clair, garde dorée, manche de bois, touffe de poils au pommeau. (x, y) = la main."""
    a = math.radians(ang); ux, uy = math.cos(a), -math.sin(a); p = im.load()
    def pose(t, s, c):
        q = (round(x + ux * t - uy * s), round(y + uy * t + ux * s))
        if 0 <= q[0] < N and 0 <= q[1] < N: p[q] = c
    val = [i * .25 for i in range(-34, 70)]
    for t in val:
        if t < -2 and not pommeau: continue
        for k in range(-16, 17):
            s = k * .25
            if 3.5 <= t <= 15.5:                                          # lame en feuille, pointe vive
                l = 2 * (1 - max(0, (t - 7.5) / 8.6) ** 1.6) if t > 5 else 1.5
                if abs(s) <= l: pose(t, s, ACIER[3] if t > 14.2 else ACIER[0] if s > l - .9 else ACIER[4] if s < -l + .9 and 6 < t < 12 else ACIER[3] if s < -l + 1 else ACIER[2] if s < 0 else ACIER[1])
            elif 2.5 <= t < 3.5 and abs(s) <= 2.9: pose(t, s, OR[1] if s > -1.5 else OR[2])
            elif -3.5 <= t < 2.5 and abs(s) <= .9: pose(t, s, BOIS[1] if s > 0 else BOIS[2])
            elif -4.5 <= t < -3.5 and abs(s) <= 1.2: pose(t, s, OR[1])
            elif -8.5 <= t < -4.5 and abs(s) <= 1.7 * (1 - ((-4.5 - t) / 4.2) ** 2) + .3: pose(t, s, OMBRE[encre if s > 0 else min(encre + 1, 4)])


def trait(im, pts, ph=0):
    """Coup de pinceau d'ombre : épais au départ, poils secs à la fin, coulures."""
    p = im.load(); n = 160
    for i in range(n):
        u = i / (n - 1); k = u * (len(pts) - 1); j = min(int(k), len(pts) - 2); v = k - j
        P = [pts[max(j - 1, 0)], pts[j], pts[j + 1], pts[min(j + 2, len(pts) - 1)]]
        x, y, e = (.5 * (2 * b + (c - a) * v + (2 * a - 5 * b + 4 * c - d) * v * v + (3 * b - a - 3 * c + d) * v ** 3) for a, b, c, d in zip(*P))
        q = pts[min(j + 1, len(pts) - 1)]; g = math.dist(q[:2], pts[j][:2]) or 1
        nx, ny = -(q[1] - pts[j][1]) / g, (q[0] - pts[j][0]) / g
        m = -e
        while m <= e:
            brin = round((m + e) * 1.0)
            sec = u > .62 and (brin * 7 % 5) / 5 * .5 + .55 < u          # les poils s'arrêtent à des longueurs différentes
            q2 = (round(x + nx * m), round(y + ny * m))
            if not sec and 0 <= q2[0] < N and 0 <= q2[1] < N:
                onde = (u * 2 - ph + brin * .13) % 1
                p[q2] = OMBRE[1 if abs(m) > e - .9 else 3 if onde < .16 else 2 if brin % 3 == 1 else 1]
            m += .4


def couches(im, quoi, tenue='route', ph=0, clin=False):
    T, P = TENUES[tenue], POSES[tenue]; H, A, B = T['haut'], T['acc'], T.get('bas', NOIR); p = im.load()
    def bras(l):                                                                # manche longue, ou courte sur bras nu
        if tenue not in ('chemise', 'tunique'): return membre(im, l, H)
        membre(im, l, PEAU); (xa, ya, r), (xb, yb, q) = l[:2]; k = .55 if tenue == 'chemise' else .95
        membre(im, [(xa, ya, r + .3), (xa + (xb - xa) * k, ya + (yb - ya) * k, 2.7 if tenue == 'chemise' else q + .5)], H)
    def taches(*l):
        for x, y, k in l:
            if p[x, y][3]: p[x, y] = TACHES[k]
    if quoi == 'ombre_loin':
        x, y = P['pres'][0] - 5, P['pres'][1] + 5
        trait(im, [(x, y, 1.2), (5, 38, 2.2), (4, 27, 2.8), (9, 16, 2.8), (17, 8, 2.4), (26, 4, 1.8), (35, 3, .9)], ph)
    if quoi == 'flaque':
        d = ImageDraw.Draw(im); d.ellipse((14, 60, 48, 63), fill=OMBRE[0]); d.ellipse((18, 61, 44, 62), fill=OMBRE[1]); d.line((9, 62, 12, 62), fill=OMBRE[1]); d.line((49, 61, 53, 61), fill=OMBRE[1])
    if quoi == 'pan':                                                           # basques, derrière les jambes
        if tenue == 'route':
            forme(im, [(25, 40), (36, 40), (39, 50), (35, 49), (33, 54), (29, 51), (26, 57), (22, 54), (17, 59), (16, 54), (10, 55), (16, 49), (21, 44)], H[:1] + [H[0]] + [H[1]] + [H[2]],
                  [(3, (23, 45), (16, 53), (20, 52)), (1, (26, 44), (25, 55)), (1, (22, 47), (18, 57))])
        if tenue == 'cape':
            forme(im, [(24, 28), (29, 30), (25, 40), (22, 50), (18, 48), (15, 53), (13, 48), (9, 49), (13, 41), (18, 33)], H,
                  [(1, (21, 33), (13, 47), (16, 49)), (3, (25, 31), (19, 46)), (1, (26, 33), (21, 48))])
        if tenue == 'doublure':
            pts = [(25, 40), (36, 40), (42, 49), (44, 57), (38, 55), (34, 57), (28, 56), (22, 59), (14, 57), (17, 49), (21, 44)]
            forme(im, pts, OMBRE[:3] + OMBRE[3:4], [(1, (28, 44), (24, 57), (32, 56), (33, 44))])
            d = ImageDraw.Draw(im)                                                                          # la fresque qu'elle a peinte dedans
            for c, *l in ((hx('f0c030'), (17, 55), (21, 52), (24, 47)), (hx('f06048'), (18, 57), (23, 54), (25, 49)), (hx('30b8b0'), (18, 51), (22, 47), (24, 44)),
                          (hx('f06048'), (37, 47), (40, 51), (41, 55)), (hx('f0c030'), (37, 50), (39, 54)), (hx('30b8b0'), (37, 44), (41, 49), (42, 54))): d.line(l, fill=c)
    if quoi == 'bras_loin':
        x, y, g = P['loin']; dague(im, x, y, g, pommeau=g > 0); bras(P['bl'])
        if tenue == 'cape': membre(im, [(42, 35.5, 1.8), P['bl'][2]], CUIR)
        grille(im, x - 2, y - 2, POING)
    if quoi == 'jambe_loin': membre(im, P['jl'], B); grille(im, *P['bo'], BOTTE)
    if quoi == 'jambe_pres': membre(im, P['jp'], B); grille(im, *P['bq'], BOTTE)
    if quoi == 'buste':
        if tenue != 'chemise': forme(im, [(28, 24), (33, 24), (33, 30), (30, 32), (27, 30)], PEAU[:1] + PEAU[2:3] + PEAU[3:4], [(1, (28, 25), (33, 25), (33, 27), (28, 27))])
        if tenue != 'chemise': forme(im, [(26, 29), (29, 30), (34, 30), (36, 31), (37, 34), (34, 39), (36, 44), (31, 46), (25, 44), (27, 39), (25, 34)], NOIR, [(1, (27, 33), (28, 43)), (3, (34, 33), (35, 34))])
        if tenue in SIMPLES: forme(im, [(27, 40), (34, 40), (36, 44), (31, 46), (25, 44)], B, [(1, (27, 42), (26, 44)), (3, (33, 42), (34, 44)), (1, (31, 43), (31, 45))])
        if tenue == 'route':                                                    # long manteau ouvert, cintré
            forme(im, [(24, 29), (28, 29), (30, 34), (29, 39), (29, 45), (25, 53), (21, 51), (24, 44), (26, 39), (24, 34)], H, [(1, (25, 33), (27, 39), (23, 50)), (3, (28, 32), (28, 37)), (3, (27, 43), (24, 50))])
            forme(im, [(33, 29), (37, 30), (38, 34), (36, 39), (39, 46), (39, 51), (35, 47), (34, 39), (34, 34)], H, [(3, (37, 32), (35, 38)), (3, (37, 44), (38, 48))])
        if tenue == 'cape':                                                     # gilet lacé
            forme(im, [(25, 31), (28, 31), (31, 35), (34, 31), (36, 32), (37, 35), (35, 39), (36, 42), (31, 44), (26, 42), (27, 39), (25, 35)], CUIR, [(1, (26, 33), (27, 41)), (3, (35, 34), (34, 40))])
            for y in (36, 38, 40): p[30, y] = p[32, y] = OR[1]; p[31, y + 1] = OR[0]
        if tenue == 'doublure':                                                 # redingote boutonnée
            forme(im, [(24, 29), (28, 29), (31, 33), (34, 30), (37, 30), (38, 34), (35, 39), (37, 45), (33, 46), (31, 42), (29, 47), (24, 46), (26, 39), (24, 34)], H,
                  [(1, (25, 33), (27, 39), (25, 45)), (3, (36, 32), (35, 36), (34, 38)), (1, (31, 34), (31, 42)), (3, (28, 41), (27, 45)), (3, (35, 42), (36, 44))])
            for y in (34, 36, 38): p[33, y] = OR[2]; p[29, y] = OR[1]
        if tenue == 'chemise':                                                  # haut noir ajusté, encolure carrée
            forme(im, [(25, 32), (27, 32), (27, 34), (34, 34), (34, 32), (36, 32), (37, 35), (34, 39), (34, 41), (27, 41), (27, 39), (24, 34)], H, [(1, (25, 33), (27, 40)), (3, (36, 33), (34, 38)), (3, (30, 35), (31, 35)), (1, (30, 37), (32, 37))])
            grille(im, 26, 27, ENCOLURE)
        if tenue == 'tunique':                                                  # tunique droite, fendue sur le côté
            forme(im, [(25, 29), (29, 29), (31, 32), (33, 29), (36, 30), (37, 34), (34, 39), (36, 43), (38, 49), (31, 51), (23, 49), (25, 43), (27, 39), (24, 34)], H,
                  [(1, (25, 33), (27, 39), (26, 48)), (1, (30, 42), (29, 49)), (3, (36, 33), (34, 38)), (3, (34, 42), (35, 48)), (1, (31, 33), (31, 36)), (3, (28, 43), (27, 48))])
        if tenue == 'veste':                                                    # veste courte, fermée
            forme(im, [(25, 29), (29, 29), (33, 30), (36, 30), (37, 34), (34, 39), (35, 42), (26, 42), (27, 39), (24, 34)], H, [(1, (25, 33), (27, 41)), (3, (36, 33), (34, 38)), (0, (32, 33), (31, 41)), (3, (30, 33), (29, 40))])
    if quoi == 'ceinture' and tenue in SIMPLES:
        forme(im, [(27, 39), (34, 39), (35, 41), (26, 41)], CUIR); d = ImageDraw.Draw(im); d.line((28, 40, 33, 40), fill=CUIR[2]); p[30, 40] = p[31, 40] = OR[1]; p[30, 39] = p[31, 39] = OR[2]
    elif quoi == 'ceinture':
        forme(im, [(26, 38), (36, 38), (36, 41), (26, 41)], CUIR if tenue != 'cape' else A, [(3, (31, 39), (35, 39))])
        grille(im, 30, 38, 'yzy\nyxy\nyyy'); grille(im, 34, 40, 'yy.yy\nJJ.QQ\nJE.QQ\nww.ww')                 # fioles de peinture
        if tenue == 'cape': forme(im, [(26, 40), (29, 41), (28, 48), (25, 53), (24, 47)], A, [(1, (26, 43), (25, 50)), (3, (28, 42), (27, 47))])
    if quoi == 'bras_pres':
        x, y, g = P['pres']; dague(im, x, y, g, pommeau=False); bras(P['bp'])
        if tenue == 'cape': membre(im, [(20, 39, 1.9), P['bp'][2]], CUIR)
        grille(im, x - 2, y - 2, POING)
        taches(*{'route': ((21, 37, 1), (22, 36, 1), (20, 39, 0), (24, 32, 2)), 'cape': ((20, 36, 0), (22, 34, 1)), 'doublure': ((19, 39, 2), (20, 38, 2), (21, 36, 0)), 'chemise': (), 'tunique': ((26, 46, 1), (27, 46, 1), (26, 47, 1)), 'veste': ((21, 37, 1), (22, 36, 1))}[tenue])
    if quoi == 'col':
        if tenue == 'route':                                                    # écharpe au vent
            forme(im, [(25, 29), (20, 28), (14, 27), (7, 31), (11, 32), (8, 36), (15, 35), (20, 32), (26, 32)], A, [(1, (25, 31), (19, 31), (11, 34)), (3, (22, 29), (14, 28), (11, 30))])
            forme(im, [(25, 28), (28, 26), (34, 26), (37, 28), (36, 31), (31, 33), (26, 32)], A, [(1, (26, 31), (31, 32), (35, 30)), (3, (29, 28), (35, 28))])
        if tenue == 'cape':                                                     # demi-cape sur l'épaule, col, broche
            forme(im, [(24, 28), (29, 27), (34, 27), (37, 29), (35, 32), (30, 33), (27, 37), (21, 38), (20, 33)], H, [(1, (23, 34), (26, 35), (29, 31)), (3, (24, 30), (22, 34)), (3, (30, 29), (35, 29))])
            grille(im, 31, 30, '.z.\nyEy\n.x.')
        if tenue == 'doublure':                                                 # haut col doublé de turquoise
            forme(im, [(24, 30), (23, 25), (27, 26), (31, 32), (28, 33)], H, [(A[2], (26, 27), (29, 31)), (A[1], (26, 28), (28, 31))])
            forme(im, [(36, 30), (35, 27), (33, 28), (32, 32), (34, 33)], H, [(A[2], (34, 29), (33, 31))])
        if tenue == 'veste':                                                    # petit foulard noué
            forme(im, [(26, 28), (29, 27), (34, 27), (36, 29), (33, 32), (31, 34), (29, 32)], A, [(1, (28, 30), (31, 33)), (3, (30, 29), (34, 29))])
    if quoi == 'tete':
        g = TETE.strip('\n').split('\n')
        if clin: g = [CLIN.get(i, l) for i, l in enumerate(g)]
        grille(im, 14, 5, PINCEAU); grille(im, 19, 8, CHIGNON); grille(im, 20, 12, '\n'.join(g))
        taches((29, 25, 1), (30, 25, 1))
    if quoi == 'eclats':
        for x, y, k in ((9, 54, 2), (3, 47, 3), (41, 5, 2), (45, 9, 3), (2, 20, 2), (57, 40, 2)):
            y += round(math.sin(2 * math.pi * (ph + x / 9)))
            p[x, y] = OMBRE[k]; p[x, y + 1] = OMBRE[1]
    return im


ORDRE = ('ombre_loin', 'flaque', 'eclats', 'pan', 'bras_loin', 'jambe_loin', 'jambe_pres', 'buste', 'ceinture', 'bras_pres', 'col', 'tete')
SOL = ('flaque', 'jambe_loin', 'jambe_pres')        # ce qui ne bouge pas quand elle respire
MAGIE = ('ombre_loin', 'flaque', 'eclats')
def dessine(tenue='route', magie=True, ph=0, clin=False, quoi=ORDRE):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi and (magie or c not in MAGIE): im.alpha_composite(couches(Image.new('RGBA', (N, N)), c, tenue, ph, clin), (0, 0 if c in SOL else 3))
    return im


def attente(tenue, magie=True, n=8):
    """Boucle : le buste respire d'un pixel, l'ombre coule le long du coup de pinceau, un clin d'oeil."""
    images = []
    for i in range(n):
        im = Image.new('RGBA', (N, N)); bas = 1 if n // 4 <= i < 3 * n // 4 else 0
        for c in ORDRE:
            fixe = c in SOL or c in MAGIE or c == 'pan'
            im.alpha_composite(dessine(tenue, magie, i / n, i in (4, 5), (c,)), (0, 0 if fixe else bas))
        images.append(im)
    return images


def dague_objet(eveillee=False):
    """La dague-pinceau en sprite d'objet 64x64, pointe en haut à droite. Éveillée : l'encre d'ombre coule et perle."""
    im = Image.new('RGBA', (N, N)); p = im.load(); val = {}
    G, O = ACIER, OMBRE
    for y in range(N):
        for x in range(N):
            t, s = (x - y + 61) / 2 ** .5, (x + y - 63) / 2 ** .5               # t : le long de l'arme, s : vers le bas à droite
            if 36 <= t < 84:                                                    # lame en feuille
                l = 3.6 + 1.9 * math.sin(math.pi * min(1, (t - 36) / 26)) if t < 62 else 3.6 * max(0, 1 - ((t - 62) / 22) ** 1.5)
                if abs(s) > l: continue
                if t < 42 and abs(s) < 1: c = O[3 if eveillee else 1]           # gouttière où monte l'encre
                elif t < 68 and abs(s) < .8: c = O[3 if eveillee and int(t) % 7 < 3 else 2 if eveillee else 0]
                elif s < 0: c = G[4] if s < -l + 1.5 and 48 < t < 66 else G[3] if s < -l + 1.9 or int(t + s) % 19 == 3 else G[2]
                else: c = (O[1] if s > l - 2.2 else O[2]) if eveillee else G[1] if s < l - 1.2 or int(t) % 11 < 4 else G[2]
                val[x, y] = (c, G[0] if s > 0 else G[1])
            elif 32 <= t < 36:                                                  # garde : deux volutes de laiton
                if abs(s) <= 8.5 - abs(t - 34) * .8: val[x, y] = (OR[2] if s < -3 and t > 33.5 else OR[1] if s < 4 else hx('b87828'), OR[0])
            elif 15 <= t < 32:                                                  # manche de pinceau, renflé au milieu
                l = 1.7 + 1.1 * math.sin(math.pi * (t - 15) / 17)
                if abs(s) <= l: val[x, y] = (TACHES[1] if 25 <= t < 27 else TACHES[0] if 23 <= t < 24.5 else BOIS[2] if s < -.2 else BOIS[1], BOIS[0])
            elif 10 <= t < 15:                                                  # virole
                if abs(s) <= 2.7: val[x, y] = (OR[0] if 12 <= t < 13 else OR[2] if s < -.6 else OR[1], OR[0])
            elif 0 <= t < 10:                                                   # touffe de poils
                l = 3.5 * (1 - ((8 - t) / 8.4) ** 2) ** .5 if t < 8 else 3.2
                if abs(s) <= l: val[x, y] = (O[4] if s < -1.6 and t > 3 else O[3] if int(s * 1.5 + 9) % 3 else O[2], O[0])
    for (x, y), (c, b) in val.items():
        p[x, y] = c if all((x + i, y + j) in val for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) else (G[3] if b == G[1] else b)
    if eveillee:
        for x, h in ((49, 6), (43, 9), (37, 4)):                                # coulures, depuis le bord de la lame
            y = max(b for a, b in val if a == x)
            for j in range(h):
                for i in (0, 1):
                    p[x + i, y + j] = O[3 if i == 0 and j > h - 3 else 2 if i == 0 else 1]
            p[x, y + h] = O[1]
        for x, y in ((45, 42), (50, 33), (58, 17), (34, 14), (41, 7)):
            p[x, y] = O[4]; p[x + 1, y] = O[3]; p[x, y + 1] = O[2]; p[x + 1, y + 1] = O[1]
    return im


def bande(images):
    w = Image.new('RGBA', (len(images) * N, N))
    for i, k in enumerate(images): w.paste(k, (i * N, 0))
    return w


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '/tmp/lena'
    os.makedirs(d, exist_ok=True)
    for t in SIMPLES:
        dessine(t, False).save(f'{d}/lena-{t}.png'); dessine(t).save(f'{d}/lena-{t}-ombre.png')
        bande(attente(t)).save(f'{d}/lena-{t}-attente.png')
    dague_objet().save(f'{d}/dague-lena.png'); dague_objet(True).save(f'{d}/dague-lena-eveillee.png')
