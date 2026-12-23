"""Christine, la mère d'Elodie, fermière et soigneuse de bêtes au Ranch : sprite de combat 64x64.
Visage et dessus des cheveux : pixels d'Elodie forme 1 (elodie-f1.png), retouchés à la main (traits marqués, mèches grises).
Corps dessiné ici : plus grand et plus large qu'Elodie, manches de lin retroussées, tablier de cuir, levraut pansé et seau.
Validé par Théo le 23/12/2026 (bras affiné et rapproché du buste à sa demande).
Usage : python3 outils/mere-elodie/mere_elodie.py [dossier]   (par défaut : outils/sprites-ia)
        -> mere-elodie.png et mere-elodie-pieces/*.png (pièces pour la bibliothèque)"""
import math, os, sys
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); SPR = os.path.join(ICI, '..', 'sprites-ia')
N = 64
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
# rampes, du contour au reflet
LIN = [hx(c) for c in ('4a3440', '85707c', 'b8a8a4', 'ded2c0', 'f6eedc')]
PEAU = [hx(c) for c in ('6e2c26', 'b05a46', 'd98c68', 'f0bc94', 'f8d2ae')]
CUIR = [hx(c) for c in ('34160c', '643420', '8e5430', 'b47840', 'd8a45c')]
TOILE = [hx(c) for c in ('1a1a28', '2a2c3c', '3e4254', '565c6e', '747c8c')]
BOTTE = [hx(c) for c in ('220e0a', '38201e', '5a3222', '7e4c2e', 'a06a3c')]
VERT = [hx(c) for c in ('172d03', '263c12', '44661e', '6c9634', 'acd060')]
BOIS = [hx(c) for c in ('2d1208', '5a3018', '7a4a24', 'a06a34', 'c89250')]
C = {
    # cheveux d'Elodie, puis les gris
    'o': '0a0912', 'a': '16141c', 'i': '2a2634', 'w': '463e54', 's': '6e6686', '1': '7c7890', '2': 'aca8b8', '3': 'dcd8de',
    # visage
    'n': '1c0e10', 'l': '7a3428', 'm': 'c07050', 'u': 'e6a27c', 'c': 'f8d2ae', 'G': '6a3a24', 'W': 'fff6e8',
    # levraut : contour, ombre, base, clair, blanc
    'K': '3a2016', 'r': '7c5434', 'R': 'a87c50', 't': 'cca878', 'b': 'f4ead8', 'p': 'd88c80',
    # or, acier, herbe, rouge du pansement
    'H': '8c4a00', 'N': 'd88000', 'E': 'ffc818', 'P': 'fff4b4', 'x': '2a303c', 'y': '5f666e', 'z': 'a4abb2', 'Z': 'e4eef4',
    'f': '3e1d11', 'd': 'f0bc94', 'v': '263c12', 'V': '6c9634', 'I': 'acd060',
    'L': '4a3440', 'A': '85707c', 'B': 'b8a8a4', 'D': 'ded2c0', 'F': 'f6eedc',
    'q': '34160c', 'Q': '643420', 'j': '8e5430', 'J': 'b47840', 'k': 'd8a45c',
}
C = {k: hx(v) for k, v in C.items()}

# tête (haut à gauche : x 25, y 2) : le visage d'Elodie, cheveux tirés vers la nuque, une mèche grise à la tempe
TETE = """
........wwwwwwww....
......wwssssss1sww..
.....wssi1iiaii2sow.
....wsi23iiaiia1iasw
....oa23iiaiwwwnniaw
...wa13aiiiainncccia
...oa23aiiaannccccaw
...a123cifnccnccccf.
..oa23uainnnnncccnf.
..o123caiunGGGccnGf.
..oa2iaaucummuccGnf.
..wa2iaauccccuccunf.
..oa12aonmuccucu2f..
...oa1aaonuuccuuna2.
....oaaao.luuuula1o.
.....ooo..lmmml.oao.
"""
# natte ramenée devant l'épaule, attachée par l'anneau d'or d'Elodie
NATTE = """
.oai..
oai1o.
oa12io
.oi1ao
.oaiio
oai1ao
oi12o.
.oi1ao
.oaiio
.oa1o.
..HEo.
..HNo.
..oai.
..oa1o
...ao.
"""
BRAS = """
......LLL...
....LLDDDL..
...LBDDFFDL.
...LBDDFFDL.
..LABDDDFDL.
..LABDDDDDL.
..LADDFFDDL.
..LABBDDDBL.
...LLLLLLL..
...lmudccl..
...lmuddcl..
...lmuddul..
...lmmudl...
...lmuddl...
...lmudcul..
...lmuddcl..
...lmuddul..
...lmuudl...
....lmudl...
....lmddl...
....lmudl...
...lmuddcl..
...lmdudul..
...lluluml..
.....l.ll...
"""
SEAU = """
....xx..xx..
..xy......yx
.xz........x
KKKKKKKKKKKK
KBFFFFFFbbBK
KyzzzZZzzyxK
KrRRtRttRRrK
KrRRtRttRRrK
.KrRtRttRrK.
.KyzzZZzyxK.
.KrRtRttRrK.
.KrRtRtRRrK.
..KKKKKKKK..
"""
LEVRAUT = """
......KK.KK.
.....KtRKtRK
.....KDFKtpK
.....KFDKRpK
.....KrRKRrK
......KRRRK.
.....KRtttRK
....KRRtntRn
..KKRRRRttbK
.KrDFrRRtbbK
KrRrDFrRRbK.
KrRRrFDrRtK.
bKrRrDFrRtK.
KKrrRrFrRRK.
"""
# poche du tablier : rouleau de bandage et herbes de soin
POCHE = """
.....V.v.
.LLL.vVI.
LFDDLIvV.
LDABLvVv.
qqqqqqqqq
qJkkJJkJq
qjJJJJJjq
qQjJJjjQq
.qqqqqqq.
"""
# main du fond, doigts refermés sur le levraut
MAIN = """
.ll....
lcdl...
ludcl..
lcddcll
ludccdd
.lcdcdd
.lluuuu
"""


def forme(im, pts, r, ton=2, plis=()):
    """Pièce : aplat, zones claires ou sombres (ton, points), puis contour d'un pixel."""
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q = m.load()
    t = Image.new('RGBA', (N, N), r[ton]); d = ImageDraw.Draw(t)
    for k, *pl in plis:
        if len(pl) > 2: d.polygon(pl, fill=r[k])
        else: d.line(pl, fill=r[k])
    c, p = t.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if q[x, y]: p[x, y] = c[x, y] if all(dans(*v) for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))) else r[0]


def membre(im, pts, r, ouvert=False):
    """Bras ou jambe : pts = [(x, y, demi-largeur)…], lumière en haut à droite."""
    val = {}
    for (xa, ya, ra), (xb, yb, rb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya) or 1
        for x in range(N):
            for y in range(N):
                u = max(0, min(1, ((x - xa) * (xb - xa) + (y - ya) * (yb - ya)) / L ** 2)); ray = ra + (rb - ra) * u
                dx, dy = x - xa - u * (xb - xa), y - ya - u * (yb - ya)
                if math.hypot(dx, dy) <= ray:
                    e = (dx * .85 - dy * .5) / ray; val[x, y] = 4 if e > .55 else 3 if e > -.05 else 2 if e > -.55 else 1
    p = im.load()
    for (x, y), k in val.items():
        bord = any(q not in val for q in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)))
        p[x, y] = r[0 if bord else k]


def grille(im, x0, y0, g):
    p = im.load()
    for j, l in enumerate(g.strip('\n').split('\n')):
        for i, ch in enumerate(l):
            if ch != '.': p[x0 + i, y0 + j] = C[ch]


def points(im, r, *l):
    p = im.load()
    for x, y, k in l: p[x, y] = r[k]


def bottes(im):
    """Bottes d'Elodie, un peu plus hautes, pieds écartés."""
    e = Image.open(os.path.join(SPR, 'elodie-f1.png')).convert('RGBA').load(); p = im.load()
    for y, y0 in enumerate((52, 53, 54, 54, 55, 55, 56, 56, 57, 58, 59, 60), 50):
        for x in range(24, 48):
            r, g, b, o = e[x, y0]
            if o and g <= r:                                  # sans les bords verts de sa robe
                p[x + (-2 if x < 35 else 2), y] = e[x, y0]


def dessine(levraut=True, seau=True):
    im = Image.new('RGBA', (N, N))
    # jambes : toile épaisse, bottes hautes
    membre(im, [(38, 38, 4.4), (42, 46, 3.9), (42, 50, 2.6)], TOILE); membre(im, [(30, 38, 4.4), (28, 46, 3.9), (28, 50, 3)], TOILE)
    bottes(im)
    # buste : chemise de lin, épaules larges, taille marquée
    forme(im, [(26, 21), (31, 18), (39, 18), (45, 21), (46, 26), (42, 31), (41, 36), (28, 36), (27, 31), (24, 26)], LIN, 2,
          [(3, (34, 20), (43, 22), (43, 28), (40, 34), (36, 30))])
    # tablier de cuir : bavette puis pan jusqu'aux genoux
    forme(im, [(30, 24), (40, 24), (40, 33), (29, 33)], CUIR, 2, [(3, (35, 25), (39, 25), (39, 32), (36, 32))])
    forme(im, [(28, 35), (41, 35), (43, 41), (42, 47), (37, 48), (31, 48), (26, 47), (26, 41)], CUIR, 2,
          [(3, (35, 36), (40, 36), (42, 41), (41, 46), (37, 47)), (1, (27, 41), (29, 37), (29, 46), (27, 46)), (1, (33, 39), (32, 43), (32, 47))])
    forme(im, [(28, 33), (41, 33), (41, 36), (28, 36)], BOTTE, 2)
    grille(im, 29, 35, POCHE)
    # bras du fond : replié sous le levraut
    membre(im, [(43, 24, 3.6), (46, 30, 3.2)], LIN)
    if levraut: grille(im, 36, 17, LEVRAUT)
    membre(im, [(47, 32, 2.5), (40, 33, 2.2)], PEAU)
    grille(im, 33, 28, MAIN)
    # foulard vert
    forme(im, [(30, 18), (40, 18), (41, 21), (36, 24), (31, 22)], VERT, 2, [(3, (33, 20), (39, 20), (36, 22))])
    # bras de devant : le seau
    if seau: grille(im, 15, 41, SEAU)
    grille(im, 18, 18, BRAS)
    grille(im, 25, 2, TETE)
    grille(im, 26, 17, NATTE)
    return im


def pieces():
    """Chaque élément dessiné seul, donc entier même là où un autre le recouvre."""
    out = {}
    for nom, g in (('tete', TETE), ('natte', NATTE), ('bras', BRAS), ('seau', SEAU), ('levraut', LEVRAUT), ('poche', POCHE)):
        out[nom] = Image.new('RGBA', (N, N)); grille(out[nom], 20, 20, g)
    out['bottes'] = Image.new('RGBA', (N, N)); bottes(out['bottes'])
    return out


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else SPR
    dessine().save(os.path.join(d, 'mere-elodie.png'))
    os.makedirs(os.path.join(d, 'mere-elodie-pieces'), exist_ok=True)
    for nom, im in pieces().items(): im.save(os.path.join(d, 'mere-elodie-pieces', nom + '.png'))
