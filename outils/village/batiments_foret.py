# Bâtiments de Combe-aux-Hêtres : colombages, toits de bardeaux et de chaume (architecture de la forêt d'Erigne).
# Chaque fonction renvoie une Toile prête à poser. Voir pinceaux_foret.py pour les textures.
from pinceaux_foret import *


def maison_longue(w=54, h=20, haut=26, toit='brune', mur_='crepi', volet='vert', etage=False, croupe=0, lucarnes=1,
                  chem=(-14,), porte_x=None, lierre_=False, appentis=0, allumee=False, g=0, sag=2, fume=True):
    H = h + (15 if etage else 0); t = Toile(w + 60, H + haut + 48, None, H + haut + 34); x0, x1 = -w // 2, w // 2
    if appentis:                                          # remise accolée à droite (1) ou à gauche (-1)
        a, b = (x1, x1 + 17) if appentis > 0 else (x0 - 17, x0)
        mur(t, a, b, -13, 0, 'planches', g); m = t.boite(a - 2, -24, b + 2, -12); couvrir(t, m, toit, t.X + 300, t.Y + 24, .02, g + 7, .2)
        t.ombrer(t.boite(a, -11, b, -9), .4); t.rect(a - 2, -12, b + 2, -12, R['poutre'][1])
        buches(t, a + 1, 1, 3, 2)
    for c in chem: cheminee(t, c, -H - haut + 5, 11, fume=fume)
    mur(t, x0, x1, -H, 0, mur_, g)
    soubassement(t, x0, x1, 5, g)
    if etage:                                             # étage en léger encorbellement
        mur(t, x0 - 2, x1 + 2, -H, -h, 'crepi' if mur_ == 'pierre' else mur_, g + 1)
        t.rect(x0 - 2, -h, x1 + 2, -h + 1, R['poutre'][3]); t.ombrer(t.boite(x0, -h + 2, x1, -h + 4), .4)
        n = max(2, w // 17)
        for i in range(n):
            fx = round(x0 + (i + .5) * w / n) - 3; fenetre(t, fx, -H + 5, 6, 6, volet if w / n > 17 else None, i % 2 == g % 2, not (allumee and i == 0))
    px = porte_x if porte_x is not None else (x0 + 8 if g % 2 else x1 - 17)
    porte(t, px, r={'vert': 'bois', 'bleu': VOLETS['bleu'], 'rouge': VOLETS['rouge'], 'jaune': 'neuf', 'bois': 'bois'}[volet])
    fx = x0 + 8
    while fx < x1 - 8:
        if fx + 11 < px - 2 or fx - 5 > px + 15: fenetre(t, fx, -14, 7, 7, volet, True, not allumee, True); fx += 19
        else: fx += 3
    toit_long(t, x0 - (2 if etage else 0), x1 + (2 if etage else 0), -H, haut, toit, croupe, None, sag, g)
    for i in range(lucarnes): lucarne(t, round(x0 + (i + 1) * w / (lucarnes + 1)) + (4 if lucarnes == 1 else 0), -H - 7, toit, 10, g + i)
    if lierre_: lierre(t, x0 - 2, -H - 6, x0 + (6 if g % 2 else 13), 0, g, .75, True)
    return t.contour()


def maison_pignon(w=38, h=20, pente=24, prof=24, toit='tuile', mur_='crepi', volet='bleu', chem=1, balcon=False, allumee=False, g=0, lierre_=False, fume=True):
    t = Toile(w + 50, h + pente + prof + 48, None, h + pente + prof + 32); x0, x1 = -w // 2, w // 2
    mur(t, x0, x1, -h, 0, mur_, g); soubassement(t, x0, x1, 5, g)
    toit_pignon(t, x0, x1, -h, pente, prof, toit, g); pignon(t, x0, x1, -h, pente - 5, 'crepi' if mur_ == 'pierre' else mur_, g)
    if mur_ == 'planches': poutre(t, x0, -h, x1, -h)
    t.ombrer(t.boite(x0, -h + 1, x1, -h + 2), .3)
    fenetre(t, -3, -h - 10, 6, 7, volet if w > 34 else None, not balcon, not allumee, True)
    if balcon:
        t.rect(-11, -h + 1, 11, -h + 2, R['bois'][4]); t.rect(-11, -h - 5, 11, -h - 5, R['bois'][5])
        for x in range(-11, 12, 3): t.rect(x, -h - 4, x, -h, R['bois'][3])
        for x in range(-10, 11): t.pt(x, -h - 6 - (alea(x, 1, g) > .5), FLEURS[int(alea(x, 2, g) * 5)] if alea(x, 3, g) > .4 else R['lierre'][3])
        t.ombrer(t.boite(-11, -h + 3, 11, -h + 5), .35)
    s = 1 if g % 2 else -1; px = -4 + s * (w // 2 - 9)
    porte(t, px, r='bois' if g % 3 else VOLETS[volet], lanterne=s < 0)
    fenetre(t, -4 - s * (w // 2 - 13), -14, 7, 7, volet, True, not allumee, True)
    if chem: cheminee(t, (w // 5) if chem > 0 else -w // 3, -h - pente - prof // 2 + 8, 13, fume=fume)
    if lierre_: lierre(t, x1 - 10, -h - 8, x1 + 2, 0, g, .7, True)
    return t.contour()


def maison_aile(w=62, h=20, toit='tuile', mur_='crepi', volet='rouge', cote=-1, etage=False, g=0, allumee=False, lierre_=False):
    """Maison en L : un corps long et une aile à pignon qui avance vers nous."""
    a = maison_longue(w, h, 27, toit, mur_, volet, etage, 0, 1 if w > 58 else 0, ((w // 2 - 14) * -cote,), (4 if cote < 0 else -14), False, 0, allumee, g)
    b = maison_pignon(30, h + 2, 20, 20, toit, mur_ if mur_ != 'pierre' else 'crepi', volet, 0, etage, allumee, g + 1, lierre_)
    t = Toile(w + 80, a.h + 24, None, a.h + 4); t.coller(a, 0, -5); t.coller(b, cote * (w // 2 - 11), 2); return t


def auberge():
    w, h = 104, 20; t = Toile(w + 90, 132, None, 108); x0, x1 = -w // 2, w // 2; H = 36
    cheminee(t, x0 + 12, -H - 27, 13, 8); cheminee(t, x1 - 26, -H - 27, 12, 8)
    mur(t, x0, x1, -h, 0, 'pierre', 3); mur(t, x0 - 3, x1 + 3, -H, -h, 'crepi', 4, 10)
    t.rect(x0 - 3, -h, x1 + 3, -h + 1, R['poutre'][3]); t.ombrer(t.boite(x0, -h + 2, x1, -h + 4), .4)
    for x in (x0 + 7, x0 + 25, x1 - 32, x1 - 14): fenetre(t, x, -H + 5, 7, 7, 'rouge', True, x != x0 + 7)
    for x in (x0 + 9, x0 + 24, x1 - 33, x1 - 17): fenetre(t, x, -14, 8, 7, None, True, x == x1 - 17, True)
    toit_long(t, x0 - 3, x1 + 3, -H, 33, 'tuile', 12, 25, 2, 5, .13)
    for x in (x0 + 26, x1 - 26): lucarne(t, x, -H - 8, 'tuile', 11, x + 90)
    # avant-corps central à pignon, avec balcon
    b = Toile(70, 110, None, 92); mur(b, -16, 16, -H, 0, 'crepi', 8, 10); mur(b, -16, 16, -h, 0, 'pierre', 9)
    toit_pignon(b, -16, 16, -H, 22, 22, 'tuile', 11); pignon(b, -16, 16, -H, 17, 'crepi', 6)
    fenetre(b, -4, -H + 4, 8, 8, 'rouge', False, True, True); fenetre(b, -2, -H - 9, 5, 5)
    b.rect(-14, -h - 1, 14, -h, R['bois'][4]); b.rect(-14, -h - 7, 14, -h - 7, R['bois'][5])
    for x in range(-14, 15, 3): b.rect(x, -h - 6, x, -h - 2, R['bois'][3])
    for x in range(-13, 14): b.pt(x, -h - 8 - (alea(x, 1, 2) > .5), FLEURS[int(alea(x, 2, 8) * 5)] if alea(x, 3, 8) > .35 else R['lierre'][3])
    b.ombrer(b.boite(-14, -h + 1, 14, -h + 4), .4); porte(b, -5, 11, 14, 'neuf'); b.contour(); t.coller(b, 0, 2)
    # enseigne à la chope
    t.rect(x1 + 1, -25, x1 + 13, -25, R['poutre'][1]); t.rect(x1 + 4, -24, x1 + 14, -14, R['neuf'][2]); t.rect(x1 + 4, -24, x1 + 14, -24, R['neuf'][4])
    t.rect(x1 + 7, -20, x1 + 10, -16, R['or'][4]); t.rect(x1 + 7, -21, x1 + 10, -21, hexa('fffaf4')); t.pt(x1 + 11, -19, R['or'][3]); t.pt(x1 + 11, -17, R['or'][3])
    lierre(t, x0 - 4, -H - 4, x0 + 9, 0, 12, .7, True)
    for x in (x1 + 3, x1 + 10): tonneau(t, x, 2)
    return t.contour()


def table(g=0):
    """Table de terrasse avec bancs et chopes."""
    t = Toile(34, 26, None, 20); banc(t, -9, -7, 18); t.rect(-11, -9, 11, -5, R['neuf'][3]); t.rect(-11, -9, 11, -9, R['neuf'][4]); t.rect(-11, -4, 11, -4, R['neuf'][1])
    t.rect(-9, -3, -8, 0, R['bois'][1]); t.rect(8, -3, 9, 0, R['bois'][1])
    for x in (-6, 1, 6): t.rect(x, -9, x + 1, -8, R['or'][4]); t.pt(x, -10, hexa('fffaf4'))
    banc(t, -9, 4, 18); return t.contour()


def halle():
    """Halle du marché : grand toit posé sur des poteaux, étals dessous."""
    w = 86; t = Toile(w + 40, 92, None, 76); x0, x1 = -w // 2, w // 2
    t.rect(x0, -20, x1, 0, tuple(int(v) for v in R['pave'][1])); m = t.boite(x0, -20, x1, 0)
    t.peindre(m, tons('pave', .30 + (alea(t.X // 5, t.Y // 3, 4) - .5) * .2 + (t.Y + 20) / 20 * .22)); t.ombrer(t.boite(x0, -20, x1, -12), .35)
    prod = [[FLEURS[0], hexa('e8743a')], [hexa('86b656'), hexa('b0d070')], [R['or'][4], R['or'][3]], [hexa('f4ece0'), hexa('f8c3d0')]]
    for i, x in enumerate(range(x0 + 7, x1 - 12, 19)):
        caisse(t, x, -3, prod[i % 4]); caisse(t, x + 5, -8, prod[(i + 2) % 4]) if i % 2 else None
    for x in np.linspace(x0, x1 - 3, 5).astype(int):
        t.rect(x, -22, x + 3, 1, R['bois'][3]); t.rect(x, -22, x, 1, R['bois'][4]); t.rect(x + 3, -22, x + 3, 1, R['bois'][1]); t.rect(x - 1, 0, x + 4, 2, R['pierre'][3])
        for i in range(6): t.pt(x - 1 - i, -17 - i, R['bois'][2]); t.pt(x + 4 + i, -17 - i, R['bois'][2])
    toit_long(t, x0, x1, -21, 33, 'brune', 16, 24, 1, 21, .16, 6)
    # clocheton
    t.rect(-5, -66, 5, -52, R['bois'][3]); t.rect(3, -66, 5, -52, R['bois'][1]); t.rect(-2, -63, 2, -55, ENCRE); t.rect(-1, -61, 1, -57, R['or'][4]); t.pt(1, -57, R['or'][2])
    m = t.poly([(-8, -66), (8, -66), (0, -76)]); couvrir(t, m & (t.X <= 0), 'brune', t.X + 40, t.Y + 80, .16); couvrir(t, m & (t.X > 0), 'brune', t.X + 40, t.Y + 80, -.12)
    return t.contour()


def scierie(phase=0, image=0):
    """Scierie : atelier ouvert, grande roue à aubes à gauche, grumes et planches. phase = angle de la roue ; image change les éclaboussures."""
    w = 72; t = Toile(w + 90, 100, 84, 78); x0, x1 = -w // 2, w // 2
    cheminee(t, x1 - 16, -46, 9, 7, False)
    mur(t, x0, x1, -22, 0, 'planches', 3); soubassement(t, x0, x1, 4)
    m = t.boite(-8, -18, 24, 0); t.peindre(m, tons(rampe('2a1c22 3a2828 4c362e'), .2 + (t.Y + 18) / 20 * .7))
    t.rect(-10, -20, 26, -18, R['poutre'][3]); t.rect(-10, -20, -8, 0, R['poutre'][3]); t.rect(24, -20, 26, 0, R['poutre'][1])
    t.rect(-6, -6, 22, -4, R['neuf'][3]); t.rect(-6, -3, 22, -3, R['neuf'][1])          # tronc sur le banc de scie
    k = (t.X - 8) ** 2 + (t.Y + 7) ** 2; t.peindre((k < 34) & (t.Y < -6), tons('ardoise', .85 - (alea(t.X, t.Y, image % 4) > .7) * .2)); t.rect(8, -8, 8, -7, ENCRE)
    fenetre(t, x0 + 9, -15, 7, 7, None, True)
    toit_long(t, x0, x1, -22, 28, 'chaume', 0, None, 3, 31, .2)
    # roue
    cx, cy, r = x0 - 12, -13, 19; d = np.hypot(t.X - cx, t.Y - cy); an = np.arctan2(t.Y - cy, t.X - cx) + phase
    roue = ((d < r) & (d > r - 4)) | ((d < r - 3) & (np.abs(np.mod(an, np.pi / 4) - np.pi / 8) * d < 1.3)) | (d < 3.4)
    t.rect(cx, cy - 1, x0, cy + 1, R['bois'][1])
    t.peindre(roue, tons('bois', .55 - (t.X - cx) / r * .25 + (alea(t.X, t.Y, 3) - .5) * .15))
    aub = (d >= r - 1) & (d < r + 4) & (np.mod(an, np.pi / 8) * d < 3); t.peindre(aub, R['bois'][4])
    ea = (d < r + 4) & (t.Y > cy + r - 5) & (alea(t.X, t.Y, 8 + image // 2 * 10) > .35); t.peindre(ea, tons('eau', .7 + alea(t.X, t.Y, 9 + image // 2 * 10) * .3))
    return t.contour()


def grumes(n=4, long=34, g=0):
    """Troncs couchés, empilés."""
    t = Toile(long + 30, 36, None, 28)
    for j in range(3):
        for i in range(1):
            for k in range(n - j):
                x, y = -long // 2 + k * 3 + j * 2, -k * 0 - j * 6
            m = t.boite(-long // 2 + j * 3, -j * 6 - 6, long // 2 - j * 3, -j * 6)
            t.peindre(m, tons('pierre', .62 - np.mod(-t.Y, 6) * -.05 - (np.mod(-t.Y, 6) < 1) * .4 + (alea(t.X // 4, t.Y, g) - .5) * .25))
            x = long // 2 - j * 3; t.rect(x - 1, -j * 6 - 5, x + 2, -j * 6 - 1, R['neuf'][4]); t.rect(x, -j * 6 - 4, x + 1, -j * 6 - 2, R['neuf'][2])
    return t.contour()


def planches():
    t = Toile(44, 26, None, 20)
    for j in range(4): t.rect(-15 + (j % 2), -j * 3 - 2, 15 - (j % 2), -j * 3, R['neuf'][4 - j % 2]); t.rect(-15 + (j % 2), -j * 3, 15 - (j % 2), -j * 3, R['neuf'][1])
    return t.contour()


def four(image=0):
    """Four à pain communal : dôme de pierre, bouche rouge, auvent."""
    t = Toile(64, 66, None, 52); cheminee(t, 5, -27, 12, 7)
    m = (((t.X) / 19) ** 2 + ((t.Y + 6) / 24) ** 2 < 1) & (t.Y <= 0); mur_pierre(t, m, 6, .06); t.ombrer(m & (t.X > 9), .25)
    k = (((t.X) / 7.5) ** 2 + ((t.Y + 7) / 7.5) ** 2 < 1) & (t.Y <= -6); t.peindre(k, tons(np.array([hexa('3a1a1c'), *LUEUR], np.uint8), .1 + (t.Y + 15) / 9 * .85 + (0 if not image else (alea(t.X // 2, t.Y // 2, image // 2) - .5) * .3))); t.lueurs.append((0, -8, 1.2))
    t.rect(-10, -5, 10, -4, R['pierre'][5])
    for x in (-7, -1, 5): t.rect(x, -7, x + 3, -5, R['or'][2]); t.rect(x, -7, x + 2, -7, R['or'][4])
    toit_long(t, -18, 18, -18, 15, 'tuile', 0, None, 1, 3, .1, 4)
    t.rect(-21, -18, -20, 0, R['bois'][3]); t.rect(20, -18, 21, 0, R['bois'][1])
    buches(t, 14, 3, 3, 2); return t.contour()


def lavoir(P=0.0):
    w = 58; t = Toile(w + 26, 72, None, 56); x0, x1 = -w // 2, w // 2
    t.peindre(t.boite(x0, -14, x1, 3), tons('pierre', .62 + (alea(t.X // 6, t.Y // 4, 2) - .5) * .3))
    m = t.boite(x0 + 5, -10, x1 - 5, -1); t.peindre(m, tons('eau', .5 + np.sin(t.X / 3 + t.Y * 1.7 - 2 * np.pi * P * 2) * .16 + (alea(t.X // 3, t.Y, 4) - .5) * .3)); t.ombrer(t.boite(x0 + 5, -10, x1 - 5, -7), .3)
    for i, x in enumerate((x0 + 8, x0 + 22, x1 - 17)): t.rect(x, -1, x + 8, 1, [hexa('fffaf4'), hexa('92b8dc'), hexa('f0b0b8')][i])
    for x in (x0, -2, x1 - 3): t.rect(x, -18, x + 2, 3, R['bois'][3]); t.rect(x + 2, -18, x + 2, 3, R['bois'][1])
    toit_long(t, x0, x1, -17, 22, 'tuile', 9, 16, 1, 14, .2); return t.contour()


def cidrerie():
    t = maison_longue(66, 21, 30, 'chaume', 'pierre', 'jaune', False, 10, 1, (18,), -26, True, 0, False, 5, 3)
    for x in (6, 13, 20): tonneau(t, x, 4)
    tonneau(t, 10, -3); tonneau(t, 17, -3); return t.contour()


def grange():
    w = 62; t = Toile(w + 50, 104, None, 86); x0, x1 = -w // 2, w // 2
    mur(t, x0, x1, -24, 0, 'planches', 8); toit_pignon(t, x0, x1, -24, 30, 26, 'chaume', 6, .18); pignon(t, x0, x1, -24, 26, 'planches', 5)
    soubassement(t, x0, x1, 4); m = t.boite(-12, -21, 11, 0); mur_planches(t, m, 4, 'neuf', False); t.rect(-1, -21, 0, 0, R['neuf'][0])
    for a, b in ((-12, -2), (1, 11)): t.ligne(a, 0, b, -20, R['neuf'][1], 1); t.rect(a, -21, b, -21, R['neuf'][1]); t.rect(a, 0, b, 0, R['neuf'][1])
    m = t.boite(-6, -40, 5, -31); t.peindre(m, ENCRE); t.peindre(m & (t.Y > -36 - alea(t.X, 0, 3) * 3), tons('or', .5 + alea(t.X, t.Y) * .45)); t.rect(-1, -48, 0, -42, R['poutre'][1]); return t.contour()


def maison_elodie():
    """Maison d'Elodie : rondins et colombages, toit de chaume moussu, aile à pignon, porche fleuri, hache dans la souche."""
    a = maison_longue(66, 21, 31, 'chaume', 'crepi', 'vert', False, 8, 1, (12,), 6, False, 1, True, 2, 3)
    b = maison_pignon(36, 23, 25, 24, 'chaume', 'crepi', 'vert', 0, True, False, 4, True)
    t = Toile(150, 130, 70, 104); t.coller(a, 6, -5); t.coller(b, -22, 3)
    # porche devant la porte
    for x in (9, 27): t.rect(x, -17, x + 1, -3, R['bois'][3])
    m = t.poly([(4, -17), (8, -24), (30, -24), (33, -17)]); couvrir(t, m, 'chaume', t.X + 90, t.Y + 30, .12, 3, .25); t.rect(4, -16, 33, -16, R['chaume'][0]); t.ombrer(t.boite(9, -15, 28, -12), .35)
    lierre(t, 24, -24, 33, -4, 3, .5, True)
    return t.contour()


def souche(buche=1):
    """Billot nu : buche = 1 bûche debout, 2 fendue en deux, 0 rien."""
    t = Toile(36, 30, None, 23); t.rect(-6, -6, 5, 0, R['bois'][2]); t.rect(-6, -6, -4, 0, R['bois'][3]); m = ((t.X + .5) / 6) ** 2 + ((t.Y + 7) / 2.6) ** 2 < 1
    t.peindre(m, R['neuf'][4]); t.rect(-2, -7, 1, -7, R['neuf'][2])
    if buche == 1: t.rect(-3, -13, 2, -7, R['bois'][3]); t.rect(-3, -13, -2, -7, R['bois'][4]); t.rect(-3, -14, 2, -13, R['neuf'][4])
    if buche == 2:
        for a, b in ((-11, -8), (7, 10)): t.rect(a, -5, b, 0, R['neuf'][3]); t.rect(a, -5, a, 0, R['bois'][2]); t.rect(a, -6, b, -6, R['neuf'][5])
    return t.contour()


def souche_hache():
    t = Toile(30, 30, None, 23); t.rect(-6, -6, 5, 0, R['bois'][2]); t.rect(-6, -6, -4, 0, R['bois'][3]); m = ((t.X + .5) / 6) ** 2 + ((t.Y + 7) / 2.6) ** 2 < 1
    t.peindre(m, R['neuf'][4]); t.rect(-2, -7, 1, -7, R['neuf'][2]); t.ligne(1, -9, 8, -17, R['bois'][4], 2); t.rect(-3, -12, 2, -8, R['ardoise'][5]); t.rect(-3, -12, -3, -8, hexa('fffaf4')); t.rect(2, -12, 2, -9, R['ardoise'][2])
    return t.contour()


def puits():
    t = Toile(36, 46, None, 38); m = ((t.X / 11) ** 2 + ((t.Y + 8) / 4.5) ** 2 < 1) | (t.boite(-11, -8, 11, -2)) | ((t.X / 11) ** 2 + ((t.Y + 2) / 3.5) ** 2 < 1)
    mur_pierre(t, m, 3, .05); t.ombrer(m & (t.X > 5), .25); t.peindre((t.X / 8) ** 2 + ((t.Y + 8) / 2.8) ** 2 < 1, hexa('24405a'))
    for x in (-10, 9): t.rect(x, -24, x + 1, -7, R['bois'][3])
    t.rect(-9, -19, 9, -18, R['bois'][2]); t.rect(0, -17, 0, -12, R['neuf'][4]); t.rect(-2, -12, 2, -9, R['bois'][4])
    toit_long(t, -10, 10, -23, 10, 'tuile', 0, None, 0, 2, .1, 3); return t.contour()


def etal(c1='d8455a', c2='fffaf4', g=0):
    t = Toile(40, 40, None, 32); t.rect(-13, -9, 13, 0, R['bois'][3]); t.rect(-13, -4, 13, -4, R['bois'][1])
    pal = [FLEURS[0], R['or'][4], hexa('86b656'), hexa('f28a9a'), hexa('e8743a')]
    for x in range(-12, 13): c = pal[int(alea((x + 12) // 5, g, 3) * 5)]; t.rect(x, -11 - ((x + 1) % 2), x, -9, c)
    for x in (-14, 13): t.rect(x, -22, x + 1, 0, R['bois'][2])
    m = t.poly([(-16, -19), (-13, -28), (13, -28), (16, -19)]); col = np.where((np.mod(np.floor_divide(t.X + 1, 4), 2) == 0)[..., None], hexa(c1), hexa(c2)); t.peindre(m, col)
    t.peindre(t.boite(-16, -18, 16, -17) & (np.mod(t.X + 1, 4) > 0), col); t.ombrer(t.boite(-16, -18, 16, -17), .15); t.ombrer(t.boite(-13, -16, 13, -13), .3); return t.contour()


def ruche():
    t = Toile(18, 22, None, 16)
    for i in range(5): l = [5, 6, 6, 5, 3][i]; t.rect(-l, -4 - i * 2, l - 1, -3 - i * 2, R['or'][4 - i % 2]); t.pt(l - 1, -3 - i * 2, R['or'][1])
    t.rect(-1, -5, 0, -4, ENCRE); t.rect(-6, -2, 5, -1, R['bois'][3]); t.rect(-5, 0, -4, 1, R['bois'][1]); t.rect(3, 0, 4, 1, R['bois'][1]); return t.contour()


def charrette():
    t = Toile(52, 34, None, 26); t.rect(-15, -12, 12, -5, R['bois'][3]); t.rect(-15, -9, 12, -9, R['bois'][1]); t.rect(-15, -12, 12, -12, R['bois'][5]); t.rect(12, -7, 21, -6, R['bois'][3])
    m = (((t.X + 2) / 14) ** 2 + ((t.Y + 12) / 8) ** 2 < 1) & (t.Y < -12); t.peindre(m, tons('or', .55 + (alea(t.X, t.Y // 2, 2) - .5) * .6 - (t.X + 2) * .012))
    for cx in (-9, 6):
        d = np.hypot(t.X - cx, t.Y + 4); t.peindre((d < 5.4) & (d > 3.4), R['bois'][1]); t.peindre((d <= 3.4) & ((t.X == cx) | (t.Y == -4)), R['bois'][4])
    return t.contour()


def panneau():
    t = Toile(34, 32, None, 26); t.rect(-1, -20, 0, 0, R['bois'][2]); t.rect(-9, -19, 8, -12, R['neuf'][3]); t.rect(-9, -19, 8, -19, R['neuf'][5]); t.rect(-9, -12, 8, -12, R['neuf'][1])
    for i in range(4): t.rect(9 + i, -18 + i, 9 + i, -13 - i, R['neuf'][3]) if i < 3 else None
    for x in (-6, -5, -3, -2, 0, 1, 3, 4): t.pt(x, -16, R['poutre'][1]); t.pt(x, -14, R['poutre'][1]) if x % 2 else None
    return t.contour()


def lanterne():
    t = Toile(16, 34, None, 28); t.rect(0, -20, 1, 0, R['poutre'][2]); t.rect(-1, -1, 2, 0, R['pierre'][2]); t.rect(-2, -25, 3, -20, R['poutre'][1]); t.rect(-1, -24, 2, -21, hexa('cfe6e0')); t.pt(0, -22, LUEUR[2]); t.rect(-1, -26, 2, -26, R['poutre'][2]); return t.contour()


def linge(P=None, g=0.0):
    """Corde à linge ; avec P, le bas des draps se soulève au vent."""
    t = Toile(56, 32, None, 25)
    for x in (-22, 21): t.rect(x, -18, x + 1, 0, R['bois'][3])
    for x in range(-20, 21): t.pt(x, -17 + round(2.5 * (1 - (x / 20) ** 2)), hexa('f4ece0'))
    for x, w, h, c in ((-17, 8, 10, 'fffaf4'), (-7, 5, 7, 'd98a92'), (0, 9, 9, '9cc0e0'), (11, 6, 8, 'f6e0a0')):
        k = hexa(c); f = tuple(int(v * .82) for v in k)
        for r in range(h + 1):
            d = 0 if P is None else round((1 + onde(P, 2, g - x / 60 - r / 40)) * r / h * 1.6)
            t.rect(x + d, -14 + r, x + d + w - 1, -14 + r, f if r == h else k); t.rect(x + d + w - 2, -14 + r, x + d + w - 1, -14 + r, f)
    return t.contour()
