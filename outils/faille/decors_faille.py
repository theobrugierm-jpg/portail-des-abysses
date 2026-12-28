"""Écrit les décors du chapitre 1, scènes 3 à 6 : une image fixe et une planche animée de 16 images par décor.
Usage : python3 decors_faille.py [nom…] -> plateforme/img/aventure/"""
import os, sys
from PIL import Image
import camp as K, creux as N
B, L, H = K.B, K.L, K.H; DEST = f'{K.ICI}/../../plateforme/img/aventure'
def vent(f):
    px = {}
    def g(n): px.setdefault(0, f()); return B.vent(px[0], n)
    return g
FIXES = {'camp-tente': K.DECORS['camp-tente'], 'camp-tente-manteaux': K.DECORS['camp-tente-manteaux'], **{f'carnet-{i}': N.DECORS[f'carnet-{i}'] for i in (1, 2, 3)}}
BOUCLES = {**{n: vent(K.DECORS[n]) for n in ('camp', 'camp-feu', 'camp-cages', 'camp-lisiere', 'camp-arbre')}, 'carrefour': vent(N.carrefour), 'montee': vent(N.montee),
           'creux': lambda n: N.creux(n, 1.), 'creux-nuit': lambda n: N.creux(n, .5), 'creux-froid': N.creux_froid, 'creux-ouvert': N.creux_ouvert, 'creux-aube': N.creux_aube, 'derriere': N.derriere}


def planche(l, chemin): c = Image.new('RGB', (4 * L, H * -(-len(l) // 4))); [c.paste(Image.fromarray(q), (i % 4 * L, i // 4 * H)) for i, q in enumerate(l)]; c.save(chemin, lossless=True, quality=85, method=4)
if __name__ == '__main__':
    for n in sys.argv[1:] or [*FIXES, *BOUCLES, 'creux-noircit']:
        if n == 'creux-noircit': planche([N.creux_ouvert(i % 16, 1., (i + 1) / 24) for i in range(24)], f'{DEST}/{n}.webp')     # l'herbe noircit, brin après brin
        elif n in FIXES: Image.fromarray(FIXES[n]()).save(f'{DEST}/{n}.png')
        else: l = [BOUCLES[n](i) for i in range(16)]; Image.fromarray(l[0]).save(f'{DEST}/{n}.png'); planche(l, f'{DEST}/{n}-animee.webp')
        print(n)
