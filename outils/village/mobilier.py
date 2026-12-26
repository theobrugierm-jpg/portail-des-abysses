# Meubles et objets d'intérieur du style « forêt » (maison d'Elodie), à l'échelle des sprites 64×64 :
# un personnage fait ~50 px de haut, une porte ~48 px. Vue de dessus 3/4 : on voit le dessus ET la face avant.
# Chaque fonction renvoie une Toile dont l'origine est le milieu du pied (face avant) du meuble.
import os
from pinceaux_foret import *

R.update({
    'plancher': rampe('5a3626 744a31 8d5f3d a5744b ba8a5c cda173'),
    'drapvert': rampe('22402e 30593a 44774a 5f9558 82b26c abcf8d'),
    'drapbleu': rampe('28374f 38506e 4e6d8e 6b8cab 90aec5 bcd0dc'),
    'lin':      rampe('8d7768 b09a84 cfbca2 e4d6bd f2e8d3 fcf6e8'),
    'rougeet':  rampe('4c1c26 6e2830 93393a b45145 cf735a e39c7c'),
    'laiton':   rampe('5c3a1e 8a5a26 b98232 dba748 f1cd6c fcebaa'),
    'fer':      rampe('1f1d27 312f3b 474654 636371 878895 b4b5bd'),
    'cuivre':   rampe('55261c 7e3a26 a95433 cd7748 e49f6c f6cd9f'),
    'feu':      rampe('8a2a1c c4431f ec7a26 fbb13c ffdf72 fff6c4'),
    'suie':     rampe('17121a 221a20 30252a 403236 54444a 6b5a5c'),
})


def ell(t, cx, cy, rx, ry): return ((t.X - cx) / rx) ** 2 + ((t.Y - cy) / ry) ** 2 < 1


def bois_tex(t, m, r='bois', g=0, larg=7, vert=False, base=.55):
    """Planches veinées, plus larges que sur les façades vues de loin."""
    A, B = (t.X, t.Y) if vert else (t.Y, t.X)
    l = np.floor_divide(A, larg); k = np.mod(A, larg)
    val = base + (alea(l, 0, g) - .5) * .18 + np.where(k == 0, .13, 0) - np.where(k == larg - 1, .26, 0)
    val = val - (alea(B // 7, A, g + 1) > .8) * .10 + (alea(B // 5, A, g + 2) > .88) * .08
    t.peindre(m, tons(r, val))


def bloc(t, x0, x1, h, p, dessus='bois', face='bois', g=0, y=0, vert=True, base=.44):
    """Volume simple : dessus éclairé (profondeur p), face avant plus sombre (hauteur h)."""
    bois_tex(t, t.boite(x0, y - h - p, x1, y - h - 1), dessus, g, 6, False, .72)
    bois_tex(t, t.boite(x0, y - h, x1, y), face, g + 3, 7, vert, base)
    D, F = R[dessus] if isinstance(dessus, str) else dessus, R[face]
    t.rect(x0, y - h - p, x1, y - h - p, D[5]); t.rect(x0, y - h - 1, x1, y - h - 1, D[5]); t.rect(x0, y - h, x1, y - h, F[1])
    t.rect(x0, y - h - p, x0, y - h - 2, D[4]); t.rect(x1, y - h - p, x1, y - h - 2, D[2])
    t.rect(x0, y - h + 1, x0, y, F[3]); t.rect(x1, y - h, x1, y, F[1]); t.rect(x0, y, x1, y, F[0])


def toile(w, h): return Toile(w + 12, h + 12, None, h + 5)


# ---------------- petites choses posées ----------------
def bougie(t, x, y, h=5):
    t.rect(x - 2, y, x + 2, y, R['laiton'][3]); t.rect(x - 1, y - h, x + 1, y - 1, R['lin'][5]); t.rect(x + 1, y - h, x + 1, y - 1, R['lin'][3])
    o = (0, 0, 1, 0, 0, -1, 0, 0)[(int(os.environ.get('IMAGE', 0)) // 2 + x) % 8]; t.pt(x, y - h - 1, R['suie'][1]); t.pt(x, y - h - 2, R['feu'][4]); t.pt(x, y - h - 3, R['feu'][5]); t.pt(x + o, y - h - 4, R['feu'][3])      # la flamme penche de temps en temps
    t.pt(x - 1, y - h - 2, R['feu'][3]); t.pt(x + 1, y - h - 2, R['feu'][2]); t.lueurs.append((x, y - h - 2, 1.0))


def bol(t, x, y, r='brune', plein=None):
    t.peindre(ell(t, x, y - 1, 5, 3.4), R[r][2]); t.peindre(ell(t, x, y - 2, 5, 2.6), R[r][5]); t.peindre(ell(t, x, y - 2, 3.8, 1.8), plein if plein is not None else R[r][1])
    if plein is not None: t.pt(x - 1, y - 3, R['lin'][5])


def assiette(t, x, y): t.peindre(ell(t, x, y, 5.4, 3.3), R['pierre'][3]); t.peindre(ell(t, x, y - .6, 5.2, 2.8), R['lin'][5]); t.peindre(ell(t, x, y - .6, 3.4, 1.7), R['lin'][3])


def cruche(t, x, y, r='drapbleu', h=10):
    m = ell(t, x, y - h * .36, 4.4, h * .40) | t.boite(x - 2, y - h, x + 1, y - h // 2); t.peindre(m, tons(r, .72 - (t.X - x) * .09))
    t.rect(x - 3, y - h, x + 2, y - h, R[r][5]); t.rect(x + 4, y - h + 2, x + 5, y - h + 2, R[r][3]); t.rect(x + 5, y - h + 3, x + 5, y - h // 2, R[r][2])


def miche(t, x, y, rx=8, ry=4.5):
    m = ell(t, x, y - ry, rx, ry); t.peindre(m, tons('laiton', .66 - (t.X - x) * .03 - (t.Y - y + ry) * .08))
    for i in (-4, 0, 4): t.ligne(x + i - 1, y - ry - 2, x + i + 1, y - ry + 1, R['laiton'][5])


def bouquet(t, x, y, g=0, haut=11):
    cruche(t, x, y, 'lin', 8)
    for i in range(9):
        a = -math.pi / 2 + (i - 4) * .30; l = haut * (.62 + .38 * alea(i, g)); px, py = round(x + math.cos(a) * l * .9), round(y - 7 + math.sin(a) * l)
        t.ligne(x, y - 8, px, py, R['lierre'][2 + i % 2]); c = FLEURS[(i + g) % 5]
        t.rect(px - 1, py, px + 1, py, c); t.rect(px, py - 1, px, py + 1, c); t.pt(px, py, R['laiton'][5])


def livre(t, x, y, w, c, h=2): t.rect(x, y - h, x + w, y - 1, R['lin'][4]); t.rect(x, y - h - 1, x + w, y - h - 1, R[c][4]); t.rect(x, y, x + w, y, R[c][2]); t.rect(x, y - h - 1, x, y, R[c][3])


def livres_debout(t, x0, x1, y, g=0, hmax=11):
    x = x0; i = 0; C = ('rougeet', 'drapvert', 'drapbleu', 'laiton', 'brune')
    while x + 2 <= x1:
        w = 2 + int(alea(i, g) * 2.6); h = hmax - int(alea(i, g + 1) * 4); r = R[C[int(alea(i, g + 2) * 5)]]
        if x + w - 1 > x1: break
        t.rect(x, y - h, x + w - 1, y, r[3]); t.rect(x, y - h, x, y, r[4]); t.rect(x + w - 1, y - h, x + w - 1, y, r[1]); t.rect(x, y - h + 2, x + w - 1, y - h + 2, R['laiton'][4]); x += w; i += 1


def panier(plein='champi', w=20, g=0):
    t = toile(w + 4, 26); r = w / 2
    m = (t.Y <= 0) & (t.Y >= -10) & (np.abs(t.X) <= r - 1 - (t.Y > -3) * (t.Y + 3) * .7)
    t.peindre(m, tons('laiton', .52 + np.where((t.X // 2 + t.Y // 2) % 2 == 0, .16, -.10) - t.X / r * .15))
    t.peindre(ell(t, 0, -10, r, 4), R['laiton'][1])
    rr = random.Random(g)
    for i in range(11):
        x, y = rr.uniform(-r + 4, r - 4), -11 - rr.uniform(0, 3.5)
        if plein == 'champi':
            t.rect(x, y, x + 1, y + 2, R['lin'][4]); c = R['cuivre'] if i % 3 else R['rougeet']; t.peindre(ell(t, x + .5, y - 1, 3.4, 2.4), c[3]); t.pt(x, y - 2, c[5]); t.pt(x - 1, y - 1, c[4])
        elif plein == 'pomme': t.peindre(ell(t, x, y, 2.7, 2.6), FLEURS[0] if i % 3 else R['mousse'][4]); t.pt(x - 1, y - 1, R['lin'][5])
        elif plein == 'laine': c = R[('rougeet', 'drapvert', 'lin', 'drapbleu')[i % 4]]; t.peindre(ell(t, x, y, 3.8, 3.4), c[3]); t.ligne(x - 2, y - 1, x + 1, y - 3, c[5]); t.ligne(x - 1, y + 1, x + 2, y - 1, c[5])
        else: t.peindre(ell(t, x, y, 3, 2), tons('lierre', .4 + alea(t.X, t.Y, i) * .5))
    b = (t.Y <= -9) & ell(t, 0, -10, r + .6, 4.4) & ~ell(t, 0, -11.4, r - 1.2, 3.8); t.peindre(b, R['laiton'][4])
    return t.contour()


# ---------------- meubles ----------------
def lit(w=34, l=60, drap='drapvert', oreillers=1, motif=True):
    """Tête de lit contre le mur du fond, pied vers nous."""
    t = toile(w + 8, l + 26); a, b = -w // 2, w // 2
    bois_tex(t, t.boite(a - 2, -l - 16, b + 2, -l + 4), 'bois', 2, 7, True, .55); t.peindre(ell(t, 0, -l - 15, w / 2 - 2, 6) & (t.Y < -l - 15), R['bois'][3])
    t.rect(a - 2, -l - 17, b + 2, -l - 16, R['bois'][5]); 
    for x in (a - 3, b + 1): t.rect(x, -l - 20, x + 2, -l + 4, R['bois'][3]); t.rect(x, -l - 21, x + 2, -l - 20, R['bois'][5])
    t.rect(a, -l - 1, b, -8, R['lin'][4]); t.rect(b - 1, -l, b, -8, R['lin'][2])                                    # matelas
    pw = (w - 6) // oreillers
    for i in range(oreillers):
        x = a + 3 + i * pw; m = t.boite(x, -l, x + pw - 2, -l + 11) & ~((t.X - x < 1) & (t.Y < -l + 1)); t.peindre(m, tons('lin', .97 - np.clip(t.Y + l - 6, 0, 9) * .07 - (t.X - x) / pw * .12)); t.rect(x + 1, -l + 12, x + pw - 3, -l + 12, R['lin'][1])
    m = t.boite(a - 1, -l + 17, b + 1, -6)
    val = .60 - t.X / w * .22 + (alea(t.X // 5, t.Y // 9, 3) - .5) * .08
    if motif:                                              # courtepointe : carreaux et petites feuilles
        cx, cy = np.floor_divide(t.X - a, 9), np.floor_divide(t.Y + l, 9); u, v = np.mod(t.X - a, 9), np.mod(t.Y + l, 9)
        val = val + np.where((cx + cy) % 2 == 0, .13, -.04); pt = ((np.abs(u - 4) + np.abs(v - 4)) == 2) & ((cx + cy) % 2 == 1); val = val - ((u == 0) | (v == 0)) * .12
        t.peindre(m, tons(drap, val)); t.peindre(m & pt, R['laiton'][5])
    else: t.peindre(m, tons(drap, val - (np.mod(t.Y, 11) == 0) * .1))
    t.rect(a - 1, -l + 14, b + 1, -l + 19, R['lin'][5]); t.rect(a - 1, -l + 19, b + 1, -l + 19, R['lin'][2])              # drap rabattu
    t.ombrer(t.boite(a - 1, -l + 20, b + 1, -l + 21), .25); t.ombrer(t.boite(b - 2, -l + 17, b + 1, -6), .22)
    bois_tex(t, t.boite(a - 2, -13, b + 2, 0), 'bois', 5, 7, False, .5); t.rect(a - 2, -14, b + 2, -13, R['bois'][5]); t.rect(a - 2, 0, b + 2, 0, R['bois'][0])
    for x in (a - 3, b + 1): t.rect(x, -17, x + 2, 1, R['bois'][3]); t.rect(x, -18, x + 2, -17, R['bois'][5]); t.rect(x + 2, -16, x + 2, 1, R['bois'][1])
    return t.contour()


def table(w=112, p=34, h=17):
    t = toile(w + 6, p + h + 30); a, b = -w // 2, w // 2
    for x in (a + 5, b - 10): bois_tex(t, t.boite(x, -h, x + 5, 0), 'bois', x + 90, 6, True, .38); t.rect(x - 2, -2, x + 7, 0, R['bois'][2])
    t.rect(a + 10, -7, b - 10, -5, R['bois'][2]); t.rect(a + 10, -5, b - 10, -5, R['bois'][0])
    bois_tex(t, t.boite(a, -h - p, b, -h), 'neuf', 4, 8, False, .50); t.rect(a, -h - p, b, -h - p, R['neuf'][5])
    t.rect(a, -h, b, -h, R['neuf'][4]); t.rect(a, -h + 1, b, -h + 4, R['neuf'][1]); t.rect(a, -h + 4, b, -h + 4, R['neuf'][0]); t.ombrer(t.boite(a + 5, -h + 5, b - 5, -h + 7), .4)
    return t


def table_dressee():
    t = table(); y0 = -51
    m = t.boite(-20, y0, 20, -13); t.peindre(m, tons('lin', .82 + np.where(np.mod(t.Y, 6) < 1, -.1, 0) - (alea(t.X, t.Y, 3) > .9) * .06))   # chemin de table
    for x in (-18, 18): t.rect(x, y0, x, -13, R['rougeet'][3])
    t.rect(-20, -13, 20, -13, R['lin'][2])
    miche(t, -7, -27, 10, 5); t.rect(-18, -22, 6, -21, R['bois'][3]); bouquet(t, 12, -25, 1, 13)
    for x, y in ((-42, -40), (-42, -23), (42, -40), (42, -23)): assiette(t, x, y)
    bol(t, -42, -39, 'brune', R['cuivre'][3]); bol(t, 42, -22, 'brune', R['mousse'][4]); cruche(t, 28, -34, 'drapbleu', 12)
    for x, y in ((-31, -38), (-31, -20), (32, -20)): t.rect(x, y - 5, x + 3, y, R['bois'][3]); t.rect(x, y - 5, x + 3, y - 5, R['bois'][5]); t.rect(x + 3, y - 4, x + 3, y, R['bois'][1])
    for x, y in ((-50, -42), (-50, -25), (50, -42), (50, -25)): t.ligne(x, y, x, y + 6, R['bois'][2])
    t.peindre(t.boite(-27, -30, -21, -26), R['laiton'][4]); t.rect(-27, -30, -21, -30, R['laiton'][5]); t.rect(-27, -26, -21, -25, R['laiton'][3]); bougie(t, 0, -37, 6)
    return t.contour()


def banc_long(w=96):
    t = toile(w, 22); bloc(t, -w // 2, w // 2, 4, 8, 'bois', 'bois', 3, -7, False)
    for x in (-w // 2 + 6, w // 2 - 11): t.rect(x, -7, x + 5, 0, R['bois'][2]); t.rect(x, -7, x, 0, R['bois'][3]); t.rect(x - 1, 0, x + 6, 0, R['bois'][0])
    return t.contour()


def fauteuil(drap='rougeet', vers=1):
    """Fauteuil à oreilles tourné vers le feu (vers = 1 : droite), canne posée contre l'accoudoir."""
    t = toile(48, 56); s = vers
    f = lambda x: x * s
    def R_(x0, y0, x1, y1, c): t.rect(min(f(x0), f(x1)), y0, max(f(x0), f(x1)), y1, c)
    for x in (-13, 10): R_(x, -4, x + 2, 0, R['bois'][1])
    m = t.boite(min(f(-16), f(-6)), -42, max(f(-16), f(-6)), -5); t.peindre(m, tons(drap, .58 + (alea(t.X // 3, t.Y // 4, 1) - .5) * .12 - (t.Y + 42) * .004)); R_(-15, -43, -7, -42, R[drap][5])     # dossier
    m = t.boite(min(f(-8), f(13)), -27, max(f(-8), f(13)), -18); t.peindre(m, tons(drap, .78 - (t.Y + 27) * .012)); R_(-8, -28, 12, -28, R[drap][5])          # assise
    m = t.boite(min(f(-14), f(14)), -20, max(f(-14), f(14)), -4); t.peindre(m, tons(drap, .42 + (alea(t.X // 3, t.Y // 3, 2) - .5) * .1))                      # flanc avant + accoudoir
    R_(-14, -22, 14, -19, R['bois'][4]); R_(-14, -22, 14, -22, R['bois'][5]); R_(-14, -18, 14, -18, R[drap][0]); R_(12, -18, 14, -3, R['bois'][3]); R_(-14, -5, 14, -4, R['bois'][2])
    for y in (-36, -31): R_(-11, y, -11, y, R['laiton'][4])
    m = t.boite(min(f(-5), f(4)), -35, max(f(-5), f(4)), -25); t.peindre(m, tons('lin', .75 - np.where(np.mod(t.X + t.Y, 5) == 0, .3, 0)))                      # coussin
    t.ligne(f(19), 0, f(14), -30, R['neuf'][2], 2); t.ligne(f(14), -30, f(19), -32, R['neuf'][3], 2)                                                    # canne
    return t.contour()


def tabouret():
    t = toile(20, 20); 
    for x in (-6, 4): t.rect(x, -9, x + 2, 0, R['bois'][2])
    t.peindre(ell(t, 0, -9, 9, 4.6), R['bois'][2]); t.peindre(ell(t, 0, -11, 9, 4.4), tons('neuf', .55 - t.X * .02)); t.ligne(-5, -11, 5, -11, R['neuf'][2]); return t.contour()


def coffre(w=34, r='bois', couleur='fer'):
    t = toile(w, 34); a, b = -w // 2, w // 2; bloc(t, a, b, 15, 10, r, r, 2, 0, False, .46)
    F = R[couleur]
    for x in (a + 5, b - 7): t.rect(x, -25, x + 2, 0, F[3]); t.rect(x + 2, -15, x + 2, 0, F[1]); t.pt(x + 1, -12, F[5]); t.pt(x + 1, -3, F[5])
    t.rect(a, -10, b, -9, R[r][1]); t.rect(-3, -13, 3, -6, R['laiton'][3]); t.rect(-3, -13, 3, -13, R['laiton'][5]); t.rect(0, -10, 0, -8, R['suie'][0]); return t.contour()


def armoire(w=30, h=52, r='bois', g=0):
    t = toile(w + 6, h + 18); a, b = -w // 2, w // 2; bloc(t, a, b, h, 8, r, r, g, 0, True, .48)
    t.rect(a - 2, -h - 1, b + 2, -h + 1, R[r][4]); t.rect(a - 2, -h + 2, b + 2, -h + 2, R[r][0]); t.rect(a - 1, -3, b + 1, 0, R[r][2])
    for x0, x1 in ((a + 3, -2), (2, b - 3)):
        for y0, y1 in ((-h + 6, -h // 2 - 2), (-h // 2 + 2, -6)):
            t.rect(x0, y0, x1, y0, R[r][1]); t.rect(x0, y0, x0, y1, R[r][1]); t.rect(x0, y1, x1, y1, R[r][5]); t.rect(x1, y0, x1, y1, R[r][5])
        cx, cy = (x0 + x1) // 2, -h * 3 // 4 - 1; t.peindre(np.abs(t.X - cx) + np.abs(t.Y - cy) < 4, R['mousse'][3]); t.pt(cx, cy, FLEURS[2])
    t.rect(0, -h + 4, 0, -4, R[r][0]); t.rect(-2, -h // 2, -1, -h // 2 + 2, R['laiton'][4]); t.rect(1, -h // 2, 2, -h // 2 + 2, R['laiton'][4]); return t.contour()


def vaisselier(w=46, h=56):
    t = toile(w + 6, h + 12); a, b = -w // 2, w // 2
    bois_tex(t, t.boite(a, -h, b, -20), 'bois', 4, 7, True, .22); t.rect(a - 2, -h - 2, b + 2, -h, R['bois'][4]); t.rect(a - 2, -h - 2, b + 2, -h - 2, R['bois'][5]); t.rect(a - 1, -h + 1, b + 1, -h + 1, R['bois'][0])
    for x in (a, b - 1): t.rect(x, -h, x + 1, -20, R['bois'][3])
    for y in (-h + 15, -h + 29): t.rect(a + 2, y, b - 2, y + 1, R['bois'][4]); t.rect(a + 2, y + 2, b - 2, y + 2, R['bois'][0])
    for i, x in enumerate(range(a + 7, b - 3, 11)): t.peindre(ell(t, x, -h + 9.4, 5, 5.2), R['lin'][4]); t.peindre(ell(t, x, -h + 9.4, 3, 3.2), R[('drapbleu', 'rougeet', 'drapbleu', 'mousse')[i % 4]][4]); t.pt(x, -h + 9, R['lin'][5])
    for i, x in enumerate(range(a + 5, b - 3, 8)): c = R[('cuivre', 'drapvert', 'lin', 'drapbleu', 'laiton')[i % 5]]; t.rect(x - 2, -h + 21, x + 2, -h + 28, c[3]); t.rect(x - 2, -h + 21, x - 2, -h + 28, c[4]); t.rect(x - 2, -h + 20, x + 2, -h + 20, c[5]); t.rect(x + 2, -h + 22, x + 2, -h + 28, c[1])
    bloc(t, a - 2, b + 2, 19, 7, 'bois', 'bois', 7, 0, True, .48)
    for x in (a + 1, 2): t.rect(x, -15, x + w // 2 - 4, -15, R['bois'][1]); t.rect(x, -4, x + w // 2 - 4, -4, R['bois'][5]); t.rect(x + w // 4 - 2, -11, x + w // 4, -10, R['laiton'][4])
    t.rect(0, -17, 0, -2, R['bois'][0]); miche(t, a + 9, -21, 6, 3.4); cruche(t, b - 8, -21, 'cuivre', 9); return t.contour()


def plan_travail(w=44, h=22, p=16):
    t = toile(w, h + p + 16); a, b = -w // 2, w // 2; bloc(t, a, b, h, p, 'neuf', 'bois', 5, 0, True, .46)
    for x in (a + 3, 2): t.rect(x, -h + 5, x + w // 2 - 6, -h + 5, R['bois'][1]); t.rect(x, -3, x + w // 2 - 6, -3, R['bois'][5]); t.rect(x + w // 4 - 4, -h + 9, x + w // 4 - 2, -h + 9, R['laiton'][4])
    t.rect(a + 5, -h - 11, a + 20, -h - 4, R['bois'][4]); t.rect(a + 5, -h - 4, a + 20, -h - 3, R['bois'][1])                                          # planche à découper
    for i, (c, x) in enumerate(((R['cuivre'][3], a + 8), (R['cuivre'][4], a + 12), (R['mousse'][4], a + 16))): t.rect(x, -h - 9, x + 2, -h - 8, c); t.pt(x + 1, -h - 10, R['lierre'][4])
    t.ligne(a + 9, -h - 6, a + 15, -h - 6, R['fer'][5]); t.ligne(a + 16, -h - 6, a + 18, -h - 6, R['bois'][1]); cruche(t, b - 7, -h - 4, 'cuivre', 11); bol(t, b - 17, -h - 4, 'drapbleu', R['lin'][4]); return t.contour()


def plan_cote(p=78, w=24, h=20):
    """Plan de cuisine le long du mur de droite, avec bassin de pierre."""
    t = toile(w, p + h + 14); a, b = -w // 2, w // 2; bloc(t, a, b, h, p, 'neuf', 'bois', 8, 0, True, .42)
    mur_pierre(t, t.boite(a + 1, -h - p + 10, b - 1, -h - p + 38), 5, .12); t.rect(a + 4, -h - p + 14, b - 4, -h - p + 34, R['pierre'][1])
    m = t.boite(a + 5, -h - p + 17, b - 5, -h - p + 33); t.peindre(m, tons('eau', .52 + (alea(t.X // 4, t.Y, 3) > .7) * .28)); t.rect(a + 4, -h - p + 14, b - 4, -h - p + 16, R['pierre'][0])
    y = -h - 6
    for i in range(3): t.peindre(ell(t, a + 7 + i * 5, y - (i % 2) * 5, 3.2, 3), FLEURS[0] if i != 1 else R['mousse'][4]); t.pt(a + 6 + i * 5, y - 1 - (i % 2) * 5, R['lin'][5])
    cruche(t, a + 7, y - 14, 'lin', 11); t.peindre(ell(t, b - 7, y - 19, 4.6, 4), R['mousse'][4]); t.peindre(ell(t, b - 8, y - 20, 2.6, 2.2), R['mousse'][5])          # chou
    t.rect(a + 4, -h + 5, b - 4, -h + 5, R['bois'][1]); t.rect(a + 4, -3, b - 4, -3, R['bois'][5]); t.rect(-1, -h + 9, 1, -h + 9, R['laiton'][4]); return t.contour()


def cheminee_int(w=72, h=62):
    """Grand âtre de pierre : manteau de bois, marmite sur sa crémaillère, feu."""
    t = toile(w + 10, h + 22); a, b = -w // 2, w // 2; P = R['pierre']
    val = lambda g: .56 + (alea(np.floor_divide(t.Y, 7), np.floor_divide(t.X + (alea(np.floor_divide(t.Y, 7), 0, g) * 11).astype(int), 12), g) - .5) * .30
    def pierre(m, dl=0):
        l = np.floor_divide(t.Y, 7); d = t.X + (alea(l, 0, 4) * 11).astype(int); u, v = np.mod(d, 12), np.mod(t.Y, 7)
        t.peindre(m, tons('pierre', val(4) + dl + np.where((v == 0) | (u == 0), .10, 0) - np.where((v == 6) | (u == 11), .32, 0) + (alea(t.X, t.Y, 9) - .5) * .06))
    pierre(t.boite(a + 5, -h - 8, b - 5, -44)); pierre(t.boite(a, -44, b, 0)); t.ombrer(t.boite(b - 8, -h - 8, b, 0), .2)
    arc = t.boite(a + 12, -36, b - 12, -3) & (t.Y > -36 + (np.abs(t.X) / (w / 2 - 12)) ** 3 * 9)
    cad = t.boite(a + 9, -40, b - 9, -3) & (t.Y > -40 + (np.abs(t.X) / (w / 2 - 9)) ** 3 * 9)
    t.peindre(cad, tons('pierre', .8 - np.where(np.mod(np.arctan2(t.Y + 8, t.X) * 9, 1.6) < .3, .4, 0)))
    t.peindre(arc, tons('suie', .3 + (alea(t.X // 4, t.Y // 3, 2) - .5) * .35)); d = np.hypot(t.X / 1.3, t.Y + 6); t.peindre(arc & (d < 17 + alea(t.X, t.Y, 3) * 5), hexa('5c2a1e')); t.peindre(arc & (d < 11 + alea(t.X, t.Y, 5) * 5), hexa('8f3f20'))
    t.rect(a + 12, -4, b - 12, -3, P[1])
    for x0, y0, x1, y1 in ((-14, -4, 12, -8), (-12, -8, 14, -4)): t.ligne(x0, y0, x1, y1, R['bois'][2], 4); t.ligne(x0, y0 - 1, x1, y1 - 1, R['bois'][4])
    for x, hh, l in ((-9, 11, 4.4), (-3, 17, 5), (3, 20, 5.4), (9, 13, 4.6)):                                                                       # flammes
        for c, q in ((1, 1.0), (2, .82), (3, .6), (4, .4), (5, .2)):
            k = (-7 - t.Y) / (hh * q); t.peindre(arc & (k >= 0) & (k <= 1) & (np.abs(t.X - x - np.sin(k * 4 + x) * 1.6) < l * q * np.sqrt(np.clip(1 - k, 0, 1)) * (.7 + .8 * k * (1 - k) * 2)), R['feu'][c])
    t.rect(-1, -36, 0, -29, R['fer'][2])                                                                                                                # crémaillère et marmite
    m = ell(t, 0, -23, 11, 6.6) & (t.Y > -28); t.peindre(m, tons('fer', .5 - t.X * .028 - (t.Y + 23) * .03)); t.rect(-11, -28, 10, -27, R['fer'][4]); t.ligne(-10, -28, 0, -32, R['fer'][3]); t.ligne(9, -28, -1, -32, R['fer'][3]); t.pt(-6, -25, R['fer'][5]); t.rect(-4, -17, 3, -17, R['cuivre'][3])
    bois_tex(t, t.boite(a - 3, -48, b + 3, -42), 'bois', 3, 9, False, .56); t.rect(a - 3, -49, b + 3, -48, R['bois'][5]); t.rect(a - 3, -42, b + 3, -42, R['bois'][0]); t.ombrer(t.boite(a, -41, b, -39), .4)
    pierre(t.boite(a - 4, -3, b + 4, 6), .14); t.rect(a - 4, 6, b + 4, 6, P[1]); t.rect(a - 4, -3, b + 4, -3, P[5])                                             # dalle du foyer
    bougie(t, a + 5, -50); bougie(t, b - 6, -50, 7); bouquet(t, a + 17, -49, 2, 8); cruche(t, b - 17, -49, 'drapvert', 9)                                   # objets du manteau
    t.lueurs.append((0, -10, 3.2)); t.fumees = []; return t.contour()


def escalier(n=8, m=8, haut=6, p=16):
    """Volée le long du mur du fond, qui monte vers la gauche. Origine : pied, à gauche."""
    L = n * m; t = Toile(L + 14, n * haut + p + 20, 6, n * haut + p + 12)
    for i in range(n):
        x0 = L - (i + 1) * m; y = -(i + 1) * haut
        bois_tex(t, t.boite(x0, y, x0 + m - 1, 0), 'bois', i, 8, True, .46)
        bois_tex(t, t.boite(x0, y - p, x0 + m - 1, y - 1), 'neuf', i, 7, False, .62); t.rect(x0, y - p, x0, y - 1, R['neuf'][5]); t.rect(x0 + m - 1, y - p, x0 + m - 1, y - 1, R['neuf'][1]); t.rect(x0, y, x0 + m - 1, y + 1, R['bois'][5]); t.rect(x0, y + 2, x0 + m - 1, y + 2, R['bois'][0])
    t.rect(6, -28, 26, 0, R['bois'][1]); bois_tex(t, t.boite(8, -26, 24, 0), 'brune', 5, 6, True, .5); t.rect(8, -21, 14, -20, R['fer'][3]); t.rect(8, -6, 14, -5, R['fer'][3]); t.rect(21, -14, 22, -12, R['laiton'][4])   # placard sous l'escalier
    for i in range(0, n, 2): x = L - i * m - 4; y = -(i + 1) * haut; t.rect(x, y - 15, x + 1, y, R['bois'][3])
    t.ligne(L - 4, -haut - 15, L - (n - 1) * m, -n * haut - 15 + 3, R['bois'][5], 2); return t.contour()


def etabli(w=66):
    t = toile(w, 48); a, b = -w // 2, w // 2; h = 21; p = 15
    for x in (a + 3, b - 8): bois_tex(t, t.boite(x, -h, x + 5, 0), 'bois', x + 50, 6, True, .42)
    t.rect(a + 5, -7, b - 5, -4, R['bois'][2]); t.rect(a + 5, -7, b - 5, -7, R['bois'][4]); t.rect(a + 5, -h, b - 5, -8, R['suie'][1]); 
    for x, c in ((a + 13, 'cuivre'), (a + 24, 'drapvert')): t.rect(x, -14, x + 7, -8, R[c][2]); t.rect(x, -14, x + 7, -14, R[c][4])
    bois_tex(t, t.boite(a, -h - p, b, -h), 'neuf', 2, 7, False, .5); t.rect(a, -h - p, b, -h - p, R['neuf'][5]); t.rect(a, -h + 1, b, -h + 4, R['neuf'][1]); t.rect(a, -h + 4, b, -h + 4, R['neuf'][0])
    t.rect(b - 13, -h - 6, b - 3, -h + 6, R['bois'][3]); t.rect(b - 13, -h - 6, b - 3, -h - 6, R['bois'][5]); t.rect(b - 9, -h + 2, b - 7, -h + 9, R['fer'][4]); t.rect(b - 14, -h + 9, b - 3, -h + 10, R['bois'][4])       # étau
    t.rect(a + 6, -h - 10, a + 22, -h - 7, R['bois'][4]); t.rect(a + 11, -h - 13, a + 14, -h - 10, R['bois'][2]); t.rect(a + 6, -h - 7, a + 22, -h - 7, R['bois'][1])                                                   # rabot
    t.ligne(a + 27, -h - 4, a + 40, -h - 9, R['neuf'][1], 2); t.rect(a + 39, -h - 13, a + 44, -h - 6, R['fer'][4]); t.rect(a + 39, -h - 13, a + 44, -h - 13, R['fer'][5])                                              # marteau
    for i in range(9): x = a + 5 + int(alea(i, 1) * 40); t.pt(x, -h - 2 - int(alea(i, 2) * 3), R['neuf'][5]); t.pt(x + 1, -h - 2 - int(alea(i, 2) * 3), R['lin'][5])
    return t.contour()


def meule():
    t = toile(40, 40)
    for x in (-13, 9): t.ligne(x, 0, x + (3 if x < 0 else 0), -18, R['bois'][3], 3)
    t.rect(-14, -7, 13, -5, R['bois'][2]); t.rect(-14, -7, 13, -7, R['bois'][4])
    m = ell(t, 0, -20, 11, 11); d = np.hypot(t.X, t.Y + 20); t.peindre(m, tons('pierre', .66 - t.X * .02 - (np.mod(d, 4) < 1) * .12)); t.peindre(m & (d > 9.6), R['pierre'][5]); t.rect(-1, -21, 1, -19, R['fer'][1])
    t.rect(-14, -16, 13, -14, R['bois'][4]); t.rect(-14, -14, 13, -14, R['bois'][1]); t.ligne(13, -16, 17, -22, R['fer'][3], 2); t.rect(16, -24, 18, -21, R['bois'][4]); return t.contour()


def tas_buches(n=5, rangs=4):
    t = toile(n * 9 + 4, rangs * 8 + 6); a = -n * 9 // 2
    for j in range(rangs):
        for i in range(n - (j % 2)):
            x, y = a + 4 + i * 9 + (j % 2) * 4, -4 - j * 7; t.peindre(ell(t, x, y, 4.9, 4.4), R['bois'][2]); t.peindre(ell(t, x, y, 3.7, 3.3), R['neuf'][3 + (i * 5 + j) % 2]); t.peindre(ell(t, x, y, 1.9, 1.6), R['neuf'][2]); t.pt(x, y, R['neuf'][1]); t.pt(x - 2, y - 2, R['neuf'][5])
    return t.contour()


def tonneau_int(r='bois', pomme=False):
    t = toile(26, 36); m = (t.Y <= 0) & (t.Y >= -24) & (np.abs(t.X) <= 9.5 + 2 * np.sin(np.clip(-t.Y / 24, 0, 1) * np.pi)); u = np.mod(t.X, 5)
    t.peindre(m, tons(r, .58 - t.X * .03 - (u == 4) * .2)); 
    for y in (-20, -6): t.peindre(m & (t.Y >= y) & (t.Y <= y + 2), tons('fer', .62 - t.X * .04))
    t.peindre(ell(t, 0, -24, 10, 4.4), R[r][5]); t.peindre(ell(t, 0, -24, 8.4, 3.2), R[r][2] if not pomme else R['rougeet'][3])
    if pomme:
        for i, (x, y) in enumerate(((-5, -25), (0, -24), (5, -25), (-2, -27), (3, -27))): t.peindre(ell(t, x, y, 3, 2.8), FLEURS[0] if i % 3 else R['mousse'][4]); t.pt(x - 1, y - 1, R['lin'][5])
    return t.contour()


def sac(g=0, c='lin'):
    t = toile(26, 32); m = ell(t, 0, -10, 10, 10.5) & (t.Y <= 0) | t.boite(-9, -8, 9, 0) & (np.abs(t.X) < 9.5 + t.Y * .02); t.peindre(m, tons(c, .60 - t.X * .028 + (alea(t.X // 2, t.Y // 3, g) - .5) * .12)); t.rect(-4, -23, 3, -19, R[c][4]); t.rect(-4, -19, 3, -18, R['laiton'][1]); t.ligne(-3, -16, -6, -6, R[c][2]); t.ligne(4, -15, 5, -8, R[c][1]); return t.contour()


def seau():
    t = toile(20, 24); m = (t.Y <= 0) & (t.Y >= -12) & (np.abs(t.X) <= 6.5 - t.Y * .12); t.peindre(m, tons('bois', .6 - t.X * .04 - (np.mod(t.X, 4) == 3) * .2)); t.peindre(m & ((t.Y == -3) | (t.Y == -9)), R['fer'][4]); t.peindre(ell(t, 0, -12, 8, 3), R['bois'][5]); t.peindre(ell(t, 0, -12, 6.4, 2.1), R['eau'][3]); t.ligne(-7, -12, 0, -19, R['fer'][3]); t.ligne(7, -12, 0, -19, R['fer'][3]); return t.contour()


def bottes():
    t = toile(22, 18)
    for x in (-8, 1): t.rect(x, -11, x + 4, -1, R['bois'][3]); t.rect(x, -11, x, -1, R['bois'][4]); t.rect(x, -12, x + 4, -11, R['bois'][5]); t.rect(x + 1, -3, x + 7, 0, R['bois'][2]); t.rect(x, 0, x + 7, 0, R['bois'][0])
    return t.contour()


def balai():
    t = toile(16, 50); t.ligne(4, -44, 0, -14, R['neuf'][2], 2); m = t.poly([(-1, -15), (2, -15), (5, 0), (-6, 0)]); t.peindre(m, tons('laiton', .6 - (np.mod(t.X, 3) == 0) * .25)); t.rect(-2, -13, 3, -12, R['rougeet'][3]); return t.contour()


def plante(g=0, h=26, pot='cuivre'):
    t = toile(34, h + 20); t.peindre((t.Y <= 0) & (t.Y >= -11) & (np.abs(t.X) <= 6 - t.Y * .2), tons(pot, .55 - t.X * .04)); t.rect(-9, -13, 9, -11, R[pot][4]); t.rect(-9, -11, 9, -11, R[pot][1])
    for i in range(15):
        a = -math.pi / 2 + (alea(i, g) - .5) * 2.4; l = h * (.45 + .55 * alea(i, g + 1)); x, y = math.cos(a) * l * .62, -14 + math.sin(a) * l
        t.ligne(0, -13, x, y, R['lierre'][2]); t.peindre(ell(t, x, y, 3.6, 2.6), R['hetre'][2 + i % 3]); t.pt(round(x) - 1, round(y) - 1, R['hetre'][5])
    return t.contour()


# ---------------- animaux ----------------
def chien_couche():
    t = toile(48, 24); C = rampe('5a3826 7d5236 a06f48 bd8b5c d6ab7a ecd0a4')
    t.peindre(ell(t, -3, -8, 16, 8.4) & (t.Y <= 0), tons(C, .62 - (t.Y + 8) * .035 - t.X * .008 + (alea(t.X // 2, t.Y, 3) - .5) * .12)); t.peindre(ell(t, -10, -6, 8, 6) & (t.Y <= 0), tons(C, .60 - (t.Y + 6) * .05)); t.ligne(-17, -3, -20, -8, C[3], 3)
    t.rect(6, -3, 19, 0, C[4]); t.rect(6, 0, 19, 0, C[1]); m = ell(t, 14, -9, 7.6, 6); t.peindre(m, tons(C, .74 - (t.Y + 9) * .04)); t.rect(18, -8, 23, -4, C[5]); t.rect(22, -8, 24, -7, ENCRE)
    t.peindre(ell(t, 9, -9, 3.2, 5.6), C[1]); t.rect(14, -9, 17, -9, ENCRE); return t.contour()


def lievre_panier():
    """Bête en convalescence : un levreau pansé dans un panier garni de paille."""
    t = toile(38, 32); C = rampe('5c4638 7c6250 9c8069 b99f86 d5bfa6 efe0cc')
    m = (t.Y <= 0) & (t.Y >= -9) & (np.abs(t.X) <= 15 - np.clip(t.Y + 3, 0, 3)); t.peindre(ell(t, 0, -10, 16, 5), R['laiton'][4])
    t.peindre(ell(t, -1, -12, 9, 6), tons(C, .62 - (t.Y + 12) * .05)); t.peindre(ell(t, 7, -16, 5, 4.4), C[3]); t.ligne(5, -19, 1, -26, C[2], 3); t.ligne(8, -19, 7, -27, C[3], 3); t.ligne(7, -20, 6, -25, R['rosee'][3]); t.rect(8, -17, 9, -16, ENCRE); t.pt(12, -15, R['rosee'][2]); t.rect(-5, -17, -1, -8, R['lin'][5]); t.rect(-5, -14, -1, -14, R['lin'][2]); t.rect(-5, -11, -1, -11, R['lin'][2])
    t.peindre(m, tons('bois', .6 + np.where((t.X // 3 + t.Y // 2) % 2 == 0, .15, -.1) - t.X * .012)); t.rect(-15, -10, 15, -9, R['laiton'][4])
    for i in range(9): x = -13 + i * 3; t.ligne(x, -9, x + (i % 3) - 1, -12 + i % 2, R['laiton'][5])
    return t.contour()


def chat_roule():
    t = toile(26, 16); C = rampe('2b2430 3b3340 52485a 6e6376 908494 b7acb8'); t.peindre(ell(t, 0, -5, 10, 5.6), tons(C, .5 - (t.Y + 5) * .06)); t.ligne(-9, -4, -2, 0, C[3], 2); t.peindre(ell(t, 6, -6, 4.4, 3.8), C[3]); t.pt(3, -10, C[3]); t.pt(9, -10, C[3]); t.rect(3, -9, 4, -9, C[3]); t.rect(8, -9, 9, -9, C[3]); t.rect(5, -6, 6, -6, ENCRE); t.rect(8, -6, 9, -6, ENCRE); return t.contour()


# ---------------- tapis (posés au sol) ----------------
def tapis_ovale(rx, ry, c1='drapvert', c2='lin', c3='rougeet'):
    t = Toile(rx * 2 + 6, ry * 2 + 6, rx + 3, ry + 3); d = np.sqrt((t.X / rx) ** 2 + (t.Y / ry) ** 2); m = d < 1; k = np.floor(d * rx / 5).astype(int); br = np.mod(np.floor(np.arctan2(t.Y * rx / ry, t.X) * (6 + k * 5)).astype(int), 2)
    for i, c in enumerate((c1, c2, c3)): t.peindre(m & (k % 3 == i), tons(c, .52 + br * .13))
    t.contour(tuple(int(v) for v in R[c1][0])); return t


def tapis_long(w, h, c='rougeet', bord='lin', franges=True):
    t = Toile(w + 14, h + 6, w // 2 + 7, h // 2 + 3); a, b, y0, y1 = -w // 2, w // 2, -h // 2, h // 2; m = t.boite(a, y0, b, y1); q = np.minimum(np.minimum(t.X - a, b - t.X), np.minimum(t.Y - y0, y1 - t.Y))
    t.peindre(m, tons(c, .46 + (np.mod(t.X + t.Y, 2) == 0) * .07 + (alea(t.X // 3, t.Y // 2, 5) - .5) * .1)); t.peindre(m & ((q == 3) | (q == 4)), R[bord][3]); t.peindre(m & (q == 6), R['laiton'][3])
    los = np.abs(np.mod(t.X - a, 22) - 11) / 1.0 + np.abs(t.Y) * 1.0; inn = m & (q > 8); t.peindre(inn & (np.abs(los - 10) < 1), R[bord][3]); t.peindre(inn & (los < 5), R['laiton'][4]); t.peindre(inn & (los < 3), R[c][1])
    if franges:
        for y in range(y0, y1 + 1, 2): t.rect(a - 4, y, a - 1, y, R[bord][4]); t.rect(b + 1, y, b + 4, y, R[bord][4])
    return t


# ---------------- choses accrochées au mur (peintes sur la toile de la scène, en coordonnées absolues) ----------------
def fenetre_int(t, x, y, w=30, h=26, rideau='drapvert', fleurs=False):
    """(x, y) = milieu du bas de la fenêtre. On voit le jardin et le ciel du matin."""
    a, b = x - w // 2, x + w // 2; t.rect(a - 3, y - h - 3, b + 3, y + 1, R['poutre'][1]); t.rect(a - 2, y - h - 2, b + 2, y, R['poutre'][4]); m = t.boite(a, y - h, b, y - 1)
    t.peindre(m, tons(rampe('9fd0dc b4dce2 cce8e6 e6f4e6'), .95 - (t.Y - y + h) / h * .3)); n = m & (t.Y > y - h * .45 + np.sin(t.X * .5) * 2.5 + alea(t.X // 2, 1, x) * 4); t.peindre(n, tons('hetre', .55 + (alea(t.X // 2, t.Y // 2, x) - .5) * .5))
    t.rect(x - 1, y - h, x, y - 1, R['poutre'][3]); t.rect(a, y - h // 2, b, y - h // 2, R['poutre'][3]); t.ligne(a + 3, y - h + 9, a + 9, y - h + 3, hexa('fffaf4'))
    t.rect(a - 5, y + 1, b + 5, y + 3, R['bois'][4]); t.rect(a - 5, y + 1, b + 5, y + 1, R['bois'][5]); t.rect(a - 5, y + 4, b + 5, y + 4, R['bois'][0])
    if rideau:
        t.rect(a - 7, y - h - 5, b + 7, y - h - 4, R['laiton'][3])
        for s, e in ((a - 5, 1), (b + 5, -1)):
            l = 9 - np.clip((t.Y - y + h) * .22, 0, 5); m = (t.Y >= y - h - 3) & (t.Y <= y - 1) & ((t.X - s) * e >= 0) & ((t.X - s) * e <= l); t.peindre(m, tons(rideau, .62 - (np.mod(t.X, 3) == 0) * .22 + .1 * e)); t.peindre(m & (np.abs(t.Y - y + 9) < 1), R['laiton'][4])
    if fleurs:
        for i, xx in enumerate((x - 9, x + 9)): t.rect(xx - 3, y - 5, xx + 3, y, R['cuivre'][3]); t.rect(xx - 3, y - 5, xx + 3, y - 5, R['cuivre'][5]); [(t.pt(xx + k, y - 6 - (k * 5 + i) % 4, R['lierre'][4]), t.pt(xx + k, y - 7 - (k * 5 + i) % 4, FLEURS[(k + i) % 5])) for k in range(-3, 4)]


def herbes(t, x0, x1, y, g=0):
    """Bouquets qui sèchent, tête en bas, pendus à une perche."""
    t.rect(x0, y, x1, y, R['bois'][4]); t.rect(x0, y + 1, x1, y + 1, R['bois'][0])
    for i, x in enumerate(range(x0 + 4, x1 - 2, 9)):
        r = ('lierre', 'mousse', 'laiton', 'pourpre', 'sapin')[(i + g) % 5]; t.rect(x, y + 1, x, y + 4, R['lin'][2]); k = (t.Y - y - 4) / 12
        m = (k >= 0) & (k <= 1) & (np.abs(t.X - x) <= 1 + 3.2 * np.clip(k, 0, 1) ** .7) & (alea(t.X, t.Y // 2, g + i) > .12); t.peindre(m, tons(r, .45 + (alea(t.X, t.Y // 2, i) - .5) * .5 + .1)); t.rect(x - 1, y + 5, x + 1, y + 5, R['rougeet'][3])


def etagere(t, x0, x1, y, g=0, quoi='pots'):
    t.rect(x0, y, x1, y + 1, R['bois'][4]); t.rect(x0, y + 2, x1, y + 2, R['bois'][0]); t.rect(x0 + 3, y + 2, x0 + 4, y + 5, R['bois'][2]); t.rect(x1 - 4, y + 2, x1 - 3, y + 5, R['bois'][2])
    if quoi == 'livres': livres_debout(t, x0 + 2, x1 - 9, y - 1, g); cruche(t, x1 - 4, y - 1, 'lin', 7); return
    for i, x in enumerate(range(x0 + 4, x1 - 2, 8)): c = R[('cuivre', 'drapbleu', 'lin', 'laiton', 'drapvert')[(i + g) % 5]]; h = 6 + (i * 3 + g) % 4; t.rect(x - 2, y - h, x + 2, y - 1, c[3]); t.rect(x - 2, y - h, x - 2, y - 1, c[5]); t.rect(x + 2, y - h, x + 2, y - 1, c[1]); t.rect(x - 1, y - h - 1, x + 1, y - h - 1, R['neuf'][4])


def hache_mur(t, x, y, h=34, grande=True):
    """Hache accrochée tête en haut ; (x, y) = bas du manche."""
    t.rect(x, y - h, x + 1, y, R['neuf'][2]); t.rect(x, y - h, x, y, R['neuf'][4]); t.rect(x - 1, y - 7, x + 2, y - 2, R['rougeet'][2]); e = 11 if grande else 7
    m = (t.X >= x - e) & (t.X <= x + 3) & (np.abs(t.Y - y + h - 5) <= 3 + np.clip((x - t.X) / e, 0, 1) * (5 if grande else 3)); t.peindre(m, tons('fer', .72 + (t.X < x - e + 2) * .26 - (t.Y - y + h - 5) * .03)); b = m & ((t.X == x - e) | (t.X == x - e + 1)); t.peindre(b, hexa('e8ecee'))


def scie_mur(t, x, y, w=34):
    m = (t.X >= x) & (t.X <= x + w) & (t.Y >= y) & (t.Y <= y + 6 - (t.X - x) * .08 + (np.mod(t.X, 3) == 0)); t.peindre(m, tons('fer', .82 - (t.Y - y) * .06)); t.rect(x - 7, y - 1, x, y + 7, R['bois'][3]); t.rect(x - 5, y + 1, x - 3, y + 5, R['crepi'][3])


def corde_mur(t, x, y):
    d = np.hypot(t.X - x, (t.Y - y) * .8); m = (d < 7.5) & (d > 3.4); t.peindre(m, tons('laiton', .66 + np.where(np.mod(t.X + t.Y, 3) == 0, -.25, 0))); t.rect(x, y - 11, x, y - 7, R['fer'][3])


def cadre(t, x, y, w=16, h=14, sujet='arbre'):
    t.rect(x, y, x + w, y + h, R['laiton'][2]); t.rect(x, y, x + w, y, R['laiton'][5]); t.rect(x + 2, y + 2, x + w - 2, y + h - 2, hexa('cfe3dc'))
    if sujet == 'arbre': t.rect(x + 2, y + h - 5, x + w - 2, y + h - 2, R['mousse'][3]); t.rect(x + w // 2, y + 6, x + w // 2, y + h - 4, R['bois'][2]); t.peindre(ell(t, x + w / 2, y + 5.5, 4, 3.2), R['hetre'][3])
    else:                                                  # deux amies dessinées : une brune à couettes, une grande à la cape verte
        t.rect(x + 2, y + h - 4, x + w - 2, y + h - 2, R['mousse'][4])
        for xx, c, hh, q in ((x + 5, R['drapvert'][3], 5, ENCRE), (x + 10, R['drapvert'][1], 7, R['bois'][2])): t.rect(xx, y + h - 2 - hh, xx + 2, y + h - 3, c); t.rect(xx, y + h - 5 - hh, xx + 2, y + h - 3 - hh, hexa('eec39a')); t.rect(xx - 1, y + h - 6 - hh, xx + 3, y + h - 6 - hh, q); t.pt(xx - 1, y + h - 5 - hh, q)
