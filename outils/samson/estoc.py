"""Animation d'attaque de Samson : l'estoc (Théo, 22/12). 12 images 184x96, même sprite que variantes.retenu.
Samson arrache l'épée du sol, l'arme contre sa hanche, se fend et transperce, puis revient planter l'épée.
Le torse, la tête et les bottes sont les pixels du sprite validé ; jambes, bras et cape sont articulés et redessinés à chaque image.
Usage : python3 outils/samson/estoc.py [dossier]  -> samson-estoc.png (12 images côte à côte) ; durées dans DUREES (ms)."""
import math, os, sys
from PIL import Image
import samson as S, variantes as V
hx, OR, FEU = S.hx, S.OR, S.FEU
L, H, X0 = 184, 96, 34                                        # toile, et décalage du personnage au repos
CAPE = [hx(c) for c in ('1c1a2c', '2a2740', '423d5c', '625c82')]
ARRIERE = V.Matiere('1a080e', '320c14', '521420', '74202a', '96282e', 'b83c38')      # jambe du fond, plus sombre

_repos = V.retenu(); _corps = V.plates_rouges(); V.N = L       # les fonctions de dessin travaillent maintenant sur la grande toile
_c = _corps.load(); _cape = set(CAPE[1:])
TORSE = {(x, y): _c[x, y] for y in range(26, 46) for x in range(24, 50) if _c[x, y][3] and not (_c[x, y] in _cape and y > 32) and not (x > 42 and 35 < y < 42)}
BOTTE = {(x - 43, y - 72): _c[x, y] for y in range(67, 74) for x in range(40, 51) if _c[x, y][3] and _c[x, y] not in _cape}


def pli(a, b, l1, l2, sens):
    """Articulation : coude ou genou entre a et b (longueurs l1, l2), plié du côté `sens`."""
    dx, dy = b[0] - a[0], b[1] - a[1]; d = max(.1, min(math.hypot(dx, dy), l1 + l2 - .1)); n = math.hypot(dx, dy) or 1
    k = (l1 ** 2 - l2 ** 2 + d ** 2) / (2 * d); h = math.sqrt(max(0, l1 ** 2 - k ** 2)); ux, uy = dx / n, dy / n
    return a[0] + ux * k - uy * h * sens, a[1] + uy * k + ux * h * sens


def points(im, x, y, l):
    p = im.load()
    for i, j, c in l:
        if 0 <= x + i < L and 0 <= y + j < H: p[round(x) + i, round(y) + j] = c


def jambe(im, hanche, pied, m):
    g = pli(hanche, (pied[0], pied[1] - 4), 13, 14, -1)
    V.membre(im, [(*hanche, 3.4), (*g, 3)], m); V.membre(im, [(*g, 3), (pied[0], pied[1] - 3, 2.5)], m)
    for (i, j), c in BOTTE.items(): im.putpixel((round(pied[0]) + i, round(pied[1]) + j), c if m is V.PLATES else m[1 if sum(c[:3]) < 150 else 2 if sum(c[:3]) < 260 else 3])
    points(im, round(g[0]), round(g[1]), [(i, 0, OR[k]) for i, k in zip(range(-2, 3), (1, 2, 3, 2, 1))] + [(i, 1, OR[k]) for i, k in zip(range(-1, 2), (1, 2, 1))])
    u = .22; points(im, round(pied[0] + u * (g[0] - pied[0])), round(pied[1] - 3 + u * (g[1] - pied[1])), [(i, 0, OR[k]) for i, k in zip(range(-2, 3), (1, 2, 3, 2, 1))])
    mx, my = (g[0] + pied[0]) / 2, (g[1] + pied[1] - 4) / 2
    if m is V.PLATES: points(im, round(mx), round(my), [(0, -1, S.RU[1]), (1, 0, S.RU[2]), (0, 1, S.RU[1])])


def bras(im, epaule, main, m, sens=1):
    c = pli(epaule, main, 8, 9, sens)
    V.membre(im, [(*epaule, 2.6), (*c, 2.2)], m); V.membre(im, [(*c, 2.1), (*main, 1.8)], V.NUIT)
    V.membre(im, [(*epaule, 3.4), (epaule[0] + .2, epaule[1] + 1, 3.4)], m)          # épaulière, liseré d'or et rune
    points(im, round(epaule[0]), round(epaule[1]), [(i, 3, OR[k]) for i, k in zip(range(-2, 3), (1, 2, 3, 2, 1))] + [(0, 0, S.RU[2]), (-1, 1, S.RU[1]), (1, 1, S.RU[1])])
    points(im, round(c[0]), round(c[1]), [(-1, -1, OR[2]), (0, -1, OR[3]), (1, -1, OR[2]), (-1, 0, OR[1]), (0, 0, OR[3]), (1, 0, OR[1])])


def poing(im, x, y):
    V.grille(im, round(x) - 2, round(y) - 2, """
.455.
O4443
Y3432
o2321
.110.""", V.POING)


def cape(im, x, y, angle, lon, phase, amp):
    """Cape au vent : `angle` 90 = pend, 180 = à l'horizontale derrière lui."""
    p = im.load(); a = math.radians(angle); ux, uy = math.cos(a), math.sin(a)
    for px in range(L):
        for py in range(H):
            dx, dy = px - x, py - y; u = (dx * ux + dy * uy) / lon
            if not 0 <= u <= 1.12: continue
            v = -dx * uy + dy * ux - amp * u * math.sin(5.2 * u - phase); w = 5 + 7.5 * u; t = v / w
            bout = 1 + .1 * math.sin(3.1 * t + phase)                  # bas découpé
            if abs(t) > 1 or u > bout: continue
            pl = math.sin(4.2 * t + 1.6 * u + .5 * phase)
            p[px, py] = OR[3 if t > -.2 else 2] if u > bout - 1.6 / lon else CAPE[3] if t > .72 or pl > .86 else CAPE[2] if pl > .25 else CAPE[1] if pl > -.7 else CAPE[0]


def pose(bassin, penche, tete, pieds, mains, epee, vent, vif=False, t=0):
    """Une image. bassin = (dx, dy) depuis le repos ; penche = décalage du haut du buste ; pieds, mains = positions absolues (repos : X0 ajouté)."""
    im = Image.new('RGBA', (L, L)); bx, by = X0 + bassin[0], bassin[1]
    buste = lambda x, y: (x + bx + round(penche * (45 - y) / 19), y + by)
    ang, lon, ph, amp = vent; ex, ey = buste(29, 30); cape(im, ex, ey, ang, lon, ph, amp)
    (av, ar), (md, mg) = pieds, mains
    if mg: bras_g = lambda: bras(im, buste(28, 32), mg, V.PLATES, 1)
    jambe(im, (34 + bx, 47 + by), ar, ARRIERE)
    jambe(im, (41 + bx, 47 + by), av, V.PLATES)
    for (x, y), c in TORSE.items(): im.putpixel(buste(x, y), c)
    lame = []
    if mg and not tete[2]: bras_g()
    if epee[3] == 'garde' or epee[3] == 'droite': lame = V.epee(im, *epee[:4], vif, t)
    bras(im, buste(46, 31), md, V.PLATES, 1 if md[0] > buste(46, 31)[0] + 3 else -1)     # coude en arrière quand le bras est replié
    if mg and tete[2]: bras_g(); poing(im, *mg)
    elif mg: poing(im, *mg)
    poing(im, *md)
    hx0, hy0 = buste(22, 26); V.tete(im, hx0 + tete[0], 5 + by + tete[1])
    return im, lame


def repos(dy=0, leve=0):
    """Pose plantée du sprite validé ; `leve` : l'épée et les mains sortent du sol."""
    im = Image.new('RGBA', (L, L)); im.paste(_repos, (X0, dy)); return im


def trainee(im, x0, x1, y, force, t):
    """Traînée de l'estoc : fuseau de feu autour de la lame, plus large derrière."""
    p = im.load()
    for x in range(x0, x1):
        u = (x - x0) / (x1 - x0); w = force * math.sin(math.pi * u ** .7) ** .8 * (1 + .12 * math.sin(x * .35 + 2 * t))
        for d in range(-int(w) - 1, int(w) + 2):
            e = 1 - abs(d) / max(w, .3)
            if e <= 0 or not (0 <= y + d < H): continue
            if p[x, y + d][3] and abs(d) <= 2: continue
            if (x // 6 + 2 * d + t) % 4 == 0 and e < .6: continue             # filaments étirés
            p[x, y + d] = FEU[5 if e > .8 else 4 if e > .58 else 3 if e > .34 else 2]


def eclat(im, x, y, r, t, trou=0):
    """Éclat d'impact à la pointe : étoile à huit branches, puis anneau qui s'ouvre."""
    p = im.load()
    for i in range(-r, r + 1):
        for j in range(-r, r + 1):
            d = math.hypot(i, j); a = math.atan2(j, i); br = r * (.42 + .58 * abs(math.cos(2 * a + .3 * t)) ** 5)
            if trou <= d <= br and 0 <= x + i < L and 0 <= y + j < H:
                e = (d - trou) / max(1, br - trou); p[x + i, y + j] = FEU[6 if e < .3 else 5 if e < .5 else 4 if e < .7 else 3 if e < .88 else 2]


def braises(im, x, y, k):
    """Étincelles projetées vers l'avant par l'impact."""
    for i in range(11):
        a = -1.15 + .23 * i; d = (5, 11, 17)[k] + (i * 7) % 6
        points(im, round(x + d * math.cos(a)), round(y + d * math.sin(a) + k * k), [(0, 0, FEU[(5, 4, 3)[k] - i % 2])])


def gravats(im, x, k):
    """Éclats de terre quand l'épée quitte le sol ou s'y replante."""
    for i, (dx, dy) in enumerate(((-6, 1), (-4, 4), (-2, 2), (1, 5), (3, 2), (5, 4), (7, 1))):
        points(im, x + dx * (1 + k // 2), 77 - dy * k, [(0, 0, V.NUIT[2 + i % 3])])


SOL = 73
def images():
    f = []; a = lambda x, y: (X0 + x, y)
    f.append(repos())
    # 1 : il se ramasse, l'épée quitte le sol
    f.append(pose((0, 2), 1, (0, 1, 0), (a(44, SOL), a(29, SOL)), (a(44, 40), a(38, 38)), (X0 + 48, 44, 30, 'garde'), (112, 34, .5, 2))[0]); gravats(f[-1], X0 + 37, 2)
    # 2-3 : armé, épée ramenée à la hanche, poids sur la jambe arrière
    f.append(pose((-3, 3), -1, (0, 0, 0), (a(46, SOL), a(26, SOL)), (a(40, 41), a(33, 42)), (X0 + 45, 41, 33, 'droite'), (118, 34, 1.6, 2.5))[0])
    f.append(pose((-6, 5), -3, (0, 0, 0), (a(47, SOL), a(22, SOL)), (a(33, 41), a(27, 42)), (X0 + 41, 41, 33, 'droite'), (108, 34, 2.6, 2))[0])
    im, l = pose((-7, 6), -3, (0, 0, 0), (a(47, SOL), a(21, SOL)), (a(31, 41), a(25, 42)), (X0 + 39, 41, 33, 'droite'), (104, 34, 3.2, 1.5), True, 0)
    eclat(im, X0 + 72, 41, 4, 0); f.append(im)
    # 5 : départ
    im, l = pose((6, 5), 3, (0, 0, 0), (a(62, SOL - 4), a(24, SOL)), (a(58, 39), a(26, 45)), (X0 + 63, 39, 33, 'droite'), (158, 36, 4.2, 3), True, 1)
    trainee(im, X0 + 62, X0 + 97, 39, 4, 1); f.append(im)
    # 6-8 : fente complète, impact tenu
    for k, (w, r, trou) in enumerate(((7, 9, 0), (5, 13, 4), (3, 14, 9))):
        im, l = pose((16, 8), 5, (0, 0, 0), (a(74, SOL), a(31, SOL)), (a(83 - (k == 2), 39), a(38, 47)), (X0 + 88 - (k == 2), 39, 33, 'droite'), (174 - 4 * k, 38, 5 + .8 * k, 3), True, 2 + k)
        trainee(im, X0 + 85 + 6 * k, X0 + 121, 39, w, 2 + k); braises(im, X0 + 121, 39, k); eclat(im, X0 + 121, 39, r, k, trou); f.append(im)
    # 9-11 : retour
    f.append(pose((9, 5), 1, (0, 0, 0), (a(64, SOL), a(30, SOL)), (a(60, 41), a(34, 45)), (X0 + 65, 41, 33, 'droite'), (140, 36, 7.4, 3))[0])
    f.append(pose((3, 3), 0, (0, 0, 0), (a(50, SOL), a(29, SOL)), (a(47, 40), a(40, 38)), (X0 + 51, 44, 30, 'garde'), (112, 34, 8.4, 2.5))[0])
    f.append(repos(1)); gravats(f[-1], X0 + 37, 1)
    return [im.crop((0, 0, L, H)) for im in f]


DUREES = [420, 90, 90, 90, 190, 45, 60, 130, 110, 90, 90, 90]


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else V.SPR
    os.makedirs(out, exist_ok=True); ims = images(); pl = Image.new('RGBA', (L * len(ims), H))
    for i, im in enumerate(ims): pl.paste(im, (i * L, 0))
    pl.save(os.path.join(out, 'samson-estoc.png'))
