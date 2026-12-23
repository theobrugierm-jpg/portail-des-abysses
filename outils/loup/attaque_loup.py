"""« L'attaque du loup » : le grand loup brun surprend Elodie seule sur le chemin, Lisa arrive à temps (demande de Théo, 23/12/2026, hors histoire).
Même clairière et même pose finale que scene_loup.py. Partition : temps de l'action en ms ; Temps() y ajoute les arrêts et le ralenti.
Usage : python3 attaque_loup.py dossier [instants de l'action à contrôler...]"""
import json, math, os, random, sys
from multiprocessing import Pool, Process
import numpy as np
from PIL import Image
import acteurs as A                                        # ouvre aussi le chemin de ../combat
import scene as C
import clairiere
import scene_loup as D
import loup_profil as P
from loup import loup, NOIR
from pinceau import Toile, hx

L, H = D.L, D.H
C.TERRE[:] = [hx('5a3c2c'), hx('8a6844'), hx('b4926a'), hx('dcc49a')]       # poussière du chemin, en plein jour
BLANC = [hx('5a3020'), hx('a8542c'), hx('e08a3c'), hx('f8c468'), hx('fff0b8'), hx('fffbe8'), hx('ffffff')]
_etinc = C.etincelles
def etincelles(a, x, y, age, *k, **q): return _etinc(a, x, y, age, *k, **q) if age >= 0 else None   # rien avant l'heure
C.etincelles = etincelles
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
entre = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))

# --- Partition.
CRAC, SURSAUT, JAILLIT, POSE, ARME, CHOC = 2940, 3460, 3920, 4250, 4350, 4720
VOL, SOLE, ASSIS, RAMPE = CHOC + 70, 5180, 5760, 6260
RAMASSE, COURSE, BOND, TIR = 5980, 6330, 6780, 7000
FLECHES = (TIR, TIR + 100, TIR + 170)
COURT, FREINE, ENCOCHE, VISE = 7640, 8620, 8860, 9260
CRI, BIEN, ARRACHE = 7960, 9480, 10620
FACE, OUVRE, RUGIT, FIN = 10700, 11800, 11900, 13500
MARCHE = 78
EX, EY = 146, 160                                          # où Elodie encaisse
ELAN = 74                                                   # x d'où elle rampe jusqu'à la hache
TEMPS = C.Temps(arrets=[(CHOC, 230), (TIR, 100), (TIR + 100, 60), (TIR + 170, 90)], ralentis=[(CHOC, VOL + 60, .4), (TIR - 70, TIR, .6)])
TABLE = TEMPS.table(FIN); T_ = np.array([q[0] for q in TABLE]); reel = lambda t: float(np.searchsorted(T_, t) * C.IMAGE)
RCHOC, RRUGIT, RTIR = reel(CHOC), reel(RUGIT), [reel(f) for f in FLECHES]; GROS = 5
PHASES = [(0, 'Le chemin', 'Elodie rentre par la clairière, la hache sur l’épaule.'), (CRAC, 'Un craquement', 'Quelque chose bouge derrière le tronc couché.'), (JAILLIT, 'Le loup', 'Il jaillit des buissons.'), (CHOC, 'Le coup de patte', 'La hache bloque les griffes. La force passe quand même.'), (SOLE, 'À terre', 'La hache s’est plantée plus loin. Elodie rampe vers elle.'), (RAMASSE, 'Il revient', 'Le loup s’élance pour finir.'), (TIR, 'Les flèches', 'Trois, dans le flanc, venues de nulle part.'), (COURT, '« Elooo !!! »', 'Lisa arrive en courant.'), (BIEN, '« Je vais bien »', 'Elodie a la main sur le manche.'), (ARRACHE, 'Debout', 'Elle arrache la hache et se relève d’une traite.'), (OUVRE, 'Face au loup', 'Il rugit. Elles sont deux.')]

# --- Décor : le fond, son double assombri (ombres) et ce qui passe devant le loup quand il sort.
def decor():
    D.TERRES.clear(); t = Toile(L, H); D.fond(t)
    t.px[D.LISIERE - 9 + (2 * D.bruit(33, 4, 300)[0]).astype(int)[None] < D.yy] = D.FEUILLE[1]
    for i in range(12): D.buisson(t, i * 29 + 4, D.LISIERE + 1, 17, 13 + 5 * (i % 3 == 0) + 4 * (i in (0, 11)), 50 + i)
    k = D.sol(t); D.hetre(t, 26, 74, 19, 61); D.hetre(t, 303, 78, 22, 63)
    for x, y, w, h, g in ((90, 75, 9, 8, 1), (102, 78, 5, 4, 2), (120, 70, 5, 4, 3)): D.ombre(t, (x + 3, y + 1, w + 3, 3)); D.rocher(t, x, y, w, h, g)
    D.ombre(t, (292, 108, 40, 6)); av = t.px.copy(); D.buisson(t, 298, 99, 28, 42, 77); D.buisson(t, 276, 101, 12, 22, 78); D.souche(t, 274, 107)
    cache = (t.px != av).any(2)
    D.fougere(t, 50, 78, 2, 11); D.fougere(t, 8, 84, 3, 15); av = t.px.copy(); D.fougere(t, 314, 122, 5, 14); cache |= (t.px != av).any(2)
    D.herbes(t, k, ((100, 74, 28, 11), (292, 92, 46, 24), (213, 128, 70, 20), (52, 112, 40, 36), (100, 150, 36, 28), (26, 68, 30, 14), (303, 72, 32, 14)))
    av = t.px.copy(); D.ombre(t, (303, 174, 24, 5)); D.rocher(t, 304, 172, 14, 13, 8); D.rocher(t, 287, 175, 7, 6, 9, False); D.fougere(t, 318, 176, 6, 15); D.fougere(t, 4, 178, 7, 17); D.fougere(t, 26, 182, 8, 13)
    return t.px.copy(), cache, (t.px != av).any(2)


_F = {}
def fonds():
    """Huit images de vent : les touffes d'herbe et les feuillages se décalent d'un pixel, par vagues."""
    if _F: return _F
    d, cache, devant = decor(); veg = np.zeros((H, L), bool)
    for c in D.HERBE + D.FEUILLE: veg |= (d == c).all(2)
    # les grandes masses d'herbe unies ne bougent pas : seules leurs touffes comptent
    champ = D.bruit(90, 7, 4); l = []
    for p in range(8):
        dx = np.round(.8 * np.sin(p * math.pi / 4 + D.xx / 23 + D.yy / 11 + champ * .5)).astype(int) * veg; X = np.clip(D.xx + dx, 0, L - 1); ok = veg[D.yy, X] & (champ > -.4)
        o = d.copy(); o[ok] = d[D.yy, X][ok]; l.append(o)
    sombre = []
    for o in l:
        s = (o * np.array([.62, .62, .74])).astype(np.uint8)
        for r in (D.HERBE, D.TERRE):
            for i in range(1, 6): s[(o == r[i]).all(2)] = r[max(0, i - 2)]
        sombre.append(s)
    _F.update(jour=l, ombre=sombre, cache=cache, devant=devant); return _F


def marques(a, t):
    """Le sol garde la trace du combat."""
    def trait(pts, c, w=1):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0), 1)
            for i in range(int(n) + 1):
                for j in range(w): C._pt(a, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + j, c)
    def sillons(x0, x1, y, u, pas=3):
        for i in range(3): e = x0 + (x1 - x0) * min(1, u); o = 3 * (i - 1); trait([(x0 + o, y + pas * i), (e + o, y + pas * i)], D.TERRE[1]); trait([(x0 + o + 1, y + pas * i + 1), (e + o - 1, y + pas * i + 1)], D.TERRE[3])
    if t > POSE: sillons(LX0 - 40, LX0 - 58, EY - 2, (t - POSE) / 120)
    if t > CHOC: sillons(EX - 12, EX - 22, EY - 1, (t - CHOC) / 90, 2)
    if t > SOLE:
        u = entre(t, SOLE, SOLE + 330); e = 66 - 20 * (1 - (1 - u) ** 2.4)
        for j, c, d in ((0, 1, 0), (1, 2, 2), (2, 3, 1), (3, 2, 4), (4, 3, 6)): trait([(e - 14 + d, 163 + j), (76 - d, 163 + j)], D.TERRE[c])
    if t > PLANTE: trait([(HX - 4, HY + 1), (HX + 5, HY + 1)], D.TERRE[1], 2); trait([(HX - 6, HY), (HX - 4, HY - 1)], D.TERRE[4]); trait([(HX + 5, HY - 1), (HX + 7, HY)], D.TERRE[4])
    if t > DERAPE: sillons(134, 150, 152, (t - DERAPE) / 300)


# --- Les corps.
_P, _T = {}, {}
def profil(nom, devant=None):
    if nom not in _P: _P[nom] = P.pose(**P.POSES[nom])
    return _P[nom]
def face(g, dy):
    if (g, dy) not in _T: s = loup(g, dy); _T[g, dy] = np.dstack([s.px, s.op * np.uint8(255)])
    return _T[g, dy]


FRAP = profil('frappe')[1]['patte']; BLOC = A.elodie('bloque')[1]
CX_, CY_ = EX - 80 + BLOC['fer'][0], EY - 98 + BLOC['fer'][1]                 # contact : la patte sur le fer
LX0 = round(CX_ + 5 - (FRAP[0] - P.CX)); LY0 = round(CY_ - (FRAP[1] - P.SOL)); LEVE = EY - LY0
HX, HY, PLANTE, DERAPE = 106, 171, 5330, TIR + 260


def le_loup(t):
    """(image, x du tableau, y du tableau, repères, y du sol, hauteur) ou None."""
    if t < JAILLIT: return None
    if t >= FACE: 
        g = 0. if t < OUVRE else .5 if t < RUGIT else 1.
        dy = int((t - FACE) / 330) % 2 if t < OUVRE - 220 else 2 if t < OUVRE else 0 if t > FIN - 300 else -1
        return face(g, dy), 126, 24, None, 134, 0
    z = 0
    if t < POSE: u = entre(t, JAILLIT, POSE); n = 'bond1' if u < .5 else 'bond2'; x = 338 + (LX0 + 8 - 338) * u; y = 124 + (EY - 124) * u; z = 78 * u * (1 - u)
    elif t < ARME: n, x, y = 'recoit', LX0 + 8, EY
    elif t < CHOC: n, x, y = 'arme', LX0 + 8 - 3 * entre(t, ARME, CHOC), EY
    elif t < CHOC + 200: n, x, y, z = 'frappe', LX0 - 10 * lisse((t - CHOC - 40) / 130), EY, LEVE
    elif t < RAMASSE: n, x, y = ('suite' if t < 5120 else f'gronde{int(t / 230) % 2}'), LX0 - 10 + 6 * entre(t, 5120, RAMASSE), EY - 2 * entre(t, 5120, RAMASSE)
    elif t < COURSE: n, x, y = 'ramasse', LX0 - 4 + 5 * entre(t, RAMASSE, COURSE), EY - 2
    elif t < BOND: n, x, y = f'course{int((t - COURSE) / 75) % 4}', LX0 + (194 - LX0) * entre(t, COURSE, BOND), EY - 2
    elif t < TIR: u = entre(t, BOND, TIR); n, x, y, z = ('bond1' if u < .55 else 'bond2'), 194 - 28 * u, EY - 2, 16 * math.sin(math.pi * u * .62)
    elif t < DERAPE: u = entre(t, TIR, DERAPE); n, x, y, z = 'touche', 166 + 24 * u, EY - 2 - 5 * u, 15 * (1 - u * u)
    elif t < 7640: u = entre(t, DERAPE, 7640); n, x, y = 'derape', 190 + 24 * (1 - (1 - u) ** 2.2), EY - 7 - 5 * u
    elif t < 8700: u = entre(t, 7640, 8700); n, x, y = f'boite{int((t - 7640) / 200) % 2}', 214 + 12 * u, 148 - 13 * u
    else: n, x, y = f'gronde{int(t / 330) % 2}', 226 - 3 * entre(t, 8700, FACE), 135
    im, rep = profil(n); return im, round(x) - P.CX, round(y - z) - P.SOL, rep, y, z


def fin_fleches(t):
    """Où sont plantées les flèches (écran), selon la pose du loup."""
    w = le_loup(t)
    if w[3] is None: return [(126 + 101, 24 + 50), (126 + 110, 24 + 57), (126 + 119, 24 + 49)]
    return [(w[1] + x, w[2] + y) for x, y in w[3]['flanc']]


def elodie_a(t):
    """(pose, x, y du sol, hauteur, expression)"""
    if t < CRAC:
        u = t / CRAC; x = -16 + 162 * u; y = 172 - 12 * math.sin(min(1, u * 1.25) * math.pi / 2); return f'marche{int(t / MARCHE) % 8}', x, y, 0, None
    if t < SURSAUT: return 'arret', EX, EY, 0, 'grand' if t > CRAC + 330 else None
    if t < JAILLIT + 200: return 'sursaut', EX, EY, 0, 'grand'
    if t < CHOC - 110: return 'leve', EX, EY, 0, 'grand'
    if t < CHOC + 30: return 'bloque', EX, EY, 0, 'plisse'
    if t < VOL: return 'cede', EX - 5, EY, 0, 'ferme'
    if t < SOLE: u = entre(t, VOL, SOLE); return ('vol' if u < .5 else 'vol2'), EX - 6 - 74 * u, EY + 6 * u, 72 * u * (1 - u) + 5 * (1 - u), 'ferme'
    if t < ASSIS: u = entre(t, SOLE, SOLE + 330); return 'couche', 66 - 20 * (1 - (1 - u) ** 2.4), 167, 4 * math.sin(math.pi * entre(t, SOLE + 20, SOLE + 130)), 'ferme'
    if t < 6020: return 'assis', 48, 168, 0, 'ferme' if t < ASSIS + 130 else 'plisse'
    if t < RAMPE: return 'assis', 48, 168, 0, 'grand'
    if t < COURT - 60: k = int((t - RAMPE) / 190); u = entre(t, RAMPE, COURT - 60); return f'rampe{k % 2}', 50 + (ELAN + 8 - 50) * u, 168 + 3 * u, 0, 'grand' if t > BOND - 100 else 'plisse'
    if t < ARRACHE: return ('tient' if int(t / 460) % 2 else 'tient1'), ELAN + 8, HY, 0, 'grand' if t < COURT + 300 else None if t < BIEN - 150 else 'plisse'
    if t < ARRACHE + 110: return 'arrache', 87, HY, 0, 'plisse'
    if t < ARRACHE + 230: return 'debout', 94, HY, 2, 'plisse'
    if t < ARRACHE + 360: return 'pose', 97, HY, 0, 'plisse'
    return 'combat1' if ARRACHE + 800 < t < RUGIT and int((t - ARRACHE) / 400) % 2 else 'combat0', 97, HY, 0, 'plisse' if RUGIT < t < FIN - 300 else None


def lisa_a(t):
    if t < COURT: return None
    if t < FREINE: u = entre(t, COURT, FREINE); return f'court{int((t - COURT) / 76) % 6}', -32 + 80 * u, 146 - 12 * lisse(u)
    if t < ENCOCHE: return 'freine', 48 + 3 * entre(t, FREINE, FREINE + 120), 134
    if t < VISE: return 'encoche', 51, 134
    return f'vise{(0 if t > FIN - 300 else int(t / (210 if t < RUGIT else 90)) % 4)}', 51, 134


# --- Bulles : mots exacts de Théo.
G = {'E': 'XXXX|X...|X...|XXX.|X...|X...|XXXX', 'l': 'X|X|X|X|X|X|X', 'o': '....|....|.XX.|X..X|X..X|X..X|.XX.', '!': 'X|X|X|X|X|.|X', 'J': '...X|...X|...X|...X|X..X|X..X|.XX.', 'e': '....|....|.XX.|X..X|XXXX|X...|.XXX', 'v': '.....|.....|X...X|X...X|.X.X.|.X.X.|..X..', 'a': '....|....|.XXX|X..X|X..X|X..X|.XXX', 'i': 'X|.|X|X|X|X|X', 's': '...|...|.XX|X..|.X.|..X|XX.', 'b': 'X...|X...|XXX.|X..X|X..X|X..X|XXX.', 'n': '....|....|XXX.|X..X|X..X|X..X|X..X'}
def bulle(a, texte, cx, cy, vers, age, duree, crie):
    if not 0 <= age < duree: return
    e = 2 if crie else 1; gl = [G.get(c, '..').split('|') for c in texte]; w = sum(e * len(g[0]) + e + (1 if crie else 1) for g in gl); k = .6 if age < 34 else 1.12 if age < 90 else 1
    s = (1 if int(age / 33) % 2 else -1) * (2 if age < 220 else 1) if crie and age < 600 else 0; cx += s; hw, hh = (w / 2 + (15 if crie else 7)) * k, (17 if crie else 9) * k; m = np.zeros((H, L), bool); yy, xx = D.yy, D.xx
    if crie:
        from PIL import ImageDraw
        r = random.Random(4); im = Image.new('1', (L, H)); d = ImageDraw.Draw(im); n = 32
        d.polygon([(cx + hw * q * math.copysign(abs(math.cos(z)) ** .8, math.cos(z)), cy + hh * q * math.copysign(abs(math.sin(z)) ** .8, math.sin(z))) for z, q in ((i / n * 2 * math.pi, (1.14 if i % 2 == 0 else .86) * (1 + .08 * r.random())) for i in range(n))], fill=1); m = np.array(im)
    else: m = (np.abs(xx - cx) <= hw) & (np.abs(yy - cy) <= hh) & (np.abs(xx - cx) + np.abs(yy - cy) <= hw + hh - 3)
    for i in range(41): u = i / 40; x, y = cx + (vers[0] - cx) * u, cy + (vers[1] - cy) * u; m |= (np.abs(xx - x) <= 4.5 * (1 - u)) & (np.abs(yy - y) <= 1) & (u > .1)
    g = m.copy()
    for _ in range(2 if crie else 1): g = D.nd.binary_dilation(g)
    a[g] = NOIR; a[m] = (255, 246, 224)
    if age < 34: return
    x = round(cx - w / 2) + 1
    for q in gl:
        for j, l in enumerate(q):
            for i, c in enumerate(l):
                if c == 'X': Y, X = round(cy) - 3 * e - (e - 1) + e * j, x + e * i; a[Y:Y + e, X:X + e] = (200, 36, 40) if crie else (58, 32, 36)
        x += e * len(q[0]) + e + 1


# --- Petites choses.
def fleche(a, x, y, long=15, ang=158, plantee=True):
    """Pointe en (x, y) ; ang : vers où part l'empennage, en degrés."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang)); w = [(round(x + c * i), round(y + s * i)) for i in range(long)]
    for i, (u, v) in enumerate(w):
        for j in (-1, 1): C._pt(a, u, v + j, NOIR)
    for i, (u, v) in enumerate(w): C._pt(a, u, v, hx('f2d8a0') if i % 7 else hx('b88450'))
    for i, (u, v) in enumerate(w[-6:]):
        for j in (-2, -1, 1, 2): C._pt(a, u - (1 if j else 0) * round(c), v + j, hx('8ae070' if j < 0 else '4cb05a') if abs(j) < 2 else NOIR if i in (0, 5) else hx('eafad0'))
    C._pt(a, *w[-1], NOIR)
    if not plantee:
        for i, j in ((1, 0), (2, 0), (0, -1), (0, 1), (3, 0)): C._pt(a, x - c * i, y + j - s * i, hx('eef4f8'))


def feuilles(a, x, y, age, n, g, force=1.):
    """Feuilles arrachées qui retombent en se balançant."""
    r = random.Random(g)
    for i in range(n):
        an = r.uniform(-2.9, -.5); v = r.uniform(.05, .2) * force; q = age - r.uniform(0, 60); d = r.uniform(700, 1500)
        if not 0 < q < d: continue
        X = x + r.uniform(-12, 12) + math.cos(an) * v * 260 * (1 - math.exp(-q / 260)) + 3 * math.sin(q / 130 + i); Y = y + r.uniform(-12, 8) + math.sin(an) * v * 260 * (1 - math.exp(-q / 260)) + .00005 * q * q; c = D.FEUILLE[r.choice((3, 4, 5, 5))]
        C._pt(a, X, Y, c); C._pt(a, X + 1, Y, c)
        if int(q / 90 + i) % 2: C._pt(a, X, Y + 1, D.FEUILLE[2])


def vie(a, r):
    for i in range(9):                                       # feuilles qui descendent, et pollen au soleil
        u = (r / (6200 + 500 * i) + i * .37) % 1; x = (i * 47 + 30 + 34 * u + 6 * math.sin(r / 420 + i)) % L; y = 14 + 150 * u
        c = D.FEUILLE[4 + i % 2]; C._pt(a, x, y, c); C._pt(a, x + (1 if int(r / 200 + i) % 2 else 0), y + (0 if int(r / 200 + i) % 2 else 1), c)
    for i in range(16):
        if math.sin(r / 600 + i * 1.9) > .1: C._pt(a, 70 + (i * 37 + r / 90) % 190 + 4 * math.sin(r / 900 + i), 60 + (i * 23) % 90 + 5 * math.sin(r / 1100 + 2 * i), (240, 240, 170))


def gros_plan(k):
    """Le choc vu de près, en quatre tons. k : 0 → GROS-1 ; première image en négatif."""
    f = np.zeros((H, L, 4), np.uint8); w = le_loup(CHOC); corps = np.zeros((H, L, 3)); m = C.poser(corps, w[0], w[1], w[2]); im, _ = A.elodie('bloque', 'plisse'); m |= C.poser(corps, im, EX - 80, EY - 98)
    lw, hh = L // 3 + 1, H // 3; x0, y0 = min(L - lw, round(CX_) - 50), round(CY_) - 26; s = corps[y0:y0 + hh, x0:x0 + lw]; q = m[y0:y0 + hh, x0:x0 + lw]; s, q = (v.repeat(3, 0).repeat(3, 1)[:H, :L] for v in (s, q))
    tons = [(44, 14, 34), (150, 38, 34), (240, 140, 46), (255, 242, 200)]; tons = tons[::-1] if k == 0 else tons; lum = s @ np.array([.3, .59, .11]); cx, cy = (CX_ - x0 + 1) * 3, (CY_ - y0) * 3
    an = np.arctan2(D.yy - cy, D.xx - cx); d = np.hypot(D.xx - cx, D.yy - cy); ra = np.sin(an * 23 + 5 * np.sin(an * 5 + k)) + .6 * np.sin(an * 41 + 2 * k); z = np.where(ra > .75 - d / 420, 2, 1); z = np.where(d < 34 + 9 * np.sin(an * 8 + k) + 4 * k, 3, z)
    o = np.array(tons, np.uint8)[z]; e = np.array(tons, np.uint8)[np.digitize(lum, [52, 96, 150])]; o[q] = e[q]; b = D.nd.binary_dilation(q, iterations=2) & ~q; o[b] = tons[0]
    for i in range(3): C.etoile(o, cx, cy, 20 + 14 * k, 34 - 8 * i, [tons[3]] * 7, axe=-.6 + .8 * i)
    dx = (4, -3, 2, -1, 0)[k]; return o[:, np.clip(np.arange(L) - dx, 0, L - 1)]


SECOUSSES = [(reel(POSE), .45, (0, 1)), (RCHOC + GROS * C.IMAGE, 1., (-1, .3)), (reel(SOLE), .6, (0, 1)), (RTIR[0], .55, (1, -.2)), (RTIR[1], .4, (1, 0)), (RTIR[2], .55, (1, .2)), (reel(DERAPE), .35, (0, 1)), (RRUGIT, .55, (0, .6)), (RRUGIT + 360, .4, (0, .6))]


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; g = round((r - RCHOC) / C.IMAGE)
    if 0 <= g < GROS: return gros_plan(g)
    F = fonds(); fige = SURSAUT < t < JAILLIT; v = int((reel(SURSAUT) if fige else r) / 130) % 8; a = F['jour'][v].astype(float); som = F['ombre'][v]; marques(a, t)
    # le buisson remue : craquement, puis passage du loup
    b = F['cache'] & (D.yy < 97) & (D.xx > 262); rem = 0
    if CRAC - 60 < t < CRAC + 380 and t < SURSAUT: rem = 1
    if JAILLIT - 40 < t < JAILLIT + 420: rem = 2
    if rem: q = round(rem * math.sin(r / 28)) or 1; X = np.clip(D.xx + q * ((D.yy // 5) % 2 * 2 - 1), 0, L - 1); ok = b & b[D.yy, X]; a[ok] = a[D.yy, X][ok]
    w, e, li = le_loup(t), elodie_a(t), lisa_a(t); vib = (1 if n % 2 else -1) * round(2.4 * (1 - arret)) if arret is not None else 0
    # ombres au sol, un cran plus bas dans chaque rampe
    o = np.zeros((H, L), bool); el = lambda x, y, p, s: np.hypot((D.xx - x) / max(1, p), (D.yy - y) / s) < 1
    ex, ey, ez = e[1], e[2], e[3]; k = 1 - min(.5, ez / 50); o |= el(ex + 2, ey, (29 if e[0] == 'couche' else 24 if e[0] == 'combat0' or 'combat' in e[0] else 20) * k, 5 * k)
    if li: o |= el(li[1] - 5, li[2], 20, 5)
    if w and t < FACE: k = 1 - min(.5, w[5] / 60); o |= el(w[1] + P.CX, w[4] - 1, 66 * k, 10 * k)
    if w and t >= FACE:
        for q in ((213, 124, 62, 11), (192, 138, 26, 6), (140, 122, 17, 5), (256, 130, 22, 6)): o |= el(*q)
    if t < ARRACHE and t > VOL: u = entre(t, VOL, PLANTE); o |= el(EX + (HX - EX) * u, 166 + 5 * u, 9, 2)
    if t < JAILLIT + 170: o &= ~F['cache']
    m = o & ~F['devant'] & (D.yy > 64); a[m] = np.where((a[m] == F['jour'][v][m]).all(1)[:, None], som[m], a[m] * .72)
    lum_oeil = entre(t, CRAC + 330, CRAC + 430) * (t < JAILLIT)
    corps = []
    if w: corps.append((w[4] if t >= JAILLIT + 170 else -1, 'loup'))
    corps.append((ey, 'elodie'))
    if li: corps.append((li[2], 'lisa'))
    if VOL <= t < ARRACHE: corps.append((172, 'hache'))
    mc = np.zeros((H, L), bool); vide = np.zeros((H, L, 3))
    for _, q in sorted(corps):
        if q == 'loup':
            derriere = a.copy() if t < JAILLIT + 170 else None; mw = C.poser(a, w[0], w[1] + vib, w[2])
            if derriere is not None: c = F['cache']; a[c] = derriere[c]; mw &= ~c
            mc |= mw
            for i, f in enumerate(FLECHES):
                if t >= f:
                    x, y = fin_fleches(t)[i]; j = round(1.6 * math.exp(-(r - RTIR[i]) / 90) * math.cos(r / 11)); fleche(a, x + vib, y, 18, (156, 168, 146)[i] + 5 * j)
        elif q == 'elodie':
            im, rep = A.elodie(e[0], e[4]); mc |= C.poser(a, im, round(ex) - 80 + (vib if abs(t - CHOC) < 40 else 0), round(ey - ez) - 98)
        elif q == 'lisa': im, rl = A.lisa(li[0]); mc |= C.poser(a, im, round(li[1]) - A.CENTRE_L, round(li[2]) - A.SOL_L)
        else:
            u = entre(t, VOL, PLANTE)
            if u < 1: x, y, an = CX_ - 8 + (HX - CX_ + 6) * u, CY_ + (HY - 13 - CY_) * u - 4 * 46 * u * (1 - u), -80 - 45 * int(u * 17)
            else: x, y, an = HX - 2, HY - 13, 75 + round(10 * math.exp(-(t - PLANTE) / 170) * math.sin((t - PLANTE) / 24))
            im = A.hache_seule(an).copy(); y0 = round(y) - 36
            if u == 1: im[HY + 1 - y0:] = 0
            C.poser(a, im, round(x) - 36, y0)
    # yeux dans le buisson
    if lum_oeil:
        a[np.hypot((D.xx - 286) / 13, (D.yy - 76) / 7) < 1] = hx('0b1a22')
        for x, s in ((280, 1), (292, -1)):                    # deux fentes d'ambre, inclinées vers le museau
            for i in range(-3, 4):
                for j in range(-2, 3):
                    if abs(j - s * i / 3) < (1.6 if abs(i) < 2 else .8) * lum_oeil: C._pt(a, x + i, 76 + j, hx('ffc42e') if j < 1 else hx('e07a1e'))
            C._pt(a, x, 76, NOIR); C._pt(a, x, 75, NOIR)
    effets(a, t, r, w, e, li, mc)
    dv = F['devant']; a[dv] = F['jour'][v][dv]; vie(a, reel(SURSAUT) if fige else r)
    if RUGIT <= t < FIN - 300:                              # rugissement : traits qui partent de la gueule
        rd = random.Random(int(r / 66)); gx, gy = 168, 88
        for i in range(26):
            an = rd.uniform(0, 2 * math.pi); d0 = rd.uniform(62, 96); l = rd.uniform(8, 30)
            for j in range(int(l)): 
                X, Y = gx + math.cos(an) * (d0 + j) * 1.25, gy + math.sin(an) * (d0 + j) * .8
                if 0 <= Y < H and 0 <= X < L and not mc[int(Y), int(X)]: C._pt(a, X, Y, (244, 250, 214))
    dx, dy = C.secousse(r, SECOUSSES); 
    if dx or dy: a = a[np.clip(np.arange(H) - dy, 0, H - 1)][:, np.clip(np.arange(L) - dx, 0, L - 1)]
    bulle(a, 'Elooo !!!', 78, 62, (round(li[1]) + 14 if li else 0, 90), r - reel(CRI), reel(BIEN) - reel(CRI) - 330, True)
    bulle(a, 'Je vais bien', 150, 150, (99, 145), r - reel(BIEN), reel(ARRACHE) - reel(BIEN) - 60, False)
    return np.uint8(np.clip(a, 0, 255))


def effets(a, t, r, w, e, li, mc):
    q = lambda x: r - reel(x)
    feuilles(a, 292, 70, q(CRAC), 9, 1, .7); feuilles(a, 288, 72, q(JAILLIT), 46, 2, 1.5)
    if CRAC - 40 < t:                                          # un oiseau s'enfuit
        u = q(CRAC) / 1100
        if 0 < u < 1 and OIS: clairiere.oiseau(a, round(268 - 150 * u), round(52 - 60 * u), OIS[int(r / 80) % len(OIS)], True)
    for i in (0, 1, 2): C.poussiere(a, LX0 - 30 + 34 * i, EY + 1, q(POSE) - 30 * i, (-1, 1, 1)[i], 1.2, 560, i)
    n = q(CHOC) - GROS * C.IMAGE
    if n >= 0:
        C.lumiere(a, CX_, CY_, 70, (120, 90, 50), .8 * max(0, 1 - n / 200), masque=mc); C.anneau(a, EX, EY + 1, n, 110, 420, BLANC, .16, 1, 1); C.etoile(a, CX_, CY_, n, 17, BLANC, axe=-.7, duree=150)
        C.etincelles(a, CX_, CY_, n, 2.7, 26, 1.3, .42, 620, C.FEU, 5, EY + 4); C.etincelles(a, CX_, CY_, n, -1.8, 14, 1.4, .3, 420, C.ACIER, 6, EY + 4); C.poussiere(a, EX - 12, EY + 1, n, -1, 1.5, 620, 7); C.poussiere(a, EX + 4, EY + 1, n, 1, 1.1, 560, 8)
    if VOL < t < SOLE:                                          # lignes de vitesse derrière elle
        rd = random.Random(int(r / 50))
        for i in range(7): y = e[2] - e[3] - 8 - rd.uniform(0, 26); x = e[1] + 22 + rd.uniform(0, 10); [C._pt(a, x + j, y, (244, 246, 220)) for j in range(rd.randrange(10, 30))]
    for k in range(5): C.poussiere(a, 62 - 5 * k, 168, q(SOLE) - 50 * k, (1, -1)[k % 2], 1.5 - .15 * k, 640, 20 + k)
    C.poussiere(a, HX, HY, q(PLANTE), 1, .7, 420, 30); C.poussiere(a, HX, HY, q(PLANTE), -1, .7, 420, 31); C.etincelles(a, HX, HY - 1, q(PLANTE), -1.57, 8, 1.3, .16, 280, C.ACIER, 5, HY)
    for k in range(4): C.poussiere(a, LX0 + 18 - 16 * k, EY, q(COURSE + 110 * k), 1, 1.1, 460, 40 + k)
    C.poussiere(a, 214, EY - 1, q(BOND), 1, 1.4, 520, 50)
    for i, f in enumerate(FLECHES):                           # vol : trois images, puis l'impact
        x, y = fin_fleches(max(t, f))[i] if t >= f else fin_fleches(TIR - 1)[i]; u = (f - t) / 110
        if 0 < u <= 1: X, Y = x + (-20 - x) * u, y + (150 - y) * u; fleche(a, X, Y, 24, 180 - math.degrees(math.atan2(150 - y, x + 20)) , False); [C._pt(a, X - 26 - j, Y + (26 + j) * (150 - y) / (x + 20), (250, 252, 230)) for j in range(34)]
        s = r - RTIR[i]
        if 0 <= s < 500: C.etoile(a, x, y, s, 10, BLANC, axe=.2, duree=100); C.etincelles(a, x, y, s, .3 - math.pi, 9, 1.6, .2, 320, [hx('5a3020'), hx('7a4426'), hx('9a5a30'), hx('b8783e'), hx('d8a060'), hx('f0c890'), hx('fff0c8')], 60 + i)
    for k in range(4): C.poussiere(a, 160 + 14 * k, 154, q(DERAPE) - 60 * k, (1, -1)[k % 2], 1.3, 560, 70 + k)
    for k in range(5): t0 = COURT + 200 + 152 * k; C.poussiere(a, elan(t0) - 8, 147 - 2 * k, q(t0), -1, .6, 360, 80 + k)
    C.poussiere(a, 58, 135, q(FREINE), 1, 1., 460, 90)
    C.poussiere(a, HX, HY, q(ARRACHE), 1, 1., 480, 91); C.poussiere(a, HX, HY, q(ARRACHE), -1, .8, 480, 92); C.etincelles(a, HX, HY - 2, q(ARRACHE), -1.4, 12, 1., .24, 480, [*C.TERRE, *C.TERRE[-1:] * 3], 93, HY + 3)
    s = q(ARRACHE + 230)
    if 0 <= s < 130: C.croissant(a, 97, HY - 30, 34, -2.2, -.3, 7, C.ACIER, u=s / 135)
    s = q(ARRACHE + 420)
    if 0 <= s < 240: C.etoile(a, 17 + A.elodie('combat0')[1]['tranchant'][0], HY - 98 + A.elodie('combat0')[1]['tranchant'][1], s, 8, C.ACIER, duree=240)
    for k in range(3): C.poussiere(a, 190 + 24 * k, 138 - 4 * k, r - RRUGIT - 40 * k, (-1, 1)[k % 2], 1.2, 620, 95 + k)


elan = lambda t: lisa_a(t)[1] + 0
OIS = [n for n in clairiere.OISEAUX if 'vol' in n] or list(clairiere.OISEAUX)


def palette(im):
    e = [np.asarray(i)[::2, ::2].reshape(-1, 3) for i in im[::9]] + [np.asarray(im[-1])[::2, ::2].reshape(-1, 3)] * 2 + [gros_plan(2)[::2, ::2].reshape(-1, 3)] * 2; s = [A.elodie('combat0')[0], A.lisa('vise0')[0], profil('gronde0')[0], face(1., 0)]; m = np.concatenate([v[v[..., 3] > 0][:, :3] for v in s]); e = np.concatenate(e + [m] * 6); e = e[:len(e) // 160 * 160].reshape(-1, 160, 3)
    p = Image.fromarray(e).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0); return [np.asarray(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB')) for i in im]


def planche(im, chemin):
    c = Image.new('RGB', (L * 16, H * math.ceil(len(im) / 16)))
    for k, i in enumerate(im): c.paste(Image.fromarray(i), (k % 16 * L, k // 16 * H))
    c.save(chemin, lossless=True, method=4, quality=90)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); fonds(); print('%d images, %.1f s' % (len(TABLE), len(TABLE) * C.IMAGE / 1000), 'contact', (round(CX_), round(CY_)), 'loup', LX0, 'levé de', LEVE)
    if len(sys.argv) > 2:
        l = [min(len(TABLE) - 1, int(np.searchsorted(T_, float(v))) + (GROS if float(v) == CHOC + 1 else 0)) for v in sys.argv[2:]]
        with Pool(4) as p: res = p.map(image, l)
        c = Image.new('RGB', (L * 3, H * math.ceil(len(res) / 3)))
        for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % 3 * L, k // 3 * H))
        c.resize((c.width * 2, c.height * 2), 0).save(os.path.join(out, 'controle.png')); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=8)
    im = palette(im); ph = [max(i for i, q in enumerate(PHASES) if t >= q[0]) for t, _ in TABLE]; N = 'attaque-loup'
    Image.fromarray(im[-1]).resize((L * 6, H * 6), 0).save(f'{out}/{N}-fin.png'); Image.fromarray(im[round(RCHOC / C.IMAGE) + 2]).resize((L * 6, H * 6), 0).save(f'{out}/{N}-impact.png')
    json.dump({'phases': [q[1:] for q in PHASES], 'images': ph, 'choc': round(RCHOC / C.IMAGE) + 2}, open(f'{out}/{N}.json', 'w'), ensure_ascii=False)
    l = [Process(target=C.enregistrer, args=(im, f'{out}/{N}.webp', 2)), Process(target=planche, args=(im, f'{out}/{N}-planche.webp'))]; [p.start() for p in l]; [p.join() for p in l]
