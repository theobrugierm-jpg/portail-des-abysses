# Le belvédère de Roc-aux-Cerfs : la terrasse du guet, le Col du Levant et ses pierres levées, l'Empire au loin.
# Usage : python3 belvedere_roc.py DOSSIER_SORTIE  -> belvedere-roc.png (x2), -x1.png et zones-belvedere-roc.json (en %)
from acteurs_montagne import *

S = GrosPlan('belvedere-roc'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 8), bruit(26, 9), bruit(8, 10); grain2 = alea(PX // 2, PY // 2, 2)
R['ocre'] = rampe('4a2c34 7a4438 a4643e c88a4e e4b06c f6d49a')
ciel(S, 200, nuages=7)
# ---------------- le lointain : l'Empire, puis les Monts du Levant ----------------
s_ = np.hypot(PX - 634, PY - 92); peindre(s_ < 48, (252, 226, 178)); peindre((s_ < 48) & (s_ > 32) & ((PX + PY) % 2 == 0), (251, 218, 172)); peindre(s_ < 15, (255, 246, 214))
lointain(S, sommets(W, 200, [(520, 112, 80), (450, 104, 90), (600, 116, 80), (560, 122, 60), (400, 120, 90), (650, 122, 80), (900, 120, 90)], 21, .58, (246, 206, 172), 0, 'ocre')); S.zones['empire'] = (420, 96, 640, 150)
k = np.floor(np.clip((PY - 122) / 34, 0, 1) * 8 + BAYER) / 8; S.sol[:] = (S.sol * (1 - k[..., None]) + np.array((248, 216, 188)) * k[..., None]).astype(np.uint8)
# le col : une selle entre deux montagnes, et la route qui y monte
selle = 200 - np.abs((PX - 520) / 150.) ** 1.7 * 26 + (n3 - .5) * 5; m = (PY > selle) & (PX > 300) & (PX < 760); peindre(m, tons('alpage', np.clip(.74 - (PY - selle) / 240 + (n2 - .5) * .3 + (grain2 - .5) * .14, 0, .99))); S.sol[m] = (S.sol[m] * .78 + np.array((236, 200, 186)) * .22).astype(np.uint8)
route = distance(courbe([(520, 200), (552, 220), (500, 246), (556, 276), (520, 320)]))[0]; peindre(m & (route < 1.6 + (PY - 190) / 40), tons('sentier', .80))
lointain(S, sommets(W, 300, [(215, 20, 190), (60, 50, 150), (762, 44, 130)], 5, .34, (236, 200, 186), .5))
for x, h in ((466, 14), (482, 19), (498, 14), (514, 24), (532, 17), (548, 21), (564, 14)): poser(pierre_levee(h), x, round(200 - abs((x - 520) / 150) ** 1.7 * 26) + 4, base=-90)
S.zones['col'] = (448, 164, 582, 214)
lointain(S, sommets(W, 330, [(120, 176, 150), (300, 206, 120), (690, 214, 110), (0, 190, 110)], 14, .14, (222, 184, 176), 0, 'epicea'))
# la forêt de Vervaille, vers l'ouest (à droite quand on regarde le sud)
vy = 176 + 8 * np.sin(PX / 47.) + 5 * np.sin(PX / 19.) + np.clip(880 - PX, 0, 300) * .42; m = PY > vy; m &= PX > 700; li = PY // 6; cx = (PX + (li % 2) * 4) // 8; bo = np.hypot((PX + (li % 2) * 4) % 8 - 3.5, (PY % 6 - 2) * 1.2); v = np.clip(.66 - bo * .10 + (alea(cx, li, 5) - .5) * .3, 0, .99); peindre(m, tons('epicea', v)); peindre(m & (n2 + (alea(cx, li, 7) - .5) * .5 > .52), tons('meleze', v)); k = np.clip(.66 - (PY - vy) / 130, .12, .66); S.sol[m] = (S.sol[m] * (1 - k[m][:, None]) + np.array((238, 204, 186)) * k[m][:, None]).astype(np.uint8); S.zones['vervaille'] = (790, 172, 952, 262)
# mer de brume dans la vallée
for i, (y0, c) in enumerate(((260, (238, 210, 200)), (284, (245, 221, 206)), (312, (252, 234, 218)))): b = y0 + np.sin(PX / (60. + i * 17) + i * 2) * 6 + np.sin(PX / (23. + i * 5)) * 2; S.sol[(PY > b - 5) & ((PX + PY) % 2 == 0)] = c; S.sol[PY > b] = c
S.zones['vallee'] = (190, 250, 344, 330)
for i in range(44): x = i * 23 + alea(i, 2, 7) * 12; poser(conifere(40 + int(alea(i, 1, 7) * 26), i, ('epicea', 'meleze', 'epicea')[i % 3]), int(x), 344 + int(alea(i, 3, 7) * 10), base=-50)
# ---------------- la terrasse du guet ----------------
bord = 346 + 5 * np.sin(PX / 80.); sol = PY > bord; l = PY // 12; dec = PX + (alea(l, 0, 3) * 24).astype(int); lar = 22 + (alea(l, 4, 3) * 10).astype(int); u, vv = dec % lar, PY % 12; peindre(sol, tons('granit', np.clip(.70 + (alea(l, dec // lar, 4) - .5) * .22 + (n1 - .5) * .14 - ((vv == 11) | (u == lar - 1)) * .22 + (vv == 0) * .06, 0, .99))); he = sol & (n2 * .6 + n1 * .4 + np.clip(np.abs(PX - 470) / 480 - .55, 0, 1) * .9 + np.clip((PY - 480) / 120, 0, 1) * .4 > .70); peindre(he, tons('alpage', np.clip(.56 + (n3 - .5) * .3 + (grain2 - .5) * .16, 0, .99)))
# avancée de planches au-dessus du vide
p = Toile(270, 130, None, 110); m = p.boite(-124, -74, 124, 0); y = np.floor_divide(p.Y, 9); p.peindre(m, tons('bois', np.clip(.66 + (alea(y, (p.X + (alea(y, 2, 2) * 60).astype(int)) // 64, 3) - .5) * .22 - (np.mod(p.Y, 9) == 8) * .32 + (np.mod(p.Y, 9) == 0) * .08 - (alea(p.X // 8, p.Y, 4) > .86) * .07, 0, .99))); poser(p.contour(), 470, 372, base=300)
def garde(n, pas=31):
    t = Toile(n * pas + 20, 60, 8, 48); L = n * pas
    for h in (-31, -16): t.rect(0, h, L, h + 3, R['madrier'][4]); t.rect(0, h, L, h, R['bois'][5]); t.rect(0, h + 4, L, h + 4, R['madrier'][0])
    for i in range(n + 1): x = i * pas; t.rect(x - 2, -37, x + 2, 0, R['madrier'][3]); t.rect(x - 2, -37, x - 2, 0, R['madrier'][5]); t.rect(x - 3, -39, x + 3, -37, R['bois'][4])
    return t.contour()
poser(garde(8), 346, 302, base=303); poser(garde(4), 218, 362, None, (3, 10)); poser(garde(7), 600, 362, None, (3, 10))
for x in (346, 594):
    q = Toile(14, 110, None, 100); [q.rect(-1, o, 1, o + 62, R['madrier'][4]) for o in (-93, -78)]; [q.rect(-2, -37 - k, 2, -k, R['madrier'][3]) for k in (0, 30, 60)]; poser(q.contour(), x, 364, base=340)
poser(grande_tour(), 118, 420, 'tour', (16, 90)); S.zones['banniere'] = (102, 300, 134, 362); S.zones['tour'] = (56, 190, 180, 420)
poser(table_orientation(), 470, 430, 'table', (8, 18)); poser(cloche_guet(), 290, 424, 'cloche', (6, 40)); poser(feu_alarme(), 690, 430, 'feu', (6, 26)); poser(tas_buches(6, 4), 752, 424, 'feu', (6, 20))
poser(lisa_p('d'), 548, 340, 'lisa', (3, 14)); poser(grand_chien('8a5a3a'), 520, 346, 'lisa', (3, 10))
gens(388, 338, '3c4a6c', 'a09590', 1, 'd', coiffe='calot', tissu='41664c'); S.zones['guetteur'] = (374, 290, 402, 340); arc = Toile(50, 70, None, 60); arc_mur(arc, 0, -18, 34, 'neuf'); poser(arc.contour(), 404, 340, 'guetteur')
poser(banc_long(80), 836, 420, 'banc', (6, 12)); [poser(assis_table(*k), x, 412, 'banc', base=421) for x, k in ((820, ('6e4734', 'a09590', 1)), (850, ('d9a84a', 'c58227', 0)))]
poser(rocher_m(96, 3), 892, 352, 'bouquetin', (3, 10)); poser(rocher_m(48, 5), 826, 356, None, (3, 10)); poser(chevre_g('a88464', vers=-1, bouquetin=True), 886, 304, 'bouquetin', base=353)
poser(aigle(), 366, 84, 'aigle'); e_ = Image.fromarray(aigle().a).resize((30, 17), 0); z = Toile(30, 17, 15, 8); z.a = np.array(e_); poser(z, 432, 58)
gens(610, 470, 'd9a84a', '5a392e', 0, 'q', enfant=True, bras='leve'); gens(642, 476, 'b05880', '2e1c26', 1, 'p', True, enfant=True); gens(418, 446, '5a8560', '7a4a34', 0, 'p', True, 'f4ece0'); gens(230, 462, '8b5f42', '2e1c26', 1, 'p', objet='sac')
[poser(t, x, y, None, (3, 14)) for t, x, y in ((baquet_fleches(6, 2), 196, 424), (tonneau_int(), 30, 432), (tas_buches(5, 3), 60, 452))]
for x, y, h, g in ((36, 548, 96, 'meleze'), (96, 560, 74, 'epicea'), (930, 540, 104, 'epicea'), (872, 556, 82, 'meleze'), (800, 566, 60, 'epicea')): poser(conifere(h, h, g), x, y)
for i, (x, y, r_) in enumerate(((190, 520, 28), (232, 532, 14), (740, 516, 24), (330, 500, 12))): poser(rocher_m(r_, i), x, y, None, (3, 8))
S.zones['retour'] = (410, 494, 560, 540); d, _ = distance(courbe([(485, 560), (480, 510), (474, 478)])); m = sol & (d < 30 + (n3 - .5) * 10); peindre(m, tons('sentier', np.clip(.62 + (n3 - .5) * .3, 0, .99)))
def dessus(d):
    r = random.Random(5)
    for _ in range(110): x, y, c = r.randrange(W), r.randrange(60, H), R['meleze'][r.choice((3, 4))]; d.line([(x, y), (x + 1, y)], fill=tuple(int(v) for v in c))
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', dessus=dessus, **AUTOMNE)
