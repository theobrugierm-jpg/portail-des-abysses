"""L'aube sur la rive (chapitre 2, scène 6) : les cavaliers, Samson au loin, puis les trois adieux de Tobie.
Décor de rive.py, personnages de ../fort/monde.py. 560 x 308, 15 images par seconde, 16 colonnes, une boucle à la fin de chaque moment.
Usage : python3 aube.py DOSSIER [nom ...]   |   python3 aube.py DOSSIER voir nom@ms ..."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'fort')]
import math, random
import numpy as np
from PIL import Image
import scenes as F, rive as R
from scenes import El, Li, To, Cl, lisse, bat, clin, hx, C, T, M, AC, Q, W, L, H, X0, Y0, SX, SY, _p, _im, V
px = lambda a, x, y, c: C._pt(a, x + X0, y + Y0, c)

# ---------- poses ----------
_nu = dict(pieds=((41, 0, 0), (28, 0, 0)), arme=False, vent=(101, 26, 0, 1.5), pan=1); _nu1 = dict(_nu, bassin=(0, 1), vent=(103, 26, 1.4, 1.5))
T.POSES.update({
    'poignee0': dict(_nu, garde=(38, 34), libre=(24, 37)), 'poignee1': dict(_nu1, garde=(38, 33), libre=(24, 37)), 'poignee_bas0': dict(_nu, garde=(38, 34), libre=(24, 37), tete=(1, 2), penche=1), 'poignee_bas1': dict(_nu1, garde=(38, 33), libre=(24, 37), tete=(1, 2), penche=1),
    'arrache0': dict(_nu, garde=(46, 27), libre=(42, 30), mains=(('paume', -40), ('paume', -40)), tete=(1, 1), penche=1), 'arrache1': dict(_nu, garde=(52, 19), libre=(42, 30), mains=(('paume', -60), ('paume', -40)), tete=(1, 0), penche=1),
    'noue0': dict(_nu, garde=(53, 9), libre=(50, 12), mains=(('paume', -80), ('paume', -80)), tete=(0, -1), penche=1), 'noue1': dict(_nu, garde=(50, 10), libre=(53, 11), mains=(('paume', -80), ('paume', -80)), tete=(0, -1), penche=1),
    'tend_livre0': dict(_nu, garde=(54, 28), libre=(25, 37), penche=1, mains=(('paume', -20), None)), 'tend_livre1': dict(_nu1, garde=(54, 27), libre=(25, 37), penche=1, mains=(('paume', -20), None)),
    **{f'pas_nu{k}': dict(arme=False, garde=((38, 38), (42, 37), (45, 35), (42, 37))[k], libre=((30, 36), (26, 37), (23, 37), (26, 37))[k], pan=1, bassin=(0, (1, 0, 1, 0)[k]), pieds=[((44, 0, -10), (22, 0, 25)), ((37, 0, 0), (29, 4, 25)), ((24, 0, 25), (43, 0, -10)), ((31, 4, 25), (36, 0, 0))][k], vent=(110 + 3 * (k % 2), 26, k * 1.4, 2)) for k in range(4)}})
for k in ('tend_livre0', 'tend_livre1'): T.POSES[k].pop('mains')
M.POSES.update({'recoit0': dict(bassin=(0, 0), penche=1, pieds=((42, 0, 0), (29, 0, 0)), bout=(47, 36), libre=(55, 28), angle=0, cheveux=(118, 20, 0)), 'recoit1': dict(bassin=(0, 1), penche=1, pieds=((42, 0, 0), (29, 0, 0)), bout=(47, 35), libre=(55, 27), angle=0, cheveux=(115, 20, .8)),
    'serre_livre0': dict(pieds=((42, 0, 0), (29, 0, 0)), bout=(44, 36), libre=(48, 33), angle=0, cheveux=(118, 20, 0)), 'serre_livre1': dict(bassin=(0, 1), pieds=((42, 0, 0), (29, 0, 0)), bout=(44, 36), libre=(48, 33), angle=0, cheveux=(115, 20, .8)),
    'serre_livre2': dict(pieds=((42, 0, 0), (29, 0, 0)), bout=(44, 36), libre=(48, 33), angle=0, tete=(1, 1), cheveux=(118, 20, 0))})
Q.SANS |= {'recoit0', 'recoit1', 'serre_livre0', 'serre_livre1', 'serre_livre2'}; Q.B.NUES |= Q.SANS
def avec_livre(nom, expr=None):
    """Elodie, le livre de Tobie contre elle, le fil rouge qui dépasse."""
    im = Image.fromarray(Q.elodie(nom, expr)).copy(); q = M.POSES[nom]; by, bx = M.OY + q.get('bassin', (0, 0))[1], M.OX + q.get('bassin', (0, 0))[0]; Q.livre(im, q['libre'][0] + bx - 1, q['libre'][1] + by - 2, 0, True); p = im.load(); x, y = q['libre'][0] + bx, q['libre'][1] + by
    for i, j, c in ((-1, 0, 'f2c49c'), (0, 0, 'e0a478'), (1, 0, 'c48058'), (-1, 1, 'c48058'), (0, 1, '8c4c38')): p[x + i, y + j] = hx(c) + (255,)
    return np.array(im)
def ElL(nom, x, y, expr=None, dos=False): return _p(_im(('el', nom, expr), lambda: avec_livre(nom, expr)), V.AE, M.SOL, x, y, 14, dos)
def fermer(nom, exprs): return nom

# ---------- lumière et décor ----------
def eclaire(i, dos, droite=True):
    """Le petit jour : corps froids, un liseré chaud du côté du soleil."""
    i = i.astype(float); o = i[..., 3] > 0; b = o & ~np.roll(o, -1 if droite else 1, 1); b[-14:] = False; h = o & ~np.roll(o, 1, 0); i[..., :3] = i[..., :3] * (.80, .70, .86) + (12, 6, 20)
    i[b, :3] = i[b, :3] * .45 + np.array((252, 178, 128)) * .55; i[h & ~b, :3] = i[h & ~b, :3] * .75 + np.array((236, 150, 140)) * .25; return np.uint8(np.clip(i, 0, 255))
BRANCHE = ((-74, 112, 4.6), (-52, 114, 3.6), (-30, 121, 2.8), (-8, 121, 2.2), (12, 126, 1.6), (22, 124, 1.0)); RAM = (((-30, 121, 1.6), (-20, 112, 1.2), (-12, 108, .8)), ((-6, 121, 1.4), (4, 114, 1.)), ((8, 125, 1.2), (14, 132, .8)))
NOEUD = (13, 127)
def branche(a, t, noue=0.):
    """La branche basse du grand saule, avec quelques feuilles ; noue de 0 à 1 : le fil rouge de Tobie."""
    if 'br' not in R._s:
        b = np.zeros((H, L, 3)); o = np.zeros((H, L), bool)
        for q in (BRANCHE, *RAM): R.A._bois(b, o, q, R.BOIS, 3)
        R._s['br'] = b, o
    b, o = R._s['br']; a[o] = b[o]; h = o & ~np.roll(o, 1, 0); a[h] = a[h] * .55 + np.array((214, 130, 120)) * .45; w = 2 * math.pi * t / 2133
    for i, (x, y, l) in enumerate(((-44, 117, 9), (-34, 120, 12), (-24, 121, 8), (-16, 121, 11), (-12, 109, 7), (4, 115, 8), (2, 123, 9), (20, 125, 7), (14, 132, 5))):
        for j in range(l):
            u = j / l; X = x + 1.6 * u * u * math.sin(w + i); c = R.SAULE[min(4, 1 + (i + j) % 3)]; px(a, X, y + j, c)
            if j % 2: px(a, X + (1 if j % 4 == 1 else -1), y + j, R.SAULE[min(4, 2 + (i + j) % 2)])
    if noue > 0:
        x, y = NOEUD; R1, R2, R3 = (232, 44, 52), (164, 20, 40), (255, 128, 112)
        for i, j, c in ((-1, -2, R2), (0, -2, R1), (1, -2, R3), (-1, -1, R1), (0, -1, R3), (1, -1, R1), (-1, 0, R2), (0, 0, R1), (1, 0, R2), (-2, -1, R1), (2, -1, R1), (-3, -2, R1), (3, -2, R1), (-3, -3, R2), (3, -3, R3), (-2, -3, R1), (2, -3, R1)): px(a, x + i, y + j, c)
        for s, l in ((0, 17), (2, 13)):
            for j in range(round(l * noue)):
                u = j / l; X = x + s - 1 + (7 * u + 2.6 * math.sin(4 * u - w * 2 + s)) * u; Y = y + 1 + j - 3 * u * u * (1 + math.sin(w + s)); px(a, X, Y, R1 if j % 5 else R3); px(a, X + 1, Y, R2)
def gardes(a):
    """Deux sentinelles sur la muraille, qui ne répondent pas."""
    for x, y in ((43, 61), (86, 61), (97, 61)):
        for j, l in enumerate(('.kk.', 'kkkk', '.kk.', 'kkkk', 'kkkk', 'kkkk', '.kk.', '.kk.')):
            for i, c in enumerate(l):
                if c == 'k': a[y - 8 + j + Y0 - 3, x + i + X0] = R.NOIR[0]
        for j in range(15): a[y - 15 + j + Y0 - 1, x + 5 + X0] = R.NOIR[0]
        a[y - 11 + Y0, x + X0 + 1:x + X0 + 3] = (168, 108, 128)
_D = {}
def fond(t, cav=None, voix=0.):
    n = int(t / 133.34) % 16; k = n if cav is None else None
    def avant(a):
        gardes(a)
        if voix > 0:                                         # la voix qui porte : trois arcs partent de Samson vers le fort
            for i in range(3):
                r = 8 + i * 7 + 5 * ((t / 420) % 1); d = np.hypot(SX - 226, SY - 38); g = np.arctan2(SY - 38, SX - 226); m = (np.abs(d - r) < .7) & (np.abs(np.abs(g) - math.pi) < .62); a[m] = a[m] * .35 + np.array((255, 236, 196)) * .65
    if k is not None and voix == 0:
        if k not in _D: _D[k] = R.rive(n, avant=avant).astype(np.uint8)
        return _D[k].astype(float)
    return R.rive(n, cav, avant).astype(float)
def scene(t, persos, noue=0., cav=None, voix=0., dessus=None):
    a = fond(t, cav, voix); persos = sorted([p for p in persos if p], key=lambda p: p[4]); branche(a, t, noue)
    for im, ax, ay, x, y, o in persos: C.ombre(a, round(x) + X0, round(y) + Y0, o)
    for im, ax, ay, x, y, o in persos: C.poser(a, eclaire(im, False), round(x) + X0 - ax, round(y) + Y0 - ay)
    if dessus: dessus(a)
    return np.uint8(np.clip(a, 0, 255))

# ---------- les moments ----------
def caches(t, tobie=None, el=None): return [Cl(f'calme{bat(t, 533)}', -8, 170), Li(f'guette{bat(t, 533)}', 34, 176), el or El(f'guette{bat(t, 640)}', 78, 180, clin(t % 4267, 1400)), tobie or To(f'poignee{bat(t, 710)}', 122, 171, clin(t % 4267, 2600), True)]
def cavaliers(t):
    """Ils viennent de la route du sud, au pas. Samson s'arrête devant le soleil."""
    T1 = 7000; l = []
    for i, (x, y, g, q, e) in enumerate(R.CAVALIERS):
        fin = T1 - 260 * (3 - i) * .6 if q != 'samson' else T1 - 700; r = max(0, fin - t); v = .026 if r > 500 else .026 * (r / 500); d = .026 * max(0, r - 250) if r > 500 else .026 * r * r / 1000
        l.append((x + d, y, g, q, e) + ((-(d / (30 * e)) + g,) if r > 60 else ()))
    return scene(t, caches(t), cav=l)
def frere(t): return scene(t, caches(t), voix=1. if 500 < t < 3300 else 0.)
def yeux(t):
    """Tobie ferme les yeux et baisse la tête ; Elodie se tourne vers lui."""
    f = 700 < t; tb = To(f'poignee_bas{bat(t, 710)}' if f else f'poignee{bat(t, 710)}', 122, 171, 'clos' if f else None, True); return scene(t, caches(t, tb))
def debouts(t, tobie, el=None, li=None, cl=None): return [cl or Cl(f'calme{bat(t, 533)}', -16, 168), li or Li(f'pose{bat(t)}', 74, 178), el or El(f'vides{bat(t, 640)}', 106, 170, clin(t % 4267, 1400)), tobie]
def adieu(t):
    """Il lâche la poignée de son épée."""
    n = f'poignee{bat(t, 710)}' if t < 900 else f'nu{bat(t, 710)}'; return scene(t, debouts(t, To(n, 150, 170, 'clos' if 700 < t < 900 else clin(t, 3300))))
def remonte(t, livre=False):
    """Il s'en va le long de la rive, vers le gué et le fort, sans se retourner... sauf une fois."""
    E = ElL if livre else El; e = E(f"{'serre_livre' if livre else 'vides'}{bat(t, 640)}", 106, 170, clin(t % 4267, 1400)); P = lambda x, y, k: To(f'pas_nu{k % 4}', x, y, None, True)
    if t < 400: tb = To(f'nu{bat(t, 710)}', 150, 170, None, livre is False and False)
    elif t < 3400: x = 150 + .040 * (t - 400); tb = P(x, 170 + .010 * (t - 400) * .6, int(t / 150))
    elif t < 4700: tb = To(f'nu{bat(t, 710)}', 270, 188, clin(t, 4100))                                        # il se retourne
    else: x = 270 + .046 * (t - 4700); tb = P(x, 188 + .004 * (t - 4700), int(t / 150)) if x < 480 else None
    return scene(t, debouts(t, tb, e))
def noue(t):
    """Il arrache le fil rouge de son livre et le noue à la branche basse."""
    f = 0.; X = 36
    if t < 1300: x = 92 - .043 * t; tb = To(f'pas_nu{int(t / 150) % 4}', max(X, x), 171)
    elif t < 1900: tb = To('arrache0', X, 171, None, False, 'livre')
    elif t < 2500: tb = To('arrache1', X, 171, None, False, 'livre')
    elif t < 4300: tb = To(f'noue{int(t / 260) % 2}', X, 171, clin(t, 3300)); f = lisse((t - 3300) / 700)
    else: tb = To(f'nu{bat(t, 710)}', X + 4, 171, clin(t, 5600)); f = 1.
    def fil(a):                                              # le fil dans sa main, entre le livre et la branche
        g = (0, 0)
        if 1900 <= t < 2500: g = X - 22, 135; l = 9
        elif 2500 <= t < 3300: g = X - 21, 125; l = 15
        else: return
        for j in range(l): u = j / l; px(a, g[0] + 2.2 * math.sin(3 * u + t / 130) * u, g[1] + j, (232, 44, 52)); px(a, g[0] + 1 + 2.2 * math.sin(3 * u + t / 130) * u, g[1] + j, (164, 20, 40))
    return scene(t, [Cl(f'calme{bat(t, 533)}', -34, 176), Li(f'pose{bat(t)}', 82, 180, True), El(f'vides{bat(t, 640)}', 112, 172, clin(t % 4267, 1400), True), tb], f, dessus=fil)
def livre(t):
    """Il tend son livre ; elle le prend, le serre contre elle."""
    if t < 700: tb, e = To(f'nu{bat(t, 710)}', 142, 170), El(f'vides{bat(t, 640)}', 106, 170)
    elif t < 1900: tb, e = To(f'tend_livre{bat(t, 710)}', 142, 170, None, False, 'ferme'), El(f'vides{bat(t, 640)}' if t < 1300 else f'recoit{bat(t, 640)}', 106, 170, clin(t, 1100))
    elif t < 2300: tb, e = To(f'tend_livre{bat(t, 710)}', 142, 170), ElL('recoit0', 106, 170)
    else: tb = To(f'nu{bat(t, 710)}', 142, 170, clin(t, 4700)); e = ElL('serre_livre2' if t < 3300 else f'serre_livre{bat(t, 640)}', 106, 170, clin(t, 3200, 5400))
    return scene(t, debouts(t, tb, e))
S = {'cavaliers': (cavaliers, 9133, 7000), 'frere': (frere, 5600, 3467), 'yeux': (yeux, 3600, 1467), 'adieu': (adieu, 5267, 1000), 'remonte': (remonte, 12000, 9867), 'noue': (noue, 7467, 5333), 'livre': (livre, 6600, 4467), 'remonte-livre': (lambda t: remonte(t, True), 12000, 9867)}
def lancer(S_):
    """Rendu commun aux scènes de l'aube et de la crête (réutilise ../fort/scenes.py)."""
    import json
    from multiprocessing import Pool
    F.S.clear(); F.S.update(S_); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'voir':
        l = [a.split('@') for a in sys.argv[3:]]; c = Image.new('RGB', (L * 2, 220 * -(-len(l) // 2)))
        for i, (n, t) in enumerate(l): c.paste(Image.fromarray(S_[n][0](float(t))).crop((0, 0, L, 220)), (i % 2 * L, i // 2 * 220))
        c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(os.path.join(out, 'voir.png')); return
    f = os.path.join(out, 'liste.json'); J = json.load(open(f)) if os.path.exists(f) else {}
    with Pool(4) as p:
        for n, N, b in p.imap_unordered(F.rendre, [(n, out) for n in sys.argv[2:] or list(S_)]): J[n] = dict(images=N, boucle=[b, N - 1]); print(n, N, flush=True)
    json.dump(J, open(f, 'w'), indent=1)
if __name__ == '__main__': lancer(S)
