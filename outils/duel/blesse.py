"""Le duel, bras blessé (chapitre 2, scène 3) : un autre combat dans la même clairière.
Au deuxième choc, la main bandée d'Elodie lâche le manche. Elle se bat d'une main, recule, perd sa hache et tombe à genoux. L'épée se lève ;
Tobie voit le bandage rougi et retient son coup. Une voix : « Arrêtez ça ! ».
Usage : python3 blesse.py DOSSIER [images à extraire, en ms réels ; C1 à C5, LEVE, ABAT, CRI, avec +ms]"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import valide as V
from valide import C, D, M, T, P, SOL, LV, HV, AE, AT, lisse, regards
E = M.E; hx = M.hx

# ---------- poses ajoutées ----------
_g = dict(pieds=((46, 0, 0), (25, 0, 0)))
M.POSES.update({
    'b_lache0': dict(bassin=(2, 3), penche=-2, tete=(-1, 0), pieds=((47, 0, 0), (24, 0, 10)), bout=(46, 31), angle=-34, glisse=8, libre=(49, 17), cheveux=(80, 30, 2), jupe=1),
    'b_lache1': dict(bassin=(-2, 5), penche=2, tete=(0, 1), pieds=((46, 2, -15), (23, 0, 0)), bout=(42, 40), angle=22, glisse=8, libre=(41, 35), cheveux=(70, 30, 3), jupe=2),
    'b_souffre0': dict(_g, bassin=(-2, 6), penche=5, tete=(1, 2), bout=(38, 43), angle=30, glisse=8, libre=(42, 37), cheveux=(112, 20, 0)), 'b_souffre1': dict(_g, bassin=(-2, 7), penche=5, tete=(1, 2), bout=(38, 43), angle=30, glisse=8, libre=(42, 37), cheveux=(109, 20, .7)),
    'b_garde0': dict(_g, bassin=(-1, 4), penche=2, bout=(41, 38), angle=-38, glisse=8, libre=(38, 38), cheveux=(120, 24, 0)), 'b_garde1': dict(_g, bassin=(-1, 5), penche=2, bout=(41, 38), angle=-35, glisse=8, libre=(38, 38), cheveux=(116, 24, .7)),
    'b_recul0': dict(bassin=(-2, 5), penche=3, tete=(0, 1), pieds=((44, 3, -15), (21, 0, 0)), bout=(42, 36), angle=-44, glisse=8, libre=(38, 38), cheveux=(62, 30, 1), jupe=2),
    'b_recul1': dict(bassin=(-2, 4), penche=3, tete=(0, 1), pieds=((40, 0, 0), (29, 4, 20)), bout=(42, 36), angle=-40, glisse=8, libre=(38, 38), cheveux=(70, 28, 2), jupe=1),
    'b_haut0': dict(_g, bassin=(-1, 5), penche=0, bout=(41, 33), angle=-60, glisse=8, libre=(38, 38), cheveux=(105, 25, 1)),
    'b_haut': dict(bassin=(-1, 6), penche=-4, tete=(-1, 1), pieds=((46, 0, 0), (22, 0, 0)), bout=(44, 25), angle=-46, glisse=8, libre=(37, 38), cheveux=(75, 30, 2), jupe=2),
    'b_haut2': dict(bassin=(-3, 9), penche=-5, tete=(-1, 2), pieds=((46, 0, -8), (20, 0, 0)), bout=(41, 26), angle=-66, glisse=8, libre=(37, 38), cheveux=(58, 32, 3), jupe=3),
    'b_mi': dict(bassin=(0, 6), penche=1, tete=(0, 1), pieds=((47, 0, 0), (23, 0, 15)), bout=(46, 29), angle=-58, glisse=8, libre=(38, 38), cheveux=(150, -10, 2)),
    'b_plie': dict(bassin=(-4, 11), penche=-3, tete=(0, 3), pieds=((46, 0, -10), (18, 0, 10)), bout=(42, 28), angle=-86, glisse=8, libre=(38, 38), cheveux=(55, 30, 3), jupe=3),
    'b_bas': dict(bassin=(-1, 8), penche=3, tete=(0, 1), pieds=((46, 0, 0), (21, 0, 10)), bout=(46, 30), angle=-20, glisse=8, libre=(38, 38), cheveux=(120, 10, 2)),
    'b_desarme': dict(bassin=(-3, 6), penche=-7, tete=(-1, 0), pieds=((47, 5, -25), (21, 0, 0)), bout=(46, 12), angle=-80, libre=(38, 34), cheveux=(35, 35, 3), jupe=3),
    'b_tombe': dict(bassin=(-4, 12), penche=-1, tete=(0, 2), pieds=((45, 0, -5), (15, 0, 40)), bout=(24, 38), angle=0, libre=(39, 38), cheveux=(60, 30, 2), jupe=2),
    'b_genou0': dict(bassin=(-3, 15), penche=6, tete=(1, 3), pieds=((43, 0, 0), (12, 0, 60)), bout=(45, 43), angle=0, libre=(40, 38), cheveux=(115, 18, 0), jupe=0),
    'b_genou1': dict(bassin=(-3, 15), penche=3, tete=(0, 0), pieds=((43, 0, 0), (12, 0, 60)), bout=(27, 42), angle=0, libre=(41, 36), cheveux=(120, 20, .5)),
    'b_genou2': dict(bassin=(-3, 16), penche=3, tete=(0, 0), pieds=((43, 0, 0), (12, 0, 60)), bout=(27, 42), angle=0, libre=(41, 36), cheveux=(117, 20, 1.2)),
    'b_souffle': dict(bassin=(-4, 16), penche=-1, tete=(-1, 0), pieds=((43, 0, 0), (12, 0, 60)), bout=(24, 42), angle=0, libre=(40, 35), cheveux=(28, 30, 2), jupe=2)})
NUES = {'b_desarme', 'b_tombe', 'b_genou0', 'b_genou1', 'b_genou2', 'b_souffle'}
T.POSES.update({
    'remonte': dict(bassin=(5, 4), penche=2, pieds=((50, 0, 0), (19, 0, 35)), garde=(48, 20), angle=-44, vent=(205, 28, 4, 3), pan=-3), 'remonte2': dict(bassin=(4, 2), penche=-2, pieds=((49, 0, 0), (19, 0, 25)), garde=(41, 9), angle=-88, vent=(150, 28, 5, 3), pan=-1),
    'leve0': dict(bassin=(1, 3), penche=0, pieds=((44, 0, 0), (19, 0, 10)), garde=(37, 9), angle=-104, vent=(112, 27, 1, 2)), 'leve1': dict(bassin=(0, 2), penche=-3, pieds=((44, 0, 0), (18, 0, 0)), garde=(34, 6), angle=-122, vent=(104, 27, 2, 1.5)), 'leve2': dict(bassin=(0, 2), penche=-3, pieds=((44, 0, 0), (18, 0, 0)), garde=(34, 6), angle=-122, vent=(106, 27, 3.4, 1.5)),
    'abat': dict(bassin=(4, 4), penche=4, pieds=((49, 0, 0), (18, 0, 25)), garde=(45, 9), angle=-68, vent=(170, 28, 3, 3), pan=-3),
    'retient0': dict(bassin=(4, 6), penche=3, tete=(0, 1), pieds=((49, 0, 0), (17, 0, 20)), garde=(47, 14), angle=-38, vent=(215, 28, 4, 3), pan=-3), 'retient1': dict(bassin=(3, 6), penche=1, tete=(0, 1), pieds=((49, 0, 0), (17, 0, 10)), garde=(46, 14), angle=-40, vent=(125, 27, 5, 2), pan=-1), 'retient2': dict(bassin=(3, 6), penche=1, tete=(0, 1), pieds=((49, 0, 0), (17, 0, 10)), garde=(46, 14), angle=-40, vent=(106, 26, 0, 1.5)),
    'baisse0': dict(bassin=(1, 4), penche=0, tete=(0, 1), pieds=((47, 0, 0), (18, 0, 0)), garde=(45, 27), angle=-8, vent=(102, 26, 1, 1.5)), 'baisse1': dict(bassin=(0, 2), penche=0, tete=(0, 1), pieds=((43, 0, 0), (21, 0, 0)), garde=(41, 36), angle=48, libre=(21, 36), vent=(100, 26, 2, 1.5)), 'baisse2': dict(bassin=(0, 1), penche=0, tete=(0, 1), pieds=((43, 0, 0), (21, 0, 0)), garde=(41, 36), angle=48, libre=(21, 36), vent=(102, 26, 3.4, 1.5))})

# ---------- Elodie au bras pansé ----------
LINGE = [hx(c)[:3] for c in ('6a5c5c', 'a89a8c', 'd8ccb4', 'f4ecd8')]; SANG = [hx(c)[:3] for c in ('5a0c18', '9a1822', 'd03030')]
_MEMBRE = {tuple(hx(c)[:3]) for c in '140a0a 1c0e08 2a1614 4a2820 643828 74442c 8a5a34 7a3428 8c4034 c86a52 e08c70 f4b896'.split()}
_PE = {}
def elodie(nom, vif=0, expr=None, sang=0):
    """sang de 0 à 3 : le linge propre, puis taché, puis rouge."""
    k = nom, vif, expr, sang
    if k in _PE: return _PE[k]
    h = M.hache
    if nom in NUES: M.hache = lambda a, v=0: []
    q = M.POSES[nom]; im, rep = M.pose(**q, vif=vif, expr=expr); M.hache = h; a = np.array(im); by, bx = M.OY + q.get('bassin', (0, 0))[1], M.OX + q.get('bassin', (0, 0))[0]; pe = q.get('penche', 0)
    ep = (42 + bx + round(pe * 11 / 15), 32 + by + round(abs(pe) * 11 / 60)); m = rep['main2']; c = E.pli(ep, m, 8, 8.4, 1 if m[1] > ep[1] - 6 else -1); d = np.array((c[0] - m[0], c[1] - m[1])); n = np.hypot(*d) or 1; d = d / n; p = (-d[1], d[0]); mis = set(); lavant = nom in NUES or q.get('libre')
    for j in np.arange(1.6, 8.6, .35):
        for i in np.arange(-2.6, 2.61, .35):
            X, Y = round(m[0] + d[0] * j + p[0] * i), round(m[1] + d[1] * j + p[1] * i)
            if (X, Y) in mis or not (0 <= X < M.L and 0 <= Y < M.H) or not a[Y, X, 3] or not lavant and tuple(int(v) for v in a[Y, X, :3]) not in _MEMBRE: continue
            mis.add((X, Y)); t = 0 if abs(i) > 2.2 else 1 if i > 1.1 or int(j * 1.1 + i * .5) % 3 == 0 else 3 if i < -.6 else 2; v = LINGE[t]; r_ = math.hypot((j - 4.8) / 1.35, i)
            if sang and r_ < (0, 1., 1.5, 2.1)[sang]: v = SANG[0 if t == 0 else 1 if t == 1 or r_ > (0, .8, 1.1, 1.6)[sang] else 2]
            a[Y, X, :3] = v
    _PE[k] = D.au_couchant(a, 1), dict(rep, linge=(m[0] + d[0] * 5, m[1] + d[1] * 5)); return _PE[k]


# ---------- contacts et partition ----------
COUPS = {1: ('para_haut', 'taille', 11), 2: ('mi_frappe', 'pare2', 6), 3: ('b_haut', 'taille', 12), 4: ('b_mi', 'croise', 13), 5: ('b_bas', 'remonte', 14)}
XE = {1: 232, 2: 250, 3: 238, 4: 222, 5: 208}; CONTACT, XT = {}, {}
for n, (e, t, k) in COUPS.items(): (de, he), (dt, ht) = V.fer(e), V.lame(t, k); CONTACT[n] = (XE[n] + de, SOL - (he + ht) / 2, he - ht); XT[n] = round(XE[n] + de + dt)
X1, X2, X3, X4, X5 = (XT[k] for k in range(1, 6)); DE, DT = V.DE, V.DT; XG = 198; XF = XG + 47
_pas = [round(DT + (X1 + 14 - DT) * i / 6) for i in range(7)]
R = [*[(190, f'combat{k // 2 % 2}', DE, f'garde{k % 4}', DT, {0: 'face', 5: 'regards'}.get(k)) for k in range(14)], (260, 'combat1', DE, 'elan', DT + 2, 'elan'),
     *[(56, 'combat1' if i < 1 else 'para_arme', (DE + 3 * i, DE + 3 * i + 3), f'course{i % 3 + 1}' if i < 5 else 'haut1', (_pas[i], _pas[i + 1]), None) for i in range(6)], (70, 'para_arme', DE + 18, 'haut2', (X1 + 14, X1 + 4), None),
     (34, 'para_haut', XE[1], 'taille', X1, 'C1'), (170, 'para_tient', (XE[1], XE[1] - 2), 'taille2', (X1, X1 - 2), None),
     (120, 'mi_arme', (XE[1], XE[2] - 6), 'recule', (X1, X2 + 2), None), (150, 'mi_arme', XE[2] - 6, 'pare2', X2 + 1, None),
     (34, 'mi_frappe', XE[2], 'pare2', X2, 'C2'), (110, 'b_lache0', (XE[2], XE[2] - 2), 'cede2', (X2, X2 + 3), 'lache'), (150, 'b_lache1', (XE[2] - 2, XE[2] - 16), 'recule', (X2 + 3, X2 + 16), None), (330, 'b_souffre0', XE[2] - 16, 'garde1', X2 + 18, None), (330, 'b_souffre1', XE[2] - 16, 'garde2', X2 + 18, None), (240, 'b_garde0', XE[2] - 15, 'garde3', X2 + 18, 'garde'), (240, 'b_garde1', XE[2] - 15, 'elan', X2 + 18, None),
     (70, 'b_haut0', XE[2] - 14, 'course3', (X2 + 18, X3 + 18), None), (70, 'b_haut0', XE[2] - 13, 'haut1', (X3 + 18, X3 + 8), None), (80, 'b_haut0', XE[3], 'haut2', (X3 + 8, X3 + 3), None),
     (34, 'b_haut', XE[3], 'taille', X3, 'C3'), (150, 'b_haut2', (XE[3], XE[3] - 9), 'taille2', (X3, X3 - 5), None), (120, 'b_recul0', (XE[3] - 9, XE[4] + 2), 'arme_cote', (X3 - 5, X4 + 6), 'recule'), (150, 'b_recul1', (XE[4] + 2, XE[4]), 'arme_cote', X4 + 5, None),
     (34, 'b_mi', XE[4], 'croise', X4, 'C4'), (130, 'b_plie', (XE[4], XE[4] - 7), 'croise2', (X4, X4 - 5), None), (230, 'b_plie', (XE[4] - 7, XE[4] - 9), 'croise2', (X4 - 5, X4 - 8), None), (130, 'b_recul0', (XE[4] - 9, XE[5] + 1), 'arme_bas', (X4 - 8, X5 + 7), 'traine'), (120, 'b_recul1', XE[5] + 1, 'arme_bas', X5 + 6, None), (200, 'b_garde1', XE[5], 'arme_bas2', X5 + 5, None),
     (34, 'b_bas', XE[5], 'remonte', X5, 'C5'), (110, 'b_desarme', (XE[5], XE[5] - 5), 'remonte2', (X5, X5 - 2), 'saute'), (170, 'b_tombe', (XE[5] - 5, XG), 'remonte2', X5 - 2, None), (520, 'b_genou0', XG, 'baisse0', (X5 - 2, XF + 8), 'genoux'),
     (240, 'b_genou0', XG, 'leve0', (XF + 8, XF), 'leve'), (420, 'b_genou1', XG, 'leve1', XF, None), (300, 'b_genou2', XG, 'leve2', XF, None), (67, 'b_genou2', XG, 'abat', XF, 'abat'), (34, 'b_souffle', XG, 'retient0', XF, 'retient'), (170, 'b_souffle', XG, 'retient0', XF, None), (420, 'b_genou1', XG, 'retient1', XF, None), (420, 'b_genou2', XG, 'retient2', XF, None),
     (520, 'b_genou2', XG, 'retient2', XF, 'cri'), (260, 'b_genou1', XG, 'baisse0', XF + 1, None), *[(280, f'b_genou{1 + k % 2}', XG, f'baisse{1 + k // 2 % 2}', XF + 1, None) for k in range(8)]]
E_, T_ = C.Piste(*[(r[0], r[1], r[2]) for r in R]), C.Piste(*[(r[0], r[3], r[4]) for r in R]); FIN = E_.fin; TQ = {}; _t = 0
for r in R:
    if r[5]: TQ[r[5]] = _t
    _t += r[0]
GROS = 4; INSERT = 1900                                      # le coup se fige le temps de voir le bandage, puis ses yeux
TEMPS = C.Temps([(TQ['C1'], 90), (TQ['C2'], 130), (TQ['C3'], 90), (TQ['C4'], 100), (TQ['C5'], (GROS + 4) * C.IMAGE), (TQ['abat'] + 66, INSERT), (TQ['cri'], 60)], [(TQ['C5'] + .005, TQ['C5'] + 230, .5), (TQ['lache'], TQ['lache'] + 110, .5)]); TABLE = TEMPS.table(FIN)
_ts = np.array([q[0] for q in TABLE]); reel = lambda t: float(np.searchsorted(_ts, t) * C.IMAGE)
RQ = {k: reel(t) for k, t in TQ.items()}; RC = {k: RQ[f'C{k}'] for k in range(1, 6)}; RW = RC[5] + (GROS + 1) * C.IMAGE; RIN = reel(TQ['abat'] + 66); RCRI = RQ['cri']; DREG = 1400
SECOUSSES = [(RC[1], .5, (-1, .4)), (RC[2], .5, (1, .1)), (RC[3], .6, (-1, .6)), (RC[4], .65, (-1, .2)), (RW, .9, (-1, -.5)), (reel(TQ['saute'] + 270), .4, (0, 1)), (RQ['retient'], .45, (0, .6)), (RCRI, .5, (-1, .1))]
HACHE = (TQ['saute'], 760, 158)                               # la hache qui saute : départ, durée du vol, où elle tombe


def sang(t): return 0 if t < TQ['C1'] else 1 if t < TQ['lache'] else 2 if t < TQ['C4'] else 3
def yeux(r, t, nt):
    e = u = None; dans = lambda a, d: a <= r < a + d
    if RQ['elan'] <= r < RQ['C5'] + 600: u = 'plisse'
    if RC[1] - 220 <= r: e = 'plisse'
    for k, (de, dt) in {1: (430, 130), 2: (900, 200), 3: (330, 130), 4: (480, 160)}.items():
        if dans(RC[k], de): e = 'ferme'
        if dans(RC[k], dt): u = 'ferme'
    if dans(RQ['garde'] - 220, 260): e = 'clos'
    if dans(RC[5], 500): e = 'ferme'
    if RC[5] + 500 <= r < RQ['leve'] + 200: e = 'clos' if r < RQ['leve'] - 100 else 'plisse'
    if RQ['leve'] + 200 <= r < RIN: e = 'grand'
    if RIN <= r < RQ['retient'] + 420: e = 'ferme'
    if RQ['retient'] + 420 <= r < RCRI + 900: e = 'grand'
    if r >= RCRI + 900: e = None
    if RQ['leve'] <= r < RIN: u = 'plisse'
    if RIN <= r < RCRI + 700: u = 'grand'
    if r >= RCRI + 700: u = None
    for a in (640, RCRI + 1900): e = 'clos' if dans(a, 100) else e
    for a in (1010, RQ['genoux'] + 900, RCRI + 1300, RCRI + 2500): u = 'clos' if dans(a, 100) else u
    return e, u


def souffle(r):
    def f(x):
        v = -.35 - .2 * math.sin(r / 850 - x / 70)
        for t0, x0, amp in [(RC[k], CONTACT[k][0], .5) for k in (1, 2, 3, 4)] + [(RW, CONTACT[5][0], 2.6), (RQ['retient'], XG + 14, 3.2)]:
            s = r - t0 - abs(x - x0) / .55
            if 0 < s < 2600: v += amp * (1 if x > x0 else -1) * math.exp(-s / 430 - abs(x - x0) / 330) * math.cos(s / 210)
        return v
    return f


# ---------- l'épée de feu ----------
def fil_lame(nt, xt, ty):
    """Points de la lame, de la garde à la pointe, dans l'image."""
    q = T.POSES[nt]; b = q.get('bassin', (0, 0)); a = math.radians(q['angle']); g = (T.OX + b[0] + q['garde'][0], T.OY + b[1] + q['garde'][1]); return [(xt - (g[0] + k * math.cos(a) - T.CENTRE), ty + g[1] + k * math.sin(a)) for k in range(3, 29)]


def feu_lame(a, pts, r, f, derriere=True):
    if f <= 0: return
    for i, (x, y) in enumerate(pts):
        u = i / len(pts); n = D.bruit(np.array(i / 3.2), np.array(r * .012 + i * .1), 5); h = (2 + 9 * f * (.35 + .65 * u)) * (.35 + 1.1 * float(n)); w = 1 + (.2 < u < .88) + (f > .7 and u < .7)
        for j in range(int(h) + 1):
            v = j / max(1, h)
            for z in range(-w, w + 1) if v < .45 else range(-w + 1, w) if v < .75 else (0,): C._pt(a, x + z + 1.4 * math.sin(r / 60 + i * .5 + j * .5) * v, y - j + 1, C.FEU[4 if v < .22 else 3 if v < .5 else 2 if v < .8 else 1])


# ---------- le regard qui change tout : le bandage, puis les yeux de Tobie ----------
_IN = {}
def bande_bras():
    """Gros plan : l'avant-bras d'Elodie, le linge serré, la tache qui a traversé. La grille de pixels est celle des regards."""
    N, H = 640, 66; yy, xx = np.mgrid[0:H, 0:N].astype(float); x = xx - N // 2; axe = 35 + x * .035; dem = 23 - .018 * x + 1.4 * np.sin(x / 38.); v = (yy - axe) / dem; a = np.zeros((H, N, 3)); rgb = lambda s: np.array([hx(c)[:3] for c in s.split()], float)
    f = rgb('10182c 182640 22384c 2c4c50'); a[:] = f[np.clip((1.6 + 1.2 * np.sin(x / 47. + yy / 9.) + .8 * np.sin(x / 13. - yy / 5.)).astype(int), 0, 3)]
    peau = rgb('7a3428 b45c48 dc8c6c f0b08c fcd8b8'); m = np.abs(v) < 1; lum = np.clip(2.9 - 2.1 * v - .9 * v * v + .25 * np.sin(x / 21.), 0, 4.9).astype(int); a[m] = peau[lum[m]]
    cuir = rgb('1c0e08 3c2018 643828 945a34 c08048'); g = np.abs(v) < 1.12; c = g & (x < -128); a[c] = cuir[np.clip(2.6 - 1.8 * v - .9 * (np.abs(np.sin(x / 31. + v * .9 + .6 * np.sin(x / 57.))) < .07) + .35 * np.sin(x / 44.), 0, 4.9).astype(int)][c]; a[g & (np.abs(x + 129) < 2)] = cuir[0]; a[g & (np.abs(x + 137) < 1.2)] = cuir[4]; a[g & (np.abs(x + 152) < .9) & (yy.astype(int) % 5 < 3)] = cuir[4]
    main = (x > 128) & (np.abs(v) < 1.02); a[main & (np.abs(x - 130 - 5 * v * v) < .9)] = peau[1]; a[main & (np.abs(x - 136 - 4 * v * v) < .7)] = peau[2]
    li = rgb('6c5a5c a08c84 ccbca4 ecdfc4 fffaea'); b = (np.abs(v) < 1.14 + .03 * np.sin(x / 7.)) & (x > -96) & (x < 98); tour = (x + 22 * v + 3 * np.sin(yy / 6.)) / 25.; q = tour - np.floor(tour); l_ = 3.2 - 1.5 * v - .6 * v * v + np.where(q < .10, -2.4, np.where(q < .26, .9, np.where(q > .86, -.9, 0))) + .35 * np.sin(x * 1.3 + yy * .4) * (np.sin(x * .9 - yy * 1.1) > .2); a[b] = li[np.clip(l_, 0, 4.9).astype(int)][b]
    noeud = lambda x0, y0, x1, y1, w: np.hypot(x - x0 - np.clip(((x - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), yy - y0 - np.clip(((x - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) - w
    for z in ((64, 24, 84, 6, 5), (66, 24, 100, 16, 4.4), (60, 26, 68, 24, 7)): d = noeud(*z); a[d < 1.4] = li[0]; a[d < 0] = li[3]; a[(d < -1.5) & (yy < z[1] - 1)] = li[4]
    _IN['b'] = a, b, li; return a


def insert(a, age, duree):
    """Bande du haut : le bandage, où le rouge gagne ; puis, dessous, les yeux de Tobie qui s'ouvrent."""
    if 'b' not in _IN:
        bande_bras(); regards_oeil = regards.oeil; regards.oeil = oeil_grand; _IN['t'] = V.elargir(regards.bande(regards.TOBIE, False, 4), regards.TOBIE, False); regards.oeil = regards_oeil
    br, li_, li = _IN['b']; br = br.copy(); H, N = br.shape[:2]; yy, xx = np.mgrid[0:H, 0:N]; x = xx - N // 2; w = 24 + 26 * lisse((age - 150) / 1100); tour = (x + 22 * (yy - 35) / 23) / 25.; d = np.hypot((x + 10) / 1.5, (yy - 33) * 1.05) + 5 * np.sin(np.arctan2(yy - 33, x + 10) * 5 + 1) + 3 * np.sin(np.arctan2(yy - 33, x + 10) * 11) + 6 * (np.floor(tour) % 2)
    R_ = np.array([(74, 12, 24), (128, 22, 32), (182, 36, 40), (222, 70, 60)], float); k = br.sum(2); t = np.digitize(k, (330, 470, 640))
    for lim, da in ((w + 6, 1), (w, 0)):
        m = li_ & (d < lim) & ((da == 0) | ((x + yy) % 2 == 0)); br[m] = R_[t][m]
    hh, ll = a.shape[:2]; Y, X = np.mgrid[0:hh, 0:ll]; s = max(0, min(1, (age - duree + 110) / 110)); a *= 1 - min(1, age / 110) * (1 - s) * np.array((.66, .7, .55))
    for im, y0, sens, t0, bord in ((br, 28 + V.BAS, -1, 0, (190, 244, 150)), (V.bande_vive('t', _IN['t'], age), 112 + V.BAS, 1, 620, (255, 214, 140))):
        q = age - t0
        if q < 0: continue
        g = ((1 - min(1, q / 150)) ** 2 + s ** 2) * 600; der = round(sens * (g - q * .005)); v = np.floor(Y - y0 + .035 * (X - ll / 2)).astype(int); u = X - der + (N - ll) // 2; m = (v >= 0) & (v < H) & (u >= 0) & (u < N); a[m] = im[v[m], u[m]]; b = ((v == -1) | (v == H) | (v == -2) | (v == H + 1)) & (u >= 0) & (u < N); a[b] = bord


def oeil_grand(d, s, cx, c, fin):
    """L'œil de regards.py, grand ouvert : sourcil haut, iris entier, pupille serrée."""
    h = regards.hexa; p = lambda *q: [(cx + s * x, y) for x, y in q]
    d.polygon(p((-34, 28), (-14, 13), (8, 14), (30, 31), (25, 47), (0, 54), (-24, 48)), fill=h(c['peau'][1])); d.polygon(p((-29, 34), (-16, 23), (4, 21), (24, 34), (17, 47), (-6, 51), (-23, 44)), fill=h('f6efe6')); d.polygon(p((-29, 34), (-16, 23), (4, 21), (24, 34), (14, 28), (2, 26), (-15, 28)), fill=h('b8a4b4'))
    ix, iy = cx + s * 1, 37
    for r, k in ((9.5, 0), (8.2, 1)): d.ellipse((ix - r, iy - r, ix + r, iy + r), fill=h(c['iris'][k]))
    d.pieslice((ix - 8, iy - 8, ix + 8, iy + 8), 20, 160, fill=h(c['iris'][2])); d.pieslice((ix - 6, iy - 5, ix + 6, iy + 7), 45, 135, fill=h(c['iris'][3])); d.ellipse((ix - 2.6, iy - 2.6, ix + 2.6, iy + 2.6), fill=h(c['cil'])); d.rectangle((ix - 5, iy - 6, ix - 2, iy - 3), fill=(255, 255, 250, 255)); d.point([(ix + 4, iy + 4), (ix + 5, iy + 4)], fill=h('fff0c0'))
    d.line(p((-22, 45), (-6, 51), (16, 47)), fill=h(c['peau'][3]), width=1); d.polygon(p((-33, 34), (-27, 26), (-16, 18), (5, 16), (27, 32), (25, 35), (4, 22), (-15, 24), (-27, 34)), fill=h(c['cil']))
    d.polygon(p((-37, 14), (-18, 4), (8, 4), (27, 13), (26, 17), (6, 11), (-16, 12), (-34, 18)), fill=h(c['poil'][1])); d.line(p((-30, 13), (-16, 7), (6, 6), (22, 12)), fill=h(c['poil'][2]), width=1)


# ---------- le gros plan : la hache saute ----------
TONS = np.array([(34, 6, 20), (122, 22, 32), (232, 96, 48), (255, 236, 184)], np.uint8)
def gros(k):
    Z = 3; l, h = LV // Z + 1, -(-HV // Z); cx, cy = CONTACT[5][:2]; x0, y0 = round(cx) - l // 2 + 6, SOL - 61; c = np.zeros((h, l, 3)); e = C.poser(c, elodie('b_bas', 0, 'ferme', 3)[0], XE[5] - AE - x0, SOL - M.SOL - y0); t = C.poser(c, V.tobie('remonte', 'plisse'), X5 - AT - x0, SOL - T.SOL - y0); z = lambda v: v.repeat(Z, 0).repeat(Z, 1)[:HV, :LV]
    c, m = z(c), z(e | t); yy, xx = np.mgrid[0:HV, 0:LV]; gx, gy = (cx - x0) * Z, (cy - y0) * Z; dx, dy = xx - gx, yy - gy; th, d = np.arctan2(dy, dx), np.hypot(dx, dy); v = np.where(np.sin(th * 21 + 4 * np.sin(th * 5 + k)) + .6 * np.sin(th * 37 + 2 * k) > .7 - d / 500, 2, 1); f = np.where(d < 44 + 12 * np.sin(th * 8 + k) + 6 * k, 3, v)
    ax, ay = dx * .5 - dy * .87, dx * .87 + dy * .5; arc = (np.abs(np.hypot(dx - 60, dy - 30) - 118) < 9 * np.clip((60 - dy) / 90, 0, 1)) & (dy < 50) & (dx < 60); f[arc] = 3
    lum = c @ np.array((.3, .59, .11)); g = np.digitize(lum, (44, 96, 158)); f[m] = g[m]; q = np.pad(m, 2); b = np.zeros_like(m)
    for i in range(5):
        for j in range(5): b |= q[i:i + HV, j:j + LV]
    f[b & ~m] = 0; o = TONS[3 - f] if k == 0 else TONS[f]; o = o.astype(float)
    for i in range(3): C.etoile(o, gx, gy, 20 + 14 * k, 54 - 12 * i, [tuple(TONS[0 if k == 0 else 3])] * 7, axe=-1.1 + .8 * i)
    rd = random.Random(k)
    for i in range(50): an, w = rd.uniform(-2.8, -.2), rd.uniform(40, 240); X, Y = gx + w * math.cos(an), gy + w * math.sin(an); [C._pt(o, X + i_, Y + j_, tuple(TONS[0 if k == 0 else 3])) for i_ in range(3) for j_ in range(2 + i % 3)]
    s = (5, -4, 3, -2, 0)[k]; return np.uint8(o[:, np.clip(np.arange(LV) - s, 0, LV - 1)])


def hache_vol(a, t):
    u = (t - HACHE[0]) / HACHE[1]
    if u < 0: return
    x0, y0 = CONTACT[5][:2]
    if u < 1: x, y, ang = x0 + (HACHE[2] - x0) * u, y0 + (SOL + 4 - y0) * u - 4 * 84 * u * (1 - u), -40 - 40 * int(u * 22)
    else: x, y, ang = HACHE[2], SOL + 5 - 5 * abs(math.sin(min(1, (t - HACHE[0] - HACHE[1]) / 170) * math.pi)), 186
    im = np.zeros((72, 72, 4), np.uint8); q = math.radians(ang)
    for i, j, c in M.hache(ang % 360):
        X, Y = 36 + i - round(13 * math.cos(q)), 36 + j - round(13 * math.sin(q))
        if 0 <= X < 72 and 0 <= Y < 72: im[Y, X] = c
    if u >= 1: C.ombre(a, x, SOL + 9, 17)
    C.poser(a, D.au_couchant(im, 1), round(x) - 36, round(y) - 36)


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; g = round((r - RC[5]) / C.IMAGE)
    if 1 <= g <= GROS: return gros(g - 1)
    ne, xe, _ = E_.a(t); nt, xt, _ = T_.a(t); vent = souffle(r); dx, dy = C.secousse(r, SECOUSSES); fige = RIN <= r < RIN + INSERT
    f_ = lisse((r - RQ['recule']) / 500) * (1 - lisse((r - RQ['retient']) / 620)); f_ = max(f_, 0); soir = .06 + .9 * lisse(r / (len(TABLE) * C.IMAGE)); choc = max([max(0, 1 - (r - RC[k]) / 420) for k in (1, 2, 3, 4) if r >= RC[k]] + [0]); sil = lisse((r - RQ['leve']) / 500) * (1 - lisse((r - RCRI) / 900)); sombre = max(.42 * choc, .55 * sil, .25 * f_)
    brule = None if r < RQ['traine'] else (X5 + 24, 6 + 40 * lisse((r - RQ['traine']) / 900), 1 - lisse((r - RQ['leve']) / 1800))
    rr = RIN if fige else r; a = D.fond(rr, 0, vent, soir, brule); herbe = D._F['masque_sol']
    if sombre: C.assombrir(a, sombre)
    vib = lambda f: round(f * (1 - arret) * (1 if n % 2 else -1)) if arret is not None and not fige else 0
    re_, rt = yeux(r, t, nt); tremble = round(.9 * math.sin(r / 23)) if nt in ('retient1', 'retient2') and r < RCRI + 300 else 0; peine = round(.8 * math.sin(r / 37)) if ne in ('b_souffre0', 'b_souffre1', 'b_plie', 'b_genou0') else 0
    ime, rep = elodie(ne, 0, re_, sang(t)); imt = V.tobie(nt, rt); ox, oy, tx, ty = xe - AE + vib(2 if t in (TQ['C2'], TQ['C3']) else 1) + peine, SOL - M.SOL, xt - AT - vib(1) + tremble, SOL - T.SOL
    vide = np.zeros((D.HAUT, D.LARGE, 3)); me, mt = C.poser(vide, ime, ox, oy), C.poser(vide, imt, tx, ty); V.ombre_portee(a, me | mt); C.ombre(a, xe, SOL, 15); C.ombre(a, xt, SOL, 17); pts = fil_lame(nt, xt + tremble, ty)
    if t >= HACHE[0] + HACHE[1]: hache_vol(a, t)
    if f_: V.lueur(a, xt - 10, SOL + 2, 60 + 50 * f_, (140, 60, 18), .6 * f_ * (.9 + .1 * math.sin(r / 41)), herbe); feu_lame(a, pts, rr, f_)
    ordre = [(imt, tx, ty), (ime, ox, oy)] if TQ['C2'] - 280 <= t < TQ['C2'] + 200 else [(ime, ox, oy), (imt, tx, ty)]
    for im, x, y in ordre: C.poser(a, im, x, y)
    if f_ > .2:                                               # le fil de la lame rougeoie, des braises s'en détachent
        for i, (x, y) in enumerate(pts):
            if (i + int(rr / 60)) % 3: C._pt(a, x, y, C.FEU[5 if i % 2 else 4])
        C.lumiere(a, *pts[14], 40, (90, 38, 10), .5 * f_, 4, mt | me); rd = random.Random(8)
        for i in range(int(16 * f_)): u = (rr / 700 + rd.random()) % 1; x, y = pts[rd.randrange(26)]; C._pt(a, x + 9 * u + 3 * math.sin(6 * u + i), y - 24 * u, C.FEU[max(1, 5 - int(5 * u))])
    if TQ['traine'] <= t < TQ['C5']:                          # la pointe laboure l'herbe
        x, y = pts[-1]; V.gerbe(a, x, min(SOL + 2, y), (r - RQ['traine']) % 170 + 10, -.7, 9, .26, int((r - RQ['traine']) / 170), 300)
    if TQ['lache'] <= t and sang(t) >= 2 and r < RCRI + 1200:  # quelques gouttes
        for i in range(3):
            u = ((r + 430 * i) % 1300) / 520
            if u < 1: lx, ly = rep['linge'][0] + ox + i - 1, rep['linge'][1] + oy + 2; y = ly + (SOL + 2 - ly) * u * u; C._pt(a, lx, y, SANG[2]); C._pt(a, lx, y - 1, SANG[1])
    if HACHE[0] <= t < HACHE[0] + HACHE[1]: hache_vol(a, t)
    effets(a, r, t, xe, xt, me | mt, herbe)
    if t >= TQ['leve'] + 240 and t < TQ['abat']: q = r - reel(TQ['leve'] + 300); C.etoile(a, *pts[-2], q, 12, C.FEU, duree=260)
    q = r - RQ['retient']
    if 0 <= q < 900:                                          # le souffle du coup retenu passe sur elle et couche l'herbe
        C.anneau(a, XG + 12, SOL + 1, q, 110, 520, C.FEU, .2, 1, 3)
        for k in range(2): C.poussiere(a, XG + (-26, 24)[k], SOL + 1, q - 40 * k, (-1, 1)[k], .7, 460, 70 + k)
        C.etincelles(a, *pts[-1], q, 2.6, 18, 1.2, .3, 620, C.FEU, 14, SOL + 4)
    D.devant(a, rr, 0, vent, brule); D.vie(a, rr, 1 - .8 * sil)
    if sil: a *= 1 - (.35 * sil * np.clip((np.arange(D.HAUT) - SOL - 8) / 26, 0, 1))[:, None, None]
    v = V.secouer(a, dx, dy)
    if RQ['regards'] <= r < RQ['regards'] + DREG: V.regards_larges(v, r - RQ['regards'], DREG)
    if fige: insert(v, r - RIN, INSERT)
    V.bulle(v, r - RCRI - 30); return np.uint8(np.clip(v, 0, 255))


def effets(a, r, t, xe, xt, corps, herbe):
    arcs = {1: (xt - 2, SOL - 46, 36, -.35 * math.pi, -.96 * math.pi, 8), 2: (xe + 4, SOL - 32, 40, -math.pi * .98, -.06, 7), 3: (xt - 2, SOL - 46, 38, -.3 * math.pi, -.98 * math.pi, 9), 4: (xt - 4, SOL - 34, 40, -.05 * math.pi, -.86 * math.pi, 8), 5: (xt - 2, SOL - 24, 42, .2 * math.pi, 1.3 * math.pi, 9)}
    for k in (1, 2, 3, 4, 5):
        q = r - (RC[k] if k < 5 else RW); x, y = CONTACT[k][:2]; f = (1, .95, 1.15, 1.2, 1.5)[k - 1]; feu = k >= 4
        if -5 < q < 95: C.croissant(a, *arcs[k], C.FEU if feu else C.ACIER, u=max(0, q) / 130)
        if 0 <= q < 900:
            l = max(0, 1 - q / 180); C.lumiere(a, x, y, 46 * f, (150, 120, 90), .7 * l, masque=corps); V.lueur(a, x, SOL, 80 * f, (120, 80, 36), .6 * l, herbe); C.etoile(a, x, y, q, round(13 * f), C.ACIER if q < 40 else C.FEU, axe=(-1.1, -1.4, .9, -.6, -1.3)[k - 1], duree=140)
            V.gerbe(a, x, y, q, (-1.9, -.8, -2.4, -2.6, -2.)[k - 1], round(34 * f), .42 * f, 3 + k); C.etincelles(a, x, y, q, (-1.2, -2.2, -2.6, -2.8, -1.8)[k - 1], 8, 1.6, .25, 300, C.ACIER, 13 + k, SOL + 3); C.poussiere(a, xe - 14, SOL, q, -1, .7 + .3 * (k > 2), graine=k); C.poussiere(a, xt + 14, SOL, q, 1, .7, graine=k + 5)
    for i in range(4): C.poussiere(a, DT - 28 * i, SOL, r - reel(TQ['elan'] + 260 + 70 * i), 1, .9, graine=30 + i)
    for i in range(3): C.poussiere(a, XE[3] - 8 - 6 * i, SOL, r - RC[3] - 130 - 45 * i, 1, .9, graine=40 + i); C.poussiere(a, XE[4] - 10 - 5 * i, SOL, r - RC[4] - 130 - 45 * i, 1, 1., graine=45 + i)
    q = r - reel(TQ['saute'] + 230)
    for i in range(2): C.poussiere(a, XG + (-22, 18)[i], SOL + 1, q - 40 * i, (-1, 1)[i], .7, 460, 50 + i)
    q = r - reel(HACHE[0] + HACHE[1])
    for i in range(4): C.poussiere(a, HACHE[2] - 8 + 6 * i, SOL + 6, q - 30 * i, (-1, 1)[i % 2], .9, 520, 60 + i)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); print('%.1f s' % (len(TABLE) * C.IMAGE / 1000), {k: round(v) for k, v in RQ.items()}, 'gros', round(RW), 'insert', round(RIN), 'hache', round(reel(HACHE[0] + HACHE[1])), 'X', XT, {k: tuple(round(v, 1) for v in c) for k, c in CONTACT.items()}, 'XF', XF)
    if len(sys.argv) > 2:
        nom = {**{k: round(v) for k, v in RQ.items()}, 'IN': round(RIN)}; lire = lambda v: sum(nom[p] if p in nom else int(p) for p in v.split('+')); V.controle(out, 'blesse', [lire(v) for v in sys.argv[2:]], image, len(TABLE)); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=8)
    V.planche(V.palette(im, ((RQ['regards'] + 700, 4), (RIN + 1400, 6), (RW, 2), (RQ['traine'] + 300, 3)), [elodie('b_garde0', 0, None, 3), elodie('b_genou1', 0, None, 3), (V.tobie('garde0'),), (V.tobie('leve1'),)]), os.path.join(out, 'duel-blesse.webp')); print(len(im), 'images')
