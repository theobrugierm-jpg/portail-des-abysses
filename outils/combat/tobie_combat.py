"""Tobie (forme 2) articulé pour le combat : même principe que le Samson de ../samson/estoc.py.
La tête, le buste et le pan de tunique sont les pixels du sprite validé ; jambes, bras, cape et épée sont redessinés à chaque pose.
Il est dessiné tourné vers la droite ; `gauche(im)` le retourne quand il est l'adversaire.
Usage : python3 outils/combat/tobie_combat.py planche.png   -> toutes les poses de POSES, pour contrôle."""
import math, os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, '..', 'samson'))
import samson as S, variantes as V, estoc as E
hx, L, H = S.hx, E.L, E.H
OX, OY, SOL = 40, 12, 73                                       # place du sprite 64x64 sur la grande toile ; SOL : ligne des pieds
CENTRE = OX + 30                                               # milieu du corps au repos
_p = Image.open(os.path.join(ICI, '..', 'sprites-ia', 'tobie-f2.png')).convert('RGBA').load()
_rouge = lambda c: c[3] and c[0] > 1.8 * c[1] and c[0] > 90 or (c[0] > 200 and c[1] > 170 and c[2] < 120)
TETE = {(x, y): _p[x, y] for y in range(0, 17) for x in range(20, 40) if _p[x, y][3]}
BUSTE = {(x, y): _p[x, y] for y in range(17, 37) for x in range(24, 35) if _p[x, y][3]}
PAN = {(x, y): _p[x, y] for y in range(35, 51) for x in range(28, 38) if _rouge(_p[x, y])}
_T = dict(zip('abcdefghijklm', map(hx, '1e0e0c 38201e 7c2410 b23e16 e2601e e88a10 c86a52 f27a2a c47e5a ffa040 da9775 f8d2ae fff6e8'.split())))
_B = dict(zip('acdfgiklo', map(hx, '1e0e0c 7a1420 7c2410 474343 a81c2a 786059 e0a020 8a878f f2f2fa'.split())))
_grille = lambda t, x0, y0, c: {(x0 + i, y0 + j): c[v] for j, l in enumerate(t.split()) for i, v in enumerate(l) if v != '.'}
# Tête et buste de face, avec les couleurs du sprite : étapes d'un demi-tour (la tête ne tourne jamais de plus d'un quart de tour par rapport au buste).
TETE_FACE = _grille("""
........d..j........
......jdc.ej.c......
....d.ceedehcb.j....
....ceeedehheejc....
...dceeeehheeedec...
..cdeeeeeehdeeedb...
..deeeeedeeedeeec...
..beeedceedcedecb...
...bdcclddllccdb....
...bglaalllaalgb....
....glamlllamlg.....
....glaflllaflg.....
.....lllllklll......
.....glllllllg......
......bglllgb.......
.......akkka........""", 21, 1, _T)
BUSTE_FACE = _grille("""
...aacccaa...
..agggggcca..
.aacgggccaaa.
.acaaaaaaaca.
.acalllllaca.
.aalloollfaa.
.aalooollfaa.
.aalollllfaa.
.aalllllffaa.
.acallllfaca.
.accalffacca.
.acccaaaccca.
.acgcccccgca.
.acggcccggca.
.aaaaaaaaaaa.
.adiidaadiia.
.adiidkkdiia.
.aaaaallaaaa.
.accccccccca.
.accccccccca.""", 24, 17, _B)
# Expressions : quelques pixels posés sur l'œil. plisse : effort, sourcil bas ; ferme : crispé au moment d'un choc ; grand : surprise ; clos : paupière baissée.
_n, _p, _o, _f = _T['a'], _T['l'], _T['m'], _T['f']
YEUX = {'plisse': _grille("ppp nnn pno", 29, 10, {'n': _n, 'p': _p, 'o': _f}), 'ferme': _grille("nnp ppn nnp", 29, 10, {'n': _n, 'p': _p}),
        'grand': _grille("nnn pno pno pnf", 29, 9, {'n': _n, 'p': _p, 'o': _o, 'f': _f}), 'clos': _grille("nnn ppp nnn", 29, 10, {'n': _n, 'p': _p})}
YEUX_FACE = {'plisse': _grille("ppppppp nnpppnn nfpppnf", 27, 10, {'n': _n, 'p': _p, 'f': _f}), 'ferme': _grille("npppppn pnpppnp npppppn", 27, 10, {'n': _n, 'p': _p}),
             'grand': _grille("nopppno", 27, 10, {'n': _n, 'p': _p, 'o': _o}), 'clos': _grille("ppppppp ppppppp nnpppnn", 27, 10, {'n': _n, 'p': _p})}
# Buste de trois quarts, tourné comme la tête : le plastron reste au milieu du torse visible (Théo), l'ombre du côté du dos. Pour les poses debout, au repos.
BUSTE_34 = _grille("""
...aacccaa...
..agcggggcaa.
.aaccggggcaa.
.accaaaaaaca.
.acaalllaaca.
.acaloollfaa.
.acalolllfaa.
.acalllllfaa.
.acalllllfaa.
.acafllllfaa.
.accafllfaca.
.acccaffacca.
.accccaaccca.
.agccggggcca.
.aaaaaaaaaaa.
.adddiiddiia.
.addiidkkdia.
.aaaaaallaaa.
.acccccccaca.
.accccccccca.""", 24, 17, _B)
CUIR = V.Matiere('1e0e0c', '241a1c', '2e252b', '3e363c', '5a4c4e', '7d6a68', '9a8884')
FOND = V.Matiere('140a0a', '1a1214', '221a1f', '2e262b', '3e3436', '4e4444', '5a5050')            # jambe du fond, plus sombre
PEAU = V.Matiere('5a2018', '7a3428', 'c0694c', 'e39a76', 'f8d2ae', 'f8d2ae', 'f8d2ae')
ACIER = V.Matiere('1e0e0c', '34333a', '55555e', '85838f', 'a9a8b4', 'dfe2ee', 'ffffff')
CAPE = [hx(c) for c in ('3a0a12', '6a101c', '86131f', 'a81c2a')]


def jambe(im, hanche, pied, m, sens=1, bout=5):
    """pied = (x, y, angle) : talon levé si angle > 0. sens : côté où pointent le genou et le pied ; bout : longueur visible du pied (5 de profil, 2 de face)."""
    x, y, ang = pied; a = math.radians(ang); chev = (x - 6 * math.sin(a), y - 4 * math.cos(a)); g = E.pli(hanche, chev, 11.5, 12, -sens)
    V.membre(im, [(*hanche, 3.3), (*g, 2.7)], m); V.membre(im, [(*g, 2.7), (*chev, 2.2)], m)
    V.membre(im, [(chev[0] - .5, chev[1] + 1.5, 2.2), (x + bout * sens, y - .8 + (1 if ang < 0 else 0) * ang / 12, 1.6)], m)
    if m is CUIR: E.points(im, round(g[0]), round(g[1]) + 1, [(i, 0, hx('7d6a68')) for i in (-1, 0, 1)])


def bras(im, epaule, main, sens, fond=False):
    c = E.pli(epaule, main, 7.5, 8, sens)
    n = math.hypot(main[0] - c[0], main[1] - c[1]) or 1; d = ((main[0] - c[0]) / n, (main[1] - c[1]) / n); p = (main[0] - 2.3 * d[0], main[1] - 2.3 * d[1])      # d : axe de l'avant-bras ; p : poignet
    V.membre(im, [(*epaule, 2.4), (*c, 2.1)], CUIR if fond else PEAU); V.membre(im, [(*c, 2.2), (*p, 1.9)], ACIER)
    for v in (-2, -1, 0, 1, 2): E.points(im, p[0] - v * d[1], p[1] + v * d[0], [(0, 0, hx('34333a' if abs(v) < 2 else '1e0e0c'))])                      # bord sombre du gantelet
    V.membre(im, [(epaule[0] - 1, epaule[1] - .5, 3), (epaule[0] + 1, epaule[1] + .5, 3)], ACIER)
    return d


# --- Mains nues au bout du gantelet, comme sur le sprite validé. Repère de la main : u le long des doigts, v vers la paume.
FORMES = {                                                      # paume, puis doigts et pouce : (u0, v0, u1, v1, demi-largeur)
    'ouverte': ((-1.6, 0, 1, 0, 1.7), (1, -1.1, 5, -1.7, .75), (1, .5, 5.2, .5, .75), (-.5, 1.2, 1.8, 3.2, .75)),
    'paume': ((-1.6, 0, 1.4, .3, 1.6), (1.4, .4, 4.4, -.1, .8), (4.2, -.1, 5.4, -1.5, .7), (0, -.8, 1.2, -3, .7)),
    'appui': ((-1.2, -.6, 1, .1, 1.6), (.8, .5, 4.6, .9, .85), (0, .8, 1.6, 1.4, .8)),
    'poing': ((-1, 0, 1, 0, 2.1),),
}
TAILLE = .74                                                    # échelle des mains : à 1, Théo les trouvait trop grandes pour le corps
MAIN_BORD, MAIN = hx('4a1c16'), [hx(c) for c in ('c0694c', 'e39a76', 'f8d2ae')]
MAINS = {}                                                      # pixels des mains de la dernière pose (pour les gros plans)
def main(im, x, y, d, genre):
    """Dessine une main centrée en (x, y). d : direction des doigts ; pour un poing sur l'épée, direction de la lame."""
    ux, uy = d; vx, vy = (-uy, ux) if ux >= 0 else (uy, -ux); p = {}                     # v regarde toujours vers le sol
    for i in range(-8, 9):
        for j in range(-8, 9):
            px, py = round(x) + i - x, round(y) + j - y; u, v = (px * ux + py * uy) / TAILLE, (px * vx + py * vy) / TAILLE
            for k, (u0, v0, u1, v1, w) in enumerate(FORMES[genre]):
                l = (u1 - u0) ** 2 + (v1 - v0) ** 2; t = max(0, min(1, ((u - u0) * (u1 - u0) + (v - v0) * (v1 - v0)) / l)); e = math.hypot(u - u0 - t * (u1 - u0), v - v0 - t * (v1 - v0))
                if e <= max(w, .62 / TAILLE): p[round(x) + i, round(y) + j] = 0 if genre == 'poing' and abs(u) < .7 and v > -.4 else 2 if j < 1 and k < 2 else 1       # sur un poing, un trait sépare les doigts
    q = im.load()
    for (i, j) in list(p):
        for o in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if o not in p and 0 <= o[0] < L and 0 <= o[1] < H: q[o] = MAIN_BORD; MAINS[o] = MAIN_BORD
    for (i, j), k in p.items():
        if 0 <= i < L and 0 <= j < H: q[i, j] = MAINS[i, j] = MAIN[k]


def _lame():
    """Épée d'ordonnance à l'horizontale, poing compris ; milieu de la garde en (30, 30)."""
    g = Image.new('RGBA', (64, 64)); p = g.load()
    for i in range(2, 25):
        for d, c in ((-1, 'dfe6f2'), (0, 'b4c0d4'), (1, '5f6c86'), (2, '1e1c28')):
            if i < 23 or d in (-1, 0): p[30 + i, 30 + d] = hx(c)
    for d in range(-3, 4): p[31, 30 + d] = hx('8f9dbb' if d < 1 else '49526e'); p[30, 30 + d] = hx('36405a')
    for i in range(1, 10): p[30 - i, 30] = hx('6a3a24'); p[30 - i, 31] = hx('38160e')
    p[20, 30] = p[20, 31] = hx('8f9dbb')
    return g


def _tourne(g, angle, o=30):
    for _ in range(3): g = E.double(g)
    q = g.load(); a = math.radians(angle); ca, sa = math.cos(a), math.sin(a); n = 64 * 8; r = []
    for i in range(-30, 31):
        for j in range(-30, 31):
            u, v = (i * ca + j * sa + o + .5) * 8, (-i * sa + j * ca + o + .5) * 8
            if 0 <= u < n and 0 <= v < n and q[int(u), int(v)][3]: r.append((i, j, q[int(u), int(v)]))
    return r


_LAMES = {}
def lame(angle):
    """Pixels de l'épée tournée (0 = devant, 90 = vers le sol, -90 = vers le ciel), autour de la garde."""
    if angle not in _LAMES: _LAMES[angle] = _tourne(_lame(), angle)
    return _LAMES[angle]


def poser(im, x, y, pixels):
    for i, j, c in pixels:
        if 0 <= x + i < L and 0 <= y + j < H: im.putpixel((round(x + i), round(y + j)), c)


def cape(im, x, y, angle, lon, phase, amp):
    p = im.load(); a = math.radians(angle); ux, uy = math.cos(a), math.sin(a)
    for px in range(L):
        for py in range(H):
            dx, dy = px - x, py - y; u = (dx * ux + dy * uy) / lon
            if not 0 <= u <= 1.1: continue
            v = -dx * uy + dy * ux - amp * u * math.sin(5 * u - phase); t = v / (3 + 4 * u)
            if abs(t) > 1 or u > 1 + .1 * math.sin(3 * t + phase): continue
            pl = math.sin(4 * t + 1.6 * u + .5 * phase); p[px, py] = hx('1e0a0e') if abs(t) > .86 else CAPE[3 if pl > .6 else 2 if pl > -.1 else 1 if pl > -.8 else 0]


def pose(bassin=(0, 0), penche=0, tete=(0, 0), pieds=((38, 0, 0), (24, 0, 0)), garde=(47, 36), angle=-35, libre=None, vent=(100, 26, 0, 1.5), arme=True, pan=0, regard=TETE, buste=BUSTE, de_face=False, yeux=None, roule=0, mains=None, coudes=(None, 1)):
    """Une pose, dans le repère du sprite 64x64. bassin : décalage depuis le repos ; penche : avancée des épaules ; pieds avant et arrière (x, hauteur, angle) ;
    garde et libre (main arrière, None = deux mains sur l'épée) suivent le bassin ; vent = cape (angle, longueur, phase, ondulation).
    regard : TETE (profil) ou TETE_FACE ; buste : BUSTE (combat) ou BUSTE_34 (debout) ; de_face : buste et jambes de face ; yeux : expression (YEUX) ; mains : forme de la main avant et de la main arrière (FORMES), avec leur direction en degrés si elle ne suit pas l'avant-bras ;
    coudes : côté où plient le coude avant et le coude arrière (1 = vers l'arrière quand la main est basse, -1 = l'inverse) ;
    roule : le corps entier bascule (degrés, négatif = sur le dos), puis on le repose au sol."""
    im = Image.new('RGBA', (L, L)); bx, by = OX + bassin[0], OY + bassin[1]
    b = lambda x, y: (x + bx + round(penche * (35 - y) / 15), y + by)
    ex, ey = b(27, 20); cape(im, ex, ey, *vent)
    g = (garde[0] + bx, garde[1] + by); a = math.radians(angle); prise = lambda k: (g[0] - k * math.cos(a), g[1] - k * math.sin(a))
    md, mg = prise(3.6), prise(7.8) if libre is None else (libre[0] + bx, libre[1] + by)
    if not arme: md = g
    MAINS.clear(); fa, fr = mains or (('poing' if arme else 'ouverte'), 'ouverte'); lire = lambda f, d: (f, d) if isinstance(f, str) else (f[0], (math.cos(math.radians(f[1])), math.sin(math.radians(f[1]))))
    ea, er = (37, 23) if de_face else (35, 26); deux = arme and libre is None                               # deux mains sur l'épée : l'épaule arrière vient vers l'avant
    dr = bras(im, b(28 if deux else er, 21), mg, coudes[1], True)
    if libre is not None: f, d = lire(fr, dr); main(im, *mg, d, f)                        # main arrière seule : elle passe derrière le corps
    pied = lambda q: (OX + q[0], SOL - q[1], q[2])
    jambe(im, (27 + bx, 36 + by), pied(pieds[1]), FOND, *((-1, 2) if de_face else ())); jambe(im, (33 + bx, 36 + by), pied(pieds[0]), CUIR, *((1, 2) if de_face else ()))
    for y in range(35, 51):                                     # pan de tunique : rangées pleines, bordées de sombre
        xs = [x for x, v in PAN if v == y]
        for x in range(min(xs) - 1, max(xs) + 2) if xs else ():
            if y + by < SOL: im.putpixel((round(x - 2 * de_face + bx + pan * (y - 35) / 8), y + by), PAN.get((x, y), hx('3a0a12')))
    for (x, y), c in (BUSTE_FACE if de_face else buste).items(): im.putpixel(b(x, y), c)
    da = bras(im, b(ea, 21), md, coudes[0] or (1 if arme or md[0] > b(ea, 21)[0] + 4 else -1))
    if arme: poser(im, *map(round, g), lame(angle))                 # l'épée passe devant l'avant-bras, les mains devant l'épée
    hx0, hy0 = b(0, 17)
    for (x, y), c in regard.items(): im.putpixel((x + hx0 + tete[0], y + by + tete[1]), c)
    for (x, y), c in (YEUX_FACE if regard is TETE_FACE else YEUX)[yeux].items() if yeux else (): im.putpixel((x + hx0 + tete[0], y + by + tete[1]), c)
    if arme and libre is None: main(im, *mg, (math.cos(a), math.sin(a)), 'poing')
    f, d = lire(fa, (math.cos(a), math.sin(a)) if arme else da); main(im, *md, d, f)
    return rouler(im, roule) if roule else im.crop((0, 0, L, H))


def rouler(im, angle):
    """Corps basculé d'un bloc autour du bassin (pixels nets), le point le plus bas posé sur la ligne des pieds. Pour une chute ou un corps au sol."""
    g = im.crop((CENTRE - 48, 0, CENTRE + 48, 96)); oy = OY + 36
    for _ in range(3): g = E.double(g)
    q = g.load(); a = math.radians(angle); ca, sa = math.cos(a), math.sin(a); p = {}
    for i in range(-60, 61):
        for j in range(-60, 61):
            u, v = (i * ca + j * sa + 48.5) * 8, (-i * sa + j * ca + oy + .5) * 8
            if 0 <= u < 768 and 0 <= v < 768 and q[int(u), int(v)][3]: p[i, j] = q[int(u), int(v)]
    r = Image.new('RGBA', (L, H)); bas = max(j for i, j in p)
    for (i, j), c in p.items():
        if 0 <= CENTRE + i < L and 0 <= SOL - bas + j < H: r.putpixel((CENTRE + i, SOL - bas + j), c)
    return r


def gauche(im): return im.transpose(Image.FLIP_LEFT_RIGHT)


POSES = {
    'garde0': dict(bassin=(0, 3), penche=1, pieds=((42, 0, 0), (20, 0, 0)), garde=(43, 29), angle=-32, vent=(104, 26, 0, 1.5)),
    'garde1': dict(bassin=(0, 4), penche=1, pieds=((42, 0, 0), (20, 0, 0)), garde=(43, 29), angle=-37, vent=(105, 26, 1.5, 1.5)),
    'garde2': dict(bassin=(-1, 4), penche=1, tete=(0, 1), pieds=((42, 0, 0), (20, 0, 0)), garde=(42, 30), angle=-43, vent=(106, 26, 3, 1.5)),
    'garde3': dict(bassin=(-1, 3), penche=1, pieds=((42, 0, 0), (20, 0, 0)), garde=(42, 29), angle=-38, vent=(105, 26, 4.5, 1.5)),
    'elan': dict(bassin=(-4, 8), penche=4, pieds=((41, 0, 0), (18, 0, 25)), garde=(29, 32), angle=168, vent=(98, 25, 1, 1), pan=-1),
    'course1': dict(bassin=(2, 3), penche=7, pieds=((50, 5, -20), (14, 2, 55)), garde=(29, 31), angle=163, vent=(168, 29, 1, 3), pan=-4),
    'course2': dict(bassin=(1, 1), penche=7, pieds=((34, 0, 0), (24, 9, 60)), garde=(28, 30), angle=172, vent=(174, 29, 3, 3), pan=-3),
    'course3': dict(bassin=(2, 3), penche=6, pieds=((50, 4, -20), (13, 3, 55)), garde=(29, 27), angle=-172, vent=(166, 29, 5, 3), pan=-4),
    'haut': dict(bassin=(2, -4), penche=-2, pieds=((43, 8, 20), (20, 5, 45)), garde=(33, 8), angle=-125, vent=(150, 28, 2, 3), pan=-2),
    'frappe': dict(bassin=(5, 4), penche=6, pieds=((50, 0, 0), (18, 0, 35)), garde=(53, 6), angle=12, vent=(200, 28, 4, 3), pan=-4),
    'presse': dict(bassin=(6, 5), penche=6, tete=(0, 1), pieds=((50, 0, 0), (17, 0, 40)), garde=(52, 8), angle=9, vent=(130, 27, 5, 2), pan=-1),
    'repousse': dict(bassin=(-2, -5), penche=-6, tete=(1, 0), pieds=((44, 9, -20), (26, 5, 15)), garde=(44, 10), angle=-75, libre=(11, 31), vent=(35, 24, 1, 3), pan=4),
    'reception': dict(bassin=(-3, 9), penche=5, pieds=((46, 0, -8), (13, 0, 20)), garde=(46, 28), angle=-30, libre=(12, 34), vent=(60, 25, 3, 3), pan=3),
    'bloque': dict(bassin=(-2, 6), penche=-1, tete=(0, 1), pieds=((44, 0, 0), (16, 0, 15)), garde=(46, 34), angle=-82, vent=(110, 26, 2, 1.5)),
    'choc': dict(bassin=(-5, 5), penche=-7, tete=(2, 1), pieds=((44, 2, -25), (15, 0, 10)), garde=(42, 28), angle=-120, vent=(25, 25, 4, 3), pan=5),
    'vole': dict(bassin=(-3, 4), penche=-9, tete=(3, 2), pieds=((52, 5, -35), (30, 0, -15)), garde=(46, 20), arme=False, libre=(42, 27), vent=(15, 26, 5, 3), pan=6),
    'glisse': dict(bassin=(-3, 11), penche=4, tete=(1, 1), pieds=((47, 0, -15), (12, 0, 25)), garde=(44, 40), arme=False, libre=(14, 44), vent=(35, 25, 1, 3), pan=4, mains=(('appui', 30), ('appui', 160))),
    'genou0': dict(bassin=(-1, 14), penche=5, tete=(1, 2), pieds=((43, 0, 0), (15, 0, 55)), garde=(42, 34), arme=False, libre=(25, 44), vent=(100, 24, 2, 1), mains=(('appui', 20), ('appui', 10))),
    'genou1': dict(bassin=(-1, 14), penche=4, tete=(1, 1), pieds=((43, 0, 0), (15, 0, 55)), garde=(42, 34), arme=False, libre=(25, 44), vent=(102, 24, 3.5, 1), mains=(('appui', 20), ('appui', 10))),
    # Duel au crépuscule : échange de coups, chute, relevée, boule de feu.
    'haut2': dict(bassin=(1, -7), penche=-3, pieds=((42, 13, 25), (24, 10, 60)), garde=(31, 7), angle=-140, vent=(155, 28, 2, 3), pan=-2),
    'taille': dict(bassin=(5, 4), penche=6, pieds=((50, 0, 0), (18, 0, 35)), garde=(50, 13), angle=-20, vent=(200, 28, 4, 3), pan=-4),
    'taille2': dict(bassin=(6, 5), penche=7, tete=(0, 1), pieds=((50, 0, 0), (17, 0, 40)), garde=(49, 13), angle=-25, vent=(130, 27, 5, 2), pan=-1),
    'pare2': dict(bassin=(-2, 8), penche=1, tete=(0, 1), pieds=((44, 0, 0), (15, 0, 15)), garde=(42, 30), angle=-62, vent=(110, 26, 2, 1.5)),
    'cede2': dict(bassin=(-3, 7), penche=-2, tete=(1, 1), pieds=((44, 0, 0), (15, 0, 10)), garde=(39, 26), angle=-84, vent=(90, 25, 2.5, 2), pan=1),
    'haut1': dict(bassin=(1, -4), penche=1, pieds=((44, 8, 10), (22, 5, 55)), garde=(36, 15), angle=-112, vent=(162, 28, 1, 3), pan=-3),
    'arme_bas2': dict(bassin=(-3, 9), penche=4, tete=(0, 1), pieds=((42, 0, 0), (15, 0, 25)), garde=(26, 32), angle=148, vent=(112, 26, 3, 2), pan=-1),
    'pare5b': dict(bassin=(-2, 12), penche=2, tete=(0, 1), pieds=((46, 0, 0), (13, 0, 20)), garde=(42, 31), angle=-58, vent=(112, 26, 3.5, 1.5)),
    'recule': dict(bassin=(-3, 4), penche=-5, tete=(1, 0), pieds=((46, 3, -20), (17, 0, 0)), garde=(38, 26), angle=-58, vent=(50, 25, 3, 3), pan=4),
    'arme_bas': dict(bassin=(-2, 9), penche=4, pieds=((42, 0, 0), (15, 0, 25)), garde=(27, 32), angle=158, vent=(120, 26, 2, 2), pan=-1),
    'frappe_bas': dict(bassin=(5, 8), penche=7, tete=(0, 1), pieds=((51, 0, 0), (17, 0, 40)), garde=(48, 34), angle=28, vent=(185, 28, 4, 3), pan=-4),
    'arme_cote': dict(bassin=(-4, 5), penche=-3, pieds=((44, 0, -10), (17, 0, 0)), garde=(37, 13), angle=-118, vent=(70, 25, 1, 3), pan=2),
    'croise': dict(bassin=(5, 6), penche=6, pieds=((51, 0, 0), (17, 0, 35)), garde=(50, 27), angle=-42, vent=(195, 28, 4, 3), pan=-4),
    'croise2': dict(bassin=(6, 8), penche=8, tete=(0, 1), pieds=((51, 0, 0), (15, 0, 45)), garde=(47, 28), angle=-46, vent=(125, 27, 5, 2), pan=-1),
    'pare5': dict(bassin=(-2, 12), penche=2, tete=(0, 1), pieds=((46, 0, 0), (13, 0, 20)), garde=(42, 30), angle=-64, vent=(108, 26, 2, 1.5)),
    'plie5': dict(bassin=(2, 13), penche=-3, tete=(1, 2), pieds=((46, 0, -10), (13, 0, 10)), garde=(39, 29), angle=-74, vent=(30, 25, 4, 3), pan=5),
    'ejecte1': dict(bassin=(-2, 0), penche=-6, tete=(2, 2), pieds=((50, 10, -30), (42, 4, -20)), garde=(50, 14), arme=False, libre=(46, 24), vent=(20, 26, 5, 3), pan=5, roule=-32),
    'ejecte2': dict(bassin=(0, 0), penche=-3, tete=(1, 1), pieds=((44, 6, -20), (36, 0, 0)), garde=(52, 12), arme=False, libre=(44, 10), vent=(75, 26, 1, 3), pan=2, roule=-68),
    'couche0': dict(bassin=(0, 0), tete=(0, 0), pieds=((40, 4, 0), (29, 0, 20)), garde=(43, 36), arme=False, libre=(22, 8), vent=(98, 27, 1, 1), roule=-90),
    'couche1': dict(bassin=(0, 0), tete=(0, 0), pieds=((37, 1, 0), (29, 0, 20)), garde=(39, 38), arme=False, libre=(23, 9), vent=(98, 27, 1.6, 1), roule=-90),
    'assis0': dict(bassin=(-2, 20), penche=-9, tete=(2, 2), pieds=((55, 0, -10), (48, 0, 0)), garde=(39, 37), arme=False, libre=(12, 38), vent=(115, 22, 1, 1), pan=2, mains=(('appui', 8), ('appui', 170))),
    'assis1': dict(bassin=(-1, 19), penche=-3, tete=(2, 3), pieds=((53, 0, 0), (46, 0, 0)), garde=(47, 28), arme=False, libre=(15, 40), vent=(112, 22, 2, 1), pan=2, mains=('ouverte', ('appui', 170))),
    'pousse0': dict(bassin=(-1, 14), penche=8, tete=(1, 3), pieds=((43, 0, 0), (15, 0, 55)), garde=(43, 34), arme=False, libre=(29, 45), vent=(102, 24, 2, 1), mains=(('appui', 20), ('appui', 10))),
    'pousse1': dict(bassin=(-1, 9), penche=9, tete=(1, 3), pieds=((43, 0, 0), (18, 0, 30)), garde=(43, 38), arme=False, libre=(24, 41), vent=(100, 25, 3, 1), mains=(('appui', 20), ('appui', 10))),
    'voute0': dict(bassin=(0, 4), penche=7, tete=(1, 3), pieds=((42, 0, 0), (21, 0, 0)), garde=(41, 40), arme=False, libre=(27, 38), vent=(99, 26, 3.5, 1), mains=(('appui', 35), ('appui', 35))),
    'voute1': dict(bassin=(0, 5), penche=7, tete=(1, 3), pieds=((42, 0, 0), (21, 0, 0)), garde=(41, 39), arme=False, libre=(27, 37), vent=(100, 26, 4.5, 1), mains=(('appui', 35), ('appui', 35))),
    'mage0': dict(bassin=(0, 4), penche=2, pieds=((43, 0, 0), (19, 0, 0)), garde=(51, 24), arme=False, libre=(17, 34), vent=(120, 26, 0, 2), mains=(('paume', -8), 'poing')),
    'mage1': dict(bassin=(0, 5), penche=2, pieds=((43, 0, 0), (19, 0, 0)), garde=(51, 23), arme=False, libre=(17, 33), vent=(150, 28, 1.5, 3), pan=-1, mains=(('paume', -8), 'poing')),
    'mage2': dict(bassin=(0, 5), penche=3, pieds=((44, 0, 0), (18, 0, 0)), garde=(51, 23), arme=False, libre=(16, 33), vent=(165, 29, 3, 3.5), pan=-2, mains=(('paume', -8), 'poing')),
    'mage3': dict(bassin=(0, 6), penche=3, pieds=((44, 0, 0), (18, 0, 0)), garde=(51, 22), arme=False, libre=(16, 33), vent=(172, 30, 4.5, 3.5), pan=-3, mains=(('paume', -8), 'poing')),
    'lance0': dict(bassin=(-3, 6), penche=-4, pieds=((46, 0, -10), (16, 0, 0)), garde=(15, 10), arme=False, libre=(46, 24), vent=(120, 27, 1, 3.5), pan=1, mains=(('paume', -150), 'ouverte')),
    'lance1': dict(bassin=(-4, 7), penche=-6, pieds=((47, 3, -20), (16, 0, 0)), garde=(13, 9), arme=False, libre=(46, 22), vent=(112, 27, 2.5, 3.5), pan=2, mains=(('paume', -150), 'ouverte')),
    'fige0': dict(bassin=(-3, 6), penche=-3, pieds=((46, 0, 0), (16, 0, 0)), garde=(15, 12), arme=False, libre=(44, 27), vent=(104, 26, 3, 2), regard=TETE_FACE, mains=(('ouverte', -120), 'ouverte')),
    # Il se tourne vers la voix, un quart de tour à la fois : la tête (fige0), le buste (tour1), la tête (tour2), le buste (fige1). Dessinées sans retournement à partir de tour1.
    'tour1': dict(bassin=(0, 1), pieds=((38, 0, 0), (21, 0, 0)), garde=(48, 15), arme=False, libre=(17, 33), vent=(48, 27, 3, 3), regard=TETE_FACE, de_face=True, mains=(('ouverte', -60), ('ouverte', 110))),
    'tour2': dict(bassin=(0, 0), pieds=((37, 0, 0), (22, 0, 0)), garde=(48, 21), arme=False, libre=(19, 35), vent=(62, 27, 3.6, 3), de_face=True, mains=(('ouverte', -20), ('ouverte', 100))),
    'fige1': dict(bassin=(0, -1), pieds=((35, 0, 0), (26, 0, 0)), garde=(45, 28), arme=False, libre=(22, 35), vent=(92, 29, 4, 2), buste=BUSTE_34, mains=(('ouverte', 15), ('ouverte', 95))),
    'fige2': dict(bassin=(0, -2), pieds=((35, 0, 0), (26, 0, 0)), garde=(39, 36), arme=False, libre=(22, 36), vent=(100, 30, 5, 1.5), buste=BUSTE_34, mains=(('ouverte', 80), ('ouverte', 95))),
    'fige3': dict(bassin=(0, -2), pieds=((35, 0, 0), (26, 0, 0)), garde=(39, 36), arme=False, libre=(22, 36), vent=(102, 30, 6.2, 1.5), buste=BUSTE_34, mains=(('ouverte', 80), ('ouverte', 95))),
}

if __name__ == '__main__':
    n = 8; c = Image.new('RGB', (110 * n, 90 * math.ceil(len(POSES) / n)), (92, 100, 130))
    for k, (nom, q) in enumerate(POSES.items()):
        im = pose(**q).crop((25, 0, 135, 90)); c.paste(im, (k % n * 110, k // n * 90), im)
    c.resize((c.width * 3, c.height * 3), 0).save(sys.argv[1])
