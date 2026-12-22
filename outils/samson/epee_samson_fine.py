"""Épée de Samson, version fine (demande de Théo du 22/12 : « plus fin, comme Cendrelame ») : 3 propositions en 128x128.
Même repère que epee_samson.py (s le long de l'épée, d en travers), dont on reprend les outils de dessin.
Usage : python3 outils/samson/epee_samson_fine.py <dossier de sortie>"""
import os, sys, math
import epee_samson as B0
from epee_samson import Epee, R, F, mix, hx
from PIL import Image
N = B0.N = 128
NI = 8
R['ivoire'] = [hx(c) for c in ('2a2836', '5c6278', '98a4b8', 'ccd6e0', 'fafcff')]
XY = B0.XY

def paire(s, d): s, d = round(s), round(d); return XY(s + (s + d) % 2, d)
def ligne(a, b):
    (x0, y0), (x1, y1) = a, b; n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)) for i in range(n + 1)]
# runes : traits en repère de l'épée (avance, travers de -1 à 1)
RUNES = [[(0, 0, 10, 0), (5, 0, 8, 1), (2, 0, 5, 1)], [(0, -1, 4, 1), (4, 1, 6, -1), (6, -1, 10, 1)], [(0, 0, 10, 0), (7, -1, 10, 0), (7, 1, 10, 0)],
         [(0, -1, 10, 1), (0, 1, 10, -1)], [(0, 0, 10, 0), (3, -1, 6, 1)], [(0, 1, 5, -1), (5, -1, 10, 1), (5, -1, 10, -1)]]
def rune(E, k, s, d, w, c, L=1.):
    q = [p for a, b, e, f in RUNES[k % 6] for p in ligne(paire(s + a * L, d + b * w), paire(s + e * L, d + f * w))]
    E.pts(q, c)
def chauffe(c, k, h):
    h = round(max(0, min(1, h)) * 7) / 7                     # paliers nets, pas de dégradé lisse
    return mix(c, F[(1, 2, 3, 5)[k - 1]], h)
def bague(E, s, w, ep=2, mat='or_'):
    E.pose({(x, y): (R[mat][4 if x + y - N < -w * .4 else 3 if x + y - N < w * .3 else 2 if x + y - N < w * .8 else 1], mat)
            for x in range(N) for y in range(N) if abs(x - y - s) <= ep and abs(x + y - N) <= w})
def fusee(E, s0, s1, w, mat):
    """Poignée de cuir, plus mince aux bouts, avec un fil d'or en spirale."""
    f = {}
    for y in range(N):
        for x in range(N):
            s, d = x - y, x + y - N; ww = w + .9 * math.sin(math.pi * (s - s0) / (s1 - s0))
            if s0 <= s <= s1 and abs(d) <= ww:
                k = 4 if d < -ww * .6 else 3 if d < 0 else 2 if d < ww * .6 else 1; z = (s + d) % 10
                f[x, y] = (R['or_'][max(1, k)], 'or_') if z < 2 else (R[mat][max(1, k - (z in (2, 3)))], mat)
    E.pose(f)

L0, L1 = -58, 116
# ---------------------------------------------------------------- A : lame de l'aube
def A(vif, t):
    E = Epee()
    def demi(s): r = L1 - s; return min(7.4 - (s - L0) * .012, .125 * r + .3)
    def teinte(s, d):
        w = demi(s); h = .05 + .95 * max(0, (s + 10) / 120); g = 2 if s < 58 else 1 if s < 64 else 0 if s < 72 else -1
        if s < L0 + 10 and abs(d) > g: return (R['or_'][3 if d < 0 else 1] if s < L0 + 9 else R['or_'][4 if d < 0 else 2], 'or_')     # talon doré
        if abs(d) <= g: return (F[2 if d < 1 else 1] if vif else R['sang'][1 if d < 1 else 2], 'rubis')
        k = 4 if d <= -w + 1 else 1 if d >= w - 1 else 3 if d < 0 else 2
        if abs(d) == g + 1 and s < 72: k = 2 if d < 0 else 3                        # bord de la gouttière
        if (s + 2 * d) % 46 < 5 and k in (2, 3): k += 1                               # reflets qui traversent la lame
        return chauffe(R['ivoire'][k], k, h) if vif else R['ivoire'][k]
    E.lame(L0, L1, lambda s, d: abs(d) <= demi(s), teinte, 'ivoire')
    for i, s in enumerate(range(-44, 50, 16)): rune(E, i, s, 0, 2, F[6] if vif and (t - i) % NI < 2 else F[5] if vif else R['or_'][3])
    # garde : fin croissant et rayons de soleil levant
    for an, l, w in ((34, 17, 1.3), (62, 14, 1.3)):
        c, q = math.cos(math.radians(an)), math.sin(math.radians(an)); E.trait([(-62 + 5 * c, 5 * q, w), (-62 + (5 + l) * c, (5 + l) * q, .3)], 'or_', miroir=True)
    E.trait([(-63, 0, 2.2), (-65, 9, 1.7), (-63, 17, 1.4), (-57, 23, 1.1), (-49, 26, .8), (-44, 25, .4)], 'or_', miroir=True)
    for o in (-1, 1): E.gemme(-46, o * 26, 0, vif, serti=False)
    fusee(E, -102, -70, 3, 'cuir'); bague(E, -69, 5, 1); bague(E, -86, 4, 1)
    E.trait([(-107, 0, 3.4), (-107.5, 0, 3.4)], 'or_'); E.trait([(-112, 0, 1.4), (-116, 0, .7)], 'or_')
    E.gemme(-106, 0, 1, vif, serti=False); E.gemme(-62, 0, 2, vif)
    return E, demi, lambda s: 0

# ---------------------------------------------------------------- B : flamberge
def B(vif, t):
    E = Epee(); T = 29
    ax = lambda s: 3.3 * math.sin((s - L0) * 2 * math.pi / T) * min(1, (s - L0) / 16) * max(0, min(1, (L1 - 4 - s) / 60))
    def demi(s): r = L1 - s; return min(6.4 - (s - L0) * .011, .2 * r + .5 if r < 26 else 9)
    def teinte(s, d):
        e = d - ax(s); w = demi(s); h = .05 + .9 * max(0, (s + 14) / 125)
        if e <= -w + 1.2: k, m = 4, 'ivoire'
        elif e >= w - 1.2: k, m = 2, 'ivoire'
        elif abs(e) < 2.6: k, m = 1, 'sang'
        elif e < 0: k, m = (4 if math.cos((s - L0) * 2 * math.pi / T) < -.55 else 3), 'sang'
        else: k, m = 2, 'sang'
        c = R[m][k]; return (chauffe(c, k, h) if vif else c, m)
    E.lame(L0, L1, lambda s, d: abs(d - ax(s)) <= demi(s), teinte, 'sang')
    for i, s in enumerate(range(-46, 66, 15)):                # runes qui serpentent avec la lame
        q = [p for a, b, e, f in RUNES[(i + 1) % 6] for p in ligne(paire(s + a, ax(s + a) + 2 * b), paire(s + e, ax(s + e) + 2 * f))]
        E.pts(q, F[6] if vif and (t - i) % NI < 2 else F[5] if vif else R['or_'][3])
    # garde : deux flammes d'or qui s'enroulent, plus une pointe vers la main
    E.trait([(-63, 0, 2.2), (-66, 8, 1.7), (-64, 17, 1.5), (-56, 23, 1.3), (-46, 23, 1.1), (-41, 18, .9), (-44, 14, .8), (-48, 16, .6)], 'or_', miroir=True)
    E.trait([(-65, 12, 1.3), (-71, 18, 1), (-73, 25, .8), (-69, 31, .4)], 'or_', miroir=True)
    fusee(E, -102, -70, 3, 'noir'); bague(E, -69, 5, 1); bague(E, -102, 4, 1)
    E.trait([(-105, 0, 2.6), (-109, -1, 2.4), (-114, -3, 1.5), (-118, 0, .5)], 'or_')
    E.gemme(-107, 1, 0, vif, serti=False); E.gemme(-62, 0, 2, vif)
    return E, demi, ax

# ---------------------------------------------------------------- C : lame fendue
def C(vif, t):
    E = Epee(); L0 = -68; F0, F1 = -54, 28                     # garde réduite, lame rallongée (Théo, 22/12)
    def demi(s): r = L1 - s; return min(7.2 + 1.2 * math.sin(math.pi * max(0, min(1, (s - F0) / (F1 - F0)))), .15 * r + .3)
    def fente(s): return -1 if not F0 <= s <= F1 else min(2, (s - F0) // 3, (F1 - s) // 6)
    ponts = (-30, -2)
    def teinte(s, d):
        w = demi(s); f = fente(s); h = .9 * max(0, (s - 10) / 106)
        if f >= 0 and abs(d) <= f: return (F[6 if abs(d) < 1 or (s - 5 * t) % 40 < 18 and abs(d) < 2 else 5 if abs(d) < 2 else 4], 'rubis')
        if f >= 0 and abs(d) <= f + 2 or f < 0 and abs(d) <= 1 and s < 36: return (F[4] if vif else R['or_'][3 if d >= 0 else 2], 'or_')
        k, m = (1, 'nuit') if abs(d) < 3 and 36 <= s < 92 else (4, 'acier') if d <= -w + 1 else (1, 'nuit') if d >= w - 1 else (3, 'nuit') if d < 0 else (2, 'nuit')
        if (s + 2 * d) % 52 < 5 and m == 'nuit': k += 1
        c = R[m][k]; return (chauffe(c, k, h) if vif else c, m)
    E.lame(L0, L1, lambda s, d: abs(d) <= demi(s) and (vif or fente(s) < 0 or abs(d) > fente(s)), teinte, 'nuit')
    if not vif:
        E.vide = {(x, y) for x in range(N) for y in range(N) if abs(x + y - N) <= fente(x - y)}
        for s in ponts:
            E.pose({XY(s + k, d): (R['or_'][4 if k < 2 else 2], 'or_') for d in range(-4, 5) for k in range(4) if (s + k + d) % 2 == 0}, False)
    for i, s in enumerate(range(40, 84, 15)):                  # runes sur l'axe, au-dessus de la fente
        rune(E, i + 2, s, 0, 2, F[6] if vif and (t - i) % NI < 2 else F[5] if vif else F[3])
    # garde : ailes fines et courtes, une plume d'or et une plume de fer
    E.trait([(-70, 4, 1.3), (-65, 8, 1.1), (-58, 10, .4)], 'nuit', miroir=True)
    E.trait([(-72, 0, 2), (-73, 6, 1.6), (-70, 12, 1.3), (-64, 16, 1), (-56, 18, .4)], 'or_', miroir=True)
    fusee(E, -103, -78, 3, 'cuir'); bague(E, -78, 4, 1); bague(E, -103, 4, 1)
    E.trait([(-106, 0, 2.4), (-109, 0, 2.5), (-113, 0, 1.6), (-119, 0, .4)], 'or_')
    E.gemme(-108, 0, 0, vif, serti=False); E.gemme(-72, 0, 1, vif)
    return E, demi, lambda s: 0

def flammes(demi, ax, t, g):
    """Langues fines le long du tranchant haut, de plus en plus vives vers la pointe."""
    niv = {}
    for i, s in enumerate(range(-40, 106, 7)):
        d = ax(s) - demi(s); x0, y0 = (N + d + s) / 2 + 1, (N + d - s) / 2 + 1.5; ph = 2 * math.pi * (t / NI + i * .37 + g)
        h = (6 + (0, 7, 2, 10, 4)[(i * 2 + int(g * 10)) % 5] + 2.2 * math.sin(ph)) * (.45 + .55 * min(1, i / 9)); w = 3.2
        for y in range(max(0, int(y0 - h) - 1), int(y0) + 1):
            u = max(0, (y0 - y) / h)
            if u > 1: continue
            cx = x0 - 3.5 * u ** 1.4 + 1.5 * math.sin(ph + 4.5 * u) * u; ww = w * (1 - u) ** .8
            for x in range(max(0, int(cx - 5)), min(N, int(cx + 6))):
                e = 1 - abs(x - cx) / max(ww, .3)
                if e < 0 and abs(x - cx) > .5: continue
                niv[x, y] = max(niv.get((x, y), 0), max(0, e) * .5 + (1 - u) * .58)
    return {q: F[5 if v > .86 else 4 if v > .66 else 3 if v > .48 else 2 if v > .28 else 1] for q, v in niv.items()}

def rendu(ver, vif=False, t=0):
    E, demi, ax = dict(A=A, B=B, C=C)[ver](vif, t); g = dict(A=.1, B=.4, C=.7)[ver]; im = Image.new('RGBA', (N, N)); p = im.load()
    if vif:
        for (x, y), c in flammes(demi, ax, t, g).items(): p[x, y] = c
    for (x, y), m in E.m.items():
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if 0 <= q[0] < N and 0 <= q[1] < N and q not in E.c and q not in E.vide:
                if vif and p[q][3] and dy != 1: continue
                p[q] = mix(R[m][0], R[m][1], .45) if dy == -1 or dx == -1 else R[m][0]
    for (x, y), c in E.c.items():
        if 0 <= x < N and 0 <= y < N: p[x, y] = c
        else: print('hors cadre', ver, x, y)
    if vif:
        for k in range(13):                                    # étincelles
            a = (t + k * 3.3) % NI / NI; x = int(40 + k * 6.3 - 4 * a + 2 * math.sin(k * 9 + a * 6)); y = int(74 - k * 5.6 - 16 * a)
            if 0 <= x < N and 0 <= y < N and not p[x, y][3]: p[x, y] = F[5 if a < .4 else 4 if a < .75 else 2]
    return im

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for v in 'ABC':
        rendu(v).save(f'{out}/samson-fine-{v}-endormie.png')
        for t in range(NI): rendu(v, True, t).save(f'{out}/{"." * (t > 0)}samson-fine-{v}-eveillee{t or ""}.png')
