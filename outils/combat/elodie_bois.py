"""Scène : Elodie fend une bûche têtue dans une clairière de Combe-aux-Hêtres. Deux coups d'acier, puis un coup de magie de Terre.
Usage : python3 outils/combat/elodie_bois.py DOSSIER [images à extraire, en ms réels ; ou T3+120 pour partir du grand coup]
Produit elodie-bois.webp (scène), elodie-bois-impact.png (image d'impact), elodie-bois-planche.webp et elodie-bois.json (visionneuse)."""
import json, math, os, random, sys
import numpy as np
from PIL import Image
import scene as C, clairiere as D, elodie_combat as M
P = D.P; C.TERRE = [(58, 50, 40), (106, 88, 62), (152, 130, 92), (192, 172, 126)]      # poussière de terre et de sciure
SOL = D.SOL; LV, HV, MARGE = 288, 162, 11; X, XB = 166, 206   # vue ; place d'Elodie et de la bûche
VERT = [c[:3] for c in M.ENERGIE]; BOIS = [tuple(int(v) for v in c) for c in P.R['neuf']]; ECLATS = [BOIS[0], BOIS[1], BOIS[2], BOIS[3], BOIS[4], BOIS[5], BOIS[5]]
FEUILLES = [P.hexa(c) for c in ('4a8a41', '6dab4b', '99c95e', 'cbe58a')]

# --- Partition : (durée ms, pose, x).
E = C.Piste((320, 'repos0', X), (320, 'repos1', X), (320, 'repos0', X), (160, 'leve', X), (330, 'arme1', X), (34, 'frappe1', X), (130, 'frappe1', X), (120, 'rebond', X), (270, 'secoue', X), (200, 'repos1', X),
    (150, 'leve', X), (430, 'arme2', X), (34, 'frappe2', X), (210, 'frappe2', X), (200, 'tire1', X), (260, 'tire2', X), (120, 'tire1', X), (260, 'tire2', X), (240, 'libere', X),
    (280, 'souffle0', X), (480, 'essuie', X), (260, 'souffle1', X), (180, 'souffle0', X), (400, 'ancre0', X), *[(150, f'ancre{1 + k % 2}', X) for k in range(8)],
    (150, 'monte', X), (230, 'arme3', X), (480, 'arme3b', X), (34, 'passe', X), (34, 'frappe3', X), (420, 'tient3', X), *[(480, f'apres{k % 2}', X) for k in range(3)], (260, 'releve', X), *[(420, f'epaule{k % 2}', X) for k in range(6)])
debut = lambda nom, n=0: [t for t, d, p, x in E.cles if p == nom][n]
T1, T2, T3, LIBRE, CHARGE, SILENCE = debut('frappe1'), debut('frappe2'), debut('frappe3'), debut('libere'), debut('ancre0'), debut('arme3b'); FIN = E.fin
GROS = 7                                                       # nombre d'images du gros plan d'impact
TEMPS = C.Temps([(T1, 70), (T2, 110), (T3, (GROS + 6) * C.IMAGE)], [(T3 + .005, T3 + 330, .42)]); TABLE = TEMPS.table(FIN)
reel = lambda t: next(i for i, q in enumerate(TABLE) if q[0] >= t) * C.IMAGE
R1, R2, R3, RC, RS = (reel(t) for t in (T1, T2, T3, CHARGE, SILENCE)); RW = R3 + (GROS + 1) * C.IMAGE    # RW : retour au plan large
PHASES = [(0, 'Installer', 'Une clairière, un tas de bois déjà fendu, et la dernière bûche.'), (debut('leve'), 'Premier coup', 'Un coup d’essai. La hache rebondit, la bûche est à peine marquée.'),
          (debut('leve', 1), 'Deuxième coup', 'Elle arme plus loin et frappe plus fort. La lame mord, puis reste coincée.'), (debut('tire1'), 'Dégager la lame', 'Elle tire deux fois pour la reprendre.'),
          (debut('souffle0'), 'Souffler', 'Elle s’essuie le front et regarde la bûche. Le calme prépare la suite.'), (CHARGE, 'La magie de Terre', 'L’énergie part de l’épaule, descend le bras, remonte le manche et gagne le fer.'),
          (debut('monte'), 'Le silence', 'Tout se fige, hache levée. L’herbe est couchée vers elle.'), (T3, 'Impact', 'Gros plan en quatre tons de vert : la bûche cède d’un seul coup.'),
          (T3 + 1, 'L’onde', 'Le sol se fend, l’herbe se couche, les feuilles tombent, l’oiseau s’enfuit.'), (debut('apres0'), 'Retomber', 'Les deux moitiés sont au sol. Elle se relève, hache sur l’épaule.')]
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))


# --- La bûche et son billot.
def souche(fendue=False):
    t = P.Toile(44, 24, 22, 18); m = t.boite(-14, -6, 13, 1) & (t.Y < 2 - (t.X / 15.) ** 2 * 2); t.peindre(m, P.tons('bois', np.clip(.62 - t.X / 30 + (P.alea(t.X // 2, t.Y // 4, 2) - .5) * .4, 0, .99)))
    for q, c in ((1, 2), (.9, 4), (.66, 3), (.56, 4), (.25, 3)): t.peindre(((t.X + .5) / (14 * q)) ** 2 + ((t.Y + 6) / (3.4 * q)) ** 2 < 1, P.R['neuf'][c])
    t.peindre(m & (t.X < -6) & (P.alea(t.X // 2, t.Y // 2, 5) > .45), P.R['mousse'][3])
    if fendue: t.peindre((np.abs(t.X - np.array([0, 1, 1, 0, -1, 0, 1, 1])[np.clip(t.Y + 8, 0, 7)]) < 1.2) & (t.a[..., 3] > 0), P.R['bois'][0])
    return t.contour()


ZIG = np.array([0, 1, 1, 2, 1, 0, 0, -1, -2, -1, 0, 1, 1, 0, -1, 0, 1, 2, 1, 0, 0, 0, 0, 0])
def buche(etat=0, moitie=0):
    """Grosse bûche noueuse. etat 1 : entaille ; 2 : entaille profonde et fissure. moitie -1 / 1 : une moitié : coupe nette, bois clair à vif."""
    t = P.Toile(40, 40, 20, 28); y0 = -18; zig = ZIG[np.clip(t.Y - y0 + 3, 0, 23)]; zig = zig * (not moitie); cote = (t.X - zig) * moitie >= 0 if moitie else np.ones_like(t.X, bool)
    m = (np.abs(t.X + .5) <= 10.5 + (P.alea(0, t.Y // 3, 4) > .6) * 1) & (t.Y >= y0) & (t.Y <= 1.8 - (t.X / 10.5) ** 2 * 1.8) & cote
    t.peindre(m, P.tons('bois', np.clip(.70 - (t.X + 10) / 34 + (P.alea((t.X + t.Y // 6) // 2, t.Y // 5, 7) - .5) * .55 - (P.alea((t.X + t.Y // 7), 0, 9) > .72) * .2, 0, .99)))
    for a, b in ((-5, -6), (5, -10)):
        for q, c in ((3.2, 1), (2.2, 3), (1.1, 0)): t.peindre(m & (np.hypot(t.X - a, (t.Y - b) * .85) < q), P.R['bois'][c])
    t.peindre(m & (t.X < -3) & (P.alea(t.X // 2, t.Y // 2, 6) > .62) & (t.Y > -13), P.R['mousse'][3]); t.peindre(m & (t.X < -6) & (P.alea(t.X, t.Y, 6) > .86), P.R['mousse'][5])
    for q, c in ((1, 2), (.9, 5), (.7, 3), (.6, 4), (.36, 3), (.26, 4), (.1, 2)): t.peindre((((t.X + .5) / (10.5 * q)) ** 2 + ((t.Y - y0) / (3.5 * q)) ** 2 < 1) & cote, P.R['neuf'][c])
    if moitie:
        d = (t.X - zig) * moitie; f = (d >= 0) & (d < 5) & (t.Y > y0 - 2) & (t.Y < 1); t.peindre(f, P.tons('neuf', np.where(d < 4, .97 - .2 * (P.alea(t.X, t.Y // 6, 3) > .75), .3)))
    elif etat:
        p = (3, 9)[etat - 1]; v = t.Y - y0 + 1; t.peindre((v >= -1) & (v < p) & (np.abs(t.X - .5) <= (1.6 + .5 * etat) * (1 - v / p) + .3), BOIS[1]); t.peindre((v >= -1) & (v < p - 1) & (np.abs(t.X - .5) <= .8), P.R['bois'][0])
        if etat == 2: t.peindre((v >= p - 1) & (v < 15) & (np.abs(t.X - zig) < 1), P.R['bois'][0]); t.peindre((v >= p - 1) & (v < 14) & (t.X == zig + 1), BOIS[3])
    return t.contour()


SOUCHE, SOUCHE_F, BUCHES, MOITIES = souche(), souche(True), [buche(k) for k in range(3)], {k: buche(2, k) for k in (-1, 1)}
PO, REP = {}, {}
def elodie(nom, vif=0, yeux=0):
    if (nom, vif) not in PO: im, r = M.pose(**M.POSES[nom], vif=vif, yeux=yeux); PO[nom, vif], REP[nom] = np.array(im), r
    return PO[nom, vif]


_R = {}
def tourne(cle, angle):
    """Une moitié de bûche tournée, nette ; l'origine reste au centre du morceau."""
    angle = round(angle / 10) * 10 % 360
    if (cle, angle) not in _R:
        g = Image.new('RGBA', (48, 48)); g.paste(MOITIES[cle].img(), (4 - 5 * cle, 5))    # milieu du morceau en (24, 24)
        for _ in range(3): g = M.E.double(g)
        q = np.array(g); a = math.radians(angle); jj, ii = np.mgrid[-24:24, -24:24]; u = ((ii * math.cos(a) + jj * math.sin(a) + 24.5) * 8).astype(int); v = ((-ii * math.sin(a) + jj * math.cos(a) + 24.5) * 8).astype(int)
        ok = (u >= 0) & (u < 384) & (v >= 0) & (v < 384); r = np.zeros((48, 48, 4), np.uint8); r[ok] = q[v[ok], u[ok]]; _R[cle, angle] = r
    return _R[cle, angle]


def vol(k, s):
    """Trajectoire d'une moitié : (x, y du sol, hauteur, angle) s ms après le coup. -1 vient vers nous, 1 file vers le fond."""
    x0, x1, y1, h, d, tours = (XB - 5, 202, SOL + 21, 15, 560, -450) if k < 0 else (XB + 5, 268, SOL - 7, 38, 700, 450)
    u = min(1, s / d); v = min(1, max(0, s - d) / 260); w = min(1, max(0, s - d - 260) / 160); av = 1 - (1 - u) ** 1.35
    return x0 + (x1 - x0) * (.86 * av + .14 * (1 - (1 - v) ** 2)), SOL - 5 + (y1 - SOL + 5) * av, h * 4 * u * (1 - u) + 10 * (1 - u) + 6 * 4 * v * (1 - v) * (v < 1) + 2 * 4 * w * (1 - w), tours * av if u < 1 else tours


def poser_moitie(a, k, s):
    x, y, h, ang = vol(k, s)
    if s > 90: C.ombre(a, round(x), round(y), 9)
    C.poser(a, tourne(k, ang), round(x) - 24, round(y - h) - 24 - 5)


# --- Le gros plan : un nouveau dessin en quatre tons, trois fois plus grand, sur la même grille de pixels.
TONS = np.array([(5, 24, 20), (12, 66, 44), (62, 176, 88), (232, 255, 196)], np.uint8)
_G = {}
def gros_plan(k):
    """k : 0 à GROS - 1. Le dessin change trois fois ; l'ensemble tremble."""
    e = (0, 0, 1, 1, 2, 2, 2)[k]; L, H, Z = 96, 54, 3; x0, y0 = XB - 61, SOL - 45; cx, cy = (XB + 1 - x0) * Z, (SOL - 9 - y0) * Z
    if e not in _G:
        s = np.zeros((H, L, 3)); vu = np.zeros((H, L), bool); q = lambda im, x, y: vu.__ior__(C.poser(s, im, x - x0, y - y0))
        q(SOUCHE_F.a, XB - 22, SOL - 18)
        for c in (1, -1): q(tourne(c, c * (10, 20, 30)[e]), XB + c * (8 + 3 * e) - 24, SOL - 15 - 24 - 2 * e)
        im, rep = M.pose(**M.POSES['frappe3'], vif=3, yeux=2); q(np.array(im), X - M.CENTRE, SOL - M.SOL)
        h = np.zeros((H, L), bool); mx, my = round(rep['main'][0]) + X - M.CENTRE - x0, round(rep['main'][1]) + SOL - M.SOL - y0
        for i, j, c in M.hache(M.POSES['frappe3']['angle'], 3):
            if i > 8 and my + j < H: h[my + j, mx + i] = True
        g, h = [Image.fromarray(np.dstack([s, v * 255]).astype(np.uint8), 'RGBA') for v in (vu, h)]
        for _ in range(3): g, h = M.E.double(g), M.E.double(h)
        i = ((np.arange(L * Z) + .5) * 8 / Z).astype(int); j = ((np.arange(H * Z) + .5) * 8 / Z).astype(int); g = np.array(g)[j][:, i]; vu2 = g[..., 3] > 0; lum = g[..., :3] @ np.array((.3, .59, .11)) / 255
        yy, xx = np.mgrid[0:HV, 0:LV]; dx, dy = xx - cx, yy - cy; r = np.hypot(dx, dy); th = np.arctan2(dy, dx); rd = random.Random(e + 5)
        f = np.zeros((HV, LV), int) + 3                                              # fond clair, puis coins d'ombre qui pointent vers le contact
        for n in range(74):
            t0 = rd.uniform(-math.pi, math.pi); deb = rd.uniform(38, 150); w = rd.uniform(.008, .05); ton = rd.choice((0, 0, 1, 1, 2)); d = np.abs((th - t0 + math.pi) % (2 * math.pi) - math.pi); f[(r > deb) & (d < w * np.clip((r - deb) / 60, 0, 1.6))] = ton
        f[(r > 118 + 26 * np.sin(5 * th + e) + 14 * np.sin(13 * th)) & (f == 3)] = 2
        sol = (SOL + 1 - y0) * Z; croute = sol + 3 * np.sin(xx / 9.) + 2 * np.sin(xx / 3.7 + e) - 16 * np.exp(-((np.abs(dx) - 58 - 5 * e) / 13.) ** 2)     # le sol se soulève de part et d'autre
        terre = yy > croute; f[terre] = np.where((yy - croute) < 2.5, 2, np.where((yy - croute) < 9 + 3 * np.sin(xx / 5.), 1, 0))[terre]
        for n, (px, py) in enumerate(((-150, 18), (-88, 30), (-30, 34), (36, 34), (82, 26), (130, 16))):            # fissures de lumière
            pts = [(cx, sol - 2)] + [(cx + px * u + rd.uniform(-5, 5), sol + py * u + rd.uniform(-3, 3)) for u in (.25, .5, .75, 1)]
            for (xa, ya), (xb, yb), w in zip(pts, pts[1:], (3.4, 2.6, 1.8, 1)):
                v = np.clip(((xx - xa) * (xb - xa) + (yy - ya) * (yb - ya)) / ((xb - xa) ** 2 + (yb - ya) ** 2), 0, 1); f[(np.hypot(xx - xa - v * (xb - xa), yy - ya - v * (yb - ya)) < w) & terre] = 3
        etoile = r < 34 + 60 * np.abs(np.cos(th * 2 + .5)) ** 18 + 46 * np.abs(np.cos(th * 1.5 + 1.1 + e)) ** 30; f[etoile & ~terre] = 3
        ax, ay = (X + 8 - x0) * Z, (SOL - 22 - y0) * Z; ra = np.hypot(xx - ax, yy - ay); av = (np.arctan2(yy - ay, xx - ax) + 2.9) / 3.35; ep = np.clip(av, 0, 1) ** 1.4 * 40       # l'arc de la hache, encore dans l'air
        for marge, ton in ((3, 0), (0, 3), (-7, 2), (-15, 3)): f[(av > 0) & (av < 1) & (ra < 116 + marge) & (ra > 116 - ep - marge) & ~terre] = ton
        c = np.where(lum < .25, 0, np.where(lum < .47, 1, np.where(lum < .74, 2, 3)))
        plein = np.pad(vu2, 1); bord = vu2 & ~(plein[1:-1, 2:] & plein[1:-1, :-2] & plein[2:, 1:-1] & plein[:-2, 1:-1]); c[bord] = 0
        vers = np.zeros_like(vu2); vers[:, :-3] = ~vu2[:, 3:]; c[vu2 & vers & ~bord & (dx < -8) & (lum > .06)] = 3      # liseré du côté du choc
        ourlet = ~vu2 & (plein[1:-1, 2:] | plein[1:-1, :-2] | plein[2:, 1:-1] | plein[:-2, 1:-1]); f[ourlet & ~terre] = 3; f[vu2] = c[vu2]
        zz = np.abs(dx - 5 * np.sin(yy / 5.) - 2 * np.sin(yy / 2.1)); w = 3 + 2.4 * e + np.clip((cy - yy) / 14., 0, 9); f[(zz < w) & (yy > cy - 2) & (yy < sol + 4)] = 3                # la fente, en pleine lumière
        for n in range(30 + 6 * e):                                                     # éclats de bois : losanges aigus, tournés dans l'axe de leur vol
            t0 = rd.uniform(-math.pi, .1) if n % 6 else rd.uniform(-.3, .3); d = rd.uniform(34, 70) + e * 17 + 60 * rd.random() ** 2; l, w = rd.uniform(3, 12), rd.uniform(1.4, 4); ex, ey = dx - d * math.cos(t0), dy - d * math.sin(t0); t1 = t0 + rd.uniform(-.5, .5)
            u, v = ex * math.cos(t1) + ey * math.sin(t1), -ex * math.sin(t1) + ey * math.cos(t1); m = np.abs(u) / l + np.abs(v) / w < 1; f[m] = np.where(v < 0, 1, 0)[m]; f[m & (v < -w * .35)] = 2
        h = np.array(h)[j][:, i]; hv = h[..., 3] > 0; gras = np.zeros_like(hv)                    # la hache passe devant tout, cernée de sombre
        for u in range(-2, 3):
            for v in range(-2, 3): gras |= np.roll(np.roll(hv, u, 0), v, 1)
        fer = hv & (dx > -30); f[gras] = 0; f[hv] = np.where(c > 1, c, 1)[hv]; f[fer] = np.where(lum > .8, 3, np.where(lum > .55, 2, 1))[fer]
        pts = [((rep[k][0] + X - M.CENTRE - x0 + .5) * Z, (rep[k][1] + SOL - M.SOL - y0 + .5) * Z) for k in ('epaule', 'coude', 'main', 'fer')]; long_ = 0      # l'énergie, de l'épaule au fer
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n = math.hypot(xb - xa, yb - ya); ux, uy = (xb - xa) / n, (yb - ya) / n
            for i in range(int(2 * n)):
                p = long_ + i / 2
                for ph in (0, math.pi):
                    o = 7.5 * math.sin(p / 8 + ph + 2 * e); px, py = xa + ux * i / 2 - uy * o, ya + uy * i / 2 + ux * o
                    if math.cos(p / 8 + ph + 2 * e) > -.35: f[max(0, int(py) - 1):int(py) + 2, max(0, int(px) - 1):int(px) + 1] = 3
            long_ += n
        _G[e] = TONS[f]
    dx, dy = ((0, 0), (4, -3), (-4, 3), (3, 2), (-3, -2), (2, -1), (-1, 1))[k]; i = np.clip(np.arange(HV) - dy, 0, HV - 1); j = np.clip(np.arange(LV) - dx, 0, LV - 1); return _G[e][i][:, j]


# --- Effets propres à la scène.
def eclats(a, s, n, v, graine, reste=True):
    """Copeaux : partent en gerbe, retombent sur l'herbe et y restent."""
    if s < 0: return
    r = random.Random(graine)
    for i in range(n):
        an = -math.pi / 2 + r.uniform(-1.25, 1.25); w = v * r.uniform(.4, 1.1); vx, vy = math.cos(an) * w, math.sin(an) * w; ys = SOL + r.randrange(-6, 15); g = .00052; y0 = SOL - 22
        duree = (-vy + math.sqrt(vy * vy + 2 * g * (ys - y0))) / g; q = min(s, duree); x, y = XB + vx * q, y0 + vy * q + g * q * q / 2; l = 1 + i % 3; c = BOIS[2 + i % 4]
        if s >= duree and not reste: continue
        a0 = q / 45 + i if s < duree else (i % 3 - 1) * .4
        for k in range(-l, l + 1): C._pt(a, x + k * math.cos(a0), y + k * math.sin(a0), c)
        if l > 1: C._pt(a, x, y + 1, BOIS[1])


def fissures(a, q, lueur):
    """Le sol se fend en étoile autour du billot : lumière verte, puis simple trace sombre."""
    r = random.Random(4)
    for an, lon in ((.12, 74), (.5, 56), (.95, 44), (2.3, 48), (2.75, 60), (3.02, 82), (-.25, 50), (-2.9, 46)):
        x, y = XB + 13 * math.cos(an), SOL + 5 * math.sin(an); d = an; long_ = lon * min(1, q / 110)
        for k in range(int(long_)):
            if k % 6 == 0: d = an + r.uniform(-.75, .75)
            x += math.cos(d); y += .36 * math.sin(d); u = k / lon; f = lueur * (1.25 - u); e = 1 if u < .45 else 0
            for j in range(-e, e + 1): C._pt(a, x, y + j, VERT[min(6, int(2 + 4.6 * f)) - (j != 0)] if f > .12 else ((38, 34, 30) if j < 1 else (104, 140, 72)))


def chemin(rep, dx, dy):
    """Trajet de l'énergie : épaule, coude, main, manche, fer."""
    pts = [rep[k] for k in ('epaule', 'coude', 'main', 'fer')]; r = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(xb - xa, yb - ya))); r += [(xa + (xb - xa) * i / n + dx, ya + (yb - ya) * i / n + dy, (yb - ya) / n, -(xb - xa) / n) for i in range(n)]
    return r


def energie(a, pts, s, r):
    """Deux filets de lumière s'enroulent autour du bras puis du manche, jusqu'à la fraction s du trajet."""
    n = int(len(pts) * min(1, s))
    for i, (x, y, nx, ny) in enumerate(pts[:n]):
        v = (i - r * .045) % 7; C._pt(a, x, y, VERT[6 if v < 2 else 5 if v < 4 else 4])
        for k in (0, math.pi):
            p = i * .52 - r * .014 + k; w = 3.3 * math.sin(p)
            if math.cos(p) > -.25: C._pt(a, x + nx * w, y + ny * w, VERT[5 if math.cos(p) > .6 else 3])
    if 0 < n < len(pts):                                            # tête du flux
        x, y = pts[n - 1][:2]
        for j in range(-2, 3):
            for i in range(-2, 3):
                if abs(i) + abs(j) < 3: C._pt(a, x + i, y + j, VERT[6 if abs(i) + abs(j) < 2 else 4])


def cailloux(a, r, charge, fige, q):
    """Petites pierres et feuilles soulevées par la magie ; le grand coup les chasse."""
    rd = random.Random(8)
    for i in range(26):
        x = X + rd.uniform(-52, 74); h = charge * rd.uniform(7, 34) + 1.6 * math.sin((RS if fige else r) / 170 + i) * charge; y = SOL + rd.uniform(-5, 13)
        if q > 0: x += (1 if x > XB else -1) * q * .28; h += q * .05 - q * q * .00035
        if h < 1.5: continue
        c = FEUILLES[i % 4] if i % 3 == 0 else (108, 100, 96); C._pt(a, x, y - h, c); C._pt(a, x + 1, y - h, VERT[4] if charge > .5 and i % 3 else c)
        if i % 3: C._pt(a, x, y - h + 1, (62, 56, 60)); C._pt(a, x + 1, y - h + 1, (62, 56, 60))


def feuilles(a, q):
    """Les hêtres secoués perdent des feuilles : elles descendent en se balançant."""
    rd = random.Random(21)
    for i in range(64):
        s = q - 120 - 900 * rd.random() ** 1.6; x = 52 + rd.random() * 280; y0 = rd.uniform(20, 52); ys = SOL + rd.uniform(-22, 22); v = rd.uniform(.028, .05)
        if s < 0: continue
        y = min(ys, y0 + v * s); b = math.sin(s / 230 + i) if y < ys else .8; x += 7 * b * (1 if y < ys else 0) + s * .004 * (y < ys); c = FEUILLES[i % 4]
        C._pt(a, x, y, c); C._pt(a, x + (1 if b > -.3 else -1), y + (abs(b) > .6), FEUILLES[max(0, i % 4 - 1)])


def souffle(r):
    """Le vent en chaque point : brise, appel vers Elodie pendant la charge, puis onde du grand coup."""
    ch = lisse((r - RC - 300) / 900) * (r < R3)
    def f(x):
        v = .32 + .22 * math.sin(r / 900 - x / 70); v = v * (1 - ch) + ch * 1.5 * max(-1, min(1, (X + 6 - x) / 26)) * math.exp(-abs(x - X) / 150) * (1 if r > RS else .8 + .2 * math.sin(r / 60 + x))
        for t0, amp, vit in ((R1, .5, .5), (R2, .9, .5), (RW, 4.2, .55)):
            s = r - t0 - abs(x - XB) / vit
            if s > 0: v += amp * (1 if x > XB else -1) * math.exp(-s / 430 - abs(x - XB) / 330) * math.cos(s / 210)
        return v
    return f


def rendre(voulu=None):
    images, phases = [], []
    for n, (t, arret) in enumerate(TABLE):
        if voulu and n not in voulu: continue
        r = n * C.IMAGE; nom, x, _ = E.a(t); phases.append(max(i for i, q in enumerate(PHASES) if t >= q[0])); g = round((r - R3) / C.IMAGE)
        if 1 <= g <= GROS: images.append(gros_plan(g - 1).copy()); continue
        q = r - RW; apres = r >= RW; s3 = t - T3; vent = souffle(r); cam = round(44 + 8 * lisse((r - RC) / 1500)); dx, dy = C.secousse(r, [(R1, .35, (0, 1)), (R2, .55, (.3, 1)), (RW, 1.05, (.5, 1))])
        charge = lisse((r - RC - 200) / 1100) * (r < R3 + 1) + apres * max(0, 1 - q / 800); nuit = lisse((r - RC - 250) / 700) * (r < R3 + 1) + apres * max(0, 1 - q / 700)
        a = D.fond(0 if RS < r < R3 else r, cam, vent)
        # L'oiseau, témoin de la scène.
        if not apres: D.oiseau(a, 283, 109 - (2 if 0 < r - R2 < 90 else 0), 'pose' if r < R1 or R1 + 900 < r < R2 else 'guette')
        elif s3 < 1100: D.oiseau(a, 283 + q * .06, 107 - q * .085 - 6 * math.sin(q / 200), f'vol{int(r / 80) % 2}', True)
        elif s3 > 2650:
            u = min(1, (s3 - 2650) / 700); px, py = vol(1, 9999)[:2]; D.oiseau(a, px - 3 + 60 * (1 - u) ** 1.5, py - 9 - 80 * (1 - u) ** 1.3, 'pose' if u == 1 else f'vol{int(r / 80) % 2}')
        if nuit: C.assombrir(a, .8 * nuit)
        herbe = D._F['masque_sol']; vif = 0 if r < RC else (0 if charge < .8 else 1 + int(r / 90) % 2 if r < RS else 3) if not apres else 3 if q < 500 else 2 if q < 900 else 1 if q < 1200 else 0
        im = elodie(nom, vif, r > RC + 500 and not apres); rep = REP[nom]; ox, oy = x - M.CENTRE, SOL - M.SOL; feu = (rep['fer'][0] + ox, rep['fer'][1] + oy); pts = chemin(rep, ox, oy)
        flux = (r - RC - 350) / 850 if not apres else 1
        if apres: fissures(a, q + 60, max(0, 1 - q / 1500))
        if charge and flux > 0:
            C.lumiere(a, *feu, 95, (60, 150, 60), .55 * charge * (.9 + .1 * math.sin(r / 40)), 5, herbe); C.lumiere(a, x, SOL, 70, (40, 110, 44), .6 * charge, 4, herbe)
            if flux > .8: C.lumiere(a, *feu, 26 + 2 * math.sin(r / 50), (70, 170, 70), .7 * charge, 3)
        vib = round(2.4 * (1 - arret) * (1 if n % 2 else -1)) if arret is not None else 0
        C.ombre(a, x - 1, SOL, 17); C.ombre(a, XB, SOL + 1, 17); C.poser(a, (SOUCHE_F if apres else SOUCHE).a, XB - 22, SOL - 18)
        if apres and s3 > 0: poser_moitie(a, 1, s3)
        elif apres: C.poser(a, tourne(1, 20), XB + 9 + vib - 24, SOL - 44); C.poser(a, tourne(-1, -20), XB - 9 + vib - 24, SOL - 44)
        else: etat = 0 if t < T1 else 1 if t < T2 else 2; b = BUCHES[etat].a; C.poser(a, b, XB - 20 + vib, SOL - 5 - 28)
        tirer = round(math.sin(r / 22)) if nom == 'tire2' else 0
        corps = C.poser(a, im, ox + tirer - (vib > 0 and not apres), oy)
        if not apres and T2 <= t < LIBRE: C.poser(a, np.where((np.arange(40)[:, None, None] > 11), b, 0).astype(np.uint8), XB - 20 + vib, SOL - 33)   # la lame disparaît dans le bois
        if apres: C.poser(a, np.where((np.arange(24)[:, None, None] > 12), SOUCHE_F.a, 0).astype(np.uint8), XB - 22, SOL - 18)
        if charge and flux > .1: C.lumiere(a, *pts[int((len(pts) - 1) * min(1, flux))][:2], 40, (50, 120, 50), .4 * charge, 4, corps)
        if charge > .15 and flux > 0 and r < R3 + 1 or apres and q < 900: energie(a, pts, flux if not apres else 1 if (q < 450 or n % 2) else 0, r)
        if charge > .7 and not apres and r < RS:                      # poussières de lumière aspirées par le fer
            for i in range(14):
                u = (r / 520 + i / 14 * 3.7) % 1; an = i * 2.4; R = 30 * (1 - u) ** 1.4; C._pt(a, feu[0] + R * math.cos(an + u), feu[1] + R * math.sin(an + u), VERT[3 + int(3 * u)])
        if RS + 130 < r < RS + 400: C.etoile(a, rep['tranchant'][0] + ox, rep['tranchant'][1] + oy, r - RS - 130, 13, VERT, duree=270)
        cailloux(a, r, charge if not apres else 1, r > RS, q if apres else 0) if nuit and q < 900 else None
        # Coups 1 et 2 : acier contre bois.
        for R0, T0, f, cop, h in ((R1, T1, 1, 7, 25), (R2, T2, 1.5, 15, 22)):
            k = r - R0
            if -5 < k < 80: C.croissant(a, x + 6, SOL - 28, 36, -2.5, -.05, 5 * f, u=max(0, k) / 110)
            if 0 <= k < 900: C.etoile(a, XB, SOL - h, k, round(8 * f), ECLATS, axe=-1.57, duree=110); C.poussiere(a, XB + 12, SOL + 1, k, 1, .5 * f, graine=int(9 * f)); C.poussiere(a, XB - 12, SOL + 1, k, -1, .5 * f, graine=int(7 * f))
            eclats(a, t - T0 if arret is None or T0 != t else 0, cop, .17 * f, 11 + cop)
        if r == R1: C.etincelles(a, XB, SOL - 25, 20, -1.57, 8, 1.4, .2, 200, C.ACIER, 2)
        if r == R3:                                                   # contact : une seule image, sombre, avec l'arc de lumière
            C.assombrir(a, .75); C.poser(a, np.where(im[..., 3:] > 0, im, 0).astype(np.uint8), ox, oy); C.croissant(a, x + 8, SOL - 22, 38, -2.9, .42, 17, VERT); C.etoile(a, XB + 1, SOL - 12, 30, 20, VERT, axe=-1.57)
        if apres:
            if q < 120: C.croissant(a, x + 8, SOL - 22, 38, -2.9, .42, 15, VERT, u=q / 125)
            if q < 330:                                               # colonne de lumière par la fente
                w = 9 * (1 - q / 330) ** 1.5 + .5; yy, xx = np.ogrid[:D.HAUT, :D.LARGE]; d = np.abs(xx - XB - np.round(1.5 * np.sin(yy / 4. + r / 30))) / (w * np.clip((yy + 40) / 120, .3, 1.3)); m = yy < SOL - 4
                for lim, c in ((1.5, 3), (1.05, 5), (.55, 6)): a[(d < lim) & m & ((yy + xx) % 2 == 0 if lim > 1.2 else True)] = VERT[c]
            C.lumiere(a, XB, SOL, 170, (80, 180, 70), .55 * max(0, 1 - q / 520), 5, herbe); C.lumiere(a, XB, SOL - 14, 50, (80, 170, 70), .5 * max(0, 1 - q / 420), 4)
            for k, (R, d) in enumerate(((165, 560), (110, 460))): C.anneau(a, XB, SOL + 2, q - 70 * k, R, d, VERT, .2, 1, k + 1)
            C.anneau(a, XB, SOL - 14, q, 54, 260, VERT, 1.1, .8, 3); C.etincelles(a, XB, SOL - 14, q, -1.57, 46, 1.7, .5, 900, VERT, 9, SOL + 6)
            for sens in (-1, 1):
                for k in range(3): C.poussiere(a, XB + sens * (14 + 22 * k), SOL + 2 + 3 * k, q - 45 * k, sens, 2 - .3 * k, 760, 40 + k + sens)
            for k in (-1, 1): C.poussiere(a, round(vol(k, 9999)[0]), round(vol(k, 9999)[1]), r - reel(T3 + (560 if k < 0 else 700)), k, .9, graine=50 + k); C.poussiere(a, round(vol(k, 9999)[0]), round(vol(k, 9999)[1]), r - reel(T3 + (560 if k < 0 else 700)), -k, .6, graine=60 + k)
            eclats(a, s3 or -1, 46, .36, 77); feuilles(a, q)
        D.devant(a, 0 if RS < r < R3 else r, cam, vent)
        if apres and s3 > 0: poser_moitie(a, -1, s3)
        D.vie(a, r, 0)
        if nuit and not apres:                                        # le premier plan s'assombrit aussi
            yy = np.ogrid[:D.HAUT, :D.LARGE][0]; a *= 1 - .45 * nuit * (np.clip((yy - 158) / 14, 0, 1) + np.clip((44 - yy) / 20, 0, 1))[..., None]
        dy = max(-MARGE, min(MARGE, dy)); x0 = min(max(cam + dx, 0), D.LARGE - LV); images.append(np.uint8(np.clip(a[MARGE - dy:MARGE - dy + HV, x0:x0 + LV], 0, 255)))
    return images, phases


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2:                                      # contrôle : quelques images côte à côte (3 par ligne)
        voulu = [round((R3 * v.startswith('T3') + float(v[2:] if v.startswith('T3') else v)) / C.IMAGE) for v in sys.argv[2:]]
        res = rendre(voulu)[0]
        c = Image.new('RGB', (LV * 3, HV * math.ceil(len(res) / 3)))
        for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % 3 * LV, k // 3 * HV))
        c.resize((c.width * 2, c.height * 2), 0).save(os.path.join(out, 'controle.png')); print(len(TABLE), 'images ; R1 %d R2 %d charge %d silence %d R3 %d' % (R1, R2, RC, RS, R3)); sys.exit()
    im, ph = rendre(); C.enregistrer(im, os.path.join(out, 'elodie-bois.webp'), 3); Image.fromarray(gros_plan(2)).resize((LV * 6, HV * 6), 0).save(os.path.join(out, 'elodie-bois-impact.png'))
    c = Image.new('RGB', (LV * 16, HV * math.ceil(len(im) / 16)))
    for k, i in enumerate(im): c.paste(Image.fromarray(i), (k % 16 * LV, k // 16 * HV))
    c.save(os.path.join(out, 'elodie-bois-planche.webp'), lossless=True, method=4); json.dump({'phases': [q[1:] for q in PHASES], 'images': ph, 'choc': round(R3 / C.IMAGE) + 3}, open(os.path.join(out, 'elodie-bois.json'), 'w'), ensure_ascii=False); print(len(im), 'images')
