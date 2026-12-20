# Champirault en style « bourg serré » : vue aérienne lointaine, petites maisons serrées le long de rues courbes,
# toits de tuiles variés, jardins et arbres colorés, champs en patchwork, forêt sombre autour.
# Usage : python3 champirault_bourg.py DOSSIER_SORTIE [POLICES]
import sys, os, random, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_village import vnoise, dist_poly, composer, police, bandeau, mix, sombre, clair, Spr

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
FONTS = sys.argv[2] if len(sys.argv) > 2 else '/tmp/carte'
os.makedirs(OUT, exist_ok=True)
W, H, S = 256, 256, 4
from batiments_bourg import *

# ---------- sol ----------
ys, xs = np.mgrid[0:H, 0:W]; X, Y = xs.astype(float), ys.astype(float)
n1, n2, n3 = vnoise(30, 1, W, H), vnoise(10, 2, W, H), vnoise(3, 3, W, H)
img = np.zeros((H, W, 3), np.uint8)
# champs en patchwork (cellules de Voronoï irrégulières)
rng = np.random.default_rng(8)
pts = rng.uniform(0, 1, (26, 2)) * [W, H]
dd_ = np.stack([np.hypot(X + (n2 - 0.5) * 14 - px, Y + (n1 - 0.5) * 14 - py) for px, py in pts])
cell = dd_.argmin(0)
CHAMPS = [(200, 214, 150), (184, 204, 132), (214, 220, 160), (170, 196, 120), (196, 176, 132), (222, 214, 150), (160, 186, 112)]
cc = rng.integers(0, len(CHAMPS), len(pts))
img[:] = np.array(CHAMPS)[cc[cell]]
srt = np.sort(dd_, 0); haie = (srt[1] - srt[0]) < 1.2
img[haie] = (120, 150, 86)
labour = (np.array(CHAMPS)[cc[cell]][..., 0] == 196) & ((X + Y * 0.3) % 4 < 1)
img[labour] = (176, 150, 110)
# forêt sombre (haut et coins)
F = (((X - 128) / 128) ** 2 + ((Y - 140) / 122) ** 2) > 1 + (n1 - 0.5) * 0.7
F |= (Y < 36 + (n2 - 0.5) * 16)
img[F] = (66, 96, 64)
img[F & (n3 > 0.55)] = (82, 116, 74)
img[F & (n3 < 0.3)] = (52, 80, 56)
# falaise et mine en haut
top = 10 + (vnoise(16, 7, W, 1)[0] - 0.5) * 8
bot = 26 + (vnoise(12, 8, W, 1)[0] - 0.5) * 10
CL = (Y > top[None]) & (Y < bot[None])
img[CL] = (150, 140, 132); img[CL & ((X + Y // 2) % 6 < 2)] = (124, 114, 110); img[CL & (X > 128)] = mix((150, 140, 132), (100, 90, 96), 0.3)
img[CL & ~np.roll(CL, -1, 0)] = INK
# village : jardins clairs dans le noyau
NOYAU = ((X - 128) / 84) ** 2 + ((Y - 136) / 80) ** 2 < 1 + (n2 - 0.5) * 0.3
img[NOYAU & ~F] = (170, 200, 120)
img[NOYAU & ~F & (n3 > 0.6)] = (150, 186, 104)
# rues
RUES = [([(84, 30), (96, 60), (112, 96), (124, 120)], 3.4),
        ([(190, 30), (178, 64), (156, 100), (138, 122)], 3.4),
        ([(130, 134), (126, 170), (114, 210), (106, 256)], 3.8),
        ([(40, 120), (80, 128), (120, 128)], 2.6),
        ([(140, 132), (184, 140), (226, 132)], 2.6),
        ([(98, 78), (70, 96), (56, 140), (70, 178), (112, 196)], 2.4),
        ([(170, 82), (196, 108), (204, 156), (186, 190), (128, 190)], 2.4),
        ([(126, 170), (160, 214), (196, 240)], 2.2)]
dp = np.full((H, W), 99.0)
for p, w in RUES: dp = np.minimum(dp, dist_poly(X, Y, p) / w)
PLACE = ((X - 130) / 18) ** 2 + ((Y - 128) / 12) ** 2 < 1
RUE = ((dp < 1) | PLACE) & ~CL
img[((dp < 1.3) | (((X - 130) / 19.5) ** 2 + ((Y - 128) / 13) ** 2 < 1)) & ~CL & ~RUE] = (200, 180, 150)
img[RUE] = (240, 226, 196)
img[RUE & (n3 > 0.75)] = (226, 210, 178)

# ---------- objets ----------
OBJ = []
boites = []
def libre(x, y, sp, marge=1):
    x0, x1 = x - sp.ox + 2, x - sp.ox + sp.w - 2; y0, y1 = y - sp.oy + 2, y + 1
    if x0 < 0 or x1 >= W or y0 < 0 or y1 >= H: return False
    if dp[y0:y1, x0:x1].min() < 1.05 or PLACE[y0:y1, x0:x1].any() or CL[y0:y1, x0:x1].any() or F[y0:y1, x0:x1].any(): return False
    for (a, b, c, d) in boites:
        if not (x1 + marge < a or c + marge < x0 or y1 + marge < b or d + marge < y0): return False
    return True
def add(sp, x, y, force=False, marge=1):
    if force or libre(x, y, sp, marge):
        OBJ.append((y, sp, x)); boites.append((x - sp.ox + 2, y - sp.oy + 2, x - sp.ox + sp.w - 2, y + 1)); return True
    return False
TAV, ATL, ECO = (124, 120), (170, 150), (82, 150)
add(taverne_b(), *TAV, force=True)
add(atelier_b(), *ATL, force=True)
add(ecole_b(), *ECO, force=True)
# mine
mine = Spr(14, 12, 7, 10); mine.rect(-4, -7, 4, 0, (30, 22, 28)); mine.rect(-5, -8, 5, -8, (120, 80, 50)); mine.rect(-5, -7, -5, 0, (120, 80, 50)); mine.rect(5, -7, 5, 0, (120, 80, 50)); mine.contour(INK)
add(mine, 190, int(bot[190]) + 1, force=True)
# maisons le long des rues
rr = random.Random(2)
for (p, w) in RUES:
    for (a, b) in zip(p, p[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L / 2.5)
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        for i in range(n):
            t = i / max(n, 1); x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            for side, rang in [(-1, 0), (1, 0), (-1, 1), (1, 1)]:
                off = w * 1.1 + 3 + rang * 9 + rr.uniform(0, 2)
                hx, hy = int(x + nx * off * side), int(y + ny * off * side + 4)
                if rr.random() < 0.9:
                    sp = petite_maison(rr.randint(6, 10), rr.randint(5, 8), 3, rr.choice(['long', 'pignon', 'long']), rr.randrange(len(TOITS)), rr.randint(0, 9999))
                    add(sp, hx, hy, marge=0)
# arbres dans les jardins et en lisière
for i in range(1600):
    x, y = rr.randint(0, W - 1), rr.randint(0, H - 1)
    if F[y, x] or CL[y, x]: continue
    dens = 0.9 if NOYAU[y, x] else 0.08
    if rr.random() < dens:
        pal = rr.choices(ARBRES, [0.35, 0.25, 0.14, 0.12, 0.14] if NOYAU[y, x] else [0.6, 0.3, 0.0, 0.0, 0.1])[0]
        add(arbre_b(rr.choice([3, 3, 4]), pal), x, y, marge=-1)
# lisière de forêt en boules
for i in range(2500):
    x, y = rr.randint(0, W - 1), rr.randint(0, H - 1)
    if F[y, x] and not CL[y, x] and rr.random() < 0.25:
        OBJ.append((y, arbre_b(rr.choice([3, 4, 5]), ((44, 70, 50), (66, 98, 64), (90, 124, 80))), x))

im = composer(img, OBJ, ombre=((60, 80, 60), 0.3), decal=(0.6, 0.4))
fin = im.convert('RGB')
fin.save(os.path.join(OUT, 'champirault-bourg-x1.png'))
big = fin.resize((W * S, H * S), Image.NEAREST)
big.save(os.path.join(OUT, 'champirault-bourg-sans-noms.png'))
dd = ImageDraw.Draw(big); dd.fontmode = '1'
fB, fT = police(FONTS, 18), police(FONTS, 32)
bandeau(dd, W * S / 2, 8 * S, 'Champirault', fT)
for (x, y, t) in [(TAV[0], TAV[1] + 5, 'Taverne'), (ATL[0] + 6, ATL[1] + 5, "Atelier d'Abel"), (ECO[0], ECO[1] + 5, 'École'),
                  (190 + 18, int(bot[190]) - 2, 'Mine'), (130, 140, 'Place de la fête')]:
    bandeau(dd, x * S, y * S, t, fB)
big.save(os.path.join(OUT, 'champirault-bourg.png'))
print('ok', len(OBJ))
