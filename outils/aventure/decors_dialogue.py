"""Décors des dialogues du prologue, vus de l'intérieur du lieu : lavoir, auberge, scierie, halle, et la grande salle d'Elodie.
Même échelle que les personnages (64 pixels) : 320 x 180 visibles, plus 56 rangées de sol en dessous, cachées par la bulle.
Meubles et pinceaux : outils/village (mobilier, mobilier_montagne, pinceaux_foret). Provisoires, en attente de l'avis de Théo.
Usage : python3 outils/aventure/decors_dialogue.py [nom…] -> plateforme/img/aventure/<nom>.png et <nom>-animee.webp (planche de 16 images)"""
import os, subprocess, sys, tempfile
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); sys.path.insert(0, os.path.join(ICI, '..', 'village'))
DEST = f'{RACINE}/plateforme/img/aventure'; LV, HV, NB_ = 320, 236, 16
_a, sys.argv = sys.argv, sys.argv[:1]
from mobilier_montagne import *
from vie import L, P, flotter, lent, vite
import interieur_elodie as IE
sys.argv = _a
YH = 86                                                        # pied du mur du fond


def dehors(w, h, g=0, maisons=()):
    """Ce qu'on voit par une ouverture : ciel du matin, collines de hêtres, le village au loin. Origine en haut à gauche."""
    t = Toile(w, h, 0, 0); t.peindre(t.X >= 0, tons(rampe('9fd0dc b4dce2 cce8e6 e6f4e6'), np.clip(t.Y / h * 1.5, 0, .99)))
    for i in range(w // 9 + 2): touffe(t, i * 9 + 3, h * .46 + 4 * math.sin(i * 1.3 + g), 11, 'tendre', g + i, .06)
    m = t.a[..., :3].astype(int); f = t.Y < h * .7; m[f] = (m[f] * 6 + np.array((190, 224, 222)) * 4) // 10; t.a[..., :3] = m
    t.peindre(t.Y > h * .62 + np.sin(t.X / 13 + g) * 2, tons('herbe', .62 + (alea(t.X // 5, t.Y // 2, g) - .5) * .3))
    for s, x, y in maisons: t.coller(s, x, y)
    for i in range(w // 22 + 1): touffe(t, i * 22 + 4 + 6 * math.sin(i + g), h - 1, 9, 'hetre', g + 20 + i, 0)
    return t


def baie(s, x0, y0, x1, y1, vue):
    """Ouverture dans le mur du fond : la vue, l'épaisseur du mur, l'appui éclairé."""
    t = s.t; k = Toile(x1 - x0 + 1, y1 - y0 + 1, 0, 0); k.coller(vue, 0, 0); t.coller(k, x0, y0)
    t.ombrer(t.boite(x0, y0, x1, y0 + 3), .3); t.ombrer(t.boite(x0, y0, x0 + 2, y1), .25)
    t.rect(x0 - 2, y1 + 1, x1 + 2, y1 + 4, R['pierre'][5]); t.rect(x0 - 2, y1 + 4, x1 + 2, y1 + 5, R['pierre'][1])


def charpente(s, y=8, pas=40):
    """Dessous du toit : chevrons, puis la grande poutre."""
    t = s.t; t.rect(0, 0, LV, y, R['poutre'][0])
    for x in range(-6, LV, pas // 2): bois_tex(t, t.boite(x, 0, x + 6, y), 'poutre', x, 7, True, .42)
    bois_tex(t, t.boite(0, y, LV, y + 8), 'poutre', 5, 5, False, .62); t.rect(0, y, LV, y, R['poutre'][5]); t.rect(0, y + 8, LV, y + 8, R['poutre'][0]); t.ombrer(t.boite(0, y + 9, LV, y + 13), .28)


def poteau(h, l=9, pied=True):
    t = Toile(l + 14, h + 10, None, h + 4); a, b = -(l // 2), l // 2
    bois_tex(t, t.boite(a, -h, b, 0), 'poutre', l, l, True, .64); t.rect(a, -h, a, 0, R['poutre'][5]); t.rect(b, -h, b, 0, R['poutre'][0])
    if pied: t.rect(a - 3, -7, b + 3, 0, R['pierre'][3]); t.rect(a - 3, -7, b + 3, -6, R['pierre'][5]); t.rect(b + 1, -5, b + 3, 0, R['pierre'][1])
    return t.contour()


def drap_pendu(w, h, c='lin', g=0):
    t = Toile(w + 12, h + 8, 6, 3); k = t.boite(0, 0, w, h) & (t.Y <= h - 2 * np.sin(t.X / w * np.pi) ** 2)
    t.peindre(k, tons(c, np.clip(.74 + np.sin(t.X * .5 + g) * .13 - t.Y / h * .16, 0, .99))); t.rect(0, h - 5, w, h - 5, R[c][2])
    for x in (2, w - 3): t.rect(x, -2, x + 1, 2, R['neuf'][3])
    return flotter(t.contour(), -1, 2, w + 1, h + 1, 1.8, g * .23)


def lavoir():
    s = Scene(); t = s.t; s.dalles(0, YH, LV, HV, 4); m = t.boite(0, 0, LV, YH - 1); mur_pierre(t, m, 3, .04)
    for i, (a, b) in enumerate(((20, 104), (118, 202), (216, 300))): baie(s, a, 18, b, 56, dehors(b - a + 1, 39, 7 + i * 9, [(maison_longue(54, 18, 22, 'chaume', g=3), 44, 36)] if i == 2 else ()))
    charpente(s)
    for x in (110, 209): bois_tex(t, t.boite(x - 5, 8, x + 5, YH - 1), 'poutre', x, 10, True, .6); t.rect(x - 5, 8, x - 5, YH, R['poutre'][5]); t.rect(x + 5, 8, x + 5, YH, R['poutre'][0])
    # linge qui sèche devant les ouvertures
    t.rect(12, 21, 308, 21, R['lin'][2])
    for x, w, h, c, g in ((24, 26, 30, 'lin', 0), (54, 16, 20, 'drapbleu', 1), (74, 26, 27, 'pierre', 2), (166, 20, 24, 'rosee', 3), (220, 28, 31, 'lin', 4), (252, 17, 21, 'drapvert', 5)): t.coller(drap_pendu(w, h, c, g), x, 23)
    # le grand bassin : margelle, eau, pierres à laver inclinées
    a, b, y0, y1 = 14, 306, 90, 118
    t.rect(a, y0 - 3, b, y1 + 3, R['pierre'][4]); mur_pierre(t, t.boite(a, y1 + 3, b, y1 + 14), 8, -.06); t.rect(a, y0 - 3, b, y0 - 3, R['pierre'][5]); t.rect(a, y1 + 3, b, y1 + 3, R['pierre'][5]); t.rect(a, y1 + 4, b, y1 + 5, R['pierre'][1])
    e = t.boite(a + 6, y0, b - 6, y1 - 1); o = np.sin(t.X / 9. + t.Y * .9 - 2 * np.pi * P) + np.sin(t.X / 5.3 - t.Y * 1.3 + 2 * np.pi * L); r = np.hypot((t.X - 160) / 2.6, t.Y - 98)
    t.peindre(e, tons('eau', np.clip(.52 + o * .07 + (r < 26) * np.sin(r * 1.1 - 4 * np.pi * P) * .13, .1, .99))); t.peindre(e & (o > 1.62), R['eau'][5]); t.ombrer(t.boite(a + 6, y0, b - 6, y0 + 4), .34)
    for x in range(a + 12, b - 20, 34):                         # pierres à laver, usées au milieu
        q = t.boite(x, y1 - 4, x + 24, y1 + 2); t.peindre(q, tons('pierre', .82 - (t.Y - y1 + 4) * .04 - (np.abs(t.X - x - 12) < 7) * .1)); t.rect(x, y1 - 4, x + 24, y1 - 4, R['pierre'][5])
    for x, w, c in ((58, 30, 'lin'), (232, 26, 'drapbleu')):   # linge posé sur la margelle, qui trempe
        q = t.boite(x, y1 - 7, x + w, y1 + 8) & (np.abs(t.Y - y1) < 6 + 3 * np.sin(t.X * .45)); t.peindre(q, tons(c, .78 + np.sin(t.X * .8 + t.Y * .5) * .16)); t.rect(x + 2, y1 + 9, x + w - 3, y1 + 9, R['pierre'][1])
    # la source : gueule de pierre au mur, filet d'eau, écume
    t.rect(150, 62, 170, 78, R['pierre'][4]); t.rect(150, 62, 170, 62, R['pierre'][5]); t.rect(169, 62, 170, 78, R['pierre'][1]); t.peindre(ell(t, 160, 72, 5, 4), R['pierre'][0]); t.rect(156, 72, 164, 74, R['pierre'][5])
    q = t.boite(157, 74, 163, 97); t.peindre(q, tons('eau', .72 + .27 * (alea(t.X, np.mod(t.Y - IMAGE_ * 3, 24) // 3, 2) > .5))); t.peindre(ell(t, 160, 98, 11, 4) & (alea(t.X, t.Y, 3 + IMAGE_ // 2) > .35), R['eau'][5])
    for i in range(26):                                         # reflets de l'eau qui dansent sur le mur et la poutre
        x, y = 20 + int(alea(i, 1, 5) * 280), 60 + int(alea(i, 2, 5) * 24)
        if vite(1, i * .37) > .1: t.rect(x, y, x + 3 + i % 4, y, R['pierre'][5])
    # sol mouillé
    for x, y, rx, ry in ((160, 150, 34, 6), (70, 138, 22, 3), (236, 137, 26, 3), (128, 186, 30, 6), (250, 196, 26, 5)):
        q = ell(t, x, y, rx, ry); t.ombrer(q, .16, (40, 90, 120)); t.peindre(q & (np.abs(t.Y - y + 1) < 1) & (np.mod(t.X + int(3 * vite(1, x)), 13) < 6), R['eau'][4])
    s.poser(seau(), 26, 146); s.poser(seau(), 296, 142); p = panier('laine', 26, 3); p.peindre((p.a[..., 3] > 0) & (p.Y < -9), tons('lin', .75 + np.sin(p.X * .9) * .2)); s.poser(p, 132, 146); s.poser(tabouret(), 184, 144)
    b_ = toile(30, 14); b_.rect(-13, -4, 2, 0, R['neuf'][3]); b_.rect(-13, -4, 2, -4, R['neuf'][5]); b_.rect(3, -3, 12, -1, R['bois'][4]); s.poser(b_.contour(), 164, 160)        # battoir
    for x in (5, 315): s.poser(poteau(240, 11, False), x, 238, 470)
    return s


def auberge():
    s = Scene(); t = s.t; s.plancher(0, YH, LV, HV, 4); s.mur_face(0, LV, YH, YH, 4, 62)
    s.poser(cheminee_ouverte(92, 66), 48, YH + 16); s.poser(tas_buches(3, 4), 112, YH + 9)
    # la porte, au fond, ouverte sur la place
    baie_ = dehors(30, 56, 4); k = Toile(30, 56, 0, 0); k.coller(baie_, 0, 0); t.rect(133, 24, 168, YH, R['poutre'][3]); t.rect(133, 24, 133, YH, R['poutre'][5]); t.coller(k, 136, 28); t.rect(136, 80, 165, YH, R['pave'][4]); t.rect(136, YH - 1, 165, YH, R['pave'][2])
    bois_tex(t, t.boite(169, 26, 181, YH), 'bois', 3, 6, True, .5); t.rect(181, 26, 181, YH, R['bois'][0]); t.rect(171, 34, 179, 35, R['fer'][3]); t.rect(171, 72, 179, 73, R['fer'][3]); t.rect(178, 54, 179, 57, R['laiton'][4]); s.rais.append((134, YH + 1, 32, 40, 14))
    # le comptoir de l'aubergiste
    etagere(t, 196, 312, 32, 1); etagere(t, 196, 312, 17, 3)
    for x in (212, 246, 280): s.poser(foudre(15), x, YH + 6)
    s.poser(comptoir(112), 264, YH + 38)
    s.poser(tabouret(), 206, YH + 50)
    # les traces des deux chasseurs : trois clous en triangle à chaque pas, de la porte jusqu'à la table
    for i, (x, y) in enumerate(((148, 100), (158, 109), (146, 119), (157, 129), (147, 140), (159, 150), (150, 161), (164, 171), (156, 184))):
        for dx, dy in ((0, 0), (-2, 3), (2, 3)): t.rect(x + dx, y + dy, x + dx + 1, y + dy, R['poutre'][0]); t.pt(x + dx, y + dy + 1, R['plancher'][5])
    t.coller(tapis_long(96, 40, 'rougeet', 'lin'), 60, 214)
    s.poser(table_c(84, 24, 17, lambda t, a, b, y: (chope(t, a + 14, y - 4), chope(t, b - 16, y - 8), miche(t, 0, y - 6, 9, 4), bougie(t, -20, y - 8, 6))), 268, 226); s.poser(banc_long(70), 268, 190)
    s.poser(banc_long(70), 62, 190); s.poser(table_c(84, 24, 17, lambda t, a, b, y: (cruche(t, a + 16, y - 6, 'drapbleu', 10), assiette(t, 6, y - 10), chope(t, b - 14, y - 6))), 62, 226)
    s.poser(tonneau_int(), 14, 150); s.poser(plante(3, 22), 308, 168)
    return s


def roue(t, cx, cy, r, ph):
    """Grande roue à aubes, vue par l'ouverture."""
    d = np.hypot(t.X - cx, t.Y - cy); an = np.arctan2(t.Y - cy, t.X - cx) + ph; v = .5 - (t.X - cx) / r * .2 + (alea(t.X // 3, t.Y // 3, 3) - .5) * .12
    q = ((d < r) & (d > r - 6)) | ((d < r) & (np.abs(np.mod(an, np.pi / 4) - np.pi / 8) * d < 2.6)) | (d < 7); t.peindre(q, tons('bois', v)); t.peindre((d >= r - 1) & (d < r + 7) & (np.mod(an, np.pi / 8) * d < 5), R['bois'][4]); t.peindre(d < 3, R['fer'][3])


def scierie():
    s = Scene(); t = s.t; s.plancher(0, YH, LV, HV, 7, 'plancher', -.05); mur_planches(t, t.boite(0, 0, LV, YH - 1), 4, 'bois', False); t.ombrer(t.boite(0, YH, LV, YH + 5), .3)
    v = dehors(126, 62, 3); v.peindre(v.Y > 46 + np.sin(v.X / 7), tons('eau', np.clip(.55 + np.sin(v.X / 5 + v.Y - 2 * np.pi * P * 2) * .16, 0, .99))); roue(v, 56, 26, 34, 2 * np.pi * L / 4); v.peindre((v.Y > 50) & (np.abs(v.X - 56) < 34) & (alea(v.X, v.Y, 8 + IMAGE_ // 2) > .5), R['eau'][5])
    baie(s, 16, 18, 141, 72, v)
    for a, b, c, d in ((12, 14, 145, 18), (12, 14, 16, YH - 1), (141, 14, 145, YH - 1)): bois_tex(t, t.boite(a, b, c, d), 'poutre', a, 5, b != 14 or d > 20, .62)
    charpente(s, 4)
    # outils au mur, planches debout
    scie_mur(t, 164, 38, 44); hache_mur(t, 222, 66, 34); corde_mur(t, 240, 42)
    for i, x in enumerate(range(254, 316, 9)): h = 62 + (i * 7) % 11; bois_tex(t, t.boite(x, YH + 3 - h, x + 7, YH + 3), 'neuf', x, 8, True, .56); t.rect(x, YH + 3 - h, x + 7, YH + 3 - h, R['neuf'][5]); t.rect(x + 7, YH + 3 - h, x + 7, YH + 3, R['neuf'][0])
    t.ombrer(t.boite(252, YH + 4, 317, YH + 8), .3)
    # le banc de scie, à l'arrêt : lame ronde et tronc engagé
    k = toile(150, 74); bloc(k, -62, 62, 16, 13, 'neuf', 'bois', 3); d = np.hypot(k.X - 6, k.Y + 26); an = np.arctan2(k.Y + 26, k.X - 6); q = (d < 23 + 2.4 * (np.mod(an * 14 / np.pi, 1) < .5)) & (k.Y < -20)
    k.peindre(q, tons('fer', np.clip(.70 + .22 * np.cos(an * 2 + 1) - (np.mod(d, 7) < .8) * .08, 0, .99))); k.peindre((d < 5) & (k.Y < -20), R['fer'][1])
    q = k.boite(-58, -31, -16, -19); k.peindre(q, tons('bois', .5 - (k.Y + 25) * .03 + (alea(k.X // 6, k.Y, 2) - .5) * .25)); k.peindre(ell(k, -16, -25, 4, 6.4), R['neuf'][4]); k.peindre(ell(k, -16, -25, 2, 3.4), R['neuf'][2]); s.poser(k.contour(), 182, YH + 32)
    # le tronc ouvert en deux : bois clair autour, cœur noir et froid
    for n, (x, y) in enumerate(((160, 161), (164, 187))):
        k = toile(104, 34); q = k.boite(-42, -13, 42, 0) & (np.abs(k.X) < 43 - np.abs(k.Y + 6) * .4); k.peindre(q, tons('pierre', .42 - (k.Y + 6) * .03 + (alea(k.X // 5, k.Y // 2, n) - .5) * .25))
        f = ell(k, 0, -13, 43, 8.5); k.peindre(f, tons('neuf', .66 + (alea(k.X // 9, k.Y, n + 4) - .5) * .28)); c = np.abs(k.Y + 13 + np.sin(k.X / 7. + n) * 1.2) < 4.4 - np.abs(k.X) / 22. + np.sin(k.X / 3. + n) * .8
        k.peindre(f & (np.abs(k.Y + 13 + np.sin(k.X / 7. + n) * 1.2) < 6 - np.abs(k.X) / 20.), hexa('6a5a5c')); k.peindre(f & c, rampe('0c0a14 1a1828 2c2c44')[(alea(k.X // 4, k.Y, n) * 3).astype(int)]); k.peindre(f & c & (alea(k.X, k.Y, 7 + n) > .955), hexa('7c86b4'))
        for i in range(5):                                      # veines noires qui gagnent le bois sain
            x0 = -30 + i * 14; k.ligne(x0, -12, x0 + 5, -17 - i % 2 * 2, hexa('2c2c44')); k.ligne(x0 + 3, -13, x0 + 8, -8 + i % 2, hexa('2c2c44'))
        s.poser(k.contour(), x, y)
        for i in range(4):                                      # buée froide qui s'en échappe
            u = (L * 2 + i / 4) % 1; w = Toile(12, 8, 6, 4); w.rect(-3 + i % 2, 0, 2, 0, hexa('a9b0cc')); w.rect(-1, -1, 3, -1, hexa('c4cce4')); s.poser(w, round(x - 30 + i * 19 + 3 * math.sin(u * 6.28 + i)), round(y - 16 - 12 * u), 480) if u < .8 else None
    r = np.random.default_rng(3)
    for _ in range(420):                                        # sciure, plus épaisse sous la lame
        x, y = int(r.normal(188, 70)), int(YH + 10 + abs(r.normal(0, 50))); t.rect(x, y, x + int(r.integers(1, 3)), y, R['neuf'][int(r.integers(3, 6))]) if 0 < x < LV and y < HV else None
    s.poser(tas_buches(4, 3), 22, 128); s.poser(tas_buches(5, 3), 292, 196); s.poser(seau(), 58, 116)
    return s


def halle():
    s = Scene(); t = s.t; s.dalles(0, 78, LV, HV, 9)
    v = dehors(LV, 78, 5, [(maison_longue(58, 20, 24, 'tuile', volet='bleu', g=5), 60, 66), (maison_pignon(36, 20, 22, 20, 'chaume', g=2, fume=False), 122, 68), (maison_longue(60, 20, 26, 'brune', volet='rouge', g=8), 190, 66), (maison_pignon(36, 20, 24, 22, 'tuile', g=4, fume=False), 262, 68)]); t.coller(v, 0, 0)
    a = t.a[:78, :LV, :3].astype(int); t.a[:78, :LV, :3] = (a * 7 + np.array((214, 232, 220)) * 3) // 10
    t.peindre(t.boite(0, 70, LV, 79), tons('pave', .74 + (alea(t.X // 7, t.Y // 3, 2) - .5) * .2)); t.rect(0, 80, LV, 81, R['pierre'][1])
    for x, r_, c, vue in ((70, 'a94f48', '5a392e', 'p'), (170, '5a8560', 'c58227', 'q')): p = personne(r_, c, 0, vue, jupe=x > 200, dec=x * .13 % 1); s.poser(p, x, 93)
    charpente(s, 10)
    for x in (8, 112, 214, 312): s.poser(poteau(92, 9), x, 102)
    g = Toile(LV, 40, 0, 0)                                     # fanions de la place, au vent
    for i in range(0, LV, 14): y = 21 + round(5 * math.sin((i % 104) / 104 * math.pi)); d = round(1.4 * vite(1, i * .021)); g.peindre(g.poly([(i, y), (i + 8, y), (i + 4 + d, y + 8)]), FLEURS[i // 14 % 5]); g.rect(i, y, i + 13, y, R['lin'][3])
    t.coller(g, 0, 0)
    # étal de fruits et légumes, à gauche
    def fruits(t, a, b, y): [cageot(t, a + 3 + i * 26, y, 23, 13, c, i) for i, c in enumerate((['d8455a', 'c03a3a'], ['8dbf52', '6dab4b'], ['f2c653', 'e2a637']))]
    s.poser(table_c(86, 18, 18, fruits), 56, 128)
    # étal du marchand de peaux, à moitié vide : crochets nus, deux peaux restantes
    k = toile(120, 82); [k.rect(x, -74, x + 3, 0, R['bois'][3]) for x in (-54, 51)]; [k.rect(x, -74, x, 0, R['bois'][5]) for x in (-54, 51)]; k.rect(-56, -74, 56, -71, R['bois'][4]); k.rect(-56, -71, 56, -71, R['bois'][0]); peau_mur(k, -36, -50, 30, 36, 'tavaillon'); peau_mur(k, -4, -50, 28, 32, 'pierre')
    for x in (16, 28, 40): k.rect(x, -70, x, -65, R['fer'][3]); k.pt(x + 1, -64, R['fer'][4])
    s.poser(k.contour(), 252, 118)
    def peaux(t, a, b, y):
        for i, c in enumerate(('tavaillon', 'brune', 'pierre')): t.rect(a + 6, y - 4 - i * 4, a + 32 - i * 2, y - 1 - i * 4, R[c][3]); t.rect(a + 6, y - 4 - i * 4, a + 32 - i * 2, y - 4 - i * 4, R[c][5]); t.rect(a + 6, y - 1 - i * 4, a + 32 - i * 2, y - 1 - i * 4, R[c][1])
        t.rect(b - 24, y - 7, b - 12, y - 2, R['lin'][4]); t.ligne(b - 22, y - 5, b - 15, y - 5, R['bois'][2])      # le registre des commandes
    s.poser(table_c(104, 18, 18, peaux), 252, 132)
    s.poser(sac(2), 146, 112); s.poser(sac(5), 160, 116); s.poser(tonneau_int(pomme=True), 180, 112); s.poser(panier('champi', 22, 2), 26, 206); s.poser(sac(3), 296, 204)
    for i in range(14): x, y = int(alea(i, 1, 9) * LV), 140 + int(alea(i, 2, 9) * 80); t.rect(x, y, x + 3, y, R['chaume'][4]); t.pt(x + 1, y + 1, R['chaume'][2])
    return s


def salle():
    """La grande salle de la maison d'Elodie (interieur_elodie.py), sans l'Elodie dessinée dans l'image."""
    vrai, IE.sprite, garde = Scene.finir, lambda *a, **k: Toile(4, 4), {}
    IE.Scene.finir = lambda s, nom, dedans=None: garde.update(s=s)
    IE.rez_de_chaussee(); IE.Scene.finir = vrai; return garde['s']


TOUS = dict(lavoir=lavoir, auberge=auberge, scierie=scierie, halle=halle, salle=salle); COIN = dict(salle=(233, 20))
IMAGE_ = int(os.environ.get('IMAGE', 0))


def image(nom, chemin):
    IE.SORTIE = tempfile.mkdtemp(); im = Scene.finir(TOUS[nom](), nom); x, y = COIN.get(nom, (0, 0)); im.convert('RGB').crop((x, y, x + LV, y + HV)).save(chemin)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--image': image(sys.argv[2], sys.argv[3]); sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    noms = sys.argv[1:] or list(TOUS)
    with tempfile.TemporaryDirectory() as d, ThreadPoolExecutor(os.cpu_count()) as ex:
        list(ex.map(lambda q: subprocess.run([sys.executable, __file__, '--image', q[0], f'{d}/{q[0]}-{q[1]}.png'], env={**os.environ, 'IMAGE': str(q[1] * 32 // NB_)}, check=True), [(n, i) for n in noms for i in range(NB_)]))
        for n in noms:
            pl = Image.new('RGB', (LV * 4, HV * NB_ // 4))
            for i in range(NB_): pl.paste(Image.open(f'{d}/{n}-{i}.png'), (i % 4 * LV, i // 4 * HV))
            Image.open(f'{d}/{n}-0.png').save(f'{DEST}/{n}.png'); pl.save(f'{DEST}/{n}-animee.webp', lossless=True, quality=80, method=4)
