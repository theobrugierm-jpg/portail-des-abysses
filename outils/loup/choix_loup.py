"""Les deux suites de « L'attaque du loup », selon le choix du joueur (demande de Théo, 27/12/2026). Partent de sa dernière image.
combat : Elodie et Lisa se battent ; le loup vise Lisa, Elodie l'arrête en plein bond.
poids  : Elodie écrase le loup par la gravité ; il perd connaissance, elle aussi ; au réveil, Lisa l'a pansé.
Usage : python3 choix_loup.py combat|poids dossier [instants de l'action à contrôler...]   (sans instants : planche WebP, affiche et nombre d'images)"""
import math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
import attaque_loup as Q
A, C, D, P, L, H, hx = Q.A, Q.C, Q.D, Q.P, Q.L, Q.H, Q.hx
entre, lisse = Q.entre, Q.lisse
VERT = [c[:3] for c in A.EC.ENERGIE]
LIN = ((232, 223, 204), (190, 178, 160), (120, 104, 96))
POIL = [hx(c) for c in ('5a3020', '7a4426', '9a5a30', 'b8783e', 'd8a060', 'f0c890', 'fff0c8')]

# --- Poses ajoutées à celles d'acteurs.py et de loup_profil.py.
_bas = dict(bassin=(34, 18), gueule=0, ar=((10, 0, 15), (20, 0, 15)))
P.POSES.update({
    'gisant': dict(_bas, epaule=(-34, 20), tete_=(-38, -4), ang=4, av=((-74, 0, 180), (-66, 0, 180)), queue=(-8, -40), oeil='clos'),
    'gisant_oeil': dict(_bas, epaule=(-34, 20), tete_=(-38, -3), ang=3, av=((-74, 0, 180), (-66, 0, 180)), queue=(-8, -40)),
    'releve': dict(_bas, epaule=(-33, 27), tete_=(-35, 8), ang=-4, gueule=.35, av=((-66, 0, 180), (-54, 0, 180)), queue=(-10, -30)),
    'souffle': dict(_bas, epaule=(-34, 21), bassin=(34, 19), tete_=(-38, -5), ang=4, av=((-74, 0, 180), (-66, 0, 180)), queue=(-8, -38), oeil='clos'),
    'ecrase0': dict(_bas, epaule=(-34, 19), bassin=(34, 16), tete_=(-38, -4), ang=2, gueule=.5, av=((-78, 0, 180), (-64, 0, 180)), ar=((4, 0, 12), (24, 0, 12)), queue=(-4, -10)),
    'ecrase1': dict(_bas, epaule=(-34, 21), bassin=(34, 17), tete_=(-37, -2), ang=-2, gueule=.65, av=((-77, 0, 180), (-63, 0, 180)), ar=((4, 0, 12), (24, 0, 12)), queue=(-2, -10)),
    'lutte': dict(epaule=(-32, 38), bassin=(33, 26), tete_=(-32, 6), ang=-14, gueule=.8, av=((-56, 0, 180), (-40, 0, 180)), ar=((8, 0, 30), (24, 0, 30)), queue=(-10, -10)),
})
A.POSES_E.update({
    'mains0': dict(bassin=(0, 1), penche=1, pieds=((44, 0, 0), (28, 0, 0)), bout=(48, 38), libre=(55, 36), cheveux=(118, 20, 0), nue=True),
    'mains1': dict(bassin=(0, 2), penche=1, pieds=((44, 0, 0), (28, 0, 0)), bout=(48, 38), libre=(55, 36), cheveux=(114, 20, .7), nue=True),
    'avance': dict(bassin=(1, 1), penche=2, pieds=((48, 2, -10), (27, 0, 20)), bout=(49, 37), libre=(56, 35), cheveux=(128, 15, 1), nue=True),
    'paume': dict(bassin=(-1, 4), penche=0, tete=(-1, 0), pieds=((47, 0, 0), (24, 0, 0)), bout=(50, 33), libre=(57, 29), cheveux=(95, 25, 1), nue=True),
    'charge0': dict(bassin=(-1, 4), penche=1, pieds=((48, 0, 0), (24, 0, 0)), bout=(50, 29), libre=(56, 27), cheveux=(150, -10, 1), yeux=1, nue=True),
    'charge1': dict(bassin=(-1, 5), penche=1, pieds=((48, 0, 0), (24, 0, 0)), bout=(50, 29), libre=(56, 27), cheveux=(160, -15, 2), yeux=1, nue=True),
    'pousse0': dict(bassin=(0, 7), penche=5, tete=(0, 1), pieds=((49, 0, 0), (23, 0, 0)), bout=(51, 39), libre=(57, 38), cheveux=(100, 10, 1), jupe=-1, yeux=1, nue=True),
    'pousse1': dict(bassin=(0, 8), penche=6, tete=(0, 1), pieds=((49, 0, 0), (23, 0, 0)), bout=(51, 39), libre=(57, 38), cheveux=(96, 10, 2), jupe=-1, yeux=1, nue=True),
    'genou0': dict(bassin=(1, 12), penche=6, tete=(0, 1), pieds=((49, 0, 0), (21, 0, 55)), bout=(50, 37), libre=(56, 35), cheveux=(100, 10, 1), yeux=1, nue=True),
    'genou1': dict(bassin=(1, 13), penche=7, tete=(0, 2), pieds=((49, 0, 0), (21, 0, 55)), bout=(50, 38), libre=(56, 36), cheveux=(98, 10, 2), yeux=1, nue=True),
    'vide': dict(bassin=(0, 12), penche=0, tete=(0, 1), pieds=((49, 0, 0), (21, 0, 55)), bout=(34, 45), libre=(46, 44), cheveux=(105, 15, 1), nue=True),
    'penche_arr': dict(bassin=(-1, 12), penche=-6, tete=(-1, 2), pieds=((50, 0, 0), (24, 0, 40)), bout=(28, 44), libre=(42, 44), cheveux=(95, 30, 2), nue=True),
    'fend': dict(bassin=(3, 0), penche=7, tete=(0, 0), pieds=((48, 8, 10), (24, 10, 55)), bout=(47, 16), angle=-30, glisse=6, cheveux=(205, -30, 2), jupe=-3),
    **{n: A.EC.POSES[n] for n in ('bond', 'recul', 'mi_arme', 'mi_frappe', 'passe', 'arme3', 'frappe5', 'tient5', 'suit5', 'toise0', 'toise1', 'souffle0', 'souffle1', 'para_arme')},
})
_ass = A.POSES_E['assis']; A.POSES_E['assis1'] = dict(_ass, bassin=(-3, 15), cheveux=(108, 20, 1.7))
_k = dict(bassin=(1, 12), penche=4, pieds=((49, 0, 0), (21, 0, 55)), nue=True, sol=True)
A.POSES_L.update({
    'lache': dict(bassin=(-1, 1), penche=-1, pieds=((42, 0, 0), (28, 0, 0)), arc=(55, 29), incl=2, tire=(25, 31), vent=.6, phase=1),
    'recule': dict(bassin=(-3, 5), penche=-5, pieds=((48, 1, -20), (24, 0, 0)), arc=(53, 30), incl=-12, tire=(35, 26), vent=-1.6, phase=1),
    'bas0': dict(bassin=(0, 1), pieds=((42, 0, 0), (29, 0, 0)), arc=(47, 42), incl=30, tire=(30, 42), vent=.3, phase=0),
    'bas1': dict(bassin=(0, 1), pieds=((42, 0, 0), (29, 0, 0)), arc=(47, 42), incl=30, tire=(30, 42), vent=.3, phase=1.4),
    **{f'nue{k}': dict(A.POSES_L[f'court{k}'], nue=True) for k in range(6)},
    'veille0': dict(_k, arc=(53, 42), tire=(47, 42), vent=.2, phase=0), 'veille1': dict(_k, arc=(53, 41), tire=(48, 43), vent=.2, phase=1.4),
    'panse0': dict(_k, arc=(57, 33), tire=(51, 36), vent=.2, phase=0), 'panse1': dict(_k, arc=(58, 28), tire=(48, 38), vent=.2, phase=1), 'panse2': dict(_k, arc=(56, 37), tire=(53, 31), vent=.2, phase=2),
})
WX, WY = 126, 24                                          # le loup de trois quarts, à la fin de la première scène
CTR = Q.LX0 - 49                                          # d'où sa patte atteint Elodie, debout en x = 97


# ---------- 1. Le combat ----------
class Combat:
    TIR1, CHARGE, ARME, PATTE, CONTRE, CERNE, VISE, COURT, BOND, TIR2, COUP, TOMBE, OEIL, MORT, FIN = 520, 820, 1240, 1640, 2120, 2620, 3300, 3560, 4000, 3900, 4330, 4800, 6000, 6900, 8700
    EX, EY = 116, 156                                      # où elle arrête le bond
    temps = C.Temps(arrets=[(PATTE, 70), (CONTRE, 110), (TIR2, 60), (COUP, 230)], ralentis=[(COUP - 150, COUP, .35), (COUP, COUP + 130, .45)])
    poster = COUP + 1

    def loup(s, t):
        """(pose, x du centre, y du sol, hauteur) ; None : de trois quarts, comme à la fin de la première scène."""
        e = entre
        if t < s.TIR1 - 20: return None
        if t < s.CHARGE: return 'ramasse', 214 - 5 * e(t, s.TIR1, s.CHARGE), 140 + 5 * e(t, s.TIR1, s.TIR1 + 130), 0
        if t < s.ARME: u = e(t, s.CHARGE, s.ARME); return f'course{int((t - s.CHARGE) / 75) % 4}', 209 + (CTR + 10 - 209) * u, 145 + 22 * u, 0
        if t < s.PATTE: return 'arme', CTR + 10 - 4 * e(t, s.ARME, s.PATTE), 167, 0
        if t < s.PATTE + 130: return 'frappe', CTR - 2, 167, 4
        if t < s.CONTRE: return 'suite', CTR - 4, 167, 0
        if t < s.CONTRE + 330: u = e(t, s.CONTRE, s.CONTRE + 330); return 'touche', CTR - 4 + 34 * (1 - (1 - u) ** 2), 167 - 6 * u, 9 * 4 * u * (1 - u)
        if t < s.CERNE: u = e(t, s.CONTRE + 330, s.CERNE); return 'derape', CTR + 30 + 10 * u, 161 - 2 * u, 0
        x1 = CTR + 40
        if t < s.VISE: u = e(t, s.CERNE, s.VISE); return f'boite{int((t - s.CERNE) / 170) % 2}', x1 + (222 - x1) * u, 159 - 19 * u, 0
        if t < s.COURT: return 'ramasse', 222 + 4 * e(t, s.VISE, s.COURT), 140, 0
        if t < s.BOND: u = e(t, s.COURT, s.BOND); return f'course{int((t - s.COURT) / 75) % 4}', 226 - 28 * u, 140, 0
        if t < s.COUP: u = e(t, s.BOND, s.COUP); return ('bond1' if u < .6 else 'bond2'), 198 + (s.CX - 198) * u, 140 + 2 * u, 40 * u * (1 - u) + 10 * u
        z0 = 10
        if t < s.TOMBE: u = e(t, s.COUP, s.TOMBE); return 'touche', s.CX + (212 - s.CX) * u, 142, z0 * (1 - u) + 40 * u * (1 - u)
        if t < s.TOMBE + 260: u = e(t, s.TOMBE, s.TOMBE + 260); return 'derape', 212 + 14 * (1 - (1 - u) ** 2), 142, 0
        if t < s.OEIL: return 'gisant_oeil', 226 + 4 * lisse(e(t, s.TOMBE + 260, s.TOMBE + 600)), 142, 0
        if t < s.OEIL + 520: return 'releve', 230, 142, 0
        return ('gisant_oeil' if t < s.MORT else 'gisant'), 230, 142, 0

    def elodie(s, t):
        if t < s.CHARGE: return 'combat0', 97, 171, 0, 'plisse' if t > s.TIR1 else None
        if t < s.PATTE - 130: return ('para_arme' if t > s.ARME else 'combat1'), 97, 171, 0, 'grand' if t < s.ARME + 150 else 'plisse'
        if t < s.PATTE + 60: u = entre(t, s.PATTE - 130, s.PATTE + 60); return 'recul', 97 - 22 * u, 171, 14 * 4 * u * (1 - u), 'plisse'
        if t < s.CONTRE - 190: return 'recul', 75 - 2 * entre(t, s.PATTE + 60, s.CONTRE - 190), 171, 0, 'plisse'
        if t < s.CONTRE - 20: return 'mi_arme', 73 + 6 * entre(t, s.CONTRE - 190, s.CONTRE - 20), 171, 0, 'plisse'
        if t < s.CONTRE + 260: return 'mi_frappe', s.FX, 171, 0, 'plisse'
        if t < s.CERNE + 150: return 'suit5', s.FX, 171, 0, 'plisse'
        if t < s.COURT + 120: return f'combat{int(t / 330) % 2}', s.FX, 171, 0, 'grand' if t > s.COURT - 60 else None
        x0 = s.FX
        if t < s.BOND + 40: u = entre(t, s.COURT + 120, s.BOND + 40); return ('passe' if int((t - s.COURT) / 90) % 2 else 'para_arme'), x0 + (s.EX - 8 - x0) * u, 171 + (s.EY - 171) * u, 3 * abs(math.sin(u * 6)), 'plisse'
        if t < s.COUP - 15: u = entre(t, s.BOND + 40, s.COUP - 15); return ('arme3' if u < .3 else 'bond'), s.EX - 8 + 8 * u, s.EY, 14 * u, 'plisse'
        if t < s.COUP + 110: return 'fend', s.EX, s.EY, 14, 'ferme'
        if t < s.COUP + 230: return 'frappe5', s.EX, s.EY, 14 * (1 - entre(t, s.COUP + 110, s.COUP + 230)), 'ferme'
        if t < s.TOMBE + 250: return 'tient5', s.EX, s.EY, 0, 'plisse'
        if t < s.TOMBE + 480: u = entre(t, s.TOMBE + 250, s.TOMBE + 480); return 'recul', s.EX - 21 * u, s.EY, 5 * 4 * u * (1 - u), 'plisse'
        if t < s.OEIL: return 'suit5', s.EX - 21, s.EY, 0, None
        if t < s.OEIL + 560: return 'para_arme', s.EX - 24, s.EY, 0, 'grand'
        if t < s.MORT + 300: return 'toise0', s.EX - 24, s.EY, 0, None
        return f'souffle{int((t - s.MORT) / 560) % 2}', s.EX - 24, s.EY, 0, 'clos' if s.MORT + 700 < t < s.MORT + 1300 else None

    def lisa(s, t):
        if t < s.TIR1: return 'vise0', 51, 134, 0
        if t < s.CHARGE + 200: return 'lache', 51, 134, 0
        if t < s.PATTE + 60: return 'encoche', 51, 134, 0
        if t < s.TIR2: return f'vise{int(t / 210) % 4}', 51, 134, 0
        if t < s.BOND + 60: return 'lache', 51, 134, 0
        if t < s.TOMBE + 300: u = entre(t, s.BOND + 60, s.BOND + 260); return 'recule', 51 - 12 * u, 134, 7 * 4 * u * (1 - u)
        if t < s.OEIL: return 'encoche', 40, 134, 0
        if t < s.MORT + 200: return 'encoche', 40, 134, 0
        return f'bas{int(t / 620) % 2}', 40, 134, 0

    def piquees(s, t, w):
        """Flèches plantées dans le loup : (x, y, angle, instant)."""
        l = [(x, y, g, -999) for (x, y), g in zip(flanc(w), (156, 168, 146))]
        if t >= s.TIR2: x, y = w[3]['flanc'][0]; l.append((w[1] + x - 14, w[2] + y + 7, 172, s.TIR2))
        return l

    def sol(s, a, t):
        if t > s.PATTE: sillons(a, 100, 80, 169, (t - s.PATTE) / 110)
        if t > s.TOMBE: sillons(a, 180, 212, 141, (t - s.TOMBE) / 260)

    def arriere(s, a, t, r, R):
        q = r - R(s.TIR1); x, y = 288, 100                  # la première flèche se plante dans la souche
        if 0 <= q < 90: vol(a, 72 + 216 * q / 90, 105 - 5 * q / 90, 178)
        elif q >= 90: Q.fleche(a, x, y, 17, 172 + round(5 * math.exp(-(q - 60) / 90) * math.cos(q / 11)))

    def effets(s, a, t, r, R, w, e, mc):
        q = lambda x: r - R(x)
        u = (r - R(s.TIR2) + 90) / 90
        if 0 <= u < 1: x, y = s.piquees(s.TIR2, corps_loup(s, s.TIR2))[3][:2]; vol(a, 72 + (x - 72) * u, 105 + (y - 105) * u, 180 - math.degrees(math.atan2(y - 105, x - 72)))
        s2 = q(s.TIR2)
        if 0 <= s2 < 400 and t >= s.TIR2: x, y = s.piquees(t, w)[3][:2]; C.etoile(a, x, y, s2, 9, Q.BLANC, axe=.1, duree=100); C.etincelles(a, x, y, s2, math.pi, 9, 1.5, .2, 320, POIL, 64)
        for k in range(4): C.poussiere(a, 236 - 24 * k, 141 + 6 * k, q(s.CHARGE + 105 * k), 1, 1.1, 460, 40 + k)
        for i in range(3): C.poussiere(a, 76 + 18 * i, 172, q(s.PATTE) - 30 * i, (-1, 1, 1)[i], 1.4, 560, 10 + i)
        C.etincelles(a, 84, 170, q(s.PATTE), -1.4, 14, 1.3, .22, 460, [*C.TERRE, *C.TERRE[-1:] * 3], 14, 173)
        n = q(s.CONTRE)
        if n >= 0: x, y = s.touche1; C.etoile(a, x, y, n, 13, Q.BLANC, axe=-.3, duree=130); C.etincelles(a, x, y, n, -.6, 20, 1.5, .28, 460, POIL, 15, 172); C.poussiere(a, s.FX + 8, 172, n, 1, 1., 480, 16)
        for k in range(3): C.poussiere(a, CTR - 12 + 22 * k, 162, q(s.CONTRE + 330) - 50 * k, (1, -1)[k % 2], 1.2, 540, 20 + k)
        for k in range(3): C.poussiere(a, 250 - 22 * k, 141, q(s.COURT + 110 * k), 1, 1.1, 460, 50 + k)
        C.poussiere(a, 214, 141, q(s.BOND), 1, 1.4, 520, 55); C.poussiere(a, 78, 170, q(s.COURT + 150), -1, 1., 420, 56)
        if s.COUP - 15 <= t < s.COUP + 90: C.croissant(a, round(s.EX + 4), s.EY - 54, 38, -2.7, -.5, 8, C.ACIER, u=max(0, t - s.COUP) / 95)
        n = q(s.COUP) - 5 * C.IMAGE
        if n >= 0:
            x, y = s.touche2; C.etoile(a, x, y, n, 18, Q.BLANC, axe=-.4, duree=150); C.etincelles(a, x, y, n, -.5, 28, 1.6, .38, 640, POIL, 60, 160); C.anneau(a, x, y, n, 60, 300, Q.BLANC, .6)
            Q.feuilles(a, x + 20, y - 20, n, 20, 61, 1.3)
        for k in range(6): C.poussiere(a, 166 + 22 * k, 143, q(s.TOMBE) - 35 * k, (-1, 1)[k % 2], 1.6, 700, 70 + k)
        Q.feuilles(a, 218, 128, q(s.TOMBE), 26, 71, 1.2)
        C.poussiere(a, 150, 143, q(s.OEIL + 520), -1, .9, 520, 77)

    def secousses(s, R): return [(R(s.PATTE), .5, (0, 1)), (R(s.CONTRE), .5, (1, 0)), (R(s.TIR2), .3, (1, 0)), (R(s.COUP) + 5 * C.IMAGE, 1., (1, -.2)), (R(s.TOMBE), .7, (0, 1))]
    def gros(s, k): return gros_plan(k, corps_loup(s, s.COUP - 1), ('fend', s.EX, s.EY, 14, 'ferme'), s.touche2, [(44, 14, 34), (150, 38, 34), (240, 140, 46), (255, 242, 200)], -.4)
    grand = COUP
    def nuit(s, t): return .55 * lisse(entre(t, s.COUP - 260, s.COUP - 110)) * (t < s.COUP + 60)


# ---------- 2. Le poids ----------
class Poids:
    BAISSE, LACHE, PAS, RUGIT, RAMASSE, COURT, BOND, GEL, ECRASE, LUTTE, REPRISE, OEIL, FINI, CHUTE, VIENT, NOIR, REVEIL, OUVRE, ASSIS, FINP, FIN = 380, 760, 1150, 1650, 2150, 2430, 2800, 3080, 3620, 4420, 4900, 5550, 6150, 6750, 6500, 7900, 9100, 9900, 10700, 12100, 13900
    EX, EY, GX = 101, 170, 236                             # Elodie ; centre du loup écrasé
    temps = C.Temps(arrets=[(ECRASE, 230), (REPRISE, 110)], ralentis=[(GEL - 90, GEL, .45), (ECRASE, ECRASE + 120, .5)])
    poster = ECRASE + 400
    grand = ECRASE

    def loup(s, t):
        e = entre
        if t < s.RAMASSE: return None
        if t < s.COURT: return 'ramasse', 216 + 5 * e(t, s.RAMASSE, s.COURT), 140, 0
        if t < s.BOND: u = e(t, s.COURT, s.BOND); return f'course{int((t - s.COURT) / 75) % 4}', 221 + 9 * u, 140 + 12 * u, 0
        if t < s.GEL: u = e(t, s.BOND, s.GEL); return ('bond1' if u < .55 else 'bond2'), 230 - (230 - s.GX) * u, 152 + 6 * u, 34 * math.sin(math.pi / 2 * u)
        if t < s.ECRASE - 60: return 'bond2', s.GX, 158, 34 + 3 * e(t, s.GEL, s.ECRASE - 60)
        if t < s.ECRASE: return 'bond2', s.GX, 158, 37 * (1 - e(t, s.ECRASE - 60, s.ECRASE) ** 2)
        if t < s.LUTTE: return f'ecrase{int(t / 90) % 2}', s.GX, 158, 0
        if t < s.REPRISE: return 'lutte', s.GX, 158, 0
        if t < s.OEIL: return f'ecrase{int(t / 120) % 2}', s.GX, 158, 0
        if t < s.NOIR + 300: return 'gisant', s.GX, 158, 0
        return ('gisant' if int(t / 900) % 2 else 'souffle'), s.GX, 158, 0

    def elodie(s, t):
        k = int(t / 90) % 2
        if t < s.BAISSE: return 'combat0', 97, 171, 0, None
        if t < s.LACHE: return 'toise0', 97, 171, 0, None
        if t < s.PAS: return f'mains{int(t / 300) % 2}', 97, 171, 0, None
        if t < s.PAS + 220: return 'avance', 97 + 3 * entre(t, s.PAS, s.PAS + 220), 171, 0, None
        if t < s.RAMASSE: return f'mains{int(t / 300) % 2}', 100 + entre(t, s.PAS + 220, s.PAS + 400), s.EY, 0, 'clos' if s.PAS + 330 < t < s.PAS + 430 else 'grand' if t > s.RUGIT else None
        if t < s.BOND: return f'mains{int(t / 200) % 2}', s.EX, s.EY, 0, 'grand'
        if t < s.GEL: return 'paume', s.EX, s.EY, 0, 'ferme' if t > s.GEL - 120 else 'grand'
        if t < s.ECRASE - 60: return f'charge{int(t / 130) % 2}', s.EX, s.EY, 0, None
        if t < s.REPRISE - 40: return f'pousse{k}', s.EX, s.EY, 0, None
        if t < s.FINI: return f'genou{k}', s.EX, s.EY, 0, None
        if t < s.CHUTE - 160: return 'vide', s.EX, s.EY, 0, 'grand' if t < s.FINI + 230 else 'clos'
        if t < s.CHUTE: return 'penche_arr', s.EX - 3, s.EY, 0, 'clos'
        if t < s.ASSIS: return 'couche', s.EX - 14, s.EY - 1, 0, 'clos'
        if t < s.ASSIS + 900: return 'assis', s.EX - 14, s.EY, 0, 'plisse' if t < s.ASSIS + 350 else 'clos' if t < s.ASSIS + 460 else 'grand'
        return f'assis{int(t / 600) % 2 or ""}', s.EX - 14, s.EY, 0, None

    def lisa(s, t):
        if t < s.GEL: return f'vise{int(t / (210 if t < s.RAMASSE else 110)) % 4 if t > 60 else 0}', 51, 134, 0
        if t < s.VIENT: return 'recule' if t < s.LUTTE + 200 else 'bas0', 47 + 4 * (t < s.GEL + 60), 134, 0
        if t < s.VIENT + 460: u = entre(t, s.VIENT, s.VIENT + 460); return f'nue{int((t - s.VIENT) / 76) % 6}', 47 + 11 * u, 134 + 24 * u, 0
        if t < s.NOIR + 300: return f'veille{int(t / 420) % 2}', 58, 159, 0
        if t < s.FINP: return f'panse{int(t / 330) % 3}', 207, 172, 0
        return f'veille{int(t / 700) % 2}', 207, 172, 0

    def piquees(s, t, w):
        return [] if t > s.NOIR + 300 else [(x, y, g, -999) for (x, y), g in zip(flanc(w), (156, 168, 146))]

    def sol(s, a, t):
        """Le sol s'enfonce sous le loup, et la marque reste."""
        if t < s.ECRASE: return
        k = .8 + .1 * lisse(entre(t, s.ECRASE, s.ECRASE + 200)) + .1 * (t >= s.REPRISE); x0, y0 = s.GX - 6, 157
        an = np.arctan2((D.yy - y0) * 5, D.xx - x0); d = np.hypot((D.xx - x0) / (100 * k), (D.yy - y0) / (19 * k)) + .05 * np.sin(an * 9) + .03 * np.sin(an * 23 + 1)
        a[d < 1] = D.TERRE[1]; a[d < .93] = D.TERRE[2]; a[d < .72] = D.TERRE[1]; b = (d < 1) & (D.yy > y0) & (d > .9); a[b] = D.TERRE[4]
        rd = random.Random(8)
        for i in range(15):                                 # fissures
            g = i / 15 * 2 * math.pi + rd.uniform(-.15, .15); x, y = x0 + 88 * k * math.cos(g), y0 + 17 * k * math.sin(g)
            for j in range(int(rd.uniform(10, 34) * (k - .5) * 2)):
                x += math.cos(g) * 1.2 + rd.choice((-.6, 0, .6)); y += math.sin(g) * .45 + rd.choice((-.5, 0, .5)); C._pt(a, x, y, D.TERRE[0]); C._pt(a, x, y + 1, D.TERRE[3])

    def arriere(s, a, t, r, R):
        f = s.force(t, r)
        if f > 0:                                          # cercles de poids qui se resserrent sur le loup
            for i in range(4):
                u = 1 - (r / 900 + i / 4) % 1; x0, y0 = s.GX - 6, 157; d = np.hypot((D.xx - x0) / (40 + 96 * u), (D.yy - y0) / (7 + 19 * u)); an = np.arctan2(D.yy - y0, D.xx - x0)
                m = (np.abs(d - 1) < .02 + .012 * f) & (np.sin(an * 11 + i * 2) > .2 - f) & (D.yy > 100); a[m] = VERT[3 if u > .5 else 4]
            d = np.hypot((D.xx - s.EX) / 26, (D.yy - s.EY) / 5) + .12 * np.sin(D.xx * 1.3); a[(d < 1) & (d > .72)] = VERT[3]; a[(d < 1.12) & (d >= 1)] = VERT[2]
        if t > s.LACHE:                                     # la hache tombée
            u = entre(t, s.LACHE, s.LACHE + 230); im = A.hache_seule(12 + round(40 * (1 - u))).copy(); C.poser(a, im, round(74 - 36 + 12 * (1 - u)), round(161 - 36 - 26 * (1 - u * u)))
        if t > s.VIENT and not hasattr(s, '_arc'):
            im = Image.new('RGBA', (70, 70)); A.arc(im, 35, 35, 84, None, False); s._arc = A.fini(im)
        if t > s.VIENT: C.poser(a, s._arc, 36 - 35, 137 - 30)

    def force(s, t, r):
        if t < s.GEL or t > s.FINI: return 0
        return min(1, (t - s.GEL) / 250) * (1 if t < s.OEIL else 1 - .5 * entre(t, s.OEIL, s.FINI)) * (.86 + .14 * math.sin(r / 60))

    def effets(s, a, t, r, R, w, e, mc):
        q = lambda x: r - R(x); f = s.force(t, r)
        C.poussiere(a, 84, 173, q(s.LACHE + 230), 1, .7, 400, 5); C.poussiere(a, 66, 173, q(s.LACHE + 230), -1, .7, 400, 6)
        for k in range(3): C.poussiere(a, 240 - 20 * k, 141 + 4 * k, q(s.COURT + 110 * k), 1, 1.1, 460, 40 + k)
        C.poussiere(a, 226, 153, q(s.BOND), 1, 1.5, 520, 50)
        if s.GEL <= t < s.ECRASE:                          # le silence : les pierres décollent, l'air se fige
            u = entre(t, s.GEL, s.ECRASE - 60); rd = random.Random(3); v = 1 if t < s.ECRASE - 60 else 1 - entre(t, s.ECRASE - 60, s.ECRASE)
            for i in range(26):
                x, y = rd.uniform(90, 300), rd.uniform(142, 176); h = rd.uniform(8, 30) * lisse(u) * v; c = C.TERRE[rd.choice((1, 2, 3))]
                for p in (0, 1): C._pt(a, x + p, y - h, c); C._pt(a, x + p, y - h + 1, C.TERRE[0])
            C.lumiere(a, s.EX + 22, s.EY - 40, 34, (40, 110, 50), .8 * u)
            for i in range(10): g = i * .63 + r / 260; d = 24 * (1 - (r / 420 + i * .31) % 1); C._pt(a, s.EX + 21 + d * math.cos(g), s.EY - 41 + d * math.sin(g), VERT[5]); C._pt(a, s.EX + 20 + d * math.cos(g), s.EY - 41 + d * math.sin(g), VERT[4])
        if t >= s.ECRASE and f > 0:                        # le poids : des traits qui tombent droit sur le loup
            rd = random.Random(int(r / 50))
            for i in range(int(30 * f)):
                x = s.GX - 6 + rd.gauss(0, 42); l = rd.randrange(9, 30); y = rd.uniform(30, 122)
                for j in range(l):
                    if not mc[min(H - 1, int(y + j)), min(L - 1, max(0, int(x)))]: C._pt(a, x, y + j, VERT[5 if j > l * .7 else 4 if j > l * .4 else 3])
            for i in range(4): g = rd.uniform(-.5, .5); [C._pt(a, s.EX + 24 + j, s.EY - 26 + g * j, VERT[4 if j < 8 else 3]) for j in range(4, rd.randrange(12, 26), 2)]
        n = q(s.ECRASE) - 5 * C.IMAGE
        if n >= 0:
            C.lumiere(a, s.GX, 150, 110, (20, 90, 30), .7 * max(0, 1 - n / 260), masque=mc); C.anneau(a, s.GX - 6, 157, n, 150, 520, VERT, .2, 1, 1); Q.feuilles(a, 220, 60, n, 40, 81, 1.4); Q.feuilles(a, 60, 60, n - 80, 20, 82, 1.)
            for k in range(10): C.poussiere(a, 124 + 20 * k, 160 + 5 * (k % 3), n - 14 * k, (-1, 1)[k > 4], 1.6, 760, 80 + k)
            C.etincelles(a, s.GX - 6, 150, n, -1.57, 34, 2.6, .34, 700, [*C.TERRE, *C.TERRE[-1:] * 3], 90, 170)
        n = q(s.REPRISE)
        if n >= 0:
            C.anneau(a, s.GX - 6, 157, n, 120, 420, VERT, .2, 1, 2)
            for k in range(6): C.poussiere(a, 142 + 28 * k, 163, n - 20 * k, (-1, 1)[k > 2], 1.4, 640, 100 + k)
        for k in range(2): C.poussiere(a, s.EX - 20 + 24 * k, s.EY + 2, q(s.CHUTE), (-1, 1)[k], 1., 520, 110 + k)
        if t > s.NOIR + 300:                                # les trois flèches retirées, posées dans l'herbe
            for i in range(3): Q.fleche(a, 142 + 2 * i, 173 + 2 * i - (i == 1), 18, (6, -4, 1)[i], True)

    def fin_image(s, a, t):
        """Lumière du soir au réveil, et les paupières d'Elodie."""
        if t > s.NOIR + 300: a *= np.array([1.06, .95, .8])
        o = 1.
        if t > s.NOIR - 1000: o = 1 - lisse(entre(t, s.NOIR - 1000, s.NOIR - 620)) * .55 + .3 * lisse(entre(t, s.NOIR - 620, s.NOIR - 400)) - .8 * lisse(entre(t, s.NOIR - 380, s.NOIR))
        if t > s.NOIR: o = .34 * math.sin(math.pi * entre(t, s.REVEIL, s.REVEIL + 520)) if t < s.OUVRE - 150 else lisse(entre(t, s.OUVRE - 150, s.OUVRE + 500))
        if o < 1:
            d = np.abs(D.yy - 126) - (o * 158) * (1 - ((D.xx - 160) / 250) ** 2) + 3; a[d > -7] *= .45; a[d > 0] = (12, 8, 16)

    def secousses(s, R): return [(R(s.RUGIT), .4, (0, .6)), (R(s.ECRASE) + 5 * C.IMAGE, 1., (0, 1)), (R(s.REPRISE), .7, (0, 1)), (R(s.CHUTE), .3, (0, 1))]
    def gros(s, k): return gros_plan(k, corps_loup(s, s.ECRASE + 10), None, (s.GX - 58, 142), [(8, 30, 30), (18, 96, 56), (112, 214, 96), (240, 255, 206)], 1.57)
    def nuit(s, t): return .8 * lisse(entre(t, s.GEL - 60, s.GEL + 160)) * (1 - lisse(entre(t, s.FINI - 60, s.FINI + 240))) if t < s.NOIR else 0


# ---------- Commun ----------
def sillons(a, x0, x1, y, u):
    for i in range(3):
        e = x0 + (x1 - x0) * min(1, u); s = 1 if x1 > x0 else -1
        for x in np.arange(min(x0, e), max(x0, e)): C._pt(a, x + 3 * i, y + 3 * i, D.TERRE[1]); C._pt(a, x + 3 * i + s, y + 3 * i + 1, D.TERRE[3])


def vol(a, x, y, ang):
    Q.fleche(a, x, y, 24, ang, False); [C._pt(a, x - 26 - j, y, (250, 252, 230)) for j in range(34)]


_W = {}
def corps_loup(s, t):
    """(image, x et y sur le tableau, repères, y du sol, hauteur)"""
    w = s.loup(t)
    if w is None:
        g = .5; dy = 0
        if s is POIDS: g = 0. if s.PAS < t < s.RUGIT else 1. if s.RUGIT <= t < s.RUGIT + 380 else .5; dy = -1 if t > 200 and int(t / 330) % 2 else 0
        if t < 60: g, dy = 1., 0
        return Q.face(g, dy), WX, WY, None, 134, 0
    n, x, y, z = w
    if n not in _W:
        im, rep = Q.profil(n); im = im.copy()
        if n in ('gisant', 'gisant_oeil', 'souffle', 'releve', 'lutte', 'ecrase0', 'ecrase1'): im[P.SOL + 3:, :, 3] = 0
        _W[n] = im, rep
    im, rep = _W[n]
    if s is POIDS and t > s.NOIR + 300:                    # pansement de lin, noué autour du flanc
        if (n, 1) not in _W:
            b = im.copy(); x0 = P.CX - 8; m = im[..., 3] > 0
            for X in range(x0, x0 + 15):
                ys = np.nonzero(m[:, X])[0]
                for Y in ys[2:-1]: b[Y, X, :3] = LIN[2] if X in (x0, x0 + 14) else LIN[1] if (X - x0 + Y // 3) % 5 == 0 or Y > ys[-1] - 6 else LIN[0]
            _W[n, 1] = b
        im = _W[n, 1]
    return im, round(x) - P.CX, round(y - z) - P.SOL, rep, y, z


def flanc(w): return [(WX + 101, WY + 50), (WX + 110, WY + 57), (WX + 119, WY + 49)] if w[3] is None else [(w[1] + x, w[2] + y) for x, y in w[3]['flanc']]


def gros_plan(k, w, e, centre, tons, axe):
    """Le choc vu de près, en quatre tons ; première image en négatif."""
    corps = np.zeros((H, L, 3)); m = C.poser(corps, w[0], w[1], w[2]); nd = D.nd
    me = np.zeros((H, L), bool)
    if e: me = C.poser(corps, A.elodie(e[0], e[4])[0], round(e[1]) - 80, round(e[2] - e[3]) - 98); m |= me
    lw, hh = L // 3 + 1, H // 3; x0, y0 = min(L - lw, max(0, round(centre[0]) - (64 if e else 52))), min(H - hh, max(0, round(centre[1]) - (14 if e else 32))); u, q, me = (v[y0:y0 + hh, x0:x0 + lw].repeat(3, 0).repeat(3, 1)[:H, :L] for v in (corps, m, me))
    tons = tons[::-1] if k == 0 else tons; lum = u @ np.array([.3, .59, .11]); cx, cy = round((centre[0] - x0) * 3), round((centre[1] - y0) * 3); an = np.arctan2(D.yy - cy, D.xx - cx); d = np.hypot(D.xx - cx, D.yy - cy)
    if e: ra = np.sin(an * 23 + 5 * np.sin(an * 5 + k)) + .6 * np.sin(an * 41 + 2 * k); z = np.where(ra > .75 - d / 420, 2, 1)
    else: ra = np.sin(D.xx * .9 + 7 * np.sin(D.xx * .13 + k)) + .5 * np.sin(D.xx * .31 + 2 * k); z = np.where(ra > .5 - .3 * np.abs(D.xx - cx) / 160, 2, 1)   # le poids tombe : des rais verticaux
    z = np.where(d < 34 + 9 * np.sin(an * 8 + k) + 4 * k, 3, z); t4 = np.array(tons, np.uint8); o = t4[z]; g = t4[np.digitize(lum, [52, 96, 150])]; o[q] = g[q]; b = nd.binary_dilation(q, iterations=2) & ~q; o[b] = tons[0]
    if e:
        net = o.copy()
        for i in range(3): C.etoile(o, cx, cy, 20 + 14 * k, 44 - 9 * i, [tons[3]] * 7, axe=axe + .8 * i)
        o[nd.binary_dilation(me, iterations=3)] = tons[0]; o[me] = net[me]                      # elle et sa hache passent devant l'éclat, cernées
    return o[:, np.clip(np.arange(L) - (4, -3, 2, -1, 0)[k], 0, L - 1)]


COMBAT, POIDS = Combat(), Poids()
_f = A.elodie('mi_frappe')[1]['fer']                        # contacts calculés : le fer sur l'épaule, puis sur le poitrail en plein bond
COMBAT.touche1 = (CTR - 4 - 36, 171 - 98 + _f[1]); COMBAT.FX = COMBAT.touche1[0] - _f[0] + 80 - 2
_f = A.elodie('fend')[1]['fer']; COMBAT.touche2 = (COMBAT.EX - 80 + _f[0], COMBAT.EY - 14 - 98 + _f[1]); COMBAT.CX = COMBAT.touche2[0] + 46
SCENES = {'combat': COMBAT, 'poids': POIDS}
for q in ('touche1', 'touche2'): setattr(COMBAT, q, tuple(round(v) for v in getattr(COMBAT, q)))       # effets calés sur la grille
S = SCENES[sys.argv[1]] if len(sys.argv) > 1 and sys.argv[1] in SCENES else POIDS
TABLE = S.temps.table(S.FIN); T_ = np.array([q[0] for q in TABLE]); R = lambda t: float(np.searchsorted(T_, t) * C.IMAGE)
SEC = S.secousses(R)


def image(n):
    t, arret = TABLE[n]; r = n * C.IMAGE; g = round((r - R(S.grand)) / C.IMAGE)
    if 0 <= g < 5: return S.gros(g)
    F = Q.fonds(); fige = S is POIDS and S.GEL < t < S.ECRASE; v = int((R(S.GEL) if fige else r) / 130) % 8; a = F['jour'][v].astype(float); som = F['ombre'][v]; Q.marques(a, Q.FIN); S.sol(a, t)
    w, e, li = corps_loup(S, t), S.elodie(t), S.lisa(t); vib = (1 if n % 2 else -1) * round(2.4 * (1 - arret)) if arret is not None else 0
    if S is POIDS and S.ECRASE < t < S.OEIL: vib = vib or n % 2
    o = np.zeros((H, L), bool); el = lambda x, y, p, s: np.hypot((D.xx - x) / max(1, p), (D.yy - y) / s) < 1
    k = 1 - min(.5, e[3] / 50); o |= el(e[1] + 2, e[2], (29 if e[0] == 'couche' else 24) * k, 5 * k) | el(li[1] - 5, li[2], 20, 5)
    if w[3]: k = 1 - min(.5, w[5] / 60); o |= el(w[1] + P.CX, w[4] - 1, (90 if w[0].shape and 'gis' in str(S.loup(t)[0]) else 72) * k, 10 * k)
    else:
        for q in ((213, 124, 62, 11), (192, 138, 26, 6), (140, 122, 17, 5), (256, 130, 22, 6)): o |= el(*q)
    m = o & ~F['devant'] & (D.yy > 64); a[m] = np.where((a[m] == F['jour'][v][m]).all(1)[:, None], som[m], a[m] * .72)
    nuit = S.nuit(t)
    if nuit > 0: C.assombrir(a, nuit)
    S.arriere(a, t, r, R); mc = np.zeros((H, L), bool)
    for _, q in sorted([(w[4], 'loup'), (e[2], 'elodie'), (li[2], 'lisa')]):
        if q == 'loup':
            mc |= C.poser(a, w[0], w[1] + vib, w[2])
            for x, y, ang, t0 in S.piquees(t, w): Q.fleche(a, x + vib, y, 18, ang + 5 * round(1.6 * math.exp(-(r - R(t0)) / 90) * math.cos(r / 11)) if t0 > 0 else ang)
        elif q == 'elodie': mc |= C.poser(a, A.elodie(e[0], e[4])[0], round(e[1]) - 80, round(e[2] - e[3]) - 98)
        else: mc |= C.poser(a, A.lisa(li[0])[0], round(li[1]) - A.CENTRE_L, round(li[2] - li[3]) - A.SOL_L)
    S.effets(a, t, r, R, w, e, mc)
    dv = F['devant']; a[dv] = F['jour'][v][dv] * (1 - .6 * nuit); Q.vie(a, R(S.GEL) if fige else r)
    dx, dy = C.secousse(r, SEC)
    if dx or dy: a = a[np.clip(np.arange(H) - dy, 0, H - 1)][:, np.clip(np.arange(L) - dx, 0, L - 1)]
    if S is POIDS: Q.bulle(a, 'Elo !!!', 76, 86, (li[1] + 10, li[2] - 42), r - R(S.CHUTE - 60), 900, True); S.fin_image(a, t)
    return np.uint8(np.clip(a, 0, 255))


def palette(im):
    e = [i[::2, ::2].reshape(-1, 3) for i in im[::7]] + [S.gros(2)[::2, ::2].reshape(-1, 3)] * 2; s = [A.elodie('combat0')[0], A.lisa('vise0')[0], Q.profil('gronde0')[0], Q.face(1., 0)]
    m = np.concatenate([v[v[..., 3] > 0][:, :3] for v in s]); e = np.concatenate(e + [m] * 6); e = e[:len(e) // 160 * 160].reshape(-1, 160, 3)
    p = Image.fromarray(e).quantize(256, Image.Quantize.MEDIANCUT, kmeans=2, dither=0); return [np.asarray(Image.fromarray(i).quantize(palette=p, dither=0).convert('RGB')) for i in im]


if __name__ == '__main__':
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); Q.fonds(); N = {'combat': 'loup-combat', 'poids': 'loup-poids'}[sys.argv[1]]; print(N, len(TABLE), 'images,', round(len(TABLE) * C.IMAGE / 1000, 1), 's')
    if len(sys.argv) > 3:
        l = [min(len(TABLE) - 1, int(np.searchsorted(T_, float(v)))) for v in sys.argv[3:]]; l = [i + 5 if 0 < i - R(S.grand) / C.IMAGE < 5 else i for i in l]
        with Pool(4) as p: res = p.map(image, l)
        c = Image.new('RGB', (L * 4, H * math.ceil(len(res) / 4)))
        for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % 4 * L, k // 4 * H))
        c.resize((c.width * 3 // 2, c.height * 3 // 2), 0).save(f'{out}/{N}-controle.png'); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=8)
    im = palette(im); Q.planche(im, f'{out}/{N}.webp'); Image.fromarray(im[int(np.searchsorted(T_, S.poster)) + 6]).save(f'{out}/{N}-affiche.png')
