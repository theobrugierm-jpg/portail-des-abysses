"""Bande sonore de « L'entraînement » : chaque bruit est posé à l'instant exact de l'image (mêmes instants que partition.py), à gauche ou à droite selon l'endroit.
Usage : python3 bruits.py BIBLIOTHEQUE SOUFFLES SORTIE   -> bande.wav, une piste par famille (coups, feu, corps, objets, musique, ambiance), sons.json, mesures.txt
BIBLIOTHEQUE : les sons partagés par Théo (Pixabay, jamais dans le dépôt) ; SOUFFLES : swishes-sound-pack d'OpenGameArt (CC0) ; le reste vient de plateforme/sons. Musique : Lulle Music, CC BY 4.0 (crédit obligatoire)."""
import base64, json, math, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import partition as Q, cour_armes as D
F = 44100; B, W, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True); SITE = os.path.join(D.ICI, '..', '..', 'plateforme', 'sons'); rd = np.random.default_rng(12)


# ------------------------------------------------------------------ outils
def _decode(entree, donnees=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', entree, '-ac', '1', '-ar', str(F), '-f', 'f32le', '-'], input=donnees, capture_output=True, check=True).stdout, '<f4').astype(float)
_J = {}
def jeu(nom, fichier='effets'):
    """Un son déjà présent dans le jeu."""
    if fichier not in _J: _J[fichier] = dict(re.findall(r'"([\w-]+)":\s*"([A-Za-z0-9+/=]{200,})"', open(f'{SITE}/{fichier}.js').read()))
    return _decode('-', base64.b64decode(_J[fichier][nom]))
_filtre = lambda a, f, t: sosfilt(butter(2, f, t, fs=F, output='sos'), a)
grave, aigu = (lambda a, f: _filtre(a, f, 'low')), (lambda a, f: _filtre(a, f, 'high'))
def coupe(a, d, f, fin=.06):
    a = a[int(d * F):int(f * F)].copy(); n = min(int(.003 * F), len(a)); a[:n] *= np.linspace(0, 1, n); n = min(int(fin * F), len(a)); a[-n:] *= np.linspace(1, 0, n) ** 2; return a
hauteur = lambda a, k: np.interp(np.arange(0, len(a) - 1, k), np.arange(len(a)), a)
def chute(a, t0, demi): t = np.arange(len(a)) / F; return a * np.where(t < t0, 1, .5 ** ((t - t0) / demi))
def force(a, f):
    """Règle la force ressentie : le meilleur dixième de seconde vaut f."""
    n = min(int(.1 * F), len(a)); return a * f / (np.sqrt(np.convolve(a * a, np.ones(n) / n, 'valid').max()) + 1e-9)
def mixe(*p):
    y = np.zeros(max(int(d * F) + len(a) for a, d, _ in p))
    for a, d, g in p: y[int(d * F):int(d * F) + len(a)] += force(a, 1) * g
    return y
def uni(a, w=.25): n = int(w * F); return a / (np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same')) + 2e-3)
def courbe(n, *p): return np.interp(np.arange(n) / F, *zip(*p))
calé = lambda a, seuil=.25: a[max(0, int(np.argmax(np.abs(a) > seuil * np.abs(a).max())) - int(.002 * F)):]      # le bruit commence sur son attaque


# ------------------------------------------------------------------ les vraies prises
O = B + '/originaux/'
choc, plante = _decode(O + 'freesound_community-sword-35999.mp3'), _decode(O + 'freesound_community-sword-thud-47635.mp3'); degaine = _decode(O + 'koiroylers-draw-sword-357574.mp3'); poing = coupe(_decode(O + 'universfield-fist-fight-192117.mp3'), .09, .75, .2)
f1, f2, f3 = _decode(O + 'dragon-studio-fire-spell-impact-448565.mp3'), _decode(O + 'koiroylers-fireball-impact-351961.mp3'), _decode(O + 'dragon-studio-flame-spell-impact-393919.mp3'); sol = aigu(_decode(O + 'freesound_community-earth-rumble-6953.mp3'), 85); terre = _decode(O + 'dragon-studio-earth-spell-impact-478381.mp3')
choc = calé(choc, .12); choc = coupe(choc, 0, 2.2, .3); glisse, fiche = coupe(plante, 3.55, 4.22, .12), calé(coupe(plante, 4.16, 5.3, .3), .3)
souffles = [_decode(f'{W}/swish-{i}.wav') for i in (3, 4, 6, 7, 8, 9, 1, 5)]
def fer(k, t0, demi, long, corps=0., clair=0.):
    """Un choc de lames : toujours la même prise, jamais la même hauteur ni la même longueur, avec un corps sourd ou un éclat dessous."""
    a = [(chute(hauteur(choc, k), t0, demi)[:int(long * F)], 0, 1.)]
    if corps: a.append((grave(chute(fiche, .05, .06)[:int(.4 * F)], 900), 0, corps))
    if clair: a.append((aigu(chute(hauteur(choc, k * 1.5), .03, .05)[:int(.3 * F)], 2500), 0, clair))
    return mixe(*a)
def feu(duree, haut=140):
    """Un feu qui dure, tissé de morceaux de trois vrais sons de feu : jamais deux fois la même boucle."""
    m = int(duree * F); r = np.zeros(m + F); g = int(.62 * F); w = np.hanning(g) ** .5; s = [uni(coupe(f1, .4, 1.9), .3), uni(coupe(f2, .35, 1.15), .3), uni(coupe(f3, .35, 1.2), .3)]
    for i in range(0, m, g // 3): a = s[rd.choice(3, p=(.5, .25, .25))]; j = rd.integers(0, len(a) - g); r[i:i + g] += a[j:j + g] * w
    r = aigu(r[:m], haut); return r / np.sqrt((r * r).mean())


# ------------------------------------------------------------------ la table de mixage
DUREE = len(Q.TABLE) * Q.C.IMAGE / 1000; N = int((DUREE + .5) * F); PISTES = {k: np.zeros((N, 2)) for k in ('coups', 'feu', 'corps', 'objets', 'musique', 'ambiance')}; JOURNAL = []
import entrainement as X
def pose(piste, t, a, f, x=None, nom=None, brut=False, avance=0.):
    """t : instant de l'action (ms) ; f : force ; x : endroit dans le monde ; brut : a est déjà à sa force."""
    s = Q.reel(t) / 1000 - avance; a = a if brut else force(a, f); i = int(s * F); a = a[:max(0, N - i)]; g = 0.
    if x is not None: g = max(-1, min(1, (x - X.CAM[min(len(X.CAM) - 1, int(np.searchsorted(Q._T, t)))] - 200) / 200)) * .55
    if i < 0: a = a[-i:]; i = 0
    PISTES[piste][i:i + len(a)] += np.stack([a * math.cos((g + 1) * math.pi / 4) * 1.414, a * math.sin((g + 1) * math.pi / 4) * 1.414], 1)
    if nom: JOURNAL.append(dict(s=round(s, 2), nom=nom, piste=piste))
pas = [jeu(f'pas-{i}') for i in (1, 2, 3, 4)]; _n = [0]
def marche(t0, t1, d, x0, x1, f=.045, k=1.):
    t = t0
    while t < t1: _n[0] += 1; pose('corps', t, hauteur(pas[_n[0] * 3 % 4], k * rd.uniform(.92, 1.08)), f * rd.uniform(.8, 1.15), x0 + (x1 - x0) * (t - t0) / (t1 - t0)); t += d
def souffle(t, i, f, x, k=1., nom=None): a = hauteur(souffles[i], k); pose('coups', t, a, f, x, nom, avance=np.argmax(np.abs(np.convolve(a * a, np.ones(400), 'same'))) / F)
etoffe = [jeu('tissu'), jeu('tissu-2'), jeu('cuir')]
def tissu(t, i, f, x, k=1.): pose('corps', t, hauteur(etoffe[i], k), f, x)


# 1. le livre
pose('objets', Q.PAGE + 40, jeu('page'), .11, Q.XB, 'La page tournée'); pose('objets', Q.FERME, jeu('cahier-ferme'), .13, Q.XB, 'Le livre refermé'); pose('objets', Q.DEPOSE + 260, hauteur(jeu('pose'), 1.1), .05, Q.XB + 14); tissu(Q.LEVE - 80, 1, .05, Q.XB)
pose('objets', Q.LEVE + 60, coupe(grave(degaine, 8000), 0, .9, .3), .075, Q.XB, 'L\'épée prise contre le banc'); marche(Q.MARCHE + 60, Q.SALUT - 60, 330, Q.XB - 12, Q.XG); tissu(3150, 2, .02, Q.XS)
tissu(Q.SALUT + 40, 1, .035, Q.XS); tissu(Q.SALUT + 220, 0, .035, Q.XG, 1.1); souffle(Q.GARDE - 180, 0, .035, Q.XS, .8); souffle(Q.GARDE, 1, .035, Q.XG, .9)
# 2. la première attaque
tissu(Q.ELAN1, 2, .04, Q.XG); marche(Q.COURSE1 + 20, Q.T1 - 170, 175, Q.XG, Q.XT1 + 34, .042, 1.1); souffle(Q.T1 - 60, 3, .055, Q.XT1, .85, 'Premier souffle de lame')
pose('coups', Q.T1, fer(1.06, .12, .16, 1.2, .5), .20, Q.CHOCS[0][2][0], 'Première parade'); pose('coups', Q.T1 + 150, hauteur(glisse, 1.1), .05, Q.CHOCS[0][2][0]); pose('coups', Q.REPOUSSE, fer(.92, .05, .07, .5), .10, Q.CHOCS[0][2][0], 'Samson le repousse')
pose('corps', Q.REPOUSSE + 240, hauteur(jeu('pas-lourd'), 1.1), .06, Q.XT1 + 55); tissu(Q.REPOUSSE + 60, 0, .05, Q.XT1 + 30)
# 3. la salve : cinq chocs, cinq couleurs
marche(Q.ELAN2 + 270, Q.CA - 100, 170, Q.XG, Q.XA, .042, 1.1)
for t, i, k, x in ((Q.CA, 0, 1., Q.XA), (Q.CB, 5, .9, Q.XBB), (Q.CC, 2, 1.1, Q.XC), (Q.CD, 4, .7, Q.XSD), (Q.CE, 1, .95, Q.XE)): souffle(t - 55, i, .045 if t != Q.CD else .065, x, k)
for t, a, f, c, n in ((Q.CA, fer(1.16, .05, .06, .45), .16, 1, 'Salve 1, haut et vif'), (Q.CB, fer(.90, .06, .07, .5, .5), .17, 2, 'Salve 2, bas'), (Q.CC, fer(1.27, .05, .05, .4, 0, .4), .15, 3, 'Salve 3, croisé'), (Q.CD, fer(.80, .10, .11, .8, .9), .22, 4, 'Salve 4, la riposte de Samson'), (Q.CE, fer(1.02, .05, .06, .45, .4), .18, 5, 'Salve 5, lames bloquées')): pose('coups', t, a, f, Q.CHOCS[c][2][0], n)
for d, k, f in ((60, .92, .07), (330, 1.06, .055), (590, .84, .08)): pose('coups', Q.CE + d, hauteur(glisse, k), f, Q.XE - 30, 'Le fer qui grince dans le blocage' if d == 60 else None)
pose('coups', Q.ROMPT - 30, fer(1.12, .06, .08, .6, .5), .17, Q.XE - 30, 'Samson rompt'); tissu(Q.ROMPT + 60, 1, .05, Q.XE + 20); pose('corps', Q.ROMPT + 210, jeu('pas-lourd'), .065, Q.XR); marche(Q.CC + 110, Q.CD - 60, 110, Q.XC, Q.XD, .035)
# 4. la feinte : le feu de Tobie
def flamme(t0, pts, x, f, haut=140, nom=None): d = pts[-1][0]; a = feu(d, haut) * courbe(int(d * F), *pts); pose('feu', t0, a * f, 0, x, nom, brut=True)
s = lambda a, b: (Q.reel(b) - Q.reel(a)) / 1000
al = force(coupe(f3, .24, 1.3, .5), .12); pose('feu', Q.ALLUME, al, .12, Q.XR, 'La lame de Tobie s\'embrase'); a0 = s(Q.ALLUME, Q.FAUCHE); a1 = s(Q.ALLUME, Q.MOT6 + 700); flamme(Q.ALLUME, [(0, 0), (.15, .8), (.6, .5), (a0 - .3, .55), (a0, 1.5), (a0 + .5, .6), (a1 - .5, .35), (a1, 0)], Q.XR - 30, .032)
marche(Q.COURSE3 + 20, Q.FEINTE, 165, Q.XR, Q.XF3 + 62, .045, 1.1); tissu(Q.PLONGE, 0, .06, Q.XF3 + 40); pose('corps', Q.PLONGE + 90, hauteur(jeu('gouttes'), .9), .07, 372, 'L\'eau de la flaque'); pose('corps', Q.PLONGE + 210, hauteur(jeu('seau'), 1.15), .06, 340)
souffle(Q.FEINTE + 60, 3, .07, Q.XF3 + 40, .9); souffle(Q.FAUCHE - 10, 5, .17, Q.XF3 - 20, .72, 'La lame passe devant le visage'); pose('feu', Q.FAUCHE - 20, coupe(calé(f2, .4), 0, .7, .4), .13, Q.XF3 - 20); pose('coups', Q.FAUCHE + 20, aigu(hauteur(jeu('couteau'), 1.25), 1800), .035, Q.XSE, 'Touché : presque rien')
marche(Q.FAUCHE + 520, Q.FAUCHE + 830, 160, Q.XSE, Q.XSF0, .045, .9); pose('corps', Q.RECUL3 + 290, jeu('pas-lourd'), .055, Q.XTF); tissu(Q.TOUCHE + 330, 2, .035, Q.XSF0)
# 5. l'estoc
souffle(Q.GRAVE + 60, 1, .04, Q.XSF0, .75); pose('feu', Q.EVEIL, mixe((coupe(f1, .25, 1.9, .6), 0, 1.), (grave(coupe(f3, .24, 1.3, .5), 900), 0, .8)), .13, Q.XSF0, 'Aubefendue s\'embrase')
n = s(Q.EVEIL, Q.SILENCE); flamme(Q.EVEIL, [(0, 0), (.2, 1), (.8, .7), (n * .55, .9), (n - .1, 2.1), (n, 0)], Q.XSF0, .032, 90, 'Le feu monte, puis se tait'); m = int(n * F); g = uni(grave(sol[int(5 * F):int(5 * F) + m], 700)); pose('feu', Q.EVEIL, g / np.sqrt((g * g).mean()) * courbe(m, (0, 0), (.6, .3), (n - .1, 1), (n, 0)) * .035, 0, Q.XSF0, brut=True)
flamme(Q.EVEIL + 600, [(0, 0), (.3, .6), (s(Q.EVEIL + 600, Q.SILENCE) - .05, .8), (s(Q.EVEIL + 600, Q.SILENCE), 0)], Q.XTF, .018)
souffle(Q.YEUX + 90, 7, .05, None, .6); souffle(Q.YEUX + Q.DYEUX - 60, 6, .045, None, .6)
souffle(Q.RUE + 45, 5, .10, Q.XSF, .6, 'Après une demi-seconde de silence, l\'élan')
grand = mixe((chute(hauteur(choc, .74), .24, .26), 0, 1.), (aigu(chute(hauteur(choc, 1.3), .05, .08)[:int(.5 * F)], 1800), 0, .55), (chute(fiche, .1, .16), 0, .9), (aigu(chute(calé(terre, .5), .10, .20)[:int(1.2 * F)], 45), 0, .75)); pose('coups', Q.CHOC, grand, .34, Q.CHOCS[-1][2][0], 'L\'estoc')
pose('feu', Q.CHOC + .05, chute(calé(f1, .5), .3, .22), .20, Q.CHOCS[-1][2][0] + 60, 'La vague de feu'); flamme(Q.CHOC + 200, [(0, 0), (.15, 1.5), (.7, .6), (2.0, .3), (3.4, 0)], 440, .026)
gv = coupe(uni(jeu('vent', 'vent'), .4), 6, 7.4, .9); pose('ambiance', Q.CHOC + 120, gv * courbe(len(gv), (0, 0), (.12, 1), (1.4, 0)), .07, 470, 'Le souffle éteint le brasier')
u0, u1 = Q.CHOC + 160, Q.PLANTE - 90
for i in range(5): t = u0 + (u1 - u0) * i / 4; souffle(t, (0, 2, 1, 6, 3)[i], (.075, .05, .035, .05, .08)[i], 400 + 35 * i, 1.15 - .05 * i, 'L\'épée tourne en l\'air' if i == 1 else None)
pose('coups', Q.PLANTE, mixe((fiche, 0, 1.), (chute(hauteur(choc, 1.4), .03, .22)[:int(.9 * F)], .01, .35)), .17, 543, 'Elle se plante')
pose('corps', Q.CHOC + 60, chute(poing, .1, .1), .13, Q.XTF); pose('corps', Q.CHOC + 520, mixe((jeu('corps'), 0, 1.), (hauteur(jeu('tissu'), .8), .03, .5)), .10, Q.XVOL, 'Tobie retombe et glisse'); pose('corps', Q.GENOU, jeu('pas-lourd'), .05, Q.XVOL)
# 6. la main tendue
pose('coups', Q.CHOC + 1720, hauteur(glisse, .8), .03, Q.XSF); marche(Q.VA + 60, Q.MAIN, 380, Q.XSF, Q.XSM, .042, .85); tissu(Q.MAIN + 60, 2, .035, Q.XSM); pose('corps', Q.SAISIT + 240, hauteur(jeu('cuir'), .8), .06, Q.XVOL - 25, 'La main saisie'); tissu(Q.HISSE + 60, 0, .055, Q.XVOL); marche(Q.HISSE + 330, Q.DEBOUT + 400, 260, Q.XVOL, Q.XVOL, .035)
pose('feu', Q.MOT7 + 250, coupe(f3, .2, 1.3, .6), .045, 438, 'Le brasier repart'); tissu(Q.MOT7 + 1500, 1, .025, Q.XVOL)

# ------------------------------------------------------------------ ambiance : deux braseros qui crépitent, à peine, et la musique, rare
a = np.resize(jeu('feu', 'feu'), N); k = np.arange(N) / F; coupé = np.interp(k, [Q.reel(v) / 1000 for v in (Q.SILENCE - 50, Q.SILENCE + 60, Q.CHOC, Q.CHOC + 1200)], [1, 0, 0, 1]); entre_ = np.interp(k, [0, 1.2, DUREE - 1.2, DUREE], [0, 1, 1, 0]); PISTES['ambiance'] += (a / np.sqrt((a * a).mean()) * .010 * coupé * entre_)[:, None]
def air(nom, t0, t1, debut, f, monte, tombe):
    i, j = int(Q.reel(t0) / 1000 * F), min(N, int(Q.reel(t1) / 1000 * F)); a = jeu(nom, 'musique/' + nom)[int(debut * F):][:j - i]; n = len(a); PISTES['musique'][i:i + n] += (a * f / np.sqrt((a * a).mean()) * np.interp(np.arange(n) / F, [0, monte, n / F - tombe, n / F], [0, 1, 1, 0]))[:, None]; JOURNAL.append(dict(s=round(i / F, 2), nom='Musique : ' + dict(combat='Battle!').get(nom, 'Campfire Stories'), piste='musique'))
air('combat', Q.MOT5 + 100, Q.SILENCE + 60, .4, .050, .8, .16); air('feu-de-camp', Q.VA + 500, Q.FIN - 60, 0, .036, 2.2, 1.6)
# la musique et l'ambiance s'effacent autour des coups qui comptent
creux = np.ones(N)
for t, av, ap, g in ((Q.ALLUME, .1, .5, .7), (Q.FAUCHE, .2, .5, .5), (Q.EVEIL, .15, .7, .6)): s0 = Q.reel(t) / 1000; creux = np.minimum(creux, np.interp(k, [s0 - av - .1, s0 - av, s0 + .15, s0 + ap], [1, g, g, 1]))
PISTES['musique'] *= creux[:, None]

# ------------------------------------------------------------------ la cour : trois premiers rebonds sur les murs, puis une courte traîne
n = int(.55 * F); ir = np.zeros((n, 2))
for d, g, p in ((.031, .5, .3), (.052, .42, .7), (.083, .3, .4), (.121, .2, .6)): ir[int(d * F)] += (g * (1 - p), g * p)
q = np.arange(n) / F; ir += (rd.standard_normal((n, 2)) * (.022 * .5 ** (q / .085) * (q > .03))[:, None]); mouille = lambda a: np.stack([grave(fftconvolve(a[:, c], ir[:, c])[:N], 3800) for c in (0, 1)], 1)
for p, g in (('coups', .55), ('feu', .25), ('corps', .35), ('objets', .3)): PISTES[p] += mouille(PISTES[p]) * g
sil = np.interp(k, [Q.reel(Q.SILENCE) / 1000 + v for v in (.10, .22)] + [Q.reel(Q.RUE) / 1000 - .06, Q.reel(Q.RUE) / 1000 - .03], [1, .12, .12, 1])      # le silence avant l'estoc, même pour l'écho
tout = sum(PISTES.values()) * sil[:, None]; tout = np.tanh(tout / .92) * .92; tout *= min(1, .89 / np.abs(tout).max())
def ecrire(nom, a, *o): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(F), '-ac', '2', '-i', '-', *o, f'{OUT}/{nom}'], input=a.astype('<f4').tobytes(), check=True)
if __name__ == '__main__':
    ecrire('bande.wav', tout[:int(DUREE * F)])
    for p, a in PISTES.items(): ecrire(f'piste-{p}.mp3', np.clip(a * sil[:, None], -.98, .98)[:int(DUREE * F)], '-b:a', '128k')
    J = sorted(JOURNAL, key=lambda e: e['s']); [e.update(n=i + 1) for i, e in enumerate(J)]; json.dump(J, open(f'{OUT}/sons.json', 'w'), ensure_ascii=False, indent=0)
    db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-6); r = lambda t: Q.reel(t) / 1000; print('crête %.2f, durée %.1f s' % (np.abs(tout).max(), DUREE))
    for nom, a, b in (('livre', r(2500), r(4000)), ('page', r(Q.PAGE), r(Q.PAGE) + .5), ('parade', r(Q.T1), r(Q.T1) + .3), ('salve', r(Q.CA), r(Q.CE) + .2), ('musique seule', r(Q.MOT5 + 1300), r(Q.CONCENTRE)), ('feinte', r(Q.FAUCHE), r(Q.FAUCHE) + .3), ('feu avant silence', r(Q.SILENCE) - .4, r(Q.SILENCE)), ('silence', r(Q.SILENCE) + .25, r(Q.RUE) - .08), ('estoc', r(Q.CHOC), r(Q.CHOC) + .3), ('apres', r(Q.CHOC) + 2, r(Q.CHOC) + 2.6), ('main', r(Q.MOT7), r(Q.MOT7) + 1)): print('%-18s %5.1f dB' % (nom, db(tout[int(a * F):int(b * F)])))
    m = tout.mean(1)                                           # le bruit tombe-t-il sur l'image ?
    for t, *_ in Q.CHOCS: i = int(r(t) * F); w = np.abs(m[i - int(.06 * F):i + int(.08 * F)]); v = int(.004 * F); e = np.sqrt(np.convolve(w * w, np.ones(v) / v, 'same')); j = np.argmax(e[v * 2:] - e[:-v * 2]) + v; print('choc %.3f s, attaque à %+.0f ms' % (r(t), (j / F - .06) * 1000))
