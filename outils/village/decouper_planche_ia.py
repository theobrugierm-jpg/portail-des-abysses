# Découpe la planche de bâtiments générée par Théo sur sprite-ai.art (ia/planche-batiments.svg) :
# un PNG par bâtiment, avec notre contour d'encre, plus une version enneigée (toits blancs, bord du toit gardé).
# Usage : python3 decouper_planche_ia.py DOSSIER_SORTIE
import re, sys, os
import numpy as np
from PIL import Image
from collections import deque
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ia', 'planche-batiments.svg')

# 1. SVG (un rectangle par pixel) -> image
s = open(SVG).read()
vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', s); W, H = int(vb.group(1)), int(vb.group(2))
a = np.zeros((H, W, 4), np.uint8)
for m in re.finditer(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="#([0-9A-Fa-f]{6})"', s):
    x, y, w, h = map(int, m.groups()[:4]); c = m.group(5)
    a[y:y+h, x:x+w] = (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255)
Image.fromarray(a).save(os.path.join(OUT, 'ia_planche_batiments.png'))

# 2. fond retiré puis composantes connexes (une par bâtiment)
bg = (a[..., :3] == (252, 250, 250)).all(-1)
a[bg, 3] = 0
op = ~bg
lab = np.zeros((H, W), int); n = 0
for y in range(H):
    for x in range(W):
        if op[y, x] and not lab[y, x]:
            n += 1; q = deque([(y, x)]); lab[y, x] = n
            while q:
                cy, cx = q.popleft()
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = cy + dy, cx + dx
                        if 0 <= yy < H and 0 <= xx < W and op[yy, xx] and not lab[yy, xx]:
                            lab[yy, xx] = n; q.append((yy, xx))
comps = []  # non utilisé ensuite, gardé pour contrôle
for i in range(1, n + 1):
    ys, xs = np.nonzero(lab == i)
    comps.append(dict(id=i, n=len(ys), box=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], cell=[int(xs.mean() // 85), int(ys.mean() // 85)]))

# 3. contour d'encre et version enneigée
INK = (36, 30, 50)
WALL = [(239, 230, 224), (207, 192, 196), (184, 160, 188), (174, 145, 174), (192, 168, 192)]
ROOF = [(229, 141, 103), (219, 169, 141), (190, 134, 117), (182, 92, 89), (168, 106, 85), (160, 108, 96), (101, 88, 130), (84, 61, 110), (119, 115, 140), (146, 145, 156)]
OUTL = [(55, 16, 32)]
SNOW = [(250, 252, 255), (226, 232, 248), (198, 206, 236), (170, 178, 220)]
PIECES = {3: 'maison_colombage', 1: 'auberge', 2: 'maison_auvents', 4: 'clocher', 5: 'tour_de_guet', 6: 'grande_auberge',
          9: 'maison_de_pierre', 7: 'atelier_potence', 10: 'lanterne', 8: 'maison_blanche', 11: 'etal_marche'}
def eq(img, cols):
    m = np.zeros(img.shape[:2], bool)
    for c in cols: m |= (img[..., :3] == c).all(-1)
    return m
def contour(img):
    al = img[..., 3] > 0
    p = np.pad(al, 1); n = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    o = img.copy(); o[n & ~al] = (*INK, 255); return o
def neige(img):
    o = img.copy(); H, W = img.shape[:2]
    op = img[..., 3] > 0; wall = eq(img, WALL) & op; roof = eq(img, ROOF) & op
    tuile = eq(img, ROOF + [(142, 93, 93), (123, 65, 75), (106, 47, 62), (155, 81, 78), (87, 35, 49), (113, 53, 73)]) & op
    lum = img[..., :3].astype(float) @ [0.3, 0.55, 0.15]
    for x in range(W):
        ws = np.nonzero(wall[:, x])[0]
        solide = [y for y in ws if wall[y:y + 4, x].all()]
        yw = min(solide) if solide else (ws.min() if len(ws) else H)
        col = np.nonzero(op[:, x])[0]
        if not len(col): continue
        if not len(ws) and nom_courant[0] == 'lanterne': continue
        T = roof if nom_courant[0] == 'clocher' else tuile
        cand = [y for y in col if y < yw and T[y, x] and not (x > 0 and wall[y, x - 1] and wall[y + 1, x - 1]) and not (x < W - 1 and wall[y, x + 1] and wall[y + 1, x + 1])]
        if not cand: continue
        bas = max(cand)
        for y in cand:
            if y >= bas - 1 and len(ws): continue                 # bord du toit gardé (2 px)
            l = lum[y, x]
            o[y, x, :3] = SNOW[0] if l > 150 else SNOW[1] if l > 110 else SNOW[2] if l > 80 else SNOW[3]
    return o
entries = []
nom_courant = ['']
for i, nom in PIECES.items():
    nom_courant[0] = nom
    ys, xs = np.nonzero(lab == i)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    crop = np.zeros((y1 - y0 + 3, x1 - x0 + 3, 4), np.uint8)
    m = (lab[y0:y1 + 1, x0:x1 + 1] == i)
    crop[1:-1, 1:-1][m] = a[y0:y1 + 1, x0:x1 + 1][m]
    for suf, im in [('', contour(crop)), ('_neige', contour(neige(crop)))]:
        Image.fromarray(im).save(os.path.join(OUT, 'ia_' + nom + suf + '.png'))
    entries.append((nom, crop.shape[1], crop.shape[0]))

