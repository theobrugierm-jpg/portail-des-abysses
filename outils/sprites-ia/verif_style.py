"""Vérifie un sprite 64x64 contre les mesures du guide (GUIDE-STYLE.md, section « Repères chiffrés »).
Usage : python3 verif_style.py sprite.png [autre.png ...]
Mesures faites sur les pixels opaques : taille, couleurs, familles de teintes, contours, or, reflets, nombre de têtes."""
import sys, colorsys
import numpy as np
from PIL import Image

# Fourchettes (25e-75e centile) mesurées sur 97 sprites communs du genre, ramenées à notre toile 64x64.
CIBLES = {
    'hauteur':        (45, 54,  'px de haut (pieds à la pointe la plus haute)'),
    'tetes':          (2.1, 3.0, 'têtes de haut'),
    'couleurs':       (30, 48,  'couleurs différentes'),
    'familles':       (2, 4,    'familles de teintes (>6 % des pixels)'),
    'gris':           (0.05, 0.24, 'part de pixels peu saturés'),
    'or':             (0.01, 0.05, 'part de pixels dorés (rareté 1-2 ; 0,05-0,10 en Très rare)'),
    'reflets':        (0.01, 0.07, 'part de pixels presque blancs'),
    'contour_noir':   (0.0, 0.37, 'part du contour quasi noir'),
    'contour_sat':    (0.52, 0.87, 'saturation médiane du contour'),
    'contour_ecart':  (15, 51,  'écart de luminosité intérieur - contour'),
    'haut_vs_bas':    (1.15, 2.0, 'contour du haut / contour du bas (lumière par le haut)'),
}

def hsv(a):
    r, g, b = a[..., 0] / 255, a[..., 1] / 255, a[..., 2] / 255
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return h, s, mx

def mesure(path):
    C = np.array(Image.open(path).convert('RGBA')).astype(int)
    op = C[..., 3] == 255
    ys, xs = np.nonzero(op)
    H = ys.max() - ys.min() + 1
    h, s, v = hsv(C[..., :3])
    L = (0.299 * C[..., 0] + 0.587 * C[..., 1] + 0.114 * C[..., 2])
    px = C[op][:, :3]
    sat = s[op] > 0.18
    fam = np.bincount(((h[op][sat] / 30).astype(int)) % 12, minlength=12) / op.sum()
    p = np.pad(op, 1)
    up = op & ~p[:-2, 1:-1]; dn = op & ~p[2:, 1:-1]
    bord = op & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    inner = op & ~bord
    # tête : peau la plus haute -> haut du crâne jusqu'au bas du visage
    skin = op & (h > 8) & (h < 40) & (s > 0.12) & (s < 0.55) & (v > 0.78)
    sy, sx = np.nonzero(skin[: ys.min() + int(H * 0.55)])
    tetes = None
    if len(sy) >= 6:
        top = sy.min(); sel = sy < top + 10
        cols = range(sx[sel].min(), sx[sel].max() + 1)
        htop = min(np.nonzero(op[:, c])[0].min() for c in cols)
        tetes = H / (sy[sel].max() + 2 - htop + 1)
    return {
        'hauteur': H,
        'tetes': tetes,
        'couleurs': len({tuple(c) for c in px}),
        'familles': int((fam > 0.06).sum()),
        'gris': float(1 - sat.mean()),
        'or': float(np.mean((h[op] > 36) & (h[op] < 61) & (s[op] > 0.45) & (v[op] > 0.55))),
        'reflets': float(np.mean((v[op] > 0.93) & (s[op] < 0.25))),
        'contour_noir': float(np.mean(L[bord] < 30)),
        'contour_sat': float(np.median(s[bord])),
        'contour_ecart': float(np.median(L[inner]) - np.median(L[bord])),
        'haut_vs_bas': float(np.median(L[up]) / max(1, np.median(L[dn]))),
    }

if __name__ == '__main__':
    for f in sys.argv[1:]:
        m = mesure(f)
        print('\n' + f)
        for k, (lo, hi, lib) in CIBLES.items():
            val = m[k]
            if val is None: print(f'  ?   {k:14} non mesuré'); continue
            ok = 'OK ' if lo <= val <= hi else ('BAS' if val < lo else 'HAUT')
            print(f'  {ok:4}{k:14} {val:7.2f}   repère {lo}-{hi} {lib}')
