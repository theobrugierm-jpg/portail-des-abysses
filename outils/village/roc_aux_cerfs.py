# Roc-aux-Cerfs (Erigne, Monts du Levant) : le village de Lisa, une fin d'après-midi d'automne, vu de dessus en 3/4.
# Trois terrasses tenues par des murs, une cascade qui tombe de la falaise et traverse tout le village.
# 960 x 540 pixels dessinés, agrandis x2. Usage : python3 roc_aux_cerfs.py DOSSIER_SORTIE  -> roc-aux-cerfs.png, -x1.png, zones-roc-aux-cerfs.json
from gros_plan import *
from batiments_montagne import *
import batiments_foret as BF

S = GrosPlan('roc-aux-cerfs'); peindre = S.peindre; rng = random.Random(5)
n1, n2, n3 = bruit(70, 1), bruit(23, 2), bruit(7, 3); grain, grain2 = alea(PX, PY, 1), alea(PX // 2, PY // 2, 2); x_ = PX.astype(float)

# ---------------- plan ----------------
T0 = 158 + 7 * np.sin(x_ / 70) + 4 * np.sin(x_ / 23) + np.clip((x_ - 770) / 60, 0, 1) * 16          # pied de la falaise, puis bord du vide à droite
T1 = 270 + 9 * np.sin(x_ / 120 + 1) + 4 * np.sin(x_ / 41); H1 = 22                                   # murs des terrasses : ligne du haut, hauteur
T2 = 408 + 10 * np.sin(x_ / 140 + 3.4) + 4 * np.sin(x_ / 37); H2 = 24
RUISSEAU = courbe([(506, 160), (508, 210), (500, 268), (503, 300), (532, 344), (546, 404), (550, 440), (586, 492), (604, 570)])
CHEMINS = [(courbe(p), w) for p, w in [
    ([(420, 575), (414, 500), (404, 440), (402, 404), (400, 370)], 9),                    # entrée du village, escalier, place
    ([(396, 330), (386, 296), (380, 262), (384, 244)], 7),                                # escalier vers la terrasse haute
    ([(384, 244), (300, 250), (200, 246), (96, 240)], 6), ([(384, 244), (440, 236), (505, 232), (600, 240), (690, 238), (790, 236), (880, 226)], 7),     # chasseurs, Lisa, belvédère
    ([(340, 352), (250, 362), (150, 366), (60, 372), (-20, 380)], 6), ([(450, 350), (530, 346), (620, 366), (720, 370), (830, 372), (985, 366)], 7),
    ([(408, 470), (330, 474), (230, 466), (150, 484), (90, 510)], 6), ([(410, 486), (490, 478), (580, 480), (660, 496), (760, 500), (850, 506)], 6)]]
CX, CY = 398, 350                                                                          # la place
d_eau = distance(RUISSEAU)[0] + (n3 - .5) * 4; LE = 10 + (np.hypot((PX - 507) / 34, (PY - 172) / 14) < 1) * 30
d_che = np.minimum.reduce([distance(l)[0] - w for l, w in CHEMINS]) + (n3 - .5) * 5 + (grain2 - .5) * 2
d_pla = (np.hypot((PX - CX) / 74, (PY - CY) / 32) - 1) * 32 + (n3 - .5) * 4
bassin_ = np.hypot((PX - 507) / 36, (PY - 174) / 13) + (n3 - .5) * .2                       # vasque au pied de la cascade
eau = ((d_eau < 10) & (PY > 170)) | (bassin_ < 1)

# ---------------- ciel, lointains, falaise ----------------
k = np.clip(PY / 170, 0, 1); q = np.floor(k * 9 + BAYER) / 9
ciel = np.array(hexa('7fa6c4')) * (1 - q[..., None]) + np.array(hexa('fbdcae')) * q[..., None]; S.sol[:] = ciel.astype(np.uint8)
def fond(t, y): m = np.zeros((H, W), bool); m[:t.h] = t.a[..., 3] > 0; b = np.zeros((H, W, 3), np.uint8); b[:t.h] = t.a[..., :3]; peindre(m, b)
fond(sommets(W, 200, [(620, 34, 120), (960, 22, 150), (470, 40, 120), (120, 44, 160), (300, 30, 130)], 3, .62, (238, 208, 190), .7), 0)
fond(sommets(W, 210, [(830, 60, 120), (930, 84, 110), (700, 70, 100)], 8, .34, (232, 196, 184), .42), 0)
fond(sommets(W, 220, [(880, 128, 90), (800, 122, 70), (960, 118, 80)], 12, .12, (214, 176, 170), .0, 'epicea'), 0)
b = np.clip(1 - np.abs(PY - 176) / 26, 0, 1) * (PX > 760); b = np.floor(b * 5 + BAYER * .9) / 5; S.sol[:] = (S.sol * (1 - b[..., None] * .6) + np.array((246, 222, 204)) * b[..., None] * .6).astype(np.uint8)      # brume dans la vallée
crete = 54 + 9 * np.sin(x_ / 43) + 5 * np.sin(x_ / 17 + 2) + np.clip((x_ - 640) / 130, 0, 1) ** 1.6 * 108 - np.clip((300 - x_) / 300, 0, 1) * 26 + np.clip(1 - np.abs(x_ - 506) / 30, 0, 1) * 12
fal = (PY >= crete) & (PY < T0 + 4); val = falaise(PX, PY, 4)
peindre(fal, tons('granit', np.clip(val - np.clip((PY - T0 + 14) / 14, 0, 1) * .16 - (np.abs(PX - 506) < 26) * .10, 0, .99)))
peindre(fal & (PY < crete + 3 + n3 * 3), tons('alpage', .5 + (grain - .5) * .4))
corn = fal & (np.mod(PY + 6 * np.sin(PX / 27.) + PX * .06, 41) < 3) & (n2 > .56); peindre(corn, tons('alpage', .45 + (grain - .5) * .5))     # vires herbeuses

# ---------------- terrasses ----------------
sol = PY >= T0; etage = (PY > T1).astype(float) * .03
herbe = tons('alpage', np.clip(.60 + (n1 - .5) * .32 + (n2 - .5) * .20 + (n3 - .5) * .10 + (grain2 - .5) * .10 + etage, .18, .92)); peindre(sol, herbe)
m = sol & (d_che < 1.6); peindre(m, tons('alpage', .18 + grain2 * .2)); m = sol & (d_che < 0)
peindre(m, tons('sentier', np.clip(.66 + (n2 - .5) * .25 + (grain2 - .5) * .2 - (d_che > -2) * .2, 0, .99))); peindre(m & (alea(PX // 3, PY // 2, 9) > .95), tons('granit', .55 + grain * .35))
m = d_pla < 0; lig = PY // 5; dec = PX + (alea(lig, 0, 3) * 9).astype(int); col = dec // 8                                    # place : grandes dalles irrégulières
peindre(m, tons('granit', np.clip(.66 + (alea(lig, col, 3) - .5) * .30 - ((PY % 5 == 4) | (dec % 8 == 7)) * .20, 0, .99))); peindre(m & ((PY % 5 == 4) | (dec % 8 == 7)) & (alea(PX // 3, PY // 3, 5) > .74), tons('alpage', .5)); peindre((d_pla >= 0) & (d_pla < 1.5), tons('granit', .25 + grain2 * .2))
MURS = np.zeros((H, W), bool)
for T, h in ((T1, H1), (T2, H2)):                                                          # murs : rocher naturel, repris en pierre sèche près des chemins
    m = (PY >= T) & (PY < T + h); MURS |= m; u = (PY - T) / h; lig = np.floor((PY - T) / 5); dec = PX + (alea(lig, 1, h) * 9).astype(int); joint = (np.mod(PY - T, 5) >= 4) | (dec % 9 == 8); sec = n1 + (n2 - .5) * .5 > .46
    peindre(m & ~sec, tons('granit', np.clip(roche(PX, PY, h, (17, 20), (7, 8)) - u * .12, 0, .99))); peindre(m & sec, tons('granit', np.clip(.56 + (alea(lig, dec // 9, h) - .5) * .32 - joint * .24 - u * .10, 0, .99)))
    peindre(m & (PY < T + 2 + (alea(PX // 2, 3, h) * 4)), tons('alpage', .70 + (grain - .5) * .4)); S.assombrir((PY >= T + h) & (PY < T + h + 4), .30, OMBRE); peindre(m & (alea(PX // 4, PY // 3, 17) > .955), tons('alpage', .3 + grain * .4))
for x, w, T, h in ((381, 9, T1, H1), (402, 11, T2, H2)):                                    # escaliers de pierre
    y0 = T[0, x]; m = (np.abs(PX - x) <= w) & (PY >= y0 - 3) & (PY < y0 + h + 5); st = np.mod(PY - int(y0), 4); peindre(m, tons('granit', np.clip(.88 - (st == 3) * .5 - (st == 2) * .12 - (PX - x) / w * .08 + (grain2 - .5) * .08, 0, .99)))
    for a in (x - w - 3, x + w): m = (PX >= a) & (PX < a + 4) & (PY >= y0 - 5) & (PY < y0 + h + 6); peindre(m, tons('granit', .60 + (alea(PX // 4, PY // 4, 6) - .5) * .3 - (PX == a + 3) * .3))

# ---------------- la cascade et le ruisseau ----------------
peindre(sol & (d_eau < 15) & (PY > 170) & ~eau & ~MURS, tons('alpage', .10 + grain2 * .22)); gal = sol & (((np.abs(d_eau - 11) < 3) & (PY > 180)) | (np.abs(bassin_ - 1.08) < .12)) & ~MURS & (alea(PX // 4, PY // 3, 14) > .45); peindre(gal, tons('granit', .82 - np.mod(PY, 3) * .16 + (grain - .5) * .1))
d_, fil = distance(RUISSEAU); rg = np.floor((d_eau + 20) / 2.2); v = (alea(glisse(fil + n3 * 9, 7, 9, alea(rg, 2, 6) * 4), rg, 5) - .5); peindre(eau, tons('eau', np.clip(.50 + v * .42 - (10 - np.clip(d_eau, 0, 10)) * .015 + (n3 - .5) * .2, 0, .99))); peindre(eau & (v > .40), hexa('eefaf4'))
cote = np.zeros((H, W), bool); cote[:, 1:] |= eau[:, 1:] & ~eau[:, :-1]; cote[:, :-1] |= eau[:, :-1] & ~eau[:, 1:]; peindre(cote & ~MURS, R['cascade'][3])
class Plan:                                                                                 # petite façade pour peindre l'eau qui tombe directement sur le sol de la scène
    peindre = staticmethod(peindre)
l_ = 10 + np.clip((PY - 66) / 100, 0, 1) * 5 + 2 * np.sin(PY / 9.) + (PY > 108) * 3; chute = (np.abs(PX - 506 - 2 * np.sin(PY / 21.)) < l_ + (alea(PX, PY // 6, 8) - .5) * 3) & (PY > 62) & (PY < 174)
S.assombrir((np.abs(PX - 506) < l_ + 5) & (PY > 66) & (PY < 170), .35, (28, 30, 62)); ecume(Plan, chute, PX, PY, 3, .62); peindre(chute & (np.abs(PY - 108) < 2 + alea(PX // 2, 1, 3) * 3), hexa('ffffff')); peindre(chute & (np.abs(PX - 506) > l_ - 2) & (grain2 > .4), R['cascade'][2])
for x, y, r in ((490, 112, 5), (520, 110, 6), (497, 140, 4)): m = np.hypot((PX - x) / r, (PY - y) / (r * .7)) < 1; peindre(m, tons('granit', .62 - (PX - x) / r * .2))
for T, h in ((T1, H1), (T2, H2)):
    m = (d_eau < 11) & (PY >= T - 1) & (PY < T + h + 3); ecume(Plan, m, PX, PY, h, .6); peindre(m & (PY < T + 1), hexa('ffffff'))
    e = (d_eau < 14) & (np.abs(PY - T - h - 4) < 4 + alea(PX // 2, 2, h) * 3) & (grain2 > .35); peindre(e, tons('cascade', .8 + grain * .2))
e = (np.hypot((PX - 507) / 25, (PY - 172) / 7) < 1) & (grain2 + n3 * .5 > .5); peindre(e, tons('cascade', .78 + grain * .22))

# ---------------- vie des prés ----------------
OCC = []
libre = sol & (d_che > 3) & (d_pla > 3) & (d_eau > 15) & (bassin_ > 1.3) & ~MURS & (PY < H - 3) & (PY > T0 + 4)
for _ in range(6500):
    x, y = rng.randrange(2, W - 2), rng.randrange(150, H - 3)
    if not libre[y, x]: continue
    k = rng.random()
    if k < .5: c = R['alpage'][rng.choice((1, 2, 4, 5))]; [S.sol.__setitem__((y + b, x + a), c) for a, b in rng.choice((((0, 0), (0, -1), (-1, 0)), ((0, 0), (1, -1), (-1, -1)), ((0, 0), (0, -1), (0, -2))))]
    elif n2[y, x] > .60: c = (R['sorbier'][3], R['meleze'][4], hexa('b48ac0'), hexa('f4ece0'))[int(n1[y, x] * 8) % 4]; S.sol[y, x] = c; S.sol[y - 1, x] = c

ZONE = {}
def poser(t, x, y, prof=0, haut=0, nom=None, base=None):
    S.poser(t, x, y, nom, (prof, haut) if haut else None, base); a = np.nonzero(t.a[..., 3].any(0))[0]
    if haut: OCC.append((x + a[0] - t.ox - 5, y - prof - 16, x + a[-1] - t.ox + 5, y + 8))
B = lambda t, x, y, nom=None, prof=18, haut=34: poser(t, x, y, prof, haut, nom)
def planter(t, x, y, r=9): poser(t, x, y); m = np.hypot((PX - x - r * .8) / (r * 1.4), (PY - y) / (r * .5)) < 1; S.assombrir(m & sol, .32, OMBRE)

# terrasse haute
B(maison_chasseurs(), 256, 236, 'chasseurs', 22, 44); B(maison_lisa(), 656, 228, 'lisa'); B(tour_guet(), 846, 214, 'belvedere', 8, 50)
for t, x, y in [(chalet(44, toit='tavaillon', volet='rouge', base='crepi', g=2), 128, 232), (chalet(46, volet='bleu', g=5), 432, 222), (ferme(54, g=4, toit='tavaillon', volet='vert', chem=(14,)), 346, 222), (mazot(1), 184, 228), (mazot(2), 578, 214), (chalet(42, toit='tavaillon', volet='jaune', g=7, base='crepi'), 748, 222), (chalet(40, volet='rouge', g=8), 60, 222)]: B(t, x, y)
# terrasse du milieu
B(auberge_m(), 262, 352, 'auberge', 22, 46); B(facteur_arcs(), 646, 356, 'facteur'); poser(bassin(), 388, 344, 5, 12, 'place')
for t, x, y in [(chalet(48, g=9, volet='vert'), 130, 358), (chalet(44, toit='tavaillon', base='crepi', volet='bleu', g=10), 60, 364), (chalet(42, volet='jaune', g=11), 470, 338), (ferme(56, volet='bleu', g=6, chem=(16,)), 752, 358), (chalet(48, toit='tavaillon', volet='rouge', g=13, base='crepi'), 836, 362), (mazot(0), 584, 344), (mazot(3), 898, 354), (chalet(40, volet='vert', g=14), 932, 386 - 24)]: B(t, x, y)
# terrasse basse
B(fromagerie(), 214, 462, 'cave', 16, 30); B(bergerie(), 772, 488, 'bergerie', 22, 36)
for t, x, y in [(chalet(46, volet='bleu', g=15), 322, 466), (ferme(56, toit='tavaillon', g=8, volet='rouge', chem=(12,)), 112, 478), (chalet(44, toit='tavaillon', volet='vert', g=17, base='crepi'), 480, 474), (chalet(44, volet='jaune', g=18), 656, 484), (mazot(4), 278, 492), (mazot(5), 536, 520), (chalet(46, volet='rouge', g=19), 330, 526), (mazot(7), 46, 480), (mazot(9), 176, 530)]: B(t, x, y)

# ponts de bois
def pont(l=22, ep=8):
    p = Toile(l * 2 + 14, 46, None, 28); arc = lambda x: -round(3 * (1 - (x / (l + 1)) ** 2))
    for x in range(-l, l + 1): h = arc(x); p.rect(x, h - ep, x, h + ep, tuple(int(v) for v in R['madrier'][1 if x % 5 == 0 else 4 - (x // 5) % 2])); p.rect(x, h + ep + 1, x, h + ep + 3, R['madrier'][1])
    for s in (-ep - 1, ep):
        for x in range(-l, l + 1): p.rect(x, arc(x) + s - 7, x, arc(x) + s - 6, R['madrier'][5])
        for x in range(-l, l + 1, max(1, l // 2)): p.rect(x, arc(x) + s - 8, x + 1, arc(x) + s + 2, R['madrier'][3])
    return p.contour()
for x, y in ((506, 233), (533, 348), (580, 482)): poser(pont(20, 7), x, y, base=y - 9)
# belvédère : plancher de bois qui avance sur le vide, garde-corps
p = Toile(120, 70, None, 50); [p.ligne(x, 6, x + 5, 16, R['madrier'][1], 2) for x in (-40, -14, 12, 36)]
m = p.poly([(-41, -17), (45, -17), (48, 4), (-46, 4)]); p.peindre(m, tons('neuf', np.clip(.52 + (alea(np.floor_divide(p.Y, 3), p.X // 26, 2) - .5) * .22 - (np.mod(p.Y, 3) == 2) * .24, 0, .99))); p.rect(-46, 5, 48, 7, R['madrier'][2]); p.rect(-46, 7, 48, 7, R['madrier'][0])
for x in range(-41, 46, 12): p.rect(x, -29, x + 1, -16, R['madrier'][3]); p.rect(x, -29, x, -16, R['madrier'][5])
p.rect(-42, -30, 46, -29, R['madrier'][5]); p.rect(-42, -23, 46, -23, R['madrier'][4]); [p.rect(x, -14 + i * 9, x + 1, -1 + i * 9, R['madrier'][4]) for i, x in enumerate((46, 47))]; p.rect(-22, -9, -8, -7, R['madrier'][4]); p.rect(-22, -6, -8, -6, R['madrier'][1])
poser(p.contour(), 908, 194, base=190, nom='belvedere'); S.zones['belvedere'] = (822, 112, 958, 220)

# ---------------- objets ----------------
def petit(f, x, y, w=44, h=40): t = Toile(w, h, None, h - 9); f(t); poser(t.contour(), x, y)
def murette(pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, round(max(abs(x1 - x0) / 9, abs(y1 - y0) / 9)))
        for i in range(n):
            xa, ya, xb, yb = [round(v) for v in (x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, x0 + (x1 - x0) * (i + 1) / n, y0 + (y1 - y0) * (i + 1) / n)]
            t = Toile(26, 34, 12, 20); t.rect(0, -8, 1, 0, R['madrier'][3]); t.rect(0, -9, 1, -9, R['madrier'][5]); [t.ligne(0, h, xb - xa, yb - ya + h, R['madrier'][4 if h == -6 else 2]) for h in (-6, -3)]; poser(t.contour(), xa, ya)
murette([(700, 516), (700, 536)]); murette([(700, 516), (738, 512)]); murette([(808, 512), (900, 512), (900, 548)])
for x, y, a, c, g in ((352, 366, 'b03f2c', 'fffaf4', 1), (440, 364, '3c4a6c', 'fffaf4', 2)): poser(BF.etal(a, c, g), x, y, 6, 14)
for x, y in ((222, 370), (300, 372)): poser(BF.table(), x, y, 2, 5)
poser(cible(), 720, 252); poser(cible(), 706, 382); poser(BF.panneau(), 436, 520); poser(BF.panneau(), 800, 246); poser(BF.charrette(), 160, 500); poser(BF.linge(P, .1), 92, 252); poser(BF.linge(P, .6), 780, 392)
for x, y in ((372, 240), (468, 246), (460, 372), (334, 340), (610, 380), (392, 452), (430, 452), (700, 250), (300, 256), (150, 378), (640, 506)): poser(BF.lanterne(), x, y)
for i, (x, y) in enumerate(((612, 232), (396, 226), (170, 362), (704, 360), (366, 470), (56, 486), (700, 488), (300, 238), (884, 366))): petit(lambda t: buches(t, -12, 0, 5, 3), x, y)
for i, (x, y, r) in enumerate(((560, 196, 18), (462, 188, 14), (548, 262, 12), (476, 258, 14), (586, 420, 18), (512, 436, 15), (566, 460, 11), (770, 190, 16), (642, 438, 14), (300, 434, 13), (900, 422, 20), (34, 420, 18), (946, 244, 16), (930, 256, 10), (618, 520, 12), (560, 536, 14))): poser(rocher_m(r, i), x, y)
for i, (x, y, r) in enumerate(((610, 236, 6), (690, 234, 5), (232, 242, 5), (300, 358, 6), (120, 240, 5), (96, 366, 6), (160, 364, 5), (500, 342, 5), (690, 360, 5), (790, 364, 6), (862, 366, 5), (296, 470, 6), (350, 470, 5), (456, 478, 5), (506, 478, 6), (632, 488, 5), (684, 488, 6), (360, 530, 5), (178, 530, 6), (84, 482, 5))): poser(buisson(r, ('sorbier', 'epicea', 'meleze')[i % 3], i, FLEURS[0] if i % 3 == 1 else None), x, y)

# ---------------- arbres ----------------
A = 0
def arbre_m(x, y, k=None):
    global A; A += 1; k = rng.random() if k is None else k
    if k < .56: t = conifere(rng.randint(32, 50), A)
    elif k < .84: t = conifere(rng.randint(36, 54), A, 'epicea')
    elif k < .93: t = arbre(rng.randint(11, 15), 'sorbier', A, 9)
    else: t = arbre(rng.randint(11, 15), 'meleze', A, 9)
    if A % 3 == 0: vent(t, 1.3, A * .11)
    planter(t, x, y)
for x in range(4, 760, 11):                                                               # crête de la falaise
    if abs(x - 506) > 24 and rng.random() < .86: y = int(crete[0, x]) + rng.randint(-1, 9); t = conifere(rng.randint(22, 38), x, 'meleze' if rng.random() < .55 else 'epicea'); S.poser(t, x, y, base=y - 200)
for x, y in ((452, 200), (558, 226 - 10), (30, 246), (208, 252), (482, 214), (610, 196), (700, 206), (792, 210), (90, 392), (196, 386), (508, 372 - 4), (560, 372), (690, 392), (790, 390), (880, 392), (18, 350), (440, 330 - 26), (590, 316), (690, 312), (800, 316), (880, 318), (180, 306), (60, 310), (120, 316), (604, 446), (626, 456), (440, 462), (250, 540), (380, 520), (140, 530), (520, 498), (640, 536), (690, 458), (856, 466), (720, 450), (930, 470), (380, 446), (160, 446), (60, 446), (268, 446)): arbre_m(x, y)
for j in range(0, 60):                                                                     # lisières : gauche, droite, premier plan
    for i in range(0, 66):
        x, y = i * 15 + (j % 2) * 7 + rng.randint(-4, 4), 150 + j * 10 + rng.randint(-3, 3); X, Y = min(W - 1, max(0, x)), min(H - 1, max(0, y)); k = (n1[Y, X] - .5) * 40
        bord = x < 22 + k * .7 or (x > W - 24 + k * .6 and y > 262) or y > H + 26 + k * .2 or (y > H - 10 + k * .4 and (x < 130 or x > 905))
        if not bord or y > H + 44 or y < T0[0, X] + 6 or d_che[Y, X] < 10 or (d_eau[Y, X] < 18) or MURS[Y, X] or any(a < x < c and b < y < d for a, b, c, d in OCC): continue
        arbre_m(x, y)

# ---------------- habitants et bêtes ----------------
def lisa():
    """Lisa : longs cheveux châtains, mantelet vert, arc dans le dos."""
    t = habitant('41664c', '7a4a34'); t.rect(-3, -12, -2, -6, hexa('7a4a34')); t.ligne(4, -13, 6, -8, R['neuf'][3]); t.ligne(6, -8, 4, -3, R['neuf'][3]); return t
G = [(lisa(), 676, 242), (habitant('b03f2c', chapeau='5a392e'), 380, 362), (habitant('d9a84a', '7a4a34', jupe=True, tablier='fffaf4'), 412, 366), (habitant('3c4a6c', '2e1c26'), 424, 340), (habitant('85353a', 'c58227', jupe=True), 366, 352), (habitant('6e4734', 'a09590'), 402, 322 + 10),
     (habitant('5a8560', '5a392e', jupe=True, tablier='f4ece0'), 344, 376), (habitant('8b5f42', chapeau='41664c'), 236, 246), (habitant('41664c', '2e1c26'), 274, 248), (habitant('6e4734', chapeau='5a392e'), 296, 250), (habitant('a94f48', '432a26', jupe=True), 470, 240), (habitant('8b5f42', chapeau='d3ab61'), 680, 372),
     (habitant('44648a', 'c58227'), 560, 358), (habitant('d9a84a', '2e1c26'), 224, 372), (habitant('85353a', '7a4a34'), 296, 376), (habitant('f4ece0', '5a392e', chapeau='f4ece0'), 200, 470), (habitant('6488ac', '7a4a34', jupe=True, tablier='fffaf4'), 236, 472), (habitant('9a6f3c', 'a09590', chapeau='5a392e'), 726, 506), (habitant('5a8560', 'b58446'), 414, 508), (habitant('a94f48', '2e1c26', jupe=True), 398, 486), (habitant('4c566e', '432a26', dos=True), 880, 192), (habitant('8b5f42', '5a392e', jupe=True), 922, 194), (habitant('e8743a', '5a392e'), 432, 382), (habitant('6db4c4', 'c58227'), 446, 378)]
for i, (t, x, y) in enumerate(G): poser(respirer(t, i * .17, .7), x, y); S.assombrir(np.hypot((PX - x - 2) / 6, (PY - y) / 2) < 1, .3, OMBRE)
for i, (x, y) in enumerate(((740, 522), (760, 530), (784, 524), (816, 522), (836, 532), (858, 524), (880, 534), (722, 532), (800, 536))): poser(mouton(tete(i, 0, 4)) if i % 3 else chevre(broute=tete(i, 0, 4)), x, y)
for i, (x, y) in enumerate(((140, 262 - 12), (560, 300), (612, 306), (300, 402), (830, 404), (640, 262))): poser(chevre(('f0e6d4', 'a87b54', '5a4a46')[i % 3], tete(i, 0, 4)), x, y)
for x, y, c in ((712, 508, 'f4ece0'), (284, 252, 'a87b54'), (300, 256, '5a4a46'), (420, 380, 'a87b54')): poser(chien(c), x, y)
for x, y, c in ((350, 482, 'f4ece0'), (358, 486, 'c67a4a'), (96, 496, 'f4ece0'), (76, 380, 'c67a4a')): poser(poule(c), x, y)

S.zones['cascade'] = (478, 54, 536, 192); S.zones['place'] = (322, 316, 474, 386)
def dessus(d):
    r = random.Random(3)
    feuilles(d, 110, 3, W, H - 10, (R['meleze'][3], R['meleze'][4], R['meleze'][5]), 60)
    for j in range(26): x, y, q = 507 + r.uniform(-30, 30), 172 - r.uniform(0, 26) - 3 * vite(1, j / 9), r.uniform(3, 7); d.ellipse([x - q, y - q * .6, x + q, y + q * .6], fill=(240, 250, 250, 34))                      # embruns
    for i, (x, y) in enumerate(((770, 60), (786, 52), (900, 40))): x, y, o = round(x + 9 * lent(1, i * .3)), round(y + 3 * lent(1, i * .3 + .25)), round(2 * vite(2, i * .3)); d.line([(x - 4, y - 2 + o), (x - 1, y), (x + 1, y), (x + 4, y - 2 + o)], fill=hexa('4a3a4c'))
    for (x0, y0), (x1, y1) in (((334, 316), (388, 318)), ((388, 318), (460, 348))):
        n = int(math.hypot(x1 - x0, y1 - y0))
        for k in range(n + 1):
            t = k / n; x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t + 28 * t * (1 - t)); d.point((x, y), hexa('f4ece0'))
            if k % 6 in (2, 3, 4): [d.point((x + (q > 2) * round(vite(1, k / 40)), y + q), ((176, 63, 44), (242, 196, 86), (244, 236, 224), (86, 103, 138))[k // 6 % 4]) for q in range(1, 5 if k % 6 == 3 else 3)]
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', (264, 246, 226), 46, 44, 80, dessus, (5, 5))
