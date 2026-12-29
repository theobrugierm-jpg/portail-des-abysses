"""Arc de la forme 4, affiné (retour de Théo, 29/12/2026 : « un peu gros pâté »). Trois versions : A veine, B runes, C éclats (choisie)."""
import sys, math
from PIL import Image
import lignee_cendre as X
R, M, N = X.R, X.M, 64
def eclat_(T, s, q, a, l, w=1.15):
    """Éclat de bois brûlé, fin et pointu, bout incandescent."""
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    X._trait(T, [(s + ca * l * t, q + sa * l * t, ww) for t, ww in ((0, w), (.5, w * .65), (1, .25))], 'charbon', lum=1)
    if not R.PROJ:
        for t, k in ((.8, 2), (1, 3)): x, y = map(round, R.ecran(s + ca * l * t, q + sa * l * t)); T.pt(x, y, M['braise'][k], 'braise')
def veine(T, P, a, b, t=0, trous=True):
    """Fissure de braise d'un pixel au coeur du bois ; l'éclat court de la gemme vers les pointes."""
    cv = [c for c in R.courbe(P, 40) if a <= c[0] <= b]
    for sg in (-1, 1):
        for i, (s, q, w) in enumerate(cv):
            if trous and int(s) % 9 == 8: continue
            x, y = map(round, R.ecran(sg * s, q + .5 * math.sin(s * .9)))
            if (x, y) in T.c and T.mat[x, y] == 'charbon':
                d = (s - a) / (b - a) * 6; T.c[x, y] = M['braise'][4 if abs(d - t % 6) < .7 else 3 if s < (a + b) / 2 else 2]
def A4(v, t=0):
    T = R.Toile()
    P = [(0, 7, 2.1), (8, 10.5, 2.3), (17, 9.5, 2.3), (26, 3, 2), (33.5, -4, 1.5), (38, -5.5, 1), (40, -3, .5)]
    if v == 'B': P = [(s, q, w * (1.16 if 8 <= s <= 26 else 1)) for s, q, w in P]
    F = {'A': [(20, 9.5, 62, 7), (31, -.5, 70, 6)], 'B': [(33.5, -2.5, 75, 6)], 'C': []}[v]
    for s, q, a, l in F: T.feuille(s, q, a, l, 1.5, lum=1); T.feuille(-s, q, 180 - a, l, 1.5, lum=1)
    if v == 'C':
        for s, q, a, l in ((13, 11.5, 40, 8), (22, 7.5, 28, 8), (30, 1, 20, 7)): eclat_(T, s, q, a, l); eclat_(T, -s, q, 180 - a, l)
    for sg in (-1, 1): X._trait(T, [(sg * s, q, w) for s, q, w in P], 'charbon')
    R.poignee(T, 7.4, 2.2, 'vert', 5); R.anneau(T, P, 7, ep=1.8, plus=.5); R.anneau(T, P, 34.5, ep=1.1, plus=.4)
    if v != 'B': veine(T, P, 9, 32, t)
    elif not R.PROJ: R.runes(T, [(12, 10.6), (19, 8.6), (26, 3.2)], lambda s: 3 if [12, 19, 26].index(s) == t % 6 else 2)
    T.gemme(0, 8, 1)
    return T, ((-37, -6), (37, -6)), R.LIN
def arc(v, t=0):
    X.F = 4; M['vert'][:] = X.VERT; T, c, _ = A4(v, t); im = T.rendu(c, R.ENERGIE(t)); p = im.load()
    for k in range(5):
        x, y = R.ecran(-30 + k * 15, 15 + k * 3 % 5); x, y = round(x), round(y) - (t + k * 2) % 6
        if 0 <= x < N and 0 <= y < N and not p[x, y][3]: p[x, y] = R.RUNE[2 if (t + k) % 3 else 3]
    return im
def lisa(v, t=0):
    garde = R.A, R.RA; R.A = lambda f, t_=None: A4(v, t); R.RA = [(12, 10.6), (19, 8.6), (26, 3.2)] if v == 'B' else []
    try: return X.lisa(4, t)
    finally: R.A, R.RA = garde
