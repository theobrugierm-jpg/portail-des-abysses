"""Images du prologue « La lisière » : décors vides et scènes du loup, à partir des scènes animées déjà validées. Demande scipy.
Usage : python3 outils/aventure/images_prologue.py -> plateforme/img/aventure/*.png (taille réelle, agrandie par la page)
et portraits x3 des formes 2 d'Elodie et de Lisa, celles des films."""
import os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); DEST = f'{RACINE}/plateforme/img/aventure'
for d in ('combat', 'loup'): sys.path.insert(0, f'{ICI}/../{d}')
import clairiere as K, attaque_loup as A, loup_profil as P, scene_loup as D
sprite = lambda n: Image.open(f'{ICI}/../sprites-ia/{n}.png').convert('RGBA')
COUCHE = dict(bassin=(34, 18), gueule=0, ar=((10, 0, 15), (20, 0, 15)))
APAISE = dict(COUCHE, epaule=(-34, 24), tete_=(-36, 10), ang=6, av=((-72, 0, 180), (-60, 0, 180)), queue=(-10, -30))
INERTE = dict(COUCHE, epaule=(-34, 20), tete_=(-38, -4), ang=4, av=((-74, 0, 180), (-66, 0, 180)), queue=(-8, -40), oeil='ferme')
LIN = ((232, 223, 204), (190, 178, 160), (120, 104, 96))


def clairiere():
    s = lambda x: .35; a = K.fond(1000, K.MILIEU, s); K.oiseau(a, 285, 109, 'pose'); K.devant(a, 1000, K.MILIEU, s); K.vie(a, 1000, 0)
    return Image.fromarray(np.uint8(a[11:173, K.MILIEU:K.MILIEU + 288]))


def loup(fond, pose, bande):
    """Le loup couché dans la clairière du combat, Elodie et Lisa à gauche. bande : pansement de lin autour du flanc."""
    im = fond.convert('RGBA'); a, r = P.pose(**pose); a = a.copy(); a[P.SOL + 3:, :, 3] = 0
    if bande:
        x0 = P.CX + 2; corps = a[..., 3] > 0
        for x in range(x0, x0 + 13):
            ys = np.nonzero(corps[:, x])[0]
            for y in ys[2:-1]: a[y, x, :3] = LIN[2] if x in (x0, x0 + 12) else LIN[1] if (x - x0 + y // 3) % 5 == 0 or y > ys[-1] - 6 else LIN[0]
    ombre = np.array(im); yy, xx = np.mgrid[0:180, 0:320]
    for cx, cy, rx, ry in ((214, 142, 96, 9), (36, 134, 18, 4), (71, 148, 18, 4)):
        m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1; ombre[m, :3] = (ombre[m, :3] * (.62, .62, .74)).astype(np.uint8)
    im = Image.fromarray(ombre)
    for s, x, y in ((Image.fromarray(a), 214 - P.CX, 142 - P.SOL), (sprite('lisa-f2'), 2, 74), (sprite('elodie-f2'), 42, 88)): im.alpha_composite(s, (x, y))
    return im.convert('RGB')


if __name__ == '__main__':
    os.makedirs(DEST, exist_ok=True); foret = Image.fromarray(A.decor()[0].astype(np.uint8))
    for n, im in (('clairiere', clairiere()), ('foret', foret), ('loup-soigne', loup(foret, APAISE, True)), ('loup-abattu', loup(foret, INERTE, False))): im.save(f'{DEST}/{n}.png')
    for n in ('elodie', 'lisa'): s = sprite(f'{n}-f2'); s.resize((s.width * 3, s.height * 3), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/{n}-f2.png')
