"""Le vrai sol sous les scènes de la clairière et de la forêt du loup (demande scipy).
Pendant un dialogue, l'image remonte au-dessus de la bulle : on voit alors le sol au-delà du cadre de la scène.
Ce script redessine ces rangées pour chaque image, avec le même vent, la même lumière et les mêmes secousses, et les colle sous les planches.
Le haut (la scène validée par Théo) est repris tel quel ; seules les rangées étirées par une secousse sont remplacées par le vrai sol.
Usage : python3 outils/aventure/sol_films.py bois|attaque|combat|poids|fixes [images à contrôler...]
  -> plateforme/films/*.webp ; fixes -> clairiere.png, buche-seule.png, foret.png. Avec des numéros : /tmp/sol-<scène>.png seulement."""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); FILMS = f'{ICI}/../../plateforme/films'; DEST = f'{ICI}/../../plateforme/img/aventure'
for d in ('combat', 'loup'): sys.path.insert(0, f'{ICI}/../{d}')
QUOI = sys.argv[1] if len(sys.argv) > 1 else ''
BOIS, FORET = 89, 99                                     # rangées de sol ajoutées sous 162 et sous 180 (« sous » dans FILMS et prologue.js)


# ---------- la clairière de la bûche ----------
def clairiere():
    import clairiere as K, elodie_bois as B
    K.HAUT += BOIS; B.HV += BOIS; monter = K._monter
    def plus():
        F = monter(); r = random.Random(77)              # le vent couche aussi l'herbe du premier plan, un peu plus haute
        F['brins'] += [(r.randrange(K.LARGE), y, r.randrange(6, 11), r.randrange(1, 6), r.random()) for y in range(176, K.HAUT + 6, 2) for _ in range(20)]
        F['touffes'] += sorted((r.randrange(K.LARGE), r.randrange(174, K.HAUT + 8), r.randrange(10, 16), r.random()) for _ in range(170))
        F['touffes'].sort(key=lambda q: q[1]); return F
    K._monter = plus; return K, B


# ---------- la forêt du loup ----------
def foret():
    import scene_loup as D, attaque_loup as A
    H0, H1 = 180, 180 + FORET; bruit = D.bruit; D.bruit_fin = np.pad(D.bruit_fin, ((0, FORET), (0, 0)), mode='reflect')
    D.yy, D.xx = np.mgrid[0:H1, 0:D.L]; D.H = A.H = H1
    def bruit_long(g, sx, sy):
        D.H = H0; b = bruit(g, sx, sy); D.H = H1; return np.pad(b, ((0, FORET), (0, 0)), mode='reflect')
    D.bruit = bruit_long; herbes = D.herbes
    class Autre:                                         # d'autres touffes que celles du haut
        Random = staticmethod(lambda g: random.Random(g + 50))
    def herbes_long(t, k, vides):
        T = list(D.TERRES)
        for y0, vrai, v in ((0, random, vides), (FORET, Autre, ((160, 0, 1e5, H0 - FORET + 2),))):
            u = D.Toile(D.L, H0); u.px = t.px[y0:y0 + H0]; u.op = t.op[y0:y0 + H0]; D.TERRES[:] = [p[y0:y0 + H0] for p in T]; D.H = H0; D.random = vrai; herbes(u, k[y0:y0 + H0], v)
        D.H, D.random = H1, random; D.TERRES[:] = T
        for x, y, w, h, g in ((62, 226, 9, 7, 21), (74, 229, 5, 4, 22), (236, 247, 11, 9, 23)): D.ombre(t, (x + 4, y + 1, w + 5, 3)); D.rocher(t, x, y, w, h, g)
        for x, y, g, l in ((126, 236, 31, 12), (306, 232, 32, 14), (12, 250, 33, 15), (190, 268, 34, 13)): D.fougere(t, x, y, g, l)
    D.herbes = herbes_long; return D, A


if QUOI == 'bois': K, B = clairiere(); L, H, S, NOM, COL = 288, 162, BOIS, 'elodie-bois', 16
elif QUOI in ('attaque', 'combat', 'poids'):
    D, A = foret(); L, H, S, COL = 320, 180, FORET, 16; NOM = {'attaque': 'attaque-loup', 'combat': 'loup-combat', 'poids': 'loup-poids'}[QUOI]
    if QUOI != 'attaque': import choix_loup as X       # lit « combat » ou « poids » dans la ligne de commande
if QUOI == 'bois': NB = len(B.TABLE); G0 = round(B.R3 / B.C.IMAGE); GROS = range(G0 + 1, G0 + B.GROS + 1)
elif QUOI == 'attaque': NB = len(A.TABLE); G0 = round(A.RCHOC / A.C.IMAGE); GROS = range(G0, G0 + A.GROS)
elif QUOI in ('combat', 'poids'): NB = len(X.TABLE); G0 = round(X.R(X.S.grand) / X.C.IMAGE); GROS = range(G0, G0 + 5)


def rendu(n):
    """L'image n avec son sol ; None pour un gros plan (rien à prolonger : il est dessiné à une autre échelle)."""
    if n in GROS: return None
    return B.rendre([n])[0][0] if QUOI == 'bois' else A.image(n) if QUOI == 'attaque' else X.image(n)


def fixes():
    K, B = clairiere(); s = lambda x: .35; a = K.fond(1000, K.MILIEU, s); K.oiseau(a, 285, 109, 'pose'); K.devant(a, 1000, K.MILIEU, s); K.vie(a, 1000, 0)
    neuf = {'clairiere': np.uint8(a[11:173 + BOIS, K.MILIEU:K.MILIEU + 288])}
    vrai, ombre = B.elodie, B.C.ombre; B.elodie = lambda *q: np.zeros_like(vrai(*q)); B.C.ombre = lambda a, x, *q: None if x == B.X - 1 else ombre(a, x, *q)
    neuf['buche-seule'] = B.rendre([395])[0][0]; D, A = foret(); neuf['foret'] = A.decor()[0].astype(np.uint8)
    for n, im in neuf.items():
        h = {'foret': 180}.get(n, 162); haut = np.array(Image.open(f'{DEST}/{n}.png').convert('RGB'))[:h]; print(n, 'écart du haut : %.2f %%' % (100 * (haut != im[:h]).any(2).mean()))
        Image.fromarray(np.vstack([haut, im[h:]])).save(f'{DEST}/{n}.png', optimize=True)


if __name__ == '__main__':
    if QUOI == 'fixes': fixes(); sys.exit()
    voulu = [int(v) for v in sys.argv[2:]] or range(NB); pl = Image.open(f'{FILMS}/{NOM}.webp').convert('RGB'); C0 = pl.width // L; pas = H if pl.height % (H + S) else H + S
    haut = lambda n: np.array(pl.crop((n % C0 * L, n // C0 * pas, (n % C0 + 1) * L, n // C0 * pas + H)))
    if QUOI == 'bois': B.gros_plan = lambda k: np.zeros((H + S, L, 3), np.uint8)
    with Pool(4) as p: bas = p.map(rendu, voulu, chunksize=4)
    im, ecart = [], 0
    for n, b in zip(voulu, bas):
        h = haut(n)
        if b is None: im.append(np.vstack([h, h[::-1][:S]])); continue
        ecart = max(ecart, np.abs(h[H - 12:].astype(int) - b[H - 12:H]).mean()); m = 1
        while m < 12 and (h[H - 1 - m] == h[H - 1]).all(): m += 1
        if m > 1: h[H - m:] = b[H - m:H]           # secousse vers le haut : la dernière rangée était étirée, le vrai sol la remplace
        im.append(np.vstack([h, b[H:]]))
    print(NOM, NB, 'images ; écart moyen à la jointure, au pire : %.1f / 255' % ecart); col = 4 if len(sys.argv) > 2 else COL
    c = Image.new('RGB', (L * col, (H + S) * math.ceil(len(im) / col)))
    for k, i in enumerate(im): c.paste(Image.fromarray(i), (k % col * L, k // col * (H + S)))
    if len(sys.argv) > 2: c.save(f'/tmp/sol-{QUOI}.png')
    else: c.save(f'{FILMS}/{NOM}.webp', lossless=True, method=4, quality=90)
