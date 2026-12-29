"""Moteur commun, 4/4 : contrôler un décor animé sans se fier à une image fixe.
Usage : python3 outils/moteur/controle.py planche.webp LARGEUR HAUTEUR [colonnes=4]
        python3 outils/moteur/controle.py --aventure        tous les décors animés de l'aventure (taille lue dans l'image fixe voisine)
Des signaux, pas des notes. Repères mesurés le 29/12/2026 dans GUIDE-MOTEUR.md. Demande numpy et Pillow."""
import glob, os, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None


def decouper(chemin, l, h, col=4):
    a = np.array(Image.open(chemin).convert('RGB')); F = [a[j * h:j * h + h, i * l:i * l + l] for j in range(a.shape[0] // h) for i in range(min(col, a.shape[1] // l))]
    while len(F) > 1 and not F[-1].any(): F.pop()
    return F


def mesurer(F):
    n = len(F); c = [(f[..., 0].astype(np.int32) << 16) | (f[..., 1].astype(np.int32) << 8) | f[..., 2] for f in F]; ch = np.array([(c[i] != c[(i + 1) % n]).mean() * 100 for i in range(n)]); vit = np.zeros(c[0].shape, bool)
    for q in c[1:]: vit |= q != c[0]
    clig = np.mean([((c[i] == c[(i + 2) % n]) & (c[i] != c[(i + 1) % n])).mean() for i in range(n)]) * 100
    p = np.pad(c[0], 1, constant_values=-1); seul = np.ones(c[0].shape, bool); h, l = seul.shape
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx or dy: seul &= p[1 + dy:1 + dy + h, 1 + dx:1 + dx + l] != c[0]
    Y = np.array([f.mean() / 255 for f in F])
    return dict(images=n, change=ch.mean(), rafale=ch.max() / max(ch.min(), .01), raccord=ch[-1] / max(np.percentile(ch, 90), .01), vivant=vit.mean() * 100, clignote=clig, isoles=seul.mean() * 100, couleurs=len(np.unique(c[0])), eclair=float(np.abs(np.diff(Y, append=Y[0])).max()))


def dire(nom, m):
    A = []
    if m['vivant'] < 1.5: A.append('presque figé')
    if m['raccord'] > 1.6: A.append('saut à la reprise de la boucle')
    if m['clignote'] > max(1.5, .4 * m['change']): A.append('pixels qui clignotent')
    if m['isoles'] > 2.5: A.append('beaucoup de pixels isolés')
    if m['couleurs'] > 260: A.append('trop de couleurs (mélanges, voiles)')
    if m['eclair'] > .10: A.append('éclair')
    print(f"{nom:24}{m['images']:3} im.  vivant {m['vivant']:5.1f} %   change {m['change']:4.1f} %   raccord ×{m['raccord']:.1f}   clignote {m['clignote']:4.2f} %   isolés {m['isoles']:3.1f} %   {m['couleurs']:4} couleurs   " + (' ; '.join(A) or 'rien à signaler'))


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] == '--aventure':
        R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'plateforme', 'img', 'aventure')
        for f in sorted(glob.glob(R + '/*-animee.webp')):
            fixe = f.replace('-animee.webp', '.png')
            if os.path.exists(fixe): l, h = Image.open(fixe).size; dire(os.path.basename(f)[:-12], mesurer(decouper(f, l, h)))
    else: dire(os.path.basename(sys.argv[1]), mesurer(decouper(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 4)))
