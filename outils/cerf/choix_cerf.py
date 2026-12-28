"""Face au grand cerf : les deux suites du chapitre 1 (demande de Théo, 27/12/2026), plus la course dans le Bosquet.
poids : Elodie le cloue au sol, la terre se fend jusque derrière elle.
doux  : elle pose sa hache et avance les mains vides ; il lui ouvre le bras, puis pose son front contre sa paume (trois planches : doux-1, doux-2, doux-3).
course : elles courent, les troncs défilent (24 images en boucle).
Usage : python3 choix_cerf.py poids|doux|course dossier [instants à contrôler...]   (sans instants : planches WebP)"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'loup')]
if sys.argv[1:2] == ['course']: os.environ['BOSQUET'] = 'course'
import choix_loup as CL
import bosquet as B, cerf as K
A, C, Q, D, hx = CL.A, CL.C, CL.Q, CL.D, CL.hx
L, H, LV, HV = B.L, B.H, B.L - B.X0, B.H - B.Y0          # le décor avec ses débords ; LV, HV : ce qu'on en voit depuis le coin de la scène
entre, lisse, VERT = CL.entre, CL.lisse, CL.VERT
SANG = [hx('5a0c14'), hx('b01c24'), hx('e8483c')]

_epaule = dict(bout=(44, 36), angle=-150, glisse=6, devant=False)
_bas = dict(bout=(31, 43), angle=118, glisse=3, devant=False)      # la hache pend au bout du bras arrière
A.POSES_E.update({
    'c_attend0': dict(_epaule, tete=(1, 1), penche=2, libre=(41, 43), cheveux=(100, 20, 0)), 'c_attend1': dict(_epaule, tete=(1, 1), penche=2, libre=(41, 43), cheveux=(103, 20, .7)),
    'c_plante': dict(_bas, bassin=(0, 5), penche=-1, pieds=((48, 0, 0), (23, 0, 0)), libre=(46, 38), cheveux=(95, 25, 1)),
    'c_tend0': dict(_bas, bassin=(-1, 5), penche=2, pieds=((49, 0, 0), (23, 0, 0)), libre=(57, 30), cheveux=(140, -5, 1), yeux=1), 'c_tend1': dict(_bas, bassin=(-1, 6), penche=2, pieds=((49, 0, 0), (23, 0, 0)), libre=(57, 30), cheveux=(150, -12, 2), yeux=1),
    'c_appuie0': dict(_bas, bassin=(0, 8), penche=5, tete=(0, 1), pieds=((50, 0, 0), (22, 0, 0)), libre=(57, 38), cheveux=(100, 10, 1), jupe=-1, yeux=1), 'c_appuie1': dict(_bas, bassin=(0, 9), penche=6, tete=(0, 1), pieds=((50, 0, 0), (22, 0, 0)), libre=(57, 38), cheveux=(96, 10, 2), jupe=-1, yeux=1),
    'c_retire': dict(_bas, bassin=(-1, 5), penche=-2, pieds=((48, 0, 0), (23, 0, 0)), libre=(47, 33), cheveux=(80, 25, 2)),
    'c_apres0': dict(_bas, bassin=(0, 1), penche=1, tete=(0, 1), pieds=((45, 0, 0), (26, 0, 0)), libre=(45, 38), cheveux=(105, 18, 0)), 'c_apres1': dict(_bas, bassin=(0, 2), penche=1, tete=(0, 1), pieds=((45, 0, 0), (26, 0, 0)), libre=(45, 38), cheveux=(108, 18, .7)),
    'c_pose0': dict(bassin=(0, 7), penche=6, tete=(1, 1), pieds=((47, 0, 0), (24, 0, 20)), bout=(42, 42), angle=20, glisse=8, cheveux=(140, 15, 1)), 'c_pose1': dict(bassin=(1, 12), penche=9, tete=(1, 2), pieds=((49, 0, 0), (20, 0, 55)), bout=(33, 44), angle=8, glisse=8, cheveux=(150, 15, 1)),
    'c_vide': dict(bassin=(1, 11), penche=6, tete=(1, 0), pieds=((49, 0, 0), (20, 0, 55)), bout=(42, 44), libre=(50, 44), cheveux=(130, 15, 1), nue=True),
    'c_main0': dict(bassin=(0, 1), penche=1, pieds=((44, 0, 0), (28, 0, 0)), bout=(31, 42), libre=(55, 35), cheveux=(105, 18, 0), nue=True), 'c_main1': dict(bassin=(0, 2), penche=1, pieds=((44, 0, 0), (28, 0, 0)), bout=(31, 42), libre=(55, 35), cheveux=(108, 18, .7), nue=True),
    'c_pas0': dict(bassin=(1, 1), penche=2, pieds=((49, 3, -12), (27, 0, 15)), bout=(30, 42), libre=(55, 35), cheveux=(118, 15, 1), nue=True), 'c_pas1': dict(bassin=(1, 0), penche=2, pieds=((44, 0, 0), (34, 5, 25)), bout=(30, 42), libre=(55, 35), cheveux=(115, 15, 1.6), nue=True),
    'c_touchee': dict(bassin=(-1, 3), penche=-2, tete=(-1, 1), pieds=((45, 0, 0), (27, 0, 0)), bout=(30, 40), libre=(52, 32), cheveux=(80, 25, 2), nue=True),
    'c_tient0': dict(bassin=(0, 1), penche=2, pieds=((46, 0, 0), (26, 0, 0)), bout=(31, 42), libre=(57, 29), cheveux=(104, 18, 0), nue=True), 'c_tient1': dict(bassin=(0, 2), penche=2, pieds=((46, 0, 0), (26, 0, 0)), bout=(31, 42), libre=(57, 28), cheveux=(107, 18, .7), nue=True),
})
for _k, (_x, _h, _a) in enumerate(((52, 3, -15), (42, 0, 0), (28, 2, 45), (19, 12, 70), (27, 15, 40), (44, 11, 5))):
    _q = ((52, 3, -15), (42, 0, 0), (28, 2, 45), (19, 12, 70), (27, 15, 40), (44, 11, 5))[(_k + 3) % 6]; _s = math.sin(_k * math.pi / 3)
    A.POSES_E[f'c_court{_k}'] = dict(bassin=(0, (1, 2, -1)[_k % 3]), penche=5, pieds=((_x, _h, _a), _q), bout=(45, 35), angle=-152, glisse=6, devant=False, libre=(42 + round(7 * _s), 40 - round(3 * abs(_s))), cheveux=(172 + 10 * _s, 14, _k * 1.05))


def entaille(a, m, t):
    """L'entaille sur l'avant-bras d'Elodie : m = sa main, à l'écran. t = âge en ms."""
    n = round(9 * min(1, t / 160))
    for j in range(n):
        x, y = m[0] - 2 - j, m[1] + round(j * .35); C._pt(a, x, y, SANG[2 if j % 4 == 1 else 1]); C._pt(a, x, y + 1, SANG[0])
    for i, d in enumerate((500, 1500, 2700)):               # trois gouttes, pas plus
        u = (t - d) / 420
        if 0 < u < 1: C._pt(a, m[0] - 5 - i, m[1] + 4 + 24 * u * u, SANG[1]); C._pt(a, m[0] - 5 - i, m[1] + 3 + 24 * u * u, SANG[2])


class Poids:
    PLANTE, RECULE, CHARGE, GEL, PLIE, ECRASE, LONGUE, BAISSE, COUCHE, FIN = 420, 500, 900, 1500, 2350, 2750, 3150, 3850, 4350, 6000
    temps = C.Temps(arrets=[(ECRASE, 200)], ralentis=[(ECRASE, ECRASE + 120, .5)])
    noms = [('cerf-poids', 0, FIN)]; fendu = True

    def cerf(s, t):
        e = entre
        if t < s.RECULE: return f'racle{int(t / 230) % 2}', 252, 158, 0
        if t < s.CHARGE: return f'marche{7 - int((t - s.RECULE) / 70) % 8}', 252 + 10 * e(t, s.RECULE, s.CHARGE), 158, 0
        if t < s.GEL: return f'charge{int((t - s.CHARGE) / 80) % 4}', 262 - 40 * e(t, s.CHARGE, s.GEL), 158, 0
        if t < s.PLIE - 250: u = e(t, s.GEL, s.PLIE - 250); return f'charge{int((t - s.GEL) / (120 + 80 * u)) % 4}', 222 - 13 * (1 - (1 - u) ** 2), 158, 0
        if t < s.PLIE: return 'freine', 208, 158, 0
        if t < s.ECRASE - 130: return 'plie0', 207, 158, 0
        if t < s.ECRASE: return 'plie1', 206, 158, 0
        if t < s.COUCHE: return f'ecrase{int(t / (90 if t < s.BAISSE else 240)) % 2}', 206, 158, 0
        return f'couche{int(t / 520) % 2}', 206, 158, 0

    def elodie(s, t):
        k = int(t / 90) % 2
        if t < s.PLANTE: return f'c_attend{int(t / 300) % 2}', 96, 163, None
        if t < s.CHARGE + 250: return 'c_plante', 96, 163, 'plisse' if t < s.CHARGE else 'grand'
        if t < s.ECRASE - 130: return f'c_tend{k}', 96, 163, None
        if t < s.BAISSE: return f'c_appuie{k}', 96, 163, None
        if t < s.BAISSE + 350: return 'c_retire', 96, 163, 'grand'
        return f'c_apres{int(t / 560) % 2}', 96, 163, 'grand' if t < s.BAISSE + 1100 else None

    def lisa(s, t):
        if t < s.PLANTE: return f'bas{int(t / 400) % 2}', 46, 152
        if t < s.CHARGE + 200: return 'encoche', 46, 152
        if t < s.ECRASE + 60: return f'vise{int(t / 110) % 4}', 46, 152
        if t < s.LONGUE + 500: return 'recule', 46 - 4 * lisse(entre(t, s.ECRASE + 60, s.ECRASE + 300)), 152
        return f'bas{int(t / 620) % 2}', 42, 152

    def fond(s, a, t): B.fendre(a, entre(t, s.ECRASE, s.ECRASE + 260), entre(t, s.LONGUE, s.BAISSE + 150))
    def force(s, t): return 0 if t < s.GEL or t > s.BAISSE + 200 else min(1, (t - s.GEL) / 300) * (1 - entre(t, s.BAISSE, s.BAISSE + 200))
    def nuit(s, t): return .62 * lisse(entre(t, s.GEL - 60, s.GEL + 260)) * (1 - lisse(entre(t, s.BAISSE - 60, s.BAISSE + 340)))
    def secousses(s, R): return [(R(s.ECRASE), 1., (0, 1)), (R(s.LONGUE), .5, (0, 1)), (R(s.LONGUE) + 330, .35, (0, 1))]

    def arriere(s, a, t, r, R):
        f = s.force(t)
        if not f: return
        x1 = s.cerf(t)[1] - 14
        for i in range(4):
            u = 1 - (r / 900 + i / 4) % 1; d = np.hypot((B.vx - x1) / (34 + 86 * u), (B.vy - 158) / (6 + 17 * u)); an = np.arctan2(B.vy - 158, B.vx - x1); m = (np.abs(d - 1) < .02 + .014 * f) & (np.sin(an * 11 + i * 2) > .2 - f) & (B.vy > 100); a[m] = VERT[3 if u > .5 else 4]
        d = np.hypot((B.vx - 96) / 26, (B.vy - 163) / 5) + .12 * np.sin(B.vx * 1.3); a[(d < 1) & (d > .72)] = VERT[3]; a[(d < 1.12) & (d >= 1)] = VERT[2]

    def effets(s, a, t, r, R, mc, me):
        q = lambda x: r - R(x); f = s.force(t); x1 = s.cerf(t)[1]
        for k in range(5): C.poussiere(a, 262 - 13 * k, 158, q(s.CHARGE + 110 * k), 1, 1.1, 460, 40 + k)
        for k in range(3): C.poussiere(a, 172 + 6 * k, 158, q(s.PLIE - 250) - 60 * k, -1, .9, 460, 50 + k)
        if f:
            rd = random.Random(int(r / 50))
            for i in range(int((10 if t < s.ECRASE else 30) * f)):
                x = x1 - 10 + rd.gauss(0, 40); l = rd.randrange(9, 28); y = rd.uniform(16, 118)
                for j in range(l):
                    if not mc[min(HV - 1, int(y + j)), min(LV - 1, max(0, int(x)))]: C._pt(a, x, y + j, VERT[5 if j > l * .7 else 4 if j > l * .4 else 3])
            mx, my = me
            for i in range(10): g = i * .63 + r / 260; d = 20 * (1 - (r / 420 + i * .31) % 1); C._pt(a, mx + d * math.cos(g), my + d * math.sin(g), VERT[5])
            C.lumiere(a, mx, my, 26, (40, 110, 50), .7 * f, masque=mc)
        n = q(s.ECRASE)
        if n >= 0:
            C.anneau(a, B.FX, B.FY, n, 130, 520, VERT, .2, 1, 1); Q.feuilles(a, 236, 70, n, 34, 81, 1.4); C.etincelles(a, B.FX, B.FY - 4, n, -1.57, 34, 2.6, .34, 700, [*C.TERRE, *C.TERRE[-1:] * 3], 90, 172)
            for k in range(8): C.poussiere(a, 140 + 19 * k, 162 + 4 * (k % 3), n - 14 * k, (-1, 1)[k > 3], 1.6, 760, 80 + k)
        for k in range(12):                                # la terre saute tout le long de la fissure
            i = min(len(B.LONGUE) - 1, 8 + 14 * k); x, y = B.LONGUE[i]; n = r - R(s.LONGUE + (s.BAISSE + 150 - s.LONGUE) * min(1, i / 172)); C.etincelles(a, x, y, n, -1.57, 6, 1.2, .17, 380, [*C.TERRE, *C.TERRE[-1:] * 3], 100 + k, y + 3)
            if k % 2: C.poussiere(a, x, y, n, -1, .7, 420, 120 + k)


class Doux:
    # 1 : la hache dans l'herbe, un pas, puis un autre ; 2 : le bois lui ouvre le bras ; 3 : il pose son front
    POSE, SEUL, PAS1, PAS2, COUPE1, LEVE, TOUCHE, CALME, COUPE2, BAISSE, FRONT, FIN = 300, 1050, 1500, 3000, 4800, 5100, 5560, 6100, 8200, 8500, 10000, 12200
    temps = C.Temps(arrets=[(TOUCHE, 90)])
    noms = [('cerf-doux-1', 0, COUPE1), ('cerf-doux-2', COUPE1, COUPE2), ('cerf-doux-3', COUPE2, FIN)]; fendu = False
    X1, XC = 118, 250                                       # où elle s'arrête ; où il se tient

    def cerf(s, t):
        if t < s.PAS2 + 200: return f'baisse{int(t / 480) % 2}', 252, 158, 0
        if t < s.COUPE1: return ('dresse' if t < s.PAS2 + 900 else f'debout{int(t / 560) % 2}'), 252 - 2 * entre(t, s.PAS2, s.PAS2 + 300), 158, 0
        if t < s.LEVE: return f'debout{int(t / 560) % 2}', s.XC, 158, 0
        if t < s.CALME: return ('secoue2', 'secoue0', 'coup0', 'coup0', 'coup1', 'coup1', 'coup0', 'secoue0', 'secoue2')[min(8, int((t - s.LEVE) / 115))], s.XC + (s.xt - s.XC) * lisse(entre(t, s.LEVE, s.TOUCHE - 60)), 158, 0
        if t < s.BAISSE: return f'debout{int(t / 560) % 2}', s.xt, 158, 0
        if t < s.BAISSE + 500: return 'secoue0', s.xt, 158, 0
        if t < s.FRONT: u = entre(t, s.BAISSE + 500, s.FRONT); return (f'marche{int(u * 8) % 8}' if u < .97 else 'baisse0'), s.xt + (s.xf - s.xt) * u, 158, 0
        return f'front{int(t / 620) % 2}', s.xf, 158, 0

    def elodie(s, t):
        w = f'{int(t / 560) % 2}'
        if t < s.POSE: return f'c_attend{int(t / 300) % 2}', 96, 163, None
        if t < s.SEUL: return ('c_pose0' if t < s.POSE + 220 else 'c_pose1' if t < s.POSE + 520 else 'c_vide'), 96, 163, None
        if t < s.PAS1: return 'c_main' + w, 96, 163, None
        if t < s.PAS1 + 520: u = entre(t, s.PAS1, s.PAS1 + 520); return f'c_pas{int(u * 1.99)}', 96 + 11 * u, 163, None
        if t < s.PAS2: return 'c_main' + w, 107, 163, 'clos' if s.PAS1 + 900 < t < s.PAS1 + 1250 else None
        if t < s.PAS2 + 520: u = entre(t, s.PAS2, s.PAS2 + 520); return f'c_pas{int(u * 1.99)}', 107 + 11 * u, 163, None
        if t < s.TOUCHE: return 'c_tient' + w, s.X1, 163, None
        if t < s.TOUCHE + 420: return 'c_touchee', s.X1, 163, 'ferme'
        return 'c_tient' + w, s.X1, 163, 'plisse' if t < s.CALME + 700 else 'clos' if s.FRONT + 500 < t < s.FRONT + 1500 else None

    def lisa(s, t):
        if t < s.TOUCHE + 120: return f'bas{int(t / 620) % 2}', 46, 152
        if t < s.CALME + 300: return 'encoche', 46, 152
        if t < s.COUPE2 + 500: return f'vise{int(t / 210) % 4}', 46, 152
        return f'bas{int(t / 620) % 2}', 46, 152

    def fond(s, a, t): pass
    def nuit(s, t): return 0
    def secousses(s, R): return []

    def arriere(s, a, t, r, R):
        if t > s.POSE + 520: C.poser(a, _hache(), 64, 121)

    def effets(s, a, t, r, R, mc, me):
        if t >= s.TOUCHE:
            entaille(a, me, r - R(s.TOUCHE)); n = r - R(s.TOUCHE)
            if n < 130: C.etoile(a, me[0] - 5, me[1], n, 7, Q.BLANC, axe=.6, duree=130)
        if t < s.CALME: C.poussiere(a, 214, 158, r - R(s.LEVE + 100), 1, .7, 420, 7)


_h = {}
def _hache():
    if not _h: _h[0] = A.hache_seule(8)
    return _h[0]


POIDS, DOUX = Poids(), Doux()
_f = K.cerf('front0')[1]['front']; _m = A.elodie('c_tient0')[1]['main2']; DOUX.xf = round(DOUX.X1 - 80 + _m[0] + 2 - (_f[0] - K.CX))
# le bois arrive exactement sur l'avant-bras
_b = K.cerf('coup1')[1]['bois']; DOUX.xt = round(DOUX.X1 - 80 + _m[0] - 4 - (_b[0] - K.CX))
S = {'poids': POIDS, 'doux': DOUX}.get(sys.argv[1] if len(sys.argv) > 1 else '', POIDS)
TABLE = S.temps.table(S.FIN); T_ = np.array([q[0] for q in TABLE]); R = lambda t: float(np.searchsorted(T_, t) * C.IMAGE)
PAS = 2 if S is DOUX else 1                               # la douceur se contente de 15 images par seconde
SEC = S.secousses(R); _V = {}
def vent(n):
    if n not in _V:
        if 'px' not in _V: _V['px'] = B.trouee()
        _V[n] = B.vent(_V['px'], n)
    return _V[n]


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; tout = vent(int(r / 130) % 16).astype(float); a = B.vue(tout); S.fond(a, t)
    c, e, li = S.cerf(t), S.elodie(t), S.lisa(t); im, rep = K.cerf(c[0]); ie, re_ = A.elodie(e[0], e[3]); vib = (n % 2 * 2 - 1) if S is POIDS and S.GEL < t < S.BAISSE else 0
    o = np.zeros((HV, LV), bool); el = lambda x, y, p, s: np.hypot((B.vx - x) / p, (B.vy - y) / s) < 1; o |= el(c[1], c[2], 56, 8) | el(e[1] + 2, e[2], 22, 5) | el(li[1] - 5, li[2], 20, 5); a[o] *= np.array([.6, .6, .74])
    k = S.nuit(t)
    if k: C.assombrir(tout, k)
    S.arriere(a, t, r, R); mc = C.poser(a, A.lisa(li[0])[0], round(li[1]) - A.CENTRE_L, round(li[2]) - A.SOL_L)
    mc |= C.poser(a, im, round(c[1]) - K.CX + vib, round(c[2]) - K.SOL); ex, ey = round(e[1]) - 80, round(e[2]) - 98
    mc |= C.poser(a, ie, ex, ey); S.effets(a, t, r, R, mc, (ex + round(re_['main2'][0]), ey + round(re_['main2'][1])))
    dx, dy = C.secousse(r, SEC)
    if dx or dy: tout = tout[np.clip(np.arange(H) - dy, 0, H - 1)][:, np.clip(np.arange(L) - dx, 0, L - 1)]
    return np.uint8(np.clip(tout, 0, 255))


# ---------- La course : trois plans qui défilent, 24 images en boucle ----------
def plans():
    """Bandes qui se raccordent : lointain (160 de large), troncs du milieu et sol (320), premier plan (320, défile deux fois)."""
    a = random.Random(12); f = Toile_(); B.fond(f, (80, 34)); loin = np.concatenate([f.px[:, :160], f.px[:, :160]], 1)
    loin[:, 160:] = loin[:, :160]
    s = Toile_(); D.TERRES.clear(); s.px[:] = 0; s.op[:] = False; b = Toile_()
    for i in range(14): D.buisson(b, i * 25 - 3, D.LISIERE + 1, 15, 11 + 4 * (i % 3 == 0), 50 + i % 13, B.FEUILLE)
    k = np.clip(np.round(2.4 + .5 * np.sin(D.xx * 2 * np.pi / 320 * 3 + D.yy / 9) + .5 * np.sin(D.xx * 2 * np.pi / 320 * 7 - D.yy / 5) * np.sin(D.yy / 4)), 1, 3).astype(int); m = D.yy >= D.LISIERE - 2; b.px[m] = np.array(D.HERBE, np.uint8)[k][m]
    for _ in range(150):
        x, y = a.randrange(4, L - 8), a.randrange(D.LISIERE + 6, H - 2); c = D.HERBE[a.choice((1, 4, 4, 5))]; [b.pt(x + i, y + j, c) for i, j in ((0, 0), (1, 1), (2, 0), (2, -1))]
    B.ligne_noire(b, [(0, 104), (80, 99), (160, 106), (240, 100), (320, 104)], (15, 8), 3)
    def troncs(l):
        v = Toile_()
        for x, y, w, g in l: c = Toile_(); c.px[:] = (1, 2, 3); D.hetre(c, x, y, w, g); z = ~(c.px == (1, 2, 3)).all(2); v.px[z] = c.px[z]; v.op |= z
        return v.px, v.op
    b.op = b.px.any(2)
    return loin, (b.px, b.op), troncs(((40, 82, 16, 61), (128, 76, 12, 65), (206, 86, 19, 63), (278, 78, 13, 66))), troncs(((82, 128, 28, 61), (238, 132, 32, 63)))
def Toile_(): return D.Toile(L, H)


def course():
    loin, *autres = plans(); out = []
    for n in range(24):
        a = np.roll(loin, -round(n * 160 / 24), 1).astype(float); d = -round(n * 320 / 24)
        for (px, op), v in zip(autres, (1, 1, 2)): q, z = np.roll(px, v * d, 1), np.roll(op, v * d, 1); a[z] = q[z]
        for x, y, k, f in ((206, 150, n % 6, A.lisa), (112, 160, (n + 2) % 6, A.elodie)):
            o = np.hypot((D.xx - x) / 21, (D.yy - y) / 4.5) < 1; a[o] *= np.array([.6, .6, .74])
            if f is A.lisa: C.poser(a, f(f'court{k}')[0], x - A.CENTRE_L, y - A.SOL_L - (k % 3 == 2) * 2)
            else: C.poser(a, f(f'c_court{k}')[0], x - 80, y - 98 - (k % 3 == 2) * 2)
            for j in (0, 1): C.poussiere(a, x - 12 - 13 * j - (n % 3) * 4, y, ((n % 3) + 3 * j) * 80, -1, .6, 460, 5 + j)
        rd = random.Random(n)
        for i in range(5): x, y = rd.randrange(0, 280), rd.randrange(66, 172); [C._pt(a, x + j, y, a[y, min(L - 1, x)] * .7 + 60) for j in range(rd.randrange(8, 24))]
        out.append(np.uint8(np.clip(a, 0, 255)))
    return out


def planche(im, chemin):
    c = Image.new('RGB', (L * 16, H * math.ceil(len(im) / 16))); [c.paste(Image.fromarray(i), (k % 16 * L, k // 16 * H)) for k, i in enumerate(im)]; c.save(chemin, lossless=True, method=4, quality=90)


def palette(im, spr):
    m = np.concatenate([v[v[..., 3] > 0][:, :3] for v in spr]); e = np.concatenate([i[::2, ::2].reshape(-1, 3) for i in im[::9]] + [m] * 4); e = e[:len(e) // 160 * 160].reshape(-1, 160, 3)
    p = Image.fromarray(e).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0); return [np.asarray(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB')) for i in im]


if __name__ == '__main__':
    quoi, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
    if quoi == 'course':
        im = course(); c = Image.new('RGB', (L * 4, H * 6)); [c.paste(Image.fromarray(q), (k % 4 * L, k // 4 * H)) for k, q in enumerate(im)]; c.save(f'{out}/bosquet-course-planche.webp', lossless=True, quality=85, method=4); Image.fromarray(im[0]).save(f'{out}/bosquet-course.png'); sys.exit()
    if len(sys.argv) > 3:
        l = [min(len(TABLE) - 1, int(np.searchsorted(T_, float(v)))) for v in sys.argv[3:]]
        with Pool(4) as p: res = p.map(image, l)
        c = Image.new('RGB', (L * 3, H * math.ceil(len(res) / 3))); [c.paste(Image.fromarray(q), (k % 3 * L, k // 3 * H)) for k, q in enumerate(res)]
        c.resize((c.width * 2, c.height * 2), 0).save(f'{out}/{quoi}-controle.png'); sys.exit()
    with Pool(4) as p: im = p.map(image, range(0, len(TABLE), PAS), chunksize=8)
    im = palette(im, [A.elodie('c_main0')[0], A.lisa('vise0')[0], K.cerf('debout0')[0]])
    for nom, a, b in S.noms: i, j = (int(np.searchsorted(T_, v)) // PAS for v in (a, b)); planche(im[i:j], f'{out}/{nom}.webp'); print(nom, j - i, 'images')
