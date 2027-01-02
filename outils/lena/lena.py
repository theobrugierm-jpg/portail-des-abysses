"""Léna, peintre et mage d'ombre venue de Morne, sprite de combat 64x64 (fiche de Théo, tenue choisie le 02/01/2027).
Trois traits : chignon noir tenu par un pinceau, frange balayée, deux dagues-pinceaux.
Petite mais adulte : 48 px au sommet du crâne, la taille d'Elodie. Tête étroite, cou fin, épaules basses, taille marquée.
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Usage : python3 outils/lena/lena.py [dossier, par défaut outils/sprites-ia] -> lena.png, lena-ombre.png, lena-attente.png,
        dague-lena-endormie.png, dague-lena-eveillee.png, lena-pieces/*.png"""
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
TACHES = R('f0c030 30b8b0 f06048')
C = {'s': hx('a8b0c8'), '1': hx('146a68'), 'q': hx('14131e')}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (OR, 'xyz'), (TACHES, 'JQE'), (BOIS, '678'), (CUIR, 'wvVk'),
             (R('120c1e 1c4c9c 4ca8f0 fcfcfc ee9a86'), 'nTtWr')):
    C.update(zip(l, r))
HAUT = R('08070e 16151f 262534 44445c')
PANTALON = R('1c1a26 3a3644 58525e 7c7480')
# main (x, y, angle de la dague) ; bras : épaule > coude > poignet (x, y, rayon) ; jambe : hanche > genou > cheville
LOIN, BRAS_LOIN = (45, 42, -38), [(36, 32.5, 1.9), (40, 37, 1.9), (43.5, 40.5, 1.6)]
PRES, BRAS_PRES = (16, 41, 222), [(25, 32.5, 2.1), (20.5, 36.5, 2), (17.5, 40.5, 1.7)]
JAMBE_LOIN, JAMBE_PRES = [(33, 46, 3.2), (36.5, 52, 2.6), (37.5, 57, 2)], [(28, 46, 3.4), (26, 52, 2.7), (25, 57, 2)]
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


def bras(im, l):
    """Bras nu, puis manche courte bouffante sur la moitié du bras."""
    membre(im, l, PEAU); (xa, ya, r), (xb, yb, _) = l[:2]
    membre(im, [(xa, ya, r + .3), (xa + (xb - xa) * .55, ya + (yb - ya) * .55, 2.7)], HAUT)


def couches(im, quoi, ph=0, clin=False):
    p = im.load()
    if quoi == 'ombre_loin':
        trait(im, [(11, 46, 1.2), (5, 38, 2.2), (4, 27, 2.8), (9, 16, 2.8), (17, 8, 2.4), (26, 4, 1.8), (35, 3, .9)], ph)
    if quoi == 'flaque':
        d = ImageDraw.Draw(im); d.ellipse((14, 60, 48, 63), fill=OMBRE[0]); d.ellipse((18, 61, 44, 62), fill=OMBRE[1]); d.line((9, 62, 12, 62), fill=OMBRE[1]); d.line((49, 61, 53, 61), fill=OMBRE[1])
    if quoi == 'eclats':
        for x, y, k in ((9, 54, 2), (3, 47, 3), (41, 5, 2), (45, 9, 3), (2, 20, 2), (57, 40, 2)):
            y += round(math.sin(2 * math.pi * (ph + x / 9)))
            p[x, y] = OMBRE[k]; p[x, y + 1] = OMBRE[1]
    if quoi == 'dague_loin': dague(im, *LOIN, pommeau=False)
    if quoi == 'dague_pres': dague(im, *PRES, pommeau=False)
    if quoi == 'bras_loin': bras(im, BRAS_LOIN); grille(im, LOIN[0] - 2, LOIN[1] - 2, POING)
    if quoi == 'bras_pres': bras(im, BRAS_PRES); grille(im, PRES[0] - 2, PRES[1] - 2, POING)
    if quoi == 'jambes':
        membre(im, JAMBE_LOIN, PANTALON); grille(im, 34, 54, BOTTE); membre(im, JAMBE_PRES, PANTALON); grille(im, 21, 54, BOTTE)
    if quoi == 'buste':                                                          # hanches, haut ajusté, encolure carrée
        forme(im, [(27, 40), (34, 40), (36, 44), (31, 46), (25, 44)], PANTALON, [(1, (27, 42), (26, 44)), (3, (33, 42), (34, 44)), (1, (31, 43), (31, 45))])
        forme(im, [(25, 32), (27, 32), (27, 34), (34, 34), (34, 32), (36, 32), (37, 35), (34, 39), (34, 41), (27, 41), (27, 39), (24, 34)], HAUT,
              [(1, (25, 33), (27, 40)), (3, (36, 33), (34, 38)), (3, (30, 35), (31, 35)), (1, (30, 37), (32, 37))])
        grille(im, 26, 27, ENCOLURE)
    if quoi == 'ceinture':
        forme(im, [(27, 39), (34, 39), (35, 41), (26, 41)], CUIR); ImageDraw.Draw(im).line((28, 40, 33, 40), fill=CUIR[2])
        p[30, 40] = p[31, 40] = OR[1]; p[30, 39] = p[31, 39] = OR[2]
    if quoi == 'pinceau': grille(im, 14, 5, PINCEAU)
    if quoi == 'chignon': grille(im, 19, 8, CHIGNON)
    if quoi == 'tete':
        g = TETE.strip('\n').split('\n')
        if clin: g = [CLIN.get(i, l) for i, l in enumerate(g)]
        grille(im, 20, 12, '\n'.join(g)); p[29, 25] = p[30, 25] = TACHES[1]       # un trait de peinture sur la joue
    return im


ORDRE = ('ombre_loin', 'flaque', 'eclats', 'dague_loin', 'bras_loin', 'jambes', 'buste', 'ceinture', 'dague_pres', 'bras_pres', 'pinceau', 'chignon', 'tete')
SOL, MAGIE, COIFFE = ('flaque', 'jambes'), ('ombre_loin', 'flaque', 'eclats'), ('pinceau', 'chignon', 'tete')
def dessine(magie=False, quoi=ORDRE, ph=0, clin=False, souffle=0):
    """Assemble les couches. Le buste descend de 2 px, la tête de 3 : c'est ce qui règle la longueur du cou."""
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c not in quoi or (c in MAGIE and not magie): continue
        bas = 0 if c in SOL else 3 if c in COIFFE or c in MAGIE else 2
        im.alpha_composite(couches(Image.new('RGBA', (N, N)), c, ph, clin), (0, bas + (0 if c in SOL or c in MAGIE else souffle)))
    return im


def attente(magie=True, n=8):
    """Boucle : le buste respire d'un pixel, l'ombre coule le long du coup de pinceau, un clin d'oeil."""
    return [dessine(magie, ph=i / n, clin=i in (4, 5), souffle=1 if n // 4 <= i < 3 * n // 4 else 0) for i in range(n)]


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
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(os.path.join(d, 'lena-pieces'), exist_ok=True); f = lambda nom: os.path.join(d, nom + '.png')
    dessine().save(f('lena')); dessine(True).save(f('lena-ombre')); bande(attente()).save(f('lena-attente'))
    dague_objet().save(f('dague-lena-endormie')); dague_objet(True).save(f('dague-lena-eveillee'))
    for c in ORDRE: dessine(True, (c,)).save(f('lena-pieces/' + c))
