"""Le père d'Elodie assis sur un tabouret, qui affûte la hache de sa fille (demande de Théo, 27/12/2026), et Elodie sans sa hache.
Part des sprites pere-elodie.png et elodie-f2.png ; jambes assises, bras, tabouret et hache posée sur les genoux dessinés ici.
Usage : python3 outils/pere-elodie/affute.py -> plateforme/img/aventure/pere-affute.png (8 images de 64 x 64 côte à côte),
        pere-assis.png (la hache est rendue) et elodie-sans-hache.png"""
import math, os, sys
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); SPR = os.path.join(ICI, '..', 'sprites-ia')
sys.path.insert(0, os.path.join(ICI, '..', 'mere-elodie')); import mere_elodie as ME
hx = ME.hx; DEST = f'{RACINE}/plateforme/img/aventure'
LAINE = [hx(c) for c in ('2e1a14', '5e4030', '7e5a3c', '9a7450', 'b08a60')]
CHAIR = [hx(c) for c in ('7a3428', 'c86a52', 'e6a27c', 'f8d2ae', 'f8d2ae')]
BAS = 10                                                       # le buste descend de 10 pixels quand il s'assoit
ouvrir = lambda n: Image.open(f'{SPR}/{n}.png').convert('RGBA')


def hache(im, x, y):
    """Hache d'Elodie couchée sur les genoux : fer à droite, tranchant vers le haut. (x, y) = haut gauche du fer."""
    f = ouvrir('elodie-f2').crop((47, 22, 60, 36)); p = f.load()
    for j in range(f.height):                                   # sans le manche, redessiné plus bas
        for i in range(f.width):
            r, g, b, a = p[i, j]
            if a and r > b + 20: p[i, j] = (0, 0, 0, 0)
    d = ImageDraw.Draw(im); m = y + 9
    d.rectangle([x - 20, m - 1, x + 13, m + 1], fill=hx('1c0e08')); d.line([x - 19, m, x + 12, m], fill=hx('c89250')); d.line([x - 19, m, x - 15, m], fill=hx('7a4a24'))
    im.alpha_composite(f.rotate(90, expand=True).transpose(Image.FLIP_LEFT_RIGHT), (x, y))


def tabouret(im):
    d = ImageDraw.Draw(im); o = hx('2d1208')
    for x in (23, 36): d.rectangle([x, 52, x + 3, 62], fill=o); d.rectangle([x + 1, 52, x + 2, 61], fill=hx('7a4a24')); d.line([x + 1, 52, x + 1, 61], fill=hx('a06a34'))
    d.rounded_rectangle([20, 49, 41, 54], 2, fill=o); d.rectangle([21, 50, 40, 53], fill=hx('a06a34')); d.line([22, 50, 39, 50], fill=hx('c89250')); d.line([21, 53, 40, 53], fill=hx('7a4a24'))


def pere(u=None):
    """u : place de la pierre sur le tranchant, de 0 à 1 ; None = mains sur les genoux, sans hache."""
    im = Image.new('RGBA', (64, 64)); tabouret(im)
    ME.membre(im, [(31, 48, 3.6), (42, 49, 3.4), (43, 57, 2.6)], LAINE); ME.membre(im, [(43, 55, 2.8), (43, 60, 2.6), (46, 61, 1.8)], ME.BOTTE)      # jambe du fond, pliée
    ME.membre(im, [(29, 49, 3.8), (39, 52, 3.4), (46, 57, 2.8)], LAINE); ME.membre(im, [(46, 57, 2.6), (50, 60, 2.6), (52, 59, 2)], ME.BOTTE)      # jambe raide, tendue devant
    d = ImageDraw.Draw(im); d.line([44, 53, 42, 57], fill=hx('8c9098')); d.line([48, 56, 46, 60], fill=hx('8c9098'))                              # attelle
    s = ouvrir('pere-elodie'); p = s.load()
    for y in range(64):
        for x in range(64):
            if y > 37 or x > 40 or y > 27 and x < 26 or y > 31 and x > 37: p[x, y] = (0, 0, 0, 0)
    im.alpha_composite(s, (0, BAS))
    if u is None:
        ME.membre(im, [(26, 26 + BAS, 2.9), (28, 33 + BAS, 2.6)], ME.LIN); ME.membre(im, [(28, 33 + BAS, 2.4), (34, 36 + BAS, 2)], ME.LIN); ME.membre(im, [(37, 47, 2.3), (38, 47, 2)], CHAIR); return im
    hache(im, 35, 38); ME.membre(im, [(31, 47, 2.2), (32, 47, 2.2)], CHAIR)                                                                       # main du fond : tient le manche
    mx = round(37 + 8 * u); my = 37
    ME.membre(im, [(26, 26 + BAS, 2.9), (28 + u, 32 + BAS, 2.6)], ME.LIN); ME.membre(im, [(28 + u, 32 + BAS, 2.4), (mx - 3, my, 2)], ME.LIN)
    d = ImageDraw.Draw(im); d.rectangle([mx - 3, my - 1, mx + 4, my + 2], fill=hx('2a303c')); d.rectangle([mx - 2, my, mx + 3, my + 1], fill=hx('8c9098')); d.line([mx - 2, my, mx + 3, my], fill=hx('c4ccd2'))
    ME.membre(im, [(mx - 1, my - 1, 2.1), (mx, my - 1, 2)], CHAIR); return im


def elodie():
    s = ouvrir('elodie-f2'); p = s.load()
    bois = {hx(c) for c in ('1c0e08', '7a4a24')}
    for y in range(64):
        for x in range(45, 64):
            if x > 46 and not 43 < y < 49 or p[x, y] in bois or x > 49 and y < 60: p[x, y] = (0, 0, 0, 0)     # la hache s'en va, la main reste
    return s


if __name__ == '__main__':
    pl = Image.new('RGBA', (512, 64))
    for i, u in enumerate((0, .12, .4, .75, 1, .8, .45, .15)):   # la pierre part doucement, file, puis revient
        im = pere(u)
        if i in (3, 4): [im.putpixel(q, hx(c)) for q, c in (((round(37 + 8 * u) + 6, 35), 'fff4b4'), ((round(37 + 8 * u) + 8, 33 - i % 2), 'ffc818'))]
        pl.paste(im, (i * 64, 0))
    pl.save(f'{DEST}/pere-affute.png'); pere().save(f'{DEST}/pere-assis.png'); elodie().save(f'{DEST}/elodie-sans-hache.png')
