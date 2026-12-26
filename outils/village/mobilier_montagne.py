# Meubles et objets des intérieurs de montagne (Roc-aux-Cerfs), à l'échelle de mobilier.py : un personnage fait 45 à 50 px de haut.
# La classe Chalet reprend Scene (interieur_elodie.py) avec des murs de madriers, un dehors d'automne et des fenêtres sur les sommets.
# Fonctions « *_mur » : peintes sur la scène en coordonnées absolues. Les autres renvoient une Toile (origine = milieu du pied).
from interieur_elodie import *
from etals_ardance import personne, boule, cageot, fromage, grand_chien, assis, deg
from batiments_montagne import *

FEU_ = R['feu']


class Chalet(Scene):
    # ---- dehors ----
    def pre(s, arbres=(), roc=()):
        t = s.t; m = np.ones((H, W), bool); n = alea(t.X // 24, t.Y // 16, 3) * .3 + alea(t.X // 7, t.Y // 5, 4) * .3 + alea(t.X // 2, t.Y // 2, 5) * .4
        t.peindre(m, tons('alpage', .30 + n * .42)); t.peindre(alea(t.X, t.Y // 3, 8) > .965, R['alpage'][5])
        for i in range(190): x, y = int(alea(i, 1) * W), int(alea(i, 2) * H); c = R[('meleze', 'sorbier', 'meleze')[i % 3]][3 + i % 2]; t.pt(x, y, c); t.pt(x + 1, y, c)
        for i, (x, y, h, r) in enumerate(arbres): s.poser(conifere(h, 70 + i, r), x, y, -1 if y < 50 else None)
        for i, (x, y, r) in enumerate(roc): s.poser(rocher_m(r, i), x, y)

    def chemin(s, pts, l):
        a = R['chemin'], R['herbe']; R['chemin'], R['herbe'] = R['sentier'], R['alpage']; Scene.chemin(s, pts, l); R['chemin'], R['herbe'] = a

    # ---- murs ----
    def mur_face(s, x0, x1, yb, h=HM, g=0, pas=60, pierre=14, r='madrier'):
        """Mur de madriers empilés sur un pied de pierre."""
        t = s.t; y0 = yb - h; m = t.boite(x0, y0, x1, yb - 1); l = np.floor_divide(t.Y - y0, 8); v = np.mod(t.Y - y0, 8); c = np.floor_divide(t.X + (alea(l, 4, g) * 70).astype(int), 74)
        t.peindre(m, tons(r, np.clip(.66 + (alea(l, c, g) - .5) * .14 + (v < 2) * .10 - (v == 7) * .34 - (v == 6) * .10 - (alea(t.X // 9, t.Y, g + 1) > .84) * .09 - (t.Y - y0 < 7) * .14, 0, .99)))
        mur_pierre_int(t, t.boite(x0, yb - pierre, x1, yb - 1), g); t.rect(x0, yb - pierre - 1, x1, yb - pierre - 1, R['madrier'][0])
        for i in range(max(1, round((x1 - x0) / pas)) + 1):
            n = max(1, round((x1 - x0) / pas)); x = round(x0 + (x1 - x0 - 6) * i / n); bois_tex(t, t.boite(x, y0, x + 6, yb - 1), 'poutre', x, 7, True, .66); t.rect(x, y0, x, yb - 1, R['poutre'][5]); t.rect(x + 6, y0, x + 6, yb - 1, R['poutre'][0]); t.ombrer(t.boite(x + 7, y0, x + 8, yb - pierre - 2), .2)
        bois_tex(t, t.boite(x0, y0, x1, y0 + 5), 'poutre', g, 6, False, .60); t.rect(x0, y0 + 5, x1, y0 + 5, R['poutre'][0]); t.ombrer(t.boite(x0, y0 + 6, x1, y0 + 9), .22); t.ombrer(t.boite(x0, yb, x1, yb + 5), .30); t.ombrer(t.boite(x0, yb, x1, yb + 2), .22)

    def mur_bas(s, x0, x1, y, h=15, g=0):
        t = s.t; s.coupe(x0, y, x1, y + 8); mur_pierre_int(t, t.boite(x0, y + 9, x1, y + 8 + h), g); t.rect(x0, y + 9 + h, x1, y + 9 + h, ENCRE); t.ombrer(t.boite(x0 + 3, y + 10 + h, x1 + 6, y + 15 + h), .34)

    def finir(s, nom, dedans=None):
        for i, (x, y, w, h, dx) in enumerate(s.rais):      # poussière dorée dans les rayons de soleil
            p = Toile(w + 60, h + 60, 30, h + 30)
            for j in range(9): k = (L + float(alea(i, j, 3))) % 1; p.pt(round(float(alea(i, j, 4)) * w + dx * .5 + 3 * math.sin(6.2832 * k)), round(-h * (float(alea(i, j, 5)) * .6 + .5 * k)), hexa('ffe9b4')) if .1 < k < .9 else None
            s.poser(p, x, y + h, -1); s.obj[-1] = (490, *s.obj[-1][1:])
        Scene.finir(s, nom, dedans).save(f'{SORTIE}/{nom}-x1.png'); return {k: [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((d - b) / H * 100, 1)] for k, (a, b, c, d) in s.zones.items()}

    def pose(s, t, x, y, nom=None, z=None):
        """poser() qui note aussi la zone cliquable."""
        s.poser(t, x, y, z)
        if nom: ys, xs = np.nonzero(t.a[..., 3]); b = (x + int(xs.min()) - t.ox, y + int(ys.min()) - t.oy, x + int(xs.max()) - t.ox, y + int(ys.max()) - t.oy); q = s.zones.get(nom); s.zones[nom] = b if not q else (min(q[0], b[0]), min(q[1], b[1]), max(q[2], b[2]), max(q[3], b[3]))


def mur_pierre_int(t, m, g=0, clair=0.0, r='granit'):
    """Pierre de près : gros moellons irréguliers."""
    l = np.floor_divide(t.Y, 7); d = t.X + (alea(l, 0, g) * 17).astype(int); q = 11 + (alea(l, 1, g) * 6).astype(int); u, v = np.mod(d, q), np.mod(t.Y, 7)
    t.peindre(m, tons(r, np.clip(.54 + clair + (alea(l, d // q, g) - .5) * .30 + np.where((v == 0) | (u == 0), .12, 0) - np.where((v == 6) | (u == q - 1), .30, 0) + (alea(t.X, t.Y, g) - .5) * .06, 0, .99)))


def fenetre_cimes(t, x, y, w=30, h=26, rideau='rougeet', fleurs=False, g=0):
    """Fenêtre sur les sommets au soleil bas ; (x, y) = milieu du bas."""
    fenetre_int(t, x, y, w, h, rideau, fleurs); a, b = x - w // 2, x + w // 2; q = t.boite(a, y - h, b, y - 1) & ~t.boite(x - 1, y - h, x, y - 1) & (t.Y != y - h // 2)
    v = t.a[..., :3].astype(int); clair = q & ((v == np.array(hexa('9fd0dc'))).all(-1) | (v == np.array(hexa('b4dce2'))).all(-1) | (v == np.array(hexa('cce8e6'))).all(-1) | (v == np.array(hexa('e6f4e6'))).all(-1)); vert = q & (np.isin(v[..., 0] * 65536 + v[..., 1] * 256 + v[..., 2], [int(c[0]) * 65536 + int(c[1]) * 256 + int(c[2]) for c in R['hetre']]))
    t.peindre(clair, tons(rampe('8fb0c8 c4c4c8 f0d0b0 fbe0b0'), np.clip((t.Y - y + h) / h * 1.5, 0, .99))); k = np.abs(t.X - x - 5 + g * 7) * .9 + np.abs(np.sin(t.X * .9)) * 2; pic_ = (clair | vert) & (t.Y > y - h * .82 + k); t.peindre(pic_, tons('neige', np.where(t.X < x + 5 - g * 7, .82, .42))); t.peindre(pic_ & (t.Y > y - h * .45 + np.sin(t.X * 1.3) * 2), tons('granit', np.where(t.X < x + 5 - g * 7, .72, .45)))
    t.peindre((clair | vert) & (t.Y > y - h * .22 + np.sin(t.X * 1.1) * 2), tons('meleze', .55 + (alea(t.X // 2, t.Y // 2, x) - .5) * .5)); t.lueurs.append((x, y + 14, .8))


# ---------------- accroché au mur ----------------
def bois_cerf_mur(t, x, y, s=1.6):
    t.peindre(ell(t, x, y + 1, 5, 6), R['bois'][3]); t.peindre(ell(t, x - 1, y, 3.4, 4.4), R['bois'][4])
    for d in (-1, 1):
        P = [(0, 0), (6, -4), (10, -11), (10, -18)]; L = list(zip(P, P[1:])) + [((5, -3), (9, -3)), ((8, -7), (14, -10)), ((10, -13), (15, -18)), ((10, -15), (6, -20))]
        for dy, c in ((1, R['crepi'][1]), (0, R['crepi'][4])):
            for (a, b), (e, f) in L: t.ligne(x + d * a * s, y + b * s + dy, x + d * e * s, y + f * s + dy, c, 2)


def arc_mur(t, x, y, h=44, c='neuf', feuilles=False, corde=True):
    """Arc accroché debout ; (x, y) = milieu de la corde, ventre à droite."""
    yy = np.arange(-h // 2, h // 2 + 1)
    for q in yy:
        u = q / (h / 2); e = 9 * (1 - u * u) + 2 * max(0, abs(u) - .82) * -8; w = 1 if abs(u) > .5 else 2
        if corde: t.pt(x, y + q, R['lin'][4])
        for i in range(w + 1): t.pt(x + round(e) + i, y + q, R[c][4 - i if i < 2 else 1])
    t.rect(x + 8, y - 4, x + 12, y + 4, R['rougeet'][2]); t.rect(x + 8, y - 4, x + 8, y + 4, R['rougeet'][4])
    if feuilles: [t.rect(x + round(9 * (1 - (q / (h / 2)) ** 2)) + 3, y + q, x + round(9 * (1 - (q / (h / 2)) ** 2)) + 4, y + q + 1, R['mousse'][5] if q % 2 else R['lierre'][4]) for q in range(-h // 2 + 4, h // 2 - 3, 6) if abs(q) > 5]


def carquois_mur(t, x, y, c='bois', g=0):
    t.ligne(x - 2, y - 24, x + 1, y - 31, R['bois'][2]); m = t.poly([(x - 5, y - 24), (x + 5, y - 24), (x + 3, y), (x - 3, y)]); t.peindre(m, tons(c, .62 - (t.X - x) * .05)); t.rect(x - 5, y - 24, x + 5, y - 22, R['laiton'][3]); t.rect(x - 4, y - 8, x + 4, y - 7, R['laiton'][2])
    for i in range(4): t.rect(x - 4 + i * 2 + i // 2, y - 33 + (i % 2) * 2, x - 4 + i * 2 + i // 2, y - 25, R['neuf'][3]); t.rect(x - 5 + i * 2 + i // 2, y - 35 + (i % 2) * 2, x - 3 + i * 2 + i // 2, y - 30 + (i % 2) * 2, (R['lin'][5], R['rougeet'][3], R['drapvert'][4])[(i + g) % 3])


def raquettes_mur(t, x, y):
    for dx in (-7, 7):
        m = ell(t, x + dx, y - 12, 6.4, 12); n = ell(t, x + dx, y - 12, 4.6, 10); t.peindre(m, R['neuf'][3]); t.peindre(n, R['madrier'][2]); t.peindre(n & ((np.mod(t.X + t.Y, 4) == 0) | (np.mod(t.X - t.Y, 4) == 0)), R['lin'][3]); t.rect(x + dx, y - 1, x + dx + 1, y + 6, R['neuf'][2])


def peau_mur(t, x, y, w=30, h=30, c='tavaillon'):
    """Peau tendue : col en haut, quatre pattes, petite queue."""
    P = [(.10, -.50), (.12, -.36), (.38, -.46), (.48, -.36), (.27, -.18), (.24, .06), (.30, .22), (.50, .38), (.38, .47), (.16, .34), (.05, .36), (.03, .50)]; q = t.poly([(x + a * w, y + b * h) for a, b in P] + [(x - a * w, y + b * h) for a, b in P[::-1]])
    t.peindre(q, tons(c, np.clip(.66 - np.abs(t.X - x) / w * .55 + (alea(t.X // 2, t.Y // 3, 3) - .5) * .22 - (np.abs(t.X - x) < 1.2) * .16, 0, .99)))


def banniere_mur(t, x, y, w=30, h=52, usee=True):
    """La vieille bannière de la Montagne : un sommet blanc sous une étoile, le bas brûlé par la guerre."""
    C = rampe('222c46 32405f 48587c 62759a 8497b6 a8b8cc'); m = t.boite(x, y, x + w, y + h) & (t.Y <= y + h - (alea((t.X - x) // 3, 5, 2) * 12 if usee else 0) - np.abs(np.mod(t.X - x, w // 2) - w // 4) * .4)
    t.peindre(m, tons(C, np.clip(.52 + np.sin((t.X - x) * .55) * .15 + (alea(t.X // 2, t.Y // 2, 3) - .5) * .06, 0, .99))); t.rect(x - 4, y - 2, x + w + 4, y, R['laiton'][3]); t.rect(x - 4, y - 2, x + w + 4, y - 2, R['laiton'][5]); cx = x + w // 2
    q = m & (t.Y > y + 15 + np.abs(t.X - cx) * 1.25) & (t.Y < y + h * .62); t.peindre(q, np.where((t.X < cx)[..., None], np.array(hexa('f2ece0')), np.array(hexa('b4b4bc')))); [t.peindre(m & (np.abs(t.X - cx) + np.abs(t.Y - y - 9) < 4), R['laiton'][5])]
    if usee: t.peindre(m & ell(t, x + w - 8, y + h - 18, 2.6, 3.4), R['madrier'][2]); t.peindre(m & (t.Y > y + h - 13) & (alea(t.X // 2, t.Y // 2, 9) > .6), hexa('2a2230'))


def bouclier_mur(t, x, y, r=12, c='sorbier'):
    d = np.hypot(t.X - x, t.Y - y); t.peindre(d < r + 1, R['fer'][3]); t.peindre(d < r - 1, tons(c, np.clip(.52 - (t.X - x) / r * .16 + (alea(t.X // 3, t.Y // 3, 2) - .5) * .08, 0, .99))); t.peindre((d < r - 1) & (np.abs(t.X - x) < 1.6), R['lin'][4]); t.peindre(d < 3.4, R['laiton'][4]); t.pt(x - 1, y - 1, R['laiton'][5]); t.ligne(x + 3, y - 8, x + 8, y + 2, R['madrier'][0]); [t.pt(round(x + math.cos(a) * r), round(y + math.sin(a) * r), R['fer'][5]) for a in np.arange(0, 6.3, .8)]


def crochets(t, x0, x1, y, quoi):
    """Patère : quoi = liste de 'cape:<rampe>', 'gourde', 'corde', 'chapeau'."""
    t.rect(x0, y, x1, y + 2, R['bois'][4]); t.rect(x0, y + 3, x1, y + 3, R['madrier'][0]); n = len(quoi)
    for i, q in enumerate(quoi):
        x = round(x0 + (i + .5) * (x1 - x0) / n); t.rect(x, y + 1, x, y + 4, R['laiton'][4])
        if q.startswith('cape'): c = q[5:]; m = (t.Y >= y + 4) & (t.Y <= y + 32) & (np.abs(t.X - x) <= 3 + (t.Y - y - 4) * .17); t.peindre(m, tons(c, np.clip(.56 + np.sin((t.X - x) * 1.2) * .16, 0, .99))); t.rect(x - 3, y + 4, x + 3, y + 7, R[c][4])
        elif q == 'gourde': t.peindre(ell(t, x, y + 13, 5, 6), R['bois'][3]); t.peindre(ell(t, x - 1, y + 12, 2.4, 3.4), R['bois'][5]); t.rect(x - 1, y + 4, x + 1, y + 8, R['bois'][2])
        elif q == 'corde': corde_mur(t, x, y + 14)
        elif q == 'chapeau': t.peindre(ell(t, x, y + 10, 8, 3), R['bois'][2]); t.peindre(ell(t, x, y + 7, 4.6, 4.4), R['bois'][3]); t.ligne(x + 3, y + 8, x + 7, y + 1, R['rougeet'][4])


def jambons(t, x0, x1, y):
    t.rect(x0, y, x1, y + 1, R['bois'][3])
    for i, x in enumerate(range(x0 + 6, x1 - 3, 13)):
        t.rect(x, y + 1, x, y + 5, R['lin'][2])
        if i % 2: [t.peindre(ell(t, x, y + 7 + k * 4, 2.6, 2.4), R['sorbier'][1 + k % 2]) for k in range(5)]
        else: t.peindre(ell(t, x, y + 13, 5, 8), tons('sorbier', np.clip(.44 - (t.X - x) * .05, 0, .99))); t.rect(x - 1, y + 4, x + 1, y + 7, R['lin'][4])


def miroir(t):
    t.a = t.a[:, ::-1].copy(); t.ox = t.w - 1 - t.ox; t.lueurs = [(-x, y, f) for x, y, f in t.lueurs]; return t


# ---------------- meubles ----------------
def alcove(w=64, rideau='drapbleu'):
    """Lit clos de montagne : caisson de bois, rideau à moitié tiré."""
    t = toile(w + 4, 78); a, b = -w // 2, w // 2; bloc(t, a, b, 62, 8, 'bois', 'madrier', 3, 0, True, .52); t.rect(a - 2, -64, b + 2, -61, R['bois'][5]); m = t.boite(a + 6, -55, b - 6, -16); t.peindre(m, R['madrier'][0]); t.rect(a + 6, -28, b - 6, -16, R['lin'][4]); t.rect(a + 6, -22, b - 6, -16, R['rougeet'][3]); t.rect(a + 6, -22, b - 6, -22, R['rougeet'][5])
    q = t.boite(a + 9, -37, a + 23, -28); t.peindre(q, tons('lin', .95 - (t.Y + 37) * .05)); m = t.boite(b - 26, -55, b - 6, -14); t.peindre(m, tons(rideau, np.clip(.54 + np.sin(t.X * 1.1) * .2, 0, .99))); t.rect(a + 5, -57, b - 5, -56, R['laiton'][4]); t.rect(a, -15, b, -14, R['bois'][5])
    for x in (a + 8, 3): t.rect(x, -11, x + w // 2 - 11, -11, R['madrier'][1]); t.rect(x, -3, x + w // 2 - 11, -3, R['madrier'][5]); t.rect(x + w // 4 - 7, -8, x + w // 4 - 4, -7, R['laiton'][4])
    cx = -4; [t.peindre(np.abs(t.X - cx - d * 3) + np.abs(t.Y + 59) < 2.4, R['madrier'][1]) for d in (-1, 1)]; t.peindre((np.abs(t.X - cx) + np.abs(t.Y + 57) < 3.4), R['madrier'][1]); return t.contour()


def table_c(w=70, p=26, h=16, garnir=None):
    """Table simple ; garnir(t, a, b, y) pose les objets, y = bord avant du plateau."""
    t = toile(w + 6, p + h + 34); a, b = -w // 2, w // 2
    for x in (a + 4, b - 9): bois_tex(t, t.boite(x, -h, x + 5, 0), 'bois', x + 90, 6, True, .38)
    bois_tex(t, t.boite(a, -h - p, b, -h), 'neuf', 4, 8, False, .50); t.rect(a, -h - p, b, -h - p, R['neuf'][5]); t.rect(a, -h, b, -h, R['neuf'][4]); t.rect(a, -h + 1, b, -h + 4, R['neuf'][1]); t.rect(a, -h + 4, b, -h + 4, R['neuf'][0])
    if garnir: garnir(t, a, b, -h - 2)
    return t.contour()


def chope(t, x, y): t.rect(x - 3, y - 7, x + 2, y, R['bois'][3]); t.rect(x - 3, y - 7, x - 3, y, R['bois'][5]); t.rect(x + 3, y - 5, x + 4, y - 2, R['bois'][2]); t.rect(x - 3, y - 9, x + 2, y - 8, hexa('fff6e0')); t.rect(x - 3, y - 4, x + 2, y - 4, R['fer'][4])


def meule_f(t, x, y, r=8, h=6, c='or', part=False):
    """Meule de fromage posée à plat ; (x, y) = bas."""
    t.peindre((np.abs(t.X - x) <= r) & (t.Y <= y - 1) & (t.Y >= y - h) | ell(t, x, y - 1, r + .4, r * .34) & (t.Y >= y - 1), tons(c, np.clip(.50 - (t.X - x) / r * .16, 0, .99))); t.peindre(ell(t, x, y - h, r + .4, r * .38), tons(c, np.clip(.80 - (t.X - x) / r * .1 + (alea(t.X, t.Y, x) - .5) * .06, 0, .99)))
    if part: m = ell(t, x, y - h, r + .4, r * .38) & (t.X > x) & (t.Y > y - h - 1); t.peindre(m, R['lin'][5]); t.rect(x + 1, y - h, x + r - 1, y - 2, R['lin'][4]); t.pt(x + 3, y - 4, R[c][2]); t.pt(x + 5, y - h + 1, R[c][2])


def chaise(g=0):
    t = toile(20, 36); 
    for x in (-7, 5): t.rect(x, -11, x + 2, 0, R['bois'][2]); t.rect(x, -30, x + 1, -13, R['bois'][3])
    m = t.boite(-7, -30, 7, -19); t.peindre(m, R['bois'][4]); t.rect(-7, -30, 7, -30, R['bois'][5]); [t.peindre(np.abs(t.X - d * 2) + np.abs(t.Y + 25) < 2.6, R['madrier'][1]) for d in (-1, 1)]; t.pt(0, -22, R['madrier'][1]); bois_tex(t, t.boite(-8, -15, 8, -10), 'neuf', g, 4, False, .55); t.rect(-8, -10, 8, -9, R['bois'][2]); return t.contour()


def tronc_siege():
    t = toile(20, 20); t.rect(-7, -9, 6, 0, R['bois'][2]); t.rect(-7, -9, -5, 0, R['bois'][3]); t.peindre(ell(t, 0, -10, 8, 3.8), R['neuf'][4]); t.peindre(ell(t, 0, -10, 4.4, 2), R['neuf'][3]); return t.contour()


def tapis_peau(w=54, c='tavaillon'):
    t = Toile(w + 12, w + 12, None, w // 2 + 4); peau_mur(t, 0, 0, w, w * .82, c); return t.contour(tuple(int(v) for v in R[c][0]))


def lustre(r=22):
    """Lustre de bois de cerf, suspendu : à poser avec un grand z."""
    t = Toile(r * 2 + 16, 54, None, 30); t.rect(0, -28, 0, -8, R['fer'][3]); 
    for i in range(6): a = i * 1.047 + .3; x, y = round(math.cos(a) * r), round(math.sin(a) * r * .38); t.ligne(0, -6, x, y, R['crepi'][3], 2); t.ligne(x // 2, (y - 6) // 2, x // 2 + (4 if x > 0 else -4), (y - 6) // 2 - 7, R['crepi'][4]); bougie(t, x, y, 5)
    return t.contour()


def cheminee_ouverte(w=88, h=66):
    """Grande cheminée savoyarde : foyer surélevé sous une hotte de bois, chaudron de cuivre."""
    t = toile(w + 10, h + 26); a, b = -w // 2, w // 2; mur_pierre_int(t, t.boite(a, -16, b, 0), 3, .04); t.rect(a - 2, -19, b + 2, -16, R['granit'][5]); t.rect(a - 2, -16, b + 2, -16, R['granit'][1])
    m = t.boite(a + 4, -44, b - 4, -19); t.peindre(m, tons('suie', .3 + (alea(t.X // 5, t.Y // 4, 2) - .5) * .3)); d = np.hypot(t.X / 1.6, t.Y + 22); t.peindre(m & (d < 18 + alea(t.X, t.Y, 3) * 4), hexa('5c2a1e')); t.peindre(m & (d < 11 + alea(t.X, t.Y, 5) * 4), hexa('8f3f20'))
    for x0, y0, x1, y1 in ((-18, -20, 14, -23), (-14, -23, 18, -20)): t.ligne(x0, y0, x1, y1, R['bois'][2], 4); t.ligne(x0, y0 - 1, x1, y1 - 1, R['bois'][4])
    for x, hh, l in ((-13, 9, 4.4), (-6, 14, 5), (0, 17, 5.4), (6, 13, 5), (13, 10, 4.6)):
        hh += 2.6 * vite(2, x * .13) + 1.4 * vite(3, x * .31)
        for c, q in ((1, 1.0), (2, .82), (3, .6), (4, .4), (5, .2)): k = (-22 - t.Y) / (hh * q); t.peindre(m & (k >= 0) & (k <= 1) & (np.abs(t.X - x - np.sin(k * 4 + x - 4 * np.pi * P) * 1.6) < l * q * np.sqrt(np.clip(1 - k, 0, 1)) * 1.1), R['feu'][c])
    q = ell(t, 0, -38, 12, 6) & (t.Y > -42); t.peindre(q, tons('cuivre', np.clip(.56 - t.X * .03, 0, .99))); t.rect(-12, -43, 12, -42, R['cuivre'][5]); t.peindre(ell(t, 0, -43, 10, 1.6), hexa('f8dc98')); t.ligne(-11, -43, 0, -50, R['fer'][3]); t.ligne(11, -43, 0, -50, R['fer'][3])
    for x in (a + 1, b - 5): bois_tex(t, t.boite(x, -46, x + 4, -19), 'bois', x + 80, 5, True, .5)
    q = t.poly([(a - 3, -44), (b + 3, -44), (b - 16, -h - 12), (a + 16, -h - 12)]); mur_planches(t, q, 3, 'madrier', False); t.rect(a - 4, -48, b + 4, -43, R['bois'][3]); t.rect(a - 4, -48, b + 4, -48, R['bois'][5]); t.rect(a - 4, -43, b + 4, -43, R['bois'][0]); 
    for i, x in enumerate(range(a + 12, b - 8, 14)): assiette(t, x, -53) if i % 2 else cruche(t, x, -49, ('drapbleu', 'cuivre', 'lin')[i // 2 % 3], 9)
    t.lueurs.append((0, -24, 3.4 + .10 * round(1.4 * vite(1)))); t.fumees = []; return t.contour()


def comptoir(w=110, h=24):
    t = toile(w + 6, h + 40); a, b = -w // 2, w // 2; bloc(t, a, b, h, 12, 'neuf', 'madrier', 3, 0, True, .5); t.rect(a - 2, -h - 12, b + 2, -h - 12, R['neuf'][5]); t.rect(a - 2, -h, b + 2, -h + 2, R['neuf'][2]); t.rect(a - 2, -h + 3, b + 2, -h + 3, R['madrier'][0])
    for x in range(a + 8, b - 10, 22): t.rect(x, -h + 7, x + 15, -h + 7, R['madrier'][1]); t.rect(x, -4, x + 15, -4, R['madrier'][5]); [t.peindre(np.abs(t.X - x - 7 - d * 2) + np.abs(t.Y + h // 2 + 1) < 2.6, R['madrier'][1]) for d in (-1, 1)]; t.pt(x + 7, -h // 2 + 2, R['madrier'][1])
    for x in (a + 10, a + 19, b - 14): chope(t, x, -h - 3)
    meule_f(t, 8, -h - 3, 9, 6, 'or', True); miche(t, -16, -h - 3, 8, 4); cruche(t, b - 30, -h - 4, 'cuivre', 12); return t.contour()


def foudre(r=15):
    """Gros tonneau couché sur son berceau, robinet devant."""
    t = toile(r * 2 + 8, r * 2 + 12); d = np.hypot(t.X, t.Y + r + 4); t.peindre(d < r, tons('bois', np.clip(.56 - (np.mod(t.X, 6) == 5) * .2 - t.X / r * .12, 0, .99))); t.peindre((d < r) & (d > r - 2.4), R['fer'][3]); t.rect(-r + 3, -r - 6, r - 3, -r - 3, R['bois'][2]); t.rect(-1, -10, 2, -6, R['laiton'][4]); t.rect(-2, -12, 3, -11, R['laiton'][5]); t.rect(-r + 1, -5, r - 1, 0, R['madrier'][3]); t.rect(-r + 1, -5, r - 1, -5, R['madrier'][5]); return t.contour()


def assis_table(robe, cheveux, peau=0, vue='f', **k):
    """Client assis derrière une table : le buste seul."""
    k.setdefault('dec', int(robe + cheveux, 16) % 97 / 97); t = personne(robe, cheveux, peau, vue, **k); t.a[t.oy - 9:] = 0; return t.contour()


def ratelier(n=5, w=64, feuilles=False):
    """Râtelier d'arcs debout contre le mur."""
    t = toile(w + 8, 74); a, b = -w // 2, w // 2
    for i in range(n): arc_mur(t, a + 6 + i * (w - 12) // max(1, n), -34, 56 - (i % 2) * 6, ('neuf', 'bois', 'laiton', 'brune')[i % 4], feuilles and i == n // 2)
    for y in (-52, -12): t.rect(a, y, b, y + 3, R['bois'][3]); t.rect(a, y, b, y, R['bois'][5]); t.rect(a, y + 3, b, y + 3, R['bois'][0])
    for x in (a, b - 3): t.rect(x, -56, x + 3, 0, R['bois'][3]); t.rect(x, -56, x, 0, R['bois'][5])
    bloc(t, a, b, 6, 6, 'bois', 'bois', 3); return t.contour()


def mannequin_cible(r=17):
    """Cible de paille tressée sur son chevalet, trois flèches plantées."""
    t = toile(r * 2 + 16, r * 2 + 22); t.ligne(-r + 3, 0, -5, -r * 2 - 6, R['bois'][3], 3); t.ligne(r - 3, 0, 5, -r * 2 - 6, R['bois'][2], 3); d = np.hypot(t.X, t.Y + r + 6)
    for q, c in ((1, None), (.74, R['lin'][5]), (.52, R['sorbier'][2]), (.24, R['laiton'][5])): t.peindre(d < r * q, c if c is not None else tons('chaume', np.clip(.5 + (np.mod(d, 4) < 2) * .2 - t.X / r * .1, 0, .99)))
    for x, y, c in ((2, -r - 7, 'rougeet'), (-6, -r - 1, 'drapvert'), (7, -r - 12, 'lin')): t.ligne(x, y, x + 11, y - 4, R['neuf'][4]); t.rect(x + 10, y - 6, x + 14, y - 3, R[c][4])
    return t.contour()


def baquet_fleches(n=8, g=0):
    t = toile(24, 48); m = (t.Y <= 0) & (t.Y >= -15) & (np.abs(t.X) <= 8 - t.Y * .06)
    for i in range(n): x = -6 + i * 12 // max(1, n - 1); e = (i * 5 + g) % 7 - 3; t.ligne(x, -13, x + e, -34, R['neuf'][4 - i % 2]); t.rect(x + e - 1, -40, x + e + 1, -34, (R['lin'][5], R['rougeet'][3], R['drapvert'][3], R['lin'][3])[(i + g) % 4])
    t.peindre(m, tons('bois', .56 - t.X * .03 - (np.mod(t.X, 4) == 3) * .2)); t.peindre(m & ((t.Y == -3) | (t.Y == -12)), R['fer'][4]); return t.contour()


def chien_chasse(c='8a5a3a'): return grand_chien(c)


def grand_chaudron(r=26):
    """Chaudron de cuivre de la fruitière, sur son foyer de pierre."""
    t = toile(r * 2 + 40, r * 2 + 34); mur_pierre_int(t, t.boite(-r - 5, -16, r + 5, 0), 4); m = t.boite(-12, -12, 12, -1); t.peindre(m, R['suie'][1])
    for x, hh in ((-7, 8), (0, 11), (7, 8)):
        hh += 1.8 * vite(2, x * .13)
        for c, q in ((2, 1.), (3, .7), (4, .4)): k = (-1 - t.Y) / (hh * q); t.peindre(m & (k >= 0) & (k <= 1) & (np.abs(t.X - x) < 4.4 * q * np.sqrt(np.clip(1 - k, 0, 1))), R['feu'][c])
    q = (np.abs(t.X) <= r * np.sqrt(np.clip(1 - ((t.Y + 38) / 25.) ** 2, 0, 1)) + 0) & (t.Y >= -40) & (t.Y <= -15); t.peindre(q, tons('cuivre', np.clip(.55 - t.X / r * .30 + (np.abs(t.X + r * .5) < 2) * .2, 0, .99))); t.peindre(ell(t, 0, -40, r + 1, 8), R['cuivre'][5]); t.peindre(ell(t, 0, -40, r - 2, 6.4), tons('lin', np.clip(.82 + np.sin(np.hypot(t.X, (t.Y + 40) * 3) * .6 - 2 * np.pi * P) * .08, 0, .99)))
    t.rect(r + 9, -84, r + 12, 0, R['bois'][3]); t.rect(r + 9, -84, r + 9, 0, R['bois'][5]); t.rect(-4, -84, r + 12, -81, R['bois'][4]); t.rect(-1, -81, 0, -58, R['fer'][3]); t.ligne(-r, -41, 0, -58, R['fer'][3]); t.ligne(r, -41, 0, -58, R['fer'][3]); t.lueurs.append((0, -6, 2.4 + .10 * round(1.4 * vite(1)))); return t.contour()


def rayon_fromages(w=84, n=4, g=0, pas=17):
    """Étagère d'affinage : planches d'épicéa et meules alignées."""
    h = n * pas + 8; t = toile(w + 4, h + 8); a, b = -w // 2, w // 2; t.rect(a, -h, b, 0, hexa('1e1620')); C = ('or', 'laiton', 'crepi', 'chaume')
    for j in range(n):
        y = -5 - j * pas; t.rect(a, y, b, y + 2, R['neuf'][3]); t.rect(a, y, b, y, R['neuf'][5]); t.rect(a, y + 3, b, y + 3, R['madrier'][0]); petit = (j + g) % 3 == 2; r = 6 if petit else 9; x = a + r + 4
        while x + r < b - 2:
            if alea(x, j, g) > .06: meule_f(t, x, y, r, 5 if petit else 7, C[int(alea(j, g, 5) * 4)])
            x += r * 2 + 3
    for x in (a, b - 3): t.rect(x, -h, x + 3, 0, R['bois'][3]); t.rect(x, -h, x, 0, R['bois'][5]); t.rect(x + 3, -h, x + 3, 0, R['bois'][0])
    t.rect(a, -h - 2, b, -h, R['bois'][4]); return t.contour()


def presse():
    """Presse à fromage : vis de bois, meule sous sa toile."""
    t = toile(52, 66); bloc(t, -22, 22, 12, 12, 'neuf', 'bois', 3); t.rect(-20, -54, -16, -14, R['bois'][3]); t.rect(16, -54, 20, -14, R['bois'][2]); t.rect(-22, -57, 22, -50, R['bois'][4]); t.rect(-22, -57, 22, -57, R['bois'][5]); t.rect(-2, -50, 2, -34, R['neuf'][3]); [t.rect(-3, y, 3, y, R['neuf'][1]) for y in range(-49, -34, 3)]; t.rect(-12, -62, 12, -59, R['bois'][3]); t.rect(-1, -62, 1, -57, R['bois'][2]); t.rect(-13, -34, 13, -31, R['bois'][3]); meule_f(t, 0, -18, 12, 12, 'lin'); return t.contour()


def bidon(g=0):
    t = toile(18, 30); m = (t.Y <= 0) & (t.Y >= -17) & (np.abs(t.X) <= 6.4) | (t.Y < -16) & (t.Y >= -21) & (np.abs(t.X) <= 4); t.peindre(m, tons('fer', np.clip(.72 - t.X * .06, 0, .99))); t.rect(-5, -23, 5, -21, R['fer'][5]); t.rect(-6, -14, 6, -14, R['fer'][2]); t.rect(-6, -3, 6, -3, R['fer'][2]); return t.contour()


# ---------------- petites vies (animation : vie.py) ----------------
def vapeur(h=26, g=0, larg=5):
    """Bouffées tramées au-dessus d'un plat chaud, à poser avec un grand z."""
    t = Toile(larg * 2 + 30, h + 14, None, h + 8)
    for i in range(4): k = (P + i / 4) % 1; r = 1.5 + larg * .6 * k; m = np.hypot(t.X - 2.4 * math.sin(k * 7 + g), (t.Y + h * k) * 1.2) < r; t.peindre(m & (BAYER[t.Y % 4, t.X % 4] / 16 < .62 * (1 - k)), hexa('fff4e2'))
    return t
