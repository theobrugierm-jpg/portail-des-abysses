"""Acteurs de « L'entraînement » : Samson (../sacrifice/troupe.py) à gauche, Tobie (../combat/tobie_combat.py) à droite, tourné vers la gauche.
Mêmes sprites validés que partout ; seules quelques attitudes de Tobie sont nouvelles : il lit sur le banc, salue, embrase sa lame, plonge sous la garde, prend la main tendue.
Chaque fonction rend (tableau RGBA, repères comptés depuis le milieu du corps et la ligne des pieds, dans le sens de l'écran).
Usage : python3 acteurs_cour.py planche.png"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', d) for d in ('sacrifice', 'loup', 'samson', 'combat', 'village')]
import tobie_combat as T, troupe as R, scene as C, crepuscule as N
V = R.V
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
P = T.POSES
_banc = dict(bassin=(0, 7), pieds=((46, 0, 0), (39, 0, 0)), arme=False, vent=(101, 24, 0, 1), pan=5)
_mar = dict(garde=(44, 37), angle=42, libre=(23, 36), pan=1)
P.update({
    # sur le banc, le livre ouvert ; il lit, tourne la page, referme, pose le livre à côté de lui
    'lit0': dict(_banc, tete=(1, 2), penche=2, garde=(47, 29), libre=(43, 30), mains=(('paume', -40), ('paume', -40))), 'lit1': dict(_banc, tete=(1, 2), penche=2, garde=(47, 28), libre=(43, 29), mains=(('paume', -40), ('paume', -40)), vent=(103, 24, 1.2, 1)),
    'tourne0': dict(_banc, tete=(1, 2), penche=2, garde=(51, 26), libre=(43, 30), mains=(('paume', -60), ('paume', -40))), 'tourne1': dict(_banc, tete=(1, 2), penche=2, garde=(46, 25), libre=(43, 30), mains=(('paume', -90), ('paume', -40))),
    'ferme0': dict(_banc, penche=0, garde=(46, 31), libre=(42, 32), mains=(('paume', -20), ('paume', -20))), 'ferme1': dict(_banc, tete=(0, 1), penche=0, garde=(46, 30), libre=(42, 31), mains=(('paume', -20), ('paume', -20)), vent=(103, 24, 1.2, 1)),
    'depose': dict(_banc, bassin=(1, 7), tete=(-1, 1), penche=-2, garde=(43, 34), libre=(17, 38), mains=(('paume', -20), ('appui', 160))),
    'leve0': dict(bassin=(2, 4), penche=5, tete=(1, 1), pieds=((44, 0, 0), (33, 0, 0)), garde=(45, 35), angle=38, libre=(24, 36), vent=(108, 26, 1, 2), pan=2), 'leve1': dict(_mar, pieds=((41, 0, 0), (28, 0, 0)), vent=(102, 26, 1.6, 1.5)),
    **{f'marche{k}': dict(_mar, bassin=(0, (1, 0, 1, 0)[k]), pieds=[((44, 0, -10), (22, 0, 25)), ((37, 0, 0), (29, 4, 25)), ((24, 0, 25), (43, 0, -10)), ((31, 4, 25), (36, 0, 0))][k], vent=(112 + 3 * (k % 2), 26, k * 1.4, 2)) for k in range(4)},
    # le salut : lame droite devant le visage, puis abaissée
    'salut0': dict(bassin=(0, 0), pieds=((38, 0, 0), (28, 0, 0)), garde=(43, 27), angle=-90, vent=(99, 27, 0, 1.4), pan=1), 'salut1': dict(bassin=(0, 1), tete=(1, 1), penche=1, pieds=((38, 0, 0), (28, 0, 0)), garde=(43, 28), angle=-90, vent=(101, 27, 1.4, 1.4), pan=1),
    # il respire, puis la lame s'embrase
    'calme0': dict(bassin=(0, 3), penche=0, tete=(0, 1), pieds=((42, 0, 0), (21, 0, 0)), garde=(43, 31), angle=-86, vent=(101, 26, 0, 1.5)), 'calme1': dict(bassin=(0, 5), penche=1, tete=(0, 2), pieds=((42, 0, 0), (21, 0, 0)), garde=(43, 31), angle=-86, vent=(104, 26, 1.6, 1.5)),
    'ardent0': dict(bassin=(0, 4), penche=2, pieds=((44, 0, 0), (18, 0, 0)), garde=(43, 29), angle=-48, vent=(135, 29, 0, 3), pan=-1), 'ardent1': dict(bassin=(0, 5), penche=2, pieds=((44, 0, 0), (18, 0, 0)), garde=(43, 29), angle=-52, vent=(146, 30, 1.6, 3), pan=-1), 'ardent2': dict(bassin=(-1, 5), penche=3, tete=(0, 1), pieds=((44, 0, 0), (18, 0, 0)), garde=(42, 29), angle=-55, vent=(152, 30, 3.2, 3), pan=-2),
    # la feinte : même départ que la première attaque, mais il plonge sous la garde et remonte
    'plonge0': dict(bassin=(3, 12), penche=9, tete=(1, 1), pieds=((52, 0, -10), (13, 0, 55)), garde=(30, 33), angle=158, vent=(178, 29, 2, 3), pan=-4), 'plonge1': dict(bassin=(5, 17), penche=9, tete=(1, 1), pieds=((55, 0, -14), (12, 0, 70)), garde=(31, 32), angle=150, vent=(188, 29, 3.5, 3), pan=-4),
    'fauche': dict(bassin=(6, 7), penche=5, pieds=((53, 0, 0), (17, 0, 40)), garde=(52, 20), angle=-34, vent=(150, 30, 1, 3), pan=-3), 'fauche1': dict(bassin=(6, 2), penche=0, tete=(0, -1), pieds=((50, 0, 0), (22, 0, 35)), garde=(43, 6), angle=-98, vent=(110, 29, 3, 3), pan=-2),
    # l'essoufflement, la main tendue
    'souffle0': dict(bassin=(-1, 7), penche=5, tete=(1, 1), pieds=((43, 0, 0), (17, 0, 10)), garde=(46, 36), angle=28, vent=(103, 25, 0, 1.4)), 'souffle1': dict(bassin=(-1, 9), penche=6, tete=(1, 2), pieds=((43, 0, 0), (17, 0, 10)), garde=(46, 35), angle=24, vent=(105, 25, 1.5, 1.4)),
    'regarde0': dict(bassin=(-1, 14), penche=1, tete=(0, 0), pieds=((43, 0, 0), (15, 0, 55)), garde=(42, 34), arme=False, libre=(24, 43), vent=(100, 24, 2, 1), mains=(('appui', 20), ('appui', 10))), 'regarde1': dict(bassin=(-1, 13), penche=1, tete=(0, 0), pieds=((43, 0, 0), (15, 0, 55)), garde=(42, 34), arme=False, libre=(24, 44), vent=(102, 24, 3.5, 1), mains=(('appui', 20), ('appui', 10))),
    'saisit': dict(bassin=(-1, 13), penche=3, tete=(0, 0), pieds=((43, 0, 0), (15, 0, 55)), garde=(51, 18), arme=False, libre=(25, 43), vent=(100, 24, 3, 1), mains=(('ouverte', -20), ('appui', 10))),
    'tire': dict(bassin=(3, 7), penche=6, tete=(0, 0), pieds=((44, 0, 0), (19, 0, 35)), garde=(50, 17), arme=False, libre=(23, 35), vent=(120, 26, 1, 2), mains=(('ouverte', -10), 'ouverte')),
    'debout0': dict(pieds=((40, 0, 0), (28, 0, 0)), arme=False, garde=(43, 38), libre=(24, 37), vent=(101, 26, 0, 1.5), pan=1), 'debout1': dict(bassin=(0, 1), pieds=((40, 0, 0), (28, 0, 0)), arme=False, garde=(43, 38), libre=(24, 37), vent=(103, 26, 1.4, 1.5), pan=1),
    'nuque': dict(pieds=((40, 0, 0), (28, 0, 0)), arme=False, garde=(43, 38), libre=(19, 12), vent=(102, 26, 1, 1.5), pan=1, mains=('ouverte', ('ouverte', -60)), coudes=(None, -1)),
})
R.POSES_S.update({'attend0': R.P(bassin=(0, -2), garde=(56, 42), angle=80, libre=(26, 46), vent=(96, 34, 1, 1.4)), 'attend1': R.P(bassin=(0, -1), tete=(0, 0), garde=(56, 41), angle=80, libre=(26, 46), vent=(99, 34, 2.5, 1.4)),
                  'patiente': R.P(bassin=(-1, -2), penche=-2, tete=(-1, -1), garde=(56, 42), angle=80, libre=(26, 46), vent=(94, 34, 3.4, 1.4)),
                  'saisie': R.P(bassin=(3, 2), penche=6, tete=(2, 2), av=(52, 0, 0), ar=(26, 0, 12), garde=(30, 46), angle=124, libre=(64, 41), vent=(92, 34, 2, 2)), 'hisse': R.P(bassin=(-2, 2), penche=0, tete=(1, 1), av=(50, 0, 0), ar=(24, 0, 0), garde=(30, 46), angle=122, libre=(58, 34), vent=(100, 34, 3, 2)),
                  'epaule0': R.P(bassin=(0, -1), penche=0, garde=(28, 45), angle=120, libre=(48, 44), vent=(99, 34, 1, 1.8)), 'epaule1': R.P(bassin=(0, 0), penche=0, garde=(28, 45), angle=119, libre=(48, 44), vent=(103, 34, 2.6, 1.8)), 'epaule_oui': R.P(bassin=(0, 0), penche=2, tete=(2, 3), garde=(28, 45), angle=120, libre=(48, 44), vent=(101, 34, 1.8, 1.8)),
                  **{f'va{k}': dict(R.POSES_S[f'pas{k}'], garde=(28, 44), angle=122, libre=((52, 40), (47, 44), (42, 44), (47, 44))[k]) for k in range(4)}})

COUV, OR, PAGE, OMB, NOIR, FIL = (hx(c) for c in ('7a342e', 'ecbc60', 'f4e6c8', 'c8ac8c', '1e0e1a', 'd62830'))
FERME = ('.kkkkkkkk.', 'kccccccccko', 'kcoccccocko', 'kccccccccko', 'kwwwwwwwwkr', '.kkkkkkkk.r'); OUVERT = ('k.........k', 'kwk.....kwk', 'kwwwkkkwwwk', 'kwswwkwwswk', 'cwwswkswwwc', 'ccwwwkwwwcc', '.cccwkwccc.', '...ccccc...')
def livre(pt, x, y, page=0., ferme=False):
    """Le livre au fil rouge. pt(x, y, couleur) pose un pixel ; page de 0 à 1 : la feuille qui se tourne."""
    for j, l in enumerate(FERME if ferme else OUVERT):
        for i, ch in enumerate(l):
            if ch != '.': pt(x + i - 5, y + j - (3 if ferme else 5), {'k': NOIR, 'c': COUV, 'o': OR if i < 9 else FIL, 'w': PAGE, 's': OMB, 'r': FIL}[ch])
    if not ferme and 0 < page < 1:
        u = 1 - 2 * page; h = round(6 * (1 - u * u) ** .5)
        for k in range(6): pt(x + round(u * k * .9), y - 1 - round(k * h / 6), PAGE); pt(x + round(u * k * .9), y - round(k * h / 6), OMB)


_T = {}
def tobie(nom, yeux=None, page=0.):
    """nom : une pose, ou (départ, arrivée, avancement)."""
    k = nom, yeux, round(page, 1)
    if k not in _T:
        V.N = 184
        if isinstance(nom, str): q = dict(P[nom])
        else:
            a, b, u = nom; d = dict(bassin=(0, 0), penche=0, tete=(0, 0), pieds=((38, 0, 0), (24, 0, 0)), garde=(47, 36), angle=-35, vent=(100, 26, 0, 1.5), pan=0, roule=0); a, b = dict(d, **P[a]), dict(d, **P[b]); q = {c: a.get(c) for c in b}
            q = R.fondre(q, b, u, ('angle',)); q['bassin'], q['tete'] = (tuple(round(v) for v in q[c]) for c in ('bassin', 'tete')); q['garde'] = tuple(q['garde'])
        im = T.pose(**q, yeux=yeux); b = q.get('bassin', (0, 0)); bx, by = T.OX + b[0], T.OY + b[1]; g = q.get('garde', (47, 36)); n = nom if isinstance(nom, str) else nom[1]
        if n[:3] in ('lit', 'tou', 'fer') and isinstance(nom, str) and nom not in ('tour1', 'tour2'):
            p = im.load(); gl = (47, 29) if n.startswith('tourne') else g; livre(lambda x, y, c: p.__setitem__((round(x), round(y)), c), gl[0] + bx + 1, gl[1] + by - 3, page, n.startswith('ferme'))
            for (x, y), c in T.MAINS.items():
                if n.startswith('tourne') or y > gl[1] + by - 1: p[x, y] = c
        an = math.radians(q.get('angle', -35)); gx, gy = g[0] + bx - T.CENTRE, g[1] + by - T.SOL
        rep = dict(garde=(-gx, gy), dir=(-math.cos(an), math.sin(an)), long=25, tete=(-(30 + bx + q.get('tete', (0, 0))[0] + round(q.get('penche', 0) * 1.7) - T.CENTRE), 9 + by + q.get('tete', (0, 0))[1] - T.SOL), arme=q.get('arme', True)); _T[k] = np.array(T.gauche(im)), rep
    return _T[k]
_S = {}
def samson(nom, vif=0, yeux=None, blesse=False, feu=0):
    k = nom, vif, yeux, blesse, feu
    if k not in _S:
        V.N = R.E.L; a, r = R.samson(nom, vif, yeux, blesse, feu); an = math.radians(r['angle']); r = dict(garde=(r['garde'][0] - R.SX, r['garde'][1] - R.SSOL), dir=(math.cos(an), math.sin(an)), long=33, tete=(r['tete'][0] - R.SX, r['tete'][1] - R.SSOL), arme=True); _S[k] = a, r
    return _S[k]
COIN_T, COIN_S = (T.L - 1 - T.CENTRE, T.SOL), (R.SX, R.SSOL)       # à retrancher de la place du corps pour poser l'image


def pointe(rep, k): return rep['garde'][0] + k * rep['dir'][0], rep['garde'][1] + k * rep['dir'][1]


def croiser(ps, pt, ks=17, kt=18):
    """Écart entre les deux corps pour que les lames se touchent vraiment, au plus près de ks px (Samson) et kt px (Tobie) de la garde. Rend (écart, point de contact depuis Samson, ks, kt)."""
    s, t = samson(ps)[1], tobie(pt)[1]; a, b = np.mgrid[5:32:.5, 5:25:.5]; ux, uy = pointe(s, a); vx, vy = pointe(t, b); c = np.abs(a - ks) + np.abs(b - kt) + 1e6 * (np.abs(uy - vy) >= .8); i = np.unravel_index(c.argmin(), c.shape)
    assert c[i] < 1e6, (ps, pt); return round(float((ux - vx)[i])), (float(ux[i]), float(uy[i])), float(a[i]), float(b[i])


def planche(chemin):
    l = [tobie(n)[0] for n in ('lit0', 'tourne0', 'ferme0', 'depose', 'leve0', 'marche0', 'salut1', 'calme1', 'ardent1', 'plonge0', 'plonge1', 'fauche', 'fauche1', 'souffle1', 'regarde0', 'saisit', 'tire', 'nuque', 'debout0')] + [samson(n)[0] for n in ('attend0', 'patiente', 'salut1', 'main', 'saisie', 'hisse', 'epaule0', 'va0', 'esquive', 'joue')]
    paires = (('toit', 'frappe'), ('pare1', 'taille'), ('d2', 'frappe_bas'), ('pare1', 'croise'), ('taille0', 'pare2'), ('d1', 'frappe'), ('verrou0', 'croise2'), ('estoc1', 'bloque'), ('choc', 'bloque'))
    n = 6; c = Image.new('RGB', (150 * n, 100 * -(-(len(l) + len(paires)) // n)), (112, 84, 96)); d = ImageDraw.Draw(c)
    for k, a in enumerate(l): m = a[..., 3].any(0).nonzero()[0]; b = a[..., 3].any(1).nonzero()[0]; i = Image.fromarray(a[b[0]:b[-1] + 1, m[0]:m[-1] + 1]); c.paste(i, (k % n * 150 + 25, k // n * 100 + 96 - i.height), i)
    for k, (s, t) in enumerate(paires, len(l)):
        x, y = k % n * 150 + 45, k // n * 100 + 94
        try: e, p, ks, kt = croiser(s, t)
        except AssertionError: d.text((x, y - 50), s + t); continue
        for a, X, (cx, cy) in ((samson(s)[0], x, COIN_S), (tobie(t)[0], x + e, COIN_T)): i = Image.fromarray(a); c.paste(i, (round(X - cx), y - cy), i)
        d.point((x + p[0], y + p[1]), (0, 255, 0)); d.text((x - 40, y - 92), f'{s}/{t} {e} {ks:.0f} {kt:.0f}')
    c.resize((c.width * 2, c.height * 2), 0).save(chemin)


if __name__ == '__main__': planche(sys.argv[1])
