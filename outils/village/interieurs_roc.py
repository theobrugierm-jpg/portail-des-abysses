# Intérieurs de Roc-aux-Cerfs, toit retiré : maison de Lisa et de son cousin (deux niveaux), auberge, maison des chasseurs, facteur d'arcs, cave à fromages.
# Usage : python3 interieurs_roc.py DOSSIER_SORTIE [nom…]   (640 x 360 dessinés x3 = 1920 x 1080) + zones-interieurs-roc.json (en %)
from mobilier_montagne import *


def lisa_sprite(f=1): return sprite(f'outils/sprites-ia/lisa-f{f}.png', 32, 60)


def maison_lisa_rdc():
    s = Chalet(); t = s.t; X0, X1, YH, YS = 118, 522, 78, 290
    s.pre([(40, 80, 60, 'meleze'), (82, 60, 50, 'epicea'), (24, 150, 56, 'epicea'), (70, 170, 62, 'meleze'), (36, 250, 60, 'meleze'), (586, 70, 60, 'epicea'), (618, 110, 62, 'meleze'), (600, 210, 58, 'meleze')], [(84, 230, 22), (566, 262, 24), (604, 284, 14)]); s.chemin([(300, 312), (300, 340), (420, 352), (640, 340)], 11)
    s.plancher(X0, YH, X1, YS, 3); s.dalles(X0, YH, 262, 168, 5); t.rect(X0, 168, 262, 168, R['poutre'][2]); t.rect(262, YH, 262, 168, R['poutre'][2]); s.mur_face(X0, X1, YH, 58, 3, 68)
    s.coupe(X0 - 8, 12, X1 + 8, 20); s.coupe(X0 - 8, 12, X0 - 1, YS + 8); s.coupe(X1 + 1, 12, X1 + 8, YS + 8); s.mur_bas(X0 - 8, X1 + 8, YS, 16, 3); s.seuil(284, 318, YS)
    t.ombrer(t.boite(X0, YH, X0 + 3, YS - 1), .22)
    # coin du feu et cuisine
    s.pose(cheminee_ouverte(80), 172, YH + 18, 'cheminee'); s.pose(vapeur(12, 1, 4), 172, YH - 26, None, 480); s.pose(plan_travail(36, 20, 14), 240, YH + 12, 'cuisine'); jambons(t, 220, 262, 26); s.zones['cuisine'] = (218, 22, 264, 92)
    s.pose(tas_buches(3, 3), 130, 186); s.pose(seau(), 244, 146); t.coller(tapis_peau(64, 'tavaillon'), 180, 142)
    fenetre_cimes(t, 298, 60, 32, 28, 'drapvert', True); s.rais.append((286, YH + 4, 30, 56, 26))
    # l'arc de Lisa, ses affaires
    s.zones['arc'] = (322, 24, 372, 80); arc_mur(t, 330, 47, 44, 'neuf'); carquois_mur(t, 359, 68, 'bois')
    crochets(t, 380, 440, 27, ['cape:drapvert', 'cape:brune', 'gourde']); s.pose(bottes(), 398, 92); s.pose(bottes(), 424, 92); s.zones['capes'] = (378, 24, 442, 94)
    s.pose(alcove(66), 484, YH + 10, 'cousin')
    # escalier vers la chambre de Lisa, contre le mur de droite
    s.pose(miroir(escalier(8, 8, 6, 16)), 518, 206, 'escalier')
    # table à deux
    t.coller(tapis_long(132, 70, 'drapvert', 'lin'), 300, 210)
    def garni(t, a, b, y):
        for x in (a + 16, b - 16): assiette(t, x, y - 9); bol(t, x, y - 8, 'brune', R['cuivre'][4]); t.rect(x + 9, y - 13, x + 12, y - 8, R['bois'][3]); t.rect(x + 9, y - 13, x + 12, y - 13, R['bois'][5])
        meule_f(t, -4, y - 6, 9, 6, 'or', True); miche(t, 12, y - 14, 8, 4); bougie(t, -16, y - 14, 6); livre(t, -20, y - 1, 9, 'rougeet')
    s.pose(chaise(1), 248, 206); s.pose(chaise(2), 352, 206); s.pose(table_c(84, 28, 17, garni), 300, 228, 'table'); s.pose(banc_long(66), 300, 246)
    s.pose(respirer(lisa_sprite(), .1, .55), 392, 178, 'lisa')
    s.pose(coffre(36), 146, 280); s.pose(panier('laine', 20, 3), 182, 280); s.pose(tonneau_int(pomme=True), 220, 282); s.pose(sac(2), 246, 284); t.coller(tapis_long(36, 14, 'laiton', 'poutre', False), 301, 281)
    def outils_(t, a, b, y):
        t.ligne(a + 5, y - 4, a + 26, y - 8, R['neuf'][4], 2); t.ligne(a + 8, y - 9, a + 28, y - 13, R['neuf'][3], 2); [t.rect(a + 4 + i * 5, y - 18, a + 6 + i * 5, y - 14, (R['lin'][5], R['rougeet'][4], R['drapvert'][4])[i % 3]) for i in range(4)]; t.ligne(b - 16, y - 3, b - 8, y - 6, R['fer'][5], 2); t.rect(b - 7, y - 8, b - 3, y - 5, R['bois'][2]); bougie(t, b - 8, y - 14, 5)
    s.pose(table_c(60, 20, 18, outils_), 458, 284, 'fleches'); s.pose(baquet_fleches(7), 404, 284, 'fleches'); s.pose(tabouret(), 500, 282)
    s.pose(grand_chien('8a5a3a'), 212, 160, 'chien')
    dedans = t.boite(X0 - 8, 12, X1 + 8, YS + 26); s.zones['porche'] = (280, YS - 10, 322, YS + 32)
    for i, (x, y, r, c) in enumerate(((150, 326, 10, 'sorbier'), (200, 328, 9, 'epicea'), (360, 328, 10, 'epicea'), (404, 326, 9, 'sorbier'), (476, 328, 11, 'meleze'))): s.pose(buisson(r, c, i), x, y)
    return s.finir('maison-lisa-rdc', dedans)


def maison_lisa_etage():
    """La chambre de Lisa, sous le grand toit de lauzes : pignon au fond, fenêtre sur la cascade."""
    s = Chalet(); t = s.t; X0, X1, YF, YB = 206, 434, 116, 290; C = 320
    s.pre([(30, 90, 58, 'meleze'), (74, 130, 60, 'epicea'), (26, 210, 60, 'epicea'), (76, 260, 62, 'meleze'), (572, 90, 58, 'epicea'), (614, 140, 62, 'meleze'), (570, 220, 60, 'meleze'), (618, 270, 58, 'epicea')], [(110, 320, 20), (540, 320, 22)])
    for d, a, b in ((-1, X0 - 76, X0 - 9), (1, X1 + 9, X1 + 76)):
        m = t.boite(a, 34, b, 304); couvrir(t, m, 'lauze', t.Y + 300, (X0 - t.X if d < 0 else t.X - X1), .14 if d < 0 else -.12, 5, .10); e = a if d < 0 else b; t.rect(min(e, e - d * 2), 34, max(e, e - d * 2), 304, R['lauze'][0]); t.rect(a, 34, b, 36, R['lauze'][5]); t.rect(a, 303, b, 306, R['lauze'][0]); t.ombrer(t.boite(a + 4, 307, b + 6, 314), .35)
    s.plancher(X0, YF, X1, YB, 4, 'plancher', .02); s.mur_face(X0, X1, YF, 96, 5, 76, 0)
    pente = lambda x: (np.abs(x - C) / ((X1 - X0) / 2)) * 60 - 4; yp = YF - 96 + pente(t.X); z = t.boite(X0, 0, X1, YF - 1)
    couvrir(t, z & (t.Y < yp), 'lauze', t.X + 90, t.Y, -.18, 8, 0); t.peindre(z & (t.Y >= yp) & (t.Y < yp + 8), R['poutre'][3]); t.peindre(z & (np.abs(t.Y - yp - .5) < 1), R['poutre'][5]); t.peindre(z & (np.abs(t.Y - yp - 8) < 1), R['poutre'][0]); t.ombrer(z & (t.Y > yp + 8) & (t.Y < yp + 13), .25)
    s.coupe(X0 - 8, 34, X0 - 1, YB + 8); s.coupe(X1 + 1, 34, X1 + 8, YB + 8); s.mur_bas(X0 - 8, X1 + 8, YB, 10, 4)
    # fenêtre sur la cascade
    fenetre_cimes(t, C, 88, 46, 38, 'drapvert'); ecume(t, t.boite(C + 3, 52, C + 14, 82), t.X, t.Y, 3, .6); t.peindre(t.boite(C + 1, 79, C + 16, 86) & (alea(t.X, t.Y, 3) > .35), R['cascade'][5]); s.zones['fenetre'] = (288, 40, 352, 94); s.rais.append((C - 22, YF + 6, 44, 60, 26))
    t.rect(288, 97, 352, 97, R['lin'][3]); [t.ligne(292 + i * 9, 98, 293 + i * 9 + i % 2 + round(1.3 * vite(1, i * .15)), 107 + i % 2 * 2, (R['lin'][5], R['brune'][3], R['drapbleu'][3], R['sorbier'][3], R['lin'][3], R['laiton'][4])[i % 6], 2) for i in range(7)]; s.zones['plumes'] = (286, 95, 354, 112)
    cadre(t, 262, 78, 20, 16, 'amies'); s.zones['portrait'] = (258, 74, 286, 98)
    # carte et traces d'animaux épinglées
    t.rect(366, 68, 404, 98, R['lin'][3]); t.rect(366, 68, 404, 68, R['lin'][5]); t.peindre(ell(t, 378, 82, 8, 6), R['mousse'][4]); t.peindre(ell(t, 392, 78, 6, 4), R['granit'][3]); t.ligne(376, 94, 388, 84, R['eau'][2]); t.ligne(388, 84, 398, 72, R['eau'][2]); t.ligne(372, 78, 382, 90, R['rougeet'][3]); t.pt(396, 90, R['rougeet'][3]); [t.pt(x, 70, R['laiton'][4]) for x in (368, 402)]; s.zones['carte'] = (362, 64, 408, 102)
    for i, x in enumerate((226, 238)): t.rect(x, 86, x + 9, 98, R['lin'][4]); [t.pt(x + a, 89 + b, R['madrier'][1]) for a, b in (((3, 1), (5, 1), (2, 3), (6, 3), (4, 4), (4, 5)), ((3, 2), (3, 3), (5, 2), (5, 3), (4, 6)))[i]]
    t.coller(tapis_ovale(54, 27, 'drapvert', 'lin', 'mousse'), C + 4, 214)
    s.pose(lit(38, 66, 'drapvert'), 238, YF + 76, 'lit'); nv = Toile(34, 44, None, 36); bloc(nv, -9, 9, 14, 9, 'bois', 'bois', 3); bougie(nv, 4, -17, 6); livre(nv, -7, -17, 8, 'rougeet'); livre(nv, -6, -20, 7, 'drapbleu'); s.pose(nv.contour(), 272, YF + 14)
    tf = Toile(80, 80, None, 70); arc_mur(tf, -24, -31, 50, 'bois'); arc_mur(tf, -4, -29, 42, 'neuf', True); arc_mur(tf, 14, -20, 26, 'laiton'); tf.rect(-30, -8, 30, -4, R['bois'][3]); tf.rect(-30, -8, 30, -8, R['bois'][5]); [tf.rect(x, -4, x + 4, 0, R['bois'][2]) for x in (-28, 24)]; s.pose(tf.contour(), 326, 284, 'arcs')
    s.pose(coffre(38), 236, 224, 'coffre'); s.pose(bottes(), 268, 222); s.pose(panier('herbes', 20, 5), 226, 278); s.pose(plante(7, 26), 256, 280)
    s.pose(armoire(30, 50, 'bois', 3), 414, 200);
    x0, x1, y0, y1 = 394, 433, 216, 262; t.rect(x0, y0, x1, y1, R['suie'][0]); [t.rect(x0 + 1, y0 + 2 + i * 8, x1, y0 + 7 + i * 8, tons('neuf', .72 - i * .12)[()]) for i in range(5)]; t.rect(x0 - 2, y0 - 2, x0 - 1, y1 + 1, R['bois'][4]); r = Toile(56, 40, 6, 34); [r.rect(x, -16, x + 2, 0, R['bois'][3]) for x in range(0, 42, 7)]; r.rect(-2, -19, 41, -16, R['bois'][4]); r.rect(-2, -19, 41, -19, R['bois'][5]); s.pose(r.contour(), x0 - 2, y1 + 4); s.zones['descendre'] = (388, 210, 436, 268)
    dedans = t.boite(X0, 0, X1, YB) | t.boite(X0 - 76, 34, X1 + 76, 306) | t.boite(X0 - 8, YB, X1 + 8, YB + 20); return s.finir('maison-lisa-etage', dedans)


ARBRES = [(36, 84, 58, 'meleze'), (22, 160, 60, 'epicea'), (40, 246, 62, 'meleze'), (612, 90, 60, 'epicea'), (622, 170, 58, 'meleze'), (606, 250, 62, 'epicea')]


def salle(X0, X1, YH, YS, porte_, g=0, pas=70, arbres=ARBRES, dalles=False):
    """Coquille commune : sol, mur du fond, murs coupés, porte."""
    s = Chalet(); t = s.t; s.pre(arbres, [(30, 300, 22), (612, 310, 20)]); s.chemin([(porte_, YS + 22), (porte_, 340), (porte_ + 110, 350), (640, 346)], 11)
    (s.dalles if dalles else s.plancher)(X0, YH, X1, YS, g); s.mur_face(X0, X1, YH, YH - 20, g, pas); s.coupe(X0 - 8, 12, X1 + 8, 20); s.coupe(X0 - 8, 12, X0 - 1, YS + 8); s.coupe(X1 + 1, 12, X1 + 8, YS + 8); s.mur_bas(X0 - 8, X1 + 8, YS, 16, g); s.seuil(porte_ - 18, porte_ + 18, YS)
    t.ombrer(t.boite(X0, YH, X0 + 3, YS - 1), .22); s.zones['sortie'] = (porte_ - 22, YS - 8, porte_ + 22, YS + 30); return s, t, t.boite(X0 - 8, 12, X1 + 8, YS + 26)


def gens(s, x, y, *a, nom=None, z=None, **k): s.pose(personne(*a, **{'dec': x * .13 % 1, **k}), x, y, nom, z)


def tablee(s, x, y, nom, clients, w=96, plat='fondue'):
    """Table, bancs et convives : ceux du fond de face, ceux de devant de dos."""
    s.pose(banc_long(w - 8), x, y - 40)
    for dx, robe, chev, p, k in clients[0]: s.pose(assis_table(robe, chev, p, 'f', **k), x + dx, y - 28, nom, y - 30)
    def garni(t, a, b, yy):
        for q in range(a + 12, b - 8, 26): assiette(t, q, yy - 14)
        for q in (a + 24, b - 14): chope(t, q, yy - 4)
        if plat == 'fondue': t.peindre(ell(t, 0, yy - 9, 11, 5), R['cuivre'][2]); t.peindre(ell(t, 0, yy - 11, 10, 4), hexa('f8dc98')); t.rect(-3, yy - 4, 3, yy - 2, R['feu'][3]); [t.ligne(d, yy - 12, d * 2, yy - 20, R['neuf'][4]) for d in (-7, 6)]; t.lueurs.append((0, yy - 5, .9))
        else: miche(t, -4, yy - 5, 10, 5); meule_f(t, 16, yy - 6, 8, 6, 'or', True)
    s.pose(table_c(w, 26, 17, garni), x, y, nom); s.pose(banc_long(w - 8), x, y + 17)
    for dx, robe, chev, p, k in clients[1]: s.pose(assis_table(robe, chev, p, 'd', **k), x + dx, y + 16, nom, y + 18)


def auberge():
    s, t, dedans = salle(66, 574, 88, 296, 320, 4, 84)
    s.pose(cheminee_ouverte(108, 70), 142, 108, 'cheminee'); s.pose(vapeur(12, 1, 4), 142, 64, None, 480); s.pose(tas_buches(3, 4), 84, 128); s.pose(respirer(chien_couche(), .3), 156, 142, 'chien')
    fenetre_cimes(t, 236, 66, 34, 30, 'rougeet', True); s.rais.append((222, 94, 32, 56, 26)); banniere_mur(t, 284, 28, 32, 46); s.zones['banniere'] = (278, 24, 322, 78); bouclier_mur(t, 348, 50, 14); s.zones['bouclier'] = (332, 34, 366, 68)
    t.ligne(334, 72, 362, 72, R['bois'][4], 2)
    # comptoir : foudres au mur, aubergiste derrière
    for i, x in enumerate((404, 438, 472)): s.pose(foudre(15), x, 98, 'comptoir')
    etagere(t, 392, 484, 36, 1); jambons(t, 498, 562, 26); s.pose(vaisselier(44), 536, 98, 'comptoir'); gens(s, 440, 136, '6e4734', 'a09590', 1, 'f', nom='comptoir', tablier='f4ece0', barbe=True, bras='hanche'); s.pose(comptoir(130), 456, 158, 'comptoir'); [s.pose(tabouret(), x, 176) for x in (412, 446, 480)]; gens(s, 480, 180, '41664c', '432a26', 1, 'd')
    s.pose(miroir(escalier(8, 8, 6, 16)), 570, 214, 'chambres')
    t.coller(tapis_long(150, 78, 'rougeet', 'lin'), 190, 222); K = dict
    tablee(s, 190, 232, 'fondue', ([(-28, 'b03f2c', '5a392e', 0, K(barbe=True)), (4, 'd9a84a', '7a4a34', 4, K(nattes=True)), (32, '3c4a6c', '2e1c26', 1, K())], [(-18, '6e4734', 'a09590', 0, K()), (18, '5a8560', 'c58227', 0, K())]), 104)
    s.pose(vapeur(26, 3, 5), 190, 204, None, 480)
    tablee(s, 394, 262, 'chasseurs', ([(-22, '41664c', '2e1c26', 1, K(barbe=True)), (18, '8b5f42', '5a392e', 0, K(coiffe='calot', tissu='41664c'))], [(0, '7a4a34', '432a26', 1, K())]), 78, 'pain')
    gens(s, 292, 196, '85353a', 'c58227', 0, 'p', nom='serveuse', jupe=True, tablier='fffaf4', nattes=True, objet='panier', bras='avant')
    v = Toile(60, 74, None, 62); v.coller(tronc_siege(), 0, 0); u = personne('3c4a6c', 'a09590', 0, 'f', barbe=True, bras='avant', coiffe='paille', tissu='b03f2c'); u.a[u.oy - 6:] = 0; v.coller(u, 0, -1); v.peindre(ell(v, 3, -17, 7, 5), R['sorbier'][2]); v.rect(8, -21, 17, -19, R['bois'][2]); o, q = round(2 * vite(2)), round(2 * vite(2, .25)); v.rect(-9 + o, -13 + q, -7 + o, -11 + q, R['laiton'][4]); v.ligne(-8, -12, -3, -15, R['fer'][4]); s.pose(v.contour(), 520, 262, 'vielle')
    gens(s, 552, 270, 'e8743a', '5a392e', 0, 'q', enfant=True); s.pose(tonneau_int(), 88, 284); s.pose(tonneau_int(), 112, 288); s.pose(sac(3), 90, 200); s.pose(plante(4, 24), 480, 290); t.coller(tapis_long(40, 14, 'laiton', 'poutre', False), 320, 287)
    return s.finir('auberge-roc', dedans)


def maison_chasseurs():
    s, t, dedans = salle(76, 564, 92, 296, 320, 6, 82)
    for x, k in ((197, 1.35), (478, 1.15)): bois_cerf_mur(t, x, 68, k)
    s.zones['bois'] = (170, 30, 224, 80); banniere_mur(t, 304, 26, 34, 56); s.zones['banniere'] = (298, 22, 344, 86); peau_mur(t, 260, 58, 40, 50, 'tavaillon'); peau_mur(t, 384, 58, 40, 50, 'pierre'); s.zones['peaux'] = (364, 32, 406, 84)
    s.pose(ratelier(5, 72), 128, 106, 'ratelier'); raquettes_mur(t, 548, 70); crochets(t, 508, 534, 30, ['cape:drapvert', 'corde'])
    s.pose(coffre(38), 236, 108); s.pose(armoire(30, 48, 'bois', 2), 430, 100); s.pose(table_ecriture(), 480, 116, 'registre'); s.pose(tabouret(), 480, 134)
    gens(s, 510, 128, '5a4a6a', 'a09590', 0, 'q', nom='registre', objet='livre', barbe=True)
    # la grande carte des cols
    def carte(t, a, b, y):
        x0, x1, y0, y1 = a + 10, b - 10, y - 34, y - 3; t.rect(x0, y0, x1, y1, R['lin'][4]); t.rect(x0, y1, x1, y1, R['lin'][2]); t.rect(x0, y0, x1, y0, R['lin'][5]); m = t.boite(x0 + 2, y0 + 2, x1 - 2, y1 - 2)
        t.peindre(m & (t.X < x0 + 34 + np.sin(t.Y / 3) * 5), R['mousse'][4]); [t.peindre(m & (np.abs(t.X - cx) * .8 + (cy - 9) < t.Y) & (t.Y < cy), R['granit'][3 + (i % 2)]) for i, (cx, cy) in enumerate(((x0 + 48, y0 + 15), (x0 + 62, y0 + 12), (x0 + 74, y0 + 18), (x0 + 55, y0 + 27), (x0 + 84, y0 + 25)))]
        t.ligne(x0 + 8, y1 - 5, x0 + 40, y0 + 18, R['rougeet'][3]); t.ligne(x0 + 40, y0 + 18, x0 + 70, y0 + 20, R['rougeet'][3]); t.ligne(x0 + 30, y0 + 2, x0 + 38, y1 - 2, R['eau'][2]); [(t.rect(cx, cy - 5, cx, cy, R['bois'][1]), t.rect(cx + 1, cy - 5, cx + 3, cy - 3, c)) for cx, cy, c in ((x0 + 40, y0 + 18, R['rougeet'][3]), (x0 + 70, y0 + 20, R['drapbleu'][3]), (x0 + 14, y0 + 22, R['drapvert'][3]))]
        bougie(t, a + 5, y - 22, 6); bougie(t, b - 5, y - 10, 5); t.ligne(b - 26, y - 1, b - 12, y - 7, R['fer'][5], 2)
    t.coller(tapis_peau(150, 'brune'), 320, 214); gens(s, 284, 184, '41664c', '2e1c26', 1, 'f', nom='carte', z=186, barbe=True, bras='avant'); gens(s, 346, 182, '8b5f42', 'b5502a', 0, 'f', nom='carte', z=185, chale='41664c', nattes=True); s.pose(table_c(116, 38, 18, carte), 316, 226, 'carte'); gens(s, 264, 226, '6e4734', '5a392e', 1, 'p', nom='carte', coiffe='calot', tissu='41664c', bras='avant')
    s.pose(lustre(26), 316, 128, None, 400)
    # les chiens, l'atelier, le coin repos
    s.pose(respirer(chien_couche(), .3), 128, 170, 'chiens'); s.pose(grand_chien('5a4a48'), 178, 178, 'chiens'); s.pose(grand_chien('a87b54'), 108, 206, 'chiens'); bo = Toile(20, 14, None, 10); bol(bo, 0, 0, 'brune', R['cuivre'][3]); s.pose(bo.contour(), 152, 198)
    s.pose(etabli(64), 118, 284, 'atelier'); s.pose(baquet_fleches(8, 2), 168, 284, 'atelier'); s.pose(meule(), 204, 288, 'atelier')
    s.pose(banc_long(72), 484, 188); s.pose(table_c(82, 24, 17, lambda t, a, b, y: (chope(t, a + 14, y - 4), chope(t, b - 14, y - 8), miche(t, 0, y - 6, 9, 4), [t.rect(-22 + i * 5, y - 3, -20 + i * 5, y - 1, R['lin'][5]) for i in range(3)])), 484, 226, 'repos')
    s.pose(assis_table('85353a', '432a26', 1, 'f', bras='avant'), 470, 200, 'repos', 198); s.pose(assis_table('d9a84a', 'c58227', 0, 'f', barbe=True), 500, 200, 'repos', 198); s.pose(tonneau_int(), 540, 284); s.pose(sac(5), 514, 286); s.pose(panier('champi', 22, 4), 480, 286); s.pose(tas_buches(4, 3), 432, 286); s.pose(mannequin_cible(15), 256, 288, 'cible')
    return s.finir('maison-chasseurs', dedans)


def facteur():
    s, t, dedans = salle(66, 420, 92, 296, 240, 8, 72, [(30, 90, 58, 'meleze'), (22, 180, 60, 'epicea'), (36, 262, 60, 'meleze'), (470, 74, 60, 'epicea'), (616, 86, 64, 'meleze'), (560, 60, 56, 'meleze'), (628, 170, 58, 'epicea')])
    # bois qui sèche au mur, arcs finis
    for i in range(9): x = 84 + i * 8; t.ligne(x, 80, x + 2, 34 + i % 3 * 3, R[('neuf', 'laiton', 'bois')[i % 3]][3], 3); t.ligne(x, 80, x + 2, 34 + i % 3 * 3, R[('neuf', 'laiton', 'bois')[i % 3]][5])
    t.rect(80, 44, 158, 46, R['bois'][3]); t.rect(80, 74, 158, 76, R['bois'][3]); s.zones['bois'] = (78, 30, 162, 84)
    fenetre_cimes(t, 196, 66, 34, 30, 'laiton'); s.rais.append((182, 98, 32, 60, 26)); [arc_mur(t, x, 56, h, c, f) for x, h, c, f in ((236, 50, 'neuf', False), (256, 46, 'brune', False), (276, 52, 'laiton', True), (296, 40, 'bois', False))]; s.zones['arcs'] = (230, 26, 314, 86); [t.ligne(326 + i * 5, 34, 327 + i * 5, 66, R['lin'][4 - i % 3]) for i in range(6)]; t.rect(322, 32, 358, 34, R['bois'][4]); s.zones['cordes'] = (320, 28, 362, 70)
    p = Toile(60, 84, None, 70); bloc(p, -20, 20, 14, 14, 'granit', 'granit', 3); mur_pierre_int(p, p.boite(-20, -14, 20, 0), 4); q = p.boite(-9, -11, 9, -1); p.peindre(q, R['feu'][1]); p.peindre(q & (p.Y > -8 + alea(p.X, IMAGE // 2, 2) * 4), R['feu'][3]); p.rect(-10, -36, 8, -26, R['cuivre'][3]); p.rect(-10, -36, 8, -35, R['cuivre'][5]); p.rect(-8, -37, 6, -36, R['laiton'][1]); p.ligne(3, -36, 11, -46, R['bois'][4], 2); p.rect(13, -70, 18, -28, R['fer'][2]); p.rect(13, -70, 13, -28, R['fer'][4]); p.lueurs.append((0, -6, 2.0 + .10 * round(1.4 * vite(1)))); s.pose(p.contour(), 388, 112, 'colle'); s.pose(vapeur(20, 1), 386, 76, None, 480)
    # banc à courber
    b = Toile(130, 70, None, 56); bloc(b, -48, 48, 18, 16, 'neuf', 'bois', 2); [b.rect(x, -40, x + 4, -32, R['bois'][2]) for x in (-34, -4, 26)]
    for x in range(-42, 43): y = -38 - round(9 * (1 - (x / 42) ** 2)); b.rect(x, y, x, y + 3, R['neuf'][4]); b.pt(x, y + 3, R['neuf'][1])
    b.rect(-6, -52, 6, -44, R['fer'][3]); b.rect(-6, -52, 6, -51, R['fer'][5]); [b.pt(-40 + i * 9, -22 - i % 3, R['neuf'][5]) for i in range(9)]; gens(s, 236, 156, '6e4734', '7a4a34', 0, 'f', nom='courbe', z=158, tablier='543330', bras='avant', barbe=True); s.pose(b.contour(), 236, 186, 'courbe')
    s.pose(etabli(70), 116, 172, 'etabli'); s.pose(tabouret(), 120, 190); s.pose(seau(), 164, 176)
    def plumes(t, a, b, y):
        for i in range(12): x, yy = a + 6 + i % 6 * 6, y - 4 - i // 6 * 9; c = (R['lin'][5], R['brune'][3], R['sorbier'][3], R['drapbleu'][3])[i % 4]; t.ligne(x, yy, x + 3, yy - 5, c, 2); t.pt(x, yy + 1, R['lin'][2])
        [t.ligne(b - 26, y - 4 - i * 4, b - 4, y - 6 - i * 4, R['neuf'][4]) for i in range(4)]; bougie(t, b - 34, y - 14, 5)
    s.pose(table_c(76, 24, 17, plumes), 358, 196, 'plumes'); gens(s, 358, 170, '5a8560', 'c58227', 0, 'f', nom='plumes', z=172, tablier='f4ece0', nattes=True, bras='avant', enfant=False); s.pose(baquet_fleches(8, 1), 404, 200, 'plumes')
    s.pose(coffre(36), 92, 284); s.pose(baquet_fleches(6, 3), 126, 286); s.pose(tas_buches(4, 3), 166, 286); t.coller(tapis_long(38, 14, 'laiton', 'poutre', False), 240, 287)
    pt = Toile(30, 50, None, 42); arc_mur(pt, -4, -18, 30, 'laiton'); pt.rect(-10, -3, 12, 0, R['bois'][3]); pt.rect(-10, -3, 12, -3, R['bois'][5])
    s.pose(pt.contour(), 384, 286, 'petit-arc'); s.pose(respirer(chat_roule(), .6), 330, 284, 'chat')
    # pas de tir, dehors, à droite
    m = t.boite(446, 130, 640, 286); n = alea(t.X // 6, t.Y // 4, 3) * .5 + alea(t.X // 2, t.Y // 2, 5) * .5; t.peindre(m & (n > .1) & (np.abs(t.Y - 208) < 70 + n * 10), tons('sentier', .40 + n * .32)); s.passage(421, 428, 228, 262, 8); s.zones['tir'] = (440, 130, 632, 290)
    s.pose(mannequin_cible(19), 600, 196, 'tir'); s.pose(mannequin_cible(15), 556, 160); ap = Toile(70, 70, None, 60); ap.coller(personne('3c4a6c', '2e1c26', 1, 'p', bras='avant'), 0, 0); arc_mur(ap, 6, -16, 34, 'neuf'); s.pose(ap.contour(), 470, 256, 'tir'); s.pose(baquet_fleches(5, 4), 448, 282); [s.pose(rocher_m(r, i), x, y) for i, (x, y, r) in enumerate(((620, 262, 24), (586, 284, 16)))]
    return s.finir('facteur-arcs', dedans | t.boite(428, 120, 640, 290))


def cave():
    """La cave à fromages : fruitière à gauche, galerie d'affinage creusée dans le rocher à droite."""
    s = Chalet(); t = s.t; t.peindre(np.ones((H, W), bool), tons('granit', np.clip(roche(t.X, t.Y, 3, (34, 40), (11, 12)) * .62, 0, .99))); X0, X1, YH, YS = 74, 566, 92, 292
    s.dalles(X0, YH, X1, YS, 7); t.ombrer(t.boite(X0, YH, X1, YS), .14, (30, 34, 70)); m = t.boite(X0, 24, X1, YH - 1); t.peindre(m, tons('granit', np.clip(roche(t.X, t.Y, 8, (26, 24), (9, 8)) * .9, 0, .99))); t.ombrer(t.boite(X0, 24, X1, 34), .35); t.ombrer(t.boite(X0, YH, X1, YH + 5), .4); s.coupe(X0 - 8, 16, X1 + 8, 24); s.coupe(X0 - 8, 16, X0 - 1, YS + 8); s.coupe(X1 + 1, 16, X1 + 8, YS + 8); s.mur_bas(X0 - 8, X1 + 8, YS, 16, 3); s.seuil(188, 224, YS); s.zones['sortie'] = (184, 284, 228, 322)
    for x in (270, 410): mur_pierre_int(t, t.boite(x, 24, x + 13, YH + 3), 5, .10); t.rect(x + 13, 24, x + 13, YH + 3, R['granit'][0]); t.rect(x - 3, 24, x + 16, 31, R['granit'][5]); t.rect(x - 3, YH - 3, x + 16, YH + 3, R['granit'][4])            # piliers
    s.pose(grand_chaudron(28), 144, 172, 'chaudron'); s.pose(vapeur(38, 2, 12), 144, 130, None, 480); gens(s, 206, 172, 'f4ece0', '5a392e', 1, 'q', nom='chaudron', tablier='fffaf4', coiffe='calot', tissu='f4ece0', bras='avant')
    fenetre_cimes(t, 236, 66, 26, 24, None); s.rais.append((224, 98, 26, 60, 24)); etagere(t, 84, 124, 50, 2)
    for i, (x, n) in enumerate(((342, 3), (491, 3))): s.pose(rayon_fromages(112 if i == 0 else 130, 4, i * 3), x + 5, 100, 'affinage')
    s.pose(rayon_fromages(96, 3, 5), 372, 210, 'affinage'); s.pose(rayon_fromages(96, 3, 8), 492, 210, 'affinage')
    s.pose(presse(), 246, 190, 'presse')
    def sel(t, a, b, y):
        for i in range(4): meule_f(t, a + 14 + i * 21, y - 6, 9, 6, 'crepi' if i > 1 else 'lin')
        t.peindre(ell(t, b - 12, y - 3, 7, 3), R['bois'][2]); t.peindre(ell(t, b - 12, y - 4, 5.6, 2.2), hexa('ffffff'))
    gens(s, 392, 252, '3c4a6c', 'c58227', 0, 'f', nom='sel', z=244, jupe=True, tablier='fffaf4', coiffe='foulard', tissu='b03f2c', bras='avant'); s.pose(table_c(108, 26, 18, sel), 392, 276, 'sel')
    for i, (x, y) in enumerate(((94, 226), (110, 232), (92, 246), (128, 228))): s.pose(bidon(i), x, y, 'lait')
    s.pose(tonneau_int(), 96, 284); s.pose(seau(), 122, 286); s.pose(tas_buches(3, 3), 152, 284); s.pose(respirer(chat_roule(), .6), 300, 284, 'chat'); s.pose(bac_meules(), 500, 280, 'brouette')
    for x, y in ((276, 44), (416, 44)): t.rect(x, y, x + 1, y + 6, R['fer'][3]); t.rect(x - 3, y + 6, x + 4, y + 16, R['fer'][2]); t.rect(x - 2, y + 7, x + 3, y + 15, R['feu'][4]); t.lueurs.append((x, y + 11, 2.2))
    return s.finir('cave-fromages', t.boite(X0 - 8, 16, X1 + 8, YS + 26))


def bac_meules():
    """Brouette de meules prêtes à partir pour les villages voisins."""
    t = toile(80, 50); [t.ligne(x, -4, x + 22, -10, R['bois'][3], 3) for x in (20,)]; bois_tex(t, t.boite(-26, -16, 22, -6), 'bois', 3, 5, False, .5); t.rect(-26, -17, 22, -16, R['bois'][5]); d = np.hypot(t.X + 24, t.Y + 6); t.peindre((d < 8) & (d > 5), R['bois'][1]); t.peindre(d <= 5, R['bois'][3]); t.rect(12, -6, 14, 0, R['bois'][2])
    for x, y in ((-14, -17), (6, -17), (-4, -24)): meule_f(t, x, y, 10, 7, 'or' if y < -20 else 'laiton')
    return t.contour()


SCENES_ = {'maison-lisa-rdc': maison_lisa_rdc, 'maison-lisa-etage': maison_lisa_etage, 'auberge-roc': auberge, 'maison-chasseurs': maison_chasseurs, 'facteur-arcs': facteur, 'cave-fromages': cave}
if __name__ == '__main__':
    os.makedirs(SORTIE, exist_ok=True); F = f'{SORTIE}/zones-interieurs-roc.json'; Z = json.load(open(F)) if os.path.exists(F) else {}
    for nom in sys.argv[2:] or SCENES_: Z[nom] = SCENES_[nom]()
    json.dump(Z, open(F, 'w'), indent=1)
