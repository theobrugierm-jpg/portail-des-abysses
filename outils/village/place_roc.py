# La place de Roc-aux-Cerfs vue de près : le bassin, l'auberge, l'atelier du facteur d'arcs, la cascade qui saute le mur de la terrasse.
# Usage : python3 place_roc.py DOSSIER_SORTIE  -> place-roc.png (x2), -x1.png et zones-place-roc.json (en %)
from acteurs_montagne import *

S = GrosPlan('place-roc'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 1), bruit(26, 2), bruit(8, 3); grain, grain2 = alea(PX, PY, 1), alea(PX // 2, PY // 2, 2)
MX, SOL = 566, 214                                                                         # la chute d'eau, le pied des façades
# ---------------- fond : falaise, grande cascade au loin, terrasse haute ----------------
q = np.floor(np.clip(PY / 90, 0, 1) * 9 + BAYER) / 9; S.sol[:] = (np.array(hexa('86aac4')) * (1 - q[..., None]) + np.array(hexa('fbdcae')) * q[..., None]).astype(np.uint8)
m = PY > 20 + 7 * np.sin(PX / 37.) + 4 * np.sin(PX / 13.); peindre(m, tons('granit', np.clip(falaise(PX, PY, 6, 36) * .86 + .12, 0, .99))); m2 = m & (np.abs(PX - 610 - 2 * np.sin(PY / 13.)) < 11 + PY * .03); ecume(S, m2, PX, PY, 5, .6); v = np.clip((PY - 40) / 70, 0, 1) * .4; S.sol[m] = (S.sol[m] * .78 + np.array((226, 200, 190)) * .22).astype(np.uint8)
for i, x in enumerate(range(300, 760, 17)): (abs(x - 610) > 22) and poser(conifere(30 + i * 7 % 14, i, ('meleze', 'epicea', 'meleze')[i % 3]), x, 30 + i * 5 % 9, base=-40)
T = 108 + 5 * np.sin(PX / 60.); m = (PY > T - 14) & (PY < T + 4); peindre(m, tons('alpage', np.clip(.62 + (n3 - .5) * .3 + (grain2 - .5) * .15, 0, .99)))
for i, (t, x) in enumerate(((chalet(46, volet='rouge', g=5), 432), (chalet(44, toit='tavaillon', base='crepi', volet='bleu', g=2), 512), (mazot(1), 636), (chalet(44, volet='vert', g=7), 668))): poser(t, x, 104, base=-10)
for i, x in enumerate((388, 470, 640, 716)): poser(conifere(44, 20 + i, ('epicea', 'meleze')[i % 2]), x, 108, base=-9)
d, _ = distance(courbe([(612, 98), (600, 102), (574, 104), (566, 112)])); m = (d < 13) & (PY > 92) & (PY < T + 2); peindre(m, tons('granit', .3)); m = (d < 11) & (PY > 92) & (PY < T + 2); peindre(m, tons('eau', np.clip(.5 + alea(glisse(-PX, 7, 14), PY // 2, 9) * .45, 0, .99)))
mur_t = (PY >= T) & (PY < SOL); l = PY // 8; dec = PX + (alea(l, 0, 5) * 19).astype(int); peindre(mur_t, tons('granit', np.clip(.56 + (alea(l, dec // 15, 4) - .5) * .30 + (PY % 8 == 0) * .1 - ((PY % 8 == 7) | (dec % 15 == 14)) * .26 - (PY - T) / 260, 0, .99))); peindre(mur_t & (PY < T + 3 + alea(PX // 2, 1, 3) * 6), tons('alpage', .66 + (grain - .5) * .4)); peindre(mur_t & (n2 + (grain2 - .5) * .3 > .78), tons('alpage', .35 + grain * .3))
# escalier
for i in range(13): y1 = SOL + 6 - i * 8; a, b = 408 + i, 474 - i; m = (PX >= a) & (PX <= b) & (PY >= y1 - 8) & (PY < y1); peindre(m, tons('granit', np.clip(.90 - (PY - y1 + 8 > 3) * .34 - (PX - a) / 300 + (grain2 - .5) * .06, 0, .99)))
for d, x in ((-1, 402), (1, 474)): m = (np.abs(PX - x - 3 - d * (PY - SOL) * .11) < 5) & (PY > T - 8) & (PY < SOL + 8); peindre(m, tons('granit', .72 - (PX - x) * .02 + (alea(PX // 5, PY // 6, 3) - .5) * .2))

# ---------------- sol de la place et ruisseau ----------------
sol = PY >= SOL; l = PY // 13; dec = PX + (alea(l, 0, 3) * 24).astype(int); lar = 19 + (alea(l, 4, 3) * 8).astype(int); col = dec // lar; u, vv = dec % lar, PY % 13
peindre(sol, tons('granit', np.clip(.66 + (alea(l, col, 4) - .5) * .24 + (n1 - .5) * .16 + ((vv == 0) | (u == 0)) * .06 - ((vv == 12) | (u == lar - 1)) * .24 + (grain - .5) * .05, 0, .99))); peindre(sol & ((vv == 12) | (u == lar - 1)) & (n2 > .55), tons('alpage', .4 + grain * .3))
herbe = sol & ((n1 * .5 + n2 * .5 + np.clip(np.hypot((PX - 400) / 480., (PY - 380) / 190.) - .72, 0, 1) * .9) > .74); peindre(herbe, tons('alpage', np.clip(.56 + (n3 - .5) * .3 + (grain2 - .5) * .16, 0, .99)))
RU = courbe([(MX, 200), (MX + 6, 250), (610, 320), (664, 380), (690, 450), (700, 570)]); d, pos = distance(RU); dd = d + (n3 - .5) * 6; peindre(sol & (dd < 33), tons('alpage', .24 + grain2 * .25)); rive = sol & (dd < 28) & (dd >= 21); peindre(rive, tons('granit', np.clip(.62 + (alea(PX // 9, PY // 7, 14) - .5) * .5 - (PY % 7 == 6) * .2, 0, .99))); eau = sol & (dd < 21)
fil = np.floor((d + 40) / 3.4); f = alea(glisse(pos + n3 * 16, 12, 9, alea(fil, 2, 6) * 4), fil, 5); peindre(eau, tons('eau', np.clip(.34 + f * .42 - (d < 10) * .06 + (n3 - .5) * .16, 0, .99))); peindre(eau & (f > .93), hexa('f2fffa')); S.assombrir(eau & (dd > 17), .22, (20, 40, 70))
ch = (np.abs(PX - MX - 1.5 * np.sin(PY / 11.)) < 21 + (PY - T) * .05 + (alea(PX, PY // 6, 8) - .5) * 4) & (PY > T - 8) & (PY < SOL + 8); S.assombrir((np.abs(PX - MX) < 32) & mur_t, .34, (28, 30, 62)); ecume(S, ch, PX, PY, 3, .62); e = (np.hypot((PX - MX) / 38, (PY - SOL - 8) / 11) < 1) & (grain2 + n3 * .6 > .55); peindre(e, tons('cascade', .8 + grain * .19)); S.zones['cascade'] = (532, 98, 602, 232)

# ---------------- façades ----------------
poser(grand_chalet(262, 62, 58, 56, 24, 'lauze', 1, -6, 'chope', garnir=lambda t, a, b: bouclier_mur(t, -52, -32, 10)), 176, SOL, 'auberge', (18, 90), base=SOL)
def atelier_(t, a, b):
    for i in range(6): t.ligne(b - 40 + i * 6, -2, b - 42 + i * 6, -44, R['neuf'][3 + i % 2], 2)
    arc_mur(t, a + 86, -30, 40, 'neuf')
poser(grand_chalet(220, 60, 58, 50, 24, 'tavaillon', 3, 12, 'arc', base='crepi', cerf=True, garnir=atelier_, buches_=0), 806, SOL, 'facteur', (18, 84), base=SOL)

# ---------------- la place ----------------
poser(grand_bassin(), 420, 338, 'bassin', (18, 40)); so = vent(arbre(30, 'sorbier', 5, 30, 1.1), 1.8, .2, 34); poser(so, 306, 306, 'sorbier'); mat = Toile(20, 80, None, 70); mat.rect(-1, -62, 1, 0, R['madrier'][3]); mat.rect(-1, -62, -1, 0, R['madrier'][5]); mat.rect(-2, -65, 2, -62, R['laiton'][4]); poser(mat.contour(), 522, 298); poser(panneau_m(), 346, 246, 'panneau', (6, 40))
poser(etal(124, 3, 1, g_fromages, personne('f4ece0', '5a392e', 1, 'f', tablier='fffaf4', barbe=True, bras='hanche'), fond='32405f', pendus=p_jambons), 96, 416, 'fromages', (30, 60))
def g_miel(t, a, b, y1, y2):
    for i, x in enumerate(range(a + 10, b - 6, 13)): c = R[('or', 'laiton', 'meleze')[i % 3]]; t.rect(x - 4, y1 - 9, x + 4, y1, c[3]); t.rect(x - 4, y1 - 9, x - 3, y1, c[5]); t.rect(x - 4, y1 - 11, x + 4, y1 - 9, R['lin'][5]); t.rect(x - 4, y1 - 9, x + 4, y1 - 9, R['rougeet'][3])
    cageot(t, a + 4, y2, 34, 11, ('7a3a28', '8a4a30', '5a2c20'), 1); cageot(t, a + 44, y2, 30, 11, ('b8323a', 'd8452c', 'c8a03a'), 2); cageot(t, a + 80, y2, 34, 11, ('c89868', 'b07848', 'e0c090'), 3)
poser(etal(124, 1, 2, g_miel, personne('b03f2c', 'c58227', 0, 'f', jupe=True, tablier='f4ece0', coiffe='foulard', tissu='f0d8a0'), fond='3a4a34'), 262, 474, 'miel', (30, 60))
poser(brasero_chataignes(), 398, 456, 'chataignes', (4, 20)); gens(428, 458, '6e4734', 'a09590', 1, 'q', coiffe='calot', tissu='41664c', bras='avant', barbe=True); gens(374, 462, 'e8743a', '5a392e', 0, 'p', enfant=True); gens(382, 478, '6db4c4', 'c58227', 4, 'p', enfant=True, nattes=True)
S.zones['chataignes'] = (362, 408, 442, 482)
# pont
p = Toile(170, 90, None, 58); arc_ = lambda x: -round(9 * (1 - (x / 62) ** 2))
for x in range(-60, 61): h = arc_(x); p.rect(x, h - 18, x, h + 16, tuple(int(v) for v in R['bois'][1 if x % 9 == 0 else 4 - (x // 9) % 2])); p.rect(x, h + 17, x, h + 22, R['madrier'][1])
for s in (-19, 17):
    for x in range(-62, 63): h = arc_(x); p.rect(x, h + s - 17, x, h + s - 14, R['madrier'][4]); p.rect(x, h + s - 17, x, h + s - 17, R['madrier'][5]); p.rect(x, h + s - 9, x, h + s - 8, R['madrier'][3])
    for x in range(-60, 61, 24): h = arc_(x); p.rect(x - 2, h + s - 21, x + 2, h + s + 3, R['madrier'][3]); p.rect(x - 2, h + s - 21, x - 2, h + s + 3, R['madrier'][5])
poser(p.contour(), 668, 392, 'pont', base=372)
# devant l'atelier : essai d'un arc
poser(mannequin_cible(19), 916, 330, 'essai', (6, 30)); a_ = Toile(70, 70, None, 60); a_.coller(personne('3c4a6c', '2e1c26', 1, 'p', bras='avant'), 0, 0); arc_mur(a_, 6, -16, 36, 'neuf'); poser(a_.contour(), 800, 336, 'essai', (3, 20)); gens(772, 330, '6e4734', '7a4a34', 0, 'p', tablier='543330', barbe=True); poser(baquet_fleches(6, 1), 828, 342, 'essai'); S.zones['essai'] = (758, 284, 940, 346)
poser(banc_long(72), 860, 246); [poser(assis_table(*k), x, 238, base=247) for x, k in ((842, ('5a4a6a', 'a09590', 0)), (872, ('85353a', 'a09590', 4)))]; S.zones['anciens'] = (820, 200, 898, 248)
# terrasse de l'auberge
poser(tablee_m(1, (('41664c', '2e1c26', 1), ('d9a84a', 'c58227', 0))), 84, 284, 'terrasse', (4, 24)); poser(tablee_m(2, (('3c4a6c', 'a09590', 0), ('b03f2c', '5a392e', 1))), 200, 290, 'terrasse', (4, 24)); gens(142, 262, '85353a', 'c58227', 0, 'f', True, tablier='fffaf4', nattes=True, objet='pain')
# mulet, bûches, tonneaux
poser(ane(False), 846, 470, 'mulet', (10, 36)); poser(tas_buches(6, 4), 790, 462, 'mulet', (6, 20)); poser(tas_buches(5, 3), 910, 478, None, (6, 14)); gens(782, 484, '41664c', '432a26', 1, 'p', coiffe='calot', tissu='6e4734', bras='avant', barbe=True)
poser(lisa_p('q'), 536, 392, 'lisa', (3, 22)); poser(grand_chien('8a5a3a'), 508, 398, 'lisa', (3, 14)); S.pris += [(536, 392), (508, 398), (420, 338), (398, 456)]
[poser(t, x, y, None, (3, 14)) for t, x, y in ((tonneau_int(), 26, 236), (tonneau_int(pomme=True), 50, 242), (plante(2, 24), 330, 240), (tonneau_int(), 930, 238))]
# enfants qui jouent aux chasseurs
[(S.poser(personne(*a, enfant=True, dec=i / 3, **k), x, y - bond(i / 6, h), base=y, ombre=(3, 20)), S.pris.append((x, y))) for i, (x, y, h, a, k) in enumerate(((500, 486, 4, ('41664c', '5a392e', 0, 'p'), dict(objet='epee', bras='leve')), (560, 492, 5, ('d9a84a', '2e1c26', 1, 'q'), dict(bras='leve')), (530, 516, 0, ('b05880', 'c58227', 4, 'd', True), dict(nattes=True))))]; S.zones['enfants'] = (484, 448, 578, 520)
for x, y, *a in ((300, 356, '5a8560', '7a4a34', 0, 'p', True, 'f4ece0'), (470, 262, '8b5f42', '2e1c26', 1, 'f'), (240, 330, '4c566e', '432a26', 1, 'q'), (176, 372, 'a94f48', 'b5502a', 0, 'p', True), (742, 404, '44648a', 'a09590', 0, 'q'), (614, 446, '9a6f3c', '5a392e', 0, 'p')): gens(x, y, *a)
gens(118, 500, '41664c', '2e1c26', 1, 'p', objet='sac', pas=3); gens(330, 392, 'd9a84a', '7a4a34', 4, 'q', True, objet='jarre'); S.foule(5, [(40, 200, 440, 530), (300, 560, 370, 430)], 4, ecart=30)
for i, (x, y) in enumerate(((456, 412), (470, 420), (440, 424))): poser(pigeon(i, 1 if i % 2 else -1), x, y)
for i, (x, y, h, r) in enumerate(((14, 548, 70, 'meleze'), (948, 556, 80, 'epicea'), (910, 560, 60, 'meleze'))): poser(vent(conifere(h, 40 + i, r), 2, i * .3), x, y)
for i, (x, y, r) in enumerate(((632, 268, 20), (520, 300, 16), (626, 498, 26), (748, 520, 22), (604, 288, 12))): poser(rocher_m(r, i), x, y, None, (3, 8))
S.zones["escalier"] = (396, 100, 482, 222)
def dessus(d):
    for (x0, y0), (x1, y1), c in (((306, 238), (420, 254), 20), ((420, 254), (522, 236), 18), ((306, 238), (322, 160), 0)):
        n = int(math.hypot(x1 - x0, y1 - y0))
        for k in range(n + 1):
            t = k / n; x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t + c * 4 * t * (1 - t)); d.point((x, y), hexa('f4ece0'))
            if k % 13 < 9: l = 9 - abs(k % 13 - 4) * 2; o = round(1.4 * vite(1, k / 60)); d.line([(x, y + 1), (x + o * (l > 4), y + 1 + l)], fill=((176, 63, 44), (242, 196, 86), (244, 236, 224), (86, 103, 138))[k // 13 % 4])
    feuilles(d, 90, 3, W, H - 20, (R['meleze'][3], R['meleze'][4], R['sorbier'][3]))
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', dessus=dessus, **AUTOMNE)
