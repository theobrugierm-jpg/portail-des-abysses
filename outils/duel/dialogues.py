"""Les scènes de dialogue de la Clairière du Couchant (chapitre 2, scènes 3 et 4) : 560 x 204, 15 images par seconde, 16 colonnes, comme le duel.
Le soir : Tobie lit, on l'observe, on s'avance (mains vides ou hache levée). Après le duel : Lisa et Clem se retrouvent. La nuit : les quatre au bord du feu.
Usage : python3 dialogues.py DOSSIER [nom ...]          rend les planches et liste.json (images, boucle)
        python3 dialogues.py DOSSIER voir nom ms ms ...  quelques instants côte à côte"""
import json, math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import assis as Q, arrivee as A, blesse as B, valide as V
from valide import C, D, SOL, LV, HV, lisse
AC, K, T, M, P = Q.AC, Q.K, Q.T, Q.M, D.P
K.POSES['baisse0'] = K.POSES['baisse']; K.POSES.update({f'panier{k}': dict(K.POSES['marche0'], pieds=((38, 0, 0), (26, 0, 0)), bas=k, baton=(0, 0), vent=k) for k in (0, 1)}); PAS = 1000 / 15; vent = lambda x: 0
T.POSES.update({f'npas{k}': dict(T.POSES[f'pas{k}'], arme=False, garde=(43, 37)) for k in range(4)}); T.POSES['prend'] = dict(T.POSES['nu0'], garde=(52, 30), arme=False)
AC.POSES_L.update({'frappe0': dict(AC.POSES_L['feu0'], arc=(48, 8)), 'frappe1': dict(AC.POSES_L['feu0'], penche=5, arc=(58, 19)), 'epaule0': dict(AC.POSES_L['feu0'], penche=2, arc=(58, 18)), 'epaule1': dict(AC.POSES_L['feu1'], penche=2, arc=(58, 18)),
    'tend0': dict(AC.POSES_L['feu0'], arc=(55, 33)), 'tend1': dict(AC.POSES_L['feu1'], arc=(55, 33)), 'main2': dict(AC.POSES_L['main0'], arc=(53, 32), tire=(50, 38)), 'main3': dict(AC.POSES_L['main0'], arc=(52, 36), tire=(52, 32)), 'droite0': dict(AC.POSES_L['main0'], arc=(47, 41), tire=(38, 42)), 'droite1': dict(AC.POSES_L['main1'], arc=(47, 41), tire=(38, 42))})
_I = {}
def _im(cle, f):
    if cle not in _I: _I[cle] = f()
    return _I[cle]
# Chaque personnage : (image, x de l'ancre dans l'image, y du sol dans l'image, x, y dans le décor, largeur de l'ombre)
def _p(im, ax, ay, x, y, o, retourne): return (im[:, ::-1] if retourne else im, im.shape[1] - 1 - ax if retourne else ax, ay, round(x), round(y), o)
def El(nom, x, y=SOL, expr=None, bande=None, dos=False): return _p(_im(('e', nom, expr, bande), lambda: Q.elodie(nom, expr, bande)), V.AE, M.SOL, x, y, 15, dos)
def To(nom, x, y=SOL, expr=None, page=0., fourreau=False, tenu=None, dos=False):
    f = (lambda: Q.tobie(nom, page, expr)) if nom[:3] in ('lit', 'tou', 'lev', 'fer') and nom[:4] != 'lit_' or nom == 'pose_livre0' else (lambda: Q.debout(nom, expr, fourreau, tenu)); return _p(_im(('t', nom, expr, round(page, 1), fourreau, tenu), f), V.AT, T.SOL, x, y, 17, dos)
def Li(nom, x, y=SOL, dos=False): return _p(_im(('l', nom), lambda: Q.lisa(nom)), AC.CENTRE_L, AC.SOL_L, x, y, 13, dos)
def Cl(nom, x, y=SOL, dos=False): return _p(_im(('c', nom), lambda: np.array(K.clem(0, nom))), 32, 62, x, y, 13, dos)
def bat(t, d=520):
    if D.BOUCLE: d = D.BOUCLE / 2 / round(D.BOUCLE / 2 / d)
    return int(t / d + 1e-6) % 2                         # respiration : 0 ou 1
clin = lambda t, *l: 'clos' if any(v <= t < v + 130 for v in l) else None
def hache(a, x, y=SOL + 5, dos=False):
    im = np.array(AC.hache_seule(6)); im = im[:, ::-1] if dos else im; C.ombre(a, round(x), round(y) + 3, 16); C.poser(a, im if D.LUNE is not None else D.au_couchant(im, 1), round(x) - 36, round(y) - 36)
def epee(a): V.epee(a, 1e6)


def soir(t, persos, avant=(), soleil=.04, livre=False, brule=None, dessous=None, dessus=None):
    """Une image du soir : décor, ombres vers nous, personnages du fond vers l'avant."""
    D.LUNE = None; D.LIVRE = livre; D.DERIVE = 0; w = lambda x: -.35 - .2 * math.sin(2 * math.pi * t / 3200 - x / 70); a = D.fond(t, 0, w, soleil, brule); vide = np.zeros((D.HAUT, D.LARGE, 3)); persos = sorted(persos, key=lambda p: p[4])
    for im, ax, ay, x, y, o in persos: V.ombre_portee(a, C.poser(vide, im, x - ax, y - ay), y); C.ombre(a, x, y, o)
    if dessous: dessous(a)
    for im, ax, ay, x, y, o in persos: C.poser(a, D.au_couchant(im, 1 if x < D.SOLEIL else -1), x - ax, y - ay)
    if dessus: dessus(a)
    for x, y, l, g in avant: q = _im(('f', l, g), lambda: D.D.Plante(D.fougere(g, l, 1), 0, 0, 6, k=1.3)); q.x, q.y = x, round(y); q.dessiner(a, 0, w(x), D.tour(t // 100 * 100, 840 * math.pi) * 420)
    D.devant(a, t, 0, w, brule); D.vie(a, t, 1); return np.uint8(np.clip(a[:HV], 0, 255))


# ---------- avant le duel ----------
XT, YT, XE, XD = 480, 171, V.DE, V.DT                          # Tobie assis ; Elodie et Tobie au premier instant du duel
CACHE = ((102, 203, 34, 71), (130, 206, 36, 72), (158, 204, 31, 73), (184, 206, 34, 74), (210, 204, 32, 75), (238, 207, 32, 76))
def lecteur(t, leve=False):
    u = (t % 6400 - 3300) / 1000
    if leve: return To(f'leve_yeux{bat(t, 800)}', XT, YT, clin(t % 4300, 1700))
    if 0 <= u < 1: return To('tourne0' if u < .45 else 'tourne1', XT, YT, None, min(.95, max(.05, u * 1.1)))
    return To(f'lit{bat(t, 800)}', XT, YT, clin(t % 6400, 1500, 5200))
def guet(t): return soir(t, [lecteur(t), Li(f'guette{bat(t, 640)}', 144, 191), El(f'guette{bat(t + 300, 640)}', 194, 192, clin(t % 6400, 2400))], CACHE)
def depart(t):
    q = t - 1100; l = Li(f'guette{bat(t, 640)}', 144, 191) if q < 0 else Li('main0', 144, 190, dos=True) if q < 180 else Li(f'court{int(q / 82) % 6}', 144 - .13 * (q - 180), 190, dos=True)
    return soir(t, [lecteur(t + 3300 + 1100), El(f'guette{bat(t + 300, 640)}', 194, 192, clin(t % 6400, 2400))] + ([l] if l[3] > -60 else []), CACHE)
# Elle sort des fougères et s'avance doucement (Théo, 29/12/2026 : pas de coupure). Petites foulées de 7 pixels, un pied tous les 380 ms.
_PIEDS = (((41, 0, 0), (29, 0, 12)), ((37, 0, 0), (32, 3, 16)), ((30, 0, 12), (40, 0, 0)), ((33, 3, 16), (36, 0, 0)))
for _n, _b, _a in (('bas', (44, 39), 12), ('haut', (43, 33), -70)):
    M.POSES.update({f'lent_{_n}{k}': dict(bassin=(0, (1, 0, 1, 0)[k]), penche=1, pieds=_PIEDS[k], bout=(_b[0], _b[1] + (0, 1, 0, 1)[k]), angle=_a, glisse=9, cheveux=(116 + 3 * (k % 2), 22, k * .8)) for k in range(4)})
    M.POSES[f'leve_{_n}'] = dict(bassin=(-1, 8), penche=6, tete=(0, 1), pieds=((44, 0, 0), (20, 0, 35)), bout=(46, 42), angle=6 if _n == 'bas' else -20, glisse=9, cheveux=(118, 20, .6))
DEB, PAS_E, MARCHE = 1250, 380, 4 * 380
def approche(t, haut):
    """Elle se redresse, attend un instant, avance de quatre petits pas. Mains vides : elle pose sa hache dans l'herbe ; Tobie lève les yeux."""
    n = 'haut' if haut else 'bas'; u = max(0, min(1, (t - DEB) / MARCHE)); x, y = 194 + (XE - 194) * u, 192 + (SOL - 192) * u; q = t - DEB - MARCHE; sol = False
    if t < 350: e = El(f'guette{bat(t + 300, 640)}', x, y)
    elif t < 700: e = El(f'leve_{n}', x, y)
    elif q < 0: e = El(f'lent_{n}{int((t - DEB) / (PAS_E / 2)) % 4 if t >= DEB else 3}', x, y)
    elif haut: e = El(f'avance{bat(t + DECALE[1], 560)}', XE)
    elif q < 300: e = El('lent_bas3', XE)
    elif q < 560: e = El('souleve', XE)
    elif q < 1000: e = El('ramasse', XE)
    else: e = El(f'vides{bat(t + DECALE[0], 640)}', XE); sol = True
    return soir(t + DECALE[int(haut)], [lecteur(t + DECALE[1] if haut else t, not haut and q > 1150), e], CACHE, dessous=(lambda a: hache(a, XE + 26)) if sol else None)
DECALE = 1666.7, 2733.4                                       # l'herbe finit la scène là où la suivante la reprend
def vides(t): return soir(t, [lecteur(t, True), El(f'vides{bat(t, 640)}', XE, SOL, clin(t % 4300, 900))], CACHE, dessous=lambda a: hache(a, XE + 26))
def fil(t, xe, e, **k):
    """Le fil rouge entre deux pages, le livre qui se ferme."""
    q = To(f'leve_yeux{bat(t, 800)}', XT, YT) if t < 300 else To('tourne0', XT, YT, None, 0) if t < 620 else To('tourne1', XT, YT, None, .01) if t < 1000 else To(f'ferme{bat(t, 800)}', XT, YT, clin(t, 2500))
    def rouge(a):
        if 300 <= t < 1000:
            n = round(9 * min(1, (t - 300) / 500))
            for i in range(n): C._pt(a, XT - 17 + round(math.sin(i * .7 + t / 90)), 137 + i, (226, 44, 52))
    return soir(t, [q, e], CACHE, dessus=rouge, **k)
def ferme(t): return fil(t, XE, El(f'vides{bat(t, 640)}', XE, SOL, clin(t, 1900)), dessous=lambda a: hache(a, XE + 26))
def tobie_vient(q, sol=SOL):
    """Il se lève, l'épée en main, et vient se placer. q : temps depuis qu'il se lève. Renvoie (personnage, le livre est posé, arrivé)."""
    if q < 0: return To(f'ferme{bat(q, 800)}', XT, YT), False, False
    if q < 260: return To('pose_livre0' if q < 0 else 'debout0', XT - 6, YT), True, False
    m = 1700; u = min(1, (q - 420) / m) if q > 420 else 0; x = XT - 10 + (XD - XT + 10) * u; y = YT + (sol - YT) * min(1, u * 3)
    if u <= 0: return To('debout1', x, y), True, False
    if u < 1: return To(f'pas{int((q - 420) / 140) % 4}', x, y), True, False
    return To(f'garde{int(q / 200) % 4}' if q > 420 + m + 900 else f'debout{1 + bat(q, 480)}', XD, sol), True, q > 420 + m
def ramasse(t):
    p, livre, la = tobie_vient(t - 350); q = t - 2700        # il attend qu'elle l'ait bien en main
    e, au_sol = (El(f'vides{bat(t, 640)}', XE), True) if q < 0 else (El('ramasse', XE), False) if q < 420 else (El('souleve', XE), False) if q < 760 else (El(f'combat{bat(t, 420)}', XE), False)
    return soir(t, [p, e], CACHE, livre=livre, dessous=(lambda a: hache(a, XE + 26)) if au_sol else None)
def levee(t): return soir(t, [lecteur(t, t % 6400 > 1500), El(f'avance{bat(t, 560)}', XE, SOL, clin(t % 4300, 900))], CACHE)
def tire(t):
    if t < 1500: return fil(t, XE, El(f'avance{bat(t, 560)}', XE))
    p, livre, la = tobie_vient(t - 1700); return soir(t, [p, El(f'avance{bat(t, 560)}' if t < 3900 else f'combat{bat(t, 420)}', XE)], CACHE, livre=livre)


# ---------- après le duel : bl = bras blessé, pose = la hache reste dans l'herbe ----------
def apres(t, bl, persos, au_sol, epee_plantee):
    A.XC = 330 if bl else 429; brule = (B.X5 + 24, 46, 0) if bl else (V.FINT, 62, 0)
    def dessous(a):
        A.panier(a, 1e6); A.fleurs(a, 1e6, False)
        if au_sol: B.hache_vol(a, 1e6) if bl else hache(a, 271)                   # là où le duel l'a laissée
        if epee_plantee: epee(a)
    return soir(t, persos, soleil=.985 if bl else 1., livre=True, brule=brule, dessous=dessous, dessus=lambda a: A.fleurs(a, 1e6, True))
def deux(t, bl, pose):
    """Elodie et Tobie pendant que les cousins se retrouvent."""
    if bl: return [El(f'vides{bat(t, 640)}' if pose else f'avance{bat(t, 640)}', 198, SOL, clin(t % 4200, 1300), 3)], To(f'baisse{1 + bat(t, 560)}', 247, SOL, clin(t % 4200, 2300))
    return [El(f'vides{bat(t, 640)}' if pose else f'avance{bat(t, 640)}', 245, SOL, clin(t % 4200, 1300))], To(f'nu{bat(t, 560)}', 392, SOL, clin(t % 4200, 2300))
def choix(t, bl, pose, attend=False):
    """Choix 3 : elle pose la hache la première, ou la reprend, ou la garde. attend : l'instant d'avant, en boucle, pendant que Clem et Lisa reprennent leur souffle."""
    q = 0 if attend else t
    c = Cl(f'baisse{bat(t, 420)}', 330 if bl else 429, A.SC, True); l = Li(f'attend{bat(t, 430)}', 109 if bl else 177, A.SL)
    if bl: e = El(f'b_genou{1 + bat(t, 560)}', 198, SOL, None, 3) if q < 500 else (El('ramasse', 194, SOL, None, 3, True) if q < 950 else El('souleve', 196, SOL, None, 3, True) if q < 1300 else El(f'avance{bat(t, 640)}', 198, SOL, None, 3)) if not pose else El('b_genou1', 198, SOL, None, 3) if q < 900 else El(f'vides{bat(t, 640)}', 198, SOL, None, 3); return apres(t, bl, [c, l, e, To(f'baisse{1 + bat(t, 560)}', 247)], pose or q < 500, False)
    e = El(f'combat{bat(t, 420)}', 245) if q < 500 else El(f'avance{bat(t, 640)}', 245) if not pose else El('souleve', 245) if q < 760 else El('ramasse', 245) if q < 1200 else El(f'vides{bat(t, 640)}', 245)
    return apres(t, bl, [c, l, e, To(f'nu{bat(t, 560)}', 392) if q > 700 else To('fige2', 392)], pose and q >= 1200, True)
def repit(t, bl, pose):
    """Bras blessé, juste après la voix : Elodie à genoux, l'épée baissée ; Clem n'est pas encore là."""
    return soir(t, [El(f'b_genou{1 + bat(t, 560)}', 198, SOL, clin(t, 1500), 3), To(f'baisse{1 + bat(t, 560)}', 247, SOL, clin(t, 2300))], soleil=.985, livre=True, brule=(B.X5 + 24, 46, 0), dessous=lambda a: B.hache_vol(a, 1e6))
def mains(t, bl, pose, phase):
    """0 : Lisa court et s'arrête à un pas. 1 : il ouvre ses mains, elle les retourne. 2 : il baisse les yeux, Tobie range son épée (ou pas)."""
    e, to = deux(t, bl, pose); x0, xl, xc = (109, 301, 331) if bl else (177, 309, 339); plantee = not bl; four = False
    if phase == 0:
        fin = (xl - x0) / .15; l = Li(f'court{int(t / 82) % 6}', x0 + .15 * t, A.SL) if t < fin else Li('freine', xl, A.SL) if t < fin + 240 else Li(f'droite{bat(t, 560)}', xl, A.SL)
        if bl or t > 1900: c = Cl(f'baisse{bat(t, 420)}', xc, 172 if not bl else A.SC, True)
        else: u = t / 1900; c = Cl(f'marche{int(t / 110) % 8}', 429 + (xc - 429) * u, A.SC + 6 * u, True)
        c = c if not (not bl and t <= 1900) else _p(_sans_panier(int(t / 110) % 8), 32, 62, c[3], c[4], 13, True)
    else:
        yc = A.SC if bl else 172
        if phase == 1:
            k = 'baisse0' if t < 350 else f'mains{bat(t, 420)}'; l = Li(f'droite{bat(t, 560)}' if t < 800 else 'main2' if t < 1500 else 'main3' if t < 2200 else f'main{bat(t, 560)}', xl, A.SL); c = Cl(k, xc, yc, True)
        else:
            c = Cl(f'mains{bat(t, 420)}' if t < 500 else f'mains{2 + bat(t, 420)}', xc, yc, True); l = Li(f'main{bat(t, 560)}' if t < 900 else f'droite{bat(t, 560)}', xl, A.SL)
            if pose and bl: to = to if t < 900 else To('range', 247) if t < 1700 else To(f'nu{bat(t, 560)}', 247, SOL, None, 0, True)
            elif pose:                                         # il va chercher l'épée plantée dans l'herbe, la glisse au fourreau, se retourne
                if t < 500: pass
                elif t < 1300: to = To(f'npas{int(t / 140) % 4}', 392 + 42 * (t - 500) / 800, SOL, dos=True)
                elif t < 1600: to = To('prend', 434, SOL, dos=True)
                else: plantee = False; to = To('range', 434) if t < 2300 else To(f'nu{bat(t, 560)}', 434, SOL, None, 0, True)
            elif not bl:
                if 500 <= t < 1300: to = To(f'npas{int(t / 140) % 4}', 392 + 42 * (t - 500) / 800, SOL, dos=True)
                elif t >= 1300: to = To('prend', 434, SOL, dos=True) if t < 1600 else To(f'debout{1 + bat(t, 480)}', 434); plantee = t < 1600
    return apres(t, bl, [*e, to, c, l], pose, plantee)
def _sans_panier(k):
    def f(): q = K.POSES[f'marche{k}']; s = q['bras']; q['bras'] = 'baisse'; im = np.array(K.clem(0, f'marche{k}')); q['bras'] = s; return im
    return _im(('sp', k), f)


# ---------- la nuit ----------
XF, YF = 322, 177; CLE, LIS, ELO, TOB = 248, 222, 372, 424
def braise(a, t, N=4267.):
    """Petit feu : pierres en rond, bûches croisées, langues de flammes et étincelles. Une boucle dure N ms."""
    s = 2 * math.pi * t / N; rd = random.Random(4); yy, xx = np.mgrid[YF - 40:YF + 12, XF - 30:XF + 30]; z = a[YF - 40:YF + 12, XF - 30:XF + 30]
    m = np.hypot((xx - XF) / 17., (yy - YF) / 5.4) < 1; z[m] = np.array([(40, 26, 30), (62, 40, 38), (96, 44, 30)])[(P.alea(xx, yy, 3 + int(t / 260) % 16) * 2.2 * np.clip(1.4 - np.hypot((xx - XF) / 14., (yy - YF) / 4.6), .2, 1.3)).astype(int).clip(0, 2)][m]
    def pierre(an):
        x, y = XF + 18 * math.cos(an), YF + 5.8 * math.sin(an); w = 3 + rd.random(); q = np.hypot((xx - x) / (w + 1), (yy - y) / (w * .8 + .8)); z[q < 1] = (26, 18, 28); q = np.hypot((xx - x) / w, (yy - y) / (w * .78)); vers = ((xx - x) * (XF - x) / 18 - (yy - y) * .7) / w; z[q < 1] = np.array([(66, 52, 60), (104, 84, 82), (160, 122, 98), (228, 170, 112)])[np.clip(1.5 + 1.7 * vers, 0, 3).astype(int)][q < 1]
    for i in range(1, 7): pierre(math.pi * (1 + i / 7))
    for x0, y0, x1, y1 in ((-13, 2, 9, -5), (13, 3, -8, -5), (-3, 4, 3, -7)):
        for i in range(27):
            u = i / 26; x, y = XF + x0 + (x1 - x0) * u, YF + y0 + (y1 - y0) * u
            for j, c in ((-1, (150, 92, 58)), (0, (92, 52, 42)), (1, (44, 24, 30))): C._pt(a, x, y + j, (255, 150, 60) if j < 1 and u > .7 and P.alea(np.array(i), np.array(j), int(t / 200) % 21) > .45 else c)
    for x0, h, l, g in ((-6, 15, 4.4, 1), (6, 13, 4.2, 4), (0, 25, 6.4, 0)):          # trois langues, la plus haute devant
        h2 = h * (1 + .13 * math.sin(13 * s + g) + .08 * math.sin(21 * s + 2 * g)); v = (YF - 1 - yy) / h2; pen = (2.4 * math.sin(9 * s + g) + 1.5 * math.sin(15 * s + 2 * g)) * np.clip(v, 0, 1) ** 1.5 + x0
        lar = l * np.sqrt(np.clip(v + .12, 0, 1.2)) * np.clip(1 - v, 0, 1) ** .85 * 1.8 + .7 * np.sin(yy * 1.1 + 20 * s) * (v > .3); q = np.abs(xx - XF - pen) / np.maximum(.3, lar); m = (v > -.1) & (v < 1) & (q < 1); z[m] = np.array(C.FEU, float)[np.clip(np.round(5.8 - 3.1 * q - 2.6 * np.clip(v, 0, 1)), 2, 6).astype(int)][m]
    for i in range(1, 7): pierre(math.pi * i / 7)
    for i in range(11):                                       # étincelles : un nombre entier de montées par boucle
        u = (t / N * (2 + i % 3) + rd.random()) % 1; C._pt(a, XF + rd.uniform(-6, 6) + 6 * math.sin(7 * u + i), YF - 16 - 44 * u, C.FEU[max(1, 5 - int(5 * u))]) if u < .9 else rd.uniform(0, 1)


def nuit(t, persos, lune=.3, dessous=None, dessus=None, N=4267., livre=False, brule=None):
    """La même clairière sous la lune : tout refroidit, sauf ce que le feu touche, par paliers. Les ombres fuient le feu."""
    D.LUNE = lune; D.LIVRE = livre; D.DERIVE = 0; w = lambda x: .12 * math.sin(2 * math.pi * t / N - x / 70); a = D.fond(t, 0, w, 0, brule); lunaire = [(a == c).all(-1) for c in D.PALE]; ciel = a.copy(); yy, xx = np.ogrid[:D.HAUT, :D.LARGE]; persos = sorted(persos, key=lambda p: p[4]); vide = np.zeros((D.HAUT, D.LARGE, 3))
    for im, ax, ay, x, y, o in persos:                         # ombres couchées, à l'opposé du feu
        ys, xs = np.nonzero(C.poser(vide, im, x - ax, y - ay)); h = y + 1 - ys; s = 1 if x > XF else -1; Y, X = np.round(y + 1 + h * .10 + (xs - x) * 0).astype(int), np.round(xs + s * h * 1.25).astype(int); ok = (X >= 0) & (X < D.LARGE) & (Y < D.HAUT); m = np.zeros(a.shape[:2], bool); m[Y[ok], X[ok]] = True; m |= V.decale(m, 1, 0) | V.decale(m, 0, 1); m[:y - 1] = False; a[m] = a[m] * (.5, .48, .6); C.ombre(a, x, y, o)
    if dessous: dessous(a)
    for im, ax, ay, x, y, o in persos:                         # liseré de feu du côté des flammes
        i = im.astype(float); v = im[..., 3] > 0; r = np.pad(v, 1); b = (~r[1:-1, 2:] if x < XF else ~r[1:-1, :-2]) & v; f = max(.15, .62 - abs(x - XF) / 330); i[b, :3] = i[b, :3] * (1 - f) + np.array((255, 176, 92)) * f; C.poser(a, np.uint8(i), x - ax, y - ay)
    if dessus: dessus(a)
    D.devant(a, t, 0, w, brule)
    s = 2 * math.pi * t / N; tr = 1 + .035 * math.sin(11 * s) + .025 * math.sin(17 * s + 1); e = np.hypot((xx - XF) / (205 * tr), (yy - YF + 14) / (84 * tr)) + .03 * np.sin(xx / 9. + 2 * np.sin(yy / 7.)); h = (np.round(np.clip(1 - e, 0, 1) * 10) / 10)[..., None] ** .8
    l = (a @ (.3, .55, .15))[..., None]; froid = l * np.array((.24, .40, .66)) + a * np.array((.34, .24, .24)); chaud = a * np.array((1.06, .86, .70)) + np.array((16, 6, 0)); v = froid * (1 - h) + chaud * h
    cm = (np.abs(a - ciel).sum(-1) < 1) & (yy < 125) & (a[..., 2] > a[..., 0] * 1.35); v[cm] = a[cm] * .3 + v[cm] * .7
    for m, c in zip(lunaire, D.PALE): m = m & (a == c).all(-1); v[m] = c
    a = v; braise(a, t, N); D.vie(a, t, .6); return np.uint8(np.clip(a[:HV], 0, 255))


def noircie(im, ax):
    """La main tendue de Lisa, prise par l'ombre : doigts noirs, veines jusqu'au poignet."""
    im = im.copy(); y, x = np.nonzero((im[..., 3] > 0) & (im[..., 0] > 150) & (im[..., 0] > im[..., 2] + 30)); m = x >= ax + 13; y, x = y[m], x[m]; im[y, x, :3] = np.where((im[y, x, 0] > 215)[:, None], (92, 84, 128), (34, 26, 46)); return im
def panier_sol(a, x=268, y=184, fleurs=True):
    C.ombre(a, x, y, 9); C.poser(a, np.array(K.panier(False)), x - 7, y - 16)
    if fleurs:                                                # les fleurs triées en deux petits tas
        for i, (u, v) in enumerate(((-26, 0), (-22, 1), (-24, -2), (-19, -1), (-15, 2), (14, 1), (17, 0), (15, -2))):
            for p, q, c in ((0, 1, A.GRIS), (-1, 0, A.BLANC), (1, 0, A.CREME), (0, -1, A.BLANC), (0, 0, A.COEUR)): C._pt(a, x + u + p, y + v + q, c)
            C._pt(a, x + u - 2, y + v + 2, (86, 128, 70)); C._pt(a, x + u - 3, y + v + 2, (56, 92, 58))
def tob(t, pose, livre=False):
    k = bat(t, 710); return To(f'lit_debout{k}', TOB, 171, clin(t, 1300, 3300), 0, pose, 'livre') if livre else To(f'nu{k}' if pose else f'debout{1 + k}', TOB, 171, clin(t, 1300, 3300), 0, pose)
def elo(t, bl): return El(f'feu{bat(t, 610)}', ELO, 177, clin(t, 700, 2900), 2 if bl else None, True)
def feu(t, bl, pose, quoi):
    """quoi : trie, frappe, soin, main, lune, livre, lever."""
    lune = .30; cl = Cl(f'trie{int(t / 533) % 2}', CLE, 175); li = Li(f'epaule{bat(t, 610)}', LIS, 177); e, to = elo(t, bl), tob(t, pose, quoi == 'livre'); fl = True; dessus = None; dessous = lambda a: (panier_sol(a, fleurs=fl), hache(a, 404, 186))
    if quoi == 'trie': li = Li(f'feu{bat(t, 610)}', LIS, 177)
    if quoi == 'frappe': li = Li(f'feu{bat(t, 610)}', LIS, 177) if t < 500 else Li('frappe0', LIS, 177) if t < 800 else Li('frappe1', LIS, 177) if t < 980 else li; cl = cl if not 800 <= t < 980 else Cl('assis2', CLE + 2, 175)
    if quoi == 'soin': e = El(f'soin{bat(t, 610)}', 285, 179, clin(t, 1500), 2, True); cl = Cl(f'soigne{int(t / 710) % 2}', CLE, 175); dessous = lambda a: hache(a, 404, 186)
    if quoi == 'main':
        cl = Cl(f'soigne{int(t / 1067) % 2}', CLE + 3, 175, True); li = Li(f'tend{bat(t, 610)}', LIS - 10, 177); li = (_im(('noir', bat(t, 610)), lambda: noircie(li[0], li[1])), *li[1:])
        def dessus(a):                                         # sous le gant ouvert, les doigts noirs, un souffle froid
            x, y = LIS + 10, 160
            for i in range(5):
                u = (t / 4267 * 3 + i / 5) % 1; C._pt(a, x - 2 + i + 2 * math.sin(6 * u + i), y - 3 - 13 * u, ((150, 176, 214), (104, 124, 176), (70, 80, 130))[int(u * 3)])
    if quoi in ('lune', 'livre'): lune = .30 + .5 * lisse(t / 3600) if quoi == 'lune' else .8
    if quoi == 'lever':
        lune = .8; fl = t < 700; q = t - 1300
        if t >= 700: cl = Cl('soigne1', CLE, 175) if t < 1300 else Cl(f'panier{bat(t, 610)}', CLE, 175)
        if t >= 1700: li = Li('main2' if t < 2600 else f'main{bat(t, 560)}', LIS - 11, 177)
        dessous = lambda a: (panier_sol(a, fleurs=fl) if t < 1300 else None, hache(a, 404, 186))
    return nuit(t, [cl, li, e, to], lune, dessous, dessus, livre=quoi != 'livre', brule=(B.X5 + 24, 46, 0) if bl else (V.FINT, 62, 0))


# ---------- la liste : nom -> (fonction, durée totale, début de la boucle finale), en ms ----------
S = {'approche-vides': (approche, 4800, 4733, dict(haut=False)), 'approche-levee': (approche, 3733, 3667, dict(haut=True)), 'guet': (guet, 6400, 0), 'depart': (depart, 9600, 3200), 'vides': (vides, 6400, 0), 'ferme': (ferme, 4200, 1000), 'ramasse': (ramasse, 7100, 3900), 'levee': (levee, 6400, 0), 'tire': (tire, 8400, 5200)}
for bl in (0, 1):
    for po in (0, 1):
        n = ('valide', 'blesse')[bl] + ('-gardee', '-posee')[po]; k = dict(bl=bl, pose=po)
        S[f'choix-{n}'] = (choix, 4600, 1400, k)
        for i, (nom, d, b) in enumerate((('course', 5400, 2200), ('mains', 5440, 2240), ('baisse', 5660, 2460))): S[f'{nom}-{n}'] = (mains, d, b, dict(k, phase=i))
        for q, d, b in (('trie', 4267, 0), ('frappe', 5200, 1000), ('main', 4267, 0), ('lune', 8000, 3733), ('livre', 4267, 0), ('lever', 7000, 2733), *([('soin', 4267, 0)] if bl else [])): S[f'feu-{q}-{n}'] = (feu, d, b, dict(k, quoi=q))
S['fin-valide'], S['fin-blesse'], S['repit'] = [(f, 3200, 0, dict(bl=bl, pose=0, **k)) for f, bl, k in ((choix, 0, dict(attend=True)), (choix, 1, dict(attend=True)), (repit, 1, {}))]
def une(v): n, i = v; D.BOUCLE = None if n.startswith('feu') else 3200.; f, *_ = S[n]; k = S[n][3] if len(S[n]) > 3 else {}; return f(i * PAS, **k)
def rendre(v):
    n, out = v; N = round(S[n][1] / PAS); im = [une((n, i)) for i in range(N)]
    p = np.concatenate([i[::2, ::2] for i in im[::6]]); p = Image.fromarray(p).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0); V.planche([np.asarray(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB')) for i in im], os.path.join(out, n + '.webp')); return n, N, round(S[n][2] / PAS)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'voir':
        l = [a.split('@') for a in sys.argv[3:]]; c = Image.new('RGB', (LV * 2, HV * -(-len(l) // 2)))
        for i, (n, t) in enumerate(l): f = S[n]; c.paste(Image.fromarray(f[0](float(t), **(f[3] if len(f) > 3 else {}))), (i % 2 * LV, i // 2 * HV))
        c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(os.path.join(out, 'voir.png')); sys.exit()
    noms = sys.argv[2:] or list(S); f = os.path.join(out, 'liste.json'); L = json.load(open(f)) if os.path.exists(f) else {}
    with Pool(4) as p:
        for n, N, b in p.imap_unordered(rendre, [(n, out) for n in noms]): L[n] = dict(images=N, boucle=[b, N - 1]); print(n, N, flush=True)
    json.dump(L, open(f, 'w'), indent=1)
