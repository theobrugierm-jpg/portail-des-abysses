"""Théo, jeune pêcheur de l'Anse-aux-Mouettes (Salvène, Côte Dorée), sprite de combat 64x64. Pas encore validé par Théo.
Mêmes codes que Gérard et Eris (outils/sprites-ia/GUIDE-STYLE.md) ; il tient sa canne à pêche ; `lance` (lance de Théo déjà validée,
lance-theo-64-endormie.png) sert à la forme 3, dans lignee.py.
Construit par couches (filet, canne, jambes, buste, bras, tête) pour pouvoir l'animer. Tout est dessiné ici, visage compris.
Usage : python3 outils/theo/theo.py [dossier, par défaut outils/sprites-ia] -> theo.png, theo-attente.png et theo-pieces/*.png"""
import math, os, sys
from PIL import Image
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CHATAIN = R('4e2a1c 7c5038 98694a b88860')          # cheveux châtain rasés à ras, golfes creusés (Théo, 30/12/2026)
PEAU = R('7a3428 bc6c4a e8ac7c fad4a8')
LIN = R('5e5266 a89ca6 dcd2c4 faf4e6')
EAU = R('10303e 1c5c70 2c90a0 5cc0c4 b0ece0')
TOILE = R('18203c 2a3e68 40608e 6a90b8')
CORAIL = R('6c1e24 b8403a ec7a5c')
CORDE = R('1c3a38 34645a 5c9480 9cc8a8')
CUIR = R('2c1810 5e3a22 946236 c8945a')
ACIER = R('0c1624 1e4a6a 3c7890 5aa0b4 8cd0dc d8f4f4')
FLOTTE = R('2a1e18 5a4a3a 7e6a54 a8947a cbb898')
GAINE = R('0e2244 1e4a8a 4a84c4')
C = {}
for r, l in ((CHATAIN, '6789'), (PEAU, 'lmuC'), (LIN, 'LADF'), (EAU, 'Vvewi'), (TOILE, 'RSMK'), (CORAIL, 'xyz'), (CORDE, 'cdfg'),
             (CUIR, 'qQjJ'), (ACIER, '012345'), (R('201828 1c58c0 60b4fc fcfcfc'), 'nTtW')):
    C.update(zip(l, r))

TETE = """
.................
.................
.......66666.....
.....667788866...
....67778899986..
...67777889999l..
...67777788999Cl.
..677777uC899CCl.
..67777uCCC89CCCl
..6777uCCCCCCCCCl
...678lCunnnCCnnl.
...67lumCtWCCtWl.
....6lmuCTtCuTtl.
....lluuuCCCuCCl.
.....lmuCCCCCul..
......lmuuCuuul..
......lmmuuuul...
......lmmmlll....
"""
FOULARD = """
...xyyyyyyx...
.xxyzzzzzyyxx.
xyyzyyzzzyzyyx
.xxyyyyyyyyxx.
...xxxyzyxx...
.....xyxzyx...
....xyyx.xzx..
.....xx...x...
"""
BUSTE = """
...LLLADDDDDLLLL....
.LLADDDDFFDDDFFFLL..
LADDDDFFDuCuDFFFFDL.
LADDDFFFDuCCuDFFFFDL
LADDDFFDAuCCuADFFFFL
LAADDFFDAuCuCADFFFFL
LAADDFFFDAuCuADFFFDL
.LAADFFFFDAuADFFFDL.
.LAADDFFFFDADFFFDDL.
..LAADFFDFFDFFFDDL..
..LAADDFFDFFDFFDDL..
...LAADDFFDFFDDAL...
...LLAAADDAFFDDALL..
...VvveewwwwweeevV..
...VveeewwiiwweevV..
...VvvveewwwweeevV..
....VVvvvveeeevVV...
"""
PAN = """
.....Vvev.
...VVveev.
.VVveewevV
VvewweevV.
.VVvveVV..
VvewvV....
.VVVV.....
"""
JAMBES = """
...RSMMMMMMMMMMSR.......
...RSMMMMMKMSMMMSR......
..RSSMMMMKMSRSMMMMR.....
..RSMMMMKMMSRSMMMKMSR...
..RSMMMMKMMSRSSMMKMSR...
.RSSMMMKMMSR.RSMMMKMSR..
.RSMMMMKMMSR.RSSMMKMSR..
.RSMMMKMMMSR..RSMMMKMSR.
.RSMMMKMMSR...RSMMMKMSR.
.RSSMMKMMSR...RSSMMKMSR.
.RSMMMMMMSR....RSMMMMMSR
.RSSMMMMSR.....RSMMMMMSR
.RKKKKKKKR.....RKKKKKKKR
..SSSSSSR.......SSSSSSR.
...lmuuCl........lmuCCl.
...lmuuCl........lmuuCl.
...lmuuCl........lmuuCl.
....lmuCl.........lmuCl.
....lmuCl.........lmuCl.
...qQmjuq........qQmjuq.
...qjQjCCqq......qjQjCCqq
...qQjjQjjJq.....qQjjQjjJq
....AAAAAAAA......AAAAAAAA
"""
POING = """
.llll.
lCCCul
lmmmCl
lCCCul
lmmmCl
lCCCul
.llll.
"""
POING_LANCE = """
.llll.
lCCCul
lmmmCl
lCCCul
lmmmCl
lCCCul
.llll.
"""
FLOTTEUR = """
.qqq.
qjJJq
qQjJq
qQQjq
.qqq.
"""
POISSON = """
.00...00.
.0340340.
..03540..
...0450..
...0340..
...0250..
"""


def grille(im, x0, y0, g):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch not in '. ' and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = C[ch]


def membre(im, pts, r):
    """Bras : pts = [(x, y, demi-largeur)...], lumière en haut à droite."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        g = math.hypot(xb - xa, yb - ya) or 1
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / g ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray:
                    e = (dx * .6 - dy * .8) / ray; val[x, y] = 3 if e > .05 else 2 if e > -.5 else 1
    p = im.load()
    for (x, y), k in val.items():
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        p[x, y] = r[0 if bord else k]


PROFIL = (0, 3, 5, 7, 8, 9, 10, 10, 11, 11, 11, 11, 11, 10, 10, 9, 8, 6, 3)
def filet(im):
    """Filet roulé jeté derrière l'épaule : mailles en losange sur fond sombre, corde de bord."""
    val = {(x, 25 + j + (21 - x) // 5) for j, l in enumerate(PROFIL) for x in range(15 - l, 16 + l // 2)}
    p = im.load()
    for x, y in val:
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        maille = (x + y) % 5 == 0 or (x - y) % 5 == 0
        p[x, y] = C['f' if bord and y < 33 else 'd' if bord else 'c' if not maille else 'g' if (x - 11) ** 2 + (y - 32) ** 2 < 26 else 'f']


BAS, HAUT = (42, 62), (52.5, 1)          # talon et pointe de la lance
LONG = math.dist(BAS, HAUT); UX, UY = (HAUT[0] - BAS[0]) / LONG, (HAUT[1] - BAS[1]) / LONG
sur = lambda t: (BAS[0] + UX * t, BAS[1] + UY * t)
def lance(im, nue=False, courte=False):
    """Lance inrunée endormie (nue : sans ailerons ni coquillage ; courte : lame simple de la forme 2) : talon d'acier, bois flotté, poignée bleue, bagues de nacre, ailerons, longue pointe en feuille."""
    def demi(t):
        if t < 4: return .5 + t * .3
        if t < 42: return 2.2 if not courte and any(abs(t - b) < 1 for b in (14, 30, 40.5)) else 1.6
        if courte: return 1.6 if t < 47 else 1.6 + 1.5 * math.sin(math.pi / 2 * (t - 47) / 4) if t < 51 else 3.1 * max(0, 1 - ((t - 51) / (LONG - 53)) ** 1.7) if t < LONG - 2 else -1
        if t < 45: return 1.7
        return 1.7 + 2.3 * math.sin(math.pi / 2 * (t - 45) / 6) if t < 51 else 4 * (1 - ((t - 51) / (LONG - 51)) ** 1.7)
    val = {}
    for x in range(N):
        for y in range(N):
            dx, dy = x - BAS[0], y - BAS[1]; t, b = dx * UX + dy * UY, dx * -UY + dy * UX
            if 0 <= t <= LONG and abs(b) <= demi(t): val[x, y] = t, b
    p = im.load()
    for (x, y), (t, b) in val.items():
        bague = not courte and any(abs(t - q) < 1 for q in (14, 30, 40.5))
        bord = any(q not in val for q in ((x - 1, y), (x + 1, y)))
        if bague: c = ACIER[2 if b < -.8 else 5 if b < .8 else 4]
        elif t < 4 or t > 41.5: c = ACIER[0 if bord and b < 0 else 1 if bord else 5 if abs(b) < .55 else 2 if b < 0 else 4 if b < 1.8 else 3]
        elif 15 <= t <= 29: c = GAINE[0 if b < -.8 else 2 if int(t + b) % 3 else 1]
        else: c = FLOTTE[0 if b < -.8 else 4 if b < .6 and int(t) % 5 else 2]
        p[x, y] = c
    if nue: return
    x, y = sur(43); x, y = round(x), round(y)
    grille(im, x - 7, y - 5, '.00...\n0440..\n03.030\n.0.030\n...0320\n....00')      # ailerons à barbillon
    grille(im, x + 1, y - 4, '...00.\n..0440\n030.40\n0300.0\n0230..\n.00...')
    grille(im, x + 3, y + 2, '.S.\n.M.\n.S.\n.M.\n050\n454\n030')        # cordon et coquillage


BAMBOU = R('3c2410 7a5424 b88a3c e4c478')
def canne(im):
    """Canne à pêche de bambou, pliée vers le bout, fil, bouchon et hameçon (forme 1 ; la lance arrive à la forme 2)."""
    p = im.load(); val = {}
    for i in range(400):
        u = i / 399; x = 43 + 6.5 * u + 9.5 * u ** 3; y = 62 - 59 * u; e = 1.7 - 1.3 * u
        for k in range(-2, 3):
            if abs(k) <= e and y >= 2: val.setdefault((round(x) + k, round(y)), (u, k))
    for (x, y), (u, k) in val.items():
        noeud = round(u * 59) % 9 == 0
        c = BAMBOU[1 if noeud else 0 if (x - 1, y) not in val and u < .75 else 3 if k == 0 and u < .8 else 2 if u < .8 else 1]
        if .3 < u < .42 or .55 < u < .6: c = GAINE[0 if (x - 1, y) not in val else 2 if y % 2 else 1]          # poignée et fil enroulé
        p[x, y] = c
    for y in range(4, 27): p[59 + (y > 9) + (y > 20), y] = C['A']
    grille(im, 60, 18, '.x.\nxyz\nxyz\nWWF\n.L.'); grille(im, 58, 26, '..3\n0.3\n033')


def couches(im, quoi):
    if quoi == 'filet':
        grille(im, 5, 23, POISSON); filet(im)
        for x, y in ((1, 37), (7, 42)): grille(im, x, y, FLOTTEUR)
    if quoi == 'canne': canne(im)
    if quoi == 'jambes': grille(im, 14, 40, JAMBES)
    if quoi == 'bras_loin':
        membre(im, [(40, 34, 2.6), (45, 33.5, 2.3)], PEAU); membre(im, [(33, 28.5, 3.8), (38, 34, 3.7)], LIN)
    if quoi == 'main_loin': grille(im, 44, 30, POING_LANCE)
    if quoi == 'buste': grille(im, 16, 24, BUSTE); grille(im, 10, 37, PAN)
    if quoi == 'foulard': grille(im, 20, 21, FOULARD)
    if quoi == 'tete': grille(im, 18, 4, TETE)
    if quoi == 'bras_pres':
        membre(im, [(17, 36, 3), (24, 33, 2.4)], PEAU); membre(im, [(19, 28.5, 3.9), (16, 33.5, 3.7)], LIN)
        p = im.load()
        for i, (x, y) in enumerate(((25, 29), (24, 28), (23, 27), (22, 26), (21, 25), (20, 24), (19, 24), (18, 24))):      # corde du filet
            p[x, y] = C['f' if i % 2 else 'g']; p[x - 1, y] = C['c']
        grille(im, 24, 29, POING)
    return im


ORDRE = ('filet', 'canne', 'jambes', 'bras_loin', 'main_loin', 'buste', 'bras_pres', 'foulard', 'tete')
def dessine(quoi=ORDRE):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c in quoi: im.alpha_composite(couches(Image.new('RGBA', (N, N)), c))
    return im


def attente():
    """Respiration en 4 images de 0,2 s : la tête et le foulard descendent d'un pixel, le filet suit une image plus tard."""
    images = []
    for tete, filet in ((0, 0), (1, 0), (1, 1), (0, 1)):
        im = Image.new('RGBA', (N, N))
        for c in ORDRE: im.alpha_composite(dessine((c,)), (0, tete if c in ('tete', 'foulard') else filet if c == 'filet' else 0))
        images.append(im)
    return images


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    dessine().save(os.path.join(d, 'theo.png'))
    os.makedirs(os.path.join(d, 'theo-pieces'), exist_ok=True)
    for c in ORDRE: dessine((c,)).save(os.path.join(d, 'theo-pieces', c + '.png'))
    p = Image.new('RGBA', (4 * N, N))
    for i, im in enumerate(attente()): p.paste(im, (i * N, 0))
    p.save(os.path.join(d, 'theo-attente.png'))
