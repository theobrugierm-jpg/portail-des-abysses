# Style « montagne » (Roc-aux-Cerfs, Monts du Levant), inspiré de la Savoie : chalets à base de pierre et étage de mélèze,
# toits de lauzes, balcons chargés de bûches, mazots, falaise, cascade, sommets enneigés. Saison : automne, fin d'après-midi.
# Même principe que batiments_foret.py : chaque fonction renvoie une Toile dont l'origine est le pied de la façade.
from batiments_foret import *
from vie import *

R.update({
    'lauze':    rampe('34333f 4b4c59 676873 85858c a5a2a1 c9c2b7'),
    'tavaillon': rampe('38272b 543c38 755748 94755a b39573 d0b791'),        # bardeaux de mélèze grisés par le temps
    'madrier':  rampe('2c181b 482822 683c2b 885434 a87146 ca9a66'),
    'granit':   rampe('3c3a48 565462 74717a 938e90 b4ada8 d6cdc0'),
    'neige':    rampe('7f86ae a2abc8 c4cbdc e0e2e8 f4f1ec fffcf4'),
    'meleze':   rampe('6a3c1e 95591f c27c26 e0a035 f2c456 fbe48e'),
    'sorbier':  rampe('561c22 822a28 b03f2c d46038 ea8a4a f7b870'),
    'epicea':   rampe('14272f 1c3a3a 2a5046 3e6a54 5a8764 86a87c'),
    'alpage':   rampe('4a4a2c 66652f 868038 a59c48 c3b75e dcd183'),
    'sentier':  rampe('5f4238 7d5a46 9a7657 b6926c cfae86 e4caa4'),
    'cascade':  rampe('2f6a8c 4b92ae 78bccb a9dce0 d8f3ee ffffff'),
})
R['blanc'] = R['meleze']; R['mousse'] = rampe('4a4a2c 66652f 868038 a59c48 b8a850 cdbf6c')      # sur les toits : aiguilles de mélèze et lichen
OMBRE = (44, 32, 78)


# ---------------- roche et sommets ----------------
def facettes(X, Y, cx, cy, g=0):
    """Roche taillée : cases irrégulières de cx × cy pixels. Renvoie (clarté 0..1, proximité d'une fissure)."""
    a, b = np.floor_divide(X, cx).astype(int), np.floor_divide(Y, cy).astype(int); d1 = np.full(X.shape, 1e9); d2 = d1.copy(); v = np.zeros(X.shape)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            p, q = (a + i + alea(a + i, b + j, g)) * cx, (b + j + alea(a + i, b + j, g + 1)) * cy
            dx, dy = (X - p) / cx, (Y - q) / cy; d = np.hypot(dx, dy); w = alea(a + i, b + j, g + 2) * .5 + .30 - dx * .34 - dy * .22      # chaque facette est plus claire à gauche et en haut
            m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); v = np.where(m, w, v); d1 = np.where(m, d, d1)
    return v, d2 - d1


def roche(X, Y, g=0, grand=(26, 34), petit=(9, 11)):
    """Texture de rocher : grandes faces, petites cassures, strates horizontales."""
    v, f = facettes(X, Y, *grand, g); w, e = facettes(X, Y, *petit, g + 9)
    st = np.mod(Y + 5 * np.sin(X / 31.) + 3 * np.sin(X / 11.), 23)
    return .20 + v * .52 + (w - .5) * .26 - (f < .07) * .20 - (e < .08) * .07 - (st < 1.5) * .10 + ((st >= 1.5) & (st < 3)) * .09 + (alea(X, Y, g) - .5) * .05


def falaise(X, Y, g=0, larg=44):
    """Haute paroi : piliers verticaux irréguliers éclairés par la gauche, fractures en biais, corniches."""
    U = X + 2.5 * np.sin(Y / 21. + X / 60.) + 1.5 * np.sin(Y / 7.) + Y * .16; k = np.floor(U / larg); dec = (alea(k, 1, g) - .5) * larg * .7; w0 = np.where(U < k * larg + dec, k - 1, k); a, b = w0 * larg + (alea(w0, 1, g) - .5) * larg * .7, (w0 + 1) * larg + (alea(w0 + 1, 1, g) - .5) * larg * .7
    q = np.clip((U - a) / np.maximum(8, b - a), 0, 1); et = np.floor((Y + alea(w0, 2, g) * 60 + q * 8) / 37); r = np.mod((Y + alea(w0, 2, g) * 60 + q * 8) / 37, 1)
    coupe = .28 + alea(w0, et, g + 3) * .4; pil = np.where(q < coupe, .70 - q * .12, .40 - (q - coupe) * .22) + (alea(w0, et, g + 4) - .5) * .16
    v, f = facettes(U, Y * .55 + U * .25, 13, 13, g); fin = np.mod(U * 1.0 + Y * .35 + alea(w0, et, g) * 30, 17) < 1.1
    return np.clip(pil + (v - .5) * .30 - (f < .05) * .10 - (q < .035) * .24 + (r < .06) * .16 - (r > .93) * .16 - fin * (v < .5) * .10 + (alea(X, Y, g) - .5) * .05, .04, .97)


def sommets(w, h, pics, g=0, brume=0.0, ciel=(236, 206, 190), neige=.45, roc='granit'):
    """Chaîne de montagnes sur une toile w × h (origine en haut à gauche). pics = [(x, y du sommet, demi-largeur)].
    brume 0..1 : plus c'est loin, plus la couleur glisse vers le ciel. neige = part du pic couverte."""
    t = Toile(w, h, 0, 0); X, Y = t.X.astype(float), t.Y.astype(float); haut = np.full((h, w), 1e9); val = np.zeros((h, w)); fr = np.zeros((h, w))
    for k, (cx, y0, l) in enumerate(pics):
        rr = np.random.default_rng(g * 31 + k); H = h - y0; n = np.arange(h + 1)
        zig = np.interp(n, np.arange(0, h + 12, 9), rr.uniform(-1, 1, len(np.arange(0, h + 12, 9)))) * l * .16; ar = cx + (zig * np.clip((n - y0) / 24, 0, 1))[np.clip(t.Y, 0, h)]      # arête sinueuse
        d = np.abs(X - cx) / l; crete = np.interp(np.arange(-l * 2 - 4, l * 2 + 5), np.arange(-l * 2 - 4, l * 2 + 16, 7), rr.uniform(-1, 1, len(np.arange(-l * 2 - 4, l * 2 + 16, 7))))
        prof = y0 + d ** .86 * H * .92 + crete[np.clip((X - cx + l * 2 + 4).astype(int), 0, len(crete) - 1)] * np.clip(d * 3, 0, 1) * H * .055
        m = (Y >= prof) & (d < 2); 
        f = (Y - y0) / H; cot = np.mod((X - ar) * np.where(X < ar, 1, -1) + (Y - y0) * .75 + zig[np.clip(t.Y, 0, h)] * .8, max(9, l * .26)) / max(9, l * .26)
        v = np.where(X < ar, .70, .30) + np.where(X < ar, cot - .5, .5 - cot) * .26 + (alea(t.X // 3, t.Y // 2, g + k) - .5) * .08
        val = np.where(m, v, val); fr = np.where(m, f + (cot - .5) * .22 + (alea(t.X // 4, t.Y // 3, g + 5) - .5) * .12, fr); haut = np.where(m, prof, haut)
    m = haut < 1e8; t.peindre(m, tons(roc, np.clip(val * .82 + .04, 0, .99))); n = m & (fr < neige); t.peindre(n, tons('neige', np.clip(val * 1.05 + .12, 0, .99)))
    b = np.clip(brume + np.clip((Y / h - .45), 0, 1) * .5, 0, .95); b = np.floor(b * 9) / 9; c = t.a[..., :3].astype(float); t.a[..., :3] = np.where(m[..., None], c * (1 - b[..., None]) + np.array(ciel) * b[..., None], c).astype(np.uint8)
    return t


def ecume(t, m, X, Y, g=0, force=.5):
    """Eau qui tombe : filets verticaux clairs et sombres, qui descendent d'une image à l'autre."""
    f = alea(X, glisse(Y, 13, 14, alea(X, 1, g) * 3), g) * .55 + alea(X // 3, glisse(Y, 26, 6, alea(X // 3, 2, g) * 2), g + 1) * .45
    t.peindre(m, tons('cascade', np.clip(.38 + force * f * 1.15, 0, .99)))


# ---------------- arbres ----------------
def conifere(h=40, g=0, ramp='meleze', clair=1.0):
    """Mélèze doré (léger, on voit le jour entre les étages) ou épicéa sombre (dense)."""
    t = Toile(h, h + 14, h // 2, h + 8); t.rect(-1, -h + 6, 0, 0, R['madrier'][2]); t.rect(-1, -6, 1, 0, R['madrier'][1])
    leger = ramp == 'meleze'; et = max(5, h // (6 if leger else 7)); w = h * (.25 if leger else .29)
    for i in range(et):
        ht = h / et * (1.25 if leger else 1.6); bas = -5 - i * h / et * .94; l = w * (1 - i / (et + .4)) ** .85 + 1.5; dx = (alea(i, g, 3) - .5) * 2
        k = (bas + np.abs(t.X) / l * 2.2 - t.Y) / ht; m = (k >= 0) & (k <= 1) & (np.abs(t.X - dx) <= l * (1 - k * .9) + .4 - (alea(t.X // 2, i, g) > .5) * 1.6 * (k < .25))
        if leger: m &= alea(t.X // 2, t.Y // 2, g + i) > .13
        t.peindre(m, tons(ramp, np.clip(.56 - t.X / l * .24 + k * .12 - (k < .2) * .30 + (alea(t.X, t.Y // 2, g) - .5) * .24, 0, .99)))
    return t.contour(tuple(int(v * .55) for v in R[ramp][0]))


def rocher_m(w=16, g=0):
    t = Toile(w * 2 + 8, w + 16, None, w + 9); rr = random.Random(g); p = [(-w * .5, 0), (-w * .47, -w * .32), (-w * .2, -w * rr.uniform(.45, .66)), (w * .14, -w * rr.uniform(.4, .62)), (w * .44, -w * .24), (w * .5, 0)]
    m = t.poly(p); v, f = facettes(t.X + 100 + g * 31, t.Y + 100, 9, 8, g); t.peindre(m, tons('granit', np.clip(.40 + v * .5 - t.X / w * .28 - (f < .1) * .12, 0, .99)))
    t.peindre(m & (t.Y > -3) & (alea(t.X // 2, t.Y, g) > .5), tons('alpage', .3)); return t.contour(hexa('2c2836'))


# ---------------- chalets ----------------
def bordure_bois(t, x0, x1, y, h=6, fleurs=True, buches_=0, g=0):
    """Balcon savoyard : plancher en y, palines découpées, géraniums, bûches rangées sous l'avant-toit (buches_ = largeur)."""
    M = R['madrier']
    if buches_:                                           # bûches empilées contre la façade, à gauche ou à droite
        a, b = (x0 + 1, x0 + abs(buches_)) if buches_ > 0 else (x1 - abs(buches_), x1 - 1); m = t.boite(a, y - h - 5, b, y - 1); u, v = np.mod(t.X - a, 3), np.mod(t.Y - y, 3)
        t.peindre(m, tons('neuf', .60 + (alea((t.X - a) // 3, (t.Y - y) // 3, g) - .5) * .4 - ((u == 2) | (v == 2)) * .45))
    t.rect(x0, y - h, x1, y - 1, M[3]); m = t.boite(x0, y - h, x1, y - 1); t.peindre(m & (np.mod(t.X - x0, 4) == 3), M[1]); t.peindre(m & (np.mod(t.X - x0, 4) == 1) & (t.Y == y - h // 2 - 1), M[0]); t.peindre(m & (np.mod(t.X - x0, 4) == 0), M[4])
    t.rect(x0 - 1, y - h - 1, x1 + 1, y - h - 1, M[5]); t.rect(x0 - 1, y, x1 + 1, y + 1, M[4]); t.rect(x0 - 1, y + 2, x1 + 1, y + 2, M[0]); t.ombrer(t.boite(x0, y + 3, x1, y + 6), .42, OMBRE)
    if fleurs:
        for x in range(x0 + 1, x1):
            if (x - x0) % 13 < 9:
                t.pt(x, y - h - 2, R['epicea'][3 + (x % 2)]); t.pt(x, y - h - 1, R['epicea'][2])
                if alea(x, g, 7) > .38: t.pt(x, y - h - 2 - (alea(x, g, 8) > .5), FLEURS[0] if alea(x // 13, g) > .35 else FLEURS[3])


def bourne(t, x, y, h=11, w=8):
    """Cheminée large, coiffée d'une dalle de pierre."""
    mur_pierre(t, t.boite(x, y - h, x + w - 1, y), x + 60); t.ombrer(t.boite(x + w - 2, y - h, x + w - 1, y), .35, OMBRE); t.rect(x + 1, y - h - 2, x + 2, y - h - 1, R['granit'][1]); t.rect(x + w - 3, y - h - 2, x + w - 2, y - h - 1, R['granit'][1])
    t.rect(x - 2, y - h - 4, x + w + 1, y - h - 3, R['lauze'][4]); t.rect(x - 2, y - h - 3, x + w + 1, y - h - 3, R['lauze'][1]); t.fumees.append((x + w // 2, y - h - 5, 2))


def bois_cerf(t, x, y, s=1.0, c=None):
    """Bois de cerf fixés à une façade ; (x, y) = base."""
    c = c or R['crepi'][5]
    for d in (-1, 1):
        P = [(0, 0), (3, -4), (5, -9)]
        for (a, b), (e, f) in zip(P, P[1:]): t.ligne(x + d * a * s, y + b * s, x + d * e * s, y + f * s, c)
        for a, b, e, f in ((2, -3, 6, -3), (4, -6, 8, -7)): t.ligne(x + d * a * s, y + b * s, x + d * e * s, y + f * s, c)


def chalet(w=50, h=14, ph=17, pente=18, prof=26, toit='lauze', volet='vert', base='pierre', balcon=True, buches_=10, chem=1, allumee=True, g=0, deb=8, porte_=None, etage2=False, cerf=False, garnir=None):
    """Chalet à pignon : rez-de-chaussée de pierre, étage de madriers, grand toit débordant. garnir(t, x0, x1) ajoute l'enseigne et les objets."""
    H = h + ph; t = Toile(w + 60, H + pente + prof + 50, None, H + pente + prof + 34); x0, x1 = -w // 2, w // 2
    mur(t, x0, x1, -h, 0, base, g); 
    if base != 'pierre': soubassement(t, x0, x1, 5, g)
    mur_planches(t, t.boite(x0 - 1, -H, x1 + 1, -h), g + 1, 'madrier'); t.ombrer(t.boite(x1 - w // 7, -H, x1 + 1, -h), .2, OMBRE)
    for x in (x0 - 1, x1): t.rect(x, -H, x + 1, -h, R['madrier'][4 if x < 0 else 1])
    toit_pignon(t, x0, x1, -H, pente, prof, toit, g, .10, deb); mur_planches(t, (t.Y <= -H) & (t.Y >= -H - (pente - 3) * (1 - np.abs(t.X) / (w / 2 + deb))) & (np.abs(t.X) <= w / 2), g + 4, 'madrier', False)
    t.rect(x0, -H, x1, -H, R['madrier'][4]); c = (t.Y <= -H + 6) & (t.Y > -H - (pente - 3) * (1 - np.abs(t.X) / (w / 2 + deb))) & (t.Y < -H - (pente - 3) * (1 - np.abs(t.X) / (w / 2 + deb)) + 5) & (np.abs(t.X) <= w / 2); t.ombrer(c, .42, OMBRE)
    for d in (-1, 1): t.ligne(d * (w // 2 - 1), -H + 5, d * (w // 2 + deb - 3), -H + 1, R['madrier'][4 if d < 0 else 2], 2)      # jambes de force sous l'avant-toit
    fenetre(t, -2, -H - pente // 2, 5, 5, None, False, not allumee); 
    n = max(2, w // 18)
    for i in range(n):
        fx = round(x0 + (i + .5) * w / n) - 3; fenetre(t, fx, -H + 3, 6, 7, volet if w / n > 16 else None, False, not (allumee and i % 2 == g % 2))
    if balcon: bordure_bois(t, x0 - 5, x1 + 5, -h, 6, True, buches_ if g % 2 else -buches_, g)
    s = 1 if g % 2 else -1; px = porte_ if porte_ is not None else -4 + s * (w // 2 - 10)
    porte(t, px, 8, min(13, h - 1), 'madrier' if g % 3 else VOLETS[volet], True, 0, s < 0); fx = x0 + 7
    while fx < x1 - 9:
        if fx + 10 < px - 2 or fx - 4 > px + 14: fenetre(t, fx, -h + 4, 6, 5, None, False, not allumee); fx += 15
        else: fx += 3
    if cerf: bois_cerf(t, 0, -H - pente * .62)
    if chem: bourne(t, (w // 5) if chem > 0 else -w // 3, -H - pente - prof // 2 + 9)
    if garnir: garnir(t, x0, x1)
    return t.contour(hexa('241620'))


def ferme(w=62, h=15, haut=26, toit='lauze', volet='rouge', g=0, etage=True, chem=(-16,), allumee=True, sol='pierre'):
    """Maison longue : faîte parallèle à la façade, étage de bois en encorbellement et galerie."""
    H = h + (16 if etage else 0); t = Toile(w + 60, H + haut + 46, None, H + haut + 32); x0, x1 = -w // 2, w // 2
    for c in chem: bourne(t, c, -H - haut + 7)
    mur(t, x0, x1, -h, 0, sol, g)
    if etage: mur_planches(t, t.boite(x0 - 2, -H, x1 + 2, -h), g, 'madrier'); t.ombrer(t.boite(x1 - w // 7, -H, x1 + 2, -h), .2, OMBRE)
    if etage:
        n = max(2, w // 19)
        for i in range(n): fenetre(t, round(x0 + (i + .5) * w / n) - 3, -H + 3, 6, 6, volet, False, not (allumee and i % 2 == 0))
    toit_long(t, x0, x1, -H, haut, toit, 0, None, 1.5, g, .10, 7)
    if etage: bordure_bois(t, x0 - 4, x1 + 4, -h, 5, True, 12 if g % 2 else -12, g)
    px = x0 + 9 if g % 2 else x1 - 18; porte(t, px, 8, 12, 'madrier', True); fx = x0 + 8
    while fx < x1 - 8:
        if fx + 11 < px - 2 or fx - 5 > px + 14: fenetre(t, fx, -h + 4, 6, 5, None, False, not allumee); fx += 17
        else: fx += 3
    return t.contour(hexa('241620'))


def mazot(g=0, w=20):
    """Petit grenier de bois posé sur des pierres plates : on y garde le grain et les habits de fête, loin du feu."""
    t = Toile(w + 34, 66, None, 52); a, b = -w // 2, w // 2
    for x in (a + 1, b - 4): t.rect(x, -4, x + 3, 0, R['madrier'][1]); t.rect(x - 1, -5, x + 4, -5, R['granit'][4])
    t.rect(a + 4, -4, b - 4, -1, hexa('2a1c22')); mur_planches(t, t.boite(a, -19, b, -6), g, 'madrier'); t.ombrer(t.boite(b - 3, -19, b, -6), .22, OMBRE)
    toit_pignon(t, a, b, -19, 9, 15, ('lauze', 'tavaillon')[g % 2], g, .12, 5); mur_planches(t, (t.Y <= -19) & (t.Y >= -19 - 7 * (1 - np.abs(t.X) / (w / 2 + 4))) & (np.abs(t.X) <= w / 2), g, 'madrier', False)
    t.rect(-3, -15, 2, -6, R['madrier'][3]); t.rect(-3, -15, -3, -6, R['madrier'][5]); t.pt(1, -10, R['or'][4]); t.rect(-5, -5, 4, -4, R['madrier'][4]); return t.contour(hexa('241620'))


# ---------------- lieux repérables ----------------
def enseigne_m(t, x, y, motif):
    """Panneau pendu à une potence ; (x, y) = haut du panneau."""
    t.rect(x - 7, y - 2, x + 5, y - 2, R['poutre'][1]); t.rect(x - 5, y, x + 5, y + 8, R['neuf'][3]); t.rect(x - 5, y, x + 5, y, R['neuf'][5]); t.rect(x - 5, y + 8, x + 5, y + 8, R['neuf'][0])
    if motif == 'chope': t.rect(x - 2, y + 2, x + 1, y + 6, R['or'][3]); t.rect(x - 2, y + 2, x + 1, y + 2, hexa('fffaf4')); t.rect(x + 2, y + 3, x + 2, y + 5, R['or'][1])
    elif motif == 'arc': [t.pt(x + a, y + b, ENCRE) for a, b in ((-2, 1), (-1, 2), (0, 3), (0, 4), (0, 5), (-1, 6), (-2, 7))]; t.rect(x - 2, y + 1, x - 2, y + 7, hexa('fffaf4')); t.rect(x - 4, y + 4, x + 3, y + 4, R['sorbier'][1])
    elif motif == 'fromage': t.rect(x - 3, y + 3, x + 3, y + 6, R['or'][4]); t.rect(x - 3, y + 6, x + 3, y + 6, R['or'][2]); t.pt(x - 1, y + 4, R['or'][1]); t.pt(x + 2, y + 5, R['or'][1])


def banniere_v(t, x, y, h=17, w=7):
    """Vieille bannière de la Montagne : bleu passé, sommet blanc, bas effiloché."""
    t.rect(x - 1, y - 1, x + w, y - 1, R['madrier'][4]); m = t.boite(x, y, x + w - 1, y + h) & (t.Y <= y + h - (alea(t.X, 3, x) * 5).astype(int)); t.peindre(m, tons(rampe('2a3450 3c4a6c 56678a 7888a4'), .62 - np.mod(t.X - x, 4) * .12 + (alea(t.X, t.Y, 3) - .5) * .1))
    for i in range(3): t.rect(x + w // 2 - i, y + 5 + i, x + w // 2 + i, y + 5 + i, hexa('e6e2d8'))


def maison_lisa():
    """Un peu à l'écart, tout près de la cascade : volets verts, bois de cerf au pignon, peaux et cible dehors."""
    t0 = chalet(48, 14, 17, 19, 26, 'lauze', 'vert', 'pierre', True, 12, 1, True, 1, 8, None, False, True)
    t = Toile(150, 130, 70, 104); a = ferme(34, 13, 17, 'tavaillon', 'vert', 2, False, (), True); t.coller(a, 34, -3); t.coller(t0, 0, 0)
    for i in range(3): t.ligne(48 + i * 3, -1, 45 + i * 3, -17, R['neuf'][3])                       # branches d'if qui sèchent
    return t


def auberge_m():
    """La plus grande bâtisse : deux pignons, fenêtres allumées, terrasse."""
    a = ferme(98, 17, 30, 'lauze', 'rouge', 4, True, (-38, 30)); b = chalet(44, 17, 17, 20, 24, 'lauze', 'rouge', 'crepi', True, 0, 0, True, 2, 7, -4)
    t = Toile(180, 150, None, 124); t.coller(a, 0, -4); t.coller(b, 0, 3); enseigne_m(t, 34, -16, 'chope')
    m = ((t.X + 30) / 5.) ** 2 + ((t.Y + 13) / 6.) ** 2 < 1; t.peindre(m, R['sorbier'][2]); t.peindre(m & (np.abs(t.X + 30) < 1), hexa('e6e2d8')); t.pt(-30, -13, R['or'][4])                                          # bouclier de la guerre
    return t


def maison_chasseurs():
    def g(t, x0, x1):
        bois_cerf(t, 0, -48, 1.5); banniere_v(t, x0 + 4, -13, 11, 7); banniere_v(t, x1 - 12, -13, 11, 7)
    t0 = chalet(74, 18, 19, 24, 30, 'lauze', 'bois', 'pierre', True, 14, -1, True, 1, 9, -5, garnir=g); t = Toile(170, 150, None, 124); t.coller(t0, 0, 0)
    x = 48                                                                                                     # chevalet où sèche une peau
    t.rect(x, -18, x + 1, 0, R['madrier'][3]); t.rect(x + 15, -18, x + 16, 0, R['madrier'][2]); t.rect(x - 1, -19, x + 17, -18, R['madrier'][4]); m = t.boite(x + 3, -17, x + 13, -4) & (alea(t.X // 2, t.Y // 2, 3) > .06); t.peindre(m, tons('tavaillon', .7 - np.abs(t.X - x - 8) * .06)); return t


def facteur_arcs():
    t0 = chalet(52, 15, 17, 18, 24, 'tavaillon', 'jaune', 'crepi', True, 0, 1, True, 2, 8); t = Toile(160, 124, None, 98)
    x0, x1 = 26, 60; m = t.boite(x0, -15, x1, 0); t.peindre(m, tons(rampe('2a1a20 3c2628 553830'), .2 + (t.Y + 15) / 15 * .7))                                              # atelier ouvert
    for i in range(5): t.ligne(x0 + 5 + i * 3, -2, x0 + 6 + i * 3, -13, R['neuf'][3 + i % 2])
    t.rect(x0 + 20, -6, x1 - 3, -5, R['neuf'][4]); t.rect(x0 + 21, -4, x0 + 22, 0, R['bois'][2]); t.rect(x1 - 5, -4, x1 - 4, 0, R['bois'][2]); t.lueurs.append((x0 + 24, -9, .9)); t.rect(x1 - 1, -16, x1 + 1, 0, R['madrier'][3])
    m = t.poly([(x0 - 3, -14), (x0 - 3, -26), (x1 + 2, -26), (x1 + 6, -14)]); couvrir(t, m, 'tavaillon', t.X + 90, t.Y + 30, .06, 6, .1); t.rect(x0 - 3, -14, x1 + 6, -13, R['tavaillon'][0]); t.coller(t0, 0, 0); enseigne_m(t, -31, -15, 'arc'); return t.contour(hexa('241620'))


def fromagerie():
    """Cave creusée sous la terrasse : voûte de pierre, grande porte, bidons et meules."""
    t = Toile(130, 100, None, 82); x0, x1 = -36, 36; mur_pierre(t, t.boite(x0, -24, x1, 0), 5, .06); t.ombrer(t.boite(x1 - 10, -24, x1, 0), .2, OMBRE); bourne(t, 20, -40, 9)
    toit_long(t, x0, x1, -24, 24, 'lauze', 0, None, 1, 8, .16, 7)
    k = ((t.X + 6) / 13.) ** 2 + ((t.Y + 6) / 15.) ** 2; m = (k < 1.45) & (t.Y <= 0) & (t.Y > -24); t.peindre(m, tons('granit', .75 + (alea(np.floor(np.arctan2(t.Y + 6, t.X + 6) * 4), 1, 3) - .5) * .3)); m = (k < 1) & (t.Y <= 0); t.peindre(m, tons(rampe('1c1420 2e2024 4a3428 7a5228'), .15 + (t.Y + 20) / 20 * .75)); t.lueurs.append((-6, -7, 1.1))
    for i in range(3): t.rect(-14, -4 - i * 5, 2, -3 - i * 5, R['bois'][2]); [t.rect(-13 + j * 5, -7 - i * 5, -10 + j * 5, -5 - i * 5, R['or'][4 - (i + j) % 2]) for j in range(3)]
    fenetre(t, 18, -14, 6, 6, None, False, False); enseigne_m(t, 13, -20, 'fromage')
    for x in (-32, -26, 29): t.rect(x, -7, x + 4, 0, R['ardoise'][4]); t.rect(x + 1, -9, x + 3, -8, R['ardoise'][5]); t.rect(x + 4, -7, x + 4, 0, R['ardoise'][2])
    return t.contour(hexa('241620'))


def bergerie():
    """Longue bâtisse basse, murs épais, porte assez large pour tout le troupeau."""
    t = Toile(170, 100, None, 80); x0, x1 = -50, 50; mur_pierre(t, t.boite(x0, -17, x1, 0), 9, .02); t.ombrer(t.boite(x1 - 12, -17, x1, 0), .2, OMBRE); toit_long(t, x0, x1, -17, 32, 'lauze', 0, None, 2.5, 6, .2, 8)
    m = t.boite(-16, -14, 14, 0); t.peindre(m, tons(rampe('22161c 36242a 50362c'), .15 + (t.Y + 14) / 14 * .8)); t.peindre(m & (t.Y > -3 - alea(t.X // 2, 1, 2) * 3), tons('or', .5 + alea(t.X, t.Y) * .4)); t.rect(-18, -16, 16, -15, R['madrier'][4]); t.rect(-18, -15, -17, 0, R['madrier'][3]); t.rect(15, -15, 16, 0, R['madrier'][2])
    for a in (-32, 16): mur_planches(t, t.boite(a, -14, a + 14, -1), a, 'madrier', False); t.ligne(a, -2, a + 14, -13, R['madrier'][5])
    for x in (-44, 38): t.rect(x, -11, x + 3, -7, ENCRE); t.rect(x - 1, -12, x + 4, -12, R['granit'][5])
    return t.contour(hexa('241620'))


def tour_guet():
    """Tour de guet, gardée depuis la guerre : fût de pierre, chambre de bois, vieille bannière."""
    t = Toile(70, 130, None, 112); mur_pierre(t, (t.Y <= 0) & (t.Y >= -52) & (np.abs(t.X) <= 11 - t.Y * -.03), 4, .04); t.ombrer((np.abs(t.X) <= 13) & (t.X > 5) & (t.Y >= -52) & (t.Y <= 0) & (t.a[..., 3] > 0), .3, OMBRE)
    porte(t, -4, 7, 12, 'madrier', True, 0, False); t.rect(-1, -32, 1, -26, ENCRE); mur_planches(t, t.boite(-14, -70, 14, -53), 3, 'madrier'); m = t.boite(-11, -67, 11, -61); t.peindre(m, hexa('2a1a22')); t.lueurs.append((0, -63, 1.4)); t.rect(-2, -65, 1, -62, LUEUR[2])
    for x in (-12, -5, 4, 11): t.rect(x, -69, x + 1, -53, R['madrier'][4])
    for d in (-1, 1): t.ligne(d * 10, -45, d * 14, -53, R['madrier'][3], 2)
    for d, lu in ((-1, .16), (1, -.14)): m = t.poly([(0, -90), (d * 19, -69), (0, -67)]); couvrir(t, m, 'lauze', t.X + 60, t.Y + 90, lu, 3)
    t.rect(-19, -69, 19, -68, R['lauze'][0]); t.rect(0, -101, 0, -90, R['madrier'][3]); o = np.round(np.sin(t.X * .55 - 2 * np.pi * P) * np.clip(t.X / 9, 0, 1)); m = (t.X >= 1) & (t.X <= 12) & (t.Y >= -101 + o) & (t.Y <= -95 + o) & (t.X < 12 - (alea(t.Y, 2, 4) * 5).astype(int)); t.peindre(m, tons(rampe('2a3450 3c4a6c 56678a 7888a4'), .7 - np.mod(t.X, 5) * .1)); banniere_v(t, -3, -50, 16, 7); return t.contour(hexa('241620'))


def bassin(w=34):
    """Bachal : auge taillée dans un tronc, l'eau arrive par une gouttière de bois."""
    t = Toile(w + 30, 48, None, 38); a, b = -w // 2, w // 2; t.rect(a, -8, b, 0, R['granit'][3]); m = t.boite(a, -8, b, 0); mur_pierre(t, m, 7, .08); t.rect(a, -12, b, -9, R['granit'][5]); t.rect(a + 2, -12, b - 2, -9, R['eau'][3]); t.peindre(t.boite(a + 2, -12, b - 2, -9) & (alea(glisse(t.X, 3, 8, t.Y * .4), t.Y, 2) > .55), R['cascade'][4])
    t.rect(-2, -26, 2, -12, R['madrier'][3]); t.rect(-2, -26, -2, -12, R['madrier'][5]); t.rect(-3, -28, 3, -27, R['madrier'][4]); t.rect(3, -21, 8, -20, R['madrier'][4]); t.rect(8, -19, 9, -10, R['cascade'][5]); t.rect(-9, -21, -3, -20, R['madrier'][4]); t.rect(-10, -19, -9, -10, R['cascade'][5]); return t.contour(hexa('241620'))


def chevre(c='f0e6d4', broute=0):
    t = Toile(22, 20, 9, 16); k = hexa(c); s = tuple(int(v * .75) for v in k)
    for x in (-5, -3, 2, 4): t.rect(x, -4, x, 0, s)
    t.rect(-6, -9, 4, -5, k); t.rect(-6, -5, 4, -5, s); t.rect(4, -12 + broute, 7, -8 + broute, k); t.pt(8, -9 + broute, s); t.pt(6, -11 + broute, ENCRE); t.ligne(4, -13 + broute, 2, -15 + broute, R['granit'][2]); t.pt(7, -7 + broute, s); t.pt(-7, -10, k); return t.contour()


def cible():
    t = Toile(26, 32, None, 26); t.ligne(-5, 0, -2, -14, R['madrier'][3]); t.ligne(6, 0, 3, -14, R['madrier'][2]); d = np.hypot(t.X, t.Y + 13)
    for r, c in ((8.4, R['chaume'][3]), (6.2, R['chaume'][5]), (4.2, R['sorbier'][2]), (1.8, R['or'][5])): t.peindre(d < r, c)
    t.ligne(1, -13, 8, -16, R['madrier'][1]); return t.contour()
