"""Elodie (forme 2, la bûcheronne) articulée : même principe que tobie_combat.py.
Tête, buste, jupe et fer de hache sont les pixels du sprite validé ; jambes, bras, queue de cheval et manche sont redessinés à chaque pose.
La main arrière tient le bout du manche ; la main avant (`glisse`) coulisse dessus, comme pour fendre du bois.
`pose()` rend (image, repères) : épaule, coude, mains et fer, pour y accrocher les effets.
Usage : python3 outils/combat/elodie_combat.py planche.png   -> toutes les poses de POSES, pour contrôle."""
import math, os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, '..', 'samson'))
import samson as S, variantes as V, estoc as E
hx = S.hx; L, H = 160, 112
OX, OY, SOL = 44, 38, 98                                       # place du sprite 64x64 sur la toile ; SOL : ligne des pieds
CENTRE = OX + 36                                               # milieu du corps au repos
_p = Image.open(os.path.join(ICI, '..', 'sprites-ia', 'elodie-f2.png')).convert('RGBA').load()
_h = lambda c: '%02x%02x%02x' % c[:3]
CHEVEUX = {'060608', '16141c', '2a2634', '463e54', '6e6686'}
VERTS = {'263c12', '44661e', '6c9634', 'acd060', '101a08', '101a08'}
_pris = lambda cond: {(x, y): _p[x, y] for y in range(64) for x in range(64) if _p[x, y][3] and cond(x, y, _h(_p[x, y]))}
TETE = _pris(lambda x, y, c: y <= 27 and (28 if y > 20 else 26) <= x <= 46 or 28 <= y <= 30 and 28 <= x < 34 and c in CHEVEUX or 28 <= y <= 29 and 39 <= x < 43 and c in CHEVEUX)
BUSTE = _pris(lambda x, y, c: (28 <= y <= 33 and 31 <= x <= 44 or 34 <= y <= 42 and 32 <= x <= 41) and c not in CHEVEUX and c not in ('fde4cc', 'c86a52', '7a3428') or 28 <= y < 30 and 37 <= x <= 39)
JUPE = _pris(lambda x, y, c: 43 <= y <= 51 and 32 <= x <= 43 and c in VERTS or 41 <= y <= 43 and 32 <= x <= 42 and c not in ('fde4cc', 'c86a52', '7a3428'))
FER = {(x - 49, y - 28): _p[x, y] for y in range(23, 36) for x in range(49, 62) if _p[x, y][3] and not (y > 33 and x < 51)}
CUIR = V.Matiere('1c0e08', '180c10', '38201e', '643828', '945a34', 'b0703e', 'c88a48')
FOND = V.Matiere('140a0a', '1c0e08', '2a1614', '4a2820', '643828', '74442c', '8a5a34')            # membres du fond, plus sombres
PEAU = V.Matiere('7a3428', 'a04c3c', 'e08c70', 'f4a07c', 'fde4cc', 'fde4cc', 'fde4cc')
PEAUF = V.Matiere('7a3428', '8c4034', 'c86a52', 'e08c70', 'f4b896', 'f4b896', 'f4b896')
MECHE = [hx(c) for c in ('060608', '16141c', '2a2634', '463e54', '6e6686')]
MANCHE = [hx(c) for c in ('1c0e08', '5a3018', '7a4a24', 'a86c38')]
ENERGIE = [hx(c) for c in ('0a2a18', '156034', '2aa044', '6ade50', 'b4f878', 'e6ffb8', 'fbffee')]
BOUT = 25                                                      # du bout du manche au milieu du fer


def jambe(im, hanche, pied, fond):
    """pied = (x, y, angle) : talon levé si angle > 0."""
    x, y, ang = pied; a = math.radians(ang); chev = (x - 4 * math.sin(a), y - 3.4 * math.cos(a)); g = E.pli(hanche, chev, 5.7, 6.2, -1); m = FOND if fond else CUIR
    V.membre(im, [(*hanche, 2.9), (*g, 2.4)], PEAUF if fond else PEAU)
    k = lambda u: (g[0] + u * (chev[0] - g[0]), g[1] + u * (chev[1] - g[1]))
    V.membre(im, [(*k(-.05), 2.7), (*k(.3), 2.6)], m); V.membre(im, [(*k(.2), 2.4), (*chev, 1.9)], m)
    V.membre(im, [(chev[0] - .8, chev[1] + 1.6, 1.8), (x + 3.6, y - 1 + (ang < 0) * ang / 14, 1.4)], m)


def bras(im, epaule, main, sens, fond=False):
    c = E.pli(epaule, main, 8, 8.4, sens)
    V.membre(im, [(*epaule, 2.3), (*c, 1.9)], PEAUF if fond else PEAU); V.membre(im, [(*c, 2.1), (*main, 1.6)], FOND if fond else CUIR)
    return c


_HACHES = {}
def hache(angle, vif=0):
    """Pixels de la hache autour du bout du manche. angle : direction du manche (0 = devant, -90 = vers le ciel) ; le tranchant est du côté où l'on frappe.
    vif 1 à 3 : l'énergie gagne le fer."""
    if (angle, vif) not in _HACHES:
        n = 64; g = Image.new('RGBA', (n, n)); q = g.load()     # dessinée manche vers le haut, bout du manche en (22, 48)
        for i in range(-3, BOUT + 4):
            for d in (-1, 0, 1): q[22 + d, 48 - i] = MANCHE[0 if d == 1 or i == -3 else 1 if d == -1 else 2 if i % 7 else 3]
        for (x, y), c in FER.items(): q[23 + x, 48 - BOUT + y] = c
        for x in range(21, 24): q[x, 48 - BOUT - 4] = MANCHE[0]
        if vif:
            for x in range(n):
                for y in range(n):
                    c = q[x, y]; k = sum(c[:3]) / 765
                    if c[3] and y < 48 - BOUT + 9: q[x, y] = ENERGIE[min(6, int((.3, 1.4, 2.4)[vif - 1] + 5.2 * k))]
        a = angle + 90
        for _ in range(3): g = E.double(g)
        q = g.load(); r = math.radians(a); ca, sa = math.cos(r), math.sin(r); l = []
        for i in range(-42, 43):
            for j in range(-42, 43):
                u, v = (i * ca + j * sa + 22.5) * 8, (-i * sa + j * ca + 48.5) * 8
                if 0 <= u < n * 8 and 0 <= v < n * 8 and q[int(u), int(v)][3]: l.append((i, j, q[int(u), int(v)]))
        _HACHES[angle, vif] = l
    return _HACHES[angle, vif]


def queue(im, x, y, angle, courbe, phase):
    """Queue de cheval : une mèche épaisse en trois segments, avec son anneau d'or."""
    p = im.load(); px, py, a = x, y, math.radians(angle); pts = [(x, y)]
    for k in range(14): px += math.cos(a); py += math.sin(a); a += math.radians(courbe) / 14; pts.append((px, py))
    for k, (u, v) in enumerate(pts):
        w = (2.6, 3, 3.2, 3.4, 3.2, 2.4, 1.6, 1.8, 2.6, 3, 3, 2.6, 2, 1.2, .8)[k]
        for i in range(-4, 5):
            for j in range(-4, 5):
                if math.hypot(i, j) <= w and 0 <= u + i < L and 0 <= v + j < H:
                    s = math.sin(1.9 * (i - j * .4) + k * .7 + phase); p[round(u + i), round(v + j)] = MECHE[0 if math.hypot(i, j) > w - .7 and j > 0 else 3 if s > .82 and j < 1 else 2 if s > .2 else 1]
    u, v = pts[7]; E.points(im, u, v, [(-1, 0, hx('ffc818')), (0, 0, hx('fff4b4')), (1, 0, hx('ffc818')), (0, 1, hx('8c4a00')), (-1, 1, hx('8c4a00')), (0, -1, hx('ffc818'))])


# Expressions : quelques pixels posés sur les yeux (le plus proche, puis l'autre). plisse : effort ; ferme : crispé au moment d'un choc ; grand : surprise ; clos : paupières baissées.
IRIS, _n, _p, _b = hx('8a5426'), hx('140909'), hx('fde4cc'), hx('fff6e8')
_yeux = lambda t, loin: {**{(35 + i, 20 + j): {'n': _n, 'p': _p, 'b': _b, 'i': IRIS}[c] for j, l in enumerate(t.split()) for i, c in enumerate(l) if c != '.'}, **loin}
YEUX = {'plisse': _yeux('nnnn nnnn pnii', {(41, 22): _n, (42, 22): _n}), 'ferme': _yeux('nppp nnpp ppnp nnpp', {(41, 21): _n, (41, 22): _p, (40, 22): _n, (40, 23): _p, (41, 23): _n}),
        'grand': _yeux('nnnn bnbp bnip pppp', {(41, 21): _n, (41, 22): hx('263c12')}), 'clos': _yeux('nppp pppp nnnn', {(41, 22): _p, (42, 22): _n, (40, 23): _n, (41, 23): _n})}


def pose(bassin=(0, 0), penche=0, tete=(0, 0), pieds=((41, 0, 0), (29, 0, 0)), bout=(47, 40), angle=-60, glisse=8, libre=None, cheveux=(120, 20, 0), jupe=0, vif=0, yeux=0, devant=True, expr=None):
    """bassin : décalage depuis le repos ; penche : avancée des épaules ; pieds avant et arrière (x, hauteur, angle) ;
    bout : main arrière, au bout du manche ; glisse : distance de la main avant sur le manche ; libre : la main avant lâche et va là.
    cheveux = (angle, courbure, phase) ; devant=False : la hache passe derrière la tête."""
    im = Image.new('RGBA', (L, L)); bx, by = OX + bassin[0], OY + bassin[1]
    b = lambda x, y: (x + bx + round(penche * (43 - y) / 15), y + by + round(abs(penche) * max(0, 43 - y) / 60))
    m1 = (bout[0] + bx, bout[1] + by); a = math.radians(angle); m2 = (m1[0] + glisse * math.cos(a), m1[1] + glisse * math.sin(a)); ma = (libre[0] + bx, libre[1] + by) if libre else m2
    hx0, hy0 = b(0, 28); hy0 -= 28; tx, ty = hx0 + tete[0], hy0 + tete[1]
    arme = lambda: [im.putpixel((round(m1[0]) + i, round(m1[1]) + j), c) for i, j, c in hache(angle, vif) if 0 <= round(m1[0]) + i < L and 0 <= round(m1[1]) + j < H]
    main = lambda q, m: E.points(im, round(q[0]), round(q[1]), [(i, j, m[4 if j < 0 and i < 1 else 3 if j < 1 else 1]) for i in (-1, 0, 1) for j in (-1, 0, 1)])
    queue(im, 29 + tx, 22 + ty, *cheveux)
    if not devant: arme()
    front = libre and libre[1] < 26                               # la main au front passe devant le visage
    if not front: bras(im, b(42, 32), ma, 1 if ma[1] > b(42, 32)[1] - 6 else -1, True)               # bras du fond : la main avant
    if not devant: main(ma, PEAUF)
    pied = lambda q: (OX + q[0], SOL - q[1], q[2])
    jambe(im, (39 + bx, 47 + by), pied(pieds[0]), True); jambe(im, (34 + bx, 47 + by), pied(pieds[1]), False)
    for (x, y), c in JUPE.items(): im.putpixel((round(x + bx + jupe * max(0, y - 43) / 7), y + by), c)
    for (x, y), c in BUSTE.items(): im.putpixel(b(x, y), c)
    if devant:
        arme()
        if not front: main(ma, PEAUF)
    haut = m1[1] < b(33, 31)[1] - 4
    e = b(34, 32)
    for (x, y), k in TETE.items(): im.putpixel((x + tx, y + ty), k)
    for (x, y), k in YEUX[expr].items() if expr and yeux < 2 else (): im.putpixel((x + tx, y + ty), ENERGIE[4] if yeux and k == IRIS else k)
    if yeux and (yeux == 2 or not expr):                                                    # regard qui s'allume ; 2 : version du gros plan, frange fermée, sans taches de rousseur
        for x in (36, 37, 38): im.putpixel((x + tx, 22 + ty), ENERGIE[4 if yeux == 1 else 3])
        for q in ((34, 20), (35, 20), (36, 20), (37, 20), (34, 21)) if yeux == 2 else (): im.putpixel((q[0] + tx, q[1] + ty), hx('2a2634'))
        for q, k in {(35, 23): 'fde4cc', (37, 23): 'fde4cc', (36, 24): 'fde4cc', (36, 21): 'e6ffb8', (37, 21): 'e6ffb8', (36, 22): '0a2a18', (37, 22): '0a2a18', (38, 22): '0a2a18'}.items() if yeux == 2 else (): im.putpixel((q[0] + tx, q[1] + ty), hx(k))
    c = bras(im, e, m1, -1 if haut else 1)
    if front: bras(im, b(42, 32), ma, -1, True); main(ma, PEAUF)
    for i, j, k in ((-2, -1, '44661e'), (-1, -2, '6c9634'), (0, -2, 'acd060'), (1, -2, '6c9634'), (-2, 0, '263c12'), (-1, -1, '6c9634'), (0, -1, '6c9634'), (1, -1, '6c9634'), (2, -1, '44661e'), (-1, 0, '44661e'), (0, 0, '6c9634'), (1, 0, '44661e'), (-2, 1, '263c12'), (-1, 1, '263c12'), (0, 1, '44661e'), (1, 1, '263c12')):
        im.putpixel((round(e[0]) + i, round(e[1]) + j), hx(k))                          # manche courte du capuchon vert
    main(m1, PEAU)
    fer = (m1[0] + BOUT * math.cos(a), m1[1] + BOUT * math.sin(a)); t = (fer[0] - 9 * math.sin(a), fer[1] + 9 * math.cos(a))
    return im.crop((0, 0, L, H)), dict(epaule=e, coude=c, main=m1, main2=ma, fer=fer, tranchant=t)


G = dict(pieds=((44, 0, 0), (27, 0, 0)))                        # appuis de travail
POSES = {
    'repos0': dict(bout=(43, 41), angle=-62, glisse=9, cheveux=(125, 25, 0)),
    'repos1': dict(bassin=(0, 1), bout=(43, 41), angle=-61, glisse=9, cheveux=(122, 25, .5)),
    'leve': dict(bassin=(0, 1), **G, bout=(43, 36), angle=-85, glisse=14, cheveux=(118, 20, 1)),
    'arme1': dict(bassin=(-1, 1), penche=-2, **G, bout=(30, 15), angle=-128, glisse=9, cheveux=(130, 25, 1), devant=False),
    'frappe1': dict(bassin=(2, 3), penche=5, tete=(0, 1), pieds=((44, 0, 0), (27, 0, 15)), bout=(48, 32), angle=-14, glisse=5, cheveux=(195, -40, 2), jupe=-2),
    'rebond': dict(bassin=(0, 2), penche=1, tete=(-1, 0), **G, bout=(47, 31), angle=-42, glisse=6, cheveux=(100, 30, 3), jupe=1),
    'secoue': dict(bassin=(0, 1), tete=(0, 1), **G, bout=(45, 37), angle=-52, glisse=8, cheveux=(112, 25, 3.5)),
    'arme2': dict(bassin=(-3, 2), penche=-4, pieds=((44, 0, -12), (26, 0, 0)), bout=(28, 14), angle=-146, glisse=7, cheveux=(125, 30, 1), jupe=1, devant=False),
    'frappe2': dict(bassin=(3, 4), penche=7, tete=(0, 1), pieds=((46, 0, 0), (26, 0, 30)), bout=(48, 34), angle=-10, glisse=4, cheveux=(200, -45, 2), jupe=-3),
    'tire1': dict(bassin=(-1, 4), penche=1, pieds=((46, 0, 0), (25, 0, 0)), bout=(52, 34), angle=-10, glisse=7, cheveux=(115, 25, 2.5), jupe=1),
    'tire2': dict(bassin=(1, 5), penche=-4, tete=(-1, 1), pieds=((46, 0, -10), (24, 0, 0)), bout=(50, 33), angle=-13, glisse=10, cheveux=(75, 30, 3), jupe=2),
    'libere': dict(bassin=(-2, 2), penche=-4, tete=(-1, 0), pieds=((44, 2, -15), (22, 0, 0)), bout=(45, 34), angle=-48, glisse=10, cheveux=(40, 60, 4), jupe=3),
    'souffle0': dict(bassin=(-1, 1), penche=2, tete=(0, 1), bout=(46, 38), angle=30, glisse=6, libre=(40, 38), cheveux=(105, 15, 0)),
    'souffle1': dict(bassin=(-1, 2), penche=2, tete=(0, 1), bout=(46, 38), angle=30, glisse=6, libre=(40, 38), cheveux=(105, 15, .6)),
    'essuie': dict(bassin=(-1, 1), penche=0, bout=(46, 38), angle=30, glisse=6, libre=(42, 18), cheveux=(110, 20, 1)),
    'ancre0': dict(bassin=(-1, 4), penche=2, tete=(0, 1), pieds=((47, 0, 0), (24, 0, 0)), bout=(41, 38), angle=-50, glisse=9, cheveux=(110, 20, 0)),
    'ancre1': dict(bassin=(-1, 5), penche=2, tete=(0, 1), pieds=((47, 0, 0), (24, 0, 0)), bout=(41, 38), angle=-50, glisse=9, cheveux=(150, -40, 1), jupe=-1),
    'ancre2': dict(bassin=(-1, 5), penche=2, tete=(0, 1), pieds=((47, 0, 0), (24, 0, 0)), bout=(41, 38), angle=-50, glisse=9, cheveux=(168, -60, 2), jupe=-2),
    'monte': dict(bassin=(-2, 3), penche=-1, pieds=((47, 0, 0), (24, 0, 0)), bout=(41, 17), angle=-104, glisse=9, cheveux=(150, -30, 3), jupe=-1),
    'arme3': dict(bassin=(-5, 4), penche=-6, tete=(0, 0), pieds=((46, 3, -20), (23, 0, 0)), bout=(27, 13), angle=-162, glisse=6, cheveux=(165, -50, 1), jupe=1, devant=False),
    'arme3b': dict(bassin=(-5, 5), penche=-6, tete=(0, 0), pieds=((46, 4, -24), (23, 0, 0)), bout=(27, 13), angle=-166, glisse=6, cheveux=(160, -50, 1.5), jupe=1, devant=False),
    'passe': dict(bassin=(1, 1), penche=3, pieds=((49, 2, -10), (25, 0, 25)), bout=(46, 14), angle=-70, glisse=5, cheveux=(190, -20, 2), jupe=-2),
    'frappe3': dict(bassin=(5, 7), penche=10, tete=(0, 2), pieds=((51, 0, 0), (22, 0, 50)), bout=(47, 41), angle=4, glisse=4, cheveux=(205, -30, 2), jupe=-4),
    'tient3': dict(bassin=(5, 8), penche=10, tete=(0, 2), pieds=((51, 0, 0), (21, 0, 50)), bout=(47, 40), angle=4, glisse=4, cheveux=(235, -80, 3), jupe=-5),
    'apres0': dict(bassin=(5, 8), penche=9, tete=(0, 2), pieds=((51, 0, 0), (22, 0, 45)), bout=(47, 40), angle=4, glisse=4, cheveux=(150, -20, 4), jupe=-2),
    'apres1': dict(bassin=(5, 7), penche=8, tete=(0, 1), pieds=((51, 0, 0), (22, 0, 40)), bout=(47, 41), angle=4, glisse=4, cheveux=(115, 10, 5)),
    'releve': dict(bassin=(2, 3), penche=3, tete=(0, 1), pieds=((47, 0, 0), (26, 0, 10)), bout=(44, 39), angle=-25, glisse=9, cheveux=(110, 20, 5.5)),
    'epaule0': dict(bassin=(1, 0), penche=-1, bout=(45, 36), angle=-150, glisse=6, libre=(40, 43), cheveux=(122, 25, 0), devant=False),
    'epaule1': dict(bassin=(1, 1), penche=-1, bout=(45, 36), angle=-150, glisse=6, libre=(40, 43), cheveux=(119, 25, .6), devant=False),
    # Duel au crépuscule : garde, parades, frappes, garde magique.
    'combat0': dict(bassin=(0, 2), pieds=((46, 0, 0), (26, 0, 0)), bout=(41, 41), angle=-48, glisse=10, cheveux=(125, 25, 0)),
    'combat1': dict(bassin=(0, 3), pieds=((46, 0, 0), (26, 0, 0)), bout=(41, 41), angle=-46, glisse=10, cheveux=(121, 25, .7)),
    'para_arme': dict(bassin=(-2, 5), penche=2, pieds=((46, 0, 0), (25, 0, 0)), bout=(37, 40), angle=-20, glisse=11, cheveux=(105, 25, 1)),
    'para_haut': dict(bassin=(0, 2), penche=-3, tete=(-1, 0), pieds=((46, 0, 0), (24, 0, 12)), bout=(43, 27), angle=-52, glisse=10, cheveux=(85, 30, 2), jupe=1),
    'para_tient': dict(bassin=(-1, 4), penche=-4, tete=(-1, 1), pieds=((46, 0, 0), (23, 0, 0)), bout=(42, 27), angle=-54, glisse=10, cheveux=(75, 30, 2.6), jupe=2),
    'mi_arme': dict(bassin=(-3, 3), penche=-4, pieds=((45, 0, -10), (25, 0, 0)), bout=(29, 25), angle=-172, glisse=8, cheveux=(80, 30, 1), jupe=1, devant=False),
    'mi_frappe': dict(bassin=(4, 4), penche=6, tete=(0, 1), pieds=((48, 0, 0), (25, 0, 30)), bout=(48, 28), angle=-12, glisse=5, cheveux=(200, -45, 2), jupe=-3),
    'bas_arme': dict(bassin=(-1, 3), pieds=((46, 0, 0), (25, 0, 0)), bout=(41, 27), angle=-95, glisse=9, cheveux=(120, 25, 1)),
    'bas_pare': dict(bassin=(1, 6), penche=5, tete=(0, 1), pieds=((47, 0, 0), (24, 0, 15)), bout=(46, 31), angle=16, glisse=8, cheveux=(180, -40, 2), jupe=-2),
    'croise': dict(bassin=(5, 4), penche=6, pieds=((50, 0, 0), (25, 0, 35)), bout=(46, 28), angle=-32, glisse=8, cheveux=(200, -40, 2), jupe=-3),
    'croise2': dict(bassin=(6, 6), penche=8, tete=(0, 1), pieds=((50, 0, 0), (23, 0, 40)), bout=(44, 29), angle=-36, glisse=8, cheveux=(130, 10, 3), jupe=-1),
    'recul': dict(bassin=(-3, 6), penche=2, tete=(0, 1), pieds=((47, 2, -20), (21, 0, 10)), bout=(41, 38), angle=-40, glisse=9, cheveux=(50, 35, 3), jupe=3),
    'bond': dict(bassin=(1, -8), penche=0, pieds=((47, 14, 20), (28, 12, 60)), bout=(33, 13), angle=-140, glisse=6, cheveux=(185, -20, 2), jupe=-2, devant=False),
    'frappe5': dict(bassin=(5, 4), penche=9, tete=(0, 1), pieds=((52, 0, 0), (24, 0, 45)), bout=(48, 29), angle=-10, glisse=5, cheveux=(205, -30, 2), jupe=-4),
    'tient5': dict(bassin=(6, 6), penche=10, tete=(0, 2), pieds=((52, 0, 0), (23, 0, 50)), bout=(48, 36), angle=8, glisse=5, cheveux=(230, -80, 3), jupe=-5),
    'suit5': dict(bassin=(4, 5), penche=6, tete=(0, 1), pieds=((51, 0, 0), (25, 0, 30)), bout=(46, 38), angle=20, glisse=6, cheveux=(130, 0, 4), jupe=-1),
    'toise0': dict(bassin=(0, 0), penche=-2, tete=(-1, 0), pieds=((43, 0, 0), (29, 0, 0)), bout=(45, 37), angle=38, glisse=8, libre=(38, 41), cheveux=(118, 22, 0)),
    'toise1': dict(bassin=(0, 1), penche=-2, tete=(-1, 0), pieds=((43, 0, 0), (29, 0, 0)), bout=(45, 36), angle=38, glisse=8, libre=(38, 41), cheveux=(114, 22, .7)),
    'mage0': dict(bassin=(-1, 5), penche=3, pieds=((49, 0, 0), (23, 0, 0)), bout=(38, 40), angle=-30, glisse=11, cheveux=(140, 10, 0)),
    'mage1': dict(bassin=(-1, 5), penche=3, pieds=((49, 0, 0), (23, 0, 0)), bout=(38, 40), angle=-29, glisse=11, cheveux=(165, -20, 1.2), jupe=-1),
    'mage2': dict(bassin=(-1, 6), penche=3, pieds=((49, 0, 0), (23, 0, 0)), bout=(38, 40), angle=-29, glisse=11, cheveux=(175, -30, 2.4), jupe=-2),
}

if __name__ == '__main__':
    n = 8; c = Image.new('RGB', (110 * n, 105 * math.ceil(len(POSES) / n)), (92, 120, 130))
    for k, (nom, q) in enumerate(POSES.items()):
        im = pose(**q)[0].crop((38, 0, 148, 105)); c.paste(im, (k % n * 110, k // n * 105), im)
    c.resize((c.width * 3, c.height * 3), 0).save(sys.argv[1])
