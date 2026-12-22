# Rue des Forges d'Ardance vue de près : ateliers ouverts, forgerons qui frappent, martinet à eau, trempe, chevaux, cloches…
# Même échelle et mêmes règles que etals_ardance.py (origine au pied de l'objet, animation périodique).
from etals_ardance import *

FER = 'ardoise'
def cycle(n=2, dec=0.0): return (P * n + dec) % 1          # phase 0..1 d'un geste répété n fois par boucle


def etincelles(t, x, y, q, g=0, n=14, force=1.0):
    """Gerbe qui part au moment du coup (q = 0) et retombe ; q = phase du geste."""
    if q > .62: return
    k = q / .62; t.eclats = getattr(t, 'eclats', [])       # dessinées en dernier par la scène, au-dessus de la lumière
    for i in range(n):
        a = -math.pi * (.08 + .84 * float(alea(i, g, 1))); v = (9 + 17 * float(alea(i, g, 2))) * force; X = x + math.cos(a) * v * k ** .7; Y = y + math.sin(a) * v * k ** .7 + 15 * k * k
        if k < .55 + .45 * float(alea(i, g, 3)): t.eclats.append((X, Y, 5 if k < .3 else 4 if k < .65 else 3)); (k < .35) and t.eclats.append((X - math.cos(a), Y - math.sin(a), 4))
    if k < .4: t.rect(x - 2, y - 1, x + 2, y, BRAISE[5]); t.rect(x - 1, y - 2, x + 1, y - 2, BRAISE[4]); t.lueurs.append((x, y - 2, 1.8))


def enclume(t, x, y, chaud=True):
    """Enclume sur son billot ; rend le point de frappe."""
    F = R[FER]; bois_tex(t, t.boite(x - 7, y - 9, x + 7, y), 'bois', 2, 5, True, .5); t.rect(x - 7, y - 6, x + 7, y - 6, F[1]); t.rect(x - 5, y - 12, x + 5, y - 9, F[1]); t.rect(x - 3, y - 14, x + 3, y - 12, F[2]); t.rect(x - 10, y - 18, x + 8, y - 14, F[3]); t.rect(x - 13, y - 18, x - 10, y - 16, F[3]); t.rect(x - 13, y - 18, x + 8, y - 18, F[5])
    if chaud: t.rect(x - 9, y - 20, x + 6, y - 19, BRAISE[3]); t.rect(x - 7, y - 20, x + 3, y - 20, BRAISE[4 + (cycle() < .2)]); t.lueurs.append((x, y - 19, .9))
    return x, y - 20


POIGNETS = (-28, -28, -14, 8, 34, 62, 86, 100, 104, 100, 84, 40)      # angle du bras au fil d'un coup : impact tenu, montée lente, chute rapide
def frappeur(t, x, y, robe=None, cheveux='2e1c26', peau=1, dec=0.0, vers=1, n=2, coiffe=None, tissu='b8323a', barbe=False, tablier='543330', masse=False):
    """Forgeron à l'enclume, tourné vers la droite (vers = 1) ou la gauche. Torse nu si robe est vide."""
    q = cycle(n, dec); u = personne(robe or PEAUX[peau % 5], cheveux, peau, 'p', tablier=tablier, coiffe=coiffe, tissu=tissu, bras='rien', barbe=barbe, pas=3, dec=0); a = math.radians(POIGNETS[int(q * len(POIGNETS))]); C = deg(robe or PEAUX[peau % 5]); K = deg(PEAUX[peau % 5])
    sx, sy = 0, -20; hx, hy = sx + math.cos(a) * 10, sy - math.sin(a) * 10; b = a + .35 * (a > .2); L = 13 if masse else 9; mx, my = hx + math.cos(b) * L, hy - math.sin(b) * L; px, py = -math.sin(b), -math.cos(b)
    u.ligne(hx, hy, mx, my, R['bois'][4], 2); u.ligne(mx - px * 4, my - py * 4, mx + px * 4, my + py * 4, R[FER][3], 6 if masse else 5); u.ligne(mx - px * 4 - 1, my - py * 4 - 1, mx + px * 4 - 1, my + py * 4 - 1, R[FER][5], 1)
    u.ligne(sx, sy, hx, hy, C[2], 5); u.ligne(sx, sy - 1, hx, hy - 1, C[4], 2); u.rect(int(hx) - 1, int(hy) - 1, int(hx) + 1, int(hy) + 1, K[4]); u.contour()
    if vers < 0: u.a = u.a[:, ::-1].copy()
    t.coller(u, x, y); return q


def outils(t, x0, x1, y, g=0):
    """Outils pendus à une barre : marteaux, pinces, limes, fers."""
    F = R[FER]; t.rect(x0, y, x1, y + 1, R['bois'][3])
    for i, x in enumerate(range(x0 + 4, x1 - 2, 9)):
        k = (i + g) % 5; t.pt(x, y + 2, F[4])
        if k == 0: t.rect(x, y + 3, x, y + 15, R['bois'][4]); t.rect(x - 3, y + 13, x + 3, y + 17, F[3]); t.rect(x - 3, y + 13, x + 3, y + 13, F[5])
        elif k == 1: t.ligne(x - 2, y + 3, x + 1, y + 11, F[4]); t.ligne(x + 2, y + 3, x - 1, y + 11, F[3]); t.rect(x - 2, y + 11, x - 2, y + 17, F[4]); t.rect(x + 2, y + 11, x + 2, y + 17, F[3])
        elif k == 2: [t.pt(x + a, y + b, F[4]) for a, b in ((-3, 4), (-3, 5), (-4, 6), (-4, 7), (-3, 8), (-2, 9), (0, 10), (2, 9), (3, 8), (4, 7), (4, 6), (3, 5), (3, 4))]
        elif k == 3: t.rect(x - 1, y + 3, x + 1, y + 16, F[3]); t.rect(x - 1, y + 3, x - 1, y + 16, F[5]); t.rect(x - 1, y + 13, x + 1, y + 18, R['bois'][3])
        else: t.rect(x, y + 3, x, y + 14, R['bois'][3]); t.rect(x - 4, y + 12, x + 2, y + 15, F[2]); t.rect(x - 4, y + 12, x + 2, y + 12, F[4])


def lame(t, x, y, h=26, c=None, garde='or', vers=1):
    """Épée debout, pointe en haut (vers = 1) ou en bas."""
    f = lambda v: y - v * vers; q = R[FER]; a, b = sorted((f(7), f(h))); t.rect(x - 1, a, x, b, q[4]); t.rect(x - 1, a, x - 1, b, q[5]); t.rect(x + 1, a, x + 1, b - 2, q[2]); t.pt(x, f(h + 1), q[5]); a, b = sorted((f(5), f(6))); t.rect(x - 4, a, x + 4, b, R[garde][4]); a, b = sorted((f(0), f(4))); t.rect(x - 1, a, x, b, R['bois'][2]); t.rect(x - 1, f(-1), x, f(-1), R[garde][5])


def bouclier(t, x, y, c='b8323a', r=9):
    q = deg(c); m = ell(t, x, y, r, r); t.peindre(m, R[FER][4]); m = ell(t, x, y, r - 1.6, r - 1.6); t.peindre(m, tons(q, np.clip(.64 - (t.X - x) / r * .25 - (t.Y - y) / r * .2, 0, .99))); t.rect(x, y - r + 2, x, y + r - 2, R['or'][4]); t.peindre(ell(t, x, y, 3, 3), R['or'][5]); t.pt(x + 1, y + 1, R['or'][2])


def foyer(t, x, y, w=44, g=0, haut=74):
    """Foyer de forge sous sa hotte de brique ; (x, y) = milieu du pied."""
    a, b = x - w // 2, x + w // 2; k = np.clip((y - 44 - t.Y) / (haut - 44), 0, 1); m = (t.Y <= y - 44) & (t.Y >= y - haut) & (np.abs(t.X - x) <= w / 2 + 3 - k * w * .22); mur_ardance(t, m, 'terracotta', g + 3); t.ombrer(m & (t.X > x + w * .2), .3); t.rect(a - 4, y - 45, b + 4, y - 43, R['basalte'][4]); t.rect(a - 4, y - 45, b + 4, y - 45, R['cuivre'][4])
    m = t.boite(a, y - 42, b, y - 18); t.peindre(m, tons(BRAISE, np.clip(.36 - np.abs(t.X - x) / w * .5 + (t.Y - y + 42) / 24 * .22, 0, .6)))
    for i in range(7):                                     # flammes
        fx = x + (i - 3) * w * .115; h = 9 + 8 * float(alea(i, g, 1)) + 4 * float(onde(1 + i % 3, i / 7)); k = (y - 18 - t.Y) / h; m = (k >= 0) & (k <= 1) & (np.abs(t.X - fx - np.sin(k * 4 + i + 6.2832 * P * 2) * 1.3) < 4.4 * np.sqrt(np.clip(1 - k, 0, 1))); t.peindre(m, tons(BRAISE, np.clip(.98 - k * .5, .5, .99)))
    mur_ardance(t, t.boite(a - 2, y - 18, b + 2, y), 'basalte', g); t.rect(a - 2, y - 19, b + 2, y - 18, R['basalte'][5]); [t.rect(a + 2 + i * 4, y - 21 - int(alea(i, g, 3) * 2), a + 5 + i * 4, y - 19, BRAISE[2 + int(alea(i, g + int(P * 8), 4) * 3)]) for i in range(w // 4 - 1)]
    t.lueurs += [(x, y - 26, 3.4 + .4 * float(onde(2, g / 5))), (x, y - 4, 2.6)]


def soufflet(t, x, y, vers=1, dec=0.0):
    """Grand soufflet de cuir : il s'ouvre et se referme."""
    o = int(round(4 + 4 * float(onde(1, dec)))); s = vers; p = lambda *q: t.poly([(x + s * a, y + b) for a, b in q]); t.rect(x - 14, y - 4, x - 12, y, R['bois'][2]); t.rect(x + 12, y - 4, x + 14, y, R['bois'][2])
    m = p((-17, -8), (12, -8), (20, -10), (12, -12), (-17, -13 - o)); t.peindre(m, tons(deg('8a4a2c'), np.clip(.5 + (np.mod(t.Y + t.X // 6, 3) == 0) * .2, 0, .9))); m = p((-18, -8), (13, -8), (13, -6), (-18, -6)); t.peindre(m, R['bois'][3]); m = p((-18, -13 - o), (12, -13), (12, -11), (-18, -11 - o)); t.peindre(m, R['bois'][5]); t.rect(min(x + s * 13, x + s * 22), y - 11, max(x + s * 13, x + s * 22), y - 9, R['cuivre'][4]); t.rect(x - s * 20, y - 17 - o, x - s * 17, y - 11 - o, R['bois'][4]); return o


def tuyau(t, x, y0, y1, w=20, g=0, teinte='terracotta'):
    """Haute cheminée de forge, y0 = haut, y1 = pied ; sa gueule rougeoie."""
    m = t.boite(x - w // 2, y0, x + w // 2, y1); mur_ardance(t, m, teinte, g); t.ombrer(t.boite(x + w // 4, y0, x + w // 2, y1), .32); t.rect(x - w // 2, y0, x - w // 2, y1, R[teinte][5])
    for y in range(y0 + 16, y1 - 4, 26): t.rect(x - w // 2 - 1, y, x + w // 2 + 1, y + 2, R['cuivre'][3]); t.rect(x - w // 2 - 1, y, x + 2, y, R['cuivre'][5])
    t.rect(x - w // 2 - 3, y0 - 5, x + w // 2 + 3, y0, R['basalte'][3]); t.rect(x - w // 2 - 3, y0 - 5, x + 2, y0 - 5, R['basalte'][5]); t.rect(x - w // 2 + 1, y0 - 7, x + w // 2 - 1, y0 - 6, BRAISE[3 + (float(onde(2, g / 5)) > .2)]); t.lueurs.append((x, y0 - 7, 1.8)); t.fumees.append((x, y0 - 10, 1))


def enseigne(t, x, y, motif, g=0):
    """Plaque de cuivre pendue à sa potence, qui se balance."""
    o = int(round(float(onde(1, g / 5)) * 1.2)); t.rect(x - 13, y, x + 13, y + 1, R[FER][1]); [t.rect(x + s * 8, y + 2, x + s * 8, y + 4, R[FER][3]) for s in (-1, 1)]; X = x + o; t.rect(X - 12, y + 5, X + 12, y + 20, R['bois'][1]); t.rect(X - 11, y + 6, X + 11, y + 19, R['cuivre'][3]); t.rect(X - 11, y + 6, X + 11, y + 6, R['cuivre'][5]); E = ENCRE; Y = y + 12
    if motif == 'marteau': t.rect(X - 1, Y - 2, X, Y + 6, E); t.rect(X - 5, Y - 4, X + 4, Y - 1, E)
    elif motif == 'lame': t.ligne(X - 7, Y + 4, X + 7, Y - 4, E, 2); t.ligne(X - 6, Y, X - 2, Y + 5, E, 2)
    elif motif == 'creuset': t.rect(X - 5, Y - 2, X + 5, Y + 1, E); t.rect(X - 3, Y + 2, X + 3, Y + 4, E); t.rect(X - 1, Y - 5, X, Y - 3, BRAISE[4])


def atelier(w=214, toit='rouge', teinte='gres', g=0, genre='grande', motif='marteau'):
    """Forge ouverte sur la rue : murs, toit, cheminées, et tout l'intérieur visible."""
    t = Toile(w + 60, 286, None, 252); a, b = -w // 2, w // 2; H = 82
    # intérieur : fond noirci, sol de dalles
    m = t.boite(a, -H - 12, b, -30); l = t.Y // 6; c = (t.X + (l % 2) * 6) // 13; t.peindre(m, tons(rampe('1c141e 2a1e28 3a2a30 4c3638 644640'), np.clip(.42 + (alea(l, c, g) - .5) * .34 - ((t.Y % 6 == 5) | ((t.X + (l % 2) * 6) % 13 == 12)) * .16, 0, .99))); m = t.boite(a, -30, b, 0); c = (t.X + (l % 2) * 9) // 19; t.peindre(m, tons(rampe('2a1e26 42302f 5c4240 785850 947064'), np.clip(.56 + (alea(l, c, g + 1) - .5) * .3 - ((t.Y % 6 == 5) | ((t.X + (l % 2) * 9) % 19 == 18)) * .16, 0, .99))); t.ombrer(t.boite(a, -30, b, -26), .4)
    if genre == 'grande':
        foyer(t, -62, -22, 54, g); outils(t, -24, 34, -76, 0); o = soufflet(t, -16, -20, -1); t.coller(personne('8a7a5a', '5a392e', 4, 'q', bras='avant', enfant=True, tablier='543330'), 14, -16 + (o < 4))
        t.rect(44, -62, 98, -60, R['bois'][3]); t.rect(44, -46, 98, -44, R['bois'][3]); [bouclier(t, 54 + i * 17, -70, ('b8323a', '2f7f88', 'd8a040')[i], 7) for i in range(3)]; [t.rect(47 + i * 9, -51, 53 + i * 9, -47, R[('cuivre', FER)[i % 2]][3 + i % 2]) for i in range(6)]
        x, y = enclume(t, 62, 0); q = frappeur(t, 42, -1, None, '2e1c26', 1, 0, 1, 2, barbe=True); etincelles(t, x - 1, y, q, 3); t.coller(_tonneau_eau(), 87, -3)
    elif genre == 'lames':
        foyer(t, 66, -22, 48, g); [lame(t, -92 + i * 9, -34, 25 + i % 3 * 3) for i in range(9)]; t.rect(-97, -45, -14, -44, R['bois'][4]); t.rect(-97, -34, -14, -32, R['bois'][2]); outils(t, -6, 34, -76, 2)
        x, y = enclume(t, -22, 0); q = frappeur(t, -42, -1, None, 'b5502a', 0, 0, 1, 2); q2 = frappeur(t, -2, -1, None, '2e1c26', 3, .5, -1, 2, coiffe='foulard'); etincelles(t, x, y, q, 5, 12); etincelles(t, x - 3, y, q2, 6, 12)
        t.coller(personne('9c6a4a', '432a26', 2, 'p', bras='avant', tablier='543330', dec=.3), 36, -8); t.rect(46, -23, 66, -22, R[FER][4]); t.rect(58, -23, 68, -22, BRAISE[4])
    else:                                                  # fonderie : creuset suspendu qui verse dans les moules
        foyer(t, -66, -22, 50, g); t.rect(-20, -82, -18, -30, R['bois'][3]); t.rect(66, -82, 68, -30, R['bois'][3]); t.rect(-24, -83, 72, -79, R['bois'][4]); [t.rect(24, y, 25, y + 1, R[FER][4 - (y // 2) % 2 * 2]) for y in range(-79, -60, 2)]
        m = t.poly([(8, -60), (40, -60), (35, -40), (14, -40)]); t.peindre(m, tons('basalte', np.clip(.52 - (t.X - 24) / 60, 0, .99))); t.rect(6, -61, 42, -59, R['basalte'][5]); t.rect(9, -62, 39, -61, BRAISE[4]); t.rect(12, -62, 26, -62, BRAISE[5]); [t.rect(17 + i * 7, -54, 20 + i * 7, -50, BRAISE[3]) for i in range(3)]
        for y in range(-58, -13): d = int(round(math.sin((y / 9 - P * 2) * 6.2832) * .6)); t.rect(4 + d - (y > -20), y, 7 + d, y, BRAISE[5 if (y - IMAGE * 2) % 8 < 5 else 4])
        t.rect(2, -62, 8, -58, R['basalte'][4]); t.rect(3, -61, 7, -58, BRAISE[5])
        for i, x in enumerate((-22, 4, 30, 56)): t.rect(x - 11, -11, x + 11, -1, R['basalte'][2]); t.rect(x - 11, -12, x + 11, -11, R['basalte'][4]); t.rect(x - 7, -11, x + 8, -9, BRAISE[(3, 5, 2, 2)[i]]); t.lueurs.append((x, -10, (1.2, 2.2, .7, .5)[i]))
        t.lueurs += [(5, -34, 2.4), (24, -60, 2.2)]; etincelles(t, 5, -12, cycle(2, .1), 9, 14, .8); f = personne('7a5a4a', 'a09590', 1, 'q', tablier='543330', bras='avant', barbe=True, dec=.2); f.ligne(-14, -20, 12, -8, R[FER][3], 2); t.coller(f, 80, -2)
    # murs, piliers, linteau
    mur_ardance(t, t.boite(a, -H - 20, b, -H), teinte, g); t.ombrer(t.boite(a, -H + 1, b, -H + 7), .5); bois_tex(t, t.boite(a, -H - 5, b, -H), 'bois', g, 6, False, .62); t.rect(a, -H, b, -H, R['bois'][0]); [t.rect(x, -H - 4, x + 3, -H - 2, R['cuivre'][5]) for x in range(a + 16, b - 8, 26)]
    for x in (a, b - 13): mur_ardance(t, t.boite(x, -H - 20, x + 13, 0), teinte, g + 2); mur_ardance(t, t.boite(x - 1, -14, x + 14, 0), 'basalte', g); t.rect(x, -H - 20, x, -15, R[teinte][5]); t.ombrer(t.boite(x + 9, -H, x + 13, 0), .22); t.rect(x - 1, -H - 1, x + 14, -H + 2, R['sable'][5])
    for x in (a + 6, b - 7): t.rect(x - 1, -58, x + 1, -50, R['bois'][2]); t.rect(x - 3, -61, x + 3, -58, R['cuivre'][4]); h = 4 + int(round(1.5 * float(onde(2, x / 90)))); t.rect(x - 2, -61 - h, x + 1, -61, BRAISE[3]); t.rect(x - 1, -60 - h + 1, x, -61, BRAISE[5]); t.lueurs.append((x, -64, 1.6))
    hx = {'grande': -62, 'lames': 66}.get(genre, -66); tuyau(t, hx, -176, -130, 24, g, ('terracotta', 'basalte', 'gres')[g % 3]); toit_long(t, a - 2, b + 2, -H - 20, 42, toit, 18, None, .5, g, 0, 5)
    keep = t.boite(hx - 16, -190, hx + 16, -128); n = Toile(w + 60, 286, None, 252); tuyau(n, hx, -176, -124, 24, g, ('terracotta', 'basalte', 'gres')[g % 3]); m = keep & (n.a[..., 3] > 0); t.a[m] = n.a[m]; t.rect(hx - 15, -125, hx + 15, -122, R['basalte'][3]); t.rect(hx - 15, -125, hx + 15, -125, R['basalte'][5])
    enseigne(t, 0, -H - 19, motif, g); return t.contour()


def _tonneau_eau():
    t = Toile(30, 34, None, 28); tonneau(t, -8, 0); t.rect(-1, -8, 7, 0, R['bois'][3]); m = t.boite(-9, -18, 9, 0); bois_tex(t, m, 'bois', 4, 4, True, .54); [t.rect(-9, y, 9, y, R[FER][3]) for y in (-14, -4)]; t.peindre(ell(t, 0, -18, 9.6, 3.6), R['bois'][5]); t.peindre(ell(t, 0, -18, 7.6, 2.4), R['bain'][2]); t.pt(-3, -18, R['bain'][5]); return t.contour()


def martinet():
    """Grand marteau mû par une roue à eau : la roue tourne, la came soulève la poutre, la tête retombe sur l'enclume."""
    t = Toile(250, 172, None, 146); q = cycle(2); lev = 0 if q < .12 else min(1, (q - .12) / .62) if q < .86 else 1 - (q - .86) / .14; L = lev * 15
    for x in (-34, 66): bois_tex(t, t.boite(x, -96, x + 6, -6), 'bois', x, 4, True, .5); t.rect(x - 2, -6, x + 8, 0, R['basalte'][3])      # charpente
    mur_ardance(t, t.boite(-30, -10, 68, 0), 'basalte', 5); t.rect(-30, -10, 68, -10, R['basalte'][5])
    ax, ay = -76, -26                                      # roue
    m = ell(t, ax, ay, 38, 38) & ~ell(t, ax, ay, 32, 32); t.peindre(m, tons('bois', np.clip(.56 - (t.X - ax) / 120 + (alea((np.arctan2(t.Y - ay, t.X - ax) * 8).astype(int), 0, 3) - .5) * .1, 0, .99))); m = ell(t, ax, ay, 29, 29) & ~ell(t, ax, ay, 27, 27); t.peindre(m, R['bois'][2])
    for k in range(12): u = k * .5236 + P * 1.0472; c, s = math.cos(u), math.sin(u); t.ligne(ax + c * 6, ay + s * 6, ax + c * 32, ay + s * 32, R['bois'][3 if k % 3 else 4], 3); t.ligne(ax + c * 30 - s * 4, ay + s * 30 + c * 4, ax + c * 41 + s * 2, ay + s * 41 - c * 2, R['bois'][5 if s < 0 else 1], 3)
    t.peindre(ell(t, ax, ay, 7, 7), R['bois'][2]); t.peindre(ell(t, ax, ay, 4, 4), R['cuivre'][4])
    for i in range(16): a = float(alea(i, 1, 5)); y = int(6 - ((P * 2 + float(alea(i, 2, 5))) % 1) * 14); t.pt(ax - 30 + a * 60, y, R['bain'][5 - i % 2])
    bois_tex(t, t.boite(ax + 6, -29, -20, -23), 'bois', 3, 3, False, .6); cx, cy = -24, -26                                                      # arbre et came
    t.peindre(ell(t, cx, cy, 8, 8), R['bois'][3]); [t.ligne(cx, cy, cx + math.cos(k * 1.5708 + P * 3.1416) * 13, cy + math.sin(k * 1.5708 + P * 3.1416) * 13, R[FER][3], 4) for k in range(4)]; t.peindre(ell(t, cx, cy, 3, 3), R['cuivre'][5])
    t.rect(-1, -52, 5, -10, R['bois'][3]); t.rect(-1, -52, 0, -10, R['bois'][5]); y0, y1 = -44 + L * .35, -44 - L; t.ligne(-26, y0, 44, y1, R['bois'][1], 8); t.ligne(-26, y0 - 1, 44, y1 - 1, R['bois'][4], 5); t.ligne(-26, y0 - 3, 44, y1 - 3, R['bois'][5], 1); t.peindre(ell(t, 2, -44 - L * .2, 4, 4), R['cuivre'][4])       # balancier
    Y = int(round(y1)); t.rect(36, Y - 9, 54, Y + 19, R[FER][2]); t.rect(36, Y - 9, 40, Y + 19, R[FER][4]); t.rect(36, Y - 9, 54, Y - 8, R[FER][5]); t.rect(35, Y + 13, 55, Y + 19, R[FER][3]); t.rect(35, Y - 1, 55, Y + 2, R['cuivre'][4])
    t.rect(33, -20, 57, -10, R[FER][1]); t.rect(33, -21, 57, -20, R[FER][4]); t.rect(38, -25, 58, -21, BRAISE[3]); t.rect(38, -25, 55, -24, BRAISE[5 if q < .3 else 4]); t.lueurs.append((47, -23, 2.0 + (q < .2) * 1.2)); etincelles(t, 46, -24, q, 12, 24, 1.35)
    u = personne(PEAUX[2], '2e1c26', 2, 'q', tablier='543330', bras='avant', coiffe='foulard', tissu='c87a2c'); u.ligne(-24, -19, -6, -16, R[FER][4], 2); t.coller(u, 82, 0)
    toit_long(t, -38, 76, -94, 26, 'sombre', 10, None, .5, 5, 0, 5); return t.contour()


def bassin_trempe():
    """Bassin de trempe : une lame rouge plonge, la vapeur jaillit."""
    t = Toile(110, 110, None, 92); q = cycle(1); mur_ardance(t, t.boite(-34, -16, 34, 0), 'basalte', 3); t.rect(-36, -24, 36, -15, R['basalte'][4]); t.rect(-36, -24, 36, -24, R['basalte'][5]); m = t.boite(-32, -22, 32, -17); t.peindre(m, tons('bain', np.clip(.42 + np.sin(t.X * .5 + t.Y - 4 * np.pi * P) * .16, 0, .99)))
    d = 9 if q < .5 else 0; y = -44 + d; t.rect(-2, y, -1, -19, BRAISE[4 if q > .5 else 3]); t.rect(-1, y, 0, -20, BRAISE[5 if q > .5 else 4])
    u = personne('9c6a4a', '7a4a34', 0, 'p', tablier='543330', bras='rien', pas=2); K = deg(PEAUX[0]); u.ligne(0, -20, 11, -26 + d, deg('9c6a4a')[3], 4); u.rect(11, -28 + d, 13, -26 + d, K[4]); u.ligne(12, -27 + d, 19, -30 + d, R[FER][4], 2); u.contour(); t.coller(u, -21, -4); t.rect(-34, -4, 34, 0, R['basalte'][2])
    t.fumees.append((-1, -24, 4)); t.lueurs.append((0, -34, 1.0)); return t.contour()


def meule_affutage():
    """Rémouleur à sa meule : la pierre tourne, une gerbe rase file vers la droite."""
    t = Toile(104, 74, None, 60); 
    for x0, x1 in ((-14, -6), (14, 6)): t.ligne(x0, 0, x1, -20, R['bois'][3], 3)
    t.rect(-16, -9, 16, -7, R['bois'][4]); t.peindre(ell(t, 0, -21, 14, 14), tons('pierre', np.clip(.62 - t.X / 50, 0, .99))); m = ell(t, 0, -21, 14, 14) & (np.mod(np.arctan2(t.Y + 21, t.X) * 3 / 3.1416 - P * 6 * 1, 1) < .14) & ~ell(t, 0, -21, 6, 6); t.peindre(m, R['pierre'][2]); t.peindre(ell(t, 0, -21, 11, 11) & ~ell(t, 0, -21, 10, 10), R['pierre'][2]); t.peindre(ell(t, 0, -21, 3, 3), R[FER][2])
    u = personne('6a7a4a', 'a09590', 0, 'p', tablier='543330', bras='avant', coiffe='calot', tissu='7a3a3a', barbe=True); t.coller(u, -24, 0); t.ligne(-14, -20, 12, -35, R[FER][5], 2)
    t.eclats = []
    for i in range(34): k = (P * 2 + float(alea(i, 1, 7))) % 1; X = 7 + k * (18 + 20 * float(alea(i, 2, 7))); Y = -34 - math.sin(k * 2.2) * (3 + 9 * float(alea(i, 3, 7))) + k * k * 20; t.eclats.append((X, Y, 5 if k < .3 else 4 if k < .65 else 3))
    t.lueurs.append((8, -34, 1.3)); return t.contour()


def cheval(robe='8a4a2c', criniere='2e1c26', patte=False):
    """Cheval de trait tourné vers la gauche ; patte = jambe arrière levée pour le ferrage."""
    t = Toile(120, 96, None, 82); q = deg(robe); K = deg(criniere); f = lambda v: tons(q, np.clip(v, 0, .99)); s = int(round(float(onde(1)) * 3)); o = 1 if float(onde(1, .2)) > .4 else 0
    for x in (-20, -13, 14) + (() if patte else (22,)): t.rect(x, -24, x + 5, -5, q[2 if x in (-13, 14) else 3]); t.rect(x - 1, -7, x + 6, -3, deg('f0e0c8')[4]); t.rect(x - 1, -2, x + 6, 0, ENCRE)
    if patte: t.rect(22, -26, 27, -17, q[3]); t.ligne(25, -17, 35, -13, q[3], 5); t.rect(34, -16, 38, -10, ENCRE)
    m = ell(t, 2, -34, 28, 14); t.peindre(m, f(.62 - (t.Y + 34) * .028 - t.X * .004)); m = t.poly([(-24, -46), (-10, -32), (-22, -26), (-38, -56), (-30, -64), (-22, -58)]); t.peindre(m, f(.66)); m = t.poly([(-32, -66), (-26, -56), (-44, -44 + o), (-50, -47 + o), (-48, -54 + o)]); t.peindre(m, f(.70)); t.rect(-50, -51 + o, -46, -46 + o, deg('d8c0b0')[3]); t.pt(-49, -49 + o, ENCRE); t.rect(-37, -58, -36, -57, ENCRE); t.ligne(-31, -66, -32, -72, q[3], 3); t.ligne(-27, -65, -26, -71, q[2], 3)
    for i in range(10): t.ligne(-27 + i * 1.6, -65 + i * 2.6, -23 + i * 1.8, -58 + i * 2.6, K[2 + i % 2], 3)
    t.ligne(29, -40, 34 + s // 2, -26, K[2], 4); t.ligne(34 + s // 2, -26, 32 + s, -12, K[3], 3); t.ligne(-46, -54 + o, -41, -45 + o, R['rouge'][3], 1); t.ligne(-43, -50 + o, -28, -60, R['rouge'][3], 1); t.rect(-10, -48, 14, -44, R['rouge'][3]); t.rect(-10, -44, 14, -40, R['rouge'][2]); t.rect(-10, -40, 14, -40, R['or'][4]); return t.contour()


def marechal():
    """Maréchal-ferrant courbé sur le sabot, fers sur leur présentoir."""
    t = Toile(180, 104, None, 88); 
    for x in (-62, -34): t.rect(x, -40, x + 2, 0, R['bois'][3])
    for y in (-38, -24): t.rect(-64, y, -30, y + 2, R['bois'][4])
    for i in range(6): x, y = -57 + i % 3 * 10, -34 + i // 3 * 14; [t.pt(x + a, y + b, R[FER][4]) for a, b in ((-3, 0), (-3, 1), (-4, 2), (-4, 3), (-3, 4), (-2, 5), (0, 6), (2, 5), (3, 4), (4, 3), (4, 2), (3, 1), (3, 0))]
    t.coller(cheval('8a4a2c', '2e1c26', True), 14, -4); q = frappeur(t, 66, 0, '7a5a4a', '432a26', 1, .25, -1, 2, coiffe='foulard', tissu='2f7f88'); etincelles(t, 51, -17, q, 21, 7, .5); t.coller(personne('c8a060', '5a392e', 0, 'p', bras='avant', dec=.4), -46 + 6, 0); return t.contour()


def cloches():
    """Portique de cloches neuves ; la plus grande se balance."""
    t = Toile(150, 104, None, 88); 
    for x in (-58, 54): bois_tex(t, t.boite(x, -76, x + 5, 0), 'bois', x, 4, True, .52); t.rect(x - 4, -3, x + 9, 0, R['bois'][2])
    bois_tex(t, t.boite(-64, -82, 64, -76), 'bois', 3, 6, False, .62)
    for i, (x, h, r) in enumerate(((-34, 32, 15), (4, 42, 20), (38, 26, 12))):
        o = float(onde(1, i / 3)) * (1, 2.4, 1)[i]; k = np.clip((t.Y + 72) / h, 0, 1); X = t.X - x - o * k; m = (t.Y >= -72) & (t.Y <= -72 + h) & (np.abs(X) <= r * (.42 + .22 * k + .36 * k ** 5)); t.peindre(m, tons(('cuivre', 'or', 'cuivre')[i], np.clip(.62 - X / r * .3 + (np.abs(X + r * .3) < 1.5) * .2 - ((np.abs(k - .2) < .03) | (np.abs(k - .8) < .03)) * .22, 0, .99))); t.rect(x - 2, -76, x + 2, -72, R[FER][2]); xx = int(x + o * 1.5); t.rect(xx - 2, -72 + h + 1, xx + 1, -69 + h, R[FER][3])
        t.rect(int(x + o * .5) - 2, -72 + h // 2 - 3, int(x + o * .5) + 2, -72 + h // 2 + 2, R['or'][5] if i != 1 else R['cuivre'][2])
    t.peindre(t.boite(-22, -10, 30, 0), tons('chaume', .5 + (alea(t.X, t.Y // 2, 3) - .5) * .6) ); return t.contour()


def lingots():
    """Lingots de fer et de cuivre empilés, minerai en caisse."""
    t = Toile(120, 60, None, 48)
    for c, x0 in (('cuivre', -50), (FER, -2)):
        for j in range(4):
            for i in range(4 - j): x, y = x0 + i * 11 + j * 5, -j * 6; t.rect(x, y - 5, x + 9, y, R[c][2]); t.rect(x + 1, y - 5, x + 8, y - 3, R[c][4]); t.rect(x + 1, y - 5, x + 8, y - 5, R[c][5]); t.rect(x + 9, y - 5, x + 9, y, R[c][1])
    return t.contour()


def pause():
    """Table de la pause : pain, cruches, forgerons assis."""
    t = Toile(150, 86, None, 72); 
    for i, (x, r, c, p) in enumerate(((-30, None, '2e1c26', 1), (-4, '6a7a4a', 'b5502a', 0), (24, None, 'a09590', 2))): t.coller(personne(r or PEAUX[p], c, p, 'f', tablier='543330', bras=('avant', 'leve', 'hanche')[i], barbe=i == 2, dec=i / 3), x, -18)
    bloc(t, -46, 42, 10, 13, 'neuf', 'bois', 3, 0, False); miche(t, -24, -13, 9, 5); cruche(t, 0, -13, 'terracotta', 12); fromage(t, 20, -12, 7); [(t.rect(x, -17, x + 4, -12, R['cuivre'][3]), t.rect(x, -17, x + 4, -17, R['lin'][5])) for x in (-38, -10, 32)]; t.rect(-46, -8, 42, -7, R['bois'][1])
    return t.contour()


def wagonnet_a(contenu='roc'):
    """Wagonnet de minerai, de face trois quarts."""
    t = Toile(70, 60, None, 48); m = t.poly([(-20, -26), (20, -26), (16, -8), (-16, -8)]); bois_tex(t, m, 'bois', 3, 5, False, .5); t.rect(-21, -27, 21, -25, R[FER][3]); t.rect(-21, -27, 21, -27, R[FER][5]); [t.rect(x, -25, x + 1, -8, R[FER][2]) for x in (-13, 12)]; t.rect(-17, -8, 17, -6, R[FER][1])
    for x in (-11, 11): t.peindre(ell(t, x, -5, 6, 6), R[FER][2]); t.peindre(ell(t, x, -5, 4, 4), R[FER][4]); t.peindre(ell(t, x, -5, 2, 2), R[FER][1])
    for i in range(22): x = -16 + alea(i, 1, 3) * 32; y = -28 - alea(i, 2, 3) * 9 * (1 - abs(x) / 20); q = R[contenu]; t.rect(x - 3, y - 2, x + 2, y + 2, q[1 + i % 2]); t.rect(x - 3, y - 2, x + 1, y - 1, q[3 + i % 2]); (i % 4 == IMAGE // 4) and t.pt(x - 1, y - 2, R['cuivre'][5])
    return t.contour()


def rouge_apprentis():
    """Billot des apprentis : un petit marteau, un maître qui montre."""
    t = Toile(110, 74, None, 60); x, y = enclume(t, 4, 0); q = frappeur(t, -14, 0, 'c8a060', '7a4a34', 0, .4, 1, 2); etincelles(t, x - 3, y, q, 31, 7, .5); t.coller(personne('9c3430', '2e1c26', 1, 'q', enfant=True, bras='avant', tablier='543330', dec=.5), 28, 1); t.coller(personne('5a4a6a', 'd8d0c8', 0, 'q', bras='hanche', barbe=True, tablier='6e4734', dec=.1), 42, -4); return t.contour()


# marchandise de l'armurier
def g_armes(t, a, b, y1, y2):
    for i, x in enumerate(range(a + 12, b - 8, 22)):       # casques et boucliers
        if i % 2: bouclier(t, x, y1 - 7, ('b8323a', '2f7f88', 'd8a040')[i // 2 % 3], 9)
        else: m = ell(t, x, y1 - 4, 8, 10) & (t.Y < y1 - 1); t.peindre(m, tons(FER, np.clip(.72 - (t.X - x) * .04, 0, .99))); t.rect(x - 8, y1 - 2, x + 8, y1, R['or'][3]); t.rect(x - 1, y1 - 17, x + 1, y1 - 12, R['rouge'][3]); t.rect(x, y1 - 6, x + 1, y1 - 1, ENCRE); t.rect(x - 5, y1 - 6, x + 5, y1 - 5, ENCRE)
    for i in range(5):                                     # lames couchées sur le velours
        x = a + 6 + i * 23; t.rect(x, y2 - 6, x + 19, y2 - 1, R['rouge'][1]); t.rect(x + 5, y2 - 4, x + 18, y2 - 3, R[FER][5]); t.rect(x + 5, y2 - 3, x + 17, y2 - 3, R[FER][3]); t.rect(x + 4, y2 - 6, x + 4, y2 - 1, R['or'][4]); t.rect(x + 1, y2 - 4, x + 3, y2 - 3, R['bois'][3])


def p_armes(t, a, b, y):
    for i, x in enumerate(range(a + 5, b, 11)):
        if abs(x) > 13: lame(t, x, y + 6, 22 + i % 3 * 3, None, ('or', 'cuivre')[i % 2], -1)
