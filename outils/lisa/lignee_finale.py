"""Lignée de Lisa, archère de cendre (choisie par Théo le 29/12/2026 : forme 1 « B », arc de la forme 4 « C »).
Usage (depuis la racine du dépôt) : python3 outils/lisa/lignee_finale.py
-> outils/sprites-ia/ : lisa-f1..f4.png, lisa-f4-anim.png (6 images côte à côte), arc-lisa-f1..f4.png et lisa-pieces/
Les dessins d'avant la cendre restent dans modele/ : mêmes pixels, autres couleurs, les scènes s'en servent pour reconnaître cape, cheveux et arc.
Ensuite : python3 outils/sprites/integrer_da.py et python3 outils/pieces/decouper_sprites.py"""
import os
from PIL import Image
import arc_f4_fin as Y, lignee_cendre as X, lignee_lisa as V
N, SPR = 64, V.SPR


def lisa(f, t=0): return Y.lisa('C', t) if f == 4 else X.lisa(f, t)
def arc(f, t=0): return Y.arc('C', t) if f == 4 else X.arc(f, t)


def pieces():
    """Chaque pièce de tenue prend les couleurs de la lignée de cendre : pixel pour pixel là où elle se voit, puis de proche en proche dessous."""
    V.PIECES.clear()
    for f in (2, 3, 4):
        V.tenue(f)
        avant, apres = V.lisa(f).load(), lisa(f).load()
        for nom, im in V.PIECES.items():
            if not nom.startswith(f'f{f}-'): continue
            p = im.load(); vus = {(x, y): apres[x, y] for y in range(N) for x in range(N) if p[x, y][3] and p[x, y] == avant[x, y] and apres[x, y][3]}; ici = {q: p[q] for q in vus}
            for y in range(N):
                for x in range(N):
                    if not p[x, y][3]: continue
                    if (x, y) in vus: p[x, y] = vus[x, y]; continue
                    proches = [((x - a) ** 2 + (y - b) ** 2, vus[a, b]) for (a, b), c in ici.items() if c == p[x, y]]
                    if proches: p[x, y] = min(proches)[1]
            im.save(os.path.join(SPR, 'lisa-pieces', nom + '.png'))
    print(len(V.PIECES), 'pièces')


if __name__ == '__main__':
    for f in (1, 2, 3, 4): lisa(f).save(f'{SPR}/lisa-f{f}.png'); arc(f).save(f'{SPR}/arc-lisa-f{f}.png')
    pl = Image.new('RGBA', (6 * N, N)); [pl.paste(lisa(4, t), (t * N, 0)) for t in range(6)]; pl.save(f'{SPR}/lisa-f4-anim.png'); pieces()
