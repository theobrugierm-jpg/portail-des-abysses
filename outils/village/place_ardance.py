# La Grande Place de Fondebraise de près : le Reliquaire des Cinq, la statue du maître, l'auberge, les habitants de la place.
# Même échelle que etals_ardance.py (habitants de 42 px) ; chaque fonction renvoie une Toile dont l'origine est au sol.
from forges_ardance import *

CHEV = ('2e1c26', '5a392e', '432a26', 'b5502a', '7a4a34')


def flamme(t, x, y, l=6, h=16, g=0):
    """Flamme posée en (x, y) : elle ondule et change de forme sans rupture dans la boucle."""
    k = np.clip((y - t.Y) / h, 0, 1); de = onde(2, g / 7 + (y - t.Y) / 40) * k * l * .45
    m = (np.abs(t.X - x - de) + (alea(t.X // 2, t.Y // 3, graine(g + 11)) - .5) * 2.6 < l * (1 - k) ** .7 * (.92 + .10 * float(onde(3, g / 5)))) & (t.Y <= y) & (t.Y > y - h)
    t.peindre(m, tons(BRAISE, np.clip(1.0 - np.abs(t.X - x - de) / l * .42 - k * .42, .34, .99)))


def etendard(t, x, y, h=60, w=20):
    """Grande bannière rouge à flamme d'or, liseré d'or, bas en pointe."""
    dy = t.Y - y; de = np.round(onde(1, -dy / 46) * np.clip(dy / h, 0, 1) * 1.8).astype(int); X = t.X - x - de; c = np.abs(X - w / 2 + .5); bas = h - 7 + (w / 2 - c) * .7
    m = (X >= 0) & (X < w) & (dy >= 0) & (dy <= bas); t.peindre(m, tons('rouge', np.clip(.50 - X / w * .14 + onde(1, -dy / 24 - X / 26) * .12 * np.clip(dy / 12, 0, 1), 0, .99)))
    t.peindre(m & ((X == 1) | (X == w - 2) | (dy > bas - 2.4)), R['or'][3]); t.rect(x - 2, y - 2, x + w + 1, y - 1, R['or'][3]); t.rect(x - 2, y - 2, x + w + 1, y - 2, R['or'][5])
    q = (dy - 9) / 17; l = np.where(q < .62, (np.clip(q, 0, 1) / .62) ** 1.4, np.sqrt(np.clip(1 - ((q - .62) / .38) ** 2, 0, 1))) * w * .24; m = (q >= 0) & (q <= 1) & (c <= l); t.peindre(m, R['or'][4]); t.peindre(m & (c <= l - 2.4) & (q > .5), R['or'][5])


def colonne(t, x, y0, y1, w=11):
    """Colonne cannelée de grès clair, base de basalte, chapiteau doré."""
    m = t.boite(x, y0 + 5, x + w - 1, y1); t.peindre(m, tons('sable', np.clip(.90 - (t.X - x) / w * .42 - (np.mod(t.X - x, 3) == 2) * .12, 0, .99)))
    t.rect(x - 2, y0, x + w + 1, y0 + 4, R['or'][3]); t.rect(x - 2, y0, x + w + 1, y0, R['or'][5]); t.rect(x - 1, y0 + 5, x + w, y0 + 5, R['or'][1]); mur_ardance(t, t.boite(x - 2, y1 - 6, x + w + 1, y1), 'basalte', x); t.rect(x - 2, y1 - 6, x + w + 1, y1 - 6, R['basalte'][5])


def vitrail(t, x, y, w=20, h=40, g=0):
    """Haut vitrail en arc : des flammes de verre rouge et or, éclairées de l'intérieur."""
    c = np.abs(t.X - x - w / 2 + .5); arc = (c / (w / 2)) ** 2 * w * .42; m = t.boite(x, y, x + w - 1, y + h) & (t.Y >= y + arc - .5); q = t.boite(x - 2, y - 2, x + w + 1, y + h) & (t.Y >= y - 2 + arc * .82)
    t.peindre(q, R['or'][3]); t.peindre(q & (t.X < x), R['or'][4]); k = (y + h - t.Y) / h; fl = c / (w / 2) + k * 1.1 + np.sin(t.Y / 4. + g) * .10
    t.peindre(m, tons(BRAISE, np.clip(1.10 - fl * .52 + (alea(t.X // 3, t.Y // 4, g) - .5) * .16 + .05 * onde(1, g / 7), .2, .97))); t.peindre(m & (fl > 1.45), tons('bain', np.clip(.34 + (alea(t.X // 3, t.Y // 4, g) - .5) * .4, 0, .9)))
    t.peindre(m & ((np.abs(fl - .55) < .05) | (np.abs(fl - 1.0) < .05) | (np.abs(fl - 1.45) < .05) | (c < 1)), R['basalte'][0]); t.rect(x - 3, y + h, x + w + 2, y + h + 2, R['or'][4]); t.rect(x - 3, y + h + 2, x + w + 2, y + h + 2, R['or'][1]); t.lueurs.append((x + w / 2, y + h * .6, 1.5))


# ---------------- le Reliquaire des Cinq ----------------
def flammette(t, x, y, h, coul=None):
    """Petite flamme d'or en relief, centrée en x, base en y."""
    for i in range(h): q = i / h; l = (q / .62) ** 1.4 if q < .62 else math.sqrt(max(0, 1 - ((q - .62) / .38) ** 2)); l = round(l * h * .36); t.rect(x - l, y - h + i, x + l, y - h + i, R['or'][4 if q < .6 else 5] if coul is None else coul)


def tour_feu(t, cx, l, y0, y1, g=0, feu=12, banniere=0):
    """Tour carrée de grès et de basalte, de y1 (sol) à y0 (créneaux), un feu au sommet."""
    B0, O = R['basalte'], R['or']; a, b = cx - l, cx + l; m = t.boite(a, y0, b, y1); mur_ardance(t, m, 'sable', 20 + g); t.ombrer(t.boite(cx + l // 3, y0, b, y1), .22, (90, 40, 70))
    for x in (a - 2, b - 5): q = t.boite(x, y0, x + 7, y1); mur_ardance(t, q, 'basalte', g + 2); t.rect(x, y0, x, y1, B0[5]); t.rect(x + 7, y0, x + 7, y1, B0[0])          # chaînes d'angle
    mur_ardance(t, t.boite(a - 5, y1 - 22, b + 5, y1), 'basalte', g); t.rect(a - 5, y1 - 23, b + 5, y1 - 22, B0[5]); t.rect(a - 3, y1 - 25, b + 3, y1 - 24, R['sable'][5])
    for y in (y0 + 18, y0 + (y1 - y0) // 2 + 14): t.rect(a - 3, y, b + 3, y + 3, O[3]); t.rect(a - 3, y, b + 3, y, O[5]); t.rect(a - 3, y + 4, b + 3, y + 4, B0[0])
    if banniere: etendard(t, cx - 9, y0 + 28, banniere, 18)
    for i in range(4): t.rect(a - 3 - i, y0 + 3 - i * 2, b + 3 + i, y0 + 4 - i * 2, B0[2 + i % 2]); t.rect(a - 3 - i, y0 + 3 - i * 2, a + 4, y0 + 3 - i * 2, B0[4])
    mur_ardance(t, t.boite(a - 7, y0 - 12, b + 7, y0 - 4), 'basalte', 3 + g); t.rect(a - 7, y0 - 12, b + 7, y0 - 12, B0[5]); n = (2 * l + 14) // 11
    for i in range(n): x = a - 7 + round(i * (2 * l + 14 - 7) / (n - 1)); mur_ardance(t, t.boite(x, y0 - 19, x + 7, y0 - 12), 'basalte', 5 + i); t.rect(x, y0 - 19, x + 7, y0 - 19, B0[5])
    f = Toile(80, 60, None, 48)
    for dx, e, q in ((-feu * .5, .62, 3), (feu * .5, .60, 5), (0, .85, 1)): flamme(f, dx, 0, feu * e, feu * 2.1 * (.75 + .25 * (q == 1)), q + g)
    f.a[f.Y > 0] = 0; t.coller(f, cx, y0 - 13); t.lueurs.append((cx, y0 - 20, 1.6 + feu / 6))
    for i in range(n): x = a - 7 + round(i * (2 * l + 14 - 7) / (n - 1)); mur_ardance(t, t.boite(x, y0 - 16, x + 7, y0 - 12), 'basalte', 5 + i)


def grand_reliquaire():
    """L'ancienne forge du maître, devenue une masse de grès et de basalte : cinq feux (la grande cheminée et quatre tours), nef à six colonnes, ailes à hauts vitraux.
    Aucune arme en façade. 640 px de large, 315 de haut ; origine au pied de la terrasse."""
    t = Toile(700, 370, None, 326); B0, O = R['basalte'], R['or']; Z = -36                                 # Z = niveau de la terrasse
    # la grande cheminée, derrière la nef
    k = np.clip((-150 - t.Y) / 130, 0, 1); dem = 62 - k * 12; m = (np.abs(t.X) <= dem) & (t.Y <= -150) & (t.Y >= -280); mur_ardance(t, m, 'basalte', 8); t.peindre(m & (t.X < -dem * .5), tons('basalte', .80 + (alea(t.X // 6, t.Y // 5, 2) - .5) * .25)); t.ombrer(m & (t.X > dem * .35), .4)
    for y in (-244, -274): b = m & (t.Y >= y) & (t.Y <= y + 5); t.peindre(b, tons('or', np.clip(.76 - t.X / 80 - (t.Y >= y + 4) * .3, 0, .99)))
    for x in (-32, -16, 0, 16, 32):                        # cinq runes incandescentes
        for dx, dy in ((0, -7), (0, -6), (-1, -5), (1, -5), (-2, -4), (2, -4), (-3, -3), (3, -3), (0, -3), (0, -2), (0, -1), (0, 0), (-1, 1), (1, 1), (-2, 2), (2, 2), (0, 3), (0, 4)): t.rect(x + dx, -255 + dy, x + dx, -255 + dy, BRAISE[int(np.clip(round(3.9 + 1.1 * float(onde(1, dy / 14 + x / 60))), 3, 5))])
        t.lueurs.append((x, -255, .8))
    mur_ardance(t, t.boite(-54, -286, 54, -278), 'basalte', 3); t.rect(-54, -286, 54, -286, B0[5]); t.ombrer(t.boite(22, -286, 54, -278), .35)
    f = Toile(140, 60, None, 44); [flamme(f, x, 0, l, h, q) for x, l, h, q in ((-32, 11, 17, 3), (32, 11, 16, 5), (-15, 15, 22, 2), (16, 15, 23, 6), (0, 19, 27, 1))]; f.a[f.Y > 0] = 0; t.coller(f, 0, -287); t.lueurs += [(0, -294, 5.4), (-26, -290, 2.4), (26, -290, 2.4)]
    for x in range(-54, 50, 12): mur_ardance(t, t.boite(x, -293, x + 7, -286), 'basalte', 5); t.rect(x, -293, x + 7, -293, B0[5])
    # ailes : hauts vitraux entre des contreforts de basalte
    for s in (-1, 1):
        a, b = (-272, -140) if s < 0 else (140, 272); mur_ardance(t, t.boite(a, -146, b, Z), 'sable', 5 + s); mur_ardance(t, t.boite(a - 1, Z - 15, b + 1, Z), 'basalte', 4); t.rect(a - 1, Z - 16, b + 1, Z - 16, R['sable'][5]); mur_ardance(t, t.boite(a, -146, b, -132), 'basalte', 7); t.rect(a, -131, b, -130, O[3]); t.rect(a, -131, b, -131, O[5])
        for i in range(3): vitrail(t, a + 13 + i * 41, -122, 24, 66, i + s * 3 + 3)
        for x in (a + 44, a + 85):
            q = t.poly([(x - 1, -140), (x + 6, -140), (x + 9, -96), (x + 9, Z), (x - 4, Z), (x - 4, -96)]); mur_ardance(t, q, 'basalte', x); t.peindre(q & (t.X <= x - 2 + (t.Y < -96) * 2), B0[4]); t.ombrer(q & (t.X > x + 5), .35); flammette(t, x + 2, -106, 15)
        t.rect(a - 3, -149, b + 3, -146, O[3]); t.rect(a - 3, -149, b + 3, -149, O[5]); toit_long(t, a, b, -149, 44, 'sombre', 8, None, .5, 4, 0, 6)
        for x in range(a + 10, b - 6, 10): t.rect(x, -197, x + 1, -194, O[4]); t.rect(x - 1, -195, x + 2, -194, O[3])       # crête dorée
        t.ombrer(t.boite(a, -146, a + 12, Z) if s > 0 else t.boite(b - 10, -146, b, Z), .30)
        tour_feu(t, s * 292, 23, -204, Z, 2 + s, 13, 74)
    # les deux tours qui serrent la nef
    for s in (-1, 1): tour_feu(t, s * 122, 21, -238, Z, 6 + s, 13, 96)
    # nef
    n = Toile(280, 260, None, 230); mur_ardance(n, n.boite(-94, -134, 94, 0), 'sable', 12); mur_ardance(n, n.boite(-97, -14, 97, 0), 'basalte', 6); n.rect(-97, -15, 97, -15, R['sable'][5]); toit_pignon(n, -94, 94, -134, 52, 18, 'sombre', 7, 0, 7)
    q = (n.Y <= -134) & (n.Y >= -134 - 48 * (1 - np.abs(n.X) / 98)) & (np.abs(n.X) <= 94); mur_ardance(n, q, 'sable', 3)
    for x in range(-101, 102): y = -136 - round(52 * (1 - abs(x) / 101)); n.rect(x, y - 1, x, y + 3, O[4 if x < 0 else 3]); n.rect(x, y - 1, x, y - 1, O[5 if x < 0 else 4])
    n.rect(-98, -138, 98, -129, O[3]); n.rect(-98, -138, 98, -138, O[5]); n.rect(-98, -129, 98, -129, O[1]); [n.rect(x, -135, x + 3, -132, O[5]) for x in range(-92, 92, 8)]
    d = np.hypot(n.X, n.Y + 157); an = np.arctan2(n.Y + 157, n.X); n.peindre(d < 18.5, O[3]); n.peindre(d < 16.5, tons(BRAISE, np.clip(1.02 - d / 20 + .05 * onde(1), .3, .99))); n.peindre((d < 16.5) & (d > 5) & (np.mod(an / 6.2832 * 5 + .25, 1) < .08), B0[0]); n.peindre(np.abs(d - 6) < .8, O[2]); n.lueurs.append((0, -157, 3.0))      # rosace à cinq pétales
    for s in (-1, 1):                                      # rinceaux du fronton
        for i in range(5): x = s * (27 + i * 10); n.peindre((np.abs(np.hypot(n.X - x, n.Y + 144) - 4) < .8) & (n.Y < -140), O[4])
    # la porte ouverte : au fond de la grande salle, une vitrine sur un socle de basalte
    w, h = 29, 92; c = np.abs(n.X); arc = (c / w) ** 2 * 21; cad = (c <= w + 8) & (n.Y <= 0) & (n.Y >= -h - 8 + (c / (w + 8)) ** 2 * 22); n.peindre(cad, tons('basalte', .66 + (alea(np.floor(np.arctan2(n.Y + 46, n.X) * 8).astype(int), n.Y // 9 * (c > w), 2) - .5) * .3)); m = (c <= w) & (n.Y <= 0) & (n.Y >= -h + arc)
    n.peindre(m, tons(rampe('2a1420 4c1f26 7a3226 a8522c d8823c f6b65a'), np.clip(.20 + (n.Y + h) / h * .64 - c / w * .16 + (alea(n.X // 5, n.Y // 5, 3) - .5) * .08, 0, .99)))
    for x in (-24, -17, 14, 21): n.rect(x, -h + (24 if abs(x + 1.5) > 18 else 18), x + 2, -14 - (abs(x + 1.5) < 18) * 6, hexa('4c1f26'))
    n.peindre(m & (n.Y > -18) & (c < 7 + (n.Y + 18) * .6), R['rouge'][3]); n.peindre(m & (n.Y > -18) & (np.abs(c - 6 - (n.Y + 18) * .6) < .8), O[3])      # tapis
    n.rect(-8, -28, 8, -17, B0[2]); n.rect(-8, -28, 8, -28, B0[5]); n.rect(-6, -47, 6, -29, R['bain'][3]); n.rect(-5, -46, 5, -30, hexa('f8d890')); n.rect(-6, -47, 6, -47, O[5]); [n.pt(-3, y, (255, 255, 255)) for y in (-44, -43, -42)]; n.lueurs += [(0, -38, 3.0), (0, -12, 2.2)]
    n.peindre(np.abs(np.abs(n.X) - w - .5) < 1.1 * (cad & (n.Y > -h + 21)), O[2]); flammette(n, 0, -h - 11, 19)
    for x in (-88, -65, -49, 36, 52, 75): colonne(n, x, -128, 0, 13)
    n.contour(); t.coller(n, 0, Z)
    # terrasse à deux niveaux et grand escalier
    m = t.boite(-326, Z + 1, 326, -20); t.peindre(m, tons('dalle', np.clip(.80 + ((t.X // 15 + t.Y // 5) % 2) * .07 + (alea(t.X // 15, t.Y // 5, 2) - .5) * .1, 0, .99))); mur_ardance(t, t.boite(-326, -19, 326, 6), 'basalte', 3); t.rect(-328, -21, 328, -18, R['dalle'][5]); t.rect(-328, -17, 328, -17, B0[0]); t.ombrer(t.boite(-326, Z + 1, 326, Z + 4), .3)
    for x in range(-318, 319, 22): (abs(x) > 112) and (t.rect(x - 1, -12, x + 1, 2, B0[1]), flammette(t, x, 1, 11, O[3]))
    for i in range(10): y = -20 + i * 5; l = 80 + i * 3; t.rect(-l, y, l, y + 2, R['dalle'][5]); t.rect(-l, y + 3, l, y + 4, R['dalle'][2]); t.rect(l - 16, y, l, y + 2, R['dalle'][4])
    t.peindre(t.boite(-15, -20, 15, 29) & (np.mod(t.Y + 20, 5) < 3), R['rouge'][3]); t.peindre(t.boite(-15, -20, 15, 29) & (np.mod(t.Y + 20, 5) >= 3), R['rouge'][1]); [t.rect(x, -20, x + 1, 29, O[3]) for x in (-15, 14)]      # tapis rouge
    for x in (-120, 120):                                  # grandes vasques de feu
        mur_ardance(t, t.boite(x - 11, -20, x + 11, 14), 'basalte', 2); t.rect(x - 11, -20, x - 10, 14, B0[5]); t.ombrer(t.boite(x + 4, -20, x + 11, 14), .3); t.rect(x - 13, 10, x + 13, 14, B0[3]); t.rect(x - 13, -23, x + 13, -20, B0[5]); t.rect(x - 4, -32, x + 4, -23, B0[2]); m = ell(t, x, -37, 18, 8) & (t.Y >= -39); t.peindre(m, tons('or', np.clip(.6 - (t.X - x) / 40, 0, .99))); t.rect(x - 18, -40, x + 18, -38, O[5]); flammette(t, x, 5, 14)
        for dx, l, h, q in ((-7, 9, 24, 2), (7, 9, 22, 4), (0, 12, 34, 1)): flamme(t, x + dx, -40, l, h, q + x % 5)
        t.lueurs.append((x, -52, 4.2))
    for x in (-246, -204, 204, 246): m = t.poly([(x - 9, -32), (x + 9, -32), (x + 7, -19), (x - 7, -19)]); t.peindre(m, tons('terracotta', np.clip(.62 - (t.X - x) / 30, 0, .99))); t.coller(cypres(46, x % 7), x, -30)
    return t.contour()


def grande_statue():
    """Le maître à l'enclume, marteau levé, en cuivre poli ; fleurs et bougies au pied."""
    t = Toile(110, 200, None, 178); C, B0 = R['cuivre'], R['basalte']
    def vol(pts, v, c=0, k=.03, trait=True):               # un volume : lumière à gauche, ombre à droite, contour sombre
        m = pts if isinstance(pts, np.ndarray) else t.poly(pts); q = np.zeros_like(m); q[1:] |= m[:-1]; q[:-1] |= m[1:]; q[:, 1:] |= m[:, :-1]; q[:, :-1] |= m[:, 1:]
        if trait: t.peindre(q & ~m & (t.a[..., 3] > 0), C[0])
        t.peindre(m, tons('cuivre', np.clip(v - (t.X - c) * k, .12, .95)))
    mur_ardance(t, t.boite(-32, -40, 32, 0), 'basalte', 2); t.ombrer(t.boite(18, -40, 32, 0), .3); mur_ardance(t, t.boite(-37, -7, 37, 0), 'basalte', 4); t.rect(-37, -8, 37, -8, B0[5]); t.rect(-36, -45, 36, -40, B0[4]); t.rect(-36, -45, 36, -45, B0[5]); t.rect(-36, -40, 36, -40, B0[1])
    t.rect(-17, -33, 17, -16, R['or'][2]); t.rect(-16, -32, 16, -17, R['or'][4]); [t.rect(-12 + (i == 3) * 5, -30 + i * 3, 12 - (i == 3) * 5, -30 + i * 3, R['or'][1]) for i in range(4)]
    vol([(9, -108), (15, -104), (27, -114), (22, -119)], .50, 18); vol([(21, -116), (28, -113), (29, -127), (22, -128)], .56, 25)                                  # bras droit levé
    t.ligne(25, -130, 22, -150, C[1], 3); t.ligne(24, -130, 21, -150, C[3], 1); vol([(9, -163), (33, -166), (35, -152), (11, -149)], .60, 22, .012); t.ligne(9, -163, 33, -166, C[5], 1); t.rect(21, -134, 28, -128, C[3]); t.rect(21, -134, 28, -134, C[4])
    vol([(-9, -66), (0, -66), (-1, -46), (-10, -46)], .46, -5); vol([(1, -66), (10, -66), (12, -46), (3, -46)], .38, 7); vol([(-13, -50), (-1, -50), (-1, -46), (-14, -46)], .30, -7); vol([(3, -50), (14, -50), (16, -46), (3, -46)], .26, 9)      # jambes, bottes
    vol([(-13, -107), (13, -108), (11, -80), (-10, -80)], .60, 0); vol([(-9, -101), (8, -101), (10, -80), (13, -54), (-12, -54), (-10, -80)], .74, 0, .022); t.ligne(-9, -101, -11, -108, C[1], 2); t.ligne(8, -101, 10, -108, C[1], 2)                # buste, tablier et bretelles
    t.rect(-10, -80, 10, -78, C[1]); t.rect(-2, -81, 2, -77, R['or'][5]); [t.ligne(x, -74, x + x // 4, -56, C[2], 1) for x in (-6, 0, 6)]
    vol([(-36, -64), (-17, -64), (-19, -58), (-24, -56), (-23, -51), (-18, -46), (-34, -46), (-29, -51), (-28, -57), (-34, -60), (-41, -62)], .42, -28, .014); t.rect(-36, -64, -17, -64, C[4])                                            # enclume
    vol([(-14, -107), (-8, -103), (-12, -88), (-20, -88)], .66, -13); vol([(-20, -89), (-12, -87), (-20, -69), (-26, -71)], .72, -18); vol(ell(t, -23, -68, 4, 4), .74, -23); t.ligne(-34, -67, -20, -67, R['or'][5], 2)                                # bras gauche, l'ouvrage sur l'enclume
    vol(ell(t, 0, -116, 8.5, 9), .66, 0); vol([(-8, -116), (-5, -113), (5, -113), (8, -116), (7, -106), (3, -99), (0, -97), (-4, -99), (-7, -106)], .36, 0, .02, False); vol(ell(t, 0, -119, 9, 8.6) & (t.Y < -120) & (t.Y > -127), .34, 0, .02, False)               # tête, barbe, cheveux
    t.rect(-8, -121, 8, -120, C[5]); t.rect(-4, -118, -2, -117, C[0]); t.rect(2, -118, 4, -117, C[0]); t.rect(-1, -117, 0, -114, C[5]); t.rect(-4, -112, 3, -111, C[2]); [t.ligne(x, -108, x // 2, -100, C[2], 1) for x in (-4, 0, 4)]
    r = float(onde(1)); (r > .5) and [t.pt(12 + a, -161 + b, (255, 255, 240)) for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))]                                                              # éclat du soleil sur le marteau
    t.contour()
    for i in range(12):                                    # fleurs et bougies déposées
        x = int(-34 + i * 6); y = 4 + i % 2 * 2
        if i % 3 == 1: t.rect(x, y - 7, x + 2, y, R['lin'][5]); t.rect(x + 2, y - 7, x + 2, y, R['lin'][3]); t.pt(x + 1, y - 8, BRAISE[5]); t.pt(x + 1 + ((IMAGE + i * 3) % 8 < 4), y - 9, BRAISE[4]); t.lueurs.append((x + 1, y - 8, .5))
        else: t.rect(x - 1, y - 2, x + 3, y, R['cypres'][2]); [t.rect(x + a, y + b, x + a + 1, y + b + 1, FLEURS[(i + a) % 5]) for a, b in ((-2, -3), (0, -5), (2, -3))]
    return t


def fontaine_place(g=0):
    """Une des deux fontaines : bassin de basalte, pilier coiffé de cuivre, quatre jets."""
    t = Toile(130, 110, None, 88); e = lambda a, b, y: (t.X / a) ** 2 + ((t.Y - y) / b) ** 2 < 1
    m = e(54, 19, -2) | e(54, 19, -13) | t.boite(-53, -13, 53, -2); an = np.arcsin(np.clip(t.X / 55, -1, 1)) * 9; lig = t.Y - np.round(np.sqrt(np.clip(1 - (t.X / 55) ** 2, 0, 1)) * 18).astype(int); t.peindre(m, tons('basalte', np.clip(.56 - t.X / 54 * .22 + (alea(np.floor(an).astype(int), lig // 6, 3) - .5) * .22 - ((np.mod(an, 1) < .07) | (lig % 6 == 0)) * .16, 0, .99)))
    t.peindre(e(54, 19, -14), tons('dalle', .82 - t.X / 54 * .14)); t.peindre(e(47, 15, -14), R['bain'][0]); b = e(47, 15, -12) & e(47, 15, -14); d = np.hypot(t.X, (t.Y + 14) * 2.8); t.peindre(b, tons('bain', np.clip(.54 + np.sin(d * .42 - 4 * np.pi * P) * .15 + (alea(t.X // 5, t.Y // 2, 3 + g) - .5) * .22, 0, .99))); t.peindre(b & (alea((t.X + 3 * int(P * 8)) // 4, t.Y, graine(4 + g, 4)) > .95), R['bain'][5])
    mur_ardance(t, t.boite(-8, -50, 8, -14), 'basalte', 2); t.ombrer(t.boite(3, -50, 8, -14), .3); t.rect(-12, -55, 12, -50, R['cuivre'][3]); t.rect(-12, -55, 12, -55, R['cuivre'][5]); m = t.poly([(-11, -56), (11, -56), (0, -68)]); t.peindre(m, tons('cuivre', np.clip(.6 - t.X / 24, 0, .99))); t.rect(-1, -72, 1, -68, R['or'][4])
    t.rect(-5, -45, 4, -37, R['cuivre'][4]); t.rect(-3, -43, -2, -42, ENCRE); t.rect(1, -43, 2, -42, ENCRE); t.rect(-1, -40, 0, -38, ENCRE)       # mascaron
    for s, L in ((-1, 26), (1, 26), (-1, 13), (1, 13)):
        for i in range(34): k = i / 33; x = int(round(s * (8 + L * k))); y = int(round(-46 + (L - 20) * .1 - math.sin(k * 1.9) * 5 + k * k * 34)); c = (i - IMAGE * 2) % 8; t.rect(x, y, x + (s > 0), y + 1, R['bain'][5 if c < 4 else 4])
        q = (IMAGE + L) % 8; [t.pt(s * (8 + L) + o * (1 + q // 2), -14 - (q % 4 < 2), R['bain'][5]) for o in (-1, 1)]
    for i in range(20): c = (i - IMAGE * 2) % 8; t.rect(-1, -37 + i, 0, -37 + i, R['bain'][5 if c < 4 else 3])
    return t.contour()


# ---------------- autour de la place ----------------
def auberge_pelerins():
    """Façade de l'auberge : arcades éclairées, balcon fleuri, volets, enseigne à la flamme."""
    t = Toile(270, 260, None, 236); a, b = -108, 96; mur_ardance(t, t.boite(a, -196, b, 0), 'terracotta', 3); mur_ardance(t, t.boite(a, -12, b, 0), 'basalte', 2); t.rect(a, -13, b, -13, R['terracotta'][5]); t.ombrer(t.boite(b - 12, -196, b, 0), .2)
    for i in range(4):
        x = a + 10 + i * 49; portail(t, x, 30, 52, 'bois', -1, i != 2, 'sable') if i == 2 else baie(t, x, -52, 30, 40, True, 'sable')
        if i == 2: t.peindre(t.boite(x + 4, -46, x + 25, -1), tons(np.array(LUEUR, np.uint8), .7 - np.abs(t.X - x - 15) * .03)); t.ombrer(t.boite(x + 4, -46, x + 25, -38), .4)
        for y, l in ((-116, i % 2 == 0), (-176, i in (1, 2))):
            baie(t, x + 6, y, 18, 32, l, 'sable'); V = VOLETS['vert']
            for s in (x - 5, x + 26): t.rect(s, y + 1, s + 8, y + 32, V[1]); t.rect(s, y + 1, s, y + 32, V[2]); [t.rect(s + 2, yy, s + 7, yy, V[0]) for yy in range(y + 4, y + 31, 3)]
    t.rect(a, -138, b, -136, R['sable'][5]); t.rect(a, -135, b, -135, R['terracotta'][1])
    bois_tex(t, t.boite(a, -80, b + 4, -75), 'bois', 3, 5, False, .6); t.ombrer(t.boite(a, -74, b, -68), .4); [t.rect(x, -96, x + 1, -80, R['bois'][2]) for x in range(a + 2, b + 4, 6)]; t.rect(a, -98, b + 4, -96, R['bois'][4])         # balcon
    for k in range(66): x = a + k * 3.1; q = int(round(float(onde(1, k / 9)) * .7)); t.rect(x, -103 + k % 4 + q, x + 3, -96 + k % 5, R['lierre'][2 + k % 3]); (k % 2) and t.rect(x + 1, -104 + k % 5 + q, x + 2, -103 + k % 5 + q, R['laurier'][3 + k % 3])
    toit_long(t, a, b, -196, 40, 'rouge', 0, None, .5, 4, 0, 6); lierre(t, b - 26, -190, b, -6, 5, .55, True)
    velum_ = t.poly([(a, -66), (b - 60, -66), (b - 52, -50), (a - 6, -50)]); t.peindre(velum_, np.array([hexa('c8402c'), hexa('f8e8c8')], np.uint8)[(t.X // 9) % 2]); t.ombrer(velum_ & (t.Y > -54), .18); t.ombrer(t.boite(a, -49, b - 54, -42), .3)
    t.rect(b, -128, b + 26, -126, R['basalte'][2]); o = int(round(float(onde(1)))); t.rect(b + 6 + o // 2, -126, b + 6 + o // 2, -122, R['basalte'][3]); t.rect(b + 21 + o // 2, -126, b + 21 + o // 2, -122, R['basalte'][3]); x = b + 2 + o; t.rect(x, -122, x + 23, -98, R['or'][3]); t.rect(x + 1, -121, x + 22, -99, R['rouge'][2]); [t.rect(x + 11 - l, -119 + i, x + 12 + l, -119 + i, R['or'][4 + (i > 9)]) for i, l in enumerate((0, 0, 1, 1, 2, 3, 3, 4, 5, 5, 5, 4, 3))]; t.rect(x + 4, -103, x + 19, -102, R['or'][4])
    return t.contour()


def tablee(g=0, cl=(('6a7a4a', '5a392e', 0), ('d8a050', '2e1c26', 2))):
    """Table de terrasse et deux voyageurs."""
    t = Toile(90, 70, None, 58); [t.coller(personne(r, c, p, 'pq'[i], bras='avant', dec=g / 5 + i / 2, jupe=i == g % 2), (-20, 20)[i], -1) for i, (r, c, p) in enumerate(cl)]
    t.rect(-1, -14, 1, 0, R['bois'][2]); t.rect(-6, -1, 6, 0, R['bois'][2]); m = ell(t, 0, -16, 15, 5); t.peindre(m, tons('neuf', np.clip(.64 - t.X / 40, 0, .99))); t.peindre(m & (t.Y > -14), R['neuf'][1]); cruche(t, 1, -16, 'terracotta', 10); [(t.rect(x, -19, x + 3, -15, R['cuivre'][3]), t.rect(x, -19, x + 3, -19, R['cuivre'][5])) for x in (-10, 7)]; return t.contour()


def maison_place(w, teinte, g, haut=170, boutique=True):
    """Maison bourgeoise au bord de la place : boutique en bas, volets, corniche, toit rouge."""
    t = Toile(w + 40, haut + 80, None, haut + 56); a, b = -w // 2, w // 2; mur_ardance(t, t.boite(a, -haut, b, 0), teinte, g); mur_ardance(t, t.boite(a, -12, b, 0), 'basalte', g); t.rect(a, -13, b, -13, R[teinte][5]); t.ombrer(t.boite(b - 9, -haut, b, 0), .2); n = w // 42
    for i in range(n):
        x = a + round((i + .5) * w / n) - 8
        if i == g % n: portail(t, x - 4, 24, 46, VOLETS['bleu'], -1)
        else: baie(t, x - 4, -46, 24, 32, boutique, 'sable')
        for j, y in enumerate(range(-104, -haut + 20, -56)):
            baie(t, x, y, 16, 32, alea(i, j, g) > .5, 'sable'); V = VOLETS[('rouge', 'bleu', 'vert')[g % 3]]
            for s in (x - 11, x + 18): t.rect(s, y + 1, s + 8, y + 32, V[1]); t.rect(s, y + 1, s, y + 32, V[2]); [t.rect(s + 2, yy, s + 7, yy, V[0]) for yy in range(y + 4, y + 31, 3)]
            t.rect(x - 9, y + 33, x + 25, y + 36, R['bois'][3]); [t.rect(x - 8 + k * 3, y + 29 + k % 3, x - 5 + k * 3, y + 33, (R['lierre'][3], R['laurier'][4], R['lierre'][4])[(k + int(float(onde(1, k / 7)) > .3)) % 3]) for k in range(11)]
    t.rect(a, -62, b, -60, R['sable'][5]); t.rect(a, -59, b, -59, R[teinte][1]); toit_long(t, a, b, -haut, 38, 'rouge', 12, None, .5, g, 0, 6); return t.contour()


def panneau():
    """Panneau des annonces, sous un petit toit de tuiles."""
    t = Toile(80, 80, None, 68); [bois_tex(t, t.boite(x, -46, x + 3, 0), 'bois', x, 4, True, .5) for x in (-22, 19)]; bois_tex(t, t.boite(-24, -44, 24, -16), 'bois', 3, 6, False, .44); toit_long(t, -24, 24, -44, 12, 'rouge', 5, None, 0, 2, 0, 4)
    for x, y, w, h, c in ((-20, -40, 12, 16, 'f6ecd0'), (-5, -41, 10, 12, 'f0dcae'), (8, -40, 13, 18, 'f8f0dc'), (-5, -27, 10, 9, 'f6ecd0')): t.rect(x, y, x + w, y + h, hexa(c)); [t.rect(x + 2, yy, x + w - 2 - (yy % 4), yy, R['bois'][3]) for yy in range(y + 4, y + h - 1, 2)]; t.pt(x + w // 2, y + 1, R['rouge'][3])
    t.rect(12, -27, 15, -24, R['rouge'][3]); return t.contour()


def peintre():
    """Peintre devant son chevalet : sur la toile, le Reliquaire en petit."""
    t = Toile(90, 80, None, 66); [t.ligne(12, -44, x, 0, R['bois'][3], 2) for x in (2, 13, 25)]; t.rect(0, -46, 26, -18, R['lin'][5]); t.rect(2, -44, 24, -20, R['roc'][4]); t.rect(2, -26, 24, -20, R['dalle'][4]); t.rect(5, -33, 21, -26, R['sable'][4]); t.rect(4, -36, 22, -33, R['sombre'][3]); t.rect(11, -42, 15, -34, R['basalte'][3]); t.rect(12, -44, 14, -43, BRAISE[3]); t.rect(12, -31, 14, -26, BRAISE[3]); t.rect(-1, -18, 27, -16, R['bois'][4])
    u = personne('4a6a8a', '7a4a34', 0, 'p', bras='rien', coiffe='calot', tissu='7a3a5a', tablier='f0e0c0'); o = int(round(1.6 * float(onde(1)))); u.ligne(0, -19, 9, -23 + o, deg('4a6a8a')[3], 4); u.rect(9, -25 + o, 11, -23 + o, deg(PEAUX[0])[4]); u.ligne(11, -24 + o, 17, -27 + o, R['bois'][4], 1); u.contour(); t.coller(u, -16, 1)
    t.rect(-34, -8, -24, 0, R['bois'][3]); [t.rect(-33 + i * 3, -10, -32 + i * 3, -8, (R['rouge'][3], R['or'][4], R['bain'][3])[i]) for i in range(3)]; return t.contour()


def capuche(pas=3):
    """L'étranger : manteau violet sombre, capuche, gants, dos tourné à moitié. Il quitte la place."""
    t = Toile(76, 74, 38, 62); V = rampe('140f20 221a36 30264c 43366a 5a4a8a 7a52b8'); k = np.clip((t.Y + 34) / 30, 0, 1); v = float(onde(1)) * 1.5
    for x in (-3, 3): t.rect(x - 1, -5, x + 3, -1, V[0]); t.rect(x - 1, -1, x + 5, 0, ENCRE)
    m = (t.Y >= -26) & (t.Y <= -4) & (t.X <= 6 + k * 2) & (t.X >= -6 - k * (9 + v)); t.peindre(m, tons(V, np.clip(.46 + np.sin(t.X * .9 + t.Y * .12) * .14 - t.X * .012, 0, .99))); t.peindre(m & (t.Y >= -5), V[5]); m = t.poly([(-6, -24), (-10, -8), (-25 - v, -7), (-19 - v, -16), (-7, -27)]); t.peindre(m, tons(V, .60)); t.ligne(-24 - v, -7, -10, -7, V[5], 1)
    m = ell(t, 0, -27, 9, 5); t.peindre(m, tons(V, np.clip(.62 - t.X * .02, 0, .99))); t.rect(5, -23, 8, -12, V[2]); t.rect(5, -12, 8, -10, V[0]); m = ell(t, -1, -36, 9, 9) | t.poly([(-9, -40), (-13, -44), (-3, -45)]); t.peindre(m, tons(V, np.clip(.64 - t.X * .03 - (t.Y + 36) * .012, 0, .99)))
    m = ell(t, 4, -35, 5, 6) & (t.X > 1); t.peindre(m, V[5]); m = ell(t, 5, -34, 4, 5) & (t.X > 2); t.peindre(m, hexa('efd2c8')); t.rect(3, -39, 8, -37, V[0]); t.rect(6, -35, 6, -34, hexa('3a78c0')); t.rect(4, -25, 5, -24, hexa('dcdcf0')); return t.contour()


def cadet():
    """Tobie : roux, écharpe et veste rouges, carnet ouvert à la main."""
    t = personne('b02a30', 'd8541c', 4, 'p', bras='avant', objet='livre'); y = -30; q = R['rouge']; t.rect(-4, y + 4, 4, y + 7, q[2]); t.rect(-7, y + 5, -4, y + 13, q[3]); [t.rect(x, y - 8 - h, x, y - 5, hexa(('d8541c', 'f07a2c')[x % 3 == 0])) for x, h in zip(range(-6, 7), (0, 2, 1, 3, 2, 1, 3, 2, 3, 1, 2, 1, 0))]; t.rect(-3, -12, 3, -11, R['or'][3]); return t.contour()


def patrouille(n=5, dec=0.0, ecart=25, vers=1, enseigne=True):
    """Colonne de soldats au pas, tournée vers la droite (vers = 1) : porte-enseigne en tête, puis les lances."""
    t = Toile(n * ecart + 90, 112, 45, 96); v = 'p' if vers > 0 else 'q'; ordre = range(n)
    for i in ordre: rang = (n - 1 - i) if vers > 0 else i; t.coller(soldat_a(v, 'enseigne' if enseigne and rang == 0 else 'lance', dec + rang * .5, CHEV[(i * 2 + n) % 5], (i * 3 + n) % 5, 3 if rang % 2 else 2, femme=i % 3 == 1), i * ecart, 0)
    return t


def facade_fond(w, h, teinte, g=0, toit='rouge', loin=.0):
    """Maison de l'arrière-plan, demi-échelle : volets, corniche, toit de tuiles, pignon ou terrasse. loin = 0 à 1 : voile de chaleur."""
    t = Toile(w + 40, h + 90, None, h + 70); a, b = -(w // 2), w - w // 2 - 1; V = VOLETS[('rouge', 'bleu', 'vert')[g % 3]]
    if toit: cheminee_a(t, (a + 12, b - 18)[g % 2], -h - 22, 15, 8, g % 4 == 0)
    mur_ardance(t, t.boite(a, -h, b, 0), teinte, g); t.ombrer(t.boite(b - w // 6, -h, b, 0), .20, (90, 40, 70)); t.rect(a, -h, a, 0, R[teinte][5]); n = max(2, round(w / 23))
    for j, y in enumerate(range(-h + 9, -27, 31)):
        for i in range(n):
            x = a + round((i + .5) * w / n) - 5; baie(t, x, y, 10, 18, alea(i, j, g) > .62, 'sable')
            for s in (x - 6, x + 11): t.rect(s, y + 1, s + 4, y + 17, V[1]); t.rect(s, y + 1, s, y + 17, V[2]); [t.rect(s + 1, yy, s + 4, yy, V[0]) for yy in range(y + 3, y + 17, 3)]
            if (i + j + g) % 3 == 0: t.rect(x - 4, y + 17, x + 13, y + 20, R['bois'][3]); [t.rect(x - 3 + q * 3, y + 14 + q % 2, x - 1 + q * 3, y + 17, (R['lierre'][3], R['laurier'][4])[q % 2]) for q in range(6)]
        t.rect(a, y + 25, b, y + 26, R['sable'][4]); t.rect(a, y + 27, b, y + 27, R[teinte][1])
    if toit == 'pignon': toit_pignon(t, a, b, -h, w * .42, 12, 'rouge', g, 0, 5); q = (t.Y <= -h) & (t.Y >= -h - w * .37 * (1 - np.abs(t.X) / (w / 2 + 3))) & (np.abs(t.X) <= w // 2 - 1); mur_ardance(t, q, teinte, g + 1); baie(t, -5, -h - round(w * .22), 10, 14, g % 2 == 0, 'sable')
    elif toit: toit_long(t, a, b, -h, 25, toit, (0, 9)[g % 2], None, .5, g, 0, 5)
    else:                                                  # terrasse : muret, linge et pots
        mur_ardance(t, t.boite(a - 1, -h - 9, b + 1, -h), teinte, g + 3); t.rect(a - 2, -h - 11, b + 2, -h - 9, R['sable'][5]); t.rect(a - 2, -h - 8, b + 2, -h - 8, R[teinte][1]); t.rect(a + 5, -h - 32, a + 6, -h - 12, R['bois'][2]); t.rect(b - 6, -h - 32, b - 5, -h - 12, R['bois'][2]); t.rect(a + 5, -h - 31, b - 5, -h - 31, ENCRE)
        for i in range((w - 18) // 14): x = a + 10 + i * 14; o = int(round(float(onde(1, i / 5 + g / 7)))); q = t.poly([(x, -h - 30), (x + 10, -h - 30), (x + 10 + o, -h - 16 - i % 2 * 3), (x + o, -h - 16 - i % 2 * 3)]); t.peindre(q, hexa(('f8e8c8', 'c8402c', '2f7f88', 'f0d8a0')[(i + g) % 4]))
    t.contour()
    if loin: m = t.a[..., 3] > 0; t.a[m, :3] = (t.a[m, :3].astype(int) * int(256 * (1 - loin)) + np.array((236, 168, 112)) * int(256 * loin)) >> 8
    return t


def toits_devant(w, g=0, teintes=('rouge', 'sombre', 'rouge')):
    """Rangée de toits vus de dos, au premier plan : elle ferme la place côté sud. Origine en bas à gauche."""
    t = Toile(w + 40, 110, 10, 96); x = 0; i = 0
    while x < w:
        l = min(w - x, 84 + int(alea(i, g, 3) * 46)); l = w - x if w - x - l < 60 else l; h = 30 + int(alea(i, g, 5) * 9)
        toit_long(t, x + 3, x + l - 4, 14, h + 14, teintes[(i + g) % 3], 10, None, .5, g + i, 0, 3); cheminee_a(t, x + (18 if i % 2 else l - 30), -h + 10, 20, 10, i % 2 == 0); x += l; i += 1
    return t.contour()


def musiciens():
    """Une violoneuse et un joueur de tambour, une écuelle devant eux."""
    t = Toile(120, 76, None, 62); o = int(round(3 * float(onde(4)))); u = personne('7a3a5a', '2e1c26', 2, 'f', True, bras='rien', chale='e0a030', nattes=True); m = ell(u, -7, -24, 5, 4); u.peindre(m, deg('b8682c')[3]); u.ligne(-10, -24, -19, -27, R['bois'][1], 2); u.ligne(-10 + o, -29, 5 + o, -21, R['lin'][5], 1); u.rect(4 + o, -22, 7 + o, -19, deg(PEAUX[2])[4]); u.contour(); t.coller(u, -22, 0)
    w = personne('4a7a80', '7a4a34', 0, 'f', bras='avant', coiffe='paille', tissu='c8402c', barbe=True, dec=.5); w.rect(-9, -20, 9, -9, R['rouge'][3]); w.rect(-9, -20, 9, -19, R['lin'][5]); w.rect(-9, -10, 9, -9, R['or'][4]); [w.ligne(x, -20, x + 5, -10, R['or'][4], 1) for x in (-8, -2, 4)]
    for s, d in ((-1, 0), (1, .5)): h = 2 if float(onde(4, d)) > 0 else 5; w.ligne(s * 9, -25, s * 3, -21 - h + 2, R['bois'][5], 2)
    w.contour(); t.coller(w, 18, 0); m = ell(t, 0, 4, 8, 3); t.peindre(m, R['terracotta'][3]); t.peindre(ell(t, 0, 3, 6, 2), R['terracotta'][1]); [t.pt(x, 3, R['or'][5]) for x in (-3, 0, 2)]; return t.contour()


def banc_pigeons():
    """Vieux monsieur sur un banc de pierre, un sac de graines sur les genoux."""
    t = Toile(90, 70, None, 56); mur_ardance(t, t.boite(-30, -15, 30, -11), 'sable', 2); t.rect(-30, -15, 30, -15, R['sable'][5]); [mur_ardance(t, t.boite(x, -11, x + 6, 0), 'basalte', 3) for x in (-26, 20)]; u = personne('6e6a5a', 'd8d0c8', 0, 'f', bras='avant', coiffe='calot', tissu='7a3a3a', barbe=True); t.coller(u, -8, -4); t.rect(-16, -12, 0, -6, R['bois'][2]); t.rect(-12, -18, -4, -13, R['chaume'][4]); u = personne('b8606a', 'a09590', 0, 'f', True, bras='leve', chale='f0d8a0', dec=.3); t.coller(u, 15, -4); return t.contour()


def chariot():
    """Chariot bâché des pèlerins, tourné vers la droite."""
    t = Toile(170, 130, None, 112); bois_tex(t, t.boite(-56, -34, 50, -16), 'bois', 3, 6, False, .52); t.rect(-58, -36, 52, -34, R['bois'][5]); m = (t.Y <= -36) & (t.Y >= -88 + ((t.X + 3) / 58.) ** 4 * 26) & (np.abs(t.X + 3) <= 54 + (t.Y + 36) * -.05); t.peindre(m, tons('lin', np.clip(.86 - (t.Y + 88) / 52 * .26 - (np.mod(t.X + 3, 27) < 2) * .16 + np.sin(t.X / 5. + t.Y / 14.) * .05, 0, .99))); t.ombrer(m & (t.X > 34), .22)
    c = np.abs(t.X + 4); q = (t.Y + 74) / 24; l = np.where(q < .62, (np.clip(q, 0, 1) / .62) ** 1.4, np.sqrt(np.clip(1 - ((q - .62) / .38) ** 2, 0, 1))) * 8; t.peindre(m & (q >= 0) & (q <= 1) & (c <= l), R['cuivre'][3])
    for x in (-34, 30): t.peindre(ell(t, x, -13, 15, 15), R['bois'][2]); t.peindre(ell(t, x, -13, 12, 12), R['basalte'][2]); [t.ligne(x, -13, x + 12 * math.cos(a), -13 + 12 * math.sin(a), R['bois'][4], 2) for a in np.arange(8) * .7854]; t.peindre(ell(t, x, -13, 3.5, 3.5), R['or'][3]); t.peindre(ell(t, x, -13, 15, 15) & ~ell(t, x, -13, 13, 13), R['bois'][4])
    t.ligne(50, -22, 78, -26, R['bois'][3], 3); t.rect(-50, -46, -38, -36, R['bois'][3]); t.coller(personne('6a7a4a', '5a392e', 1, 'p', bras='avant', coiffe='paille', tissu='2f7f88'), 48, -24); return t.contour()


def poteau(vers=1):
    """Poteau indicateur ; vers = 1 (droite) ou -1 (gauche)."""
    t = Toile(60, 60, None, 48); t.rect(-1, -40, 1, 0, R['bois'][3]); s = vers; a, b = sorted((-14 * s, 12 * s)); t.rect(a, -40, b, -31, R['bois'][4]); t.rect(a, -40, b, -40, R['bois'][5]); m = t.poly([(12 * s, -40), (12 * s, -31), (18 * s, -35.5)]); t.peindre(m, R['bois'][4]); t.rect(a + 4, -36, b - 4, -35, ENCRE); return t.contour()
