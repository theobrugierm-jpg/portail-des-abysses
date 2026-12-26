# La bergerie de Roc-aux-Cerfs vue de près : la grange basse, l'enclos, la traite, la tonte, et les Monts du Levant derrière.
# Usage : python3 bergerie_roc.py DOSSIER_SORTIE  -> bergerie-roc.png (x2), -x1.png et zones-bergerie-roc.json (en %)
from acteurs_montagne import *

S = GrosPlan('bergerie-roc'); poser, gens, peindre = S.poser, S.gens, S.peindre; n1, n2, n3 = bruit(90, 5), bruit(26, 6), bruit(8, 7); grain2 = alea(PX // 2, PY // 2, 2)
ciel(S, 190); C = (240, 210, 190)
lointain(S, sommets(W, 190, [(470, 26, 130), (700, 12, 150), (930, 34, 130), (300, 40, 110)], 4, .55, C, .7)); lointain(S, sommets(W, 210, [(590, 72, 110), (830, 62, 130), (420, 84, 90)], 9, .28, (232, 196, 184), .4)); lointain(S, sommets(W, 230, [(900, 116, 110), (680, 130, 100), (480, 134, 90), (330, 124, 100)], 13, .10, (214, 176, 170), .0, 'epicea'))
S.zones['cimes'] = (400, 14, 940, 150)
HZ = 178 + 9 * np.sin(PX / 110. + 1) + 4 * np.sin(PX / 37.); sol = PY >= HZ; l = np.clip((PY - HZ) / 60, 0, 1)
peindre(sol, tons('alpage', np.clip(.66 - (1 - l) * .04 + (n1 - .5) * .26 + (n3 - .5) * .22 + (grain2 - .5) * .16, 0, .99))); peindre(sol & (n2 > .74) & (grain2 > .5), tons('meleze', .55 + n3 * .35))
for i in range(30): x = 330 + i * 21 + alea(i, 3) * 12; poser(conifere(26 + int(alea(i, 1) * 16), i, ('meleze', 'epicea', 'meleze')[i % 3]), int(x), int(HZ[180, min(959, int(x))] + 2 + alea(i, 5) * 6), base=-20)
# chemin et cour de terre battue
d, _ = distance(courbe([(490, 560), (478, 470), (400, 390), (250, 330), (190, 290)])); terre = sol & (np.minimum(d - 24, np.hypot((PX - 230) / 1.0, (PY - 318) * 2.6) - 210) + (n3 - .5) * 16 < 0); peindre(terre, tons('sentier', np.clip(.62 + (n3 - .5) * .3 + (grain2 - .5) * .16, 0, .99)))
ens = (PX > 548) & (PX < 916) & (PY > 226) & (PY < 398); peindre(ens & (n3 + n2 * .6 > .92), tons('sentier', np.clip(.55 + (grain2 - .5) * .2, 0, .99)))
# filet d'eau de la source
RU = courbe([(1000, 210), (944, 260), (938, 400), (846, 470), (800, 560)]); d, pos = distance(RU); dd = d + (n3 - .5) * 5; peindre(sol & (dd < 13), tons('alpage', .28)); eau = sol & (dd < 8); fil = np.floor((d + 40) / 3); f = alea(glisse(pos + n3 * 12, 10, 8, alea(fil, 2, 6) * 4), fil, 5); peindre(eau, tons('eau', np.clip(.4 + f * .5, 0, .99)))

# ---------------- la grange ----------------
def garnir(t, a, b):
    t.rect(-38, -50, 38, 0, R['madrier'][1]); t.rect(-34, -46, 34, 0, hexa('2a1a22')); m = t.boite(-34, -22, 34, 0); t.peindre(m, tons('or', np.clip(.30 + (alea(t.X // 2, t.Y // 3, 2) - .5) * .4, 0, .99)))
    for d in (-1, 1): bois_tex(t, t.boite(min(d * 38, d * 66), -46, max(d * 38, d * 66), 0), 'bois', d + 3, 7, True, .55); t.ligne(d * 40, -44, d * 64, -2, R['bois'][1], 3)
    t.rect(-70, -51, 70, -48, R['fer'][3]);
    t.coller(mouton_g(tete(3, 2, 6)), -12, -2); t.coller(mouton_g(0, vers=-1), 14, 0)
poser(grand_chalet(312, 58, 44, 62, 26, 'lauze', 2, 0, None, buches_=0, garnir=garnir, ecart=70), 190, 288, 'grange', (18, 90), base=288)
# ---------------- l'enclos ----------------
poser(cloture_g(14), 548, 226, None, (3, 14)); poser(cloture_g(5), 548, 398, None, (3, 14)); poser(cloture_g(5), 782, 398, None, (3, 14))
def cote(): t = Toile(12, 190, None, 182); [(t.rect(-2, -y - 29, 2, -y, R['madrier'][3]), t.rect(-2, -y - 29, -2, -y, R['madrier'][5])) for y in range(0, 150, 26)]; [t.rect(o, -172, o + 1, -12, R['madrier'][4]) for o in (-1,)]; return t.contour()
poser(cote(), 548, 398, None, (3, 14)); poser(cote(), 912, 398, None, (3, 14))
r = random.Random(4); pl = [(594, 268), (650, 256), (712, 272), (778, 258), (846, 270), (620, 312), (690, 318), (760, 306), (836, 322), (884, 302), (600, 362), (668, 372), (742, 358), (818, 374), (872, 366)]
for i, (x, y) in enumerate(pl): poser(mouton_g(tete(i, 0, (4, 9, 7)[i % 3]), vers=1 if i % 3 else -1) if i % 5 != 3 else chevre_g(('8b5f42', 'e8dcc8', '6e5654')[i % 3], tete(i, 0, 14), 1 if i % 2 else -1), x, y, None, (3, 14))
for i, (x, y, v) in enumerate(((632, 336, 1), (706, 388, -1), (794, 336, 1), (574, 326, 1))): S.poser(mouton_g(3, vers=v, agneau=True), x, y - (bond(i / 5, 5) if i % 2 == 0 and (L + i / 8) % 1 < .5 else 0), None, (2, 8), y)
S.zones['troupeau'] = (556, 226, 906, 392)
poser(charrette_foin(), 480, 292, 'foin', (12, 44))
poser(patou(), 726, 452, 'patou', (6, 22)); poser(mouton_g(0, vers=-1, agneau=True), 694, 456, 'patou', (2, 8))
berger = personne('6e4734', 'a09590', 1, 'f', coiffe='paille', tissu='41664c', barbe=True, chale='f0e6d4'); poser(berger, 520, 408, 'berger', (3, 22)); b = Toile(20, 80, None, 70); b.ligne(0, 0, 0, -48, R['neuf'][3], 2); [b.pt(*p, R['neuf'][4]) for p in ((1, -49), (2, -50), (3, -51), (4, -51), (5, -50), (5, -49), (5, -48))]; poser(b.contour(), 536, 410, 'berger')
# traite
poser(chevre_g('e8dcc8'), 330, 384, 'traite', (4, 22)); poser(personne('b03f2c', 'c58227', 0, 'p', bras='avant', jupe=True, tablier='f4ece0', coiffe='foulard', tissu='f0d8a0'), 300, 392, 'traite', (3, 20)); poser(seau(), 326, 394, 'traite', (2, 6)); [poser(bidon(i), 256 + i * 17, 386 + i * 3, 'traite', (2, 10)) for i in range(2)]
# tonte
poser(personne('41664c', '5a392e', 1, 'p', bras='avant', tablier='543330', barbe=True), 96, 402, 'tonte', (3, 20)); poser(mouton_g(4, vers=-1), 126, 408, 'tonte', (4, 14)); l_ = Toile(60, 40, None, 30); [l_.peindre(ell(l_, x, y, 10, 7), tons(rampe('b4a4a0 d6c8b8 ece0cc faf2e2'), np.clip(.7 - (l_.Y - y) * .05 + (alea(l_.X // 2, l_.Y // 2, 3) - .5) * .3, 0, .99))) for x, y in ((-12, -6), (10, -5), (0, -14))]; poser(l_.contour(), 54, 412, 'tonte', (3, 12))
poser(presentoir_cloches(), 82, 330, 'cloches', (6, 22))
# abreuvoir taillé dans un tronc
a_ = Toile(130, 60, None, 46); bois_tex(a_, a_.boite(-52, -20, 52, 0), 'bois', 4, 7, False, .5); a_.rect(-52, -22, 52, -20, R['bois'][5]); m = a_.boite(-47, -21, 47, -15); a_.peindre(m, tons('eau', np.clip(.5 + alea(glisse(-a_.X, 6, 6), a_.Y // 2, 3) * .4, 0, .99))); a_.rect(46, -38, 51, 0, R['madrier'][3]); a_.rect(30, -34, 47, -31, R['bois'][4]); ecume(a_, a_.boite(29, -32, 32, -18), a_.X, a_.Y, 3); poser(a_.contour(), 860, 440, 'abreuvoir', (6, 14)); poser(chevre_g('8b5f42', 14 + round(vite(1) * .8)), 806, 452, 'abreuvoir', (4, 18))
# muret de pierres sèches, chien, enfants, Lisa qui monte
mu = Toile(230, 40, None, 30); mur_pierre_int(mu, mu.boite(-106, -18, 106, 0) & (mu.Y > -18 + (alea(mu.X // 9, 1, 3) * 6)), 5); poser(mu.contour(), 626, 512, None, (6, 12)); poser(lisa_p('d'), 470, 470, 'lisa', (3, 22)); poser(grand_chien('8a5a3a'), 440, 480, 'lisa', (3, 14))
gens(596, 470, 'd9a84a', '2e1c26', 1, 'p', enfant=True, bras='avant'); poser(mouton_g(2, vers=-1, agneau=True), 622, 472, None, (2, 8)); gens(330, 332, '3c4a6c', '432a26', 1, 'q', objet='sac', barbe=True); gens(190, 352, '85353a', '7a4a34', 4, 'p', True, objet='jarre')
for x, y, h, g in ((40, 520, 92, 'meleze'), (92, 546, 76, 'epicea'), (160, 556, 60, 'meleze'), (930, 532, 88, 'meleze'), (882, 556, 72, 'epicea'), (14, 470, 60, 'epicea')): poser(vent(conifere(h, h, g), 2, x * .013), x, y)
for i, (x, y, r_) in enumerate(((250, 500, 26), (300, 520, 14), (760, 508, 20), (540, 330, 16), (400, 330, 12))): poser(rocher_m(r_, i), x, y, None, (3, 8))
poser(tas_buches(6, 3), 382, 298, None, (6, 14)); poser(tonneau_int(), 24, 300, None, (3, 12)); poser(aigle(), *voler(560, 60), 'aigle')
S.zones['sentier'] = (420, 494, 560, 540)
def dessus(d):
    feuilles(d, 80, 8, W, H - 20, (R['meleze'][3], R['meleze'][4]), 120)
S.finir(sys.argv[1] if len(sys.argv) > 1 else '.', dessus=dessus, **AUTOMNE)
