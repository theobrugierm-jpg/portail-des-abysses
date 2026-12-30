"""Chapitre 1, scènes 3 à 6 : toutes les poses d'Elodie et de Lisa (une planche chacune, 12 cases de 96 x 80 par rangée), les objets et les souvenirs encadrés.
elodie-suite-bande : les mêmes poses, le bras pansé (quand le cerf l'a blessée).
Usage : python3 gestes_faille.py [elodie|lisa|objets|souvenirs|decors…] ; `poses` écrit poses.json (nom -> cases), à recopier dans plateforme/aventures/chapitre-1-suite.js."""
import json, math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'cerf'), os.path.join(ICI, '..', 'aventure')]
import gestes_cerf as GC
G, O, A, EC, DEST = GC.G, GC.O, GC.A, GC.G.EC, GC.G.DEST
h1, T, IMG = O.h1, O.T, O.IMG
EP = {k: v for k, v in GC.EPAULE.items() if k != 'nue'}     # la hache sur l'épaule
DEB, ASS = dict(pieds=((44, 0, 0), (28, 0, 0))), dict(bassin=(-3, 14), pieds=((55, 1, -30), (48, 0, -20)))
S = (100, 20, 0), (103, 20, .6)                            # deux temps de respiration, dans la queue de cheval


def souffle(q, **p):
    """Deux images : la même pose, qui respire."""
    b = q.get('bassin', (0, 0)); return [dict(q, cheveux=S[0], **p), dict(q, bassin=(b[0], b[1] + 1), cheveux=S[1], **p)]


H = dict(nue=False, **EP)
ELODIE = {
    'debout': souffle(dict(H, libre=(41, 42))), 'marche': [dict(A.POSES_E[f'marche{k}'], nue=False) for k in range(8)],
    'inquiete': souffle(dict(H, libre=(46, 33), penche=1)), 'baisse': souffle(dict(H, libre=(42, 42), tete=(1, 2), penche=2)), 'grand': [dict(H, libre=(44, 38), penche=-1, expr='grand')],
    'montre': [dict(H, libre=(50, 38)), dict(H, libre=(56, 32), penche=1), dict(H, libre=(56, 31), penche=1, bassin=(0, 1))], 'chut': [dict(H, libre=(49, 30)), dict(H, libre=(49, 30), bassin=(0, 1))],
    'genou': [dict(H, bassin=(0, 6), penche=5, tete=(1, 1), pieds=((47, 0, 0), (22, 0, 35)), libre=(48, 42)), *souffle(dict(H, **GC.GENOU, libre=(55, 45)))],
    'papier': [dict(H, **GC.GENOU, libre=(56, 47)), *souffle(dict(H, tete=(1, 2), penche=2, libre=(49, 35)))],
    'recule': [dict(H, bassin=(-1, 2), penche=-3, pieds=((46, 0, 0), (25, 0, 0)), libre=(44, 36), expr='grand')], 'crie': [dict(H, bassin=(0, 1), penche=4, libre=(51, 36), pieds=((46, 0, 0), (27, 0, 0)), expr='plisse')],
    'yeux': souffle(dict(H, libre=(41, 42), tete=(1, 1)), expr='clos'),
    # sans hache, assise près du feu
    'assise': souffle(dict(ASS, bout=(38, 40), libre=(44, 39), tete=(0, 2))), 'assise-mains': souffle(dict(ASS, bout=(43, 34), libre=(47, 34), tete=(1, 3), penche=2)),
    'assise-rit': [dict(ASS, bout=(38, 40), libre=(44, 39), tete=(0, 1), penche=-2, expr='clos'), dict(ASS, bout=(38, 40), libre=(44, 39), tete=(0, 2), penche=-1, expr='clos', bassin=(-3, 13))],
    'assise-branche': [dict(ASS, bout=(38, 40), libre=(50, 38), tete=(0, 2), penche=2), dict(ASS, bout=(38, 40), libre=(57, 37), tete=(1, 2), penche=5)],
    'assise-dort': souffle(dict(ASS, bout=(38, 41), libre=(43, 41), tete=(1, 4), penche=3), expr='clos'), 'couchee': [dict(pieds=((42, 2, 0), (34, 0, 0)), bout=(26, 40), libre=(45, 42), cheveux=(-75, 25, 1), roule=-88, expr='clos')],
    'sursaut': [dict(ASS, bout=(26, 46), libre=(48, 32), penche=-3, expr='grand'), dict(bassin=(1, 9), penche=4, pieds=((49, 0, 0), (22, 0, 45)), bout=(36, 44), libre=(50, 36), expr='grand')],
    'nue': souffle(dict(DEB, bout=(31, 42), libre=(42, 41))), 'nue-tend': souffle(dict(DEB, bassin=(0, 2), bout=(47, 36), libre=(55, 33), pieds=((47, 0, 0), (25, 0, 0)))),
    'nue-tremble': [dict(DEB, bout=(44, 36), libre=(49, 35), tete=(1, 2), penche=1), dict(DEB, bout=(45, 36), libre=(50, 34), tete=(1, 2), penche=1)],
    'ecarte': [dict(DEB, bassin=(0, 1), bout=(30, 40), libre=(56, 28), penche=2, expr='plisse')],
    'pot': [dict(H, libre=(43, 40)), *souffle(dict(H, libre=(54, 34), penche=1))], 'main-prise': souffle(dict(H, libre=(53, 40))),
}
_g = dict(bassin=(1, 12), penche=4, pieds=((49, 0, 0), (21, 0, 55)), sol=True)
_a = dict(bassin=(-3, 13), pieds=((55, 1, -30), (48, 0, -20)), sol=True)
_n = dict(pieds=((42, 0, 0), (28, 0, 0)))
def vent(q, n=2, f=.14): return [dict(q, vent=f, phase=1.5 * k) for k in range(n)]
ARC = dict(_n, bassin=(0, 1), arc=(47, 42), incl=30, tire=(30, 42), nue=False)
AUTRE = dict(ARC, autre=True, incl=-95, tire=(30, 41))             # l'arc dans la main arrière : l'autre main va vers Elodie
LISA = {
    'debout': [dict(ARC, vent=.3, phase=0), dict(ARC, vent=.3, phase=1.4)], 'marche': None, 'court': None,
    'crie': [dict(ARC, penche=3, tire=(42, 22), vent=.4), dict(ARC, penche=3, tire=(42, 22), vent=.4, phase=1.4)], 'montre': [dict(ARC, tire=(48, 34), vent=.3), dict(ARC, tire=(54, 30), penche=1, vent=.3, phase=1)],
    'nue': vent(dict(_n, arc=(46, 41), tire=(28, 42))), 'nue-parle': vent(dict(_n, arc=(53, 34), tire=(41, 38), penche=1)), 'nue-poings': vent(dict(_n, bassin=(0, 1), arc=(49, 42), tire=(33, 42), penche=4)),
    'genou': [dict(_g, arc=(56, 44), tire=(43, 42), vent=.1), dict(_g, arc=(56, 45), tire=(43, 42), vent=.16, phase=1)], 'cendres': [dict(_g, arc=(57, 48), tire=(43, 42)), dict(_g, arc=(52, 36), tire=(46, 38), penche=2, vent=.12)],
    'arrache': [dict(_n, bassin=(0, 1), penche=3, arc=(54, 27), tire=(51, 30)), dict(_n, bassin=(-1, 2), penche=-3, arc=(50, 31), tire=(46, 34), vent=-.6)], 'couteau': vent(dict(_n, arc=(50, 36), tire=(44, 37), penche=2)),
    'assise': vent(dict(_a, arc=(46, 38), tire=(40, 40))), 'assise-couteau': vent(dict(_a, arc=(49, 35), tire=(44, 37), penche=2), 4), 'assise-serre': vent(dict(_a, arc=(45, 34), tire=(42, 33), penche=4)),
    'assise-rit': [dict(_a, arc=(45, 34), tire=(42, 33), penche=-1, vent=.2), dict(_a, arc=(45, 33), tire=(42, 32), penche=1, vent=.2, phase=1.5)], 'assise-parle': vent(dict(_a, arc=(53, 34), tire=(42, 38), penche=2)), 'assise-epaule': [dict(_a, arc=(47, 37), tire=(40, 39), penche=6, vent=-.4)],
    'couchee': None, 'sursaut': [dict(_a, arc=(52, 38), tire=(27, 45), penche=-3, vent=-.5), dict(bassin=(0, 8), penche=3, pieds=((48, 0, 0), (22, 0, 45)), sol=True, arc=(52, 38), tire=(32, 42), vent=-.4)],
    'tient-tete': vent(dict(_g, arc=(54, 46), tire=(48, 44), penche=6)), 'colere': [dict(_n, bassin=(0, 1), penche=5, arc=(55, 31), tire=(47, 34), vent=.3), dict(_n, bassin=(0, 1), penche=5, arc=(55, 35), tire=(45, 36), vent=.3, phase=1.5)],
    'prend-mains': vent(dict(_g, arc=(55, 38), tire=(51, 40))), 'bras-croises': vent(dict(_n, arc=(41, 36), tire=(46, 35))),
    'arc-main': vent(dict(ARC, incl=10, arc=(49, 38), tire=(46, 33), penche=1)), 'compte': vent(dict(ARC, tire=(45, 31), penche=1, tete=0)), 'larmes': vent(dict(ARC, tire=(43, 24), penche=2)),
    'col': [dict(AUTRE, arc=(54, 30), penche=3, vent=.2), dict(AUTRE, arc=(54, 32), penche=3, vent=.2, phase=1.4)], 'ferme-doigts': vent(dict(AUTRE, arc=(54, 36), penche=2)), 'main-prise': vent(dict(AUTRE, arc=(53, 39))),
    'fleche': [dict(ARC, tire=(48, 25), penche=1, vent=.2), dict(ARC, tire=(57, 27), penche=4, vent=.4)],
    # toujours à la fin : les numéros des cases sont écrits dans chapitre-1-suite.js
    'essuie': [dict(_g, arc=(38, 43), tire=(43, 42), vent=.1), dict(_g, arc=(36, 48), tire=(43, 42), vent=.2, phase=.6)],
}


def elodie(bande=0):
    out = []
    for n, l in ELODIE.items():
        for q in l:
            q = dict(q); e = q.pop('expr', None); q.setdefault('nue', True); im = GC.Ex(e, q.pop('nue'), bande=0 if n == 'couchee' else bande, **q)
            if n == 'couchee': b = im.getbbox(); c = Image.new('RGBA', im.size); c.paste(im, (0, 77 - b[3])); im = c
            if n in ('pot', 'papier') and q['libre'] != (56, 47):       # le petit pot, ou la lettre à moitié brûlée, dans la main avant
                x, y = q['libre'][0] + 16 + q.get('bassin', (0, 0))[0], q['libre'][1] + 15 + q.get('bassin', (0, 0))[1]
                if n == 'pot': GC.pot(im, x, y - 2)
                else: [im.putpixel((x + i, y - 9 + j), (*GC.CC.hx('241c1c' if j == 0 and i % 3 == 0 or i == 8 and j < 4 or j == 9 or i in (-1, 9) else '8c7a64' if j % 3 == 2 and i < 7 else 'ecdcb8'), 255)) for i in range(-1, 10) for j in range(10) if not (j < 3 and i > 9 - 2 * (3 - j))]
            out.append(im)
    return out


def lisa_couchee():
    """Enroulée dans sa cape, de dos : on ne voit que ses cheveux et la laine verte."""
    out = []
    for k in (0, 1):
        a = np.zeros((80, 96, 4), np.uint8); V = np.array([tuple(c[:3]) for c in A.K.VERT][:5], np.uint8); R_ = np.array([GC.CC.hx(c) for c in ('4a281c', '6e3e26', '8a5230', 'b07840')], np.uint8); N_ = GC.CC.CL.D.nd.binary_dilation; GR_, CE_ = (np.array([GC.CC.hx(c) for c in l.split()], np.uint8) for l in ('4e474b 757071 a09b98 cbc6bf', '2e282c 575054 827b7a b0aaa4 b0aaa4'))
        y, x = np.mgrid[0:80, 0:96]; h = np.interp(x, (28, 34, 44, 56, 70, 82, 90), (0, 13, 17, 14, 13, 8, 0)) + k * (np.abs(x - 46) < 14); m = (77 - y <= h) & (77 - y > 0) & (h > 0)
        n = np.clip((77 - y) / 17 + .16 * np.sin(x / 5. + y / 4), 0, .99); a[m] = np.dstack([V[np.clip(1 + n * 3.4, 0, 4).astype(int)], np.full(m.shape, 255, np.uint8)])[m]; o = m & (x > 80 + 3 * ((y // 3) % 2)); a[o] = np.dstack([CE_[np.clip(1 + n * 3.4, 0, 4).astype(int)], np.full(m.shape, 255, np.uint8)])[o]; e = GC.CC.CL.D.nd.binary_dilation(m) & ~m & (y < 78); a[e] = (*tuple(A.K.ENCRE)[:3], 255)
        # la tête, puis les cheveux qui retombent sur l'épaule et dans l'herbe
        c = (np.hypot((x - 24) / 8.5, (y - 69) / 7.6) < 1) | (np.abs(y - np.interp(x, (22, 34, 46, 54), (66, 64, 66, 70))) < np.interp(x, (22, 36, 50, 55), (6, 5.5, 3, .5))) & (x > 21) & (x < 55) | (np.abs(x - 30 + (y - 70) * .4) < 5) & (y > 68) & (y < 77)
        q = np.sin((y - 66) * 1.5 + 2.2 * np.sin(x / 6.) + x * .12) + .9 * (68 - y) / 8; nr = np.clip((q + 1.1) * 1.35, 0, 3).astype(int); a[c] = np.dstack([R_[nr], np.full(c.shape, 255, np.uint8)])[c]; gr = c & ((x > 45 + 2 * (y % 3)) | (np.abs(y - np.interp(x, (22, 34, 46), (64, 62, 65))) < .8) & (x > 20)); a[gr] = np.dstack([GR_[nr], np.full(c.shape, 255, np.uint8)])[gr];      # la mèche et les pointes grises
        e = N_(c) & ~c & (y < 78); a[e] = (*GC.CC.hx('1c0e0c'), 255); f = (np.hypot(x - 36, (y - 61) / .5) < 2.2); a[f] = (*V[3], 255); out.append(Image.fromarray(a))
    return out
def lisa():
    out = []
    for n, l in LISA.items():
        if n == 'marche': out += [G.marche_l(k) for k in range(8)]
        elif n == 'court': out += [GC.lisa(f'court{k}') for k in range(6)]
        elif n == 'couchee': out += lisa_couchee()
        else:
            for q in l: q = dict(q); q.pop('tete', 0); im = G.L_(**q); im = cendre_main(im) if n == 'essuie' or n == 'cendres' and q['arc'][1] < 40 else im; out.append(couteau(im, q, n) if n in ('arrache', 'couteau', 'assise-couteau', 'assise-serre', 'assise-rit') else im)
    return out


def cendre_main(im):
    """La main avant sort des cendres, grise."""
    x, y = G.MAINS_L['main']; g = [GC.CC.hx(c) for c in ('575054', '827b7a', 'b0aaa4', 'e4dfd6')]; p = im.load()
    for i in range(round(x) - 2, round(x) + 3):
        for j in range(round(y) - 2, round(y) + 3):
            c = p[i, j]
            if c[3] and c[0] > 100 and c[0] > c[2] + 20: p[i, j] = (*g[min(3, max(0, (c[0] + c[1]) // 2 - 100) // 34)], 255)
    return im


def couteau(im, q, n):
    """Le couteau de Clem dans la main de Lisa : lame courte, manche de bois."""
    x, y = G.MAINS_L['main']; k = round(q.get('phase', 0) / 1.5); v = {'assise-couteau': ((1, -1), (1, 0), (1, 1), (1, 0))[k]}.get(n, (0, -1) if n in ('assise-serre', 'assise-rit') else (1, -1)); d = math.hypot(*v)
    for i in range(-2, 9):
        X, Y = round(x + v[0] * i / d), round(y + v[1] * i / d)
        for o in (0, 1): u, w = (X, Y + o) if v[0] else (X + o, Y); 0 <= u < 96 and 0 <= w < 80 and im.putpixel((u, w), (*GC.CC.hx(('b88c5c', '6e4a30')[o] if i < 3 else ('f0f6fa', '98a4ac')[o]), 255))
    return im


# ---------- objets ----------
F_ = [h1(c) for c in ('8c2810', 'd85018', 'f89028', 'ffd058', 'fff4b8')]
def feu(k=1., n=8):
    out = []
    for i in range(n):
        t = T(48, 56); [t.ligne(24 + d * 11, 50, 24 - d * 9, 45, h1(c), 3) for d, c in ((-1, '3a2420'), (1, '54342a'))]
        for j, (dx, h, w) in enumerate(((0, 34, 8), (-7, 20, 5), (7, 23, 5), (-3, 27, 6), (4, 29, 6))):
            f = h * k * (1 + .16 * math.sin(i * 2 * math.pi / n * (1 + j % 2) + j * 2)); s_ = 2.6 * math.sin(i * 2 * math.pi / n + j)
            for e, c in enumerate(F_[1:]):
                u = np.clip((49 - t.Y) / max(1, f * (1 - .2 * e)), 0, 1.01); l = w * k * (1 - .23 * e) * np.sqrt(np.clip(1 - u, 0, 1)) * (.7 + .8 * u * (1 - u)); t.peindre((np.abs(t.X - 24 - dx * k * (1 - u) - s_ * u) < l) & (t.Y <= 49) & (u < 1), c)
        for j in range(3): u = (i / n + j / 3) % 1; k > .6 and t.pt(round(24 + 9 * math.sin(j * 2 + u * 3)), round(40 - 36 * u), F_[3 if u < .5 else 1])
        out.append(IMG(t))
    return out
def feu_bas(): return feu(.42)
def fumee(n=8):
    """Un fil de fumée qui ondule et s'élargit en montant."""
    out = []
    for i in range(n):
        t = T(48, 90); u = np.clip((86 - t.Y) / 80, 0, 1); x = 24 + 7 * u * np.sin(u * 8 - i * 2 * math.pi / n) + 2 * u * np.sin(u * 17 - i * 4 * math.pi / n); l = .9 + 3.4 * u
        m = (np.abs(t.X - x) < l) & (t.Y < 86) & (u < 1); t.peindre(m, h1('c0c4c0')); t.peindre(m & (t.X < x), h1('e8e8e0')); t.a[..., 3] = np.where(m, np.clip(170 * (1 - u) ** 1.2, 0, 255), 0); out.append(IMG(t))
    return out
def caillou():
    """Un caillou qui s'enfonce tout seul : 0 posé, 1 à 4 il descend, un cercle vert au sol."""
    out = []
    for i in range(6):
        t = T(40, 24); d = (0, 0, 2, 5, 7, 9)[i]
        if i: q = np.hypot((t.X - 20) / (7 + 2 * i), (t.Y - 17) / (2.4 + .6 * i)); t.peindre((np.abs(q - 1) < .14), h1('6ade50' if i < 5 else '2aa044')); t.peindre(q < .5, h1('241a1c'))
        m = O.ell(t, 20, 13 + d, 7, 5.4) & (t.Y < 18); t.peindre(m, h1('6c7a80')); t.peindre(m & (t.Y < 11 + d), h1('a8b4b4')); t.peindre(m & (t.Y > 14 + d), h1('3c4850')); out.append(IMG(t))
    return out
def couteau_plante():
    t = T(32, 16); t.rect(4, 6, 12, 8, h1('dce8ee')); t.rect(4, 8, 12, 8, h1('8c98a4')); t.rect(13, 4, 14, 10, h1('5c646c')); t.rect(15, 5, 26, 9, h1('946a44')); t.rect(15, 5, 26, 5, h1('dab484')); t.rect(15, 9, 26, 9, h1('5a3a26')); t.rect(19, 5, 22, 6, h1('f0d8a8')); return [IMG(t.contour(h1('14101a')))]
def fleche_plantee():
    """La flèche de Lisa dans le tronc, pointe vers le sud."""
    t = T(40, 16); t.ligne(4, 8, 33, 8, h1('dcb074'), 2); t.ligne(4, 9, 33, 9, h1('6e4a30')); [t.ligne(4 + i * 3, 4 + (i > 3), 8 + i * 3, 7, h1('6cb04c')) or t.ligne(4 + i * 3, 12, 8 + i * 3, 9, h1('34743a')) for i in range(3)]; return [IMG(t.contour(h1('14101a')))]
def brins_pied():
    """L'herbe verte au pied du hêtre devient noire, brin après brin."""
    out = []
    for i in range(8):
        t = T(120, 32); r_ = np.random.default_rng(3); V = O.rampe('16403c 2f7a40 519a42 7dba4a b0d862')
        l = sorted((abs(int(x) - 14) + int(r_.integers(0, 26)), int(x), 22 + int(r_.integers(0, 8)), int(r_.integers(6, 12)), int(r_.integers(-3, 4))) for x in r_.integers(6, 112, 44))
        for k, (_, x, y, h, p) in enumerate(sorted(l, key=lambda q: q[2])): n = l.index((_, x, y, h, p)) < (i * len(l)) // 7; n and t.peindre(O.ell(t, x, y, 4, 1.4), h1('14141e')); O.brin(t, x, y, h, p, O.NOIRE if n else V)
        out.append(IMG(t))
    return out


# ---------- souvenirs et gros plans encadrés ----------
def lettre():
    """La lettre à moitié brûlée : trois lignes, et le bord qui rougeoie."""
    def f(i):
        t = T(100, 68); t.peindre(t.X >= 0, O.tons(O.rampe('241c1e 38302e 5a5250 807874'), np.clip(.42 + (O.alea(t.X // 3, t.Y // 2, 3) - .5) * .5, 0, .95)))
        b = 14 + 5 * np.sin(t.X / 7.) + 3 * np.sin(t.X / 2.6); q = (t.X > 10 + 2 * np.sin(t.Y / 4.)) & (t.X < 90 - 3 * np.sin(t.Y / 5.)) & (t.Y > b) & (t.Y < 60); t.peindre(q, h1('ecdcb4')); t.peindre(q & (t.Y < b + 7), h1('b08c58')); t.peindre(q & (t.Y < b + 4), h1('4a2c20'))
        t.peindre(q & (t.Y < b + 2) & (O.alea(t.X // 3, t.Y, 5 + i) > .45), h1('f07828'))
        for j in range(3):
            for x in range(17, 82 - 7 * j): (x * 7 + j * 3) % 11 > 1 and t.pt(x, 33 + 10 * j + round(1.5 * math.sin(x * 1.5 + j)), h1('2c2430'))
        return t
    return O.vue(f, 4)
def ecorce():
    """Quatre encoches dans l'écorce ; sur la dernière, la sève coule encore."""
    def f(i):
        t = T(100, 68); E = O.rampe('243240 364850 50666a 74887e 9caa94'); t.peindre(t.X >= 0, O.tons(E, np.clip(.62 - t.X / 230 + .16 * np.sin(t.X / 4.6 + 1.4 * np.sin(t.Y / 13)) + (O.alea(t.X // 2, t.Y // 5, 3) - .5) * .28, 0, .95)))
        for k in range(4):
            y = 12 + 14 * k; c = ('f8ecc4', 'dcbc84', '8a6438') if k == 3 else ('b09a78', '8c7454', '4c3c30'); t.peindre(t.poly([(26, y), (72, y - 3), (74, y + 2), (28, y + 6)]), h1(c[1])); t.ligne(27, y + 1, 72, y - 2, h1(c[0]), 2); t.ligne(28, y + 6, 74, y + 2, h1(c[2])); t.ligne(26, y - 1, 72, y - 4, h1('1c2830'))
        n = 2 + i; t.rect(48, 57, 50, min(67, 57 + n), h1('f0c860')); t.peindre(O.ell(t, 49, min(66, 58 + n), 2.6, 2.4), h1('ffe490')); t.pt(48, min(65, 57 + n), h1('ffffff')); return t
    return O.vue(f, 8)
def semelles():
    """Des bottes à trois clous et, au milieu, une semelle lisse : les pas apparaissent un à un."""
    def f(i):
        t = T(100, 68); O.terre(t, 9); l = [(20, 18, 1), (22, 54, 1), (50, 36, 0), (76, 17, 1), (80, 53, 1)]
        for k, (x, y, c) in enumerate(l):
            if i <= k: continue
            O.semelle(t, x, y, 1.15)
            if c: [t.peindre(O.ell(t, x - 8 + a, y + b, 1.9, 1.7), h1('140a0a')) for a, b in ((-6, 0), (3, -4), (3, 4))]
        if i > 5: q = np.hypot((t.X - 51) / 25, (t.Y - 36) / 14); t.peindre(np.abs(q - 1) < .06, h1('ffe9a8' if i % 2 else 'd8a044'))
        return t
    return O.vue(f, 8)
def veine():
    """La veine noire remonte dans le bois de l'arc."""
    def f(i):
        t = T(100, 68); t.peindre(t.X >= 0, O.tons(O.rampe('10201c 18302a 224238 305a48'), np.clip(.7 - t.Y / 100 + (O.alea(t.X // 5, t.Y // 4, 2) - .5) * .2, 0, .95))); y0 = 60 - .62 * t.X + 9 * np.sin(t.X / 26.); W = O.rampe('3a2016 6e4428 a06c3c cc9858 f0cc88'); d = t.Y - y0
        t.peindre(np.abs(d) < 10, O.tons(W, np.clip(.62 - d * .05 + .10 * np.sin(t.X / 3 + d), 0, .95))); brule = t.X + 5 * np.sin(t.Y / 4.) + 6 * O.alea(t.X // 2, t.Y // 2, 3) < 34; t.peindre((np.abs(d) < 10) & brule, O.tons(O.rampe('160e12 2c2226 463a3c 6a5a58 9c8a84'), np.clip(.66 - d * .05 + .10 * np.sin(t.X / 3 + d), 0, .95))); t.peindre((np.abs(d) >= 10) & (np.abs(d) < 11.5), h1('1c0e0a'))      # le bout brûlé de l'arc
        for x, s_ in ((44, -1), (72, 1)): y = 60 - .62 * x + 9 * math.sin(x / 26); t.ligne(x, round(y + s_ * 9), x + 8, round(y + s_ * 18), W[1], 2); t.peindre(O.ell(t, x + 11, y + s_ * 20, 6, 3.4), h1('4e6a50')); t.ligne(x + 7, round(y + s_ * 20), x + 15, round(y + s_ * 20), h1('b4bc98'))
        n = min(94, 14 + 14 * i)
        for x in range(0, n): y = round(60 - .62 * x + 9 * math.sin(x / 26) + 2.6 * math.sin(x / 5.) + 1.4 * math.sin(x / 2.1)); t.rect(x, y, x, y + 1, h1('0c0814')); x % 5 == 0 and t.pt(x, y - 1, h1('6a34b0')); x % 17 == 9 and t.ligne(x, y, x + 5, y - 5, h1('0c0814'))
        return t
    return O.vue(f, 7)
def maison():
    """La maison d'Elodie, la cheminée qui fume ; derrière la clôture, l'herbe devient noire."""
    def f(i):
        t = T(100, 68); t.peindre(t.X >= 0, O.tons(O.rampe('7cb4c4 a4d0d0 d0e8dc f4f4dc'), np.clip(t.Y / 44, 0, .98))); [t.peindre(O.ell(t, x, 36 + 3 * math.sin(x), 10, 10), h1('3c7a4c' if x % 2 else '2f6a48')) for x in range(-3, 106, 9)]
        t.peindre(t.Y > 40, O.tons(O.rampe('2f7a40 519a42 7dba4a a4d058'), np.clip(.55 + (O.alea(t.X // 4, t.Y // 2, 2) - .5) * .5, 0, .95))); t.rect(34, 27, 70, 46, h1('e8d8b0')); [t.rect(x, 27, x + 1, 46, h1('6e4a30')) for x in (34, 46, 57, 69)]; t.rect(34, 36, 70, 37, h1('6e4a30')); t.rect(48, 36, 55, 46, h1('54342a')); t.rect(60, 30, 65, 34, h1('ffd878'))
        t.peindre(t.poly([(29, 29), (40, 11), (65, 11), (75, 29)]), O.tons(O.rampe('7a5a2c a07c3c c8a254 e4c878'), np.clip(.7 - (t.Y - 11) / 40 + (O.alea(t.X // 2, t.Y // 3, 6) - .5) * .3, 0, .95))); t.rect(58, 5, 63, 15, h1('84807c')); t.rect(58, 5, 63, 6, h1('b4b0a8'))
        for k in range(4): u = (i / 8 + k / 4) % 1; t.peindre(O.ell(t, 61 + 9 * u + 2 * math.sin(u * 6), 4 - 12 * u + 3, 1.5 + 3 * u, 1.2 + 2 * u), h1('f4f0ea'))
        for x in range(2, 100, 12): t.rect(x, 48, x + 1, 58, h1('6e4a30'))
        for y in (50, 54): t.rect(0, y, 99, y, h1('946a44'))
        r_ = np.random.default_rng(4); l = [(int(x), 60 + int(r_.integers(0, 8)), 6 + int(r_.integers(0, 6)), int(r_.integers(-3, 4))) for x in r_.permutation(np.arange(2, 98, 3))]
        for k, (x, y, h, p) in enumerate(l): O.brin(t, x, y, h, p, O.NOIRE if k < (0, 0, 1, 1, 2, 4, 8, 14, 20, 26)[min(9, i)] else O.rampe('16403c 2f7a40 519a42 7dba4a b0d862'))
        return t
    return O.vue(f, 12)


OBJETS = {f.__name__.replace('_', '-'): f for f in (feu, feu_bas, fumee, caillou, couteau_plante, fleche_plantee, brins_pied, lettre, ecorce, semelles, veine, maison)}
def index(d, compte):
    k, o = 0, {}
    for n, l in d.items(): c = compte.get(n) or len(l); o[n] = list(range(k, k + c)); k += c
    return o
POSES = dict(E=index(ELODIE, {}), L=index(LISA, dict(marche=8, court=6, couchee=2)))
def planche(nom, l, n=12):
    w, h = l[0].size; c = Image.new('RGBA', (w * n, h * math.ceil(len(l) / n))); [c.paste(q, (i % n * w, i // n * h)) for i, q in enumerate(l)]; c.save(f'{DEST}/{nom}.png'); print(nom, len(l), (w, h))


if __name__ == '__main__':
    for n in sys.argv[1:]:
        if n == 'elodie': planche('elodie-suite', elodie()); planche('elodie-suite-bande', elodie(1))
        elif n == 'objets': [G.ecrire(k, f()) for k, f in OBJETS.items()]
        elif n in OBJETS: G.ecrire(n, OBJETS[n]())
        elif n == 'lisa': planche('lisa-suite', lisa())
        elif n == 'poses': json.dump(POSES, open('/tmp/poses.json', 'w')); print(json.dumps(POSES))

    # le bandage qui se rouvre : les deux cases « assise-mains » du bras pansé, tache rouge sur le linge et sur les doigts
    s = np.array(Image.open(os.path.join(ICI, '..', '..', 'plateforme/img/aventure/gestes/elodie-suite-bande.png')).convert('RGBA')); s = np.concatenate([s[160:240, 768:864], s[160:240, 864:960]], 1)
    q = s[..., :3].astype(int); y, x = np.mgrid[0:80, 0:192]; x = x % 96; bras = (y > 60) & (y < 71) & (s[..., 3] > 0)
    linge = bras & (q.min(2) > 150) & (x > 46); doigts = bras & (x > 57) & (q[..., 0] > 150) & (q[..., 2] < 170)
    s[linge & (x > 53), :3] = (176, 40, 44); s[linge & (x > 50) & (x < 54) & ((x + y) % 2 == 0), :3] = (150, 34, 40); s[doigts, :3] = (196, 48, 48)     # la tache gagne depuis le poignet
    Image.fromarray(s).save(os.path.join(ICI, '..', '..', 'plateforme/img/aventure/gestes/elodie-saigne.png'))
