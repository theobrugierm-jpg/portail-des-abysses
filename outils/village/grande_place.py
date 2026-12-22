# La Grande Place de Fondebraise vue de près : le Reliquaire des Cinq, les cinq rayons de cuivre, la statue du maître.
# Usage : python3 grande_place.py DOSSIER_SORTIE   -> grande-place.png (x2), -x1.png et zones-grande-place.json (en %)
# Version animée : python3 animer.py grande_place DOSSIER_SORTIE
from gros_plan import *
from place_ardance import *

S = GrosPlan('grande-place'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 1), bruit(26, 2), bruit(8, 3); grain = alea(PX, PY, 1)
CX, CY = 480, 392                                          # centre du grand cercle de pavés

# ---------------- sol : dalles, cercles de basalte, rayons de cuivre ----------------
lig = PY // 10; dec = PX + (alea(lig, 0, 3) * 17).astype(int); col = dec // 17; u, v = dec % 17, PY % 10
peindre(np.ones((H, W), bool), tons('dalle', np.clip(.58 + (alea(lig, col, 4) - .5) * .20 + (n1 - .5) * .18 + ((v == 0) | (u == 0)) * .05 - ((v == 9) | (u == 16)) * .17 + (grain - .5) * .05, 0, .99)))
dx, dy = PX - CX, (PY - CY) * 2.72; ray = np.hypot(dx, dy); an = np.arctan2(dy, dx); rg = (ray // 21).astype(int); nb = np.maximum(10, rg * 6); sc = (an / 6.2832 + .5) * nb; sg = sc.astype(int); jo = (ray % 21 < 1.8) | ((sc - sg) * 6.2832 * np.maximum(ray, 1) / nb < 1.5)
peindre(ray < 398, tons('dalle', np.clip(.76 + (alea(sg, rg, 3) - .5) * .20 + (n1 - .5) * .12 - jo * .17 + (grain - .5) * .04, 0, .99)))
for r0, r1 in ((377, 398), (231, 246), (105, 118)): peindre((ray >= r0) & (ray < r1), tons('basalte', np.clip(.62 + (alea(sg, rg, 5) - .5) * .28 - jo * .16, 0, .99))); peindre((ray >= r1 - 1.6) & (ray < r1), R['basalte'][5])
for a in (13, 47, 90, 133, 167):                            # cinq rayons, du seuil du Reliquaire au bord du cercle
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a)); X, Y = PX - CX, (PY - 268) * 2.72; lo = X * ux + Y * uy; la = np.abs(X * uy - Y * ux); m = (lo > 40) & (ray < 377) & (la < 6)
    peindre(m & (la >= 4), R['basalte'][1]); ecl = np.exp(-((lo / 420 - P * 1.6 + .3) * 9) ** 2); peindre(m & (la < 4), tons('cuivre', np.clip(.62 + (alea(lo // 14, a, 8) - .5) * .22 - (lo % 14 < 1.2) * .3 + (la < 1.5) * .12 + ecl * .3, 0, .99)))      # un reflet court du seuil vers le bord
for bx in (222, 738): m = np.hypot(PX - bx, (PY - 408) * 2.6) < 74; S.assombrir(m & (n2 + (grain - .5) * .2 > .5), .2, (70, 90, 110))
for i in range(260): x, y = int(alea(i, 1, 9) * W), 262 + int(alea(i, 2, 9) * 276); peindre((PY == y) & (np.abs(PX - x) <= i % 2), (R['chaume'][4], FLEURS[i % 5], R['chaume'][5])[i % 3])

# ---------------- fond ----------------
def falaise():
    t = Toile(W, 210, 0, 200); st = np.floor((t.Y + 7 * np.sin(t.X / 60.) + 4 * np.sin(t.X / 19.)) / 17); fr = np.mod((t.Y + 7 * np.sin(t.X / 60.) + 4 * np.sin(t.X / 19.)) / 17, 1); cot = np.sin(t.X / 13. + np.sin(t.X / 31.) * 2 + st * 1.7) * .55 + (np.mod(t.X + st * 23, 61) < 2) * -1.2
    t.peindre(t.Y <= 0, tons('roc', np.clip(.62 + cot * .13 + (alea(st, t.X // 40, 3) - .5) * .16 - fr * .14 + (alea(t.X // 6, t.Y // 4, 4) - .5) * .12, 0, .99))); t.ombrer(t.Y <= 0, .10, (120, 60, 80)); return t
poser(falaise(), 0, 200, base=-5)
thermes = Toile(90, 200, None, 180); mur_ardance(thermes, thermes.boite(-36, -92, 36, 0), 'chaux', 4); [baie(thermes, x, -60, 12, 24, True, 'sable') for x in (-26, -6, 14)]; dome(thermes, 0, -92, 26, 'bain', .9); poser(thermes.contour(), 214, 196, 'thermes', base=-3)
poser(cypres(70, 3), 238, 226, base=0); poser(cypres(58, 5), 720, 226, base=0)
rue = Toile(110, 230, None, 210); m = rue.boite(-44, -150, 44, 0); rue.peindre(m & (rue.Y > -58), tons('dalle', np.clip(.52 + (alea((rue.X + rue.Y // 7 % 2 * 6) // 13, rue.Y // 7, 3) - .5) * .16 - (rue.Y % 7 == 6) * .1, 0, .99))); [rue.coller(o, x, y) for o, x, y in ((maison_a(46, 1, 'rouge', 'gres', 3), -24, -56), (cypres(34, 2), 36, -52))]; rue.coller(forge(1, 62), 6, -54); rue.lueurs.append((4, -66, 2.4)); poser(rue, 772, 236, 'forges', base=-2)
poser(auberge_pelerins(), 92, 234, 'auberge', base=2); poser(maison_place(150, 'chaux', 4, 168), 886, 240, base=2)
poser(grand_reliquaire(), 480, 250, 'reliquaire', base=250 - 20)
for i, (x, y) in enumerate(((36, 254), (122, 258))): poser(tablee(i, ((('6a7a4a', '5a392e', 0), ('d8a050', '2e1c26', 2)), (('4a7a80', 'a09590', 0), ('a8442c', 'b5502a', 1)))[i]), x, y, 'auberge', (6, 26)); S.pris += [(x - 20, y), (x + 20, y)]
poser(personne('f0e0c0', '432a26', 1, 'd', bras='hanche', tablier='9c3430'), 82, 250, ombre=(3, 20)); S.pris.append((82, 250))

# ---------------- la place ----------------
poser(grande_statue(), CX, CY + 22, 'statue', (10, 90)); S.pris += [(CX + k, CY + 18) for k in (-34, 0, 34)]
for x, g in ((222, 0), (738, 5)): poser(fontaine_place(g), x, 414, 'fontaines' if x < 480 else 'fontaine-est', (20, 34)); S.pris += [(x + k, 414 + j) for k in (-44, -22, 0, 22, 44) for j in (-8, 0)]
for i, (x, y) in enumerate(((262, 288), (698, 288), (112, 440), (848, 440), (330, 506), (630, 506))):
    f = Toile(34, 90, None, 78); f.rect(-1, -50, 1, 0, R['basalte'][2]); f.rect(-1, -50, -1, 0, R['basalte'][4]); f.rect(-4, -3, 4, 0, R['basalte'][3]); f.rect(-6, -55, 6, -51, R['cuivre'][3]); f.rect(-6, -55, 6, -55, R['cuivre'][5]); flamme(f, 0, -56, 5, 13, i); f.lueurs.append((0, -60, 2.0)); poser(f.contour(), x, y, ombre=(4, 50)); S.pris.append((x, y))
for x in (378, 582): poser(garde('f'), x, 284, 'gardes' if x < 480 else 'garde-est', (3, 30)); S.pris.append((x, 284))
poser(cadet(), 398, 322, 'tobie', (3, 20)); poser(capuche(), 566, 318, 'etranger', (4, 20)); S.pris += [(398, 322), (566, 318), (556, 338), (578, 338), (408, 342), (386, 342)]
# le guide et ses pèlerins
gens(352, 448, '7a3a3a', 'a09590', 0, 'p', bras='leve', barbe=True, chale='f0d8a0')
for i, (x, y, r, c, vue) in enumerate(((388, 452, '6a7a4a', '5a392e', 'd'), (410, 460, 'd8a050', '2e1c26', 'd'), (376, 470, '4a7a80', '7a4a34', 'd'), (400, 480, 'a8442c', 'b5502a', 'd'), (424, 474, 'e8d0a0', '432a26', 'd'))): gens(x, y, r, c, i % 4, vue, i % 2 == 0, coiffe=(None, 'paille', None, 'foulard', None)[i], tissu='b8323a', enfant=i == 3, nattes=i == 2)
S.zones['pelerins'] = (338, 400, 440, 484)
poser(peintre(), 606, 470, 'peintre', (12, 24)); S.pris += [(590, 470), (620, 470)]
poser(panneau(), 868, 330, 'annonces', (6, 40)); S.pris += [(850, 330), (886, 330)]; gens(862, 350, '5a4a6a', 'a09590', 0, 'd', bras='hanche'); gens(890, 352, 'c8703a', '2e1c26', 2, 'd', True)
# ---------------- devant ----------------
poser(chariot(), 66, 524, 'chariot', (10, 50)); h = cheval('c8a078', '7a4a34'); h.a = h.a[:, ::-1].copy(); poser(h, 182, 522, 'chariot', (12, 40)); gens(236, 526, '9c3430', '432a26', 1, 'q', bras='avant')
poser(musiciens(), 556, 526, 'musiciens', (8, 22)); S.pris += [(534, 526), (574, 526)]
poser(banc_pigeons(), 724, 512, 'pigeons', (10, 24)); S.pris += [(716, 512), (740, 512)]
for i, (x, y) in enumerate(((688, 520), (702, 528), (720, 526), (740, 530), (676, 530), (756, 522), (662, 522))): poser(pigeon(i, 1 if i % 2 else -1), x, y, 'pigeons')
poser(etal(120, 0, 3, g_fruits, personne('8a4a2c', '5a392e', 1, bras='leve', tablier='f4ecd8', coiffe='paille', tissu='c8402c'), 'caisses', pendus=p_regimes), 908, 520, 'marche', (20, 50))
poser(poteau(1), 828, 516, 'marche', (3, 40)); poser(poteau(1), 742, 262, 'forges', (3, 30))
for x, y, r in ((452, 520, 'b8323a'), (482, 526, '2f7f88')): gens(x, y, r, '5a392e' if x < 470 else 'b5502a', 0, 'p' if x < 470 else 'q', enfant=True, bras='leve', pas=3)
S.zones['ville'] = (430, 488, 516, 540)
S.foule(30, [(250, 700, 296, 380), (60, 200, 290, 372), (780, 930, 372, 430), (640, 780, 300, 380), (250, 330, 430, 500), (640, 800, 440, 480), (430, 560, 420, 470)], 5, lambda x, y: not (430 < x < 530 and y < 440), 27)
poser(grand_chien('b8804a'), 300, 344, ombre=(3, 14))
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', (262, 248, 230), 58, 52, 96)
