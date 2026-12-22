"""Épée de Samson, l'une des cinq merveilles de maître Fondebraise : 3 propositions en 64x64, endormie et éveillée.
Repère local sur la diagonale : s = x - y (le long de l'épée, pointe en haut à droite), d = x + y - N (travers, d < 0 = face éclairée).
Usage : python3 outils/samson/epee_samson.py [dossier de sortie]  -> outils/sprites-ia/samson-epees/ par défaut"""
import os, sys, math
from PIL import Image
N = 64
NI = 6                                                       # images de l'animation éveillée
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
R = {k: [hx(c) for c in v.split()] for k, v in dict(          # contour, ombre, moyen, clair, reflet
    acier='1e2230 4a5468 7e8ca2 b4c2d0 f2f8fa',
    nuit='12101c 262a3e 3e4660 64708e a8b8cc',
    sang='22060e 4e0e1c 7e1a26 b03030 e06a48',
    or_='3a1c00 8c4a00 d08410 fcc434 fff2b0',
    cuir='14080c 341418 5a2222 84342c b45a3c',
    noir='100c14 241c28 3a2e3c 584858 847080',
    rubis='2a0410 6a0c20 b01c2c ec5040 ffd0b0').items()}
F = [hx(c) for c in ('6a1010', 'b02408', 'e8500c', 'ff8c18', 'ffc83c', 'fff0a0', 'fffce8')]   # feu
mix = lambda a, b, t: tuple(int(x + (y - x) * max(0, min(1, t))) for x, y in zip(a[:3], b[:3])) + (255,)

class Epee:
    def __init__(self): self.c = {}; self.m = {}; self.vide = set(); self.part = {}
    def pose(self, forme, separe=True, part=None):
        """forme : {(x, y): (couleur, matière)} ; trait sombre sur ce qui est derrière."""
        if separe:
            for x, y in forme:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in self.c and q not in forme: self.c[q] = R[self.m[q]][0]
        for q, (c, m) in forme.items(): self.c[q] = c; self.m[q] = m; self.part[q] = part or 'lame'
    def trait(self, pts, mat, separe=True, lum=0, miroir=False):
        """Forme effilée passant par des points (s, d, demi-largeur en pixels), éclairée par le haut."""
        if miroir: self.trait([(s, -d, w) for s, d, w in pts], mat, separe, lum)
        P = [pts[0]] + list(pts) + [pts[-1]]; cv = []
        for i in range(1, len(P) - 2):
            for k in range(12):
                t = k / 12
                cv.append([.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*P[i - 1:i + 3])])
        cv.append(pts[-1]); sc = [((N + d + s) / 2, (N + d - s) / 2, w) for s, d, w in cv]; f = {}
        for y in range(N):
            for x in range(N):
                b = min(((math.hypot(x - a, y - q) - w, x - a, y - q, w) for a, q, w in sc), key=lambda e: e[0])
                if b[0] > 0: continue
                e = (-.35 * b[1] - .94 * b[2]) / max(b[3], .8)
                f[x, y] = (R[mat][max(1, min(4, (4 if e > .6 else 3 if e > .1 else 2 if e > -.45 else 1) + lum))], mat)
        self.pose(f, separe, 'poignee' if pts[0][0] < -40 else 'garde')
    def lame(self, s0, s1, dedans, teinte, mat):
        f = {}
        for y in range(N):
            for x in range(N):
                s, d = x - y, x + y - N
                if s0 <= s <= s1 and dedans(s, d):
                    r = teinte(s, d); f[x, y] = r if isinstance(r[1], str) else (r, mat)
        self.pose(f)
    def pts(self, l, c, m=None):
        for x, y in l:
            if (x, y) in self.c: self.c[x, y] = c; self.m[x, y] = m or self.m[x, y]
    def gemme(self, s, d, r, vif, mat='rubis', serti=True):
        x0, y0 = (N + d + s) // 2, (N + d - s) // 2; f = {}
        for y in range(-r - 1, r + 2):
            for x in range(-r - 1, r + 2):
                e = abs(x) + abs(y)
                if e <= r:
                    k = 4 if (x, y) == (0, -1) or r == 0 else 3 if x + y < 0 else 2 if x + y == 0 else 1
                    f[x0 + x, y0 + y] = (F[(3, 4, 5, 6)[k - 1]] if vif else R[mat][k], mat)
                elif e == r + 1 and serti: f[x0 + x, y0 + y] = (R['or_'][4 if x + y < -r else 3 if x + y <= 0 else 1], 'or_')
        self.pose(f, part='poignee' if s < -40 else 'garde')
    def poignee(self, s0, s1, w, mat, fil='or_'):
        f = {}
        for y in range(N):
            for x in range(N):
                s, d = x - y, x + y - N
                if s0 <= s <= s1 and abs(d) <= w:
                    k = 3 if d < -w / 3 else 2 if d <= w / 3 else 1; z = (s + d) % 8
                    f[x, y] = (R[fil][min(4, k + 1)], fil) if z < 2 else (R[mat][k + (1 if z in (2, 3) and k < 4 else 0)], mat)
        self.pose(f, part='poignee')

def XY(s, d): return (N + d + s) // 2, (N + d - s) // 2      # s et d de même parité

GLYPHES = ['..#|.#.|###|.#.|#..', '#..|##.|.#.|.##|..#', '.##|.#.|##.|.#.|..#', '#.#|.#.|.#.|##.|#..', '.#.|#.#|.#.|.##|#..']
def glyphe(E, k, s, d, c, creux=None):
    x0, y0 = XY(s, d); t = [(x0 + i - 1, y0 + j - 2) for j, l in enumerate(GLYPHES[k % 5].split('|')) for i, ch in enumerate(l) if ch == '#']
    if creux:
        for x, y in t: E.pts([q for q in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)) if q not in t], creux)
    E.pts(t, c)

def chauffe(c, ton, h):
    """Métal porté au rouge : ton 1 (ombre) à 4 (reflet), h = chaleur de 0 à 1."""
    return mix(c, F[(1, 2, 3, 5)[ton - 1]], h)

# ---------------------------------------------------------------- A : l'aube, épée de commandement
def A(vif, t):
    E = Epee(); L0, L1 = -24, 56
    def demi(s): r = L1 - s; return max(0, min(8, int(r * .36 + .4)))
    def teinte(s, d):
        w = demi(s); h = .12 + .85 * max(0, (s + 4) / 60); g = 4 if s < 26 else 4 - (s - 24) // 2
        if abs(d) < g: return (F[3 if d < 0 else 2] if vif else R['sang'][2 if d < 1 else 1], 'rubis')      # émail rouge sous les runes
        if abs(d) == max(g, 0) and s < 36: return (R['or_'][4 if vif else 3 if d < 1 else 2], 'or_')
        k = 4 if d <= -w or (d < 0 and (s + 3 * d) % 28 < 4) else 1 if d >= w else 3 if d < 0 else 3 if (s - 3 * d) % 28 < 2 else 2
        c = R['acier'][k]
        return chauffe(c, k, h) if vif else c
    E.lame(L0, L1, lambda s, d: abs(d) <= demi(s), teinte, 'acier')
    for i, s in enumerate(range(-14, 27, 10)):                  # runes d'or au creux de la gouttière
        glyphe(E, i, s + s % 2, 0, F[6] if vif and t % NI == i else F[5] if vif else R['or_'][3])
    # garde : soleil levant, rayons vers la pointe, longs quillons
    for an, l in ((38, 17), (64, 15)):
        c, q = math.cos(math.radians(an)), math.sin(math.radians(an))
        E.trait([(-29 + 6 * c, 6 * q, 1.7), (-29 + (6 + l) * c, (6 + l) * q, .4)], 'or_', miroir=True)
    E.trait([(-30, 0, 2.4), (-31, 9, 1.8), (-29, 18, 1.5), (-23, 24, 1.1), (-16, 25, .5)], 'or_', miroir=True)
    E.poignee(-50, -34, 3, 'cuir')
    E.trait([(-54, 0, 3), (-54.5, 0, 3)], 'or_')
    E.gemme(-54, 0, 1, vif, serti=False); E.gemme(-28, 0, 2, vif)
    return E, [(s, -demi(s)) for s in range(-16, 50, 7)]

# ---------------------------------------------------------------- B : la flamberge, lame ondulée
def B(vif, t):
    E = Epee(); L0, L1 = -26, 57
    ax = lambda s: 2.6 * math.sin((s + 26) * 2 * math.pi / 24) * min(1, (s + 26) / 10) * max(0, min(1, (L1 - 6 - s) / 26))
    def demi(s): r = L1 - s; return min(6.4 if s < 10 else 6, r * .3 + .4)
    def teinte(s, d):
        e = d - ax(s); w = demi(s); h = .1 + .85 * max(0, (s + 10) / 66)
        if e < -w + 1.3: return chauffe(R['acier'][4], 4, h) if vif else R['acier'][4]
        if e > w - 1.3: return chauffe(R['acier'][2], 2, h) if vif else R['acier'][2]
        k = 1 if abs(e) < 2.4 else 3 if e < 0 else 2
        return chauffe(R['sang'][k], 3 if e < -2.4 else k, h) if vif else R['sang'][k]
    E.lame(L0, L1, lambda s, d: abs(d - ax(s)) <= demi(s), teinte, 'sang')
    for i, s in enumerate(range(-17, 36, 9)):                   # runes d'or qui serpentent avec la lame
        m = round(ax(s)); m += (s + m) % 2
        glyphe(E, i, s, m, F[6 if (i - t) % NI == 0 else 5] if vif else R['or_'][3])
    # garde : deux flammes d'or qui s'enroulent
    E.trait([(-29, 0, 2.4), (-30, 8, 2), (-26, 15, 1.7), (-18, 18, 1.4), (-13, 14, 1.1), (-15, 10.5, .8)], 'or_', miroir=True)
    E.trait([(-30, 9, 1.4), (-34, 15, 1.1), (-33, 21, .5)], 'or_', miroir=True)
    E.poignee(-50, -34, 3, 'noir')
    E.trait([(-51, 0, 2.6), (-54, 0, 2.4), (-61, 1, .5)], 'or_')
    E.gemme(-30, 0, 2, vif); E.gemme(-52, 0, 0, vif, serti=False)
    return E, [(s, ax(s) - demi(s)) for s in range(-16, 50, 7)]

# ---------------------------------------------------------------- C : la lame fendue, le feu vit au milieu
def C(vif, t):
    E = Epee(); L0, L1 = -24, 57; F0, F1 = -13, 32
    def demi(s): r = L1 - s; return 8 if s < -17 else 7 if s < -14 else 9 if s < 22 else max(0, min(9, int(r * .30)))
    def fente(s): return -1 if not F0 <= s <= F1 else min(3, (s - F0) // 2, (F1 - s) // 3)
    def teinte(s, d):
        w = demi(s); f = fente(s); a = R['nuit']; h = .1 + .75 * max(0, (s - 14) / 44)
        if f >= 0 and abs(d) <= f:
            z = (s - 4 * t) % 24 < 12
            return (F[6 if abs(d) < 1 + z else 5 if abs(d) < 2 + z else 4], 'rubis')
        if f >= 0 and abs(d) <= f + 2: return (F[3] if vif else R['or_'][3 if d > 0 else 2], 'or_')
        if d < -w + 1: k, c = 4, R['acier'][4]
        elif d < -w + 2: k, c = 3, R['acier'][3]
        elif d > w - 1: k, c = 1, a[1]
        elif abs(d) <= 1 and f < 0: return (F[4] if vif else R['or_'][3 if d <= 0 else 2], 'or_')
        elif d < 0: k = 4 if (s + 2 * d) % 30 < 3 else 3; c = a[k]
        else: k = 2 if (s - 2 * d) % 30 > 3 else 3; c = a[k]
        return chauffe(c, k, h) if vif else c
    E.lame(L0, L1, lambda s, d: abs(d) <= demi(s) and (vif or fente(s) < 0 or abs(d) > fente(s)), teinte, 'nuit')
    E.vide = set() if vif else {(x, y) for x in range(N) for y in range(N) if abs(x + y - N) <= fente(x - y)}
    for i, s in enumerate((-10, -1, 8, 17)):                   # runes jumelles sur les deux tranchants
        for o in (-1, 1):
            for ds, dd in (((0, 6), (2, 6), (3, 7), (4, 8)), ((0, 8), (1, 7), (2, 6), (3, 7)), ((0, 6), (1, 7), (3, 7), (5, 7)), ((0, 7), (2, 7), (1, 6), (4, 6)))[i]:
                q = XY(s + ds, o * dd) if (s + ds + dd) % 2 == 0 else XY(s + ds + 1, o * dd)
                E.pts([q], F[6 if t % NI == i else 5] if vif else F[3])
    if not vif:                                                 # deux ponts d'or tiennent les deux lames
        for s in (0, 16):
            E.pose({XY(s + k, d): (R['or_'][(1, 4, 3, 1)[k]] if abs(d) < 4 else R['or_'][3], 'or_') for d in range(-4, 5) for k in range(4) if (s + k + d) % 2 == 0}, False)
    # garde : ailes de fer et d'or déployées vers la pointe
    E.trait([(-27, 6, 2), (-20, 14, 1.8), (-9, 19, .5)], 'nuit', miroir=True)
    E.trait([(-28, 0, 2.6), (-28, 9, 2.2), (-25, 18, 1.7), (-15, 26, .5)], 'or_', miroir=True)
    E.trait([(-30, 8, 1.3), (-33, 14, 1.1), (-31, 21, .4)], 'nuit', miroir=True)
    E.poignee(-51, -34, 3, 'cuir')
    E.trait([(-53, 0, 2.8), (-56, 0, 2.2), (-61, 0, .5)], 'or_')
    E.gemme(-54, 0, 0, vif, serti=False); E.gemme(-28, 0, 3, vif)
    return E, [(s, -demi(s)) for s in range(-14, 50, 7)]

def flammes(ancres, t, graine):
    """Langues de feu accrochées au tranchant, peintes par couches pour former une seule nappe."""
    niv = {}
    for i, (s, d) in enumerate(ancres):
        x0, y0 = (N + d + s) / 2 + 1, (N + d - s) / 2 + 1.5; ph = 2 * math.pi * (t / NI + i * .37 + graine)
        h = (7.5 + 3.5 * ((i * 5 + int(graine * 10)) % 3) / 2 + 1.8 * math.sin(ph)) * (.7 + .3 * min(1, i / 4)); w = 3.3
        for y in range(max(0, int(y0 - h) - 1), min(N, int(y0) + 1)):
            u = (y0 - y) / h
            if u > 1: continue
            cx = x0 - 2.6 * max(0, u) ** 1.4 + 1.1 * math.sin(ph + 4 * u) * max(0, u); ww = w * (1 - max(0, u)) ** .75
            for x in range(N):
                e = 1 - abs(x - cx) / max(ww, .3)
                if e < 0 and abs(x - cx) > .5: continue
                v = max(0, e) * .55 + (1 - max(0, u)) * .55
                niv[x, y] = max(niv.get((x, y), 0), v)
    return {q: F[5 if v > .86 else 4 if v > .66 else 3 if v > .48 else 2 if v > .28 else 1] for q, v in niv.items() if q[0] >= 0}

def rendu(ver, vif=False, t=0):
    E, anc = dict(A=A, B=B, C=C)[ver](vif, t); im = Image.new('RGBA', (N, N)); p = im.load()
    if vif:
        for (x, y), c in flammes(anc, t, dict(A=.1, B=.4, C=.7)[ver]).items(): p[x, y] = c
    for (x, y), m in E.m.items():                               # contour coloré, plus clair en haut
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if 0 <= q[0] < N and 0 <= q[1] < N and q not in E.c and q not in E.vide:
                if vif and p[q][3] and dy != 1: continue        # la flamme lèche le tranchant sans trait
                p[q] = mix(R[m][0], R[m][1], .4) if dy == -1 or dx == -1 else R[m][0]
    for (x, y), c in E.c.items():
        if 0 <= x < N and 0 <= y < N: p[x, y] = c
        else: print('hors cadre', ver, x, y)
    if vif:                                                     # étincelles
        for k in range(8):
            a = (t + k * 2.3) % NI / NI; x = int(20 + k * 5.5 - 3 * a + math.sin(k * 9 + a * 6)); y = int(40 - k * 5 - 6 - 12 * a)
            if 0 <= x < N and 0 <= y < N and not p[x, y][3]: p[x, y] = F[5 if a < .4 else 4 if a < .75 else 2]
    return im

def pieces(ver):
    """Lame, garde et poignée séparées (contour compris), plus les flammes de la version éveillée."""
    E, _ = dict(A=A, B=B, C=C)[ver](False, 0); im = rendu(ver); q = im.load()
    out = {k: Image.new('RGBA', (N, N)) for k in ('lame', 'garde', 'poignee', 'flammes')}
    for y in range(N):
        for x in range(N):
            if not q[x, y][3]: continue
            v = [E.part[k] for k in ((x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if k in E.part]
            out[v[0]].putpixel((x, y), q[x, y])
    E, anc = dict(A=A, B=B, C=C)[ver](True, 0)
    for k, c in flammes(anc, 0, dict(A=.1, B=.4, C=.7)[ver]).items():
        if k not in E.c: out['flammes'].putpixel(k, c)
    return out

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia', 'samson-epees')
    os.makedirs(out, exist_ok=True)
    for v in 'ABC':
        rendu(v).save(f'{out}/{v}-endormie.png'); rendu(v, True).save(f'{out}/{v}-eveillee.png')
        for k, im in pieces(v).items(): im.save(f'{out}/{v}-piece-{k}.png')
