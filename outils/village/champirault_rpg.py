# Champirault en style « RPG verdoyant » : vue de dessus, chemins de terre, grands arbres ronds, fin d'été.
# Usage : python3 champirault_rpg.py DOSSIER_SORTIE [POLICES]
import sys, os, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_village import vnoise, dist_poly, composer, fumee, police, bandeau, mix, Spr
import batiments_rpg as B
from batiments_rpg import PAL_RPG as P

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
FONTS = sys.argv[2] if len(sys.argv) > 2 else '/tmp/carte'
os.makedirs(OUT, exist_ok=True)
W, H, S = 320, 240, 3
ys, xs = np.mgrid[0:H, 0:W]; X, Y = xs.astype(float), ys.astype(float)
n1, n2, n3 = vnoise(20, 1, W, H), vnoise(7, 2, W, H), vnoise(2.5, 3, W, H)
rng = np.random.default_rng(5)

# ---------- herbe ----------
G = [(52, 98, 44), (66, 118, 50), (82, 136, 56), (104, 156, 64)]
v = n1 * 0.6 + n2 * 0.4
img = np.zeros((H, W, 3), np.uint8)
img[:] = G[1]
img[v > 0.55] = G[2]
img[v > 0.7] = G[3]
img[v < 0.35] = G[0]
touffe = rng.random((H, W)) < 0.05
img[touffe & (n3 > 0.5)] = G[3]
img[np.roll(touffe, 1, 0) & (n3 > 0.5)] = G[0]
fl = rng.random((H, W)) < 0.004
cols = np.array([(240, 230, 200), (230, 200, 80), (210, 110, 160)])
img[fl] = cols[rng.integers(0, 3, fl.sum())]

# ---------- falaise rocheuse (Échine) en haut, avec la mine ----------
top = 4 + (vnoise(16, 7, W, 1)[0] - 0.5) * 8
bot = 30 + (vnoise(12, 8, W, 1)[0] - 0.5) * 14 + 8 * np.exp(-((np.arange(W) - 70) / 50) ** 2)
CL = (Y > top[None]) & (Y < bot[None])
R = [(150, 140, 136), (122, 114, 114), (96, 88, 92), (70, 64, 72)]
rid = (X + vnoise(6, 9, W, H) * 10 + np.sin(Y * 0.3) * 1.5) % 10 / 10
k = np.where(rid < 0.3, 0, np.where(rid < 0.7, 1, 2)) + ((Y - top[None]) / (bot - top)[None] > 0.75)
for i in range(4): img[CL & (np.clip(k, 0, 3) == i)] = R[i]
img[CL & ~np.roll(CL, 1, 0)] = (110, 150, 70)
img[CL & ~np.roll(CL, -1, 0)] = (40, 34, 40)
img[np.roll(CL & ~np.roll(CL, -1, 0), 1, 0)] = G[0]
PLAT = Y <= top[None]
img[PLAT] = (60, 110, 48)

# ---------- eau : ruisseau et mare ----------
STREAM = [(0, 70), (16, 92), (30, 120), (36, 150), (52, 176), (72, 196), (78, 210)]
ds = dist_poly(X, Y, STREAM)
MARE = ((X - 84) / 20) ** 2 + ((Y - 214) / 12) ** 2 < 1 + (n2 - 0.5) * 0.3
EAU = ((ds < 3 + n2) | MARE) & ~CL
BORD = (((ds < 4.6 + n2) | (((X - 84) / 22.5) ** 2 + ((Y - 214) / 14) ** 2 < 1 + (n2 - 0.5) * 0.3))) & ~CL & ~EAU
img[BORD] = (120, 110, 96)
img[BORD & (n3 > 0.5)] = (150, 140, 124)
img[EAU] = (64, 168, 162)
img[EAU & (n3 > 0.68)] = (110, 204, 190)
img[EAU & np.roll(BORD, 1, 0)] = (40, 120, 124)
lys = EAU & MARE & (rng.random((H, W)) < 0.012)
img[lys] = (90, 160, 70)

# ---------- chemins de terre ----------
PATHS = [([(252, 30), (248, 52), (232, 72), (210, 92), (184, 112)], 3.4),
         ([(160, 140), (150, 170), (132, 196), (112, 222), (100, 242)], 3.6),
         ([(140, 128), (104, 132), (70, 140), (40, 146)], 3.0),
         ([(182, 130), (218, 138), (262, 146), (300, 150)], 3.0),
         ([(150, 116), (126, 98), (100, 82), (80, 74)], 2.6),
         ([(150, 170), (196, 182), (236, 196), (276, 206)], 2.6)]
dp = np.full((H, W), 99.0)
for p, w in PATHS: dp = np.minimum(dp, dist_poly(X, Y, p) / w)
PLACE = ((X - 160) / 30) ** 2 + ((Y - 128) / 17) ** 2 < 1 + (n3 - 0.5) * 0.1
CH = ((dp < 1) | PLACE) & ~CL & ~PLAT
CHB = ((dp < 1.3) | (((X - 160) / 32) ** 2 + ((Y - 128) / 18.5) ** 2 < 1)) & ~CL & ~PLAT & ~CH
img[CHB] = (122, 84, 58)
img[CH] = (186, 132, 84)
img[CH & (n2 > 0.62)] = (200, 148, 96)
img[CH & (n3 > 0.8)] = (160, 110, 72)
cail = CH & (rng.random((H, W)) < 0.02)
img[cail] = (220, 186, 140)
img[np.roll(cail, 1, 0) & CH] = (140, 96, 64)
PONT = CH & (ds < 4.6 + n2)
img[PONT] = (150, 104, 66); img[PONT & (X % 2 == 0)] = (120, 82, 54)
# pavés sur la place
pav = PLACE & ~CL & ((((X + (Y // 3) % 2 * 2) % 4) == 0) | (Y % 3 == 0)) & (n2 > 0.4)
img[pav] = (164, 116, 76)
# rails
dr = dist_poly(X, Y, [(252, 24), (250, 46)])
img[(dr < 2.4) & (Y % 3 == 0) & ~CL] = (100, 70, 50)
img[(np.abs(dr - 1.8) < 0.5) & ~CL & (Y < 48)] = (70, 66, 76)

# ---------- objets ----------
OBJ = []
def add(sp, x, y): OBJ.append((y, sp, x))
TAV, ATL, ECO, MINE = (156, 112), (270, 124), (58, 128), (252, int(bot[252]) + 1)
add(B.taverne(P), *TAV)
add(B.atelier_mage(P), *ATL)
add(B.ecole(P), *ECO)
add(B.entree_mine(P), *MINE)
add(B.wagonnet(P), 242, 50)
add(B.caisses(P), 266, 50)
add(B.mat_fete(P), 162, 138)
add(B.puits(P), 186, 140)
for x in (124, 128): add(B.tonneau(P), x, 114)
MAISONS = [(98, 80, 'p', dict(w=20, toit='tuile', matiere='torchis', seed=1)),
           (200, 86, 'l', dict(w=26, toit='bardeau', matiere='bois', chem=1, seed=2)),
           (300, 96, 'p', dict(w=18, toit='chaume', matiere='pierre', seed=3)),
           (122, 168, 'l', dict(w=28, toit='tuile', matiere='torchis', chem=1, seed=4)),
           (198, 176, 'p', dict(w=20, toit='bardeau', matiere='bois', seed=5)),
           (40, 196, 'p', dict(w=18, toit='chaume', matiere='torchis', seed=6)),
           (250, 196, 'l', dict(w=24, toit='tuile', matiere='pierre', chem=1, seed=7)),
           (150, 222, 'p', dict(w=20, toit='chaume', matiere='bois', seed=8)),
           (296, 228, 'p', dict(w=18, toit='bardeau', matiere='torchis', seed=9))]
for (x, y, f, kw) in MAISONS: add((B.maison_pignon if f == 'p' else B.maison_longue)(P, **kw), x, y)
for (x, y, w, h) in [(80, 98, 20, 10), (212, 104, 18, 9), (16, 208, 14, 12), (266, 214, 22, 10)]:
    add(B.potager(w, h, P), x, y + h)
for (x, y, L) in [(76, 100, 24), (206, 106, 26), (262, 216, 26), (20, 166, 30)]: add(B.cloture(L, P), x, y)
for (x, y, L) in [(76, 100, 12), (232, 106, 14)]: add(B.cloture(L, P, vertical=True), x, y + L)
# villageois
def gens(c):
    sp = Spr(5, 8, 2, 7); sp.rect(-1, -3, 0, 0, c); sp.put(-1, -4, (236, 196, 160)); sp.put(0, -4, (236, 196, 160)); sp.rect(-1, -5, 0, -5, (90, 60, 40)); return sp
for (x, y, c) in [(150, 132, (180, 60, 50)), (168, 128, (60, 80, 150)), (174, 136, (230, 200, 90)), (240, 56, (110, 90, 70)), (264, 130, (64, 86, 170)), (52, 134, (200, 120, 60)), (140, 186, (120, 70, 120))]:
    add(gens(c), x, y)

# arbres
VERT = ((34, 62, 38), (52, 98, 46), (84, 140, 56), (142, 186, 80))
AUTO = ((92, 40, 28), (156, 72, 36), (206, 120, 52), (236, 176, 90))
JAUNE = ((96, 74, 30), (160, 128, 44), (206, 176, 64), (238, 220, 120))
def libre(x, y, m=5):
    if not (0 <= x < W and 0 <= y < H) or CL[min(y, H - 1), x] or EAU[y, x] or BORD[y, x] or CH[y, x] or CHB[y, x]: return False
    if dp[max(0, y - 2):y + 3, max(0, x - 4):x + 5].min() < 1.5: return False
    for (oy, sp, ox) in OBJ:
        if abs(ox - x) < sp.w // 2 + m - 2 and oy - sp.oy + 4 < y < oy + 10: return False
    return True
rr = random.Random(4)
for i in range(1400):
    x, y = rr.randint(-6, W + 6), rr.randint(-4, H + 14)
    if y < H and 0 <= x < W and PLAT[y, x]:
        if rr.random() < 0.5: add(B.sapin(rr.choice([11, 13, 15])), x, y)
        continue
    bord = x < 14 or x > W - 12 or y > H - 8
    if rr.random() < (0.5 if bord else 0.1) and (bord or libre(x, y)):
        pal = rr.choices([VERT, AUTO, JAUNE], [0.65, 0.22, 0.13])[0]
        add(B.arbre_rond(rr.choice([7, 8, 9, 10]), pal, seed=i, ink=P['ink']), x, y)

im = composer(img, [(y, sp, x) for (y, sp, x) in OBJ], ombre=((30, 50, 40), 0.35), decal=(0.55, 0.3))
fumee(im, [(x + s[0], y + s[1]) for (y, sp, x) in OBJ for s in sp.smoke], (150, 150, 160), (210, 210, 214), 6)
# lumière de fin de journée chaude
a = np.array(im).astype(np.float32)
a[..., :3] *= np.array([1.04, 1.0, 0.9])
fin = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGB')
fin.save(os.path.join(OUT, 'champirault-rpg-x1.png'))
big = fin.resize((W * S, H * S), Image.NEAREST)
big.save(os.path.join(OUT, 'champirault-rpg-sans-noms.png'))
dd = ImageDraw.Draw(big); dd.fontmode = '1'
fB, fT = police(FONTS, 22), police(FONTS, 36)
bandeau(dd, W * S / 2, 20 * S, 'Champirault', fT)
for (x, y, t) in [(TAV[0], TAV[1] + 8, 'Taverne'), (ATL[0] - 4, ATL[1] + 8, "Atelier d'Abel"), (ECO[0], ECO[1] + 8, 'École'),
                  (MINE[0] + 30, MINE[1] - 4, 'Mine'), (184, 156, 'Place de la fête')]:
    bandeau(dd, x * S, y * S, t, fB)
big.save(os.path.join(OUT, 'champirault-rpg.png'))
print('ok', len(OBJ))
