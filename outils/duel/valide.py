"""Le duel, bras valide (chapitre 2, scène 3) : la partition de ../combat/duel_crepuscule.py, rejouée en grand dans couchant.py (560 x 204, caméra fixe).
Quatre échanges, la hache chargée de magie de Terre, l'épée qui s'envole, la boule de feu, et la voix de Clem.
Usage : python3 valide.py DOSSIER [images à extraire, en ms réels ; C1 à C5, FEU, CRI, avec +ms]"""
import json, math, os, random, sys
from multiprocessing import Pool, Process
import numpy as np
from PIL import Image, ImageDraw
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'combat')]; os.environ.setdefault('COUCHANT_H', '308')
import scene as C, couchant as D, regards, tobie_combat as T, elodie_combat as M
P = D.P; SOL = D.SOL; LV, HV = 560, int(os.environ["COUCHANT_H"]); BAS = max(0, (HV - 220) // 2)      # les bandes de regards restent au milieu de l'image
VERT = [c[:3] for c in M.ENERGIE]; C.TERRE = [(40, 34, 56), (74, 58, 78), (120, 92, 98), (176, 134, 112)]
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))

# --- Personnages accordés à la lumière du soir. Elodie regarde à droite, Tobie à gauche ; le soleil est derrière, entre les deux.
AE, AT = M.CENTRE, T.E.L - 1 - T.CENTRE
_PE, _PT = {}, {}
def elodie(nom, vif=0, yeux=0, expr=None):
    k = nom, vif, yeux, expr
    if k not in _PE: im, r = M.pose(**M.POSES[nom], vif=vif, yeux=yeux, expr=expr); _PE[k] = D.au_couchant(np.array(im), 1), r
    return _PE[k]
FACE = {'tour1', 'tour2', 'fige1', 'fige2', 'fige3'}                       # à la fin, tout son corps se tourne vers la voix, à droite
def tobie(nom, expr=None):
    k = nom, expr
    if k not in _PT: im = T.pose(**T.POSES[nom], yeux=expr); _PT[k] = D.au_couchant(np.roll(np.array(im), AT - T.CENTRE, 1) if nom in FACE else np.array(T.gauche(im)), -1)
    return _PT[k]


# --- Contacts : le milieu du fer de la hache et un point de la lame (à k px de la garde) sont au même endroit. On en déduit la place de Tobie.
def fer(nom, ou=.55):
    r = M.pose(**M.POSES[nom])[1]; x, y = [r['fer'][i] * (1 - ou) + r['tranchant'][i] * ou for i in (0, 1)]; return x - M.CENTRE, M.SOL - y
def lame(nom, k):
    q = T.POSES[nom]; b, g, a = q.get('bassin', (0, 0)), q['garde'], math.radians(q['angle']); return T.OX + b[0] + g[0] + k * math.cos(a) - T.CENTRE, T.SOL - (T.OY + b[1] + g[1] + k * math.sin(a))
def main_t(nom, k='garde'):
    q = T.POSES[nom]; b = q.get('bassin', (0, 0)); return (-1 if nom in FACE else 1) * (T.CENTRE - (T.OX + b[0] + q[k][0])), T.SOL - (T.OY + b[1] + q[k][1])      # décalage (x monde, hauteur)
COUPS = {1: ('para_haut', 'taille', 11), 2: ('mi_frappe', 'pare2', 6), 3: ('bas_pare', 'frappe_bas', 15), 4: ('croise', 'croise', 13), 5: ('frappe5', 'pare5', 8)}
XE = {1: 218, 2: 224, 3: 218, 4: 222, 5: 254}
CONTACT, XT = {}, {}
for n, (e, t, k) in COUPS.items():
    (de, he), (dt, ht) = fer(e), lame(t, k); CONTACT[n] = (XE[n] + de, SOL - (he + ht) / 2, he - ht); XT[n] = round(XE[n] + de + dt)

# --- Partition : (durée ms, pose d'Elodie, x, pose de Tobie, x, étape ou None).
X1, X2, X3, X4, X5 = (XT[k] for k in range(1, 6)); DE, DT = 212, 366; FINT = 392   # places de départ ; place finale de Tobie
R = [*[(190, f'combat{k // 2 % 2}', DE, f'garde{k % 4}', DT, ('Face à face', 'Une clairière, au crépuscule. Personne ne parle.') if k == 0 else ('Les regards', 'Aucun des deux ne compte céder.') if k == 7 else None) for k in range(16)],
     (260, 'combat1', DE, 'elan', DT + 2, ('Il s’élance', 'Tobie se ramasse, puis traverse la clairière.')),
     (60, 'combat1', DE, 'course1', (DT, 346), None), (60, 'para_arme', DE + 1, 'course2', (346, 328), None), (60, 'para_arme', DE + 2, 'course3', (328, 312), None), (60, 'para_arme', DE + 2, 'course1', (312, 296), None), (60, 'para_arme', DE + 3, 'course2', (296, 284), None),
     (50, 'para_arme', DE + 4, 'haut1', (284, X1 + 14), None), (70, 'para_arme', DE + 4, 'haut2', (X1 + 14, X1 + 4), None),
     (34, 'para_haut', XE[1], 'taille', X1, ('Premier coup', 'Il frappe de haut, elle remonte la hache. L’acier crache des étincelles.')), (130, 'para_tient', (XE[1], XE[1] - 1), 'taille2', (X1, X1 - 1), None),
     (110, 'mi_arme', (XE[1], XE[1] + 2), 'recule', (X1 + 2, X2 + 2), None), (140, 'mi_arme', XE[1] + 2, 'pare2', X2 + 1, None),
     (34, 'mi_frappe', XE[2], 'pare2', X2, ('Deuxième coup', 'Elle répond de côté. Il encaisse, lame droite.')), (50, 'mi_frappe', XE[2], 'cede2', (X2 + 1, X2 + 4), None), (60, 'mi_frappe', XE[2], 'recule', (X2 + 4, X2 + 7), None),
     (90, 'recul', (XE[2], XE[3]), 'arme_bas', (X2 + 7, X3 + 5), None), (120, 'bas_arme', XE[3], 'arme_bas2', X3 + 5, None),
     (34, 'bas_pare', XE[3], 'frappe_bas', X3, ('Troisième coup', 'Il cherche les jambes. La hache tombe juste à temps.')), (120, 'bas_pare', XE[3], 'frappe_bas', X3, None),
     (90, 'recul', (XE[3], XE[4] - 4), 'recule', (X3, X4 + 6), None), (170, 'mi_arme', XE[4] - 4, 'arme_cote', X4 + 6, None),
     (34, 'croise', XE[4], 'croise', X4, ('Quatrième coup', 'Tous les deux à la fois. Les armes restent croisées, aucun ne recule.')), (240, 'croise2', (XE[4], XE[4] + 3), 'croise2', (X4, X4 + 3), None), (240, 'croise2', (XE[4] + 3, XE[4] - 1), 'croise2', (X4 + 3, X4 - 1), None), (180, 'croise2', (XE[4] - 1, XE[4] + 1), 'croise2', (X4 - 1, X4 + 1), None),
     (260, 'recul', (XE[4], 198), 'recule', (X4, 332), ('Rompre', 'Ils se repoussent. Un souffle, pas plus.')), (220, 'combat1', 198, 'reception', (332, 336), None), (220, 'combat0', 198, 'garde1', 336, None),
     *[(150, f'ancre{k % 3}', 198, 'garde2' if k < 3 else ('pare5', 'pare5b')[k % 2], 336, ('L’énergie de la terre', 'Le vert descend de l’épaule et gagne le fer. Tobie comprend et se campe.') if k == 0 else None) for k in range(7)],
     (110, 'monte', 159, 'pare5', 336, None), (400, 'arme3b', 198, 'pare5', 336, ('Le silence', 'La hache est levée. Même l’herbe se tait.')),
     (110, 'bond', (202, 242), 'pare5', X5, None), (34, 'frappe5', XE[5], 'pare5', X5, ('Cinquième coup', 'Il bloque. La force passe quand même.')),
     (70, 'frappe5', XE[5], 'plie5', X5 + 1, ('Au tapis', 'L’épée s’envole, Tobie aussi.')), (130, 'tient5', (XE[5], XE[5] + 2), 'ejecte1', (X5 + 6, X5 + 46), None), (210, 'tient5', XE[5] + 2, 'ejecte2', (X5 + 46, FINT - 14), None), (130, 'tient5', XE[5] + 2, 'couche0', (FINT - 14, FINT - 2), None),
     (340, 'suit5', XE[5] + 1, 'couche0', (FINT - 2, FINT + 6), None), (300, 'combat1', XE[5], 'couche1', FINT + 6, None),
     *[(260, f'toise{k // 2 % 2}', XE[5] - 2, 'couche1', FINT + 6, ('Elle le toise', 'Elle baisse sa hache et le regarde. Elle attend.') if k == 0 else None) for k in range(2)],
     *[(d, f'toise{k // 2 % 2}', XE[5] - 2, p, x, ('Se relever', 'Un coude, un genou, puis les jambes. Rien n’est facile.') if k == 0 else None) for k, (d, p, x) in enumerate(((360, 'assis0', FINT + 4), (260, 'assis1', FINT + 3), (170, 'assis0', FINT + 4), (260, 'assis1', FINT + 3), (330, 'genou0', FINT + 2), (260, 'genou1', FINT + 2), (260, 'pousse0', FINT + 1), (230, 'pousse1', FINT), (170, 'pousse0', FINT), (300, 'pousse1', FINT), (330, 'voute0', FINT), (330, 'voute1', FINT)))],
     *[(120, f'toise{k // 4 % 2}' if k < 6 else 'combat1' if k < 9 else f'mage{k % 3}', XE[5] - 2 if k < 6 else XE[5] - 6 if k < 9 else XE[5] - 9, 'mage0' if k < 4 else f'mage{1 + k % 3}', FINT, ('La boule de feu', 'Une flamme dans la main. Elle grossit, et l’aura de Tobie avec elle.') if k == 0 else ('Elodie sur ses gardes', 'Autour d’elle, la terre se met à briller.') if k == 9 else None) for k in range(27)],
     *[(110, f'mage{k % 3}', XE[5] - 9, f'lance{min(k, 1 + k % 2) if k else 0}' if k < 2 else 'lance1', FINT + 1, ('Prêt à lancer', 'Tout le feu est dans son bras.') if k == 0 else None) for k in range(5)],
     (420, 'mage1', XE[5] - 9, 'lance1', FINT + 1, ('« Arrêtez ça ! »', 'Une voix, hors champ. Le duel s’arrête net.')), (220, 'mage0', XE[5] - 9, 'fige0', FINT, None), (130, 'mage0', XE[5] - 9, 'tour1', FINT, None), (170, 'mage0', XE[5] - 9, 'tour2', FINT, None), (300, 'combat0', XE[5] - 9, 'fige1', FINT, None), *[(280, f'combat{1 - k % 2}', XE[5] - 9, f'fige{2 + k % 2}', FINT, None) for k in range(5)]]
E_, T_ = C.Piste(*[(r[0], r[1], r[2]) for r in R]), C.Piste(*[(r[0], r[3], r[4]) for r in R]); FIN = E_.fin
PHASES, INST = [], []; _t = 0
for r in R:
    if r[5]: PHASES.append((_t, *r[5]))
    INST.append(_t); _t += r[0]
quand = lambda mot: next(t for t, nom, _ in PHASES if nom == mot)
TC = {1: quand('Premier coup'), 2: quand('Deuxième coup'), 3: quand('Troisième coup'), 4: quand('Quatrième coup'), 5: quand('Cinquième coup')}
GROS = 5; TEMPS = C.Temps([(TC[1], 80), (TC[2], 70), (TC[3], 70), (TC[4], 100), (TC[5], (GROS + 4) * C.IMAGE), (quand('« Arrêtez ça ! »'), 60)], [(TC[5] + .005, TC[5] + 230, .5)]); TABLE = TEMPS.table(FIN)
reel = lambda t: next(i for i, q in enumerate(TABLE) if q[0] >= t) * C.IMAGE
RC = {k: reel(t) for k, t in TC.items()}; R5 = RC[5]; RW = R5 + (GROS + 1) * C.IMAGE
RREG, RCH, RSIL, RROMPT, RFEU, RTER, RLAN, RCRI = (reel(quand(m)) for m in ('Les regards', 'L’énergie de la terre', 'Le silence', 'Rompre', 'La boule de feu', 'Elodie sur ses gardes', 'Prêt à lancer', '« Arrêtez ça ! »'))
RELAN, RTOISE, RLEVE = (reel(quand(m)) for m in ('Il s’élance', 'Elle le toise', 'Se relever')); DREG = 1500; RSOL = reel(TC[5] + 34 + 70 + 130 + 210)          # durée des regards ; instant où Tobie touche le sol
EPEE = (TC[5] + 104, 880, 457)                                  # l'épée arrachée : départ, durée du vol, endroit où elle se plante
SECOUSSES = [(RC[1], .5, (-1, .4)), (RC[2], .45, (1, .1)), (RC[3], .45, (-1, .5)), (RC[4], .6, (0, .6)), (RW, 1.05, (1, .3)), (RSOL, .6, (.3, 1)), (RCRI, .5, (-1, .1))]


def regards_de(r, ne, nt):
    """Expression des yeux de chacun (Elodie, Tobie) à l'instant réel r. La dernière règle qui s'applique l'emporte. Un regard change toujours avec un événement."""
    e = t = None; dans = lambda a, d: a <= r < a + d
    if RELAN <= r < RROMPT + 260: t = 'plisse'                                             # l'élan, puis les quatre échanges : l'effort
    if RC[1] - 220 <= r < RROMPT + 260: e = 'plisse'
    for k, (de, dt) in {1: (230, 130), 2: (130, 230), 3: (230, 130), 4: (230, 230)}.items():      # le choc : celui qui reçoit reste crispé plus longtemps
        if dans(RC[k], de): e = 'ferme'
        if dans(RC[k], dt): t = 'ferme'
    if dans(RC[4] + 520, 170): t = 'ferme'                                                  # armes croisées : chacun pousse à son tour
    if dans(RC[4] + 720, 130): e = 'ferme'
    if dans(RCH - 60, 480): e = 'clos'                                                     # elle se concentre ; ses yeux se rouvrent verts
    if dans(RCH + 380, 420): t = 'grand'                                                   # il comprend, puis se prépare
    if RCH + 800 <= r < R5: t = 'plisse'
    if RSIL <= r < R5: e = 'plisse'
    if R5 <= r < RW + 420: e = 'plisse'
    if R5 <= r < RSOL + 420: t = 'ferme'
    if RSOL + 420 <= r < RLEVE - 180: t = 'clos'                                            # sonné
    if RLEVE - 180 <= r < RFEU + 420: t = 'plisse'
    if nt in ('assis1', 'pousse1'): t = 'ferme'                                            # chaque effort pour se relever
    if dans(RFEU + 260, 620): e = 'grand'                                                  # elle voit la flamme
    if RTER <= r < RCRI + 70: e = 'plisse'
    if RFEU + 1300 <= r < RCRI + 70: t = 'plisse'
    if dans(RCRI + 70, 830): e = 'grand'
    if dans(RCRI + 70, 720): t = 'grand'
    for a in (640, RTOISE + 500, RCRI + 1900):                                             # clignements
        if dans(a, 100): e = 'clos'
    for a in (1010, RROMPT + 480, RCRI + 1450):
        if dans(a, 100): t = 'clos'
    return e, t


def souffle(r):
    """Le vent en chaque point : brise ; appel vers celui qui charge ; onde du grand coup."""
    ch = lisse((r - RCH - 200) / 700) * (r < R5); fe = lisse((r - RFEU - 500) / 2200) * (1 - lisse((r - RCRI) / 500))
    def f(x):
        v = -.35 - .2 * math.sin(r / 850 - x / 70)
        v = v * (1 - ch) + ch * 1.4 * max(-1, min(1, (206 - x) / 26)) * math.exp(-abs(x - 200) / 150)
        v += fe * 1.6 * max(-1, min(1, (x - FINT) / 22)) * math.exp(-abs(x - FINT) / 90) * (.7 + .3 * math.sin(r / 70 + x))
        for t0, x0, amp in [(RC[k], CONTACT[k][0], .5) for k in (1, 2, 3, 4)] + [(RW, CONTACT[5][0], 4)]:
            s = r - t0 - abs(x - x0) / .55
            if 0 < s < 2600: v += amp * (1 if x > x0 else -1) * math.exp(-s / 430 - abs(x - x0) / 330) * math.cos(s / 210)
        return v
    return f


# --- Auras : flammes qui montent d'un corps, lumière de terre qui l'entoure.
def decale(m, dx, dy):
    r = np.zeros_like(m); h, l = m.shape; r[max(0, dy):h + min(0, dy), max(0, dx):l + min(0, dx)] = m[max(0, -dy):h - max(0, dy), max(0, -dx):l - max(0, dx)]; return r


def flammes(a, corps, r, haut, teintes=C.FEU, graine=0, bord=3):
    """Aura de feu, à poser derrière le corps : chaque pixel regarde à quelle distance le corps se trouve sous lui. haut : hauteur des plus grandes langues."""
    ys, xs = np.nonzero(corps)
    if haut < 2 or not len(ys): return
    m = corps.copy()
    for k in range(1, bord + 1): m = m | decale(corps, k, 0) | decale(corps, -k, 0) | decale(corps, 0, -k)
    dist = np.where(m, 0., 999.)
    for k in range(1, int(haut * 1.8)): dist = np.where((dist > 900) & decale(m, round(1.6 * math.sin(k / 5 - r / 90)), -k), k, dist)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; n = .62 * D.bruit(xx / 5., (yy + r * .115) / 11., graine) + .38 * D.bruit(xx / 2.6, (yy + r * .16) / 6., graine + 1)
    v = 1 - dist / (haut * (.25 + 1.55 * n)); v = np.where(dist < 1, .55 + .5 * n, v)
    for lim, c in ((0, 1), (.16, 2), (.38, 3), (.66, 4), (.95, 5)): a[(v > lim) & (dist < 900)] = teintes[c]
    cerne = decale(corps, 1, 0) | decale(corps, -1, 0) | decale(corps, 0, -1); a[cerne] = teintes[0]      # trait sombre : le corps reste lisible dans le feu


def aura_terre(a, corps, x, r, f):
    """Aura de terre : contour vert qui respire, rais qui montent du sol, éclats de pierre soulevés."""
    if f <= 0: return
    b1 = corps.copy(); R_ = 2 + round(1.5 * f + .6 * math.sin(r / 130)); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; n = D.bruit(xx / 6., (yy + r * .03) / 6., 5)
    for k in range(1, R_ + 1):
        b2 = b1 | decale(b1, 1, 0) | decale(b1, -1, 0) | decale(b1, 0, -1); an = b2 & ~b1 & (yy < SOL + 2); a[an & (n > .30 + .11 * k - .28 * f)] = VERT[max(1, 5 - k)]; b1 = b2
    for i in range(9):
        u = (r / 1500 + i * .377) % 1; px = x - 30 + 7.4 * i + 2 * math.sin(i * 5); h = int((10 + 26 * f) * math.sin(math.pi * u)); y0 = SOL + 2 - int(12 * u)
        for k in range(h):
            if (k + i) % 2 == 0 or k < h * .4: C._pt(a, px, y0 - k, VERT[4 if k < h * .3 else 3 if k < h * .7 else 2])


def lueur(a, x, y, r, teinte, f, sol):
    """Lumière posée sur l'herbe : ovale couché, bord grignoté brin par brin (jamais un disque net)."""
    if f <= 0: return
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; k = 1 - np.hypot(xx - x, (yy - y) * 2.5) / r + .30 * (P.alea(xx, yy // 3, 7) - .5); a[:] = np.minimum(255, a + (np.floor(np.clip(k, 0, 1) * 5 + .3) / 5 * f * sol)[..., None] * np.array(teinte))


def pierres(a, x, r, f, graine=8):
    rd = random.Random(graine)
    for i in range(18):
        px = x + rd.uniform(-44, 44); h = f * rd.uniform(6, 42) + 1.8 * math.sin(r / 190 + i) * f; y = SOL + rd.uniform(-4, 12); t = 1 + i % 3
        if h < 2: continue
        for q in range(-t, t + 1):
            for p in range(-t, t + 1):
                if abs(p) + abs(q) <= t: C._pt(a, px + p, y - h + q, (150, 146, 128) if p + q < -t / 2 else (92, 86, 92) if p + q <= t / 2 else (48, 42, 60))
        C._pt(a, px - t, y - h - 1, VERT[4])


def boule(a, x, y, R_, r):
    """Boule de feu : cœur blanc, tourbillon, langues qui s'échappent vers le haut."""
    if R_ < .8: return
    n = int(R_ * 4.7 + 4); yy, xx = np.mgrid[-n:n + 1, -n:n + 1]; d = np.hypot(xx, yy); th = np.arctan2(yy, xx)
    tour = .5 + .5 * np.sin(3 * th + d * (2.6 / max(2, R_)) * 2 - r / 75); b = D.bruit((xx + 40) / 3., (yy + r * .15) / 5., 3); v = 1 - d / (R_ * (1 + .05 * np.sin(5 * th + r / 60)) + .4)
    fl = 1 - (d - R_ * .6) / (R_ * (.5 + 1.5 * b) * np.clip(1 - yy / max(1., d.max()) * 2.2 - .15, .25, 2.) + .3); k = np.zeros(d.shape, int)
    k[(fl > 0) & (yy < R_)] = 2; k[(fl > .35) & (yy < R_)] = 3; k[v > 0] = 3; k[(v > .12)] = 4; k[(v > .22) & (tour > .45)] = 5; k[v > .42] = 5; k[v > .58 - .14 * tour] = 6
    for j, i in zip(*np.nonzero(k)): C._pt(a, x + xx[j, i], y + yy[j, i], C.FEU[k[j, i]])


def braises(a, x, r, f, n=34):
    """Braises qui montent autour de Tobie."""
    rd = random.Random(12)
    for i in range(int(n * f)):
        v, x0, p = rd.uniform(.03, .075), rd.uniform(-34, 34), rd.random() * 1700; u = ((r + p) % 1700) / 1700; y = SOL + 6 - v * 1700 * u; C._pt(a, x + x0 * (1 - .4 * u) + 5 * math.sin(r / 210 + i), y, C.FEU[max(1, 5 - int(5 * u))])


def ombre_portee(a, corps, sol=SOL, clair=.56):
    """Le soleil est derrière : l'ombre s'allonge vers nous."""
    ys, xs = np.nonzero(corps)
    if not len(ys): return
    h = (sol + 1 - ys) * .55; c = 286; dx = (xs - c) * h / 110; y, x = np.round(sol + 1 + h).astype(int), np.round(xs + dx).astype(int); ok = (y > sol) & (y < a.shape[0]) & (x >= 0) & (x < a.shape[1]); m = np.zeros(a.shape[:2], bool); m[y[ok], x[ok]] = True; m |= decale(m, 0, 1) | decale(m, 1, 0); m[:sol + 1] = False
    a[m] = a[m] * np.array((clair - .06, clair - .04, clair + .1))


def chemin(rep, dx, dy):
    pts = [rep[k] for k in ('epaule', 'coude', 'main', 'fer')]; r = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]): n = max(1, int(math.hypot(xb - xa, yb - ya))); r += [(xa + (xb - xa) * i / n + dx, ya + (yb - ya) * i / n + dy, (yb - ya) / n, -(xb - xa) / n) for i in range(n)]
    return r


def energie(a, pts, s, r):
    """Deux filets de lumière s'enroulent de l'épaule au fer (même magie que dans elodie_bois.py)."""
    n = int(len(pts) * min(1, s))
    for i, (x, y, nx, ny) in enumerate(pts[:n]):
        v = (i - r * .045) % 7; C._pt(a, x, y, VERT[6 if v < 2 else 5 if v < 4 else 4])
        for k in (0, math.pi):
            p = i * .52 - r * .014 + k; w = 3.3 * math.sin(p)
            if math.cos(p) > -.25: C._pt(a, x + nx * w, y + ny * w, VERT[5 if math.cos(p) > .6 else 3])


def gerbe(a, x, y, age, angle, n, v, graine, vie=560, ouv=1.5):
    """Étincelles d'un choc d'armes : longs traits qui filent, freinent, retombent et rebondissent dans l'herbe ; les plus grosses ont deux pixels."""
    r = random.Random(graine)
    for i in range(n):
        d = angle + ouv * (r.random() + r.random() - 1); w = v * (.3 + r.random()); m = vie * (.45 + .55 * r.random()); u = age / m; gros = i % 4 == 0; sol = SOL + r.randrange(-3, 9)
        if u >= 1: continue
        f = lambda q: (x + math.cos(d) * w * 190 * (1 - math.exp(-q / 190)), y + math.sin(d) * w * 190 * (1 - math.exp(-q / 190)) + .00021 * q * q); l = max(1.5, 60 * (1 - u) ** 1.6)
        for k in range(12):
            px, py = f(max(0, age - l * k / 11)); py = sol - abs(sol - py) * .4 if py > sol else py; c = C.FEU[max(1, min(6, round(6.4 - 3.2 * u - k * .28)))]; C._pt(a, px, py, c)
            if gros and k < 6: C._pt(a, px, py + 1, c)


# --- Le gros plan du cinquième coup : nouveau dessin, trois fois plus grand, en quatre tons ; vert pour elle, rouge pour lui.
TONS_E = np.array([(5, 24, 20), (12, 66, 44), (62, 176, 88), (232, 255, 196)], np.uint8); TONS_T = np.array([(34, 6, 20), (112, 20, 32), (222, 88, 48), (255, 232, 176)], np.uint8)
_G = {}
def gros_plan(k):
    e = (0, 1, 1, 2, 2)[k]; Z = 3; l, h = 188, HV // 3 + 2; px, py = CONTACT[5][:2]; x0, y0 = round(px) - 93, SOL - 60 - (HV - 204) // 6; cx, cy = (px - x0) * Z, (py - y0) * Z
    if e not in _G:
        def grand(im, x, y):
            s = np.zeros((h, l, 3)); v = C.poser(s, im, x - x0, y - y0); g = Image.fromarray(np.dstack([s, v * 255]).astype(np.uint8), 'RGBA')
            for _ in range(3): g = T.E.double(g)
            i, j = ((np.arange(LV) + .5) * 8 / Z).astype(int), ((np.arange(HV) + .5) * 8 / Z).astype(int); g = np.array(g)[j][:, i]; return g[..., 3] > 0, g[..., :3] @ np.array((.3, .59, .11)) / 255
        im, rep = M.pose(**M.POSES['frappe5'], vif=3, yeux=2); me, le = grand(np.array(im), XE[5] - AE, SOL - M.SOL); mt, lt = grand(np.array(T.gauche(T.pose(**T.POSES['pare5' if e == 0 else 'plie5'], yeux='ferme'))), X5 + e - AT, SOL - T.SOL)
        arme = np.zeros((M.H, M.L, 4), np.uint8)
        for i, j, c in M.hache(M.POSES['frappe5']['angle'], 3):
            u, v = round(rep['main'][0]) + i, round(rep['main'][1]) + j
            if i > 8 and 0 <= u < M.L and 0 <= v < M.H: arme[v, u] = c
        ma, la = grand(arme, XE[5] - AE, SOL - M.SOL)
        q = T.POSES['pare5' if e == 0 else 'plie5']; ep_ = np.zeros((T.H, T.L, 4), np.uint8)
        T.pose(**q); prises = set(T.MAINS)                          # les mains restent devant la poignée
        for i, j, c in T.lame(q['angle']):
            if (round(T.OX + q['bassin'][0] + q['garde'][0]) + i, T.OY + q['bassin'][1] + q['garde'][1] + j) not in prises: ep_[T.OY + q['bassin'][1] + q['garde'][1] + j, T.OX + q['bassin'][0] + q['garde'][0] + i] = c
        ms, ls = grand(ep_[:, ::-1], X5 + e - AT, SOL - T.SOL)
        yy, xx = np.mgrid[0:HV, 0:LV]; dx, dy = xx - cx, yy - cy; r = np.hypot(dx, dy); th = np.arctan2(dy, dx); rd = random.Random(e + 15); f = np.full((HV, LV), 3); cote = dx + dy * .35 > 0       # à gauche la terre, à droite le feu
        for n in range(84): t0 = rd.uniform(-math.pi, math.pi); deb = rd.uniform(44, 170); w = rd.uniform(.008, .05); ton = rd.choice((0, 0, 1, 1, 2)); d = np.abs((th - t0 + math.pi) % (2 * math.pi) - math.pi); f[(r > deb) & (d < w * np.clip((r - deb) / 60, 0, 1.6))] = ton
        f[(r > 128 + 26 * np.sin(5 * th + e) + 14 * np.sin(13 * th)) & (f == 3)] = 2
        sol = (SOL + 1 - y0) * Z; terre = yy > sol + 3 * np.sin(xx / 9.) + 2 * np.sin(xx / 3.7 + e); f[terre] = np.where(yy < sol + 9 + 3 * np.sin(xx / 5.), 1, 0)[terre]
        et = r < 30 + 78 * np.abs(np.cos(th * 2 + .5)) ** 18 + 56 * np.abs(np.cos(th * 1.5 + 1.1 + e)) ** 30; f[et & ~terre] = 3
        ax, ay = (XE[5] + 8 - x0) * Z, (SOL - 30 - y0) * Z; ra = np.hypot(xx - ax, yy - ay); av = (np.arctan2(yy - ay, xx - ax) + 2.7) / 2.75; ep = np.clip(av, 0, 1) ** 1.4 * 36
        for mg, ton in ((3, 0), (0, 3), (-7, 2), (-15, 3)): f[(av > 0) & (av < 1) & (ra < 112 + mg) & (ra > 112 - ep - mg) & ~terre] = ton
        for m, lu, s in ((mt, lt, -1), (me, le, 1)):
            c = np.where(lu < .17, 0, np.where(lu < .40, 1, np.where(lu < .68, 2, 3))); q = np.pad(m, 1); tout = lambda o: o(o(q[1:-1, 2:], q[1:-1, :-2]), o(q[2:, 1:-1], q[:-2, 1:-1])); bord = m & ~tout(np.logical_and); c[bord] = 0
            vers = ~decale(m, -3 * s, 0); c[m & vers & ~bord & (lu > .06) & (dx * s < -6)] = 3; f[~m & tout(np.logical_or) & ~terre] = 3; f[m] = c[m]; cote[m] = s < 0
        def gras_de(m):
            g = np.zeros_like(m)
            for u in range(-2, 3):
                for v in range(-2, 3): g |= np.roll(np.roll(m, u, 0), v, 1)
            return g
        u, v = dx * .91 + dy * .42, dy * .91 - dx * .42; co = (np.abs(u) / (74 + 14 * e)) ** .5 + (np.abs(v) / (58 + 12 * e)) ** .5 < 1; f[co & ~me & ~mt] = 3        # éclat du contact, derrière les deux armes
        g2 = gras_de(ms); f[g2] = 0; cote[g2] = True; f[ms] = np.where(ls > .72, 3, np.where(ls > .4, 2, 1))[ms]       # l'épée, puis la hache, passent devant tout
        gras = gras_de(ma); f[gras] = 0; cote[gras] = False; tr = ma & (dx > -36); f[ma] = np.where(la > .47, 2, 1)[ma]; f[tr] = np.where(la > .8, 3, np.where(la > .55, 2, 1))[tr]
        for n in range(34 + 6 * e):                                 # éclats et étincelles, tournés dans l'axe de leur vol
            t0 = rd.uniform(-2.9, .5); d = rd.uniform(30, 64) + e * 18 + 80 * rd.random() ** 2; lo, w = rd.uniform(3, 13), rd.uniform(1.2, 3.4); ex, ey = dx - d * math.cos(t0), dy - d * math.sin(t0); u, v = ex * math.cos(t0) + ey * math.sin(t0), -ex * math.sin(t0) + ey * math.cos(t0); m = np.abs(u) / lo + np.abs(v) / w < 1; f[m] = 0 if n % 3 else 1; f[m & (v < -w * .3)] = 2
        _G[e] = np.where(cote[..., None], TONS_T[f], TONS_E[f])
    dx, dy = ((0, 0), (4, -3), (-4, 3), (3, 2), (-2, -1))[k]; i = np.clip(np.arange(HV) - dy, 0, HV - 1); j = np.clip(np.arange(LV) - dx, 0, LV - 1); return _G[e][i][:, j]


# --- La voix hors champ : une bulle déchirée qui vient du bord droit.
LETTRES = {'A': ('.XXX.', 'XX.XX', 'XX.XX', 'XXXXX', 'XX.XX', 'XX.XX', 'XX.XX'), 'R': ('XXXX.', 'XX.XX', 'XX.XX', 'XXXX.', 'XXXX.', 'XX.XX', 'XX.XX'), 'E': ('XXXXX', 'XX...', 'XX...', 'XXXX.', 'XX...', 'XX...', 'XXXXX'),
           'T': ('XXXXX', '.XXX.', '..X..', '..X..', '..X..', '..X..', '..X..'), 'Z': ('XXXXX', '...XX', '..XX.', '.XX..', 'XX...', 'XX...', 'XXXXX'), 'C': ('.XXXX', 'XX...', 'XX...', 'XX...', 'XX...', 'XX...', '.XXXX'), '!': ('.XXX.', '.XXX.', '.XXX.', '..X..', '..X..', '.....', '..X..')}
LETTRES['T'] = ('XXXXXX', 'XXXXXX', '..XX..', '..XX..', '..XX..', '..XX..', '..XX..'); LETTRES['!'] = ('XX', 'XX', 'XX', 'XX', 'XX', '..', 'XX')
def bulle(a, age):
    if age < 0: return
    k = .55 if age < 34 else 1.14 if age < 100 else 1.; s = 1 if age > 420 else (1 if int(age / 33) % 2 else -1) * (2 if age < 200 else 1); cx, cy = 338 + s, 46 - (s if age < 200 else 0); im = Image.new('L', (LV, HV)); d = ImageDraw.Draw(im); r = random.Random(4); pts = []
    for i in range(44):
        an = i / 44 * 2 * math.pi; q = (1.16 if i % 2 == 0 else .88) * k * (1 + .10 * r.random()); pts.append((cx + 84 * q * math.copysign(abs(math.cos(an)) ** .8, math.cos(an)), cy + 23 * q * math.copysign(abs(math.sin(an)) ** .8, math.sin(an))))
    queue = [(cx + 62, cy - 4), (575, cy + 8), (575, cy + 22), (cx + 56, cy + 12)]
    for g, v in ((3, 1), (0, 2)):                               # contour sombre épais, puis papier
        m = Image.new('1', (LV, HV)); e = ImageDraw.Draw(m); e.polygon(pts, fill=1); e.polygon(queue, fill=1); b = np.array(m)
        for _ in range(g): b = b | decale(b, 1, 0) | decale(b, -1, 0) | decale(b, 0, 1) | decale(b, 0, -1)
        a[b] = (38, 14, 44) if v == 1 else (255, 246, 224)
    if age < 34: return
    x = cx - 71
    for c in 'ARRÊTEZ ÇA !':
        g = LETTRES.get({'Ê': 'E', 'Ç': 'C'}.get(c, c)); 
        if g is None: x += 7; continue
        l = [(i, j) for j, w in enumerate(g) for i, v in enumerate(w) if v == 'X'] + ([(1, -2), (2, -3), (3, -2)] if c == 'Ê' else [(2, 7), (3, 8), (2, 8)] if c == 'Ç' else [])
        for i, j in l: X, Y = x + 2 * i, cy - 7 + 2 * j; a[Y:Y + 2, X:X + 2] = (200, 36, 40)
        x += 2 * len(g[0]) + 2


# --- Rendu.
_RG = {}
def elargir(b, c, fin, N=640):
    """Découpe la tête d'une bande de regard à sa vraie largeur (Théo, 28/12/2026 : pas de tête rectangulaire) : cheveux longs et mèches folles pour Elodie, épis courts
    pour Tobie. Rend une image RGBA, transparente autour de la tête : fond_vif passe derrière."""
    h, l = b.shape[:2]; yy, x = np.mgrid[0:h, 0:N]; w = x - N // 2; q = np.abs(w).astype(float); g = w < 0; m = l // 2; poil = [np.array(regards.hexa(v)[:3], float) * (.96, .88, .95) for v in c['poil']]
    r = np.zeros((h, N, 4), np.uint8); k = q < m; r[k] = b[yy[k], (w + m)[k]]
    if fin: bord = np.where(g, 133 + 5 * np.sin(yy / 17. + .6) + yy * .12, 129 + 4 * np.sin(yy / 15. + 2.4) + yy * .16)
    else:
        dent = lambda y, p: (y / p) % 1; bord = np.where(g, 117 + yy * .13 + 15 * dent(yy + 5, 17.) ** 1.6, 116 + yy * .13 + 15 * dent(yy + 12, 15.) ** 1.6)
    tete = q < bord
    if fin:                                                   # quelques longues mèches que le vent détache
        # (côté, départ, longueur, chute, épaisseur) : larges à la racine, en pointe au bout
        for cote, y0, lg, ch, ep in ((-1, 2, 46, 15, 9), (-1, 20, 60, 17, 10), (-1, 42, 44, 15, 9), (1, 6, 28, 13, 8), (1, 30, 36, 15, 9)):
            u = np.clip((q - 122) / lg, 0, 1); axe = y0 + ch * u ** 1.5 + 2 * np.sin(u * 5); e = ep * (1 - u) ** 1.1; z = (q >= 122) & (q < 122 + lg) & (w * cote > 0) & (np.abs(yy - axe) < e); tete |= z
            z &= q > bord - 3; f = (yy - axe) / np.maximum(e, .5); t = np.where(f < -.35, 2, np.where(f > .45, 0, 1)); t[(f > -.8) & (f < -.55) & (u < .7)] = 3; r[z, :3] = np.array(poil)[t][z]
    else:                                                     # épis : la mèche claire dessus, l'ombre dessous
        z = tete & (q > np.where(g, 104, 104) + yy * .30); d = np.where(g, dent(yy + 5, 17.), dent(yy + 12, 15.)); t = np.digitize(d + (q - 118) / 60, (.22, .58, .98)); r[z, :3] = np.array(poil)[t][z]
    p = np.pad(tete, 2, mode='edge'); plein = tete.copy()
    for i, j in ((0, 2), (4, 2), (2, 0), (2, 4), (1, 2), (3, 2), (2, 1), (2, 3)): plein &= p[i:i + h, j:j + N]
    r[tete & ~plein, :3] = poil[0] * .7; r[..., 3] = tete * 255; r[~tete] = 0; return r


VIFS = {'e': [regards.hexa(v)[:3] for v in ('071614', '0c241e', '133c2a', '25643a', '78c460')], 't': [regards.hexa(v)[:3] for v in ('1c0612', '380a1a', '62122a', '9c2436', 'f07038')]}
def fond_vif(nom, age, tete, h=66, N=640):
    """Derrière la tête : des traits de vitesse, verts pour Elodie, de feu pour Tobie, qui filent et s'éclairent près d'elle."""
    y, x = np.mgrid[0:h, 0:N]; sens = 1 if nom == 'e' else -1; g = 7 if nom == 'e' else 19; v = np.zeros((h, N))
    for ep, lg, vit, f in ((6, 420, .5, .82), (3, 300, 1., .86), (1, 240, 1.7, 1.)):
        j = y // ep; rd = np.random.RandomState(g + ep); n = h // ep + 1; dec, per = rd.rand(n)[j], (lg * (.7 + .9 * rd.rand(n)))[j]; u = ((x + sens * age * vit) / per + dec) % 1; u = u if sens > 0 else 1 - u; v = np.maximum(v, f * (rd.rand(n)[j] < .5) * np.where(u < .55, 1 - u / .55, 0))
    d = np.clip((np.abs(x - N // 2) - 120) / 210, 0, 1); v = v * .92 + .12 * (1 - d) ** 2 - .10 * (np.abs(y - h / 2) / (h / 2)) ** 3; t = np.digitize(v + ((x + y) % 2) * .02, (.14, .38, .64, .90)); return np.array(VIFS[nom], float)[t]


def bande_vive(nom, tete, age):
    a = fond_vif(nom, age, tete); m = tete[..., 3] > 0; a[m] = tete[m][:, :3]; return a


def secouer(a, dx, dy):
    """L'image secouée ; au bord, le décor se replie au lieu de s'étirer."""
    i, j = np.abs(np.arange(HV) - dy), np.abs(np.arange(LV) + dx); return a[np.minimum(i, 2 * HV - 2 - i)][:, np.minimum(j, 2 * LV - 2 - j)]


def regards_larges(a, age, duree):
    """Les deux bandes de regards de ../combat/regards.py : la tête à sa largeur, et des traits de vitesse sur le reste de l'écran."""
    N = 640
    if not _RG:
        for k, c, fin, g in (('e', regards.ELODIE, True, 3), ('t', regards.TOBIE, False, 4)): _RG[k] = elargir(regards.bande(c, fin, g), c, fin)
    hh, ll = a.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ll]; e = min(1, age / 170); s = max(0, min(1, (age - duree + 130) / 130)); g = ((1 - e) ** 2 + s ** 2) * 600; k = min(1, age / 120) * (1 - s); a *= 1 - k * np.array((.62, .66, .5))
    for nom, y0, sens in (('e', 28 + BAS, -1), ('t', 112 + BAS, 1)):
        im = bande_vive(nom, _RG[nom], age); h = im.shape[0]; der = round(sens * (g - age * .006)); v = np.floor(yy - y0 + .035 * (xx - ll / 2)).astype(int); u = xx - der + (N - ll) // 2; m = (v >= 0) & (v < h) & (u >= 0) & (u < N)
        a[m] = im[v[m], u[m]]; b = ((v == -1) | (v == h) | (v == -2) | (v == h + 1)) & (u >= 0) & (u < N); a[b] = (255, 214, 140) if nom == 't' else (190, 244, 150)


CAM = [0] * len(TABLE)


def epee(a, t):
    """L'épée arrachée : elle tourne, retombe derrière Tobie, se plante et vibre."""
    u = (t - EPEE[0]) / EPEE[1]; x0, y0 = CONTACT[5][:2]
    if u < 0: return
    if u < 1: x, y, ang = x0 + (EPEE[2] - x0) * u, y0 + (SOL - 20 - y0) * u - 4 * 92 * u * (1 - u), -100 + 40 * int(u * 27)
    else: x, y, ang = EPEE[2], SOL - 20, 98 + round(9 * math.exp(-(t - EPEE[0] - EPEE[1]) / 160) * math.sin((t - EPEE[0] - EPEE[1]) / 24))
    im = np.zeros((64, 64, 4), np.uint8)
    for i, j, c in T.lame(ang):
        if u < 1 or y + j < SOL + 1: im[32 + j, 32 + i] = c
    C.poser(a, D.au_couchant(im, -1), round(x) - 32, round(y) - 32)


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; g = round((r - R5) / C.IMAGE)
    if 1 <= g <= GROS: return gros_plan(g - 1).copy()
    ne, xe, _ = E_.a(t); nt, xt, _ = T_.a(t); vent = souffle(r); cam = CAM[n]; apres = r >= RW; q = r - RW; dx, dy = C.secousse(r, SECOUSSES)
    charge = lisse((r - RCH - 100) / 800) * (r <= R5) + apres * max(0, 1 - q / 700)                     # magie du cinquième coup
    fin = lisse((r - RCRI - 120) / 700); feu = lisse((r - RFEU - 150) / 3300) * (1 - fin); terre = lisse((r - RTER) / 1500) * (1 - lisse((r - RCRI - 300) / 900)); monte = min(1, max(0, (r - RFEU - 60) / (RLAN - RFEU)))
    nuit = lisse((r - RCH - 100) / 600) * (r <= R5) + apres * max(0, 1 - q / 700); soir = lisse(r / (len(TABLE) * C.IMAGE)); choc = max([max(0, 1 - max(0, r - RC[k]) / 420) for k in (1, 2, 3, 4) if r >= RC[k]] + [0]) if r < RROMPT else 0; choc = max(choc, .75 * (RC[4] < r < RROMPT)); sombre = max(.75 * nuit, .55 * feu, .42 * choc)
    brule = None if r < RFEU + 420 else (FINT, 10 + 52 * lisse((r - RFEU - 420) / (RLAN - RFEU - 200)), 1 - lisse((r - RCRI - 300) / 1500))      # l'herbe roussit autour de Tobie, et le reste
    a = D.fond(0 if RSIL < r < R5 else r, cam, vent, soir, brule); herbe = D._F['masque_sol']
    if sombre: C.assombrir(a, sombre)
    vib = lambda f: round(f * (1 - arret) * (1 if n % 2 else -1)) if arret is not None else 0
    lutte = round(math.sin(r / 19)) if ne == 'croise2' else 0; peine = round(.8 * math.sin(r / 31)) if nt in ('pousse0', 'pousse1', 'assis1') else 0
    vif = 3 if R5 - 520 < r <= R5 or apres and q < 500 else 2 if apres and q < 800 else 1 + int(r / 90) % 2 if charge > .7 and not apres else 1 + (terre > .75) if terre > .4 else 0
    re_, rt = regards_de(r, ne, nt); ime, rep = elodie(ne, vif, int(charge > .6 and not apres or terre > .5), re_); imt = tobie(nt, rt); ox, oy = xe - AE + lutte, SOL - M.SOL; tx, ty = xt - AT + vib(3 if t in (TC[2], TC[5]) else 1) + lutte + peine, SOL - T.SOL
    vol = {'bond': 9, 'ejecte1': 15, 'ejecte2': 12}.get(nt, 0); ty -= vol; oy -= {'bond': 6}.get(ne, 0)
    vide = np.zeros((D.HAUT, D.LARGE, 3)); me, mt = C.poser(vide, ime, ox - vib(1), oy), C.poser(vide, imt, tx, ty)
    ombre_portee(a, me | mt); C.ombre(a, xe, SOL, 15); C.ombre(a, xt, SOL, 24 if 'couche' in nt else 17)
    # Lumières au sol.
    fx, fy = rep['fer'][0] + ox, rep['fer'][1] + oy; pts = chemin(rep, ox, oy); flux = (r - RCH - 150) / 600 if not apres else 1
    if charge: lueur(a, xe + 6, SOL + 2, 120, (50, 140, 60), .55 * charge, herbe); lueur(a, xe, SOL, 70, (36, 104, 44), .5 * charge, herbe)
    if terre: lueur(a, xe, SOL + 2, 88, (44, 128, 52), .75 * terre * (.9 + .1 * math.sin(r / 160)), herbe)
    # Où se trouve la boule : dans la paume, puis derrière la tête, bras armé.
    k = lisse((r - RLAN) / 130) if r < RCRI + 420 else 1; (ax, ah), (bx, bh) = main_t('mage1'), main_t('lance1'); R_ = 1.2 + 12.5 * monte ** 1.35 + .7 * math.sin(r / 45); R_ *= 1 - lisse((r - RCRI - 330) / 420)
    if nt in FACE or nt == 'fige0': bx, bh = main_t(nt)
    px, py = xt + ax * (1 - k) + bx * k, SOL - (ah * (1 - k) + bh * k) - (R_ + 2) * (1 - .35 * k); px += (R_ * .95) * k - 2 * (1 - k); py -= 1; actif = r > RFEU + 60 and R_ > .8 and r < RCRI + 760
    if actif:
        s = .35 + .65 * monte; lueur(a, xt, SOL + 2, 70 + 90 * monte, (150, 62, 18), .8 * s * (.92 + .08 * math.sin(r / 37)), herbe); C.lumiere(a, px, py, 34 + 40 * monte, (110, 40, 10), .6 * s, 4, ~herbe)
    if t >= TC[5] and apres: epee(a, t)
    # Auras, derrière les corps.
    if feu > .02: flammes(a, mt, r, 5 + 44 * feu ** 1.3, graine=2, bord=1 + round(3 * feu))
    aura_terre(a, me, xe, r, terre)
    if charge > .3 and not apres: aura_terre(a, me, xe, r, .5 * charge)
    # Les corps. Celui qui frappe passe devant.
    devantE = t >= TC[5] - 200 or TC[2] - 260 <= t < TC[2] + 150; ordre = [(imt, tx, ty), (ime, ox - vib(1), oy)]
    for im, x, y in ordre if devantE else ordre[::-1]: C.poser(a, im, x, y)
    if actif: C.lumiere(a, px, py, 40 + 70 * monte, (120, 52, 14), .42 * monte + .2, 4, mt | me)
    if terre: C.lumiere(a, xe, SOL - 8, 50, (26, 80, 34), .7 * terre, 3, me)
    if feu > .3:                                                  # quelques langues passent devant lui
        rd = random.Random(3)
        for i in range(int(12 * feu)):
            u = (r / 420 + rd.random()) % 1; x = xt + rd.uniform(-17, 17); y = SOL + 2 - 40 * u * rd.uniform(.5, 1); h = int(6 * feu * math.sin(math.pi * u)) + 1
            for j in range(h): C._pt(a, x + round(math.sin(j / 2 + r / 60)), y - j, C.FEU[4 if j < h / 2 else 3])
    if charge > .15 and flux > 0 and (r <= R5 or q < 520): energie(a, pts, flux, r)
    if charge > .7 and not apres and r < RSIL:
        for i in range(14): u = (r / 520 + i / 14 * 3.7) % 1; an = i * 2.4; rr = 30 * (1 - u) ** 1.4; C._pt(a, fx + rr * math.cos(an + u), fy + rr * math.sin(an + u), VERT[3 + int(3 * u)])
    if charge and r <= R5: pierres(a, xe, r if r < RSIL else RSIL, charge)
    if terre: pierres(a, xe, r, terre, 9)
    if RSIL + 120 < r < RSIL + 370: C.etoile(a, rep['tranchant'][0] + ox, rep['tranchant'][1] + oy, r - RSIL - 120, 13, VERT, duree=250)
    if feu > .1: braises(a, xt, r, feu)
    if actif:
        boule(a, px, py, R_, r)
        if monte < .9 and r < RLAN:                               # la chaleur est aspirée vers la paume
            for i in range(12): u = (r / 460 + i * .31) % 1; an = i * 2.4 + 1.2 * u; rr = (R_ + 24) * (1 - u) ** 1.3 + R_ * .8; C._pt(a, px + rr * math.cos(an), py + rr * math.sin(an), C.FEU[2 + int(3.5 * u)])
    if RCRI + 420 < r < RCRI + 1600:                              # la boule s'éteint : fumée et dernières braises
        bx, bh = main_t('fige1'); rd = random.Random(6)
        for i in range(12):
            u = (r - RCRI - 420 - 45 * i) / 900
            if 0 < u < 1:
                x, y = xt + bx + 6 * math.sin(3 * u + i) + rd.uniform(-5, 5), SOL - bh - 4 - 34 * u; e = 2.6 * math.sin(math.pi * min(1, u + .2))
                for j in range(-3, 4):
                    for p in range(-3, 4):
                        if math.hypot(p, j) < e and (p + j + i) % 2: C._pt(a, x + p, y + j, (112, 84, 108))
                C._pt(a, x, y - 3, C.FEU[max(1, 4 - int(4 * u))])
    if r > RCRI + 500: fumerolles(a, r - RCRI - 500)
    effets(a, r, t, xe, xt, me | mt, herbe, nt)
    if r == R5:                                                   # contact : une image sombre, avec l'arc
        C.assombrir(a, .75); C.poser(a, imt, tx, ty); C.poser(a, ime, ox, oy); C.croissant(a, xe + 6, SOL - 30, 40, -2.7, .05, 15, VERT); C.etoile(a, *CONTACT[5][:2], 30, 20, VERT, axe=0)
    if apres and q < 1400:
        x5, y5 = CONTACT[5][:2]
        if q < 120: C.croissant(a, xe + 6, SOL - 30, 40, -2.7, .05, 13, VERT, u=q / 125)
        lueur(a, x5, SOL, 210, (70, 160, 66), .5 * max(0, 1 - q / 480), herbe); C.anneau(a, x5, SOL + 2, q, 150, 560, VERT, .2, 1, 1); C.anneau(a, x5 + 4, y5, q, 52, 260, VERT, 1.1, .7, 3); C.etincelles(a, x5, y5, q, -.5, 26, 1.3, .5, 800, VERT, 9, SOL + 4); C.etincelles(a, x5, y5, q, -.9, 22, 1.2, .42, 760, C.FEU, 10, SOL + 4)
        for i in range(3): C.poussiere(a, x5 - 20 + 26 * i, SOL + 2 + 2 * i, q - 45 * i, 1, 1.8 - .3 * i, 700, 40 + i)
    D.devant(a, 0 if RSIL < r < R5 else r, cam, vent, brule); D.vie(a, r, 1 - max(nuit, .8 * feu))
    if sombre: a *= 1 - (.4 * sombre * np.clip((np.arange(D.HAUT) - SOL - 8) / 26, 0, 1))[:, None, None]
    v = secouer(a, dx, dy)
    if RREG <= r < RREG + DREG: regards_larges(v, r - RREG, DREG)
    bulle(v, r - RCRI - 30); return np.uint8(np.clip(v, 0, 255))


def fumerolles(a, q):
    """L'herbe roussie fume encore un peu : filets tramés, de plus en plus rares."""
    for i, (x, y) in enumerate(((-38, 3), (-21, 12), (24, 9), (39, 1), (-6, 17), (13, -5))):
        for j in range(3):
            u = (q - 170 * i) / 1500 - j / 3
            if u < 0: continue
            u %= 1; f = min(1, .3 + q / 600) * (1 - .55 * lisse(q / 2400)); e = (1.1 + 2.1 * u) * f
            for p in range(-3, 4):
                for s in range(-3, 4):
                    if math.hypot(p, s) < e * math.sin(math.pi * min(1, u + .25)) and (p + s + i) % 2: C._pt(a, FINT + x + 3 * math.sin(5 * u + i) + p, SOL + y - 24 * u + s, (132, 114, 138))


def effets(a, r, t, xe, xt, corps, herbe, nt):
    """Chocs d'acier des quatre premiers coups, appuis et poussières."""
    arcs = {1: (xt - 2, SOL - 46, 36, -.35 * math.pi, -.96 * math.pi, 8), 2: (xe + 4, SOL - 32, 40, -math.pi * .98, -.06, 7), 3: (xt - 2, SOL - 20, 40, .15 * math.pi, .98 * math.pi, 7), 4: (xe + 4, SOL - 34, 38, -math.pi * .95, -.3, 7)}
    for k in (1, 2, 3, 4):
        q = r - RC[k]; x, y = CONTACT[k][:2]; f = (1, .95, .95, 1.35)[k - 1]
        if -5 < q < 85: C.croissant(a, *arcs[k], u=max(0, q) / 120)
        if k == 4 and -5 < q < 85: C.croissant(a, xt - 4, SOL - 34, 38, -.05 * math.pi, -.7 * math.pi, 6, u=max(0, q) / 120)
        if 0 <= q < 900:
            l = max(0, 1 - q / 180); C.lumiere(a, x, y, 46 * f, (150, 120, 90), .7 * l, masque=corps); lueur(a, x, SOL, 80 * f, (120, 80, 36), .6 * l, herbe); C.etoile(a, x, y, q, round(13 * f), C.ACIER if q < 40 else C.FEU, axe=(-1.1, -1.4, .9, -1.57)[k - 1], duree=140)
            gerbe(a, x, y, q, (-1.9, -.8, -2.1, -1.57)[k - 1], round(34 * f), .42 * f, 3 + k); C.etincelles(a, x, y, q, (-1.2, -2.2, -.9, -1.57)[k - 1], 8, 1.6, .25, 300, C.ACIER, 13 + k, SOL + 3)
            C.poussiere(a, xe - 14, SOL, q, -1, .7, graine=k); C.poussiere(a, xt + 14, SOL, q, 1, .7, graine=k + 5)
    q = r - RC[4]
    if 150 < q < RROMPT - RC[4]:                                  # armes croisées : le frottement continue de cracher
        for i in range(4): gerbe(a, CONTACT[4][0] + 2, CONTACT[4][1] + 1, (q + 50 * i) % 200 + 10, -1.57 + .5 * math.sin(q / 60), 7, .34, int((q + 50 * i) / 200) * 4 + i, 300, 1.6)
        C.etoile(a, CONTACT[4][0] + 2, CONTACT[4][1] + 1, q % 66, 5, C.FEU, duree=80); C.lumiere(a, *CONTACT[4][:2], 34, (120, 80, 40), .35, masque=corps)
    for (x, s, f, t0) in ((DT + 12, 1, 1., INST[17]), (330, 1, .8, INST[19]), (298, 1, .8, INST[21])): C.poussiere(a, x, SOL, r - reel(t0), s, f, graine=int(x))
    g = r - RROMPT
    for k in range(4): C.poussiere(a, 216 - 6 * k, SOL, g - 45 * k, 1, .8, 440, 20 + k); C.poussiere(a, 310 + 8 * k, SOL, g - 45 * k, -1, .8, 440, 30 + k)
    q = r - RSOL                                                  # la chute, puis la glissade
    for k in range(6): C.poussiere(a, FINT - 8 + 4 * k, SOL + 1, q - 50 * k, (-1, 1)[k % 2], 1.7 - .2 * k, 640, 60 + k)
    q = t - EPEE[0] - EPEE[1]
    if q >= 0: C.etincelles(a, EPEE[2], SOL - 1, q, -1.57, 10, 1.3, .17, 280, C.ACIER, 5, SOL); C.poussiere(a, EPEE[2], SOL, q, 1, .6, graine=31); C.poussiere(a, EPEE[2], SOL, q, -1, .6, graine=32)


def palette(im, cles=None, sprites=None):
    """Toute la scène partage les mêmes 256 couleurs : rendu plus net, et fichiers deux fois plus légers. Les personnages et les gros plans pèsent plus que le décor. cles : (instant en ms, poids)."""
    cles = cles or ((RREG + 700, 5), (RCRI - 200, 3)); p = [np.asarray(i)[::2, ::2] for i in im[::9]]
    for t, k in cles: p += [np.asarray(im[min(len(im) - 1, round(t / C.IMAGE))])[::2, ::2]] * k
    p += [np.asarray(im[-1])[::2, ::2]] * 2; m = np.concatenate([v[0].reshape(-1, 4) for v in sprites or _P_SPRITES()]); m = m[m[:, 3] > 0][:, :3]; l = LV // 2; m = np.resize(m, (l * 60, 3)).reshape(-1, l, 3)
    p = Image.fromarray(np.concatenate(p + [m] * 3)).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0); return [np.asarray(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB')) for i in im]
def _P_SPRITES(): return [elodie('combat0'), elodie('mage0', 2), (tobie('garde0'),), (tobie('mage1'),)]


def planche(im, chemin):
    c = Image.new('RGB', (LV * 16, HV * math.ceil(len(im) / 16)))
    for k, i in enumerate(im): c.paste(Image.fromarray(i), (k % 16 * LV, k // 16 * HV))
    c.save(chemin, lossless=True, method=4, quality=90)


def controle(out, nom, voulu, image, n):
    """Quelques instants côte à côte, deux par ligne."""
    voulu = [min(n - 1, max(0, round(v / C.IMAGE))) for v in voulu]
    with Pool(4) as p: res = p.map(image, voulu)
    c = Image.new('RGB', (LV * 2, HV * math.ceil(len(res) / 2)))
    for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % 2 * LV, k // 2 * HV))
    c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(os.path.join(out, nom + '-controle.png'))


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); print('%.1f s' % (len(TABLE) * C.IMAGE / 1000), {k: round(v) for k, v in RC.items()}, 'gros plan', round(RW), 'feu %d cri %d' % (RFEU, RCRI), 'chute', round(RSOL), 'epee plantee', round(reel(EPEE[0] + EPEE[1])))
    if len(sys.argv) > 2:
        nom = {**{f'C{k}': v for k, v in RC.items()}, 'FEU': RFEU, 'CRI': RCRI, 'CH': RCH, 'SIL': RSIL, 'REG': RREG}; lire = lambda v: sum(nom.get(p, 0) if not p.lstrip('-').isdigit() else int(p) for p in v.replace('-', '+-').split('+') if p)
        controle(out, 'valide', [lire(v) for v in sys.argv[2:]], image, len(TABLE)); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=8)
    planche(palette(im), os.path.join(out, 'duel-valide.webp')); print(len(im), 'images')
