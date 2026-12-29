"""Bruits du duel tirés des vrais sons partagés par Théo (retour du 28/12/2026 : entendre la magie se charger, impact plus court).
Usage : python3 -I bruits.py BIBLIOTHEQUE SORTIE"""
import subprocess, sys
import numpy as np
F = 44100; B, S = sys.argv[1:3]
def lire(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(F), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float)
def ecrire(nom, a, crete):
    a = a / np.abs(a).max() * crete; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(F), '-ac', '1', '-i', '-', '-b:a', '112k', f'{S}/{nom}.mp3'], input=a.astype('<f4').tobytes(), check=True); print(nom, round(len(a) / F, 2), 's')
def niveau(a, w=.06):
    """Efface les variations de volume du son d'origine, pour lui redonner la courbe voulue."""
    n = int(w * F); return a / (np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same')) + 2e-3)
def grave(a, fc):
    X = np.fft.rfft(a); f = np.fft.rfftfreq(len(a), 1 / F); return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(a))
O = B + '/originaux/'
t1, t2, sol = lire(O + 'dragon-studio-earth-spell-impact-478381.mp3'), lire(O + 'dragon-studio-elemental-spell-impact-earth-478382.mp3'), lire(O + 'freesound_community-earth-rumble-6953.mp3')
sol = sol - grave(sol, 85)                                     # le grondement est surtout sous 40 Hz, inaudible sur un ordinateur : on garde ce qui s'entend
f1, f2, f3 = lire(O + 'dragon-studio-fire-spell-impact-448565.mp3'), lire(O + 'koiroylers-fireball-impact-351961.mp3'), lire(O + 'dragon-studio-flame-spell-impact-393919.mp3')
n = int(1.24 * F); t = np.arange(n) / n; coupe = lambda a, d: a[int(d * F):int(d * F) + n]
# la charge : la montée du sort de terre, posée sur le grondement du sol ; elle enfle, puis se coupe net avant le coup
monte = .22 + .78 * t ** 1.8; fin = np.clip((1 - t) / .06, 0, 1); bat = 1 + .28 * np.sin(2 * np.pi * (4 * t + 5 * t * t) * 1.24)      # pulsation qui s'accélère
c = grave(niveau(coupe(t2, 1.38)), 2600) + 1.1 * grave(niveau(coupe(sol, 3.)), 700); ecrire('charge', c * monte * bat * fin * np.clip(t / .08, 0, 1), .62)
def court(a, debut, duree, chute):
    m = int(duree * F); a = a[int(debut * F):int(debut * F) + m].copy(); u = np.arange(len(a)) / F; return a * np.exp(-np.maximum(0, u - .06) / chute) * np.clip((duree - u) / .1, 0, 1) * np.clip(u / .004, 0, 1)
ecrire('terre', grave(court(t1, 2.62, .75, .17), 3200), .7); ecrire('d6', court(lire(B + '/prepares/duel-6.mp3'), 0, .95, .22), .65)


# ---------- les deux auras face à face : le feu de Tobie prend le pas sur la terre d'Elodie (Théo, 28/12/2026) ----------
rd = np.random.default_rng(5); rms = lambda a: a / np.sqrt((a * a).mean()); aigu = lambda a, fc: a - grave(a, fc)
def flammes(duree):
    """Un feu qui dure, tissé de morceaux pris au cœur de ses trois sons de feu : jamais deux fois la même boucle."""
    m = int(duree * F); r = np.zeros(m + F); g = int(.62 * F); w = np.hanning(g) ** .5; src = [niveau(f1[int(.4 * F):int(1.9 * F)], .3), niveau(f2[int(.35 * F):int(1.15 * F)], .3), niveau(f3[int(.35 * F):int(1.2 * F)], .3)]
    for i in range(0, m, g // 3): a = src[rd.choice(3, p=(.5, .25, .25))]; j = rd.integers(0, len(a) - g); r[i:i + g] += a[j:j + g] * w
    return rms(aigu(r[:m], 140))
def courbe(m, *pts): return np.interp(np.arange(m) / F, *zip(*pts))
D_ = 4.7; m = int(D_ * F)                                     # instants comptés depuis l'allumage du feu : terre à 1,1 s, cri de Clem à 3,8 s
feu = flammes(D_) * courbe(m, (0, 0), (.12, .16), (1.1, .30), (2.2, .62), (3.6, 1.1), (3.95, 1.05), (4.35, .25), (4.7, 0)); al = f3[int(.24 * F):int(1.5 * F)]; feu[:len(al)] += al / np.abs(al).max() * .55 * np.clip((len(al) - np.arange(len(al))) / F / .8, 0, 1)
gr = rms(grave(sol[int(5 * F):int(5 * F) + m], 750)); mo = np.zeros(m); q = niveau(t2[int(1.2 * F):int(4.4 * F)], .2); k = int(1.1 * F); mo[k:k + len(q)] = rms(grave(q, 1700))[:m - k]
terre = (gr + .55 * mo) * courbe(m, (0, 0), (1.05, 0), (1.45, .44), (2.0, .44), (3.0, .38), (3.6, .36), (3.95, .32), (4.6, 0))
for t_ in (.6, 1.4, 1.9, 2.6, 3.4): i, j = int(t_ * F), int((t_ + .2) * F); print('%.1f s : feu %.0f dB, terre %.0f dB' % (t_, *(20 * np.log10(np.sqrt((x[i:j] ** 2).mean()) + 1e-4) for x in (feu, terre))))
ecrire('auras', np.tanh((feu + terre) * .55), .75)
D_ = 6.; m = int(D_ * F); ecrire('lame', flammes(D_) * courbe(m, (0, 0), (.1, .8), (.5, .45), (3.2, .5), (5.2, .6), (5.5, .3), (6, 0)), .5)
