# La Rue des Forges de Fondebraise vue de près : trois forges ouvertes, la descente de la carrière, le canal et ses machines.
# Usage : python3 rue_des_forges.py DOSSIER_SORTIE   -> rue-des-forges.png (x2), -x1.png et zones-rue-des-forges.json (en %)
# Version animée : python3 animer.py rue_des_forges DOSSIER_SORTIE
from gros_plan import *

S = GrosPlan('rue-des-forges'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 1), bruit(26, 2), bruit(8, 3); grain = alea(PX, PY, 1)

# ---------------- sol : gros pavés tachés de suie ----------------
lig = PY // 9; dec = PX + (alea(lig, 0, 3) * 15).astype(int); col = dec // 15; u, v = dec % 15, PY % 9
peindre(np.ones((H, W), bool), tons('dalle', np.clip(.56 + (alea(lig, col, 4) - .5) * .22 + (n1 - .5) * .20 + ((v == 0) | (u == 0)) * .05 - ((v == 8) | (u == 14)) * .18 + (grain - .5) * .05, 0, .99)))
S.assombrir((n2 * .6 + n3 * .4 + (grain - .5) * .15 > .60), .16, (40, 26, 40)); S.assombrir(PY < 232 + n3 * 14, .22, (44, 26, 40))
rails = courbe([(806, 190), (800, 232), (752, 262), (640, 268), (480, 270), (300, 272), (120, 274), (-20, 276)]); d, pos = distance(rails)      # voie de la carrière, jusqu'à la Grande Place
peindre(d < 13, tons('terre', .42 + (n3 - .5) * .3)); peindre((d < 11.5) & (pos % 11 < 5), tons('bois', .42 + (alea(pos // 11, d // 3, 3) - .5) * .3)); peindre((d < 11.5) & (pos % 11 >= 5) & (pos % 11 < 6), R['bois'][0]); m = np.abs(d - 7) < 1.6; peindre(m, R[FER][2]); peindre(m & (np.abs(d - 7) < .7), R[FER][5])
CAN = 458                                                  # canal : il fait tourner la roue et refroidit le fer
m = (PY >= CAN - 9) & (PY <= CAN + 19); l = PX // 17; peindre(m, tons('basalte', np.clip(.66 + (alea(l, PY // 30, 2) - .5) * .24 - (PX % 17 == 16) * .2 + (PY == CAN - 9) * .2, 0, .99))); m = (PY >= CAN - 3) & (PY <= CAN + 13); fl = (PX + P * 48) % 48
peindre(m, tons('bain', np.clip(.40 + np.sin(fl / 48 * 12.566 + PY * .9) * .12 + (alea(((PX + int(P * 48)) % 960) // 6, PY, 3) > .86) * .30 - (PY < CAN + 1) * .22, 0, .99))); peindre(PY == CAN + 20, R['basalte'][0])
for x0, x1 in ((452, 528), (890, 950)): m = (PX >= x0) & (PX <= x1) & (PY >= CAN - 14) & (PY <= CAN + 22); peindre(m, tons('sable', np.clip(.70 + (alea(PX // 13, PY // 9, 4) - .5) * .2 - ((PX - x0) % 13 == 12) * .2, 0, .99))); peindre(m & ((PY < CAN - 11) | (PY > CAN + 18)), R['sable'][5]); peindre((PX >= x0) & (PX <= x1) & (PY > CAN + 22) & (PY < CAN + 26), R['basalte'][1])      # ponts de pierre
for i in range(300): x, y = int(alea(i, 1, 9) * W), 226 + int(alea(i, 2, 9) * 310); (abs(y - CAN - 5) > 17) and peindre((PY == y) & (np.abs(PX - x) <= i % 2), (R['basalte'][1], R['chaume'][4], R['basalte'][2], R['cuivre'][3])[i % 4])      # escarbilles et copeaux

# ---------------- fond : la falaise, sa galerie, les maisons entre les forges ----------------
def falaise():
    t = Toile(330, 236, 0, 222); cr = -190 + 16 * np.sin(t.X / 34.) + 9 * np.sin(t.X / 11. + 1); bo = 8 + 5 * np.sin(t.Y / 13.) + (t.Y < -120) * 7; m = (t.X >= bo) & (t.Y <= 0) & (t.Y >= -222); st = np.floor((t.Y + 6 * np.sin(t.X / 23.) + t.X * .10) / 19); fr = np.mod((t.Y + 6 * np.sin(t.X / 23.) + t.X * .10) / 19, 1); lon = 31 + alea(st, 5, 3) * 44; fis = (np.abs(np.mod(t.X + 9 * np.sin(t.Y / 17.) + alea(st, 2, 3) * 90, lon) - 18) < 1.2) & (fr > alea(st, t.X // 60, 7) * .7)
    t.peindre(m, tons('roc', np.clip(.60 + (alea(st, 1, 3) - .5) * .24 - fr * .22 + (alea(t.X // 7, t.Y // 4, 4) - .5) * .13 - fis * .22 - (fr > .93) * .16 - np.clip((t.Y + 30) / 30, 0, 1) * .12, 0, .99))); t.peindre(m & (fr < .09), R['roc'][5]); t.ombrer(m & (t.X < bo + 6), .1)
    gx = 76; q = (np.abs(t.X - gx) < 30) & (t.Y <= 0) & (t.Y > -66 + ((t.X - gx) / 30.) ** 2 * 14); t.peindre(q, tons(rampe('0e0a12 1c141e 33222a 54362f'), np.clip(.05 + (t.Y + 66) / 66 * .8, 0, .99)))             # galerie étayée
    for x in (gx - 35, gx + 29): bois_tex(t, t.boite(x, -62, x + 6, 0), 'bois', x, 4, True, .5); t.rect(x - 1, -3, x + 7, 0, R['basalte'][3])
    bois_tex(t, t.boite(gx - 40, -72, gx + 40, -63), 'bois', 3, 5, False, .6); t.ligne(gx - 28, -50, gx - 14, -63, R['bois'][3], 3); t.ligne(gx + 28, -50, gx + 14, -63, R['bois'][2], 3); lanterne_a(t, gx, -62, 2, 'cuivre'); t.lueurs.append((gx, -52, 1.6))
    for i, (x, y, r) in enumerate(((150, 0, 15), (172, 3, 11), (134, 3, 8), (36, 2, 8), (190, 0, 13))): t.coller(rocher(r * 2, i), x, y)
    for i, (x, y) in enumerate(((40, -128), (120, -106), (160, -148), (96, -166), (176, -92))): t.coller(buisson(5, 'olivier', i), x, y)
    t.rect(126, -96, 128, -18, R['bois'][3]); t.rect(138, -96, 140, -18, R['bois'][2]); [t.rect(126, y, 140, y + 1, R['bois'][4]) for y in range(-92, -18, 8)]; t.rect(108, -98, 196, -94, R['bois'][4]); t.rect(108, -93, 196, -92, ENCRE); [t.ligne(x, -92, x - 8, -80, R['bois'][2], 2) for x in (116, 192)]     # échafaudage, carriers qui taillent la roche
    for x, robe, dq, v in ((158, 'd8a050', 0, 1), (178, 'e8d0a0', .5, -1)):
        frappeur(t, x, -99, robe, '432a26', 1, dq, v)
    etincelles(t, 168, -118, cycle(2, .1), 5, 6, .5)
    return t
fond = Toile(W, 214, 0, 200); mur_ardance(fond, fond.boite(0, -200, 740, 0), 'terracotta', 6); fond.ombrer(fond.boite(0, -200, 740, 0), .20)
for i, x in enumerate(range(10, 700, 34)): baie(fond, x, -186, 13, 24, alea(i, 3) > .45, 'sable')
fond.rect(0, -148, 740, -146, R['sable'][4]); poser(fond, 0, 200, base=0); poser(falaise(), 716, 214, base=1)
poser(atelier(222, 'rouge', 'gres', 3, 'grande', 'marteau'), 122, 224, 'grande-forge', base=224); poser(atelier(222, 'sombre', 'terracotta', 1, 'lames', 'lame'), 357, 222, 'lames', base=222); poser(atelier(222, 'rouge', 'sable', 2, 'fonte', 'creuset'), 592, 224, 'fonderie', base=224)
poser(wagonnet_a(), 772, 258, 'wagonnets', (8, 24)); u = personne('7a5a4a', '432a26', 1, 'q', bras='avant', coiffe='calot', tissu='8a7a80', pas=3); poser(u, 802, 252, 'wagonnets', (3, 20)); S.pris += [(772, 258), (802, 252)]; S.zones['wagonnets'] = (746, 138, 836, 262)

# ---------------- milieu : les machines au bord du canal ----------------
poser(martinet(), 130, 440, 'martinet', (14, 40)); poser(bassin_trempe(), 276, 438, 'trempe', (14, 24)); poser(meule_affutage(), 392, 438, 'remouleur', (6, 28))
poser(etal(138, 0, 6, g_armes, personne('8a4a2c', '2e1c26', 1, bras='leve', tablier='543330', barbe=True, dec=.6), fond='3a2a3a', pendus=p_armes), 618, 438, 'armurier', (30, 58)); poser(marechal(), 800, 440, 'marechal', (12, 40))
def porteur_eau():
    t = Toile(70, 70, 34, 60); t.coller(personne('4a7a80', '2e1c26', 2, 'f', coiffe='paille', tissu='2f7f88', bras='hanche'), 0, 0); t.rect(-22, -27, 22, -26, R['bois'][4])
    for x in (-21, 21): t.ligne(x, -26, x, -14, R[FER][2], 1); t.rect(x - 5, -14, x + 5, -4, R['bois'][3]); t.rect(x - 5, -14, x - 3, -4, R['bois'][4]); t.rect(x - 5, -11, x + 5, -11, R[FER][4]); t.rect(x - 4, -15, x + 4, -14, R['bain'][4])
    return t.contour()
def barre():
    t = Toile(130, 60, 65, 50); [t.coller(personne(c, h, p, 'q', bras='avant', tablier='543330', pas=3, dec=k), x, 0) for x, c, h, p, k in ((-40, PEAUX[2], '2e1c26', 2, .1), (34, PEAUX[0], 'b5502a', 0, .6))]
    t.rect(-58, -19, 56, -16, R[FER][3]); t.rect(-58, -19, 56, -19, R[FER][5]); t.rect(-58, -15, 56, -15, ENCRE); return t.contour()
poser(porteur_eau(), 414, 368, 'porteur-eau', (14, 26)); poser(barre(), 278, 384, ombre=(4, 20)); S.pris += [(400, 368), (428, 368), (240, 384), (312, 384)]
# ---------------- devant ----------------
poser(lingots(), 66, 524, 'lingots', (6, 18)); poser(wagonnet_a('roc'), 26, 512, ombre=(8, 24)); poser(pause(), 208, 528, 'pause', (12, 16)); poser(rouge_apprentis(), 356, 520, 'apprentis', (6, 26))
poser(charbonnier_sol(), 610, 526, 'charbon', (8, 16)); poser(ane(), 702, 522, 'charbon', (10, 36)); poser(cloches(), 850, 528, 'cloches', (4, 50))
gens(658, 528, '4a3a38', '2e1c26', 1, 'q', coiffe='calot', tissu='8a7a80', bras='avant', tablier='8a6a5a'); gens(766, 526, '5a7a4a', 'a09590', 0, 'p', tablier='6e4734', bras='avant', barbe=True); gens(934, 524, '9c3430', '5a392e', 1, 'q', True, chale='e8c070')
def petit(f, x, y, w=50, h=64): t = Toile(w, h, None, h - 10); f(t); poser(t.contour(), x, y, ombre=(4, 14)); S.pris.append((x, y))
petit(lambda t: (tonneau(t, -12, 0), tonneau(t, 0, 1)), 234, 236); petit(lambda t: (sac(t, -8, 0, 15, 17, None, 'brune'), charbons(t, -8, -17, 12, 1, 9), sac(t, 8, 1, 15, 15, None, 'lin', 2), charbons(t, 8, -14, 12, 2, 9)), 474, 236)
petit(lambda t: (t.rect(-15, -22, -13, 0, R['bois'][2]), t.rect(13, -22, 15, 0, R['bois'][1]), t.rect(-16, -24, 16, -22, R['bois'][4]), [lame(t, -9 + i * 6, 0, 30 + i % 2 * 3) for i in range(4)]), 700, 240)
petit(lambda t: (t.rect(-1, -40, 1, 0, R['bois'][3]), t.rect(-18, -40, 12, -31, R['bois'][4]), t.rect(-18, -40, 12, -40, R['bois'][5]), t.ligne(-18, -40, -23, -36, R['bois'][4], 2), t.ligne(-18, -31, -23, -35, R['bois'][3], 2), t.rect(-12, -36, 6, -35, ENCRE)), 40, 322)                   # poteau indicateur
S.zones['grande-place'] = (0, 236, 66, 326)

# ---------------- la rue vit ----------------
def soldat(x, y, *a, nom=None, **k): poser(soldat_a(*a, dec=float(alea(x, y, 2)), **k), x, y, nom, (3, 28)); S.pris.append((x, y))
for i in range(5): soldat(480 + i * 27, 312, 'p', 'enseigne' if i == 4 else 'lance', cheveux=('5a392e', '2e1c26', 'b5502a', '432a26', '7a4a34')[i], peau=i, pas=2 + i % 2, femme=i == 1, nom='soldats')      # la troupe vient chercher ses armes
soldat(735, 236, 'f', cheveux='2e1c26', peau=2); soldat(862, 240, 'f', cheveux='7a4a34', peau=0); soldat(676, 244, 'p', 'officier', cheveux='a09590', peau=0, bras='avant', objet='livre'); soldat(152, 250, 'd', 'repos', peau=3)
gens(84, 248, '9c3430', 'c8501e', 0, 'd'); gens(62, 246, 'd8a050', '432a26', 1, 'd', enfant=True); gens(330, 246, '4a7a80', '2e1c26', 2, 'd', True, nattes=True); gens(352, 249, 'e8d0a0', '5a392e', 0, 'd'); gens(562, 247, '5a4a6a', 'a09590', 0, 'd', coiffe='paille', tissu='a8442c')
soldat(560, 447, 'd', 'repos'); soldat(586, 449, 'd', 'repos', cheveux='b5502a', peau=0, femme=True); gens(666, 447, '4a7a80', 'b5502a', 0, 'q', bras='avant'); gens(476, 450, PEAUX[1], '432a26', 1, 'p', tablier='543330', objet='sac', pas=3); gens(504, 474, 'a8442c', '7a4a34', 0, 'q', True, objet='panier')
gens(428, 316, PEAUX[3], '2e1c26', 3, 'q', tablier='543330', objet='sac', pas=3); gens(274, 306, 'c8a060', '7a4a34', 0, 'p', enfant=True, tablier='543330', objet='jarre'); gens(442, 520, 'f0e0c0', '5a392e', 1, 'q', enfant=True, objet='epee', bras='leve')
S.foule(20, [(80, 730, 296, 326), (740, 940, 280, 350), (470, 540, 340, 440), (420, 560, 494, 530)], 7, lambda x, y: not (x > 745 and y > 335), 26)
poser(grand_chien('5a4a48'), 330, 336, ombre=(3, 14)); [poser(pigeon(i, 1 if i % 2 else -1), x, y) for i, (x, y) in enumerate(((706, 372), (722, 378), (900, 330), (884, 336)))]
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', (238, 216, 208), 40, 66, 128)
