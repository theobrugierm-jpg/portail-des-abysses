# Fondebraise (Empire d'Ardance, Monts Solaires) : la ville bâtie autour de l'ancienne forge du maître,
# une fin d'après-midi d'été, vue de dessus en 3/4. 960 x 540 pixels dessinés, agrandis x2 = 1920 x 1080.
# Usage : python3 fondebraise.py DOSSIER_SORTIE [POLICE.ttf]
# Produit : fondebraise-sans-noms.png, fondebraise.png (avec noms), fondebraise-x1.png et zones.json (lieux cliquables, en %).
import sys, os, json
from PIL import ImageFont
from batiments_ardance import *

SORTIE = sys.argv[1] if len(sys.argv) > 1 else '.'
POLICE = sys.argv[2] if len(sys.argv) > 2 else '/mnt/skills/examples/canvas-design/canvas-fonts/PixelifySans-Medium.ttf'
W, H = 960, 540
rng = random.Random(5); os.makedirs(SORTIE, exist_ok=True)
PY, PX = np.mgrid[0:H, 0:W]


def bruit(cell, g):
    r = np.random.default_rng(g).random((int(H // cell) + 2, int(W // cell) + 2)); fx, fy = PX / cell, PY / cell; a, b = fx.astype(int), fy.astype(int); u, v = fx - a, fy - b
    u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v)
    return (r[b, a] * (1 - u) + r[b, a + 1] * u) * (1 - v) + (r[b + 1, a] * (1 - u) + r[b + 1, a + 1] * u) * v


def courbe(pts, n=14):
    p = [pts[0], *pts, pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n; out.append(tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t
                                        + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def distance(ligne):
    best = np.full((H, W), 1e9, np.float32)
    for (ax, ay), (bx, by) in zip(ligne, ligne[1:]):
        dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
        if L == 0: continue
        t = np.clip(((PX - ax) * dx + (PY - ay) * dy) / L, 0, 1); best = np.minimum(best, np.hypot(PX - ax - t * dx, PY - ay - t * dy))
    return best


# ---------------- plan de la ville ----------------
CX, CY = 512, 296                                          # la Grande Place, devant le Reliquaire
MUR = [(166, 116), (166, 402), (262, 462), (404, 490), (512, 496), (620, 490), (766, 462), (872, 402), (872, 116)]   # tracé du rempart (la falaise ferme le nord)
RUES = [(courbe(p), w) for p, w in [
    ([(512, 330), (514, 400), (512, 520)], 11),                                             # rue de la Porte
    ([(430, 300), (340, 306), (250, 290), (180, 296)], 7), ([(594, 300), (690, 306), (780, 288), (860, 292)], 7),   # rues de l'ouest et de l'est
    ([(446, 322), (380, 366), (310, 392), (236, 424)], 6), ([(578, 322), (650, 362), (730, 396), (806, 420)], 6),   # vers les tours du sud
    ([(596, 284), (640, 236), (690, 206), (770, 196), (836, 176), (842, 128)], 8),          # rue des Forges, jusqu'à la carrière
    ([(428, 284), (390, 236), (330, 206), (250, 196), (190, 170)], 7),                      # rue des Bains
    ([(228, 196), (214, 290), (244, 380), (340, 430), (512, 442), (690, 430), (786, 376), (812, 290), (800, 196)], 5)]]   # rue de ronde
DEHORS = [(courbe(p), w) for p, w in [([(512, 498), (510, 516), (450, 526), (300, 520), (160, 500), (80, 470), (-20, 464)], 10), ([(118, 486), (92, 400), (84, 300), (76, 210)], 5), ([(510, 516), (600, 528), (760, 520), (880, 480), (980, 470)], 5)]]

im = Image.new('1', (W, H)); ImageDraw.Draw(im).polygon([(x, y) for x, y in MUR] + [(872, 90), (166, 90)], fill=1); VILLE = np.array(im)
n1, n2, n3 = bruit(70, 1), bruit(23, 2), bruit(7, 3); grain = alea(PX, PY, 1); grain2 = alea(PX // 2, PY // 2, 2)
d_rue = np.minimum.reduce([distance(l) - w for l, w in RUES]); d_deh = np.minimum.reduce([distance(l) - w for l, w in DEHORS]) + (n3 - .5) * 6 + (grain2 - .5) * 2
d_pla = (np.hypot((PX - CX) / 112, (PY - CY) / 50) - 1) * 50

# ---------------- sol ----------------
sol = tons('terre', np.clip(.60 + (n1 - .5) * .36 + (n2 - .5) * .22 + (n3 - .5) * .12 + (grain2 - .5) * .12, .15, .95)).copy()
def peindre(m, c): sol[m] = c[m] if getattr(c, 'ndim', 1) == 3 else c
sec = n2 * .6 + n1 * .5 + (grain2 - .5) * .12 > .67; peindre(sec & ~VILLE, tons('sec', np.clip(.45 + (n3 - .5) * .4 + (grain2 - .5) * .22, 0, .9)))
charb = np.hypot((PX - 78) / 84, (PY - 330) / 128) + (n3 - .5) * .3 < 1; peindre(charb, tons(rampe('43302e 5c4038 775040 936850 b08060'), np.clip(.5 + (n2 - .5) * .5 + (grain2 - .5) * .3, 0, .99)))
m = d_deh < 1.6; peindre(m, R['terre'][1]); m = d_deh < 0; peindre(m, tons('dalle', np.clip(.6 + (n2 - .5) * .3 + (grain2 - .5) * .22 - (d_deh > -2) * .12, 0, .99)))
# cours et ruelles : terre battue claire et dalles usées
lig = PY // 6; dec = (alea(lig, 0, 3) * 10).astype(int); jo = (PY % 6 == 5) | ((PX + dec) % 11 == 10)
peindre(VILLE, tons('dalle', np.clip(.52 + (n2 - .5) * .22 + (alea((PX + dec) // 11, lig, 4) - .5) * .16 - jo * .09 + (grain2 - .5) * .06, 0, .99)))
# rues : pavés clairs, rigole de basalte au bord
m = VILLE & (d_rue < 1.5); peindre(m, tons('basalte', .58 + (alea(PX // 4, PY // 3, 5) - .5) * .3)); m = VILLE & (d_rue < 0)
lp = PY // 4; dp = (lp % 2) * 3; jp = (PY % 4 == 3) | ((PX + dp) % 7 == 6); peindre(m, tons('dalle', np.clip(.80 + (alea((PX + dp) // 7, lp, 6) - .5) * .26 - jp * .20, 0, .99)))
# Grande Place : cercles de basalte et de grès, cinq rayons de cuivre qui partent du Reliquaire
m = d_pla < 0; ry = (PY - CY + 30) * 2.0; rx = PX - CX; ray = np.hypot(rx, ry); an = np.arctan2(ry, rx); rg = (ray // 8).astype(int); nb = np.maximum(6, (rg * 6.28 * 8 / 10).astype(int)); sc = np.mod(an / 6.2832 * nb + (rg % 2) * .5, nb); sg = sc.astype(int)
jt = (np.mod(ray, 8) < 1.6) | ((sc - sg) * 10 < 1.1); peindre(m, tons('dalle', np.clip(.78 + (alea(sg, rg, 3) - .5) * .24 - jt * .20, 0, .99)))
peindre(m & (rg % 5 == 0), tons('basalte', np.clip(.62 + (alea(sg, rg, 3) - .5) * .3 - jt * .2, 0, .99)))
for k in range(5):
    a = math.pi * (.14 + .18 * k); q = m & (np.abs(rx * math.sin(a) - ry * math.cos(a)) < 2.4) & (rx * math.cos(a) + ry * math.sin(a) > 30); peindre(q, tons('cuivre', .72 + (alea(PX // 3, PY // 2, 8) - .5) * .3))
peindre((d_pla >= 0) & (d_pla < 2.2), R['basalte'][3]); peindre((d_pla >= -1.5) & (d_pla < 0), R['dalle'][5])

# rails de la carrière
d = distance([(842, 108), (842, 150), (818, 190)]); peindre((d < 6) & ((PY + PX // 3) % 5 < 2), R['bois'][2]); peindre((np.abs(d - 3.5) < 1), R['ardoise'][3])

# ---------------- objets ----------------
OBJ, OMBRES, ZONES, FUMEES, LUEURS, VAPEURS, OCC = [], [], {}, [], [], [], []
def poser(t, x, y, prof=0, haut=0, larg=None, nom=None, base=None, occ=True):
    OBJ.append((base if base is not None else y, x, y, t)); ys, xs = np.nonzero(t.a[..., 3])
    if haut:
        l0, l1 = (int(xs.min()) - t.ox + 3, int(xs.max()) - t.ox - 3) if larg is None else (-larg, larg); OMBRES.append(('b', x + l0, x + l1, y, prof, haut))
        if occ: OCC.append((x + int(xs.min()) - t.ox - 1, y - max(prof, (t.oy - int(ys.min())) * .66), x + int(xs.max()) - t.ox + 1, y + int(ys.max()) - t.oy))
    FUMEES.extend((x + f[0], y + f[1], f[2] if len(f) > 2 else 0) for f in t.fumees); LUEURS.extend((x + a, y + b, f) for a, b, f in t.lueurs); VAPEURS.extend((x + a, y + b) for a, b in getattr(t, 'vapeurs', []))
    if nom: ZONES[nom[0]] = (nom[1], x + int(xs.min()) - t.ox, y + int(ys.min()) - t.oy, x + int(xs.max()) - t.ox, y + int(ys.max()) - t.oy)
def reserver(x0, y0, x1, y1): OCC.append((x0, y0, x1, y1))
def arbre_a(f, x, y, *a): t = f(*a); poser(t, x, y); r = 7 if f is cypres else a[0] * .9; OMBRES.append(('e', x + r * 1.3, y + 1, r * 1.7, r * .45))

# Monts Solaires : la chaîne au nord et à l'est, puis la falaise où la ville s'adosse
peindre(PY < 100, tons('roc', np.clip(.42 + (n2 - .5) * .3 + (grain2 - .5) * .14, 0, .9)))
for i, (x, y, w, h, g) in enumerate([(40, 62, 150, 88, 3), (170, 56, 160, 78, 6), (300, 60, 150, 92, 9), (430, 52, 170, 74, 12), (590, 58, 170, 96, 15), (730, 56, 160, 84, 18), (860, 66, 190, 108, 21), (960, 74, 160, 90, 24),
                                     (100, 86, 130, 62, 27), (235, 84, 120, 54, 30), (360, 84, 130, 60, 33), (660, 86, 130, 60, 39), (790, 88, 130, 62, 42), (912, 112, 120, 70, 45), (944, 170, 110, 80, 48), (930, 226, 90, 62, 51), (962, 290, 110, 84, 54), (936, 352, 76, 56, 57), (964, 420, 100, 72, 60), (20, 128, 100, 60, 63), (-4, 190, 90, 66, 66), (92, 132, 76, 44, 69)]):
    poser(montagne(w, h, g), x, y); OMBRES.append(('e', x + w * .22, y, w * .42, 7)) if y > 100 else None
f = Toile(W, 90, 0, 60); hb = np.round(5 * np.sin(f.X / 41) + 3 * np.sin(f.X / 17 + 2) + (alea(f.X // 9, 0, 2) - .5) * 5).astype(int); m = (f.Y > -34 + hb // 2) & (f.Y < 4 + hb) & (f.X > 150) & (f.X < 892)
cr = np.sin(f.X * .42 + np.sin(f.X / 13) * 3 + f.Y * .06) * .5 + (alea((f.X + f.Y // 9) // 6, f.Y // 12, 4) - .5) * .9; f.peindre(m, tons('roc', np.clip(.50 + cr * .22 - (f.Y + 30) / 34 * .18 + (alea(f.X // 2, f.Y // 2, 5) - .5) * .1, 0, .99))); f.peindre(m & (f.Y < -31 + hb // 2), R['roc'][5]); f.contour(hexa('4a2024')); poser(f, 0, 106)
poser(entree_carriere(), 842, 112); poser(wagonnet(), 838, 138); poser(wagonnet(), 822, 184)

# rempart, tours et porte
for (x0, y0), (x1, y1) in zip(MUR[1:-1], MUR[2:-1]):
    n = max(1, round((x1 - x0) / 36))
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; ya, yb = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
        poser(rempart(round(b) - round(a), round(yb) - round(ya), i), round(a), round(ya), base=max(ya, yb))
for x in (MUR[0][0], MUR[-1][0]): poser(rempart_nord_sud(402 - 116), x, 402, base=300); OMBRES.append(('b', x - 8, x + 8, 400, 290, 30))
for x, y in MUR[1:3] + MUR[6:8]: poser(tour(15, 48, True, x), x, y + 5, 14, 50, occ=False, base=y + 26)
for x, y in ((166, 262), (872, 262), (166, 124), (872, 124), (404, 495), (620, 495)): poser(tour(12, 42, y < 300, x), x, y, 12, 44, occ=False, base=301 if y == 262 else y)
OMBRES += [('b', a, b, y, 4, 18) for a, b, y in ((262, 404, 480), (404, 480, 494), (544, 620, 494), (620, 766, 480))]
poser(porte_ville(), 512, 500, 14, 56, nom=('porte', 'Porte de la ville'))
reserver(0, 400, 200, 540); reserver(0, 0, 960, 104)
for (x0, y0), (x1, y1) in zip(MUR[1:-1], MUR[2:-1]):
    for i in range(12): a = x0 + (x1 - x0) * (i + .5) / 12; b = y0 + (y1 - y0) * (i + .5) / 12; reserver(a - (x1 - x0) / 24, b - 39, a + (x1 - x0) / 24, 540)
reserver(0, 0, 178, 540); reserver(860, 0, 960, 540)

# lieux repérables
B = lambda t, x, y, prof=16, haut=38, **k: poser(t, x, y, prof, haut, **k)
B(reliquaire(), CX, 262, 34, 74, larg=84, nom=('reliquaire', 'Reliquaire des Cinq')); OMBRES.append(('b', CX - 12, CX + 12, 212, 14, 150))
OCC.pop(); reserver(CX - 92, 196, CX + 92, 274); reserver(CX - 36, 80, CX + 36, 200)      # on peut bâtir derrière les ailes, pas devant la cheminée
B(bains(), 268, 176, 26, 40, nom=('thermes', 'Thermes')); reserver(216, 170, 320, 212)
B(auberge_a(), 372, 356, 20, 58, nom=('auberge', 'Auberge des pèlerins')); reserver(326, 356, 418, 384)
for i, (x, y, w) in enumerate(((664, 176, 60), (738, 164, 64), (700, 266, 60), (776, 254, 62), (644, 238 - 10, 0))):
    if w: B(forge(i + 1, w), x, y, 16, 34)
for x, y in ((664, 176), (738, 164), (700, 266), (776, 254)): reserver(x - 28, y, x + 28, y + 27)      # vue dégagée sur les foyers
ZONES['forges'] = ('Rue des Forges', 632, 76, 812, 272)
B(statue(), 512, 318, 4, 30); poser(fontaine(), 452, 316, 4, 8); poser(fontaine(), 572, 316, 4, 8)
# marché aux toiles colorées
MARCHE = [(604, 372, 0), (640, 366, 1), (676, 372, 2), (590, 402, 3), (626, 398, 4), (662, 402, 0), (698, 398, 1), (612, 426, 2), (650, 428, 3)]
for i, (x, y, c) in enumerate(MARCHE): poser(etal(*TOILES[c], i), x, y, 6, 14)
reserver(572, 336, 722, 432); ZONES['marche'] = ('Marché', 572, 338, 718, 432); ZONES['place'] = ('Grande Place', CX - 104, 272, CX + 104, 346)

# maisons : on remplit les îlots, anneau par anneau, autour de la place
g = 0; NB = 0; BB = {}
def libre(t, x, y):
    if id(t) not in BB: ys, xs = np.nonzero(t.a[..., 3]); BB[id(t)] = (int(xs.min()) - t.ox, int(xs.max()) - t.ox, t.oy - int(ys.min()))
    a, b, h = BB[id(t)]; a += x; b += x; h *= .62; r = (a, y - h, b, y + 3)
    if a < 176 or b > 862 or y > 470 or y - h < 98: return False
    if y > 330 and abs(x - CX) < 130 and y - h * 1.6 < CY + 50 * math.sqrt(max(0, 1 - ((abs(x - CX) - 14) / 112) ** 2)): return False
    if d_rue[y - 4:y + 2, a + 4:b - 3].min() < -2 or d_pla[y - 8:y + 4, a:b].min() < 4 or not VILLE[y - 3:y + 3, a:b].all(): return False
    return not any(r[0] < c and a_ < r[2] and r[1] < d and b_ < r[3] for a_, b_, c, d in OCC)
CAT = []
for i in range(44):
    e = (1, 2, 2, 2, 3)[i % 5]; tt = ('rouge', 'rouge', None, 'rouge', 'sombre', None)[i % 6]; te = ('gres', 'terracotta', 'sable', 'chaux', 'gres')[(i * 3) % 5]
    CAT.append(maison_t((28, 32, 30)[i % 3], 2 + i % 2, tt or 'rouge', te, i) if i % 4 == 3 else maison_a((40, 46, 52, 36)[i % 4], e, tt, te, i, 15 + i % 3))
petites = [maison_a(28, 1 + i % 2, (None, 'rouge')[i // 2 % 2], ('chaux', 'gres', 'terracotta')[i % 3], 60 + i, 13) for i in range(8)]
for passe, lot in ((0, CAT), (1, CAT), (2, petites)):
    for rho in np.arange(1.0, 5.2, .07 if passe else .1):
        for k in range(int(70 * rho)):
            a = k / int(70 * rho) * 6.2832 + rho; x, y = int(CX + math.cos(a) * 112 * rho), int(CY + 10 + math.sin(a) * 62 * rho)
            if not (176 < x < 862 and 130 < y < 470): continue
            t = lot[g % len(lot)]
            if libre(t, x, y): poser(t, x, y, 14, 34); g += 1; NB += 1
print(NB, 'maisons')

# mobilier des rues
for x, y in ((494, 372), (532, 372), (494, 424), (532, 424), (424, 288), (600, 288), (446, 342), (578, 342), (622, 262), (690, 196), (780, 186), (396, 256), (330, 214), (240, 280), (300, 312), (740, 314), (820, 300)): poser(flambeau(x + y), x, y)
def place_verte(f, x, y, *a):
    if d_rue[y, x] > 3 and d_pla[y, x] > 4 and not any(p - 3 < x < r + 3 and q + 10 < y < s + 5 for p, q, r, s in OCC): arbre_a(f, x, y, *a); OCC.append((x - 7, y - 16, x + 7, y + 3)); return True
nv = 0; INTERDIT = [(210, 176, 326, 234), (630, 176, 812, 300), (320, 354, 426, 404), (416, 240, 610, 350)]   # rien ne pousse devant les lieux importants
for i in range(5000):
    x, y = rng.randrange(180, 860), rng.randrange(120, 462)
    if nv < 58 and VILLE[y, x] and not any(p < x < r and q < y < s for p, q, r, s in INTERDIT):
        k = rng.random()
        if k < .55: nv += bool(place_verte(cypres, x, y, rng.randint(22, 36), i))
        elif k < .75: nv += bool(place_verte(pin_parasol, x, y, rng.randint(9, 12), i))
        elif d_rue[y, x] > 4 and d_pla[y, x] > 5 and not any(p - 4 < x < r + 4 and q + 6 < y < s + 3 for p, q, r, s in OCC): poser(buisson(5, ('laurier', 'olivier')[i % 2], i), x, y); OCC.append((x - 7, y - 8, x + 7, y + 3)); nv += 1
for x, y in ((418, 268), (606, 268)): arbre_a(cypres, x, y, 34, x)

# charbonniers, hors les murs : meules, huttes, tas de bois et souches
for x, y, r in ((54, 288, 20), (112, 322, 18), (44, 366, 21), (112, 398, 17)): poser(meule(r, x), x, y); OMBRES.append(('e', x + r * .8, y + 1, r * 1.2, r * .4))
for x, y, g_ in ((112, 262, 1), (42, 422, 2), (128, 448, 3)): poser(cabane(g_), x, y, 12, 26)
ZONES['charbonniers'] = ('Meules des charbonniers', 8, 236, 150, 450)
for x, y in ((20, 312), (84, 348), (72, 430), (140, 344), (22, 392)): t = Toile(50, 34, 10, 26); buches(t, 0, 0, 5, 3); poser(t.contour(), x - 10, y)
for x, y in ((66, 232), (100, 220), (30, 246), (148, 288), (12, 330), (84, 306)): t = Toile(16, 14, None, 10); t.rect(-4, -5, 3, 0, R['bois'][2]); t.rect(-4, -6, 3, -5, R['neuf'][3]); t.rect(-1, -6, 0, -5, R['neuf'][1]); poser(t.contour(), x, y)
for i, (x, y, r) in enumerate(((20, 224, 14), (52, 206, 15), (126, 210, 14), (142, 236, 12), (12, 268, 13), (92, 186, 13), (134, 176, 13), (14, 456, 14), (140, 420, 11), (50, 516, 15), (20, 530, 14), (96, 524, 14), (200, 484, 12), (232, 502, 13), (346, 548, 14), (160, 536, 13), (700, 502, 13), (800, 470, 13), (846, 452, 14), (900, 442, 14), (920, 508, 16), (846, 520, 14), (940, 532, 15), (690, 544, 14), (770, 538, 14), (890, 396, 10), (572, 546, 12))): arbre_a(pin_parasol, x, y, r, i)
for i, (x, y) in enumerate(((452, 512), (572, 514), (420, 540), (610, 540), (660, 516), (380, 508), (270, 494), (740, 494), (896, 308), (900, 372))): arbre_a(cypres, x, y, 30 + i % 3 * 5, i)
for i in range(60):
    x, y = rng.randrange(6, 954), rng.randrange(200, 536)
    if not VILLE[y, x] and not VILLE[max(0, y - 14), x] and d_deh[y, x] > 8 and not (160 < x < 880 and y < 500): poser(rocher(rng.randint(7, 15), i) if i % 3 else buisson(5, 'olivier', i), x, y)

# ---------------- habitants ----------------
H_ = habitant
TROUPE = [(488, 508), (536, 508), (478, 274), (546, 274), (420, 312), (606, 310), (186, 300), (186, 210), (852, 330), (856, 210), (826, 148), (858, 148), (330, 194), (640, 252), (578, 392), (724, 384), (392, 386), (456, 282), (568, 282)]      # sentinelles
TROUPE += [(505 + j * 14, 372 + i * 12) for i in range(4) for j in (0, 1)] + [(440 + i * 9, 332) for i in range(5)] + [(436 + i * 9, 526) for i in range(5)] + [(690 + i * 9, 208) for i in range(3)]      # colonnes en ronde
for x, y in TROUPE: poser(soldat(), x, y)
for (x0, y0), (x1, y1) in zip(MUR[1:-1], MUR[2:-1]):       # le guet, sur le chemin de ronde
    for q in (.28, .52, .76): x, y = round(x0 + (x1 - x0) * q), round(y0 + (y1 - y0) * q); abs(x - 512) > 60 and poser(soldat(), x, y - HM - 2, base=max(y0, y1) + 1)
for x in (166, 872):
    for y in (150, 205, 318, 352): poser(soldat(), x, y - HM + 8, base=300.5)
for x, y in ((666, 188), (724, 178), (696, 278), (786, 266), (650, 190)): poser(forgeron(('2e1c26', '7a4a34', 'b5502a')[x % 3]), x, y)
poser(H_('9c3430', 'c8501e'), 470, 292); e = H_('2c2836', '2c2836', 'e8dcd4'); e.rect(-3, -7, 3, 0, hexa('2c2836')); e.rect(-3, -7, -3, 0, hexa('4a4458')); poser(e, 482, 291)   # Tobie et l'étranger, au pied des marches
for x, y in ((470, 336), (478, 340), (486, 336)): poser(H_('9c3430', ('2e1c26', '7a4a34', 'c58227')[x % 3]), x, y)             # cadets en permission
robes = ('a8442c', 'd8a050', '7a3a4a', 'e8d0a0', '4a7a80', '6a7a4a', 'e0b040', '5a4a6a', 'f0e0c0', 'a83a34'); chev = ('2e1c26', '5a392e', '432a26', 'b5502a', '7a4a34', 'a09590')
def passant(x, y, k): poser(H_(robes[k % 10], chev[(k * 5 + 1) % 6], ('d99c74', 'e8b48c', 'c4845c')[k % 3], jupe=k % 2 == 0, tablier='f0e0c0' if k % 5 == 0 else None, chapeau='e6cc8c' if k % 4 == 1 else None), x, y)
k = 0; pris = [(470, 292), (482, 291), (560, 338), (476, 338)] + TROUPE
def ok(x, y, d=9): return all(abs(x - a) > d or abs(y - b) > d for a, b in pris)
for _ in range(6000):
    if k >= 26: break
    x, y = rng.randrange(412, 612), rng.randrange(290, 344)
    if d_pla[y, x] < -5 and ok(x, y, 11) and not (490 < x < 534 and y < 336) and not (abs(abs(x - 512) - 60) < 26 and y < 324): passant(x, y, k); pris.append((x, y)); k += 1
for _ in range(6000):
    if k >= 70: break
    x, y = rng.randrange(190, 850), rng.randrange(140, 460)
    if d_rue[y, x] < -2 and d_pla[y, x] > 4 and ok(x, y, 10) and not any(p < x < r and q < y < s - 1 for p, q, r, s in OCC): passant(x, y, k); pris.append((x, y)); k += 1
for i, (x, y) in enumerate(((620, 380), (656, 378), (606, 410), (644, 410), (680, 410), (690, 382), (632, 436), (668, 434), (586, 380), (704, 412))): passant(x, y, 70 + i)
for i, (x, y) in enumerate(((440, 528), (330, 524), (250, 520), (512, 520), (120, 486), (30, 470))): passant(x, y, 81 + i)
for x, y in ((76, 292), (90, 330), (70, 372), (90, 404)): poser(H_('4a3a38', '2e1c26', 'b88464', chapeau='543c34'), x, y)
poser(charrette(), 372, 526); poser(charrette(), 98, 470); poser(chien('8a5a3a'), 560, 338); poser(chien('4a3a38'), 126, 334)
print(len(OBJ), 'objets')

# ---------------- assemblage ----------------
om = Image.new('L', (W, H)); D = ImageDraw.Draw(om)                                       # soleil bas, à l'ouest : ombres longues vers la droite
for o in OMBRES:
    if o[0] == 'b': _, a, c, y, p, h = o; L, l = h * .85, h * .12; D.polygon([(a, y - p), (c, y - p), (c + L, y - p + l), (c + L, y + l), (a + L * .3, y + l + 1), (a, y + 1)], fill=1)
    else: _, x, y, a, b = o; D.ellipse([x - a, y - b, x + a, y + b], fill=1)
om = (np.array(om) > 0); m = om; sol[m] = (sol[m].astype(int) * 158 + np.array((70, 30, 84)) * 98) >> 8
OBJ.sort(key=lambda o: o[0]); img = Image.fromarray(sol)
for _, x, y, t in OBJ:
    if t.w <= 20: z = sol[max(0, y - 3):y + 3, max(0, x - 4):x + 9]; img.paste(Image.fromarray((z * .7).astype(np.uint8)), (max(0, x - 1), max(0, y - 1)), Image.fromarray(((np.hypot((np.arange(z.shape[1]) - 5) / 5.5, (np.arange(z.shape[0])[:, None] - 1.5) / 2) < 1) * 255).astype(np.uint8)))
    i = t.img(); img.paste(i, (x - t.ox, y - t.oy), i)
d = ImageDraw.Draw(img, 'RGBA')
# fumées : claires pour les maisons, sombres et longues pour les forges et les meules ; vapeur des bains
for k, (x, y, c) in enumerate(FUMEES):
    if y < 70 and c == 0: continue
    n = (8, 15, 13)[c]; col = ((250, 236, 220), (92, 70, 84), (196, 178, 176))[c]
    v = (3, 5, 4)[c]                                       # bouffées franchies par boucle ; une grosse toutes les v, pour qu'on voie la fumée monter
    for i, j in sorted(((j + v * P) % (n + v - n % v), j) for j in range(n + v - n % v)):
        if i >= n: continue
        g = .5 + .5 * math.cos(6.2832 * j / v); q = i / n; r = (1.5 + i * (.55, .62, .6)[c]) * (.55 + .6 * g); cx = x + math.sin(i * .7 + k) * 1.8 + i * i * .16; cy = y - i * 3.5; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*col, int((150, 185, 150)[c] * (.35 + .65 * g) * (1 - q) ** 1.1)))
for k, (x, y) in enumerate(VAPEURS):
    for i in sorted((i + P) % 6 for i in range(6)): r = 2 + i * .7; d.ellipse([x + math.sin(i + k) * 3 - r, y - i * 4 - r, x + math.sin(i + k) * 3 + r, y - i * 4 + r], fill=(255, 250, 240, int(90 * (1 - i / 6))))
for _ in range(90):                                        # étincelles au-dessus du Reliquaire et des forges
    x, y, f = rng.choice([l for l in LUEURS if l[2] > 1.1]); x += rng.gauss(0, 6); q = (P + rng.random()) % 1; y -= q * rng.uniform(14, 34); x += math.sin(q * 6 + x) * 2 + q * 5
    if q < .9: d.point((int(x), int(y)), tuple(int(v) for v in BRAISE[5 if q < .25 else 4 if q < .6 else 3]))
for x, y in ((604, 40), (616, 34), (628, 42), (300, 60), (312, 66)): d.line([(x - 3, y - 2), (x, y), (x + 3, y - 2)], fill=ENCRE)

# lumière : or rasant à gauche, violet chaud à droite, halos de braise (paliers tramés)
a = np.array(img).astype(np.int32); bay = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[PY % 4, PX % 4] / 16
def voile(k, c, f, z=np.s_[:, :]):
    n = np.floor(np.clip(k, 0, 1) * 5 + bay[z] * .98) / 5; a[z] += ((np.array(c) - a[z]) * (n * f).astype(int)[..., None]) >> 8
a = (a * np.array([262, 246, 226])) >> 8
u = PX * .72 + PY * .69; voile(np.clip(np.sin(u / 52) * .6 + np.sin(u / 19 + 1.3) * .4, 0, 1) * np.clip(1.1 - (PX + PY * .8) / 820, 0, 1), (255, 220, 130), 66)
voile(np.clip((PX + PY * .5 - 640) / 700, 0, 1), (96, 40, 92), 74); voile(np.clip(1 - PY / 84, 0, 1) * .8, (255, 206, 150), 80)
for x, y, f in LUEURS:
    r = int(9 + f * 9); p0 = float(alea(int(x), int(y), 3)); f *= 1 + (f >= 1) * (.24 * float(onde(1 + int(p0 * 2), p0)) + .13 * float(onde(3, p0 * 3)))      # les feux vacillent, les fenêtres restent calmes
    x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r + 1), max(0, int(y) - r), min(H, int(y) + r + 1)
    if x1 <= x0 or y1 <= y0: continue
    z = np.s_[y0:y1, x0:x1]; voile(np.clip(1 - np.hypot(PX[z] - x, (PY[z] - y) * 1.2) / r, 0, 1) ** 1.3 * min(1, .5 + f * .25), (255, 140, 48), 118, z)
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

img.save(f'{SORTIE}/fondebraise-x1.png'); grand = img.resize((W * 2, H * 2), Image.NEAREST); grand.save(f'{SORTIE}/fondebraise-sans-noms.png')
json.dump({k: {'nom': n, 'zone': [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((e - b) / H * 100, 1)]} for k, (n, a, b, c, e) in ZONES.items()}, open(f'{SORTIE}/zones.json', 'w'), ensure_ascii=False, indent=1)

# ---------------- version avec noms ----------------
d = ImageDraw.Draw(grand)
def etiquette(txt, x, y, taille=20):
    f = ImageFont.truetype(POLICE, taille); l, h_, r, b = d.textbbox((0, 0), txt, font=f); w, h = r - l, b - h_; x, y = int(x * 2 - w / 2), int(y * 2)
    d.rectangle([x - 10, y - 6, x + w + 9, y + h + 7], fill=ENCRE); d.rectangle([x - 8, y - 4, x + w + 7, y + h + 5], fill=hexa('f2dca8')); d.rectangle([x - 8, y + h + 2, x + w + 7, y + h + 5], fill=hexa('d9b878'))
    d.fontmode = '1'; d.text((x - l, y - h_), txt, font=f, fill=hexa('4a2418'))
etiquette('Fondebraise', 150, 12, 44)
POS = {'reliquaire': (CX, 274), 'thermes': (268, 212), 'auberge': (372, 362), 'forges': (724, 206), 'marche': (648, 434), 'place': (CX, 346), 'porte': (CX, 514), 'charbonniers': (80, 452)}
for k, (x, y) in POS.items(): etiquette(ZONES[k][0], x, y)
grand.save(f'{SORTIE}/fondebraise.png')
