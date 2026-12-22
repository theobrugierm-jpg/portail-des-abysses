"""Samson, frère de Tobie, commandant d'Ardance : sprite de combat 96x96, tiré du corps de la dernière forme de Tobie
(outils/sprites-ia/samson-corps-tobie.png = Tobie F4 sans aura, sans carnet ni épée). Même dessin, mêmes proportions fines ;
corps agrandi et étoffé, tête retouchée, armure bleu nuit à filets d'or et runes, cape ourlée, lame fendue en main.
Usage : python3 outils/samson/samson.py [dossier de sortie]  -> samson-acier-f1.png, -f2.png, -f2-anim.png
Ce Samson en acier bleu nuit est la première version ; la version retenue (plates rouges, épée plantée) est dans variantes.py."""
import os, sys, math
from PIL import Image
N = 96
ICI = os.path.dirname(os.path.abspath(__file__)); SPR = os.path.join(ICI, '..', 'sprites-ia')
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
DX = 24                                                      # avancée de la tête (Théo, 22/12)
OX, OY = 4, 11                                                # place du corps de Tobie sur la toile de Samson
COLS, LIGNES = (24, 30, 37), (26, 42, 48, 53)                 # colonnes et lignes doublées : carrure et taille
# métal gris de Tobie -> bleu nuit, assorti à la lame
METAL = {'504f59': '49526e', '2e292e': '272b3e', '26232a': '1f2233', '1c1a1d': '181926', '483b39': '363c54', '6a696f': '6f7d9c',
         'b78b78': '8f9dbb', 'e2c0b7': 'ccd8e6', '3a2e2e': '2c3046', '1e1616': '171826'}
CHEVEUX = {'z': 'f08a3c', 'j': 'c8501c', 'm': '9c3814', 'l': '6a2010', 'p': '38160e', 'D': 'd8661e'}
PEAU = {'i': 'f8d2ae', 'w': 'c86a52', 'c': '1e0e0c', 'F': 'fff6e8', 'G': 'e88a10', 'S': 'b8704e', 'T': 'e0a47e', 'B': '7e3218', 'b': 'a8542c', 'o': 'fcd45c', 'r': '94492a', 'R': 'b87048'}
# trois têtes au choix : A coupe courte et barbe, B cheveux tirés en catogan, C crinière en arrière et barbe
TETES = {'A': """
.................
.......jjzj......
.....jjzjjzzjj...
....jjzjjjjjjzj..
...mjjjjmjjmjjj..
...mmjmjjmjjmjm..
....lmmmjmmmiil..
....rrrlliiiiii..
....rrRiciiiiiw..
....Rwiiiccciw...
....RwiiiicFiw...
....BwTiiicGiw...
....BBTiiiiiiw...
....BBBbiiibB....
.....BBBbbbB.....""", 'B': """
.................
......jjjjj......
....jjzzjjzzj....
...jjzjjjjjjzj...
..mjjjjmmjjjjm...
..mjjmmjjmmjjm...
..lmmjjmmliiiml..
..lmjmmlliiiiii..
..llmmllciiiiiw..
.ollmliliccciw...
mlo.liwiiicFiw...
jml..wTiiicGiw...
jjm..wTiiiiiii...
mjl...STiiiiS....
ljm....SSTTSS....
.mj..............
.lm..............
..l..............""", 'C': """
......jj.zj......
....jjjzjjjzjj...
...jjzzjjzjjjzj..
..jjjjjjjjmjjjj..
.mjjjmjjjmjjmjm..
.mjjmjjjmjjmmlm..
.jjjmjjmmlliiil..
mjjmjjmllliiiii..
mjjmjmllciiiiiw..
mjmjmlliiccciw...
.jmjlwiiiicFiw...
.jjmlwTiiicGiw...
mjmlBBTiiiiiiw...
.jmlBBBbiiibB....
.mjjlBBBbbbB.....
..mjl............
...m............."""}

# têtes d'après l'exemple de Théo (22/12) : crinière rouge sombre en pointes, contour noir franc, regard dur
CRIN = {'k': '14060a', '1': '4c0d16', '2': '78181c', '3': 'a3261e', '4': 'cb3e28', '5': 'e57450', 'd': '15131f', 'D': '49526e'}
FACE = """
........k.............
.......k2k...kk.......
...k...k32kkk32k..k...
...k2kkk333233332k2k..
....k233334443233332k.
..kk.k33445433234433k.
.k2223334543323443322k
..k12333443321234331k.
...k2233433211T133k2k.
..k223332k21TiiiT1kk..
.kk1k2321k1Tiiiiiik...
....k12k11ciiiiiiwk...
.....k1k1wiiicccick...
......kk1wiiiicFiwk...
.......k1kTiiicGiwk...
........kSTiiiiiiTk...
........kkSTiiiiTk....
.........kkSSTTSk....."""
_l = [list(l.ljust(24, '.')) for l in FACE.split('\n')[1:]]
def _avec(pts, plus=()):
    l = [r[:] for r in _l]
    for y, x, t in pts:
        for j, ch in enumerate(t):
            if ch != ' ': l[y][x + j] = ch
    return [''.join(r) for r in l] + list(plus)
BANDEAU = [(8, 17, 'd'), (9, 16, 'd'), (10, 15, 'd'), (11, 14, 'd'), (12, 11, 'dddd'), (13, 11, 'dDDd'), (14, 12, 'dd'), (12, 15, 'icc'), (13, 15, 'icF'), (14, 14, 'iiiG')]
NUQUE = [(11, 2, 'k2'), (12, 3, 'k22k'), (13, 3, 'k322k'), (14, 2, 'k2331k'), (15, 3, 'k232kk'), (16, 3, 'k1321k'), (17, 4, 'k232k')]
TETES2 = {'D': _avec([]), 'E': _avec(BANDEAU), 'F': _avec(NUQUE, ['....k121k', '.....k2k', '......k'])}

# têtes d'après le second modèle de Théo (22/12) : grandes mèches franches, contour bordeaux, ombres chaudes sur la peau
MECHES = {'k': '26101a', '1': '45172a', '2': '6e2434', '3': '973236', '4': 'c94a44', '5': 'e2705a',
          'h': 'fbdcb4', 'i': 'f0b48c', 'm': 'dd8468', 'n': 'aa5a50', 's': '6e3238', 'e': '1a0e14', 'g': 'f4e6d8', 'G': 'c8761e'}
GRANDES = """
.........2..............
.........32.............
.........343............
...1......3443..........
....22....24442..12.....
.....2332.244433332.....
..k1..23433344332332....
...122334443244323443...
....k12344443234434442..
.k112223444432344324432.
...k12223344432344324432
....k1122334432i44322431
..k11k112234432hi442h242
......k1122432mhh42hh22.
.......k1k2331mhhh2hhm1.
.......k1kk221nhkkkhkk..
........kmsk1mhhkghhkg..
.........nmk2mhhkGhhkG..
.........ksnmmhhhhhhhm..
...........snmmhhhhms...
.............snnmms....."""
FRANCHE = """
...........2..............
...........32.............
...........343............
............443...........
.......kkkk.3442..........
.....k11kkkk12443.1k......
...112233322113442112.....
....k123333332344311342...
.....k122233223443213443221
....kk1123224442133213421.
...kkkk1221444443321344432
..kkkkk1124444433234k13421
....kkk122444334mi343k132.
...kkk1123442k3mihi43213..
....k.k122343nmhhim321k2..
......kk12342nkkkhmkkk1...
.......kmk231mhkghmkgk....
........mnk32mikGhikGm....
........snk2nmihhhhhim....
.........sk1snmihhhim.....
............ssnmiims......"""
# même tête raccourcie (épi, arrière, pointes) dans le roux de Tobie
COURTE = """
..........................
..........................
..........................
............2.............
............342...........
...........k2442..........
.........k2332443k1k......
........k23332443k242.....
.......k1333323443244321..
......k1233244421332442...
.....kk12234544433213442..
.......k1244544432k13441..
......kk12444334mi342k12..
........k23442k3mihi32k1..
.......k112343nmhhim32k...
.......k12342nkkkhmkkk....
.......kms231mhkghmkgk....
........mnk32mikGhikG.....
........snk2nmihhhhim.....
.........sk1snmihhim......
............ssnmims......."""
ROUX = {**MECHES, 'k': '38160e', '1': '651f0e', '2': '8c2a10', '3': 'bc4416', '4': 'e2601e', '5': 'ff9438'}
TETES3 = {'G': (GRANDES, MECHES), 'H': (FRANCHE, MECHES), 'I': (COURTE, ROUX)}

def etirer(src):
    """Double quelques colonnes et lignes du corps (pas la tête) : plus large d'épaules, plus haut, sans changer le dessin."""
    p = src.load(); out = Image.new('RGBA', (N, N)); q = out.load(); y2 = 0
    for y in range(15, 64):
        for _ in range(2 if y in LIGNES else 1):
            x2 = 0
            for x in range(64):
                for _ in range(2 if x in COLS else 1):
                    c = p[x, y]
                    if c[3]:
                        k = '%02x%02x%02x' % c[:3]; q[x2 + OX, y2 + OY + 15] = hx(METAL.get(k, k))
                    x2 += 1
            y2 += 1
    return out

OR = [hx(c) for c in ('7a4408', 'b87414', 'e0a028', 'fcd45c', 'fff2b8')]
RU = [hx(c) for c in ('8a3410', 'd8641c', 'ff9a34')]            # runes endormies : braise qui couve

FEU = [hx(c) for c in ('6a1010', 'b02408', 'e8500c', 'ff8c18', 'ffc83c', 'fff0a0', 'fffce8')]
NI = 8                                                        # images de l'animation éveillée

def langues(ancres, t):
    """Langues de feu (x, y, hauteur, demi-largeur), peintes par couches en une seule nappe. Rend {pixel: couleur}."""
    niv = {}
    for i, (x0, y0, h, w) in enumerate(ancres):
        ph = 2 * math.pi * (t / NI + i * .37); h += h * .22 * math.sin(ph)
        for y in range(int(y0 - h) - 1, int(y0) + 1):
            u = max(0, (y0 - y) / h)
            if u > 1: continue
            cx = x0 - h * .22 * u ** 1.4 + 1.2 * math.sin(ph + 4.5 * u) * u; ww = w * (1 - u) ** .8
            for x in range(int(cx - w) - 1, int(cx + w) + 2):
                e = 1 - abs(x - cx) / max(ww, .3)
                if e < 0 and abs(x - cx) > .5: continue
                niv[x, y] = max(niv.get((x, y), 0), max(0, e) * .5 + (1 - u) * .58)
    return {q: FEU[5 if v > .88 else 4 if v > .68 else 3 if v > .5 else 2 if v > .3 else 1] for q, v in niv.items() if 0 <= q[0] < N and 0 <= q[1] < N}

def eveil(im, lame, t, plates=False):
    """Armure et épée en flammes : runes incandescentes, acier qui rougit autour, cape qui brûle par l'ourlet, feu et aura derrière."""
    p = im.load(); RUNES = set(RU); ACIER = {hx(c): i for i, c in enumerate(('181926', '1f2233', '272b3e', '363c54', '49526e', '6f7d9c', '8f9dbb', 'ccd8e6'))}
    ROUGE = [hx(c) for c in ('7a1420', 'a81c2a', 'd03238')]
    if plates:                                                # variante à plates rouges, cape sombre, épée plantée (variantes.py)
        ACIER.update({hx(c): i for i, c in enumerate(('220a10', '42101a', '5e1620', '86202a', 'ac2c32', 'd04c44', 'ee8468', 'ffc8a4'))})
        ACIER.update({hx(c): i for i, c in enumerate(('220a10', '42101a', '74202a', 'a82c32', 'd04c44'))}); ROUGE = [hx(c) for c in ('2a2740', '423d5c', '625c82')]
    corps = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]} - set(lame)
    runes = {q for q in corps if p[q] in RUNES | {hx('e5620b'), hx('f06818')} and q[1] > 26}
    neuf = {}
    for x, y in corps:
        c = p[x, y]; d = min((abs(x - a) + abs(y - b) for a, b in runes), default=9)
        if (x, y) in runes: neuf[x, y] = FEU[6 if (y - 2 * t) % 16 < 4 else 5]          # l'éclat remonte le long de l'armure
        elif c in ACIER and d <= 2:
            k = ACIER[c]; a = FEU[min(4, 1 + k // 2)] if d == 1 else FEU[min(3, k // 2)]; w = .62 if d == 1 else .32
            neuf[x, y] = tuple(int(u + (v - u) * w) for u, v in zip(c[:3], a[:3])) + (255,)
        elif c in ACIER and ACIER[c] >= 6: neuf[x, y] = FEU[4] if ACIER[c] == 6 else FEU[5]                # reflets couleur de feu
        elif c in OR: neuf[x, y] = FEU[min(6, OR.index(c) + 2)]
    for x, y in corps:                                          # la cape s'embrase par le bas
        if p[x, y] in ROUGE and y > 44:
            bas = next((k for k in range(1, 12) if (x, y + k) not in corps or p[x, y + k] in OR), 12)
            v = bas + 1.6 * math.sin(x * 1.3 + 2 * math.pi * t / NI)
            if v < 8: neuf[x, y] = FEU[4 if v < 1.6 else 3 if v < 3.4 else 2 if v < 5.6 else 1]
    for q, c in neuf.items(): p[q] = c
    # feu derrière le corps : épaules, brassard, bord de la cape ; feu de la lame
    dos = langues([(25, 30, 8, 2.6), (29, 28, 11, 3), (33, 27, 7, 2.4), (44, 28, 7, 2.2), (47, 30, 10, 2.6), (49, 34, 6, 2), (23, 42, 8, 2.4),
                   (25, 54, 7, 2.6), (22, 60, 9, 2.8), (20, 66, 8, 2.6), (19, 71, 6, 2), (51, 59, 8, 2.2), (52, 66, 7, 2), (36, 70, 5, 2.2), (41, 70, 6, 2.2)], t)
    tranchant = sorted({min((q for q in lame if q[0] == x), key=lambda q: q[1]) for x in {q[0] for q in lame} if x >= 63})
    dos.update(langues([(x, y + 1, (5, 9, 6, 11, 7)[i % 5] * (.6 + .4 * min(1, i / 5)), 2.3) for i, (x, y) in enumerate(tranchant[::3])], t))
    if plates:                                                # feu qui lèche les deux tranchants, devant les jambes, et brasier à la pointe
        L = set(lame); bord = [(x, y) for y in range(52, 76, 5) for x in (min(q[0] for q in L if q[1] == y) - 1, max(q[0] for q in L if q[1] == y) + 1)]
        devant = langues([(x, y + 2, (6, 4, 7, 5, 5)[i % 5], 1.5) for i, (x, y) in enumerate(bord)] + [(33, 78, 7, 1.8), (41, 78, 8, 1.8), (37, 79, 4, 3)], t)
        for q, c in devant.items():
            if q not in L: p[q] = c
    # aura de Tobie forme 4 (même recette), puis flammes, puis corps
    pris = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]}; fond = Image.new('RGBA', (N, N)); f = fond.load()
    tout = pris | set(dos)
    for x in range(N):
        for y in range(N):
            if (x, y) in tout: continue
            d = min((abs(a) + abs(b) for a in range(-3, 4) for b in range(-3, 4) if (x + a, y + b) in tout and abs(a) + abs(b) <= 3), default=9)
            if d == 1: f[x, y] = (255, 120, 40, 110)
            elif d <= 3 and (x + y) % 2 == 0: f[x, y] = (255, 160, 60, 45)
    for q, c in dos.items(): f[q] = c
    for k in range(12):                                         # étincelles
        a = (t + k * 3.3) % NI / NI; x = int(22 + k * 5.4 + 2 * math.sin(k * 9 + a * 6)); y = int((30, 46, 24, 60)[k % 4] - 16 * a)
        if (x, y) not in tout and 0 <= y < N: f[x, y] = FEU[5 if a < .4 else 4 if a < .75 else 2]
    fond.alpha_composite(im); return fond

def epee(p, x0, y0, n, vif=False, t=0):
    """Lame fendue réduite (gros plan : epee_samson_fine.py), poing en (x0, y0), pointe en haut à droite, n = longueur de lame."""
    f = {}; A = [hx(c) for c in ('15131f', '2c3450', '49557a', '8494b4', 'dce6f0')]
    for i in range(5, 2 * n):
        r = 2 * n - i; w = 2 if r > 16 else 1 if r > 3 else 0
        for d in range(-w, w + 1):
            if (i + d) % 2: continue
            fente = 10 <= i <= n
            c = (OR[3] if d < 0 else OR[2]) if fente and abs(d) == 1 else (RU[0] if i % 14 else OR[4]) if fente and d == 0 else \
                RU[2] if d == 0 and r > 12 and i % 8 < 3 else A[4] if d == -w else A[3] if d < 0 else A[2] if d < w else A[2]
            f[x0 + (i + d) // 2, y0 - (i - d) // 2] = c
    if vif:
        for (x, y), c in f.items():
            u = (x - x0) / n; k = sum(c[:3]) / 765
            if c in RU or c == OR[4]: f[x, y] = FEU[6 if (x - 3 * t) % 12 < 6 else 5]
            elif c in OR: f[x, y] = FEU[4]
            else: a = FEU[5 if k > .8 else 4 if k > .5 else 2]; w = min(1, .25 + u); f[x, y] = tuple(int(b + (v - b) * w) for b, v in zip(c[:3], a[:3])) + (255,)
    for x, y in list(f):                                       # dos de la lame souligné, tranchant laissé net
        for q in ((x, y + 1), (x + 1, y)):
            if q not in f and q[0] < N: f[q] = A[0]
    for q, c in f.items(): p[q] = c
    for i, c in enumerate(('8a4a30', '5a2822', '8a4a30', '5a2822', '8a4a30', '5a2822')): p[x0 - 3 + i, y0 + 3 - i] = hx(c)
    p[x0 - 4, y0 + 4] = OR[3]; p[x0 - 5, y0 + 5] = OR[2]; p[x0 - 4, y0 + 5] = OR[1]
    gx, gy = x0 + 2, y0 - 2                                    # garde : deux ailes d'or balayées vers la pointe
    for k, (i, j) in enumerate(((-1, -1), (-1, -2), (0, -3))):
        p[gx + i, gy + j] = OR[4 if k == 2 else 3]; p[gx - j, gy - i] = OR[2 if k > 1 else 1]
    p[gx, gy] = hx('ec5040') if not vif else FEU[6]
    return list(f)

def elargir(im, cols, y0):
    """Double les colonnes `cols` sous la ligne y0 : bras et épaules plus forts."""
    out = im.copy(); p, q = im.load(), out.load()
    for y in range(y0, N):
        x2 = 0
        for x in range(N - len(cols)):
            for _ in range(2 if x in cols else 1): q[x2, y] = p[x, y]; x2 += 1
    return out

# gantelet du bras baissé, affiné : il se resserre au poignet et la main est plus petite (x 23 à 31, y 39 à 50)
GANTELET = """
..666766c
..oYYOOoc
..354522c
..353r31c
..2553R1c
..135r3cc
..1533rcc
...35r2cc
...2553cc
...35351C
..c2553CC
.cC1332CC"""
GANT = {'c': '7a1420', 'C': 'a81c2a', '1': '181926', '2': '1f2233', '3': '272b3e', '4': '363c54', '5': '49526e', '6': '8f9dbb', '7': 'ccd8e6',
        'o': 'b87414', 'O': 'e0a028', 'Y': 'fcd45c', 'r': 'd8641c', 'R': 'ff9a34'}

def samson(tete='I', vif=False, t=0, arme=True):
    im = etirer(Image.open(os.path.join(SPR, 'samson-corps-tobie.png')).convert('RGBA')); p = im.load()
    def pts(l, c):
        for q in l: p[q] = c
    def filet(y, x0, tons):                                    # dorure d'un pixel, tons 0 à 4
        for i, k in enumerate(tons): p[x0 + i, y] = OR[int(k)]
    for x in range(52, N):
        for y in range(52, 60):
            p[x, y] = (0, 0, 0, 0)
    # ceinture : cuir orange de Tobie -> or
    for x in range(30, 52):
        for y in range(40, 46):
            c = p[x, y]
            if c[3] and c[0] > 150 and c[2] < 60 and c[1] < 130: p[x, y] = OR[2 if c[1] < 90 else 3]
    # filets d'or : bords d'épaulières, bas du plastron, brassards, genouillères
    filet(32, 25, '12321'); filet(33, 29, '1'); filet(32, 43, '2331')
    filet(35, 31, '1'); filet(36, 32, '223343221'); filet(35, 41, '1')
    filet(40, 24, '1232211'[:6]); filet(39, 43, '23321')
    filet(59, 27, '12321'); filet(59, 39, '123321')
    filet(67, 26, '1221'); filet(67, 40, '12321')
    # runes : elles courent du plastron aux grèves
    pts([(37, 32), (37, 33), (37, 34), (36, 33), (38, 34)], RU[1]); pts([(37, 33)], RU[2])
    pts([(27, 42), (28, 43), (27, 44), (28, 45), (27, 46)], RU[1]); pts([(28, 43)], RU[2])
    pts([(45, 41), (46, 42), (45, 43), (46, 44)], RU[1]); pts([(46, 42)], RU[2])
    pts([(43, 61), (42, 62), (43, 63), (42, 64), (43, 65)], RU[1]); pts([(42, 62)], RU[2])
    pts([(29, 62), (30, 63), (29, 64)], RU[0])
    pts([(28, 30)], RU[1])
    im = elargir(im, (26, 47), OY + 15); p = im.load()
    for j, l in enumerate(GANTELET.split('\n')[1:]):
        for i, ch in enumerate(l): p[23 + i, 39 + j] = (0, 0, 0, 0) if ch == '.' else hx(GANT[ch])
    if tete in TETES3: grille, ox, oy, cles = TETES3[tete][0].split('\n')[1:], -6, -6, TETES3[tete][1]
    elif tete in TETES2: grille, ox, oy, cles = TETES2[tete], -4, -3, {**PEAU, **CRIN}
    else: grille, ox, oy, cles = TETES[tete].split('\n')[1:], 0, 0, {**CHEVEUX, **PEAU}
    for j, l in enumerate(grille):
        for i, ch in enumerate(l):
            if ch != '.': p[OX + DX + i + ox, OY + j + oy] = hx(cles[ch])
    # cape ourlée d'or
    ROUGE = {hx(c) for c in ('7a1420', 'a81c2a', 'd03238')}
    vide = lambda x, y: not p[x, y][3]
    for x, y in [(x, y) for y in range(56, 74) for x in range(1, N - 1) if p[x, y] in ROUGE and vide(x, y + 1)]: p[x, y] = OR[3 if x < 34 else 2]
    if not arme: return im                                    # corps seul, pour les variantes
    # épée, puis poing refermé dessus
    lame = epee(p, 57, 48, 32, vif, t)
    for x, y, c in ((55, 47, '363c54'), (56, 47, '49526e'), (57, 47, '6f7d9c'), (55, 48, '49526e'), (56, 48, '6f7d9c'), (57, 48, '49526e'), (58, 48, '272b3e'),
                    (55, 49, '272b3e'), (56, 49, '49526e'), (57, 49, '363c54'), (58, 49, '1f2233'), (56, 50, '1f2233'), (57, 50, '1f2233')): p[x, y] = hx(c)
    return eveil(im, lame, t) if vif else im

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else SPR
    os.makedirs(out, exist_ok=True); samson().save(os.path.join(out, 'samson-acier-f1.png'))
    ims = [samson(vif=True, t=t) for t in range(NI)]; ims[0].save(os.path.join(out, 'samson-acier-f2.png'))
    pl = Image.new('RGBA', (N * NI, N))                         # planche d'animation : 8 images côte à côte
    for t, im in enumerate(ims): pl.paste(im, (t * N, 0))
    pl.save(os.path.join(out, 'samson-acier-f2-anim.png'))
