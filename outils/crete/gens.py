"""Les habitants de Combe-aux-Hêtres quand la cloche sonne (chapitre 2, dernière image) : tous dessinés comme dans l'image du village
(`habitant` de ../village/pinceaux_foret.py), tous en mouvement. Chacun lève la tête, puis court vers la place ; là, on s'agite et on appelle ceux qui arrivent.
Redessine le village de ../village/combe_aux_hetres.py sans ses promeneurs, puis y fait courir les habitants, derrière les arbres et les maisons quand il faut.
Usage : python3 gens.py DOSSIER   -> village-000.png… (560 x 308, 15 images par seconde) et lanternes.json, à donner à combe.py"""
import json, math, os, sys
from multiprocessing import Pool
ICI = os.path.dirname(os.path.abspath(__file__)); VIL = os.path.join(ICI, '..', 'village'); sys.path.insert(0, VIL)
CX, CY, L, H = 400, 170, 560, 308; PAS = 1000 / 15; DEBUT, FIN = 8533.3, 12800.; TOUR = FIN - DEBUT; N = round(FIN / PAS); VIT = .064
_arg, sys.argv = sys.argv, ['x', '/tmp/combe-gens']
_src = open(os.path.join(VIL, 'combe_aux_hetres.py')).read().split('# ---------------- assemblage')
_g = {'__name__': 'combe', '__file__': os.path.join(VIL, 'combe_aux_hetres.py')}; exec(compile(_src[0], 'combe', 'exec'), _g)
habitant, copie, hexa, R, ENCRE, Toile = (_g[k] for k in 'habitant copie hexa R ENCRE Toile'.split())
_n = len(_g['OBJ']); _places = {(x, y) for _, x, y in _g['G']} | {(778, 183), (838, 179), (467, 343)}
_g['OBJ'][:] = [o for o in _g['OBJ'] if not (o[4] and (o[1], o[2]) in _places)]; assert _n - len(_g['OBJ']) == len(_g['G']) + 5, (_n, len(_g['OBJ']))

# robe, cheveux, jupe, tablier, chapeau ; départ (ms), trajet dans l'image du village (960 x 540) ; lanterne
ROUTE = [(820, 311), (780, 305), (730, 305), (700, 306), (662, 318), (636, 322)]; SUD = [(852, 436), (800, 432), (750, 422), (712, 413), (680, 389), (658, 369), (646, 338), (636, 322)]
GENS = [
    # du bout du village, chassés par l'herbe : lanterne à la main
    (('85353a', '5a392e', 0, None, None), 0, ROUTE + [(596, 330), (548, 334)], 1), (('b05880', 'c58227', 1, None, None), 700, ROUTE + [(600, 336), (566, 346)], 0),
    (('8b5f42', None, 0, None, 'd3ab61'), 0, SUD + [(596, 328), (532, 326)], 1), (('6488ac', '7a4a34', 1, 'fffaf4', None), 420, SUD + [(598, 334), (552, 350)], 0), (('4c566e', 'a09590', 0, None, None), 1100, SUD + [(600, 338), (572, 334)], 1),
    # sortis des maisons voisines
    (('a94f48', '432a26', 1, None, None), 500, [(640, 330), (600, 330), (520, 344)], 0), (('41664c', None, 0, None, '5d402c'), 900, [(668, 312), (640, 322), (600, 326), (506, 330)], 0), (('d9a84a', '5a392e', 1, 'f4ece0', None), 1500, [(604, 316), (590, 328), (538, 344)], 0),
    # déjà sur la place : ils se regroupent autour du Grand Hêtre
    (('44648a', '2e1c26', 0, None, None), 350, [(446, 330), (474, 338)], 0), (('d57c9e', '5a392e', 1, None, None), 250, [(504, 344), (490, 348)], 0), (('6e4734', None, 0, None, '5d402c'), 450, [(576, 300), (580, 324), (518, 352)], 0), (('5a8560', '5a392e', 1, 'f4ece0', None), 600, [(540, 336), (504, 354)], 0),
    (('6488ac', 'c58227', 0, None, None), 300, [(470, 398), (472, 372), (478, 354)], 0),
]
def longueur(ch): return sum(math.dist(a, b) for a, b in zip(ch, ch[1:]))
def sur(ch, s):
    for a, b in zip(ch, ch[1:]):
        l = math.dist(a, b)
        if s <= l: return a[0] + (b[0] - a[0]) * s / l, a[1] + (b[1] - a[1]) * s / l, b[0] - a[0]
        s -= l
    return *ch[-1], 0
def dessin(tenue, pose, lampe):
    """pose : 0 debout, 1 à 4 course, 5 bras levés, 6 un bras levé."""
    robe, ch, jupe, tab, chap = tenue; t = habitant(robe, ch or '5a392e', jupe=bool(jupe), tablier=tab, chapeau=chap); a = Toile(22, 28, 10, 22); a.coller(t, 0, 0); a = copie(a, a.a.copy()); p, c, b = hexa('eec39a'), hexa(robe), R['bois'][1]
    if 1 <= pose <= 4:                                        # les jambes s'ouvrent et se croisent, le bas de la robe suit
        a.a[a.oy - 2:a.oy + 1] = 0; k = (pose - 1) % 4
        for x0, x1 in (((-2, -5), (1, 3)), ((-1, -2), (0, 1)), ((1, -4), (-2, 3)), ((0, 1), (-1, -2)))[k]: a.ligne(x0, -2, x1, 0 if x1 > 0 or k % 2 else -1, b); a.pt(x1 + 1, 0 if x1 > 0 or k % 2 else -1, ENCRE)
    if pose in (5, 6):
        for s in ((-1, 1) if pose == 5 else (1,)): a.a[a.oy - 7:a.oy - 3, a.ox + 3 * s] = 0; a.ligne(3 * s, -8, 4 * s, -12, c); a.pt(4 * s, -13, p); a.pt(4 * s, -14, p)
    if lampe: a.rect(-5, -5, -4, -3, hexa('ffe282')); a.pt(-5, -6, ENCRE); a.pt(-4, -6, ENCRE); a.pt(-3, -5, p)
    return a
def miroir(a): q = Toile(a.w, a.a.shape[0], a.w - 1 - a.ox, a.oy); q.a[:] = a.a[:, ::-1]; return q
_d = {}
def tire(i, pose, sens):
    k = i, pose, sens
    if k not in _d: a = dessin(GENS[i][0], pose, GENS[i][3]); _d[k] = miroir(a) if sens < 0 and not GENS[i][3] or sens > 0 and GENS[i][3] else a
    return _d[k]
def etat(i, t):
    """(x, y, hauteur du pas, dessin) de l'habitant i à l'instant t."""
    _, dep, ch, _ = GENS[i]; dep += 300; q = t - dep; l = longueur(ch)
    if q < 0: x, y, _ = sur(ch, 0); p = 6 if q > -420 and i % 2 else 0; return x, y, int(q / 210) % 2 if q > -420 else 0, tire(i, p, -1 if ch[1][0] < x else 1)     # la cloche : on sursaute
    if q * VIT < l:
        x, y, dx = sur(ch, q * VIT); k = int(q / 95) % 4; return x, y, int(k % 2 == 1), tire(i, 1 + k, 1 if dx >= 0 else -1)
    x, y = ch[-1]; f = int((t - DEBUT + 1e-3) / (TOUR / 16) + i * 3) % 16                      # arrivé : il s'agite, appelle, se retourne (une boucle = 16 temps)
    p = (0, 0, 6, 6, 5, 6, 0, 0, 0, 5, 6, 5, 0, 0, 6, 0)[f]; sens = (1 if x < 520 else -1) * (-1 if f in (7, 8, 12, 13) else 1); return x, y, (0, 1, 0, 1, 1, 0, 1, 0)[f % 8], tire(i, p, sens)
T_ = [0.]
for i in range(len(GENS)):
    def bouge(P, j, i=i): x, y, saut, t = etat(i, T_[0]); bouge_y = round(y); o = OBJET[i]; return round(x) - o[1], bouge_y - o[2] - saut, t
    _g['poser'](tire(i, 0, 1), round(GENS[i][2][0][0]), round(GENS[i][2][0][1]), bouge=bouge)
OBJET = list(_g['OBJ'][-len(GENS):])
exec(compile('#' + _src[1].split('img = dessiner(0)')[0].replace('i / NB_IMAGES', 'TEMPS / 4266.7', 1), 'combe2', 'exec'), _g)
def rendre(k):
    t = k * PAS; T_[0] = t; _g['TEMPS'] = t % 4266.7; _g['dessiner'](int(t / 133.34) % 32).crop((CX, CY, CX + L, CY + H)).save(f'{OUT}/village-{k:03d}.png')
    return [(round(x) - CX, round(y) - CY) for x, y, _, _ in (etat(i, t) for i in range(len(GENS)) if GENS[i][3])]
assert all(d + 300 + longueur(ch) / VIT < DEBUT for _, d, ch, _ in GENS)      # tout le monde est arrivé quand la boucle commence
if __name__ == '__main__':
    OUT = _arg[1]; os.makedirs(OUT, exist_ok=True); l = [int(v) for v in _arg[2:]] or range(N)
    with Pool(4) as p: r = p.map(rendre, l, chunksize=4)
    json.dump(r, open(f'{OUT}/lanternes.json', 'w'))
