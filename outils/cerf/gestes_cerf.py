"""Chapitre 1, le seuil et le cerf : décors animés du Bosquet, planche du grand cerf et gestes d'Elodie et de Lisa.
Mêmes cases que ../aventure/gestes.py (96 x 80, pieds rangée 76, tournés vers la droite) ; le cerf : cases de 240 x 180, 8 colonnes, tourné vers la droite.
Usage : python3 gestes_cerf.py [planche…] -> plateforme/img/aventure/ et plateforme/img/aventure/gestes/ (demande scipy)"""
import math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'aventure')]
import objets as O
import gestes as G
import choix_cerf as CC, bosquet as B, cerf as K
A, E_, L_, EPAULE = G.A, G.E_, G.L_, G.EPAULE
DEST = os.path.dirname(G.DEST)
SANG = CC.SANG


def Ex(expr=None, nue=True, blesse=0, bande=0, **q):
    """Elodie dans une case, avec un regard ; blesse = l'entaille, bande = le bras pansé, sur l'avant-bras de la main avant."""
    A.POSES_E['_g'] = dict(dict(bassin=(0, 0), pieds=((43, 0, 0), (29, 0, 0)), cheveux=(100, 20, 0), nue=nue), **q); [A._E.pop(k) for k in list(A._E) if k[0] == '_g']
    a, r = A.elodie('_g', expr); a = a.copy(); m = r['main2'] if blesse != 2 and bande != 2 else r['main']; e = r['coude'] if blesse == 2 or bande == 2 else None
    x, y = round(m[0]), round(m[1])
    dx, dy = (np.array(e) - (x, y)) if e is not None else (-9, 3.2); n = math.hypot(dx, dy) or 1
    for j in range(2, 11):
        X, Y = round(x + dx / n * j), round(y + dy / n * j)
        for k in (0, 1) if blesse else (-2, -1, 0, 1, 2) if bande else ():
            if 0 <= Y + k < a.shape[0] and a[Y + k, X, 3] and (blesse or a[Y + k, X, :3].sum() > 120): a[Y + k, X, :3] = SANG[0 if k else 2 if j % 4 == 1 else 1] if blesse else ((232, 223, 204), (190, 178, 160))[(j + k) % 4 == 0 or k == 2]
    return Image.fromarray(a).crop((28, 23, 124, 103))


def posee(nom, expr=None): return Image.fromarray(A.elodie(nom, expr)[0]).crop((28, 23, 124, 103))
def lisa(nom):
    if not (nom.startswith('vise') or nom == 'encoche'): return L_(**{'vent': 0, 'nue': False, **A.POSES_L[nom]})          # l'arc bandé garde ses pixels d'origine
    c = Image.new('RGBA', (96, 80)); c.paste(Image.fromarray(A.lisa(nom)[0]).crop((10, 10, 106, 90))); return c


GENOU = dict(bassin=(1, 12), penche=6, tete=(1, 1), pieds=((49, 0, 0), (20, 0, 55)))
def elodie_ecoute():
    """Un genou à terre, la main sur la racine : 0 se baisse, 1-2 yeux fermés, 3 relève les yeux, 4-5 se redresse et regarde sa main."""
    n = dict(EPAULE); n.pop('nue'); k = dict(n, nue=False)
    return [Ex(**k, bassin=(0, 6), penche=5, tete=(1, 1), pieds=((47, 0, 0), (22, 0, 35)), libre=(48, 42)), Ex('clos', **k, **GENOU, libre=(55, 46)), Ex('clos', **k, **GENOU, libre=(55, 46), cheveux=(104, 20, .8)), Ex('grand', **k, **{**GENOU, 'tete': (1, -1)}, libre=(55, 46)),
            Ex(**k, tete=(1, 1), penche=1, libre=(48, 34)), Ex(**k, bassin=(0, 1), tete=(1, 1), penche=1, libre=(48, 34), cheveux=(103, 20, .6))]


def elodie_froid():
    """La main approche de l'herbe et s'arrête juste au-dessus ; puis elle la ramène."""
    n = dict(EPAULE); n.pop('nue'); k = dict(n, nue=False); p = dict(pieds=((48, 0, 0), (25, 0, 20)))
    return [Ex(**k, **p, bassin=(0, 3), penche=4, libre=(50, 40)), Ex(**k, **p, bassin=(2, 8), penche=9, tete=(1, 1), libre=(57, 44)), Ex(**k, **p, bassin=(2, 8), penche=9, tete=(1, 1), libre=(57, 43), cheveux=(104, 20, .8)), Ex(**k, libre=(42, 38)), Ex(**k, bassin=(0, 1), libre=(42, 38), cheveux=(103, 20, .6))]


def elodie_court(): return [posee(f'c_court{k}') for k in range(6)]
def elodie_stop():
    """Elle manque de rentrer dans Lisa : freine, bascule, se rétablit."""
    n = dict(EPAULE); n.pop('nue'); k = dict(n, nue=False)
    return [Ex('grand', **k, bassin=(-2, 4), penche=-4, pieds=((50, 0, -18), (27, 0, 0)), libre=(52, 30), cheveux=(20, 20, 1)), Ex('grand', **k, bassin=(2, 1), penche=5, pieds=((44, 0, 0), (27, 2, 40)), libre=(53, 34), cheveux=(60, 20, 2)), Ex(**k, libre=(41, 42))]


def elodie_apres():
    """Après la magie : 0-1 la hache pend au bout du bras, 2-3 les deux mains serrent le manche."""
    s = dict(pieds=((45, 0, 0), (26, 0, 0)), nue=False)
    return [posee('c_apres0'), posee('c_apres1')] + [Ex(**s, bassin=(0, 1), tete=(1, 2), penche=1, bout=(39, 42), angle=-58, glisse=9, cheveux=(105, 18, 0)), Ex(**s, bassin=(0, 2), tete=(1, 2), penche=1, bout=(39, 42), angle=-58, glisse=9, cheveux=(108, 18, .7))]


def pot(im, x, y):
    for i, l in enumerate(('.7777.', '788887', '.7777.', '.2332.', '233443', '233443', '.2332.')):
        for j, c in enumerate(l):
            if c != '.': im.putpixel((round(x) - 3 + j, round(y) - 6 + i), {'2': (34, 64, 44, 255), '3': (76, 132, 80, 255), '4': (168, 208, 140, 255), '7': (216, 200, 172, 255), '8': (246, 238, 220, 255)}[c])
    return im
def elodie_pot(blesse=0):
    """Elle sort le petit pot, le regarde (1-2), puis le range (3) ; 4 = elle s'approche du cerf, le pot à la main."""
    b = dict(blesse=blesse); out = []
    for q, p in ((dict(bout=(32, 42), libre=(41, 41)), 0), (dict(tete=(1, 2), penche=1, bout=(43, 39), libre=(46, 37)), 1), (dict(bassin=(0, 1), tete=(1, 2), penche=1, bout=(43, 39), libre=(46, 37), cheveux=(103, 20, .6)), 1), (dict(bout=(33, 42), libre=(39, 41), tete=(0, 1)), 0), (dict(penche=3, bout=(44, 39), libre=(54, 32), pieds=((46, 0, 0), (26, 0, 0))), 2)):
        im = Ex(**b, **q); x, y = q['bout' if p == 2 else 'libre']; x += 16 + q.get('bassin', (0, 0))[0]; y += 15 + q.get('bassin', (0, 0))[1]; out.append(pot(im, x, y - 2) if p else im)
    return out
def elodie_pot_blessee(): return elodie_pot(1)


def elodie_blessee():
    """0-1 elle tient son bras entaillé ; 2-3 elle le tend à Lisa ; 4-5 il est bandé ; 6 elle ramasse sa hache ; 7-8 debout, hache à l'épaule, bras bandé."""
    t = dict(pieds=((44, 0, 0), (28, 0, 0))); h = dict(EPAULE); h.pop('nue')
    return [Ex('plisse', blesse=1, **t, tete=(1, 1), bout=(40, 40), libre=(48, 36)), Ex(None, blesse=1, **t, bassin=(0, 1), tete=(1, 1), bout=(40, 40), libre=(48, 36), cheveux=(103, 20, .6)),
            Ex(None, blesse=1, **t, bout=(31, 42), libre=(54, 36)), Ex('plisse', blesse=1, **t, bassin=(0, 1), bout=(31, 42), libre=(54, 36), cheveux=(103, 20, .6)), Ex(None, bande=1, **t, bout=(31, 42), libre=(53, 36)), Ex(None, bande=1, **t, bassin=(0, 1), bout=(31, 42), libre=(53, 36), cheveux=(103, 20, .6)),
            Ex(None, bande=1, nue=False, bassin=(1, 12), penche=9, tete=(1, 2), pieds=((49, 0, 0), (20, 0, 55)), bout=(33, 44), angle=8, glisse=6, libre=(50, 38)), Ex(None, bande=1, nue=False, **h, libre=(44, 39)), Ex(None, bande=1, nue=False, **h, bassin=(0, 1), libre=(44, 39), cheveux=(103, 20, .6))]


_g = dict(bassin=(1, 12), penche=5, pieds=((49, 0, 0), (21, 0, 55)))
def lisa_genou():
    """Elle s'accroupit devant les empreintes : 0 se baisse, 1-2 au sol, un doigt sur la trace, 3 tourne la tête vers le haut."""
    return [L_(bassin=(0, 6), penche=4, pieds=((47, 0, 0), (23, 0, 30)), arc=(50, 40), tire=(33, 42)), L_(**_g, arc=(56, 44), tire=(43, 42), sol=True), L_(**_g, arc=(57, 45), tire=(43, 42), sol=True, vent=.16, phase=1), L_(**{**_g, 'penche': 1}, arc=(50, 40), tire=(42, 42), sol=True)]


def lisa_arc():
    """0-1 l'arc baissé ; 2 encoche ; 3-6 vise, le vent dans les cheveux ; 7 s'arrête net ; 8-13 court."""
    return [lisa(n) for n in ('bas0', 'bas1', 'encoche', 'vise0', 'vise1', 'vise2', 'vise3', 'freine', *(f'court{k}' for k in range(6)))]


def bout_corde(im, x, y, a, n=11):
    for j in range(n):
        X, Y = round(x + j * math.cos(a) + math.sin(j / 2.4)), round(y + j * math.sin(a)); c = K.CORDE[3 if j % 4 < 2 else 1] + (255,)
        for i, k in ((0, c), (1, K.CORDE[0] + (255,))): 0 <= X < 96 and 0 <= Y + i < 80 and im.putpixel((X, Y + i), k)
    return im
def lisa_corde():
    """0 se baisse, 1 ramasse le bout de corde, 2-5 le fait tourner entre ses doigts."""
    p = dict(pieds=((42, 0, 0), (28, 0, 0)), arc=(48, 35), tire=(43, 37)); out = [L_(bassin=(0, 6), penche=5, pieds=((47, 0, 0), (23, 0, 30)), arc=(52, 44), tire=(33, 42)), bout_corde(L_(**_g, arc=(56, 45), tire=(42, 42), sol=True), G.MAINS_L['main'][0], 72, 0)]
    return out + [bout_corde(L_(**p, bassin=(0, i // 2), vent=.12, phase=i * .7), G.MAINS_L['main'][0], G.MAINS_L['main'][1] - 4, (.5, 1.1, 1.7, 1.1)[i]) for i in range(4)]


def lisa_bande():
    """Elle noue la bande autour du bras d'Elodie, debout, penchée dessus (3 images), puis serre le nœud."""
    out = []
    for i, (a, t) in enumerate((((55, 36), (50, 39)), ((56, 32), (49, 40)), ((54, 40), (53, 34)), ((57, 37), (47, 37)))):
        im = L_(bassin=(0, 2), penche=4, pieds=((44, 0, 0), (27, 0, 0)), arc=a, tire=t, vent=.12, phase=i); (x0, y0), (x1, y1) = G.MAINS_L['main'], G.MAINS_L['tire']; y0 += 1; y1 += 1
        for j in range(12): X, Y = round(x0 + (x1 - x0) * j / 11), round(y0 + (y1 - y0) * j / 11 + 2 * math.sin(j / 11 * math.pi)); im.putpixel((X, Y), (232, 223, 204, 255)); im.putpixel((X, Y + 1), (190, 178, 160, 255))
        out.append(im)
    return out


def hache_sol(): return [Image.fromarray(CC._hache())]
def arc_sol(): im = Image.new('RGBA', (70, 40)); A.arc(im, 35, 16, 84, None, False); return [Image.fromarray(A.fini(im))]
def corde_sol():
    t = O.T(32, 14); [t.pt(4 + j, 8 + round(2 * math.sin(j / 3.2)), O.h1('dcc084' if j % 4 < 2 else '8a6a3a')) or t.pt(4 + j, 9 + round(2 * math.sin(j / 3.2)), O.h1('4a3420')) for j in range(22)]; [t.pt(26, 6 + i, O.h1('dcc084')) for i in (0, 2, 4)]
    return [O.IMG(t)]


def souffle():
    """L'haleine d'Elodie, visible dans le froid."""
    out = []
    for i in range(6):
        t = O.T(32, 20); u = i / 5
        for k in range(3): x, y, r = 5 + 20 * u * (.5 + k * .28), 12 - 5 * u * (.6 + k * .3), 1.6 + 3.2 * u - k * .5; m = O.ell(t, x, y, max(1, r), max(1, r * .7)) & (O.alea(t.X, t.Y, 3 + i) > u * .75 - .05); t.peindre(m, O.h1('dcecf4' if k else 'f4fbff'))
        out.append(O.IMG(t))
    return out


def clous_boue():
    """Gros plan : l'empreinte dans la boue, au bord de l'herbe noire ; les trois clous en triangle se devinent un à un."""
    def f(i):
        t = O.T(100, 68); O.terre(t, 7); O.semelle(t, 44, 46, 1.9)
        for k, (x, y) in enumerate(((22, 46), (40, 38), (40, 54))):
            if i > k: t.peindre(O.ell(t, x, y, 3.4, 3), O.h1('140a0a')); t.ligne(x - 2, y + 3, x + 2, y + 3, O.TERRE[3])
        rng = np.random.default_rng(5)
        for x in range(-2, 102, 3): O.brin(t, x + int(rng.integers(-1, 2)), 15 + int(rng.integers(0, 6)) + (x > 70) * (x - 70) // 2, 14, 3 * math.sin(x / 9 + i * 1.05) + int(rng.integers(-2, 3)))
        return t
    return O.vue(f, 6)


def fissure_pas():
    """Le dernier pas de la fissure, derrière Elodie : 0-3 elle avance encore."""
    a = B.vue(B.trouee()); out = []; b0 = a.copy(); B.fendre(b0, 1., 1.)
    for v in (1., 1.05, 1.1, 1.16):
        b = a.copy(); B.fendre(b, 1., v); z = (b != b0).any(2); im = np.zeros((*z.shape, 4), np.uint8); im[z, :3] = b[z]; im[z, 3] = 255; out.append(Image.fromarray(im[146:178, 0:48]))
    return out


def cerf_planche():
    l = [(f'marche{k}', 1.) for k in range(8)] + [(n, 1.) for n in ('baisse0', 'baisse1', 'racle0', 'racle1', 'dresse', 'debout0', 'debout1', 'leve', 'couche0', 'couche1', 'front0', 'front1')]
    l += [(n, 0.) for n in ('couche0', 'couche1', 'leve', 'debout0', 'debout1')] + [(f'part{k}', 0.) for k in range(8)] + [(n, 0.) for n in ('retourne', 'retourne1', 'front0', 'front1')] + [('remonte0', 1.), ('remonte1', 1.), ('remonte0', 0.), ('remonte1', 0.), ('racle0', 0.), ('racle1', 0.), ('dresse', 0.)]
    return [Image.fromarray(K.cerf(*q)[0]).transpose(Image.FLIP_LEFT_RIGHT) for q in l]


PLANCHES = {f.__name__.replace('_', '-'): f for f in (elodie_ecoute, elodie_froid, elodie_court, elodie_stop, elodie_apres, elodie_pot, elodie_pot_blessee, elodie_blessee, lisa_genou, lisa_arc, lisa_corde, lisa_bande, hache_sol, arc_sol, corde_sol, souffle, clous_boue, fissure_pas)}
def decor(nom, px):
    Image.fromarray(px).save(f'{DEST}/{nom}.png'); c = Image.new('RGB', (4 * B.L, 4 * B.H)); [c.paste(Image.fromarray(B.vent(px, n)), (n % 4 * B.L, n // 4 * B.H)) for n in range(16)]; c.save(f'{DEST}/{nom}-animee.webp', lossless=True, quality=85, method=4); print(nom)


if __name__ == '__main__':
    for n in sys.argv[1:] or [*PLANCHES, 'cerf', 'decors']:
        if n == 'decors':
            decor('bosquet-seuil', B.seuil()); decor('trouee', B.trouee()); a = B.trouee(); B.fendre(B.vue(a), 1., 1.16); decor('trouee-fendue', a)
        elif n == 'cerf':
            l = cerf_planche(); c = Image.new('RGBA', (240 * 8, 180 * math.ceil(len(l) / 8))); [c.paste(q, (k % 8 * 240, k // 8 * 180)) for k, q in enumerate(l)]; c.save(f'{G.DEST}/cerf.png'); print('cerf', len(l))
        else: G.ecrire(n, PLANCHES[n]())
