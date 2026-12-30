"""Bande sonore de « Théo face à la mer » : la mer, la musique, et l'eau qu'il conduit. Mêmes instants que scene_plage.py.
Usage : python3 bruits.py LIBRES SORTIE.wav     LIBRES : dossier des vrais enregistrements CC0 (outils/sons/bibliotheque_libre.py)
Musique : « Leaving Shore » de Lulle Music (CC BY 4.0, crédit obligatoire), prise dans plateforme/sons/musique/seule.js."""
import base64, math, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
F = 44100; B, OUT = sys.argv[1:3]; ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(ICI, '..', '..', 'plateforme', 'sons'); FIN = 74.; N = int(FIN * F); rd = np.random.default_rng(5); mix = np.zeros((N, 2))
def lire(entree, donnees=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', entree, '-ac', '2', '-ar', str(F), '-f', 'f32le', '-'], input=donnees, capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).astype(float)
def jeu(nom, f): return lire('-', base64.b64decode(dict(re.findall(r'"([\w-]+)":\s*"([A-Za-z0-9+/=]{200,})"', open(f'{SITE}/{f}.js').read()))[nom]))
libre = lambda n: lire(f'{B}/{n}.mp3')
filtre = lambda a, f, t: sosfilt(butter(2, f, t, fs=F, output='sos'), a, axis=0)
courbe = lambda *p: np.interp(np.arange(N) / F, *zip(*p))[:, None]
def norme(a, f): n = int(.1 * F); e = np.convolve((a ** 2).mean(1), np.ones(n) / n, 'same'); return a * min(f / math.sqrt(e.max() + 1e-12), 5 * f / (np.abs(a).max() + 1e-9))        # une goutte est brève : on borne aussi sa pointe
def hauteur(a, k): x = np.arange(0, len(a) - 1, k); return np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
def boucle(a, fondu=1.5):
    """Prolonge un enregistrement sur toute la durée, raccords fondus."""
    n = int(fondu * F); a = a[int(.1 * F):-int(.1 * F)]; o = np.zeros((N + len(a), 2)); g = np.linspace(0, 1, n)[:, None] ** .5; i = 0
    while i < N: b = a.copy(); b[:n] *= g if i else 1; b[-n:] *= g[::-1]; o[i:i + len(b)] += b; i += len(b) - n
    return o[:N] / np.sqrt((o[:N] ** 2).mean())
def pose(t, a, f, x=0., fin=.05):
    a = norme(a.copy(), f); n = min(len(a), int(fin * F)); a[-n:] *= np.linspace(1, 0, n)[:, None]; m = min(80, len(a)); a[:m] *= np.linspace(0, 1, m)[:, None]; i = int(t * F); a = a[:max(0, N - i)]; mix[i:i + len(a)] += a * (math.cos((x + 1) * math.pi / 4) * 1.41, math.sin((x + 1) * math.pi / 4) * 1.41)

# la mer : elle respire avec le ressac dessiné (une vague toutes les 6 s), se tait quand tout s'arrête
t = np.arange(N) / F; vague = (.55 + .45 * np.cos(math.tau * (t / 6 - .20)))[:, None]
mer = filtre(boucle(libre('L30')), 7000, 'low') * .030 * vague + filtre(boucle(libre('L28')), 5000, 'low') * .022
mix += mer * courbe((0, 0), (2, 1), (7, 1), (12, .75), (30, .7), (36, .6), (44.4, .6), (46.2, .06), (53.4, .06), (56, .8), (60, 1), (71, 1), (74, 0))
# la musique : la montée porte les poissons et la baleine, puis on passe à la fin douce du morceau pendant le silence
m = jeu('seule', 'musique/seule'); a = m[:int(47.5 * F)]; b = m[int(88.5 * F):int((88.5 + FIN - 51.) * F)]
p = np.zeros((N, 2)); p[:len(a)] += a * np.interp(np.arange(len(a)) / F, (0, .5, 45.2, 47.4), (0, 1, 1, 0))[:, None]; i = int(51. * F); b = b[:N - i]; p[i:i + len(b)] += b * np.interp(np.arange(len(b)) / F, (0, 2.5, FIN - 51 - 4, FIN - 51), (0, 1.35, 1.35, 0))[:, None]; mix += p * .62
# l'eau qu'il conduit : un vrai ruisseau tout près, qui entre avec le premier filet et tourne avec les rubans
r = filtre(filtre(boucle(libre('L13')), 350, 'high'), 6500, 'low'); g = .5 + .5 * np.sin(math.tau * .15 * t); r = r * np.stack([1.15 - .5 * g, .65 + .5 * g], 1)
mix += r * .020 * courbe((0, 0), (10.2, 0), (13, .7), (17, 1), (23.9, 1), (24.1, .22), (29.9, .22), (30.1, 1), (36, 1.5), (44.5, 1.5), (45.6, 0), (74, 0))
goutte, clapot = [jeu(f'goutte-{i}', 'evenements') for i in (1, 2, 3, 4)], [jeu(f'clapot-{i}', 'evenements') for i in (1, 2, 3, 4)]
pose(10.3, clapot[0], .05, .5); pose(16.1, clapot[1], .05, .5)
for i in range(13): pose(30.6 + .33 * i, hauteur(clapot[i % 4], rd.uniform(.95, 1.35)), rd.uniform(.03, .055), rd.uniform(.1, .7))
# la baleine : une grande éclaboussure ralentie, puis l'eau qui ruisselle
ecl = libre('L20')[:int(2.2 * F)]; pose(35.75, hauteur(ecl, .55), .15, .55, 1.2); pose(35.9, filtre(hauteur(ecl, .38), 500, 'low'), .13, .5, 1.5)
# l'arrêt : presque rien, quelques gouttes, et celle de la joue
pose(45.6, hauteur(goutte[0], .7), .05, 0); [pose(q, hauteur(goutte[k], h), f, x) for q, k, h, f, x in ((47.6, 1, 1.1, .022, -.5), (48.7, 2, .95, .018, .6), (50.4, 3, .8, .040, 0), (52.2, 0, 1.2, .016, .4))]
# la pluie douce : chaque goutte dessinée rend la sienne
for q in np.sort(54.9 + 2.6 * rd.beta(2, 2.6, 150)): pose(q, hauteur(goutte[rd.integers(4)], rd.uniform(.8, 1.7)), rd.uniform(.006, .020), rd.uniform(-.8, .5))
for q in np.sort(rd.uniform(55, 57.2, 14)): pose(q, hauteur(clapot[rd.integers(4)], rd.uniform(1, 1.5)), rd.uniform(.012, .028), rd.uniform(-.7, .4))
pose(64.6, hauteur(goutte[1], .85), .045, -.45)                 # la goutte d'Elodie
mo = libre('L32'); e = np.convolve(np.abs(mo).mean(1), np.ones(2000) / 2000, 'same') > .02; d = np.flatnonzero(np.diff(e.astype(int)) > 0); cri = [mo[max(0, i - 1500):i + int(1.2 * F)] for i in d if i + F < len(mo)] or [mo[:F]]
for q, k, f, x in ((2.2, 0, .020, .3), (6.0, 1, .012, .6), (59.0, 1, .012, -.3), (68.4, 0, .013, -.6)): pose(q, filtre(cri[k % len(cri)], 4500, 'low'), f, x, .3)
c = np.abs(mix).max(); print('crêtes', [(k, round(float(np.abs(mix[k * F:(k + 1) * F]).max()), 2)) for k in range(int(FIN)) if np.abs(mix[k * F:(k + 1) * F]).max() > .3]); print('crête', round(c, 3), 'moyenne par 5 s', [round(float(np.sqrt((mix[i:i + 5 * F] ** 2).mean())), 3) for i in range(0, N, 5 * F)])
mix = np.tanh(mix * 1.9 / .9) * .9; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(F), '-ac', '2', '-i', '-', OUT], input=mix.tobytes(), check=True)
