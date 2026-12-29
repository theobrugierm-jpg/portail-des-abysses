"""Ceux qui peuplent le fort (chapitre 2, scène 5) : soldats d'Ardance, renard, biches et chouette hors des cages, attitudes des héros au chevet de Perrin.
Les soldats ont le corps articulé de Tobie (même école, même uniforme) avec casque, col de mailles, cape brune et lance ; les bêtes reprennent le loup et le cerf articulés, réduits.
Usage : python3 monde.py planche.png"""
import math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(ICI, '..', d)) for d in ('cerf', 'loup', 'clem', 'perrin', 'sporien', 'combat', 'duel')]
import assis as Q
import cerf as CE, loup_profil as LO, sporien as SP
AC, K, T, M = Q.AC, Q.K, Q.T, Q.M
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

# ---------- soldats ----------
CASQUE = """
.....rrr.......
...rrRRRr......
..rRRkkkkkk....
..rRk4554333k..
.rRk455433332k.
.rrk454333322k.
.rk34333332221k
.rk33333322221k
..k22222222111k
..k5444444433k.
..k332k........
..k332k........
...k221k.......
....k221k......
"""
AC_ = {'k': '181622', '1': '34384e', '2': '535a74', '3': '7c86a2', '4': 'b0bccf', '5': 'e8f0f6', 'r': '6c1828', 'R': 'c23a34'}
T.POSES.update({
    's_garde0': dict(pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(46, 32), libre=(26, 37), vent=(100, 24, 0, 1), pan=1), 's_garde1': dict(bassin=(0, 1), pieds=((41, 0, 0), (28, 0, 0)), arme=False, garde=(46, 31), libre=(26, 37), vent=(102, 24, 1.4, 1), pan=1),
    's_pointe0': dict(bassin=(1, 3), penche=3, pieds=((47, 0, 0), (20, 0, 0)), arme=False, garde=(50, 33), libre=(34, 36), vent=(118, 24, 0, 1.5), pan=1), 's_pointe1': dict(bassin=(1, 4), penche=3, pieds=((47, 0, 0), (20, 0, 0)), arme=False, garde=(50, 32), libre=(34, 35), vent=(116, 24, 1.4, 1.5), pan=1),
    **{f's_court{k}': dict(bassin=(1, (2, 0, 2, 0)[k]), penche=5, pieds=[((49, 4, -20), (15, 3, 50)), ((36, 0, 0), (26, 8, 60)), ((15, 3, 50), (49, 4, -20)), ((26, 8, 60), (36, 0, 0))][k], arme=False, garde=(49, 33), libre=(33, 35), vent=(150, 26, k * 1.5, 2.5), pan=-2) for k in range(4)}})
_S = {}
def soldat(nom, lanterne=False):
    """Tourné vers la droite. Lance droite au repos, couchée en avant pour courir ou menacer."""
    if (nom, lanterne) in _S: return _S[nom, lanterne]
    q = T.POSES[nom]; im = T.pose(**q); a = np.array(im); r, g, b = (a[..., i].astype(int) for i in range(3)); chev = (a[..., 3] > 0) & (r > g + 60) & (g > b + 12) & (r > 120) & (g < 170); H = a.shape[0]
    bx, by = T.OX + q.get('bassin', (0, 0))[0], T.OY + q.get('bassin', (0, 0))[1]; pe = q.get('penche', 0); hx0 = bx + round(pe * 24 / 15) + 25; yy, xx = np.mgrid[:H, :a.shape[1]]
    tete = (yy < by + 15) & (abs(xx - hx0 - 5) < 14); ys, xs = np.nonzero(tete & (a[..., 3] > 0)); haut = ys.min(); droite = np.nonzero((tete & chev)[haut:haut + 9].any(0))[0].min() + 14
    a[tete & chev & (yy < haut + 11)] = 0
    for j, l in enumerate(CASQUE.strip('\n').split('\n')):
        for i, c in enumerate(l):
            if c != '.': a[haut + 1 + j, droite - 13 + i] = hx(AC_[c])
    cape = (a[..., 3] > 0) & (r > 90) & (g < 45) & (b < 70) & (xx < bx + 27) & ~tete; a[cape, :3] = np.uint8(a[cape, :3] * (.46, 1.05, .9) + (18, 14, 14))                     # cape brune : l'écarlate est aux officiers et aux cadets
    f = Image.new('RGBA', im.size); p = f.load(); gx, gy = q['garde'][0] + bx, q['garde'][1] + by; an = math.radians(-90 if 'garde' in nom else -8); ux, uy = math.cos(an), math.sin(an); d, l = (-22, 34) if 'garde' in nom else (-26, 30)
    def pt(x, y, c):
        x, y = round(x), round(y)
        if 0 <= x < f.width and 0 <= y < f.height: p[x, y] = hx(c)
    if not lanterne:
        for i in np.arange(d, l, .5): pt(gx + ux * i - uy, gy + uy * i + ux, '2c1c18'); pt(gx + ux * i, gy + uy * i, '9c6c48' if int(i) % 7 else 'c89464')
        for i in np.arange(0, 11, .5):
            w = 2.6 * min(1, i / 2.5) * (1 - max(0, i - 3) / 8.5)
            for j in np.arange(-w - .6, w + .7, .5): pt(gx + ux * (l + i) - uy * j, gy + uy * (l + i) + ux * j, '181622' if abs(j) > w else 'e8f0f6' if j < 0 else '8f9dbb')
        for j in (-2, -1, 0, 1, 2): pt(gx + ux * (l - 1) - uy * j, gy + uy * (l - 1) + ux * j, 'c23a34')
    else:
        for j, lg in enumerate(('..kk..', '.k..k.', '.kookk', 'kyWWyk', 'kyWWyk', 'kyWWyk', '.koook')):
            for i, c in enumerate(lg):
                if c != '.': pt(gx - 1 + i, gy + 2 + j, {'k': '181622', 'o': 'a87c38', 'y': 'f8a838', 'W': 'fff4c8'}[c])
    o = Image.fromarray(a); o.alpha_composite(f); p = o.load()
    for (x, y), c in T.MAINS.items():
        if 0 <= x < o.width and 0 <= y < o.height: p[x, y] = c
    _S[nom, lanterne] = np.array(o); return _S[nom, lanterne]
ANCRE_S = (T.CENTRE, T.SOL)

# ---------- bêtes ----------
def reduire(a, k):
    """Réduit sans flou en gardant les contours sombres : le pixel le plus fréquent de chaque case, ou le plus sombre s'il fait le bord."""
    h, l = int(a.shape[0] * k), int(a.shape[1] * k); s = np.zeros((h, l, 4), np.uint8)
    for y in range(h):
        for x in range(l):
            z = a[int(y / k):max(int(y / k) + 1, int((y + 1) / k)), int(x / k):max(int(x / k) + 1, int((x + 1) / k))].reshape(-1, 4); v = z[z[:, 3] > 0]
            if len(v) * 2 >= len(z): m = v[:, :3].astype(int).sum(1); s[y, x] = v[np.argsort(m)[len(m) // 2]]
    return s
def teindre(a, r):
    """Rampe de couleurs d'après la clarté."""
    a = a.copy(); v = a[..., 3] > 0; l = a[v][:, :3] @ np.array((.3, .59, .11)); t = np.array([hx(c)[:3] for c in r.split()]); a[v, :3] = t[np.clip((l / 215 * len(t)).astype(int), 0, len(t) - 1)]; return a
_B = {}
def renard(k):
    """Course du renard, tourné vers la gauche (4 images) : le loup articulé, plus petit et roux, ventre et bout de queue clairs."""
    k %= 4
    if ('r', k) not in _B:
        r = LO.pose(**{**LO.POSES[f'course{k}'], 'gueule': .02}); a = np.array(r[0] if isinstance(r, tuple) else r); a = teindre(reduire(a, .27), '1e0e12 54201a 8c3818 c25a20 e88434 f8b468 fce4bc'); v = a[..., 3] > 0; xs = np.nonzero(v.any(0))[0]; q = (np.arange(a.shape[1]) > xs[-1] - 4)[None] & v; a[q, :3] = np.where((a[q, :3].sum(1) > 200)[:, None], (252, 240, 220), a[q, :3]); _B['r', k] = a
    return _B['r', k]
def biche(k):
    """Course de la biche, tournée vers la gauche (4 images) : le cerf articulé, sans bois."""
    k %= 4
    if ('b', k) not in _B: b = CE.bois; CE.bois = lambda *z: None; r = CE.pose(**{**CE.POSES[f'charge{k}'], 'mal': 0., 'tete_': (-26, 30), 'ang': 14}); CE.bois = b; _B['b', k] = teindre(reduire(np.array(r[0]), .43), '22141a 4c2a1c 7c4a2c a86c3c cc9054 e4b880 f8e4c0')
    return _B['b', k]
CHOU = ("""
..k.........k..
.k1k.......k1k.
.k12k.kkk.k21k.
k1232k343k2321k
k12322wnw22321k
.k1232ww w2321k
..k122323221k..
...kk13231kk...
.....k323k.....
......k1k......
""", """
......k.k......
.....k343k.....
kkkkkkwnwkkkkkk
k1232233322321k
.k12323232321k.
..kk1232321kk..
....k1323k.....
......k2k......
""", """
......k.k......
.....k343k.....
....k1wnw1k....
...k123332 1k..
..k1232323 21k.
.k123k232k321k.
.k12k.k2k.k21k.
.k1k...k...k1k.
..k.........k..
""")
def chouette(k):
    k = (0, 1, 2, 1)[k % 4]
    if ('h', k) not in _B:
        l = CHOU[k].strip('\n').split('\n'); a = np.zeros((14, 16, 4), np.uint8)
        for j, g in enumerate(l):
            for i, c in enumerate(g):
                if c not in '. ': a[j, i] = hx({'k': '2a1a1c', '1': '5c4034', '2': '8c6448', '3': 'b88c60', '4': 'e0b880', 'w': 'f4e8d0', 'n': '1c1014'}[c])
        _B['h', k] = a
    return _B['h', k]
def pied(a): ys, xs = np.nonzero(a[..., 3]); return int((xs.min() + xs.max()) / 2), int(ys.max())

# ---------- les héros au fort ----------
_p = [(50, 4, -20), (43, 0, 0), (33, 0, 10), (20, 2, 45), (17, 8, 70), (36, 9, 20)]
M.POSES.update({**{f'court{k}': dict(bassin=(0, (1, 2, -1)[k % 3]), penche=5, pieds=(_p[k], _p[(k + 3) % 6]), bout=(40, 38), angle=-25, glisse=9, cheveux=(165, 24, k)) for k in range(6)},
    **{f'courtnu{k}': dict(bassin=(0, (1, 2, -1)[k % 3]), penche=5, pieds=(_p[k], _p[(k + 3) % 6]), bout=(45 if k < 3 else 34, 36), libre=(28 if k < 3 else 46, 36), angle=0, cheveux=(165, 24, k)) for k in range(6)},
    'impose0': dict(bassin=(1, 3), penche=5, tete=(1, 1), pieds=((46, 0, 0), (24, 0, 0)), bout=(54, 33), libre=(56, 31), angle=0, cheveux=(124, 20, 0)), 'impose1': dict(bassin=(1, 4), penche=5, tete=(1, 1), pieds=((46, 0, 0), (24, 0, 0)), bout=(54, 33), libre=(56, 31), angle=0, cheveux=(120, 20, .9)),
    'touche0': dict(bassin=(1, 1), penche=3, pieds=((46, 0, 0), (25, 0, 0)), bout=(41, 38), libre=(56, 25), angle=0, cheveux=(118, 20, 0)), 'touche1': dict(bassin=(1, 2), penche=3, pieds=((46, 0, 0), (25, 0, 0)), bout=(41, 38), libre=(56, 25), angle=0, cheveux=(115, 20, .8)),
    'montre0': dict(pieds=((42, 0, 0), (29, 0, 0)), bout=(41, 38), libre=(53, 19), angle=0, cheveux=(118, 20, 0)), 'montre1': dict(bassin=(0, 1), pieds=((42, 0, 0), (29, 0, 0)), bout=(41, 38), libre=(53, 18), angle=0, cheveux=(115, 20, .8)),
    'fouille0': dict(bassin=(1, 7), penche=6, tete=(1, 1), pieds=((46, 0, 0), (24, 0, 10)), bout=(52, 33), libre=(54, 35), angle=0, cheveux=(124, 18, 0)), 'fouille1': dict(bassin=(1, 7), penche=6, tete=(1, 1), pieds=((46, 0, 0), (24, 0, 10)), bout=(48, 33), libre=(50, 35), angle=0, cheveux=(120, 18, .8)),
    'paume0': dict(bassin=(0, 15), penche=6, tete=(1, 1), pieds=((47, 0, 0), (18, 0, 50)), bout=(46, 42), libre=(56, 44), angle=0, cheveux=(118, 20, 0)), 'paume1': dict(bassin=(0, 16), penche=6, tete=(1, 1), pieds=((47, 0, 0), (18, 0, 50)), bout=(46, 42), libre=(56, 43), angle=0, cheveux=(115, 20, .8))})
Q.SANS |= {k for k in M.POSES if k[:3] in ('imp', 'tou', 'mon', 'fou', 'pau') or k.startswith('courtnu')}; Q.B.NUES |= Q.SANS
AC.POSES_L.update({f'borne{k}': dict(bassin=(-1, 12 + k), penche=7, pieds=((46, 0, 0), (18, 0, 50)), arc=(55, 44), tire=(43, 38), nue=True, vent=.1, phase=k * .8) for k in (0, 1)})
T.POSES.update({'recule': dict(bassin=(-1, 2), penche=-2, tete=(0, 1), pieds=((44, 7, 12), (26, 0, 0)), arme=False, garde=(43, 36), libre=(24, 36), vent=(98, 26, 1, 1.5), pan=1), 'baisse_yeux0': dict(T.POSES['nu0'], tete=(1, 2), penche=1), 'baisse_yeux1': dict(T.POSES['nu1'], tete=(1, 2), penche=1),
    'doigt0': dict(T.POSES['nu0'], garde=(52, 20), tete=(0, -1)), 'doigt1': dict(T.POSES['nu1'], garde=(52, 19), tete=(0, -1)), **{f'course_nu{k}': dict(T.POSES[f's_court{k}'], garde=(46 if k < 2 else 32, 33), libre=(30 if k < 2 else 44, 35)) for k in range(4)}})

if __name__ == '__main__':
    l = [soldat('s_garde0'), soldat('s_pointe0'), *[soldat(f's_court{k}') for k in range(4)], soldat('s_garde0', True), *[renard(k) for k in range(4)], *[biche(k) for k in range(4)], *[chouette(k) for k in range(3)],
         *[Q.elodie(n) for n in ('court0', 'court2', 'courtnu3', 'impose0', 'touche0', 'montre0', 'fouille0', 'paume0')], Q.lisa('borne0'), Q.debout('recule', None, True), Q.debout('doigt0', None, True), Q.debout('course_nu0', None, True), np.array(SP.reduit(SP.petit(0)))]
    n = 7; c = Image.new('RGB', (120 * n, 100 * -(-len(l) // n)), (90, 104, 96))
    for k, a in enumerate(l): m = a[..., 3].any(0).nonzero()[0]; b = a[..., 3].any(1).nonzero()[0]; i = Image.fromarray(a[b[0]:b[-1] + 1, m[0]:m[-1] + 1]); c.paste(i, (k % n * 120 + 6, k // n * 100 + 96 - i.height), i)
    c.resize((c.width * 2, c.height * 2), 0).save(sys.argv[1])
