"""Retrouve le vrai sprite (1 pixel = 1 pixel, fond transparent) dans une capture d'écran agrandie.

Une capture de pixel art est floue et agrandie d'un facteur non entier (ex. 10,43). Le script :
  1. mesure le pas de la grille et son décalage, séparément en largeur et en hauteur ;
  2. prend la couleur médiane au centre de chaque case (le flou des bords est ignoré) ;
  3. enlève le fond en partant des bords, puis les trous fermés de la même couleur
     (--trous 0 quand l'habit a la couleur du fond) ;
  4. regroupe les couleurs presque identiques (bruit de compression).

Usage : python3 outils/pieces/capture_vers_sprite.py capture.png sortie.png [--fond 28] [--fusion 14] [--trous 3]
Pour étudier un sprite. Ne pas déposer dans ce dépôt public une image dont la licence n'est pas connue.
"""
import argparse
from collections import Counter, deque
import numpy as np
from PIL import Image


def grille(a, axe):
    """Pas et décalage de la grille : la fréquence la plus marquée dans les changements de couleur."""
    d = np.abs(np.diff(a, axis=axe)).sum(2)
    d = np.where(d > 25, np.minimum(d, 150), 0)
    s = d.sum(1 - axe)
    x = np.arange(len(s)) + 1
    pas = np.arange(5, 24, .005)
    onde = np.array([(s * np.exp(-2j * np.pi * x / p)).sum() for p in pas])
    i = int(np.abs(onde).argmax())
    return pas[i], (-np.angle(onde[i]) / (2 * np.pi) * pas[i]) % pas[i]


def cases(a):
    """Couleur médiane du centre de chaque case entière de la capture."""
    (px, dx), (py, dy) = grille(a, 1), grille(a, 0)
    nx, ny = int((a.shape[1] - dx) / px), int((a.shape[0] - dy) / py)
    out = np.zeros((ny, nx, 3), int)
    for j in range(ny):
        for i in range(nx):
            c = a[int(dy + (j + .3) * py):int(dy + (j + .7) * py) + 1,
                  int(dx + (i + .3) * px):int(dx + (i + .7) * px) + 1]
            out[j, i] = np.median(c.reshape(-1, 3), axis=0)
    return out, (px, py)


def sans_fond(c, tol, trou_mini=3):
    """Masque du personnage : tout ce qui n'est pas relié au bord par la couleur du fond.
    `trou_mini` : taille à partir de laquelle un trou fermé est vidé aussi (0 = jamais, pour un habit de la couleur du fond)."""
    h, w, _ = c.shape
    bord = np.concatenate([c[0], c[:, 0], c[:, -1]])
    ref = np.median(bord, axis=0)
    fond = np.abs(c - ref).sum(2) <= tol
    vu = np.zeros((h, w), bool)
    masque = np.ones((h, w), bool)
    for j in range(h):
        for i in range(w):
            if not fond[j, i] or vu[j, i]:
                continue
            zone, file = [], deque([(j, i)]); vu[j, i] = True
            while file:
                y, x = file.popleft(); zone.append((y, x))
                for v, u in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= v < h and 0 <= u < w and fond[v, u] and not vu[v, u]:
                        vu[v, u] = True; file.append((v, u))
            touche = any(y in (0, h - 1) or x in (0, w - 1) for y, x in zone)
            if touche or (trou_mini and len(zone) >= trou_mini):
                for y, x in zone: masque[y, x] = False
    return masque


def fusionner(c, masque, seuil):
    """Ramène chaque couleur à la couleur la plus fréquente située à moins de `seuil`."""
    compte = Counter(map(tuple, c[masque].tolist()))
    gardees, vers = [], {}
    for coul, _ in compte.most_common():
        p = min(gardees, key=lambda g: sum(abs(a - b) for a, b in zip(g, coul)), default=None)
        if p and sum(abs(a - b) for a, b in zip(p, coul)) <= seuil: vers[coul] = p
        else: gardees.append(coul); vers[coul] = coul
    out = np.zeros((*masque.shape, 4), np.uint8)
    for y, x in zip(*np.nonzero(masque)): out[y, x] = (*vers[tuple(c[y, x].tolist())], 255)
    return out, len(gardees)


def extraire(chemin, tol=28, seuil=14, trous=3):
    a = np.asarray(Image.open(chemin).convert('RGB')).astype(np.float32)
    c, pas = cases(a)
    img, n = fusionner(c, sans_fond(c, tol, trous), seuil)
    return Image.fromarray(img), pas, n


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('capture'); p.add_argument('sortie')
    p.add_argument('--fond', type=int, default=28); p.add_argument('--fusion', type=int, default=14)
    p.add_argument('--trous', type=int, default=3, help='0 : ne jamais vider les zones fermées')
    o = p.parse_args()
    im, pas, n = extraire(o.capture, o.fond, o.fusion, o.trous)
    im.save(o.sortie)
    print(f'{o.sortie} : {im.width}x{im.height} px, pas {pas[0]:.2f} x {pas[1]:.2f}, {n} couleurs')
