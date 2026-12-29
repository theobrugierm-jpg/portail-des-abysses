"""Acteurs de « Et si... le sacrifice de Lisa » : Samson (formes 1 et 2), Lisa (formes 3 et 4), Elodie (forme 3).
Même règle que partout : têtes, bustes, tenues, capes et épaulières sont les pixels des sprites validés ; jambes, bras et armes sont redessinés à chaque pose.
Chaque fonction rend (tableau RGBA, repères), personnage tourné vers la droite. Mâchefer est dans ours.py.
Usage : python3 troupe.py planche.png"""
import importlib.util, math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', d) for d in ('loup', 'combat', 'samson')]
import samson as S, variantes as V


def copie(nom, *chemin):
    """Deuxième exemplaire d'un module : on peut changer sa toile ou ses pixels sans toucher aux scènes déjà validées."""
    s = importlib.util.spec_from_file_location(nom, os.path.join(ICI, '..', *chemin)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


V.N = 96; E = copie('estoc_grand', 'samson', 'estoc.py')
V.N = 96
import acteurs as A
K, EC, Toile, hx, cerner, en_toile = A.K, A.EC, A.Toile, A.hx, A.cerner, A.en_toile
SPR = K.SPR; rgba = lambda c: tuple(int(v) for v in c[:3]) + (255,)
VIVE = [hx(c) for c in ('1e1416', '5a4c4a', '948a86', 'c0b8b0', 'e0d8ce', 'f6eee2', 'fffdf8')]          # la cendre de Lisa, du charbon au blanc : grise et pâle, pour ne jamais se confondre avec le feu de Samson
BRAISE = [hx(c) for c in ('4a140c', 'a8341a', 'e8641c', 'ffa03c', 'ffe8b0')]                          # ce qui couve dedans
fini = A.fini


def tourner(im, a, px, py): return A.tourner(im, a, px, py)


# ------------------------------------------------------------------ Samson
DY = 56; E.L, E.H, E.X0 = 220, 150, 62; V.N = E.L; SX, SSOL = E.X0 + 37, 73 + DY         # milieu du corps, ligne des pieds
_c = (104, 34, .5, 1.5); D0, G0 = (44, 0, 0), (29, 0, 0)


def P(bassin=(0, 0), penche=0, tete=(0, 0), av=D0, ar=G0, garde=(46, 41), angle=20, libre=None, vent=_c, roule=0, z=0): return dict(bassin=bassin, penche=penche, tete=tete, av=av, ar=ar, garde=garde, angle=angle, libre=libre, vent=vent, roule=roule, z=z)


POSES_S = {
    # au repos il ne se fige jamais : respiration sur quatre temps, appuis et cape qui bougent
    'calme0': P(bassin=(0, -1), penche=0, tete=(0, 0), av=(47, 0, 0), ar=(27, 0, 0), garde=(49, 42), angle=24, vent=(98, 34, 0.5, 2.3)), 'calme1': P(bassin=(0, 0), penche=0, tete=(0, 0), av=(47, 0, 0), ar=(27, 0, 0), garde=(49, 43), angle=21, vent=(103, 34, 2.0, 2.3)),
    'calme2': P(bassin=(1, 1), penche=1, tete=(0, 1), av=(47, 0, 0), ar=(27, 0, 0), garde=(50, 43), angle=18, vent=(109, 34, 3.5, 2.3)), 'calme3': P(bassin=(0, 0), penche=1, tete=(0, 0), av=(47, 0, 0), ar=(27, 0, 0), garde=(49, 43), angle=22, vent=(104, 34, 5.0, 2.3)),
    'garde2': P(bassin=(1, 3), penche=2, av=(50, 0, 0), ar=(25, 0, 8), garde=(49, 42), angle=-38, vent=(116, 34, 4.0, 2.5)), 'garde3': P(bassin=(0, 2), penche=0, av=(50, 0, 0), ar=(24, 0, 0), garde=(48, 43), angle=-37, vent=(108, 34, 5.5, 2.5)),
    # moulinet : l'épée fait un tour complet autour du poignet
    
    
    
    'cherche0': P(bassin=(-1, 3), penche=-3, tete=(-2, 0), av=(48, 0, 0), ar=(24, 0, 0), garde=(50, 36), angle=-62, vent=(96, 34, 2, 2.5)), 'cherche1': P(bassin=(1, 4), penche=4, tete=(3, 0), av=(50, 0, 0), ar=(24, 0, 10), garde=(50, 39), angle=-34, vent=(118, 34, 3.6, 2.5)),
    'incline': P(bassin=(0, 0), penche=-1, tete=(-2, 1), av=(47, 0, 0), ar=(28, 0, 0), garde=(51, 40), angle=20, vent=(104, 34, 3, 2)),
    'horizon0': P(bassin=(-1, -2), penche=-2, tete=(0, -1), av=(46, 0, 0), ar=(28, 0, 0), garde=(48, 43), angle=42, vent=(92, 34, 1, 2.5)), 'horizon1': P(bassin=(-1, -2), penche=-2, tete=(1, -1), av=(46, 0, 0), ar=(28, 0, 0), garde=(48, 43), angle=45, vent=(98, 34, 2.6, 2.5)),
    'crispe0': P(bassin=(0, 1), penche=3, tete=(1, 3), av=(47, 0, 0), ar=(27, 0, 0), garde=(54, 43), angle=66, libre=(43, 34), vent=(100, 34, 2, 2)), 'crispe1': P(bassin=(0, 1), penche=3, tete=(2, 3), av=(47, 0, 0), ar=(27, 0, 0), garde=(55, 43), angle=63, libre=(44, 34), vent=(102, 34, 2.6, 2)),
    'menace0': P(bassin=(5, 4), penche=6, tete=(2, 0), av=(55, 0, 0), ar=(26, 0, 20), garde=(28, 45), angle=140, libre=(60, 32), vent=(136, 35, 1, 3)), 'menace1': P(bassin=(5, 5), penche=7, tete=(2, 1), av=(55, 0, 0), ar=(26, 0, 20), garde=(28, 45), angle=136, libre=(58, 28), vent=(142, 35, 2.8, 3)),
    'nom0': P(bassin=(0, -1), penche=1, tete=(1, 0), garde=(29, 46), angle=122, libre=(58, 37), vent=(100, 34, 1, 2)), 'nom1': P(bassin=(0, 0), penche=2, tete=(1, 1), garde=(29, 46), angle=120, libre=(59, 34), vent=(106, 34, 2.6, 2)),
    'hoche': P(bassin=(0, 0), penche=3, tete=(2, 3), garde=(54, 42), angle=60, libre=(27, 44), vent=(100, 34, 2, 2)),
    'rugit0': P(bassin=(-2, 3), penche=-5, tete=(-2, -1), av=(52, 0, 0), ar=(20, 0, 0), garde=(64, 25), angle=-48, libre=(12, 27), vent=(140, 36, 1, 3.5)), 'rugit1': P(bassin=(-2, 4), penche=-5, tete=(-3, -1), av=(52, 0, 0), ar=(20, 0, 0), garde=(65, 25), angle=-44, libre=(11, 26), vent=(152, 37, 3, 3.5)),
    'perce2': P(bassin=(16, 11), penche=6, tete=(0, 2), av=(75, 0, 0), ar=(23, 0, 46), garde=(56, 38), angle=0, libre=(22, 41), vent=(107, 34, 3.4, 2)),
    'main': P(bassin=(0, -1), penche=2, tete=(1, 2), garde=(54, 43), angle=68, libre=(51, 31), vent=(100, 34, 3.6, 1.6)), 'retient': P(bassin=(3, 2), penche=6, tete=(2, 1), av=(52, 0, 0), ar=(26, 0, 12), garde=(30, 46), angle=124, libre=(62, 39), vent=(84, 34, 2, 2)),
    'pas0': P(bassin=(0, 1), penche=1, av=(50, 0, -14), ar=(26, 0, 22), garde=(49, 43), angle=-30, vent=(112, 34, 0.0, 2.4)), 'pas1': P(bassin=(0, -1), penche=1, av=(41, 0, 0), ar=(36, 4, 25), garde=(49, 42), angle=-34, vent=(109, 34, 1.4, 2.4)),
    'pas2': P(bassin=(0, 1), penche=1, av=(28, 0, 24), ar=(50, 0, -12), garde=(49, 43), angle=-30, vent=(112, 34, 2.8, 2.4)), 'pas3': P(bassin=(0, -1), penche=1, av=(38, 4, 22), ar=(39, 0, 0), garde=(49, 42), angle=-34, vent=(109, 34, 4.199999999999999, 2.4)),
    # garde haute : lame dressée à l'épaule, avant les grands coups
    'haute0': P(bassin=(0, 1), penche=-1, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 29), angle=-78, vent=(102, 34, 1, 2.3)), 'haute1': P(bassin=(0, 2), penche=-1, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 30), angle=-80, vent=(108, 34, 2.5, 2.3)), 'haute2': P(bassin=(1, 3), penche=0, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 30), angle=-82, vent=(114, 34, 4, 2.3)), 'haute3': P(bassin=(0, 2), penche=-1, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 29), angle=-79, vent=(107, 34, 5.5, 2.3)),
    # duel : parade au-dessus de la tête, estoc, genou, pas chassé, saut
    'toit': P(bassin=(0, 4), penche=1, tete=(0, 1), av=(51, 0, 0), ar=(23, 0, 0), garde=(53, 20), angle=-20, vent=(116, 35, 1, 2.5)), 'toit1': P(bassin=(0, 8), penche=1, tete=(0, 2), av=(52, 0, 0), ar=(21, 0, 10), garde=(52, 22), angle=-16, vent=(96, 35, 3, 3)),
    'estoc0': P(bassin=(-4, 4), penche=-2, av=(46, 0, 0), ar=(20, 0, 0), garde=(37, 39), angle=-4, vent=(100, 34, 1, 2)), 'estoc1': P(bassin=(12, 7), penche=6, tete=(0, 1), av=(66, 0, 0), ar=(22, 0, 42), garde=(60, 33), angle=0, vent=(172, 38, 2, 3)),
    'verrou0': P(bassin=(6, 5), penche=5, av=(58, 0, 0), ar=(22, 0, 34), garde=(54, 34), angle=-46, vent=(140, 36, 1, 3)), 'verrou1': P(bassin=(7, 6), penche=6, av=(58, 0, 0), ar=(22, 0, 34), garde=(54, 34), angle=-49, vent=(148, 36, 2.6, 3)),
    'bondit': P(bassin=(0, -1), penche=5, av=(52, 10, -10), ar=(26, 12, 50), garde=(42, 14), angle=-118, vent=(150, 37, 1, 3)), 'enlair': P(bassin=(3, 0), penche=6, av=(54, 9, 0), ar=(26, 13, 55), garde=(56, 30), angle=-20, vent=(160, 38, 2.6, 3)),
    'dosa': P(bassin=(3, 6), penche=3, tete=(0, 1), av=(56, 0, 0), ar=(23, 0, 28), garde=(55, 41), angle=22, vent=(150, 36, 2, 3)), 'dosb': P(bassin=(2, 5), penche=2, tete=(0, 1), av=(56, 0, 0), ar=(23, 0, 24), garde=(54, 42), angle=26, vent=(118, 35, 4, 3)),
    # échanges avec Elodie
    'pare1': P(bassin=(0, 1), garde=(56, 41), angle=-64, libre=(24, 46), vent=(112, 34, 2, 2)), 'pare1b': P(bassin=(-1, 2), penche=-1, garde=(54, 40), angle=-70, libre=(24, 46), vent=(96, 34, 3, 2)),
    'haut0': P(bassin=(-2, 2), penche=-3, av=(46, 0, -14), ar=(24, 0, 0), garde=(33, 19), angle=-138, vent=(112, 34, 1, 2)),
    'taille0': P(bassin=(8, 6), penche=6, av=(60, 0, 0), ar=(24, 0, 34), garde=(54, 35), angle=6, vent=(166, 37, 2, 3)), 'taille1': P(bassin=(9, 8), penche=6, tete=(0, 1), av=(60, 0, 0), ar=(24, 0, 38), garde=(52, 42), angle=30, vent=(130, 36, 3, 3)),
    'bas0': P(bassin=(-3, 5), penche=-2, av=(46, 0, 0), ar=(22, 0, 0), garde=(29, 44), angle=150, vent=(104, 34, 1, 2)),
    'leve0': P(bassin=(6, 2), penche=2, av=(54, 0, 0), ar=(25, 0, 28), garde=(58, 31), angle=-36, vent=(150, 37, 2, 3)), 'leve1': P(bassin=(6, 1), penche=0, av=(54, 0, 0), ar=(26, 0, 24), garde=(48, 15), angle=-82, vent=(126, 36, 3, 3)),
    'tour0': P(bassin=(-5, 6), penche=-4, av=(45, 0, 0), ar=(20, 0, 0), garde=(25, 37), angle=172, vent=(96, 34, .5, 2)),
    'balaie0': P(bassin=(12, 8), penche=7, tete=(0, 1), av=(68, 0, 0), ar=(22, 0, 44), garde=(60, 33), angle=-6, libre=(20, 39), vent=(176, 39, 2, 3)), 'balaie1': P(bassin=(12, 9), penche=6, tete=(0, 1), av=(68, 0, 0), ar=(22, 0, 44), garde=(56, 27), angle=-48, libre=(20, 40), vent=(140, 37, 3, 3)),
    'suit': P(bassin=(5, 4), penche=2, av=(56, 0, 0), ar=(27, 0, 14), garde=(52, 42), angle=30, vent=(116, 35, 4, 2.5)),
    # l'exécution, puis l'épée déviée
    'monte0': P(bassin=(0, 1), garde=(50, 28), angle=-60, vent=(104, 34, 1, 1.5)), 'execute': P(bassin=(-1, 1), penche=-2, av=(47, 0, 0), ar=(27, 0, 0), garde=(42, 13), angle=-100, vent=(104, 34, 2, 1.5)), 'execute1': P(bassin=(-1, 0), penche=-2, av=(47, 0, 0), ar=(27, 0, 0), garde=(42, 12), angle=-103, vent=(110, 34, 3, 1.8)),
    'abat': P(bassin=(5, 4), penche=5, tete=(0, 1), av=(54, 0, 0), ar=(26, 0, 22), garde=(56, 32), angle=2, vent=(150, 36, 2, 3)), 'devie': P(bassin=(2, 3), penche=1, tete=(-1, 0), av=(54, 0, -10), ar=(26, 0, 8), garde=(55, 41), angle=66, libre=(27, 36), vent=(78, 35, 3, 3)),
    'guette': P(bassin=(0, 3), av=(48, 0, 0), ar=(25, 0, 0), garde=(50, 42), angle=36, vent=(104, 34, 2, 2)), 'garde0': P(bassin=(0, 1), penche=0, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 43), angle=-40, vent=(104, 34, 1.0, 2.5)), 'garde1': P(bassin=(0, 2), penche=1, av=(49, 0, 0), ar=(25, 0, 0), garde=(48, 42), angle=-42, vent=(109, 34, 2.5, 2.5)),
    'recul': P(bassin=(-4, 5), penche=-3, tete=(0, 1), av=(48, 3, -20), ar=(20, 0, 10), garde=(49, 34), angle=-58, vent=(60, 34, 3, 3)),
    # trois flèches : trois grands revers
    'd1': P(bassin=(4, 3), penche=3, av=(54, 0, 0), ar=(26, 0, 22), garde=(55, 25), angle=-52, vent=(140, 36, 2, 3)), 'd2': P(bassin=(5, 5), penche=3, av=(55, 0, 0), ar=(26, 0, 24), garde=(56, 41), angle=34, vent=(130, 36, 3, 3)), 'd3': P(bassin=(3, 4), penche=1, av=(54, 0, 0), ar=(25, 0, 16), garde=(57, 32), angle=-14, libre=(24, 40), vent=(152, 37, 4, 3)),
    'd1a': P(bassin=(1, 4), penche=0, av=(50, 0, 0), ar=(25, 0, 0), garde=(37, 44), angle=120, vent=(110, 34, 1, 2)), 'd2a': P(bassin=(2, 3), penche=-1, av=(50, 0, 0), ar=(26, 0, 10), garde=(41, 16), angle=-118, vent=(118, 35, 2.5, 2)), 'd3a': P(bassin=(2, 5), penche=0, av=(52, 0, 0), ar=(25, 0, 10), garde=(29, 40), angle=165, vent=(112, 34, 3.5, 2)),
    # course, blocage de la grande flèche, glissade
    'court0': P(bassin=(2, 2), penche=7, av=(60, 5, -16), ar=(22, 7, 50), garde=(27, 42), angle=160, vent=(172, 37, 0, 3)), 'court1': P(bassin=(2, 4), penche=7, av=(48, 0, 0), ar=(26, 12, 65), garde=(27, 43), angle=163, vent=(168, 37, 1.6, 3)),
    'court2': P(bassin=(2, 2), penche=7, av=(20, 7, 50), ar=(60, 5, -16), garde=(27, 42), angle=160, vent=(172, 37, 3.2, 3)), 'court3': P(bassin=(2, 4), penche=7, av=(26, 12, 65), ar=(48, 0, 0), garde=(27, 43), angle=163, vent=(168, 37, 4.8, 3)),
    'plat': P(bassin=(-2, 5), penche=0, av=(52, 0, 0), ar=(20, 0, 0), garde=(53, 45), angle=-82, vent=(112, 34, 1, 2)), 'plat1': P(bassin=(-5, 8), penche=-3, tete=(0, 2), av=(56, 0, -10), ar=(15, 0, 0), garde=(50, 45), angle=-92, vent=(20, 35, 2, 3)), 'plat2': P(bassin=(-5, 9), penche=-2, tete=(0, 2), av=(56, 0, -6), ar=(14, 0, 0), garde=(50, 44), angle=-88, vent=(32, 35, 4, 3)),
    'souffle0': P(bassin=(-3, 9), penche=4, tete=(1, 3), av=(50, 0, 0), ar=(18, 0, 30), garde=(54, 44), angle=72, vent=(100, 33, 1, 2)), 'souffle1': P(bassin=(-3, 10), penche=4, tete=(1, 3), av=(50, 0, 0), ar=(18, 0, 30), garde=(54, 44), angle=72, vent=(103, 33, 2, 2)),
    # corps à corps
    'hori0': P(bassin=(-4, 5), penche=-3, av=(46, 0, 0), ar=(20, 0, 0), garde=(26, 34), angle=178, vent=(100, 34, 1, 2)), 'hori1': P(bassin=(10, 7), penche=7, av=(64, 0, 0), ar=(22, 0, 40), garde=(60, 29), angle=-2, vent=(174, 38, 2, 3)), 'hori2': P(bassin=(9, 7), penche=5, av=(64, 0, 0), ar=(22, 0, 40), garde=(47, 24), angle=-110, vent=(140, 37, 3, 3)),
    'fend0': P(bassin=(1, -3), penche=-3, av=(50, 9, 0), ar=(25, 0, 25), garde=(40, 12), angle=-122, vent=(122, 35, 1, 2)), 'fend1': P(bassin=(9, 9), penche=9, tete=(0, 2), av=(62, 0, 0), ar=(22, 0, 46), garde=(56, 47), angle=26, vent=(168, 38, 2, 3)), 'fend2': P(bassin=(9, 10), penche=9, tete=(0, 2), av=(62, 0, 0), ar=(22, 0, 46), garde=(55, 47), angle=30, vent=(126, 36, 3, 3)),
    'esquive': P(bassin=(-3, 4), penche=-6, tete=(-3, 0), av=(50, 0, -10), ar=(20, 0, 0), garde=(48, 42), angle=70, libre=(24, 40), vent=(66, 34, 3, 3)), 'touche': P(bassin=(-3, 6), penche=3, tete=(1, 2), av=(50, 0, 0), ar=(20, 0, 12), garde=(49, 44), angle=62, libre=(38, 33), vent=(92, 34, 3, 3)),
    'arrache': P(bassin=(-1, 3), penche=-1, av=(48, 0, 0), ar=(24, 0, 0), garde=(50, 44), angle=56, libre=(33, 27), vent=(104, 34, 4, 2)),
    'arc0': P(bassin=(-5, 8), penche=-2, tete=(0, 1), av=(48, 0, 0), ar=(19, 0, 0), garde=(27, 47), angle=142, vent=(102, 34, 1, 2)), 'arc1': P(bassin=(10, 1), penche=4, av=(62, 0, 0), ar=(25, 0, 44), garde=(61, 27), angle=-44, vent=(160, 39, 2, 3)), 'arc2': P(bassin=(9, 0), penche=1, av=(62, 0, 0), ar=(26, 0, 40), garde=(50, 12), angle=-96, vent=(132, 37, 3, 3)),
    # les mots, l'éveil
    'pointe0': P(bassin=(1, 0), penche=2, av=(50, 0, 0), ar=(26, 0, 6), garde=(57, 37), angle=2, vent=(102, 34, 1, 2)), 'pointe1': P(bassin=(1, 2), penche=3, av=(50, 0, 0), ar=(26, 0, 6), garde=(57, 37), angle=-1, vent=(108, 34, 2.4, 2)),
    'eveil0': P(bassin=(0, 2), av=(48, 0, 0), ar=(26, 0, 0), garde=(50, 35), angle=-86, vent=(110, 35, 0, 2.5)), 'eveil1': P(bassin=(0, 4), penche=2, av=(48, 0, 0), ar=(26, 0, 0), garde=(50, 35), angle=-86, vent=(126, 36, 1.6, 3)), 'eveil2': P(bassin=(0, 5), penche=3, tete=(0, 1), av=(48, 0, 0), ar=(26, 0, 0), garde=(50, 35), angle=-86, vent=(140, 36, 3.2, 3)), 'eveil3': P(bassin=(0, 1), av=(48, 0, 0), ar=(26, 0, 0), garde=(50, 35), angle=-86, vent=(130, 36, 4.8, 3)),
    'appel0': P(bassin=(-7, 8), penche=-3, tete=(0, 1), av=(47, 0, 0), ar=(17, 0, 0), garde=(24, 38), angle=172, vent=(116, 35, 1, 2.5)), 'appel1': P(bassin=(-7, 9), penche=-3, tete=(0, 1), av=(47, 0, 0), ar=(17, 0, 0), garde=(24, 38), angle=172, vent=(122, 35, 2.6, 2.5)),
    'rue': P(bassin=(8, 6), penche=10, av=(66, 10, -10), ar=(14, 9, 62), garde=(26, 37), angle=176, vent=(178, 40, 2, 3)), 'choc': P(bassin=(12, 8), penche=8, tete=(0, 1), av=(68, 0, 0), ar=(20, 0, 46), garde=(58, 29), angle=-4, vent=(176, 40, 2, 3)),
    # la fin
    'perce': P(bassin=(16, 10), penche=5, tete=(0, 1), av=(75, 0, 0), ar=(23, 0, 46), garde=(56, 39), angle=0, libre=(20, 40), vent=(100, 34, 1, 1.5)), 'perce1': P(bassin=(16, 10), penche=5, tete=(0, 1), av=(75, 0, 0), ar=(23, 0, 46), garde=(56, 39), angle=0, libre=(20, 40), vent=(104, 34, 2, 1.5)),
    'retire': P(bassin=(3, 3), penche=1, tete=(0, 1), av=(50, 0, 0), ar=(27, 0, 0), garde=(45, 37), angle=8, libre=(25, 45), vent=(102, 34, 3, 1.5)), 'baisse0': P(bassin=(0, -2), tete=(0, 1), garde=(54, 43), angle=70, libre=(25, 47), vent=(95, 34, 1, 1.2)), 'baisse1': P(bassin=(0, -2), tete=(0, 2), garde=(54, 43), angle=70, libre=(25, 47), vent=(98, 34, 2.4, 1.2)),
    'joue': P(bassin=(0, -2), tete=(0, 1), garde=(54, 43), angle=66, libre=(33, 24), vent=(98, 34, 2.4, 1.2)),
    'salut0': P(bassin=(0, -2), garde=(48, 36), angle=-90, vent=(95, 34, .5, 1.2)), 'salut1': P(bassin=(0, -2), tete=(1, 2), garde=(47, 37), angle=-90, vent=(97, 34, 1.9, 1.2)),
}
_epee, _FEU = V.epee, S.FEU
def fondre(a, b, u, angles=()):
    """Pose intermédiaire : tout ce qui se mesure glisse de a vers b, les angles par le plus court chemin."""
    if isinstance(b, dict):
        return {k: (a[k] + ((b[k] - a[k] + 180) % 360 - 180) * u if k in angles else fondre(a[k], b[k], u)) for k in b}
    if isinstance(b, tuple) and isinstance(a, tuple): return tuple(fondre(x, y, u) for x, y in zip(a, b))
    if isinstance(b, bool) or not isinstance(b, (int, float)) or not isinstance(a, (int, float)): return b
    return a + (b - a) * u


def lire(table, nom, angles):
    """nom : une pose, ou (pose de départ, pose d'arrivée, avancement)."""
    if isinstance(nom, str): return table[nom]
    a, b, u = nom; q = fondre(table[a], table[b], u, angles); q['bassin'] = tuple(round(v) for v in q['bassin']); q['tete'] = tuple(round(v) for v in q['tete']); return q


def tenue(q, pb):
    """Samson, bras compris. Les épaules suivent les mains : si une main est trop loin, le buste pivote vers elle, puis l'épée revient à portée. Rend l'image et la garde."""
    im = Image.new('RGBA', (E.L, E.L)); bx, by = E.X0 + pb[0], pb[1] + DY; pen = q['penche']; buste = lambda x, y: (x + bx + round(pen * (45 - y) / 19), y + by)
    m = lambda f: (bx + f[0], f[1] + by); g = list(m(q['garde'])); a = math.radians(q['angle']); ca, sa = math.cos(a), math.sin(a); li = q['libre'] and m(q['libre'])
    ep = [buste(28, 32), buste(46, 31)]                                     # épaule du fond (main gauche), épaule de devant (main droite)
    for _ in range(4):
        mains = [li or (g[0] - 9 * ca, g[1] - 9 * sa), (g[0] - 3 * ca, g[1] - 3 * sa)]
        for i in (0, 1):
            dx, dy = mains[i][0] - ep[i][0], mains[i][1] - ep[i][1]; d = math.hypot(dx, dy)
            if d > 15.8:
                e = min(d - 15.8, 1.6); base = buste(28, 32) if i == 0 else buste(46, 31)
                if math.hypot(ep[i][0] + dx / d * e - base[0], ep[i][1] + dy / d * e - base[1]) < (5.5 if i == 0 else 3): ep[i] = (ep[i][0] + dx / d * e, ep[i][1] + dy / d * e)
                elif i == 1 or not li: g[0] -= dx / d * (d - 15.8) * .5; g[1] -= dy / d * (d - 15.8) * .5
    g = (round(g[0]), round(g[1])); mains = [li or (g[0] - 9 * ca, g[1] - 9 * sa), (g[0] - 3 * ca, g[1] - 3 * sa)]
    pied = lambda f: (E.X0 + f[0], SSOL - f[1], f[2]); ang, lon, ph, amp = q['vent']; ex, ey = buste(29, 30); E.cape(im, ex, ey, ang, lon, ph, amp)
    E.jambe(im, (34 + bx, 47 + by), pied(q['ar']), E.ARRIERE); E.jambe(im, (41 + bx, 47 + by), pied(q['av']), V.PLATES)
    for (x, y), c in E.TORSE.items(): im.putpixel(buste(x, y), c)
    E.bras(im, ep[0], mains[0], V.PLATES, 1); E.bras(im, ep[1], mains[1], V.PLATES, 1 if mains[1][0] > ep[1][0] + 5 else -1)
    if li: E.poing(im, *li)
    return im, g, buste


PEAU_S = [hx(c) for c in ('f8d2ae', 'e39a76')]


def braise(a, t):
    """Forme éveillée : runes et dorures incandescentes, acier qui rougit autour, liseré de feu sur le bord du corps (mêmes teintes que le sprite validé)."""
    r = a.copy(); p = a[..., :3].astype(int); m = a[..., 3] > 0; key = p[..., 0] << 16 | p[..., 1] << 8 | p[..., 2]; code = lambda c: c[0] << 16 | c[1] << 8 | c[2]
    F = [np.array(c[:3]) for c in S.FEU]; run = np.isin(key, [code(c) for c in S.RU]) & m; yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    pres = A.EC and K.nd.binary_dilation(run, iterations=2) & m & ~run; g = p @ np.array((.3, .59, .11)); r[pres, :3] = (p[pres] * .6 + np.array(F[3]) * .4 * np.clip(g[pres, None] / 110, .3, 1)).astype(np.uint8)
    r[run, :3] = np.where(((yy - 2 * t) % 16 < 4)[run][:, None], F[6], F[5])
    for i, c in enumerate(S.OR): r[(key == code(c)) & m, :3] = F[min(6, i + 2)]
    cape = np.isin(key, [code(c) for c in E.CAPE]) & m; vide = ~m; bas = np.full(m.shape, 12)
    for k in range(11, 0, -1): bas[:-k][vide[k:] & cape[:-k]] = k
    v = bas + 1.6 * np.sin(xx * 1.3 + t * .8)
    for lim, c in ((8, 1), (5.6, 2), (3.4, 3), (1.6, 4)): r[cape & (v < lim), :3] = F[c]
    bord = m & ~K.nd.binary_erosion(m); r[bord & ((xx + yy + t) % 5 > 0) & (g < 150), :3] = (p[bord & ((xx + yy + t) % 5 > 0) & (g < 150)] * .45 + np.array(F[2]) * .55).astype(np.uint8)
    return r


_cS = {'n': '38160e', 'p': 'fbdcb4', 'w': 'f4e6d8', 'o': 'e08a20'}
_yS = lambda g, d: [(13 + i, 14 + j, _cS[c]) for j, l in enumerate(g.split()) for i, c in enumerate(l) if c != '.'] + [(18 + i, 14 + j, _cS[c]) for j, l in enumerate(d.split()) for i, c in enumerate(l) if c != '.']
YEUX_S = {'clos': _yS('.ppp .ppp .nnn .npp', '.pp .pp .nn .p.'), 'plisse': _yS('nnpp .nnn .pno .ppp', '.pn nnn .no .p.'), 'grand': _yS('nnnn .wnw .wnw .wow', '.nn .nw .nw .o.')}
_S = {}
SANG = ('6a1018', '94161e', 'b8222a')
def samson(nom, vif=0, yeux=None, blesse=False, feu=0, sang=False):
    """vif : la lame brûle. feu : forme éveillée (phase 1 à 8). yeux : 'clos' ou 'plisse'. blesse : la joue entaillée. sang : le bout de la lame rougi."""
    k = nom, vif, yeux, blesse, feu, sang
    if k in _S: return _S[k]
    q = lire(POSES_S, nom, ('angle',)); b = q['bassin']; base = nom, vif
    if base not in _S:
        im, g, buste = tenue(q, b); E.arme(im, *g, q['angle'], 1 if q['libre'] else 2, bool(vif), vif); hx0, hy0 = buste(22, 26); V.tete(im, hx0 + q['tete'][0], 5 + b[1] + DY + q['tete'][1]); _S[base] = np.array(im.crop((0, 0, E.L, E.H))), g
    a0, g = _S[base]
    a = a0.copy(); tx = 22 + E.X0 + b[0] + round(q['penche']) + q['tete'][0]; ty = 5 + b[1] + DY + q['tete'][1]          # coin de la tête
    if feu: a = braise(a, feu)
    for x, y, c in YEUX_S.get(yeux, ()): a[ty + y, tx + x] = rgba(hx(c))
    if blesse:
        for x, y, c in ((13, 20, 'a01820'), (14, 19, 'd02a30'), (15, 18, 'd02a30')): a[ty + y, tx + x] = rgba(hx(c))
    if sang:                                                                                # du bout vers la garde, en langues inégales, jamais sur le contour
        ca, sa = math.cos(math.radians(q['angle'])), math.sin(math.radians(q['angle'])); im = a.copy()
        for y in range(1, a.shape[0] - 1):
            for x in range(1, a.shape[1] - 1):
                u, v = (x - g[0]) * ca + (y - g[1]) * sa, -(x - g[0]) * sa + (y - g[1]) * ca
                if 24 + 4 * math.sin(v * 2.1 + 1) < u < 36 and round(u * 1.3 - v) % 6 and abs(v) < 4 and a[y, x, 3] and a[y, x, :3].sum() > 260: im[y, x] = rgba(hx(SANG[2 if v < 0 else 1]))
        a = im
    r = math.radians(q['angle']); rep = dict(garde=g, pointe=(g[0] + 33 * math.cos(r), g[1] + 33 * math.sin(r)), angle=q['angle'], tete=(tx + 9, ty + 9), torse=(E.X0 + 37 + b[0], 36 + b[1] + DY))
    _S[k] = a, rep; return _S[k]


# ------------------------------------------------------------------ Lisa, formes 3 et 4
OX, OY, LL, HL = 50, 60, 170, 146; SOL_L, CX_L = OY + 59, OX + 35
_verts = {'%02x%02x%02x' % c for c in K.VERT}
CORDES = {'e4dcc0', 'c0b090'}
def _trier(f):
    """L'ancien dessin (lisa/modele) dit ce qu'est chaque pixel, le sprite validé donne sa couleur."""
    vieux = Image.open(f'{K.MODELE}/lisa-f{f}.png').convert('RGBA').load(); p = Image.open(f'{SPR}/lisa-f{f}.png').convert('RGBA').load(); pc = lambda n: Image.open(f'{SPR}/lisa-pieces/f{f}-{n}.png').convert('RGBA').load(); ca, ep, ju = pc('cape'), pc('epaulieres'), pc('jupe'); T, B, J, C_, Q = {}, {}, {}, {}, {}
    lab, n = K.nd.label(np.array(Image.open(f'{SPR}/lisa-f{f}.png').convert('RGBA'))[..., 3] > 0, np.ones((3, 3))); gros = lab == 1 + np.argmax([(lab == i).sum() for i in range(1, n + 1)])      # sans les feuilles qui volent
    for y in range(64):
        for x in range(64):
            c = p[x, y]
            if ca[x, y][3]: C_[x, y] = ca[x, y]
            if ju[x, y][3]: J[x, y] = ju[x, y]
            if ep[x, y][3]: (Q if x < 36 else B)[x, y] = ep[x, y]; continue
            if not c[3] or ju[x, y][3] or not gros[y, x]: continue
            k = '%02x%02x%02x' % (vieux[x, y] if vieux[x, y][3] else c)[:3]; dans_cape = ca[x, y][3] and ca[x, y] == c
            if y <= 24 and x < 46 and not (y >= 19 and x >= 45): T[x, y] = c
            elif x < 32 and y <= 38 and k not in _verts and not dans_cape and not (28 <= x and y >= 31): T[x, y] = c
            elif x >= 45 or x >= 40 and 32 <= y <= 40 or x >= 43 or k in CORDES or dans_cape: continue
            elif y <= 40 and x >= 32 or 25 <= y < 32 and x >= 30: B[x, y] = c
            elif 41 <= y <= 44 and 32 <= x: J[x, y] = c
    return T, B, J, C_, Q
MORCEAUX = {f: _trier(f) for f in (3, 4)}
BOIS, OR = K.BOIS, [hx(c) for c in ('7a4408', 'b87414', 'e0a028', 'fcd45c', 'fff2b8')]


def arc(im, cx, cy, incl, corde, fleche, forme, charge=0, moitie=None):
    """Arc brûlé tenu en (cx, cy). corde : main qui tire, ou None. charge 0 à 3 : la braise gagne le bois, la cendre la flèche. moitie='bas' : il ne reste que la branche du bas."""
    p = im.load(); a = math.radians(incl); W = lambda x, y: (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)); f = 1 if corde else .72
    pts = [(-11, -23), (-9, -22), (-5, -19), (-2, -14), (0, -8), (.6, -2), (.6, 4), (0, 10), (-2, 16), (-5, 21), (-9, 24), (-11, 25)]
    if moitie == 'bas': pts = [(0, -5)] + pts[5:]
    if moitie == 'haut': pts = pts[:6]
    b = Toile(im.width, im.height); pts = [W(x * f + (0 if corde else -1), y * (1 if corde else 1.05)) for x, y in pts]; b.trait(pts, K.CHARBON[2], 2); m = b.op.copy(); b.px[m & ~np.roll(m, 1, 0) | m & ~np.roll(m, -1, 1)] = K.CHARBON[3]; b.px[m & ~np.roll(m, 1, 1)] = K.CHARBON[1]
    v = m & np.roll(m, 1, 1) & ((np.indices(m.shape)[0] % 7 < 4) if forme == 3 else m)                 # la veine de braise au cœur du bois
    b.px[v] = BRAISE[2]; b.px[v & (np.indices(m.shape).sum(0) % 5 == 0)] = BRAISE[3]
    if charge: b.px[m] = np.array(BRAISE)[np.clip((np.indices(m.shape).sum(0) // 2) % 3 + charge - 1, 0, 4)][m]
    b.trait([W(-1, 0 if moitie == 'bas' else -5), W(0, -3 if moitie == 'haut' else 5)], K.VERT[3], 2)
    for y in (-6, 6):
        if moitie != 'bas' or y > 0: u, v = W(0, y); [b.pt(round(u) + i, round(v), OR[2 + (i == 1)]) for i in (0, 1, 2)]
    b.contour(K.CHARBON[0] if not charge else BRAISE[0])
    if forme == 4:
        for y in [v for v in (-17, -12, 12, 17) if not (moitie == 'bas' and v < 0 or moitie == 'haut' and v > 0)]:
            u, v = W(-1.6 * abs(y) / 17 if corde else -1.4 * abs(y) / 17, y); b.pt(round(u) + 1, round(v), BRAISE[4]); b.pt(round(u) + 1, round(v) + 1, BRAISE[3])
    for x, y in ((0, -15), (1, 11), (-3, 19), (1, -9)):
        if moitie == 'bas' and y < 0 or moitie == 'haut' and y > 0: continue
        u, v = W(x, y)
        for i, j, c in ((0, 0, 1), (1, 0, 2), (1, -1, 3), (2, -1, 7), (2, -2, 8)) if forme == 4 else ((0, 0, 2), (1, -1, 3), (2, -1, 4), (2, -2, 7), (3, -2, 6), (1, 0, 1), (3, -1, 2)): b.pt(round(u) + i, round(v) + j, (K.CHARBON + BRAISE[1:])[c])      # éclats de bois brûlé, braise au bout
    for y, x in zip(*np.nonzero(b.op)): p[int(x), int(y)] = rgba(b.px[y, x])
    if moitie: return
    def ligne(q0, q1, c, c2=None):
        n = max(1, round(max(abs(q1[0] - q0[0]), abs(q1[1] - q0[1]))))
        for i in range(n + 1):
            x, y = round(q0[0] + (q1[0] - q0[0]) * i / n), round(q0[1] + (q1[1] - q0[1]) * i / n)
            if 0 <= x < im.width and 0 <= y < im.height: p[x, y] = rgba(c2 if c2 and i % 5 == 4 else c)
    c1, c2 = (BRAISE[4], BRAISE[3]) if charge or forme == 4 else (K.CORDE, K.CORDE2)
    if corde: ligne(pts[0], corde, c1, c2); ligne(pts[-1], corde, c1, c2)
    else: ligne(pts[0], pts[-1], c1, c2)
    if fleche and corde:
        ux, uy = cx - corde[0], cy - 1 - corde[1]; n = math.hypot(ux, uy) or 1; ux, uy = ux / n, uy / n; n = max(26, n + 7); t = [BRAISE[2], VIVE[5]] if charge else [BOIS[0], hx('dcb074')]
        ligne((corde[0], corde[1] + 1), (corde[0] + ux * n, corde[1] + 1 + uy * n), t[0]); ligne(corde, (corde[0] + ux * n, corde[1] + uy * n), t[1])
        for i in range(-1, 7):
            for j in range(-3, 4):
                if abs(j) <= (6 - i) * .55: x, y = round(corde[0] + ux * (n + i) - uy * j), round(corde[1] + uy * (n + i) + ux * j); 0 <= x < im.width and 0 <= y < im.height and p.__setitem__((x, y), rgba(VIVE[6 - abs(j)] if charge else K.ENCRE if abs(j) > (6 - i) * .55 - 1 else hx('eef4f8')))


def lame_cendre(a, x, y, angle, lon, t, large=3.2):
    """La lame de cendre qui prolonge l'arc brisé : cœur blanc, corps gris pâle, braise qui court au tranchant. a : tableau RGBA ou RGB."""
    r = math.radians(angle); ca, sa = math.cos(r), math.sin(r); n = int(lon) + 6; al = a.shape[2] == 4
    for i in np.arange(0, lon, .5):
        u = i / lon; w = large * (.75 + .5 * math.sin(math.pi * min(1, u * 1.2))) * (1 - u ** 3.2) * (1 + .10 * math.sin(i * .9 - t * 1.7)) + .2; dents = 1.6 * ((i + 2.3 * t) % 7 < 1.2) * (u < .85)
        for j in np.arange(-w - dents - 1, w + dents + 1.01, .5):
            q = abs(j) / (w + dents + .01); X, Y = round(x + i * ca - j * sa), round(y + i * sa + j * ca)
            if q > 1.35 or not (0 <= X < a.shape[1] and 0 <= Y < a.shape[0]): continue
            c = VIVE[6 if q < .28 else 4 if q < .5 else 3 if (i * 1.3 + 3 * j) % 5 < 3.4 else 2] if q < .76 else (BRAISE[3] if (i - 2.6 * t) % 13 < 5 else VIVE[1]) if q < 1 else VIVE[0]
            if q >= 1 and (a[Y, X, 3] if al else 0): continue
            a[Y, X] = (*c[:3], 255) if al else c[:3]


def L_(bassin=(0, 0), penche=0, tete=(0, 0), pieds=((42, 0, 0), (28, 0, 0)), arc=(54, 32), incl=6, tire=(30, 42), corde=False, fleche=False, arme='arc', vent=.4, phase=0, roule=0, lame=0, z=0): return dict(bassin=bassin, penche=penche, tete=tete, pieds=pieds, arc=arc, incl=lame + 90 if arme == 'lame' else incl, tire=tire, corde=corde, fleche=fleche, arme=arme, vent=vent, phase=phase, roule=roule, lame=lame, z=z)


POSES_L = {}
for _k in range(6):
    _p = [(52, 3, -15), (42, 0, 0), (28, 2, 45), (19, 12, 70), (27, 15, 40), (44, 11, 5)]; _s = math.sin(_k * math.pi / 3)
    POSES_L[f'court{_k}'] = L_(bassin=(0, (1, 2, -1)[_k % 3]), penche=5, pieds=(_p[_k], _p[(_k + 3) % 6]), arc=(52 + 2 * _s, 40), incl=38, tire=(27 - 5 * _s, 38 + 2 * _s), vent=1.6, phase=_k * 1.05)
_ass = ((50, 6, 0), (40, 4, 10))
POSES_L.update({
    'monte0': L_(bassin=(-2, 10), penche=5, pieds=((49, 3, 10), (43, 1, 10)), arc=(54, 27), incl=20, tire=(38, 40), vent=1.5, phase=0), 'monte1': L_(bassin=(-2, 9), penche=6, pieds=((49, 4, 10), (43, 2, 10)), arc=(54, 27), incl=20, tire=(38, 40), vent=1.7, phase=1.6),
    'saute': L_(bassin=(2, 0), penche=6, pieds=((52, 14, 10), (27, 12, 60)), arc=(56, 34), incl=0, tire=(33, 32), corde=True, fleche=True, vent=2, phase=1), 'saute1': L_(bassin=(2, 1), penche=3, pieds=((49, 12, 0), (30, 14, 50)), arc=(56, 33), incl=0, tire=(28, 38), vent=2.2, phase=2.5),
    'atterrit': L_(bassin=(0, 9), penche=6, tete=(0, 1), pieds=((50, 0, 0), (24, 0, 35)), arc=(55, 28), incl=14, tire=(28, 45), vent=-1.6, phase=1), 'freine': L_(bassin=(-2, 4), penche=-3, pieds=((49, 0, -18), (27, 0, 0)), arc=(53, 31), incl=15, tire=(36, 32), vent=-1.4, phase=1),
    'debout0': L_(arc=(53, 32), incl=10, tire=(28, 43), vent=.3, phase=0), 'debout1': L_(bassin=(0, 1), arc=(53, 32), incl=10, tire=(28, 43), vent=.5, phase=1.6), 'debout2': L_(bassin=(0, 1), arc=(53, 32), incl=10, tire=(28, 43), vent=.3, phase=3.2), 'debout3': L_(arc=(53, 32), incl=10, tire=(28, 43), vent=.5, phase=4.8),
    'hoche': L_(bassin=(0, 1), penche=2, tete=(1, 2), arc=(53, 33), incl=12, tire=(34, 36), vent=.4, phase=2), 'ordre': L_(penche=-1, arc=(53, 32), incl=10, tire=(19, 30), vent=.6, phase=1), 'garde0': L_(bassin=(0, 3), pieds=((47, 0, 0), (25, 0, 0)), arc=(55, 34), incl=8, tire=(43, 34), corde=True, fleche=True, vent=.5, phase=0), 'garde1': L_(bassin=(0, 4), pieds=((47, 0, 0), (25, 0, 0)), arc=(55, 34), incl=8, tire=(43, 34), corde=True, fleche=True, vent=.7, phase=1.6),
    'bande': L_(bassin=(-1, 2), penche=-1, pieds=((47, 0, 0), (25, 0, 0)), arc=(57, 30), incl=0, tire=(31, 29), corde=True, fleche=True, vent=.6, phase=1), 'lache': L_(bassin=(0, 2), penche=0, pieds=((47, 0, 0), (25, 0, 0)), arc=(57, 30), incl=-4, tire=(22, 29), vent=.9, phase=2),
    'charge0': L_(bassin=(-3, 7), penche=-1, pieds=((52, 0, 0), (19, 0, 0)), arc=(57, 28), incl=0, tire=(29, 28), corde=True, fleche=True, vent=.8, phase=0), 'charge1': L_(bassin=(-3, 7), penche=-1, pieds=((52, 0, 0), (19, 0, 0)), arc=(57, 28), incl=0, tire=(28, 28), corde=True, fleche=True, vent=1.4, phase=1.5), 'charge2': L_(bassin=(-3, 8), penche=-1, pieds=((52, 0, 0), (19, 0, 0)), arc=(57, 28), incl=0, tire=(28, 28), corde=True, fleche=True, vent=1.8, phase=3), 'charge3': L_(bassin=(-3, 8), penche=-1, pieds=((52, 0, 0), (19, 0, 0)), arc=(57, 28), incl=0, tire=(28, 28), corde=True, fleche=True, vent=1.5, phase=4.5),
    'decoche': L_(bassin=(-6, 8), penche=-5, tete=(-1, 0), pieds=((50, 0, -14), (15, 0, 0)), arc=(56, 28), incl=-10, tire=(18, 27), vent=-2.2, phase=2), 'decoche1': L_(bassin=(-6, 8), penche=-4, pieds=((50, 0, -8), (15, 0, 0)), arc=(56, 29), incl=-8, tire=(19, 30), vent=-1.4, phase=3.4),
    # corps à corps
    'plonge': L_(bassin=(3, 14), penche=11, tete=(2, 4), pieds=((54, 0, 0), (18, 0, 55)), arc=(56, 45), incl=70, tire=(30, 46), vent=2.2, phase=1), 'glisse': L_(bassin=(0, 15), penche=6, tete=(0, 3), pieds=((56, 2, -25), (24, 0, 45)), arc=(54, 41), incl=60, tire=(26, 48), vent=1.8, phase=2),
    'hop0': L_(bassin=(-2, 5), penche=3, pieds=((44, 0, 20), (28, 0, 25)), arc=(54, 31), incl=20, tire=(28, 44), vent=-.6, phase=0), 'hop1': L_(bassin=(-3, -1), penche=5, pieds=((46, 11, 10), (34, 14, 30)), arc=(55, 32), incl=6, tire=(40, 33), corde=True, fleche=True, vent=-1.8, phase=1),
    'bout': L_(bassin=(-1, 5), penche=-1, pieds=((49, 0, 0), (23, 0, 0)), arc=(56, 27), incl=-14, tire=(32, 32), corde=True, fleche=True, vent=.8, phase=2), 'boutl': L_(bassin=(-1, 5), penche=-2, pieds=((49, 0, 0), (23, 0, 0)), arc=(56, 27), incl=-16, tire=(21, 34), vent=1, phase=3),
    'salto0': L_(bassin=(0, 0), penche=8, pieds=((46, 13, 30), (36, 15, 50)), arc=(52, 44), incl=30, tire=(38, 46), vent=1.5, phase=0, roule=70), 'salto1': L_(bassin=(0, 0), penche=8, pieds=((46, 14, 30), (38, 15, 50)), arc=(52, 44), incl=30, tire=(38, 46), vent=1.5, phase=1, roule=165), 'salto2': L_(bassin=(0, 0), penche=6, pieds=((46, 14, 20), (36, 15, 40)), arc=(52, 44), incl=30, tire=(38, 46), vent=1.5, phase=2, roule=265),
    'pique': L_(bassin=(0, 0), penche=4, pieds=((46, 12, 0), (30, 15, 45)), arc=(54, 38), incl=38, tire=(33, 24), corde=True, fleche=True, vent=2.4, phase=2), 'piquel': L_(bassin=(0, 0), penche=3, pieds=((46, 12, 0), (30, 15, 45)), arc=(54, 38), incl=36, tire=(24, 26), vent=2.4, phase=3),
    'cede': L_(bassin=(-3, 3), penche=-6, tete=(-1, 0), pieds=((48, 5, -20), (22, 0, 0)), arc=(53, 26), incl=-22, tire=(26, 36), arme='bas', vent=-1.8, phase=1), 'vole': L_(bassin=(-2, 0), penche=-4, pieds=((50, 10, -20), (40, 7, -10)), arc=(52, 30), incl=-30, tire=(24, 32), arme='bas', vent=-2.4, phase=2, roule=-24),
    'genou0': L_(bassin=(-2, 14), penche=3, tete=(0, 2), pieds=((47, 0, 0), (19, 0, 50)), arc=(51, 44), incl=24, tire=(31, 46), arme='bas', vent=.3, phase=0), 'genou1': L_(bassin=(-2, 15), penche=3, tete=(0, 2), pieds=((47, 0, 0), (19, 0, 50)), arc=(51, 44), incl=24, tire=(31, 46), arme='bas', vent=.4, phase=1.6),
    'sourit0': L_(bassin=(-2, 13), penche=0, tete=(0, 0), pieds=((47, 0, 0), (19, 0, 50)), arc=(51, 44), incl=24, tire=(31, 46), arme='bas', vent=.3, phase=2), 'sourit1': L_(bassin=(-2, 14), penche=0, tete=(0, 0), pieds=((47, 0, 0), (19, 0, 50)), arc=(51, 44), incl=24, tire=(31, 46), arme='bas', vent=.4, phase=3.6),
    'dresse': L_(bassin=(-1, 7), penche=2, pieds=((46, 0, 0), (24, 0, 20)), arc=(51, 42), incl=18, tire=(30, 44), arme='bas', vent=.8, phase=1),
    'lum0': L_(bassin=(0, 1), pieds=((44, 0, 0), (27, 0, 0)), arc=(50, 41), incl=14, tire=(26, 43), arme='bas', vent=1, phase=0), 'lum1': L_(bassin=(0, 1), pieds=((44, 0, 0), (27, 0, 0)), arc=(50, 41), incl=14, tire=(26, 43), arme='bas', vent=1.5, phase=1.6), 'lum2': L_(bassin=(0, 0), pieds=((44, 0, 0), (27, 0, 0)), arc=(50, 41), incl=14, tire=(26, 43), arme='bas', vent=1.8, phase=3.2), 'lum3': L_(bassin=(0, 0), pieds=((44, 0, 0), (27, 0, 0)), arc=(50, 41), incl=14, tire=(26, 43), arme='bas', vent=1.4, phase=4.8),
    'lame0': L_(bassin=(0, 3), pieds=((47, 0, 0), (25, 0, 0)), arc=(53, 37), incl=24, tire=(28, 42), arme='lame', lame=-58, vent=1.2, phase=0), 'lame1': L_(bassin=(0, 3), pieds=((47, 0, 0), (25, 0, 0)), arc=(53, 37), incl=24, tire=(28, 42), arme='lame', lame=-57, vent=1.6, phase=1.6), 'lame2': L_(bassin=(0, 4), pieds=((47, 0, 0), (25, 0, 0)), arc=(53, 37), incl=24, tire=(28, 42), arme='lame', lame=-57, vent=1.4, phase=3.2),
    'elan0': L_(bassin=(-5, 10), penche=1, tete=(0, 1), pieds=((47, 0, 0), (17, 0, 25)), arc=(24, 42), incl=150, tire=(48, 38), arme='lame', lame=172, vent=1, phase=0), 'elan1': L_(bassin=(-5, 11), penche=1, tete=(0, 1), pieds=((47, 0, 0), (17, 0, 25)), arc=(24, 42), incl=150, tire=(48, 38), arme='lame', lame=172, vent=1.4, phase=1.6),
    'rue': L_(bassin=(3, 3), penche=9, tete=(1, 1), pieds=((55, 8, -10), (13, 9, 65)), arc=(27, 40), incl=160, tire=(46, 38), arme='lame', lame=176, vent=2.6, phase=2), 'choc': L_(bassin=(6, 6), penche=8, tete=(0, 1), pieds=((56, 0, 0), (20, 0, 50)), arc=(55, 30), incl=70, tire=(28, 36), arme='lame', lame=-10, vent=2.4, phase=3),
    # duel : roues, appuis, coups de pied, arc en bâton
    'roue0': L_(bassin=(0, 1), penche=-4, pieds=((52, 8, 0), (24, 10, 30)), arc=(54, 24), incl=20, tire=(24, 26), vent=1.6, phase=0, roule=-60), 'roue1': L_(bassin=(0, 1), penche=-2, pieds=((54, 9, 0), (22, 11, 20)), arc=(54, 22), incl=20, tire=(26, 22), vent=1.8, phase=1, roule=-150), 'roue2': L_(bassin=(0, 1), penche=0, pieds=((52, 10, 10), (24, 9, 20)), arc=(54, 24), incl=20, tire=(26, 24), vent=1.8, phase=2, roule=-245), 'roue3': L_(bassin=(0, 2), penche=3, pieds=((48, 6, 0), (28, 4, 20)), arc=(54, 28), incl=16, tire=(27, 34), vent=1.6, phase=3, roule=-325),
    'envers': L_(bassin=(0, 0), penche=4, pieds=((48, 13, 20), (33, 15, 50)), arc=(56, 30), incl=0, tire=(31, 30), corde=True, fleche=True, vent=1.6, phase=1, roule=128), 'enversl': L_(bassin=(0, 0), penche=4, pieds=((48, 13, 20), (33, 15, 50)), arc=(56, 30), incl=0, tire=(23, 30), vent=1.8, phase=2, roule=140),
    'perche0': L_(bassin=(0, -1), penche=1, pieds=((39, 0, 0), (35, 8, 40)), arc=(56, 25), incl=24, tire=(21, 26), vent=1.4, phase=0), 'perche1': L_(bassin=(0, 1), penche=2, pieds=((39, 0, 0), (34, 7, 40)), arc=(56, 27), incl=28, tire=(21, 28), vent=1.8, phase=1.6),
    'pied0': L_(bassin=(-2, 1), penche=-2, pieds=((46, 10, 20), (30, 0, 0)), arc=(50, 30), incl=20, tire=(27, 34), vent=.8, phase=0), 'pied1': L_(bassin=(3, 0), penche=-7, tete=(-1, 0), pieds=((59, 15, -50), (31, 0, 0)), arc=(47, 27), incl=40, tire=(20, 32), vent=2.2, phase=1.5),
    'cambre': L_(bassin=(2, 8), penche=-13, tete=(-3, 3), pieds=((50, 0, 0), (28, 0, 30)), arc=(46, 40), incl=60, tire=(16, 44), vent=-1.6, phase=1), 'vrille0': L_(bassin=(0, 0), penche=1, pieds=((40, 0, 20), (30, 9, 60)), arc=(56, 27), incl=10, tire=(21, 28), vent=2.6, phase=0), 'vrille1': L_(bassin=(0, -1), penche=0, pieds=((38, 0, 25), (32, 10, 60)), arc=(54, 25), incl=16, tire=(23, 26), vent=2.8, phase=1.6),
    'pare0': L_(bassin=(-1, 5), penche=-1, tete=(0, 1), pieds=((48, 0, 0), (22, 0, 0)), arc=(53, 25), incl=58, tire=(35, 27), vent=.9, phase=1), 'pare1': L_(bassin=(-3, 8), penche=-3, tete=(0, 2), pieds=((49, 0, -8), (20, 0, 0)), arc=(51, 26), incl=62, tire=(34, 28), vent=-1, phase=2.4), 'pareb': L_(bassin=(-1, 6), penche=0, pieds=((48, 0, 0), (22, 0, 0)), arc=(56, 36), incl=-10, tire=(34, 38), vent=1, phase=1),
    'fauche0': L_(bassin=(-2, 9), penche=2, pieds=((46, 0, 0), (22, 0, 20)), arc=(30, 44), incl=110, tire=(42, 40), vent=1, phase=0), 'fauche1': L_(bassin=(2, 11), penche=6, pieds=((52, 0, 0), (20, 0, 40)), arc=(57, 45), incl=84, tire=(32, 42), vent=2.2, phase=1.6),
    'terre0': L_(bassin=(-2, 15), penche=-6, tete=(-1, 1), pieds=((54, 1, -25), (44, 0, 0)), arc=(47, 46), incl=62, tire=(21, 46), vent=.2, phase=0), 'terre1': L_(bassin=(-2, 15), penche=-5, tete=(0, 1), pieds=((54, 1, -25), (44, 0, 0)), arc=(47, 46), incl=62, tire=(21, 46), vent=.3, phase=1.6),
    'vise0': L_(bassin=(-1, 3), penche=0, pieds=((48, 0, 0), (24, 0, 0)), arc=(57, 30), incl=0, tire=(34, 30), corde=True, fleche=True, vent=.9, phase=0), 'tirl': L_(bassin=(0, 3), penche=1, pieds=((48, 0, 0), (24, 0, 0)), arc=(57, 30), incl=-6, tire=(22, 30), vent=1.4, phase=1.6),
    'ciel0': L_(bassin=(-2, 6), penche=-3, tete=(-1, 0), pieds=((47, 0, 0), (22, 0, 0)), arc=(51, 19), incl=-62, tire=(38, 33), corde=True, fleche=True, vent=.8, phase=0), 'ciel1': L_(bassin=(-2, 6), penche=-4, tete=(-1, 0), pieds=((47, 0, 0), (22, 0, 0)), arc=(51, 18), incl=-62, tire=(33, 38), vent=1.3, phase=1.6),
    # duel des deux lames
    'ldroit0': L_(bassin=(0, 0), penche=0, pieds=((44, 0, 0), (28, 0, 0)), arc=(50, 37), incl=0, tire=(27, 40), arme='lame', lame=38, vent=.5, phase=0), 'ldroit1': L_(bassin=(0, 1), penche=0, tete=(0, 1), pieds=((44, 0, 0), (28, 0, 0)), arc=(50, 38), incl=0, tire=(27, 41), arme='lame', lame=41, vent=.7, phase=1.6), 'lsalue': L_(bassin=(0, 0), penche=1, tete=(0, 1), pieds=((44, 0, 0), (28, 0, 0)), arc=(47, 30), incl=0, tire=(41, 34), arme='lame', lame=-82, vent=.5, phase=1),
    'lhaut': L_(bassin=(-2, 2), penche=-4, pieds=((47, 0, 0), (24, 0, 15)), arc=(38, 20), incl=0, tire=(30, 24), arme='lame', lame=-128, vent=1.4, phase=0), 'ltaille': L_(bassin=(5, 6), penche=7, tete=(0, 1), pieds=((55, 0, 0), (21, 0, 45)), arc=(55, 34), incl=0, tire=(28, 38), arme='lame', lame=-8, vent=2.4, phase=1.6),
    'lbas': L_(bassin=(-2, 6), penche=0, pieds=((47, 0, 0), (21, 0, 10)), arc=(27, 43), incl=0, tire=(44, 40), arme='lame', lame=158, vent=1.4, phase=0), 'lleve': L_(bassin=(4, 2), penche=3, pieds=((53, 0, 0), (24, 0, 40)), arc=(56, 28), incl=0, tire=(26, 36), arme='lame', lame=-38, vent=2.2, phase=1.6),
    'lpare': L_(bassin=(-2, 6), penche=-1, pieds=((48, 0, 0), (21, 0, 0)), arc=(54, 36), incl=0, tire=(37, 34), arme='lame', lame=-70, vent=.9, phase=1), 'lverrou': L_(bassin=(3, 5), penche=5, pieds=((53, 0, 0), (20, 0, 38)), arc=(55, 33), incl=0, tire=(40, 34), arme='lame', lame=-52, vent=1.8, phase=0), 'lverrou1': L_(bassin=(3, 6), penche=5, pieds=((53, 0, 0), (20, 0, 38)), arc=(55, 33), incl=0, tire=(40, 34), arme='lame', lame=-49, vent=2.1, phase=1.6),
    'lvrille0': L_(bassin=(0, 0), penche=1, pieds=((40, 0, 20), (30, 9, 60)), arc=(56, 32), incl=0, tire=(21, 28), arme='lame', lame=4, vent=2.6, phase=0), 'lvrille1': L_(bassin=(0, -1), penche=0, pieds=((38, 0, 25), (32, 10, 60)), arc=(55, 31), incl=0, tire=(23, 26), arme='lame', lame=-6, vent=2.8, phase=1.6),
    'lsalto0': L_(bassin=(0, 0), penche=8, pieds=((46, 13, 30), (36, 15, 50)), arc=(52, 42), incl=0, tire=(38, 46), arme='lame', lame=20, vent=1.5, phase=0, roule=75), 'lsalto1': L_(bassin=(0, 0), penche=8, pieds=((46, 14, 30), (38, 15, 50)), arc=(52, 42), incl=0, tire=(38, 46), arme='lame', lame=0, vent=1.5, phase=1, roule=170), 'lsalto2': L_(bassin=(0, 0), penche=6, pieds=((46, 14, 20), (36, 15, 40)), arc=(50, 36), incl=0, tire=(38, 46), arme='lame', lame=-20, vent=1.5, phase=2, roule=265),
    'lplonge': L_(bassin=(2, 0), penche=6, pieds=((48, 13, 10), (28, 15, 55)), arc=(54, 34), incl=0, tire=(30, 30), arme='lame', lame=34, vent=2.4, phase=1), 'lvole': L_(bassin=(2, 0), penche=5, pieds=((50, 12, 0), (28, 14, 50)), arc=(56, 31), incl=0, tire=(26, 34), arme='lame', lame=-20, vent=2.4, phase=2), 'lhautv': L_(bassin=(0, 0), penche=-2, pieds=((48, 13, 10), (30, 14, 50)), arc=(37, 21), incl=0, tire=(29, 25), arme='lame', lame=-135, vent=2.2, phase=0),
    # la fin
    'percee0': L_(bassin=(2, 4), penche=3, tete=(0, 1), pieds=((50, 0, 0), (24, 0, 35)), arc=(56, 24), incl=80, tire=(27, 38), arme='lame', lame=-24, vent=.2, phase=0), 'percee1': L_(bassin=(2, 4), penche=3, tete=(0, 1), pieds=((50, 0, 0), (24, 0, 35)), arc=(56, 24), incl=80, tire=(27, 38), arme='lame', lame=-24, vent=.3, phase=1.6),
    'percee2': L_(bassin=(2, 5), penche=4, tete=(1, 2), pieds=((50, 0, 0), (24, 0, 35)), arc=(52, 38), incl=40, tire=(29, 42), arme='bas', vent=.2, phase=2.6), 'lachee': L_(bassin=(0, 6), penche=-1, tete=(-1, 1), pieds=((47, 0, 0), (25, 0, 25)), arc=(50, 44), incl=30, tire=(27, 43), arme='bas', vent=-.6, phase=3),
    'agen0': L_(bassin=(0, 15), penche=2, tete=(0, 2), pieds=((40, 0, 55), (20, 0, 60)), arc=(48, 46), incl=70, tire=(35, 36), arme='bas', vent=.2, phase=0), 'agen1': L_(bassin=(0, 16), penche=1, tete=(0, 1), pieds=((40, 0, 55), (20, 0, 60)), arc=(48, 46), incl=70, tire=(35, 36), arme='bas', vent=.3, phase=1.6),
    'tombe': L_(bassin=(-1, 13), penche=-4, tete=(-1, 1), pieds=((42, 2, 30), (30, 0, 50)), arc=(48, 42), incl=60, tire=(28, 42), arme='bas', vent=-.8, phase=2, roule=-42), 'gisante': L_(bassin=(0, 0), penche=0, pieds=((41, 2, 0), (33, 0, 0)), arc=(44, 48), incl=80, tire=(38, 36), arme=None, vent=0, phase=1, roule=-88),
})
_C = {'n': '1e0c10', 'm': '4a2418', 'p': 'fde4cc', 'b': 'fff6e8', 'i': '7a4c22', 'h': 'b8863e'}      # cil, sourcil, peau, blanc, iris (ombre et lumière)
_yL = lambda g, d: [(35 + i, 17 + j, _C[c]) for j, l in enumerate(g.split()) for i, c in enumerate(l) if c != '.'] + [(40 + i, 17 + j, _C[c]) for j, l in enumerate(d.split()) for i, c in enumerate(l) if c != '.']      # œil proche (4x5), œil lointain (2x5)
# Regards « grands et doux » choisis par Théo (26/12) : sourcil brun, cil noir, iris noisette en deux tons, blanc discret du côté du regard.
YEUX_L = {None: _yL('pmmm nnnb pnhb pihp pppp', 'pm nn nh ih pp'), 'plisse': _yL('mmpp nnnn pnhp pihp pppp', 'pm nn nh ih pp'), 'grand': _yL('mmmm nnnb bnhb bihb pppp', 'mm nn nh ih pp'),
          'clos': _yL('pppp pppp nppn pnnp pppp', 'pp pp np pn pp'), 'doux': _yL('pppp pnnp nppn pppp pppp', 'pp pn np pp pp'), 'ferme': _yL('mmpp pnnp ppnn pnnp pppp', 'pm pn np pn pp')}


_L = {}
def lisa(nom, forme=3, expr=None, charge=0, lame=0, t=0, blesse=0):
    """lame : longueur de la lame d'énergie (0 à 44). blesse : 1, la joue et le coin des lèvres ; 2, la tunique aussi."""
    k = nom, forme, expr, charge, lame, t, blesse
    if k in _L: return _L[k]
    T, B, J, C_, Q = MORCEAUX[forme]; q = lire(POSES_L, nom, ('incl', 'roule', 'lame')); im = Image.new('RGBA', (LL, LL)); p = im.load(); bx, by = OX + q['bassin'][0], OY + q['bassin'][1]; pen = q['penche']
    b = lambda x, y: (x + bx + round(pen * (43 - y) / 15), y + by + round(abs(pen) * max(0, 43 - y) / 60)); w, ph = q['vent'], q['phase']; tx, ty = b(0, 26)[0] + q['tete'][0], b(0, 26)[1] - 26 + q['tete'][1]
    flotte = lambda x, x0: round((-w * .30 * max(0, x0 - x)) + 1.4 * math.sin(x / 4 + ph) * min(1, max(0, x0 - x) / 10))
    def met(x, y, c):
        if 0 <= x < LL and 0 <= y < LL: p[x, y] = c
    plat = (lambda x, x0: x if x >= x0 else round(x0 - (x0 - x) * .22)) if nom == 'gisante' else (lambda x, x0: x)    # allongée : cape et cheveux étalés sous elle
    for (x, y), c in sorted(C_.items()): met(plat(x, 31) - x + x + bx + round(pen * (43 - y) / 15 if y < 43 else 0), min(SOL_L + 1, y + by + round(flotte(x, 28) * min(1, (y - 28) / 14))), c)
    main = lambda m, r: A.E.points(im, round(m[0]), round(m[1]), [(i, j, r[4 if j < 0 and i < 1 else 3 if j < 1 else 1]) for i in (-1, 0, 1) for j in (-1, 0, 1)])
    ma, mt = (q['arc'][0] + bx, q['arc'][1] + by), (q['tire'][0] + bx, q['tire'][1] + by); PF, PE, CU = A.PEAUF, A.PEAU, A.CUIR
    ep = b(41, 32); c = E.pli(ep, ma, 8, 8.6, -1 if ma[0] > ep[0] - 2 else 1); V.membre(im, [(*ep, 2.2), (*c, 1.9)], PF); V.membre(im, [(*c, 2.2), (*ma, 1.7)], CU)
    pied = lambda f: (OX + f[0], SOL_L - f[1] - 1, f[2])
    for h, f_, fond in ((39, q['pieds'][0], True), (34, q['pieds'][1], False)):
        ha, pi = (h + bx, 46 + by), pied(f_); EC.jambe(im, ha, pi, fond); r_ = math.radians(pi[2]); chev = (pi[0] - 4 * math.sin(r_), pi[1] - 3.4 * math.cos(r_)); g = A.E.pli(ha, chev, 5.7, 6.2, -1)         # revers dorés sous le genou
        A.E.points(im, round(g[0] + .1 * (chev[0] - g[0])), round(g[1] + .1 * (chev[1] - g[1])), [(i, 0, OR[(2, 3, 4, 3, 2)[i + 2] - (1 if fond else 0)]) for i in range(-2, 3)] + [(i, 1, rgba(VIVE[3 if i < 1 else 2] if forme == 4 else K.VERT[3 if i < 1 else 2])) for i in (-1, 0, 1)])
    for (x, y), c in J.items(): met(x + bx, y + by, c)
    for (x, y), c in B.items(): met(*b(x, y), c)
    if q['arme'] == 'arc': arc(im, *ma, q['incl'], mt if q['corde'] else None, q['fleche'], forme, charge)
    elif q['arme'] in ('bas', 'lame'): arc(im, *ma, q['incl'], None, False, forme, charge or (2 if lame else 0), 'bas')
    main(ma, PF)
    for (x, y), c in sorted(T.items()): met(plat(x, 29) + tx, y + ty + (flotte(x, 29) if x < 29 else 0), c)
    for x, y, c in YEUX_L[expr]: met(x + tx, y + ty, rgba(hx(c)))
    for x, y, c in ((35, 23, 1), (36, 22, 2), (37, 22, 2), (40, 23, 2), (40, 24, 1)) if blesse else (): met(x + tx, y + ty, rgba(hx(SANG[c])))      # une entaille sur la joue, un filet au coin des lèvres
    for x, y, c in ((37, 30, 1), (38, 30, 2), (39, 30, 1), (36, 31, 1), (37, 31, 2), (38, 31, 0), (39, 31, 2), (40, 31, 1), (37, 32, 1), (38, 32, 2), (39, 32, 1), (38, 33, 2), (39, 33, 1), (38, 34, 1), (38, 35, 1), (39, 35, 0), (38, 37, 0)) if blesse > 1 else (): met(*b(x, y), rgba(hx(SANG[c])))
    e = b(33, 31); c = E.pli(e, mt, 8, 8.6, 1); V.membre(im, [(*e, 2.4), (*c, 2.1)], PE); V.membre(im, [(*c, 2.3), (*mt, 1.7)], CU); main(mt, PE)
    for (x, y), c in Q.items(): met(*b(x, y), c)
    im = im.crop((0, 0, LL, HL)); a = np.array(im)
    rep = dict(main=ma, tire=mt, lame=q['lame'], torse=b(36, 36), tete=(37 + tx, 18 + ty)); pt = lambda d: (ma[0] + d * math.cos(math.radians(q['lame'])), ma[1] + d * math.sin(math.radians(q['lame']))); rep['pointe'] = pt(lame or 40)
    dl = q['lame']
    if q['roule']:
        im = tourner(im, q['roule'], CX_L, SOL_L - 22); a = np.array(im); ro = math.radians(q['roule']); tn = lambda v: (CX_L + (v[0] - CX_L) * math.cos(ro) - (v[1] - SOL_L + 22) * math.sin(ro), SOL_L - 22 + (v[0] - CX_L) * math.sin(ro) + (v[1] - SOL_L + 22) * math.cos(ro))
        ma = tn(ma); dl += q['roule']; pt = lambda d: (ma[0] + d * math.cos(math.radians(dl)), ma[1] + d * math.sin(math.radians(dl))); rep.update(main=ma, tire=tn(mt), torse=tn(rep['torse']), tete=tn(rep['tete']), pointe=pt(lame or 40), lame=dl)
    a = fini(Image.fromarray(a, 'RGBA'))
    if nom == 'gisante': ys = np.nonzero(a[..., 3])[0].max(); a = np.roll(a, SOL_L - ys, 0)
    if lame and q['arme'] == 'lame': lame_cendre(a, *pt(4), dl, lame, t); m = a.copy(); [m.__setitem__((round(ma[1]) + j, round(ma[0]) + i), rgba(PF[3 if j < 1 else 1])) for i in (-1, 0, 1) for j in (-1, 0, 1)]; a = m
    _L[k] = a, rep; return _L[k]


# ------------------------------------------------------------------ Elodie, forme 3 (la gardienne du Bosquet)
V.N = E.L; E3 = copie('elodie3', 'combat', 'elodie_combat.py'); _i3 = Image.open(f'{SPR}/elodie-f3.png').convert('RGBA'); _p3 = _i3.load(); _k3 = lambda x, y: '%02x%02x%02x' % _p3[x, y][:3]
_pris = lambda cond: {(x, y): _p3[x, y] for y in range(64) for x in range(64) if _p3[x, y][3] and cond(x, y, _k3(x, y))}
_CH = E3.CHEVEUX; _pe = ('fde4cc', 'c86a52', '7a3428', 'f4a07c', 'e08c70', 'a04c3c')
E3.TETE = _pris(lambda x, y, c: y <= 26 and (28 if y > 20 else 26) <= x <= 43 and not (x > 42 and y < 15) or 27 <= y <= 30 and 28 <= x < 34 and c in _CH)
E3.BUSTE = _pris(lambda x, y, c: 27 <= y <= 42 and 33 <= x <= 41 and c not in _CH and c not in _pe or 27 <= y <= 34 and 40 <= x <= 47 and c not in _CH or 28 <= y <= 33 and 31 <= x <= 33 and c not in _CH)
E3.JUPE = _pris(lambda x, y, c: 41 <= y <= 51 and 32 <= x <= 43 and c not in _pe and c not in _CH and not (y > 49 and x < 32))
MAN, FY, FX = 50, 13, 49                                          # du bout du manche au milieu du fer ; milieu du fer sur le sprite
E3.BOUT = 33; FER3 = {(x - FX, y - FY): _p3[x, y] for y in range(0, 27) for x in range(43, 63) if _p3[x, y][3] and not (y > 21 and x < 51) and not (y > 12 and x < 46)}
_H3 = {}
def hache3(angle, vif=0):
    """La grande hache de forme 3, autour du bout du manche."""
    if (angle, vif) not in _H3:
        n = 80; g = Image.new('RGBA', (n, n)); q = g.load(); ox, oy = 24, 62; M_ = E3.MANCHE
        for i in range(-6, E3.BOUT + 2):
            for d in (-1, 0, 1): q[ox + d, oy - i] = M_[0 if d == 1 or i == -6 else 1 if d == -1 else 2 if i % 7 else 3]
        for d in (-1, 0, 1): q[ox + d, oy + 6] = hx('d07c00') + (255,) if len(hx('d07c00')) == 3 else hx('d07c00')
        for (x, y), c in FER3.items(): q[ox + 1 + x, oy - E3.BOUT + y] = c
        a = math.radians(angle + 90)
        for _ in range(3): g = E.double(g)
        q = np.array(g); ca, sa = math.cos(a), math.sin(a); l = []
        for i in range(-56, 57):
            for j in range(-56, 57):
                u, v = int((i * ca + j * sa + ox + .5) * 8), int((-i * sa + j * ca + oy + .5) * 8)
                if 0 <= u < n * 8 and 0 <= v < n * 8 and q[v, u, 3]: l.append((i, j, tuple(int(k) for k in q[v, u])))
        _H3[angle, vif] = l
    return _H3[angle, vif]
E3.L, E3.H = 200, 150; E3.OX, E3.OY, E3.SOL, E3.CENTRE = 64, 76, 136, 100; CX_E, SOL_E = E3.CENTRE, E3.SOL; E3.E = E
_jambe = E3.jambe
def jambe3(im, hanche, pied, fond):
    _jambe(im, hanche, pied, fond); x, y, ang = pied; a = math.radians(ang); chev = (x - 4 * math.sin(a), y - 3.4 * math.cos(a)); g = A.E.pli(hanche, chev, 5.7, 6.2, -1)
    E.points(im, round(g[0]), round(g[1]), [(i, j, hx(c)) for i, j, c in ((-2, 0, '2c3a4c'), (-1, 0, '5c7088'), (0, 0, '8ea2b6'), (1, 0, '5c7088'), (-1, -1, '5c7088'), (0, -1, '3c4c60'), (-1, 1, '3c4c60'), (0, 1, '5c7088'), (1, 1, '2c3a4c'), (1, -1, '2c3a4c'), (0, 2, 'e0a020'))])
E3.jambe = jambe3
POSES_E = {**EC.POSES, **{k: v for k, v in A.POSES_E.items()},
    'lasse0': dict(bassin=(-1, 5), penche=4, tete=(0, 2), pieds=((46, 0, 0), (25, 0, 0)), bout=(40, 44), angle=-34, glisse=11, cheveux=(112, 20, 0)), 'lasse1': dict(bassin=(-1, 6), penche=5, tete=(0, 3), pieds=((46, 0, 0), (25, 0, 0)), bout=(40, 44), angle=-32, glisse=11, cheveux=(108, 20, .8)),
    'charge': dict(bassin=(1, 3), penche=6, pieds=((52, 4, -15), (22, 2, 45)), bout=(30, 28), angle=-160, glisse=9, cheveux=(195, -20, 2), jupe=-3, devant=False), 'charge1': dict(bassin=(1, 4), penche=6, pieds=((38, 0, 0), (34, 9, 50)), bout=(30, 28), angle=-157, glisse=9, cheveux=(200, -20, 3), jupe=-3, devant=False),
    'cogne': dict(bassin=(5, 5), penche=8, tete=(0, 1), pieds=((52, 0, 0), (23, 0, 45)), bout=(47, 26), angle=-20, glisse=8, cheveux=(205, -30, 2), jupe=-4),
    'bloqueh': dict(bassin=(-2, 6), penche=-3, tete=(-1, 1), pieds=((47, 0, 0), (22, 0, 0)), bout=(38, 24), angle=-22, glisse=16, cheveux=(75, 30, 2), jupe=2), 'bloqueh1': dict(bassin=(-3, 9), penche=-4, tete=(-1, 2), pieds=((47, 0, 0), (21, 0, 0)), bout=(38, 25), angle=-18, glisse=16, cheveux=(85, 30, 2.6), jupe=1),
    'bloqueb': dict(bassin=(-1, 4), penche=1, pieds=((47, 0, 0), (23, 0, 0)), bout=(41, 28), angle=-52, glisse=12, cheveux=(85, 30, 2), jupe=2), 'ouverte': dict(bassin=(-4, 4), penche=-6, tete=(-2, 0), pieds=((46, 4, -20), (20, 0, 0)), bout=(38, 18), angle=-118, glisse=10, cheveux=(40, 30, 3), jupe=3),
    'dos0': dict(bassin=(0, 8), penche=9, tete=(2, 3), pieds=((44, 2, 20), (38, 0, 30)), bout=(47, 46), libre=(52, 44), cheveux=(150, 20, 0), nue=True, roule=38), 'dos1': dict(bassin=(0, 7), penche=9, tete=(2, 3), pieds=((44, 3, 20), (38, 1, 30)), bout=(47, 46), libre=(52, 44), cheveux=(170, 10, 1.5), nue=True, roule=38),
    'tend0': dict(bassin=(0, 8), penche=-1, tete=(-1, 0), pieds=((44, 2, 20), (38, 0, 30)), bout=(30, 44), libre=(56, 26), cheveux=(40, 10, 0), nue=True), 'tend1': dict(bassin=(0, 7), penche=0, tete=(-1, 0), pieds=((44, 3, 20), (38, 1, 30)), bout=(30, 44), libre=(57, 25), cheveux=(30, 5, 1.5), nue=True),
    'paume': dict(bassin=(0, 8), penche=3, tete=(1, 3), pieds=((44, 2, 20), (38, 0, 30)), bout=(38, 44), libre=(50, 36), cheveux=(110, 20, 0), nue=True),
}
_E3 = {}
def elodie(nom, expr=None):
    k = nom, expr
    if k not in _E3:
        q = dict(POSES_E[nom]); nue, roule = q.pop('nue', False), q.pop('roule', 0); E3.hache = (lambda a, v=0: []) if nue else hache3
        im, rep = E3.pose(**q, expr=expr)
        if roule: im = tourner(im, roule, CX_E, SOL_E - 22)
        a = fini(im)
        if nom == 'couche': ys = np.nonzero(a[..., 3])[0].max(); a = np.roll(a, SOL_E - ys + 7, 0); a[SOL_E + 3:] = 0      # le dos au sol, le bras dans l'herbe
        _E3[k] = a, rep
    return _E3[k]
def hache_seule(angle):
    im = Image.new('RGBA', (110, 110)); a = math.radians(angle)
    for i, j, c in hache3(angle):
        x, y = 55 + i - round(18 * math.cos(a)), 55 + j - round(18 * math.sin(a))
        if 0 <= x < 110 and 0 <= y < 110: im.putpixel((x, y), c)
    return fini(im)
def demi_arc(angle, forme=3):
    im = Image.new('RGBA', (70, 70)); arc(im, 35, 45, 0, None, False, forme, 0, 'haut'); return fini(tourner(im, angle, 35, 35))
gauche = lambda a: a[:, ::-1]


if __name__ == '__main__':
    quoi = sys.argv[2] if len(sys.argv) > 2 else 'SLE'; l = []
    if 'S' in quoi: l += [(n, samson(n)[0], (0, 24, 220, 134)) for n in POSES_S]
    if 'L' in quoi: l += [(n, lisa(n, 4 if q['arme'] == 'lame' or n[:3] in ('lum',) else 3, lame=40 if q['arme'] == 'lame' else 0)[0], (0, 26, 170, 136)) for n, q in POSES_L.items()]
    if 'E' in quoi: l += [(n, elodie(n)[0], (10, 34, 190, 144)) for n in (*[k for k in list(POSES_E)[-17:]], 'combat0', 'vol', 'vol2', 'couche', 'assis', 'rampe0', 'rampe1')] + [('h', hache_seule(20), (0, 0, 110, 110)), ('a', demi_arc(30), (0, 0, 70, 70))]
    from PIL import ImageDraw
    n = 8; w = max(b[2] - b[0] for _, _, b in l); c = Image.new('RGB', (w * n, 112 * math.ceil(len(l) / n)), (128, 134, 128)); d = ImageDraw.Draw(c)
    for k, (nom, a, bt) in enumerate(l): im = Image.fromarray(a).crop(bt); c.paste(im, (k % n * w, k // n * 112), im); d.text((k % n * w + 2, k // n * 112), nom, fill=(0, 0, 0))
    c.save(sys.argv[1]); print(c.size)
