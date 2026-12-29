"""Attitudes calmes autour du duel (chapitre 2, scènes 3 et 4) : Tobie qui lit sur la souche, Elodie et Lisa dans les fougères, les quatre au bord du feu.
Mêmes corps que ../combat, ../loup/acteurs.py et ../clem/clem.py : seules les poses sont nouvelles. Chaque fonction rend un tableau RGBA et l'endroit du sol (x du corps, y des pieds).
Usage : python3 assis.py planche.png"""
import os, sys
import numpy as np
from PIL import Image
import blesse as B, valide as V
sys.path[:0] = [os.path.join(V.ICI, '..', 'loup'), os.path.join(V.ICI, '..', 'clem')]
import acteurs as AC, clem as K
T, M, C = V.T, V.M, V.C
from PIL import ImageDraw
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

# ---------- le livre ----------
COUV, OR, PAGE, OMB, NOIR, FIL = (hx(c) for c in ('7a342e', 'ecbc60', 'f4e6c8', 'c8ac8c', '1e0e1a', 'd62830'))
def livre(im, x, y, page=0., ferme=False):
    """Livre tenu devant soi, vu de trois quarts : ouvert, page de 0 à 1 = la feuille qui se tourne ; ou fermé, avec le fil rouge qui dépasse."""
    p = im.load(); pt = lambda i, j, c: p.__setitem__((round(x) + i, round(y) + j), c) if 0 <= round(x) + i < im.width and 0 <= round(y) + j < im.height else None
    if ferme:
        for j, l in enumerate(('.kkkkkkkk.', 'kccccccccko', 'kcoccccocko', 'kccccccccko', 'kwwwwwwwwkr', '.kkkkkkkk.r')):
            for i, ch in enumerate(l):
                if ch != '.': pt(i - 5, j - 3, {'k': NOIR, 'c': COUV, 'o': OR if i < 9 else FIL, 'w': PAGE, 'r': FIL}[ch])
        return
    for j, l in enumerate(('k.........k', 'kwk.....kwk', 'kwwwkkkwwwk', 'kwswwkwwswk', 'cwwswkwswwc', 'ccwwwkwwwcc', '.cccwkwccc.', '...ccccc...')):
        for i, ch in enumerate(l):
            if ch != '.': pt(i - 5, j - 5, {'k': NOIR, 'c': COUV, 'w': PAGE, 's': OMB}[ch])
    if 0 < page < 1:                                          # la feuille passe d'un côté à l'autre
        u = 1 - 2 * page; h = round(5 * (1 - u * u) ** .5)
        for k in range(6): pt(round(u * k * .9), -1 - round(k * h / 6), PAGE); pt(round(u * k * .9), -round(k * h / 6), OMB)


# ---------- Tobie sur la souche ----------
_as = dict(bassin=(0, 7), pieds=((45, 0, 0), (39, 0, 0)), arme=False, vent=(101, 24, 0, 1), pan=5)
T.POSES.update({
    'lit0': dict(_as, tete=(1, 2), penche=2, garde=(47, 29), libre=(43, 30), mains=(('paume', -40), ('paume', -40))), 'lit1': dict(_as, tete=(1, 2), penche=2, garde=(47, 28), libre=(43, 29), mains=(('paume', -40), ('paume', -40)), vent=(103, 24, 1.2, 1)),
    'tourne0': dict(_as, tete=(1, 2), penche=2, garde=(51, 26), libre=(43, 30), mains=(('paume', -60), ('paume', -40))), 'tourne1': dict(_as, tete=(1, 2), penche=2, garde=(46, 25), libre=(43, 30), mains=(('paume', -90), ('paume', -40))),
    'leve_yeux0': dict(_as, penche=0, garde=(47, 31), libre=(43, 31), mains=(('paume', -40), ('paume', -40))), 'leve_yeux1': dict(_as, penche=0, garde=(47, 30), libre=(43, 30), mains=(('paume', -40), ('paume', -40)), vent=(103, 24, 1.2, 1)),
    'ferme0': dict(_as, penche=0, garde=(46, 31), libre=(42, 32), mains=(('paume', -20), ('paume', -20))), 'ferme1': dict(_as, penche=0, garde=(46, 30), libre=(42, 31), mains=(('paume', -20), ('paume', -20)), vent=(103, 24, 1.2, 1)),
})
_TA = {}
def tobie(nom, page=0., expr=None, epee=True):
    """Tourné vers la gauche. Assis : hanches sur la souche, l'épée en travers des genoux, le livre dans les mains."""
    k = nom, round(page, 2), expr, epee
    if k not in _TA:
        q = T.POSES[nom]; im = T.pose(**q, yeux=expr); by, bx = T.OY + q['bassin'][1], T.OX + q['bassin'][0]
        if epee:
            for i, j, c in T.lame(4):
                x, y = 31 + bx + i, 36 + by + j - 2
                if 0 <= x < im.width and 0 <= y < im.height: im.putpixel((x, y), c)
        g = q['garde'] if not nom.startswith('tourne') else (47, 29); livre(im, g[0] + bx + 1, g[1] + by - 3, page, nom.startswith('ferme')); q2 = im.load()
        for (x, y), c in T.MAINS.items():                     # les pouces repassent sur la couverture
            if nom.startswith('tourne') or y > g[1] + by - 1:
                if 0 <= x < im.width and 0 <= y < im.height: q2[x, y] = c
        _TA[k] = np.array(T.gauche(im))
    return _TA[k]


# ---------- Elodie ----------
_deb = dict(pieds=((42, 0, 0), (29, 0, 0)))
M.POSES.update({
    'guette0': dict(bassin=(-2, 15), penche=9, tete=(1, 1), pieds=((44, 0, 0), (14, 0, 60)), bout=(46, 45), libre=(52, 43), angle=0, cheveux=(118, 22, 0)), 'guette1': dict(bassin=(-2, 16), penche=9, tete=(1, 1), pieds=((44, 0, 0), (14, 0, 60)), bout=(46, 45), libre=(52, 43), angle=0, cheveux=(115, 22, .8)),
    'vides0': dict(_deb, bout=(45, 38), libre=(52, 36), angle=0, cheveux=(118, 20, 0)), 'vides1': dict(_deb, bassin=(0, 1), bout=(45, 37), libre=(52, 35), angle=0, cheveux=(115, 20, .8)),
    'avance0': dict(bassin=(0, 1), penche=2, pieds=((44, 0, 0), (27, 0, 0)), bout=(43, 33), angle=-70, glisse=9, cheveux=(112, 24, 0)), 'avance1': dict(bassin=(0, 2), penche=2, pieds=((44, 0, 0), (27, 0, 0)), bout=(43, 33), angle=-68, glisse=9, cheveux=(108, 24, .8)),
    'feu0': dict(bassin=(-3, 17), penche=1, tete=(1, 1), pieds=((47, 0, 0), (41, 0, 0)), bout=(45, 37), libre=(49, 35), angle=0, cheveux=(112, 18, 0)), 'feu1': dict(bassin=(-3, 17), penche=2, tete=(1, 1), pieds=((47, 0, 0), (41, 0, 0)), bout=(45, 37), libre=(49, 35), angle=0, cheveux=(109, 18, .8)),
    'soin0': dict(bassin=(-3, 17), penche=1, tete=(1, 1), pieds=((47, 0, 0), (41, 0, 0)), bout=(43, 37), libre=(55, 34), angle=0, cheveux=(112, 18, 0)), 'soin1': dict(bassin=(-3, 17), penche=2, tete=(1, 1), pieds=((47, 0, 0), (41, 0, 0)), bout=(43, 37), libre=(55, 34), angle=0, cheveux=(109, 18, .8))})
SANS = {'guette0', 'guette1', 'vides0', 'vides1', 'feu0', 'feu1', 'soin0', 'soin1'}; B.NUES |= SANS
_EA = {}
def elodie(nom, expr=None, bande=None):
    """bande = None : bras sain ; sinon 0 à 3, comme dans blesse.py."""
    k = nom, expr, bande
    if k not in _EA:
        if bande is not None: a0 = V.D.au_couchant; V.D.au_couchant = lambda i, c: i.copy(); B._PE.clear(); a = B.elodie(nom, 0, expr, bande)[0]; V.D.au_couchant = a0; B._PE.clear()
        else:
            h = M.hache
            if nom in SANS: M.hache = lambda a, v=0: []
            a = np.array(M.pose(**M.POSES[nom], expr=expr)[0]); M.hache = h
        _EA[k] = a
    return _EA[k]


# ---------- Lisa ----------
AC.POSES_L.update({
    'guette0': dict(bassin=(-2, 14), penche=8, pieds=((44, 0, 0), (16, 0, 60)), arc=(52, 40), tire=(43, 42), nue=True, vent=.1, phase=0, sol=True), 'guette1': dict(bassin=(-2, 15), penche=8, pieds=((44, 0, 0), (16, 0, 60)), arc=(52, 40), tire=(43, 42), nue=True, vent=.1, phase=.8, sol=True),
    'feu0': dict(bassin=(-3, 15), penche=1, pieds=((47, 0, 0), (41, 0, 0)), arc=(48, 38), tire=(45, 38), nue=True, vent=.1, phase=0, sol=True), 'feu1': dict(bassin=(-3, 15), penche=2, pieds=((47, 0, 0), (41, 0, 0)), arc=(48, 38), tire=(45, 38), nue=True, vent=.1, phase=.8, sol=True),
    'main0': dict(bassin=(0, 0), penche=1, pieds=((43, 0, 0), (28, 0, 0)), arc=(52, 34), tire=(50, 36), nue=True, vent=.1, phase=0), 'main1': dict(bassin=(0, 1), penche=1, pieds=((43, 0, 0), (28, 0, 0)), arc=(52, 34), tire=(50, 36), nue=True, vent=.1, phase=.8)})
def propre(a, mini=26):
    """Enlève les pixels isolés, restes de l'arc du sprite."""
    from scipy.ndimage import label
    n, k = label(a[..., 3] > 0, np.ones((3, 3))); a = a.copy()
    for i in range(1, k + 1):
        if (n == i).sum() < mini: a[n == i] = 0
    return a
lisa = lambda nom: propre(AC.lisa(nom)[0])


# ---------- gestes de Tobie : poser le livre, se lever, marcher, ranger l'épée ----------
_mar = dict(garde=(44, 37), angle=42, libre=(23, 36), pan=1)
T.POSES.update({
    'pose_livre0': dict(bassin=(1, 7), pieds=((45, 0, 0), (39, 0, 0)), arme=False, vent=(101, 24, 1, 1), pan=5, tete=(-1, 1), penche=-1, garde=(45, 33), libre=(20, 33), mains=(('paume', -20), ('appui', 160))),
    'debout0': dict(bassin=(2, 4), penche=3, pieds=((44, 0, 0), (33, 0, 0)), garde=(45, 35), angle=38, libre=(24, 36), vent=(108, 26, 1, 2), pan=2), 'debout1': dict(_mar, pieds=((41, 0, 0), (28, 0, 0)), vent=(102, 26, 1.6, 1.5)), 'debout2': dict(_mar, bassin=(0, 1), pieds=((41, 0, 0), (28, 0, 0)), vent=(104, 26, 2.8, 1.5)),
    **{f'pas{k}': dict(_mar, bassin=(0, (1, 0, 1, 0)[k % 4]), pieds=[((44, 0, -10), (22, 0, 25)), ((37, 0, 0), (29, 4, 25)), ((24, 0, 25), (43, 0, -10)), ((31, 4, 25), (36, 0, 0))][k], vent=(112 + 3 * (k % 2), 26, k * 1.4, 2)) for k in range(4)},
    'ramasse': dict(bassin=(3, 12), penche=6, tete=(1, 2), pieds=((47, 0, 0), (21, 0, 35)), garde=(50, 38), angle=60, libre=(30, 38), vent=(120, 24, 1, 1), pan=2),
    'range': dict(bassin=(0, 1), tete=(0, 1), pieds=((41, 0, 0), (28, 0, 0)), garde=(38, 28), angle=150, libre=(30, 33), vent=(103, 26, 1, 1.5), pan=1),
    'nu0': dict(pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(43, 38), libre=(24, 37), vent=(101, 26, 0, 1.5), pan=1), 'nu1': dict(bassin=(0, 1), pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(43, 38), libre=(24, 37), vent=(103, 26, 1.4, 1.5), pan=1),
    'lit_debout0': dict(pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(46, 28), libre=(42, 30), mains=(('paume', -40), ('paume', -40)), tete=(1, 1), penche=1, vent=(101, 26, 0, 1.5), pan=1), 'lit_debout1': dict(bassin=(0, 1), pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(46, 27), libre=(42, 29), mains=(('paume', -40), ('paume', -40)), tete=(1, 1), penche=1, vent=(103, 26, 1.4, 1.5), pan=1)})
_TD = {}
def debout(nom, expr=None, fourreau=False, tenu=None):
    """Tobie debout, tourné vers la gauche. fourreau : l'épée rangée à la ceinture ; tenu = 'livre' ou 'ferme'."""
    k = nom, expr, fourreau, tenu
    if k not in _TD:
        q = T.POSES[nom]; im = T.pose(**q, yeux=expr); by, bx = T.OY + q.get('bassin', (0, 0))[1], T.OX + q.get('bassin', (0, 0))[0]; p = im.load()
        if fourreau:                                          # garde et pommeau devant la hanche, le fourreau part vers l'arrière
            for i in range(24):
                x, y = 34 + bx - i, 37 + by + round(i * .55)
                for j, c in ((-1, '6a4630'), (0, '3c2018'), (1, '1c0c0c')): p[x, y + j] = hx('c89a40' if i in (1, 22) and j < 1 else c)
            for i, j, c in ((1, -3, '36405a'), (1, -2, '8f9dbb'), (1, -1, 'dfe6f2'), (1, 0, '8f9dbb'), (1, 1, '49526e'), (2, -1, '6a3a24'), (3, -2, '6a3a24'), (4, -2, '38160e'), (5, -3, '6a3a24'), (6, -3, '8f9dbb'), (2, 0, '38160e'), (3, -1, '38160e'), (5, -2, '38160e'), (6, -4, '8f9dbb')): p[35 + bx + i, 37 + by + j] = hx(c)
        if tenu:
            g = q['garde']; livre(im, g[0] + bx + 1, g[1] + by - 3, 0, tenu == 'ferme')
            for (x, y), c in T.MAINS.items():
                if y > g[1] + by - 1: p[x, y] = c
        _TD[k] = np.array(T.gauche(im))
    return _TD[k]
M.POSES.update({'ramasse': dict(bassin=(1, 13), penche=8, tete=(1, 2), pieds=((46, 0, 0), (24, 0, 35)), bout=(46, 45), angle=8, glisse=9, cheveux=(125, 15, 1)), 'souleve': dict(bassin=(0, 5), penche=3, pieds=((46, 0, 0), (25, 0, 5)), bout=(43, 40), angle=-20, glisse=9, cheveux=(115, 22, 1.5))})


if __name__ == '__main__':
    k_ = lambda nom: np.array(K.clem(0, nom))
    l = [tobie('lit0'), tobie('pose_livre0'), debout('debout0'), debout('debout1'), *[debout(f'pas{k}') for k in range(4)], debout('ramasse'), debout('range'), debout('nu0', None, True), debout('lit_debout0', None, True, 'livre'), *[elodie(n) for n in ('feu0', 'ramasse', 'souleve', 'vides0')], elodie('soin0', None, 2), *[lisa(n) for n in ('guette0', 'feu0', 'main0')], k_('assis0'), k_('trie0'), k_('trie1'), k_('soigne0'), k_('mains0')]
    n = 5; c = Image.new('RGB', (112 * n, 100 * -(-len(l) // n)), (74, 110, 84))
    for k, a in enumerate(l): m = a[..., 3].any(0).nonzero()[0]; b = a[..., 3].any(1).nonzero()[0]; i = Image.fromarray(a[b[0]:b[-1] + 1, m[0]:m[-1] + 1]); c.paste(i, (k % n * 112 + 10, k // n * 100 + 94 - i.height), i)
    c.resize((c.width * 3, c.height * 3), 0).save(sys.argv[1])
