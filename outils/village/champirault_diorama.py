# Champirault en style « diorama » : chaque lieu du village posé sur son socle de terre, palette sombre et dense.
# Mêmes fonctions de bâtiments que le style RPG, avec une autre palette.
# Usage : python3 champirault_diorama.py DOSSIER_SORTIE [POLICES]
import sys, os, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_village import vnoise, composer, fumee, police, mix, Spr
import batiments_rpg as B

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
FONTS = sys.argv[2] if len(sys.argv) > 2 else '/tmp/carte'
os.makedirs(OUT, exist_ok=True)

PAL = B.PAL_DIORAMA
FOND = (156, 156, 136)
SOCLE = [(150, 128, 92), (126, 104, 74), (100, 80, 58)]

def socle(rx, ry, seed):
    sp = Spr(2 * rx + 6, 2 * ry + 6, rx + 3, ry + 3)
    xs, ys = sp.coords()
    nz = vnoise(3, seed, sp.w, sp.h)
    d = (xs / rx) ** 2 + (ys / ry) ** 2
    m = d < 1 + (nz - 0.5) * 0.25
    sp.a[m, :3] = SOCLE[0]; sp.a[m, 3] = 255
    sp.a[m & (d < 0.45 + (nz - 0.5) * 0.3), :3] = SOCLE[1]
    sp.a[m & (np.random.default_rng(seed).random(m.shape) < 0.06), :3] = SOCLE[2]
    return sp

def herbe(seed):
    sp = Spr(8, 6, 4, 4)
    for dx in range(-2, 3): sp.put(dx, -(2 - abs(dx)) // 1, (90, 110, 60) if dx < 1 else (66, 84, 48))
    return sp.contour(PAL['ink'])

VERT = ((32, 48, 36), (48, 70, 44), (72, 98, 54), (110, 132, 70))
LIEUX = [
    ('Taverne', lambda: [(0, 6, B.taverne(PAL, allumee=True)), (-30, 4, B.tonneau(PAL)), (30, 8, B.tonneau(PAL))]),
    ("Atelier d'Abel", lambda: [(-2, 8, B.atelier_mage(PAL)), (-26, 6, B.caisses(PAL))]),
    ('École', lambda: [(0, 6, B.ecole(PAL)), (-26, 8, B.arbre_rond(6, VERT, 3, PAL['ink']))]),
    ('Entrée de la mine', lambda: [(0, 2, _rocher_mine()), (-20, 10, B.wagonnet(PAL)), (20, 10, B.tas_minerai((110, 190, 240), PAL))]),
    ('Puits de mine', lambda: [(-4, 8, B.chevalement(PAL)), (18, 8, B.tas_minerai((90, 86, 96), PAL)), (-22, 10, B.caisses(PAL))]),
    ('Forge', lambda: [(-4, 8, B.forge(PAL)), (-24, 10, B.tas_minerai((200, 90, 50), PAL))]),
    ('Scierie', lambda: [(-4, 8, B.scierie(PAL))]),
    ('Moulin', lambda: [(0, 8, B.moulin(PAL)), (-22, 10, B.tonneau(PAL)), (20, 10, B.caisses(PAL))]),
    ('Grange', lambda: [(-2, 8, B.grange(PAL))]),
    ('Maison et potager', lambda: [(-8, 6, B.maison_pignon(PAL, w=18, toit='tuile', matiere='torchis', seed=2, allumee=True)), (16, 10, B.potager(12, 8, PAL))]),
    ('Maison et puits', lambda: [(-6, 6, B.maison_longue(PAL, w=26, toit='bardeau', matiere='pierre', chem=1, seed=5)), (22, 10, B.puits(PAL))]),
    ('Place de la fête', lambda: [(0, 6, B.mat_fete(PAL)), (-18, 10, B.tonneau(PAL)), (-14, 11, B.tonneau(PAL)), (18, 9, B.puits(PAL))]),
]

def _rocher_mine():
    sp = Spr(56, 36, 28, 30)
    pts = [(-25, 0), (-23, -7), (-19, -10), (-20, -15), (-13, -19), (-9, -25), (-2, -23), (4, -27), (11, -22), (17, -21), (19, -13), (24, -8), (25, 0)]
    m = sp.poly(pts, (110, 104, 104))
    xs, ys = sp.coords()
    sp.a[m & ((xs + ys // 2) % 7 < 2), :3] = (88, 82, 86)
    sp.a[m & (xs > 6), :3] = mix((110, 104, 104), (60, 56, 64), 0.45)
    sp.a[m & (ys < -20), :3] = (90, 110, 60)
    for (bx, by, r) in [(-20, -3, 4), (21, -3, 5), (-12, -16, 4), (13, -17, 4)]:
        sp.ellipse(bx, by, r, r - 1, (124, 118, 116)); sp.ellipse(bx + 1, by + 1, r - 1, r - 2, (100, 94, 98))
    mine = B.entree_mine(PAL)
    B._copie(sp, mine, 0, 0)
    return sp.contour(PAL['ink'])

CW, CHh, COLS, S = 84, 66, 4, 3
rows = (len(LIEUX) + COLS - 1) // COLS
W, H = CW * COLS, CHh * rows + 8
fond = np.zeros((H, W, 3), np.uint8); fond[:] = FOND
nz = vnoise(4, 2, W, H); fond[nz > 0.7] = mix(FOND, (255, 255, 255), 0.06)
OBJ, sprites = [], []
for i, (nom, f) in enumerate(LIEUX):
    cx, cy = (i % COLS) * CW + CW // 2, (i // COLS) * CHh + 40
    s = socle(36, 15, i)
    # le socle est collé au sol avant les objets
    fond_im = Image.fromarray(fond).convert('RGBA'); fond_im.alpha_composite(s.img(), (cx - s.ox, cy - s.oy)); fond = np.array(fond_im.convert('RGB'))
    rr = random.Random(i)
    for k in range(5):
        OBJ.append((cy + rr.randint(-6, 10), herbe(k), cx + rr.choice([-1, 1]) * rr.randint(18, 30)))
    for (dx, dy, sp) in f():
        OBJ.append((cy + dy, sp, cx + dx)); sprites.append((nom, sp))
im = composer(fond, OBJ, ombre=((60, 50, 40), 0.3), decal=(0.3, 0.15))
fumee(im, [(x + s[0], y + s[1]) for (y, sp, x) in OBJ for s in sp.smoke], (110, 108, 116), (170, 168, 172), 6)
a = np.array(im.convert('RGB')).astype(np.float32)
for (y, sp, x) in OBJ:                                                         # lueurs (forge, runes)
    for (gx, gy) in sp.glow:
        ys_, xs_ = np.mgrid[0:H, 0:W]
        a += np.exp(-(((xs_ - x - gx) ** 2 + (ys_ - y - gy) ** 2) / 18.0))[..., None] * np.array([90, 60, 20]) * 0.8
fin = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
fin.save(os.path.join(OUT, 'champirault-diorama-x1.png'))
big = fin.resize((W * S, H * S), Image.NEAREST)
dd = ImageDraw.Draw(big); dd.fontmode = '1'
f = police(FONTS, 18)
for i, (nom, _) in enumerate(LIEUX):
    cx, cy = (i % COLS) * CW + CW // 2, (i // COLS) * CHh + 40
    dd.text((cx * S, (cy + 20) * S), nom, font=f, fill=(44, 36, 40), anchor='mm')
big.save(os.path.join(OUT, 'champirault-diorama.png'))
print('ok', len(OBJ))
