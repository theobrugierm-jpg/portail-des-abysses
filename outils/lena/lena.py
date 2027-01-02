"""Léna, peintre et voleuse d'ombre venue de Morne, sprite de combat 64x64 (02/01/2027, fiche de Théo).
Trois traits : carré noir à frange qui rebique, deux dagues-pinceaux, taches de peinture. Petite : 48 px de haut.
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Usage : python3 outils/lena/lena.py [dossier]"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
CHEV = R('0b0914 1b1729 2f2945 51476e 9384b4')
PEAU = R('6e2c34 b0604e e09a78 f6c8a4 fee6cc')
ACIER = R('1c1830 4a4470 8f8fc0 dcdcf4 ffffff')
OMBRE = R('140a26 2e1656 5a2c9c 9a5cdc d8b0fc')
CUIR = R('20121a 47262a 74423a a66c4c')
OR = R('7a4a14 e0a83c fce49c')
BOIS = R('3c1a1c 8a4a30 c88450')
NOIR = R('0e0c18 211d33 363050 544c74')
TACHES = R('f0c030 30b8b0 f06048')
C = {'q': hx('2e2348')}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (OR, 'xyz'), (TACHES, 'JQE'), (BOIS, '678'), (CUIR, 'wvVk'),
             (R('120c1e 1c4c9c 4ca8f0 fcfcfc ee9a86'), 'nTtWr')):
    C.update(zip(l, r))
TENUES = {  # haut (4 tons), accent (4 tons), bas (4 tons)
    'blouse': dict(haut=R('6a5068 b8a0a8 eadccc fffaf0'), acc=R('3a1038 7a2466 b8408c e87cb8'), bas=NOIR),
    'veste': dict(haut=R('3a0c2c 7c1c50 b83470 ec6c98'), acc=R('6a5068 b8a0a8 eadccc fffaf0'), bas=NOIR),
    'manteau': dict(haut=R('221c34 47405e 6e6688 a09ab4'), acc=R('6c2410 b0481c e88030 fcb860'), bas=NOIR),
}
TETE = """
.......qq...............
........qaqqqqqq........
.......qqbbhhbbbqq......
......qbbhhhhhhhbbq.....
.....qbbhhHHhhhhbbq.....
....qabhhHHHhhHhhbbq....
....qabhhHhhhhhHhhbq....
...qabbhhhbhhhbhhhbbq...
..qaabhhhbhhhbbhhbhbq...
.o.oabhhbbhhbabhhbhbo...
...oabhbbahhbabhbabbo...
..oabbhbaabbaCabbabbo...
..oabbbaaCabCCaaCCuao...
..oabbbaunnnCCCnnnuao...
.ooabbbauWnTCCCWnTCao...
.oabhbbauWttCCCWttCao...
.oabhbbauuCCCCuCCCCabo..
.oabhbbaaurCCCCCCruabo..
oabhhbbaamuCCCCCCuabbo..
oabhbbaoaamuCCCCmaabbho.
oahbbao.oa.llll.oaabhbo.
ohbbao...o......ooaabbbo
obao..............ooaabo
.oo.................ooo.
"""
CLIN = {13: '..oabbbaunnnCCCCCCuao...', 14: '.ooabbbauWnTCCCCnCCao...', 15: '.oabhbbauWttCCCnCnCao...'}
PINCEAU = """
.EE.....
EEJE....
EJEyy...
.Eyyz...
..yz78..
....678.
.....678
......67
"""
POING = """
.mmmm.
mCccCl
muuCCl
mCcCul
muuCul
.llll.
"""
POING_BAS = """
.mmmm.
mCcCcl
mCuCul
luCuul
.llll.
"""
BOTTE = """
.xyyyzx..
.wVVkkw..
.wvVVkw..
..wvVkw..
..wvVkw..
..wvVVww.
.wvVVVkkw
.wvvVVVVw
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


MAIN_LOIN, MAIN_PRES = (48, 36), (15, 44)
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


def couches(im, quoi, tenue='veste', ph=0, clin=False):
    T = TENUES[tenue]; H, A, B = T['haut'], T['acc'], T['bas']; p = im.load()
    def taches(*l):
        for x, y, k in l:
            if p[x, y][3]: p[x, y] = TACHES[k]
    if quoi == 'ombre_loin':
        trait(im, [(12, 50, 1.5), (5, 42, 2.6), (5, 30, 3.2), (12, 20, 3.2), (20, 13, 2.8), (29, 8, 2), (37, 7, 1)], ph)
    if quoi == 'flaque':
        d = ImageDraw.Draw(im); d.ellipse((12, 59, 50, 63), fill=OMBRE[0]); d.ellipse((17, 60, 46, 62), fill=OMBRE[1])
        for x, l in ((11, 4), (51, 5), (54, 2)): d.line((x, 61, x + l - 2, 61), fill=OMBRE[1])
    if quoi == 'pan':
        if tenue == 'manteau':
            forme(im, [(25, 42), (34, 43), (32, 52), (27, 56), (24, 54), (19, 59), (17, 55), (11, 57), (16, 50), (21, 46)], H,
                  [(1, (22, 46), (14, 56), (19, 55), (25, 46)), (3, (28, 45), (24, 53)), (1, (30, 45), (28, 54))])
        if tenue == 'veste':
            forme(im, [(23, 41), (28, 43), (24, 48), (19, 53), (19, 49), (13, 50), (18, 45)], A, [(1, (22, 44), (15, 49), (19, 48)), (3, (24, 43), (20, 50))])
        if tenue == 'blouse':
            forme(im, [(23, 41), (27, 43), (22, 50), (18, 55), (18, 49), (13, 49), (18, 44)], A, [(1, (21, 44), (15, 48), (19, 48)), (3, (24, 43), (19, 51))])
    if quoi == 'bras_loin':
        dague(im, *MAIN_LOIN, 62)
        if tenue == 'blouse': membre(im, [(43, 40, 1.9), (47, 37, 1.7)], PEAU)
        membre(im, [(37, 35, 2.5), (41.5, 41, 2.3), (45.5, 38.5, 2)] if tenue != 'blouse' else [(37, 35, 3), (42, 40, 3.3)], H)
        grille(im, 45, 33, POING)
    if quoi == 'jambe_loin':
        membre(im, [(34, 48, 3.3), (39.5, 51, 2.8), (39, 56, 2.2)], B); grille(im, 35, 54, BOTTE)
    if quoi == 'jambe_pres':
        membre(im, [(29, 48, 3.5), (25.5, 51.5, 2.9), (23, 56, 2.3)], B); grille(im, 19, 54, BOTTE)
        if tenue != 'manteau': p[26, 50] = p[27, 50] = PEAU[3]; p[26, 51] = PEAU[2]                     # accroc au genou
    if quoi == 'buste':
        forme(im, [(28, 31), (36, 31), (38, 35), (36, 41), (38, 46), (32, 48), (26, 46), (27, 41), (26, 35)], NOIR, [(1, (28, 34), (28, 46)), (3, (35, 34), (34, 41))])
        forme(im, [(29, 29), (35, 29), (35, 33), (32, 35), (29, 33)], PEAU, [(1, (29, 30), (35, 30), (35, 31), (29, 31))])
        if tenue == 'veste':
            forme(im, [(25, 33), (30, 32), (30, 41), (26, 42), (24, 37)], H, [(1, (26, 35), (26, 41)), (3, (29, 34), (29, 39))])
            forme(im, [(34, 32), (38, 32), (40, 36), (38, 41), (35, 40)], H, [(3, (37, 34), (37, 39))])
        if tenue == 'blouse':
            forme(im, [(25, 33), (29, 33), (32, 36), (35, 33), (39, 33), (39, 38), (37, 42), (40, 48), (36, 49), (32, 48), (28, 50), (24, 48), (26, 42), (24, 37)], H,
                  [(1, (26, 35), (27, 42), (26, 48)), (1, (30, 38), (30, 42)), (1, (34, 43), (35, 48)), (3, (37, 35), (35, 41)), (3, (30, 44), (29, 48)), (3, (37, 44), (38, 47))])
        if tenue == 'manteau':
            forme(im, [(25, 33), (30, 32), (31, 42), (28, 53), (23, 54), (26, 42), (24, 37)], H, [(1, (26, 35), (27, 42), (25, 52)), (3, (29, 35), (29, 42))])
            forme(im, [(34, 32), (38, 32), (40, 36), (38, 42), (41, 49), (36, 47), (35, 41)], H, [(3, (37, 34), (37, 46))])
    if quoi == 'ceinture':
        forme(im, [(26, 41), (38, 41), (38, 44), (26, 44)], A if tenue != 'veste' else CUIR, [(3, (31, 42), (36, 42))])
        grille(im, 31, 41, 'yzy\nyxy\nyyy'); grille(im, 35, 43, 'yy.yy\n55.QQ\nJJ.QQ\nww.ww'.replace('5', 'J'))     # fioles de peinture
        taches(*((29, 47, 2), (30, 46, 2), (37, 46, 1)) if tenue == 'blouse' else ())
    if quoi == 'bras_pres':
        dague(im, *MAIN_PRES, 205, pommeau=False)
        if tenue == 'blouse': membre(im, [(20, 41, 2), (16, 44, 1.8)], PEAU)
        membre(im, [(26, 35, 2.8), (21, 40, 2.4), (18, 43, 2)] if tenue != 'blouse' else [(26, 35, 3.2), (21.5, 39.5, 3.5)], H)
        grille(im, 12, 42, POING_BAS)
        taches(*{'blouse': ((22, 38, 1), (23, 38, 1), (22, 39, 1), (20, 41, 0), (25, 36, 2)), 'veste': ((22, 39, 0), (21, 40, 0), (24, 37, 1)), 'manteau': ((22, 39, 1), (23, 37, 2))}[tenue])
    if quoi == 'col':
        if tenue == 'veste':                                                    # capuche rabattue
            forme(im, [(23, 31), (28, 30), (31, 34), (28, 36), (23, 35)], H, [(1, (24, 33), (28, 34)), (3, (25, 32), (28, 32))])
            forme(im, [(34, 33), (36, 30), (40, 31), (39, 34), (36, 35)], H, [(3, (37, 32), (38, 32))])
        if tenue == 'manteau':                                                  # écharpe
            forme(im, [(25, 31), (29, 30), (36, 30), (39, 31), (39, 34), (34, 36), (28, 36), (25, 34)], A, [(1, (27, 34), (34, 35)), (3, (30, 32), (37, 32))])
            forme(im, [(25, 32), (22, 33), (15, 31), (10, 34), (15, 35), (21, 37), (26, 35)], A, [(1, (24, 35), (16, 33)), (3, (23, 34), (16, 32))])
        if tenue == 'blouse':
            forme(im, [(27, 31), (30, 32), (32, 34), (35, 32), (37, 31), (38, 33), (34, 36), (33, 39), (31, 36), (26, 34)], A, [(3, (34, 34), (36, 33)), (1, (28, 33), (31, 35))])
    if quoi == 'tete':
        g = TETE.strip('\n').split('\n')
        if clin: g = [CLIN.get(i, l) for i, l in enumerate(g)]
        grille(im, 21, 12, '\n'.join(g)); grille(im, 17, 15, PINCEAU)
        taches((31, 29, 1), (32, 29, 1))
    if quoi == 'eclats':
        for x, y, k in ((9, 54, 2), (3, 50, 3), (41, 9, 2), (44, 12, 3), (2, 24, 2), (56, 40, 2)):
            y += round(math.sin(2 * math.pi * (ph + x / 9)))
            p[x, y] = OMBRE[k]; p[x, y + 1] = OMBRE[1]
    return im


ORDRE = ('ombre_loin', 'flaque', 'eclats', 'pan', 'bras_loin', 'jambe_loin', 'jambe_pres', 'buste', 'ceinture', 'col', 'bras_pres', 'tete')
SOL = ('flaque', 'jambe_loin', 'jambe_pres')        # ce qui ne bouge pas ; le reste est 2 px plus bas : elle est petite et ramassée
MAGIE = ('ombre_loin', 'flaque', 'eclats')
def dessine(tenue='veste', magie=True, ph=0, clin=False, quoi=ORDRE):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi and (magie or c not in MAGIE): im.alpha_composite(couches(Image.new('RGBA', (N, N)), c, tenue, ph, clin), (0, 0 if c in SOL else 2))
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
    for t in TENUES:
        dessine(t, False).save(f'{d}/lena-{t}.png'); dessine(t).save(f'{d}/lena-{t}-ombre.png')
        bande(attente(t)).save(f'{d}/lena-{t}-attente.png')
    dague_objet().save(f'{d}/dague-lena.png'); dague_objet(True).save(f'{d}/dague-lena-eveillee.png')
