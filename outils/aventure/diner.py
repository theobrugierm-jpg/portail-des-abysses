"""Le dîner chez Elodie, en gros plan : la table servie et les quatre personnages autour (demande de Théo, 27/12/2026).
Image de 224 x 110 pixels, plus 74 rangées de sol dessous (gros plan). Personnages tirés des sprites validés, armes et objets retirés, bras redessinés.
Versions : diner (le repas, le père mange), diner-calme (il a posé sa cuillère), diner-leve (il est debout), diner-trace (l'empreinte sur la table, le père debout), diner-poing (il vient de taper sur la table),
diner-hache (Elodie a repris sa hache) et diner-baume (le pot de Christine),
aube-pierre et aube-baume (la table vide, le mot d'Elodie).
Gestes joués une fois avant la boucle (« entree » dans prologue.js) : film-pose (il pose sa cuillère), film-leve (il se lève), film-trace (Lisa trace la semelle)
et film-baume (Christine fait glisser le pot vers Elodie).
Deux courtes scènes : film-poing (il tape deux fois sur la table) et film-coffre (il sort chercher la hache et la donne à Elodie)
-> plateforme/films/diner-<nom>.webp, 12 images par seconde.
Usage : python3 outils/aventure/diner.py [version…] -> plateforme/img/aventure/<version>.png et <version>-animee.webp (16 images)"""
import os, subprocess, sys, tempfile
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); sys.path.insert(0, os.path.join(ICI, '..', 'mere-elodie'))
import decors_dialogue as DD
from decors_dialogue import *
import mere_elodie as ME
from PIL import ImageDraw
LG, HT, SOUS = 224, 126, 84; CX, CY, LF, HF = 0, 14, 224, 184      # dessin complet, puis cadrage final
SPR = os.path.join(ICI, '..', 'sprites-ia')
ARR, AVA = 84, 121                                             # bord arrière et bord avant de la table
hx = ME.hx
BRASSARD = [hx(c) for c in ('140909', '38201e', '643828', '945a34', 'c48a4c')]
CHAIR = [hx(c) for c in ('7a3428', 'c86a52', 'f4a07c', 'fde4cc', 'fde4cc')]
LAINE = [hx(c) for c in ('4a3028', '5e4030', '7e5a3c', '9a7450', 'b08a60')]
VERSIONS = ('diner', 'diner-calme', 'diner-leve', 'diner-trace', 'diner-poing', 'diner-hache', 'diner-baume', 'aube-pierre', 'aube-baume')


# ---------------- personnages ----------------
def ouvrir(nom): return Image.open(f'{SPR}/{nom}.png').convert('RGBA')


def effacer(im, garder):
    p = im.load()
    for y in range(64):
        for x in range(64):
            if p[x, y][3] and not garder(x, y): p[x, y] = (0, 0, 0, 0)
    return im


def main(im, x, y):
    ME.membre(im, [(x, y, 2.4), (x + 1, y, 2.2)], CHAIR)


def couche(im, miroir=False, souffle=0, taille=34):
    """Image 64 x 64 -> toile, origine en haut au milieu ; souffle = 1 : la tête et les épaules descendent d'un pixel."""
    a = np.array(im)
    if souffle: a[1:taille] = a[:taille - 1].copy(); a[0] = 0
    t = Toile(64, 64, 32, 0); t.a = a[:, ::-1].copy() if miroir else a; return t


def souffle(dec): return int(math.sin(2 * math.pi * (IMAGE_ / 32 + dec)) > .2)


def elodie(ecrit=False, geste=None):
    """geste : 'prend' = une main tendue vers son père, 'tient' = la hache dans la main du fond."""
    corps = effacer(ouvrir('elodie-f2'), lambda x, y: y < 43 and x < 47 and not (y > 35 and x > 42) and not (y > 36 and x < 31))
    bras = Image.new('RGBA', (64, 64))
    if geste == 'tient': ME.membre(bras, [(43, 34, 2.1), (45, 37, 1.9)], BRASSARD); main(bras, 46, 38)
    else: ME.membre(bras, [(44, 34, 2.1), (43, 38, 1.9)], BRASSARD); main(bras, 41, 40)
    if geste == 'prend': ME.membre(bras, [(28, 32, 2.4), (24, 36, 2)], BRASSARD); main(bras, 20, 36)
    elif ecrit: k = round(2 * math.sin(2 * math.pi * IMAGE_ / 8)); ME.membre(bras, [(28, 34, 2.4), (33 + k // 2, 40, 2)], BRASSARD); main(bras, 35 + k, 42)
    else:
        ME.membre(bras, [(28, 34, 2.4), (32, 39, 2)], BRASSARD); main(bras, 34, 40)
    return corps, bras


def lisa(leve, doigt=None, cache=0):
    """leve : 0 = main sur la table, 1 = tartine à la bouche ; cache : la main glisse au bord (.5), puis sous la table (1) ; doigt = (coude, main) quand elle trempe son doigt ou dessine sur la table."""
    s = ouvrir('lisa-f2'); clair = {hx('e4dcc0'), hx('c0b090')}; p0 = s.copy().load()
    corps = effacer(s, lambda x, y: y < 43 and x < 46 and not (x > 42 and p0[x, y] in clair) and not (y > 38 and x > 42))
    bras = Image.new('RGBA', (64, 64)); ME.membre(bras, [(43, 34, 2.1), (43, 38, 1.9)], BRASSARD); main(bras, 42, 40)
    if doigt: (cx, cy), (mx, my) = doigt; ME.membre(bras, [(27, 33, 2.4), (cx, cy, 2.2), (mx, my - 1, 1.9)], BRASSARD); main(bras, mx, my); ImageDraw.Draw(bras).line([mx, my + 2, mx, my + 4], fill=CHAIR[2]); return corps, bras
    if cache == 1: ME.membre(corps, [(27, 33, 2.4), (26, 39, 2.3), (29, 47, 1.9)], BRASSARD); return corps, bras      # dessinée derrière le plateau
    if cache: ME.membre(bras, [(27, 33, 2.4), (27, 36, 2.3), (29, 39, 1.9)], BRASSARD); main(bras, 30, 39); return corps, bras
    mx, my = round(33 + 4 * leve), round(40 - 12 * leve)
    ME.membre(bras, [(27, 33, 2.4), (29, 36, 2.3), (mx - 1, my + 1, 1.9)], BRASSARD); main(bras, mx, my)
    d = ImageDraw.Draw(bras); d.rectangle([mx - 1, my - 5, mx + 5, my - 2], fill=hx('8e5430')); d.rectangle([mx, my - 5, mx + 4, my - 3], fill=hx('f6dca0')); d.line([mx, my - 5, mx + 3, my - 5], fill=hx('fff4d0'))
    return corps, bras


def pere(debout=False, cuil=None):
    corps = effacer(ouvrir('pere-elodie'), lambda x, y: (y < 38 or debout) and x < 41 and not (34 < y < 42 and x < 25) and not (y > 32 and x > 38)); bras = Image.new('RGBA', (64, 64))
    if not debout:                                             # assis : cuisse vers la table, jambe raide devant
        j = Image.new('RGBA', (64, 64)); ME.membre(j, [(33, 38, 4), (47, 41, 3.6), (48, 54, 2.8)], LAINE); ME.membre(j, [(48, 52, 2.6), (46, 57, 2.4)], ME.BOTTE); j.alpha_composite(corps); corps = j
    if cuil is not None:                                       # cuil : 0 = la cuillère dans l'écuelle, 1 = à la bouche
        mx, my = round(43 - 4 * cuil), round(34 - 10 * cuil); ME.membre(bras, [(25, 26, 2.9), (30, 33, 2.7)], ME.LIN); ME.membre(bras, [(30, 33, 2.6), (mx - 2, my, 2)], ME.LIN)
        d = ImageDraw.Draw(bras); bx, by = round(mx + 5 - 7 * cuil), round(my + 3 - 8 * cuil); d.line([mx, my, bx, by], fill=hx('c89250')); d.rectangle([bx - 1, by - 1, bx + 1, by], fill=hx('e4b878')); main(bras, mx, my); return corps, bras
    ME.membre(bras, [(25, 26, 2.9), (27, 33, 2.8)], ME.LIN); ME.membre(bras, [(27, 33, 2.6), (35, 41 if debout else 35, 2)], ME.LIN); main(bras, 37, 42 if debout else 35)
    return corps, bras


# bras du père debout : coude, puis main
GESTES = dict(table=((27, 33), (37, 42)), arme=((33, 30), (42, 27)), leve=((36, 23), (43, 15)), frappe=((31, 34), (38, 42)), tend=((31, 32), (38, 34)))


def pere_debout(geste):
    corps, _ = pere(True); bras = Image.new('RGBA', (64, 64)); (cx, cy), (mx, my) = GESTES[geste]
    ME.membre(bras, [(25, 26, 2.9), (cx, cy, 2.7)], ME.LIN); ME.membre(bras, [(cx, cy, 2.6), (mx - 1.5, my - (0 if geste in ('table', 'tend') else -1), 2)], ME.LIN)
    if geste in ('table', 'tend'): main(bras, mx, my)
    else: ME.membre(bras, [(mx, my, 2.9), (mx + 1, my, 2.7)], CHAIR)          # poing fermé
    return corps, bras


def pere_marche(pas):
    """Il boite, appuyé sur sa canne ; pas = 0 à 3."""
    s = ouvrir('pere-elodie'); im = Image.new('RGBA', (64, 64)); bas = 50; d = (0, 2, 0, -2)[pas]
    pieds = s.crop((0, bas, 64, 64)); g, dr = pieds.crop((0, 0, 31, 14)), pieds.crop((31, 0, 40, 14))
    im.paste(g, (d, bas), g); im.paste(dr, (31 - d, bas), dr); c = s.crop((40, bas, 64, 64)); im.paste(c, (40, bas), c)
    h = s.crop((0, 0, 64, bas + 1)); im.paste(h, (0, pas % 2), h); return im


def hache(miroir=False):
    """La hache d'Elodie tenue droite ; origine = la main."""
    t = Toile(40, 44, 20, 32); f = ouvrir('elodie-f2').crop((47, 22, 60, 36)); a = np.array(f); bois = (a[..., 0].astype(int) > a[..., 2].astype(int) + 20); a[bois] = 0
    t.rect(-1, -22, 1, 6, hexa('1c0e08')); t.rect(0, -21, 0, 5, hexa('a06a34')); k = Toile(13, 14, 0, 0); k.a = a; t.coller(k, -2, -24)
    if miroir: t.a = t.a[:, ::-1].copy(); t.ox = t.w - 1 - t.ox
    return t


# ---------------- les deux courtes scènes : une ligne par image ----------------
def jeu_poing():
    """Deux coups : le bras monte, tient en l'air, tombe d'un coup ; la vaisselle saute, tout le monde sursaute."""
    b = dict(geste='table'); m = dict(geste='arme'); l = dict(geste='leve', dy=-1); f = dict(geste='frappe', dx=1, dy=1)
    return [b, b, m, l, l, l, {**f, 'saut': 3, 'peur': 1, 'secousse': 1}, {**f, 'saut': 2, 'peur': 1, 'secousse': -1}, {**f, 'peur': 1}, f, m, l, l, l, l,
            {**f, 'saut': 5, 'peur': 2, 'secousse': 2, 'gouttes': 1}, {**f, 'saut': 5, 'peur': 2, 'secousse': 2, 'gouttes': 2}, {**f, 'saut': 3, 'peur': 2, 'secousse': -1, 'gouttes': 3}, {**f, 'saut': 1, 'peur': 2, 'secousse': 1, 'gouttes': 4}, {**f, 'peur': 1}, {**f, 'peur': 1}, f, {**f, 'cache': .5}] + [{**f, 'cache': 1}] * 3


def jeu_coffre():
    """Il prend sa canne, sort du champ, revient la hache à la main et la tend à Elodie."""
    f = dict(geste='frappe', dx=1, dy=1); va = [dict(marche=i % 4, x=47 - round(i * 70 / 17), vers=-1) for i in range(18)]; revient = [dict(marche=i % 4, x=-23 + round(i * 70 / 17), vers=1) for i in range(18)]
    tend = dict(geste='tend', hache=(56, 97)); prend = dict(geste='tend', dx=4, elodie='prend', hache=(64, 91)); fin = dict(geste='table', elodie='tient')
    return [f, f, dict(geste='table'), dict(geste='table')] + va + [dict(absent=True)] * 9 + revient + [tend, tend, tend, prend, prend, prend, dict(geste='table', elodie='prend', hache=(66, 86)), dict(geste='table', hache=(80, 84)), dict(geste='table', hache=(90, 84))] + [fin] * 6


def jeu_pose():
    """La cuillère redescend de la bouche, se pose près de l'écuelle ; la main reste à plat."""
    return [{}] * 22 + [dict(cuil=u) for u in (1, 1, 1, .8, .5, .2, 0, 0)] + [dict(cuil=None)] * 2


def jeu_leve():
    """Elodie raconte ; au dernier mot, il s'appuie sur la table et se lève, sans sa canne."""
    return [{}] * 24 + [dict(assis=(1, -2)), dict(assis=(1, -5)), dict(geste='table', dy=5), dict(geste='table', dy=3), dict(geste='table', dy=1), dict(geste='table', dy=-1), dict(geste='table'), dict(geste='table')]


def jeu_trace():
    """Lisa écarte le fromage, trempe un doigt dans son verre, dessine la semelle, puis pose les trois clous."""
    g = dict(geste='table'); trempe = dict(doigt=((21, 41), (18, 48)), dl=0); L_ = lambda x, y, e: dict(g, doigt=((26, 42), (x, y)), dl=8, empreinte=e)
    return [dict(g, empreinte=0, fromage=0), dict(g, empreinte=0, fromage=1, doigt=((28, 42), (32, 47)), dl=6), dict(g, empreinte=0, fromage=2, doigt=((28, 40), (32, 44)), dl=3)] + [dict(g, **trempe, empreinte=0)] * 4 + \
        [L_(30, 50, 1), L_(35, 51, 1), L_(39, 52, 2), L_(35, 52, 2), L_(30, 51, 3), L_(25, 51, 3), L_(20, 51, 4), L_(22, 52, 4), L_(36, 51, 4)] + [L_(41, 52, 5), L_(41, 50, 5), L_(35, 50, 6), L_(35, 49, 6), L_(35, 53, 7), L_(35, 50, 7)] + [dict(g, doigt=((27, 40), (32, 44)), dl=4), g, g]


def jeu_baume():
    """Christine sort le pot, le pose et le fait glisser jusqu'à Elodie."""
    f = POSES['diner-poing']; c = lambda b, p: dict(f, christine=b, pot=p)
    return [c(((27, 33), (30, 40)), None)] * 3 + [c(((28, 32), (37, 30)), (170, 107)), c(((29, 32), (40, 31)), (166, 109)), c(((31, 33), (43, 34)), (162, 113)), c(((31, 33), (43, 34)), (162, 113)), c(((32, 33), (45, 34)), (156, 114))] + \
        [c(((32, 33), (46, 34)), (x, 114 + round((156 - x) / 11))) for x in (148, 139, 130, 122, 116, 112)] + [c(((29, 33), (40, 35)), (111, 118))] + [c(None, (111, 118))] * 2


FILMS = dict(poing=jeu_poing, coffre=jeu_coffre, pose=jeu_pose, leve=jeu_leve, trace=jeu_trace, baume=jeu_baume); POSES = {'diner-leve': dict(geste='table'), 'diner-trace': dict(geste='table'), 'diner-baume': dict(geste='frappe', dx=1, dy=1), 'diner-poing': dict(geste='frappe', dx=1, dy=1), 'diner-hache': dict(geste='table', elodie='tient')}


CACHE = ('diner-poing', 'diner-hache', 'diner-baume', 'film-coffre', 'film-baume')          # Lisa garde sa main sous la table (Théo, 29/12/2026)


def christine(geste=None):
    corps = ME.dessine(False, False); efface = effacer(corps, lambda x, y: y < 41 and not (y > 33 and x < 27) and not (x > 42 and y > 22))
    j = Image.new('RGBA', (64, 64)); ME.membre(j, [(33, 38, 4.4), (47, 41, 4), (48, 53, 2.8)], ME.TOILE); ME.membre(j, [(48, 50, 3), (46, 57, 2.4)], ME.BOTTE); j.alpha_composite(efface)
    bras = Image.new('RGBA', (64, 64)); (cx, cy), (mx, my) = geste or ((27, 33), (37, 35)); ME.membre(bras, [(24, 27, 2.6), (cx, cy, 2.5), (mx - 2, my, 2)], ME.PEAU); ME.grille(bras, 18, 18, '\n'.join(ME.BRAS.strip('\n').split('\n')[:9])); main(bras, mx, my)
    return j, bras


def chaise_cote():
    """Chaise vue de côté, dossier à gauche."""
    t = toile(24, 50); b = R['bois']
    for x, y0 in ((-9, -44), (6, -17)): t.rect(x, y0, x + 2, 0, b[3]); t.rect(x, y0, x, 0, b[5]); t.rect(x + 2, y0, x + 2, 0, b[1])
    t.rect(-9, -19, 9, -16, b[4]); t.rect(-9, -19, 9, -19, b[5]); t.rect(-9, -15, 9, -15, b[1]); t.rect(-7, -7, 6, -6, b[2]); return t.contour()


# ---------------- la table ----------------
def ecuelle(t, x, y, plein=None, c='brune'):
    """Écuelle de gros plan : 15 pixels de large."""
    t.ombrer(ell(t, x + 1, y + 1, 9, 4), .3); t.peindre(ell(t, x, y - 1, 7, 4.4) & (t.Y > y - 3), tons(c, .55 - (t.X - x) * .03)); t.peindre(ell(t, x, y - 3, 7.6, 3.4), R[c][5]); t.peindre(ell(t, x, y - 3, 6.2, 2.4), R[c][1])
    if plein:
        t.peindre(ell(t, x, y - 2.6, 5.8, 2), hexa(plein)); [t.rect(x + i, y - 3 + j, x + i + 1, y - 3 + j, hexa(q)) for i, j, q in ((-4, 0, 'e8893a'), (0, 1, '8dbf52'), (2, -1, 'f2d28a'), (-1, -1, 'e8893a'))]


def marmite(t, x, y):
    t.ombrer(ell(t, x + 2, y + 1, 17, 5), .35); q = ell(t, x, y - 7, 14, 9) & (t.Y > y - 13); t.peindre(q, tons('cuivre', np.clip(.56 - (t.X - x) * .025 - (t.Y - y + 7) * .02, 0, .99)))
    t.peindre(ell(t, x, y - 13, 15, 4.6), R['cuivre'][5]); t.peindre(ell(t, x, y - 13, 13, 3.4), R['cuivre'][1]); t.peindre(ell(t, x, y - 12.4, 12, 2.6), hexa('c8742c'))
    for i, j, c in ((-8, 0, 'e8893a'), (-3, -1, 'f2d28a'), (2, 1, '8dbf52'), (6, 0, 'e8893a'), (-5, 1, '8dbf52')): t.rect(x + i, y - 13 + j, x + i + 2, y - 13 + j, hexa(c))
    t.ligne(x + 7, y - 13, x + 15, y - 24, R['bois'][4], 2); t.ligne(x + 7, y - 14, x + 14, y - 24, R['neuf'][5])                                    # la louche
    for s in (-1, 1): t.rect(x + s * 15 - 1, y - 11, x + s * 15 + 1, y - 8, R['cuivre'][2])


def pain(t, x, y):
    t.rect(x - 17, y - 3, x + 17, y + 1, R['bois'][4]); t.rect(x - 17, y - 3, x + 17, y - 3, R['bois'][5]); t.rect(x - 17, y + 2, x + 17, y + 2, R['bois'][1]); t.rect(x - 21, y - 2, x - 17, y, R['bois'][4])
    m = ell(t, x - 4, y - 6, 11, 6) & (t.Y < y); t.peindre(m, tons('laiton', np.clip(.60 - (t.X - x + 4) * .02 - (t.Y - y + 6) * .07, 0, .99)))
    for i in (-9, -4, 1): t.ligne(x + i - 1, y - 10, x + i + 2, y - 5, R['laiton'][5]); t.ligne(x + i, y - 10, x + i + 3, y - 5, R['cuivre'][2])
    t.peindre(ell(t, x + 6, y - 5, 2.6, 5), R['cuivre'][3]); t.peindre(ell(t, x + 6.5, y - 5, 1.8, 4), hexa('f6e2b0'))
    for i in (0, 1): t.peindre(ell(t, x + 11 + i * 3, y - 1 - i, 4, 2), R['cuivre'][3]); t.peindre(ell(t, x + 11 + i * 3, y - 1.6 - i, 3, 1.3), hexa('f6e2b0'))


def gobelet(t, x, y): t.ombrer(ell(t, x + 1, y, 5, 2), .3); t.rect(x - 3, y - 7, x + 3, y, R['bois'][3]); t.rect(x - 3, y - 7, x - 2, y, R['bois'][5]); t.rect(x + 3, y - 6, x + 3, y, R['bois'][1]); t.rect(x - 3, y - 4, x + 3, y - 4, R['fer'][4]); t.rect(x - 2, y - 8, x + 2, y - 7, R['bois'][1]); t.rect(x - 1, y - 7, x + 1, y - 7, hexa('8a4a3a'))


def cuillere(t, x, y, s=1): t.ligne(x, y, x + 7 * s, y - 2, R['neuf'][5]); t.peindre(ell(t, x + 9 * s, y - 2, 2.4, 1.6), R['neuf'][4])


def fromage(t, x, y): t.ombrer(ell(t, x + 1, y + 1, 12, 4), .3); meule_f(t, x, y, 10, 6, 'or', True)


def empreinte(t, x, y, n=7):
    """La semelle tracée au doigt mouillé : trois clous en triangle. n = où en est le dessin : 1 à 4 le contour, 5 à 7 les clous."""
    vu = t.X < x - 17 + 12 * n if n < 4 else t.X > -1
    a = ((t.X - x + 5) / 11.) ** 2 + ((t.Y - y) / 6.) ** 2; b = ((t.X - x - 13) / 5.) ** 2 + ((t.Y - y) / 4.6) ** 2; enc = hexa('6e4426')
    for e, k in ((a, .74), (b, .50)): t.peindre((e < 1) & (e > k) & vu, enc); t.peindre((e < 1) & (e > k) & (t.Y > y + 3) & vu, hexa('b4c8d0'))
    for i, j in ((-11, 0), (-4, -2), (-4, 2))[:max(0, n - 4)]: t.rect(x + i, y + j - 1, x + i + 1, y + j, hexa('2c1410'))


def baume(t, x, y): t.peindre(ell(t, x, y, 10, 3), R['lin'][4]); t.peindre(ell(t, x, y - 1, 9, 2.4), R['lin'][5]); t.peindre(ell(t, x, y - 5, 5, 4.6), tons('drapvert', np.clip(.62 - (t.X - x) * .06, 0, .99))); t.rect(x - 4, y - 11, x + 4, y - 9, R['lin'][4]); t.rect(x - 4, y - 11, x + 4, y - 11, R['lin'][5]); t.rect(x - 4, y - 8, x + 4, y - 8, R['rougeet'][3])


def plateau(t):
    """La table : plateau en légère perspective, chemin de table, tranche et pieds."""
    for x in (55, 162): bois_tex(t, t.boite(x, AVA + 5, x + 8, AVA + 28), 'bois', x, 9, True, .42); t.rect(x, AVA + 5, x, AVA + 28, R['bois'][5]); t.rect(x + 8, AVA + 5, x + 8, AVA + 28, R['bois'][0])
    q = t.poly([(57, ARR), (167, ARR), (177, AVA), (47, AVA)]); bois_tex(t, q, 'neuf', 4, 9, False, .52); t.rect(57, ARR, 167, ARR, R['neuf'][5])
    n = q & (t.Y > 96) & (t.Y < 111); t.peindre(n, tons('lin', .74 - (alea(t.X, t.Y, 3) > .9) * .08 + np.where(np.mod(t.X, 7) < 1, -.07, 0))); t.peindre(n & ((t.Y == 98) | (t.Y == 109)), R['rougeet'][3])
    t.rect(47, AVA, 177, AVA, R['neuf'][5]); t.rect(47, AVA + 1, 177, AVA + 6, R['neuf'][2]); t.rect(47, AVA + 6, 177, AVA + 6, R['neuf'][0]); t.rect(47, AVA + 1, 47, AVA + 6, R['neuf'][4])


def penchee(s, a, m, x, y):
    """Lisa se penche au-dessus de la table : son buste passe devant le plateau."""
    c = couche(a, m); c.a[39:] = 0; s.poser(c, x, y, 484)


def scene(v, jeu=None):
    jeu = jeu or POSES.get(v, {}); peur = jeu.get('peur', 0)
    s = Scene(); t = s.t; aube = v.startswith('aube'); mur = 78; mange = v in ('diner', 'film-pose'); trace = not mange and v not in ('diner-calme', 'diner-leve', 'film-leve') and not aube; marque = jeu.get('empreinte', 7 if trace else 0)
    s.plancher(0, mur, LG, HT + SOUS, 4); s.mur_face(0, LG, mur, mur, 4, 56)
    fenetre_int(t, 28, 52, 28, 28, 'rougeet'); t.ombrer(t.boite(14, 24, 42, 51) & (t.a[..., 1] > t.a[..., 0]) , .74, (14, 18, 52)); [t.pt(x, y, hexa('dfe8ff')) for x, y in ((24, 28), (33, 31), (27, 34), (22, 40))]
    etagere(t, 158, 178, 34, 2)
    bois_tex(t, t.boite(190, 20, 216, mur), 'bois', 3, 7, True, .5); [t.rect(a, 18, b, mur, R['poutre'][3]) for a, b in ((186, 189), (217, 220))]; t.rect(186, 16, 220, 19, R['poutre'][4]); t.rect(190, 30, 216, 32, R['fer'][3]); t.rect(190, 62, 216, 64, R['fer'][3]); t.rect(193, 48, 195, 52, R['laiton'][4])
    s.poser(cheminee_ouverte(70, 60), 112, mur + 6, 1); s.poser(tas_buches(3, 3), 62, mur + 3, 0)
    if v == 'aube-pierre': k = toile(26, 14); k.peindre(ell(k, 0, -1, 10, 3), R['lin'][5]); k.rect(-7, -5, 7, -2, R['fer'][3]); k.rect(-7, -5, 7, -5, R['fer'][5]); s.poser(k.contour(), 138, 67, 2)
    if v == 'aube-baume': k = toile(28, 18); baume(k, 0, 0); s.poser(k.contour(), 172, mur + 11, 2)
    # sous la table et devant : tapis, chien endormi, banc
    t.coller(tapis_long(150, 50, 'rougeet', 'lin'), 112, 186)
    s.poser(chien_couche(), 74, 190); s.poser(banc_long(64), 150, 196)
    c1, c2 = chaise_cote(), chaise_cote(); c2.a = c2.a[:, ::-1].copy(); c2.ox = c2.w - 1 - c2.ox; s.poser(c1, 44, 133, 90); s.poser(c2, 180, 133, 90)
    # derrière la table
    bras = []
    if aube: (a, b), x = elodie(True), 104; s.poser(couche(a, False, souffle(0)), x, 47, 60); bras.append((couche(b), x, 47))
    else:
        u = max(0, math.sin(2 * math.pi * (IMAGE_ / 32 - .12))) ** .5 if mange or v == 'diner-calme' else 0
        for (a, b), x, y, m, d in ((elodie(geste=jeu.get('elodie')), 82 + peur - (3 if jeu.get('elodie') == 'prend' else 0), 47 - peur // 2, False, 0), (lisa(round(u * 3) / 3, jeu.get('doigt'), jeu.get('cache', int(v in CACHE))), 143 + peur, 47 - peur // 2 + jeu.get('dl', 0), True, .3)): penchee(s, a, m, x, y) if m and jeu.get('dl', 0) > 5 else None; s.poser(couche(a, m, souffle(d)), x, y, 60); bras.append((couche(b, m), x, y))
    # la table et ce qu'elle porte
    p = Toile(LG, 170, 0, 0); plateau(p); nu = p.a.copy()
    if aube:
        cruche(p, 74, 100, 'drapbleu', 14); gobelet(p, 148, 106); bougie(p, 138, 104, 8)
        p.ombrer(p.poly([(106, 97), (128, 95), (130, 106), (107, 108)]), .3); p.peindre(p.poly([(105, 96), (127, 94), (129, 104), (106, 106)]), R['lin'][5]); [p.ligne(108, 98 + i * 3, 123 - i * 3, 97 + i * 3, hexa('4a3a4a')) for i in range(3)]
    else:
        if marque: empreinte(p, 143, 114, marque); nu = p.a.copy()
        if not trace or 'fromage' in jeu: fromage(p, 143 + 2 * jeu.get('fromage', 0), 118 - 8 * jeu.get('fromage', 0))
        marmite(p, 112, 103); pain(p, 83, 117); pot = jeu.get('pot') or (v == 'diner-baume' and (111, 118)); pot and baume(p, *pot)
        ecuelle(p, 87, 98, 'c8742c'); ecuelle(p, 134, 99, None); ecuelle(p, 134, 96, 'c8742c'); ecuelle(p, 65, 109, 'c8742c'); ecuelle(p, 159, 109, 'c8742c')
        gobelet(p, 71, 98); gobelet(p, 158, 97); bougie(p, 127, 117, 9); None if mange else cuillere(p, 56, 116); cuillere(p, 168, 116, -1)
        if jeu.get('saut'):                                    # le coup de poing : la vaisselle saute, la table ne bouge pas
            n = jeu['saut']; k = Toile(LG, 170, 0, 0); k.a = p.a.copy(); k.a[(p.a == nu).all(-1)] = 0; p.a = nu; p.coller(k, 0, -n)
        if jeu.get('gouttes'):
            u = jeu['gouttes']; [p.rect(112 + dx * u, 88 - round(h * u - 1.6 * u * u), 113 + dx * u, 89 - round(h * u - 1.6 * u * u), hexa('e8893a')) for dx, h in ((-5, 7), (-3, 9), (2, 10), (5, 7), (7, 5))]
    s.poser(p.contour(), 0, 0, 200)
    if not aube:
        def cote(c, x, y):                                     # en bout de table : le buste passe devant le plateau, les jambes dessous
            haut = Toile(64, 64, 32, 0); haut.a[:34] = c.a[:34]; s.poser(c, x, y, 100); s.poser(haut, x, y, 484)
        if 'marche' in jeu:
            x = jeu['x']; s.poser(couche(pere_marche(jeu['marche']), jeu['vers'] < 0), x, 63, 100)
            if jeu['vers'] > 0: s.poser(hache(True), x - 10, 102 + jeu['marche'] % 2, 99)
        elif not jeu.get('absent'):
            debout = 'geste' in jeu; x, y = (47 + jeu.get('dx', 0), 63 + jeu.get('dy', 0)) if debout else (45, 75)
            x, y = x + jeu.get('assis', (0, 0))[0], y + jeu.get('assis', (0, 0))[1]; cu = jeu.get('cuil', (max(0, math.sin(2 * math.pi * (IMAGE_ / 32 + .3))) ** .5 if mange else None))
            a, b = pere_debout(jeu['geste']) if debout else pere(cuil=cu); cote(couche(a, False, souffle(.55), 30), x, y); bras.append((couche(b), x, y))
        a, b = christine(jeu.get('christine')); cote(couche(a, True, souffle(.8), 30), 179 + peur, 75); bras.append((couche(b, True), 179 + peur, 75))
        if not ('marche' in jeu or jeu.get('absent')): k = toile(12, 60); k.ligne(-3, 0, 2, -46, R['neuf'][2], 2); k.ligne(-3, -46, 4, -47, R['neuf'][3], 3); s.poser(k.contour(), 30, 140, 95)     # la canne, posée contre sa chaise
    h = jeu.get('hache') or (jeu.get('elodie') == 'tient' and (96, 85))
    if h: s.poser(hache(), *h, 484.5)
    for b, x, y in bras: s.poser(b, x, y, 485)
    if jeu.get('saut', 0) > 2:                                 # éclat autour du poing
        k = toile(40, 30); [k.ligne(round(math.cos(q) * 5), round(math.sin(q) * 4) - 6, round(math.cos(q) * (7 + jeu['saut'])), round(math.sin(q) * (6 + jeu['saut'] * .7)) - 6, hexa('fff4d0')) for q in (-2.4, -1.6, -.8, 0, .7)]; s.poser(k, 56, 112, 486)
    return s


def eclairer(im, aube):
    """Le soir : pièce sombre et bleutée, lumière chaude du feu et des bougies, en paliers tramés."""
    a = np.asarray(im).astype(np.int32); Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; tr = BAYER[Y % 4, X % 4] / 16; f = .03 * math.sin(2 * math.pi * IMAGE_ / 16)
    feux = ((112, 66, 80, .55), (136, 94, 80, .7)) if aube else ((112, 66, 120, .75), (98, 98, 95, .6), (127, 104, 95, .6))
    l = sum(k * np.clip(1 - np.hypot(X - x, (Y - y) * 1.1) / (r * (1 + f)), 0, 1) for x, y, r, k in feux); l = np.floor(np.clip(l, 0, 1) * 9 + tr) / 9
    sombre = np.array([104, 108, 160] if aube else [146, 128, 158]); chaud = np.array([268, 238, 206]); g = sombre + (chaud - sombre) * l[..., None]
    return Image.fromarray(np.clip(a * g / 256, 0, 255).astype(np.uint8))


def fumet(im):
    """Volutes de vapeur au-dessus de la marmite et des écuelles."""
    a = np.asarray(im).astype(np.int32).copy()
    for x, y, h, g in ((105, 87, 22, 0), (114, 86, 26, .4), (65, 104, 11, .2), (159, 104, 11, .7), (87, 93, 10, .5)):
        for j in range(h):
            u = j / h; k = .5 * (1 - u) * (.55 + .45 * math.sin(2 * math.pi * (j / 9 + 2 * IMAGE_ / 32 + g)))
            c = x + round(2.2 * math.sin(2 * math.pi * (j / 14 + IMAGE_ / 32 + g)) * (.3 + u))
            for i in (0, 1): a[y - j, c + i] += ((np.array([255, 240, 220]) - a[y - j, c + i]) * k).astype(int)
    return Image.fromarray(a.astype(np.uint8))


def image(v, chemin):
    jeu = FILMS[v[5:]]()[int(os.environ['MOMENT'])] if v.startswith('film-') else None; dy = (jeu or {}).get('secousse', 0)
    IE.SORTIE = tempfile.mkdtemp(); im = scene(v, jeu).finir(v).convert('RGB').crop((0, 0, LG, HT + SOUS)); im = eclairer(im, v.startswith('aube'))
    if not v.startswith('aube'): im = fumet(im)
    im.crop((CX, CY + dy, CX + LF, CY + dy + HF)).save(chemin)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--image': image(sys.argv[2], sys.argv[3]); sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    noms = sys.argv[1:] or [*VERSIONS, *(f'film-{n}' for n in FILMS)]
    def images(n):                                              # (temps du décor, moment de la scène) ; une scène finit juste avant la première image de la boucle
        if n.startswith('film-'): k = len(FILMS[n[5:]]()); return [((i - k) % 32, i) for i in range(k)]
        return [(i * 2, 0) for i in range(NB_)]
    with tempfile.TemporaryDirectory() as d, ThreadPoolExecutor(os.cpu_count()) as ex:
        list(ex.map(lambda q: subprocess.run([sys.executable, __file__, '--image', q[0], f'{d}/{q[0]}-{q[1]}.png'], env={**os.environ, 'IMAGE': str(q[2][0]), 'MOMENT': str(q[2][1])}, check=True), [(n, i, q) for n in noms for i, q in enumerate(images(n))]))
        for n in noms:
            film = n.startswith('film-'); k, col = len(images(n)), 8 if film else 4; pl = Image.new('RGB', (LF * col, HF * -(-k // col)))
            for i in range(k): pl.paste(Image.open(f'{d}/{n}-{i}.png'), (i % col * LF, i // col * HF))
            if not film: Image.open(f'{d}/{n}-0.png').save(f'{DEST}/{n}.png')
            pl.save(f'{RACINE}/plateforme/films/diner-{n[5:]}.webp' if film else f'{DEST}/{n}-animee.webp', lossless=True, quality=80, method=4); print(n, k, 'images')
