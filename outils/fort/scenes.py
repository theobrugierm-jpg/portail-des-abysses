"""Les scènes du fort (chapitre 2, scène 5) : la borne, l'infirmerie, les cages, la fuite et la porte alourdie. Décors de fort.py, personnages articulés.
560 x 308, 15 images par seconde, 16 colonnes, avec une boucle à la fin de chaque moment (comme ../duel/dialogues.py).
Usage : python3 scenes.py DOSSIER [nom ...]   |   python3 scenes.py DOSSIER voir nom@ms ..."""
import json, math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import monde as W, fort as F
from monde import Q, AC, K, T, M, SP
V, C = Q.V, Q.V.C
L, H, X0, Y0, SX, SY = F.L, F.H, F.X0, F.Y0, F.SX, F.SY; PAS = 1000 / 15; HV = H                                             # image entière : le sol sous la scène bouge avec le reste
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u))); bat = lambda t, d=560: int(t / d) % 2; clin = lambda t, *l: 'clos' if any(v <= t < v + 130 for v in l) else None
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
_I = {}
def _im(cle, f):
    if cle not in _I: _I[cle] = f()
    return _I[cle]
def _p(im, ax, ay, x, y, o, dos): return (im[:, ::-1] if dos else im, im.shape[1] - 1 - ax if dos else ax, ay, x, y, o)
def El(nom, x, y, expr=None, dos=False): return _p(_im(('e', nom, expr), lambda: Q.elodie(nom, expr)), V.AE, M.SOL, x, y, 14, dos)
def Li(nom, x, y, dos=False): return _p(_im(('l', nom), lambda: Q.lisa(nom) if nom[:5] not in ('attend', 'court', 'frein') else AC.lisa(nom)[0]), AC.CENTRE_L, AC.SOL_L, x, y, 13, dos)
def To(nom, x, y, expr=None, dos=False, tenu=None): return _p(_im(('t', nom, expr, tenu), lambda: Q.debout(nom, expr, True, tenu)), V.AT, T.SOL, x, y, 15, dos)          # tourné vers la gauche
def Cl(nom, x, y, dos=False): return _p(_im(('c', nom), lambda: np.array(K.clem(0, nom))), 32, 62, x, y, 13, dos)
def So(nom, x, y, dos=False, lant=False): return _p(_im(('s', nom, lant), lambda: W.soldat(nom, lant)), *W.ANCRE_S, x, y, 15, dos)
def Sp(n, x, y, geste=None, dos=False):
    a = _im(('sp', n % 16, geste), lambda: np.array(SP.reduit(SP.petit(n % 16, 'humus', geste)))); return _p(a, a.shape[1] // 2, 45, x, y, 11, dos)
def Be(f, k, x, y, dos=True, vol=0): a = f(k); m = W.pied(a); return _p(a, m[0], 31 * 0 + a.shape[0] - 1 if False else m[1] + vol, x, y, 12 if vol == 0 else 5, dos)
AC.POSES_L.update({f'attend{k}': dict(bassin=(0, k), pieds=((43, 0, 0), (28, 0, 0)), arc=(50, 41), incl=24, tire=(36, 42), vent=.12, phase=k * .9) for k in (0, 1)})
AC.POSES_L.update({f'pose{k}': dict(bassin=(0, k), pieds=((43, 0, 0), (28, 0, 0)), arc=(46, 41), tire=(36, 42), nue=True, vent=.1, phase=k * .9) for k in (0, 1)}); AC.POSES_L.update({f'accuse{k}': dict(AC.POSES_L[f'pose{k}'], arc=(53, 30), penche=2) for k in (0, 1)})
K.POSES.update({f'tient{k}': dict(pieds=((38, 0, 0), (26, 0, 0)), bas=k + 2, vent=1, bras='offre', baton=None, tete=(1, 1)) for k in (0, 1)}); K.POSES['calme0'], K.POSES['calme1'] = K.POSES['baisse'], K.POSES['baisse1']
M.POSES.update({f'soigne{k}': dict(bassin=(1, 1 + k), penche=4, tete=(1, 1), pieds=((46, 0, 0), (24, 0, 0)), bout=(53, 22), libre=(56, 19), angle=0, cheveux=(124 - 4 * k, 20, k)) for k in (0, 1)}); Q.SANS |= {'soigne0', 'soigne1'}; Q.B.NUES |= Q.SANS

TON = {'porte': (.92, .80, .78), 'infirmerie': (.98, .86, .76), 'cages': (.96, .86, .80), 'couloir': (1., .84, .74)}
_D = {}
def decor(nom, t):
    """L'image du décor à l'instant t ; la boucle des torches dure 16 images de 133 ms."""
    n = int(t / 133.34) % 16; k = nom, n, F.GUERI
    if k not in _D: _D[k] = (couloir if nom == 'couloir' else getattr(F, nom))(n).astype(np.uint8)
    return _D[k].astype(float)
def scene(nom, t, persos, dessous=None, dessus=None, fin=None, secousse=0):
    a = decor(nom, t); persos = sorted([p for p in persos if p], key=lambda p: p[4])
    if dessous: dessous(a)
    for im, ax, ay, x, y, o in persos: C.ombre(a, round(x) + X0, round(y) + Y0, o)
    for im, ax, ay, x, y, o in persos:
        i = im.astype(float); i[..., :3] = i[..., :3] * TON[nom] + (4, 2, 8); C.poser(a, np.uint8(np.clip(i, 0, 255)), round(x) + X0 - ax, round(y) + Y0 - ay)
    if dessus: dessus(a)
    a = np.clip(a, 0, 255); a = np.roll(a, secousse, 1) if secousse else a; return np.uint8(a[:HV])
px = lambda a, x, y, c: C._pt(a, x + X0, y + Y0, c)
VERT = [hx(c) for c in ('1c5038', '34803c', '6cc454', 'b4f080', 'f0ffd0')]
def halo(a, x, y, rx, ry, c, f):
    if f <= 0: return
    d = np.hypot((SX - x) / rx, (SY - y) / ry); a += (np.round(np.clip(1 - d, 0, 1) * 6) / 6)[..., None] * np.array(c) * f


_GR = np.random.default_rng(8).random((H, L)) - .5
def voile(a, x, y, rx, ry, c, f):
    """Une lueur qui couvre au lieu d'éclaircir : visible même sur un mur très clair. Bord tramé."""
    d = np.clip(1 - np.hypot((SX - x) / rx, (SY - y) / ry), 0, 1); d = (np.round(np.clip(d + _GR * .10, 0, 1) * 9) / 9)[..., None] * f; a[:] = a * (1 - d) + (np.array(c) * (.45 + .55 * a.mean(2, keepdims=True) / 190)) * d
# ---------- la porte de la rivière ----------
def borne(t):
    """Lisa passe la main sur la borne couchée ; Tobie ne comprend pas encore."""
    return scene('porte', t, [Li(f'borne{bat(t, 900)}', 186, 169), El(f'vides{bat(t, 640)}', 134, 171, clin(t % 4267, 1400)), Cl(f'calme{bat(t, 533)}', 100, 167), To(f'nu{bat(t, 710)}', 254, 166, clin(t % 4267, 2600))])
def drapeau(t): return scene('porte', t, [Li(f'pose{bat(t)}' if t > 300 else 'borne0', 186, 169), El(f'vides{bat(t, 640)}', 134, 171, clin(t % 4267, 1400)), Cl(f'calme{bat(t, 533)}', 100, 167), To(f'nu{bat(t, 710)}', 254, 166, clin(t % 4267, 2600))])
def pied(t):
    """Il regarde la pierre sous sa botte, et retire son pied."""
    to = To(f'baisse_yeux{bat(t, 710)}', 254, 166) if t < 900 else To('recule', 257, 166) if t < 1300 else To('recule', 262, 167) if t < 1700 else To(f'baisse_yeux{bat(t, 710)}', 268, 168, clin(t, 3000))
    return scene('porte', t, [Li(f'pose{bat(t)}', 186, 169), El(f'vides{bat(t, 640)}', 134, 171, clin(t, 2300)), Cl(f'calme{bat(t, 533)}', 100, 167), to])


# ---------- l'infirmerie ----------
MAIN = (206, 101)                                              # la main noire de Perrin
def chevet(t, e=None, l=None, to=None, c=None, **k):
    e = e or El(f'vides{bat(t, 640)}', 116, 160, clin(t % 4267, 1400)); l = l or Li(f'pose{bat(t)}', 84, 164); to = to or To(f'nu{bat(t, 710)}', 334, 158, clin(t % 4267, 2600)); c = c or Cl(f'tient{bat(t, 710)}', 154, 143); return scene('infirmerie', t, [e, l, to, c], **k)
def parle(t): return chevet(t)
def lampe(t):
    u = lisse((t - 1500) / 700); e = El(f'court{0}' if False else f'vides{bat(t, 640)}', 262, 150) if t < 700 else El(f'touche{bat(t, 640)}', 257, 146, clin(t, 3300))
    return chevet(t, e, dessous=lambda a: halo(a, 262, 98, 110, 70, (58, 40, 14), u))
def arc(t):
    """Dans le dos de Lisa, l'arc tremble ; la veine noire du bois s'allonge vers le lit."""
    v = lisse((t - 600) / 1500) * (1 - lisse((t - 2700) / 260)); tr = (round(1.2 * math.sin(t / 19)) if 200 < t < 2750 else 0); l = Li(f'attend{bat(t)}', 116 + tr, 158) if t < 2700 else Li('freine', 110, 158) if t < 3000 else Li(f'attend{bat(t)}', 104, 158)
    def racine(a):
        rd = random.Random(6)
        for b, (dy, k) in enumerate(((0, 1.), (-7, .7), (6, .6), (-3, .85))):
            n = int(78 * v * k)
            for i in range(n):
                u = i / 78; x = 128 + i; y = 128 - 26 * u + dy * math.sin(math.pi * min(1, u * 1.3)) + 2.2 * math.sin(i * .33 + b * 2 + t / 260); px(a, x, y, (14, 8, 24)); px(a, x, y + 1, (44, 30, 66) if i % 3 else (92, 74, 140))
                if i > n - 3: px(a, x, y, (150, 130, 210))
    return chevet(t, El(f'vides{bat(t, 640)}', 66, 164, clin(t, 1700)), l, dessus=racine if v > 0 else None)
def carte(t): return chevet(t, El(f'montre{bat(t, 640)}', 70, 146, clin(t % 4267, 1400)), Li(f'pose{bat(t)}', 36, 152))
def carte_tobie(t): return chevet(t, El(f'vides{bat(t, 640)}', 64, 150, clin(t % 4267, 1400)), Li(f'pose{bat(t)}', 34, 156), To(f'doigt{bat(t, 710)}', 122, 148, clin(t % 4267, 2600)))
def dispute(t): return chevet(t, El(f'vides{bat(t, 640)}', 120, 152, clin(t % 4267, 1400), True), Li(f'accuse{bat(t)}', 72, 154))
_n = np.random.default_rng(5)
def froid(a, t, f):
    """Le froid quitte le bras en fumée bleue ; la terre d'Elodie luit en vert au-dessus."""
    x, y = MAIN; voile(a, x - 2, y - 2, 46, 34, (92, 226, 104), .72 * f * (.88 + .12 * math.sin(t / 130)))
    for i in range(int(26 * f)):
        u = (t / 1067 * (1 + i % 2) + i * .618) % 1; X, Y = x - 12 + (i * 7) % 24 + 5 * math.sin(5 * u + i), y - 4 - 46 * u; c = ((190, 208, 236), (128, 148, 196), (74, 84, 130))[min(2, int(u * 3))]; px(a, X, Y, c)
        if u < .6: px(a, X + 1, Y, c); px(a, X, Y - 1, c)
    for i in range(int(18 * f)):
        u = (t / 711 + i * .618) % 1; an = i * 2.4 + 3 * u; px(a, x + (1 - u) * 26 * math.cos(an), y - 6 + (1 - u) * 15 * math.sin(an), VERT[2 + int(u * 2.9)])
def soin(t):
    f = lisse((t - 500) / 900); e = El(f'vides{bat(t, 640)}', 238, 148, None, True) if t < 400 else El(f'soigne{bat(t, 533)}', 232, 146, clin(t, 3400), True)
    return chevet(t, e, Li(f'pose{bat(t)}', 108, 162), To(f'nu{bat(t, 710)}', 334, 158, clin(t, 2600)), dessus=lambda a: froid(a, t, f))
def cloche(t):
    """La cloche de la cour : tous se retournent, des lueurs de torches passent à la fenêtre."""
    q = t % 4267; l = Li('freine', 106, 162, True) if t < 300 else Li(f'attend{bat(t)}', 102, 162, True)
    def dehors(a): u = (q / 4267 * 3) % 1; x = 262 + 50 * u; m = (np.abs(SX - 284) < 12) & (SY > 40) & (SY < 74); d = np.clip(1 - np.abs(SX - x) / 13, 0, 1); a[m] += (np.round(d * 3) / 3)[m][:, None] * np.array((120, 58, 10)); halo(a, 394, 118, 30, 60, (70, 34, 6), .5 + .5 * math.sin(q / 4267 * 6 * math.pi))
    return chevet(t, El(f'vides{bat(t, 640)}', 238, 148, clin(q, 1400), t > 500), l, To(f'nu{bat(t, 710)}', 330, 158, None, True), Cl(f'tient{bat(t, 710)}', 154, 143), dessous=dehors)
def gueri(t):
    """4A : la lueur remplit la pièce, le noir se casse comme du verre."""
    f = lisse(t / 900) * (1 - lisse((t - 2600) / 900)); K_ = 1500; F.GUERI = t >= K_; q = t - K_; ecl = max(0, 1 - q / 420) if q >= 0 else 0
    def d(a):
        voile(a, MAIN[0], MAIN[1], 60 + 330 * f, 50 + 250 * f, (120, 240, 124), .52 * f)
        if q < 0: froid(a, t, 1)
        if ecl: a += ecl * np.array((90, 130, 80))
        if 0 <= q < 1700:                                      # éclats de verre noir : ils sautent, tournent, retombent, s'éteignent
            rd = random.Random(2)
            for i in range(44):
                an, v = rd.uniform(-2.9, -.2), rd.uniform(.03, .11); x, y = MAIN[0] - 8 + rd.uniform(-10, 8) + v * math.cos(an) * q, MAIN[1] + v * math.sin(an) * q + .00011 * q * q; sol = 128 + rd.uniform(0, 26); vie = rd.uniform(700, 1700)
                if q > vie: continue
                y = min(y, sol); s = (int(q / 70) + i) % 4; b = q / vie > .7
                for u, w in (((0, 0), (1, 0), (0, 1), (1, 1), (2, 1)), ((0, 0), (0, 1), (0, 2), (1, 1)), ((0, 0), (1, 0), (2, 0)), ((0, 0), (1, 1), (0, 1)))[s] if not b else ((0, 0),): px(a, x + u, y + w, (30, 20, 48) if (u + w) % 2 else (150, 136, 214) if s % 2 else (84, 66, 130))
    e = El(f'soigne{bat(t, 533)}', 232, 146, None, True) if t < 3000 else El(f'vides{bat(t, 640)}', 238, 148, clin(t, 4300), True); c = Cl(f'tient{bat(t, 710)}', 154, 143); r = chevet(t, e, Li(f'attend{bat(t)}', 104, 162, True), To(f'nu{bat(t, 710)}', 330, 158, None, True), c, dessus=d); F.GUERI = False; return r
def tiroirs(a, ouv):
    """Les tiroirs ouverts du meuble (0 en haut, 3 en bas) sortent vers nous."""
    for i, u in ouv:
        if u <= 0: continue
        y = 87 + i * 9.6; d = round(6 * u); Y, X = round(y) + Y0, 5 + X0; a[Y:Y + 7, X:X + 24] = (20, 14, 16); a[Y + 1:Y + 1 + d, X + 1:X + 23] = (66, 44, 34); a[Y + d:Y + d + 8, X - 1:X + 25] = (132, 84, 52); a[Y + d, X - 1:X + 25] = (186, 128, 78); a[Y + d + 7, X - 1:X + 25] = (58, 34, 26); a[Y + d + 3:Y + d + 5, X + 10:X + 14] = (210, 164, 88)
        if u > .8:
            for k in range(3): a[Y - 1 + (k % 2):Y + d, X + 3 + 7 * k:X + 8 + 7 * k] = ((222, 208, 176), (196, 176, 140), (216, 196, 150))[k]
def carnet(t, droit):
    """4B : droit au tiroir du bas si Tobie lui en a parlé ; sinon trois tiroirs avant le bon."""
    o = [(3, 400)] if droit else [(0, 400), (1, 1200), (2, 2000), (3, 2800)]; fin = o[-1][1] + 900; ouv = [(i, lisse((t - d) / 220)) for i, d in o]
    e = El(f'fouille{int(t / 180) % 2}', 46, 146, None, True) if t < fin else El(f'touche{bat(t, 640)}', 50, 147, clin(t, fin + 1500), True)
    def livre(a):
        if t >= fin: im = Image.new('RGBA', (24, 20)); Q.livre(im, 12, 10, 0, True); C.poser(a, np.array(im), 28 + X0 - 14, 106 + Y0 - 10)
    return chevet(t, e, Li(f'attend{bat(t)}', 112, 162, True), To(f'nu{bat(t, 710)}', 330, 158, None, True), dessous=lambda a: tiroirs(a, ouv), dessus=livre)


# ---------- les cages ----------
def ouvrir(a, i, u, ombre=True):
    """Vide l'intérieur de la cage i et fait pivoter sa porte. u de 0 à 1."""
    x, y, l, h = F.CAGES[i]; x0, x1, y0, y1 = round(x - l / 2) + 3 + X0, round(x + l / 2) - 3 + X0, y - h + 9 + Y0, y - 3 + Y0
    if u <= 0: return
    v = round((x1 - x0) * (1 - u)); z = a[y0:y1, x0:x1].copy(); int_ = np.array((26, 22, 30)) * np.ones((y1 - y0, x1 - x0, 1)); yy, xx = np.mgrid[:y1 - y0, :x1 - x0]; hh = y1 - y0
    int_[yy < 5] = (12, 10, 16); int_[(xx < 3) | (xx > x1 - x0 - 4)] = (16, 12, 18); pa = yy > hh - 7 + 2 * np.sin(xx * .7) + 1.5 * np.sin(xx * 1.9); int_[pa] = (150, 112, 58); int_[pa & ((xx * 3 + yy * 5) % 7 < 2)] = (206, 164, 88); int_[pa & ((xx * 5 + yy * 3) % 11 < 2)] = (96, 66, 38); a[y0:y1, x0:x1] = int_ * np.array((1., .9, .82))
    if v > 1: a[y0:y1, x0:x0 + v] = z[:, np.linspace(0, z.shape[1] - 1, v).astype(int)]
    elif True:                                                 # grande ouverte, rabattue vers nous
        for k in range(9):
            dy = round(k * .55)
            for Y in range(y0 - 1 + dy // 2, y1 + dy): a[Y, x0 - k] = (118, 78, 50) if k in (0, 8) or Y < y0 + 2 + dy // 2 or Y > y1 + dy - 4 else (176, 128, 80) if k in (3, 6) else a[Y, x0 - k] * .8
CHX = [hx(c) for c in ('f8dca0', 'fce8b8')]
def chant(a, t, x, y):
    """Sa voix se voit : de petits ronds dorés qui montent."""
    for i in range(3):
        u = (t / 2133 + i / 3) % 1
        if u < .8:
            for an in np.arange(-.9, .95, .16): r = 5 + 16 * u; px(a, x + r * math.cos(an), y + r * math.sin(an) * .8 - 3 * u, CHX[i % 2]) if (int(an * 9) + i) % 3 or u < .4 else None
def appel(t): return scene('cages', t, [Li(f'pose{bat(t)}', -62, 158), El(f'vides{bat(t, 640)}', 74, 160, clin(t % 4267, 1400), True), To(f'nu{bat(t, 710)}', 128, 160, clin(t % 4267, 2600))], dessus=lambda a: chant(a, t, 4, 104))
def vide_cage(a, t, n=1): ouvrir(a, 0, 1.)
def libere(t):
    """4C : la porte s'ouvre, il descend, pose sa main à plat sur la pierre. Elodie pose la sienne à côté : elle sent les pas."""
    n = int(t / 133.34); u = lisse((t - 700) / 500); s = None
    if t < 1300: e = El(f'touche{bat(t, 640)}' if t < 1200 else f'vides{bat(t, 640)}', 50, 152, None, True)
    elif t < 3300: e = El(f'vides{bat(t, 640)}', 58, 156, clin(t, 2400), True)
    else: e = El(f'paume{bat(t, 800)}', 50, 156, clin(t, 5200), True)
    if t >= 700:
        q = t - 1500
        if q < 0: s = Sp(n, -12, 126)
        elif q < 520: v = q / 520; s = Sp(n, -12 + 16 * v, 126 + 28 * v - 13 * math.sin(math.pi * v))
        elif q < 1000: s = Sp(n, 4, 154)
        else: s = Sp(n, 4, 154, 'sol')
    def sens(a):
        q = t - 3700
        if q < 0: return
        for i in range(3):                                     # l'onde des pas dans la pierre, et des traces qui s'éloignent vers le nord
            z = (q / 2133 + i / 3) % 1; r = 8 + 92 * z
            for an in np.arange(0, 6.28, 2.2 / r): px(a, 20 + r * math.cos(an), 157 + r * .30 * math.sin(an), VERT[3 if z < .4 else 2 if z < .7 else 1]) if int(an * 6 + i) % 4 else None
        halo(a, 20, 156, 40, 15, (30, 76, 28), min(1, q / 600))
        for i in range(9):
            z = (q / 4267 + i / 9) % 1; k = min(1, q / 900); X, Y = 34 + 190 * z, 170 + 5 * (i % 2 * 2 - 1) + 4 * math.sin(i)
            if z < .75 * k: [px(a, X + c, Y + r, VERT[2 if z < .5 else 1]) for c, r in ((0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (5, 0), (6, 0))]
    return scene('cages', t, [Li(f'pose{bat(t)}', -62, 158), e, s, To(f'nu{bat(t, 710)}', 128, 160, clin(t, 2600))], dessous=(lambda a: (ouvrir(a, 0, u), sens(a))) if t >= 700 else None)
def gland(t):
    """Il met son gland dans la main d'Elodie et referme ses doigts dessus."""
    n = int(t / 133.34); s = Sp(n, 4, 154, 'sol') if t < 400 else Sp(n, 4 + 6 * lisse((t - 400) / 400), 154, 'offre' if t < 2200 else 'vide'); e = El(f'paume{bat(t, 800)}' if t < 700 else f'soin{bat(t, 800)}', 46, 157, clin(t, 3300), True)
    def g(a):
        if t >= 2200:
            for j, l in enumerate(('..1..', '.222.', '22222', '33443', '33443', '.333.', '..3..')): [px(a, 31 + i, 141 + j, {'1': (80, 52, 36), '2': (104, 70, 44), '3': (188, 132, 62), '4': (240, 196, 110)}[c]) for i, c in enumerate(l) if c != '.']
            halo(a, 33, 145, 26, 20, (84, 70, 24), .5 + .2 * math.sin(t / 2133 * 2 * math.pi))
    return scene('cages', t, [Li(f'pose{bat(t)}', -62, 158), e, s, To(f'nu{bat(t, 710)}', 128, 160, clin(t, 2600), True)], dessous=lambda a: vide_cage(a, t), dessus=g)
def betes(t):
    """Elodie fait sauter les loquets : renard, biches et chouette passent entre les soldats qui arrivent."""
    n = int(t / 133.34); o = [1.] + [lisse((t - d) / 260) for d in (300, 800, 1300)]; R = []
    if t < 1900: xs = 60 + 176 * lisse(t / 1500); e = El(f'courtnu{int(t / 82) % 6}', xs, 156) if 100 < t < 1450 else El(f'vides{bat(t, 640)}', xs, 156)
    else: e = El(f"vides{bat(t, 640)}", 236, 156, clin(t, 4300))
    def court(f, t0, x, y, vit, vol=0):
        if t < t0: return
        q = t - t0; X = x + vit * max(0, q - 260); Y = y[0] + (y[1] - y[0]) * lisse(q / 420) - (9 * math.sin(math.pi * min(1, q / 420)))
        if X < 480: R.append(Be(f, int(q / 90), X, Y, True, vol))
    court(W.renard, 900, 62, (125, 150), .17); court(W.biche, 1500, 150, (127, 158), .155); court(W.biche, 2000, 262, (127, 146), .16); court(W.chouette, 1100, -2, (76, 96), .13, 34)
    s = []
    for i, (x1, y, t0) in enumerate(((356, 164, 1500), (398, 148, 1800))):
        q = t - t0; x = 470 - .16 * q
        if q > 0: s.append(So(f's_court{int(q / 105) % 4}', x, y, True) if x > x1 else So(f's_pointe{bat(t, 480)}' if q < 3600 else f's_garde{bat(t, 640)}', x1, y, True))
    return scene('cages', t, [Li(f'attend{bat(t)}', -20, 160), To(f'nu{bat(t, 710)}', 26, 164, clin(t, 2600), True), Sp(n, 66, 162, 'vide'), e, *R, *s], dessous=lambda a: ([ouvrir(a, i, u) for i, u in enumerate(o)], haute(a, lisse((t - 700) / 260))))
def haute(a, u):
    if u <= 0: return
    x, y, l, h = F.HAUTES[0]; a[y - h + 8 + Y0:y - 3 + Y0, round(x - l / 2) + 3 + X0:round(x + l / 2) - 3 + X0] = (26, 20, 26); a[y - 7 + Y0:y - 3 + Y0, round(x - l / 2) + 3 + X0:round(x + l / 2) - 3 + X0] = (158, 118, 64)


# ---------- la fuite ----------
TORCHES = ((-64, 50), (76, 50), (216, 50), (356, 50))
def fond_couloir():
    a = F.piece_basse(83, 116, True); t = F.Toile(L, H); t.op[:] = False
    for i, x in enumerate((-134, 6, 146, 286, 426)):           # contreforts de pierre et arcs, meurtrières sur la nuit
        F.piece(t, lambda c: (F.rect(c, x - 11, -9, x + 11, 118, hx('6c6068')), [(F.rect(c, x - 11 + (4 if (y // 13) % 2 else 0), y, x + 11 - (0 if (y // 13) % 2 else 5), y + 12, hx('a89c94' if (y // 13) % 2 else '94888a')), F.ligne(c, x - 11, y, x + 10, y, hx('ccc0b0'))) for y in range(-8, 116, 13)], F.rect(c, x + 8, -9, x + 11, 118, hx('5c5058')), F.rect(c, x - 14, 108, x + 14, 118, hx('8c8280')), F.ligne(c, x - 14, 108, x + 14, 108, hx('d0c4b4'))))
    for x in (30, 122, 262, 310, 402): F.piece(t, lambda c: (F.rect(c, x - 5, 36, x + 5, 76, hx('8c8078')), F.rect(c, x - 2, 39, x + 2, 73, hx('141c38')), F.ligne(c, x - 5, 76, x + 5, 76, hx('d4c8b4'))))
    [F.torche(t, x, y) for x, y in TORCHES]
    for x, b in ((170, 0), (-104, 1)): F.piece(t, lambda c: (F.rect(c, x - 12, 88, x + 12, 118, F.BOIS[3]), F.ligne(c, x - 12, 88, x + 12, 88, F.BOIS[5]), [F.ligne(c, x + i, 90, x + i, 116, F.BOIS[1]) for i in (-5, 3)], F.rect(c, x - 12, 94, x + 12, 96, F.FER[2]), F.rect(c, x - 12, 110, x + 12, 112, F.FER[2])))
    # râtelier de lances
    F.piece(t, lambda c: (F.rect(c, 232, 84, 272, 87, F.BOIS[3]), [(F.ligne(c, x, 46, x, 116, F.BOIS[4], 1), c.aplat(F.P((x - 2, 46), (x, 38), (x + 2, 46)), F.FER[4])) for x in (236, 244, 252, 260, 268)])); return a, t
def couloir(n):
    if 'k' not in _D: _D['k'] = fond_couloir()
    f, t = _D['k']; a = f.copy(); F.sur(a, t); chaud = (1., .64, .32); e = F.eclairer(a, (.34, .38, .62), [(x, y - 4, 96, 100, chaud, 1.05, .03) for x, y in TORCHES], n); [F.flamme(e, x, y - 1, n, 1.05, i * 1.9) for i, (x, y) in enumerate(TORCHES)]; w = 2 * math.pi * n / 8
    c = F.Toile(L, H); c.op[:] = False; b = 7 * math.sin(w); X = 146; R = lambda x, y: (X + x + b * y / 24, 8 + y)       # la cloche d'alarme bat à toute volée
    F.piece(c, lambda q: (F.rect(q, X - 14, 4, X + 14, 8, F.FER[2]), q.aplat(F.P(R(-4, 2), R(4, 2), R(7, 14), R(11, 20), R(-11, 20), R(-7, 14)), F.OR[1]), q.aplat(F.P(R(-3, 3), R(0, 3), R(-2, 14), R(-5, 18), R(-8, 18), R(-5, 13)), F.OR[3]), F.ligne(q, *R(-11, 20), *R(11, 20), F.OR[2], 2), F.point(q, *R(-b * .8, 23), F.FER[1], 3))); e[c.op] = c.px[c.op] * np.array((1., .88, .78)); return np.uint8(np.clip(e, 0, 255))
def fuite(t):
    """Le couloir : ils courent, la garde derrière eux."""
    k = int(t / 82); x = -150 + .172 * t; v = .172; P = [Li(f'court{k % 6}', x + 70, 158), Cl(f'marche{int(t / 55) % 8}', x + 30, 152), El(f'court{(k + 2) % 6}', x - 6, 160), To(f'course_nu{int(t / 100) % 4}', x - 50, 153, None, True)]
    S = [So(f's_court{(int(t / 105) + i) % 4}', x - d, y) for i, (d, y) in enumerate(((176, 160), (210, 149), (244, 164), (282, 151), (316, 160)))]; return scene('couloir', t, [p for p in P + S if -170 < p[3] < 500])
def _porte(a, w, ds, sombre=None):
    """La porte de la rivière. w : ouverture de 0 à 1 ; ds : de combien elle s'est enfoncée (pixels)."""
    cy = 104; m = (np.where(SY < cy, np.hypot(SX - F.PORTE, SY - cy), np.abs(SX - F.PORTE)) < 21) & (SY < 147) & (SY > cy - 21); src = a.copy(); fd = np.zeros((H, L, 3)); fd[:] = (30, 20, 24); q = np.hypot((SX - F.PORTE) / 24, (SY - 122) / 34); fd += (np.round(np.clip(1.1 - q, 0, 1) * 5) / 5)[..., None] * np.array((150, 84, 34)); fd[SY > 138] = (92, 60, 44)
    if w > 0:
        a[m] = fd[m]; n = round(42 * (1 - w)); x0 = F.PORTE - 21 + X0
        if n > 2:
            for i in range(n): x = x0 + i; s = x0 + round(i * 41 / max(1, n - 1)); mm = m[:, x]; a[mm, x] = src[mm, s] * (.75 + .25 * (1 - w))
        else:
            for i in range(4): mm = m[:, x0 + i]; a[mm, x0 + i] = (74, 44, 34) if i else (150, 96, 60)
    elif ds > 0:
        a[m] = fd[m] * .55; s = np.roll(src, ds, 0); ms = m & np.roll(m, ds, 0); a[ms] = s[ms]; u = ms & ~np.roll(ms, 1, 0); a[u] = (206, 150, 92)
def sortie(t):
    """Ils sortent par la porte de la rivière. Elodie se retourne, pose la main sur la porte : le bois gémit et s'enfonce dans le sol."""
    ouv = lisse(t / 260) * (1 - lisse((t - 3000) / 420)); T1 = 4300; ds = 0 if t < T1 else round(17 * lisse((t - T1) / 1900)); P = []; caches = []
    def sort(mk, t0, xf, y, v=.13, reste=None):
        q = t - t0
        if q < 0: return
        if q < 420: u = q / 420; caches.append((mk(q), F.PORTE, 148 + (y - 148) * max(0, u * 1.6 - .6)))
        else:
            x = F.PORTE + v * (q - 420)
            if xf and x >= xf: P.append((reste(q), xf, y)); return
            if x < 470: P.append((mk(q), x, y))
    sort(lambda q: ('L', f'court{int(q / 82) % 6}'), 200, 292, 168, .14, lambda q: ('L', f'pose{bat(q)}', True)); sort(lambda q: ('C', f'marche{int(q / 60) % 8}'), 750, None, 163, .13); sort(lambda q: ('T', f'course_nu{int(q / 100) % 4}', True), 1300, None, 166, .15)
    q = t - 1950; ex = 244
    if q >= 0:
        if q < 420: caches.append((('E', f'court{int(q / 82) % 6}'), F.PORTE, 148 + 18 * max(0, q / 420 * 1.6 - .6)))
        elif q < 700: P.append((('E', f'court{int(q / 82) % 6}'), F.PORTE + (ex - F.PORTE) * (q - 420) / 280, 166))
        elif t < T1 - 500: P.append((('E', f'avance{bat(t, 640)}', True), ex, 166))
        elif t < T1 + 2300: P.append((('E', f'touche{bat(t, 640)}', True), ex - 6, 166))
        else: P.append((('E', f'vides{bat(t, 640)}', t < T1 + 3200), ex, 166))
    fa = lambda v: {'L': lambda n, x, y, d=False: Li(n, x, y, d), 'C': lambda n, x, y, d=False: Cl(n, x, y, d), 'T': lambda n, x, y, d=False: To(n, x, y, None, d), 'E': lambda n, x, y, d=False: El(n, x, y, None, d)}[v[0][0]](v[0][1], v[1], v[2], *v[0][2:])
    cg = t > T1 + 1900 and (t % 1067) < 200; g = lisse((t - T1 + 300) / 500) * (1 - lisse((t - T1 - 2000) / 500))
    def dessous(a):
        b = a.copy(); _porte(a, ouv, ds)
        if cg: a[104 + Y0 - 20:146 + Y0, F.PORTE - 20 + X0:F.PORTE + 20 + X0] = np.roll(a[104 + Y0 - 20:146 + Y0, F.PORTE - 20 + X0:F.PORTE + 20 + X0], 1, 1)
        for v in caches:                                       # dans l'embrasure : on ne voit que ce que l'arc laisse passer
            im, ax, ay, x, y, o = fa(v); z = np.zeros((H, L, 3)); m = C.poser(z, im, round(x) + X0 - ax, round(y) + Y0 - ay); m &= (np.where(SY < 104, np.hypot(SX - F.PORTE, SY - 104), np.abs(SX - F.PORTE)) < 21) | (SY > 146); a[m] = (z * np.array((.80, .62, .56)))[m]
        if g > 0:
            halo(a, F.PORTE, 126, 52, 50, (34, 92, 36), g)
            for x, y0 in ((F.PORTE - 14, 110), (F.PORTE - 5, 106), (F.PORTE + 6, 112), (F.PORTE + 14, 108)):      # des veines vertes descendent dans le bois
                for j in range(int(36 * g)): px(a, x + round(1.6 * math.sin(j * .45 + x)), y0 + j, VERT[3 if (j + int(t / 80)) % 5 else 4])
        if ds:                                                 # le seuil se fend
            for s in (-1, 1):
                x, y = F.PORTE + s * 16, 147
                for j in range(ds): px(a, x, y, (34, 24, 26)); x += s * (j % 3 > 0); y += (j % 2)
    def dessus(a):
        q = t - T1
        if 0 < q < 2300:
            for i in range(7): z = (q - i * 260); C.poussiere(a, F.PORTE - 24 + 8 * i + X0, 148 + Y0, z, (-1, 1)[i % 2], .8, 560, 60 + i)
        if cg:
            for i in range(6): px(a, F.PORTE - 16 + 6 * i, 100 + (t % 1067) * .12 + i % 3 * 3, (150, 120, 92))
    return scene('porte', t, [fa(v) for v in P], dessous, dessus, secousse=(1 if int(t / 66) % 2 else -1) * (1 if T1 < t < T1 + 1700 else 0))


S = {'borne': (borne, 4267, 0), 'drapeau': (drapeau, 4600, 333), 'pied': (pied, 6000, 1733), 'parle': (parle, 4267, 0), 'lampe': (lampe, 6400, 2133), 'arc': (arc, 5400, 3267), 'carte': (carte, 4267, 0), 'dispute': (dispute, 4267, 0), 'appel': (appel, 4267, 0), 'carte-tobie': (carte_tobie, 4267, 0), 'soin': (soin, 6400, 2133),
     'cloche': (cloche, 4800, 533), 'gueri': (gueri, 7600, 3333), 'carnet-droit': (carnet, 5700, 1433, dict(droit=True)), 'carnet-cherche': (carnet, 8100, 3833, dict(droit=False)), 'libere': (libere, 9000, 4733), 'gland': (gland, 6700, 2433), 'betes': (betes, 8200, 6067), 'fuite': (fuite, 6000, 5933), 'sortie': (sortie, 11800, 7533)}
def une(v): n, i = v; k = S[n][3] if len(S[n]) > 3 else {}; return S[n][0](i * PAS, **k)
def rendre(v):
    n, out = v; N = round(S[n][1] / PAS); im = [une((n, i)) for i in range(N)]; p = np.concatenate([i[::2, ::2] for i in im[::6]]); p = Image.fromarray(p).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0)
    c = Image.new('RGB', (L * 16, HV * math.ceil(N / 16))); [c.paste(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB'), (k % 16 * L, k // 16 * HV)) for k, i in enumerate(im)]; c.save(os.path.join(out, n + '.webp'), lossless=True, method=4, quality=90); return n, N, round(S[n][2] / PAS)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'voir':
        l = [a.split('@') for a in sys.argv[3:]]; c = Image.new('RGB', (L * 2, HV * -(-len(l) // 2)))
        for i, (n, t) in enumerate(l): c.paste(Image.fromarray(S[n][0](float(t), **(S[n][3] if len(S[n]) > 3 else {}))), (i % 2 * L, i // 2 * HV))
        c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(os.path.join(out, 'voir.png')); sys.exit()
    f = os.path.join(out, 'liste.json'); J = json.load(open(f)) if os.path.exists(f) else {}
    with Pool(4) as p:
        for n, N, b in p.imap_unordered(rendre, [(n, out) for n in sys.argv[2:] or list(S)]): J[n] = dict(images=N, boucle=[b, N - 1]); print(n, N, flush=True)
    json.dump(J, open(f, 'w'), indent=1)
