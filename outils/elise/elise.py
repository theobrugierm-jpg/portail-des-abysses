"""Elise, mage de la Lumière à Lumen, sprite de combat 64x64 (fiche de Théo et photo d'inspiration, 02/01/2027).
Trois traits : boucles brunes et frange rideau, robe grenat brodée d'or à courte cape ivoire, fil d'or.
Deux poses : main au médaillon (dialogues) et main levée qui tisse la lumière ('tisse'). L'autre main reste sur la hanche.
Construite par couches (ORDRE) pour pouvoir l'animer. Règles : outils/sprites-ia/GUIDE-STYLE.md. Tout est dessiné ici.
Gardés pour plus tard : coupes de robe 'epaules', 'redingote', 'longue', et variations 'voyage', 'fourrure', 'ruban', 'inverse'.
Usage : python3 outils/elise/elise.py [dossier, par défaut outils/sprites-ia] -> elise.png, elise-fil.png, elise-attente.png,
        elise-fil-attente.png, elise-pieces/*.png"""
import math, os, sys
from PIL import Image, ImageDraw
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = lambda s: [hx(c) for c in s.split()]
# rampes, du contour au reflet
CHEV = R('1e1014 3a2020 563226 7c4e34 b48454')
PEAU = R('74303a b8664e e8a480 fad0ae ffeeda')
IVOIRE = R('5c4a4e a8988e dcd0bc f6f0e0 ffffff')
NUIT = R('0c1028 1a2450 2c3c7c 4c64ac')
ANTHRA = R('101018 23242e 383a48 5a5e70')
CUIR = R('140e14 2e1e22 50342e 805640')
OR = R('7a4a14 e0a83c fce49c')
C = {}
for r, l in ((CHEV, 'oabhH'), (PEAU, 'lmuCc'), (OR, 'xyz'), (IVOIRE, 'LADFX'), (CUIR, 'wvVk'), (ANTHRA, 'RSMK'),
             (R('1e1418 465870 a0b2c4 fcfcfc e89888'), 'nTtWr')):
    C.update(zip(l, r))

TETE = """
......ooooo.......
....oobhhbboo.....
...obbhHhhbbbo....
..obbhHhhbbhhbo...
..obhHhbbabhHhbo..
.obbhHhbbaabhHbo..
.obhhhbbaCCabhhbo.
.obhHbbaCCcCabhbbo
..obhbaaCCCCCabhbo
..oabbmmCCCCmmbbo.
.obbabnnnCCCnnno..
obhHbuWTtCCCWTabo.
obHhbuCTtCCCTtbhbo
obhbabuCCCCuCubHbo
.obbabluCCCCulbhbo
..oobbaluuuulabbo.
...oabo.llll.obo..
"""
CLIN = {10: '.obbabCCCCCCCCbo..', 11: 'obhHbunnnCCCnnabo.', 12: 'obHhbuCCCCCCCCbhbo'}
COU = """
.lmml.
.lmmul
.lCCul
.lCCCl
lCCCCu
"""
# longueurs ondulées : elles s'arrêtent aux épaules, pointes vers l'extérieur
MECHE_PRES = """
..obhbo..
.obHhbo..
obHhbao..
obhbaoo..
.obbobbo.
..oobhHbo
...obHhbo
..oabhbao
.obbabao.
obHhboo..
obhbao...
.obbobo..
..oobhbo.
...obbo..
....oo...
"""
MECHE_LOIN = """
.obho..
..obHbo
..abhbo
.obbao.
obHbo..
obhbo..
.obbbo.
..obhbo
..oabo.
...oo..
"""
NUQUE = """
oaaaaaaaaaao
oaaaaaaaaaao
.oaaaaaaaaao
.oaaaaaaaao.
.oaaaaaaaao.
..oaaoaaaao.
"""
MAIN_HANCHE = """
.lll..
lCCCul
lCcCCl
.lCuCl
..lCuC
...lll
"""
MAIN_LEVEE = """
.l.l.l
lClClC
lClClC
lCCCCl
lCcCCl
.lCCl.
"""
RUBAN = """
.RR..R.
RMMRRMR
RSMMMKR
.RSMMR.
RSMRRMR
RMR..RR
.R.....
"""
MAIN_COEUR = """
.lll..
lCCCl.
lCcCCl
.lCuCl
..lll.
"""
BOTTE = """
.wvVk..
.wvVk..
.wvVk..
.wvVw..
.wvVVw.
.wvVVkw
.wvwVVw
.ww.www
"""


def grille(im, x0, y0, g, c=C):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch in c and 0 <= x0 + i < N and 0 <= y0 + j < N: p[x0 + i, y0 + j] = c[ch]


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


def ourlet(im, xa, xb, c=OR):
    """Liseré d'or au bas d'un vêtement : juste au-dessus du contour, colonne par colonne."""
    p = im.load()
    for x in range(xa, xb + 1):
        y = max((y for y in range(N) if p[x, y][3]), default=0)
        if y and p[x, y - 1][3]: p[x, y - 1] = c[2 if x % 4 == 1 else 1]


def ligne(im, pts, c): ImageDraw.Draw(im).line(pts, fill=c)


BRAS_PRES = [(26, 30, 2.3), (20, 36.5, 2), (23.5, 41, 1.7)]
BRAS_LOIN = [(36.5, 30, 2.1), (39.5, 36.5, 2.1), (36, 35.5, 1.7)]
ROUGES = {'carmin': R('24060e 6c1020 a81c30 dc4a4c'), 'vermeil': R('2c0a0a 8c1c18 cc3424 f46c48'), 'grenat': R('1e0812 4a1428 7c2440 ac4660')}
ROUGE = ROUGES['grenat']
TISSU = {'cape': ROUGE, 'epaules': ROUGE, 'redingote': ROUGE, 'longue': ROUGE}


def jambes(im, r):
    """Jambes en pantalon ajusté et bottes fines, visibles quand la jupe est fendue."""
    for l, x in (([(33.5, 43, 2.8), (35.5, 49, 2.3), (35.5, 56, 1.7)], 33), ([(28.5, 43, 2.9), (27.5, 49, 2.3), (26.5, 56, 1.8)], 24)): membre(im, l, r); grille(im, x, 54, BOTTE)


# variations de la robe à courte cape : 'brodee', 'inverse', 'fourrure', 'voyage', 'tisse', 'ruban' (elles se combinent)
BRAS_TISSE = [(36.5, 30, 2.1), (43, 33.5, 2.1), (47, 27, 1.7)]
LOIN_TISSE = [([(24, 42), (-12, 36), (4, 2), (30, 5)], .2, 1), ([(30, 5), (42, 7), (46, 12), (46, 20)], .2, 0),
              ([(24, 43), (4, 30), (6, 12), (24, 9)], .6, -1), ([(24, 9), (42, 1), (56, 8), (50, 21)], .6, 0)]
PRES_TISSE = [([(50, 22), (66, 24), (63, 42), (55, 50)], .5, 1), ([(24, 43), (12, 54), (2, 44), (6, 56)], .7, -1)]
def buste_robe(im, T):
    """Corsage cintré : clair à droite, une couture au milieu."""
    forme(im, [(26, 29), (28, 28), (34, 28), (37, 29), (37, 34), (34, 38), (35, 40), (27, 40), (28, 38), (25, 34)], T,
          [(1, (26, 30), (28, 39)), (3, (36, 31), (34, 38)), (1, (31, 35), (31, 39))])


def couches(im, quoi, tenue, clin=False, T=None, var=()):
    p = im.load(); T = T or TISSU[tenue]; I = IVOIRE
    if 'inverse' in var: T, I = IVOIRE[:4], NUIT + [hx('7c94d8')]
    if quoi == 'nuque':
        grille(im, 24, 21, NUQUE); grille(im, 26, 21, NUQUE)
        if 'ruban' in var: grille(im, 20, 15, RUBAN, dict(zip('RSMK', T)))
    if quoi == 'pan' and tenue == 'longue':                                      # longue cape derrière la robe
        forme(im, [(25, 29), (38, 29), (42, 40), (46, 56), (40, 58), (24, 58), (14, 57), (19, 42)], I,
              [(1, (23, 36), (18, 55), (22, 56), (26, 38)), (3, (21, 42), (16, 56)), (1, (40, 38), (42, 56)), (3, (41, 42), (44, 55))])
        ourlet(im, 15, 45)
    if quoi == 'jambes' and 'voyage' in var: jambes(im, ANTHRA)
    elif quoi == 'jambes': grille(im, 32, 54, BOTTE); grille(im, 25, 54, BOTTE)
    if quoi == 'cou': grille(im, 29, 24, COU)
    if quoi == 'buste':
        buste_robe(im, T)
        if tenue == 'epaules':                                                   # épaules nues, décolleté droit ourlé d'ivoire
            forme(im, [(25, 30), (28, 28), (34, 28), (38, 30), (37, 33), (26, 33)], PEAU, [(3, (28, 30), (35, 30)), (2, (27, 31), (36, 31)), (4, (35, 29), (36, 30))])
            p[29, 29] = p[34, 29] = PEAU[2]; grille(im, 29, 26, 'lCCu\nlCCCu\nlCCCul')
            ligne(im, [(25, 33), (31, 34), (37, 33)], I[3]); ligne(im, [(26, 34), (31, 35), (36, 34)], I[1])
        elif tenue == 'redingote': grille(im, 29, 27, 'LFXFL\n.LFL.')
        else: grille(im, 29, 27, 'lCCul\n.lCl.\n..l..')
    if quoi == 'jupe':
        if tenue == 'epaules':                                                   # fourreau ajusté qui s'évase en corolle
            forme(im, [(27, 39), (35, 39), (37, 44), (36, 50), (40, 55), (43, 59), (36, 60), (29, 60), (20, 59), (24, 54), (26, 49), (25, 44)], T,
                  [(1, (26, 42), (27, 50), (22, 58), (26, 58), (29, 49), (28, 42)), (3, (35, 42), (35, 50), (41, 58), (38, 58), (34, 50)), (3, (31, 50), (29, 58)), (1, (33, 50), (34, 59)), (1, (32, 43), (31, 48))])
            forme(im, [(27, 38), (34, 38), (36, 41), (31, 43), (26, 41)], I, [(1, (28, 40), (31, 41)), (3, (33, 39), (34, 40))])
            forme(im, [(27, 41), (30, 42), (29, 53), (26, 52)], I, [(1, (27, 43), (27, 51)), (3, (29, 44), (28, 51))]); p[29, 41] = OR[2]; p[30, 41] = OR[1]
            ourlet(im, 21, 42)
        elif 'voyage' in var:                                                    # jupe plus courte, fendue devant : elle peut courir
            forme(im, [(27, 39), (33, 39), (32, 46), (30, 54), (21, 53), (23, 46)], T, [(1, (26, 42), (23, 52), (26, 52), (28, 43)), (3, (30, 43), (28, 53)), (1, (31, 42), (30, 48))])
            forme(im, [(32, 39), (35, 39), (39, 46), (42, 52), (38, 53), (35, 46)], T, [(3, (35, 42), (40, 51)), (1, (34, 42), (37, 51))])
            ourlet(im, 22, 29); ourlet(im, 39, 41); ligne(im, [(32, 43), (30, 53)], OR[1]); ligne(im, [(34, 43), (38, 52)], OR[1])
            ligne(im, [(28, 40), (34, 40)], OR[1]); p[31, 40] = p[32, 40] = OR[2]; p[31, 41] = OR[1]
        else:
            forme(im, [(27, 39), (35, 39), (38, 45), (40, 52), (42, 58), (36, 59), (29, 59), (22, 58), (23, 50), (24, 44)], T,
                  [(1, (26, 42), (24, 57), (27, 57), (28, 44)), (3, (35, 41), (38, 50), (40, 57), (38, 57), (36, 48)), (1, (32, 43), (33, 58)), (3, (30, 46), (29, 57)), (1, (35, 48), (36, 58))])
            if tenue == 'redingote':                                             # jupon ivoire sous la robe ouverte
                forme(im, [(31, 41), (33, 41), (37, 58), (34, 59), (29, 59), (27, 58)], [I[1]] + I[1:], [(1, (31, 45), (29, 57)), (3, (33, 47), (34, 57)), (1, (32, 50), (32, 58))])
                ligne(im, [(30, 43), (26, 58)], OR[1]); ligne(im, [(34, 43), (38, 58)], OR[1])
            ourlet(im, 23, 41); ligne(im, [(28, 40), (34, 40)], OR[1]); p[31, 40] = p[32, 40] = OR[2]
            if tenue == 'redingote':
                for y in (33, 35, 37): p[29, y] = p[32, y] = OR[1]
            else: p[31, 41] = OR[1]
            if 'brodee' in var:                                                  # fil d'or brodé : rinceaux au bas de la jupe
                for i, x in enumerate(range(24, 41)):
                    y = 53 + round(1.4 * math.sin(i * 1.05)); p[x, y] = OR[1]
                    if i % 6 == 1: p[x, y + 1] = p[x, y - 1] = OR[2]
                for x, y in ((26, 49), (30, 47), (35, 48), (38, 50), (32, 44), (28, 45)): p[x, y] = OR[1]
    if quoi == 'bras_loin':
        if tenue == 'epaules': membre(im, BRAS_LOIN[:2], PEAU); membre(im, [(38.7, 34.5, 2)] + BRAS_LOIN[1:], T)
        else: membre(im, BRAS_TISSE if 'tisse' in var else BRAS_LOIN, T)
        if 'tisse' in var: ligne(im, [(45, 27), (48, 28)], OR[1])
        else: ligne(im, [(37, 34), (37, 37)], OR[1])
    if quoi == 'bras_pres':
        if tenue == 'epaules': membre(im, BRAS_PRES[:2], PEAU); membre(im, [(21.5, 34.8, 2)] + BRAS_PRES[1:], T)   # longs gants du tissu de la robe
        else: membre(im, BRAS_PRES, T)
        ligne(im, [(21, 40), (22, 38)], OR[1]); grille(im, 22, 39, MAIN_HANCHE)
    if quoi == 'cape':
        if tenue == 'cape':
            forme(im, [(26, 28), (29, 28), (30, 31), (29, 35), (26, 38), (21, 38), (17, 36), (20, 32)], I, [(1, (21, 32), (19, 36)), (3, (26, 29), (23, 37)), (1, (28, 31), (26, 37))])
            forme(im, [(34, 28), (37, 28), (41, 32), (43, 36), (40, 37), (36, 35), (34, 31)], I, [(3, (37, 30), (41, 35)), (1, (36, 31), (39, 36))])
            ourlet(im, 18, 28); ourlet(im, 36, 42)
            if 'brodee' in var:
                for q in ((22, 34), (24, 33), (26, 32), (23, 32), (25, 35), (38, 32), (40, 34), (39, 31)): p[q] = OR[1]
            if 'fourrure' in var:                                                # col de fourrure : touffes claires, creux gris
                b = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(b)
                L = [(23, 29), (25, 31), (27, 30), (28, 32), (30, 32), (40, 30), (38, 31), (36, 30), (35, 32), (33, 32)]
                for x, y in L: d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=IVOIRE[0])
                for x, y in L: d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=IVOIRE[3])
                for x, y in L: d.point((x - 1, y + 1), fill=IVOIRE[1]); d.point((x + 1, y - 1), fill=IVOIRE[4])
                im.alpha_composite(b)
        if tenue == 'longue':                                                    # épaules drapées, agrafe d'or
            forme(im, [(25, 28), (29, 28), (30, 30), (27, 33), (22, 34), (22, 31)], I, [(3, (25, 29), (27, 30)), (1, (23, 32), (26, 32))])
            forme(im, [(34, 28), (37, 28), (40, 31), (40, 34), (36, 32), (33, 30)], I, [(3, (36, 29), (38, 31)), (1, (37, 32), (39, 33))])
        if tenue == 'redingote':                                                 # manches ballon et col droit
            membre(im, [(25.5, 30.5, 3.1), (23.5, 32.5, 2.9)], T); membre(im, [(37, 30.5, 2.8), (38.5, 32.5, 2.6)], T)
            forme(im, [(27, 25), (29, 26), (31, 30), (27, 30)], T); forme(im, [(35, 25), (36, 26), (36, 30), (33, 30)], T)
            ligne(im, [(28, 26), (31, 30)], OR[1]); ligne(im, [(35, 26), (33, 30)], OR[1])
        if tenue in ('cape', 'longue'): p[30, 29] = p[33, 29] = OR[2]; p[31, 30] = p[32, 30] = OR[1]
    if quoi == 'medaillon' and tenue == 'epaules':
        for q in ((29, 28), (30, 30), (30, 31), (34, 29), (34, 30), (33, 31), (33, 32)): p[q] = OR[1]
    if quoi == 'main_loin':
        if 'tisse' in var: grille(im, 45, 20, MAIN_LEVEE); grille(im, 31, 31, 'y.y\n.y.\nzyx\nyyx')
        else: grille(im, 32, 33, MAIN_COEUR); grille(im, 30, 34, 'zy\nyx')
    if quoi == 'meches': grille(im, 20, 23, MECHE_PRES); grille(im, 35, 23, MECHE_LOIN)
    if quoi == 'tete':
        g = TETE.strip('\n').split('\n')
        if clin: g = [CLIN.get(i, l) for i, l in enumerate(g)]
        grille(im, 22, 9, '\n'.join(g))
        if 'ruban' in var: grille(im, 25, 15, '.zy\nzyx\nyx.')                     # barrette d'or : une mèche tirée vers l'arrière
    return im


FIL = R('8a5a18 c88a30 f0c050 fce8a0 ffffff')
# fils de lumière : quatre points de contrôle, phase de l'éclat, balancement (px) ; les premiers passent derrière elle
LOIN = [([(24, 42), (-12, 36), (4, 2), (30, 5)], .2, 1), ([(30, 5), (50, 7), (58, 16), (53, 26)], .2, 1),
        ([(24, 43), (4, 30), (6, 12), (24, 9)], .6, -1), ([(24, 9), (48, -2), (66, 18), (58, 34)], .6, -1)]
PRES = [([(37, 36), (54, 40), (64, 30), (53, 21)], 0, 1), ([(37, 37), (50, 48), (62, 44), (58, 54)], .5, 1), ([(24, 43), (12, 54), (2, 44), (6, 56)], .7, -1)]


def fils(im, brins, ph, aiguilles):
    """Son timbre : la lumière tissée en fils. Un éclat blanc les parcourt ; il fait un nombre entier de tours par boucle."""
    p = im.load(); o = math.sin(2 * math.pi * ph); val = {}
    for P, d, bal in brins:
        P = [(x + bal * o * (i == 2), y + bal * o * (1.5 if i in (1, 2) else 0)) for i, (x, y) in enumerate(P)]
        for i in range(500):
            u = i / 499; v = 1 - u
            x, y = (round(sum(k * q[j] for k, q in zip((v ** 3, 3 * v * v * u, 3 * v * u * u, u ** 3), P))) for j in (0, 1))
            k = (u * 3 + d - 2 * ph) % 1; val[x, y] = FIL[4] if k < .1 else FIL[3] if k < .35 else FIL[2] if aiguilles or k < .7 else FIL[1]
        if aiguilles:                                                            # le fil finit en aiguille, chas compris
            (xa, ya), (x, y) = P[2:]; g = math.dist((xa, ya), (x, y)) or 1; dx, dy = (x - xa) / g, (y - ya) / g
            for k in range(7): val[round(x + dx * k), round(y + dy * k)] = FIL[4] if k != 1 else FIL[1]
    for (x, y), c in val.items():
        if 0 <= x < N and 0 <= y < N: p[x, y] = c
        if (x, y + 1) not in val and 0 <= x < N and 0 <= y + 1 < N: p[x, y + 1] = FIL[0][:3] + (70,)


ORDRE = ('fil_loin', 'nuque', 'pan', 'jambes', 'cou', 'buste', 'jupe', 'bras_loin', 'bras_pres', 'cape', 'medaillon', 'main_loin', 'meches', 'tete', 'fil_pres')
FIXE = ('fil_loin', 'fil_pres', 'pan', 'jambes', 'jupe')
def dessine(tenue='cape', quoi=ORDRE, clin=False, T=None, magie=True, ph=0, souffle=0, var=()):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE:
        if c not in quoi: continue
        k = Image.new('RGBA', (N, N))
        if c[:3] == 'fil':
            if magie: fils(k, ((LOIN_TISSE, PRES_TISSE) if 'tisse' in var else (LOIN, PRES))[c == 'fil_pres'], ph, c == 'fil_pres')
        else: couches(k, c, tenue, clin, T, var)
        if c == 'pan' and ph:                                                    # le bas de la cape se balance d'un pixel
            for y in range(44, N):
                d = round(1.2 * math.sin(2 * math.pi * ph) * (y - 40) / 18)
                if d: l = k.crop((0, y, N, y + 1)); k.paste((0, 0, 0, 0), (0, y, N, y + 1)); k.paste(l, (d, y))
        im.alpha_composite(k, (0, 0 if c in FIXE else souffle))
    return im


def attente(tenue='cape', n=16, **k):
    """Boucle de 16 images : souffle d'un pixel, un clignement, la cape qui balance, l'éclat qui parcourt les fils."""
    return [dessine(tenue, ph=i / n, clin=i == 11, souffle=1 if n // 4 <= i < 3 * n // 4 else 0, **k) for i in range(n)]


def bande(images):
    w = Image.new('RGBA', (len(images) * N, N))
    for i, k in enumerate(images): w.paste(k, (i * N, 0))
    return w


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
    os.makedirs(os.path.join(d, 'elise-pieces'), exist_ok=True); f = lambda nom: os.path.join(d, nom + '.png')
    REPOS, TISSE = dict(var=('brodee',), magie=False), dict(var=('brodee', 'tisse'))
    dessine(**REPOS).save(f('elise')); dessine(**TISSE).save(f('elise-fil'))
    bande(attente(**REPOS)).save(f('elise-attente')); bande(attente(**TISSE)).save(f('elise-fil-attente'))
    for nom, c, k in (('tete', ('tete',), REPOS), ('boucles', ('meches',), REPOS), ('cape', ('cape',), REPOS), ('buste', ('cou', 'buste'), REPOS), ('jupe', ('jupe',), REPOS),
                      ('bras_hanche', ('bras_pres',), REPOS), ('bras_medaillon', ('bras_loin', 'main_loin'), REPOS), ('bras_leve', ('bras_loin', 'main_loin'), TISSE),
                      ('bottes', ('jambes',), REPOS), ('fil', ('fil_loin', 'fil_pres'), TISSE)):
        dessine(quoi=c, **k).save(f('elise-pieces/' + nom))
