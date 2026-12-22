# Le marché de Fondebraise vu de près, une fin d'après-midi d'été : on y entre depuis l'image de la ville.
# 960 x 540 pixels dessinés, agrandis x2 = 1920 x 1080. Les étals et les habitants viennent de etals_ardance.py.
# Usage : python3 marche_fondebraise.py DOSSIER_SORTIE
# Produit : marche-fondebraise.png (x2), marche-fondebraise-x1.png et zones-marche.json (étals cliquables, en %).
# Version animée : python3 animer.py marche_fondebraise DOSSIER_SORTIE
import sys, json
from etals_ardance import *

SORTIE = sys.argv[1] if len(sys.argv) > 1 else '.'
W, H = 960, 540; os.makedirs(SORTIE, exist_ok=True); rng = random.Random(11); PY, PX = np.mgrid[0:H, 0:W]
FONTAINE = (480, 394)

# ---------------- sol : dalles usées, allées claires, caniveau de basalte ----------------
def bruit(c, g):
    r = np.random.default_rng(g).random((H // c + 2, W // c + 2)); a, b = PX // c, PY // c; u, v = PX / c - a, PY / c - b; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (r[b, a] * (1 - u) + r[b, a + 1] * u) * (1 - v) + (r[b + 1, a] * (1 - u) + r[b + 1, a + 1] * u) * v
n1, n2 = bruit(90, 1), bruit(26, 2); grain = alea(PX, PY, 1)
lig = PY // 11; dec = PX + (alea(lig, 0, 3) * 19).astype(int); col = dec // 19; u, v = dec % 19, PY % 11
val = .66 + (alea(lig, col, 4) - .5) * .17 + (n1 - .5) * .20 + (n2 - .5) * .10 + ((v == 0) | (u == 0)) * .05 - ((v == 10) | (u == 18)) * .17 + (grain - .5) * .05 - (alea(dec // 3, PY // 2, 7) > .965) * .10
sol = tons('dalle', np.clip(val, 0, .99)).copy()
def peindre(m, c): sol[m] = c[m] if getattr(c, 'ndim', 1) == 3 else c
fx, fy = FONTAINE; ray = np.hypot(PX - fx, (PY - fy + 4) * 2.5); an = np.arctan2((PY - fy + 4) * 2.5, PX - fx); rg = (ray // 15).astype(int); nb = np.maximum(8, rg * 5); sc = (an / 6.2832 + .5) * nb; sg = sc.astype(int)      # dallage rond de la fontaine
m = ray < 122; peindre(m, tons('dalle', np.clip(.74 + (alea(sg, rg, 3) - .5) * .2 - ((ray % 15 < 1.6) | ((sc - sg) * 122 / nb < .16)) * .18, 0, .99))); m = (ray >= 104) & (ray < 119); peindre(m, tons('basalte', np.clip(.58 + (alea(sg, rg, 5) - .5) * .28 - ((sc - sg) < .07) * .2, 0, .99)))
m = np.abs(PX - 498 + (PY - 200) * .06) < 3; peindre(m & (PY < 330), tons('cuivre', np.clip(.62 + (alea(PX // 3, PY // 7, 8) - .5) * .3 - (PY % 14 == 0) * .3, 0, .99)))          # rayon de cuivre venu de la Grande Place
m = (ray < 96) & (n2 + (grain - .5) * .2 > .52); sol[m] = (sol[m].astype(int) * 200 + np.array((70, 90, 110)) * 56) >> 8                        # pavés mouillés
for i in range(420):                                       # paille, pétales, noyaux
    x, y = int(alea(i, 1, 9) * W), 212 + int(alea(i, 2, 9) * (H - 214)); c = (R['chaume'][4], R['chaume'][5], FLEURS[i % 5], R['chaume'][3])[i % 4]; peindre((PY == y) & (np.abs(PX - x) <= (i % 4 != 2) * (1 + i % 2)), c)

# ---------------- objets ----------------
OBJ, OMBRES, ZONES, FUMEES, LUEURS = [], [], {}, [], []
def poser(t, x, y, nom=None, ombre=None, base=None):
    ys, xs = np.nonzero(t.a[..., 3]); b = (x + int(xs.min()) - t.ox, y + int(ys.min()) - t.oy, x + int(xs.max()) - t.ox, y + int(ys.max()) - t.oy); OBJ.append((y if base is None else base, x, y, t))
    if ombre: OMBRES.append((b[0] + 3, b[2] - 3, y, *ombre))
    FUMEES.extend((x + f[0], y + f[1], f[2] if len(f) > 2 else 0) for f in t.fumees); LUEURS.extend((x + a, y + c, f) for a, c, f in t.lueurs)
    if nom: ZONES[nom] = b if nom not in ZONES else tuple(f(p, q) for f, p, q in zip((min, min, max, max), ZONES[nom], b))
def gens(x, y, *a, **k): poser(personne(*a, dec=float(alea(x, y, 2)), **k), x, y, ombre=(3, 20)); PRIS.append((x, y))
PRIS = []

# façades du fond : arcades, volets, balcons fleuris
def facade_haute(w, teinte, g):
    t = Toile(w + 30, 190, None, 160); a, b = -w // 2, w // 2 - 1; mur_ardance(t, t.boite(a, -150, b, 0), teinte, g); mur_ardance(t, t.boite(a, -12, b, 0), 'basalte', g); t.rect(a, -13, b, -13, R[teinte][5]); t.ombrer(t.boite(b - 9, -150, b, 0), .18); t.rect(a, -150, a + 1, 0, R[teinte][5])
    t.rect(a, -66, b, -63, R['sable'][5]); t.rect(a, -62, b, -62, R[teinte][1]); n = w // 44
    for i in range(n):
        x = a + round((i + .5) * w / n) - 8
        if (i + g) % 3 == 1: portail(t, x - 4, 24, 46, VOLETS['bleu'] if g % 2 else 'bois', -1)
        else: baie(t, x, -50, 16, 26, alea(i, g) > .4, 'sable')
        V = VOLETS[('vert', 'bleu', 'rouge')[g % 3]]; baie(t, x, -108, 16, 34, alea(i, g, 2) > .55, 'sable')
        for s in (x - 11, x + 18):
            t.rect(s, -107, s + 8, -74, V[1]); t.rect(s, -107, s, -74, V[2]); [t.rect(s + 2, yy, s + 7, yy, V[0]) for yy in range(-104, -75, 3)]
        t.rect(x - 9, -73, x + 25, -70, R['bois'][3])                                      # jardinière
        for k in range(17): q = int(round(float(onde(1, k / 9 + x / 40)) * .6)); t.rect(x - 8 + k * 2, -75 - k % 3 + q, x - 6 + k * 2, -72, R['lierre'][2 + k % 3])
        for k in range(9): q = int(round(float(onde(1, k / 5 + x / 40)) * .6)); X = x - 7 + k * 4 - k % 2; t.rect(X, -77 - k % 3 + q, X + 1, -76 - k % 3 + q, R['laurier'][2 + (k + i) % 4] if g % 2 else FLEURS[(k + i) % 4])
    if g in (4, 7): lierre(t, a, -140, a + 30, 0, g, .62, True); lierre(t, b - 16, -150, b, -20, g + 3, .5)
    return t
for x, w, te, g in ((60, 156, 'terracotta', 3), (214, 152, 'sable', 4), (362, 144, 'gres', 5), (640, 162, 'chaux', 7), (800, 158, 'terracotta', 8), (924, 90, 'gres', 6)): poser(facade_haute(w, te, g), x, 134, base=0)
def arche():
    """Passage vers la Grande Place : arc de basalte, flamme d'or, bannières ; derrière, la rue en plein soleil."""
    t = Toile(170, 190, None, 160); m = t.boite(-62, -150, 62, 0); l = t.Y // 6; q = (t.X + (l % 2) * 5) // 11; t.peindre(m, tons('dalle', np.clip(.86 + (alea(l, q, 3) - .5) * .16 - ((t.Y % 6 == 5) | ((t.X + (l % 2) * 5) % 11 == 10)) * .13, 0, .99))); t.peindre(m & (np.abs(t.X + t.Y * .06) < 3), R['cuivre'][4])
    for s in (-1, 1): q = m & (s * t.X > 31 + (t.Y + 96) * .10); mur_ardance(t, q, 'terracotta' if s < 0 else 'sable', 5); t.ombrer(q, .30 if s < 0 else .12); [baie(t, s * 37 - 3, y, 6, 12, True, 'sable', False) for y in (-78, -50)]
    t.ombrer(t.boite(-34, -96, -12, 0) & (t.X < -14 - t.Y * .16), .26); st = statue(); t.coller(st, 4, -46); t.ombrer(t.boite(12, -48, 30, -44), .3)          # au loin, la statue du maître sur la Grande Place
    for x, y, k in ((-14, -34, 1), (18, -26, 4), (-6, -20, 7)): t.coller(habitant(('a8442c', '4a7a80', 'd8a050')[k % 3], '2e1c26', jupe=k % 2 == 0), x, y)
    ar = (np.abs(t.X) / 41.) ** 2 * 16; mur_ = t.boite(-62, -150, 62, 0) & ~((np.abs(t.X) < 41) & (t.Y > -96 + ar)); mur_ardance(t, mur_, 'gres', 9); mur_ardance(t, mur_ & (t.Y > -14), 'basalte', 9)
    c = mur_ & (np.abs(t.X) < 49) & (t.Y > -106 + ar * .8); t.peindre(c, tons('basalte', .62 + (alea(np.floor(np.arctan2(t.Y + 70, t.X) * 6).astype(int), t.Y // 7 * (np.abs(t.X) > 40), 3) - .5) * .3)); t.ombrer(t.boite(41, -90, 48, 0), .2)
    t.ombrer((np.abs(t.X) < 41) & (t.Y > -96 + ar) & (t.Y < -88 + ar), .4); t.rect(-62, -116, 62, -113, R['sable'][5]); t.rect(-62, -112, 62, -112, R['gres'][1])
    for i, k in enumerate((0, 1, 2, 3, 4, 5, 5, 4, 3)): t.rect(-k, -106 + i - 24, k, -106 + i - 24, R['or'][4 if i < 5 else 5])
    for x in (-59, 50): banniere(t, x, -86, 46, 10)
    return t
poser(arche(), 498, 134, 'grande-place', base=0)

# étals du fond
MARCHANDS = [('8a4a2c', '5a392e', 1), ('5a6a3a', '2e1c26', 2), ('7a3a5a', '2e1c26', 3), ('a8442c', 'b5502a', 0), ('3a5a7a', 'a09590', 0), ('c8703a', '432a26', 1), ('4a7a80', '2e1c26', 2), ('d8a050', '7a4a34', 1), ('9c3430', '432a26', 0), ('6a4a3a', '2e1c26', 3)]
def vend(i, **k): return personne(*MARCHANDS[i], dec=i / 10, **k)
S = lambda: (30, 58)
poser(etal(118, 3, 0, g_pain, vend(0, tablier='f4ecd8', coiffe='calot', tissu='f8f0e0', bras='leve'), 'planches', vx=-6), 66, 218, 'boulanger', S())
poser(etal(128, 1, 1, g_epices, vend(1, coiffe='turban', tissu='d84a2c', barbe=True, bras='avant'), pendus=p_tresses), 208, 222, 'epices', S())
poser(etal(128, 2, 2, g_etoffes, vend(2, nattes=True, chale='e0a030', bras='hanche'), genre='uni', pendus=p_etoffes, fond='4a2a4a'), 354, 218, 'etoffes', S())
poser(etal(122, 4, 3, g_cuivres, vend(3, tablier='6e4734', bras='leve', barbe=True), 'planches', pendus=p_cuivres), 634, 220, 'cuivres', S())
poser(etal(126, 2, 4, g_livres, vend(4, barbe=True, objet='livre'), pendus=p_cartes), 778, 218, 'livres', S())
poser(etal(102, 0, 5, g_fleurs, vend(5, coiffe='foulard', tissu='f0d080', tablier='6a9a5a', bras='hanche'), 'caisses', 'uni', pendus=p_couronnes, fond='3a4a3a'), 906, 222, 'fleurs', S())
# étals du milieu
poser(etal(146, 0, 6, g_fruits, vend(6, coiffe='paille', tissu='c8402c', bras='leve'), 'caisses', pendus=p_regimes), 92, 392, 'fruits', S())
poser(etal(124, 1, 7, g_fromages, vend(7, tablier='f4ecd8', jupe=True, coiffe='foulard', tissu='b8323a', bras='avant'), 'planches', 'damier', pendus=p_jambons), 262, 396, 'fromages', S())
poser(etal(124, 0, 8, g_souvenirs, vend(8, chale='f0d8a0', bras='leve'), pendus=p_lanternes), 698, 396, 'souvenirs', S())
poser(etal(138, 4, 9, g_grill, vend(9, tablier='d8c8a8', coiffe='turban', tissu='f0e0c0', bras='avant'), 'planches', vx=36), 864, 392, 'grillades', S())
poser(grande_fontaine(), fx, fy + 20, 'fontaine', (30, 40), base=fy + 14)
# devant : poteries, tapis, conteur, melons, charbon
poser(poteries(), 84, 520, 'poteries', (20, 14)); poser(tapis(), 256, 516, 'tapis', (6, 40), base=500)
poser(conteur(), 424, 488, 'conteur', (6, 26)); PRIS.append((424, 488))
for i, (x, y, r, c, n) in enumerate(((396, 512, '4a7a80', '5a392e', 0), (416, 518, 'd8a050', '2e1c26', 1), (438, 516, 'a8442c', 'b5502a', 1), (458, 508, '6a7a4a', '7a4a34', 0))): poser(assis(r, c, i % 2 * 4, i / 5, bool(n)), x, y, 'conteur'); PRIS.append((x, y))
poser(charrette_melons(), 640, 518, 'melons', (10, 40)); poser(charbonnier_sol(), 806, 522, 'charbon', (8, 16)); poser(ane(), 906, 514, 'charbon', (10, 36))
# mobilier au pied des étals
def petit(f, x, y, w=44, h=60): t = Toile(w, h, None, h - 10); f(t); poser(t.contour(), x, y, ombre=(4, 14)); PRIS.append((x, y))
petit(lambda t: [sac(t, -8, 0, 15, 17, ('d8401c', 'c8301c'), 'lin'), sac(t, 9, 1, 14, 14, ('e8a81c', 'd8981c'), 'lin', 1)], 160, 232)
petit(lambda t: (boule(t, 0, -30, 5, '3a7a3a'), amphore(t, 0, 0, 26, 9, 'terracotta')), 284, 230)
for x, y in ((420, 232), (578, 232)): petit(lambda t: (amphore(t, 0, 0, 20, 11, 'terracotta', True, False), [t.ligne(0, -18, round(math.sin(k) * 13 + float(onde(1, k / 9)) * .8), -28 - k % 4 * 3, R['pin'][2 + k % 3], 2) for k in range(9)], [t.rect(round(math.sin(k * 1.9) * 11), -26 - k % 5 * 3, round(math.sin(k * 1.9) * 11) + 2, -24 - k % 5 * 3, R['laurier'][2 + k % 3]) for k in range(9)]), x, y)
poser(panier('pomme', 22, 2), 26, 408, ombre=(4, 8)); poser(panier('pomme', 20, 5), 172, 410, ombre=(4, 8)); petit(lambda t: (tonneau(t, -10, 0), tonneau(t, 1, 1)), 338, 408)
petit(lambda t: (cageot(t, -13, 0, 24, 12, ('e8a040', 'f08a24'), 3), cageot(t, -9, -12, 20, 11, ('8aac3a', '9abc4a'), 4)), 566, 516)
petit(lambda t: (sac(t, -7, 0, 15, 18, ('e8d8a8', 'd8c088'), 'lin'), sac(t, 8, 2, 13, 13, ('a86a3a', '8a5a2a'), 'brune', 3)), 706, 236)
petit(lambda t: [t.rect(-14, -16 - k * 5, 14 - k * 2, -13 - k * 5, R['bois'][3 + k % 2]) for k in range(1)] + [t.rect(-15, -12, 15, -10, R['bois'][4]), t.rect(-13, -9, -11, 0, R['bois'][1]), t.rect(11, -9, 13, 0, R['bois'][1])] + [livre(t, -10 + k % 2, -13 - k * 4, 16, ('rougeet', 'drapbleu', 'laiton')[k], 2) for k in range(3)], 850, 234)

# ---------------- passants : quelques petites scènes, puis la foule ----------------
gens(182, 238, '4a7a80', '432a26', 1, 'd', True, coiffe='foulard', tissu='f0e0c0'); gens(334, 236, 'd8a050', '2e1c26', 2, 'd', True, nattes=True); gens(346, 239, 'e8d0a0', '5a392e', 1, 'd', enfant=True)
gens(652, 240, '6a7a4a', 'a09590', 0, 'd', coiffe='paille', tissu='a8442c'); gens(800, 238, '9c3430', 'c8501e', 0, 'd'); gens(884, 240, 'f0e0c0', '7a4a34', 0, 'p', True, objet='panier')
gens(92, 240, '7a3a4a', '5a392e', 0, 'q', True, objet='pain', chale='e8c070'); gens(46, 236, 'a8442c', '2e1c26', 2, 'd')
gens(676, 414, '4a7a80', 'b5502a', 4, 'd', enfant=True); gens(724, 420, 'd86a50', '5a392e', 0, 'f', enfant=True, objet='epee', bras='leve'); gens(748, 422, '5a7a4a', '2e1c26', 1, 'q', enfant=True, objet='epee', bras='avant')
gens(834, 412, '9c3430', '7a4a34', 1, 'd'); gens(852, 416, 'd8a050', '432a26', 0, 'p', objet=None); gens(918, 414, '5a4a6a', '2e1c26', 2, 'q', True, coiffe='foulard', tissu='d8a050')
gens(70, 416, 'e8d0a0', '432a26', 1, 'd', True, coiffe='paille', tissu='2f7f88'); gens(118, 418, 'a83a34', 'a09590', 0, 'q', objet='panier', barbe=True); gens(244, 418, '6a7a4a', 'b5502a', 0, 'd', True, nattes=True)
# la garnison : l'arche gardée, une ronde entre les étals, des soldats en course
def soldat(x, y, *a, nom=None, **k): poser(soldat_a(*a, dec=float(alea(x, y, 2)), **k), x, y, nom, (3, 28)); PRIS.append((x, y))
soldat(462, 178, 'f', cheveux='2e1c26'); soldat(538, 178, 'f', cheveux='5a392e', peau=0); soldat(432, 214, 'p', 'officier', cheveux='a09590', peau=0, bras='avant', objet='livre')
for i in range(4): soldat(588 + i * 27, 262, 'q', 'enseigne' if i == 0 else 'lance', cheveux=('5a392e', '2e1c26', 'b5502a', '432a26')[i], peau=i, pas=2 + i % 2, femme=i == 2, nom='ronde')
soldat(812, 416, 'd', 'repos', cheveux='7a4a34'); soldat(890, 418, 'q', 'repos', femme=True, bras='avant'); soldat(276, 424, 'p', 'repos', objet='panier', peau=2); soldat(20, 438, 'p', peau=1)
gens(568, 402, 'e8d0a0', '2e1c26', 3, 'q', True, objet='jarre'); gens(394, 408, '4a7a80', '5a392e', 2, 'p', enfant=True, bras='leve', objet=None)
gens(500, 462, 'd8a050', '7a4a34', 0, 'q', True, coiffe='foulard', tissu='7a3a5a'); gens(516, 466, '7a3a4a', '432a26', 1, 'q', barbe=True); gens(374, 484, '5a4a6a', 'a09590', 0, 'p', True, chale='c87a2c')
gens(720, 506, '6a4a3a', '2e1c26', 2, 'f', coiffe='paille', tissu='3a7a3a', bras='leve', tablier='d8c8a8'); gens(842, 500, '4a3a38', '2e1c26', 1, 'f', coiffe='calot', tissu='8a7a80', bras='hanche', tablier='8a6a5a'); gens(158, 498, '4a7a80', 'd8d0c8', 1, 'q', True, tablier='c8906a', coiffe='foulard', tissu='c8502c')
gens(332, 500, 'c87a2c', '2e1c26', 3, 'q', True, coiffe='turban', tissu='2c5a74', bras='avant'); gens(596, 532, '4a7a80', 'f0c070', 0, 'p', enfant=True, objet='moulinet')
robes = ('a8442c', 'd8a050', '7a3a4a', 'e8d0a0', '4a7a80', '6a7a4a', 'c8703a', '5a4a6a', 'f0e0c0', '9c3430'); chev = ('2e1c26', '5a392e', '432a26', 'b5502a', '7a4a34', 'a09590'); k = 0
ALLEES = [(16, 948, 246, 262), (398, 562, 238, 300), (16, 948, 424, 442), (340, 380, 424, 470), (548, 590, 424, 500)]
for _ in range(9000):
    if k >= 30: break
    a = ALLEES[rng.randrange(5)]; x, y = rng.randrange(a[0], a[1]), rng.randrange(a[2], a[3])
    if any(abs(x - p) < 21 and abs(y - q) < 19 for p, q in PRIS) or (np.hypot(x - fx, (y - fy) * 2.4) < 100): continue
    vue = 'pqfdpq'[k % 6]; gens(x, y, robes[k % 10], chev[(k * 5 + 1) % 6], (k * 3) % 5, vue, k % 2 == 0, 'f0e0c0' if k % 7 == 3 else None, (None, 'paille', None, 'foulard', None, 'turban', None)[k % 7], ('b8323a', '2f7f88', 'f0d8a0')[k % 3], 'bas', ('panier', None, 'pain', None, 'sac', None, None, 'jarre')[k % 8] if vue != 'd' else None, enfant=k % 9 == 8, barbe=k % 2 == 1 and k % 3 == 0, chale=(None, 'e0a030', None, None)[k % 4], pas=2 + k % 2, nattes=k % 6 == 2); k += 1
poser(grand_chien(), 366, 448, ombre=(3, 14)); poser(grand_chien('5a4a48'), 822, 440, ombre=(3, 14))
for i, (x, y) in enumerate(((452, 440), (466, 446), (484, 441), (540, 440), (552, 448), (604, 462), (618, 456), (22, 452), (188, 462), (446, 246), (548, 252), (936, 444))): poser(pigeon(i, 1 if i % 2 else -1), x, y)

# ---------------- assemblage ----------------
om = Image.new('L', (W, H)); D = ImageDraw.Draw(om)
for a, c, y, p, h in OMBRES: L = h * .9; D.polygon([(a, y - p), (c, y - p), (c + L, y - p + L * .16), (c + L, y + L * .10), (c + 2, y + 2), (a, y + 2)], fill=1)
D.rectangle([0, 134, W, 141], fill=1); m = np.array(om) > 0; sol[m] = (sol[m].astype(int) * 160 + np.array((70, 30, 84)) * 96) >> 8
OBJ.sort(key=lambda o: o[0]); img = Image.fromarray(sol)
for _, x, y, t in OBJ: i = t.img(); img.paste(i, (x - t.ox, y - t.oy), i)
d = ImageDraw.Draw(img, 'RGBA')

def guirlande(x0, y0, x1, y1, creux, genre, g=0):
    n = int(abs(x1 - x0) // (13 if genre == 'fanions' else 24)); vent = float(onde(1, g / 5)) * 1.6
    f = lambda q: (x0 + (x1 - x0) * q + vent * math.sin(q * 3.14), y0 + (y1 - y0) * q + creux * 4 * q * (1 - q)); d.line([f(i / 40) for i in range(41)], fill=ENCRE)
    for i in range(1, n):
        x, y = map(round, f(i / n)); o = round(float(onde(1, g / 5 + i / 9)) * 1.4)
        if genre == 'fanions': c = [hexa(z) for z in ('b8323a', 'f0c860', '2f7f88', 'f8e8c8', 'd8702c')][i % 5]; d.polygon([(x - 5, y), (x + 5, y), (x + o, y + 11)], fill=c, outline=ENCRE); d.line([(x - 3, y + 1), (x + 3, y + 1)], fill=tuple(min(255, v + 34) for v in c))
        else: d.rectangle([x - 4 + o // 2, y + 2, x + 4 + o // 2, y + 11], fill=ENCRE); d.rectangle([x - 3 + o // 2, y + 3, x + 3 + o // 2, y + 10], fill=(232, 120, 48)); d.rectangle([x - 1 + o // 2, y + 4, x + 1 + o // 2, y + 9], fill=(255, 226, 130)); LUEURS.append((x, y + 7, 1.2 + .15 * float(onde(1, i / 5))))
guirlande(-6, 60, 436, 74, 13, 'fanions', 1); guirlande(560, 74, 966, 58, 13, 'fanions', 3); guirlande(328, 272, 632, 272, 15, 'lanternes', 2)

# fumée du gril, puis étincelles
for k, (x, y, c) in enumerate(FUMEES):
    for i, j in sorted(((j + 5 * P) % 20, j) for j in range(20)):
        g = .5 + .5 * math.cos(6.2832 * j / 5); q = i / 20; r = (2 + i * .75) * (.6 + .5 * g); cx = x + math.sin(i * .55 + k * 2) * 3 + i * i * .13; cy = y - i * 6.2; d.ellipse([cx - r, cy - r * .85, cx + r, cy + r * .85], fill=(246, 226, 208, int(118 * (.3 + .7 * g) * (1 - q) ** 1.2)))
for i in range(26): q = (P + alea(i, 1)) % 1; x = 806 + alea(i, 2) * 88 + math.sin(q * 7 + i) * 2 + q * 6; y = 362 - q * (18 + alea(i, 3) * 26); q < .85 and d.point((int(x), int(y)), tuple(int(v) for v in BRAISE[5 if q < .3 else 4 if q < .6 else 3]))

# lumière : or rasant de gauche, violet chaud à droite, halos (paliers tramés)
a = np.array(img).astype(np.int32); bay = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[PY % 4, PX % 4] / 16
def voile(k, c, f, z=np.s_[:, :]): n = np.floor(np.clip(k, 0, 1) * 5 + bay[z] * .98) / 5; a[z] += ((np.array(c) - a[z]) * (n * f).astype(int)[..., None]) >> 8
a = (a * np.array([260, 247, 230])) >> 8; u = PX * .72 + PY * .69
voile(np.clip(np.sin(u / 60) * .6 + np.sin(u / 23 + 1.3) * .4, 0, 1) * np.clip(1.05 - (PX + PY * .8) / 900, 0, 1), (255, 222, 140), 54); voile(np.clip((PX + PY * .5 - 700) / 760, 0, 1), (96, 40, 92), 58)
for x, y, f in LUEURS:
    r = int(12 + f * 12); x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r + 1), max(0, int(y) - r), min(H, int(y) + r + 1)
    if x1 > x0 and y1 > y0: z = np.s_[y0:y1, x0:x1]; voile(np.clip(1 - np.hypot(PX[z] - x, (PY[z] - y) * 1.15) / r, 0, 1) ** 1.4 * min(1, .4 + f * .22), (255, 150, 56), 92, z)
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); img.save(f'{SORTIE}/marche-fondebraise-x1.png'); img.resize((W * 2, H * 2), Image.NEAREST).save(f'{SORTIE}/marche-fondebraise.png')
def pct(a, b, c, e): a, b, c, e = max(0, a), max(0, b), min(W, c), min(H, e); return [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((e - b) / H * 100, 1)]
json.dump({k: pct(*z) for k, z in ZONES.items()}, open(f'{SORTIE}/zones-marche.json', 'w'), indent=1); print(len(OBJ), 'objets')
