# La Grande Place de Fondebraise vue de près : le Reliquaire des Cinq et ses cinq feux, au milieu des maisons, un jour de garnison.
# 1120 x 630 pixels dessinés (plus vaste que les autres quartiers), agrandis x2.
# Usage : python3 grande_place.py DOSSIER_SORTIE   -> grande-place.png (x2), -x1.png et zones-grande-place.json (en %)
# Version animée : python3 animer.py grande_place DOSSIER_SORTIE
from gros_plan import *
from place_ardance import *

S = GrosPlan('grande-place'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 1), bruit(26, 2), bruit(8, 3); grain = alea(PX, PY, 1)
CX, CY, EC, RQ = 560, 468, 2.9, 318                        # centre du grand cercle de pavés, écrasement, pied du Reliquaire
def soldat(x, y, *a, nom=None, **k): poser(soldat_a(*a, dec=float(alea(x, y, 2)), **k), x, y, nom, (3, 28)); S.pris.append((x, y))

# ---------------- sol : dalles, cercles de basalte, rayons de cuivre ----------------
lig = PY // 10; dec = PX + (alea(lig, 0, 3) * 17).astype(int); col = dec // 17; u, v = dec % 17, PY % 10
peindre(np.ones((H, W), bool), tons('dalle', np.clip(.58 + (alea(lig, col, 4) - .5) * .20 + (n1 - .5) * .18 + ((v == 0) | (u == 0)) * .05 - ((v == 9) | (u == 16)) * .17 + (grain - .5) * .05, 0, .99)))
dx, dy = PX - CX, (PY - CY) * EC; ray = np.hypot(dx, dy); an = np.arctan2(dy, dx); rg = (ray // 21).astype(int); nb = np.maximum(10, rg * 6); sc = (an / 6.2832 + .5) * nb; sg = sc.astype(int); jo = (ray % 21 < 1.8) | ((sc - sg) * 6.2832 * np.maximum(ray, 1) / nb < 1.5)
peindre(ray < 440, tons('dalle', np.clip(.76 + (alea(sg, rg, 3) - .5) * .20 + (n1 - .5) * .12 - jo * .17 + (grain - .5) * .04, 0, .99)))
for r0, r1 in ((419, 440), (252, 268), (105, 118)): peindre((ray >= r0) & (ray < r1), tons('basalte', np.clip(.62 + (alea(sg, rg, 5) - .5) * .28 - jo * .16, 0, .99))); peindre((ray >= r1 - 1.6) & (ray < r1), R['basalte'][5])
for a in (13, 47, 90, 133, 167):                            # cinq rayons, du seuil du Reliquaire au bord du cercle
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a)); X, Y = PX - CX, (PY - 340) * EC; lo = X * ux + Y * uy; la = np.abs(X * uy - Y * ux); m = (lo > 40) & (ray < 419) & (la < 6)
    peindre(m & (la >= 4), R['basalte'][1]); ecl = np.exp(-((lo / 440 - P * 1.6 + .3) * 9) ** 2); peindre(m & (la < 4), tons('cuivre', np.clip(.62 + (alea(lo // 14, a, 8) - .5) * .22 - (lo % 14 < 1.2) * .3 + (la < 1.5) * .12 + ecl * .3, 0, .99)))      # un reflet court du seuil vers le bord
FO = ((272, 478), (848, 478))
for bx, by in FO: m = np.hypot(PX - bx, (PY - by + 6) * 2.6) < 74; S.assombrir(m & (n2 + (grain - .5) * .2 > .5), .2, (70, 90, 110))
for i in range(300): x, y = int(alea(i, 1, 9) * W), 322 + int(alea(i, 2, 9) * 306); peindre((PY == y) & (np.abs(PX - x) <= i % 2), (R['chaume'][4], FLEURS[i % 5], R['chaume'][5])[i % 3])

# ---------------- la ville tout autour : trois rangs de maisons, jusqu'en haut de l'image ----------------
peindre(PY < 262, tons('dalle', np.clip(.30 + (n2 - .5) * .2, 0, .99)))
TE = ('gres', 'chaux', 'terracotta', 'sable', 'terracotta', 'gres', 'chaux'); TO = ('rouge', 'pignon', None, 'rouge', 'sombre', 'pignon', 'rouge', None)
for rang, (y, loin, dec_x, h0) in enumerate(((86, .34, -14, 70), (150, .20, 6, 84), (214, .06, -26, 92))):
    x = dec_x; i = rang * 5
    while x < W + 30:
        w = 58 + int(alea(i, rang, 3) * 34); h = h0 + int(alea(i, rang, 4) * 26); poser(facade_fond(w, h, TE[(i * 3 + rang) % 7], i + rang, TO[(i * 5 + rang) % 8], loin), x + w // 2, y, base=-20 + rang * 2)
        if i % 3 == 1: poser(cypres(44, i), x + w + 2, y + 3, base=-19 + rang * 2)
        x += w + (5 if i % 3 != 1 else 12); i += 1
# les deux ruelles, de chaque côté du Reliquaire
for x0, x1 in ((196, 246), (872, 952)): m = (PX >= x0) & (PX <= x1) & (PY > 214) & (PY < 330); peindre(m, tons('dalle', np.clip(.52 + (alea((PX + PY // 7 % 2 * 6) // 13, PY // 7, 3) - .5) * .16 - (PY % 7 == 6) * .1, 0, .99)))
thermes = Toile(110, 200, None, 180); mur_ardance(thermes, thermes.boite(-40, -96, 40, 0), 'chaux', 4); [baie(thermes, x, -64, 13, 26, True, 'sable') for x in (-29, -7, 15)]; t = thermes; t.rect(-42, -98, 42, -95, R['bain'][3]); t.rect(-42, -98, 42, -98, R['bain'][5]); dome(t, 0, -98, 28, 'bain', .9); poser(t.contour(), 218, 252, 'thermes', base=-3)
f = forge(1, 68); poser(f, 924, 262, 'forges', base=-3); poser(cypres(40, 2), 957, 268, base=-2)

# les grandes maisons du bord de la place
poser(auberge_pelerins(), 96, 296, 'auberge', base=2); poser(maison_place(158, 'chaux', 4, 178), 1046, 300, base=2)
for x in (1019, 1072): t = Toile(40, 90, None, 10); etendard(t, -9, 0, 58, 18); poser(t.contour(), x, 131, base=3)
poser(maison_place(118, 'sable', 3, 150), -22, 452, base=452, ombre=(20, 60)); poser(maison_place(118, 'terracotta', 5, 150), 1142, 446, base=446)
poser(grand_reliquaire(), CX, RQ, 'reliquaire', base=300)

# terrasse de l'auberge : des soldats au repos parmi les voyageurs
poser(tablee(0, (('6a7a4a', '5a392e', 0), ('d8a050', '2e1c26', 2))), 78, 326, 'auberge', (6, 26)); t = tablee(1, (('4a7a80', 'a09590', 0), ('a8442c', 'b5502a', 1))); poser(t, 170, 330, 'auberge', (6, 26)); S.pris += [(58, 326), (98, 326), (150, 330), (190, 330)]
poser(personne('f0e0c0', '432a26', 1, 'd', bras='hanche', tablier='9c3430'), 122, 318, ombre=(3, 20)); S.pris.append((122, 318))
soldat(66, 356, 'p', 'repos', cheveux='b5502a', nom='permission'); soldat(90, 358, 'q', 'repos', bras='avant', femme=True, nom='permission'); soldat(112, 352, 'f', 'repos', peau=3, bras='hanche', nom='permission')

# ---------------- la place ----------------
poser(grande_statue(), CX, CY + 30, 'statue', (10, 90)); S.pris += [(CX + k, CY + 26) for k in (-34, 0, 34)]
for i, (x, y) in enumerate(FO): poser(fontaine_place(i * 5), x, y, ('fontaines', 'fontaine-est')[i], (20, 34)); S.pris += [(x + k, y + j) for k in (-44, -22, 0, 22, 44) for j in (-8, 0)]
for i, (x, y) in enumerate(((330, 352), (790, 352), (146, 500), (974, 500), (392, 580), (728, 580))):
    f = Toile(34, 90, None, 78); f.rect(-1, -50, 1, 0, R['basalte'][2]); f.rect(-1, -50, -1, 0, R['basalte'][4]); f.rect(-4, -3, 4, 0, R['basalte'][3]); f.rect(-6, -55, 6, -51, R['cuivre'][3]); f.rect(-6, -55, 6, -55, R['cuivre'][5]); flamme(f, 0, -56, 5, 13, i); f.lueurs.append((0, -60, 2.0)); poser(f.contour(), x, y, ombre=(4, 50)); S.pris.append((x, y))
# la garde du Reliquaire : deux au pied de l'escalier, deux en haut, quatre sur la terrasse
for i, x in enumerate((444, 676)): soldat(x, 350, 'f', cheveux=CHEV[i], peau=i, nom='gardes')
for i, x in enumerate((516, 604)): soldat(x, 291 + 10, 'f', cheveux=CHEV[i + 2], peau=2 - i, nom='gardes')
for i, x in enumerate((268, 392, 728, 852)): poser(soldat_a('f', dec=i / 4, cheveux=CHEV[i], peau=i % 4), x, 296, base=301)
# la relève : une colonne qui traverse la place, son officière à cheval
poser(patrouille(6, .1, 27), 300, 414, 'releve', (4, 34)); S.pris += [(300 + 27 * i, 414 + j) for i in range(6) for j in (-10, 6)]
poser(cavalier(1), 236, 392, 'officiere', (12, 50)); S.pris += [(236 + k, 392 + j) for k in (-34, -12, 12, 34, 50) for j in (-8, 8)]
# une seconde ronde, à l'est
poser(patrouille(3, .4, 27, -1), 884, 404, 'ronde', (4, 34)); S.pris += [(884 + 27 * i, 404) for i in range(3)]
for x, y, vv, p in ((206, 520, 'p', 1), (918, 516, 'q', 3)): soldat(x, y, vv, peau=p)

poser(cadet(), 478, 384, 'tobie', (3, 20)); poser(capuche(), 654, 388, 'etranger', (4, 20)); S.pris += [(478, 384), (654, 388), (644, 408), (668, 408), (488, 404), (466, 404)]
# le guide et ses pèlerins
gens(420, 508, '7a3a3a', 'a09590', 0, 'p', bras='leve', barbe=True, chale='f0d8a0')
for i, (x, y, r, c, vue) in enumerate(((456, 512, '6a7a4a', '5a392e', 'd'), (478, 520, 'd8a050', '2e1c26', 'd'), (444, 530, '4a7a80', '7a4a34', 'd'), (468, 540, 'a8442c', 'b5502a', 'd'), (492, 534, 'e8d0a0', '432a26', 'd'))): gens(x, y, r, c, i % 4, vue, i % 2 == 0, coiffe=(None, 'paille', None, 'foulard', None)[i], tissu='b8323a', enfant=i == 3, nattes=i == 2)
S.zones['pelerins'] = (406, 460, 508, 544)
poser(peintre(), 692, 540, 'peintre', (12, 24)); S.pris += [(676, 540), (706, 540)]
poser(panneau(), 1032, 372, 'annonces', (6, 40)); S.pris += [(1014, 372), (1050, 372)]; gens(1022, 392, '5a4a6a', 'a09590', 0, 'd', bras='hanche'); gens(1046, 394, 'c8703a', '2e1c26', 2, 'd', True); soldat(1000, 374, 'f', cheveux='5a392e', nom='annonces')
# ---------------- devant ----------------
poser(chariot(), 74, 582, 'chariot', (10, 50)); h = cheval('c8a078', '7a4a34'); h.a = h.a[:, ::-1].copy(); poser(h, 190, 580, 'chariot', (12, 40)); gens(246, 580, '9c3430', '432a26', 1, 'q', bras='avant'); soldat(268, 578, 'q', 'repos', bras='avant', objet='livre', nom='chariot')
poser(musiciens(), 640, 598, 'musiciens', (8, 22)); S.pris += [(618, 598), (658, 598)]
poser(banc_pigeons(), 816, 572, 'pigeons', (10, 24)); S.pris += [(808, 572), (832, 572)]
for i, (x, y) in enumerate(((780, 580), (794, 587), (812, 586), (832, 588), (768, 588), (848, 582), (754, 580))): poser(pigeon(i, 1 if i % 2 else -1), x, y, 'pigeons')
poser(etal(124, 0, 3, g_fruits, personne('8a4a2c', '5a392e', 1, bras='leve', tablier='f4ecd8', coiffe='paille', tissu='c8402c'), 'caisses', pendus=p_regimes), 1050, 584, 'marche', (20, 50))
poser(poteau(1), 962, 582, 'marche', (3, 40)); poser(poteau(1), 906, 340, 'forges', (3, 30))
for x, y, r in ((532, 590, 'b8323a'), (562, 598, '2f7f88')): gens(x, y, r, '5a392e' if x < 550 else 'b5502a', 0, 'p' if x < 550 else 'q', enfant=True, bras='leve', pas=3)
S.zones['ville'] = (490, 566, 596, 630)
for x, w, g in ((-6, 330, 0), (776, 350, 4)): t = toits_devant(w, g); t.fumees = []; poser(t, x, 632, base=900)      # les toits de l'autre côté de la place
S.foule(24, [(330, 800, 372, 450), (60, 220, 384, 470), (930, 1070, 420, 480), (740, 860, 376, 450), (300, 390, 480, 560), (740, 940, 510, 560), (510, 640, 520, 552)], 5, lambda x, y: not (500 < x < 620 and y < 518) and not (460 < x < 510 and y < 420), 28)
poser(grand_chien('b8804a'), 352, 462, ombre=(3, 14))
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', (262, 248, 230), 58, 52, 96)
