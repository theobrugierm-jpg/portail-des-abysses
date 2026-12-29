"""Gestes de l'aventure : pendant qu'on lit une réplique, les personnages font ce que le texte raconte (demande de Théo, 27/12/2026).
Une planche par geste : cases de 96 x 80, pieds sur la rangée 76, milieu du corps à la colonne 48, tout le monde tourné vers la droite (le jeu retourne l'image).
Les gestes sont mis en scène dans plateforme/aventures/gestes.js. Visages et tenues : pixels des sprites validés ; seuls bras, jambes et objets sont redessinés.
Usage : python3 outils/aventure/gestes.py [planche…] -> plateforme/img/aventure/gestes/<planche>.png (demande scipy)"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); DEST = f'{RACINE}/plateforme/img/aventure/gestes'
for d in ('mere-elodie', 'pere-elodie', 'villageois', 'combat', 'loup'): sys.path.insert(0, os.path.join(ICI, '..', d))
import mere_elodie as ME, affute as AF, villageois as VI, choix_loup as CL
A, EC = CL.A, CL.A.EC
hx = ME.hx; LC, HC = 96, 80
A.TETE_L = {k: c for k, c in A.TETE_L.items() if k[0] < 47}      # sans la feuille de l'arc, dessinée avec lui


def case(im, dx=0, dy=0):
    """Sprite 64 x 64 (pieds en 62) -> case."""
    c = Image.new('RGBA', (LC, HC)); c.paste(im, (16 + dx, 14 + dy)); return c


# ---------------- Elodie et Lisa, articulées ----------------
def E_(nue=True, **q):
    A.POSES_E['_g'] = dict(dict(bassin=(0, 0), pieds=((43, 0, 0), (29, 0, 0)), cheveux=(100, 20, 0), nue=nue), **q); A._E.clear()
    return Image.fromarray(A.elodie('_g')[0]).crop((28, 23, 124, 103))


def marche_e(k, **q): return E_(**{**A.POSES_E[f'marche{k}'], **q})


MAINS_L = {}
def L_(**q):
    A.POSES_L['_g'] = dict(dict(pieds=((42, 0, 0), (28, 0, 0)), arc=(47, 42), incl=0, tire=(27, 43), vent=.1, nue=True, naturel=11.8), **q); A._L.clear()
    a, r = A.lisa('_g'); MAINS_L.update({k: (round(v[0]) - 10, round(v[1]) - 10) for k, v in r.items()})          # où sont vraiment ses mains dans la case
    c = Image.new('RGBA', (LC, HC)); c.paste(Image.fromarray(a).crop((10, 10, 106, 90))); return c


def marche_l(k, p=None):
    a, b, c = A._cycle(k) if p is None else (*p['pieds'], p['bassin']); s = math.sin(k * math.pi / 4)
    return L_(bassin=c, pieds=(a, b), arc=(48, 40), incl=24, tire=(28 - 3 * s, 42), vent=.4, phase=k * .8, nue=False)


EPAULE = dict(nue=False, bout=(44, 36), angle=-150, glisse=6, devant=False)          # la hache sur l'épaule
# Marche en 16 images (veille du 29/12/2026, GUIDE-COMBAT.md, partie 17). Le pied posé recule de 17 pixels, toujours du même pas : un cycle avance de FOULEE pixels,
# et le jeu choisit l'image d'après la distance parcourue (`FOULEES` dans gestes.js). Images 0 à 7 = les huit d'avant ; 8 à 15 = celles qui tombent entre deux.
FOULEE = 34; SEIZE = [k / 2 for k in range(0, 16, 2)] + [k / 2 for k in range(1, 16, 2)]
VOL = ((4, 26, 1, 38), (4.5, 26, 3, 42), (5, 28, 5, 40), (5.5, 31, 6, 26), (6, 35, 5, 10), (6.5, 39, 4, 0), (7, 41, 3, -8), (7.5, 43, 1, -11))


def pied(k):
    """Le pied au temps k (0 à 8) : posé et régulier jusqu'à 4, puis en l'air."""
    k %= 8
    if k < 4: return round(43 - FOULEE / 8 * k), 0, round(float(np.interp(k, (0, .5, 2, 3, 3.5), (-12, -4, 0, 12, 24))))
    return next(v[1:] for v in VOL if v[0] == k)


def pas16(k): return dict(bassin=(0, 1 if k % 4 < 1.5 else 0), pieds=(pied(k), pied(k + 4)))
def marche16(k, **q):
    s = math.sin(k * math.pi / 4); return E_(**{**dict(pas16(k), bout=(44, 36), angle=-150, glisse=6, libre=(40 + round(4 * s), 43), cheveux=(112 + 8 * s, 22, k * .8), devant=False), **q})


def elodie_marche(): return [marche16(k, nue=False) for k in SEIZE]
def elodie_marche_nue(): return [marche16(k, bout=(28 - round(3 * math.sin(k * math.pi / 4)), 43)) for k in SEIZE]


def elodie_bottes():
    """Elle marche en chaussettes, ses bottes à la main."""
    jambe, laine, ombre = EC.jambe, EC.V.Matiere('4a3440', '6a5660', '85707c', 'b8a8a4', 'ded2c0', 'e8dcc8', 'f6eedc'), EC.V.Matiere('3a2832', '4a3440', '6a5660', '85707c', 'a89a98', 'b8a8a4', 'ded2c0'); out = []
    def chaussettes(*q):
        cuir, fond = EC.CUIR, EC.FOND; EC.CUIR, EC.FOND = laine, ombre; jambe(*q); EC.CUIR, EC.FOND = cuir, fond
    EC.jambe = chaussettes
    for k in SEIZE:
        im = marche16(k, bout=(30, 43)); p = Image.new('RGBA', (64, 64)); ME.bottes(p); b = p.crop((22, 50, 36, 62)); y = 58 + (k % 4 < 2)
        im.alpha_composite(b, (38, y)); im.alpha_composite(b, (42, y + 1)); out.append(im)
    EC.jambe = jambe; return out


def elodie_levraut():
    """Les mains glissées sous le levraut : elle les tend, puis respire (2 images)."""
    return [E_(bout=(40, 40), libre=(44, 38)), E_(penche=1, bout=(46, 35), libre=(49, 34)), E_(penche=2, bout=(51, 32), libre=(54, 31)), E_(bassin=(0, 1), penche=2, bout=(51, 31), libre=(54, 30), cheveux=(103, 20, .6))]


def elodie_manche():
    """Elle se baisse et tient le bout du manche bien droit ; image 3 = elle se redresse."""
    b = dict(bassin=(0, 6), penche=5, tete=(1, 1), pieds=((47, 0, 0), (26, 0, 0)))
    return [E_(bassin=(0, 3), penche=3, bout=(46, 40), libre=(49, 40)), E_(**b, bout=(49, 39), libre=(54, 39)), E_(**{**b, 'bassin': (0, 7)}, bout=(49, 38), libre=(54, 38), cheveux=(104, 20, .6)), E_(bout=(42, 40), libre=(46, 40))]


def elodie_touche():
    """Elle se penche, pose la main sur le tronc, la retire d'un coup, puis se redresse en la serrant."""
    p = dict(EPAULE, pieds=((48, 0, 0), (25, 0, 20)))
    return [E_(penche=3, **p, libre=(50, 42)), E_(bassin=(2, 6), penche=9, tete=(1, 1), **p, libre=(54, 48)), E_(bassin=(-2, 2), penche=-3, tete=(-1, 0), **p, libre=(47, 32), cheveux=(70, 26, 1)),
            E_(**EPAULE, libre=(40, 38)), E_(**EPAULE, bassin=(0, 1), libre=(40, 38), cheveux=(103, 20, .6))]


def elodie_botte():
    """Elle ramène la terre sur la fissure du bout de sa botte."""
    out = [E_(**EPAULE, tete=(1, 2), penche=2, pieds=((43 + x, h, a), (28, 0, 0)), libre=(42, 42)) for x, h, a in ((0, 0, 0), (4, 4, 0), (10, 2, -14), (7, 0, 0), (3, 0, 0))]
    return out + [E_(**EPAULE, tete=(0, 1), libre=(38, 34)), E_(**EPAULE, bassin=(0, 1), tete=(0, 1), libre=(37, 32), cheveux=(103, 20, .6))]          # elle se frotte le bras


def elodie_arret():
    """Elle s'arrête net, baisse les yeux, met un genou à terre."""
    n = EPAULE
    return [E_(**n, bassin=(-1, 1), penche=-1, pieds=((45, 0, 0), (28, 0, 0)), libre=(42, 40), cheveux=(80, 24, 1)), E_(**n, tete=(1, 1), penche=2, libre=(41, 43)), E_(**n, bassin=(0, 6), penche=5, tete=(1, 1), pieds=((47, 0, 0), (22, 0, 35)), libre=(48, 42)),
            E_(**n, bassin=(1, 12), penche=6, tete=(1, 1), pieds=((49, 0, 0), (20, 0, 55)), libre=(55, 44)), E_(**n, bassin=(1, 12), penche=6, tete=(1, 1), pieds=((49, 0, 0), (20, 0, 55)), libre=(55, 43), cheveux=(103, 20, .6))]


def lisa_marche(): return [marche_l(k, pas16(k)) for k in SEIZE]


def lisa_assise():
    """Assise sur le tronc : elle s'assoit, puis respire ; images 3 et 4 : elle parle avec les mains ; 5 : la tête basse."""
    p = dict(pieds=((49, 0, 0), (44, 0, 0)))
    return [L_(bassin=(0, 3), penche=4, **p, arc=(46, 40), tire=(33, 40)), L_(bassin=(-3, 7), penche=1, **p, arc=(47, 39), tire=(40, 40)), L_(bassin=(-3, 8), penche=1, **p, arc=(47, 38), tire=(40, 39), vent=.16, phase=1),
            L_(bassin=(-3, 7), penche=2, **p, arc=(53, 34), tire=(41, 38)), L_(bassin=(-3, 7), penche=2, **p, arc=(54, 38), tire=(46, 33)), L_(bassin=(-3, 8), penche=6, **p, arc=(48, 38), tire=(43, 40), vent=.05)]


# ---------------- Christine ----------------
X_COUPE = 14                                                   # colonne où commence la botte proche
def christine(bras=None, levraut=False, seau=False, pas=0, pieds=None, dy=0, genou=False, tremble=0, tete=0, fond=None):
    """bras = (coude, main) du bras proche, None = le long du corps ; pas = décalage des bottes ; genou = accroupie ; tete = 1 : elle baisse la tête."""
    N = 64; im = Image.new('RGBA', (N, N)); bot = Image.new('RGBA', (N, N)); ME.bottes(bot); ar, av = bot.crop((0, 48, 32, 64)), bot.crop((32, 48, 64, 64))
    if genou:
        ME.membre(im, [(32, 50, 4.4), (24, 57, 3.6), (18, 60, 2.6)], ME.TOILE); ME.membre(im, [(19, 60, 2.4), (14, 59, 2.2)], ME.BOTTE)
        ME.membre(im, [(38, 50, 4.4), (47, 50, 3.9), (46, 56, 2.6)], ME.TOILE); im.alpha_composite(av, (37, 48)); dy = 13
    elif pieds:                                                 # marche : (avancée depuis le milieu du corps, hauteur) du pied du fond, puis du pied proche
        for (x, h), b, x0, e in ((pieds[0], av, 42, 2.6), (pieds[1], ar, 28, 3)):
            X = 35 + x; ME.membre(im, [(34 + (x0 - 28) / 7, 38, 4.4), (35 + x * .62 + (h > 0) * 2, 46 - h * .5, 3.9), (X, 50 - h, e)], ME.TOILE); q = b.crop((X_COUPE, 0, 32, 16)) if b is ar else b; im.alpha_composite(q, (X - x0 + (X_COUPE if b is ar else 32), 48 - h))
    else:
        ME.membre(im, [(38, 38, 4.4), (42 + pas * .6, 46, 3.9), (42 + pas, 50, 2.6)], ME.TOILE); ME.membre(im, [(30, 38, 4.4), (28 - pas * .6, 46, 3.9), (28 - pas, 50, 3)], ME.TOILE)
        im.alpha_composite(av, (32 + pas, 48)) if pas >= 0 else im.paste(av, (32 + pas, 48), av); x = -pas; im.paste(ar, (x, 48), ar)
    h = Image.new('RGBA', (N, N)); f = ME.forme
    f(h, [(26, 21), (31, 18), (39, 18), (45, 21), (46, 26), (42, 31), (41, 36), (28, 36), (27, 31), (24, 26)], ME.LIN, 2, [(3, (34, 20), (43, 22), (43, 28), (40, 34), (36, 30))])
    f(h, [(30, 24), (40, 24), (40, 33), (29, 33)], ME.CUIR, 2, [(3, (35, 25), (39, 25), (39, 32), (36, 32))])
    f(h, [(28, 35), (41, 35), (43, 41), (42, 47), (37, 48), (31, 48), (26, 47), (26, 41)], ME.CUIR, 2, [(3, (35, 36), (40, 36), (42, 41), (41, 46), (37, 47)), (1, (27, 41), (29, 37), (29, 46), (27, 46)), (1, (33, 39), (32, 43), (32, 47))])
    f(h, [(28, 33), (41, 33), (41, 36), (28, 36)], ME.BOTTE, 2); ME.grille(h, 29, 35, ME.POCHE)
    if fond: ME.membre(h, [(43, 24, 3.6), (45, 28, 3.2)], ME.LIN); ME.membre(h, [(45, 28, 2.5), (*fond[0], 2.3), (*fond[1], 1.9)], ME.PEAU); poing(h, *fond[1])
    else:
        ME.membre(h, [(43, 24, 3.6), (46, 30, 3.2)], ME.LIN)
        if levraut: ME.grille(h, 36 + tremble, 17, ME.LEVRAUT)
        ME.membre(h, [(47, 32, 2.5), (40, 33, 2.2)], ME.PEAU); ME.grille(h, 33, 28, ME.MAIN)
    f(h, [(30, 18), (40, 18), (41, 21), (36, 24), (31, 22)], ME.VERT, 2, [(3, (33, 20), (39, 20), (36, 22))])
    if seau: ME.grille(h, 15, 41, ME.SEAU)
    t = Image.new('RGBA', (N, N)); ME.grille(t, 25, 2, ME.TETE); h.alpha_composite(t, (1 if tete else 0, tete)); ME.grille(h, 26, 17 + min(1, tete), ME.NATTE)
    if bras: ME.membre(h, [(23, 25, 2.8), (*bras[0], 2.5), (*bras[1], 2)], ME.PEAU); ME.grille(h, 18, 18, '\n'.join(ME.BRAS.strip('\n').split('\n')[:9])); poing(h, *bras[1])
    else: ME.grille(h, 18, 18, ME.BRAS)
    im.alpha_composite(h, (0, dy)); return im


def poing(im, x, y): ME.membre(im, [(x, y, 2.4), (x + 1.4, y, 2.2)], AF.CHAIR)


PAS = (0, 2, 3, 2, 0, -2, -3, -2)
FOULEE_C = 28                                                  # elle marche plus court : bottes hautes et tablier
def pied_c(k):
    k %= 8
    return (round(7 - FOULEE_C / 8 * k), 0) if k < 4 else (round(-7 + 14 * (lambda u: u * u * (3 - 2 * u))((k - 4) / 4)), round(3.4 * math.sin(math.pi * (k - 4) / 4)))


def pas_c(**q): return [case(christine(pieds=(pied_c(k), pied_c(k + 4)), dy=-(1 <= k % 4 < 3), **{n: v(k) if callable(v) else v for n, v in q.items()})) for k in (i / 2 for i in range(16))]
def christine_marche(): return [case(christine())] + pas_c()                          # 0 : debout ; 1 à 16 : la marche
def christine_marche_levraut(): return [case(christine(levraut=True))] + pas_c(levraut=True, tremble=lambda k: int(k * 2) // 2 % 2)
def christine_levraut():
    """0-1 : le levraut tremble ; 2-3 : il se calme ; 4-6 : elle noue le bandage ; 7 : la main posée sur celle d'Elodie."""
    n = dict(levraut=True)
    return [case(christine(**n, tremble=t)) for t in (0, 1)] + [case(christine(**n)), case(christine(**n, tete=1))] + [case(christine(**n, tete=1, bras=b)) for b in (((26, 33), (36, 30)), ((25, 32), (35, 26)), ((27, 34), (38, 28)), ((27, 33), (43, 33)))]


def christine_genou():
    """Elle s'accroupit, pose sa paume sur la terre, attend ; 4 : debout, les mains vides."""
    return [case(christine(dy=4, tete=1, pas=1)), case(christine(genou=True, tete=1, bras=((27, 34), (36, 40)))), case(christine(genou=True, tete=2, bras=((30, 36), (40, 46)))), case(christine(genou=True, tete=1, bras=((30, 36), (40, 46)))), case(christine())]


def christine_hesite():
    """Elle avance la main pour parler, se ravise et la laisse retomber."""
    return [case(christine(tete=1)), case(christine(bras=((27, 33), (36, 34)))), case(christine(bras=((29, 32), (40, 29)))), case(christine(bras=((27, 33), (35, 36)), tete=1)), case(christine())]


# ---------------- le père ----------------
def assis(mains=None, hache=None, tete=0):
    """Assis sur son tabouret ; hache = (x, y) du fer, manche vers Elodie ; mains = ((coude, main) du bras proche, main du fond)."""
    im = Image.new('RGBA', (64, 64)); b = AF.pere(); s = b.crop((0, 0, 64, 64)); im.alpha_composite(s)
    if hache is None and mains is None: return im
    # sans ses mains posées sur les genoux : on repart du corps et on refait les bras
    p = AF.ME.membre; AF.ME.membre = lambda i, pts, r, *q: None if r is AF.CHAIR or r is ME.LIN else p(i, pts, r, *q); im = AF.pere(); AF.ME.membre = p
    if hache:
        x, y = hache; f = AF.ouvrir('elodie-f2').crop((47, 22, 60, 36)); q = f.load()
        for j in range(f.height):
            for i in range(f.width):
                r, g, bl, a = q[i, j]
                if a and r > bl + 20: q[i, j] = (0, 0, 0, 0)
        d = ImageDraw.Draw(im); m = y + 9; d.rectangle([x - 2, m - 1, min(63, x + 32), m + 1], fill=hx('1c0e08')); d.line([x - 1, m, min(63, x + 31), m], fill=hx('c89250')); d.line([x + 20, m, min(63, x + 31), m], fill=hx('7a4a24')); im.alpha_composite(f.rotate(90, expand=True), (x, y))
    (coude, main), fond = mains
    if fond: ME.membre(im, [(*fond, 2.2), (fond[0] + 1, fond[1], 2.2)], AF.CHAIR)
    ME.membre(im, [(26, 36, 2.9), (*coude, 2.6)], ME.LIN); ME.membre(im, [(*coude, 2.4), (main[0] - 2, main[1], 2)], ME.LIN); ME.membre(im, [(main[0], main[1], 2.1), (main[0] + 1, main[1], 2)], AF.CHAIR); return im


def pierre(im, x, y):
    d = ImageDraw.Draw(im); d.rectangle([x - 3, y - 1, x + 4, y + 2], fill=hx('2a303c')); d.rectangle([x - 2, y, x + 3, y + 1], fill=hx('8c9098')); d.line([x - 2, y, x + 3, y], fill=hx('c4ccd2')); return im


def pere_manche():
    """0-5 : il affûte pendant qu'Elodie tient le bout du manche ; 6-9 : il teste le fil du pouce ; 10-12 : il lui tend la hache ; 13 : les mains vides."""
    out = []
    for i, u in enumerate((0, .3, .7, 1, .65, .25)):
        x = round(28 + 8 * u); im = assis((((28 + u, 42), (x - 1, 38)), (41, 47)), (27, 38)); pierre(im, x, 38); ME.membre(im, [(x - 1, 37, 2.1), (x, 37, 2)], AF.CHAIR)
        if i in (3, 4): im.putpixel((x + 5, 35), hx('fff4b4')); im.putpixel((x + 7, 33 - i % 2), hx('ffc818'))
        out.append(im)
    for x, e in ((30, 0), (33, 0), (36, 1), (34, 0)):
        im = assis((((28, 41), (x, 37)), (41, 47)), (27, 38))
        if e: [im.putpixel((x + i, 34 + j), hx(c)) for i, j, c in ((3, -2, 'fff4b4'), (3, -1, 'fff4b4'), (3, 0, 'ffffff'), (2, -1, 'ffffff'), (4, -1, 'ffffff'), (3, -3, 'ffc818'))]
        out.append(im)
    for dx, dy in ((2, -1), (5, -3), (7, -4)): out.append(assis((((30 + dx // 2, 42), (35 + dx, 47 + dy)), (40 + dx, 47 + dy)), (27 + dx, 38 + dy)))
    return [case(i) for i in out + [assis()]]


def pere_debout():
    """Debout devant la porte : il se redresse, puis respire."""
    s = AF.ouvrir('pere-elodie'); b = Image.new('RGBA', (64, 64)); b.paste(s.crop((0, 0, 64, 37)), (0, 1)); b.alpha_composite(s.crop((0, 37, 64, 64)), (0, 37)); return [case(b), case(s)]


# ---------------- les villageois (pieds en 63) ----------------
def penche(im, n):
    """Le haut du corps s'avance de n pixels."""
    o = Image.new('RGBA', im.size)
    for y in range(64): o.paste(im.crop((0, y, 64, y + 1)), (round(n * max(0, 46 - y) / 40), y))
    return o


def aubergiste():
    """0-2 : il compte les bûches du doigt ; 3 : penché, il baisse la voix ; 4-5 : il montre son plancher ; 6 : au repos, chope en main."""
    g = lambda *q: case(VI.aubergiste(q), dy=-1); r = VI.aubergiste()
    return [g((46, 40), (51, 40)), g((46, 40), (52, 44)), g((46, 40), (51, 36)), case(penche(r, 3), dy=-1), case(penche(VI.aubergiste(((46, 40), (52, 44))), 1), dy=-1), case(penche(VI.aubergiste(((46, 40), (53, 46))), 1), dy=-1), case(r, dy=-1)]


def scieur():
    """0 : au repos ; 1-2 : il montre le tronc ; 3 : il secoue la tête."""
    return [case(VI.scieur(), dy=-1), case(VI.scieur(((47, 39), (52, 43))), dy=-1), case(VI.scieur(((47, 39), (53, 45))), dy=-1), case(penche(VI.scieur(), 1), dy=-1)]


def marchand():
    """0-3 : il plie une peau et la range sur son bras ; 4 : au repos ; 5 : il hausse les épaules."""
    r = VI.marchand(); h = VI.marchand(((46, 38), (52, 32))); k = Image.new('RGBA', (64, 64)); k.paste(h.crop((0, 0, 64, 28)), (0, 1)); b = h.crop((0, 28, 64, 50)); k.alpha_composite(h.crop((0, 48, 64, 64)), (0, 48)); k.alpha_composite(b, (0, 26))
    return [case(VI.marchand(g, True), dy=-1) for g in (((46, 39), (51, 33)), ((45, 40), (49, 37)), ((43, 42), (44, 41)))] + [case(VI.marchand(((43, 42), (44, 41))), dy=-1), case(r, dy=-1), case(k, dy=-1)]


def lavandiere():
    """0-3 : elle essore son drap ; 4 : le panier dans les bras ; 5 : elle se penche vers Elodie."""
    return [case(VI.lavandiere(k), dy=-1) for k in range(4)] + [case(VI.lavandiere(), dy=-1), case(penche(VI.lavandiere(), 2), dy=-1)]


PERSOS = {f.__name__.replace('_', '-'): f for f in (elodie_marche, elodie_marche_nue, elodie_bottes, elodie_levraut, elodie_manche, elodie_touche, elodie_botte, elodie_arret, lisa_marche, lisa_assise,
          christine_marche, christine_marche_levraut, christine_levraut, christine_genou, christine_hesite, pere_manche, pere_debout, aubergiste, scieur, marchand, lavandiere)}


def ecrire(nom, images):
    l, h = images[0].size; pl = Image.new('RGBA', (l * len(images), h))
    for i, im in enumerate(images): pl.paste(im, (i * l, 0))
    pl.save(f'{DEST}/{nom}.png'); print(nom, len(images), (l, h)); return pl


if __name__ == '__main__':
    os.makedirs(DEST, exist_ok=True)
    for n in sys.argv[1:] or PERSOS: ecrire(n, PERSOS[n]())
