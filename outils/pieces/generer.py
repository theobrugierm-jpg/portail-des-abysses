"""Bibliothèque de pièces : génère une image par pièce depuis pieces/catalogue.json.
- pieces/png/<nom>.png : la pièce à taille réelle (x1), avec la rampe de sa matière
- pieces/png/<nom>_x8.png : agrandie x8 pour la regarder
Usage (depuis la racine du dépôt) : python3 outils/pieces/generer.py
Ajouter une pièce : l'ajouter dans pieces/catalogue.json (grille + infos), relancer ce script."""
import json, os
from PIL import Image

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENCRE = (22, 10, 8, 255)

def hx(v):
    v = v.lstrip('#'); return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

def dessiner(piece, rampes, matiere=None, flip=False):
    """Retourne la pièce en image RGBA (taille réelle). `matiere` remplace la matière par défaut."""
    r = [hx(c) for c in rampes[matiere or piece['matiere']]]
    g = piece['grille']; im = Image.new('RGBA', (piece['largeur'], piece['hauteur'])); p = im.load()
    for y, row in enumerate(g):
        row = row[::-1] if flip else row
        for x, c in enumerate(row):
            if c == '.': continue
            p[x, y] = {'K': ENCRE, 'E': ENCRE, 'W': (255, 250, 240, 255), 'I': hx('#e88a10')}.get(c) or r[int(c)]
    return im

def coller(canvas, piece, rampes, x, y, matiere=None, flip=False):
    """Colle une pièce sur une image PIL (pour monter un sprite)."""
    im = dessiner(piece, rampes, matiere, flip); canvas.alpha_composite(im, (x, y))

if __name__ == '__main__':
    cat = json.load(open(os.path.join(RACINE, 'pieces', 'catalogue.json'), encoding='utf-8'))
    dos = os.path.join(RACINE, 'pieces', 'png'); os.makedirs(dos, exist_ok=True)
    for pc in cat['pieces']:
        im = dessiner(pc, cat['rampes'])
        im.save(os.path.join(dos, pc['nom'] + '.png'))
        im.resize((im.width * 8, im.height * 8), Image.NEAREST).save(os.path.join(dos, pc['nom'] + '_x8.png'))
    print(len(cat['pieces']), 'pièces générées dans pieces/png/')
