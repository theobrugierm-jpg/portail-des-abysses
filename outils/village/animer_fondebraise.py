# Fondebraise animée : relance fondebraise.py pour chacune des 16 images de la boucle, puis les assemble en WebP sans perte.
# Usage : python3 animer_fondebraise.py DOSSIER_SORTIE   -> DOSSIER_SORTIE/fondebraise-animee.webp (960 x 540, agrandi par le site)
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__)); SORTIE = sys.argv[1] if len(sys.argv) > 1 else '.'
NB_IMAGES, DUREE = 16, 110                                 # NB_IMAGES : même valeur que dans batiments_ardance.py ; durée en ms


def dessiner(i, dossier):
    d = os.path.join(dossier, str(i))
    subprocess.run([sys.executable, os.path.join(ICI, 'fondebraise.py'), d], env={**os.environ, 'IMAGE': str(i)}, check=True, stdout=subprocess.DEVNULL)
    return Image.open(os.path.join(d, 'fondebraise-x1.png')).convert('RGB')


os.makedirs(SORTIE, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(os.cpu_count()) as ex:
    images = list(ex.map(lambda i: dessiner(i, tmp), range(NB_IMAGES)))
    images[0].save(os.path.join(SORTIE, 'fondebraise-animee.webp'), save_all=True, append_images=images[1:], duration=DUREE, loop=0, lossless=True, quality=80, method=4)
