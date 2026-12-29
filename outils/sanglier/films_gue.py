"""Le sanglier au gué (chapitre 2, scène 2), scènes animées de 560 x 308 à 30 images par seconde :
sort : il sort des roseaux ;  cerf : le grand cerf le prend par le flanc (baume donné) ;  approche : le cerf baisse la tête vers Elodie ;
lisa : Elodie tombe à l'eau, Lisa repousse la bête à main nue (baume gardé).
Usage : python3 films_gue.py nom dossier [instants à contrôler…]   (sans instants : planches WebP dans le dossier)"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
from scipy import ndimage as nd
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'cerf'), os.path.join(ICI, '..', 'gue')]
_a, sys.argv = sys.argv, sys.argv[:1]
import choix_cerf as CC, gue as G, sanglier as P
sys.argv = _a
A, C, K, Q, entre, lisse, VERT, IMAGE = CC.A, CC.C, CC.K, CC.Q, CC.entre, CC.lisse, CC.VERT, CC.C.IMAGE
X0, Y0, L, H, SX, SY = G.X0, G.Y0, G.L, G.H, G.SX, G.SY; HF = 308
EAU = G.EAU; ECUME = [tuple(EAU[i]) for i in (1, 2, 3, 4, 5, 6, 6)]; MAL = P.MAL
S7 = tuple((x, y) for x, y, _ in G.PIERRES)                 # S7[4] : la pierre d'Elodie ; S7[7] : celle de Lisa
EX, EY = S7[4]; EY += 1
A.POSES_E.update({
    'g_glisse': dict(bassin=(-2, 4), penche=-6, tete=(-1, 1), pieds=((50, 7, -25), (33, 0, 10)), bout=(26, 34), angle=150, glisse=3, devant=False, libre=(49, 24), cheveux=(60, 25, 2)),
    'g_lutte0': dict(bassin=(0, 2), penche=2, tete=(0, 1), pieds=((44, 0, 0), (28, 0, 0)), bout=(33, 24), libre=(56, 29), cheveux=(112, 12, 1), nue=True),
    'g_lutte1': dict(bassin=(0, 5), penche=0, tete=(-1, 1), pieds=((44, 0, 0), (28, 0, 0)), bout=(29, 32), libre=(54, 24), cheveux=(100, 15, 2), nue=True),
    'g_accroche0': dict(bassin=(1, 4), penche=5, tete=(0, 1), pieds=((44, 0, 0), (28, 0, 0)), bout=(50, 36), libre=(57, 34), cheveux=(100, 12, 0), nue=True), 'g_accroche1': dict(bassin=(1, 5), penche=5, tete=(0, 1), pieds=((44, 0, 0), (28, 0, 0)), bout=(50, 36), libre=(57, 34), cheveux=(103, 12, .7), nue=True),
})
_g = dict(pieds=((47, 0, 0), (24, 0, 0)), autre=True)
A.POSES_L.update({
    'g_saut': dict(bassin=(0, 2), penche=5, pieds=((52, 9, -15), (22, 11, 45)), arc=(52, 36), incl=38, tire=(25, 36), vent=1.8, phase=1),
    'g_recoit': dict(bassin=(0, 6), penche=3, pieds=((46, 0, 0), (25, 0, 10)), arc=(52, 38), incl=30, tire=(28, 38), vent=.8, phase=2),
    'g_pousse0': dict(_g, bassin=(1, 5), penche=5, arc=(57, 28), incl=70, tire=(20, 42), vent=1.6, phase=1), 'g_pousse1': dict(_g, bassin=(0, 6), penche=4, arc=(57, 28), incl=70, tire=(20, 42), vent=1.9, phase=2.4),
    'g_chasse': dict(_g, bassin=(3, 3), penche=7, arc=(59, 28), incl=70, tire=(20, 40), vent=2.2, phase=3),
    'g_main0': dict(_g, bassin=(0, 1), penche=1, pieds=((42, 0, 0), (29, 0, 0)), arc=(50, 33), incl=64, tire=(26, 42), vent=.3, phase=0), 'g_main1': dict(_g, bassin=(0, 1), penche=2, pieds=((42, 0, 0), (29, 0, 0)), arc=(50, 34), incl=64, tire=(26, 42), vent=.3, phase=1.4),
})


# ---------- l'eau ----------
def dans_eau(a, im, cx, sol, x, y, fond, n, miroir=False, dx=0):
    """Pose un sprite dont `fond` pixels sont sous l'eau ; (x, y) = aplomb et ligne d'eau. Rend le masque de ce qui dépasse."""
    if miroir: im = im[:, ::-1]; cx = im.shape[1] - 1 - cx
    im = im.copy(); fl = sol - round(fond); ox, oy = round(x) - cx + X0 + dx, round(y) - fl + Y0
    if fond > 0:
        for j in range(1, 6):                               # juste sous la surface, on devine le corps
            if fl + j < im.shape[0]: v = im[fl + j, :, 3] > 0; v &= (np.arange(im.shape[1]) + j * 2 + n) % (2 + j) != 0; im[fl + j, :, :3] = im[fl + j, :, :3] * .35 + EAU[1] * .55; im[fl + j, :, 3] = v * 255
        im[fl + 6:, :, 3] = 0
    m = C.poser(a, im, ox, oy)
    if fond > 0 and 0 < fl < im.shape[0]:
        l = np.nonzero(im[max(0, fl - 1), :, 3])[0]
        if len(l):
            l = np.unique(np.concatenate([l, l[:1] - 1, l[:1] - 2, l[-1:] + 1, l[-1:] + 2]))
            for i in l:                                      # collier d'écume
                h = math.sin(i * .9 + n * .8) + math.sin(i * .37 - n * .5); C._pt(a, ox + i, oy + fl + (h > .4), EAU[6]); C._pt(a, ox + i, oy + fl + 1 + (h > .4), EAU[6 if h > -.4 else 5])
                if h > 1.1: C._pt(a, ox + i, oy + fl - 1, EAU[6])
            for c, i in ((-1, l[0]), (1, l[-1])):            # le sillage descend le courant
                for j in range(14):
                    if (j - n) % 6 < 4: C._pt(a, ox + i + c * j * .5, oy + fl + 2 + j * .8, EAU[6 if j < 6 else 5]); C._pt(a, ox + i + c * j * .5 + 1, oy + fl + 2 + j * .8, EAU[5])
        m[oy + fl:] = False
    return m


def gerbe(a, x, y, age, force=1., g=1, sens=0.):
    """Gerbe d'eau : une couronne de lames blanches qui monte en 0,2 s, retombe en gouttes, et un rond qui s'élargit."""
    if not 0 <= age < 900: return
    x += X0; y += Y0; r = random.Random(g); u = age / 260
    if u < 1.9:                                             # le bourrelet d'écume, puis des langues courbes qui s'ouvrent en corolle
        W, h0 = (15 + 9 * min(1, u)) * force, 9 * force * math.sin(math.pi * min(1, u / 1.9) ** .6)
        for i in range(-int(W), int(W) + 1):
            h = h0 * math.sqrt(max(0, 1 - (i / W) ** 2)) * (.72 + .28 * math.sin(i * .9 + g) + .2 * math.sin(i * .37 + g * 2))
            for j in range(int(h) + 1): C._pt(a, x + i, y - j, EAU[6 if j > h * .45 else 5 if (i + j) % 5 else 4])
        for i in range(int(6 + 5 * force)):
            q = r.uniform(-1, 1); vie = r.uniform(.75, 1.); k = min(1, u / 1.9 / vie); ht = (15 + 23 * r.random() * (1 - .55 * abs(q))) * force * math.sin(math.pi * k ** .55); w = (1.6 + 1.8 * r.random()) * min(1.5, force); p = q * .95 + sens * .6; N = int(ht)
            for j in range(N):
                v = j / max(1, N); e = w * (1 - v) ** .7 * (1 + .25 * math.sin(j * .9 + i)); X = x + q * 13 * force + p * 13 * force * v * v + p * 5 * v
                if v > .72 and k > .45 and (j + i) % 3 == 0: continue      # la pointe se défait
                for z in range(-round(e), round(e) + 1): C._pt(a, X + z, y - j, EAU[6 if z <= 0 or v > .55 else 5 if z < e - .6 else 3])
            C._pt(a, x + q * 13 * force + p * (13 * force + 7), y - ht - 2, EAU[6]); C._pt(a, x + q * 13 * force + p * (13 * force + 7) + 1, y - ht - 2, EAU[5])
    for i in range(int(26 * force)):                         # les gouttes
        g_ = -math.pi / 2 + r.uniform(-1.05, 1.05) + sens * .5; w = r.uniform(.08, .25) * force ** .6; X, Y = x + math.cos(g_) * w * age, y + math.sin(g_) * w * age + .00034 * age * age
        if Y < y + 4: C._pt(a, X, Y, EAU[6]); C._pt(a, X, Y + 1, EAU[5 if i % 2 else 6]); i % 3 == 0 and C._pt(a, X + 1, Y, EAU[6])
    C.anneau(a, x, y, age, int(34 * force) + 6, 620, ECUME, .24, 1, g)


_f = {}
def prepare():
    for n in range(16):
        im = G.gue(n)[:HF]; z = np.full((H, L, 3), -1.); G.roseaux(z, n, ((236, 127, 12, 30), (250, 136, 22, 40), (268, 145, 24, 45), (222, 118, 9, 22), (211, 110, 6, 15), (82, 126, 8, 19), (68, 134, 10, 24), (98, 113, 5, 12))); z = z[:HF]
        _f[n] = im, z, z[..., 0] >= 0
def ombre(a, x, y, l, h=4): m = np.hypot((SX[:HF] - x) / l, (SY[:HF] - y) / h) < 1; a[m] *= np.array([.6, .6, .74])


# ---------- les acteurs ----------
FS, FC = .9, .82                                            # tailles du sanglier et du cerf (Théo, 28/12 : « trop gigantesque »)
def reduire(im, rep, f, cx, sol):
    """Sprite réduit autour de son aplomb (cx, sol) sans flou : chaque pixel prend la couleur la plus présente, le trait sombre gagne au bord, les bois fins restent entiers."""
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w]; o = np.linspace(-.4, .4, 5); S = []
    for j in o:
        for i in o: S.append(im[np.clip(np.round(sol + (y - sol + j) / f), 0, h - 1).astype(int), np.clip(np.round(cx + (x - cx + i) / f), 0, w - 1).astype(int)])
    S = np.stack(S).astype(int); op = S[..., 3] > 0; plein = op.sum(0) >= 11; code = np.where(op, (S[..., 0] << 16) + (S[..., 1] << 8) + S[..., 2], -1)
    votes = np.stack([((code == c) & op).sum(0) for c in code]); lum = S[..., :3].sum(3); votes = votes + np.where(lum < 90, 1.5, 0) - np.where(op, 0, 99); k = votes.argmax(0); out = np.take_along_axis(S, k[None, ..., None], 0)[0]; out[..., 3] = plein * 255; out[~plein] = 0
    e = plein & ~nd.binary_erosion(plein, border_value=1); q = (np.where(op, lum, 999).min(0) < 90) & e; som = np.where(op, lum, 999).argmin(0); c = np.take_along_axis(S, som[None, ..., None], 0)[0]; out[q, :3] = c[q, :3]
    z = lambda v: (cx + (v[0] - cx) * f, sol + (v[1] - sol) * f, *v[2:]) if isinstance(v, tuple) and len(v) > 1 and not isinstance(v[0], tuple) else v
    return np.uint8(out), {a: z(v) for a, v in rep.items()}


_s = {}
def bete(nom, roule=0):
    if (nom, roule) not in _s:
        im, rep = reduire(*P.pose(**P.POSES[nom]), FS, P.CX, P.SOL)
        if roule: im = np.array(A.tourner(Image.fromarray(im), roule, P.CX, P.SOL - 44 * FS))
        _s[nom, roule] = im, rep
    return _s[nom, roule]


def cerf(nom):
    """Le grand cerf guéri : une tache de poil blanc sur l'épaule, là où était la plaie."""
    if ('c', nom) not in _s:
        im, rep = K.cerf(nom, 0.); im = im.copy(); e = K.POSES[nom].get('epaule', (-27, 62)); x, y = K.CX + e[0] + 7, K.SOL - e[1] + 5
        an = np.arctan2(K.yy - y, K.xx - x); d = np.hypot((K.xx - x) / 8.5, (K.yy - y) / 6.5) * (1 + .16 * np.sin(an * 3 + 1) + .14 * np.sin(an * 7)); m = (d < 1) & (im[..., 3] > 0); lum = im[..., :3].sum(2)
        for c, v in ((P.hx('fffdf4'), d < .72), (P.hx('dcd0bc'), d >= .72)): im[m & v, :3] = c
        im[m & ((K.xx + 2 * K.yy) % 7 == 0) & (d > .35), :3] = P.hx('e8dccc'); _s['c', nom] = reduire(im, rep, FC, K.CX, K.SOL)
    return _s['c', nom]


def fille(a, qui, nom, x, y, n, z=0, expr=None, miroir=False, fond=0, dx=0):
    im, rep = (A.elodie if qui == 'E' else A.lisa)(nom, expr); cx, sol = (80, 98) if qui == 'E' else (A.CENTRE_L, A.SOL_L)
    if not fond: ombre(a, x + 1, y, 17 * (1 - min(.5, z / 40)), 3.4)
    m = dans_eau(a, im, cx, sol, x, y - z, fond, n, miroir, dx); w = im.shape[1]
    return m, {k: ((round(x) - (w - 1 - cx) + w - 1 - v[0]) if miroir else round(x) - cx + v[0], round(y - z) - sol + round(fond) + v[1]) for k, v in rep.items() if isinstance(v, tuple) and len(v) == 2 and not isinstance(v[0], tuple)}


def branches(a, x, y, age, n=12, g=3):
    """Roseaux brisés qui volent."""
    r = random.Random(g); u = age / 900
    if not 0 <= u < 1: return
    for i in range(n):
        w = r.uniform(-.16, .02); X = x + X0 + r.uniform(-8, 18) + w * age; Y = y + Y0 - r.uniform(8, 40) - r.uniform(.05, .15) * age + .0003 * age * age; t = r.random() * 6 + age / 90
        if Y < y + Y0 + 8: [C._pt(a, X + k * math.cos(t), Y + k * .7 * math.sin(t), G.rgb('34603a 94b458 ccd884')[(k + i) % 3]) for k in range(-3, 4)]


def saut(t, t0, t1, p, q, h):
    u = entre(t, t0, t1); return p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, 4 * h * u * (1 - u)


def gros(k, corps, m, devant, centre, tons, axe, haut=-2):
    """Le choc vu de près, en quatre tons ; première image en négatif."""
    lw, hh = L // 3 + 1, -(-HF // 3); x0, y0 = min(L - lw, max(0, round(centre[0] + X0) - lw // 2)), min(HF - hh, max(0, round(centre[1] + Y0) - hh // 2 + haut)); z = lambda v: v[y0:y0 + hh, x0:x0 + lw].repeat(3, 0).repeat(3, 1)[:HF, :L]
    c, q, d_ = z(corps), z(m), z(devant); tons = tons[::-1] if k == 0 else tons; t4 = np.array(tons, np.uint8); lum = c @ np.array([.3, .59, .11]); cx, cy = round((centre[0] + X0 - x0) * 3), round((centre[1] + Y0 - y0) * 3); yy, xx = np.mgrid[0:HF, 0:L]; an, d = np.arctan2(yy - cy, xx - cx), np.hypot(xx - cx, yy - cy)
    ra = np.sin(an * 23 + 5 * np.sin(an * 5 + k)) + .6 * np.sin(an * 41 + 2 * k); v = np.where(ra > .75 - d / 520, 2, 1); v = np.where(d < 40 + 12 * np.sin(an * 8 + k) + 5 * k, 3, v); o = t4[v]
    f = t4[np.digitize(lum, [50, 92, 140])]; b = nd.binary_dilation(q, iterations=2) & ~q; o[q] = f[q]; o[b] = tons[0]; net = o.copy()
    for i in range(3): C.etoile(o, cx, cy, 20 + 14 * k, 58 - 12 * i, [tons[3]] * 7, axe=axe + .8 * i)
    o[nd.binary_dilation(d_, iterations=3)] = tons[0]; o[d_] = net[d_]
    r = random.Random(k)
    for i in range(46): g, w = r.uniform(-math.pi, 0), r.uniform(40, 230); X, Y = cx + w * math.cos(g), cy + 60 + w * .8 * math.sin(g); [C._pt(o, X + i_, Y + j_, tons[3]) for i_ in range(3) for j_ in range(3 + i % 3)]
    return o[:, np.clip(np.arange(L) - (5, -4, 3, -2, 0)[k], 0, L - 1)]


# ---------- la sortie des roseaux ----------
HAUTS = ((290, 148, 17, 62), (306, 153, 20, 70), (324, 149, 22, 74), (342, 154, 22, 72), (360, 150, 20, 74), (378, 154, 18, 66), (394, 150, 13, 56))
def hauts(a, n, tremble=0., couches=False):
    """Le grand massif de roseaux de la rive droite, où la bête se cache ; couchés, il n'en reste que des chaumes."""
    if couches: G.roseaux(a, n, [(x, y, nb // 2, 11) for x, y, nb, h in HAUTS], 12); return
    z = np.full((H, L, 3), -1.); G.roseaux(z, n, HAUTS, 12); z = z[:HF]; ys, xs = np.nonzero(z[..., 0] >= 0); u = np.clip((Y0 + 152 - ys) / 70, 0, 1); X = np.clip(xs + np.round(tremble * u ** 1.5 * np.sin(xs / 9.)).astype(int), 0, L - 1); a[ys, X] = z[ys, xs]


class Film:
    temps = C.Temps(); grand = None; table_ = None
    def T(s):
        if s.table_ is None: s.table_ = s.temps.table(s.FIN); s.t_ = np.array([q[0] for q in s.table_])
        return s.table_
    def R(s, t): s.T(); return float(np.searchsorted(s.t_, t) * IMAGE)
    def secousses(s): return []

    def image(s, i):
        t, arret = s.T()[i]; r = i * IMAGE
        if s.grand is not None:
            k = round((r - s.R(s.grand)) / IMAGE)
            if 0 <= k < 5: return s.gros(k)
        n = int(r / 120) % 16; f = _f[n]; a = f[0].astype(float); vib = 0 if arret is None else (1 if i % 2 else -1) * round(2.4 * (1 - arret))
        s.scene(a, t, r, n, f, vib); dx, dy = C.secousse(r, s.secousses())
        if dx or dy: i_, j_ = np.abs(np.arange(HF) - dy), np.abs(np.arange(L) - dx); a = a[np.minimum(i_, 2 * HF - 2 - i_)][:, np.minimum(j_, 2 * L - 2 - j_)]      # au bord, le décor se replie au lieu de s étirer
        return np.uint8(np.clip(a, 0, 255))


BX, BY = 340, 146                                          # le sanglier, sorti des roseaux
def tache(a, t, r, x, y, f):
    """La magie cherche le sol et ne trouve que de l'eau : un cercle vert qui se défait."""
    if f <= 0: return
    for i in range(3):
        u = (r / 700 + i / 3) % 1; d = np.hypot((SX[:HF] - x) / (18 + 34 * u), (SY[:HF] - y - 2) / (4 + 8 * u)); an = np.arctan2(SY[:HF] - y, SX[:HF] - x); m = (np.abs(d - 1) < .05) & (np.sin(an * 9 + 6 * u + i) > -.6 + 1.7 * u) & (SY[:HF] > y - 3); a[m] = VERT[4 if u < .5 else 3]


class Sort(Film):
    FREMIT, PERCE, SORTI, CRI, FIN = 260, 950, 1500, 1850, 4300
    noms = [('gue-sort', 0, 4300)]; boucle = 3000
    def secousses(s): return [(s.PERCE, .3, (-1, 0)), (s.CRI, .5, (-.6, .4))]
    def scene(s, a, t, r, n, f, vib):
        dedans = t < s.PERCE; u = entre(t, s.PERCE, s.SORTI); x = BX + 26 * (1 - (1 - (1 - u) ** 2) ** 1.) if t > s.PERCE else BX + 26; y = BY + 3 - 3 * u
        p = 'releve' if t < s.PERCE else 'bond' if t < s.PERCE + 170 else f'charge{int(t / 90) % 4}' if t < s.SORTI else 'guette1' if t < s.CRI - 150 else 'guette0' if t < s.CRI else 'secoue' if t < s.CRI + 620 else 'gratte' if int(t / 210) % 5 == 1 else f'guette{int(t / 420) % 2}'
        dx = round(math.sin(r / 22)) if s.CRI <= t < s.CRI + 560 else 0; im = bete(p)[0].copy()
        if dedans: im[..., :3] = im[..., :3] * .22 + np.array([16, 34, 26]); im[:, :P.CX - 56, 3] = 0; im[:, P.CX + 22:, 3] = 0; im[:P.SOL - 45, :, 3] = 0      # une masse sombre derrière les tiges
        else: ombre(a, x + 4, y, 56, 7)
        C.poser(a, im, round(x) - P.CX + X0 + dx, round(y) - P.SOL + Y0)
        hauts(a, n, 5 * math.sin(r / 34) * entre(t, s.FREMIT, s.PERCE) if dedans else 0, not dedans)
        if dedans and t > s.FREMIT + 250:                    # deux yeux vides entre les tiges
            for i in range(-1, 6): C._pt(a, 300 + X0 + i, 125 + Y0 + (i > 2), (255, 255, 255)); C._pt(a, 300 + X0 + i, 126 + Y0 + (i > 2), tuple(MAL[5])); 0 < i < 5 and C._pt(a, 300 + X0 + i, 127 + Y0, tuple(MAL[4]))
        for j in range(6): branches(a, 286 + 18 * j, 150, r - s.PERCE - 25 * j, 14, 23 + j)
        for j in range(4): branches(a, 262 + 9 * j, 140, r - s.PERCE - 60 * j, 9, 3 + j)
        for j in range(3): C.poussiere(a, x + X0 - 30 + 34 * j, y + Y0, r - s.PERCE - 120 * j, -1, 1.2, 520, 8 + j)
        if t > s.CRI + 640 and int(t / 210) % 5 == 1: C.poussiere(a, x + X0 - 18, y + Y0, (t % 210) * 1.5, 1, .8, 460, int(t / 210))
        if s.CRI < t < s.CRI + 620:                          # le souffle : lignes et bave
            q = random.Random(int(r / 50))
            for _ in range(9): g = q.uniform(2.6, 3.7); w = q.uniform(10, 34); [C._pt(a, x - 83 + X0 + (w + j) * math.cos(g), y - 31 + Y0 + (w + j) * .7 * math.sin(g), EAU[6]) for j in range(5)]
        k = int(t / 460) % 2; e = ('arret', None) if t < s.PERCE + 120 else ('c_plante', 'grand') if t < s.CRI + 700 else (f'c_tend{int(t / 300) % 2}', None); fille(a, 'E', e[0], EX, EY, n, expr=e[1])
        tache(a, t, r, EX, EY, t > s.CRI + 1150)
        fille(a, 'L', f'bas{k}' if t < s.PERCE + 200 else 'encoche' if t < s.CRI + 500 else f'vise{int(t / 210) % 4}', S7[7][0], S7[7][1] + 1, n)


# ---------- version 1 : le grand cerf ----------
class Cerf(Film):
    BOND, EAU_, ENTRE, SAUTE, PLONGE, CHOC, TOMBE, DEBOUT, FUIT, CALME, TOURNE, FIN = 420, 760, 880, 1040, 1270, 1700, 2250, 3150, 3650, 3300, 4600, 7000
    temps = C.Temps(arrets=[(CHOC, 230)], ralentis=[(CHOC - 90, CHOC, .5), (CHOC, CHOC + 130, .45)]); grand = CHOC
    noms = [('gue-cerf', 0, 7000)]; boucle = 5400
    XB, XC = 252, 92; YB, YC = 151, 150
    def secousses(s): R = s.R; return [(R(s.EAU_), .5, (0, 1)), (R(s.PLONGE), .4, (0, 1)), (R(s.CHOC) + 5 * IMAGE, 1., (1, -.2)), (R(s.TOMBE), .8, (0, 1))]
    def sanglier(s, t):
        """(pose, x, y, hauteur, fond, bascule, miroir)"""
        e = entre
        if t < s.BOND: return f'charge{1 if int(t / 110) % 2 else 2}' if t > 200 else 'gratte', BX + 6 * e(t, 0, s.BOND), BY, 0, 0, 0, False
        if t < s.EAU_: x, y, z = saut(t, s.BOND, s.EAU_, (BX + 6, BY), (292, s.YB), 20); return 'bond', x, y, z, 22 * e(t, s.EAU_ - 90, s.EAU_), 0, False
        if t < s.CHOC: u = e(t, s.EAU_, s.CHOC); return ('nage0' if int(t / 130) % 2 else 'nage1') if u < .86 else 'frappe', 292 + (s.XB - 292) * u, s.YB, 0, 22 + 3 * math.sin(t / 60), 0, False
        if t < s.TOMBE: u = e(t, s.CHOC, s.TOMBE); return ('touche' if u < .25 else 'vole'), s.XB + 78 * u, s.YB + 2 * u, 84 * u * (1 - u) + 4 * (1 - u), 0 if .02 < u < .8 else 18, (0 if u < .25 else round(20 + 80 * (u - .25) / .75) // 10 * 10), False
        if t < s.DEBOUT: u = e(t, s.TOMBE, s.DEBOUT); return 'vole', s.XB + 78 + 10 * u, s.YB + 2, 0, 34, (100 + 260 * lisse(u)) // 15 * 15 % 360, False
        if t < s.FUIT: return ('releve' if t < s.DEBOUT + 220 else 'secoue'), s.XB + 88 + (math.sin(t / 24) * 1.5 if t > s.DEBOUT + 220 else 0), s.YB + 2, 0, 20, 0, False
        u = e(t, s.FUIT, s.FUIT + 1100); return f'charge{int(t / 75) % 4}', s.XB + 88 + 250 * u ** 1.25, s.YB - 6 * u, 0, max(0, 20 - 70 * u), 0, True
    def cerf(s, t):
        """(pose, x, y, hauteur, fond, miroir)"""
        e = entre; k = f'charge{int(t / 70) % 4}'
        if t < s.SAUTE: return k, -92 + 78 * e(t, s.ENTRE, s.SAUTE), 146, 0, 0, True
        if t < s.PLONGE: x, y, z = saut(t, s.SAUTE, s.PLONGE, (-14, 146), (40, s.YC), 20); return 'charge0', x, y, z, 26 * e(t, s.PLONGE - 70, s.PLONGE), True
        if t < s.CHOC: u = e(t, s.PLONGE, s.CHOC); return (k if u < .8 else 'coup0'), 40 + (s.XC - 40) * u, s.YC, 3 * abs(math.sin(t / 80)), 28, True
        if t < s.CHOC + 420: u = e(t, s.CHOC, s.CHOC + 420); return ('coup0' if u < .3 else 'secoue2'), s.XC + 56 * (1 - (1 - u) ** 2), s.YC, 0, 28, True
        if t < s.CALME: return ('freine' if t < s.CHOC + 800 else 'dresse'), 148 + 4 * e(t, s.CHOC + 420, s.CHOC + 900), s.YC, 0, 30, True
        if t < s.FUIT + 150: return f'retourne{"1" if int(t / 420) % 2 else ""}', 152, s.YC, 0, 32, True
        if t < s.FUIT + 650: u = e(t, s.FUIT + 150, s.FUIT + 650); return k, 152 + 40 * u, s.YC, 3 * abs(math.sin(t / 80)), 30, True      # il la chasse sur quelques pas
        if t < s.TOURNE: return 'dresse' if t < s.TOURNE - 120 else 'retourne', 192, s.YC, 0, 32, True
        if t < s.TOURNE + 260: return 'charge3', 200, s.YC, 9 * math.sin(math.pi * e(t, s.TOURNE, s.TOURNE + 260)), 26, t < s.TOURNE + 110
        return ('part1' if t < s.TOURNE + 420 else 'dresse' if int(t / 640) % 2 else 'debout1'), 222, s.YC, 0, 32, False
    def lisa(s, t):
        x, y = S7[7][0], S7[7][1] + 1; X, Y = S7[8][0], S7[8][1] + 1
        if t < s.BOND: return f'vise{int(t / 210) % 4}', x, y, 0, False
        if t < s.EAU_ + 40: return ('g_saut' if s.BOND + 60 < t < s.EAU_ - 60 else 'g_recoit'), *saut(t, s.BOND + 60, s.EAU_ - 60, (x, y), (X, Y), 14), False
        if t < s.EAU_ + 260: return 'g_recoit', X, Y, 0, True
        if t < s.CHOC: return f'vise{int(t / 110) % 4}', X, Y, 0, True
        if t < s.DEBOUT: return 'g_recoit', X, Y, 0, t < s.TOMBE - 200
        if t < s.FUIT + 900: return 'vise0' if t < s.FUIT + 150 else f'vise{int(t / 210) % 4}', X, Y, 0, False
        return f'bas{int(t / 620) % 2}', X, Y, 0, True
    def elodie(s, t):
        if t < s.BOND: return f'c_tend{int(t / 300) % 2}', None
        if t < s.EAU_ + 260: return f'c_appuie{int(t / 90) % 2}', None
        if t < s.CHOC + 300: return 'c_retire', 'grand' if t < s.CHOC - 130 else 'ferme'
        if t < s.TOMBE + 300: return 'c_plante', 'grand'
        return f'c_attend{int(t / 520) % 2}' if t > s.TOURNE else f'c_apres{int(t / 480) % 2}', 'grand' if t < s.CALME + 500 else 'clos' if s.TOURNE + 900 < t < s.TOURNE + 1010 else None
    def poser_cerf(s, a, t, n, vib=0):
        p, x, y, z, fond, mi = s.cerf(t)
        if t < s.ENTRE: return None
        im = cerf(p)[0]
        if fond <= 0: ombre(a, x, y, 40, 5)
        return dans_eau(a, im, K.CX, K.SOL, x, y - z, fond * FC, n, mi, vib)
    def poser_sanglier(s, a, t, n, vib=0):
        p, x, y, z, fond, ro, mi = s.sanglier(t); im = bete(p, ro)[0]
        if fond <= 0 and t < s.CHOC or t > s.FUIT + 500: ombre(a, x + 4, y, 52, 6)
        return dans_eau(a, im, P.CX, P.SOL, x, y - z, fond * FS, n, mi, vib)
    def eclabousse(s, a, t, r):
        q = lambda x: r - s.R(x)
        gerbe(a, 262, s.YB, q(s.EAU_), 1.5, 3, -.3); gerbe(a, 306, s.YB, q(s.EAU_ + 60), 1.2, 4)
        for j in range(6): x = 236 - 7 * j; gerbe(a, x, s.YB + 1, q(s.EAU_ + 130 + 125 * j), .62, 20 + j, .4)
        gerbe(a, 78, s.YC, q(s.PLONGE), 1.3, 7, .5)
        for j in range(4): gerbe(a, 104 + 14 * j, s.YC + 1, q(s.PLONGE + 90 + 95 * j), .66, 30 + j, -.5)
    def scene(s, a, t, r, n, f, vib):
        hauts(a, n, 0, True); q = lambda x: r - s.R(x); ce = lambda: s.poser_cerf(a, t, n, vib if vib and t >= s.CHOC else 0); sa = lambda: s.poser_sanglier(a, t, n, vib)
        if t < s.TOMBE: sa(); ce()
        else: ce(); sa()
        s.eclabousse(a, t, r)
        n1 = q(s.CHOC) - 5 * IMAGE
        if n1 >= 0:
            x, y = s.contact; C.etoile(a, x + X0, y + Y0, n1, 17, Q.BLANC, axe=-.5, duree=150); C.etincelles(a, x + X0, y + Y0, n1, -.8, 26, 1.6, .36, 620, ECUME, 60)
            for j in range(4): gerbe(a, x - 10 + 16 * j, s.YB + 1, n1 - 30 * j, 1.5 - .15 * j, 40 + j, .8)
        for j in range(4): gerbe(a, 318 + 13 * (j - 1.2), s.YB + 3, q(s.TOMBE) - 45 * j, 1.9 - .3 * j, 50 + j, (-.3, .3)[j % 2])
        for j in range(5): gerbe(a, 318 + 14 * (j % 3), s.YB + 4, q(s.TOMBE + 260 + 140 * j), .75, 60 + j)
        for j in range(3): gerbe(a, 316 + 20 * j, s.YB + 1, q(s.FUIT + 60 + 110 * j), .9, 70 + j, -.8)
        for j in range(5): C.poussiere(a, 350 + 34 * j + X0, s.YB - 3 + Y0, q(s.FUIT + 480 + 90 * j), -1, 1.2, 520, 80 + j)
        for j in range(4): gerbe(a, 190 + 12 * j, s.YC + 1, q(s.FUIT + 170 + 120 * j), .7, 95 + j, .5)
        for j in range(3): gerbe(a, 206 + 14 * j, s.YC + 2, q(s.TOURNE + 40 + 50 * j), 1.35 - .2 * j, 90 + j, -.3)
        l = s.lisa(t); fille(a, 'L', l[0], l[1], l[2], n, l[3], miroir=l[4]); e = s.elodie(t); fille(a, 'E', e[0], EX, EY, n, expr=e[1]); tache(a, t, r, EX, EY, t < s.EAU_ + 260)
    def gros(s, k):
        c = np.zeros((HF, L, 3)); m = dans_eau(c, bete('touche')[0], P.CX, P.SOL, s.XB + 50, s.YB + 2, 34 * FS, 3); c[m] = np.where(c[m].sum(1)[:, None] > 330, 60, 10); d = s.poser_cerf(c, s.CHOC - 1, 3); c[d] = np.minimum(255, c[d] * 1.35 + 18); m[Y0 + s.YB:] = False; d[Y0 + s.YC:] = False
        return gros(k, c, m | d, d, (s.contact[0], s.contact[1]), [(14, 30, 52), (30, 92, 120), (124, 212, 216), (250, 255, 244)], -.4, -12)


class Approche(Film):
    """Il baisse la tête vers Elodie ; elle lui touche le museau."""
    PAS_, BAISSE, TOUCHE, FIN = 500, 1300, 2100, 4200
    noms = [('gue-approche', 0, 4200)]; boucle = 2600
    def scene(s, a, t, r, n, f, vib):
        hauts(a, n, 0, True); e = entre; p = ('dresse' if t < s.PAS_ else f'part{int((t - s.PAS_) / 130) % 8}' if t < s.BAISSE else 'remonte1' if t < s.BAISSE + 200 else 'remonte0' if t < s.BAISSE + 420 else f'front{int(t / 640) % 2}')
        x = 222 + (s.XF - 222) * lisse(e(t, s.PAS_, s.BAISSE + 200)); dans_eau(a, cerf(p)[0], K.CX, K.SOL, x, 150, (32 - 4 * e(t, s.PAS_, s.BAISSE)) * FC, n)
        for j in range(3): gerbe(a, 194 + 12 * j, 152, t - s.PAS_ - 200 * j, .45, 5 + j)
        fille(a, 'L', f'bas{int(t / 620) % 2}', S7[8][0], S7[8][1] + 1, n, miroir=True)
        p = f'c_attend{int(t / 520) % 2}' if t < s.BAISSE + 300 else f'c_main{int(t / 420) % 2}' if t < s.TOUCHE else f'c_tient{int(t / 640) % 2}'; m, rep = fille(a, 'E', 'c_tend0' if 0 else p, EX, EY, n, expr='clos' if s.TOUCHE + 900 < t < s.TOUCHE + 1600 else 'grand' if t < s.BAISSE else None)
        for j in range(3):                                   # le souffle chaud
            u = (t - s.BAISSE - 500 - 700 * j) / 700
            if 0 < u < 1:
                for i in range(6): C._pt(a, EX + 26 + X0 - 10 * u - 2 * i, EY - 33 + Y0 - 7 * u + 2 * math.sin(i + j), (240, 248, 244)) if (i + int(u * 8)) % 3 else None


_c = cerf('coup0')[1]['bois']; Cerf.contact = (Cerf.XC + (K.CX - _c[0]), Cerf.YC + 28 * FC - (K.SOL - _c[1])); Cerf.XB = round(Cerf.contact[0] + (P.CX - bete('frappe')[1]['flanc'][0]) + 4)
_c = cerf('front0')[1]['front']; _m = A.elodie('c_tient0')[1]['main2']; Approche.XF = round(EX - 80 + _m[0] + 3 - (_c[0] - K.CX))


# ---------- version 2 : Lisa ----------
class Lisa(Film):
    BOND, EAU_, GLISSE, CHUTE, PART, POSE_, CHOC, CHASSE, ENCOCHE, TIR, RECULE, FUIT, MAIN, FIN = 420, 760, 640, 1010, 560, 1420, 1900, 2750, 2860, 3230, 3450, 3950, 4900, 7000
    temps = C.Temps(arrets=[(CHOC, 230), (TIR, 100)], ralentis=[(CHOC - 90, CHOC, .5), (CHOC, CHOC + 100, .5)]); grand = CHOC
    noms = [('gue-lisa', 0, 7000)]; boucle = 5600; YB = 152; EWX, EWY = 80, 152
    def secousses(s): R = s.R; return [(R(s.EAU_), .5, (0, 1)), (R(s.CHUTE), .3, (0, 1)), (R(s.CHOC) + 5 * IMAGE, .95, (-1, 0)), (R(s.CHASSE), .45, (1, 0)), (R(s.TIR), .55, (1, 0)), (R(s.RECULE) + 200, .5, (0, 1))]
    def sanglier(s, t):
        e = entre
        if t < s.BOND: return f'charge{1 if int(t / 110) % 2 else 2}' if t > 200 else 'gratte', BX + 6 * e(t, 0, s.BOND), BY, 0, 0, False
        if t < s.EAU_: x, y, z = saut(t, s.BOND, s.EAU_, (BX + 6, BY), (296, s.YB), 20); return 'bond', x, y, z, 22 * e(t, s.EAU_ - 90, s.EAU_), False
        if t < s.CHOC: u = e(t, s.EAU_, s.CHOC); return ('nage0' if int(t / 130) % 2 else 'nage1') if u < .93 else 'bute', 296 + (s.XB - 296) * u ** 1.15, s.YB, 0, 22 + (3 * math.sin(t / 60) if u < .9 else 0), False
        if t < s.CHASSE: return 'bute', s.XB - 4 * math.sin(math.pi * e(t, s.CHOC, s.CHASSE)) + int(t / 60) % 2, s.YB, 0, 22, False
        if t < s.TIR: u = e(t, s.CHASSE, s.CHASSE + 260); return ('touche' if u < .8 else 'secoue' if t < s.TIR - 130 else 'frappe'), s.XB + 30 * (1 - (1 - u) ** 2) - 9 * e(t, s.TIR - 130, s.TIR), s.YB, 6 * 4 * u * (1 - u), 22, False
        if t < s.RECULE + 200: u = e(t, s.TIR, s.RECULE + 200); return 'touche', s.XB + 21 + 26 * u, s.YB, 34 * u * (1 - u), 20, False
        if t < s.FUIT: return ('releve' if t < s.RECULE + 340 else 'secoue'), s.XB + 48, s.YB, 0, 20, False
        u = e(t, s.FUIT, s.FUIT + 1250); return f'charge{int(t / 75) % 4}', s.XB + 48 + 300 * u ** 1.25, s.YB - 7 * u, 0, max(0, 20 - 62 * u), True
    def lisa(s, t):
        """(pose, x, y, hauteur, miroir)"""
        p = [(x, y + 1) for x, y in S7]; l = [(s.PART + 290 * j, 7 - j) for j in range(3)]
        if t < s.PART: return f'vise{int(t / 210) % 4}' if t < s.BOND else 'recule', *p[7], 0, t > s.BOND
        for t0, j in l:
            if t < t0 + 290: return ('g_saut' if 40 < t - t0 < 225 else 'g_recoit'), *saut(t, t0 + 40, t0 + 225, p[j], p[j - 1], 13), True
        x, y = p[4]
        if t < s.CHOC - 150: return 'g_recoit', x, y, 0, False
        if t < s.CHASSE: return f'g_pousse{int(t / 90) % 2}', x - 4 * entre(t, s.CHOC, s.CHOC + 300), y, 0, False
        if t < s.ENCOCHE: return 'g_chasse', x + 2, y, 0, False
        if t < s.TIR - 150: return 'encoche', x, y, 0, False
        if t < s.TIR: return 'vise0', x, y, 0, False
        if t < s.RECULE + 150: return 'lache', x, y, 0, False
        if t < s.MAIN: return f'encoche', x, y, 0, False
        return f'g_main{int(t / 560) % 2}', x, y, 0, False
    def elodie(s, t):
        """(pose, x, y, hauteur, fond, expression)"""
        if t < s.BOND: return f'c_tend{int(t / 300) % 2}', EX, EY, 0, 0, None
        if t < s.GLISSE: return f'c_appuie{int(t / 90) % 2}', EX, EY, 0, 0, None
        if t < s.CHUTE: u = entre(t, s.GLISSE, s.CHUTE); return ('g_glisse' if u < .35 else 'vol' if u < .75 else 'vol2'), EX + (s.EWX - EX) * u, EY + (s.EWY - EY) * u, (9 * 4 * u * (1 - u)) - 15 * (.35 <= u < .8), 0 if u < .8 else 14, 'grand' if u < .4 else 'ferme'
        if t < s.CHUTE + 260: return None
        if t < s.CHASSE: return f'g_lutte{int(t / 170) % 2}', s.EWX, s.EWY, 1.5 * math.sin(t / 130), 23, 'ferme' if t < s.CHUTE + 700 else 'grand'
        return f'g_accroche{int(t / 460) % 2}', s.EWX + 2, s.EWY, 0, 21, 'grand' if t < s.FUIT else 'clos' if s.MAIN + 700 < t < s.MAIN + 820 else None
    def poser_sanglier(s, a, t, n, vib=0):
        p, x, y, z, fond, mi = s.sanglier(t); im, rep = bete(p)
        if fond <= 0: ombre(a, x + 4, y, 52, 6)
        m = dans_eau(a, im, P.CX, P.SOL, x, y - z, fond * FS, n, mi, vib)
        if t >= s.TIR: d = rep['flanc'][0] - P.CX - 12; X, Y = x + (-d if mi else d), y - z + fond * FS - (P.SOL - rep['flanc'][1]) - 4; Q.fleche(a, round(X) + X0, round(Y) + Y0, 15, 12 if mi else 168)
        return m
    def poser_lisa(s, a, t, n, dx=0): l = s.lisa(t); return fille(a, 'L', l[0], l[1], l[2], n, l[3], miroir=l[4], dx=dx, expr=None)
    def scene(s, a, t, r, n, f, vib):
        hauts(a, n, 0, True); q = lambda x: r - s.R(x); s.poser_sanglier(a, t, n, vib); e = s.elodie(t)
        gerbe(a, 266, s.YB, q(s.EAU_), 1.5, 3, -.3); gerbe(a, 310, s.YB, q(s.EAU_ + 60), 1.2, 4)
        for j in range(8): gerbe(a, 246 - 9 * j, s.YB + 1, q(s.EAU_ + 130 + 125 * j), .62, 20 + j, .4)
        if e and t >= s.CHUTE: fille(a, 'E', e[0], e[1], e[2], n, e[3], expr=e[5], fond=e[4])
        elif e and t >= s.GLISSE: fille(a, 'E', e[0], e[1], e[2], n, e[3], expr=e[5], fond=max(1, e[4]))
        gerbe(a, s.EWX, s.EWY, q(s.CHUTE - 40), 1.7, 6); gerbe(a, s.EWX + 8, s.EWY, q(s.CHUTE + 60), 1.1, 9)
        for j in range(5): gerbe(a, s.EWX + (-8, 10, 0, 8, -10)[j], s.EWY + 1, q(s.CHUTE + 420 + 230 * j), .42, 100 + j)
        if q(s.CHUTE) > 100:                                 # la hache reste sur la pierre
            z = A.hache_seule(8); C.poser(a, z, 103 - 36 + X0, 162 - 40 + Y0) if t > s.CHUTE else None
        n1 = q(s.CHOC) - 5 * IMAGE; k = int(r / 60)
        for j in range(5): gerbe(a, s.contact[0] + 14 + 13 * j, s.YB + 1, n1 - 40 * j, 1.1 - .1 * j, 40 + j, (-.6, .6)[j % 2])
        for j in range(5): gerbe(a, s.contact[0] + 34 + 11 * (j % 3), s.YB + 1, n1 - 200 - 130 * j, .6, 60 + j)
        m, rep = s.poser_lisa(a, t, n, -vib if t < s.TIR - 1 else 0); 
        if e and t < s.GLISSE: fille(a, 'E', e[0], EX, EY, n, expr=e[5]); tache(a, t, r, EX, EY, True)
        x, y = s.contact
        if n1 >= 0 and t < s.CHASSE:                          # le noir passe du groin à la main
            C.etoile(a, x + X0, y + Y0, n1, 15, Q.BLANC, axe=.1, duree=140); C.anneau(a, x + X0, y + Y0, n1, 46, 320, [tuple(MAL[i]) for i in (0, 1, 2, 3, 4, 5, 5)], .8, 1, 2); u = entre(t, s.CHOC + 80, s.CHASSE - 200); g = random.Random(k)
            for j in range(7):
                X, Y = x + X0 + 16, y + Y0 + (j - 3) * 3
                for i in range(int(34 * u)): X -= 1; Y += .35 * math.sin(i * .5 + j * 2 + k * .7) + (y + Y0 - Y) * .06; C._pt(a, X, Y, MAL[0]); i % 6 == (k + j) % 6 and C._pt(a, X, Y - 1, MAL[4])
        gerbe(a, x + 46, s.YB + 1, q(s.CHASSE), 1.2, 71, .7); gerbe(a, x + 62, s.YB + 1, q(s.CHASSE + 60), 1., 72, .7)
        nt = q(s.TIR)
        if 0 <= nt < 260 and t >= s.TIR: C.etoile(a, x + 44 + X0, y + 5 + Y0, nt, 10, Q.BLANC, axe=0, duree=110); C.etincelles(a, x + 44 + X0, y + 5 + Y0, nt, 0, 10, 1.6, .2, 260, [tuple(MAL[i]) for i in (0, 1, 2, 3, 4, 5, 5)], 77)
        for j in range(4): gerbe(a, s.XB - 10 + 22 * j, s.YB + 2, q(s.RECULE + 180) - 40 * j, 1.5 - .2 * j, 80 + j)
        for j in range(3): gerbe(a, s.XB + 30 + 24 * j, s.YB + 1, q(s.FUIT + 60 + 110 * j), .9, 85 + j, -.8)
        for j in range(5): C.poussiere(a, 350 + 34 * j + X0, s.YB - 4 + Y0, q(s.FUIT + 560 + 90 * j), -1, 1.2, 520, 90 + j)
        if t >= s.MAIN:                                       # trois fils noirs s'échappent de sa main
            for j in range(3):
                u = (t / 1100 + j / 3) % 1; X, Y = s.mainx + X0 + 2 * math.sin(u * 7 + j), s.mainy + Y0 - 15 * u; [C._pt(a, X + .6 * math.sin(i), Y - i, MAL[1 if u < .6 else 2]) for i in range(int(4 * (1 - u)) + 1)]
    def gros(s, k):
        c = np.zeros((HF, L, 3)); m = s.poser_sanglier(c, s.CHOC + 30, 3); d, _ = s.poser_lisa(c, s.CHOC + 30, 3); m[Y0 + s.YB:] = False
        return gros(k, c, m | d, d, s.contact, [(18, 8, 40), (74, 38, 132), (176, 128, 236), (252, 244, 255)], .1)


_m = A.POSES_L['g_pousse0']['arc']; Lisa.contact = (S7[4][0] - 35 + _m[0] + 2, S7[4][1] + 1 - 59 + _m[1] + 5); Lisa.XB = round(Lisa.contact[0] + (P.CX - bete('bute')[1]['groin'][0]) + 1)
_m = A.POSES_L['g_main0']['arc']; Lisa.mainx, Lisa.mainy = S7[4][0] - 35 + min(_m[0], 53), S7[4][1] - 59 + _m[1]

FILMS = dict(sort=Sort(), cerf=Cerf(), approche=Approche(), lisa=Lisa())
def rendre(q): return FILMS[q[0]].image(q[1])
if __name__ == '__main__':
    nom, out = sys.argv[1:3]; S = FILMS[nom]; prepare(); T = S.T()
    if len(sys.argv) > 3:
        l = [min(len(T) - 1, int(np.searchsorted(S.t_, float(v)))) for v in sys.argv[3:]]
        with Pool(4) as p: res = p.map(rendre, [(nom, i) for i in l])
        c = Image.new('RGB', (L * 3, HF * math.ceil(len(res) / 3))); [c.paste(Image.fromarray(q), (k % 3 * L, k // 3 * HF)) for k, q in enumerate(res)]; c.save(f'{out}/{nom}-controle.png'); sys.exit()
    with Pool(4) as p: im = p.map(rendre, [(nom, i) for i in range(len(T))], chunksize=4)
    im = CC.palette([i for i in im], [A.elodie('c_main0')[0], A.lisa('vise0')[0], bete('guette1')[0], cerf('debout1')[0]]); W = 16
    for n, a, b in S.noms:
        i, j = (int(np.searchsorted(S.t_, v)) for v in (a, b)); q = im[i:j]; c = Image.new('RGB', (L * W, HF * math.ceil(len(q) / W))); [c.paste(Image.fromarray(v), (k % W * L, k // W * HF)) for k, v in enumerate(q)]; c.save(f'{out}/{n}.webp', lossless=True, method=4, quality=90)
        print(n, len(q), 'images, boucle à', int(np.searchsorted(S.t_, S.boucle)), os.path.getsize(f'{out}/{n}.webp') // 1024, 'Ko')
