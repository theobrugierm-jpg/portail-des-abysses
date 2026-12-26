# Intérieur de la maison d'Elodie (Combe-aux-Hêtres), toit retiré : rez-de-chaussée et chambre à l'étage.
# Usage : python3 outils/village/interieur_elodie.py <dossier de sortie>
# Écrit maison-elodie-rdc.png et maison-elodie-etage.png (640×360 dessinés ×3 = 1920×1080) + zones-interieur.json (en %).
# Le plan suit la façade du village : aile à pignon à gauche (porte, balcon), corps principal à droite (porche, cheminée, remise à bois).
import sys, os, json
from mobilier import *

SORTIE = sys.argv[1] if len(sys.argv) > 1 else '.'
ICI = os.path.dirname(os.path.abspath(__file__)); W, H, HM = 640, 360, 52        # HM = hauteur des murs vus de face
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])


class Scene:
    def __init__(s): s.t = Toile(W, H, 0, 0); s.obj = []; s.zones = {}; s.lueurs = []; s.rais = []

    # ---- sols et murs ----
    def herbe(s):
        t = s.t; m = np.ones((H, W), bool); n = alea(t.X // 24, t.Y // 16, 3) * .3 + alea(t.X // 7, t.Y // 5, 4) * .3 + alea(t.X // 2, t.Y // 2, 5) * .4
        t.peindre(m, tons('herbe', .22 + n * .42)); br = alea(t.X, t.Y // 3, 8) > .965; t.peindre(br, R['herbe'][4])
        for i in range(150):
            x, y = int(alea(i, 1) * W), int(alea(i, 2) * H); c = FLEURS[i % 5]; t.pt(x, y, c); t.pt(x + 1, y, c); t.pt(x, y + 1, R['herbe'][1])

    def chemin(s, pts, l):
        t = s.t; d = np.full((H, W), 1e9)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            k = np.clip(((t.X - x0) * (x1 - x0) + (t.Y - y0) * (y1 - y0)) / max(1, (x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1); d = np.minimum(d, np.hypot(t.X - x0 - k * (x1 - x0), t.Y - y0 - k * (y1 - y0)))
        d = d + (alea(t.X // 3, t.Y // 3, 6) - .5) * 5; t.peindre(d < l + 2, R['herbe'][1]); m = d < l; t.peindre(m, tons('chemin', .55 + (alea(t.X // 5, t.Y // 3, 7) - .5) * .35))

    def plancher(s, x0, y0, x1, y1, g=0, r='plancher', lum=0):
        t = s.t; m = t.boite(x0, y0, x1, y1); l = np.floor_divide(t.Y, 9); v = np.mod(t.Y, 9); dec = t.X + (alea(l, 0, g) * 90).astype(int); c = np.floor_divide(dec, 62); u = np.mod(dec, 62)
        val = .56 + lum + (alea(l, c, g) - .5) * .20 + np.where(v == 0, .07, 0) - np.where(v == 8, .24, 0) - np.where(u == 61, .24, 0) - (alea(dec // 9, t.Y, g + 1) > .82) * .07 + (alea(dec // 6, t.Y, g + 2) > .9) * .06
        t.peindre(m, tons(r, val)); t.peindre(m & (v == 4) & ((u == 2) | (u == 58)), R[r][0])

    def dalles(s, x0, y0, x1, y1, g=0):
        t = s.t; m = t.boite(x0, y0, x1, y1); l = np.floor_divide(t.Y, 13); v = np.mod(t.Y, 13); dec = t.X + (alea(l, 0, g) * 20).astype(int); c = np.floor_divide(dec, 20); u = np.mod(dec, 20)
        t.peindre(m, tons('pave', .60 + (alea(l, c, g) - .5) * .26 + np.where((v == 0) | (u == 0), .08, 0) - np.where((v == 12) | (u == 19), .30, 0) + (alea(t.X, t.Y, g + 2) - .5) * .07))

    def mur_face(s, x0, x1, yb, h=HM, g=0, pas=44, teinte='crepi', plinthe=9):
        """Mur vu de face, pied en yb (exclu)."""
        t = s.t; y0 = yb - h; m = t.boite(x0, y0, x1, yb - 1); val = .76 + (alea(t.X // 6, t.Y // 4, g) - .5) * .09 + (alea(t.X, t.Y, g + 1) > .96) * -.10 - (t.Y - y0 < 7) * .12
        t.peindre(m, tons(teinte, val)); mp = t.boite(x0, yb - plinthe, x1, yb - 1); l = np.floor_divide(t.Y - yb, 5); d = t.X + (alea(l, 1, g) * 9).astype(int); u, v = np.mod(d, 11), np.mod(t.Y - yb, 5)
        t.peindre(mp, tons('pierre', .54 + (alea(l, d // 11, g) - .5) * .28 + (v == 0) * .12 - ((v == 4) | (u == 10)) * .28)); t.rect(x0, yb - plinthe - 2, x1, yb - plinthe - 1, R['poutre'][4]); t.rect(x0, yb - plinthe - 1, x1, yb - plinthe - 1, R['poutre'][1])
        n = max(1, round((x1 - x0) / pas))
        for i in range(n + 1):
            x = round(x0 + (x1 - x0 - 5) * i / n); bois_tex(t, t.boite(x, y0, x + 5, yb - 1), 'poutre', x, 6, True, .62); t.rect(x, y0, x, yb - 1, R['poutre'][5]); t.rect(x + 5, y0, x + 5, yb - 1, R['poutre'][1]); t.ombrer(t.boite(x + 6, y0, x + 7, yb - plinthe - 3), .16)
        bois_tex(t, t.boite(x0, y0, x1, y0 + 5), 'poutre', g, 6, False, .60); t.rect(x0, y0 + 5, x1, y0 + 5, R['poutre'][0]); t.ombrer(t.boite(x0, y0 + 6, x1, y0 + 9), .2)
        t.ombrer(t.boite(x0, yb, x1, yb + 5), .30); t.ombrer(t.boite(x0, yb, x1, yb + 2), .22)

    def coupe(s, x0, y0, x1, y1):
        """Dessus d'un mur coupé."""
        t = s.t; t.rect(x0, y0, x1, y1, R['poutre'][2]); m = t.boite(x0 + 1, y0 + 1, x1 - 1, y1 - 1); t.peindre(m, tons('poutre', .72 + (alea(t.X // 5, t.Y // 5, 3) - .5) * .12)); t.rect(x0, y0, x1, y0, R['poutre'][5]); t.rect(x0, y0, x0, y1, R['poutre'][5])
        t.rect(x1, y0, x1, y1, R['poutre'][0]); t.rect(x0, y1, x1, y1, R['poutre'][0])

    def mur_bas(s, x0, x1, y, h=15, g=0):
        """Mur de devant, coupé bas : dessus puis petite façade extérieure, avec son ombre dans l'herbe."""
        t = s.t; m = t.boite(x0, y, x1, y + 8 + h); s.coupe(x0, y, x1, y + 8); f = t.boite(x0, y + 9, x1, y + 8 + h); mur_crepi(t, f, 'crepi', g); mur_pierre(t, t.boite(x0, y + 1 + h, x1, y + 8 + h), g)
        for x in range(x0, x1 - 3, 26): t.rect(x, y + 9, x + 3, y + h, R['poutre'][3])
        t.rect(x1 - 3, y + 9, x1, y + 8 + h, R['poutre'][2]); t.rect(x0, y + 9 + h, x1, y + 9 + h, ENCRE); t.ombrer(t.boite(x0 + 3, y + 10 + h, x1 + 6, y + 15 + h), .34)

    def seuil(s, x0, x1, y, h=15):
        """Ouverture dans le mur de devant, avec sa marche."""
        t = s.t; s.dalles(x0, y - 1, x1, y + 8 + h, 3)
        for a, b in ((x0 - 4, x0 - 1), (x1 + 1, x1 + 4)): t.rect(a, y - 2, b, y + 8 + h, R['poutre'][3]); t.rect(a, y - 2, a, y + 8 + h, R['poutre'][5]); t.rect(b, y - 2, b, y + 8 + h, R['poutre'][0])
        t.rect(x0 - 3, y + 9 + h, x1 + 3, y + 14 + h, R['pierre'][4]); t.rect(x0 - 3, y + 9 + h, x1 + 3, y + 9 + h, R['pierre'][5]); t.rect(x0 - 3, y + 13 + h, x1 + 3, y + 15 + h, R['pierre'][1])

    def passage(s, x0, x1, ya, yb, g=0):
        """Porte ouverte dans un mur vu de côté : bout du mur au nord (face), sol, puis le mur reprend."""
        t = s.t; s.plancher(x0, ya, x1, yb, g); t.rect(x0, ya - HM, x1, ya - 1, R['poutre'][3]); bois_tex(t, t.boite(x0, ya - HM, x1, ya - 1), 'poutre', 3, 6, True, .55); t.rect(x0, ya - HM, x1, ya - HM, R['poutre'][5]); t.rect(x0, ya - 1, x1, ya - 1, R['poutre'][0]); t.rect(x1, ya - HM, x1, ya - 1, R['poutre'][0]); t.ombrer(t.boite(x0, ya, x1, ya + 4), .35)

    # ---- objets ----
    def poser(s, t, x, y, z=None, zone=None): s.obj.append(((y if z is None else z), x, y, t))

    def finir(s, nom, dedans=None):
        t = s.t; t.a[..., 3] = 255
        for x, y, w, h, dx in s.rais:                      # carrés de soleil au sol, sous les fenêtres (les meubles se posent dessus)
            q = (t.Y - y) / h; m = (q >= 0) & (q <= 1) & (t.X >= x + dx * q) & (t.X <= x + w + dx * q) & (np.abs(t.X - x - w / 2 - dx * q) > 1.2) & (np.abs(q - .5) > .04)
            m &= BAYER[t.Y % 4, t.X % 4] / 16 < 1.25 - q * .75; c = t.a[m, :3].astype(int); t.a[m, :3] = c + (((np.array([255, 236, 170]) - c) * 74) >> 8)
        s.obj.sort(key=lambda o: o[0])
        for z, x, y, o in s.obj:                           # ombre de contact, décalée vers la droite
            if z < 0 or z >= 480: continue                 # 480 et plus : vapeur, poussière, sans ombre
            al = o.a[max(0, o.oy - 9):o.oy + 2, :, 3].any(0); xs = np.nonzero(al)[0]
            if len(xs): a, b = xs[0] - o.ox + x, xs[-1] - o.ox + x; m = (((t.X - (a + b) / 2 - 2) / ((b - a) / 2 + 4)) ** 4 + ((t.Y - y + 2) / 5.5) ** 2) < 1; t.ombrer(m, .30)
        for z, x, y, o in s.obj: t.coller(o, x, y)
        L = t.lueurs + s.lueurs; a = t.a[..., :3].astype(np.int32); bay = BAYER[t.Y % 4, t.X % 4] / 16
        if dedans is not None:                             # l'extérieur recule un peu pour laisser la vedette à la maison
            d = ~dedans; a[d] = (a[d] * 168 + np.array([46, 62, 84]) * 88) >> 8
        for x, y, f in L:                                  # halo du feu et des bougies, en paliers tramés
            r = 20 * f ** .95; q = np.clip(1 - np.hypot((t.X - x) / r, (t.Y - y) / (r * .85)), 0, 1); n = np.floor(q * 5 + bay * .9) / 5; a += ((np.array([255, 176, 84]) - a) * (n * (66 if f > 2 else 80)).astype(int)[..., None]) >> 8
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); img.resize((W * 3, H * 3), Image.NEAREST).convert('P', palette=Image.ADAPTIVE, colors=256, dither=0).save(f'{SORTIE}/{nom}.png'); return img


def sprite(chemin, ox, oy, miroir=False):
    im = Image.open(os.path.join(ICI, '..', '..', chemin)).convert('RGBA'); a = np.array(im); t = Toile(im.width, im.height, ox, oy); t.a = a[:, ::-1].copy() if miroir else a; return t


def rez_de_chaussee():
    s = Scene(); t = s.t; s.herbe(); s.chemin([(134, 344), (180, 356), (330, 350), (452, 312)], 11); s.chemin([(330, 350), (640, 346)], 9)
    AX0, AX1, BX0, BX1 = 90, 224, 234, 552                 # aile (chambre des parents + atelier) et grande salle
    YH, YC, YA, YS = 72, 164, 214, 276                     # pied du mur du fond, cloison, pied de cloison, bas de la grande salle
    # remise à bois, contre le mur de droite
    s.plancher(561, 85, 606, 214, 9, 'plancher', -.22); s.mur_bas(560, 608, 210, 8, 4); s.coupe(604, 84, 609, 216); s.coupe(560, 78, 609, 84)
    for y, n in ((128, 4), (164, 4), (200, 4)): s.poser(tas_buches(n, 4), 582, y)
    # sols
    s.plancher(AX0, YH, AX1, YC, 1); s.dalles(AX0, YA, AX1, 320, 1); s.plancher(BX0, YH, BX1, YS, 2); s.dalles(486, YH, BX1, 186, 5); t.rect(485, YH, 485, 187, R['poutre'][2]); t.rect(485, 187, BX1, 187, R['poutre'][2])
    # murs du fond
    s.mur_face(AX0, AX1, YH, g=3, pas=45, teinte='rose'); s.mur_face(BX0, BX1, YH, g=4, pas=46); s.mur_face(AX0, AX1, YA, YA - YC - 1, 6, 45, 'ocre')
    s.coupe(AX0 - 8, 12, BX1 + 8, 20); s.coupe(AX0, YC - 7, AX1, YC)
    # murs de côté et de devant
    s.coupe(AX0 - 8, 12, AX0 - 1, 328); s.coupe(AX1 + 1, 12, BX0 - 1, YS + 8); s.coupe(BX1 + 1, 12, BX1 + 8, YS + 8)
    s.passage(AX1 + 1, BX0 - 1, 124, 152, 2); s.passage(AX1 + 1, BX0 - 1, 240, 268, 2)
    s.coupe(AX1 + 1, 284, BX0 - 1, 328)
    s.mur_bas(AX0 - 8, BX0 - 1, 320, 15, 2); s.mur_bas(BX0, BX1 + 8, YS, 15, 3); s.seuil(120, 148, 320); s.seuil(436, 468, YS)
    t.ombrer(t.boite(AX0, YH, AX0 + 3, YC - 8), .22); t.ombrer(t.boite(AX0, YA, AX0 + 3, 319), .22); t.ombrer(t.boite(BX0, YH, BX0 + 3, YS - 1), .22)
    # ---- grande salle ----
    fenetre_int(t, 329, 56, 26, 27, 'drapvert', True); s.rais.append((318, YH + 4, 26, 52, 24))
    s.poser(escalier(), 240, YH + 16); s.poser(cheminee_int(), 398, YH + 14)
    s.poser(tas_buches(3, 4), 450, YH + 9); s.poser(vaisselier(40), 496, YH + 5)
    herbes(t, 440, 476, 27, 0)
    fenetre_int(t, 536, 52, 20, 22, 'rougeet', True)
    s.poser(plan_cote(82), 538, YH + 104)
    t.coller(tapis_ovale(34, 15, 'drapbleu', 'lin', 'drapvert'), 390, 110); t.coller(tapis_long(176, 86), 378, 198)
    s.poser(banc_long(92), 378, 169); s.poser(table_dressee(), 378, 222); s.poser(banc_long(92), 378, 240)
    s.poser(fauteuil('rougeet', 1), 338, 122); s.poser(chien_couche(), 396, 118); s.poser(lievre_panier(), 446, 116); s.poser(tabouret(), 470, 134)
    s.poser(sprite('outils/sprites-ia/elodie-f1.png', 32, 60), 278, 190)
    s.poser(coffre(), 262, 268 - 2); s.poser(plante(3, 28), 300, 268); s.poser(panier('laine', 20, 2), 326, 268)
    s.poser(tonneau_int(pomme=True), 538, 230); s.poser(tonneau_int(), 516, 250); s.poser(sac(1), 540, 258); s.poser(sac(4), 526, 270); s.poser(seau(), 508, 172)
    t.coller(tapis_long(34, 16, 'mousse', 'laiton', False), 452, 265); s.poser(balai(), 482, 270)
    # ---- chambre des parents ----
    fenetre_int(t, 121, 54, 24, 24, 'drapbleu'); s.rais.append((110, YH + 4, 24, 46, 14)); cadre(t, 200, 32, 17, 14, 'arbre')
    t.coller(tapis_ovale(38, 13, 'drapbleu', 'lin', 'drapbleu'), 170, 142)
    s.poser(armoire(26, 50), 208, YH + 7); s.poser(lit(48, 54, 'drapbleu', 2), 166, 131); s.poser(coffre(30, 'brune', 'laiton'), 110, YH + 14); s.poser(panier('laine', 18, 7), 106, 148)
    # ---- atelier ----
    hache_mur(t, 113, 206, 34); hache_mur(t, 128, 204, 28, False); scie_mur(t, 145, 180, 28); corde_mur(t, 194, 187); etagere(t, 142, 176, 201, 2)
    s.poser(etabli(58), 122, YA + 24); s.poser(panier('champi', 22, 1), 172, YA + 14); s.poser(panier('herbes', 18, 3), 194, YA + 12)
    s.poser(meule(), 192, 314); s.poser(bottes(), 164, 314); s.poser(tas_buches(3, 3), 105, 314 - 2)
    t.coller(tapis_long(30, 14, 'laiton', 'poutre', False), 134, 309)
    # ---- dehors ----
    for i, (x, y, r, c) in enumerate(((66, 345, 11, 'lierre'), (84, 350, 9, 'rosee'), (176, 351, 8, 'hetre'), (214, 352, 11, 'lierre'), (258, 312, 11, 'rosee'), (290, 312, 12, 'hetre'), (330, 312, 10, 'lierre'), (376, 312, 11, 'blanc'), (412, 312, 9, 'hetre'), (496, 312, 11, 'lierre'), (532, 312, 12, 'rosee'), (566, 306, 10, 'hetre'))): s.poser(buisson(r, c, i, FLEURS[i % 5] if i % 2 == 0 else None), x, y)
    for i, (x, y, r, c) in enumerate(((26, 60, 26, 'hetre'), (58, 28, 20, 'tendre'), (30, 150, 24, 'fonce'), (18, 236, 22, 'hetre'), (622, 60, 26, 'hetre'), (590, 34, 20, 'fonce'), (628, 262, 22, 'tendre'))): s.poser(arbre(r, c, 40 + i), x, y + 20)
    t2 = Toile(60, 46, None, 38); bois_tex(t2, t2.boite(-12, -12, 11, 0), 'bois', 3, 5, True, .5); t2.peindre(ell(t2, 0, -13, 12, 5), R['neuf'][4]); t2.peindre(ell(t2, 0, -13, 7, 2.8), R['neuf'][3]); t2.ligne(3, -17, 18, -32, R['neuf'][2], 3); t2.rect(-5, -23, 5, -15, R['fer'][5]); t2.rect(-5, -23, -4, -15, hexa('fffaf4')); t2.rect(4, -23, 5, -15, R['fer'][3]); s.poser(t2.contour(), 52, 316)
    dedans = t.boite(AX0 - 8, 12, BX0 - 1, 344) | t.boite(BX0, 12, BX1 + 8, 300) | t.boite(560, 78, 609, 222)
    s.zones = {'cheminee': (358, 18, 440, 94), 'table': (320, 154, 436, 242), 'fauteuil': (318, 78, 360, 124), 'cuisine': (476, 18, 553, 178), 'escalier': (238, 14, 308, 90), 'convalescent': (428, 88, 464, 118), 'chambre-parents': (90, 20, 224, 156), 'atelier': (90, 166, 224, 318), 'porche': (432, 274, 472, 306)}
    s.finir('maison-elodie-rdc', dedans=dedans); return s.zones


def etage():
    """La chambre d'Elodie, sous le toit de chaume de l'aile : pignon au fond, balcon devant."""
    s = Scene(); t = s.t; s.herbe(); s.chemin([(230, 360), (420, 352), (640, 346)], 9)
    X0, X1, YF, YB = 212, 428, 104, 282; C = (X0 + X1) // 2
    # toit du corps principal, à droite, plus bas
    m = t.boite(X1 + 60, 72, 640, 292); couvrir(t, m, 'chaume', t.X + 200, t.Y - 40, .02, 3, .14); t.rect(X1 + 60, 292, 640, 295, R['chaume'][0]); t.ombrer(t.boite(X1 + 60, 296, 640, 304), .35); t.rect(X1 + 60, 70, 640, 72, R['chaume'][5]); t.ombrer(t.boite(X1 + 60, 72, X1 + 84, 295), .32)
    ch = Toile(60, 90, None, 78); mur_pierre(ch, ch.boite(-16, -52, 16, 0), 4); ch.ombrer(ch.boite(9, -52, 16, 0), .3); ch.rect(-19, -57, 19, -51, R['pierre'][4]); ch.rect(-19, -57, 19, -57, R['pierre'][5]); ch.rect(-9, -62, 9, -57, R['tuile'][2]); ch.rect(-9, -62, -4, -57, R['tuile'][4]); s.poser(ch.contour(), 566, 128)
    # versants du toit de l'aile, ouverts en deux
    for s_, a, b in ((-1, X0 - 66, X0 - 9), (1, X1 + 9, X1 + 66)):
        m = t.boite(a, 34, b, 296); couvrir(t, m, 'chaume', t.Y + 300, (X0 - t.X if s_ < 0 else t.X - X1), .14 if s_ < 0 else -.10, 5, .14)
        e = a if s_ < 0 else b; t.rect(min(e, e - s_ * 2), 34, max(e, e - s_ * 2), 296, R['chaume'][0]); t.rect(a, 34, b, 36, R['chaume'][5]); t.rect(a, 294, b, 298, R['chaume'][0]); t.ombrer(t.boite(a + 4, 299, b + 6, 306), .35)
        q = b if s_ < 0 else a; t.rect(min(q, q + s_ * 3), 34, max(q, q + s_ * 3), 296, R['chaume'][1])
    # sol, mur du fond en pignon
    s.plancher(X0, YF, X1, YB, 4, 'plancher', .04); s.mur_face(X0, X1, YF, 84, 5, 72)
    for y in (YF - 46,): bois_tex(t, t.boite(X0, y, X1, y + 4), 'poutre', 4, 5, False, .62); t.rect(X0, y + 5, X1, y + 5, R['poutre'][0])
    pente = lambda x: (np.abs(x - C) / ((X1 - X0) / 2)) * 62 - 6                                          # rampants : la chaume et les chevrons ferment le haut
    yp = YF - 84 + pente(t.X); m = t.boite(X0, 0, X1, YF - 1) & (t.Y < yp); couvrir(t, m, 'chaume', t.X + 90, t.Y, -.18, 8, 0); t.peindre(t.boite(X0, 0, X1, YF - 1) & (t.Y >= yp) & (t.Y < yp + 7), R['poutre'][3]); t.peindre(t.boite(X0, 0, X1, YF - 1) & (np.abs(t.Y - yp - .5) < 1), R['poutre'][5]); t.peindre(t.boite(X0, 0, X1, YF - 1) & (np.abs(t.Y - yp - 7) < 1), R['poutre'][0])
    t.ombrer(t.boite(X0, 0, X1, YF - 1) & (t.Y > yp + 7) & (t.Y < yp + 12), .25)
    s.coupe(X0 - 8, 34, X0 - 1, YB + 8); s.coupe(X1 + 1, 34, X1 + 8, YB + 8)
    # mur de devant et porte-fenêtre du balcon
    s.coupe(X0 - 8, YB, X1 + 8, YB + 8); bx0, bx1 = C - 62, C + 62
    bois_tex(t, t.boite(bx0, YB + 9, bx1, YB + 38), 'neuf', 6, 8, True, .42); t.ombrer(t.boite(bx0, YB + 9, bx1, YB + 13), .35)
    for a, b in ((X0 - 8, bx0 - 1), (bx1 + 1, X1 + 8)): mur_crepi(t, t.boite(a, YB + 9, b, YB + 38), 'crepi', 3); [t.rect(x, YB + 9, x + 3, YB + 38, R['poutre'][3]) for x in range(a, b - 2, 20)]; t.rect(a, YB + 38, b, YB + 39, ENCRE)
    s.plancher(C - 17, YB - 1, C + 17, YB + 9, 4); 
    for a in (C - 21, C + 18): t.rect(a, YB - 2, a + 3, YB + 9, R['poutre'][4]); t.rect(a, YB - 2, a, YB + 9, R['poutre'][5])
    g = Toile(150, 50, None, 34); g.rect(-63, -6, 63, 0, R['bois'][2]); g.rect(-63, -7, 63, -6, R['bois'][4])                                                   # garde-corps et jardinières
    for x in range(-60, 62, 8): g.rect(x, -20, x + 3, -6, R['bois'][3]); g.rect(x, -20, x, -6, R['bois'][5])
    g.rect(-64, -23, 64, -20, R['bois'][4]); g.rect(-64, -23, 64, -23, R['bois'][5]); g.rect(-60, -17, 60, -9, R['cuivre'][2]); g.rect(-60, -17, 60, -17, R['cuivre'][4]); g.contour()
    for x in range(-59, 60):
        h_ = int(3 + alea(x, 3) * 8); g.rect(x, -17 - h_, x, -16, R['lierre'][2 + int(alea(x, 4) * 3)])
        if x % 3 == 0: c = FLEURS[int(alea(x, 5) * 5)]; g.rect(x - 1, -18 - h_, x + 1, -17 - h_, c); g.pt(x, -19 - h_, c); g.pt(x, -18 - h_, R['laiton'][5])
        if alea(x, 6) > .7: g.rect(x, -10, x, -10 + int(alea(x, 7) * 9), R['lierre'][3])
    s.poser(g, C, YB + 48)
    # ---- meubles ----
    fenetre_int(t, C, YF - 14, 40, 28, 'drapvert', True); s.rais.append((C - 18, YF + 6, 38, 66, 26))
    t.peindre(ell(t, C, 42, 9, 9), R['poutre'][1]); t.peindre(ell(t, C, 42, 7, 7), hexa('cce8e6')); t.rect(C, 35, C, 49, R['poutre'][3]); t.rect(C - 7, 42, C + 7, 42, R['poutre'][3])
    etagere(t, 354, 398, YF - 18, 5, 'livres'); cadre(t, 262, YF - 38, 17, 14, 'amies'); herbes(t, 284, 294, 61, 2); herbes(t, 346, 356, 61, 0)
    t.coller(tapis_ovale(56, 28), C + 2, 210)
    s.poser(lit(36, 66, 'drapvert'), 240, YF + 70)
    nv = Toile(34, 40, None, 34); bloc(nv, -9, 9, 14, 9, 'bois', 'bois', 3); nv.rect(-6, -10, 6, -10, R['bois'][1]); nv.rect(-1, -7, 1, -7, R['laiton'][4]); bougie(nv, 4, -17, 6); livre(nv, -7, -17, 8, 'drapvert'); s.poser(nv.contour(), 274, YF + 14)
    s.poser(table_ecriture(), 384, YF + 22); s.poser(tabouret(), 380, YF + 40)
    s.poser(armoire(28, 50, 'bois', 3), 410, 196); s.poser(coffre(36), 240, 206); s.poser(chat_roule(), 238, 158, 175)
    s.poser(plante(7, 28), 228, 272); s.poser(panier('laine', 20, 5), 254, 274); s.poser(plante(12, 22, 'drapbleu'), 374, 274); s.poser(bottes(), 412, 274)
    # trémie de l'escalier, contre le mur de droite
    x0, x1, y0, y1 = 392, 427, 208, 250; t.rect(x0, y0, x1, y1, R['suie'][0])
    for i in range(6): t.rect(x0 + 1, y0 + 2 + i * 8, x1, y0 + 7 + i * 8, tons('neuf', .72 - i * .13)[()]) if y0 + 7 + i * 8 <= y1 else None
    t.rect(x0 - 2, y0 - 2, x0 - 1, y1 + 1, R['bois'][4]); t.rect(x0 - 2, y1 + 1, x1, y1 + 2, R['bois'][4]); r = Toile(50, 40, 6, 34)
    for x in range(0, 38, 7): r.rect(x, -16, x + 2, 0, R['bois'][3])
    r.rect(-2, -19, 37, -16, R['bois'][4]); r.rect(-2, -19, 37, -19, R['bois'][5]); s.poser(r.contour(), x0 - 2, y1 + 4)
    for i, (x, y, r_, c) in enumerate(((60, 60, 28, 'hetre'), (24, 110, 26, 'fonce'), (108, 28, 22, 'tendre'), (40, 210, 26, 'hetre'), (98, 150, 18, 'blanc'), (100, 262, 20, 'rosee'), (22, 300, 24, 'tendre'), (520, 40, 22, 'fonce'), (612, 44, 26, 'hetre'))): s.poser(arbre(r_, c, 70 + i), x, y + 20, -1 if y < 60 else None)
    for i, (x, y, r_, c) in enumerate(((170, 320, 11, 'lierre'), (150, 324, 9, 'rosee'), (456, 322, 11, 'hetre'), (500, 316, 12, 'lierre'), (540, 316, 10, 'blanc'), (590, 316, 11, 'rosee'))): s.poser(buisson(r_, c, i, FLEURS[i % 5] if i % 2 == 0 else None), x, y)
    dedans = t.boite(X0, 0, X1, YB) | t.boite(X0 - 66, 34, X1 + 66, 298) | t.boite(X0 - 8, YB, X1 + 8, YB + 39) | t.boite(C - 65, YB, C + 65, YB + 50)
    s.zones = {'lit': (216, 80, 264, 178), 'ecritoire': (350, 62, 418, 146), 'souvenirs': (258, 64, 283, 83), 'balcon': (C - 64, YB - 2, C + 64, YB + 50), 'descendre': (386, 204, 428, 256)}
    s.finir('maison-elodie-etage', dedans=dedans); return s.zones


def table_ecriture():
    """Petite table d'écriture : cahier ouvert, plume, fleurs séchées."""
    t = toile(56, 40); a, b, h, p = -24, 24, 20, 14
    for x in (a + 2, b - 5): t.rect(x, -h, x + 3, 0, R['bois'][3]); t.rect(x, -h, x, 0, R['bois'][4])
    bois_tex(t, t.boite(a, -h - p, b, -h), 'neuf', 6, 7, False, .5); t.rect(a, -h - p, b, -h - p, R['neuf'][5]); t.rect(a, -h + 1, b, -h + 6, R['bois'][3]); t.rect(a, -h + 6, b, -h + 6, R['bois'][0]); t.rect(-2, -h + 3, 2, -h + 4, R['laiton'][4])
    t.rect(-9, -h - 9, 9, -h - 2, R['lin'][5]); t.rect(0, -h - 9, 0, -h - 2, R['lin'][2]); t.rect(-9, -h - 1, 9, -h - 1, R['brune'][2])
    for y in (-7, -5): t.rect(-7, -h + y, -2, -h + y, R['lin'][1]); t.rect(2, -h + y, 6, -h + y, R['lin'][1])
    t.peindre(ell(t, 5, -h - 4, 1.8, 1.6), R['mousse'][3]); t.rect(14, -h - 5, 17, -h - 2, R['drapbleu'][1]); t.ligne(16, -h - 6, 20, -h - 16, R['mousse'][5], 2); bougie(t, -18, -h - 4, 7); return t.contour()


if __name__ == '__main__':
    os.makedirs(SORTIE, exist_ok=True); Z = {}
    for nom, f in (('rdc', rez_de_chaussee), ('etage', etage)):
        Z[nom] = {k: [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((d - b) / H * 100, 1)] for k, (a, b, c, d) in f().items()}
    json.dump(Z, open(f'{SORTIE}/zones-interieur.json', 'w'), indent=1)
