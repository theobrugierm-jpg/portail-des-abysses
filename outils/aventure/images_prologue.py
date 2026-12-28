"""Images du prologue « La lisière » : décors vides, à partir des scènes animées déjà validées. Demande scipy.
Usage : python3 outils/aventure/images_prologue.py -> plateforme/img/aventure/*.png (taille réelle, agrandie par la page)
Puis relancer sol_films.py fixes, qui remet le sol sous la clairière et la forêt.
et portraits x3 des formes 2 d'Elodie et de Lisa, celles des films."""
import os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); DEST = f'{RACINE}/plateforme/img/aventure'
for d in ('combat', 'loup'): sys.path.insert(0, f'{ICI}/../{d}')
import clairiere as K, attaque_loup as A
sprite = lambda n: Image.open(f'{ICI}/../sprites-ia/{n}.png').convert('RGBA')


def clairiere():
    s = lambda x: .35; a = K.fond(1000, K.MILIEU, s); K.oiseau(a, 285, 109, 'pose'); K.devant(a, 1000, K.MILIEU, s); K.vie(a, 1000, 0)
    return Image.fromarray(np.uint8(a[11:173, K.MILIEU:K.MILIEU + 288]))


def buche_seule():
    """La souche fendue, juste après la scène, mais sans Elodie : elle y est posée à part et peut bouger."""
    import elodie_bois as B
    vrai, ombre = B.elodie, B.C.ombre; B.elodie = lambda *q: np.zeros_like(vrai(*q)); B.C.ombre = lambda a, x, *q: None if x == B.X - 1 else ombre(a, x, *q)
    im = Image.fromarray(B.rendre([395])[0][0]); B.elodie, B.C.ombre = vrai, ombre; return im


def salle_nuit():
    """La grande salle avant l'aube : la nuit aux fenêtres (planche de 16 images, l'ombre de la pièce est ajoutée par la page)."""
    pl = np.array(Image.open(f'{DEST}/salle-animee.webp').convert('RGB')); Y, X = np.mgrid[0:236, 0:320]
    for j in range(0, pl.shape[0], 236):
        for i in range(0, pl.shape[1], 320):
            c = pl[j:j + 236, i:i + 320].astype(int); vue = ((X > 78) & (X < 114) & (Y > 5) & (Y < 40) | (X > 287) & (X < 319) & (Y > 5) & (Y < 36)); r, g, b = c[..., 0], c[..., 1], c[..., 2]
            v = vue & (g > 150) & (b > 110) & (g >= r - 6); c[v] = np.stack([g[v] // 9, g[v] // 7, g[v] // 3], -1)
            for x, y in ((90, 13), (99, 19), (94, 25), (300, 16), (306, 21)):
                if v[y, x]: c[y, x] = (223, 232, 255)
            pl[j:j + 236, i:i + 320] = c
    return Image.fromarray(pl)


if __name__ == '__main__':
    os.makedirs(DEST, exist_ok=True); foret = Image.fromarray(A.decor()[0].astype(np.uint8))
    for n, im in (('clairiere', clairiere()), ('foret', foret), ('buche-seule', buche_seule())): im.save(f'{DEST}/{n}.png')
    for n in ('elodie', 'lisa'): s = sprite(f'{n}-f2'); s.resize((s.width * 3, s.height * 3), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/{n}-f2.png')
    n = salle_nuit(); n.save(f'{DEST}/salle-nuit-animee.webp', lossless=True, quality=80, method=4); n.crop((0, 0, 320, 236)).save(f'{DEST}/salle-nuit.png')
