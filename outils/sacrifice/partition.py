"""Partition de « Et si... le sacrifice de Lisa » : qui fait quoi, où et quand. Temps de l'action en ms ; Temps() y ajoute les arrêts sur impact et les ralentis.
Lisa, Elodie et Mâchefer regardent vers la droite, Samson vers la gauche. Les places des chocs sont calculées pour que les armes se touchent vraiment."""
import math
import numpy as np
import troupe as T, ours as O
import scene as C
SOL = 160
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
entre = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))


NET_ = {'taille0', 'leve0', 'balaie0', 'abat', 'd1', 'd2', 'd3', 'fend1', 'hori1', 'arc1', 'pare1', 'choc', 'perce', 'estoc1', 'toit1', 'dosa', 'cogne', 'pied1', 'fauche1', 'pare1', 'ltaille', 'lleve', 'lplonge', 'lache', 'tirl', 'enversl', 'piquel', 'percee0', 'gisante', 'decoche', 'enlair', 'lvole', 'lvrille0', 'lvrille1'}      # poses d'impact : jamais d'image intermédiaire avant


class Role:
    """Une clé : (instant, pose ou cycle de poses, x, vers, z, vz, options). La clé tient jusqu'à la suivante ; x et z glissent pendant `d` ms (ou toute la clé)."""
    def __init__(s): s.k = []
    def __call__(s, t, pose, x=None, vers=None, z=0, vz=None, d=None, p=120, lin=False, saut=0, **o):
        x = s.k[-1][3] if x is None else x; s.k.append((t, [pose] if isinstance(pose, str) else pose, x, x if vers is None else vers, z, z if vz is None else vz, d, p, lin, saut, o)); return s
    def pose(s, t):
        """Pose à dessiner : entre deux poses, une ou deux images intermédiaires. Un coup porté (NET) arrive d'un seul jet."""
        def cle(t):
            i = next((i for i in range(len(s.k) - 1, -1, -1) if t >= s.k[i][0]), None)
            if i is None: return None
            t0, l, p, o = s.k[i][0], s.k[i][1], s.k[i][6 + 1], s.k[i][10]; n = int((t - t0) / p); return l[n % len(l)], t0 + n * p, bool(o.get('m')), o
        c = cle(t)
        if not c or c[0] == '-' or c[0] in NET_: return c and c[0]
        a = cle(c[1] - 1)
        if not a or a[0] == '-' or a[2] != c[2] or a[0] == c[0]: return c[0]
        u = (t - c[1]) / c[3].get('fondu', 100); return c[0] if u >= .99 else (a[0], c[0], .5 if u < .34 else .85)
    def a(s, t):
        """(pose, x, hauteur, options, âge) ou None si hors scène."""
        i = next((i for i in range(len(s.k) - 1, -1, -1) if t >= s.k[i][0]), None)
        if i is None: return None
        t0, l, x0, x1, z0, z1, d, p, lin, saut, o = s.k[i]
        if l[0] == '-': return None
        fin = s.k[i + 1][0] if i + 1 < len(s.k) else t0 + 1e9; u = min(1, (t - t0) / (d or min(fin - t0, 4000))); v = u if lin or saut else 1 - (1 - u) ** 2.2
        return l[int((t - t0) / p) % len(l)], x0 + (x1 - x0) * v, z0 + (z1 - z0) * v + 4 * saut * u * (1 - u), o, t - t0


# --- Points de contact : décalage depuis le milieu du corps (x vers la droite de l'écran, y vers le bas depuis le sol).
def lame_s(nom, k):
    r = T.samson(nom)[1]; a = math.radians(r['angle']); return -(r['garde'][0] + k * math.cos(a) - T.SX), r['garde'][1] + k * math.sin(a) - T.SSOL
def hache_e(nom, u=.5):
    r = T.elodie(nom)[1]; return tuple(r['main'][i] * (1 - u) + r['fer'][i] * u - (T.CX_E, T.SOL_E)[i] for i in (0, 1))
def main_l(nom): r = T.lisa(nom)[1]; return r['main'][0] - T.CX_L, r['main'][1] - T.SOL_L
def croiser(pt, nom, ks=range(5, 32)):
    """Où sur la lame de Samson (à k px de la garde) passe le point pt (relatif à l'autre) : rend k et l'écart de hauteur."""
    k = min(ks, key=lambda k: abs(lame_s(nom, k)[1] - pt[1])); return k, lame_s(nom, k)[1] - pt[1]


# --- Les grands instants.
A1, A2, D1, D2, D3, D4 = 3700, 3200, 12200, 12550, 14600, 2600                                                 # temps ajoutés : la reddition, le salut, les trois temps du duel, la larme d'Elodie
PLAN = lambda t: PAUME + 500 <= t < ETEINT + 900                                                    # le gros plan sur Elodie
def dec(*l): v = [t + (t >= 7450) * A1 + (t >= 17000) * A2 + (t >= 18600) * D1 + (t >= 26300) * D2 + (t >= 46250) * D3 + (t >= 71000) * D4 for t in l]; return v if len(v) > 1 else v[0]
TITRE = dec(1700)
C1, C2, C3, C4 = dec(2640, 3320, 3880, 4520); TOMBE = dec(5120); PLANTE = dec(5480)
DEBOUT_EPEE, LUIT, DEVIE = dec(7500, 8150, 8734)
GALOP, SAUT, TIR_VOL, POSE = dec(9750, 10260, 10470, 10900)
ORDRE, SAISIT, LANCE, DOS, NON, TOURNE, FUITE, CRI, PARTI = dec(11400, 12500, 13000, 13460, 13600, 14700, 15000, 15150, 16350)
F1, F2, F3 = dec(17500, 17760, 18020); VOL = 110
BOND, CHARGE, DECO, BLOC, STOP = dec(18700, 19150, 20900, 20960, 21900)
ASSAUT, H1, H2, TVOL2, H3, PIQUE, TOUCHE, ARRACHE, H4, SOLL = dec(22700, 23500, 24060, 24200, 24780, 25230, 25320, 25760, 27000, 27560)
APPROCHE, MOT1, MOT2, MOT3, MOT4 = dec(28000, 29700, 31500, 34500, 37200)
RECUL, NOM, REP, EVS, EVS2, EVL, EVL2, LAME, REG, ELAN, SILENCE = dec(38500, 39100, 40300, 42200, 42700, 43900, 44700, 45100, 46300, 47900, 48300)
RUE, CHOC = dec(49050, 49180); EXPLO = CHOC + 40; COUVRE, CLAIR, NET = CHOC + 900, CHOC + 1500, CHOC + 4600
DISSOUT, RETIRE, GENOUX, MOT5, CHUTE, GIT, SALUT, PART, NOIR = dec(55300, 56900, 57250, 58100, 60200, 60420, 61300, 63700, 67600)
BRULE = dec(45300)
EPIL, FEUILLE, PAUME, ETEINT, FONDU, FIN = dec(68000, 68700, 70500, 71900, 73500, 74600)

# --- Places.
XS1 = 392; h = hache_e('cogne', .92); K1, E1 = croiser(h, 'pare1'); XE1 = round(XS1 + lame_s('pare1', K1)[0] - h[0]); P1 = (XE1 + h[0], SOL + h[1])
XE2 = XE1 + 2; h = hache_e('bloqueh', .45); K2, E2 = croiser(h, 'taille0'); XS2 = round(XE2 + h[0] - lame_s('taille0', K2)[0]); P2 = (XE2 + h[0], SOL + h[1])
XE3 = XE2 - 14; h = hache_e('bloqueb', .55); K3, E3_ = croiser(h, 'leve0'); XS3 = round(XE3 + h[0] - lame_s('leve0', K3)[0]); P3 = (XE3 + h[0], SOL + h[1])
XE4 = XE3 - 10; XS4 = round(XE4 + 8 - lame_s('balaie0', 24)[0]); P4 = (XE4 + 8, SOL + lame_s('balaie0', 24)[1])
XCHUTE = XE4 - 108; XEB = XCHUTE - 20; XH = XE4 - 44                                            # où elle tombe, où elle s'arrête, où la hache se plante
XS5 = XEB + 50; P5 = (XS5 + lame_s('abat', 22)[0], SOL + lame_s('abat', 22)[1])                 # l'exécution, la flèche sur la lame
XOURS = XEB - 44; XL = XEB + 34; XS6 = XL + 130
XLB = XL - 62; XSB = XL + 62; XSTOP = XL + 212                                                    # la flèche verte : elle, lui, et là où il s'arrête
XL1 = XL + 112; XS_1 = XL1 + 46; XL2 = XL1 - 44; XS_2 = XL2 + 62; XL3 = XL2 - 18; XS_3 = XL3 + 58
XL4 = XL3 + 8; m4 = main_l('bout'); K4, E4 = croiser((m4[0], m4[1] - 17), 'arc1'); XS_4 = round(XL4 + m4[0] + 1 - lame_s('arc1', K4)[0]); P7 = (XL4 + m4[0] + 1, SOL + m4[1] - 17)
XC = 300; XLF = XC - 96; XSF = XC + 96                                                          # le face-à-face final, de part et d'autre du centre
XSP = XLF + 68; XSC = XC + 41; XLC = XC - 41; XLP = XC - 22; XSPP = XLP + 56                         # il pointe son épée ; le choc ; la fin

REND, JAMAIS, SALUE = 7700, 9300, PARTI + 1200
S, L, E, M = Role(), Role(), Role(), Role()
calme, pas, garde, court = [f'calme{i}' for i in range(4)], [f'pas{i}' for i in range(4)], [f'garde{i}' for i in range(4)], [f'court{i}' for i in range(4)]
from duel import *                                                                                  # les trois temps du duel, écrits à part
S(0, calme, XS1, p=210)(1500, garde, p=190, yeux='plisse')(C1 - 60, 'pare1', yeux='plisse')(C1 + 90, 'pare1b', yeux='plisse')(3010, 'haut0', XS1, XS2 + 28, d=120, yeux='plisse')(C2 - 70, 'haut0', XS2 + 28, XS2 + 8, d=70, lin=True, yeux='plisse')
S(C2, 'taille0', XS2, yeux='plisse')(C2 + 130, 'taille1', yeux='plisse')(3620, 'bas0', XS2, XS3 + 26, d=130, yeux='plisse')(C3 - 70, 'bas0', XS3 + 26, XS3 + 8, d=70, lin=True, yeux='plisse')(C3, 'leve0', XS3, yeux='plisse')(C3 + 120, 'leve1', yeux='plisse')(4170, 'tour0', XS3, XS4 + 20, d=110)(4330, 'tour0', XS4 + 20, XS4 + 10, m=True)(4420, 'tour0', XS4 + 10)
S(C4, 'balaie0', XS4, yeux='plisse')(C4 + 160, 'balaie1', yeux='plisse')(4980, 'suit')(5400, calme, XS4, p=200)(5990, pas, XS4, XS5, d=1410, p=175, lin=True)(7400, 'baisse0', XS5)(REND, ['nom0', 'nom1'], p=300)(REND + 1500, calme, p=260)(JAMAIS + 500, 'horizon0', yeux='grand')(JAMAIS + 1050, 'hoche', yeux='clos')(DEBOUT_EPEE - 500, 'baisse0', yeux='clos')(DEBOUT_EPEE, 'haute0', yeux='plisse')(DEBOUT_EPEE + 180, ['execute', 'execute1'], p=130, yeux='plisse')
S(DEVIE - 34, 'abat', yeux='plisse')(DEVIE, 'abat', yeux='grand')(DEVIE + 60, 'devie', XS5, XS5 + 6, d=200, yeux='grand')(dec(9300), ['cherche0', 'cherche1'], p=290, yeux='plisse')(TIR_VOL + 60, 'd1', XS5 + 6, yeux='grand')(TIR_VOL + 170, 'recul', XS5 + 6, XS6, d=330, lin=True, saut=16, yeux='grand')(POSE - 40, 'recul', XS6, XS6 + 6, d=160)
S(POSE + 200, garde, p=170, yeux='plisse')(ORDRE + 250, ['haute0', 'haute1'], p=120, yeux='plisse')(ORDRE + 490, pas, XS6 + 6, XS6 - 6, d=520, p=130, lin=True, yeux='plisse')(ORDRE + 1010, garde, p=170, yeux='plisse')(LANCE, pas[::-1], XS6 - 6, XS6 + 8, d=600, p=150, lin=True)(LANCE + 600, 'incline')(NON + 420, garde, p=170, yeux='plisse')
S(TOURNE + 250, court, XS6 + 8, XS6 - 14, d=260, p=80, yeux='plisse')(FUITE + 230, 'esquive', yeux='grand')(FUITE + 480, garde, p=170, yeux='plisse')(CRI + 900, 'bas0', yeux='plisse')(CRI + 1020, 'd2', yeux='plisse')(CRI + 1240, garde, p=170, yeux='plisse')(PARTI + 330, 'suit')(SALUE - 500, 'baisse0')(SALUE, 'salut0')(SALUE + 260, 'salut1', yeux='clos')(SALUE + 1350, 'salut0')(SALUE + 1650, garde, p=170, yeux='plisse')(F1 - 700, ['haute0', 'haute1', 'haute2', 'haute3'], p=170, yeux='plisse')
S(F1 - 90, 'd1a', yeux='plisse')(F1 + VOL, 'd1', XS6 - 14, XS6 - 22, yeux='plisse')(F2 - 10, 'd2a', yeux='plisse')(F2 + VOL, 'd2', XS6 - 22, XS6 - 30, yeux='plisse')(F3 - 10, 'd3a', yeux='plisse')(F3 + VOL, 'd3', XS6 - 30, XS6 - 36, yeux='plisse')(F3 + 420, garde, p=150, yeux='plisse')
duel_arc()
S(CHARGE + 150, pas, XS6 - 36, XSB + 30, d=1100, p=150, lin=True, yeux='plisse')(CHARGE + 1250, court, XSB + 30, XSB, p=80, d=340, lin=True, yeux='plisse')(DECO - 60, 'plat', XSB, yeux='grand')
S(BLOC, 'plat', XSB, yeux='grand')(BLOC + 60, ['plat1', 'plat2'], XSB, XSTOP, d=STOP - BLOC - 60, p=70, yeux='plisse')(STOP, ['plat1', 'plat2'], p=90, yeux='clos')(STOP + 180, ['souffle0', 'souffle1'], p=130, yeux='grand')(ASSAUT - 160, 'crispe0', yeux='plisse')(ASSAUT, 'garde0', yeux='plisse')(ASSAUT + 120, court, XSTOP, XS_1 + 34, d=560, p=75, lin=True, yeux='plisse')(H1 - 130, 'hori0', XS_1 + 34, XS_1 + 14, d=120, yeux='plisse')
S(H1, 'hori1', XS_1, yeux='plisse')(H1 + 110, 'hori2', yeux='grand')(H2 - 330, 'fend0', XS_1, XS_2 + 8, saut=12, d=320, yeux='plisse')(H2, 'fend1', XS_2, yeux='plisse')(H2 + 130, 'fend2', yeux='plisse')(TVOL2 + 60, 'esquive', yeux='grand')(TVOL2 + 260, 'bas0', XS_2, XS_3 + 8, d=200, yeux='plisse')(H3, 'leve0', XS_3, yeux='plisse')(H3 + 130, 'leve1', yeux='grand')(TOUCHE - 90, 'garde0', yeux='grand')
S(TOUCHE, 'touche', XS_3, XS_3 + 8, d=120, yeux='clos')(TOUCHE + 260, 'touche', yeux='plisse')(ARRACHE, 'arrache', yeux='plisse')(ARRACHE + 330, garde, p=120, yeux='plisse')
duel_corps()
S(dec(26450), court, XS_3 + 8, XS_4 + 16, d=300, p=75, lin=True, yeux='plisse')(H4 - 220, 'arc0', XS_4 + 16, XS_4 + 6, d=120, yeux='plisse')(H4, 'arc1', XS_4, yeux='plisse')(H4 + 170, 'arc2', yeux='plisse')(SOLL + 60, 'suit')
# les mots : il s'approche, s'incline, comprend, se crispe, menace
S(APPROCHE, calme, XS_4, p=150)(APPROCHE + 300, pas, XS_4, XSP, d=900, p=165, lin=True)(APPROCHE + 1250, ['pointe0', 'pointe1'], XSP, p=320, yeux='plisse')(MOT1 + 450, 'incline')(MOT1 + 1150, ['pointe0', 'pointe1'], p=320)(MOT2 + 650, ['horizon0', 'horizon1'], p=300, yeux='grand')(MOT2 + 1900, ['crispe0', 'crispe1'], p=67, yeux='clos')(MOT2 + 2650, 'haut0', yeux='plisse')
S(MOT3, 'd2', yeux='plisse')(MOT3 + 260, ['menace0', 'menace1'], p=210, yeux='plisse')(MOT3 + 1350, ['pointe0', 'pointe1'], p=240, yeux='plisse')(MOT4 + 350, ['horizon0', 'horizon1'], p=330, yeux='grand')
S(RECUL, 'recul', XSP, XSF, d=420, lin=True, saut=26)(RECUL + 420, 'souffle0', XSF, XSF + 4, d=140)(NOM - 100, ['nom0', 'nom1'], p=260)(REP, calme, p=210)(REP + 1050, 'hoche', yeux='clos')(REP + 1450, 'salut0')(REP + 1690, 'eveil2', yeux='clos')
S(EVS, ['rugit0', 'rugit1'], p=65, yeux='plisse')(EVS2 + 750, ['eveil0', 'eveil1', 'eveil2', 'eveil3'], p=110, yeux='plisse')(EVL2 + 100, 'bas0', yeux='plisse')(BRULE, 'leve0', yeux='plisse')(BRULE + 130, 'leve1', yeux='plisse')(BRULE + 380, garde, p=130, yeux='plisse')
duel_lames()
S(ELAN, ['appel0', 'appel1'], XSF, XSF + 8, d=160, p=150, yeux='plisse')(SILENCE, 'appel1', XSF + 8, yeux='plisse')
S(RUE, 'rue', XSF + 8, XSC + 20, d=CHOC - RUE, z=8, lin=True, yeux='plisse')(CHOC, 'choc', XSC, yeux='plisse')
# la fin : essoufflé, puis il touche sa joue, regarde sa main, manque de la retenir
S(COUVRE, ['perce', 'perce1', 'perce2', 'perce1'], XSPP, p=230, yeux='grand')(NET + 300, ['perce', 'perce1', 'perce2', 'perce1'], p=280)(RETIRE, 'retire', XSPP, XSPP + 30, d=420)(RETIRE + 900, ['baisse0', 'baisse1'], p=420)(MOT5 + 250, 'joue', yeux='grand')(MOT5 + 900, 'main', yeux='grand')(MOT5 + 1550, ['baisse0', 'baisse1'], p=420)
S(CHUTE, 'retient', yeux='grand')(GIT + 230, ['crispe0', 'crispe1'], p=80, yeux='clos')(SALUT, 'salut0')(SALUT + 260, 'salut1', yeux='clos')(PART - 500, 'baisse0')(PART - 200, 'calme0', m=True)
S(PART, pas, XSPP + 30, XSPP + 72, d=1150, p=190, lin=True, m=True)(PART + 1150, calme, p=210, m=True)(PART + 1450, ['horizon0', 'horizon1'], p=330)(PART + 2250, 'hoche', yeux='clos')(PART + 2500, 'calme0', m=True)(PART + 2650, pas, XSPP + 72, XSPP + 175, d=1400, p=175, lin=True, m=True)(NOIR + 400, '-')

E(0, ['lasse0', 'lasse1'], XE1 - 62, p=430)(2280, ['charge', 'charge1'], XE1 - 62, XE1 - 6, p=90, d=330, lin=True, expr='plisse')(C1 - 34, 'cogne', XE1, expr='plisse')(C1 + 130, 'recul', XE1, XE1 - 6, expr='ferme')(3010, 'para_arme', XE1 - 6, XE2, d=200, expr='grand')(C2, 'bloqueh', XE2, expr='ferme')(C2 + 60, 'bloqueh1', XE2, XE3, d=260, expr='ferme')(3680, 'para_arme', XE3, expr='plisse')
E(C3, 'bloqueb', XE3, expr='ferme')(C3 + 60, 'ouverte', XE3, XE4, d=300, expr='ferme')(4330, 'ouverte', expr='grand')(C4 + 40, 'vol', XE4, XCHUTE + 48, d=280, z=8, vz=20, lin=True, expr='ferme')(C4 + 320, 'vol2', XCHUTE + 48, XCHUTE, d=TOMBE - C4 - 320, z=20, vz=0, lin=True, expr='ferme')(TOMBE, 'couche', XCHUTE, XEB, d=380, expr='ferme')(6000, 'assis', XEB, expr='plisse')(6500, 'secoue', expr='ferme')(6900, 'assis', expr='plisse')(REND + 900, 'assis', expr='grand')(JAMAIS - 250, 'secoue', expr='ferme')(JAMAIS, 'assis', expr='plisse')(DEBOUT_EPEE, 'assis', expr='grand')(LUIT + 200, 'assis', expr='clos')
E(DEVIE + 160, 'assis', expr='grand')(DOS - 460, 'vol', XEB, XOURS - 4, d=460, z=4, vz=44, lin=True, saut=14, expr='grand')(DOS, ['tend0', 'tend1'], XOURS, dos=True, p=240, expr='grand')(PARTI, '-')
E(EPIL, ['tend0', 'tend1'], 0, dos=True, p=600)(PAUME - 700, 'paume', dos=True)(ETEINT + 500, 'paume', dos=True, expr='clos')(FIN + 1, '-')

gal = [f'gal{i}' for i in range(6)]
M(GALOP, gal, -90, XOURS - 16, d=POSE - GALOP - 60, p=72, lin=True)(POSE - 60, 'freine', XOURS - 16, XOURS, d=260)(POSE + 300, ['arret', 'arret1'], p=420)(SAISIT, 'saisit')(SAISIT + 240, 'saisit1')(LANCE, 'lance')(DOS, 'freine')(DOS + 170, ['arret', 'arret1'], p=300)(TOURNE, ['arret'], m=True)(FUITE, gal[4:] + gal[:4], XOURS, -190, d=PARTI - FUITE, p=70, lin=True, m=True)(PARTI, '-')
M(EPIL, ['arret', 'arret1'], 158, p=600, m=True)(FIN + 1, '-')

vole = [f'debout{i}' for i in range(4)]
L(GALOP, ['monte0', 'monte1'], 0, dos=True, p=110)(SAUT, 'saute1', XOURS - 78, XOURS + 30, d=210, z=44, vz=78, lin=True)(TIR_VOL - 120, 'saute', XOURS + 16, XOURS + 34, z=76, vz=80, d=120)(TIR_VOL, 'saute1', XOURS + 34, XL, d=POSE - TIR_VOL, z=80, vz=0, lin=True, saut=6)(POSE, 'atterrit', XL)(POSE + 260, 'freine', XL)(POSE + 420, vole, p=170)(ORDRE, 'ordre', expr='plisse')(NON - 100, vole, p=170)(TOURNE + 120, ['garde0', 'garde1'], p=300, expr='plisse')(CRI + 350, ['garde0', 'garde1'], p=300, expr='clos')(PARTI + 150, ['garde0', 'garde1'], p=300)(SALUE + 300, 'debout0', expr='grand')(SALUE + 900, 'hoche', expr='clos')(SALUE + 1500, vole, p=170)(SALUE + 1900, ['garde0', 'garde1'], p=220, expr='plisse')
L(F1 - 170, 'bande', XL, expr='plisse')
for f in (F1, F2, F3): L(f, 'lache', expr='plisse')(f + 90, 'garde0', expr='plisse')(f + 170, 'bande', expr='plisse')
L(F3 + 90, 'lache')(F3 + 300, vole, p=150)
lisa_arc()
L(BOND, 'hop0')(BOND + 110, 'hop1', XL, XLB, d=300, saut=22, lin=True)(BOND + 410, 'atterrit', XLB)(CHARGE, [f'charge{i}' for i in range(4)], p=110, expr='plisse', ch=1)(DECO, 'decoche', XLB, XLB - 6, d=90, expr='plisse', ch=2)(BLOC + 300, 'decoche1', expr='plisse', ch=1)(STOP, vole, p=150)
L(STOP + 260, [f'court{i}' for i in range(6)], XLB - 6, XL1 - 40, d=ASSAUT + 500 - STOP - 260, p=76, lin=True)(ASSAUT + 500, 'freine', XL1 - 40, XL1 - 12, d=200)(H1 - 90, 'plonge', XL1 - 12, XL1, d=90, expr='plisse')(H1 + 170, 'glisse', XL1, XL1 - 6)(H2 - 200, 'hop0', XL1 - 6)(H2 - 110, 'saute1', XL1 - 6, XL2 + 8, d=250, saut=30, lin=True)(TVOL2 - 60, 'hop1', XL2 + 8, XL2, z=24, vz=20, d=60)(TVOL2, 'saute1', XL2, XL2 - 6, z=20, vz=0, d=200, lin=True)(TVOL2 + 200, 'atterrit', XL2 - 6)
L(H3 - 160, 'hop0', XL2 - 6)(H3 - 60, 'salto0', XL2 - 6, XL2 - 10, z=6, vz=44, d=130)(H3 + 70, 'salto1', XL2 - 10, XL2 - 12, z=44, vz=66, d=110)(H3 + 180, 'salto2', XL2 - 12, XL2 - 14, z=66, vz=74, d=110)(H3 + 290, 'pique', XL2 - 14, z=74, vz=75, d=160, expr='plisse')(PIQUE, 'piquel', XL2 - 14, XL3, z=75, vz=52, d=170, expr='plisse')(PIQUE + 170, 'saute1', XL3, z=52, vz=0, d=190, lin=True)(PIQUE + 360, 'atterrit', XL3)(ARRACHE + 60, ['garde0', 'garde1'], XL3, p=260)
lisa_corps()
L(H4 - 330, 'bout', XL3, XL4, d=150, expr='plisse')(H4, 'bout', XL4, expr='grand')(H4 + 34, 'cede', XL4, XL4 - 8, d=130, expr='ferme')(H4 + 170, 'vole', XL4 - 8, XLF + 12, d=SOLL - H4 - 170, z=6, vz=0, saut=20, lin=True, expr='ferme')(SOLL, 'genou0', XLF + 12, XLF, d=260, expr='ferme')(SOLL + 420, ['genou0', 'genou1'], p=420, expr='clos')(APPROCHE + 1300, ['genou0', 'genou1'], p=420)(MOT1 - 200, ['sourit0', 'sourit1'], p=460)(MOT2 - 500, ['sourit0', 'sourit1'], p=460, expr='doux')(MOT2, ['sourit0', 'sourit1'], p=460)(MOT4 - 300, ['sourit0', 'sourit1'], p=460, expr='doux')
L(NOM + 500, 'dresse', XLF)(REP - 300, ['lum0', 'lum1'], p=400)(EVL, ['lum0', 'lum1', 'lum2', 'lum3'], p=140, expr='clos', ch=1)(EVL2, ['lum0', 'lum1', 'lum2', 'lum3'], p=140, f=4, ch=1)(LAME, ['lame0', 'lame1', 'lame2'], p=130, f=4)
lisa_lames()
L(ELAN, ['elan0', 'elan1'], XLF, XLF - 8, d=160, p=150, f=4, expr='plisse')(SILENCE, 'elan1', f=4, expr='plisse')(RUE, 'rue', XLF - 8, XLC - 20, d=CHOC - RUE, z=8, lin=True, f=4, expr='plisse')(CHOC, 'choc', XLC, f=4, expr='plisse')
L(COUVRE, ['percee0', 'percee1'], XLP, p=700, f=4, expr='grand')(NET - 700, ['percee0', 'percee1'], XLP, p=700, f=4, expr='doux')(DISSOUT + 700, 'percee2', f=3, expr='doux')(RETIRE, 'lachee', XLP, XLP - 5, d=300, expr='ferme')(GENOUX, ['agen0', 'agen1'], XLP - 5, p=700, expr='doux')(CHUTE, 'tombe', XLP - 5, XLP - 9, expr='doux')(GIT, 'gisante', XLP - 14, expr='doux')(GIT + 700, 'gisante', expr='clos')(NOIR + 400, '-')

TEMPS = C.Temps(arrets=ARRETS + [(C1, 90), (C2, 110), (C3, 100), (C4, 190), (DEVIE, 230), (F1 + VOL, 50), (F2 + VOL, 50), (F3 + VOL, 60), (BLOC, 230), (H1, 50), (H2, 120), (TOUCHE, 110), (H4, 270), (CHOC, 9 * C.IMAGE)],
                ralentis=RALENTIS + [(C4, C4 + 160, .5), (DEVIE - 90, DEVIE, .5), (H1 - 70, H1 + 120, .55), (PIQUE - 150, PIQUE + 20, .6), (H4, H4 + 200, .4), (RUE, CHOC, .6)])
TABLE = TEMPS.table(FIN); _T = np.array([q[0] for q in TABLE]); reel = lambda t: float(np.searchsorted(_T, t) * C.IMAGE)
CAM_ = [(0, 330), (C4, 325), (TOMBE - 200, XEB + 95), (6200, XEB + 60), (GALOP - 300, XEB - 10), (POSE, XEB + 45), (TOURNE, XEB + 25), (PARTI, XL + 60), (BOND, XL + 45), (CHARGE, XL + 5), (BLOC, XL + 40), (BLOC + 150, XL + 150), (STOP, XL + 135), (ASSAUT, XL + 150), (H1, XL1 + 15), (H3, XL3 + 30), (H4, XL4 + 15), (H4 + 200, XL4 - 20), (APPROCHE, XLF + 45), (RECUL, XC), (CLAIR, XC), (CHUTE, XC - 14), (GIT, XC - 26), (PART, XC - 14), (EPIL - 1, XC - 14), (EPIL, 175)]
CAM_ = sorted([c for c in CAM_ if not any(a <= c[0] < b for a, b in FENETRES)] + suivi(S, L))
PHASES = [(0, 'Et si…', 'Une histoire qui n’a pas eu lieu. Une clairière, un jour gris, les montagnes d’Ardance.'), (C1 - 360, 'Trois coups', 'Elodie donne tout. Samson pare d’une seule main.'), (C4 - 400, 'Le quatrième', 'Un tour complet, et toute la force dans la lame.'), (5900, '« Rends-toi. »', 'Il lui laisse une chance. Elle refuse.'), (DEVIE, 'La flèche', 'Une pointe d’acier, juste à temps.'), (GALOP, 'Lisa et Mâchefer', 'Elle saute de l’ours en pleine course et tire.'), (ORDRE, '« Prends-la, et cours ! »', 'L’ours obéit. Elodie, elle, refuse.'), (FUITE, '« LISAAA ! »', 'Lisa ne se retourne pas.'), (SALUE - 300, 'Le salut', 'Samson salue son adversaire avant de croiser le fer.'), (F1 - 170, 'Trois flèches', 'Trois traits, trois revers.'), (D1A, 'Arc contre épée', 'Elle court, saute, tire la tête en bas.'), (D1A + 7050, 'La pluie de flèches', 'Il pare sans quitter le ciel des yeux. Elle est déjà là.'), (CHARGE, 'La flèche verte', 'La forêt lui prête sa force. Samson recule enfin.'), (ASSAUT, 'Corps à corps', 'Il frappe large. Elle est partout à la fois.'), (D2A, 'Corps à corps, plus vite', 'Elle danse autour de sa lame, et prend l’avantage.'), (RELEVE - 100, '« Relève-toi. »', 'On ne frappe pas un adversaire à terre.'), (D2A + 9600, 'Le dernier échange', 'Quatre coups, et c’est lui qui recule.'), (H4, 'L’arc tranché', 'Un seul coup de trop.'), (MOT1 - 200, '« Tu as déjà perdu »', 'À genoux, désarmée, elle sourit.'), (RECUL, 'Un nom', 'Il veut savoir qui lui a tenu tête.'), (EVS, 'L’éveil', 'Le feu d’un côté, la forêt de l’autre.'), (D3A, 'Lame contre lame', 'La forêt contre la braise.'), (D3A + 5600, 'Dans les airs', 'Trois chocs avant de retomber.'), (D3A + 7700, 'Un souffle', 'Il salue, elle répond. Puis le feu repart.'), (D3A + 11300, 'Tout, d’un seul élan', 'Six coups, et la clairière tremble.'), (REG, 'Les regards', 'Plus personne ne reculera.'), (SILENCE, 'Le silence', 'Même le vent attend.'), (CHOC, 'Le choc', 'La clairière disparaît.'), (CLAIR, 'Le calme', 'La poussière retombe.'), (RETIRE, 'Lisa', 'Elle a gagné ce qu’elle voulait : du temps.'), (SALUT, 'Le salut', 'Samson renonce à la poursuite.'), (EPIL, 'Une feuille', 'Plus loin, sur le dos de Mâchefer.'), (PAUME + 500, 'Une larme', 'Elodie a compris.')]
if __name__ == '__main__': print('contacts du duel', ECARTS); print('durée %.1f s' % (len(TABLE) * C.IMAGE / 1000), 'écarts de contact', E1, E2, E3_, E4, 'k', K1, K2, K3, K4); print(dict(XE1=XE1, XS2=XS2, XS3=XS3, XS4=XS4, XEB=XEB, XS5=XS5, XL=XL, XS6=XS6, XSTOP=XSTOP, XL1=XL1, XL2=XL2, XL3=XL3, XS_4=XS_4, XSP=XSP))
