"""Arc de Lisa « Branche vivante » (validé par Théo le 21/12/2026) : sprites d'objet 64x64, un par forme.
Repère local : s = le long de l'arc (s<0 en haut à gauche, s>0 en bas à droite), q = vers l'avant (haut droite).
L'arc est tenu face à la droite, comme Lisa. dans_la_main() le dessine en réduit dans la main de Lisa.
Usage (depuis la racine du dépôt) : python3 outils/lisa/arc_lisa.py  -> outils/sprites-ia/arc-lisa-f1..f4.png"""
import os, math
from PIL import Image
N = 64
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia')
R2 = math.sqrt(2)
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
M = {k: [hx(c) for c in v.split()] for k, v in dict(          # contour, ombre, moyen, clair, reflet
    frene='2e160e 5c341c 8a5630 b47c46 dcb074',
    if_='240e0c 4e2216 7a3a20 a65a30 d08a50',
    noyer='1a0c10 38201e 5a3426 82502e b47c46',
    corne='4a3426 8a6c4c bca070 e2cea0 fbf2d4',
    cuir='180c10 38201e 643828 945a34 c48a4c',
    vert='041a18 08362a 105c3c 26884a 66bc58',
    or_='3a1c00 8c4a00 d88000 ffc818 fff4b4',
    lin='4c4034 8c7c64 c0b090 e4dcc0 fbf6e4',
    gemme='04301c 0a6a34 1cb050 74f07c e8ffd8').items()}
RUNE = [hx(c) for c in ('0c4a2c', '1c9a48', '5cec6c', 'd8ffc8')]
LUM = (0.45, -0.89)

PROJ = None      # projection de remplacement (arc réduit, dans la main) ; KW = échelle des épaisseurs
KW = 1
def ecran(s, q):
    if PROJ: return PROJ(s, q)
    s *= .95; q += 2.5; return 31.5 + (s + q) / R2, 31.5 + (s - q) / R2

def courbe(pts, pas=14):
    """Catmull-Rom sur des points (s, q, demi-largeur)."""
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        for k in range(pas):
            t = k / pas
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                             for a, b, c, d in zip(*P[i - 1:i + 3])))
    return out + [tuple(pts[-1])]

class Toile:
    def __init__(self):
        self.c = {}; self.mat = {}; self.deco = {}
    def trait(self, pts, mat, lisse=True, separe=True, lum=0, plat=False):
        """Forme effilée suivant une courbe ; mat = nom ou fonction(u, d/demi, s) -> nom."""
        cv = courbe(pts) if lisse else pts
        sc = [(*ecran(s, q), w * KW) for s, q, w in cv]; n = len(sc); neuf = {}
        m0 = max(w for _, _, w in sc) + 1; xs = [a for a, _, _ in sc]; ys = [b for _, b, _ in sc]
        for y in range(max(0, int(min(ys) - m0)), min(N, int(max(ys) + m0) + 2)):
            for x in range(max(0, int(min(xs) - m0)), min(N, int(max(xs) + m0) + 2)):
                best = None
                for i in range(n - 1):
                    ax, ay, aw = sc[i]; bx, by, bw = sc[i + 1]
                    dx, dy = bx - ax, by - ay; l2 = dx * dx + dy * dy
                    if not l2: continue
                    t = ((x - ax) * dx + (y - ay) * dy) / l2
                    if plat and (i == 0 and t < 0 or i == n - 2 and t > 1): continue   # bout coupé net (bagues)
                    t = max(0, min(1, t))
                    px, py = x - ax - t * dx, y - ay - t * dy; w = aw + (bw - aw) * t; dist = math.hypot(px, py)
                    if best is None or dist - w < best[0]: best = (dist - w, px, py, w, (i + t) / (n - 1), dist, cv[i][0])
                if best and best[0] <= 0:
                    _, px, py, w, u, dist, s = best
                    e = (px * LUM[0] + py * LUM[1]) / max(w, 1)
                    m = mat(u, e, s) if callable(mat) else mat
                    k = 4 if e > .62 and w > 1.4 else 3 if e > .12 else 2 if e > -.45 else 1
                    neuf[x, y] = (M[m][max(1, min(4, k + lum))], m)
        if separe:                                      # trait sombre derrière la forme de devant
            for x, y in neuf:
                for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (a, b) in self.c and (a, b) not in neuf: self.c[a, b] = M[self.mat[a, b]][0]
        for k, (c, m) in neuf.items(): self.c[k] = c; self.mat[k] = m
    def deux(self, pts, mat, **k):
        self.trait(pts, mat, **k); self.trait([(-s, q, w) for s, q, w in pts], mat, **k)
    def pt(self, x, y, c, m='or_'): self.c[x, y] = c; self.mat[x, y] = m
    def feuille(self, s, q, a, L=7, w=1.9, mat='vert', lum=0):
        """Petite feuille plantée en (s,q), pointant vers l'angle a (0 = +s, 90 = +q)."""
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        self.trait([(s + ca * L * t, q + sa * L * t, ww) for t, ww in ((0, .5), (.35, w), (.7, w * .7), (1, .3))], mat, lum=lum)
        if not PROJ:                                       # nervure claire
            for t in (.3, .5, .7):
                x, y = map(round, ecran(s + ca * L * t, q + sa * L * t))
                if (x, y) in self.c and self.mat[x, y] == mat: self.c[x, y] = M[mat][4]
    def gemme(self, s, q, r=2):
        if PROJ: return
        x0, y0 = map(round, ecran(s, q))
        for y in range(-r - 1, r + 2):
            for x in range(-r - 1, r + 2):
                d = abs(x) + abs(y)
                if d <= r: self.pt(x0 + x, y0 + y, M['gemme'][3 if x - y > 0 else 2 if x - y == 0 else 1], 'gemme')
                elif d == r + 1: self.pt(x0 + x, y0 + y, M['or_'][3 if x - y > 0 else 1])
        self.pt(x0, y0 - 1, M['gemme'][4], 'gemme')
    def rendu(self, corde, cc, energie=None):
        im = Image.new('RGBA', (N, N)); p = im.load()
        (s0, q0), (s1, q1) = corde; a, b = ecran(s0, q0), ecran(s1, q1); n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
        for i in range(n + 1):
            x, y = round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)
            if 0 <= x < N and 0 <= y < N: p[x, y] = cc(i)
        for (x, y), m in self.mat.items():               # contour coloré, plus clair en haut
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                k = (x + dx, y + dy)
                if 0 <= k[0] < N and 0 <= k[1] < N and k not in self.c:
                    c = M[m][0]
                    if dy == -1: c = tuple((c[j] * 3 + M[m][1][j] * 2) // 5 for j in range(3)) + (255,)
                    p[k] = c
        for (x, y), c in self.c.items():
            if 0 <= x < N and 0 <= y < N: p[x, y] = c
        return im

GLYPHES = ['#.#|.#.|.#.|.#.', '#..|##.|#.#|#..', '.#.|###|.#.|#.#', '#.#|###|#.#|#..', '.#.|#.#|.#.|.#.', '##.|#..|##.|.#.']
def rune(T, k, x, y, eclat):
    """eclat : 0 gravée (endormie), 1 à 3 allumée."""
    G = GLYPHES[k % 6].split('|')
    trait = {(x + i, y + j) for j, l in enumerate(G) for i, ch in enumerate(l) if ch == '#'}
    for a, b in trait:                                       # creux sombre autour du trait, pour la lisibilité
        for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if q in T.c and q not in trait and T.mat[q] != 'or_': T.c[q] = (RUNE[0] if eclat else M['corne'][1]) if T.mat[q] == 'corne' else M[T.mat[q]][1]
    for j, l in enumerate(G):
        for i, ch in enumerate(l):
            if ch == '#' and (x + i, y + j) in T.c: T.c[x + i, y + j] = RUNE[eclat] if eclat or T.mat[x + i, y + j] == 'corne' else M['vert'][4]
def runes(T, pos, eclats):
    k = 0
    for s, q in pos:
        for sg in (-1, 1):
            x, y = ecran(sg * s, q); rune(T, k, round(x) - 1, round(y) - 2, eclats(s)); k += 1

def poignee(T, q, w, mat='cuir', L=5):
    T.trait([(-L, q, w), (L, q, w)], mat, lisse=False)
    for i in range(-L, L + 1, 3):                        # lanières croisées
        for d in range(-3, 4):
            x, y = map(round, ecran(i + d * .5, q + d))
            if (x, y) in T.c and T.mat[x, y] == mat: T.c[x, y] = M[mat][1 if d < 0 else 4 if d > 1 else 3]

def f1():
    T = Toile()
    T.deux([(0, 9, 2.2), (10, 8, 2.1), (20, 3.5, 1.7), (28, -3, 1.2), (31, -6.5, .8)], 'frene')
    poignee(T, 9, 2.5, L=4)
    for sg in (-1, 1):
        T.trait([(sg * 17, 5.2, 2.2), (sg * 18.6, 4.4, 2.2)], 'lin', lisse=False, separe=False)
    for s, q in ((-11, 8), (12, 7), (22, 2), (-24, .6)):    # noeuds du bois
        x, y = map(round, ecran(s, q)); T.c[x, y] = M['frene'][1]
    return T, ((-30, -6), (30, -6)), lambda i: M['lin'][3 if i % 5 else 2]

def bagues(T, l, mat='or_'):
    for s0, q0, s1, q1, w in l: T.deux([(s0, q0, w), (s1, q1, w)], mat, lisse=False, plat=True)
def sur_courbe(pts, s):
    cv = courbe(pts); i = min(range(len(cv) - 1), key=lambda i: abs(cv[i][0] - s)); return cv[i], cv[i + 1]
def anneau(T, pts, s, mat='or_', ep=2.2, plus=.7):
    """Bague perpendiculaire à la branche, à l'abscisse s."""
    a, b = sur_courbe(pts, s); dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); dx, dy = dx / l * ep / 2, dy / l * ep / 2; w = a[2] + plus
    T.deux([(a[0] - dx, a[1] - dy, w), (a[0] + dx, a[1] + dy, w)], mat, lisse=False, plat=True)
LIN = lambda i: M['lin'][3 if i % 5 else 2]
def ENERGIE(t): return lambda i: RUNE[3] if (i - 3 * t) % 12 < 4 else RUNE[2]

# A : branche vivante (le bois repousse, feuilles, lierre puis rameau tressé)
def A(f, t=None):
    T = Toile()
    if f == 2:
        P = [(0, 8, 2.5), (10, 10.5, 2.6), (20, 7, 2.2), (28, -.5, 1.8), (34, -5.5, 1.3), (37.5, -5, .9), (38.5, -2, .5)]
        T.feuille(-22, 6, 95, 7); T.feuille(25, 4, 75, 7)
        T.trait([(-12, 10, 1.1), (-14, 14, .9), (-12, 18, .4)], 'if_'); T.feuille(-13, 16, 150, 5, 1.5)
        T.deux(P, 'if_'); poignee(T, 8.6, 2.6, 'vert'); anneau(T, P, 6.8, 'cuir')
        return T, ((-35, -6), (35, -6)), LIN
    g = f == 4
    if g: P = [(0, 7, 2.6), (8, 11.5, 3.2), (17, 10.5, 3.7), (26, 3.5, 3.2), (34, -4.5, 2.3), (39.5, -7, 1.5), (43, -4, .9), (42, -.5, .4)]
    else: P = [(0, 7.5, 2.6), (8, 11, 2.9), (18, 9, 2.8), (27, 1, 2.3), (34, -5, 1.6), (39, -5.5, 1), (40, -2, .5)]
    for s, q, a, L in ([(11, 13, 105, 9), (18, 11, 60, 6), (24, 6.5, 80, 10), (33, -2, 60, 7), (38, -5.5, 90, 5)][::2 if PROJ else 1] if g else [(14, 11.5, 100, 8), (21, 7.5, 60, 6), (30, -1, 80, 8)]):
        T.feuille(s, q, a, L, 2.1, lum=1 if g else 0); T.feuille(-s, q, 180 - a, L, 2.1, lum=1 if g else 0)
    if g and not PROJ:                                     # rameau tressé, trop fin pour l'arc réduit
        T.deux([(3, 3.5, 1.1), (11, 5, 1.2), (17, 2.8, 1), (21.5, -.8, .8), (21, -3, .4)], 'if_')
        for sg in (-1, 1): T.feuille(sg * 12, 3.5, 270 - sg * 10, 6, 1.6, lum=1)
    T.deux(P, 'noyer' if g else 'if_')
    if not g:                                              # lierre enroulé, passe devant puis derrière
        for sg in (-1, 1):
            for s0 in (10.5, 22, 28):
                a, _ = sur_courbe(P, s0); b, _ = sur_courbe(P, s0 + 3.5)
                T.trait([(sg * a[0], a[1] + a[2], .8), (sg * b[0], b[1] - b[2], .8)], 'vert', lisse=False, separe=False, lum=1)
    poignee(T, 7.8, 2.6, 'vert', 5); anneau(T, P, 7.2)
    if g: anneau(T, P, 35.5, ep=1.5)
    T.gemme(0, 8.5, 2 if g else 1)
    return T, ((-39 if g else -36, -6.5), (39 if g else 36, -6.5)), LIN
RA = [(12, 11.6), (18.2, 9.7), (24.2, 5.2), (29.8, -.2)]

def arc(f, t=0):
    if f == 1: T, c, cc = f1(); return T.rendu(c, cc)
    R = RA; T, c, cc = A(f)
    if f == 3: runes(T, R[1:2], lambda s: 0)               # première rune gravée, encore éteinte
    if f < 4: return T.rendu(c, cc)
    # l'éclat part de la gemme et court vers les pointes (6 images)
    runes(T, R, lambda s: 3 if R[(t) % 6 if t % 6 < len(R) else 0][0] == s and t % 6 < len(R) else 2)
    im = T.rendu(c, ENERGIE(t)); p = im.load()
    plein = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]}
    for k in range(9):                                       # poussières de lumière qui montent
        s = -36 + k * 9; x, y = ecran(s, (16 if k % 2 else -13) + (k * 5) % 6); x = round(x); y = round(y) - (t + k * 2) % 6
        if 0 <= x < N and 0 <= y < N and (x, y) not in plein: p[x, y] = RUNE[2 if (t + k) % 3 else 3]
    return im

def dans_la_main(f, base, t=0):
    """Lisa F1 avec l'arc du palier f. Palier 1 : arc d'origine du sprite validé, inchangé."""
    global PROJ, KW
    if f == 1: return base.copy()
    im = base.copy(); p = im.load()
    for y in range(24, 50):                                  # retire l'arc d'origine, garde la main
        for x in range(43, 64):
            if (y <= 42 and x >= 49) or (y == 43 and x >= 49) or (y == 44 and x >= 50) or y >= 46: p[x, y] = (0, 0, 0, 0)
    avant = {(x, y): p[x, y] for y in range(41, 46) for x in range(44, 50) if p[x, y][3]}
    k = {2: .50, 3: .54, 4: .57}[f]; q0 = {2: 8.6, 3: 7.8, 4: 7.4}[f]
    def proj(s, q):
        an = math.radians(17 if s < 0 else 9)              # penché vers l'avant, comme l'arc d'origine
        a = s * k * (1 if s < 0 else .6); b = (q - q0) * k * .8
        return 48.5 - a * math.sin(an) + b * math.cos(an), 43.5 + a * math.cos(an) + b * math.sin(an)
    PROJ, KW = proj, .46
    try:
        T, c, cc = A(f)
        cible = RA if f == 4 else RA[1:2] if f == 3 else []
        for i, (s, q) in enumerate(cible):                   # runes réduites à 2 px
            for sg in (-1, 1):
                x, y = map(round, proj(sg * s, q))
                for d in ((0, 0), (0, 1)) if sg < 0 else ((0, 0),):
                    if (x + d[0], y + d[1]) in T.c: T.c[x + d[0], y + d[1]] = (RUNE[3] if t % 6 == i else RUNE[2]) if f == 4 else M['vert'][4]
        bow = T.rendu(c, ENERGIE(t) if f == 4 else cc)
    finally: PROJ, KW = None, 1
    b = bow.load()
    for y in range(N):                                       # la corde passe derrière le corps
        for x in range(N):
            if b[x, y][3] and p[x, y][3] and (x, y) not in T.c and not any((x + i, y + j) in T.c for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): b[x, y] = (0, 0, 0, 0)
    im.alpha_composite(bow); p = im.load()
    for (x, y), c in avant.items(): p[x, y] = c
    return im

if __name__ == '__main__':
    for f in (1, 2, 3, 4): arc(f).save(os.path.join(OUT, f'arc-lisa-f{f}.png'))
