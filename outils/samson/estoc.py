"""Animation d'attaque de Samson : l'estoc (Théo, 22/12). 16 images 184x96, même sprite que variantes.retenu.
Samson arrache l'épée du sol, l'arme contre sa hanche, se fend et transperce, puis revient planter l'épée.
Le torse, la tête et les bottes sont les pixels du sprite validé ; jambes, bras et cape sont articulés et redessinés à chaque image.
Usage : python3 outils/samson/estoc.py [dossier]  -> samson-estoc.png (16 images côte à côte) ; durées dans DUREES (ms)."""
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
    """pied = (x, y, angle) : à plat à 0 ; angle > 0, talon levé en appui sur la pointe ; angle < 0, pointe levée."""
    x, y, ang = pied; a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); px, py = (x + 6, y) if ang > 0 else (x - 2, y)
    tourne = lambda u, v: (px + (u - px) * ca - (v - py) * sa, py + (u - px) * sa + (v - py) * ca)
    chev = tourne(x, y - 4); g = pli(hanche, chev, 13, 14, -1)
    V.membre(im, [(*hanche, 3.4), (*g, 3)], m); V.membre(im, [(*g, 3), (*chev, 2.5)], m)
    for u in range(int(px) - 14, int(px) + 15):                                    # botte du sprite, tournée autour de son appui
        for v in range(int(py) - 14, int(py) + 15):
            du, dv = u - px, v - py; c = BOTTE.get((round(px + du * ca + dv * sa - x), round(py - du * sa + dv * ca - y)))
            if c and 0 <= u < L and v < H: im.putpixel((u, v), c if m is V.PLATES else m[1 if sum(c[:3]) < 150 else 2 if sum(c[:3]) < 260 else 3])
    points(im, round(g[0]), round(g[1]), [(i, 0, OR[k]) for i, k in zip(range(-2, 3), (1, 2, 3, 2, 1))] + [(i, 1, OR[k]) for i, k in zip(range(-1, 2), (1, 2, 1))])
    u = .2; points(im, round(chev[0] + u * (g[0] - chev[0])), round(chev[1] + u * (g[1] - chev[1])), [(i, 0, OR[k]) for i, k in zip(range(-2, 3), (1, 2, 3, 2, 1))])
    if m is V.PLATES: points(im, round((g[0] + chev[0]) / 2), round((g[1] + chev[1]) / 2), [(0, -1, S.RU[1]), (1, 0, S.RU[2]), (0, 1, S.RU[1])])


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


def poussiere(im, x, k, sens=1):
    """Bouffée au ras du sol quand un pied se pose ou glisse."""
    for i, (dx, dy) in enumerate(((2, 0), (4, 1), (5, 0), (7, 2), (9, 0), (10, 1), (12, 0))):
        if i >= k: points(im, round(x + sens * (dx + 3 * k)), 74 - dy - k * (i % 2), [(0, 0, CAPE[3 if (i + k) % 3 else 2])] + [(sens, 0, CAPE[2])] * (k < 2))


SOL = 73
# Une ligne par image : durée (ms), bassin, inclinaison du buste, pied avant et pied arrière (x, hauteur, angle),
# main droite et main gauche, épée (x, y, sens), cape (angle, longueur, phase, ondulation), lame en feu. Mains et épée : repère du corps.
POSES = [
    (80, (0, 2), 1, (44, 0, 0), (29, 0, 0), (44, 38), (38, 36), (48, 42, 'garde'), (112, 34, .5, 2), 0),            # 1 il se ramasse
    (65, (-1, 1), 1, (45, 0, 0), (25, 4, 28), (44, 37), (38, 36), (48, 40, 'garde'), (120, 34, 1.2, 2.5), 0),       # 2 le pied arrière recule
    (70, (-4, 4), 0, (46, 0, 0), (20, 0, 0), (41, 37), (35, 38), (48, 37, 'droite'), (114, 34, 1.9, 2.5), 0),       # 3 il se pose
    (80, (-8, 6), -2, (46, 0, 18), (19, 0, 0), (38, 35), (32, 36), (47, 35, 'droite'), (106, 34, 2.6, 2), 0),       # 4 le poids passe derrière
    (140, (-9, 8), -3, (45, 0, 32), (19, 0, 0), (38, 34), (32, 35), (47, 34, 'droite'), (102, 34, 3.2, 1.5), 1),    # 5 armé, tenu
    (55, (-4, 4), 0, (50, 8, -8), (19, 0, 10), (42, 35), (36, 36), (50, 35, 'droite'), (126, 35, 3.7, 2.5), 1),     # 6 genou levé
    (45, (7, 3), 3, (66, 6, -24), (20, 0, 28), (54, 35), (20, 40), (59, 35, 'droite'), (158, 36, 4.2, 3), 1),       # 7 il se jette en avant
    (60, (16, 8), 5, (75, 0, 0), (22, 0, 42), (67, 31), (22, 39), (72, 31, 'droite'), (174, 38, 5, 3), 1),          # 8 impact, le pied claque
    (120, (18, 11), 5, (75, 0, 0), (24, 0, 50), (66, 28), (20, 37), (71, 28, 'droite'), (170, 38, 5.8, 3), 1),      # 9 la fente s'enfonce
    (100, (17, 9), 5, (75, 0, 0), (28, 0, 40), (65, 30), (21, 39), (70, 30, 'droite'), (166, 38, 6.6, 3), 1),       # 10 le pied arrière glisse
    (70, (10, 5), 2, (71, 0, -24), (30, 0, 8), (55, 35), (24, 40), (60, 35, 'droite'), (146, 36, 7.3, 3), 0),       # 11 il repousse le sol
    (70, (4, 2), 0, (57, 6, 16), (30, 0, 0), (48, 37), (38, 38), (54, 38, 'droite'), (128, 35, 7.9, 3), 0),         # 12 le pied avant revient
    (70, (2, 4), 0, (48, 0, 0), (28, 0, 14), (45, 38), (39, 36), (49, 41, 'garde'), (116, 34, 8.5, 2.5), 0),        # 13 il se pose
    (70, (1, 2), 0, (45, 0, 0), (30, 4, 24), (45, 38), (39, 36), (48, 42, 'garde'), (108, 34, 9.1, 2), 0),          # 14 le pied arrière rejoint
]
DUREES = [420] + [q[0] for q in POSES] + [90]


def images():
    f = [repos()]
    for n, (_, b, penche, av, ar, md, mg, ep, vent, feu) in enumerate(POSES, 1):
        pied = lambda q: (X0 + q[0], SOL - q[1], q[2]); m = lambda q: (X0 + q[0] + b[0], q[1] + b[1]); ex, ey = m(ep)
        im, _ = pose(b, penche, (0, 1 if n in (1, 9) else 0, 0), (pied(av), pied(ar)), (m(md), m(mg)), (ex, ey, 30 if ep[2] == 'garde' else 33, ep[2]), vent, bool(feu), n)
        if n == 1: gravats(im, X0 + 37, 2)
        if n in (3, 4): poussiere(im, X0 + 18, n - 3, -1)
        if n == 5: eclat(im, ex + 33, ey, 4, 0)
        if n == 7: trainee(im, ex - 2, ex + 34, ey, 4, 1); poussiere(im, X0 + 24, 0, -1)
        if 8 <= n <= 10:
            k = n - 8; trainee(im, ex - 3 + 6 * k, ex + 33, ey, (7, 5, 3)[k], 2 + k); braises(im, ex + 33, ey, k)
            eclat(im, ex + 33, ey, (9, 13, 14)[k], k, (0, 4, 9)[k]); poussiere(im, X0 + 82, k); poussiere(im, X0 + 24, k, -1)
        if n == 13: poussiere(im, X0 + 55, 1)
        f.append(im)
    f.append(repos(1)); gravats(f[-1], X0 + 37, 1)
    return [im.crop((0, 0, L, H)) for im in f]


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else V.SPR
    os.makedirs(out, exist_ok=True); ims = images(); pl = Image.new('RGBA', (L * len(ims), H))
    for i, im in enumerate(ims): pl.paste(im, (i * L, 0))
    pl.save(os.path.join(out, 'samson-estoc.png'))
