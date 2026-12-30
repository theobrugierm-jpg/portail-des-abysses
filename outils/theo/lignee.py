"""Lignée de Théo, le pêcheur de Salvène : formes 2, 3 et 4, à partir de la forme 1 (theo.py).
Forme 2 : plus de filet, gilet de cuir, coquille d'épaule, bottes. Forme 3 : armure « grand voilier » choisie par Théo le 30/12/2026
(écailles au dos bleu nuit et au ventre argenté, nageoire d'épaule, demi-cape). Forme 4 : la même armure rehaussée d'or,
grande voile dorsale, longue cape qui devient de l'eau, courants autour de lui, lance éveillée.
Usage : python3 outils/theo/lignee.py [dossier, par défaut outils/sprites-ia] -> theo-f1..f4.png, theo-f1..f4-attente.png et lance-theo-f2..f4.png"""
import math, os, sys
from PIL import Image, ImageDraw
import theo as T
from theo import N, R, C, grille, membre, EAU, LIN, PEAU, TOILE, CUIR
OR = R('5c2c10 a8641c e8a830 fce48c')
ARGENT = R('24304c 5a7090 8ca8c0 c0d8e4 f4fcfc')
NUIT = R('101c3c 1c3058 2c4a80 4470a8 80acd4')                    # dos des écailles et manches
VOILE = R('101c3c 1e3464 34589c 5c8ccc a8d0f0')                   # nageoires et cape
C.update(zip('BNEP', OR)); C.update(zip('GIOXY', ARGENT))

COQUILLE = """
...LLLLLL..
.LLFDFFDFL.
LDFFDFFDFFL
LDFFDFFDFFL
LADDADDADDL
LAADADDADAL
.LLAALAALL.
...LLLLL...
"""
BOTTES = """
.QjjjjjjQq.....QjjjjjjQq.
.qQjjjjJq......qQjjjjJq..
..qQjjJq........qQjjJq...
..qQjjJq........qQjjJq...
..qQjjJq........qQjjJq...
...qQjJq.........qQjJq...
...qQjJq.........qQjJq...
...qQjjQq........qQjjQq..
...qQjjjjqq......qQjjjjqq
...qQQjjjJJq.....qQQjjjJJ
....qqqqqqqq......qqqqqqq
"""
BOUCLE = """
.BBBB.
BEPPEB
BEVVEB
BNEENB
.BBBB.
"""
PAN2 = """
.........VVv
.......VVvew
......Vvvewe
.....VvvewwV
....VvvewweV
...VvvewiwV.
..VvvewiwV..
..VveewwVvV.
.VvvewwVvwV.
.VveewVvewV.
VvvewV.VvwV.
VveewV.VvewV
VvewV...VvwV
.VVV.....VV.
"""
COL = """
..............
..G........G..
.GOG......GGG.
.GOXGGGGGGYXG.
GOOXXXYYYXYYXG
.GNEOXXYYXEEG.
..GGNEEPPEGG..
....GGGGGG....
"""                                                                # col montant, devant le bas du cou
PLAQUE = '..GGGGGGGG..\n.GOXXYYYXXG.\nGOXXXYYXXXXG\nGBNNEEPPEEBG\n.BBBBBBBBBB.'
change = lambda g, a, b: g.translate(str.maketrans(a, b))
DEMI = [(16, 27), (24, 27), (22, 42), (18, 52), (14, 47), (9, 55), (7, 47), (1, 50), (5, 41), (10, 33)]
LONGUE = [(16, 27), (38, 27), (39, 42), (39, 56), (34, 53), (29, 59), (23, 55), (16, 61), (12, 56), (4, 60), (5, 52), (2, 47), (7, 41), (11, 33)]


def ecailles(im, r, x0=16, y0=24, sombre=20, bord_or=False, ventre=None):
    """Recouvre un calque d'écailles arrondies en quinconce (4 px de large, 3 de haut) et refait son contour."""
    p = im.load(); val = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]}
    for x, y in val:
        if any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))): p[x, y] = r[0]; continue
        i, j = x - x0, y - y0; u, v = (i + 2 * ((j // 3) % 2)) % 4, j % 3
        k = ((1, 3, 4, 3), (1, 2, 3, 2), (2, 0, 2, 0))[v][u]
        if x < sombre and k: k = max(1, k - 1)
        if k == 4 and not 22 < x < 34: k = 3                       # reflets au centre seulement : le reste reste calme
        c = r[k or (0 if bord_or else 1)] if v == 2 else r[k]
        if bord_or and v == 2 and k == 0: c = OR[1 if x < sombre else 2]
        if ventre and ventre(x, y) and k: c = ventre(x, y)[k]
        p[x, y] = c


def fines(im, rampe, cx, demi, y0=24):
    """Écailles fines des formes 3 et 4 (Théo, 30/12/2026 : « affine un peu le reste ») : le volume d'abord, puis de petits arcs à peine plus sombres."""
    p = im.load(); val = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]}
    for x, y in val:
        r = rampe(x, y)
        if any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))): p[x, y] = r[0]; continue
        d = (x - cx) / demi; k = 3 if -.25 < d < .55 else 2 if -.7 < d < .85 else 1
        i, j = (x + 2 * (((y - y0) // 2) % 2)) % 4, (y - y0) % 2
        if j == 1 and i != 1: k -= 1 if i != 3 else 0               # bas de l'écaille : un arc, un ton plus sombre
        elif j == 0 and i == 1 and 0 < d < .35: k += 1               # un reflet, au centre seulement
        p[x, y] = r[max(1, min(4, k))]


def lisere(im, bas=True):
    """Fil d'or d'un pixel, juste au-dessus du contour du bas."""
    p = im.load()
    for x in range(N):
        ys = [y for y in range(N) if p[x, y][3]]
        if len(ys) > 2: p[x, ys[-1] - 1] = OR[1 if x < 20 else 3 if 25 < x < 30 else 2]


EPAULE = """
...GGGGGG...
.GGXXYYXXGG.
GOXXXYYXXXOG
GNEEEPPEEENG
.GOXXYYXXOG.
.GNEEPPEENG.
..GGGGGGGG..
"""
EPAULE_LOIN = """
.GGGGG...
GXYYXXGG.
GEPPEENOG
.GXYXXOG.
.GEPENG..
..GGGG...
"""
GENOU = '..GG..\n.GYXG.\nGXEPOG\n.GXOG.\n..GG..'


def masque(pts):
    im = Image.new('RGBA', (N, N)); ImageDraw.Draw(im).polygon(pts, fill=(255, 0, 0, 255)); return im


def ourlet(im, r, bas=1):
    """Borde d'or le bas d'un calque."""
    p = im.load()
    for x in range(N):
        ys = [y for y in range(N) if p[x, y][3]]
        if ys:
            p[x, ys[-1]] = r[0]
            for k in range(1, bas + 1): p[x, ys[-1] - k] = r[2 if x > 20 else 1]


def dome(im, x, y, l, h, r, or_=True, sombre=0):
    """Épaulière d'écailles : demi-dôme bordé d'or."""
    m = Image.new('RGBA', (N, N)); ImageDraw.Draw(m).ellipse((x, y, x + l, y + 2 * h - 4), fill=(255, 0, 0, 255)); q = m.load()
    for a in range(N):
        for b in range(y + h, N): q[a, b] = (0, 0, 0, 0)
    ecailles(m, r, x, y, sombre or x + 3)
    if or_: ourlet(m, OR)
    im.alpha_composite(m)


def nageoire(im, centre, angles, longs, r):
    """Nageoire en éventail : rayons sombres, membrane claire vers le bord, pointes entre des creux."""
    cx, cy = centre; a0, a1 = angles; n = len(longs) - 1; val = {}
    for x in range(N):
        for y in range(N):
            d = math.hypot(x - cx, y - cy); a = math.degrees(math.atan2(cy - y, x - cx)) % 360
            if a > 300: a -= 360
            t = (a - a0) / (a1 - a0) * n
            if d < 1 or not -.06 <= t <= n + .06: continue
            t = max(0, min(n, t)); i = min(n - 1, int(t)); s = t - i; lim = longs[i] * (1 - s) + longs[i + 1] * s - 2.2 * math.sin(math.pi * s)
            if d <= lim: val[x, y] = d, lim, min(s, 1 - s) * math.radians(abs(a1 - a0) / n) * d
    p = im.load()
    for (x, y), (d, lim, ecart) in val.items():
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        p[x, y] = r[0] if bord else r[1] if ecart < .55 else r[4] if d > lim - 2.2 else r[3] if d > lim * .55 else r[2]


def cape(im, f):
    """Demi-cape en nageoire (3), longue cape qui se change en eau vers le bas (4)."""
    q0 = Image.new('L', (N, N)); ImageDraw.Draw(q0).polygon(DEMI if f == 3 else LONGUE, fill=255); q, p = q0.load(), im.load()
    dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if not dans(x, y): continue
            s = (math.atan2(x - 24, y - 8) * 8) % 1; bas = not dans(x, y + 1) or not dans(x, y + 2)
            r = EAU if f == 4 and y > 45 + 2.5 * math.sin(x * .8) else VOILE
            if not dans(x - 1, y) or not dans(x + 1, y): c = r[0 if f == 3 or y < 45 else 1]
            elif bas and y > 40: c = r[4] if dans(x, y + 1) or f == 4 else r[3]
            else: c = r[1 if s < .2 else 3 if s > .7 and y > 42 else 2] if x < 24 else r[0 if s < .3 else 1]
            p[x, y] = c


def gilet(im):
    """Forme 2 : gilet de cuir ouvert sur la chemise."""
    p = im.load(); g = T.BUSTE.strip('\n').split('\n')
    for j, l in enumerate(g[:13]):
        a, b = len(l) - len(l.lstrip('.')), len(l.rstrip('.')) - 1; g1, g2 = 8 + j // 6, 14 - j // 5
        for i in range(a, b + 1):
            if i <= g1 or i >= g2: p[16 + i, 24 + j] = CUIR[0 if i in (a, b) or j == 0 else 3 if i in (g1, g2) else 1 if i < 5 else 2]


# ---- les trois lances : simple (2), celle de Salvène (3), la même aboutie (4) ----
FER = T.R('26323e 46545f 7f909c b4c2ca e6eef2')                    # acier gris de la lance simple
CLAIR, VIF = T.hx('d8fcfc'), T.hx('38c8e8')                        # runes éveillées
def crochet(im, pts, r):
    """Trait fin d'un pixel, clair d'un côté et sombre de l'autre, cerné de sombre : le dessin des ailerons d'origine."""
    p = im.load(); trait = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        trait += [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)) for i in range(n + 1)]
    for x, y in trait:
        for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= q[0] < N and 0 <= q[1] < N and q not in trait: p[q] = r[0]
    for i, (x, y) in enumerate(trait): p[x, y] = r[3] if i > len(trait) * .45 else r[2]


def lance(im, f):
    """Lance tenue en main."""
    if f == 3: return T.lance(im)
    if f == 4:
        T.lance(im); x, y = (round(v) for v in T.sur(43)); q = im.load()      # les ailerons et le coquillage d'origine, pointes dorées
        for dx, dy, k in ((-5, -4, 3), (-4, -4, 3), (-6, -3, 2), (-6, -2, 2), (5, -3, 3), (6, -3, 3), (7, -2, 2), (7, -1, 2)):
            if q[x + dx, y + dy] in T.ACIER[1:]: q[x + dx, y + dy] = OR[k]
    c = Image.new('RGBA', (N, N)); T.lance(c, nue=True, courte=f == 2); q = c.load(); p = im.load()
    for x in range(N):
        for y in range(N):
            if not q[x, y][3]: continue
            t = (x - T.BAS[0]) * T.UX + (y - T.BAS[1]) * T.UY; b = -(x - T.BAS[0]) * T.UY + (y - T.BAS[1]) * T.UX; v = q[x, y]
            if f == 2 and v in T.ACIER: v = FER[min(4, max(0, T.ACIER.index(v) - (1 if T.ACIER.index(v) > 1 else 0)))]
            if f == 4:
                if v in T.ACIER and t < 41.6: v = OR[(1, 1, 2, 2, 3, 3)[T.ACIER.index(v)]]
                elif t < 41 and v in T.FLOTTE and abs(b) < .8: v = CLAIR if int(t) % 3 else VIF
                elif 46 < t < 57 and abs(b) < .55: v = CLAIR
            p[x, y] = v


def lance_objet(f):
    """La lance seule, 64x64, à partir du sprite validé (outils/sprites-ia/lance-theo-64-endormie.png), qui est la lance 3."""
    src = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia', 'lance-theo-64-endormie.png')).convert('RGBA')
    if f == 3: return src
    im = Image.new('RGBA', (N, N)); s = src.load()
    if f == 4:                                                    # une petite paire d'ailerons sous la première, même dessin
        haut = [(33, 28), (30, 25), (30, 21), (27, 21), (27, 23)]
        crochet(im, haut, [T.hx('1e4a6a'), 0, T.hx('8cd0dc'), OR[3]]); crochet(im, [(64 - y, 64 - x) for x, y in haut], [T.hx('0c1624'), 0, T.hx('3c7890'), OR[2]])
    p = im.load(); bois = {T.hx(h) for h in ('cbb898', 'a8947a', '7e6a54', '5a4a3a', '3a2e26', '2a1e18')}
    acier = dict(zip(map(T.hx, ('1e4a6a', '8cd0dc', '5aa0b4', 'd8f4f4', '3c7890', '1e3c52', '163048', '14283a', '0c1624', 'e8f8f0', 'a0d8d0', '2a5670', '6a9a98')),
                     map(T.hx, ('33414d', 'c8d4da', '93a4af', 'f4f8fa', '6a7a86', '4a5863', '93a4af', '2a343e', '0c1624', 'f4f8fa', 'c8d4da', '4a5863', '6a7a86'))))
    for x in range(N):
        for y in range(N):
            c = s[x, y]; i = x + y - 61; l = (x - y + 62) / 2           # i : travers de la hampe (0 à 6), l : longueur
            if f == 2 and l > 34.6:                                    # douille puis pointe en feuille, courte et sans gravure
                e = 3.2 if l < 40 else 3.2 + 2.6 * math.sin(math.pi / 2 * (l - 40) / 5) if l < 45 else 5.8 * (1 - ((l - 45) / 13.5) ** 1.5) if l < 58.5 else -1
                k = x + y - 64
                if abs(k) > e: continue
                g = abs(k) > e - 1
                p[x, y] = T.hx('33414d' if g and k < 0 else '0c1624' if g else 'f4f8fa' if k == -1 else 'c8d4da' if k < 0 and abs(k) > e - 2 else '93a4af' if k < 0 else '6a7a86' if k == 0 else '4a5863')
                continue
            if not c[3] or (y >= 27 and (i > 8 or x > 38)) or (f == 2 and not -1 <= i <= 8): continue
            anneau = c in acier and l < 36 and l > 7 and c not in (T.hx('1e4a6a'), T.hx('0c1624'))
            if f == 2:
                if l > 7 and not 0 <= i <= 6: continue               # plus de bagues saillantes
                if anneau: c = [T.hx(h) for h in ('3a2e26', '7e6a54', '7e6a54', '5a4a3a', '5a4a3a', '3a2e26', '0c1624')][min(6, max(0, i))]
                elif c in acier and l > 7 and i == 0: c = T.hx('3a2e26') if not 13 < l < 23 else c
                elif c in acier and l <= 7: c = acier[c]
            else:
                if anneau or (l <= 7 and c in acier): c = OR[0 if c in (T.hx('1e4a6a'), T.hx('0c1624')) else 3 if c in (T.hx('e8f8f0'), T.hx('d8f4f4'), T.hx('8cd0dc')) else 2 if c in (T.hx('a0d8d0'), T.hx('5aa0b4')) else 1]
                elif c in bois and i in (2, 3): c = (CLAIR if i == 2 else VIF) if int(l * 2) % 7 < 5 else c      # rainure de la hampe allumée
                elif l < 46 and (i < -7 and y < 16 or i > 13 and x > 48) and c in acier and c not in (T.hx('1e4a6a'), T.hx('0c1624')): c = OR[3 if i < 0 else 2]      # pointes dorées
                elif c == T.hx('163048') and l > 43: c = VIF            # signes gravés dans la lame
                elif c == T.hx('d8f4f4') and l > 44: c = T.hx('f4ffff')
            p[x, y] = c
    if f == 4:                                                    # les coquillages d'origine, pendus sous la poignée
        for x in range(38, 48):
            for y in range(28, 42):
                if s[x, y][3] and x + y > 68: p[x - 12, y + 11] = s[x, y]
    return im


# courants de la forme 4 : centre, rayons, inclinaison, départ et fin (en tours), épaisseur
COURANTS = (((27, 51), 25, 5, -.12, .02, .92, .9), ((48, 22), 8, 3, -.3, .1, .95, .7), ((46, 44), 8, 3, -.25, .05, .85, .7))
def courants(im, devant):
    """Rubans d'eau qui tournent autour de lui et de sa lance ; la moitié arrière passe derrière le corps."""
    p = im.load()
    for (cx, cy), rx, ry, inc, t0, t1, gros in COURANTS:
        for i in range(700):
            u = i / 699; a = 2 * math.pi * (t0 + (t1 - t0) * u); s = math.sin(a)
            if (s > 0) != devant: continue
            x = cx + rx * math.cos(a); y = cy + ry * s + inc * (x - cx); e = gros * math.sin(math.pi * u) ** .5
            for k in range(-3, 4):
                if abs(k) <= e and 0 <= round(x) < N and 0 <= round(y) + k < N:
                    p[round(x), round(y) + k] = C['W'] if k == 0 and int(u * 30) % 4 == 1 else EAU[4] if k <= 0 else EAU[3]
    if devant:
        for x, y in ((38, 8), (60, 30), (61, 45), (3, 24), (1, 33), (6, 17), (41, 14)): p[x, y] = C['W']; p[x, y + 1] = EAU[3]


ventre = lambda x, y: ARGENT if x > 23 else NUIT                  # dos bleu nuit, ventre argenté
def couches(im, quoi, f):
    argent = [ARGENT[0]] + ARGENT[2:]; p = im.load()
    if quoi == 'courant_loin' and f == 4: courants(im, False)
    if quoi == 'voile' and f == 4: nageoire(im, (23, 38), (108, 196), (29, 29, 27, 24, 21, 18, 14), VOILE)
    if quoi == 'cape' and f > 2: cape(im, f)
    if quoi == 'cape' and f == 2: grille(im, 6, 39, PAN2)
    if quoi == 'lance': lance(im, f)
    if quoi == 'jambes':
        g = T.JAMBES.strip('\n').split('\n')[:12]
        if f == 2: grille(im, 14, 40, '\n'.join(g))
        else: grille(im, 14, 40 - MONTE, change('\n'.join(g[i] for i in (0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 8, 9, 9, 10, 11)), 'SMK', 'RSM'))      # cuisses allongées d'autant
        grille(im, 14, 52, BOTTES if f == 2 else change(BOTTES, 'qQjJ', 'GOXY'))
        if f > 2:
            for x in (16, 30): grille(im, x, 48, GENOU)
            if f == 4:
                for x in (18, 33):
                    for y in (57, 58): p[x, y] = OR[2]
            c = Image.new('RGBA', (N, N))
            for x in (18, 33): nageoire(c, (x, 59), (120, 190), (6, 7, 5) if f == 3 else (8, 9, 7), VOILE)
            c.alpha_composite(im); im = c
    if quoi == 'jupe' and f > 2:
        im = masque([(19, 38), (34, 38), (36, 44), (31, 45), (27, 49), (22, 45), (16, 44)] if f == 3 else [(19, 38), (34, 38), (37, 45), (32, 46), (27, 52), (22, 46), (15, 45)])
        fines(im, ventre, 28, 9, 39); lisere(im)
    if quoi == 'bras_loin':
        h = Image.new('RGBA', (N, N)); membre(h, [(33, 28.5, 3.8), (38, 34, 3.7)] if f < 3 else [(33, 28, 3.3), (38, 33.6, 2.9)], LIN if f == 2 else NUIT[:4])
        if f > 2: fines(h, lambda x, y: NUIT, 36, 6)
        membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], CUIR if f == 2 else argent); im.alpha_composite(h)
    if quoi == 'main_loin': grille(im, 44, 30, T.POING_LANCE)
    if quoi == 'epaule_loin' and f == 3: dome(im, 30, 24, 9, 7, NUIT, sombre=1)
    if quoi == 'epaule_loin' and f == 4: nageoire(im, (34, 30), (78, 14), (10, 12, 9), VOILE); grille(im, 31, 24, EPAULE_LOIN)
    if quoi == 'buste':
        grille(im, 16, 24, T.BUSTE)
        if f == 2: gilet(im)
        else:
            b = Image.new('RGBA', (N, N)); b.paste(im.crop((0, 0, N, 37)), (0, 0)); q = b.load()
            for y in range(30, 37):                                # taille plus fine que les épaules
                for x in range(N):
                    if not 18 + (y - 30) // 3 <= x <= 36 - (y - 30) // 3: q[x, y] = p[x, y] = (0, 0, 0, 0)
            fines(b, ventre, 28, 9)
            im.alpha_composite(b); p = im.load()
            for x in range(20, 34): p[x, 36] = OR[1 if x < 22 else 3 if 25 < x < 30 else 2]
            if f == 4:                                            # fin chevron doré
                for x in range(20, 35):
                    y = 34 - abs(x - 27) // 2
                    if p[x, y][3]: p[x, y] = OR[1 if x < 21 else 3 if 24 < x < 30 else 2]
        grille(im, 24, 37, BOUCLE)
        if f == 4:
            for x, y in ((26, 39), (27, 39)): p[x, y] = EAU[4]
    if quoi == 'bras_pres':                                       # poing sur la hanche ; le filet ne sert qu'à la première rencontre (Théo, 30/12/2026)
        h = Image.new('RGBA', (N, N)); membre(h, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)] if f < 3 else [(18.5, 28.5, 3.3), (13.8, 34, 2.8)], LIN if f == 2 else NUIT[:4])
        if f > 2: fines(h, lambda x, y: NUIT, 17, 6)
        if f > 2: nageoire(im, (15, 37), (120, 195), (6, 8, 7) if f == 3 else (9, 11, 9), VOILE)
        im.alpha_composite(h); membre(im, [(13.5, 35.5, 3.2 if f < 3 else 2.7), (19, 38.5, 2.6 if f < 3 else 2.3)], CUIR if f == 2 else argent); p = im.load()
        for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = CUIR[1] if f == 2 else OR[2]
        grille(im, 19, 36, T.POING)
    if quoi == 'epaule':
        if f == 2: grille(im, 13, 24, COQUILLE)
        if f == 3: nageoire(im, (20, 31), (108, 200), (13, 18, 19, 18, 15, 11), VOILE); grille(im, 12, 27, PLAQUE)
        if f == 4: grille(im, 12, 25, EPAULE)
    if quoi == 'foulard' and f == 2: T.couches(im, quoi)         # Théo, 30/12/2026 : plus d'écharpe rouge aux formes 3 et 4, un col d'argent à la place
    if quoi == 'col' and f > 2: grille(im, 21, 21, COL)
    if quoi == 'tete': grille(im, 18, 4, T.TETE if f == 2 else T.TETE.replace('lluuu', 'lEuuu'))          # boucle d'oreille aux formes 3 et 4
    if quoi == 'courant_pres' and f == 4: courants(im, True)
    return im


MONTE = 3                                                          # buste remonté et jambes allongées aux formes 3 et 4 (Théo, 30/12/2026 : « un peu tassé »)
ORDRE = ('courant_loin', 'voile', 'cape', 'lance', 'jambes', 'jupe', 'bras_loin', 'main_loin', 'epaule_loin', 'buste', 'bras_pres', 'epaule', 'foulard', 'tete', 'col', 'courant_pres')
def halo(im):
    """Halo d'eau en aplats transparents, sans tramage, derrière le personnage."""
    a = im.getchannel('A').load(); h = Image.new('RGBA', (N, N)); p = h.load()
    for y in range(N):
        for x in range(N):
            d = min((max(abs(i), abs(j)) + (abs(i) == abs(j) == 2) for i in range(-2, 3) for j in range(-2, 3) if 0 <= x + i < N and 0 <= y + j < N and a[x + i, y + j]), default=9)
            if d <= 2: p[x, y] = (124, 220, 232, 150 if d == 1 else 70)
    h.alpha_composite(im); return h


def dessine(f, tete=0, retard=0):
    im = Image.new('RGBA', (N, N))
    if f == 1:
        for c in T.ORDRE: im.alpha_composite(T.dessine((c,)), (0, tete if c in ('tete', 'foulard') else retard if c == 'filet' else 0))
        return im
    eau = Image.new('RGBA', (N, N)); loin = Image.new('RGBA', (N, N))
    for c in ORDRE:
        l = couches(Image.new('RGBA', (N, N)), c, f); dy = tete if c in ('tete', 'foulard') else retard if c in ('cape', 'voile', 'courant_loin', 'courant_pres') else 0
        {'courant_pres': eau, 'courant_loin': loin}.get(c, im).alpha_composite(l, (0, dy + 2 * (f > 2 and c == 'tete') - MONTE * (f > 2 and c not in ('jambes', 'lance', 'courant_loin', 'courant_pres'))))        # tête deux pixels plus bas aux formes 3 et 4 : cou plus court (Théo)
    if f == 4: im = halo(im); loin.alpha_composite(im); loin.alpha_composite(eau); im = loin
    return im


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    for f in (1, 2, 3, 4):
        dessine(f).save(os.path.join(d, 'theo-f%d.png' % f)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(f, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f%d-attente.png' % f))
    for f, noms in ((3, ('buste', 'jupe', 'jambes', 'cape', 'epaule')), (4, ('buste', 'jupe', 'jambes', 'voile', 'cape', 'epaule'))):      # pièces pour la bibliothèque
        for n in noms: couches(Image.new('RGBA', (N, N)), n, f).save(os.path.join(d, 'theo-pieces', 'f%d-%s.png' % (f, n)))
    for f in (2, 3, 4): lance_objet(f).save(os.path.join(d, 'lance-theo-f%d.png' % f))      # les lances seules, en objets 64x64
