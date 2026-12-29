"""Gros plan sur les regards d'Elodie (en haut) et de Tobie (en bas) : deux bandes qui glissent en sens inverse. Dessin original, à la grille de pixels de la scène.
Usage : python3 outils/combat/regards.py regards.png"""
import math, random, sys
import numpy as np
from PIL import Image, ImageDraw
hexa = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
L, H = 340, 66
ELODIE = dict(peau=('fde4cc', 'f4b896', 'd98a70', 'a85a50'), iris=('4a2410', '8c4f1c', 'cc8a2e', 'ffd070'), poil=('16141c', '2a2634', '463e54', '7a6c98'), cil='100c14', soleil=1)
TOBIE = dict(peau=('f8d2ae', 'e39a76', 'c0694c', '8a3f34'), iris=('5a1c08', 'b04a0c', 'f08a18', 'ffe07a'), poil=('6a1a0c', 'a8340e', 'e0601a', 'ffa040'), cil='1e0c0c', soleil=-1)


def oeil(d, s, cx, c, fin):
    """s = 1 : œil dont l'angle intérieur est à droite ; -1 : miroir. fin : cils plus marqués."""
    p = lambda *q: [(cx + s * x, y) for x, y in q]
    d.polygon(p((-34, 26), (-14, 17), (8, 21), (29, 35), (24, 45), (0, 50), (-24, 45)), fill=hexa(c['peau'][1]))                       # creux de l'œil
    d.polygon(p((-29, 32), (-14, 26), (6, 28), (25, 39), (14, 46), (-8, 47), (-23, 42)), fill=hexa('f6efe6'))
    d.polygon(p((-29, 32), (-14, 26), (6, 28), (25, 39), (18, 38), (4, 33), (-14, 31)), fill=hexa('b8a4b4'))                          # ombre de la paupière sur le blanc
    ix, iy = cx + s * 1, 37
    for r, k in ((11, 0), (9.6, 1)): d.ellipse((ix - r, iy - r, ix + r, iy + r), fill=hexa(c['iris'][k]))
    d.pieslice((ix - 9, iy - 9, ix + 9, iy + 9), 20, 160, fill=hexa(c['iris'][2])); d.pieslice((ix - 7, iy - 6, ix + 7, iy + 8), 45, 135, fill=hexa(c['iris'][3]))
    d.ellipse((ix - 4, iy - 4, ix + 4, iy + 4), fill=hexa(c['cil'])); u = c['soleil']; d.rectangle((ix + 3 * u - 2, iy - 7, ix + 3 * u + 1, iy - 4), fill=(255, 255, 250, 255)); d.point([(ix - 5 * u, iy + 4), (ix - 5 * u + 1, iy + 4)], fill=hexa('fff0c0'))
    d.polygon(p((-24, 43), (-8, 48), (14, 47), (26, 39), (25, 50), (-6, 54), (-22, 48)), fill=hexa(c['peau'][0])); d.line(p((-20, 45), (-8, 48), (12, 47)), fill=hexa(c['peau'][3]), width=1)
    d.polygon(p((-37 if fin else -33, 31), (-28, 25), (-13, 20), (7, 23), (27, 38), (25, 40), (5, 29), (-14, 27), (-27, 33)), fill=hexa(c['cil']))           # paupière haute, tombante vers le nez
    if fin: d.polygon(p((-28, 26), (-40, 24), (-31, 32)), fill=hexa(c['cil']))
    d.polygon(p((-37, 13), (-16, 6 if fin else 4), (8, 12), (30, 27), (28, 31), (6, 19 if fin else 21), (-16, 12 if fin else 13), (-34, 17)), fill=hexa(c['poil'][0 if fin else 1]))   # sourcil froncé
    d.line(p((-30, 13), (-16, 8), (6, 14), (24, 25)), fill=hexa(c['poil'][2]), width=1)


def bande(c, fin, graine):
    im = Image.new('RGBA', (L, H), hexa(c['peau'][0])); d = ImageDraw.Draw(im); m = L // 2; r = random.Random(graine); u = c['soleil']
    d.polygon([(m - u * 200, 0), (m - u * 78, 0), (m - u * 92, H), (m - u * 200, H)], fill=hexa(c['peau'][1])); d.polygon([(m - u * 200, 0), (m - u * 98, 0), (m - u * 108, H), (m - u * 200, H)], fill=hexa(c['peau'][2]))
    d.polygon([(m - u * 2, 34), (m + u * 5, 66), (m - u * 14, 66), (m - u * 6, 52)], fill=hexa(c['peau'][1])); d.line([(m - u * 4, 34), (m - u * 6, 50), (m - u * 13, 62)], fill=hexa(c['peau'][2]), width=2)
    for x in (-5, 5): d.line([(m + x, 20), (m + x * .7, 30)], fill=hexa(c['peau'][2]), width=1)                                      # pli entre les sourcils
    for s in (1, -1): oeil(d, s, m - s * 52, c, fin)
    if fin:
        for _ in range(22): x = r.choice((-1, 1)) * r.randrange(14, 74); y = 53 + r.randrange(11); d.point((m + x, y), fill=hexa(c['peau'][2]))
    def meche(x0, x1, xb, yb, k):                                 # mèche pointue qui tombe de x0-x1 jusqu'à (xb, yb), avec son reflet
        d.polygon([(x0, -2), (x1, -2), (xb + (x1 - xb) * .45, yb * .55), (xb, yb), (xb + (x0 - xb) * .5, yb * .5)], fill=hexa(c['poil'][k])); d.line([(x0, 0), (xb + (x0 - xb) * .5, yb * .5), (xb, yb)], fill=hexa(c['poil'][0]), width=1)
        if k > 0: d.line([(x0 + (x1 - x0) * .6, 0), (xb + (x1 - xb) * .3, yb * .5)], fill=hexa(c['poil'][min(3, k + 1)]), width=2)
    if fin:                                                      # Elodie : longues mèches noires, raie sur le côté
        for s in (-1, 1):
            d.polygon([(m + s * 200, -2), (m + s * 88, -2), (m + s * 97, 34), (m + s * 92, 68), (m + s * 200, 68)], fill=hexa(c['poil'][1]))
            for i in range(9): x = 95 + i * 9; d.line([(m + s * (x - 3), 0), (m + s * (x + 3), 32), (m + s * x, 66)], fill=hexa(c['poil'][(0, 2, 0, 3, 0, 2, 0, 0, 2)[i]]), width=2 if i % 2 else 1)
        for q in ((66, 104, 98, 42, 1), (34, 74, 86, 24, 2), (4, 44, 58, 13, 1), (-34, 10, -22, 15, 2), (-70, -28, -62, 20, 1), (-104, -64, -98, 40, 2)): meche(m + q[0], m + q[1], m + q[2], q[3], q[4])
    else:                                                        # Tobie : cheveux courts en épis, tempes dégagées
        for s in (-1, 1):
            d.polygon([(m + s * 200, -2), (m + s * 100, -2), (m + s * 104, 22), (m + s * 112, 44), (m + s * 124, 68), (m + s * 200, 68)], fill=hexa(c['poil'][1]))
            for i in range(8): x = 108 + i * 10; d.polygon([(m + s * x, 6 + i * 3), (m + s * (x + 9), 6 + i * 3), (m + s * (x - 2 + i), 34 + 5 * i)], fill=hexa(c['poil'][(2, 1, 3, 0, 2, 1, 2, 0)[i]]))
        for q in ((-112, -74, -96, 26, 1), (-84, -44, -70, 15, 2), (-50, -10, -44, 20, 2), (-16, 22, 0, 13, 1), (16, 54, 26, 21, 2), (48, 86, 66, 14, 1), (78, 114, 100, 27, 2)): meche(m + q[0], m + q[1], m + q[2], q[3], q[4])
    a = np.array(im); yy = np.arange(H)[:, None]; xx = np.arange(L)[None]; ch = (xx - m) * u > 88 + (yy - 30) * .22; a[..., :3] = np.where(ch[..., None], np.minimum(255, a[..., :3] * (1.04, .98, .88) + (10, 4, 0)), a[..., :3] * (.96, .88, .95)); return a


_B = {}
def poser(a, age, duree, lisere=(190, 244, 150)):
    """Dessine les deux bandes sur la vue (H x L x 3). Entrée et sortie en quelques images, puis très lente dérive."""
    if not _B: _B.update(e=bande(ELODIE, True, 3), t=bande(TOBIE, False, 4))
    hh, ll = a.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ll]; e = min(1, age / 170); s = max(0, min(1, (age - duree + 130) / 130)); g = (1 - e) ** 2 * 340 + s ** 2 * 340; k = min(1, age / 120) * (1 - s); a *= 1 - k * np.array((.62, .66, .5))
    for nom, y0, sens, pente in (('e', 18, -1, -.045), ('t', 97, 1, -.045)):
        im = _B[nom]; der = round(sens * (g - age * .006)); haut = y0 + pente * (xx - ll / 2); v = np.floor(yy - haut).astype(int); u = xx - der + (L - ll) // 2; m = (v >= 0) & (v < H) & (u >= 0) & (u < L)
        a[m] = im[v[m], u[m], :3]; b = ((v == -1) | (v == H) | (v == -2) | (v == H + 1)) & (u >= -400) & (u < L + 400) & (np.abs(der) < 330); a[b] = (255, 214, 140) if nom == 't' else lisere


if __name__ == '__main__':
    a = np.zeros((180, 320, 3)) + 90; poser(a, 600, 1500); Image.fromarray(np.uint8(a)).resize((1280, 720), 0).save(sys.argv[1])
