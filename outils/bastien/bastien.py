"""Bastien, l'artisan, meilleur ami de Théo le pêcheur (Salvène) : trois propositions, chacune en forme 1 (métier) et forme 2 (combat).
Même carrure que Théo : mannequin et outils de dessin repris de outils/theo/ ; tête, tenues, outils et lances à dent de monstre dessinés ici.
A = le maçon (terre cuite), B = le poseur de clôtures (olive ; RETENU pour la forme 1 le 01/01/2027), C = le bon vivant (raisin).
Forme de combat retenue et export des sprites : tenues.py.
Usage : python3 outils/bastien/bastien.py dossier -> bastien-a1.png, a2, b1…, lance-bastien-a.png…"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'theo'))
import theo as T, lignee as L
from theo import N, R, hx, membre
NOIR = R('100c12 231c20 3c3234 5c4e4a')            # cheveux et barbe noirs
RAS = R('2c2224 54423e 7a6054 947464')            # cheveux rasés à ras : la peau se voit au travers (Théo, 01/01/2027)
PEAU = R('6c2e22 b0623f dca070 f4cc9c')
LIN = T.LIN; CUIR = T.CUIR
SOMBRE = R('1c1410 3a2a20 5c4634 84684c')          # bottes
BRIQUE = R('4c1a14 8c3a24 c0603a e49460')
BRUN = R('281c1c 4a3630 6e5444 94765c')
OLIVE = R('1e2814 3e5026 66803a 98ac5c')
TERRE = R('2c2218 54422c 7c6640 a89060')
RAISIN = R('2a1030 542454 84407c b470a4')
ARDOISE = R('1c2430 34445a 566c84 8098ac')
BRONZE = R('44200e 8c5220 cc8c38 f8d484')
ACIER = R('242c38 56626e 8c9aa4 c4ced4 f4f8f8')
IVOIRE = R('4c3020 a08058 dcc698 f6ecd0 fffef4')
BOIS = R('2e1c12 64422a 94683e c09458')
FOURRURE = R('241a18 4e3c34 7c6654 b09a80')
V = (None, 'A', 'B', 'C')
TETE = """
.................
........hhhh.....
......hhikkihh...
.....hiikjjkiih..
....hiikjjjjkkh..
....hikuCjjkkCl..
...hiikCCjkkCCCl.
...hiiuCCCkkCCCl.
...hiikCCCCCCCCl.
...hii8CCCCCCCCl.
...hi87nnnCCnnnl.
...lC78CtWCCtWCl.
...lm78uTtuCTtCl.
....l78CCCuCCCl..
....l678CCuCCC7..
.....6788888887..
......678777787..
......66788876...
.......666666....
"""
COU = """
.llmmmmm..
.lllmmmmm.
.lllmmmmm.
..llmmmm..
"""
VISAGE = dict(zip('6789', NOIR)); VISAGE.update(zip('hikj', RAS)); VISAGE.update(zip('lmuC', PEAU)); VISAGE.update(T=hx('3c566e'), t=hx('8cabbe'), W=hx('fcfcfc'), n=NOIR[0])
POING = dict(zip('lmuC', PEAU))


def g(im, x0, y0, txt, d):
    p = im.load()
    for j, l in enumerate(txt.strip('\n').split('\n')):
        for i, c in enumerate(l):
            if c in d and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = d[c]


def forme(im, pts, r, plis=(), sombre=.35, clair=.7, motif=None):
    """Pièce de tissu ou de cuir : côté gauche à l'ombre, côté droit éclairé, plis, contour. motif(x, y, ton) peut changer un pixel."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load(); p = im.load()
    dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        xs = [x for x in range(N) if q[x, y]]
        if not xs: continue
        a, b = xs[0], max(xs[-1], xs[0] + 1)
        for x in xs:
            u = (x - a) / (b - a); k = 1 if u < sombre else 3 if clair < u < .92 else 2
            for (x0, y0), (x1, y1) in plis:
                if y0 <= y <= y1 and x == round(x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0)): k = max(1, k - 1)
            bord = not (dans(x - 1, y) and dans(x + 1, y) and dans(x, y - 1) and dans(x, y + 1))
            c = r[0 if bord else k]
            if motif and not bord: c = motif(x, y, k) or c
            p[x, y] = c


def point(im, c, *pts):
    p = im.load()
    for x, y in pts: p[x, y] = c


# ------------------------------------------------ lances à dent de monstre
d_fin = lambda e, k: e < 1.15 * k
def lance(im, v, bas=T.BAS, haut=T.HAUT, k=1.0, prise=None):
    """Hampe de bois, ligature, dent. k = grossissement (1 en main, 1.7 en objet seul)."""
    LG = math.dist(bas, haut); ux, uy = (haut[0] - bas[0]) / LG, (haut[1] - bas[1]) / LG
    l0 = {'A': 41, 'B': 43, 'C': 39}[v] / 62 * LG          # début de la dent
    def dent(t):
        """centre et demi-largeur de la dent à la hauteur t."""
        u = (t - l0) / (LG - l0)
        if not 0 <= u <= 1: return None
        if v == 'A': return (2.6 * math.sin(math.pi * u * .95) - 1.2 * u) * k, (3.1 * (1 - u ** 1.9) + .3) * k            # croc courbe
        if v == 'B': return 0, ((4.9 * (1 - u) ** .8 + .3) if u > .16 else 2.6 + u * 11) * k                              # dent de squale, large
        return .5 * math.sin(u * 6) * k, (2.3 * (1 - u ** 2.2) + .3) * k                                                 # longue défense droite
    val = {}
    for x in range(N):
        for y in range(N):
            dx, dy = x - bas[0], y - bas[1]; t, b = dx * ux + dy * uy, dx * -uy + dy * ux
            d = dent(t)
            if d and abs(b - d[0]) <= d[1]: val[x, y] = 'd', t, (b - d[0]) / max(d[1], .6)
            elif 0 <= t < l0 + 3 * k and abs(b) <= (1.6 if t > 3 * k else .6 + .35 * t / k) * (k if k == 1 else k * .95): val[x, y] = 'h', t, b / k
    p = im.load()
    for (x, y), (quoi, t, b) in val.items():
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))); s = t / LG * 62
        if quoi == 'd':
            u = (t - l0) / (LG - l0)
            c = IVOIRE[0 if bord and b < 0 else 1 if bord else 2 if b < -.15 else 4 if b < .35 else 3]
            if d_fin(dent(t)[1], k): c = IVOIRE[3 if b > -.3 else 2]
            if u < .2 and not bord: c = IVOIRE[1 if b < 0 else 2]                                 # racine plus sombre
            if v == 'B' and bord and .2 < u < .95 and int(t / k) % 2: c = IVOIRE[3]                # bord cranté
            if v == 'C' and .22 < u < .8 and int((t + b * 2 * k) / k) % 5 == 0 and not bord: c = IVOIRE[2 if b > 0 else 1]   # anneaux de croissance
        elif bord and b < 0: c = BOIS[0]
        elif s < 3.5: c = ACIER[1 if b < 0 else 3]
        else: c = BOIS[3 if abs(b) < .6 and int(t / k) % 6 else 1 if b > .9 or b < -.9 else 2]
        lien = l0 / LG * 62
        if quoi == 'h' and (lien - 5 < s or 22 < s < 32):
            r = (prise or {'A': BRIQUE, 'B': OLIVE, 'C': RAISIN}[v]) if 22 < s < 32 else CUIR
            c = r[0 if bord and b < 0 else 3 if int(t / k + b) % 3 == 0 else 2 if int(t / k + b) % 3 == 1 else 1]
        p[x, y] = c
    def pos(t, b): return round(bas[0] + ux * t * LG / 62 - uy * b * k), round(bas[1] + uy * t * LG / 62 + ux * b * k)
    if v == 'A':                                            # virole de bronze
        for (x, y), (quoi, t, b) in val.items():
            if quoi == 'h' and abs(t / LG * 62 - 35.5) < 1: p[x, y] = BRONZE[1 if b < -.5 else 3 if b < .6 else 2]
    def trait(pts, c, bord=None):
        m = Image.new('L', (N, N)); ImageDraw.Draw(m).line([pos(*q) for q in pts], fill=255); q = m.load(); p = im.load()
        ici = [(x, y) for x in range(N) for y in range(N) if q[x, y]]
        for x, y in ici if bord else ():
            for z in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= z[0] < N and 0 <= z[1] < N and z not in val and z not in ici: p[z] = bord
        for z in ici: p[z] = c
    if v == 'B':                                            # lanière et petite dent qui pend
        x, y = pos(37, 1.6); point(im, CUIR[1], *[(x + 1, y + i) for i in range(4)]); point(im, CUIR[2], (x, y))
        g(im, x - 1, y + 4, 'aaaaa\nacdda\n.acda\n.ada.\n..a..', dict(a=IVOIRE[0], c=IVOIRE[2], d=IVOIRE[4]))
    if v == 'C':                                            # deux petits crocs en garde
        for s in (-1, 1): trait([(36.5, 1.8 * s), (37, 3.6 * s), (39.5, 4.9 * s), (42, 4.6 * s)], IVOIRE[2 if s < 0 else 3], IVOIRE[0])


def objet(v):
    im = Image.new('RGBA', (N, N)); lance(im, 'A' if v == 'B' else v, (3, 60), (60, 3), 1.55, OLIVE if v == 'B' else None); return im


# ------------------------------------------------ outils de la forme 1
def masse(im):
    """Masse de carrier : manche long, tête de fer carrée."""
    p = im.load()
    for y in range(14, 63):
        x = round(42 + (62 - y) * .15)
        for i, c in enumerate((0, 2, 3, 1)): p[x + i - 1, y] = BOIS[c if (y + i) % 9 else 1]
    forme(im, [(42, 6), (57, 8), (56, 17), (41, 15)], ACIER[:4], sombre=.25, clair=.6)
    for x in range(44, 55): p[x, 7 + (x - 42) // 7] = ACIER[4 if 48 < x < 53 else 3]
    for y in range(7, 17): p[45, y] = p[53, y] = ACIER[1]
    for x in (49, 50): p[x, 12] = BOIS[3]; p[x, 11] = BOIS[2]


CHENE = R('26160e 4a2e1a 6c4628 90643a b48650 d0a670')
FRAIS = R('7a4c26 b07c44 dcac6c f4d49c')              # bois fraîchement taillé
def pieu(im):
    """Poteau de clôture équarri (repris le 01/01/2027, Théo : « retravaille mieux la poutre ») : droit, deux faces et leur arête,
    veines longues, un nœud, corde, pointe taillée à la hache, pied noirci contre l'humidité."""
    p = im.load(); X = 43; L_ = 9                       # colonnes : contour, face à l'ombre (2), arête, face éclairée (4), contour
    TON = (0, 1, 1, 5, 4, 4, 4, 3, 0)
    for y in range(12, 63):
        for i in range(L_): p[X + i, y] = CHENE[TON[i]]
    # quelques veines longues, jamais côte à côte : (colonne, début, fin, ton)
    for i, a, b, t in ((5, 15, 19, 3), (6, 28, 30, 3), (5, 37, 41, 3), (6, 51, 57, 3), (4, 50, 54, 3), (7, 33, 40, 2), (7, 54, 58, 2), (1, 28, 37, 2), (2, 42, 52, 2), (1, 55, 58, 2)):
        for y in range(a, b + 1): p[X + i, y] = CHENE[t]
    g(im, X + 4, 43, '.bb\nbaab\nbaab\n.bb', dict(a=CHENE[1], b=CHENE[3]))           # nœud
    for y in (30, 41, 53): p[X + 3, y] = CHENE[3]; p[X + 3, y + 1] = CHENE[4]           # arête ébréchée
    # pointe : trois facettes claires, limite en dents
    for y, (a, b) in enumerate(((4, 4), (4, 4), (3, 5), (3, 5), (3, 5), (2, 6), (2, 6), (2, 6), (1, 7), (1, 7), (1, 7), (0, 8), (0, 8)), 1):
        for i in range(a, b + 1): p[X + i, y] = CHENE[0] if y == 1 or i in (a, b) and b > a else FRAIS[0 if i < 3 else 3 if i == 3 or (i == 4 and y < 7) else 2 if i < 6 else 1]
    for i, h in ((1, 12), (2, 13), (3, 14), (4, 13), (5, 12), (6, 13), (7, 12)):
        for y in range(h, 15): p[X + i, y] = CHENE[TON[i]]
    # corde : deux tours torsadés, un nœud, un bout qui pend
    for y in range(20, 27):
        for i in range(-1, L_ + 1):
            if i in (-1, L_) and y in (20, 23, 26): continue
            p[X + i, y] = TERRE[0] if y in (20, 23, 26) or i in (-1, L_) else TERRE[1 if i < 3 and (i + y) % 3 else 1 if (i + y) % 3 == 0 else 3 if (i + y) % 3 == 1 else 2]
    g(im, X + 4, 21, '.aaa.\nacdda\naccda\n.aaa.\n.aca.\n.ada.\n.aca.\n..a..', dict(a=TERRE[0], c=TERRE[2], d=TERRE[3]))
    for y in range(58, 63):                             # pied passé au feu
        for i in range(1, L_ - 1):
            if y > 58 + (i % 3 == 1): p[X + i, y] = R('1a1210 2c201a 3c2c22 54402f')[0 if i < 3 else 3 if i == 3 else 2]
    for i in range(L_): p[X + i, 62] = CHENE[0]


def chope(im):
    g(im, 43, 17, """
..aaa.aaa.....
.awwwawwwa....
awwwwwwwwwa...
awwwwwwwwsa...
.bswswwsbcbb..
.b23b32b3b.cb.
.bfffffffb..cb
.b23b32b3b..cb
.b23b32b3b..cb
.b23b32b3b.cb.
.bfffffffbcb..
.b12b21b2b....
..bbbbbbb.....
""", dict(a=LIN[1], w=LIN[3], s=LIN[2], b=BOIS[0], c=ACIER[2], f=ACIER[3], **{'1': BOIS[1], '2': BOIS[2], '3': BOIS[3]}))


def tonneau(im):
    """Tonnelet porté sous le bras, fond vers nous."""
    p = im.load(); cx, cy = 13, 40
    for x in range(2, 26):
        for y in range(28, 53):
            d = math.hypot((x - cx) / 9.5, (y - cy) / 9.5)
            if d > 1: continue
            s = (x - cx) * .5 - (y - cy) * .8
            if d > .9: c = BOIS[0]
            elif d > .74: c = ACIER[3 if s > 3 else 2 if s > -3 else 1]
            elif d > .66: c = BOIS[0]
            else: c = BOIS[0 if (x - cx) % 4 == 2 else 3 if s > 1 else 2]
            p[x, y] = c
    g(im, cx - 2, cy + 1, '.bb.\nb32b\nb21b\n.bb.', {'b': BRONZE[0], '3': BRONZE[3], '2': BRONZE[2], '1': BRONZE[1]})


def bouclier(im, cx=14, cy=38, r=12.3):
    """Bouclier taillé dans un fond de tonneau, cerclé de fer."""
    p = im.load()
    for x in range(N):
        for y in range(N):
            d = math.hypot(x - cx, y - cy); s = (x - cx) * .5 - (y - cy) * .85
            if d > r: continue
            if d > r - 1: c = ACIER[0]
            elif d > r - 2.6: c = ACIER[4 if s > 9 else 3 if s > 4 else 2 if s > -5 else 1]
            elif d > r - 3.5: c = BOIS[0]
            else: c = BOIS[1 if (x - cx) % 5 == 2 else 3 if s > 2 and (x + y // 5) % 4 else 2]
            if d < 3.6: c = ACIER[0 if d > 2.8 else 4 if s > 1.4 else 3 if s > 0 else 2]
            p[x, y] = c
    for a in range(30, 390, 60): point(im, BRONZE[3], (round(cx + (r - 1.9) * math.cos(math.radians(a))), round(cy + (r - 1.9) * math.sin(math.radians(a)))))


# ------------------------------------------------ corps
JAMBES_2 = """
....RSMMMMMMMMMSR.......
....RSMMMMMKMSMMR.......
....RSMMMMKMSRSMMR......
...RSMMMMMKMSRSMMKR.....
...RSMMMMKMMSRSMMKSR....
...RSMMMMKMSR.RSMMKR....
...RSMMMKMMSR.RSMMKSR...
...RSMMMKMMSR..RSMMKR...
...RSMMMKMSR...RSMMKSR..
..RSMMMMKMSR...RSMMMKR..
..RSMMMKMMSR....RSMMKSR.
..RSMMMKMSR.....RSMMKSR.
..RSMMMMMSR.....RSMMMMR.
..RSSMMMMSR.....RSSMMMSR
..RSMMMMSR.......RSMMMSR
..RSSMMMSR.......RSSMMSR
...RSMMMSR.......RSMMSR.
"""
BOTTES_2 = """
..qQjjjjJq......qQjjjjJq.
..qQQjjjJq......qQQjjjJq.
...qQjjJq........qQjjJq..
...qQjjJq........qQjjJq..
...qQjJq.........qQjJq...
...qQjJq.........qQjJq...
...qQjJq.........qQjJq...
...qQjjQq........qQjjQq..
...qQjjjjqq......qQjjjjqq
...qQQjjjJJq.....qQQjjjJJ
....qqqqqqqq......qqqqqqq
"""
MONTE = {'A': 3, 'B': 5, 'C': 3}                   # jambes allongées en forme 2 ; B : silhouette élancée (Théo, 01/01/2027 : « trop trapu »)
def jambes(im, pan, bottes, grand):
    l = T.JAMBES.strip('\n').split('\n')[:12]; d = dict(zip('RSMK', pan))
    if grand: l = [l[i] for i in (0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 8, 9, 9, 10, 11)]
    g(im, 14, 52 - len(l), '\n'.join(l), d); g(im, 14, 52, L.BOTTES, dict(zip('qQjJ', bottes)))


def jambes_elancees(im, pan, bottes):
    g(im, 14, 35, JAMBES_2, dict(zip('RSMK', pan))); g(im, 14, 52, BOTTES_2, dict(zip('qQjJ', bottes)))


def torse(im, r, ceinture=CUIR):
    d = dict(zip('LADF', r)); d.update(zip('uC', PEAU[2:])); d.update(zip('Vvew', ceinture)); d['i'] = ceinture[3]
    g(im, 16, 24, T.BUSTE, d)


def boucle(im): g(im, 25, 37, L.BOUCLE, {**dict(zip('BNEP', BRONZE)), 'V': CUIR[0], 'v': CUIR[1]})


CUISSES = [(18, 37), (37, 37), (39, 45), (33, 47), (28, 44), (22, 47), (16, 45)]
CUISSES_2 = [(20, 37), (34, 37), (36, 46), (31, 45), (27, 48), (23, 45), (18, 46)]
TORSE_2 = [(20, 24), (33, 24), (35, 28), (33, 37), (21, 37), (18, 29)]
TORSE = [(19, 24), (33, 24), (36, 28), (35, 37), (19, 37), (17, 29)]


def rivets(r):
    return lambda x, y, k: BRONZE[3 if k > 1 else 2] if y % 4 == 1 and (x + 2 * (y // 4 % 2)) % 4 == 0 else r[max(1, k - 1)] if y % 4 == 3 else None
def maille(x, y, k): return ACIER[max(0, k - (1 if (x + y // 2 * 2) % 3 == 0 or (y % 2 and (x + y // 2) % 3 == 1) else 0))]


EPAULE = """
...aaaaaa...
.aabccddcaa.
abccccdddcba
aeeffgggffea
.abccccddcba
.aeeffggffa.
..abbcccca..
...aaaaaa...
"""
MACHOIRE = """
...aaaaaaa..
.aabccdddcaa
abcccdddddca
abbcccddccba
aawawawawawa
.awawawawawa
..a.awa.awa.
.....a...a..
"""


def bras(im, v, f, cote):
    """Bras proche (gauche de l'image) ou lointain (droite)."""
    nu = PEAU; loin = cote == 'loin'
    manche = {'A1': BRIQUE, 'B1': LIN, 'C1': LIN, 'A2': BRUN, 'B2': TERRE, 'C2': ACIER[:4]}[v + str(f)]
    avant = nu if f == 1 else {'A': CUIR, 'B': CUIR, 'C': SOMBRE}[v]
    if loin:
        if v == 'C' and f == 1:                                     # chope levée
            membre(im, [(38, 33.5, 2.8), (43.5, 29, 2.4)], nu); membre(im, [(33, 28.5, 3.9), (37, 32.5, 3.6)], manche); return
        if v == 'B' and f == 2:
            membre(im, [(39.5, 35, 2.4), (45, 35.5, 2.1)], avant); membre(im, [(33, 28, 3.2), (38, 34.4, 2.9)], manche); point(im, BRONZE[2], (42, 34), (42, 35), (42, 36)); return
        membre(im, [(39.5, 34, 2.8), (45, 33.5, 2.4)], avant); membre(im, [(33, 28.5, 3.8), (38, 33.8, 3.6)], nu if v == 'A' and f == 1 else manche)
        if f == 2: point(im, BRONZE[2], (42, 32), (42, 33), (42, 34), (42, 35))
        return
    if v == 'C' and f == 1:                                         # bras passé autour du tonnelet
        membre(im, [(15.5, 36, 3), (21, 42, 2.6)], nu); membre(im, [(19, 28.5, 4), (15.5, 34, 3.7)], manche); g(im, 19, 40, T.POING, POING); return
    if v == 'B' and f == 2: membre(im, [(19, 28, 3.3), (14.5, 34.5, 2.9)], manche); return
    if v == 'C': membre(im, [(19, 28.5, 3.9), (15, 34, 3.5)], manche); return
    if v == 'B' and f == 1:                                         # marteau au bout du bras, le long du corps
        membre(im, [(15.5, 36, 3), (15.5, 42.5, 2.4)], nu); membre(im, [(19, 28.5, 4), (16, 34.5, 3.7)], manche)
        for x in range(8, 30):
            for i, c in enumerate((3, 1, 0)): point(im, BOIS[c], (x, 45 + i - (x - 15) // 7))
        forme(im, [(25, 38), (30, 37), (31, 49), (26, 50)], ACIER[:4], sombre=.3, clair=.5); g(im, 12, 42, T.POING, POING); return
    membre(im, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)], nu if v == 'A' and f == 1 else manche)
    membre(im, [(13.5, 35.5, 3.1), (19, 38.5, 2.6)], avant); g(im, 19, 36, T.POING, POING)
    if f == 2: point(im, BRONZE[2], (17, 36), (18, 37), (17, 38), (16, 39))


def couche(quoi, v, f):
    im = Image.new('RGBA', (N, N)); k = v + str(f)
    if quoi == 'dos':
        if k == 'A2': forme(im, [(17, 27), (34, 27), (22, 44), (18, 54), (12, 51), (6, 55), (7, 45), (11, 34)], R('4c2c10 94601c d09838 f0cc70'), plis=(((16, 30), (10, 52)), ((20, 30), (15, 50))), sombre=.3, clair=.55)
        if k == 'B2': forme(im, [(17, 26), (33, 26), (24, 46), (22, 57), (18, 53), (15, 61), (12, 54), (8, 57), (10, 38)], FOURRURE, plis=(((15, 30), (11, 46)), ((20, 30), (16, 46))), motif=lambda x, y, t: FOURRURE[max(1, t - 1)] if (x * 2 + y * 3) % 7 == 0 else None)
    if quoi == 'arme':
        if f == 2: lance(im, 'A', prise=OLIVE) if v == 'B' else lance(im, v)          # croc courbe préféré par Théo (01/01/2027)
        else: {'A': masse, 'B': pieu, 'C': chope}[v](im)
    if quoi == 'jambes':
        if k == 'B2': jambes_elancees(im, BRUN, SOMBRE)
        else: jambes(im, {'A1': BRUN, 'B1': ARDOISE, 'C1': TERRE, 'A2': BRUN, 'B2': BRUN, 'C2': ARDOISE}[k], {'A2': CUIR, 'B1': CUIR}.get(k, SOMBRE), f == 2)
        if k == 'A2':
            for x in (17, 33): g(im, x, 49, '.aaa.\nabcca\nabdca\nabcca\n.abca\n.abca\n..aa.', dict(zip('abcd', BRONZE)))
        if k == 'B2':
            for x in (17, 31): point(im, FOURRURE[3], *[(x + i, 52) for i in range(0, 6, 2)]); point(im, FOURRURE[2], *[(x + i, 52) for i in range(1, 6, 2)], *[(x + i, 53) for i in range(0, 6, 2)])
        if k == 'C2':
            for x in (17, 33): g(im, x, 49, '.aaa.\nabcda\nabdca\n.aba.\n..a..', dict(zip('abcd', ACIER[:4])))
    if quoi == 'buste':
        if f == 1: torse(im, {'A': BRIQUE, 'B': LIN, 'C': LIN}[v])
        if k == 'A1':                                              # tablier de cuir, truelle à la ceinture
            forme(im, [(22, 30), (32, 30), (34, 38), (36, 50), (28, 52), (19, 50), (20, 38)], CUIR, plis=(((24, 41), (22, 50)), ((30, 41), (31, 51))), sombre=.25, clair=.6)
            for i in range(6): point(im, CUIR[1], (22 - i // 2, 29 - i), (32 + i // 3, 29 - i))
            forme(im, [(25, 42), (33, 42), (33, 48), (26, 48)], CUIR, sombre=.1, clair=.9)
            g(im, 26, 36, '..ccc.\n..cac.\n..cbc.\n..cec.\n.cedc.\ncedddc\ncedddc', dict(a=BOIS[3], b=BOIS[2], c=ACIER[0], e=ACIER[2], d=ACIER[3]))
            for x in range(20, 26): point(im, CUIR[1], (x, 39))
            for x in range(32, 35): point(im, CUIR[1], (x, 39))
        if k == 'B1':                                              # gilet olive ouvert, corde en bandoulière
            forme(im, [(18, 24), (25, 24), (27, 31), (26, 40), (18, 40), (17, 30)], OLIVE, plis=(((23, 28), (21, 38)),), sombre=.3, clair=.7)
            forme(im, [(31, 24), (35, 26), (36, 32), (34, 40), (30, 40), (30, 31)], OLIVE, sombre=.2, clair=.5)
            g(im, 19, 36, 'qQjjJJjjjjJjQQq\nqQQjjjjjjjjQQQq\nqqqqqqqqqqqqqqq', dict(zip('qQjJ', CUIR))); boucle(im)
            for i in range(17):
                x, y = 20 + i, 25 + i * 12 // 17
                for j, c in enumerate((0, 3 if i % 3 else 2, 2 if i % 3 else 1, 3 if i % 3 == 1 else 2, 0)): point(im, TERRE[c], (x, y + j))
        if k == 'C1':                                              # gilet raisin boutonné, serviette à la ceinture
            forme(im, [(18, 24), (24, 24), (27, 29), (31, 24), (35, 26), (36, 32), (34, 40), (19, 40), (17, 30)], RAISIN, plis=(((22, 29), (21, 38)), ((32, 29), (31, 38))), sombre=.3, clair=.7)
            for y in range(30, 37): point(im, RAISIN[0], (27, y))
            point(im, BRONZE[3], (28, 31), (28, 34)); g(im, 19, 37, 'qQjjJJjjjjJjQQq\nqQQjjjjjjjjQQQq\nqqqqqqqqqqqqqqq', dict(zip('qQjJ', CUIR))); boucle(im)
            forme(im, [(30, 39), (35, 39), (36, 50), (32, 51)], LIN, plis=(((33, 41), (33, 50)),), sombre=.2)
            point(im, RAISIN[2], (32, 48), (33, 48), (34, 48), (35, 48))
        if f == 2:
            if v == 'C':                                           # cotte de mailles et tabard raisin à la grappe
                forme(im, CUISSES, ACIER[:4], motif=maille); forme(im, TORSE, ACIER[:4], motif=maille)
                forme(im, [(21, 24), (32, 24), (33, 38), (35, 50), (28, 53), (20, 50), (21, 38)], RAISIN, plis=(((24, 40), (22, 50)), ((30, 40), (31, 51))), sombre=.25, clair=.65)
                for x in range(21, 35): point(im, BRONZE[2 if x > 23 else 1], (x, 49 + (24 < x < 32) + (26 < x < 30)))
                g(im, 25, 28, '..a.b.\n.aab..\ncdcdc.\ndcdcd.\n.cdc..\n..d...', dict(a=OLIVE[3], b=OLIVE[2], c=BRONZE[3], d=BRONZE[2]))
            else:
                r = {'A': BRIQUE, 'B': OLIVE}[v]; 
                for pts, cy in ((CUISSES if v == 'A' else CUISSES_2, 39), (TORSE if v == 'A' else TORSE_2, 24)):
                    c = Image.new('RGBA', (N, N)); forme(c, pts, r, motif=rivets(r) if v == 'A' else None)
                    if v == 'B': L.fines(c, lambda x, y: r + [hx('c0cc84')], 28, 9, cy)
                    L.lisere(c) if v == 'A' else None; im.alpha_composite(c)
            g(im, 20, 36, 'qQjjJJjjjjJQq\nqQQjjjjjjjQQq\nqqqqqqqqqqqqq', dict(zip('qQjJ', CUIR))) if v == 'B' else g(im, 19, 36, 'qQjjJJjjjjJjQQq\nqQQjjjjjjjjQQQq\nqqqqqqqqqqqqqqq', dict(zip('qQjJ', CUIR)))
            boucle(im)
    if quoi == 'bras_loin': bras(im, v, f, 'loin')
    if quoi == 'main_loin': g(im, *((42, 23) if k == 'C1' else (44, 32) if k == 'B2' else (44, 30)), T.POING, POING)
    if quoi == 'sous' and k == 'C1': tonneau(im)
    if quoi == 'bras_pres': bras(im, v, f, 'pres')
    if quoi == 'dessus':
        if k == 'A2': g(im, 12, 24, EPAULE, dict(zip('abcdefg', [BRIQUE[0], BRIQUE[1], BRIQUE[2], BRIQUE[3], BRONZE[1], BRONZE[2], BRONZE[3]])))
        if k == 'B2': 
            g(im, 12, 24, MACHOIRE, dict(zip('abcdw', IVOIRE[:4] + [IVOIRE[4]]))); bouclier(im, 12, 41, 10.6)
        if k == 'C2':
            g(im, 12, 24, EPAULE, dict(zip('abcdefg', [CUIR[0], CUIR[1], CUIR[2], CUIR[3], CUIR[0], CUIR[1], CUIR[2]]))); bouclier(im)
    if quoi == 'col':
        if k == 'A1': g(im, 21, 23, '.abccccccba.\nabcddcccddba\n.aabbbccbaa.\n...aaaaaa...', dict(zip('abcd', LIN)))
        if k == 'A2': g(im, 21, 23, '.abccddccba.\nabcddddccdba\n.aabbccbbaa.\n...aaaaaa...', dict(zip('abcd', BRONZE)))
        if k == 'B2':
            g(im, 18, 22, """
..a..a.....a..a..
.aba.ba...abaaba.
abcbacbaaabcbacba
.bcdcdcbcbcdcdcb.
aabcdcdcdcdcdcbaa
..abacdcbdcbaba..
....a.abcba.a....
.......a.a.......
""", dict(zip('abcd', FOURRURE)))
            g(im, 22, 28, 'q.........q\n.q.w.w.w.q.\n..qwqwqwq..\n...i.w.i...\n.....i.....', dict(q=CUIR[1], w=IVOIRE[4], i=IVOIRE[2]))
        if k == 'C2': g(im, 21, 23, '.abccddccba.\nabcdcdcdcdba\n.aabcbcbcba.\n...aaaaaa...', dict(zip('abcd', ACIER[:4])))
    if quoi == 'cou': g(im, 21, 21, COU, VISAGE)
    if quoi == 'tete': g(im, 18, 4, TETE, VISAGE)
    return im


ORDRE = ('dos', 'arme', 'jambes', 'buste', 'bras_loin', 'main_loin', 'sous', 'bras_pres', 'dessus', 'cou', 'col', 'tete')
def dessine(v, f, souffle=0):
    """souffle = 1 : la tête et le col descendent d'un pixel (respiration)."""
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        dy = (-MONTE[v] if f == 2 and c not in ('arme', 'jambes') else 0) + (souffle if c in ('tete', 'col') else 0) + (c == 'tete')
        im.alpha_composite(decale(couche(c, v, f), dy))
    return im


def decale(c, dy):
    o = Image.new('RGBA', (N, N)); o.paste(c, (0, dy)); return o


if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for v in 'ABC':
        objet(v).save(os.path.join(d, 'lance-bastien-%s.png' % v.lower()))
        for f in (1, 2): dessine(v, f).save(os.path.join(d, 'bastien-%s%d.png' % (v.lower(), f)))
