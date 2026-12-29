"""Scène d'essai du guide de combat : Samson contre Tobie, à l'entraînement (hors histoire).
Usage : python3 outils/combat/essai_duel.py DOSSIER [images à extraire, en ms réels]
Produit duel.webp (règles appliquées), duel-brut.webp (mêmes poses, sans mise en scène), duel-planche.webp (toutes les images, pour la visionneuse) et duel.json."""
import json, math, os, sys
import numpy as np
from PIL import Image
import scene as C, cour, tobie_combat as T
E = T.E; LARGE, SOL = 320, cour.SOL

# --- Poses. Samson regarde à droite, Tobie à gauche.
def samson(bassin, penche, av, ar, garde, angle, libre, vent, feu=0, tete=(0, 0), t=0):
    pied = lambda q: (E.X0 + q[0], E.SOL - q[1], q[2]); m = lambda q: (E.X0 + q[0] + bassin[0], q[1] + bassin[1])
    return np.array(E.pose(bassin, penche, tete, (pied(av), pied(ar)), m(garde), angle, libre and m(libre), vent, bool(feu), t).crop((0, 0, E.L, E.H)))

P = E.POSES; estoc = lambda k, **q: samson(*[P[k][i] for i in (1, 2, 3, 4, 5, 6, 7, 8, 9)], **q, t=k)
S = {'repos0': np.array(E.repos().crop((0, 0, E.L, E.H))), 'repos1': np.array(E.repos(1).crop((0, 0, E.L, E.H)))}
S.update({f'e{k + 1}': estoc(k) for k in range(len(P))})
S['e9'] = samson((18, 12), 6, (75, 0, 0), (24, 0, 50), (70, 31), 0, (18, 38), (172, 38, 5.8, 4), 1, t=9)
S['leve'] = samson((-2, 3), -2, (46, 0, 0), (24, 0, 0), (44, 36), -20, None, (104, 34, 1, 2))
S['pare'] = samson((-4, 5), -3, (47, 0, 0), (19, 0, 12), (47, 27), -62, None, (96, 34, 2, 2), tete=(0, 1))
S['tient'] = samson((-6, 7), -3, (47, 0, 0), (17, 0, 20), (47, 27), -58, None, (100, 34, 2.6, 2), tete=(0, 1))
S['chasse'] = samson((5, 4), 4, (58, 0, 0), (22, 0, 32), (54, 28), -28, None, (150, 35, 3.4, 3))
TB = {n: np.array(T.gauche(T.pose(**q))) for n, q in T.POSES.items()}
AS, AT = E.X0 + 38, E.L - 1 - T.CENTRE                         # milieu du corps dans chaque toile

# --- Partition : (durée en ms, pose, x). Les deux colonnes se répondent ; l'instant des coups est calculé dessous.
GARDE = [(200, f'garde{k % 4}', 268) for k in range(6)]
TOBIE = C.Piste(*GARDE,                                        # 0 : on installe le lieu et les deux hommes
    (190, 'elan', 270), (60, 'course1', (262, 244)), (60, 'course2', (244, 226)), (60, 'course3', (226, 212)), (130, 'haut', (212, 206)),
    (34, 'frappe', 202), (330, 'presse', (201, 199)),             # 1 700 : choc des lames
    (150, 'repousse', (206, 240)), (260, 'reception', (244, 258)), (180, 'garde2', 258), (220, 'garde1', 258), (240, 'bloque', 257),
    (34, 'choc', 262), (190, 'vole', (266, 306)), (420, 'glisse', (308, 330)), (420, 'genou0', 330), (300, 'genou1', 330), (420, 'genou0', 330), (300, 'genou1', 330), (900, 'genou0', 330))
SAMSON = C.Piste(*[(400, f'repos{k % 2}', 150) for k in range(3)], (300, 'repos0', 150),
    (60, 'e1', 150), (60, 'leve', 150), (80, 'pare', 150), (34, 'pare', 150), (330, 'tient', (149, 147)),
    (130, 'chasse', (150, 154)), (120, 'e2', 154), (120, 'e3', 154), (90, 'e4', 154), (450, 'e5', 154), (60, 'e6', (154, 157)), (40, 'e7', (160, 166)), (40, 'e7', 170),
    (34, 'e8', 176), (330, 'e9', 177), (180, 'e10', 177), (90, 'e11', 172), (80, 'e12', 168), (90, 'e13', 166), (110, 'e14', 164), (400, 'repos1', 163), (400, 'repos0', 163), (400, 'repos1', 163), (900, 'repos0', 163))
debut = lambda piste, nom, n=0: [t for t, d, p, x in piste.cles if p == nom][n]
T1, T2, ARME = debut(TOBIE, 'frappe'), debut(TOBIE, 'choc'), debut(SAMSON, 'e5')
FIN = 6900
LAME = [T2 + 60, 950]                                          # l'épée de Tobie s'envole puis se plante
PHASES = [(0, 'Installer', 'On voit le lieu, la distance et les caractères avant le premier geste.'),
          (debut(TOBIE, 'elan'), 'Préparer', 'Tobie se ramasse à l’opposé du coup : l’œil comprend ce qui arrive.'),
          (debut(TOBIE, 'course1'), 'Prendre l’élan', 'Trois poses de course, pas plus. Cape et lame traînent derrière lui.'),
          (debut(TOBIE, 'haut'), 'Armer', 'Pose tenue lame haute, au sommet du bond.'),
          (T1, 'Parer', 'Contact en une image. Arrêt bref, étincelles d’acier : le coup est bloqué.'),
          (debut(TOBIE, 'repousse'), 'Rompre', 'Samson le chasse. Tobie freine, la poussière dit son poids.'),
          (ARME, 'Le silence', 'Rien ne bouge sauf le vent. L’image s’assombrit, la pointe brille.'),
          (T2 - 140, 'Partir', 'Du genou levé à la fente en 0,14 s. Aucune pose molle au milieu.'),
          (T2, 'Impact', 'Une image contrastée, puis l’arrêt le plus long de la scène.'),
          (T2 + 70, 'Conséquence', 'Le coup laisse une trace : Tobie glisse, son épée s’envole.'),
          (T2 + 1010, 'Retomber', 'L’épée se plante, puis le calme revient. Le vaincu respire.')]


def lissage(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)


def rendre(regles=True, contraste=True):                        # contraste=False : sans l'image d'impact (essai_impact.py la remplace)
    temps = C.Temps([(T1, 100), (T2, 200)], [(T2 + 34, T2 + 150, .55)]) if regles else C.Temps()
    table = temps.table(FIN); reel = lambda t: next(i for i, q in enumerate(table) if q[0] >= t) * C.IMAGE
    R1, R2, RA, RP, RR = (reel(t) for t in (T1, T2, ARME, LAME[0] + LAME[1], debut(TOBIE, 'reception'))); images = []; phases = []; cam = 50.
    for n, (t, arret) in enumerate(table):
        r = n * C.IMAGE; ps, xs, as_ = SAMSON.a(t); pt, xt, at = TOBIE.a(t); vent = .25 + .75 * math.exp(-((r - RA - 250) / 420) ** 2) + math.exp(-max(0, r - R2) / 500) * (r >= R2)
        cible = (xs + xt) / 2 - LARGE / 2 + 2; cam += (cible - cam) * .11; cam = min(max(cam, 0), cour.LARGE - LARGE)
        dx, dy = C.secousse(r, [(R1, .55, (-1, .3)), (R2, .95, (1, .15)), (RP, .35, (0, 1))]) if regles else (0, 0)
        c = round(cam) if regles else 50; a, pierre = cour.dessiner(r, min(max(c + dx, 0), cour.LARGE - LARGE), LARGE, vent, regles)
        nuit = lissage((r - RA) / 220) * (r < R2) + (r >= R2) * max(0, 1 - (r - R2) / 700) if regles else 0
        if nuit: C.assombrir(a, .62 * nuit)
        if dy: a = np.roll(a, dy, 0); a[:max(dy, 0)] = a[max(dy, 0)]; a[180 + min(dy, 0):] = a[179 + min(dy, 0)]; pierre = np.roll(pierre, dy, 0)
        X, Y = lambda x: x - c - dx, SOL + dy; choc = contraste and regles and arret is not None and t == T2 and arret < .3
        if choc: a[:] = (28, 10, 24)
        vib = lambda f: round(f * (1 - arret) * (1 if n % 2 else -1)) if arret is not None and regles else 0
        C.ombre(a, X(xs), Y, 19); C.ombre(a, X(xt), Y, 16)
        lame(a, t, X, Y, regles)
        ordre = [(TB[pt], X(xt) + vib(3) - AT), (S[ps], X(xs) - vib(1) - AS)]
        mt, ms = [C.poser(a, im, x, Y - E.SOL) for im, x in ordre]
        if choc: a[mt | ms] = (255, 238, 190)                   # image d'impact : silhouettes claires sur fond sombre
        if regles: effets(a, r, t, X, Y, xs, xt, R1, R2, RA, RP, RR, ms | mt, pierre & ~(ms | mt), reel)
        images.append(np.uint8(a)); phases.append(max(i for i, q in enumerate(PHASES) if t >= q[0]))
    return images, phases


def lame(a, t, X, Y, regles):
    """L'épée arrachée : elle tourne en l'air (rotation par quarts de 30°), retombe derrière lui et se plante, puis vibre."""
    u = (t - LAME[0]) / LAME[1]
    if u < 0: return
    x = 262 + 92 * min(u, 1); h = 40 + 250 * min(u, 1) * (1 - min(u, 1)) - 14 * min(u, 1)
    ang = -120 + 30 * int(min(u, 1) * 29) if u < 1 else 80
    if u >= 1 and regles: ang += round(9 * math.exp(-(t - sum(LAME)) / 160) * math.sin((t - sum(LAME)) / 24))
    if u >= 1: x, h = 355, 21
    for i, j, c in T.lame(180 - ang if u < 1 else ang):
        if Y - h + j < Y + 1 and (i * math.cos(math.radians(ang)) + j * math.sin(math.radians(ang)) > -12): C._pt(a, X(x) + i, Y - h + j, c[:3])


def effets(a, r, t, X, Y, xs, xt, R1, R2, RA, RP, RR, corps, pierre, reel):
    # Premier choc : acier contre acier. Contact en (x1, y1), étincelles froides puis chaudes, vers le haut.
    x1, y1 = X(163), Y - 52; q = r - R1
    if -5 < q < 90: C.croissant(a, X(196), Y - 47, 34, -math.pi * .3, -math.pi * .97, 9, u=max(0, q) / 130)
    if q >= 0:
        f = max(0, 1 - q / 170); C.lumiere(a, x1, y1, 44, (110, 120, 160), .8 * f, masque=corps); C.lumiere(a, x1, y1, 60, (90, 100, 150), .5 * f, masque=pierre, bloc=7); C.etoile(a, x1, y1, q, 13, C.ACIER, axe=-1.1, duree=130)
        C.etincelles(a, x1, y1, q, -1.75, 20, 1.5, .3, 460, C.FEU, 3, Y); C.poussiere(a, X(150) - 20, Y, q, -1, .8, graine=2)
        if 130 < q < 420 and int(q / 66) % 2: C.etincelles(a, x1, y1, q % 66 + 20, -1.6, 6, 1.4, .2, 160, C.FEU, int(q / 66), Y)
    # Appuis : poussière à chaque poussée et à chaque réception.
    for nom, dx, s, f in (('course1', 14, 1, .9), ('course3', 14, 1, .7)): C.poussiere(a, X(268 if nom == 'course1' else 226) + dx, Y, r - reel(debut(TOBIE, nom)), s, f, graine=int(f * 10))
    C.poussiere(a, X(262), Y, r - RR, 1, 1.2, 560, 5); C.poussiere(a, X(244), Y, r - RR, -1, .7, 420, 6)
    # Le silence : une seule lueur, à la pointe de l'épée.
    if RA + 150 < r < RA + 400: C.etoile(a, X(154) + 40, Y - 73 + 48, r - RA - 150, 9, C.FEU, duree=250)
    # L'estoc.
    xi, yi = X(243), Y - 32; q = r - R2
    if -80 < q < 60: C.filets(a, xi - 8, yi, 78, max(0, q), 4, 9, 26)
    if q >= 0:
        if q >= 66:
            f = max(0, 1 - q / 330); C.lumiere(a, xi, yi, 90, (230, 120, 40), .7 * f, masque=corps); C.lumiere(a, xi, yi, 130, (220, 100, 36), .6 * f, 5, pierre, 7)
        C.anneau(a, xi + 6, yi, q - 66, 46, 240, graine=1, ecrase=1.25, serre=.6); C.etoile(a, xi, yi, q, 27, C.FEU, duree=190)
        C.etincelles(a, xi, yi, q - 30, -.15, 34, 1.25, .5, 760, C.FEU, 8, Y) if q > 30 else None
        C.poussiere(a, X(xs) + 48, Y, q, 1, .9, graine=7); C.poussiere(a, X(156), Y, q, -1, 1.3, 600, 8)
    # Tobie glisse : la poussière naît sous ses pieds tout au long de la trajectoire.
    g = reel(debut(TOBIE, 'glisse'))
    for k in range(6): C.poussiere(a, X(308 + 22 * (1 - (1 - k / 6) ** 2.4)) - 8, Y, r - g - 55 * k, -1, .9 - .08 * k, 480, 20 + k)
    if r >= RP: C.etincelles(a, X(357), Y - 1, r - RP, -1.57, 8, 1.3, .16, 260, C.ACIER, 5, Y); C.poussiere(a, X(357), Y, r - RP, 1, .6, graine=31); C.poussiere(a, X(357), Y, r - RP, -1, .6, graine=32)
    cour.braises(a, r, X(0) * -1, .5)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); im, ph = rendre(True)
    if len(sys.argv) > 2:                                      # contrôle : quelques images côte à côte
        l = [im[min(len(im) - 1, round(int(v) / C.IMAGE))] for v in sys.argv[2:]]; c = Image.new('RGB', (LARGE * 3, 180 * math.ceil(len(l) / 3)))
        for k, i in enumerate(l): c.paste(Image.fromarray(i), (k % 3 * LARGE, k // 3 * 180))
        c.resize((c.width * 2, c.height * 2), 0).save(os.path.join(out, 'controle.png')); print(len(im), 'images', T1, T2, ARME); sys.exit()
    br, phb = rendre(False); C.enregistrer(im, os.path.join(out, 'duel.webp'), 2); C.enregistrer(br, os.path.join(out, 'duel-brut.webp'), 2)
    for nom, l in (('duel-planche', im), ('duel-brut-planche', br)):
        c = Image.new('RGB', (LARGE * 16, 180 * math.ceil(len(l) / 16)))
        for k, i in enumerate(l): c.paste(Image.fromarray(i), (k % 16 * LARGE, k // 16 * 180))
        c.save(os.path.join(out, nom + '.webp'), lossless=True, method=4)
    json.dump({'phases': [q[1:] for q in PHASES], 'regles': ph, 'brut': phb}, open(os.path.join(out, 'duel.json'), 'w'), ensure_ascii=False)
    print(len(im), len(br))
