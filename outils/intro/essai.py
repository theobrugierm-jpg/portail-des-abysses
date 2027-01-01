"""Regarder des images du film : python3 essai.py SORTIE.png plan:instant [plan:instant …]"""
import sys
import numpy as np
from PIL import Image
import guerre as plans
I = []
for q in sys.argv[2:]: n, t = q.split(':'); im = plans.PLANS[n]()(float(t)); I.append(np.asarray(Image.fromarray(im).resize((960, 540), 0)) if im.shape[0] < 540 else im)
c = 2 if len(I) > 1 else 1; l = -(-len(I) // c); z = np.zeros((540 * l, 960 * c, 3), np.uint8)
for i, im in enumerate(I): z[i // c * 540:i // c * 540 + 540, i % c * 960:i % c * 960 + 960] = im
Image.fromarray(z).save(sys.argv[1])
