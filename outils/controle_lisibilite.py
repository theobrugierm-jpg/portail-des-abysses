"""Contrôle de lisibilité d'une arme ou d'un lieu (outils/armes/GUIDE-ARMES.md et outils/village/GUIDE-LIEUX.md).

  python3 outils/controle_lisibilite.py arme planche.png arme1.png arme2.png ...
      montre chaque arme à taille réelle et agrandie sur trois décors (nuit, herbe, neige), et mesure la part
      de son contour qui se détache de chacun.
  python3 outils/controle_lisibilite.py lieu planche.png image.png [zones.json]
      montre l'image en couleur, en gris et en vignette, et mesure l'écart de clarté entre chaque zone
      cliquable et ce qui l'entoure. zones.json = celui qu'écrivent les scripts de villes
      ([gauche, haut, largeur, hauteur] en % de l'image).

La clarté est celle d'OKLab (0 = noir, 1 = blanc), proche de ce que voit l'œil. Ce sont des signaux, pas des notes :
la planche se regarde toujours.
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw

DECORS = {'nuit': (38, 34, 58), 'herbe': (110, 150, 80), 'neige': (205, 210, 235)}
ECART = 0.15          # en dessous, deux tons voisins se confondent à taille réelle


def clarte(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    lms = np.cbrt(c @ np.array([[.4122214708, .2119034982, .0883024619],
                                [.5363325363, .6806995451, .2817188376],
                                [.0514459929, .1073969566, .6299787005]]))
    return lms @ np.array([.2104542553, .793617785, -.0040720468])


def detache(im):
    """Part des pixels du bord (2 px d'épaisseur) qui se détachent de chaque décor."""
    a = np.array(im.convert('RGBA')); op = np.pad(a[..., 3] == 255, 2)
    creux = op.copy()
    for _ in range(2):
        creux = creux & np.roll(creux, 1, 0) & np.roll(creux, -1, 0) & np.roll(creux, 1, 1) & np.roll(creux, -1, 1)
    L = clarte(a[..., :3])[(op & ~creux)[2:-2, 2:-2]]
    return {n: float((abs(L - clarte(c)) > ECART).mean()) for n, c in DECORS.items()}


def armes(sortie, fichiers, z=4):
    ims = [Image.open(f).convert('RGBA') for f in fichiers]
    l, h = max(i.width for i in ims), max(i.height for i in ims); cl, ch = l * (z + 1) + 20, h * z + 24
    pl = Image.new('RGB', (cl * len(DECORS), ch * len(ims))); d = ImageDraw.Draw(pl)
    for j, (f, im) in enumerate(zip(fichiers, ims)):
        nom = f.replace('\\', '/').split('/')[-1]; r = detache(im)
        print(f'{nom:34}' + '   '.join(f'{n} {100 * v:3.0f} %' for n, v in r.items()))
        for i, (n, c) in enumerate(DECORS.items()):
            d.rectangle((i * cl, j * ch, (i + 1) * cl, (j + 1) * ch), fill=c)
            d.text((i * cl + 6, j * ch + 4), f'{nom} / {n}', fill='white' if n == 'nuit' else 'black')
            g = im.resize((im.width * z, im.height * z), Image.NEAREST)
            pl.paste(im, (i * cl + 6, j * ch + 24), im); pl.paste(g, (i * cl + l + 12, j * ch + 20), g)
    pl.save(sortie)


def lieu(sortie, fichier, zones=None):
    im = Image.open(fichier).convert('RGB'); L = clarte(np.array(im)); H, W = L.shape
    p = im.copy(); p.thumbnail((960, 960)); v = im.copy(); v.thumbnail((240, 240))
    pl = Image.new('RGB', (p.width * 2 + v.width + 20, p.height), (40, 40, 48))
    pl.paste(p, (0, 0)); pl.paste(Image.fromarray((clarte(np.array(p)) * 255).clip(0, 255).astype(np.uint8)), (p.width + 10, 0))
    pl.paste(v, (p.width * 2 + 20, 0)); pl.save(sortie)
    print('clarté : 5 % / moitié / 95 % =', *np.round(np.percentile(L, [5, 50, 95]), 2))
    if not zones: return
    z = json.load(open(zones, encoding='utf-8'))
    for nom, q in (z.items() if isinstance(z, dict) else ((e.get('nom') or e.get('id'), e) for e in z)):
        x, y, l, h = q['zone'] if isinstance(q, dict) else q
        x0, y0, x1, y1 = int(x * W / 100), int(y * H / 100), int((x + l) * W / 100), int((y + h) * H / 100)
        m = max(8, (x1 - x0) // 6); hx, hy = (x1 - x0) // 5, (y1 - y0) // 5
        tour = np.zeros_like(L, bool); tour[max(0, y0 - m):y1 + m, max(0, x0 - m):x1 + m] = True; tour[y0:y1, x0:x1] = False
        e = float(np.median(L[y0 + hy:y1 - hy, x0 + hx:x1 - hx]) - np.median(L[tour]))
        print(f'  {str(nom):32} écart avec le tour {e:+.2f}' + ('' if abs(e) >= ECART * .7 else '   <- clarté proche du tour, à regarder'))


if __name__ == '__main__':
    if len(sys.argv) < 4 or sys.argv[1] not in ('arme', 'lieu'): sys.exit(__doc__)
    armes(sys.argv[2], sys.argv[3:]) if sys.argv[1] == 'arme' else lieu(*sys.argv[2:5])
