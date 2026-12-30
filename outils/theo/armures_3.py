"""Forme 3 de Théo, troisième série : variantes d'armure en écailles, le genre qu'il préfère (30/12/2026). À trancher par Théo.
G haubert long, H argent et nageoires, I écailles sombres bordées d'or, J écailles et cuir.
Usage : python3 outils/theo/armures_3.py dossier -> theo-f3-G..J.png et leurs attentes"""
import math, os, sys
from PIL import Image, ImageDraw
import theo as T, lignee as L, armures as A
from theo import N, R, C, grille, membre, EAU, LIN, TOILE, CUIR, CORAIL
from lignee import OR, change, BOTTES
CANARD = R('0c2430 185068 2c8098 5cb4c4 b4ecec')
ARGENT = R('24304c 5a7090 8ca8c0 c0d8e4 f4fcfc')
ABYSSE = R('0a1424 14304a 1e4c68 347890 6cb8c4')
RAMPE = {'G': CANARD, 'H': ARGENT, 'I': ABYSSE, 'J': CANARD}
C.update(zip('@#$%&', CANARD)); C.update(zip('GIOXY', ARGENT)); C.update(zip('+-=~^', ABYSSE))

NAGEOIRE = """
VV....VV......
VwV...VwV.VV..
VewV.VvewVvwV.
.VeewVvewevewV
.VvewevewevewV
..VvewvewvewvV
..VVveevevevvV
...VBBNNEEENBB
....BNEEPPEENB
.....BBBBBBBB.
"""
AILERON = 'V....\nVV...\nVwV..\nVewV.\nVvewV\n.VveV\n..VVV'


def ecailles(im, r, x0=16, y0=24, sombre=20, bord_or=False, ventre=None):
    """Recouvre un calque d'écailles arrondies en quinconce (4 px de large, 3 de haut) et refait son contour."""
    p = im.load(); val = {(x, y) for x in range(N) for y in range(N) if p[x, y][3]}
    for x, y in val:
        if any(q not in val for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))): p[x, y] = r[0]; continue
        i, j = x - x0, y - y0; u, v = (i + 2 * ((j // 3) % 2)) % 4, j % 3
        k = ((1, 3, 4, 3), (1, 2, 3, 2), (2, 0, 2, 0))[v][u]
        if x < sombre and k: k = max(1, k - 1)
        if k == 4 and not 22 < x < 34: k = 3                       # reflets au centre seulement : le reste reste calme
        c = r[k or (0 if bord_or else 1)] if v == 2 else r[k]
        if bord_or and v == 2 and k == 0: c = OR[1 if x < sombre else 2]
        if ventre and ventre(x, y) and k: c = ventre(x, y)[k]
        p[x, y] = c


def masque(pts):
    im = Image.new('RGBA', (N, N)); ImageDraw.Draw(im).polygon(pts, fill=(255, 0, 0, 255)); return im


def ourlet(im, r, bas=1):
    """Borde d'or le bas d'un calque."""
    p = im.load()
    for x in range(N):
        ys = [y for y in range(N) if p[x, y][3]]
        if ys:
            p[x, ys[-1]] = r[0]
            for k in range(1, bas + 1): p[x, ys[-1] - k] = r[2 if x > 20 else 1]


def dome(im, x, y, l, h, r, or_=True, sombre=0):
    """Épaulière d'écailles : demi-dôme bordé d'or."""
    m = Image.new('RGBA', (N, N)); ImageDraw.Draw(m).ellipse((x, y, x + l, y + 2 * h - 4), fill=(255, 0, 0, 255)); q = m.load()
    for a in range(N):
        for b in range(y + h, N): q[a, b] = (0, 0, 0, 0)
    ecailles(m, r, x, y, sombre or x + 3)
    if or_: ourlet(m, OR)
    im.alpha_composite(m)


def cape_nageoire(im):
    """Cape en nageoire : rayons sombres, membrane claire, bas en festons."""
    pts = [(16, 25), (38, 25), (38, 42), (37, 55), (33, 50), (29, 58), (24, 52), (18, 60), (14, 54), (6, 61), (5, 53), (0, 54), (6, 42), (11, 33)]
    m = Image.new('L', (N, N)); ImageDraw.Draw(m).polygon(pts, fill=255); q, p = m.load(), im.load(); dans = lambda x, y: 0 <= x < N and 0 <= y < N and q[x, y]
    for y in range(N):
        for x in range(N):
            if dans(x, y):
                a = math.atan2(x - 24, y - 12) * 7; s = a % 1; bord = not dans(x - 1, y) or not dans(x + 1, y) or not dans(x, y + 1)
                p[x, y] = EAU[0] if bord and x < 36 and y < 40 else EAU[4] if bord else EAU[0 if s < .2 else 3 if s > .72 and y > 44 else 2 if y > 36 else 1]


ORDRE = A.ORDRE[:3] + ('jupe',) + A.ORDRE[3:]
def couche(m, quoi):
    im = Image.new('RGBA', (N, N)); p = im.load(); r = RAMPE[m]
    if quoi == 'cape':
        if m == 'G': A.cape(im, A.LONGUE, TOILE, OR)
        if m == 'H': cape_nageoire(im)
        if m == 'I': A.cape(im, A.COURTE, CORAIL + CORAIL[-1:], OR)
        if m == 'J': grille(im, 6, 39, L.PAN2)
    if quoi == 'jambes':
        g = '\n'.join(T.JAMBES.strip('\n').split('\n')[:12]); grille(im, 14, 40, change(g, 'SMK', 'RSM'))
        grille(im, 14, 52, BOTTES if m == 'J' else change(BOTTES, 'qQjJ', {'G': '@$%&', 'H': 'GOXY', 'I': '+=~^'}[m]))
        k = '.BBBB.\nBEPPEB\nBNEENB\n.BNNB.\n..BB..'
        if m != 'J':
            for x in (16, 30): grille(im, x, 50, k)
        if m == 'H': grille(im, 12, 53, AILERON); grille(im, 27, 53, AILERON)
    if quoi == 'jupe':
        pts = {'G': [(17, 39), (35, 39), (38, 51), (30, 52), (26, 46), (22, 52), (13, 51)], 'I': [(17, 39), (35, 39), (37, 46), (31, 48), (26, 44), (21, 48), (14, 46)],
               'J': [(17, 39), (35, 39), (37, 45), (15, 45)]}.get(m)
        if pts: im = masque(pts); ecailles(im, r, 16, 39, 20, m == 'I'); ourlet(im, CUIR if m == 'J' else OR)
    if quoi == 'bras_loin':
        ma = {'G': CANARD, 'H': TOILE, 'I': LIN, 'J': LIN}[m]
        membre(im, [(33, 28.5, 3.8), (38, 34, 3.7)], ma[:4])
        if m == 'G': ecailles(im, r, 30, 24, 0)
        av = Image.new('RGBA', (N, N)); membre(av, [(40, 34, 2.6), (45, 33.5, 2.3)], CUIR if m in 'IJ' else [r[0]] + r[2:]); av.alpha_composite(im); im = av
    if quoi == 'epaule_loin':
        if m == 'G': dome(im, 30, 23, 10, 8, r, sombre=1)
        if m == 'H': grille(im, 30, 24, 'GGGGGGG...\nGXXYYXXGG.\nGOXXYYXXXG\nGBNNEEENBG\n.BBBBBBBB.')
    if quoi == 'buste':
        grille(im, 16, 24, T.BUSTE); b = im.crop((0, 0, N, 37)); full = Image.new('RGBA', (N, N)); full.paste(b, (0, 0))
        clair = (lambda x, y: ARGENT if x > 23 else R('24304c 2c4a78 4470a0 6c9cc0 a4cce0')) if m == 'H' else None      # dos bleu, ventre argenté, comme un bar
        ecailles(full, r, 16, 24, 21, m == 'I', clair); im.alpha_composite(full); p = im.load()
        if m in 'GI':
            for x in range(20, 34): p[x, 36] = OR[1 if x < 22 else 3 if 25 < x < 30 else 2]
        if m == 'J':                                              # baudrier de cuir, anneau doré
            for j in range(13):
                for d, c in enumerate((0, 2, 3, 0)):
                    for x in (19 + j + d,):
                        if p[x, 24 + j][3] and p[x, 24 + j] != CANARD[0]: p[x, 24 + j] = CUIR[c]
            grille(im, 24, 28, '.BBB.\nBPEEB\nBE@EB\nBNEEB\n.BBB.')
        grille(im, 24, 37, L.BOUCLE)
    if quoi == 'bras_pres':
        ma = {'G': CANARD, 'H': TOILE, 'I': ABYSSE, 'J': LIN}[m]
        h = Image.new('RGBA', (N, N)); membre(h, [(19, 28.5, 3.9), (13.5, 34.5, 3.5)], ma[:4])
        if m in 'GI': ecailles(h, r, 9, 24, 12, m == 'I')
        im.alpha_composite(h); membre(im, [(13.5, 35.5, 3.2), (19, 38.5, 2.6)], CUIR if m == 'J' else [r[0]] + r[2:])
        p = im.load()
        for x, y in ((17, 36), (18, 37), (17, 38), (16, 39)): p[x, y] = CUIR[0] if m == 'J' else OR[2]
        if m == 'H': grille(im, 7, 31, AILERON)
        grille(im, 19, 36, T.POING)
    if quoi == 'epaule':
        if m == 'G': dome(im, 13, 23, 11, 8, r)
        if m == 'H': grille(im, 9, 21, NAGEOIRE)
        if m == 'I':
            for k in (2, 1, 0): dome(im, 11 + k // 2, 22 + 3 * k, 13 - k, 7, r)
        if m == 'J': grille(im, 13, 24, A.EP_CUIR)
    if quoi in ('lance', 'main_loin', 'foulard', 'tete'): L.couches(im, quoi, 3)
    return im


def dessine(m, tete=0, retard=0):
    im = Image.new('RGBA', (N, N))
    for c in ORDRE: im.alpha_composite(couche(m, c), (0, tete if c in ('tete', 'foulard') else retard if c == 'cape' else 0))
    return im


if __name__ == '__main__':
    d = sys.argv[1]
    for m in 'GHIJ':
        dessine(m).save(os.path.join(d, 'theo-f3-%s.png' % m)); p = Image.new('RGBA', (4 * N, N))
        for i, (t, r) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): p.paste(dessine(m, t, r), (i * N, 0))
        p.save(os.path.join(d, 'theo-f3-%s-attente.png' % m))
