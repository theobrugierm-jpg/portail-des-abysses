"""Samson, version retenue par Théo (22/12) : plates rouges, cape sombre, épée plantée (fonction `retenu`), et les trois propositions d'où elle vient.
Même tête et même lame fendue que samson.py ; les corps partent de sprites validés de Tobie (formes 3 et 4), agrandis et recoloriés.
Usage : python3 outils/samson/variantes.py             -> outils/sprites-ia/samson-f1.png, samson-f2.png, samson-f2-anim.png
        python3 outils/samson/variantes.py <dossier>   -> les mêmes, plus les trois propositions, dans <dossier>"""
import math, os, sys
from PIL import Image
import samson as S
hx, SPR, OR, RU = S.hx, S.SPR, S.OR, S.RU
N = 96
ENCRE = '1e0e0c'


class Matiere:
    """Rampe de couleurs, du contour au reflet."""
    def __init__(s, *c): s.c = [hx(k) for k in c]
    def __getitem__(s, i): return s.c[max(0, min(len(s.c) - 1, i))]


NUIT = Matiere('12142a', '1f2233', '2f3650', '49526e', '6f7d9c', 'a4b2cc', 'dfe8f2')
ARGENT = Matiere('1e2238', '3c435c', '66708c', '94a0b8', 'bcc8d8', 'e0e8f0', 'ffffff')
LAQUE = Matiere('26080e', '4a0e18', '7a1420', 'a81c2a', 'd03238', 'ee6450', 'ffc0a0')
DORE = Matiere('4a2408', '7a4408', 'b87414', 'e0a028', 'fcd45c', 'fff2b8', 'fffdf0')


def corps(nom, efface, teintes, cols, lignes, ox, oy):
    """Corps de Tobie sans tête : colonnes et lignes doublées, couleurs échangées. `efface(x, y, c)` -> vrai pour ôter le pixel."""
    p = Image.open(os.path.join(SPR, nom + '.png')).convert('RGBA').load(); im = Image.new('RGBA', (N, N)); q = im.load(); y2 = oy
    for y in range(64):
        for _ in range(2 if y in lignes else 1):
            x2 = ox
            for x in range(64):
                for _ in range(2 if x in cols else 1):
                    c = p[x, y]; k = '%02x%02x%02x' % c[:3]
                    if c[3] and not efface(x, y, k) and 0 <= x2 < N and 0 <= y2 < N: q[x2, y2] = hx(teintes.get(k, k))
                    x2 += 1
            y2 += 1
    return im


def adoucir(im):
    """Contour noir -> contour de la matière voisine, comme sur le Samson validé."""
    p = im.load(); src = im.copy().load(); enc = hx(ENCRE)
    for x in range(N):
        for y in range(N):
            if src[x, y] != enc: continue
            v = [src[a, b] for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1), (x - 1, y - 1), (x + 1, y + 1), (x + 1, y - 1), (x - 1, y + 1))
                 if 0 <= a < N and 0 <= b < N and src[a, b][3] and src[a, b] != enc]
            if not v: p[x, y] = hx('171824'); continue
            r, g, b = (sum(c[i] for c in v) / len(v) for i in range(3))
            p[x, y] = hx('3e0a14') if r > 1.8 * g and r > 1.5 * b else hx('4a2408') if r > 1.25 * b and g > .5 * r and r > 120 else hx('171a2c')


def tete(im, x0, y0):
    p = im.load(); g, cles = S.TETES3['I']
    for j, l in enumerate(g.split('\n')[1:]):
        for i, ch in enumerate(l):
            if ch != '.': p[x0 + i, y0 + j] = hx(cles[ch])


def membre(im, pts, m):
    """Bras de plates : pts = [(x, y, demi-largeur)…], éclairé d'en haut à gauche, contour de la matière."""
    p = im.load(); val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya) or 1; nx, ny = -(yb - ya) / L, (xb - xa) / L
        if ny > 0 or (ny == 0 and nx > 0): nx, ny = -nx, -ny                       # normale tournée vers la lumière
        for x in range(int(min(xa, xb) - 6), int(max(xa, xb) + 7)):
            for y in range(int(min(ya, yb) - 6), int(max(ya, yb) + 7)):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / L ** 2)); r = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= r:
                    e = (dx * nx + dy * ny) / r; val[x, y] = 4 if e > .45 else 3 if e > -.1 else 2 if e > -.6 else 1
    for (x, y), k in val.items():
        bord = any(q not in val for q in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)))
        p[x, y] = m[0 if bord and k < 3 else k]


def grille(im, x0, y0, g, cles):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch == '_': p[x0 + i, y0 + j] = (0, 0, 0, 0)
            elif ch != '.': p[x0 + i, y0 + j] = cles[ch] if isinstance(cles[ch], tuple) else hx(cles[ch])


def epee(im, x0, y0, n, axe, vif=False, t=0):
    """La lame fendue dans une autre direction. (x0, y0) = milieu de la garde ; axe : 'bas' (plantée), 'droite' (pointée), 'garde' (45° vers le bas).
    Même dessin que samson.epee : tranchant clair, fente bordée d'or sur la moitié basse, runes ensuite, garde en ailes, fusée de cuir."""
    p = im.load(); A = [hx(c) for c in ('15131f', '2c3450', '49557a', '8494b4', 'dce6f0')]; f = {}
    if axe == 'garde':
        pose = lambda i, d: (x0 + (i + d) // 2, y0 + (i - d) // 2) if (i + d) % 2 == 0 else None; L, pas = 2 * n, 2
    elif axe == 'bas': pose = lambda i, d: (x0 + d, y0 + i); L, pas = n, 1
    else: pose = lambda i, d: (x0 + i, y0 + d); L, pas = n, 1
    clair = -1 if axe != 'garde' else 1                       # côté éclairé : à gauche ou en haut
    for i in range(2 * pas, L):
        r = (L - i) / pas; w = 2 if r > 14 else 1 if r > 3 else 0
        # à 45° les bords comptent double ; lame droite : 4 pixels, puis 3, 2 et 1 vers la pointe
        for d in range(-w, w + 1) if axe == 'garde' else range(-w, 2 if r > 8 else 1):
            q = pose(i, d); e = d * clair                     # e > 0 : côté éclairé
            if not q: continue
            fente = 4 * pas <= i <= L // 2
            f[q] = (OR[3] if e > 0 else OR[2]) if fente and abs(d) == 1 else (RU[0] if i % (7 * pas) else OR[4]) if fente and d == 0 else \
                RU[2] if d == 0 and r > 6 and i % (4 * pas) < 2 * pas - 1 else A[4] if e == w else A[3] if e > 0 else A[2]
    for x, y in list(f):
        for q in ((x + 1, y),) if axe == 'bas' else ((x, y + 1),):
            if q not in f: f[q] = A[0]
    ailes = {(0, 0): 'c', (0, -1): 3, (0, 1): 2, (1, -2): 3, (1, 2): 2, (1, -3): 4, (1, 3): 2, (2, -4): 4, (2, 4): 1, (3, -4): 3, (3, 4): 1, (1, -1): 3, (1, 1): 1, (1, 0): 3}
    if axe == 'garde': ailes = {}
    for (i, d), k in ailes.items(): f[pose(i, d)] = hx('ec5040') if k == 'c' else OR[k]
    for k in range(1, 9):                                     # fusée puis pommeau
        q = pose(-k * pas, 0)
        f[q] = hx('8a4a30' if k % 2 else '5a2822') if k < 7 else OR[3 if k == 7 else 2]
        if axe != 'garde': f[pose(-k, 1)] = hx('5a2822' if k % 2 else '38160e') if k < 7 else OR[1]
    if axe == 'garde':
        for (a, b), k in {(0, 0): 'c', (1, -1): 3, (2, -2): 3, (3, -2): 4, (4, -2): 4, (-1, 1): 2, (-2, 2): 2, (-2, 3): 1, (-2, 4): 1, (1, 0): 3, (0, 1): 2}.items():
            f[x0 + a, y0 + b] = hx('ec5040') if k == 'c' else OR[k]
    if vif:                                                   # mêmes braises que samson.epee : la lame rougit puis blanchit vers la pointe
        for (x, y), c in f.items():
            u = max(abs(x - x0), abs(y - y0)) / n; k = sum(c[:3]) / 765
            if axe == 'bas' and y < y0: continue              # la fusée reste sombre sous les mains
            if c in RU or c == OR[4]: f[x, y] = S.FEU[6 if (y - 3 * t) % 12 < 6 else 5]
            elif c in OR: f[x, y] = S.FEU[4]
            else: a = S.FEU[5 if k > .8 else 4 if k > .5 else 2]; w = min(1, .25 + u); f[x, y] = tuple(int(b + (v - b) * w) for b, v in zip(c[:3], a[:3])) + (255,)
    f = {q: c for q, c in f.items() if 0 <= q[0] < N and 0 <= q[1] < N}
    for q, c in f.items(): p[q] = c
    return list(f)


T3 = {'272a35': '272b3e', '676b71': '49526e', '4a4c51': '363c54', '3a3e46': '2c3450', '868686': '8494b4', 'd0b9b0': 'b4c0d4', 'f3ddca': 'dfe8f2',
      'b23e16': 'b87414', 'f27a2a': 'fcd45c', 'fff4b4': 'fcd45c', 'ad6211': 'b87414', 'e0a020': 'e0a028'}
POING = {'0': '12142a', '1': '1f2233', '2': '2f3650', '3': '49526e', '4': '6f7d9c', '5': 'a4b2cc', 'o': 'b87414', 'O': 'e0a028', 'Y': 'fcd45c', 'r': 'd8641c', 'R': 'ff9a34'}


def serment():
    """1. Le serment : harnois lourd, tabard, longue cape ; épée plantée, deux mains sur la fusée."""
    im = corps('tobie-f3', lambda x, y, c: y < 12 or (x >= 39 and y >= 35) or (x >= 35 and 29 <= y <= 42), T3, (24, 30, 34), (26, 33, 42, 53), 4, 11)
    p = im.load()
    for y in range(40, 53):                                   # anciens avant-bras : on retrouve la cape derrière
        for x in range(23, 28): p[x, y] = LAQUE[1 if x < 25 else 0]
    adoucir(im)
    epee(im, 36, 46, 36, 'bas')
    membre(im, [(23, 38, 2.1), (24, 43, 2.3), (31, 41, 1.9)], NUIT)
    membre(im, [(44, 38, 1.9), (44, 43, 2.1), (40, 40, 1.8)], NUIT)
    grille(im, 29, 33, """
......0Yo0....
......0Oo0....
.....0455400..
.....45554YO..
.....34443Oo30
.....02330o220
...oO000000...
...YO455540...
..3Oo5555430..
..2oo3444320..
..0.0023320...
......0000....""", POING)
    p[25, 42] = p[27, 42] = RU[1]; p[26, 41] = RU[2]; p[43, 41] = RU[1]; p[44, 40] = RU[2]
    grille(im, 34, 29, """
..r..
.rRr.
r...r
.rRr.""", POING)                                               # flamme gravée sur le plastron
    for y in range(34, 41):
        for x in range(45, 49):
            if p[x, y] in (hx('4a2408'), hx('7a4408')): p[x, y] = (0, 0, 0, 0)
    grille(im, 31, 81, """
.3.2o..1.2
1.31..2.1.""", POING)                                         # le sol éclate sous la pointe
    tete(im, 19, 2)
    return im


def echange(im, table, zone=lambda x, y: True):
    p = im.load(); t = {hx(a): hx(b) for a, b in table.items()}
    for x in range(N):
        for y in range(N):
            if p[x, y] in t and zone(x, y): p[x, y] = t[p[x, y]]


ACIERS = ('181926', '1f2233', '272b3e', '363c54', '49526e', '6f7d9c', '8f9dbb', 'ccd8e6')
ROUGES = ('7a1420', 'a81c2a', 'd03238')
MANCHES = lambda x, y: 36 <= y <= 39 and (x < 31 or x > 43)


def sans_bras_droit(im):
    p = im.load(); rouge = {hx(c) for c in ROUGES}
    for x in range(44, N):
        for y in range(36, 54):
            if (x >= 48 or y >= 40) and p[x, y] not in rouge and not (x < 47 and y > 42): p[x, y] = (0, 0, 0, 0)
    for y in range(40, 47):
        for x in range(44, 48):
            if not p[x, y][3]: p[x, y] = hx('7a1420' if x < 47 else '5a0e1a') if y > 42 else (0, 0, 0, 0)


def charge():
    """2. L'ordre de charge : acier clair, col de fourrure, tabard à la flamme ; bras tendu, épée pointée vers l'ennemi."""
    im = S.samson(arme=False); sans_bras_droit(im)
    echange(im, dict(zip(ACIERS[-2:], ('8c1a28', 'c02c36'))), MANCHES)
    echange(im, dict(zip(ACIERS, ('262b42', '3a425c', '56607c', '7884a0', '9caac0', 'c4d0de', 'e4ecf4', 'ffffff'))))
    echange(im, {'262b42': '181926', '1e0e0c': '171824'}, lambda x, y: 44 < y < 60)
    grille(im, 33, 45, """
YYOOOOooo
OLMMMMMLo
OLMMMMMLo
OLMMYMMLo
OLMMYMLLo
OLMYYYMLo
OLMYwYMLo
OLMYwYYLo
OLYYwwYLo
OLYwwwYLo
OLMYwYMLo
OLMMYMMLo
OLMMMMLLo
OLMMMMLLo
OLMMMMLLo
.OLMMMLo.
.OLMMMLo.
..OLMLo..
..OLMLo..
...OLo...
....o....""", {'L': '7a1420', 'M': 'a81c2a', 'O': 'e0a028', 'Y': 'fcd45c', 'o': 'b87414', 'w': 'fff2b8'})
    membre(im, [(45, 31, 2.6), (50, 35, 2.3), (57, 34, 1.9)], ARGENT)
    epee(im, 62, 34, 33, 'droite')
    grille(im, 54, 31, """
.O.....
.Yo445.
.Oo3444
.Yo2333
.oo1223
..o.11.""", {'1': '3c435c', '2': '66708c', '3': '94a0b8', '4': 'bcc8d8', '5': 'ffffff', 'o': 'b87414', 'O': 'e0a028', 'Y': 'fcd45c'})
    grille(im, 26, 24, """
.....ab.........ab....
..abccdba.....abccba..
.abcddcdcba.abcdkdcba.
abckdcddcdcbcdcddcdcba
abcddcdkddcdddckdcdcba
.abcccdcdckddcdcdcbba.
..aabbcccdcdcdccbbaa..
.....aabbccccbbaa.....
.........aYYa.........
..........Oo..........""", {'a': '6e6474', 'b': 'a49cac', 'c': 'd4ccd4', 'd': 'f6f0ee', 'k': '3a3444', 'Y': 'fcd45c', 'O': 'e0a028', 'o': 'b87414'})
    tete(im, 22, 5)
    return im


PLATES = Matiere('220a10', '42101a', '74202a', 'a82c32', 'd04c44', 'ee8468', 'ffc8a4')


def plates_rouges():
    """Corps sans avant-bras : plates laquées de rouge, foulard et cape sombres (armure retenue par Théo)."""
    im = S.samson(arme=False); sans_bras_droit(im); p = im.load()
    for x in range(22, 32):
        for y in range(36, 51):
            if y < 49 and x < 31: p[x, y] = (0, 0, 0, 0)
            elif y >= 49 and p[x, y][3] and p[x, y] not in {hx(c) for c in ROUGES}: p[x, y] = hx('a81c2a')
    echange(im, dict(zip(ROUGES, ('2a2740', '423d5c', '625c82'))))
    echange(im, {'5a0e1a': '14121c', '1e0e0c': '14121c'}, lambda x, y: y > 26)
    echange(im, dict(zip(ACIERS, ('220a10', '42101a', '5e1620', '86202a', 'ac2c32', 'd04c44', 'ee8468', 'ffc8a4'))), lambda x, y: x < 34 or x > 38 or y < 46)
    for q in ((36, 26), (37, 26), (38, 26), (39, 26), (38, 27), (39, 27)): p[q] = hx('423d5c')
    for y in range(36, 40):
        for x in range(43, 49):
            if p[x, y][3]: p[x, y] = hx('86202a' if x < 46 else '5e1620')
    for y in range(52, 57):
        for x in (44, 45): p[x, y] = hx('86202a' if x < 45 else '5e1620')
    return im


def garde_basse():
    """3. La garde basse : épée à deux mains, pointe vers le sol, prêt à frapper."""
    im = plates_rouges(); p = im.load(); P = PLATES
    membre(im, [(46, 32, 2.4), (50, 38, 2.1)], P); membre(im, [(50, 39, 2.1), (53, 45, 1.7)], NUIT)
    epee(im, 57, 49, 32, 'garde')
    membre(im, [(28, 34, 2.4), (30, 40, 2.2)], P); membre(im, [(31, 41, 2.2), (47, 43, 1.7)], NUIT)
    grille(im, 28, 38, """
..oOYO
.oOY..
.oo...""", POING); grille(im, 47, 36, """
..oOYO
oOY...""", POING)                                             # cubitières d'or
    grille(im, 46, 40, """
YO.455.
Oo44433
Yo34321
Oo23210
.oo110.""", POING)
    grille(im, 52, 44, """
.O455.
OY4443
Oo3432
.o2321
..110.""", POING)
    for q, k in {(35, 41): 1, (37, 42): 2, (39, 41): 1, (41, 42): 2}.items(): p[q] = RU[k]
    return im


def retenu(vif=False, t=0):
    """Version retenue (Théo, 22/12) : plates rouges et cape sombre, épée plantée, deux mains sur la fusée."""
    im = plates_rouges(); p = im.load()
    membre(im, [(28, 33, 2.4), (26, 38, 2.2)], PLATES); membre(im, [(46, 32, 2.4), (48, 37, 2.1)], PLATES)
    for x0, m in ((25, '12321'), (45, '12321')):              # épaulières : liseré d'or, puis lame articulée en dessous
        for k, c in enumerate(m):
            p[x0 + k, 32] = OR[int(c)]; p[x0 + k, 35] = PLATES[0]
    p[27, 30] = p[47, 30] = RU[2]; p[26, 29] = p[28, 29] = p[46, 29] = RU[1]
    lame = epee(im, 37, 47, 30, 'bas', vif, t)
    membre(im, [(26, 40, 2.1), (27, 43, 2.2), (33, 42, 1.8)], NUIT)
    membre(im, [(48, 39, 1.9), (47, 42, 2.1), (41, 40, 1.8)], NUIT)
    grille(im, 23, 37, """
.oOYO.
oOYOo.""", POING); grille(im, 45, 36, """
.oOYO.
oOYO0.""", POING)                                             # cubitières d'or
    p[49, 37] = p[50, 37] = (0, 0, 0, 0)
    grille(im, 30, 34, """
......0Yo0....
......0Oo0....
.....0455400..
.....45554YO..
.....34443Oo30
.....02330o220
...oO000000...
...YO455540...
..3Oo5555430..
..2oo3444320..
..0.0023320...
......0000....""", POING)
    for q, k in {(26, 43): 1, (28, 42): 2, (29, 43): 1, (46, 42): 1, (47, 41): 2, (45, 40): 1}.items(): p[q] = RU[k]
    grille(im, 32, 76, """
.3.2o..1.2
1.31..2.1.""", POING)
    return S.eveil(im, [q for q in lame if q[1] >= 46], t, plates=True) if vif else im


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else SPR
    os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 1:                                     # propositions non retenues : seulement si un dossier est donné
        for i, f in enumerate((serment, charge, garde_basse), 1): f().save(os.path.join(out, 'samson-variante-%d.png' % i))
    retenu().save(os.path.join(out, 'samson-f1.png')); ims = [retenu(True, t) for t in range(S.NI)]; ims[0].save(os.path.join(out, 'samson-f2.png'))
    pl = Image.new('RGBA', (N * S.NI, N))                       # planche d'animation : 8 images côte à côte
    for t, im in enumerate(ims): pl.paste(im, (t * N, 0))
    pl.save(os.path.join(out, 'samson-f2-anim.png'))
