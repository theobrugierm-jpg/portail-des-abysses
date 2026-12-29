"""Range dans le jeu toutes les images du chapitre 2 : scènes dessinées (coupées en planches de 64 images), décors vides, crête et gué animés, liste des scènes.
Les rendus viennent de ../duel/ (valide, blesse, arrivee, dialogues), ../sanglier/, ../fort/ et ../rive/, ../crete/ : un dossier chacun, dans DOSSIER/clairiere, gue, gros, fuite, finale (pour finale/combe : ../crete/gens.py d'abord).
Usage : python3 films_chapitre_2.py DOSSIER   -> plateforme/films/c2-*.webp, plateforme/img/aventure/, plateforme/aventures/chapitre-2-films.js. Demande numpy, Pillow et scipy."""
import json, math, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ICI, '..', '..', 'plateforme'); FILMS, IMG = R + '/films', R + '/img/aventure'; L, H, T = 560, 308, 64
Image.MAX_IMAGE_PIXELS = None
def case(im, k): return im.crop((k % 16 * L, k // 16 * H, k % 16 * L + L, k // 16 * H + H))
def range_(v):
    """Une scène : (fichier, colonnes, nom, images, début, fin de la boucle, images par seconde)."""
    f, col, nom, n, a, b, ips = v; im = Image.open(f).convert('RGB'); assert im.width == col * L, (nom, im.size)
    if col != 16:
        c = Image.new('RGB', (16 * L, -(-n // 16) * H)); [c.paste(im.crop((k % col * L, k // col * H, k % col * L + L, k // col * H + H)), (k % 16 * L, k // 16 * H)) for k in range(n)]; im = c
    assert im.height == -(-n // 16) * H, (nom, im.size, n)
    coupe = n > 96; o = 0
    for i in range(0, n, T if coupe else n):
        m = min(T, n - i) if coupe else n; p = im.crop((0, i // 16 * H, 16 * L if m > 16 else m * L, (i // 16 + -(-m // 16)) * H)); s = f'{FILMS}/c2-{nom}' + (f'-{i // T + 1}' if coupe else '') + '.webp'
        p.save(s, method=4, quality=80, **({} if nom == 'gros-main' else {'lossless': True})); o += os.path.getsize(s)
    return nom, [n, a, b, ips] + ([T] if coupe else []), o
def liste(d):
    l = []
    for sous, pre in (('clairiere', 'c'), ('fuite', 'f'), ('finale', 'a')):
        for n, v in json.load(open(f'{d}/{sous}/liste.json')).items(): l.append((f'{d}/{sous}/{n}.webp', 16, f'{pre}-{n}', v['images'], *v['boucle'], 15))
    for n, a in (('sort', 90), ('cerf', 177), ('approche', 78), ('lisa', 185)): l.append((f'{d}/gue/gue-{n}.webp', 16, f'g-{n}', a + 64, a, a + 63, 30))      # la boucle dure 64 images : un tour complet de l'eau
    for n, k in (('duel-valide', 612), ('duel-blesse', 474), ('arrivee-valide', 172), ('arrivee-blesse', 206)): l.append((f'{d}/clairiere/{n}.webp', 16, n, k, k - 1, k - 1, 30))
    for n, k, a in (('main', 56, 40), ('carte', 80, 64), ('carnet', 56, 40)): l.append((f'{d}/gros/{n}.webp', 8, f'gros-{n}', k, a, k - 1, 15))
    return l
VIDES = {'c2-clairiere': 'c-guet', 'c2-nuit': 'c-feu-trie-valide-posee', 'c2-porte': 'f-borne', 'c2-infirmerie': 'f-parle', 'c2-cages': 'f-appel', 'c2-couloir': 'f-fuite', 'c2-rive': 'a-cavaliers', 'c2-crete-soir': 'a-repos', 'c2-poignet': 'a-poignet', 'c2-combe': 'a-combe', 'c2-main': 'gros-main', 'c2-carte': 'gros-carte', 'c2-carnet': 'gros-carnet'}
def boucle(nom):
    """Crête et gué : 16 images sur 4 colonnes, comme les décors du chapitre 1."""
    if nom == 'c2-crete': sys.path.insert(0, ICI + '/../crete'); import crete as C; f = lambda n: C.crete(n, 'matin')
    else:
        sys.path.insert(0, ICI + '/../sanglier'); import films_gue as G; G.prepare()
        def f(n): a = G.G.gue(n).astype(float); G.hauts(a, n, 0, nom == 'c2-gue-apres'); return np.uint8(np.clip(a, 0, 255))
    l = [f(n) for n in range(16)]; c = Image.new('RGB', (4 * L, 4 * H)); [c.paste(Image.fromarray(q), (i % 4 * L, i // 4 * H)) for i, q in enumerate(l)]
    Image.fromarray(l[0]).save(f'{IMG}/{nom}.png', optimize=True); c.save(f'{IMG}/{nom}-animee.webp', lossless=True, method=6, quality=100); return nom


if __name__ == '__main__':
    d = sys.argv[1]; l = liste(d); seuls = sys.argv[2:]; l = [v for v in l if not seuls or v[2] in seuls]
    with Pool(4) as p: r = p.map(range_, l, chunksize=1); b = p.map(boucle, ['c2-crete', 'c2-gue', 'c2-gue-apres'], chunksize=1) if not seuls else []
    print(len(r), 'scènes', round(sum(v[2] for v in r) / 1e6, 1), 'Mo', b)
    if not seuls:
        for n, f in VIDES.items(): v = next(q for q in l if q[2] == f); im = Image.open(v[0]).convert('RGB'); im.crop((0, 0, L, H)).save(f'{IMG}/{n}.png', optimize=True)
        open(R + '/aventures/chapitre-2-films.js', 'w').write('// Généré par outils/aventure/films_chapitre_2.py : ne pas modifier à la main.\n// nom : [images, début de la boucle, fin de la boucle, images par seconde, images par planche si la scène est coupée]\nconst SCENES_2 = {\n' + ',\n'.join(f"  '{n}': {json.dumps(v)}" for n, v, _ in sorted(r)) + '\n};\n')
