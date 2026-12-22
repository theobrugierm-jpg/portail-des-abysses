# Version animée d'une scène d'Ardance : relance son script pour chacune des 16 images de la boucle, puis les assemble en WebP sans perte.
# Usage : python3 animer.py SCENE DOSSIER_SORTIE   (SCENE = fondebraise, marche_fondebraise, rue_des_forges ou grande_place)
# Produit : DOSSIER_SORTIE/<scene>-animee.webp (taille d'origine, agrandi par le site) et <scene>-fixe.png (première image, x2)
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__)); SCENE = sys.argv[1]; SORTIE = sys.argv[2] if len(sys.argv) > 2 else '.'
NB_IMAGES, DUREE = 16, 110                                 # NB_IMAGES : même valeur que dans batiments_ardance.py ; durée en ms
NOM = SCENE.replace('_', '-')


def dessiner(i, dossier):
    d = os.path.join(dossier, str(i))
    subprocess.run([sys.executable, os.path.join(ICI, SCENE + '.py'), d], env={**os.environ, 'IMAGE': str(i)}, check=True, stdout=subprocess.DEVNULL)
    return Image.open(os.path.join(d, NOM + '-x1.png')).convert('RGB')


os.makedirs(SORTIE, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(os.cpu_count()) as ex:
    images = list(ex.map(lambda i: dessiner(i, tmp), range(NB_IMAGES)))
    images[0].resize((images[0].width * 2, images[0].height * 2), Image.NEAREST).save(os.path.join(SORTIE, NOM + '-fixe.png'))
    images[0].save(os.path.join(SORTIE, NOM + '-animee.webp'), save_all=True, append_images=images[1:], duration=DUREE, loop=0, lossless=True, quality=80, method=4)
