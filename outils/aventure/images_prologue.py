"""Images du prologue « La lisière » : décors vides, à partir des scènes animées déjà validées. Demande scipy.
Usage : python3 outils/aventure/images_prologue.py -> plateforme/img/aventure/*.png (taille réelle, agrandie par la page)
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


if __name__ == '__main__':
    os.makedirs(DEST, exist_ok=True); foret = Image.fromarray(A.decor()[0].astype(np.uint8))
    for n, im in (('clairiere', clairiere()), ('foret', foret)): im.save(f'{DEST}/{n}.png')
    for n in ('elodie', 'lisa'): s = sprite(f'{n}-f2'); s.resize((s.width * 3, s.height * 3), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/{n}-f2.png')
