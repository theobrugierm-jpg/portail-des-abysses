"""Planche de contrôle d'un ou plusieurs personnages (GUIDE-STYLE.md, section 12).

Pour chaque sprite, de gauche à droite : taille réelle, ×4, valeurs de gris, silhouette noire.
Mesures affichées dans le terminal :
  - pixels isolés : aucun voisin de couleur proche, donc du bruit à taille réelle ;
  - ressemblance des silhouettes deux à deux (1 = même forme), pour repérer les personnages bâtis sur la même base.

Usage : python3 planche_controle.py planche.png lisa-f1.png tobie-f1.png ...
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

FOND, Z = (112, 120, 138), 4


def charge(chemin):
    im = Image.open(chemin).convert('RGBA')
    return im.crop(im.getchannel('A').point(lambda v: 255 * (v == 255)).getbbox())


def isoles(im, seuil=40):
    """Nombre de pixels opaques dont aucun des 8 voisins n'a une couleur proche."""
    a = np.pad(np.array(im).astype(int), ((1, 1), (1, 1), (0, 0)))
    op, seul = a[..., 3] == 255, np.ones(a.shape[:2], bool)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy or dx:
                v = np.roll(a, (dy, dx), (0, 1))
                seul &= ~((v[..., 3] == 255) & (np.abs(v[..., :3] - a[..., :3]).sum(2) <= seuil))
    return int((seul & op).sum()), int(op.sum())


def corps(im):
    """Masque du plus grand morceau d'un seul tenant : les étincelles détachées ne comptent pas."""
    op = np.array(im.getchannel('A')) == 255
    vu, grand = np.zeros_like(op), []
    for depart in zip(*np.nonzero(op)):
        if vu[depart]: continue
        pile, zone = [depart], []; vu[depart] = True
        while pile:
            y, x = pile.pop(); zone.append((y, x))
            for v in range(max(0, y - 1), min(op.shape[0], y + 2)):
                for u in range(max(0, x - 1), min(op.shape[1], x + 2)):
                    if op[v, u] and not vu[v, u]: vu[v, u] = True; pile.append((v, u))
        grand = max(grand, zone, key=len)
    m = np.zeros(op.shape, np.uint8); m[tuple(zip(*grand))] = 255
    m = Image.fromarray(m)
    return m.crop(m.getbbox())


def silhouette(im, h=64, l=128):
    """Masque du corps ramené à 64 px de haut, pieds en bas, centré sur le centre de gravité."""
    im = corps(im)
    m = im.resize((max(1, round(im.width * h / im.height)), h), Image.NEAREST)
    m = np.array(m) > 0
    out = np.zeros((h, l), bool); x0 = l // 2 - round(np.nonzero(m)[1].mean())
    for x in range(m.shape[1]):
        if 0 <= x + x0 < l: out[:, x + x0] = m[:, x]
    return out


def ressemblance(a, b):
    """Part commune des deux silhouettes, au meilleur décalage horizontal."""
    return max((a & np.roll(b, d, 1)).sum() / (a | np.roll(b, d, 1)).sum() for d in range(-8, 9))


def planche(sprites):
    haut = [im.height * Z + 34 for _, im in sprites]
    larg = max(im.width * (1 + 3 * Z) for _, im in sprites) + 70
    pl = Image.new('RGB', (larg, sum(haut)), FOND); d = ImageDraw.Draw(pl); y = 0
    for (nom, im), h in zip(sprites, haut):
        d.text((10, y + 6), nom, fill='white'); x, bas = 10, y + 24 + im.height * Z
        noir = Image.new('RGBA', im.size, (0, 0, 0, 255)); noir.putalpha(im.getchannel('A').point(lambda v: 255 * (v == 255)))
        gris = Image.merge('RGBA', [im.convert('L')] * 3 + [im.getchannel('A')])
        for q, z in ((im, 1), (im, Z), (gris, Z), (noir, Z)):
            q = q.resize((q.width * z, q.height * z), Image.NEAREST); pl.paste(q, (x, bas - q.height), q); x += q.width + 16
        y += h
    return pl


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    sprites = [(f.replace('\\', '/').split('/')[-1].rsplit('.', 1)[0], charge(f)) for f in sys.argv[2:]]
    planche(sprites).save(sys.argv[1])
    for nom, im in sprites:
        n, t = isoles(im); print(f'{nom:24} {im.width:3} x {im.height:3} px   pixels isolés : {n} ({100 * n / t:.1f} %)')
    paires = sorted(((ressemblance(silhouette(a), silhouette(b)), na, nb) for i, (na, a) in enumerate(sprites) for nb, b in sprites[i + 1:]), reverse=True)
    if paires: print('\nRessemblance des silhouettes (1 = même forme) :')
    for r, a, b in paires: print(f'  {r:.2f}  {a} / {b}')
