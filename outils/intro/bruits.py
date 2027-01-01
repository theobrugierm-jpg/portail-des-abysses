"""Bande sonore de l'introduction. Mêmes instants que film.py.
Usage : python3 bruits.py LIBRES SORTIE.wav     LIBRES : dossier des vrais enregistrements CC0 (outils/sons/bibliotheque_libre.py)
Musique de Lulle Music (CC BY 4.0, déjà créditée dans le menu) : « Sunrise Over the Ruins », « Leaving Shore », « A Town in the Hills », prises dans plateforme/sons/musique/."""
import base64, math, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
F = 44100; B, OUT = sys.argv[1:3]; ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(ICI, '..', '..', 'plateforme', 'sons'); FIN = 110.; N = int(FIN * F); rd = np.random.default_rng(5); mix = np.zeros((N, 2)); T = np.arange(N) / F
def lire(e, d=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', e, '-ac', '2', '-ar', str(F), '-f', 'f32le', '-'], input=d, capture_output=True, check=True).stdout, '<f4').reshape(-1, 2).astype(float)
def air(nom): return lire('-', base64.b64decode(re.search(r'"' + nom + r'":\s*"([A-Za-z0-9+/=]{200,})"', open(f'{SITE}/musique/{nom}.js').read())[1]))
libre = lambda n: lire(f'{B}/L{n}.mp3'); filtre = lambda a, f, t: sosfilt(butter(2, f, t, fs=F, output='sos'), a, axis=0)
def norme(a): return a / (np.sqrt((a ** 2).mean()) + 1e-9)
def lit(a, pts, f):
    """Ambiance tenue entre le premier et le dernier point : (seconde, force)."""
    i, j = int(pts[0][0] * F), min(N, int(pts[-1][0] * F)); a = norme(a[int(.1 * F):-int(.1 * F)]); n = F; o = np.zeros((j - i + len(a), 2)); g = np.linspace(0, 1, n)[:, None] ** .5; k = 0
    while k < j - i: b = a.copy(); b[:n] *= g if k else 1; b[-n:] *= g[::-1]; o[k:k + len(b)] += b; k += len(b) - n
    mix[i:j] += o[:j - i] * f * np.interp(T[i:j], *zip(*pts))[:, None]
def coup(t, a, f, x=0., duree=None):
    a = a[:int(duree * F)].copy() if duree else a.copy(); a *= f / (np.abs(a).max() + 1e-9); n = min(len(a), int(.06 * F)); a[-n:] *= np.linspace(1, 0, n)[:, None]; i = int(t * F); a = a[:max(0, N - i)]; mix[i:i + len(a)] += a * (math.cos((x + 1) * math.pi / 4) * 1.41, math.sin((x + 1) * math.pi / 4) * 1.41)
def musique(a, t, d0, duree, f, entree, sortie): a = a[int(d0 * F):int((d0 + duree) * F)]; u = np.arange(len(a)) / F; i = int(t * F); a = a[:N - i]; u = u[:len(a)]; mix[i:i + len(a)] += a * f * np.interp(u, (0, entree, duree - sortie, duree), (0, 1, 1, 0))[:, None]
musique(air('ensemble'), .3, 0, 37.5, .62, 1.5, 3.5)           # le continent
musique(air('seule'), 38.5, 0, 39.5, .62, 3., 2.)              # la guerre et l'acte : elle s'arrête sur « La Montagne, jamais »
musique(air('village'), 97.2, 0, 12.8, .50, 2.5, 2.5)          # Combe-aux-Hêtres, comme dans le jeu
lit(filtre(libre(4), 4000, 'low'), ((0, 0), (1, 1), (6, .5), (9.3, 0)), .014)
lit(filtre(libre(30), 6000, 'low'), ((8.7, 0), (9.6, 1), (15.4, 1), (16.6, 0)), .030)
m = libre(32); [coup(t, filtre(m, 4500, 'low'), f, x, 1.4) for t, f, x in ((10.2, .05, .4), (13.6, .035, -.4))]
lit(libre(33), ((15.8, 0), (17, .8), (22, .8), (23.4, 0)), .010); lit(libre(34), ((22.8, 0), (24, 1), (29.2, 1), (30.4, 0)), .012); lit(libre(15), ((22.8, 0), (24, 1), (29.2, 1), (30.4, 0)), .010)
# Ardance : le feu du foyer et le marteau sur l'enclume, aux instants de plans.py (COUP = 1,25 s, frappe à 80 %)
lit(filtre(libre(75), 5000, 'low'), ((29.8, 0), (31, 1), (36.2, 1), (37.4, 0)), .016); en = libre(52)[int(.59 * F):]; [coup(30 + 1.25 * (i + .8), filtre(en, 5500, 'low'), .075 + .012 * (i % 2), -.15, 1.1) for i in range(6)]
# les pas de la troupe : un coup sourd et le gravier, d'abord loin, puis tout près
u = np.arange(int(.22 * F)) / F; tambour = (np.sin(math.tau * (52 * u + 1.4 * (1 - np.exp(-u * 30)))) * np.exp(-u * 17))[:, None] * (1, 1); gr = filtre(libre(70), 2600, 'low')
for i, t in enumerate(np.arange(37.5, 44.4, .5)): k = np.interp(t, (31, 36, 37.5, 42.5, 44.4), (.25, .4, .7, 1, 0)); coup(t, tambour, .16 * k + 1e-4, 0); coup(t, gr[int((.3 + .45 * (i % 9)) * F):], .05 * k + 1e-4, .3 * (-1) ** i, .3)
lit(filtre(libre(75), 6000, 'low'), ((43.8, 0), (45.2, .7), (48, 1), (51, 1), (52.6, 0)), .050); lit(libre(76), ((44, 0), (46, 1), (51, 1), (52.4, 0)), .016)
lit(filtre(libre(6), 2500, 'low'), ((51.6, 0), (53, 1), (63.5, .8), (65.6, 0)), .018); co = libre(37); [coup(t, co, f, x, 1.8) for t, f, x in ((58.2, .05, -.5), (62.8, .06, .5))]
lit(libre(28), ((64.6, 0), (65.8, 1), (70.2, 1), (71.6, 0)), .022)
bo = filtre(libre(71), 900, 'low')
for t, x in ((72.5, -.4), (74.9, 0)): coup(t, tambour, .22, x); coup(t, filtre(libre(62), 700, 'low'), .10, x, .25)
lit(libre(68), ((80, 0), (80.1, 0)), .0); lit(libre(13), ((80.6, 0), (82, .8), (84, .6), (87, 0)), .012); lit(libre(35), ((81.5, 0), (83.2, 1), (86.2, 1), (87.2, 0)), .012)
# Morne : chaque lumière s'éteint dans un souffle, puis plus rien
for i in range(3):
    n = int(.9 * F); s = filtre(rd.normal(size=(n, 2)), 700, 'low') * (np.exp(-np.arange(n) / F * 6) * np.minimum(1, np.arange(n) / 900))[:, None]; coup(88.6 + 1.25 * i, s, .07, (-.5, 0, .5)[i])
lit(filtre(libre(77), 500, 'low'), ((87.2, 0), (88.6, 1), (92, .7), (93.6, 0)), .016)
lit(filtre(libre(4), 4000, 'low'), ((94, 0), (95, 1), (98, .6), (99, 0)), .014); lit(libre(33), ((97.4, 0), (99.5, 1), (108, 1), (110, 0)), .013); ci = libre(36); coup(106.1, ci, .05, .1, 1.6)
print('crête', round(float(np.abs(mix).max()), 2), 'force par 5 s', [round(float(np.sqrt((mix[i * 5 * F:(i + 1) * 5 * F] ** 2).mean())), 3) for i in range(22)])
mix = np.tanh(mix * 1.6 / .9) * .9; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(F), '-ac', '2', '-i', '-', OUT], input=mix.tobytes(), check=True)
