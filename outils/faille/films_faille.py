"""Scènes animées de la faille (chapitre 1, scène 5), en planches WebP de 560 x 308 à 15 images par seconde :
ouvre    : Elodie se réveille, la terre s'ouvre ;
seule    : elle repousse Lisa (seule-1), alourdit les bords (seule-2), tombe quand la faille se ferme (seule-3) ;
deux     : l'arc planté et ses racines (deux-1), les bords se rapprochent (deux-2), la faille se ferme et la veine noire remonte (deux-3) ;
derriere : la silhouette, puis la fente se referme.
Usage : python3 films_faille.py nom dossier [instants à contrôler…]   (sans instants : planches WebP dans le dossier)"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'cerf')]
_a, sys.argv = sys.argv, sys.argv[:1]
import creux as N, gestes_faille as GF
sys.argv = _a
B, D, hx, X0, Y0, L, H, SX, SY, CX, CY, RX, RY, VIOLET = N.B, N.D, N.hx, N.X0, N.Y0, N.L, N.H, N.SX, N.SY, N.CX, N.CY, N.RX, N.RY, N.VIOLET
CC = GF.GC.CC; C, VERT, entre, lisse = CC.C, CC.VERT, CC.entre, CC.lisse
PAS = 1000 / 15; NUIT = np.array([.58, .62, .86])
EX, EY, LX, LY = 146, 161, 88, 152                         # leurs places devant la faille
G = GF.GC
_s = {}
def sprite(qui, nom, i=0):
    """Une case de 96 x 80 des planches de gestes (pieds rangée 76, milieu colonne 48)."""
    if (qui, nom, i) not in _s:
        if qui == 'couchee-L': _s[qui, nom, i] = np.array(GF.lisa_couchee()[i])
        else:
            q = dict((ELO if qui == 'E' else LIS)[nom][i]); e = q.pop('expr', None); q.pop('tete', 0) if qui == 'L' else None
            if qui == 'E': q.setdefault('nue', True); im = G.Ex(e, q.pop('nue'), **q)
            else: im = GF.G.L_(**q)
            if nom == 'couchee': b = im.getbbox(); c = Image.new('RGBA', im.size); c.paste(im, (0, 77 - b[3])); im = c
            _s[qui, nom, i] = np.array(im)
    return _s[qui, nom, i]
_d = dict(pieds=((47, 0, 0), (24, 0, 0)), nue=True)
ELO = {**GF.ELODIE,
    'plante': [dict(_d, bassin=(0, 4), bout=(46, 38), libre=(53, 36), cheveux=(100, 20, 0)), dict(_d, bassin=(0, 5), bout=(46, 38), libre=(53, 36), cheveux=(104, 20, .7))],
    'leve': [dict(_d, bassin=(-1, 4), penche=1, bout=(49, 29), libre=(56, 26), yeux=1, cheveux=(150, -10, 1)), dict(_d, bassin=(-1, 5), penche=1, bout=(49, 29), libre=(56, 26), yeux=1, cheveux=(162, -18, 2))],
    'appuie': [dict(_d, bassin=(0, 7), penche=5, tete=(0, 1), bout=(50, 39), libre=(57, 38), yeux=1, cheveux=(170, -20, 1), jupe=-1), dict(_d, bassin=(0, 8), penche=6, tete=(0, 1), bout=(50, 39), libre=(57, 38), yeux=1, cheveux=(182, -26, 2), jupe=-1)],
    'agenou': [dict(bassin=(1, 13), penche=6, tete=(0, 2), pieds=((49, 0, 0), (21, 0, 55)), bout=(48, 42), libre=(54, 40), cheveux=(98, 10, 2), expr='clos')],
    'chute': [dict(bassin=(0, 14), penche=-3, tete=(-1, 3), pieds=((50, 0, 0), (24, 0, 40)), bout=(28, 45), libre=(42, 45), cheveux=(95, 30, 2), expr='clos', roule=-34)]}
_n = GF._n
LIS = {**{k: v for k, v in GF.LISA.items() if v}, 'vole': [dict(bassin=(-3, 2), penche=-7, pieds=((50, 9, -25), (40, 5, -10)), arc=(54, 30), tire=(50, 24), vent=-2, phase=1)],
    'plante-arc': [dict(_n, bassin=(0, 3), penche=2, arc=(54, 40), incl=0, tire=(50, 33), nue=False, vent=.2), dict(_n, bassin=(0, 5), penche=4, arc=(54, 42), incl=0, tire=(51, 36), nue=False, vent=.2)],
    'tient-arc': [dict(_n, bassin=(0, 6), penche=1, pieds=((46, 0, 0), (24, 0, 0)), arc=(54, 41), incl=0, tire=(51, 34), nue=False, vent=.7, phase=k * 1.4) for k in range(3)]}


def poser(a, im, x, y, teinte=NUIT, roule=0):
    b = im.astype(float); b[..., :3] *= teinte; s = np.uint8(np.clip(b, 0, 255)); x, y = round(x) - 48 + X0, round(y) - 76 + Y0; ys, xs = np.nonzero(s[..., 3]); Y, X = ys + y, xs + x; v = (Y >= 0) & (Y < H) & (X >= 0) & (X < L); a[Y[v], X[v]] = s[ys[v], xs[v], :3]
def ombre(a, x, y, l=18): m = np.hypot((SX - x) / l, (SY - y) / 4) < 1; a[m] = a[m] * .6
def vue(a): return a[Y0:, X0:]
def lueur(x): return NUIT + np.array([.10, .02, .22]) * np.clip(1 - abs(x - CX) / 170, 0, 1)
def tremble(a, r, coups):
    dx, dy = C.secousse(r, coups)
    return a[np.clip(np.arange(H) - dy, 0, H - 1)][:, np.clip(np.arange(L) - dx, 0, L - 1)] if dx or dy else a


def magie(a, t, x, y, f):
    """Les cercles verts du poids, sous Elodie et autour de la faille."""
    if f <= 0: return
    v = vue(a)
    for i in range(3): u = 1 - (t / 900 + i / 3) % 1; d = np.hypot((SX - CX) / (RX + 12 + 60 * u), (SY - CY) / (RY + 4 + 22 * u)); an = np.arctan2(SY - CY, SX - CX); m = (np.abs(d - 1) < .02 + .012 * f) & (np.sin(an * 11 + i * 2) > .3 - f); a[m] = VERT[3 if u > .5 else 4]
    d = np.hypot((SX - x) / 26, (SY - y) / 5) + .12 * np.sin(SX * 1.3); a[(d < 1) & (d > .72)] = VERT[3]; rd = random.Random(int(t / 60))
    for i in range(int(24 * f)):
        g = rd.uniform(0, 6.28); X, Y, l = CX + RX * math.cos(g) * rd.uniform(.8, 1.2), CY + RY * math.sin(g) * 1.2 - rd.uniform(8, 60), rd.randrange(7, 22)
        for j in range(l): C._pt(v, X, Y + j, VERT[5 if j > l * .7 else 4 if j > l * .4 else 3])
    C.lumiere(v, x + 26, y - 34, 22, (40, 110, 50), .7 * f)


def racines(a, u, noir=0., fin=0.):
    """Les racines de l'arc : elles courent au sol et agrippent les deux bords. noir : la veine gagne depuis le bout. fin : elles se resserrent."""
    if u <= 0: return
    W = [hx(c) for c in ('2a160e', '6e4428', 'a87440', 'd8a868')]; x0, y0 = LX + 14, LY - 1
    for k, (tx, ty, s) in enumerate(((CX - 48, CY - 9, -14), (CX - 14, CY - 17, -20), (CX + 26, CY - 15, -26), (CX - 40, CY + 10, 10), (CX - 6, CY + 16, 13), (CX + 30, CY + 13, 16))):
        ty = CY + (ty - CY) * (1 - .8 * fin); n = 150; v = min(1, u * 1.15 - .03 * k)
        for i in range(int(n * max(0, v))):
            q = i / n; x = x0 + (tx - x0) * q; y = y0 + (ty - y0) * q + s * math.sin(q * math.pi) * .6 + 1.5 * math.sin(q * 26 + k); w = 2 if q < .6 else 1; X, Y = round(x) + X0, round(y) + Y0; z = noir and k == 1 and q > 1 - noir
            a[Y - w:Y + w + 1, X] = W[0]; a[Y - w + 1:Y + w, X] = hx('0c0814') if z else W[2]; a[Y - w + 1, X] = VIOLET[2] if z and i % 6 == 0 else hx('0c0814') if z else W[3]
            if i % 34 == 20 and not z: a[Y - 3:Y - 1, X:X + 3] = hx('5a983e')
        if v >= 1:                                         # la griffe, plantée dans le bord
            for j in range(7): X, Y = round(tx + j * .8) + X0, round(ty + (j * .8 if ty < CY else -j * .8)) + Y0; a[Y - 1:Y + 1, X] = W[1 + j % 2]


def terrain(t, u, noir, calme=0., feu=0.):
    """Le creux, la nuit, avec une faille ouverte de u ; calme : elle est refermée (cicatrice). `t` en millisecondes."""
    n = int(t / 130) % 16; a = N.vent_nuit(n)
    if u > 0.02: N.noircir(a, noir)
    elif calme: N.cicatrice(a, False); N.noircir(a, noir) if 0 else None
    a = N.nuit(a, feu, violet=.9 * min(1, u * 1.2), n=n)
    if u > .02: N.faille(a, u, n); u > .3 and N.glissent(a, n, u)
    return N.lueurs(a, n).astype(float)


# ---------- les scènes : (nom, durée) et une image par instant ----------
class Ouvre:
    noms = [('faille-ouvre', 0, 5200)]
    def image(s, t):
        e = entre; u = .10 * e(t, 900, 1300) + .5 * lisse(e(t, 1500, 2700)) + .4 * lisse(e(t, 3000, 3900)); a = terrain(t, u, 0)
        if 900 < t < 1500: N.faille(a, max(.05, u), 0)
        ombre(a, 62, 158, 34); poser(a, sprite('couchee-L', '', int(t / 700) % 2), 62, 160)
        p, i, x = ('assise-dort', int(t / 700) % 2, 126) if t < 500 else ('sursaut', 0, 126) if t < 1250 else ('sursaut', 1, 128 + 6 * e(t, 1250, 1600)) if t < 1700 else ('recule', 0, 134) if t < 2700 else ('nue', int(t / 500) % 2, 134)
        q = 'grand' if p == 'recule' else None; ombre(a, x, 160); poser(a, sprite('E', 'surprise' if q else p, i), x, 160, lueur(x)); v = vue(a)
        for k in range(9): C.poussiere(v, CX - 60 + 15 * k, CY + 6 * (k % 3) - 4, t - 1500 - 90 * k, (-1, 1)[k > 4], 1.1, 620, 20 + k)
        C.etincelles(v, CX, CY - 4, t - 1520, -1.57, 26, 2.6, .22, 800, [*C.TERRE, *C.TERRE[-1:] * 3], 90, CY + 14); C.etincelles(v, CX, CY - 4, t - 3050, -1.57, 26, 2.6, .24, 800, [VIOLET[4], VIOLET[3], VIOLET[2]] * 3, 91, CY + 14)
        return tremble(a, t, [(900, .3, (0, 1)), (1520, .8, (0, 1)), (3050, .7, (1, 0))])
ELO['surprise'] = [dict(GF.ELODIE['nue'][0], penche=-3, libre=(46, 36), pieds=((46, 0, 0), (25, 0, 0)), expr='grand')]


def ouverture(t, a0, a1): return 1 - .86 * lisse(entre(t, a0, a1))
class Seule:
    """1 : elle écarte Lisa. 2 : les bords s'alourdissent. 3 : la faille se ferme, elle tombe."""
    POUSSE, FIN1, FIN2, FERME, FIN = 450, 2300, 6300, 7000, 9600
    noms = [('faille-seule-1', 0, FIN1), ('faille-seule-2', FIN1, FIN2), ('faille-seule-3', FIN2, FIN)]
    def image(s, t):
        e = entre; u = ouverture(t, s.FIN1 + 900, s.FIN2) if t < s.FIN2 else .14 * (1 - e(t, s.FERME - 500, s.FERME)); a = terrain(t, u if t < s.FERME else 0, 1 - .3 * e(t, s.FERME, s.FIN), 1.); 
        if t >= s.FERME: N_ = N.vent_nuit(int(t / 130) % 16); N.cicatrice(N_); a = N.nuit(N_, 0, violet=.9 * (1 - e(t, s.FERME, s.FERME + 700))).astype(float)
        f = e(t, s.FIN1 + 200, s.FIN1 + 800) * (1 - e(t, s.FERME, s.FERME + 200)); magie(a, t, EX, EY, f)
        # Lisa : repoussée, assise dix pas plus loin
        x1 = 34
        if t < s.POUSSE: l = ('nue-parle', int(t / 400) % 2, LX + 24, LY, 0)
        elif t < s.POUSSE + 520: q = e(t, s.POUSSE, s.POUSSE + 520); l = ('vole', 0, LX + 24 + (x1 - LX - 24) * (1 - (1 - q) ** 1.6), LY, 15 * 4 * q * (1 - q))
        elif t < s.FERME + 1500: l = ('sursaut', 0, x1, LY, 0) if t < s.FIN1 + 1500 else ('sursaut', 1, x1, LY, 0)
        else: q = e(t, s.FERME + 1500, s.FERME + 2350); l = (('court', int(t / 75) % 6, x1 + (112 - x1) * q, LY + 4 * q, 0) if q < 1 else ('tient-tete', 0, 112, LY + 5, 0))
        ombre(a, l[2], l[3]); poser(a, sprite('L', l[0], l[1]) if l[0] != 'court' else courir(l[1]), l[2], l[3] - l[4])
        k = int(t / 90) % 2
        p, i = ('nue', 0) if t < s.POUSSE - 160 else ('ecarte', 0) if t < s.POUSSE + 700 else ('surprise', 0) if t < s.FIN1 - 300 else ('plante', int(t / 400) % 2) if t < s.FIN1 + 300 else ('leve', k) if t < s.FIN1 + 1500 else ('appuie', k) if t < s.FERME + 250 else ('agenou', 0) if t < s.FERME + 900 else ('chute', 0) if t < s.FERME + 1080 else ('couchee', 0)
        im = sprite('E', p, i); im = im[:, ::-1] if p == 'ecarte' or p == 'surprise' else im; ombre(a, EX, EY, 34 if p == 'couchee' else 18); poser(a, im, EX, EY, lueur(EX) * (1 + .15 * f)); v = vue(a)
        q = t - s.POUSSE
        if q >= 0: C.anneau(v, EX - 24, EY - 34, q, 46, 340, VERT, .9, 1, 1); [C.poussiere(v, x1 + 12 + 8 * j, LY, q - 420 - 40 * j, 1, 1., 520, 60 + j) for j in range(4)]
        for j in range(10): C.poussiere(v, CX - 60 + 13 * j, CY + 5 * (j % 3) - 4, t - s.FIN1 - 1100 - 260 * j, (-1, 1)[j % 2], .8, 620, 30 + j)
        fermer(a, v, t - s.FERME)
        return tremble(a, t, [(s.POUSSE, .5, (1, 0)), (s.FIN1 + 900, .35, (0, 1)), (s.FIN1 + 2200, .35, (0, 1)), (s.FERME, 1., (0, 1))])
def courir(k): return np.array(GF.G.L_(**{**GF.A.POSES_L[f'court{k}'], 'nue': True}))
def fermer(a, v, q):
    if q < 0: return
    C.anneau(v, CX, CY, q, 150, 620, [VIOLET[5], VIOLET[4], VIOLET[3], VIOLET[2], VIOLET[1], VIOLET[1], VIOLET[1]], .22, 1, 1); C.etincelles(v, CX, CY - 3, q, -1.57, 34, 2.8, .26, 820, [*C.TERRE, *C.TERRE[-1:] * 3], 95, CY + 12)
    for k in range(10): C.poussiere(v, CX - 62 + 14 * k, CY + 3 * (k % 3), q - 20 * k, (-1, 1)[k > 4], 1.5, 800, 70 + k)


class Deux:
    """1 : l'arc planté, les racines agrippent les bords. 2 : les racines tirent, Elodie appuie. 3 : la faille se ferme, la veine remonte."""
    PLANTE, FIN1, FIN2, FERME, FIN = 700, 3000, 6800, 7500, 10200
    noms = [('faille-deux-1', 0, FIN1), ('faille-deux-2', FIN1, FIN2), ('faille-deux-3', FIN2, FIN)]
    def image(s, t):
        e = entre; u = ouverture(t, s.FIN1 + 500, s.FIN2) if t < s.FIN2 else .14 * (1 - e(t, s.FERME - 500, s.FERME)); a = terrain(t, u, 1.)
        if t >= s.FERME: N_ = N.vent_nuit(int(t / 130) % 16); N.cicatrice(N_); a = N.nuit(N_, 0, violet=.9 * (1 - e(t, s.FERME, s.FERME + 700))).astype(float)
        f = e(t, s.PLANTE + 1300, s.PLANTE + 1900) * (1 - e(t, s.FERME, s.FERME + 200)); magie(a, t, EX, EY, f)
        b = np.uint8(np.clip(a, 0, 255)); racines(b, e(t, s.PLANTE + 150, s.PLANTE + 1700) - e(t, s.FERME + 1900, s.FERME + 2600), e(t, s.FERME + 200, s.FERME + 1800), 1 - u if t < s.FERME else 1); z = (b != np.uint8(np.clip(a, 0, 255))).any(2); a[z] = b[z] * np.array([.8, .8, .95])
        k = int(t / 90) % 2; w = int(t / 160) % 3
        l = ('arc-main', 0) if t < s.PLANTE - 200 else ('plante-arc', 0) if t < s.PLANTE else ('plante-arc', 1) if t < s.PLANTE + 300 else ('tient-arc', w) if t < s.FERME + 2300 else ('assise', 0)
        vib = (k * 2 - 1) if s.FIN1 < t < s.FERME and int(t / 600) % 2 else 0
        ombre(a, LX, LY); poser(a, sprite('L', *l), LX + (vib if l[0] == 'tient-arc' else 0), LY, NUIT * (1 + .12 * f)); v = vue(a)
        n = e(t, s.FERME + 1500, s.FERME + 2300)
        if n and l[0] != 'assise':                         # la veine noire gagne le bois de l'arc, de bas en haut
            for j in range(int(26 * n)): X, Y = LX + 21 + round(.5 * math.sin(j)), LY - 2 - j; C._pt(v, X, Y, hx('0c0814')); j % 5 == 0 and C._pt(v, X + 1, Y, VIOLET[3])
        p, i = ('nue', 0) if t < s.PLANTE + 600 else ('plante', int(t / 400) % 2) if t < s.PLANTE + 1300 else ('leve', k) if t < s.FIN1 + 500 else ('appuie', k) if t < s.FERME + 250 else ('agenou', 0) if t < s.FERME + 1500 else ('assise', 0)
        ombre(a, EX, EY); poser(a, sprite('E', p, i), EX, EY, lueur(EX) * (1 + .15 * f)); C.etincelles(v, LX + 14, LY - 2, t - s.PLANTE, -1.57, 14, 2.4, .2, 460, [*C.TERRE, *C.TERRE[-1:] * 3], 40, LY + 2)
        for j in range(10): C.poussiere(v, CX - 60 + 13 * j, CY + 5 * (j % 3) - 4, t - s.FIN1 - 500 - 260 * j, (-1, 1)[j % 2], .8, 620, 30 + j)
        fermer(a, v, t - s.FERME); return tremble(a, t, [(s.PLANTE, .4, (0, 1)), (s.FIN1 + 600, .35, (0, 1)), (s.FIN1 + 2200, .35, (0, 1)), (s.FERME, 1., (0, 1))])


class Derriere:
    noms = [('faille-derriere', 0, 4200)]
    def image(s, t): u = 1 - .12 * entre(t, 0, 2200) - .88 * lisse(entre(t, 2400, 3500)); return N.derriere(int(t / 130) % 16, max(0, u)) if t < 3500 else np.uint8(N.derriere(0, 0) * (1 - .9 * entre(t, 3500, 3900)))


FILMS = dict(ouvre=Ouvre(), seule=Seule(), deux=Deux(), derriere=Derriere())
def rendre(q): return np.uint8(np.clip(FILMS[q[0]].image(q[1]), 0, 255))
if __name__ == '__main__':
    nom, out = sys.argv[1:3]; S = FILMS[nom]
    if len(sys.argv) > 3:
        with Pool(4) as p: res = p.map(rendre, [(nom, float(v)) for v in sys.argv[3:]])
        c = Image.new('RGB', (L * 3, H * math.ceil(len(res) / 3))); [c.paste(Image.fromarray(q), (k % 3 * L, k // 3 * H)) for k, q in enumerate(res)]; c.save(f'{out}/{nom}-controle.png'); sys.exit()
    with Pool(4) as p: im = p.map(rendre, [(nom, i * PAS) for i in range(int(S.noms[-1][2] / PAS))], chunksize=4)
    im = CC.palette(im, [sprite('E', 'nue'), sprite('L', 'nue')] if nom != 'derriere' else [sprite('E', 'nue')])
    for n, a, b in S.noms: i, j = int(a / PAS), int(b / PAS); CC.planche(im[i:j], f'{out}/{n}.webp'); print(n, j - i, 'images', os.path.getsize(f'{out}/{n}.webp') // 1024, 'Ko')
