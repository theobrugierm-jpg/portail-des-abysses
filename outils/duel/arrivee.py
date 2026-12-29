"""L'arrivée de Clem (chapitre 2, scène 3), juste après « Arrêtez ça ! ». Deux versions, selon la fin du duel :
valide : Tobie désarmé, l'épée plantée, Elodie debout. blesse : Elodie à genoux, la hache au sol, l'épée de Tobie baissée.
Clem sort des arbres, s'arrête net, le panier tombe et des fleurs blanches roulent dans l'herbe brûlée ; Lisa accourt de l'autre côté.
Usage : python3 arrivee.py valide|blesse DOSSIER [images à extraire, en ms]"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import blesse as B, valide as V
from valide import C, D, SOL, LV, HV, lisse
sys.path[:0] = [os.path.join(V.ICI, '..', 'loup'), os.path.join(V.ICI, '..', 'clem')]
import acteurs as AC, clem as K
QUI = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('valide', 'blesse') else 'valide'; BL = QUI == 'blesse'
SC, SL = 166, 178                                             # Clem passe derrière, Lisa un peu devant
XC, XL = (330, 104) if BL else (429, 172); DUREE = 7600
ENTRE, VIT = 250, .088; XC0 = 590; ARRET = ENTRE + (XC0 - XC) / VIT; LACHE = ARRET + 330; TOUCHE = LACHE + 330
LENTRE, LVIT = ARRET - 900, .15; XL0 = -56; LARRET = LENTRE + (XL - XL0) / LVIT; DUREE = max(TOUCHE, LARRET) + 3000
for k in (0, 1): AC.POSES_L[f'attend{k}'] = dict(bassin=(0, k), pieds=((43, 0, 0), (28, 0, 0)), arc=(50, 41), incl=24, tire=(36, 42), vent=.25 + .2 * k, phase=k * .9)
_C = {}
def clem_a(r):
    """(image tournée vers la gauche, x)"""
    if r < ARRET: x, nom = XC0 - VIT * max(0, r - ENTRE), f'marche{int(r / 52) % 8}'
    else:
        x, q = XC, r - ARRET; f = r - LACHE
        nom = 'freine' if q < 170 else 'fige' if f < 0 else 'effroi' if f < 420 else ('tend', 'tend1')[int(f / 330) % 2] if f < 1700 else 'baisse2' if 2300 < f < 2400 else ('baisse', 'baisse1')[int(f / 420) % 2]
    if nom not in _C: _C[nom] = D.au_couchant(np.array(K.clem(0, nom))[:, ::-1], -1)
    return _C[nom], round(x)
def lisa_a(r):
    if r < LARRET: x, nom = XL0 + LVIT * max(0, r - LENTRE), f'court{int(r / 82) % 6}'
    else: q = r - LARRET; x, nom = XL + min(5, q / 40), 'freine' if q < 260 else f'attend{int(q / 430) % 2}'
    k = 'L' + nom
    if k not in _C: _C[k] = D.au_couchant(AC.lisa(nom)[0], 1)
    return _C[k], round(x)


# ---------- le panier et les fleurs ----------
def tourne(im, a):
    g = Image.new('RGBA', (28, 28)); g.paste(im, (6, 7)); return np.array(g.resize((112, 112), 0).rotate(a, 0).resize((28, 28), 0))
PAN = K.panier().transpose(Image.FLIP_LEFT_RIGHT); _P = {}
def panier(a, r):
    q = r - LACHE
    if q < 0: return
    x0, y0, x1, y1 = XC + 1, SC - 24, XC - 17, SC - 1; f = TOUCHE - LACHE
    if q < f: u = q / f; x, y, an = x0 + (x1 - x0) * u * .7, y0 + (y1 - y0) * u * u, 70 * u * u
    else:
        u = min(1, (q - f) / 260); v = max(0, min(1, (q - f - 260) / 160)); x = x0 + (x1 - x0) * (.7 + .3 * lisse(u)) - 2 * lisse(v); y = y1 - 5 * math.sin(math.pi * u) - 1.5 * math.sin(math.pi * v); an = 70 + 24 * u + 5 * math.sin(math.pi * v)
    k = round(an / 6) * 6
    if k not in _P: _P[k] = D.au_couchant(tourne(PAN, k), -1)
    if q > f * .5: C.ombre(a, round(x), SC + 6, 9)
    C.poser(a, _P[k], round(x) - 14, round(y) - 14 + 1)


BLANC, CREME, GRIS, COEUR = (255, 250, 236), (232, 222, 226), (176, 160, 190), (246, 190, 60)
_rd = random.Random(12); FLEURS = [(_rd.uniform(12, 66) * (.6 + .4 * (i % 3 > 0)), _rd.uniform(3, 17), _rd.uniform(0, 260), _rd.uniform(700, 1500), i % 3) for i in range(15)]
def fleurs(a, r, devant):
    for i, (d, dy, t0, du, g) in enumerate(FLEURS):
        u = (r - TOUCHE + 40 - t0) / du; y = SC + dy
        if u <= 0 or (y > SOL + 1) != devant: continue
        u = min(1, u); e = 1 - (1 - u) ** 2.4; x = XC - 24 - d * e; saut = abs(math.sin(e * d / 7)) * 4 * (1 - e) + 9 * max(0, 1 - u * 5) * u * 5; yy = SC - 1 + (y - SC + 1) * min(1, u * 3) - saut; tour = int(e * d / 3.2 + i) % 2 if u < 1 else i % 2
        C._pt(a, x, y + 1, (30, 26, 40)); C._pt(a, x + 1, y + 1, (30, 26, 40))
        P = ((-1, 0, BLANC), (1, 0, CREME), (0, -1, BLANC), (0, 1, GRIS)) if tour else ((-1, -1, BLANC), (1, -1, BLANC), (-1, 1, CREME), (1, 1, GRIS), (0, -1, CREME))
        for p, q, c in P: C._pt(a, x + p, yy + q, c)
        C._pt(a, x, yy, COEUR)
        if g == 0 and tour == 0: C._pt(a, x + 2, yy + 1, (86, 128, 70)); C._pt(a, x + 3, yy + 2, (56, 92, 58))
    q = r - TOUCHE                                            # quelques pétales restent en l'air
    if devant and 0 < q < 2600:
        for i in range(9):
            t = (q - 50 * i) / (1500 + 90 * i)
            if 0 < t < 1: C._pt(a, XC - 22 - (14 + 7 * i) * t + 4 * math.sin(6 * t + i), SC - 4 - 26 * math.sin(math.pi * min(1, t * 1.05)) * (.4 + .07 * i) + 8 * t, BLANC if int(q / 90 + i) % 3 else CREME)


def masque_souche():
    if 's' not in _C: z = np.full((D.HAUT, D.LARGE, 3), -9.); D.souche(z, True); _C['s'] = z[..., 0] != -9
    return _C['s']


def image(n):
    r = n * C.IMAGE; vent = lambda x: -.35 - .2 * math.sin(r / 850 - x / 70)
    soir, brule = (.985, (B.X5 + 24, 46, 0)) if BL else (1., (V.FINT, 62, 0)); a = D.fond(r, 0, vent, soir, brule); herbe = D._F['masque_sol']
    ic, xc = clem_a(r); il, xl = lisa_a(r); q = r - ARRET
    dans = lambda t0, d=110: t0 <= r < t0 + d
    if BL: ne, xe, nt, xt = f'b_genou{1 + int(r / 560) % 2}', B.XG, f'baisse{1 + int(r / 560) % 2}', B.XF + 1; ie, it = B.elodie(ne, 0, 'clos' if dans(1500) or dans(ARRET + 1900) else None, 3)[0], V.tobie(nt, 'clos' if dans(2300) or dans(ARRET + 2700) else None)
    else: ne, xe, nt, xt = f'combat{int(r / 420) % 2}', 245, f'fige{2 + int(r / 420) % 2}', 392; ie, it = V.elodie(ne, 0, 0, 'clos' if dans(1500) or dans(ARRET + 1900) else None)[0], V.tobie(nt, 'clos' if dans(2300) or dans(ARRET + 2700) else None)
    vide = np.zeros((D.HAUT, D.LARGE, 3)); P = [(ie, xe - V.AE, SOL - V.M.SOL), (it, xt - V.AT, SOL - V.T.SOL)]; m = C.poser(vide, P[0][0], *P[0][1:]) | C.poser(vide, P[1][0], *P[1][1:])
    PC, PL = (ic, round(xc) - 32, SC - 62), (il, round(xl) - AC.CENTRE_L, SL - AC.SOL_L); vu = C.poser(vide, *PC)
    V.ombre_portee(a, vu, SC); V.ombre_portee(a, m); V.ombre_portee(a, C.poser(vide, *PL), SL)
    C.ombre(a, xc, SC, 13); C.ombre(a, xe, SOL, 15); C.ombre(a, xt, SOL, 17); C.ombre(a, xl, SL, 13)
    avant = a.copy() if r < ARRET else None; C.poser(a, *PC)
    if r < ARRET: a[masque_souche()] = avant[masque_souche()]                            # Clem passe derrière la souche
    for i in range(3): C.poussiere(a, XC + 6 - 5 * i, SC + 1, r - ARRET - 40 * i, -1, .5, 420, 20 + i)
    panier(a, r); fleurs(a, r, False)
    if BL: B.hache_vol(a, 1e6)
    else: V.epee(a, 1e6)
    for p in P: C.poser(a, *p)
    for i in range(3): C.poussiere(a, XC - 14 - 7 * i, SC + 6, r - TOUCHE - 30 * i, (-1, 1, -1)[i], .5, 420, 30 + i)
    C.poser(a, *PL); fleurs(a, r, True)
    for i in range(3): C.poussiere(a, XL + 14 - 6 * i, SL, r - LARRET - 40 * i, 1, .7, 480, 25 + i)
    if not BL: V.fumerolles(a, 2400 + r)
    D.devant(a, r, 0, vent, brule); D.vie(a, r, 1); return np.uint8(np.clip(a[:HV], 0, 255))


if __name__ == '__main__':
    out = sys.argv[2]; N = round(DUREE / C.IMAGE); print(QUI, '%.1f s' % (DUREE / 1000), 'arret %d lache %d touche %d lisa %d-%d' % (ARRET, LACHE, TOUCHE, LENTRE, LARRET))
    if len(sys.argv) > 3: V.controle(out, 'arrivee-' + QUI, [int(v) for v in sys.argv[3:]], image, N); sys.exit()
    with Pool(4) as p: im = p.map(image, range(N), chunksize=8)
    V.planche(V.palette(im, ((ARRET, 2), (TOUCHE + 200, 4), (LARRET + 900, 4)), [(clem_a(ARRET + 300)[0],), (clem_a(LACHE + 500)[0],), (lisa_a(LARRET + 600)[0],), B.elodie('b_genou1', 0, None, 3), (V.tobie('garde0'),)]), os.path.join(out, f'arrivee-{QUI}.webp')); print(len(im), 'images')
