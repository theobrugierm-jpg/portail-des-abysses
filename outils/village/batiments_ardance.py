# Bâtiments d'Ardance (Fondebraise, Monts Solaires) : grès ocre, soubassements de basalte, tuiles rouges, toits-terrasses, or et braise.
# Même principe que batiments_foret.py : chaque fonction renvoie une Toile dont l'origine est le pied de la façade.
import os
from batiments_foret import *

# Animation : IMAGE va de 0 à NB_IMAGES - 1, P est la phase (0 à 1). Tout ce qui bouge est périodique, donc la boucle n'a pas de coupure.
NB_IMAGES = 16
IMAGE = int(os.environ.get('IMAGE', 0)); P = IMAGE % NB_IMAGES / NB_IMAGES      # une boucle de 32 images (vie.py) fait deux tours
def onde(k=1, dec=0.0): return np.sin(2 * np.pi * (k * P + dec))
def graine(g, n=8): return g + 100 * (IMAGE * n // NB_IMAGES)      # hasard qui change n fois par boucle (flammes)

R.update({
    'gres':    rampe('7d4a3a a2684a c48a5f dfae7c f0cd9c fae5bd'),
    'sable':   rampe('8a5640 b07a55 d0a071 e8c493 f5dcb0 fdf0d0'),
    'terracotta': rampe('6e3226 944a32 b8653f d38352 e6a270 f3c095'),
    'chaux':   rampe('947060 b89a82 d8bfa0 efdec0 faf0da fffaf0'),
    'basalte': rampe('1f1a26 332c3a 484050 5f5666 7a7080 9a90a0'),
    'rouge':   rampe('4c1620 74222a 9c3430 bd4a38 d66a48 ec9264'),
    'sombre':  rampe('2a1622 45222c 643038 844444 a45c50 c47c64'),
    'roc':     rampe('5c2c2c 8a4632 b5683a d88f48 efb562 fcdc94'),
    'terre':   rampe('6b3326 8e4a2e ad6238 c67d49 d99a62 eabb8a'),
    'dalle':   rampe('6e4a44 906857 b0876c caa485 debd99 eed6b4'),
    'sec':     rampe('5a4a26 7a6630 98823c b59e4c cfba66 e6d68c'),
    'olivier': rampe('2f3f34 48584a 64785a 84966e a6b488 c8d0a6'),
    'cypres':  rampe('12302a 1c4434 2a5a3e 3e7448 5c9056 86ae6a'),
    'pin':     rampe('1c3a2a 2c5434 43703c 628e46 88ac54 b2ca70'),
    'laurier': rampe('6e2040 9c2e54 cc4870 ea7292 f8a4b0 fdd0cc'),
    'cuivre':  rampe('5a2a20 8a4428 b8662f dc8c40 f4b85c ffe09a'),
    'bain':    rampe('1c6a78 2a8a92 44aeae 72ccc2 a8e4d4 dcf8ea'),
})
BRAISE = np.array([hexa(c) for c in ('3a1018', '8a2418', 'd84a1c', 'f88a2c', 'ffc850', 'fff2b0')], np.uint8)
TOILES = [('b8323a', 'f8e8c8'), ('d98a2c', 'f8e8c8'), ('2f7f88', 'f8e8c8'), ('7a3a5a', 'f0c890'), ('c85a34', 'ffd890')]


# ---------------- murs, baies ----------------
def mur_ardance(t, m, teinte='gres', g=0):
    """Blocs de grès à joints doux ; 'chaux' et 'terracotta' = enduit avec quelques pierres apparentes."""
    lig = np.floor_divide(t.Y, 5); dec = (alea(lig, 1, g) * 9).astype(int); col = np.floor_divide(t.X + dec, 9); u = np.mod(t.X + dec, 9); v = np.mod(t.Y, 5)
    joint = (v == 4) | (u == 8); bloc = (alea(lig, col, g) - .5)
    if teinte in ('gres', 'sable', 'basalte'): val = .62 + bloc * .24 - joint * .17 + (v == 0) * .07
    else: val = .70 + (alea(t.X // 3, t.Y // 2, g) - .5) * .09 - (joint & (alea(lig, col, g + 2) > .72)) * .2
    t.peindre(m, tons(teinte, val + (alea(t.X, t.Y, g) - .5) * .06))


def facade(t, x0, x1, y0, y1, teinte, g=0, pied=5):
    mur_ardance(t, t.boite(x0, y0, x1, y1), teinte, g); w = x1 - x0
    t.ombrer(t.boite(x1 - w // 5, y0, x1, y1), .15, (90, 40, 70)); t.rect(x0, y0, x0, y1, R[teinte][5])
    if pied: mur_ardance(t, t.boite(x0 - 1, y1 - pied + 1, x1 + 1, y1), 'basalte', g); t.rect(x0 - 1, y1 - pied, x1 + 1, y1 - pied, R[teinte][5])


def baie(t, x, y, w=6, h=9, allumee=False, cadre='sable', grille=True, volet=None):
    """Fenêtre en arc ; (x, y) = coin haut gauche."""
    k = (np.abs(t.X - x - w / 2 + .5) / (w / 2)) ** 2 * (w * .32)
    m = t.boite(x, y, x + w - 1, y + h - 1) & (t.Y >= y + k - .6); c = t.boite(x - 1, y - 1, x + w, y + h - 1) & (t.Y >= y - 1 + k * .75 - .6)
    t.peindre(c, R[cadre][5]); t.peindre(c & (t.X >= x + w), R[cadre][3])
    if allumee: t.peindre(m, tons(np.array(LUEUR, np.uint8), .98 - np.abs(t.Y - y - h * .6) / h * .8)); t.lueurs.append((x + w / 2, y + h / 2, .9))
    else: t.peindre(m, tons(rampe('2a1c30 3e2c42 5a4456 8c6a68'), .2 + (t.Y - y) / h * .35 + (t.X == x + w - 1) * .4))
    if grille and w >= 5: t.peindre(m & ((t.X == x + w // 2) | (t.Y == y + h // 2)), R['bois'][1])
    t.rect(x - 2, y + h, x + w + 1, y + h, R[cadre][4]); t.rect(x - 2, y + h + 1, x + w + 1, y + h + 1, R[cadre][1])
    if volet:
        for a in (x - 4, x + w + 1): t.rect(a, y + 1, a + 2, y + h - 1, VOLETS[volet][1]); t.rect(a, y + 1, a, y + h - 1, VOLETS[volet][2]); t.rect(a, y + h // 2, a + 2, y + h // 2, VOLETS[volet][0])


def portail(t, x, w=9, h=15, r='bois', y=0, ouvert=False, cadre='basalte'):
    k = (np.abs(t.X - x - w / 2 + .5) / (w / 2)) ** 2 * (w * .36)
    m = t.boite(x, y - h, x + w - 1, y) & (t.Y >= y - h + k - .5); c = t.boite(x - 2, y - h - 2, x + w + 1, y) & (t.Y >= y - h - 2 + k * .85 - .5)
    t.peindre(c, tons(cadre, .66 + (alea(t.X // 2, t.Y // 3, 2) - .5) * .3))
    if ouvert: t.peindre(m, tons(BRAISE, .12 + (t.Y - y + h) / h * .75)); t.lueurs.append((x + w / 2, y - h * .4, 1.3))
    else:
        t.peindre(m, tons(r, .55 + (np.mod(t.X - x, 3) == 0) * .15 - (np.mod(t.X - x, 3) == 2) * .2))
        for yy in (y - h + 5, y - 4): t.peindre(m & (t.Y == yy), R['cuivre'][3])
        t.pt(x + w - 2, y - h // 2, R['cuivre'][5])
    t.rect(x - 2, y + 1, x + w + 1, y + 1, R['dalle'][5]); t.rect(x - 3, y + 2, x + w + 2, y + 2, R['dalle'][2])


def auvent(t, x0, x1, y, c=0, prof=7):
    a, b = TOILES[c % len(TOILES)]; m = t.poly([(x0, y), (x1, y), (x1 + 2, y + prof), (x0 - 2, y + prof)])
    col = np.where((np.mod(np.floor_divide(t.X - x0, 4), 2) == 0)[..., None], hexa(a), hexa(b)).astype(np.uint8)
    t.peindre(m, col); t.peindre(t.boite(x0 - 2, y + prof + 1, x1 + 2, y + prof + 1) & (np.mod(t.X - x0, 4) != 3), col); t.ombrer(t.boite(x0 - 2, y + prof - 1, x1 + 2, y + prof + 1), .2)
    t.ombrer(t.boite(x0, y + prof + 2, x1, y + prof + 6), .38)


def cheminee_a(t, x, y, h=11, w=6, fume=False):
    mur_ardance(t, t.boite(x, y - h, x + w - 1, y), 'gres', x + 50); t.ombrer(t.boite(x + w - 2, y - h, x + w - 1, y), .3)
    t.rect(x - 1, y - h - 2, x + w, y - h - 1, R['basalte'][3]); t.rect(x - 1, y - h - 2, x + 1, y - h - 2, R['basalte'][5]); t.rect(x + 1, y - h - 3, x + w - 2, y - h - 3, R['basalte'][0])
    if fume: t.fumees.append((x + w // 2, y - h - 4))


def pot(t, x, y, g=0):
    t.rect(x - 2, y - 3, x + 2, y, R['terracotta'][3]); t.rect(x - 2, y - 4, x + 2, y - 4, R['terracotta'][4]); t.rect(x + 2, y - 3, x + 2, y, R['terracotta'][1])
    r = ('pin', 'laurier', 'olivier')[g % 3]
    for i in range(-3, 4):
        for j in range(5):
            if abs(i) + abs(j - 2) < 4 and alea(x + i, j, g) > .15: t.pt(x + i, y - 5 - j, R[r][1 + int(alea(x + i, j, g + 1) * 4.9)])


# ---------------- maisons ----------------
def terrasse(t, x0, x1, y, prof=16, teinte='gres', g=0):
    """Toit plat vu de dessus : sol clair, parapet tout autour ; y = haut de la façade."""
    m = t.boite(x0, y - prof - 5, x1, y); t.peindre(m, R[teinte][4])
    s = t.boite(x0 + 3, y - prof - 2, x1 - 3, y - 6); t.peindre(s, tons('dalle', .72 + ((t.X // 5 + t.Y // 5) % 2) * .07 + (alea(t.X // 5, t.Y // 5, g) - .5) * .14))
    t.ombrer(t.boite(x0 + 3, y - prof - 2, x0 + 7, y - 6), .34); t.ombrer(t.boite(x0 + 3, y - prof - 2, x1 - 3, y - prof), .28)
    t.rect(x0, y - prof - 5, x1, y - prof - 5, R[teinte][5]); t.rect(x0, y - 5, x1, y - 5, R[teinte][5]); mur_ardance(t, t.boite(x0, y - 4, x1, y), teinte, g + 1); t.rect(x0, y - prof - 5, x0, y, R[teinte][5]); t.rect(x1 - 2, y - prof - 4, x1, y - 5, R[teinte][3])
    t.rect(x0 - 1, y + 1, x1 + 1, y + 1, R[teinte][2])
    k = int(alea(g, 3, 1) * 4); a, b = x0 + 5, x1 - 5
    if k == 0 and b - a > 20:                               # vélum tendu
        c1, c2 = TOILES[g % 5]; p = t.poly([(a, y - prof - 6), (a + 17, y - prof - 9), (a + 18, y - 9), (a + 1, y - 7)])
        t.ombrer(t.boite(a + 4, y - prof, a + 22, y - 6), .35); t.peindre(p, np.where((np.mod(t.X // 3, 2) == 0)[..., None], hexa(c1), hexa(c2)).astype(np.uint8)); t.ombrer(p & (t.Y > y - 12), .12)
        pot(t, b - 2, y - 7, g)
    elif k == 1:                                          # trappe d'escalier
        t.rect(b - 10, y - prof - 9, b, y - 9, R[teinte][4]); t.rect(b - 2, y - prof - 9, b, y - 9, R[teinte][2]); t.rect(b - 10, y - prof - 10, b, y - prof - 9, R['rouge'][3]); t.rect(b - 7, y - 16, b - 4, y - 9, R['bois'][1]); pot(t, a + 5, y - 8, g + 1)
    elif k == 2:                                          # jarres et piments qui sèchent
        for i in range(3): pot(t, a + 5 + i * 8, y - 7 - (i % 2) * 5, g + i)
    else:                                                 # linge
        t.rect(a + 3, y - prof - 8, a + 3, y - 7, R['bois'][2]); t.rect(b - 3, y - prof - 8, b - 3, y - 7, R['bois'][2]); t.rect(a + 3, y - prof - 7, b - 3, y - prof - 7, R['chaux'][4])
        for i, x in enumerate(range(a + 5, b - 9, 7)): t.rect(x, y - prof - 6, x + 5, y - prof + 1 + i % 2, hexa(('fff4e0', 'd86a50', 'f0c060', '88b8b8')[(i + g) % 4])); t.rect(x + 5, y - prof - 6, x + 5, y - prof + 1, R['chaux'][1])


def maison_a(w=46, etages=1, toit='rouge', teinte='gres', g=0, haut=17, aile=False):
    """Maison d'Ardance : toit de tuiles ou terrasse (toit=None)."""
    h = 19 + 14 * (etages - 1); t = Toile(w + 40, h + haut + 50, None, h + haut + 36); x0, x1 = -w // 2, w // 2; al = lambda i: alea(i, g, 17) > .74
    if toit: cheminee_a(t, x1 - 14 if g % 2 else x0 + 9, -h - haut + 6, 10, 6, g % 3 == 0)
    facade(t, x0, x1, -h, 0, teinte, g); px = (x0 + 6) if g % 2 else (x1 - 14)
    r = [R['bois'], VOLETS['bleu'], R['rouge'][:4], VOLETS['vert'], R['bois']][g % 5]
    n = max(2, round(w / 15)); V = (None, 'bleu', 'rouge', 'vert')[g % 4]
    for e in range(1, etages):
        y = -19 - 14 * (e - 1); t.rect(x0 - 1, y, x1 + 1, y, R[teinte][5]); t.rect(x0 - 1, y + 1, x1 + 1, y + 1, R[teinte][1])
        for i in range(n): baie(t, round(x0 + (i + .5) * w / n) - 2, y - 12, 5, 8, al(i + e * 7), teinte, True, V if w / n > 14 else None)
    if g % 7 in (2, 5):                                   # boutique : arcade et auvent
        a, b = (px + 14, x1 - 5) if g % 2 else (x0 + 5, px - 5)
        t.rect(a, -13, b, -4, R['bois'][0]); t.rect(a, -5, b, -4, R['bois'][4])
        for x in range(a + 1, b): t.rect(x, -7 - (alea(x // 3, g) > .5), x, -6, FLEURS[int(alea(x // 3, g, 2) * 4)] if g % 7 == 2 else R['cuivre'][2 + int(alea(x // 2, g, 3) * 4)])
        auvent(t, a - 1, b + 1, -17, g // 2, 5)
    else:
        x = x0 + 7
        while x < x1 - 9:
            if x + 8 < px - 2 or x - 3 > px + 11: baie(t, x, -15, 5, 8, al(x), teinte, True, V); x += 14
            else: x += 2
    portail(t, px, 8, 14, r)
    if toit:
        toit_long(t, x0, x1, -h, haut, toit, 9 if g % 3 else 0, None, .6, g, 0, 3)
    else: terrasse(t, x0, x1, -h, haut, teinte, g)
    if g % 4 == 1: lierre(t, x0 - 1, -h + 2, x0 + 7, 0, g, .7, True)
    if g % 3 == 1: pot(t, px + 13 if g % 2 == 0 and px + 15 < x1 else px - 6, 2, g)
    return t.contour()


def maison_t(w=30, etages=2, toit='rouge', teinte='sable', g=0):
    """Maison étroite à pignon tournée vers la rue."""
    h = 19 + 13 * (etages - 1); t = Toile(w + 36, h + 78, None, h + 62); x0, x1 = -w // 2, w // 2
    facade(t, x0, x1, -h, 0, teinte, g); toit_pignon(t, x0, x1, -h, 14, 19, toit, g, 0, 3)
    m = (t.Y <= -h) & (t.Y >= -h - 11 * (1 - np.abs(t.X) / (w / 2 + 3))) & (t.X >= x0) & (t.X <= x1); mur_ardance(t, m, teinte, g + 1)
    d = np.hypot(t.X, t.Y + h + 4); t.peindre(d < 3, R['basalte'][1]); t.peindre((d >= 2) & (d < 3.2), R['cuivre'][4])
    for e in range(1, etages):
        y = -19 - 13 * (e - 1); t.rect(x0, y, x1, y, R[teinte][5]); t.rect(x0, y + 1, x1, y + 1, R[teinte][1])
        for x in (x0 + 6, x1 - 10): baie(t, x, y - 11, 5, 8, alea(x, g, e) > .72, teinte)
    s = g % 2; portail(t, x0 + 5 if s else x1 - 13, 8, 14, [R['bois'], VOLETS['bleu'], R['rouge'][:4]][g % 3]); baie(t, x1 - 10 if s else x0 + 6, -15, 5, 8, alea(1, g) > .6, teinte)
    return t.contour()


def dome(t, cx, y, r, ramp='cuivre', ht=1.0):
    d = (t.X - cx) / r; e = (t.Y - y) / (r * ht); m = (d * d + e * e < 1) & (t.Y <= y)
    z = np.sqrt(np.clip(1 - d * d - e * e, 0, 1)); cote = np.abs(np.mod(np.arcsin(np.clip(d / np.sqrt(np.clip(1 - e * e, .05, 1)), -1, 1)) * 3.2, 1) - .5) < .09
    t.peindre(m, tons(ramp, np.clip(.45 - d * .36 - e * .22 + z * .1 - cote * .14 + (alea(t.X, t.Y, 4) - .5) * .08, 0, .99)))
    a = int(y - r * ht); t.rect(cx - 1, a - 3, cx + 1, a, R['or'][3]); t.rect(cx - 1, a - 3, cx, a - 2, R['or'][5])      # boule dorée


def banniere(t, x, y, h=20, w=8):
    """Bannière rouge à flamme d'or."""
    t.rect(x - 1, y - 1, x + w, y - 1, R['or'][3]); m = t.boite(x, y, x + w - 1, y + h) & (t.Y - y < h - np.abs(t.X - x - w / 2 + .5) * -.8 - 3)
    dy = t.Y - y; pli = onde(1, -dy / 15 - (t.X - x) / 22); de = np.round(onde(1, -dy / 26) * np.clip(dy / h, 0, 1) * 1.4).astype(int)      # l'étoffe ondule, surtout en bas
    m = (t.X - de >= x) & (t.X - de <= x + w - 1) & (dy >= 0) & (dy <= h) & (dy < h - np.abs(t.X - de - x - w / 2 + .5) * -.8 - 3)
    t.peindre(m, tons('rouge', np.clip(.46 - (t.X - x) / w * .16 + pli * .15 * np.clip(dy / 6, 0, 1), 0, .99))); c = x + w // 2
    for i, l in enumerate((0, 0, 1, 1, 2, 2, 1)): s = int(round(float(onde(1, -(3 + i) / 26)) * (3 + i) / h * 1.4)); t.rect(c - l + s, y + 3 + i, c + max(0, l - 1) + s, y + 3 + i, R['or'][4 if i < 4 else 5])


# ---------------- le Reliquaire des Cinq ----------------
def arme(t, x, y, i):
    """Petite arme dorée accrochée au mur d'une forge : épée, lance, hache, marteau ou arc."""
    O = R['or']
    if i == 0: t.rect(x, y - 11, x, y - 1, O[5]); t.rect(x - 2, y - 3, x + 2, y - 3, O[4]); t.rect(x, y - 2, x, y, O[3])
    elif i == 1: t.rect(x, y - 10, x, y, O[3]); t.rect(x - 1, y - 11, x + 1, y - 9, O[5]); t.pt(x, y - 12, O[5])
    elif i == 2: t.rect(x, y - 11, x, y, O[3]); t.rect(x + 1, y - 10, x + 2, y - 7, O[5]); t.rect(x - 2, y - 10, x - 1, y - 7, O[4])
    elif i == 3: t.rect(x, y - 9, x, y, O[3]); t.rect(x - 2, y - 11, x + 2, y - 8, O[4]); t.rect(x - 2, y - 11, x + 1, y - 11, O[5])
    else:
        for k in range(-5, 6): t.pt(x + 2 - round(k * k / 8), y - 6 + k, O[4])
        t.rect(x - 1, y - 11, x - 1, y - 1, O[5])


def reliquaire():
    """L'ancienne forge du maître devenue musée : nef à fronton, deux ailes à vitraux et bannières, grande cheminée où brûle encore une braise."""
    t = Toile(210, 230, None, 200); B0 = R['basalte']
    # terrasse et marches
    t.peindre(t.boite(-88, -24, 88, 6), tons('dalle', .74 + ((t.X // 7 + t.Y // 4) % 2) * .08)); mur_ardance(t, t.boite(-88, 0, 88, 9), 'basalte', 3); t.rect(-88, -1, 88, 0, R['dalle'][5])
    for i in range(6): t.rect(-24 - i, 1 + i * 2, 24 + i, 1 + i * 2, R['dalle'][5]); t.rect(-24 - i, 2 + i * 2, 24 + i, 2 + i * 2, R['dalle'][2])
    # grande cheminée, derrière la nef
    k = np.clip((-60 - t.Y) / 105, 0, 1); dem = 19 - k * 7; m = (np.abs(t.X) <= dem) & (t.Y <= -50) & (t.Y >= -168)
    mur_ardance(t, m, 'basalte', 8); t.peindre(m & (t.X < -dem * .45), tons('basalte', .78 + (alea(t.X // 4, t.Y // 5, 2) - .5) * .25)); t.ombrer(m & (t.X > dem * .4), .4)
    for y in (-92, -124, -156): b = m & (t.Y >= y) & (t.Y <= y + 3); t.peindre(b, tons('or', np.clip(.72 - t.X / 30 - (t.Y == y + 3) * .3, 0, .99)))
    for y, x in ((-108, 0), (-140, 0)):                   # veines de runes incandescentes
        for dx, dy in ((0, -6), (0, -5), (-1, -4), (1, -4), (-2, -3), (2, -3), (0, -2), (0, -1), (0, 0), (-1, 1), (1, 1), (-2, 2), (2, 2), (0, 3), (0, 4), (0, 5)): t.pt(x + dx, y + dy, BRAISE[int(np.clip(round(3.9 + 1.1 * float(onde(1, dy / 14 + y / 60))), 3, 5))])
        t.lueurs.append((x, y, 1.1))
    t.rect(-16, -172, 16, -166, B0[3]); t.rect(-16, -172, 4, -172, B0[5]); t.rect(8, -171, 16, -166, B0[1])
    for x in range(-16, 14, 7): t.rect(x, -178, x + 4, -172, B0[3]); t.rect(x, -178, x, -172, B0[5])
    f = (np.abs(t.X) + np.abs(t.Y + 175) * (.60 + .13 * onde(2)) + (alea(t.X // 3, t.Y // 3, graine(5)) - .5) * 7 - onde(1, .3) * (t.Y + 175) * .14 * np.sign(t.X) < 10.5) & (t.Y > -188) & (t.Y <= -173); t.peindre(f, tons(BRAISE, np.clip(1.02 - np.abs(t.X) / 13 + (t.Y + 172) / 30 + (alea(t.X // 2, t.Y // 2, graine(6)) - .5) * .3, .3, .99)))
    t.lueurs += [(0, -178, 3.0)]
    # ailes
    for s in (-1, 1):
        a, b = (-80, -28) if s < 0 else (28, 80)
        facade(t, a, b, -32, -8, 'sable', 5 + s, 5)
        for x in (a + 8, b - 17):                         # hauts vitraux couleur de braise
            q = t.boite(x, -29, x + 8, -14) & (t.Y >= -29 + ((t.X - x - 4) / 4.5) ** 2 * 3.5 - .5); c = t.boite(x - 1, -30, x + 9, -14) & (t.Y >= -30 + ((t.X - x - 4) / 5.5) ** 2 * 3.5 - .5)
            t.peindre(c, R['or'][3]); t.peindre(q, tons(BRAISE, np.clip(.86 - np.abs(t.X - x - 4) * .05 - (t.Y + 14) * -.022 + (alea(t.X // 2, t.Y // 3, 6) - .5) * .28 + .09 * onde(1, x / 37), .3, .9)))
            t.peindre(q & ((t.X == x + 4) | (np.mod(t.Y, 5) == 0)), B0[1]); t.rect(x - 2, -13, x + 10, -12, R['or'][4]); t.lueurs.append((x + 4, -20, .7))
        for x in (a + 1, b - 4): t.rect(x, -31, x + 3, -13, R['sable'][5]); t.rect(x + 3, -31, x + 3, -13, R['sable'][2]); t.rect(x - 1, -32, x + 4, -31, R['or'][4])
        toit_long(t, a, b, -32, 23, 'sombre', 11, None, .4, 4, 0, 4); t.rect(a + 8, -56, b - 8, -56, R['or'][4]); t.rect(a - 4, -32, b + 4, -32, R['or'][3])
        t.rect(a + 8, -61, a + 8, -57, R['or'][4]); t.rect(b - 8, -61, b - 8, -57, R['or'][4])
    # quatre tours de grès et de basalte, un feu au sommet de chacune
    for cx, l, h in ((-83, 8, 66), (83, 8, 66), (-39, 7, 88), (39, 7, 88)):
        mur_ardance(t, t.boite(cx - l, -h, cx + l, -4), 'sable', 9); t.ombrer(t.boite(cx + 3, -h, cx + l, -4), .25, (90, 40, 70))
        for x in (cx - l, cx + l - 2): t.rect(x, -h, x + 2, -4, B0[3]); t.rect(x, -h, x, -4, B0[5 if x < cx else 4])
        mur_ardance(t, t.boite(cx - l - 1, -11, cx + l + 1, -4), 'basalte', 3); banniere(t, cx - 3, -h + 10, 26, 7)
        t.rect(cx - l - 2, -h - 4, cx + l + 2, -h, B0[3]); t.rect(cx - l - 2, -h - 4, cx + l + 2, -h - 4, B0[5]); t.rect(cx - l - 1, -h + 2, cx + l + 1, -h + 3, R['or'][4]); [t.rect(x, -h - 7, x + 3, -h - 4, B0[4]) for x in range(cx - l - 2, cx + l + 2, 5)]
        y = -h - 7; v = (np.abs(t.X - cx - onde(2, cx / 90) * (y - t.Y) * .16) + (y - t.Y) * (.46 + .09 * onde(3, cx / 50)) + (alea(t.X, t.Y // 2, graine(cx + 90)) - .5) * 1.4 < 5) & (t.Y < y); t.peindre(v, tons(BRAISE, np.clip(.95 - np.abs(t.X - cx) / 7 + (t.Y - y) / 24, .3, .99))); t.lueurs.append((cx, y - 3, 1.7))
    # nef
    n = Toile(110, 140, None, 120); facade(n, -29, 29, -52, 0, 'sable', 12, 6)
    toit_pignon(n, -29, 29, -52, 26, 24, 'sombre', 7, 0, 5); q = (n.Y <= -52) & (n.Y >= -52 - 22 * (1 - np.abs(n.X) / 32)) & (np.abs(n.X) <= 29); mur_ardance(n, q, 'sable', 3)
    for x in range(-34, 35): n.rect(x, -53 - round(25 * (1 - abs(x) / 34)), x, -52 - round(25 * (1 - abs(x) / 34)), R['or'][4 if x < 0 else 3])
    n.rect(-31, -53, 31, -51, R['or'][3]); n.rect(-31, -53, 31, -53, R['or'][5])
    d = np.hypot(n.X, n.Y + 60); n.peindre(d < 6.5, R['or'][3]); n.peindre(d < 5, tons(BRAISE, np.clip(1 - d / 7, .3, .99))); n.lueurs.append((0, -60, 1.6))
    for x in (-27, -17, 13, 23): n.rect(x, -49, x + 4, -7, R['sable'][5]); n.rect(x + 3, -49, x + 4, -7, R['sable'][2]); n.rect(x + 1, -49, x + 1, -7, R['sable'][4]); n.rect(x - 1, -50, x + 5, -48, R['or'][4]); n.rect(x - 1, -8, x + 5, -6, R['basalte'][3])
    portail(n, -9, 19, 30, 'bois', 0, True); [n.rect(-l, -44 + i, l, -44 + i, R['or'][4 if i < 5 else 5]) for i, l in enumerate((0, 0, 1, 1, 2, 3, 3, 2))]; n.rect(-5, -35, 5, -34, R['or'][3])      # flamme d'or au-dessus de la porte
    n.contour(); t.coller(n, 0, -4)
    for x in (-24, 17): banniere(t, x, -46, 24, 8)
    for x in (-58, 51): banniere(t, x, -30, 18, 8)
    for x in (-32, 32):                                   # vasques de feu
        t.rect(x - 3, -4, x + 3, 0, B0[3]); t.rect(x - 1, -10, x + 1, -4, B0[2]); t.rect(x - 5, -13, x + 5, -10, R['or'][3]); t.rect(x - 5, -13, x + 5, -13, R['or'][5])
        v = (np.abs(t.X - x - onde(2, x / 90) * (-13 - t.Y) * .16) + (-13 - t.Y) * (.5 + .09 * onde(3, x / 50)) + (alea(t.X, t.Y // 2, graine(x)) - .5) * 1.4 < 4.6) & (t.Y < -13); t.peindre(v, tons(BRAISE, np.clip(.95 - np.abs(t.X - x) / 7 + (t.Y + 13) / 22, .3, .99))); t.lueurs.append((x, -16, 1.8))
    for x in (-80, 80): pot(t, x, -1, 0)
    return t.contour()


def statue():
    """Le maître et son marteau, en cuivre."""
    t = Toile(36, 56, None, 46); mur_ardance(t, t.boite(-8, -12, 8, 0), 'basalte', 2); t.rect(-10, -2, 10, 0, R['basalte'][4]); t.rect(-9, -13, 9, -12, R['basalte'][5]); t.rect(-4, -8, 4, -5, R['or'][4])
    C = R['cuivre']; t.rect(-3, -19, -1, -14, C[2]); t.rect(1, -19, 3, -14, C[1]); t.rect(-4, -27, 3, -19, C[3]); t.rect(2, -27, 4, -19, C[2]); t.rect(-4, -27, -4, -19, C[5]); t.rect(-2, -23, 1, -15, C[4])
    t.rect(-2, -33, 2, -28, C[3]); t.rect(-2, -33, -1, -29, C[5]); t.rect(-1, -29, 2, -26, C[2]); t.ligne(4, -25, 8, -32, C[3], 2); t.rect(4, -38, 12, -34, C[4]); t.rect(4, -38, 12, -38, C[5]); t.rect(-7, -25, -5, -18, C[3])
    return t.contour()


# ---------------- forges, bains, auberge ----------------
def forge(g=0, w=60):
    t = Toile(w + 60, 130, None, 112); x0, x1 = -w // 2, w // 2; s = 1 if g % 2 else -1; cx = s * (w // 2 - 13)
    dem = 9 - np.clip((-30 - t.Y) / 50, 0, 1) * 3.5; m = (np.abs(t.X - cx) <= dem) & (t.Y >= -80) & (t.Y <= -24); mur_ardance(t, m, 'terracotta' if g % 3 else 'basalte', g); t.ombrer(m & (t.X > cx + 3), .35)
    for y in (-60, -44): t.peindre(m & (t.Y == y), R['cuivre'][3])
    t.rect(cx - 7, -83, cx + 7, -80, R['basalte'][3]); t.rect(cx - 7, -83, cx, -83, R['basalte'][5]); t.rect(cx - 4, -84, cx + 4, -84, BRAISE[3 + (float(onde(2, g / 5)) > .3)]); t.lueurs.append((cx, -85, 1.2)); t.fumees.append((cx, -87, 1))
    facade(t, x0, x1, -24, 0, 'gres' if g % 2 else 'terracotta', g, 6)
    a, b = (-24 + (w - 60) // -2, 8) if s > 0 else (-8, 24 + (w - 60) // 2)        # grande baie ouverte sur le foyer
    q = t.boite(a, -19, b, 0); t.peindre(q, tons(BRAISE, np.clip(.62 - np.hypot((t.X - (a + b) / 2) / 26, (t.Y + 8) / 15) * .62, .02, .6)))
    h = np.hypot((t.X - (a + b) / 2) / 7, (t.Y + 7) / 6); f = q & (h < 1) & (t.Y < -4); t.rect((a + b) // 2 - 9, -14, (a + b) // 2 + 9, -3, R['basalte'][2]); t.peindre(f, tons(BRAISE, np.clip(1.0 + .13 * onde(2, g / 3) - h * .55 + (alea(t.X // 2, t.Y // 2, graine(g)) - .5) * .26, .3, .99))); t.rect((a + b) // 2 - 9, -4, (a + b) // 2 + 9, -3, R['basalte'][4])
    t.lueurs += [((a + b) / 2, -8, 2.6), ((a + b) / 2, 4, 2.2)]
    t.rect(a - 2, -21, b + 2, -20, R['bois'][3]); t.rect(a - 2, -21, a, 0, R['bois'][2]); t.rect(b, -21, b + 2, 0, R['bois'][1])
    for i in range(3): arme(t, a + 5 + i * 3, -7, i % 3) if i < 2 else None
    x = (x1 - 14) if s > 0 else (x0 + 6); portail(t, x, 8, 14)
    toit_long(t, x0, x1, -24, 19, 'rouge' if g % 2 else 'sombre', 8, None, .4, g, 0, 4)
    t.peindre(m & (t.Y < -40), t.a[..., :3])               # la cheminée sort du toit
    t.contour(); ax = (a + b) // 2 + 14 * -s               # enclume et tonneau devant
    e = Toile(40, 24, None, 18); e.rect(-3, -4, 3, 0, R['bois'][2]); e.rect(-6, -8, 5, -5, R['ardoise'][3]); e.rect(-6, -8, 5, -8, R['ardoise'][5]); e.rect(-8, -8, -6, -7, R['ardoise'][4]); e.rect(-2, -9, 2, -9, BRAISE[4]); e.contour(); t.coller(e, ax, 7); t.lueurs.append((ax, -2, .7))
    return t


def bains():
    """Thermes : trois coupoles et un grand bassin à ciel ouvert."""
    t = Toile(140, 130, None, 92)
    facade(t, -46, 46, -26, 0, 'chaux', 4, 5); t.peindre(t.boite(-46, -40, 46, -26), tons('chaux', .72 + (alea(t.X // 6, t.Y // 4, 3) - .5) * .1)); t.rect(-46, -27, 46, -26, R['bain'][2]); t.rect(-46, -40, 46, -40, R['chaux'][5])
    for x, r in ((-30, 12), (30, 12)): t.rect(x - r, -36, x + r, -31, R['chaux'][3]); dome(t, x, -36, r, 'bain', .85)
    t.rect(-18, -44, 18, -28, R['chaux'][4]); t.rect(12, -44, 18, -28, R['chaux'][2]); t.rect(-18, -44, 18, -43, R['bain'][2])
    for x in (-13, -4, 5): baie(t, x, -39, 6, 8, True, 'chaux', False)
    dome(t, 0, -45, 18, 'bain', .9)
    for x in range(-40, 38, 13):
        if abs(x + 3) > 9: baie(t, x, -20, 7, 11, False, 'chaux', False)
    portail(t, -6, 12, 18, VOLETS['bleu'], 0)
    # bassin devant
    m = t.boite(-46, 5, 46, 30); t.peindre(m, tons('dalle', .84 - ((t.X // 6 + t.Y // 5) % 2) * .08)); e = t.boite(-40, 9, 40, 26)
    t.peindre(e, tons('bain', np.clip(.55 + np.sin(t.X / 4 + t.Y * 1.3 + 2 * np.pi * P) * .15 + (alea(t.X // 3, t.Y, 4) - .5) * .28 + (t.Y - 18) * .012, 0, .99))); t.rect(-40, 9, 40, 11, R['bain'][0]); t.rect(-41, 8, 41, 8, R['chaux'][5]); t.rect(-46, 30, 46, 32, R['dalle'][1])
    for x, y, c in ((-24, 18, '432a26'), (-14, 21, 'b5502a'), (16, 17, '2e1c26'), (27, 22, '7a4a34')): t.rect(x - 1, y - 4, x + 1, y - 3, hexa(c)); t.rect(x - 1, y - 2, x + 1, y - 1, hexa('d99c74')); t.rect(x - 3, y, x + 3, y, R['bain'][5])
    for x in (-44, 44): pot(t, x, 28, 1)
    t.vapeurs = [(-28, 14), (4, 16), (24, 13)]
    return t.contour()


def auberge_a():
    """Auberge des pèlerins : trois niveaux de galeries à arcades autour d'une façade ocre."""
    w = 92; t = Toile(w + 60, 140, None, 118); x0, x1 = -w // 2, w // 2
    cheminee_a(t, x0 + 12, -66, 12, 7, True); cheminee_a(t, x1 - 22, -66, 12, 7)
    facade(t, x0, x1, -50, 0, 'terracotta', 6, 6)
    for y in (-18, -34):
        t.rect(x0 - 2, y, x1 + 2, y + 1, R['sable'][5]); t.rect(x0 - 2, y + 2, x1 + 2, y + 2, R['sable'][1])
        for i in range(8):
            x = x0 + 4 + i * 11
            baie(t, x, y - 12, 7, 11, alea(i, y, 3) > .55, 'sable', False)
            t.rect(x - 1, y - 4, x + 8, y - 4, R['bois'][4]); [t.rect(q, y - 3, q, y - 1, R['bois'][2]) for q in range(x, x + 8, 2)]
            if alea(i, y, 9) > .5: [t.pt(x + q, y - 5 - (q % 2), R['laurier'][2 + q % 3]) for q in range(0, 7)]
    portail(t, -7, 14, 16, 'bois', 0, True)
    for x in (x0 + 7, x0 + 22, x1 - 30, x1 - 15): baie(t, x, -14, 8, 9, True, 'sable')
    auvent(t, x0 + 4, -13, -18, 1, 4); auvent(t, 13, x1 - 4, -18, 1, 4)
    toit_long(t, x0 - 1, x1 + 1, -50, 22, 'rouge', 11, None, .4, 9, 0, 4)
    t.rect(x1 + 1, -30, x1 + 13, -30, R['poutre'][1]); t.rect(x1 + 4, -29, x1 + 14, -18, R['rouge'][2]); t.rect(x1 + 4, -29, x1 + 14, -29, R['or'][4])
    for i, l in enumerate((0, 1, 1, 2, 2, 1)): t.rect(x1 + 9 - l, -27 + i, x1 + 9 + l, -27 + i, R['or'][4])
    return t.contour()


# ---------------- remparts ----------------
HM = 24
def tour(r=13, h=46, toit=True, g=0):
    t = Toile(r * 2 + 30, h + 66, None, h + 54); e = np.sqrt(np.clip(1 - (t.X / (r + .5)) ** 2, 0, 1)) * r * .35
    m = (np.abs(t.X) <= r) & (t.Y >= -h) & (t.Y <= e - 1); lig = np.floor_divide(t.Y - e.astype(int), 5); ang = np.arcsin(np.clip(t.X / (r + .5), -1, 1)) * r; col = np.floor_divide(ang + (lig % 2) * 4, 8).astype(int)
    v = .62 - t.X / r * .26 + (alea(lig, col, g) - .5) * .18 - ((np.mod(t.Y - e.astype(int), 5) == 4) | (np.mod(ang + (lig % 2) * 4, 8) < 1)) * .13; t.peindre(m, tons('gres', np.clip(v, 0, .99)))
    t.peindre(m & (t.Y > e - 7), tons('basalte', np.clip(.6 - t.X / r * .3, 0, .99)))
    c = (np.abs(t.X) <= r + 2) & (t.Y >= -h - 3) & (t.Y <= -h + 3 + e); t.peindre(c, tons('gres', np.clip(.8 - t.X / r * .28 - (t.Y > -h + 1 + e) * .3, 0, .99)))
    t.rect(-1, -h + 14, 0, -h + 21, ENCRE); t.rect(-2, -h + 17, 1, -h + 17, ENCRE)
    if toit:
        H = r * 1.9; k = (-h - 1 - t.Y) / H; m = (k >= -.12) & (k <= 1) & (np.abs(t.X) <= (r + 5) * (1 - np.clip(k, 0, 1)) + .4) & (t.Y <= -h - 1 + e * .8)
        rg = (t.Y - (e * .8).astype(int)) % 4; t.peindre(m, tons('rouge', np.clip(.6 - t.X / r * .3 - (rg == 3) * .2 + (alea(t.X // 3, t.Y // 4, g) - .5) * .16, 0, .99)))
        y = int(-h - 1 - H); t.rect(0, y - 9, 0, y, R['or'][4]); 
        for i in range(1, 9): o = int(round(float(onde(1, g / 7 - i / 8)) * min(1.2, i / 4))); q = R['rouge'][3 if onde(1, g / 7 - i / 8 + .2) > -.3 else 2]; t.rect(i, y - 9 + o, i, y - 5 + o, q); t.pt(i, y - 9 + o, R['rouge'][5])
    else:
        for x in range(-r - 2, r, 6): t.rect(x, -h - 8, x + 3, -h - 3, R['gres'][4]); t.rect(x, -h - 8, x, -h - 3, R['gres'][5])
    return t.contour()


def rempart(dx, dy, g=0):
    """Pan de mur de (0, 0) à (dx, dy), dx > 0 : parement, chemin de ronde et créneaux."""
    W_ = dx + 12; H_ = abs(dy) + HM + 40; t = Toile(W_, H_, 6, H_ - 10 - max(dy, 0)); f = np.round(t.X * dy / dx).astype(int); y = t.Y - f; ins = (t.X >= 0) & (t.X <= dx)
    lig = np.floor_divide(y, 5); u = t.X + (lig % 2) * 5; col = u // 10
    m = ins & (y >= -HM) & (y <= 0); t.peindre(m, tons('gres', .55 + (alea(lig, col, g) - .5) * .2 - ((np.mod(y, 5) == 4) | (np.mod(u, 10) == 9)) * .14)); t.peindre(m & (y > -6), tons('basalte', .5 + (alea(lig, col, g + 1) - .5) * .3))
    t.peindre(ins & (y >= -HM - 9) & (y < -HM), tons('dalle', .8 - (np.mod(t.X, 7) == 0) * .1)); t.ombrer(ins & (y >= -HM - 9) & (y < -HM - 6), .2)
    b = ins & (y >= -HM - 12) & (y < -HM - 8) & (np.mod(t.X, 8) < 5); t.peindre(b, R['gres'][3])
    b = ins & (y >= -HM - 4) & (y <= -HM + 1); t.peindre(b, R['gres'][3]); b = ins & (y >= -HM - 7) & (y <= -HM - 1) & (np.mod(t.X, 8) < 5); t.peindre(b, R['gres'][4]); t.peindre(b & (y == -HM - 7), R['gres'][5]); t.peindre(b & (np.mod(t.X, 8) == 0), R['gres'][5])
    t.contour(); t.a[~ins] = 0; return t


def rempart_nord_sud(L, g=0):
    """Pan vu dans sa longueur ; origine en bas, L = longueur vers le haut."""
    t = Toile(28, L + HM + 30, None, L + HM + 16); m = t.boite(-6, -L - HM, 6, -HM); t.peindre(m, tons('dalle', .8 - (np.mod(t.Y, 7) == 0) * .1)); t.ombrer(t.boite(-6, -L - HM, -2, -HM), .22)
    c = np.mod(t.Y, 8) < 5
    for a, k in ((-9, 5), (6, 3)): q = t.boite(a, -L - HM, a + 3, -HM); t.peindre(q, R['gres'][2]); t.peindre(q & c, R['gres'][k]); t.peindre(q & (np.mod(t.Y, 8) == 5), R['gres'][1])
    mur_ardance(t, t.boite(-9, -HM, 9, 0), 'gres', g); mur_ardance(t, t.boite(-9, -5, 9, 0), 'basalte', g); return t.contour()


def porte_ville():
    t = Toile(120, 130, None, 108); mur_ardance(t, t.boite(-24, -52, 24, 2), 'gres', 4); t.ombrer(t.boite(14, -52, 24, 2), .15)
    portail(t, -13, 27, 34, 'bois', 3, True); k = np.abs(t.X) <= 14
    m = k & (t.Y >= -30) & (t.Y <= 3) & (t.a[..., 3] > 0) & (np.abs(t.X) < 15 - (np.clip(-22 - t.Y, 0, 99)) * .5); t.peindre(m, tons('dalle', .34 + (t.Y + 30) / 34 * .45)); t.peindre(m & (t.Y < -20) & ((np.mod(t.X, 4) == 0) | (np.mod(t.Y, 4) == 0)), R['basalte'][1])
    t.lueurs = []; t.rect(-26, -54, 26, -50, R['sable'][4]); t.rect(-26, -54, 26, -54, R['sable'][5])
    for x in range(-26, 24, 8): t.rect(x, -60, x + 4, -54, R['gres'][4]); t.rect(x, -60, x + 4, -60, R['gres'][5])
    for i, l in enumerate((0, 1, 1, 2, 3, 3, 2)): t.rect(-l, -46 + i, l, -46 + i, R['or'][4 if i < 4 else 5])
    t.contour()
    for x in (-32, 32): t.coller(tour(13, 60, True, x), x, 3); banniere(t, x - 4, -40, 24, 8)
    return t


# ---------------- décor ----------------
def cypres(h=38, g=0):
    t = Toile(26, h + 14, None, h + 8); t.rect(-1, -4, 0, 0, R['bois'][2]); k = np.clip((-3 - t.Y) / (h - 3), 0, 1); l = np.sin(np.clip(k * .93 + .07, 0, 1) * np.pi) ** .55 * (1 - k * .45) * h * .17
    m = (t.Y <= -3) & (t.Y >= -h) & (np.abs(t.X) <= l - (alea(t.X, t.Y // 2, g) > .7)); t.peindre(m, tons('cypres', np.clip(.52 - t.X / (h * .17) * .34 + (alea(t.X, t.Y // 3, g) - .5) * .3, 0, .99))); return t.contour(hexa('0c1e1c'))


def pin_parasol(r=15, g=0):
    t = Toile(r * 3, r * 2 + 28, None, r * 2 + 20); t.ligne(-1, 0, 1, -18, R['terre'][1], 2); t.ligne(1, -12, -6, -21, R['terre'][1], 1); t.ligne(1, -12, 7, -21, R['terre'][2], 1)
    for i, (x, y, q) in enumerate(((-.5, 0, .55), (.5, .05, .55), (0, .1, .65), (-.75, .2, .4), (.75, .22, .4), (0, -.25, .55))): touffe(t, x * r, -23 + y * r, q * r, 'pin', g + i, .02 - y * .2)
    return t.contour(hexa('12281e'))


def rocher(w=16, g=0):
    t = Toile(w * 2 + 8, w + 14, None, w + 8); rr = random.Random(g); p = [(-w * .5, 0), (-w * .46, -w * .3), (-w * .2, -w * rr.uniform(.45, .62)), (w * .12, -w * rr.uniform(.4, .6)), (w * .42, -w * .26), (w * .5, 0)]
    m = t.poly(p); t.peindre(m, tons('roc', np.clip(.62 - (t.X + t.Y * .4) / w * .5 + (alea(t.X // 3, t.Y // 2, g) - .5) * .16, 0, .99))); return t.contour(hexa('4a2024'))


def pic(t, cx, base, w, h, g=0, ton=0.0):
    """Un pic : arête brisée, versant au soleil à gauche, ravines qui descendent de l'arête."""
    rr = np.random.default_rng(g); n = h + 8
    def ligne_brisee(pas, amp): p = rr.uniform(-1, 1, n // pas + 3); return np.interp(np.arange(n), np.arange(len(p)) * pas, p) * amp + rr.uniform(-1, 1, n) * .8
    x = t.X - cx; y = base - t.Y; k = np.clip(y / h, 0, 1); yi = np.clip(y, 0, n - 1).astype(int); b = 1 - k
    ar = ligne_brisee(11, w * .085)[yi] * np.clip(b * 2.2, 0, 1); bg = ligne_brisee(9, w * .07)[yi] * np.clip(b * 3, 0, 1); bd = ligne_brisee(8, w * .07)[yi] * np.clip(b * 3, 0, 1)
    l = w / 2 * (b ** 1.25 * .8 + b * .2) + 1.5; m = (y >= 0) & (y <= h) & (x >= -l + bg) & (x <= l + bd); u = x - ar; ga = u < 0
    rav = np.zeros_like(l)                                  # contreforts : bandes obliques claires puis sombres
    for i in range(6):
        y0 = h * (.18 + .15 * i); d = np.abs(u) - (y0 - y) * (.42 + (i % 3) * .13); br = (alea(yi // 5, i, g) - .5) * 5; q = (y < y0) & (np.abs(d + br) < 5 + i % 2 * 2)
        rav = np.where(q, np.where(d + br < 0, .14, -.20), rav)
    v = np.where(ga, .68, .33) + rav + (alea(t.X // 4, t.Y // 3, g) - .5) * .12 + (alea(t.X // 2, t.Y // 2, g + 1) - .5) * .07 + k * .10 + ton - np.clip(.16 - k, 0, 1) * .5
    t.peindre(m, tons('roc', np.clip(v, 0, .99))); t.peindre(m & (u >= -1.5) & (u < .5) & (k > .25), R['roc'][5])


def montagne(w, h, g=0, ton=0.0):
    """Massif des Monts Solaires : un grand pic et deux épaulements."""
    t = Toile(int(w * 1.3) + 12, h + 12, None, h + 4); s = 1 if g % 2 else -1
    pic(t, s * w * .30, -1, int(w * .62), int(h * .66), g + 10, ton - .03); pic(t, 0, 0, w, h, g, ton); pic(t, -s * w * .27, 0, int(w * .55), int(h * .5), g + 20, ton + .02)
    t.contour(hexa('4a2024')); n = -t.Y / (h * .2) + (alea(t.X // 5, 0, g) - .5) * .5; t.a[(t.Y > 0) | (alea(t.X, t.Y, g + 3) > n + .1)] = 0      # le pied se fond dans l'éboulis
    return t


def meule(r=19, g=0):
    """Meule de charbonnier : dôme de terre fumant, évents rougeoyants."""
    t = Toile(r * 2 + 20, r + 24, None, r + 14); m = ((t.X / r) ** 2 + (t.Y / (r * .88)) ** 2 < 1) & (t.Y <= 0) | (((t.X / r) ** 2 + (t.Y / (r * .28)) ** 2 < 1) & (t.Y > 0))
    t.peindre(m, tons(rampe('241a20 3a2a2a 543c34 704e3e 8c664c a8805e'), np.clip(.5 - t.X / r * .3 - (t.Y + r * .4) / r * .3 + (alea(t.X // 2, t.Y // 2, g) - .5) * .32, 0, .99)))
    for x, y in ((-r * .5, -4), (0, -3), (r * .5, -5), (-r * .2, -r * .5), (r * .3, -r * .48)): e = float(onde(1, x / 17 + g / 7)); t.rect(int(x), int(y) - 1, int(x) + 1, int(y), BRAISE[3 if e > -.5 else 2]); t.pt(int(x), int(y) - 1, BRAISE[4 if e > 0 else 3]); t.lueurs.append((x, y, .7))
    t.rect(-2, int(-r * .88) - 1, 2, int(-r * .88) + 1, ENCRE); t.rect(-1, int(-r * .88), 1, int(-r * .88), BRAISE[3]); t.fumees.append((0, int(-r * .88) - 3, 2)); t.fumees.append((r // 3, int(-r * .6), 0)); return t.contour()


def cabane(g=0):
    """Hutte de charbonnier, seul reste du premier hameau."""
    t = Toile(70, 70, None, 54); mur_planches(t, t.boite(-17, -14, 17, 0), g, 'brune'); t.rect(-17, -2, 17, 0, R['basalte'][3]); portail(t, -4, 8, 12); baie(t, 8, -11, 5, 6, True, 'terre'); toit_long(t, -17, 17, -14, 17, 'chaume', 0, None, 1.5, g, .1, 4); return t.contour()


def entree_carriere():
    t = Toile(60, 50, None, 42); m = t.boite(-13, -24, 13, 0) & (t.Y > -24 + (t.X / 13.) ** 2 * 7); t.peindre(m, tons(rampe('140c14 241620 3a2228'), .1 + (t.Y + 24) / 24 * .8))
    for x in (-15, 13): t.rect(x, -23, x + 2, 0, R['bois'][3]); t.rect(x + 2, -23, x + 2, 0, R['bois'][1])
    t.rect(-17, -27, 17, -24, R['bois'][4]); t.rect(-17, -24, 17, -24, R['bois'][1]); t.rect(-1, -23, 0, -20, R['bois'][1]); t.rect(-2, -20, 1, -16, LUEUR[2]); t.lueurs.append((0, -17, 1.4)); return t.contour()


def wagonnet():
    t = Toile(28, 24, None, 18); t.rect(-8, -9, 8, -3, R['ardoise'][2]); t.rect(-8, -9, 8, -9, R['ardoise'][4]); t.rect(-7, -12, 7, -10, R['roc'][2]); [t.rect(x, -13 - (x % 3 == 0), x + 2, -11, R['roc'][3 + (x // 3) % 2]) for x in range(-6, 5, 3)]; t.rect(-6, -2, -3, 0, ENCRE); t.rect(3, -2, 6, 0, ENCRE); return t.contour()


def flambeau(g=0):
    t = Toile(16, 40, None, 32); t.rect(0, -20, 1, 0, R['basalte'][2]); t.rect(0, -20, 0, 0, R['basalte'][4]); t.rect(-1, -1, 2, 0, R['basalte'][3]); t.rect(-2, -22, 3, -20, R['cuivre'][3]); t.rect(-1, -25, 2, -23, BRAISE[3])
    e = (IMAGE + int(g * 5)) % NB_IMAGES // 2; s = (0, 1, 0, 0, -1, 0, 1, 0)[e]; hf = (3, 2, 3, 4, 3, 2, 3, 4)[e]; t.rect(0 + (s > 0), -24 - hf, 1 - (s < 0), -24, BRAISE[4]); t.pt(0 + (s > 0), -24, BRAISE[5]); t.pt((1, 0)[s < 0], -25 - hf, BRAISE[3]); t.lueurs.append((0, -24, 1.2)); return t.contour()


def soldat(lance=True):
    t = habitant('9c3430', 'd8a040'); t.rect(-2, -13, 2, -11, R['or'][4]); t.rect(2, -13, 2, -11, R['or'][2]); t.rect(0, -15, 0, -14, R['rouge'][3]); t.rect(-1, -8, 1, -6, R['ardoise'][4])
    if lance: t.rect(4, -16, 4, 0, R['bois'][3]); t.rect(4, -18, 4, -16, R['ardoise'][5])
    return t


def forgeron(q='2e1c26'):
    t = habitant('d08c64', q, 'd99c74', tablier='543330'); t.ligne(3, -8, 6, -11, R['bois'][3]); t.rect(5, -13, 8, -11, R['ardoise'][4]); return t


def fontaine():
    t = Toile(56, 44, None, 32); e = lambda a, b, y: (t.X / a) ** 2 + ((t.Y - y) / b) ** 2 < 1
    m = e(20, 8, 0) | e(20, 8, -5) | t.boite(-20, -5, 19, 0); mur_ardance(t, m, 'basalte', 3); t.peindre(e(20, 8, -5), R['basalte'][5]); t.peindre(e(17, 6, -5), tons('bain', .5 + (alea(t.X // 3, t.Y, 3) - .5) * .4 + np.sin(np.hypot(t.X, (t.Y + 5) * 2.4) * .9 - 4 * np.pi * P) * .14))
    t.rect(-2, -18, 1, -5, R['basalte'][3]); t.rect(-6, -19, 5, -17, R['cuivre'][4]); [t.pt(x, y, R['bain'][(5, 5, 4, 3)[(y - IMAGE + x) % 4]]) for x in (-6, -5, 4, 5) for y in range(-16, -6)]; t.rect(-1, -23, 0, -19, R['bain'][5]); return t.contour()
