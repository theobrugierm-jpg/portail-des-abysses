"""Décor de la crête (chapitre 2, scènes 1 et 6) : d'un replat de roche, toute la forêt de Vervaille en contrebas.
Le même endroit sert deux fois : au matin (la tache noire entoure le vieux hêtre) et au soir du lendemain (elle touche les champs du village).
Mêmes repères que ../faille/camp.py : scène de 320 x 180 dans un décor de 560 x 308. Demande numpy, Pillow et scipy.
Usage : python3 crete.py dossier [matin|soir]   -> image de contrôle ; `crete(n, 'matin')` donne l'image n (0 à 15) de la boucle."""
import math, os, random, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'faille')]
import camp as K
from pin import pin
from camp import B, D, Toile, rampe, hx, X0, Y0, L, H, SX, SY, P, piece, ligne, ombre
rgb = lambda s: np.array([hx(c) for c in s.split()], float)
HORIZON = 58
MOMENTS = {
    'matin': dict(ciel=rgb('6cb4e0 86c6e8 a4d6ee c0e4f0 dcf0ee f4f4dc'), brume=rgb('b4d8e0')[0], nuage=rgb('a8c4dc d4e4ee ffffff'), mont=(rgb('8cb0cc a4c4da'), rgb('6c94b4 84acc4')), neige=rgb('e8f4f8')[0],
                  tache=(208, 98, 50, 10.5), long=1., voile=np.array([1., 1., 1.]), soleil=None),
    'soir': dict(ciel=rgb('4c4a86 7a5c98 b0709c dc8c90 f4b088 fcd898'), brume=rgb('d8a09c')[0], nuage=rgb('8c5c8c d88c94 fcc8a4'), mont=(rgb('8c6c9c a47ca4'), rgb('6c5488 84649a')), neige=rgb('f4c0b0')[0],
                 tache=(168, 98, 176, 25), long=1., voile=np.array([.86, .74, .84]), soleil=(104, 47))}
# feuillages : hêtraie claire, hêtraie, chênes sombres, sapins ; puis la forêt noircie
ARBRES = [rgb('1e4c3a 2e6c42 4c8e48 7cb450 b0d468'), rgb('1a443c 26603e 3e8046 66a44e 98c860'), rgb('163a3a 1e503e 306c44 50904c 80b45a'), rgb('14323a 1a443e 285a44 3e7650 609860')]
MORTS = rgb('0a0812 151020 231a34 372a50 54427a')
VILLAGE = (54, 77)


def ciel(m, n):
    a = np.zeros((H, L, 3)); c = np.array([m['ciel'][min(int(i / 3), 4)] * (1 - i % 3 / 3) + m['ciel'][min(int(i / 3) + 1, 5)] * (i % 3 / 3) for i in range(16)]); v = np.clip((SY + 24) / (HORIZON + 26), 0, .999) * (len(c) - 1) + (.5 - .5 * ((SX + SY) % 2)) * .3; a[:] = c[np.clip(np.round(v), 0, len(c) - 1).astype(int)]
    if m['soleil']:
        d = np.hypot(SX - m['soleil'][0], SY - m['soleil'][1]); a[d < 40] = a[d < 40] * .6 + rgb('fce4a4')[0] * .4; a[d < 24] = a[d < 24] * .4 + rgb('fcecb4')[0] * .6; a[d < 13] = rgb('fff8d8')[0]
    r = random.Random(4)
    for x, y, w in ((-70, 26, 58), (70, 12, 42), (214, 30, 70), (352, 14, 60), (424, 38, 40), (-16, 46, 34), (138, 45, 30)):       # cumulus : base plate, sommet en boules, trois tons
        b = np.zeros((H, L)) - 9
        for i in range(9): u = (i - 4) / 4.5; R = w * .24 * (1.05 - .6 * abs(u)) * r.uniform(.8, 1.25); cx, cy = x + u * w * .62, y - R * .55; b = np.maximum(b, 1 - np.hypot((SX - cx) / R, (SY - cy) / (R * .8)))
        k = (b > 0) & (SY < y); t = b + (y - SY) / (w * .42); a[k] = m['nuage'][0]; a[k & (t > .30)] = m['nuage'][1]; a[k & (t > .62)] = m['nuage'][2]
    return a


def monts(a, m):
    """Deux rangs de montagnes, très loin : les Cimes-Grises, avec leur neige."""
    for rang, (g, haut, pas) in enumerate(((7, 38, 74), (12, 17, 44))):
        r = random.Random(g); s = [(x + r.uniform(-14, 14), haut * r.uniform(.45, 1.15)) for x in range(-150, 480, pas)]
        y = np.full(L, 999.); qui = np.zeros(L, int); xs = np.arange(L) - X0
        for i, (cx, h) in enumerate(s): q = HORIZON + 3 - h + np.abs(xs - cx) * (.62 if rang == 0 else .46) + 1.5 * np.sin(xs * .5 + i) + 1.1 * np.sin(xs * .23 + 2 * i); qui[q < y] = i; y = np.minimum(y, q)
        c = np.array([p[0] for p in s])[qui][None]; h = np.array([p[1] for p in s])[qui][None]; k = (SY >= y[None]) & (SY < HORIZON + 8); arete = c + 3 * np.sin(SY * .5) + (SY - y[None]) * .12
        a[k] = m['mont'][rang][0]; a[k & (SX > arete)] = m['mont'][rang][1]
        if rang == 0: ng = k & (SY < HORIZON + 3 - h * .56 + 2.4 * np.sin(SX * .9) + 1.6 * np.sin(SX * .37)); a[ng] = m['neige']; o = ng & (SX < arete); a[o] = a[o] * .62 + m['mont'][0][1] * .38
        b = k & (SY > HORIZON - 4); a[b] = a[b] * .7 + m['brume'] * .3


def bruit2(x, y): return .5 * math.sin(x / 9.1 + y / 3.7) + .3 * math.sin(x / 4.3 - y / 2.1 + 2) + .25 * math.sin(x / 21. + y / 5. + 1)
def noirci(m, x, y):
    """Vrai si l'herbe noire est passée là : la tache, ou le trait qui file vers le village."""
    cx, cy, rx, ry = m['tache']
    if math.hypot((x - cx) / rx, (y - cy) / ry) + .16 * bruit2(x, y) < 1: return True
    if cx < 200: return False
    xs, ys = (cx - 40, 146, 118, 92, VILLAGE[0] + 27), (cy - 1, 91.5, 88, 81.5, 79); yy_ = np.interp(x, xs[::-1], ys[::-1]); return xs[-1] < x < cx and abs(y - yy_) < 1.0 + 1.5 * (x - xs[-1]) / 100
def riviere(y): return 318 + 46 * math.sin((y - 60) / 13.5) * (y - 50) / 80 - (y - 60) * .25 + 26 * math.sin((y - 60) / 41)
def large(y): return .7 + max(0, y - 61) ** 1.35 * .034


def foret(a, m, n):
    """La canopée : des boules de feuillage, minuscules à l'horizon et grandes au pied de la falaise."""
    r = random.Random(2); y = HORIZON + 2.; rang = []
    while y < 172:
        d = min(1, (y - HORIZON) / 100); R = 1.2 + 9.2 * d ** 1.25; x = -124. + r.uniform(0, R)
        while x < 444: rang.append((x + r.uniform(-.3, .3) * R, y + r.uniform(-.3, .3) * R, R * r.uniform(.78, 1.2), d, r.random(), r.random())); x += R * 1.35
        y += R * .62
    rang.sort(key=lambda q: q[1]); a[SY > HORIZON + 1] = ARBRES[2][1] * .5 + m['brume'] * .5
    nappe = lambda x, y: .5 + .5 * math.sin(x / 47 + y / 9 + 1.2) * math.cos(x / 23 - y / 13)
    nuee = lambda x, y: .5 * math.sin(x / 61 + 2.2 + y / 19) + .5 * math.sin(y / 11 - x / 97 + .6) + .08 * math.sin(x / 7)
    for x, y, R, d, g, e in rang:
        if math.hypot((x - VILLAGE[0]) / 29, (y - VILLAGE[1] - 1) / 5.4) < 1: continue                                       # les champs du village
        if abs(x - riviere(y + R * .5)) < large(y) + R * .55 and y < 150: continue                                        # la rivière
        mort = noirci(m, x, y); q = nappe(x, y); esp = 0 if q + g * .5 > .98 else 1 if q + g * .5 > .62 else 2 if g > .22 else 3; pal = MORTS if mort else ARBRES[esp]
        if mort and g < .55 and d > .2: R *= .72
        x0, x1, y0, y1 = int(x - R - 1) + X0, int(x + R + 2) + X0, int(y - R - 1) + Y0, int(y + R * 1.2 + 2) + Y0; x0, x1, y0, y1 = max(0, x0), min(L, x1), max(0, y0), min(H, y1)
        if x0 >= x1 or y0 >= y1: continue
        u, v = (SX[y0:y1, x0:x1] - x) / R, (SY[y0:y1, x0:x1] - y) / R; bord = 1 + .10 * np.sin(np.arctan2(v, u) * 7 + g * 6)
        f = (np.hypot(u, v * (1.05 if esp < 3 else .8)) < bord) if esp < 3 or mort else (np.abs(u) < (v + 1.25) * .52) & (v < .9)
        houle = -1.05 * (nuee(x, y) > .52) * (.4 + .6 * d) - 1.2 * min(1, max(0, (y - 112) / 22)) + .75 * math.cos(x / 31 - y / 10 + 2) * d + .20 * math.sin(n * math.pi / 8 - x / 34 + y / 11) * (not mort)
        s = 2.15 + 1.35 * (u * .55 - v * .95) + .5 * (q - .5) + (e - .5) * .8 + houle + .35 * np.sin(u * 5 + g * 9) * np.sin(v * 5 + e * 9) * (R > 3); c = pal[np.clip(np.round(s), 0, 4).astype(int)]
        k = (.66 if not mort else .34) * (1 - d) ** 1.7; c = c * (1 - k) + m['brume'] * k; z = a[y0:y1, x0:x1]; z[f] = c[f]
    if m['soleil']:                                         # le soir, la lumière rase passe au rose et l'ombre au violet
        z = SY > HORIZON + 1; l = a.sum(2, keepdims=True) / 765; a[:] = np.where(z[..., None], a * (np.array([.74, .60, .74]) + l * np.array([.62, .30, .10])), a)
    r = random.Random(8); cx, cy, rx, ry = m['tache']
    for _ in range(int(26 * rx / 50)):                    # quelques troncs nus dépassent de la forêt noire
        x, y = cx + r.uniform(-.9, .9) * rx, cy + r.uniform(-.7, .9) * ry
        if noirci(m, x, y) and abs(x - riviere(y)) > large(y) + 4:
            h = 3 + 8 * (y - HORIZON) / 60
            for j in range(int(h)): px(a, x + .8 * math.sin(j * .7), y - j, MORTS[3])
            for s in (-1, 1): [px(a, x + s * j, y - h * .5 - j * .9, MORTS[3]) for j in range(1, int(h * .35) + 1)]


def px(a, x, y, c, w=1, h=1):
    X, Y = round(x) + X0, round(y) + Y0
    if 0 <= X < L and 0 <= Y < H: a[Y:Y + h, X:X + w] = c


def eau(a, m, n):
    lueur, fond_, clair = (rgb('8cd0e4')[0], rgb('4c9cc0')[0], rgb('f0fcfc')[0]) if not m['soleil'] else (rgb('e8a09c')[0], rgb('9c6c98')[0], rgb('fce8b8')[0])
    for y in range(HORIZON + 3, 152):
        c, w = riviere(y), large(y)
        for x in range(math.floor(c - w), math.ceil(c + w)):
            u = (x - c) / w; k = fond_ if u < -.45 else lueur; q = math.sin(x * .9 + y * 2.3) + math.sin(y * 1.7 - x * .35 + n * math.pi / 4)
            if q > 1.55 or (y < 70 and (x + y + n // 2) % 5 == 0): k = clair
            b = .45 * max(0, 1 - (y - HORIZON) / 50); px(a, x, y, np.array(k) * (1 - b) + m['brume'] * b)


def village(a, m, n):
    """Combe-aux-Hêtres : des champs clairs, une poignée de toits, et la fumée des cheminées."""
    vx, vy = VILLAGE; d = np.hypot((SX - vx) / 28, (SY - vy) / 5) + .07 * np.sin(SX * .7); champs = rgb('9cc46c c8d878 b4cc6c dcd48c'); f = d < 1; b = (np.floor((SX - vx + 40 + (SY - vy) * 1.6) / 9) % 4).astype(int); a[f] = (champs[b] * .76 + m['brume'] * .24)[f]
    if m['soleil']:                                         # le soir : l'herbe noire a mordu les premiers champs
        g = f & (SX - vx + 1.7 * (SY - vy) + 3 * np.sin(SY * 1.4) > 9); a[g] = MORTS[1] * .8 + m['brume'] * .2; g2 = g & ((SX + 2 * SY) % 5 == 0); a[g2] = MORTS[3]
    for i, (x, y, w) in enumerate(((-15, 0, 5), (-8, -2, 4), (-9, 2, 6), (-1, 0, 5), (2, -3, 4), (4, 2, 5))):
        x, y = x + vx, y + vy; px(a, x, y - 1, rgb('f0e4cc')[0], w, 2); px(a, x, y - 3, rgb('b4583c')[0], w, 2); px(a, x + 1, y - 4, rgb('d07c50')[0], w - 2, 1); px(a, x + w - 1, y - 1, rgb('a89c94')[0], 1, 2)
        if m['soleil']: px(a, x + 1, y - 1, rgb('fce48c')[0])
    for x0, haut, f0 in ((-12, 30, 0), (1, 25, 5), (6, 20, 9)):
        for j in range(haut * 2):
            u = j / 2 / haut; y = vy - 5 - u * haut; x = vx + x0 + 9 * u * u * 1.5 + 1.6 * math.sin(u * 9 - n * math.pi / 8 + f0) * u; w = max(1, round(1 + 2.6 * u))
            X, Y = round(x) + X0, round(y) + Y0; k = .72 * (1 - u) ** .8; a[Y, X:X + w] = a[Y, X:X + w] * (1 - k) + (rgb('f8f8f4')[0] if not m['soleil'] else rgb('e8c4c0')[0]) * k


def vieux_hetre(a, m):
    """Le vieux hêtre du carrefour : le plus grand arbre de la forêt, au cœur de la tache."""
    x, y = 212, 97; mort = m['soleil'] is not None; pal = MORTS if mort else ARBRES[1]
    for j in range(16): px(a, x - 1, y - j, MORTS[2], 3)
    if mort:
        for s, l, h in ((-1, 9, 9), (1, 10, 11), (-1, 6, 15), (1, 5, 17), (-1, 11, 12)): [px(a, x + s * l * q / 12, y - h - (q / 12) ** .7 * 8, MORTS[2], 2 if q < 6 else 1) for q in range(13)]
        return
    r = random.Random(3)
    for i, (u, v, R) in enumerate(((-8, -14, 6), (8, -14, 6), (0, -12, 7), (-5, -20, 6), (6, -20, 6), (0, -25, 5))):
        d = np.hypot((SX - x - u) / R, (SY - y - v) / (R * .86)); f = d < 1 + .1 * np.sin(np.arctan2(SY - y - v, SX - x - u) * 6 + i); s = 2 + 1.3 * ((SX - x - u) / R * .55 - (SY - y - v) / R) + (-.9 if v > -15 else .3); c = pal[np.clip(np.round(s), 0, 4).astype(int)]; a[f] = c[f] * .9 + m['brume'] * .1
    for u, v, w in ((-11, -11, 5), (-2, -8, 6), (6, -10, 6), (-7, -8, 4)): [px(a, x + u + q, y + v - (q * 7 + w) % 4, MORTS[1 + q % 2], 1, 3) for q in range(w)]       # le bas du feuillage noircit


BORD = lambda x: 126 + 5 * np.sin(x / 37 + 1) + 2.4 * np.sin(x / 11.) + 1.2 * np.sin(x / 4.7) + 10 * np.clip((x - 250) / 60, 0, 1) * 0 - 12 * np.clip((-x - 10) / 70, 0, 1) - 14 * np.clip((x - 330) / 70, 0, 1)
def replat():
    """Le premier plan : une dalle de roche et d'herbe rase, son bord éclairé, le sentier, un pin tordu par le vent."""
    t = Toile(L, H); b = BORD(SX); sol = SY >= b; t.op[:] = False
    v = 2.55 - .9 * np.clip((SY - 188) / 70, 0, 1) + .42 * D.bruit(22, 13, 4) + .18 * D.bruit(23, 3, 1.2) + .7 * (SY < b + 7 + 2 * D.bruit(24, 8, 3)); k = np.clip(np.round(v), 1, 3).astype(int); t.px[sol] = np.array(D.HERBE, np.uint8)[k][sol]
    roche = sol & ((SY < b + 5 + 6 * D.bruit(31, 11, 4)) | (D.bruit(37, 16, 5) > .74)); q = 2.6 + .9 * D.bruit(33, 6, 2.4) - .22 * np.clip(SY - b - 4, 0, 8) + 1. * (SY < b + 2.2); t.px[roche] = np.array(D.ROCHE, np.uint8)[np.clip(np.round(q), 1, len(D.ROCHE) - 1).astype(int)][roche]
    fente = roche & (np.abs(np.sin(SX / 13. + 1.4 * np.sin(SY / 5.) + D.bruit(35, 9, 3))) < .07); t.px[fente] = D.ROCHE[0]
    D.TERRES.clear(); sente = np.abs(SY - np.interp(SX, (-120, 0, 120, 260, 440), (206, 184, 172, 182, 218))) < np.interp(SX, (-120, 160, 440), (17, 9, 18)) + 1.8 * D.bruit(29, 7, 2); D.terre(t, sente & sol)
    t.op = sol.copy(); B.herber(t, np.where(sol, k, 0), ((160, 100, 330, 32), (160, 178, 90, 9)))
    t.op = sol.copy(); t.px[~sol] = 0; r = random.Random(12)
    for i in range(70):                                    # bruyère, gentianes, petites étoiles blanches
        x, y = r.uniform(-116, 436), r.uniform(138, 274)
        if y > BORD(x) + 9 and not sente[int(y) + Y0, int(x) + X0]:
            c = r.choice((('b85c98', 'e08cbc'), ('4c64c8', '84a0f0'), ('f4f0e0', 'fcd868')))
            for j in range(r.randrange(2, 5)): u, w = x + r.uniform(-4, 4), y + r.uniform(-2, 2); t.pt(round(u) + X0, round(w) + Y0, hx(c[0])); t.pt(round(u) + X0, round(w) - 1 + Y0, hx(c[1])); t.pt(round(u) + X0, round(w) + 1 + Y0, D.HERBE[1])
    B.planter(t, rochers=((-70, 152, 30, 26, 5), (-38, 158, 13, 11, 6), (300, 146, 12, 10, 8), (404, 236, 24, 19, 9), (40, 254, 16, 12, 11)), fougeres=((-92, 178, 7, 15), (-16, 262, 10, 17), (330, 268, 12, 17), (-54, 230, 8, 15)))
    ombre(t, 364, 178, 40, 6); t.op = sol | (t.px.sum(2) > 0); return t


_c = {}
def crete(n=0, moment='matin'):
    m = MOMENTS[moment]
    if moment not in _c:
        a = ciel(m, n); monts(a, m); t = replat(); _c[moment] = a, t
        for i in range(5): u = 1 - i / 5; b = (np.abs(SY - HORIZON - 2 + 2 * np.sin(SX / 50 + i)) < 3 * u + 1); a[b] = a[b] * .8 + m['brume'] * .2
    fond_, t = _c[moment]; a = fond_.copy(); foret(a, m, n); eau(a, m, n); vieux_hetre(a, m); village(a, m, n)
    for i, (x, y, f, R) in enumerate(((120, 24, 0, 17), (134, 30, 1.1, 14), (108, 33, 2.3, 15), (262, 42, 4, 11))):       # des oiseaux tournent : ils ne se posent plus
        g = n * math.pi / 8 + f; X, Y = x + R * math.cos(g), y + R * .34 * math.sin(g); s = (0, 1, 1, 0, -1, 0)[(n + i * 2) % 6 if n < 12 else (n + i) % 4]; c = rgb('2c3450')[0]
        for d in (-3, -2, -1, 0, 1, 2, 3): px(a, X + d, Y - (abs(d) * s * .6 if s else (abs(d) == 1)), c)
    p = B.vent(t.px, n)
    if m['soleil']:                                         # contre-jour : le bord de la roche prend le couchant
        e = t.op & ~(np.roll(t.op, 1, 0) & np.roll(t.op, 2, 0)) & (SY > 100) & (SX < 330); p[e] = np.uint8(p[e] * .35 + rgb('f8b478')[0] * .65)
    a = np.where(t.op[..., None], p, a); q, o = pin(n)
    if m['soleil']: e = o & ~np.roll(o, 1, 1) & (SY < 170); q = q.copy(); q[e] = q[e] * .45 + rgb('f8b478')[0] * .55       # et le côté gauche de l'arbre aussi
    a = np.where(o[..., None], q, a); return np.uint8(np.clip(a * np.where((t.op | o)[..., None], m['voile'], 1), 0, 255))


if __name__ == '__main__':
    for q in sys.argv[2:] or MOMENTS: Image.fromarray(crete(0, q)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/crete-{q}.png')
