"""Lignée de cendre de Lisa (Théo, 29/12/2026) : les formes et l'arc du 21/12, repris matière par matière. Voir lignee_finale.py."""
import os, sys, math
from PIL import Image
import arc_lisa as R, cendre_f1 as F1
import lignee_lisa as L
M, N = R.M, 64; rampe = lambda s: [R.hx(c) for c in s.split()]
VERT = list(M['vert']); CENDRE = rampe('2e282c 575054 827b7a b0aaa4 e4dfd6')
SOMBRE = rampe('2a2226 433b40 5e5658 7f7776 a89f99'); M['cendre'] = CENDRE; M['braise'] = rampe('4a140c a8341a e8641c ffa03c ffe8b0'); M['charbon'] = rampe('160e12 2c2226 463a3c 6a5a58 9c8a84')
M['sauge'] = rampe('0c201c 26443a 4c6650 7c8f70 b4bc9c')          # vert qui se fane, entre la feuille et la cendre
M['gemme'][:] = rampe('2e0a08 9c2c10 ec661c ffb450 fff2cc'); R.RUNE[:] = rampe('4a140c c8481c ff9438 fff0c0')
FEU = {2: 'sauge', 3: 'cendre', 4: 'cendre'}; F = 0

_feuille = R.Toile.feuille
def feuille(self, s, q, a, l=7, w=1.9, mat=None, lum=0):
    """Les feuilles fanent (forme 2), puis brûlent : corps de cendre, pointe de braise."""
    _feuille(self, s, q, a, l, w, FEU[F], lum)
    if F > 2 and not R.PROJ:
        x, y = map(round, R.ecran(s + math.cos(math.radians(a)) * l * .92, q + math.sin(math.radians(a)) * l * .92))
        for d in ((0, 0), (-1, 0), (0, 1)):
            if (x + d[0], y + d[1]) in self.c and self.mat[x + d[0], y + d[1]] == 'cendre': self.pt(x + d[0], y + d[1], M['braise'][3 if d == (0, 0) else 2], 'braise')
R.Toile.feuille = lambda self, s, q, a, L=7, w=1.9, mat=None, lum=0: feuille(self, s, q, a, L, w, mat, lum)
_trait = R.Toile.trait
def trait(self, pts, mat, **k):
    if mat in ('if_', 'noyer'):                                             # le bois brûle depuis les pointes
        seuil = {2: 21, 3: 8, 4: 0}[F]; bois = mat; mat = lambda u, e, s: 'charbon' if abs(s) + 3 * math.sin(e * 6) > seuil else bois
    elif mat == 'vert' and k.get('separe') is False: mat = 'braise'         # le lierre devient une fissure de braise
    return _trait(self, pts, mat, **k)
R.Toile.trait = trait
_rune = R.rune; R.rune = lambda T, k, x, y, e: _rune(T, k, x, y, e or 1)

_cape = L.cape
def cape(pans, ton, ourlet=None):
    im = _cape(pans, ton, ourlet); p = im.load()
    for y in range(N):
        for x in range(N):
            c = p[x, y]
            if not c[3]: continue
            if c in M['or_']: p[x, y] = M['braise'][3 if (x + y) % 3 else 4]; continue          # l'ourlet couve comme un papier qui brûle
            if F == 4 and c in CENDRE: p[x, y] = SOMBRE[CENDRE.index(c)]      # plus sombre que les cheveux, pour les détacher
            if F == 4 or c not in VERT: continue
            d = x - (y - 40) * .35 + (y % 3) * .8
            a, b = {2: (15, 19), 3: (25, 28)}[F]
            i = VERT.index(c)
            if d < a: p[x, y] = CENDRE[i]
            elif d < b: p[x, y] = M['sauge'][i]
    return im
L.cape = cape
def base(f):
    """Forme 1 (dosage B), puis de plus en plus de cendre dans les cheveux ; le châtain reste autour du visage."""
    im = F1.BASE.copy(); p = im.load(); F1.meches(p, {1: 18, 2: 21, 3: 24.5, 4: 28}[f]); F1.meche_claire(p); F1.doigts(p, f > 2); return im
def lisa(f, t=0):
    global F
    F = f
    if f == 1: im = base(1); F1.retouche(im.load()); return im
    v = CENDRE if f == 4 else VERT
    M['vert'][:] = v; L.C.update(zip('12345', v))
    if f == 3: L.C.update(zip('abcde', M['charbon']))
    if f == 4: L.C.update(zip('vwxyz', M['charbon']))
    L.C['R'], L.C['W'], L.C['r'] = R.RUNE[2], R.RUNE[3], R.RUNE[1]
    if f == 3: M['if_'], garde = M['charbon'], M['if_']
    if f == 4: M['noyer'], garde = M['charbon'], M['noyer']
    L.BASE = base(f)
    tenue = L.tenue(f, t)
    if f == 3: M['if_'] = garde
    if f == 4: M['noyer'] = garde
    M['vert'][:] = VERT                                                     # la poignée de l'arc reste verte
    _t = L.tenue; L.tenue = lambda *a: tenue
    try:
        im = L.lisa(f, t)
        if f == 3:                                                          # rune endormie de l'arc réduit : une braise
            p = im.load()
            for y in range(N):
                for x in range(47, N):
                    if p[x, y] == VERT[4] and y < 38: p[x, y] = M['braise'][2]
        return im
    finally: L.tenue = _t
def arc(f, t=0):
    global F
    F = f; M['vert'][:] = VERT; return R.arc(f, t)
