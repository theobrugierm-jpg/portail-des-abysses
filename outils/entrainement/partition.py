"""Partition de « L'entraînement » : qui fait quoi, où et quand. Temps de l'action en ms ; Temps() y ajoute les arrêts sur impact et les ralentis.
Six moments : le livre, la première attaque, la salve, la feinte, l'estoc, la main tendue. Samson est à gauche, Tobie à droite."""
import math
import numpy as np
import acteurs_cour as A
C = A.C
lisse = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
entre = lambda t, a, b: min(1, max(0, (t - a) / (b - a)))
NET_ = {'frappe', 'taille', 'frappe_bas', 'croise', 'fauche', 'taille0', 'leve0', 'pare1', 'd1', 'd2', 'pare2', 'estoc1', 'choc', 'vole', 'rue', 'verrou0', 'plonge0', 'repousse', 'esquive'}      # un coup porté arrive d'un seul jet


class Role:
    """Une clé : (instant, pose ou cycle, x, vers…). La clé tient jusqu'à la suivante ; x glisse pendant d ms. p : durée d'une pose du cycle ; saut : hauteur d'un bond."""
    def __init__(s): s.k = []
    def __call__(s, t, pose, x=None, vers=None, d=None, p=150, lin=False, saut=0, fondu=100, z=0, vz=None):
        x = s.k[-1][3] if x is None else x; s.k.append((t, [pose] if isinstance(pose, str) else pose, x, x if vers is None else vers, d, p, lin, saut, fondu, z, z if vz is None else vz)); return s
    def _cle(s, t):
        i = next((i for i in range(len(s.k) - 1, -1, -1) if t >= s.k[i][0]), 0); k = s.k[i]; n = int(max(0, t - k[0]) / k[5]); return k[1][n % len(k[1])], k[0] + n * k[5], k[8]
    def pose(s, t):
        """Entre deux poses, une ou deux images intermédiaires, sauf pour un coup qui porte."""
        n, t0, f = s._cle(t)
        if n in NET_ or t0 <= 0: return n
        a = s._cle(t0 - 1)[0]; u = (t - t0) / f; return n if a == n or u >= .99 else (a, n, .5 if u < .4 else .85)
    def x(s, t):
        i = next((i for i in range(len(s.k) - 1, -1, -1) if t >= s.k[i][0]), 0); t0, _, a, b, d, _, lin, saut, _, za, zb = s.k[i]
        fin = s.k[i + 1][0] if i + 1 < len(s.k) else t0 + 1e9; u = min(1, max(0, t - t0) / (d or min(fin - t0, 4000))); v = u if lin or saut else 1 - (1 - u) ** 2.2; return a + (b - a) * v, za + (zb - za) * v + 4 * saut * u * (1 - u)


# --- Places calculées : les lames se touchent au pixel près.
XS = 282
E1, P1, _, _ = A.croiser('pare1', 'frappe', 22, 17)               # la première attaque : la garde de Samson ne bouge pas
EA, PA, _, _ = A.croiser('pare1', 'taille', 20, 18)              # la salve : cinq chocs, cinq hauteurs
EB, PB, _, _ = A.croiser('d2', 'frappe_bas', 24, 18)
EC, PC, _, _ = A.croiser('pare1', 'croise', 16, 18)
ED, PD, _, _ = A.croiser('taille0', 'pare2', 22, 14)             # celui-là, c'est Samson qui le donne
EE, PE, _, _ = A.croiser('verrou0', 'croise2', 10, 18)           # lames bloquées
EF, PF, _, _ = A.croiser('estoc1', 'bloque', 31.5, 15)           # l'estoc : la pointe sur le plat de la lame
BANC = 512; XB = BANC + 4; XG = 414                              # le banc, la place de Tobie assis, sa place de garde

# --- Les grands instants.
MOT1, MOT2, PAGE, FERME, DEPOSE, LEVE, MARCHE, SALUT, GARDE = 900, 2350, 4050, 5150, 5650, 6050, 6500, 8350, 9750
ELAN1, COURSE1 = 10250, 10620; T1 = 11330; REPOUSSE = T1 + 560; MOT3 = 12950
ELAN2 = 14500; CA, CB, CC, CD, CE = 15200, 15480, 15740, 16080, 16370; BLOQUE = CE; ROMPT = 17250; MOT4, MOT5 = 18350, 19950
CONCENTRE, ALLUME = 21350, 22150; ELAN3, COURSE3 = 23200, 23450; FEINTE = 23960; PLONGE = 24080; FAUCHE = 24420; RECUL3 = 24850; TOUCHE, MOT6 = 25250, 26350
GRAVE, EVEIL = 27900, 28500; YEUX = 29900; DYEUX = 1700; APPEL = YEUX + DYEUX; SILENCE = APPEL + 350; RUE = SILENCE + 520; CHOC = RUE + 100
PLANTE = CHOC + 1080; GENOU = CHOC + 1500; ETEINT = CHOC + 2300; REGARDE = CHOC + 3100; VA = CHOC + 3000; MAIN = VA + 1750; SAISIT = MAIN + 650; HISSE = SAISIT + 380; DEBOUT = HISSE + 480
MOT7 = DEBOUT + 900; MOT8 = MOT7 + 2050; RIT = MOT8 + 1500; NOIR = MOT8 + 2700; FIN = NOIR + 900

XT1 = XS + E1; XA = XS + EA; XBB = XS + EB; XC = XS + EC; XSD = XS + 14; XD = XSD + ED; XSE = XSD + 4; XE = XSE + EE; XR = XE + 58; XF3 = XSE + 46
XSF0 = XSE - 26; XTF = 392; XSF = XTF - EF; XVOL = XTF + 78; XSM = XVOL - 50

S, T = Role(), Role()
_c, _g = ['calme0', 'calme1', 'calme2', 'calme3'], ['garde0', 'garde1', 'garde2', 'garde3']
S(0, ['attend0', 'attend1'], XS, p=430)(3150, 'patiente', fondu=200)(3900, ['attend0', 'attend1'], p=430)(LEVE + 200, _c, p=280)(SALUT, ['salut0', 'salut1'], p=520, fondu=160)(GARDE - 250, _g, p=240)
S(T1 - 70, 'pare1')(T1 + 130, ['pare1b', 'pare1'], p=170)(REPOUSSE - 40, 'd1')(REPOUSSE + 330, _c, p=280)(ELAN2 + 200, _g, p=240)
S(CA - 70, 'pare1')(CB - 75, 'd2')(CC - 70, 'pare1')(CC + 90, 'haut0', vers=XS + 6)(CD - 34, 'taille0', XS + 6, XSD, d=60)(CD + 120, 'taille1')(CE - 80, 'verrou0', XSD, XSE, d=80)(CE + 90, ['verrou1', 'verrou0'], p=150)(ROMPT - 60, 'leve1', fondu=60)(ROMPT + 330, _g, p=240)(MOT4 - 200, _c, p=280)
S(MOT5 - 100, 'hoche', p=400, fondu=160)(MOT5 + 700, _c, p=280)(ALLUME + 250, _g, p=220)(FEINTE - 60, 'haute0')(PLONGE + 80, 'toit')(FAUCHE - 34, 'esquive', XSE, XSE - 8, d=200)(FAUCHE + 520, 'recul', XSE - 8, XSF0, d=300)(TOUCHE, 'touche')(TOUCHE + 330, 'joue', fondu=160)(MOT6 - 150, ['baisse0', 'baisse1'], p=420)
S(GRAVE, 'salut0', fondu=200)(EVEIL - 60, ['eveil0', 'eveil1', 'eveil2', 'eveil1'], p=170)(APPEL, ['appel0', 'appel1'], p=170, fondu=170)(RUE, 'rue', XSF0, XSF, d=100, lin=True)(CHOC, 'estoc1', XSF)(CHOC + 900, ['perce1', 'perce'], p=300)(CHOC + 1700, 'retire', XSF, XSF + 8, d=300, fondu=170)(ETEINT, ['baisse0', 'baisse1'], p=420)
S(VA - 300, 'epaule0', fondu=200)(VA, ['va0', 'va1', 'va2', 'va3'], XSF + 8, XSM, p=190, d=MAIN - VA, lin=True)(MAIN, ['saisie'], fondu=220)(HISSE, 'hisse', XSM, XSM, d=300, fondu=200)(DEBOUT + 250, ['epaule0', 'epaule1'], XSM, XSM - 9, d=420, p=430, fondu=200)(MOT7 + 200, 'epaule_oui', fondu=170)(MOT7 + 650, ['epaule0', 'epaule1'], p=430)(RIT, ['epaule_oui', 'epaule0'], p=190)(RIT + 760, ['epaule0', 'epaule1'], p=430)
T(0, ['lit0', 'lit1'], XB, p=480)(PAGE, 'tourne0')(PAGE + 200, 'tourne1')(PAGE + 420, ['lit0', 'lit1'], p=480)(FERME, ['ferme0', 'ferme1'], p=300)(DEPOSE, 'depose', fondu=170)(LEVE, 'leve0', XB, XB - 12, d=250, fondu=170)(LEVE + 260, 'leve1', fondu=150)(MARCHE, ['marche0', 'marche1', 'marche2', 'marche3'], XB - 12, XG, p=165, d=SALUT - MARCHE, lin=True)
T(SALUT, 'leve1', XG)(SALUT + 170, ['salut0', 'salut1'], p=520, fondu=170)(GARDE - 60, ['garde0', 'garde1', 'garde2', 'garde3'], p=200)(ELAN1, 'elan', fondu=170)(COURSE1, ['course1', 'course2', 'course3', 'course2'], XG, XT1 + 34, p=90, d=T1 - 150 - COURSE1, lin=True)(T1 - 150, 'haut', XT1 + 34, XT1 + 8, d=116, lin=True, saut=4)
T(T1 - 34, 'frappe', XT1 + 8, XT1, d=34, lin=True)(T1 + 130, ['presse', 'frappe'], XT1, p=190)(REPOUSSE, 'repousse', XT1, XT1 + 52, d=230, saut=7)(REPOUSSE + 230, 'reception', XT1 + 52, XG, d=320)(REPOUSSE + 700, ['garde0', 'garde1', 'garde2', 'garde3'], p=200)
T(ELAN2, 'elan', fondu=150)(ELAN2 + 250, ['course1', 'course2', 'course3'], XG, XA + 14, p=85, d=CA - 130 - ELAN2 - 250, lin=True)(CA - 130, 'haut1', XA + 14, XA + 6, d=96, lin=True)(CA - 34, 'taille', XA + 6, XA, d=34, lin=True)(CA + 80, 'arme_bas', XA, XBB + 4, d=120)(CB - 34, 'frappe_bas', XBB + 4, XBB, d=34, lin=True)(CB + 80, 'arme_cote', XBB, XC + 6, d=110)(CC - 34, 'croise', XC + 6, XC, d=34, lin=True)
T(CC + 100, 'recule', XC, XD, d=170)(CD - 70, 'pare2', XD)(CD + 60, 'cede2')(CD + 150, 'arme_cote', XD, XE + 6, d=100)(CE - 34, 'croise2', XE + 6, XE, d=34, lin=True)(CE + 90, ['croise', 'croise2'], p=170, fondu=80)(ROMPT, 'repousse', XE, XE + 40, d=200, saut=6)(ROMPT + 200, 'reception', XE + 40, XR, d=380)(ROMPT + 750, ['souffle0', 'souffle1'], p=260)
T(MOT4 + 900, 'garde1', fondu=170)(MOT4 + 1060, ['garde0', 'garde1', 'garde2', 'garde3'], p=230)(CONCENTRE, ['calme0', 'calme1'], p=400, fondu=200)(ALLUME, ['ardent0', 'ardent1', 'ardent2', 'ardent1'], p=130)(ELAN3, 'elan', fondu=130)(COURSE3, ['course1', 'course2', 'course3', 'course2'], XR, XF3 + 62, p=80, d=FEINTE - COURSE3, lin=True)(FEINTE, 'haut', XF3 + 62, XF3 + 44, d=120, lin=True, saut=3)
T(PLONGE, ['plonge0', 'plonge1'], XF3 + 44, XF3 + 4, p=170, d=FAUCHE - 34 - PLONGE, lin=True)(FAUCHE - 34, 'fauche', XF3 + 4, XF3, d=34, lin=True)(FAUCHE + 110, 'fauche1', fondu=60)(RECUL3, 'recule', XF3, XTF - 8, d=280, saut=7)(RECUL3 + 280, 'reception', XTF - 8, XTF, d=200)(RECUL3 + 640, ['souffle0', 'souffle1'], p=250)(MOT6 + 700, ['garde0', 'garde1', 'garde2', 'garde3'], p=210)
T(EVEIL + 500, ['garde2', 'garde3'], p=210)(APPEL, 'bloque', fondu=200)(CHOC + 40, 'choc', XTF, XTF + 8, d=60, lin=True)(CHOC + 150, 'vole', XTF + 8, XTF + 58, d=360, saut=12)(CHOC + 510, 'glisse', XTF + 58, XVOL, d=800)(GENOU, ['genou0', 'genou1'], p=300, fondu=170)(REGARDE + 700, ['regarde0', 'regarde1'], p=380, fondu=200)
T(SAISIT, 'saisit', fondu=170)(HISSE, 'tire', XVOL, XVOL - 8, d=300, fondu=200)(DEBOUT, ['debout0', 'debout1'], p=400, fondu=240)(MOT7 + 1500, 'nuque', fondu=200)(MOT8 + 900, ['debout0', 'debout1'], p=400, fondu=200)

DITS = [(MOT1, 1250, 'S', ['On reprend ?']), (MOT2, 1500, 'T', ['Je finis ma page.']), (MOT3, 1200, 'S', ['Trop haut.']), (MOT4, 1250, 'S', ['Tu récites.']), (MOT5, 1350, 'S', ['Surprends-moi.']), (MOT6, 1200, 'S', ['Enfin.']), (MOT7, 1750, 'S', ['Même heure demain ?']), (MOT8, 1900, 'T', ['Après mon chapitre.'])]
# (instant, force 0 à 1, point de contact dans le monde, qui frappe : 1 = Tobie)
CHOCS = [(T1, .62, (XS + P1[0], P1[1]), 1), (CA, .4, (XS + PA[0], PA[1]), 1), (CB, .42, (XS + PB[0], PB[1]), 1), (CC, .4, (XS + PC[0], PC[1]), 1), (CD, .55, (XSD + PD[0], PD[1]), 0), (CE, .5, (XSE + PE[0], PE[1]), 1), (CHOC, 1., (XSF + PF[0], PF[1]), 0)]
TEMPS = C.Temps([(T1, 90), (CA, 34), (CB, 34), (CC, 34), (CD, 67), (CE, 67), (CHOC, 234)], [(FAUCHE - 40, FAUCHE + 130, .42), (CHOC + .02, CHOC + 260, .5)])
TABLE = TEMPS.table(FIN); _T = np.array([t for t, _ in TABLE])
def reel(t): return int(np.searchsorted(_T, t)) * C.IMAGE         # instant réel (ms) où l'on voit l'instant t de l'action


def yeux(t):
    """Expression de chacun : un regard change toujours avec un événement."""
    d = lambda a, n: a <= t < a + n; s = b = None
    if d(3150, 500): s = 'clos'                                   # il patiente, les yeux fermés
    if d(FERME + 80, 200): b = 'clos'
    if d(SALUT + 700, 300): b = 'clos'
    if d(SALUT + 560, 300): s = 'clos'
    if d(ELAN1, T1 - ELAN1): b = 'plisse'
    if d(T1, 130): b = s = 'plisse'
    if d(T1 + 130, 430): b = 'plisse'
    if d(REPOUSSE, 330): b = 'ferme'
    if d(MOT3 + 250, 700): b = 'grand'
    if d(ELAN2, ROMPT - ELAN2): b = 'plisse'; s = 'plisse' if t > CD else s
    for c in (CA, CB, CC, CE):
        if d(c, 90): b = 'ferme'
    if d(CD, 200): b = 'ferme'
    if d(ROMPT, 480): b = 'ferme'
    if d(ROMPT + 900, 260): b = 'clos'
    if d(MOT4 + 250, 500): b = 'grand'
    if d(CONCENTRE + 80, ALLUME - CONCENTRE): b = 'clos'
    if d(ALLUME + 80, FAUCHE + 500 - ALLUME): b = 'plisse'
    if d(ALLUME, 700): s = 'grand'
    if d(ALLUME + 700, FEINTE - ALLUME - 600): s = 'plisse'
    if d(PLONGE + 60, 1100): s = 'grand'
    if d(TOUCHE + 60, 500): s = 'clos'
    if d(RECUL3 + 100, 900): b = 'grand'
    if d(MOT6 + 900, 160): b = 'clos'
    if d(GRAVE, 420): s = 'clos'
    if d(GRAVE + 420, CHOC + 600 - GRAVE): s = 'plisse'
    if d(EVEIL, 700): b = 'grand'
    if d(EVEIL + 700, CHOC - EVEIL - 700): b = 'plisse'
    if d(CHOC, GENOU + 700 - CHOC): b = 'ferme'
    if d(GENOU + 700, 500): b = 'clos'
    if d(HISSE, 300): b = 'plisse'
    if d(MOT7 + 1500, 700): b = 'clos'
    if d(RIT, 700): s = 'clos'
    if s is None and t % 3100 < 130: s = 'clos'
    if b is None and (t + 1300) % 2700 < 130: b = 'clos'
    return s if s != 'ferme' else 'plisse', b


PHASES = [(0, 'Le livre', 'Tobie finit sa page, puis les deux frères se saluent.'), (GARDE, 'Trop haut', 'La première attaque, la même que dans l\'ancienne version. Samson la pare d\'une seule main.'), (ELAN2, 'La salve', 'Cinq chocs à cinq hauteurs, puis les lames bloquées.'), (CONCENTRE, 'La feinte', 'La lame s\'embrase. Tobie refait la même attaque, mais plonge sous la garde.'), (GRAVE, 'L\'estoc', 'Samson devient sérieux. Les regards, le silence, puis le seul grand coup de la scène.'), (ETEINT, 'La main tendue', 'Le feu retombe, la nuit est là.')]

if __name__ == '__main__':
    print('durée %.1f s' % (len(TABLE) * C.IMAGE / 1000)); print(dict(E1=E1, EA=EA, EB=EB, EC=EC, ED=ED, EE=EE, EF=EF, XT1=XT1, XA=XA, XBB=XBB, XC=XC, XD=XD, XE=XE, XR=XR, XSF=XSF, XVOL=XVOL)); [print(c) for c in CHOCS]
