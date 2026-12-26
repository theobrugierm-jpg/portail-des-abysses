"""« Et si... » : le sacrifice de Lisa face à Samson (scénario de Théo, 26/12/2026). Hors de l'histoire officielle.
Partition dans partition.py, personnages dans troupe.py et ours.py, décor dans decor.py. Ici : effets, bulles, caméra et rendu.
Usage : python3 sacrifice.py DOSSIER [instants de l'action à contrôler, en ms ; +n : n images plus tard ; option SEC = sans effets]"""
import json, math, os, random, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import partition as Q, duel as DL
from partition import *
import decor as D
import duel_crepuscule as DU                                  # flammes, auras, gerbes d'étincelles : mêmes recettes que le duel au crépuscule
P = D.P; LV, HV, MARGE = 320, 180, D.MARGE; yy, xx = D.yy, D.xx; hx = T.hx
VERT = [tuple(c[:3]) for c in T.VIVE]; FEU = C.FEU; C.TERRE = [hx('2e2a28'), hx('564c44'), hx('80746a'), hx('ada397')]
MIEL = [(90, 48, 32), (168, 84, 44), (224, 138, 58), (248, 196, 104), (255, 240, 184), (255, 251, 232), (255, 255, 255)]
SEC = False


def ici(f):
    """Aucun effet avant son heure."""
    return lambda a, x, y, age, *k, **q: f(a, x, y, age, *k, **q) if age >= 0 and -60 < x < D.LARGE + 60 else None
etinc, etoile, anneau, pouss, gerbe = (ici(f) for f in (C.etincelles, C.etoile, C.anneau, C.poussiere, DU.gerbe))
RC = {k: reel(t) for k, t in dict(c1=C1, c2=C2, c3=C3, c4=C4, tombe=TOMBE, devie=DEVIE, f1=F1 + VOL, f2=F2 + VOL, f3=F3 + VOL, bloc=BLOC, stop=STOP, h1=H1, h2=H2, h3=H3, touche=TOUCHE, h4=H4, soll=SOLL, evs=EVS2, evl=EVL2, choc=CHOC).items()}
GROS = 7; REXP = RC['choc'] + (GROS + 2) * C.IMAGE; RREG = reel(REG); DREG = 1500
SEC_ = [(RC['c1'], .45, (1, .1)), (RC['c2'], .65, (-.6, 1)), (RC['c3'], .6, (-.6, -.8)), (RC['c4'], .95, (-1, .2)), (RC['tombe'], .6, (0, 1)), (RC['devie'], .7, (.6, .8)), (reel(POSE), .4, (0, 1)), (reel(LANCE), .3, (0, 1)), (RC['f1'], .35, (1, -.3)), (RC['f2'], .35, (1, .3)), (RC['f3'], .4, (1, 0)),
        (reel(DECO), .5, (-1, 0)), (RC['bloc'], .95, (1, .2)), (RC['stop'], .8, (1, .5)), (RC['h1'], .35, (-1, 0)), (RC['h2'], .85, (0, 1)), (RC['touche'], .55, (.7, .7)), (RC['h4'], 1., (-1, -.5)), (RC['soll'], .5, (0, 1)), (reel(RECUL + 420), .4, (0, 1)), (RC['evs'], .9, (0, 1)), (RC['evl'], .5, (0, 1)), (reel(RUE), .5, (0, .6)), (REXP, 1.25, (.7, 1)), (REXP + 330, 1.1, (-.8, 1)), (REXP + 660, .9, (.6, .8)), (reel(CHUTE + 200), .25, (0, 1))] + [(reel(t), f, v) for t, f, v in DL.SECOUSSES]


# --- Vent.
def souffle(t, r):
    calme = 1 - lisse((t - ELAN - 200) / 400) * (t < RUE); apres = lisse((t - NET + 1500) / 2500) if t > CHOC else 1
    ond = [(RC[k], x, a) for k, x, a in (('c2', P2[0], 1), ('c4', P4[0], 1.8), ('devie', P5[0], 1.4), ('bloc', XSB - 20, 3.2), ('stop', XSTOP, 2.4), ('h2', XS_2 - 40, 2.2), ('h4', P7[0], 2.4), ('evs', XSF, 3.6), ('evl', XLF, 2.6)) if 0 < r - RC[k] < 3000]
    ch = lisse((t - CHARGE) / 900) * (t < DECO); ev = lisse((t - EVS2) / 1200) * (t < SILENCE); q = r - REXP
    def f(x):
        v = (.42 + .25 * math.sin(r / 850 - x / 70)) * calme * apres + ch * 1.5 * max(-1, min(1, (XLB - x) / 26)) * math.exp(-abs(x - XLB) / 150) + ev * calme * 1.5 * max(-1, min(1, (x - XSF) / 22)) * math.exp(-abs(x - XSF) / 110) * (.7 + .3 * math.sin(r / 70 + x))
        for t0, x0, amp in ond:
            s = r - t0 - abs(x - x0) / .55
            if s > 0: v += amp * (1 if x > x0 else -1) * math.exp(-s / 430 - abs(x - x0) / 330) * math.cos(s / 210)
        if 0 < q < 2500 and q > abs(x - XC) / .9: v += (1 if x > XC else -1) * 6 * math.exp(-q / 1400)
        return v
    return f


# --- Petites choses.
def fleche(a, x, y, ang, long=17, plantee=False, verte=False):
    """Pointe en (x, y), empennage vers `ang` (degrés)."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang)); w = [(x + c * i, y + s * i) for i in range(long)]
    for u, v in w: C._pt(a, u, v + 1, hx('241812'))
    for i, (u, v) in enumerate(w): C._pt(a, u, v, VERT[5] if verte else hx('f2d8a0') if i % 7 else hx('b88450'))
    for u, v in w[-5:]: C._pt(a, u - s, v + c, hx('8ae070')); C._pt(a, u + s, v - c, hx('4cb05a'))
    if not plantee:
        for i, j in ((0, 0), (1, 0), (2, 0), (1, 1), (1, -1)): C._pt(a, x + c * i - s * j, y + s * i + c * j, hx('eef4f8'))


def feuilles(a, x, y, age, n, g, force=1., teintes=None, vie=1500, haut=1.):
    if age < 0: return
    r = random.Random(g); te = teintes or VERT[2:6]
    for i in range(n):
        an = r.uniform(-3.0, -.2); v = r.uniform(.05, .22) * force; q = age - r.uniform(0, 90); d = r.uniform(.5, 1) * vie; X0, Y0 = x + r.uniform(-9, 9), y + r.uniform(-12, 12) * haut
        if not 0 < q < d: continue
        X = X0 + math.cos(an) * v * 280 * (1 - math.exp(-q / 280)) + 4 * math.sin(q / 150 + i); Y = min(SOL + 1 + i * 5 % 9, Y0 + math.sin(an) * v * 280 * (1 - math.exp(-q / 280)) + .00004 * q * q); c = te[i % len(te)]
        C._pt(a, X, Y, c); C._pt(a, X + 1, Y - (int(q / 100 + i) % 2), c)


def trait_vert(a, x0, x1, y, r, f):
    """La flèche chargée : un trait d'énergie, cœur blanc, deux filets qui s'enroulent."""
    for x in range(int(min(x0, x1)), int(max(x0, x1)) + 1):
        w = (4.6 + 1.2 * math.sin(x / 5 - r / 28)) * f * min(1, (x - min(x0, x1) + 3) / 26)
        for j in range(-int(w) - 1, int(w) + 2):
            e = abs(j) / max(w, .5)
            if e <= 1: C._pt(a, x, y + j, VERT[6 if e < .35 else 5 if e < .6 else 4 if e < .82 else 3])
        for k in (0, math.pi): C._pt(a, x, y + (w + 4) * math.sin(x / 7 - r / 45 + k), VERT[4 if math.cos(x / 7 - r / 45 + k) > 0 else 2])


def halo(a, x, y, r, teinte, f, corps=None): C.lumiere(a, x, y, r, teinte, f, 4, corps) if f > 0 else None
def lueur(a, x, y, r, teinte, f): DU.lueur(a, x, y, r, teinte, f, D.monter()['masque_sol']) if f > .02 else None


# --- Lettres 5x7 et bulles.
G = {}
def _l(s, *t):
    for c, g in zip(s, t): G[c] = g.split('/')
_l('abcdefhijlmnopqrstuvx', '//.XX/...X/.XXX/X..X/.XXX', 'X/X/XXX/X..X/X..X/X..X/XXX', '//.XX/X/X/X/.XX', '...X/...X/.XXX/X..X/X..X/X..X/.XXX', '//.XX/X..X/XXXX/X/.XXX', '.XX/X/XXX/.X/.X/.X/.X', 'X/X/XXX/X..X/X..X/X..X/X..X', 'X//X/X/X/X/X', '..X//..X/..X/..X/X.X/.X', 'X/X/X/X/X/X/X', '//XXXX/X.X.X/X.X.X/X.X.X/X.X.X', '//XXX/X..X/X..X/X..X/X..X', '//.XX/X..X/X..X/X..X/.XX', '//XXX/X..X/X..X/XXX/X/X', '//.XXX/X..X/X..X/.XXX/...X/...X', '//X.X/XX/X/X/X', '//.XX/X/.X/..X/XX', '.X/.X/XXX/.X/.X/.X/..X', '//X..X/X..X/X..X/X..X/.XXX', '//X...X/X...X/.X.X/.X.X/..X', '//X..X/X..X/.XX/X..X/X..X')
_l('MPNLISATECDJR', 'X...X/XX.XX/X.X.X/X.X.X/X...X/X...X/X...X', 'XXX/X..X/X..X/XXX/X/X/X', 'X..X/XX.X/XX.X/X.XX/X.XX/X..X/X..X', 'X/X/X/X/X/X/XXXX', 'X/X/X/X/X/X/X', '.XXX/X/X/.XX/...X/...X/XXX', '.XX/X..X/X..X/XXXX/X..X/X..X/X..X', 'XXXXX/..X/..X/..X/..X/..X/..X', 'XXXX/X/X/XXX/X/X/XXXX', '.XXX/X/X/X/X/X/.XXX', 'XXX/X..X/X..X/X..X/X..X/X..X/XXX', '...X/...X/...X/...X/...X/X..X/.XX', 'XXX/X..X/X..X/XXX/X.X/X..X/X..X')
_l('!?.,…-\'', 'X/X/X/X/X//X', '.XX/X..X/...X/..X/.X//.X', '//////X', '//////X/X', '//////X.X.X', '////XXX', 'X/X')
ACC = {'â': ('a', '^'), 'ê': ('e', '^'), 'û': ('u', '^'), 'é': ('e', '/'), 'à': ('a', '`'), 'è': ('e', '`')}; MARQUE = {'^': ((1, 0), (2, 0), (0, 1), (3, 1)), '/': ((2, 0), (1, 1)), '`': ((1, 0), (2, 1))}


def largeur(l, e=1): return sum((3 if c == ' ' else max(len(q) for q in G[ACC.get(c, (c,))[0]]) + 1) * e for c in l) - e
def ecrire(a, l, x, y, c, e=1):
    for ch in l:
        if ch == ' ': x += 3 * e; continue
        b, m = ACC.get(ch, (ch, None)); g = G[b]; px = [(i, j) for j, q in enumerate(g) for i, v in enumerate(q) if v == 'X'] + ([(i, j - 1) for i, j in MARQUE[m]] if m else [])
        for i, j in px: X, Y = x + i * e, y + j * e; a[max(0, Y):max(0, Y + e), max(0, X):max(0, X + e)] = c
        x += (max(len(q) for q in g) + 1) * e


def bulle(v, lignes, cx, cy, vers, age, duree, ton='normal'):
    """ton : normal, crie (déchirée, rouge) ou souffle (petite, pâle). Les lettres apparaissent d'un coup : on lit à son rythme."""
    if not 0 <= age < duree: return
    crie = ton == 'crie'; e = 2 if crie else 1; w = max(largeur(l, e) for l in lignes); h = len(lignes) * 11 * e - 3 * e; k = .6 if age < 34 else 1.1 if age < 90 else 1
    if crie and age < 700: cx += (1 if int(age / 33) % 2 else -1) * (2 if age < 250 else 1)
    hw, hh = (w / 2 + (16 if crie else 7)) * k, (h / 2 + (11 if crie else 6)) * k; m_ = hw * (.26 if crie else 0) + 6; cx = min(LV - m_ - hw, max(m_ + hw, cx)); im = Image.new('1', (LV, HV)); d = ImageDraw.Draw(im)
    if crie: r = random.Random(4); d.polygon([(cx + hw * q * math.copysign(abs(math.cos(z)) ** .8, math.cos(z)), cy + hh * q * math.copysign(abs(math.sin(z)) ** .8, math.sin(z))) for z, q in ((i / 34 * 2 * math.pi, (1.15 if i % 2 == 0 else .86) * (1 + .08 * r.random())) for i in range(34))], fill=1)
    else: d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 5, fill=1)
    bx = min(cx + hw - 9, max(cx - hw + 9, vers[0])); L_ = math.hypot(vers[0] - bx, vers[1] - cy) or 1; q = min(1, (abs(hh) + 11) / L_); by = cy + hh * (1 if vers[1] > cy else -1) * .6; d.polygon([(bx - 4, by), (bx + 4, by), (bx + (vers[0] - bx) * q, cy + (vers[1] - cy) * q)], fill=1)
    m = np.array(im); g = m.copy()
    for _ in range(2 if crie else 1): g = D.nd.binary_dilation(g)
    v[g] = (34, 26, 36); v[m] = (255, 247, 228) if ton != 'souffle' else (226, 232, 220)
    if age < 34: return
    for i, l in enumerate(lignes): ecrire(v, l, round(cx - largeur(l, e) / 2), round(cy - h / 2 + 11 * e * i), (196, 34, 40) if crie else (52, 34, 40) if ton != 'souffle' else (70, 84, 78), e)


DITS = [  # (début, fin, qui, lignes, hauteur au-dessus de la tête, ton)
    (ORDRE + 100, ORDRE + 1000, 'L', ['Mâchefer !'], 26, 'normal'), (ORDRE + 1050, NON - 250, 'L', ['Prends-la sur ton dos,', 'et cours !'], 30, 'normal'), (NON, TOURNE - 60, 'E', ['Non… Lisa !'], 24, 'normal'), (CRI, PARTI - 150, 'E', ['LISAAA !'], 34, 'crie'),
    (REND, REND + 1450, 'S', ['Rends-toi.'], 20, 'normal'), (JAMAIS, JAMAIS + 1000, 'E', ['Jamais.'], 24, 'normal'), (DL.RELEVE, DL.RELEVE + 1300, 'S', ['Relève-toi.'], 20, 'normal'),
    (MOT1, MOT2 - 250, 'L', ['Tu as déjà perdu.'], 26, 'normal'), (MOT2, MOT2 + 2500, 'L', ['Elodie doit être loin,', 'maintenant.'], 30, 'normal'), (MOT3, MOT3 + 2550, 'S', ['Ce court acte de bravoure', 'te coûtera la vie.'], 22, 'normal'), (MOT4, MOT4 + 1100, 'L', ['Je sais.'], 26, 'normal'),
    (NOM, NOM + 1100, 'S', ['Ton nom ?'], 20, 'normal'), (REP, REP + 1700, 'L', ['Lisa. De Roc-aux-Cerfs.'], 26, 'normal'), (MOT5, MOT5 + 1700, 'L', ['Cours… Elo…'], 26, 'souffle')]


# --- Les acteurs à l'instant t : [(nom, image, x, y du coin, repères, x du corps, hauteur)].
def poses(t, r):
    l = {}; m = Q.M.a(t); gd = T.gauche
    if m:
        n, x, z, o, _ = m; im = O.machefer(n); mir = o.get('m'); l['M'] = [gd(im) if mir else im, round(x) - (143 - O.CX if mir else O.CX), SOL + 1 - O.SOL - round(z), {}, x, z]; sx, sy = O.SELLE(n); sx = x + (-1 if mir else 1) * (sx - O.CX); sy = sy - O.SOL + SOL + 1 - z
    e = Q.E.a(t)
    if e:
        n, x, z, o, _ = e; im, rep = T.elodie(n, o.get('expr'))
        if o.get('dos') and m: x, y = sx, sy + 13
        else: y = SOL - z
        l['E'] = [im, round(x) - T.CX_E, round(y) - T.SOL_E, rep, x, SOL - y]
    li = Q.L.a(t)
    if li:
        n, x, z, o, age = li; pn = Q.L.pose(t); f = o.get('f', 3); ch = 0; lam = 0; ph = 0
        if t < DECO and t > CHARGE: ch = 0 if t < CHARGE + 500 else 1 if t < CHARGE + 1100 else 2 + int(r / 80) % 2
        elif o.get('ch') and t > EVL: ch = int(t > EVL + 400)
        if T.POSES_L[n]['arme'] == 'lame':
            lam = 40 if t > LAME + 700 else 40 * lisse((t - LAME) / 700) + 1; ph = int(r / 60) % 4
            if DISSOUT < t: lam = max(0, 40 * (1 - (t - DISSOUT) / 700))
            lam = round(lam / 4) * 4
        if o.get('dos') and m: x, y = sx + 1, sy + 11
        else: y = SOL - z
        im, rep = T.lisa(pn, f, o.get('expr'), ch, lam, ph, 0 if t < COUVRE else 2)
        if o.get('m'): im = gd(im); rep = {k: (T.LL - 1 - v[0], v[1]) if isinstance(v, tuple) else v for k, v in rep.items()}
        l['L'] = [im, round(x) - (T.LL - 1 - T.CX_L if o.get('m') else T.CX_L), round(y) - T.SOL_L, rep, x, SOL - y]
    s = Q.S.a(t)
    if s:
        n, x, z, o, _ = s; ev = EVS2 < t < CHOC + 400; ph = int(r / 90) % 8 + 1; vif = ph if EVS < t < COUVRE else 0; tiede = 0
        im, rep = T.samson(Q.S.pose(t), vif, o.get('yeux'), t > CHOC + 400, ph if ev else 0, COUVRE < t < EPIL); mir = not o.get('m')
        l['S'] = [gd(im) if mir else im, round(x) - (T.E.L - 1 - T.SX if mir else T.SX), SOL - T.SSOL - round(z), rep, x, z, mir]
    return l
def point_s(q, nom):
    x, y = q[3][nom]; return q[1] + (T.E.L - 1 - x if q[6] else x), q[2] + y
def point(q, nom): return q[1] + q[3][nom][0], q[2] + q[3][nom][1]


# --- Le gros plan du choc : nouveau dessin, trois fois plus grand, quatre tons ; vert pour elle, feu pour lui.
TV = np.array([(6, 26, 22), (16, 78, 50), (74, 190, 92), (236, 255, 206)], np.uint8); TF = np.array([(36, 6, 18), (126, 24, 28), (232, 98, 40), (255, 236, 178)], np.uint8)
def _bout():
    s, l = T.samson('choc', 3, None, False, 3), T.lisa('choc', 4, 'plisse', 0, 40, 1); a = math.radians(-10); lx, ly = l[1]['main'][0] - T.CX_L, l[1]['main'][1] - T.SOL_L; return XLC + lx + 24, SOL + ly - 5
CXC, CYC = _bout(); CXC = XC
_G = {}
def gros_plan(k):
    e = k // 2
    if e not in _G:
        Z = 3; l, h = 108, 62; x0, y0 = XC - 54, SOL - 56
        def grand(im, x, y):
            s = np.zeros((h, l, 3)); v = C.poser(s, im, x - x0, y - y0); g = Image.fromarray(np.dstack([s, v * 255]).astype(np.uint8), 'RGBA')
            for _ in range(3): g = T.E.double(g)
            i, j = ((np.arange(LV) + .5) * 8 / Z).astype(int), ((np.arange(HV) + .5) * 8 / Z).astype(int); j = np.clip(j, 0, h * 8 - 1); i = np.clip(i, 0, l * 8 - 1); g = np.array(g)[j][:, i]; return g[..., 3] > 0, g[..., :3] @ np.array((.3, .59, .11)) / 255
        d = 5 - 2 * e; ims = T.gauche(T.samson('choc', 0)[0]); iml = T.lisa('choc', 4, None, 0, 0)[0]; ms, ls = grand(ims, XSC + d - (T.E.L - 1 - T.SX), SOL - T.SSOL); ml, ll = grand(iml, XLC - d - T.CX_L, SOL - T.SOL_L)
        cx, cy = (CXC - x0) * Z, (SOL - 40 - y0) * Z; Y, X = np.mgrid[0:HV, 0:LV]; dx, dy = X - cx, Y - cy; rr = np.hypot(dx, dy); th = np.arctan2(dy, dx); rd = random.Random(e + 5); f = np.full((HV, LV), 2); cote = dx + dy * .3 > 0
        for n in range(90): t0 = rd.uniform(-math.pi, math.pi); deb = rd.uniform(40, 150); w = rd.uniform(.008, .05); ton = rd.choice((0, 1, 1, 3, 3)); q = np.abs((th - t0 + math.pi) % (2 * math.pi) - math.pi); f[(rr > deb) & (q < w * np.clip((rr - deb) / 60, 0, 1.6))] = ton
        f[(rr > 150 + 22 * np.sin(5 * th + e)) & (f == 2)] = 1; f[rr < 44 + 10 * e + 60 * np.abs(np.cos(th * 2 + .5 + .3 * e)) ** 16] = 3; terre = Y > (SOL + 1 - y0) * Z + 3 * np.sin(X / 9.); f[terre] = 0
        for m, lu, sg in ((ms, ls, -1), (ml, ll, 1)):
            c = np.where(lu < .16, 0, np.where(lu < .36, 1, np.where(lu < .62, 2, 3))); b = m & ~D.nd.binary_erosion(m); c[b] = 0; g = D.nd.binary_dilation(m, iterations=2) & ~m; f[g] = 0; f[m] = c[m]; cote[m | g] = sg < 0
        co = (np.abs(dx) / (56 + 26 * e)) ** .5 + (np.abs(dy) / (70 + 22 * e)) ** .5 < 1; f[co] = 3; bx, by = 150, 41
        for sg, (hx0, hy0), n in ((-1, (XSC + d - 58 - 12 + 37 - 0 - x0 + 0, SOL - 36 - y0), 1), (1, (XLC - d + 26 - x0, SOL - 24 - y0), 0)):     # les deux lames, retracées nettes, se croisent au centre
            hx0, hy0 = hx0 * Z, hy0 * Z; vx, vy = (92 if sg < 0 else 190) - hx0, (16 if sg < 0 else 0) - hy0; L_ = math.hypot(vx, vy); u, v = (X - hx0) * vx / L_ + (Y - hy0) * vy / L_, -(X - hx0) * vy / L_ + (Y - hy0) * vx / L_
            for w, ton in ((8.5, 0), (6, 1 if n else 2), (3.6, 3)): m = (u > 0) & (u < L_) & (np.abs(v) < w * np.clip((L_ - u) / 26, .08, 1)); f[m] = ton; cote[m] = sg < 0
            if n: m = (u > 10) & (u < L_ * .5) & (np.abs(v) < 1.2); f[m] = 2
        ce = (np.abs(X - bx) / (20 + 9 * e)) ** .55 + (np.abs(Y - by) / (30 + 9 * e)) ** .55 < 1; f[D.nd.binary_dilation(ce, iterations=1) & ~ce] = 2; f[ce] = 3; dx, dy = X - bx, Y - by
        for n in range(40 + 8 * e):
            t0 = rd.uniform(-math.pi, .2); q = rd.uniform(26, 60) + e * 20 + 90 * rd.random() ** 2; lo, w = rd.uniform(3, 14), rd.uniform(1.2, 3.4); ex, ey = dx - q * math.cos(t0), dy - q * math.sin(t0); u, v = ex * math.cos(t0) + ey * math.sin(t0), -ex * math.sin(t0) + ey * math.cos(t0); m = np.abs(u) / lo + np.abs(v) / w < 1; f[m] = 0 if n % 3 else 3
        _G[e] = np.where(cote[..., None], TF[f], TV[f])
    dx, dy = ((0, 0), (4, -3), (-4, 3), (3, 2), (-2, -2), (2, 1), (-1, 0))[k % 7]; i = np.clip(np.arange(HV) - dy, 0, HV - 1); j = np.clip(np.arange(LV) - dx, 0, LV - 1); return _G[e][i][:, j]


# --- Les regards : mêmes yeux dessinés que dans le duel, aux couleurs de Lisa et de Samson.
import regards as RG
LISA_R = dict(peau=('fde4cc', 'f4b896', 'd98a70', 'a85a50'), iris=('3a2210', '7a4c22', 'b8863e', 'f0cc78'), poil=('2a1410', '4a2418', '7a4426', 'c08a4c'), cil='140a0c', soleil=1); SAMSON_R = dict(peau=('f6cba6', 'dc9068', 'b86044', '80382e'), iris=('6a2408', 'c05a0c', 'ffa028', 'fff09a'), poil=('5a140a', '96280c', 'd8521a', 'ff9a3a'), cil='1a080a', soleil=-1)
_R = {}
def regards(v, age):
    if not _R: _R.update(e=RG.bande(LISA_R, True, 8), t=RG.bande(SAMSON_R, False, 4))
    RG._B.update(_R); RG.poser(v, age, DREG)


# --- L'explosion et la poussière.
def explosion(a, q):
    """Deux dômes qui n'en font qu'un : la forêt à gauche, le feu à droite. Une seule montée de lumière, puis la poussière."""
    if not 0 <= q < 1500: return
    R = 26 + 330 * (1 - math.exp(-q / 420)); d = np.hypot(xx - XC, (yy - SOL + 6) * 1.12); th = np.arctan2(yy - SOL, xx - XC); n = D.bruit(xx / 13. - q / 60 * np.sign(xx - XC), yy / 9. + q / 45, 3) * .6 + D.bruit(xx / 5., yy / 5. + q / 30, 4) * .4; bord = R * (1 + .10 * np.sin(9 * th + q / 90) + .22 * (n - .5)); k = d / bord; g = xx - XC + 40 * (n - .5) < 0; F_, V_ = np.array(FEU, float), np.array(VERT, float); fin = max(0, (q - 420) / 700)
    niv = np.digitize(k + .34 * (n - .5) + .9 * fin, [.30, .50, .66, .80, .92]); niv = 6 - niv; m = k < 1; a[m] = np.where(g[..., None], V_[np.clip(niv, 1, 6)], F_[np.clip(niv, 1, 6)])[m]
    b = (k >= 1) & (k < 1.05 + 4 / R); a[b] = (252, 252, 232)
    for i in range(3): anneau(a, XC, SOL + 4, q - 130 * i, 300, 760, [(200, 214, 190)] * 7, .16, 1, i)


def poussiere_ciel(a, dens, r, clair=1.):
    """Le voile de cendre qui recouvre tout, puis se troue."""
    if dens <= 0: return
    n = .55 * D.bruit(xx / 41. - r / 2600, yy / 19., 21) + .30 * D.bruit(xx / 15. - r / 1500, yy / 8. + r / 4000, 22) + .15 * D.bruit(xx / 6., yy / 4. - r / 900, 23); bas = .16 * np.clip((yy - 60) / 110., 0, 1); lim = 1.12 * dens - .06; v = n - bas * (1 - dens)
    P_ = np.array([hx(c) for c in ('5c5450', '7a7068', '989086', 'b5ada1', 'cfc8bb')], float) * clair; ton = np.clip(((n - .2) * 7 + (P.alea(xx, yy, 6) - .5) * .5).astype(int), 0, 4); plein = v < lim - .10; demi = (v < lim) & ~plein & ((xx + yy) % 2 == 0)
    a[plein] = a[plein] * .02 + P_[ton][plein] * .98; a[demi] = a[demi] * .15 + P_[ton][demi] * .85


def rayon(a, x, f, r):
    """La lumière tombe du trou dans les nuages, en paliers."""
    if f <= 0: return
    u = (yy - 0) / (SOL + 8.); w = 17 + 24 * u; e = np.abs(xx - (x - 16 + 16 * u)) / w; pied = np.sqrt(np.clip(1 - (np.maximum(0, yy - SOL + 3) / 12.) ** 2, 0, 1)); k = np.where(e < .55 * pied, 1., np.where(e < pied, .5, 0)) * (.85 + .15 * math.sin(r / 700)); a += (k * f * (.65 + .35 * u))[..., None] * np.array((52, 50, 32)); np.minimum(a, 255, out=a)
    rd = random.Random(2)
    for i in range(26):
        q = (r / rd.uniform(5200, 9000) + rd.random()) % 1; X = x + rd.uniform(-24, 24) + 5 * math.sin(r / 900 + i); Y = 20 + (SOL - 16) * q
        if math.sin(r / 500 + i * 1.7) > -.2 and f > .3: C._pt(a, X, Y, (255, 250, 214))


# --- Marques laissées au sol.
def marques(t):
    def f(a, F):
        def pt(x, y, c): C._pt(a, x, y, D.CENDRE[c])
        def sillon(x0, x1, y, u, g=1):
            x2 = x0 + (x1 - x0) * u
            for x in range(int(min(x0, x2)), int(max(x0, x2))):
                h = round(1.2 * math.sin(x / 9 + g) + .8 * math.sin(x / 3.7 + g))
                for j, c in ((0, 2), (1, 1), (2, 2), (3, 5)):
                    if P.alea(x, j, g) > (.30 if j in (0, 3) else .10): pt(x, y + j + h, c)
        if t > C2: sillon(XE2 - 18, XE3 - 18, SOL, entre(t, C2, C2 + 320))
        if t > C3: sillon(XE3 - 18, XE4 - 18, SOL + 1, entre(t, C3, C3 + 320), 2)
        if t > TOMBE: sillon(XCHUTE + 14, XEB - 14, SOL + 1, entre(t, TOMBE, TOMBE + 380), 3)
        if t > BLOC: u = 1 - (1 - entre(t, BLOC + 60, STOP)) ** 2.2; sillon(XSB - 18, XSTOP - 18, SOL, u, 4); sillon(XSB + 20, XSTOP + 20, SOL + 2, u, 5)
        if t > H2:
            u = entre(t, H2, H2 + 200); rd = random.Random(7); x, y = XS_2 - 52., SOL + 1.
            for i in range(int(58 * u)):
                x -= 1; y += rd.choice((-1, 0, 0, 1)); y = min(SOL + 5, max(SOL - 1, y))
                for j in range(int(3.5 - i / 24)): pt(x, y + j, 0 if j < 2 else 1)
                pt(x, y - 1, 5)
    return [f]


def camera():
    l = []; c = None
    for n, (t, _) in enumerate(TABLE):
        i = max(k for k, q in enumerate(CAM_) if t >= q[0]); v = CAM_[i][1] - LV / 2
        c = v if c is None or i and CAM_[i][0] == EPIL and t - EPIL < 40 else c + (v - c) * (.10 if t < DISSOUT else .03); l.append(min(max(round(c), 0), D.LARGE - LV))
    return l
CAM = camera()
ARCS = {  # t : (qui, dx, dy, rayon, angle de départ, angle d'arrivée, épaisseur, teintes) ; angles écran, en radians
    C1: ('E', 4, -30, 42, -2.9, -.35, 9, 'A'), C2: ('S', -2, -44, 46, -.30, -2.95, 11, 'A'), C3: ('S', -4, -28, 46, 2.4 - 6.283, -2.55, 10, 'A'), C4: ('S', -6, -34, 52, 3.0, 6.0 - 6.283 + 0, 13, 'A'), DEVIE - 34: ('S', 0, -46, 44, -1.2, -3.0, 8, 'A'), F1 + VOL: ('S', -4, -34, 44, 2.2, 3.9, 9, 'A'), F2 + VOL: ('S', -4, -36, 46, -1.3, -3.6, 10, 'A'), F3 + VOL: ('S', -4, -32, 48, .4, 3.3, 10, 'A'),
    CRI + 1020: ('S', -4, -36, 46, -1.3, -3.6, 9, 'A'), MOT3: ('S', -4, -36, 48, -1.3, -3.6, 11, 'A'), BRULE: ('S', -4, -28, 50, 2.4 - 6.283, -2.55, 13, 'F'),
    H1: ('S', -8, -34, 56, .2, 3.05, 13, 'A'), H2: ('S', -8, -36, 54, -.9, -3.75, 13, 'A'), H3: ('S', -4, -30, 50, 1.9, 3.8, 11, 'A'), H4: ('S', -8, -30, 56, 1.6, 4.0, 14, 'A')}


def sol_choc(a, x, r0, r, f, teintes, haut=.2): q = r - r0; anneau(a, x, SOL + 2, q, round(150 * f), 560, teintes, haut, 1, 1)


def effets(a, t, r, l, corps):
    q = lambda k: r - reel(k); s = l.get('S'); li = l.get('L'); e = l.get('E')
    for t0, (qui, dx, dy, R, a0, a1, ep, te) in ARCS.items():
        age = r - reel(t0)
        if -2 < age < 130 + (60 if t0 in (C4, H4, H1) else 0) and qui in l: C.croissant(a, l[qui][4] + dx, SOL + dy, R, a0, a1, ep, FEU if te == 'F' else C.ACIER, u=max(0, min(.95, age / (150 if t0 not in (C4, H4, H1) else 210))))
    # chocs d'acier : (temps réel, point, force, axe des étincelles)
    for k, (x, y), f, ax, g in (('c1', P1, .9, -.6, 1), ('c2', P2, 1.15, -2.2, 2), ('c3', P3, 1.15, -1.9, 3), ('c4', P4, 1.7, 3.0, 4), ('devie', P5, 1.3, -.7, 5), ('h4', P7, 1.6, -2.3, 6)):
        z = r - RC[k]
        if not 0 <= z < 1000: continue
        v = max(0, 1 - z / 190); halo(a, x, y, 52 * f, (150, 120, 90), .8 * v, corps); lueur(a, x, SOL, 84 * f, (120, 86, 44), .6 * v); etoile(a, x, y, z, round(13 * f), C.ACIER if z < 40 else FEU, axe=ax, duree=150)
        gerbe(a, x, y, z, ax, round(38 * f), .42 * f, 30 + g); gerbe(a, x, y, z, ax + 2.2, round(14 * f), .3 * f, 50 + g, 420); etinc(a, x, y, z, ax + .5, 12, 1.6, .28, 340, C.ACIER, 13 + g, SOL + 4)
        if f > 1.1: anneau(a, x, y, z, round(26 * f), 240, C.ACIER, 1, .7, g)
    for k, x in (('c1', XE1 - 14), ('c2', XE2 - 16), ('c3', XE3 - 14), ('c4', XS4 + 18)): pouss(a, x, SOL, r - RC[k], -1, 1., graine=x); pouss(a, x + 40, SOL, r - RC[k], 1, .7, graine=x + 1)
    if RC['c4'] <= r < RC['c4'] + 700: sol_choc(a, P4[0], RC['c4'], r, .9, C.ACIER)
    if C4 + 40 < t < TOMBE and e:
        rd = random.Random(int(r / 50))
        for i in range(8): y = e[2] + T.SOL_E - 8 - rd.uniform(0, 28); x = e[4] + 22 + rd.uniform(0, 12); [C._pt(a, x + j, y, (226, 232, 226)) for j in range(rd.randrange(12, 34))]
    for k in range(6): pouss(a, XCHUTE + 6 - 5 * k, SOL + 1, q(TOMBE) - 45 * k, (1, -1)[k % 2], 1.6 - .15 * k, 700, 20 + k)
    pouss(a, XH, SOL + 6, q(PLANTE), 1, .9, 460, 30); pouss(a, XH, SOL + 6, q(PLANTE), -1, .9, 460, 31); etinc(a, XH, SOL + 4, q(PLANTE), -1.57, 10, 1.3, .18, 300, C.ACIER, 5, SOL + 6)
    for i in range(8): pouss(a, XS4 - 12 - i * 19, SOL + 1, q(5990 + 185 * i), 1, .5, 380, 40 + i)
    if LUIT < t < LUIT + 330 and s: x, y = point_s(s, 'pointe'); etoile(a, x, y, q(LUIT), 14, C.ACIER, duree=260)
    # la flèche qui dévie l'épée
    u = (DEVIE - t) / 120
    if 0 < u <= 1: x, y = P5[0] - 250 * u, P5[1] - 14 * u; fleche(a, x, y, 183); [C._pt(a, x - 19 - j, y - .06 * j, (240, 250, 226)) for j in range(60) if j % 9 != 8]
    z = q(DEVIE)
    if 0 <= z < 900: u = z / 900; fleche(a, P5[0] + 70 * u, P5[1] - 4 * 46 * u * (1 - u) + (SOL + 4 - P5[1]) * u, 40 * int(z / 45), 15, True)
    if z >= 0: pouss(a, XS5 - 34, SOL + 2, z - 130, -1, 1.5, 620, 33); pouss(a, XS5 - 30, SOL + 2, z - 130, 1, 1.2, 620, 34); etinc(a, XS5 - 34, SOL, z - 110, -1.6, 16, 1.2, .26, 460, [*C.TERRE, *C.TERRE[-1:] * 3], 35, SOL + 4)
    # l'ours, le saut, le tir en vol
    if GALOP < t < POSE and 'M' in l:
        for k in range(9): x = -90 + (XOURS + 74) * k / 9; pouss(a, x - 20, SOL + 1, q(GALOP + (POSE - GALOP - 60) * k / 9 + 60), -1, 1.4, 520, 50 + k)
    for k in range(4): pouss(a, XOURS + 26 + 6 * k, SOL + 1, q(POSE - 50) - 40 * k, 1, 1.5, 560, 60 + k)
    u = (TIR_VOL + 60 - t) / 60; tx, ty = XS5 + 6 + lame_s('d1', 16)[0], SOL + lame_s('d1', 16)[1]
    if 0 < u <= 1: x0, y0 = XOURS + 60, SOL - 108; fleche(a, tx + (x0 - tx) * u, ty + (y0 - ty) * u, math.degrees(math.atan2(y0 - ty, x0 - tx)), 20)
    z = q(TIR_VOL + 60); etoile(a, tx, ty, z, 12, C.ACIER, duree=130); gerbe(a, tx, ty, z, -.6, 26, .4, 61)
    pouss(a, XL - 8, SOL + 1, q(POSE), -1, 1.1, 520, 65); pouss(a, XL + 8, SOL + 1, q(POSE), 1, 1.1, 520, 66)
    for k in range(3): pouss(a, XS6 + 6, SOL + 1, q(TIR_VOL + 500) - 40 * k, 1, 1.1, 520, 67 + k)
    pouss(a, XOURS + 24, SOL + 1, q(LANCE), 1, 1.2, 520, 71)
    if FUITE < t < PARTI + 300:
        for k in range(8): pouss(a, XOURS + 26 - 32 * k, SOL + 1, q(FUITE + 60 + 150 * k), 1, 1.4, 520, 72 + k)
    # trois flèches
    for i, (f, nom, k) in enumerate(((F1, 'd1', 17), (F2, 'd2', 14), (F3, 'd3', 17))):
        xs = (XS6 - 14, XS6 - 22, XS6 - 30)[i]; dx, dy = lame_s(nom, k); X, Y = xs + dx, SOL + dy; x0, y0 = XL + 26, SOL - 29; u = (f + VOL - t) / VOL
        if 0 < u <= 1: x = X + (x0 - X) * u; y = Y + (y0 - Y) * u; an = math.degrees(math.atan2(y0 - Y, x0 - X)); fleche(a, x, y, an, 19); [C._pt(a, x + (21 + j) * math.cos(math.radians(an)), y + (21 + j) * math.sin(math.radians(an)), (236, 246, 222)) for j in range(28)]
        z = q(f + VOL)
        if 0 <= z < 900:
            etoile(a, X, Y, z, 12, C.ACIER if z < 40 else FEU, axe=(-.9, .7, -.2)[i], duree=130); gerbe(a, X, Y, z, (-.9, .3, -1.5)[i], 30, .42, 80 + i); halo(a, X, Y, 44, (140, 116, 84), .7 * max(0, 1 - z / 160), corps)
            u = z / 760; vx, h = ((62, 74), (48, 26), (-34, 60))[i]
            if u < 1: fleche(a, X + vx * u, Y - 4 * h * u * (1 - u) + (SOL + 2 - Y) * u, 180 + 50 * int(z / 40), 15, True)
    for i, (x, an) in enumerate(((XS6 + 26, -70), (XS6 + 4, -118), (XS6 - 78, -58))):
        if (F1, F2, F3)[i] + VOL + 760 < t < CHOC: fleche(a, x, SOL + 3 + 2 * i, an, 13, True)
    # la flèche verte
    pouss(a, XL, SOL, q(BOND + 110), 1, 1, 460, 90); pouss(a, XLB - 6, SOL, q(BOND + 410), -1, 1.1, 480, 91)
    if CHARGE < t < DECO and li:
        f = lisse((t - CHARGE) / 1500); mx, my = point(li, 'main'); tx, ty = point(li, 'tire'); px, py = mx + 9, my - 1; lueur(a, li[4], SOL + 2, 60 + 80 * f, (44, 128, 54), .7 * f); DU.pierres(a, li[4], r, f, 9)
        for i in range(26): u = (r / 560 + i * .377) % 1; an = i * 2.4 + 1.6 * u; rr = (20 + 46 * f) * (1 - u) ** 1.4; C._pt(a, px + rr * math.cos(an), py + rr * .8 * math.sin(an), VERT[2 + int(4 * u)]); C._pt(a, px + rr * math.cos(an) - math.cos(an + .3) * 2, py + rr * .8 * math.sin(an) - math.sin(an + .3) * 2, VERT[1 + int(3 * u)])
        R = (2 + 6 * f) * (1 + .12 * math.sin(r / 40)); m = np.hypot(xx - px, yy - py); w = m < R * (1 + .3 * np.sin(5 * np.arctan2(yy - py, xx - px) + r / 60)); a[w] = np.array(VERT, float)[np.clip(6 - (m / max(R, 1) * 3.4).astype(int), 3, 6)][w]; halo(a, px, py, 34 + 34 * f, (40, 110, 48), .6 * f)
    ybe = SOL - 31
    if DECO <= t < STOP + 60 and s:
        xs = s[4] - 20; f = 1 if t < STOP - 260 else max(0, 1 - (t - STOP + 260) / 320); x0 = XLB + 24 if t < DECO + 150 else XLB + 24 + (xs - XLB - 24) * lisse((t - DECO - 150) / (STOP - DECO)) ** 1.2; xs = xs if t >= BLOC else x0 + (xs - x0) * (t - DECO + 20) / (BLOC - DECO + 20)
        trait_vert(a, x0, xs, ybe, r, f); lueur(a, (x0 + xs) / 2, SOL + 1, 150, (54, 140, 60), .6 * f)
        if t >= BLOC:                                         # la flèche s'écrase sur le plat de la lame et se fend en gerbes
            for k in range(5): z = (r + 37 * k) % 185; gerbe(a, xs, ybe, z + 6, (-2.3, 2.5, -1.8, 2.0, -1.2)[k], 8, .5, int((r + 37 * k) / 185) * 5 + k, 330, .8); etinc(a, xs, ybe, z, (-2.2, 2.4, -1.6, 1.9, -1)[k], 9, .9, .5, 340, VERT, int((r + 37 * k) / 185) * 7 + k, SOL + 5)
            etoile(a, xs - 1, ybe, r % 70, round(15 * f) + 2, VERT, duree=90); halo(a, xs, ybe, 60, (60, 140, 66), .6 * f, corps); pouss(a, s[4] + 24, SOL + 1, (r - RC['bloc']) % 150, 1, 1.2, 330, int(r / 150))
            for k in range(6): pouss(a, XSB + 26 + 26 * k, SOL + 1, q(BLOC + 100 + 80 * k), -1, 1.3, 620, 100 + k)
    z = r - RC['bloc']
    if 0 <= z < 700: sol_choc(a, XSB - 18, RC['bloc'], r, 1.2, VERT); anneau(a, XSB - 20, ybe, z, 46, 300, VERT, 1.1, .6, 3)
    z = r - RC['stop']
    if 0 <= z < 1500:
        x = XSTOP - 18; etoile(a, x, ybe, z, 26, VERT, duree=170); sol_choc(a, x, RC['stop'], r, 1., VERT); etinc(a, x, ybe, z, -1.57, 40, 3, .4, 760, VERT, 9, SOL + 6); feuilles(a, x, ybe, z, 40, 3, 1.6)
        for k in range(9): pouss(a, x - 30 + 9 * k, SOL + 2, z - 35 * k, (1, -1)[k % 2], 2.2, 1100, 110 + k)
    # corps à corps
    for k in range(5): pouss(a, XSTOP - 26 - 16 * k, SOL, q(ASSAUT + 130 + 110 * k), 1, 1.1, 460, 120 + k)
    for k in range(5): pouss(a, XLB + 30 + 34 * k, SOL, q(STOP + 330 + 200 * k), -1, .7, 360, 126 + k)
    for i in range(3): pouss(a, XL1 - 6 + 8 * i, SOL + 1, q(H1 + 30 * i), 1, 1.2, 520, 131 + i)
    if 0 <= q(H1) < 500: feuilles(a, XL1 + 10, SOL - 34, q(H1), 12, 5, .9)
    z = r - RC['h2']; x = XS_2 - 53
    if 0 <= z < 1200:
        etoile(a, x, SOL - 2, z, 20, FEU, axe=-1.57, duree=160); sol_choc(a, x, RC['h2'], r, .9, C.ACIER); gerbe(a, x, SOL - 2, z, -1.9, 44, .46, 132); etinc(a, x, SOL - 1, z, -1.7, 30, 1.2, .5, 900, [*C.TERRE, *C.TERRE[-1:] * 3], 133, SOL + 6)
        for k in range(6): pouss(a, x - 9 * k, SOL + 1, z - 34 * k, -1, 1.9, 760, 134 + k)
    u = (TVOL2 + 110 - t) / 110; x0, y0 = XL2 + 24, SOL - 48
    if -1.4 < u <= 1: x = x0 + 150 * (1 - u); y = y0 + 4 * (1 - u); fleche(a, x + 20, y, 181, 19); [C._pt(a, x - 1 - j, y, (236, 246, 222)) for j in range(26)]
    for i in range(3): pouss(a, XS_3 - 20 + 8 * i, SOL, q(H3 + 20 * i), -1, 1., 460, 141 + i)
    pouss(a, XL2 - 6, SOL, q(H3 - 50), 1, 1, 420, 145); pouss(a, XL3, SOL, q(PIQUE + 360), -1, 1.1, 480, 146)
    if s:
        ex, ey = s[4] - 9, SOL - 41 + (T.POSES_S[Q.S.a(t)[0]]['bassin'][1] if T.POSES_S.get(Q.S.a(t)[0]) else 0); u = (TOUCHE - t) / 90
        for d0, dec in ((0, 0), (40, 7)):
            u = (TOUCHE + d0 - t) / 90
            if 0 < u <= 1: x0, y0 = XL2 + 12, SOL - 100; tx, ty = ex + dec, ey + dec * .2 + (18 if dec else 0) * 1.2; fleche(a, tx + (x0 - tx) * u, ty + (y0 - ty) * u, math.degrees(math.atan2(y0 - ty, x0 - tx)), 20)
        if TOUCHE <= t < ARRACHE + 300: fleche(a, ex, ey, -122 + 6 * math.exp(-q(TOUCHE) / 90) * math.cos(r / 11), 15, True)
        z = q(TOUCHE); etoile(a, ex, ey, z, 11, MIEL, duree=120); etinc(a, ex, ey, z, -.8, 14, 1.6, .28, 380, FEU, 150)
        if 0 <= q(ARRACHE + 300) < 600: u = q(ARRACHE + 300) / 600; fleche(a, ex - 14 - 24 * u, ey - 30 * u * (1 - u) * 4 + (SOL + 3 - ey) * u, 60 * int(u * 9), 9, True)
    # l'arc tranché : la moitié du haut s'envole
    z = t - H4
    if 0 <= z < 1300 or 1300 <= z and t < CHOC:
        u = min(1, z / 900); x, y = P7[0] - 4 + 64 * u, P7[1] - 6 - 4 * 62 * u * (1 - u) + (SOL + 3 - P7[1]) * u; an = 45 * int(u * 15) if u < 1 else 80; C.poser(a, T.demi_arc(an) if (an, 0) not in _DA else _DA[an, 0], round(x) - 35, round(y) - 35)
    if r >= RC['h4']: feuilles(a, *P7, r - RC['h4'], 46, 7, 1.5, vie=2200); etinc(a, *P7, r - RC['h4'], -2, 26, 2, .4, 700, VERT, 151, SOL + 4)
    for k in range(5): pouss(a, XLF + 14 - 6 * k, SOL + 1, r - RC['soll'] - 40 * k, (1, -1)[k % 2], 1.3, 620, 152 + k)
    for i in range(5): pouss(a, XS_4 - 10 - i * 10, SOL + 1, q(APPROCHE + 390 + 190 * i), -1, .5, 380, 160 + i)
    for k in range(3): pouss(a, XSF + 4, SOL + 1, q(RECUL + 420) - 40 * k, (1, -1)[k % 2], 1.2, 560, 166 + k); pouss(a, XSP, SOL + 1, q(RECUL + 20) - 40 * k, 1, 1.1, 480, 170 + k)
    # la charge finale
    if RUE <= t < CHOC:
        for q_, te, sg in ((li, VERT, -1), (s, FEU, 1)):
            for i in range(22): rd = random.Random(i * 7 + int(r / 34)); y = SOL - 6 - rd.uniform(0, 46); x = q_[4] + sg * rd.uniform(8, 30); [C._pt(a, x + sg * j, y, te[4 if j < 9 else 3 if j < 26 else 2]) for j in range(rd.randrange(18, 78))]
    for k in range(4): pouss(a, XLF - 14, SOL + 1, q(RUE) - 30 * k, -1, 2., 700, 180 + k); pouss(a, XSF + 18, SOL + 1, q(RUE) - 30 * k, 1, 2., 700, 184 + k)


def fendre(a, x, y, sg, z, te, h, sol):
    """Une vague lancée par une lame : croissant haut de h, bord d'attaque clair, traîne qui s'effiloche. sg : sens de la course."""
    for j in range(-h, h + 1):
        c = 1 - (j / (h + 1)) ** 2; w = 3 + 13 * c; X = x - sg * 15 * (1 - c ** .5); Y = y + j
        if sol and Y > SOL + 2: continue
        for i in range(int(w)):
            k = i / w
            if k < .55 or P.alea(int(X) - sg * i, j, int(z / 40)) > k - .15: C._pt(a, X - sg * i, Y, te[6 if k < .16 else 5 if k < .34 else 4 if k < .56 else 3 if k < .78 else 2])


def effets_duel(a, t, r, l, corps):
    """Ce que le duel laisse dans l'air : traînées de lame, chocs, flèches, vagues, poussière."""
    q = lambda k: r - reel(k)
    for t0, qui, dx, dy, R, a0, a1, ep, m, z in DL.TRAITS:
        age = q(t0)
        if not -2 < age < 150 or qui not in l: continue
        # dessin de base : Samson vers la gauche, Lisa vers la droite
        if m: dx, a0, a1 = -dx, math.pi - a0, math.pi - a1
        te = (FEU if t > DL.D3A else C.ACIER) if qui == 'S' else VERT; C.croissant(a, l[qui][4] + dx, SOL - z + dy, R, a0, a1, ep, te, u=max(0, min(.95, age / 160)))
    for i, (t0, x, y, f, ax, te) in enumerate(DL.COUPS):
        z = q(t0)
        if not 0 <= z < 1100: continue
        v = max(0, 1 - z / 190); g = 300 + i
        if te == 'B':                                                          # un coup de pied : pas d'acier, un souffle
            etoile(a, x, y, z, round(12 * f), C.ACIER, axe=ax, duree=130); anneau(a, x, y, z, round(26 * f), 220, C.ACIER, 1, .7, g); etinc(a, x, y, z, ax, 12, 1.4, .24, 320, MIEL, g); continue
        if te == 'T':                                                          # la lame frappe la terre
            etoile(a, x, y, z, round(14 * f), FEU, axe=-1.57, duree=150); gerbe(a, x, y, z, ax, round(30 * f), .42, g); etinc(a, x, y + 1, z, -1.7, round(22 * f), 1.2, .42, 800, [*C.TERRE, *C.TERRE[-1:] * 3], g, SOL + 6); [pouss(a, x - 8 * k + 12, SOL + 1, z - 34 * k, (-1, 1)[k % 2], 1.2 * f, 680, g + k) for k in range(5)]; continue
        if te == 'F':                                                          # la vague de feu fendue
            etoile(a, x, y, z, 22, FEU, duree=170); gerbe(a, x, y, z, -2.6, 40, .5, g); gerbe(a, x, y, z, -.9, 22, .4, g + 60); etinc(a, x, y, z, -2., 26, 1.6, .4, 560, FEU, g, SOL + 5); anneau(a, x, y, z, 40, 280, FEU, 1, .7, g); halo(a, x, y, 60, (130, 66, 22), .7 * v, corps); [pouss(a, x - 10 * k, SOL + 1, z - 30 * k, -1, 1.3, 620, g + k) for k in range(3)]; continue
        if te == 'V':                                                          # le croissant vert coupé en deux
            etoile(a, x, y, z, 20, VERT, duree=170); etinc(a, x, y, z, -2.4, 34, 1.8, .42, 620, VERT, g, SOL + 5); gerbe(a, x, y, z, 2.6, 18, .4, g); feuilles(a, x, y, z, 40, g, 1.4); anneau(a, x, y, z, 38, 280, VERT, 1, .7, g); halo(a, x, y, 60, (60, 140, 66), .8 * v, corps); continue
        mixte = te == 'M'; halo(a, x, y, 50 * f, (150, 120, 90) if not mixte else (150, 130, 70), .5 * v, corps); lueur(a, x, SOL, 80 * f, (120, 86, 44), .55 * v); etoile(a, x, y, z, round(12 * f), C.ACIER if z < 40 else FEU, axe=ax, duree=150)
        if mixte:                                                              # moitié forêt, moitié braise
            sg = 1 if t0 < DL.D3A + 5600 or t0 > DL.D3A + 7000 else -1; gerbe(a, x, y, z, -.7 if sg > 0 else -2.4, round(30 * f), .42 * f, g); etinc(a, x, y, z, -2.5 if sg > 0 else -.6, round(24 * f), 1.6, .36 * f, 520, VERT, g, SOL + 5); feuilles(a, x, y, z, round(9 * f), g, f); anneau(a, x, y, z, round(30 * f), 260, VERT if i % 2 else FEU, 1, .7, g)
            if f >= 1.4: anneau(a, x, y, z - 60, round(44 * f), 340, FEU if i % 2 else VERT, 1, .7, g + 1); sol_choc(a, x, reel(t0), r, .55 * f, VERT if i % 2 else FEU) if y > SOL - 60 else None
        else:
            gerbe(a, x, y, z, ax, round(30 * f), .4 * min(1.2, f), g); gerbe(a, x, y, z, ax + 2.4, round(10 * f), .3, g + 50, 420)
            if f > 1.1: anneau(a, x, y, z, round(28 * f), 240, C.ACIER, 1, .7, g)
            if f >= .9: feuilles(a, x, y, z, 7, g, .8)                         # l'arc est une branche vivante : il perd des feuilles
    for i, (t0, t1, x0, y0, x1, y1, fin) in enumerate(DL.FLECHES):
        u = (t - t0) / (t1 - t0); an = math.degrees(math.atan2(y0 - y1, x0 - x1)); ca, sa = math.cos(math.radians(an)), math.sin(math.radians(an))
        if 0 <= u < 1: x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; [C._pt(a, x + (19 + j) * ca, y + (19 + j) * sa, (236, 246, 222)) for j in range(26) if (j + 8) < math.hypot(x - x0, y - y0)]; fleche(a, x, y, an, 18)
        z = q(t1)
        if fin == 'ricoche' and 0 <= z < 700: w = z / 700; vx, h = ((58, 66), (-40, 50), (44, 34), (-52, 72))[i % 4]; vx *= 1 if x1 > x0 else -1; fleche(a, x1 + vx * w, y1 - 4 * h * w * (1 - w) + (SOL + 2 - y1) * w, an + 50 * int(z / 40), 14, True)
        if fin == 'plante' and t >= t1 and t < CHOC: fleche(a, x1, y1, an + 5 * math.exp(-z / 90) * math.cos(z / 11), 13, True)
        if fin == 'coupe' and 0 <= z < 700:
            w = z / 700
            for k, (vx, h) in enumerate(((-34, 44), (-62, 20))): fleche(a, x1 + vx * w, y1 - 4 * h * w * (1 - w) + (SOL + 2 - y1) * w, an + (60 - 110 * k) * int(z / 45), 8, True)
    for t0, t1, x0, x1, y0, y1, te in DL.VAGUES:
        u = (t - t0) / (t1 - t0)
        if 0 <= u < 1:
            x = x0 + (x1 - x0) * u; sg = 1 if x1 > x0 else -1; feu = te == 'F'; y = SOL - 14 if feu else SOL - y0 + (y0 - y1) * u; fendre(a, x, y, sg, r, FEU if feu else VERT, 24 if feu else 17, feu); lueur(a, x, SOL, 100, (170, 72, 20) if feu else (60, 150, 70), .8); halo(a, x, y, 46, (120, 60, 20) if feu else (50, 120, 54), .6, corps)
            if feu: DU.braises(a, x - sg * 20, r, .8, 24)
            else: feuilles(a, x - sg * 10, y, r % 260, 8, int(r / 260), .5)
        if te == 'F':
            for k in range(9): xk = x0 + (x1 - x0) * k / 9; z = q(t0 + (t1 - t0) * k / 9); pouss(a, xk, SOL + 1, z, 1, 1.2, 620, 400 + k); etinc(a, xk, SOL, z, -1.5, 7, 1., .2, 520, FEU, 410 + k, SOL + 4)
    t0, t1, x, y = Q.VERROU
    if t0 < t < t1:                                                            # lames engagées : le métal et la lumière crissent
        w = (t - t0) / (t1 - t0); z = r % 150; k = int(r / 150)
        gerbe(a, x, y, z + 4, -.8, 9, .38, 500 + k, 300, .9); etinc(a, x, y, z + 4, -2.3, 9, 1., .36, 300, VERT, 520 + k, SOL + 5); etoile(a, x, y, 40 + r % 60, round(8 + 6 * w), MIEL, duree=140); halo(a, x, y, 52 + 14 * w, (130, 110, 60), .65, corps); lueur(a, x, SOL + 1, 110, (120, 100, 44), .7); DU.pierres(a, x, r, .5 + .5 * w, 13); [pouss(a, x + sg * (22 + 8 * w), SOL + 1, (r + 60 * i) % 220, sg, 1., 380, k + i) for i, sg in enumerate((-1, 1))]
    z = q(Q.CROISE)
    if 0 <= z < 420:                                                           # le croisement : deux traits qui se dépassent
        w = z / 420; h = max(0, 5 * (1 - w))
        for x in range(214, 387):
            for j in range(-int(h), int(h) + 1): C._pt(a, x, SOL - 30 + j - (x - 300) * .02, VERT[6 - min(4, abs(j))] if x > 300 else FEU[6 - min(4, abs(j))]) if abs(x - 300) < 90 * (1 - .3 * w) else None
    z = q(Q.GRAND)
    if 0 <= z < 700: sol_choc(a, XC, reel(Q.GRAND), r, 1.3, C.ACIER)
    for i, (t0, x, sg, f) in enumerate(DL.POUSSIERE): pouss(a, x, SOL + 1, q(t0), sg, f, 540, 430 + i)


def silhouettes(a, n, l):
    """Traînée de vitesse : la silhouette d'il y a deux et quatre images, tramée, à la couleur du personnage."""
    t = TABLE[n][0]
    if not any(d < t < f for d, f in DL.FENETRES): return
    fort = t > DL.D3A
    for k in (4, 2):
        if n < k: continue
        av = poses(TABLE[n - k][0], (n - k) * C.IMAGE)
        for qui, te in (('S', (118, 40, 36) if not fort else FEU[3]), ('L', (44, 118, 66) if not fort else VERT[3])):
            if qui not in l or qui not in av or math.hypot(l[qui][4] - av[qui][4], l[qui][5] - av[qui][5]) < 5 * k: continue
            im, x, y = av[qui][:3]; j, i = np.nonzero(im[..., 3] > 0); X, Y = i + x, j + y; m = (X >= 0) & (X < D.LARGE) & (Y >= 0) & (Y < D.HAUT) & ((X + Y) % 2 == 0) & ((Y % 2 == 0) | (k == 2)); a[Y[m], X[m]] = a[Y[m], X[m]] * .25 + np.array(te, float) * .75


_DA = {}
def auras(a, t, r, l, corps_de):
    """Derrière les corps : feu de Samson, lumière de Lisa."""
    s, li = l.get('S'), l.get('L'); f = lisse((t - EVS2) / 1500) if EVS2 <= t < CHOC + 40 else 0; g = lisse((t - EVL) / 1500) if EVL <= t < CHOC + 40 else 0; serre = max(lisse((t - ELAN) / 400), .9 * lisse((t - DL.D3A) / 500) * (t < ELAN)); vive = DL.D3A < t < REG; z = r - RC['evs']
    if f and s:
        xs = s[4]; h = (6 + 46 * f ** .8) * (1 - .45 * serre); lueur(a, xs, SOL + 2, 90 + 80 * f, (170, 72, 20), .85 * f * (.92 + .08 * math.sin(r / 37))); x0 = int(max(0, xs - 90)); v = a[:, x0:x0 + 180]; DU.flammes(v, corps_de['S'][:, x0:x0 + 180], r, h, graine=2, bord=2 + round(3 * f)); DU.braises(a, xs, r, f, 46)
        if 0 <= z < 540:                                      # la colonne de l'éveil
            u = z / 620; w = 26 * math.sin(math.pi * min(1, .25 + u * .8)); n = D.bruit(xx / 4., (yy + r * .25) / 10., 5); k = np.abs(xx - xs) / np.maximum(1, w * (.7 + .7 * n)); m = (k < 1) & (yy < SOL + 2) & ~corps_de['S']; a[m] = np.array(FEU, float)[np.clip(6 - (k * 5).astype(int), 1, 6)][m]
        sol_choc(a, xs, RC['evs'], r, 1.3, FEU); DU.pierres(a, xs, r, .8 * f, 11) if not vive else None
        for k in range(8): pouss(a, xs - 34 + 10 * k, SOL + 2, z - 40 * k, (1, -1)[k % 2], 1.8, 800, 190 + k)
    if g and li:
        xl = li[4]; lueur(a, xl, SOL + 2, 80 + 60 * g, (60, 156, 70), .85 * g); x0 = int(max(0, xl - 90)); v = a[:, x0:x0 + 180]; DU.aura_terre(v, corps_de['L'][:, x0:x0 + 180], xl - x0, r, g * (1 - .3 * serre)); halo(a, xl, SOL - 26, 46 + 26 * g, (30, 74, 38), .5 * g, None)
        for i in range(int((10 if vive else 30) * g)):                          # des feuilles de lumière montent en spirale, sans hâte
            u = (r / 2600 + i * .377) % 1; an = i * 2.4 + 5 * u; X, Y = xl + (14 + 20 * math.sin(math.pi * u)) * math.cos(an), SOL + 4 - 78 * u; c = VERT[3 + i % 3]; C._pt(a, X, Y, c); C._pt(a, X + 1, Y - (i % 2), c)
        z = r - RC['evl']; sol_choc(a, xl, RC['evl'], r, 1., VERT); feuilles(a, xl, SOL - 30, z, 40, 12, 1.3)
        if 0 <= z < 380: m = D.nd.binary_dilation(corps_de['L'], iterations=int(1 + 5 * math.sin(math.pi * z / 380))); a[m] = VERT[5]


def titre(v, age):
    """Le carton d'ouverture : deux mots sur la scène assombrie."""
    if age > 2100: return
    k = min(1, age / 250) * (1 - lisse((age - 1450) / 550)); v *= 1 - .62 * max(k, (age < 300))
    if k > .25:
        l = 'Et si…'; e = 4; x, y = round(LV / 2 - largeur(l, e) / 2), 68
        for dx, dy, c in ((2, 2, (18, 16, 24)), (0, 0, (250, 244, 224))): ecrire(v, l, x + dx, y + dy, c, e)
        w = int(56 * lisse((age - 300) / 500)); v[106:107, LV // 2 - w:LV // 2 + w] = VERT[4]; v[106:107, LV // 2:LV // 2 + w] = FEU[3]


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; g = round((r - RC['choc']) / C.IMAGE)
    if 2 <= g < 2 + GROS and not SEC: return gros_plan(g - 2).copy()
    epi = t >= EPIL; apres = COUVRE <= t < EPIL; cam = CAM[n]; vent = souffle(t, r) if not epi else (lambda x: .5 + .3 * math.sin(r / 850 - x / 70)); fige = SILENCE - 100 < t < RUE; l = poses(t, r)
    jour = lisse((t - CLAIR - 900) / 3000) if apres else 0; a = D.fond(reel(SILENCE) if fige else r, cam, vent, apres, jour, marques(t) if not epi and not apres else ())
    if epi and not SEC:                                       # au loin, la colonne de cendre et la trouée de lumière
        F = D.monter(); x = cam + 268; n_ = D.bruit(xx / 7., (yy + r / 260) / 6., 8); w = 9 + 22 * np.clip((70 - yy) / 60., 0, 1) + 6 * n_; m = (np.abs(xx - x) < w) & (yy < 100) & (a.sum(2) > 0); m &= ~((a[..., 1] > a[..., 0] + 4) & (yy > 70)); a[m] = np.where((n_ + (xx - x) / 60. > .52)[m][:, None], hx('b8b2a8'), hx('8f8a86'))
    # lumière d'ensemble
    nuit = max(.42 * lisse((t - CHARGE) / 900) * (t < STOP), .34 * lisse((t - EVS) / 700) * (t < CHOC + 40), .30 * max(0, 1 - max(0, r - RC['h4']) / 700) * (t >= H4)); gris = .30 * lisse((t - SILENCE) / 250) * (t < RUE)
    for k in ('c1', 'c2', 'c3', 'c4', 'devie', 'h2'): nuit = max(nuit, .34 * max(0, 1 - (r - RC[k]) / 420) * (r >= RC[k]))
    if SEC: nuit = 0
    if nuit: C.assombrir(a, nuit)
    vib = (1 if n % 2 else -1) * (1 - arret) if arret is not None else 0; dv = {'E': 3 if t in (C2, C3, C4) else 1, 'S': 3 if t in (DEVIE, BLOC, TOUCHE) else 1, 'L': 3 if t == H4 else 0, 'M': 0}
    if not SEC and BLOC < t < STOP and 'S' in l: l['S'][1] += round(1.2 * math.sin(r / 16)); l['S'][2] += 0
    vide = np.zeros((D.HAUT, D.LARGE, 3)); corps_de = {}
    for k, q in l.items(): q[1] += round(vib * dv[k]); corps_de[k] = C.poser(vide, q[0], q[1], q[2])
    corps = np.zeros((D.HAUT, D.LARGE), bool)
    for m in corps_de.values(): corps |= m
    for k, q in l.items():                                    # ombres au sol
        if q[4] is None or k in 'EL' and (Q.E if k == 'E' else Q.L).a(t)[3].get('dos'): continue
        C.ombre(a, round(q[4]), SOL + 1, round({'E': 17, 'L': 16, 'S': 20, 'M': 42}[k] * (1 - min(.6, q[5] / 110))))
    if not SEC and not epi: auras(a, t, r, l, corps_de)
    # la hache qui s'envole et se plante ; elle y reste jusqu'à l'explosion
    if C4 + 40 < t < CHOC + 40:
        u = min(1, (t - C4 - 40) / (PLANTE - C4 - 40))
        if u < 1: x, y, an = XE4 + 12 + (XH - XE4 - 12) * u, SOL - 40 - 4 * 74 * u * (1 - u) + 24 * u, -60 - 45 * int(u * 21)
        else: x, y, an = XH, SOL - 14, 72 + round(9 * math.exp(-(t - PLANTE) / 170) * math.sin((t - PLANTE) / 24))
        im = _HA(an).copy()
        if u == 1: im[SOL + 7 - round(y) + 55:] = 0
        C.poser(a, im, round(x) - 55, round(y) - 55)
    ordre = [k for k in 'MSEL' if k in l] if t < C4 - 200 or t > TOMBE else [k for k in 'EMSL' if k in l]
    if t > DOS - 460 and 'M' in l: ordre = [k for k in 'SMEL' if k in l]
    if t < SAUT and 'M' in l: ordre = [k for k in 'SEML' if k in l]
    if apres: ordre = [k for k in ('LS' if t < RETIRE else 'SL') if k in l]
    if not SEC: silhouettes(a, n, l)
    for k in ordre:
        q = l[k]; im = q[0]
        if apres and t < RETIRE and k == 'S':                 # sa lame disparaît dans le corps de Lisa et ressort dans son dos
            im = im.copy(); x = np.arange(im.shape[1]) + q[1]; im[:, (x > l['L'][4] - 9) & (x < l['L'][4] + 7), 3] = 0
        C.poser(a, im, q[1], q[2])
    if not SEC and nuit and EVS2 < t < CHOC:                  # chacun reçoit sa lumière
        halo(a, l['S'][4], SOL - 30, 60, (70, 26, 6), .5, corps_de['S'])
    if COUVRE <= t < RETIRE and 'S' in l:                     # la lame ressort dans le dos de Lisa
        y, x1 = round(point_s(l['S'], 'garde')[1]), round(l['L'][4]) - 11
        for x in range(x1 - 17, x1):
            u = x - x1 + 17; h = 0 if u < 3 else 1 if u < 8 else 2
            for j in range(-h - 1, h + 2): C._pt(a, x, y + j, hx('1e1216') if abs(j) > h else hx(T.SANG[2 if j < 0 else 1]) if (u < 7 + 2 * j or u > 14) and (x + 2 * j) % 5 else C.ACIER[-1] if j < 0 else FEU[4] if j == 0 and u > 6 else hx('b8c4d4'))
        C._pt(a, x1 - 18, y, hx('1e1216'))
        for i in range(3):                                    # quelques gouttes, sans insister
            g = (r / 1500 + i / 3) % 1; Y = y + 2 + 34 * (g / .34) ** 2
            if g < .34 and Y < SOL + 5: C._pt(a, x1 - 15 + 5 * i, Y, hx(T.SANG[2])); C._pt(a, x1 - 15 + 5 * i, Y - 1, hx(T.SANG[1]))
    if not SEC and not epi: effets(a, t, r, l, corps); effets_duel(a, t, r, l, corps)
    if apres and not SEC:
        if DISSOUT < t < DISSOUT + 3200 and 'L' in l:             # la lame verte se défait en feuilles
            mx, my = XLP + 24, SOL - 36
            for i in range(6): feuilles(a, mx + 5 * i, my - 3 * i, r - reel(DISSOUT) - 90 * i, 9, 200 + i, .5, vie=2600, haut=.3)
        for k in range(3): pouss(a, XLP - 8 - 6 * k, SOL + 2, r - reel(GENOUX + 60) - 40 * k, (1, -1)[k % 2], .8, 560, 210 + k); pouss(a, XLP - 16 - 8 * k, SOL + 2, r - reel(CHUTE + 200) - 40 * k, (1, -1)[k % 2], 1.1, 760, 214 + k)
        for i in range(5): pouss(a, XSPP + 34 + i * 13, SOL + 1, r - reel(PART + 100 + 200 * i), -1, .4, 360, 220 + i)
        rayon(a, XLP - 8, lisse((t - NET + 200) / 1800), r)
        if t > GIT + 200:                                     # la rune de l'arc bat encore, puis s'éteint
            f = 1 - lisse((t - PART) / 1500); x, y = XLP + 4, SOL + 3; b = .55 + .45 * math.sin(r / (260 + 240 * (1 - f)))
            if f * b > .12: [C._pt(a, x + i, y + j, VERT[c]) for i, j, c in ((0, 0, 6), (1, 0, 5), (0, -1, 5), (-1, 0, 4), (0, 1, 4))]; halo(a, x, y, 20, (30, 90, 40), .8 * f * b)
        for i in range(34):                                   # cendres qui retombent
            u = (r / (5200 + 170 * i) + i * .37) % 1; x = cam + (i * 53 + 40 * u + 9 * math.sin(r / 700 + i)) % 330; C._pt(a, x, 16 + 178 * u, hx('d8d2c6') if i % 3 else VERT[4])
    if epi: epilogue(a, t, r, l)
    if not apres or t > CLAIR: D.devant(a, reel(SILENCE) if fige else r, cam, vent, apres)
    if fige and not SEC:                                      # une seule feuille tombe
        u = (t - SILENCE) / (RUE - SILENCE); x, y = XC + 7 * math.sin(u * 7), SOL - 92 + 70 * u; [C._pt(a, x + i, y + j, hx('a8c878')) for i, j in ((0, 0), (1, 0), (2, -1 if int(r / 200) % 2 else 1))]
    if not SEC: explosion(a, r - REXP)
    if CHOC < t < NET + 1200 and not SEC:
        z = r - REXP; dens = 1.05 * lisse((z - 380) / 520) if t < CLAIR else 1.05 * (1 - lisse((t - CLAIR) / (NET - CLAIR + 900)) ** .8); poussiere_ciel(a, dens, r)
    if gris: m = a @ np.array((.3, .59, .11)); a[:] = np.where(corps[..., None], a, a * (1 - gris * 1.6) + m[..., None] * gris * 1.25)
    if g == 1 or g == 0:                                       # contact : une image sombre
        C.assombrir(a, .7); [C.poser(a, l[k][0], l[k][1], l[k][2]) for k in 'SL']; etoile(a, XC, SOL - 40, 30, 22, MIEL)
    if epi and PLAN(t) and not SEC: return larme(a, t, r, l)
    dx, dy = C.secousse(r, SEC_) if not epi else (0, 0); dy = max(-MARGE, min(MARGE, dy)); x0 = min(max(cam + dx, 0), D.LARGE - LV); v = a[MARGE - dy:MARGE - dy + HV, x0:x0 + LV].copy()
    if RREG <= r < RREG + DREG and not SEC: regards(v, r - RREG)
    for t0, t1, qui, lg, h, ton in DITS:
        if t0 <= t < t1 and qui in l:
            q = poses(t0, reel(t0)).get('S') if qui == 'S' else l[qui]; X, Y = (point_s(q, 'tete') if qui == 'S' else point(q, 'tete') if 'tete' in q[3] else (q[4] + 2, q[2] + T.SOL_E - 44)); dos_ = -1 if qui == 'S' and not q[6] else 1; X += 4 * dos_ if qui == 'S' else 6; X -= cam; Y -= MARGE; bulle(v, lg, X + (-14 * dos_ if qui == 'S' else -6), max(20, Y - 10 - h), (X, Y - 11), r - reel(t0), 1e9, ton)
    titre(v, r)
    if NOIR < t < EPIL + 500: v *= 1 - (lisse((t - NOIR) / 330) if t < EPIL else 1 - lisse((t - EPIL) / 500))
    if t > FONDU: v *= 1 - np.floor(lisse((t - FONDU) / 1000) * 8) / 8
    return np.uint8(np.clip(v, 0, 255))


_H = {}
def _HA(an):
    if an not in _H: _H[an] = T.hache_seule(an)
    return _H[an]


def epilogue(a, t, r, l):
    """Une feuille verte descend, se pose dans la main d'Elodie et s'éteint."""
    if 'E' not in l: return
    e = l['E']; mx, my = e[1] + T.E3.OX + 50 + 0, e[2] + T.E3.OY + 36 + 6; u = entre(t, FEUILLE, PAUME); f = 1 - lisse((t - ETEINT + 600) / 900)
    if t >= ETEINT + 900:                                      # de loin, la trace de la larme
        for k in range(3): C._pt(a, e[1] + T.E3.OX + 41, e[2] + T.E3.OY + 35 + k, hx('bfe6f8' if k < 2 else 'ffffff'))
    if t < FEUILLE: return
    x, y = (mx + 74 * (1 - u) + 13 * math.sin(u * 11) * (1 - u), my - 84 * (1 - u)) if u < 1 else (mx, my); p = int(r / 170) % 2 if u < 1 else 0
    if f > 0: halo(a, x, y, 26, (40, 110, 50), (.3 if PLAN(t) else .75) * f * (.85 + .15 * math.sin(r / 190)))
    c = VERT if f > .3 else [hx('3c4a30')] * 4 + [hx('6a7a4c')] * 3
    for i, j, k in ((-1, 0, 4), (0, 0, 6), (1, 0, 5), (2, -1 + p, 4), (0, -1 + 2 * p, 4), (1, -1, 5)): C._pt(a, x + i, y + j, c[k])
    if u < 1:
        for i in range(5): w = r - 90 * i; C._pt(a, x + 5 * i * .8, y - 5 * i, VERT[3]) if (i + int(r / 90)) % 2 else None
    if ETEINT - 200 < t < ETEINT + 1500:
        for i in range(8):
            q = (t - ETEINT + 200 - 90 * i) / 900
            if 0 < q < 1: C._pt(a, x + 5 * math.sin(4 * q + i) + i - 4, y - 24 * q, VERT[max(1, 5 - int(5 * q))])


GP = {'n': '1e1016', 'w': 'fff8ea', 'i': '3c6a24', 'g': '6aa038', 'h': 'f4ffd8', 'b': 'b0705a', 'p': 'fde4cc', 'o': 'f2a884', 'f': 'd49a62', 'm': 'b85a4c', 'k': '2a2432', 'c': 'bfe6f8', 's': '5a9ccc', 'z': 'ffffff'}
def motif(v, x, y, lignes):
    for j, l in enumerate(lignes.split('/')):
        for i, c in enumerate(l):
            if c != '.' and 0 <= y + j < v.shape[0] and 0 <= x + i < v.shape[1]: v[y + j, x + i] = hx(GP[c])


def visage(v, clos):
    """Le visage d'Elodie redessiné à la taille du gros plan : frange, sourcils inquiets, regard baissé vers sa main."""
    for y in range(80, 110):
        g = 126 if y < 104 else 127 + (y - 104) // 2; d = 151 if y < 93 else 148 if y < 104 else 147 - (y - 104) // 2; v[y, g:d] = hx(GP['p'])
        v[y, g:g + (2 if y < 100 else 3)] = hx(GP['o'])
    for x in range(124, 153):                                  # la frange, en mèches
        b = 87 - round(5 * max(0, (x - 132) / 14)) + (2, 1, 0, 1, 3, 2, 0)[x % 7] if x < 146 else 81 + (x - 145) * 2; v[78:b, x] = hx(GP['k'] if x % 7 not in (0, 6) else '1b1620')
    motif(v, 127, 88, '......nnn/...nnnn../.nnn...../') ; motif(v, 141, 87, 'nn..../.nnn../...nnn')
    if clos: motif(v, 127, 95, 'n........n/nn......nn/.nnn..nnn./...nnnn...'); motif(v, 142, 95, 'n....n/nn..nn/.nnnn.')
    else: motif(v, 127, 92, '..nnnnnnn./.nnnnnnnnn/nnwwiihhin/n.wwiihhin/..wwiigginn/..wwiiggi./...wwiii../....bbbb..'); motif(v, 142, 92, '.nnnn./nnnnnn/wiihhn/wiihhn/wiiggn/wiigg./.wii../..bb..')
    motif(v, 143, 101, 'o/oo'); motif(v, 137, 105, '.mmm./m...m'); motif(v, 128, 101, 'f..f./..f..'); motif(v, 146, 101, 'f')


def goutte(v, x, y): motif(v, round(x) - 1, round(y) - 2, '.c./.c./czs/ccs/.s.')


def larme(a, t, r, l):
    """Gros plan : la scène agrandie trois fois et demie, aux contours adoucis, puis une larme dessinée à la taille de l'écran."""
    e = l['E']; x0, y0 = e[1] + T.E3.OX - 7, e[2] + T.E3.OY + 4; w, h = 106, 58; Z = LV / 96; g = Image.fromarray(np.dstack([a[y0:y0 + h, x0:x0 + w], np.full((h, w), 255)]).astype(np.uint8), 'RGBA')
    for _ in range(3): g = T.E.double(g)
    i, j = ((np.arange(LV + 20) + .5) * 8 / Z).astype(int) + 16, ((np.arange(HV) + .5) * 8 / Z).astype(int) + 16; v = np.array(g)[j][:, i, :3].astype(float)
    v = v[:, :LV]; f = v[:, 20:]; visage(f, t > ETEINT + 450)
    for t0, x, y1, y2 in ((PAUME + 1500, 132, 99, 108), (ETEINT + 150, 145, 99, 107)):     # une larme perle, glisse le long de la joue, tombe
        q = t - t0
        if q < -700: continue
        if q < 0: motif(f, x - 2, y1 - 1, 'czzc' if q > -350 else '.cz.'); continue
        u = min(1, q / 900) ** 1.6; y = y1 + (y2 - y1) * u
        for k in range(y1, round(y)): f[k, x] = hx(GP['c'])
        if q < 1050: goutte(f, x, y)
        elif q < 1350: goutte(f, x, y2 + 40 * ((q - 1050) / 300) ** 2)
    return np.uint8(np.clip(v, 0, 255))


def ecrire_film(im, out):
    """Film ×4 aux pixels nets (H.264), affiche et chapitres pour la page de lecture."""
    k = 4; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{LV}x{HV}', '-r', '30', '-i', '-', '-vf', f'scale=iw*{k}:ih*{k}:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-tune', 'animation', '-g', '30', '-movflags', '+faststart', os.path.join(out, 'sacrifice-lisa.mp4')], stdin=subprocess.PIPE)
    for i in im: p.stdin.write(i.tobytes())
    p.stdin.close(); p.wait()
    for nom, t, d in (('choc', CHOC, 3), ('eveil', REG - 100, 0), ('fin', DISSOUT - 300, 0)): Image.fromarray(im[int(np.searchsorted(Q._T, t)) + d]).resize((LV * k, HV * k), 0).save(os.path.join(out, nom + '.png'))
    json.dump(dict(images=len(im), ips=30, chapitres=[dict(s=round(reel(t) / 1000, 2), titre=a, texte=b) for t, a, b in Q.PHASES]), open(os.path.join(out, 'chapitres.json'), 'w'), ensure_ascii=False, indent=1)


def chauffer():
    """Dessine une fois toutes les poses avant de partager le travail."""
    D.monter()
    for q in O.POSES: O.machefer(q)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); arg = sys.argv[2:]
    if 'SEC' in arg: SEC = True; arg.remove('SEC')
    chauffer(); print(len(TABLE), 'images, %.1f s' % (len(TABLE) * C.IMAGE / 1000))
    if arg:
        def lire(v):
            a, _, b = v.partition('+'); return min(len(TABLE) - 1, int(np.searchsorted(Q._T, float(a))) + int(b or 0))
        with Pool(4) as p: res = p.map(image, [lire(v) for v in arg])
        nc = 4; c = Image.new('RGB', (LV * nc, (HV + 9) * math.ceil(len(res) / nc)))
        d = ImageDraw.Draw(c)
        for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % nc * LV, k // nc * (HV + 9) + 9)); d.text((k % nc * LV + 2, k // nc * (HV + 9) - 1), arg[k], fill=(255, 255, 255))
        c.save(os.path.join(out, 'controle.png')); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=12)
    ecrire_film(im, out)
