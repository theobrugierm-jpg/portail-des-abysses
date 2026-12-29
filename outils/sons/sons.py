"""Sons de l'aventure d'Elodie (demande de Théo, 28/12/2026), écrits dans plateforme/sons/ : du MP3 rangé dans des fichiers .js, pour que le site marche aussi en double-cliquant index.html.
une ambiance par fichier (feu.js, vent.js…) : boucles fabriquées ici par calcul, aucun droit à demander.
effets.js : petits sons du pack « RPG Audio » de Kenney (CC0, kenney.nl), et ceux qui y manquent, fabriqués ici.
Usage : python3 outils/sons/sons.py DOSSIER_AUDIO_KENNEY     (demande numpy, scipy et ffmpeg)
Pour tout écouter, un par un : ouvrir plateforme/sons/ecoute.html."""
import base64, json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt

F = 44100
ICI = os.path.dirname(os.path.abspath(__file__)); SORTIE = os.path.join(ICI, '..', '..', 'plateforme', 'sons')
rd = np.random.default_rng(28)


# ---------- briques ----------
def bruit(n, bas, haut, pente=0.):
    """Bruit filtré entre deux fréquences ; construit sur un cercle, donc sans raccord audible quand il tourne en boucle."""
    f = np.fft.rfftfreq(n, 1 / F); g = np.where(f > 0, np.maximum(f, 1.) ** pente, 0)
    g = g / (1 + (bas / np.maximum(f, 1e-6)) ** 6) / (1 + (f / haut) ** 6)
    s = np.fft.irfft(g * np.exp(2j * np.pi * rd.random(len(f))), n); return s / s.std()
def houle(n, tours, creux):
    """Va-et-vient lent entre « creux » et 1, qui reprend à l'identique au bout de la boucle."""
    t = np.arange(n) / n * 2 * np.pi; s = sum(np.sin(k * t + rd.uniform(0, 6.28)) / (i + 1) ** .5 for i, k in enumerate(tours))
    s = (s - s.min()) / (s.max() - s.min()); return creux + (1 - creux) * s
def temps(d): return np.arange(int(d * F)) / F
def poser(a, s, debut, gauche=.5):
    """Ajoute un petit son dans une boucle stéréo ; ce qui dépasse la fin revient au début."""
    i = (int(debut * F) + np.arange(len(s))) % len(a); a[i, 0] += s * np.cos(gauche * np.pi / 2); a[i, 1] += s * np.sin(gauche * np.pi / 2)
def passe(s, bas=None, haut=None):
    if bas: s = sosfilt(butter(2, bas, 'high', fs=F, output='sos'), s)
    return sosfilt(butter(2, haut, 'low', fs=F, output='sos'), s) if haut else s
def grain(d, bas, haut, monte=.002, chute=6.):
    """Bouffée de bruit : monte vite, retombe."""
    t = temps(d); return bruit(len(t), bas, haut) * np.minimum(1, t / monte) * np.exp(-t / d * chute)
def salle(a, duree=1.2, part=.25):
    """Un peu d'écho de sous-bois, lui aussi en boucle."""
    n = len(a); t = np.arange(n) / F; sortie = a.copy()
    for c in (0, 1):
        r = rd.standard_normal(n) * np.exp(-t / duree * 6.9); r[:int(.02 * F)] = 0; r /= np.sqrt((r ** 2).sum())
        sortie[:, c] += part * np.fft.irfft(np.fft.rfft(a[:, c]) * np.fft.rfft(r), n)
    return sortie
def melange(*l):
    n = max(map(len, l)); return sum(np.pad(x, (0, n - len(x))) for x in l)


# ---------- ambiances (boucles stéréo) ----------
def feu(d=26):
    # le souffle continu derrière les crépitements gênait Théo (28/12/2026) : cinq fois plus faible
    n = d * F; a = np.stack([.011 * bruit(n, 60, 260, -.3) * houle(n, (2, 5, 9, 17), .5) + .0024 * bruit(n, 500, 2600, -.4) * houle(n, (3, 7, 13, 29), .3) for _ in (0, 1)], 1)
    for _ in range(d * 7):                                   # crépitements : beaucoup de petits, quelques gros
        g = rd.pareto(2.2) * .05; s = grain(rd.uniform(.004, .03), rd.uniform(900, 2500), rd.uniform(4000, 9000), .0004) * min(g, .5); poser(a, s, rd.uniform(0, d), rd.uniform(.3, .7))
    for _ in range(d // 4): poser(a, grain(.05, 250, 1500, .001) * .22, rd.uniform(0, d), rd.uniform(.35, .65))
    return a
def vent(d=30):
    n = d * F; g = houle(n, (1, 2, 5), .25)
    return np.stack([.13 * (bruit(n, 90, 420, -.6) * g + .35 * bruit(n, 380, 760, -.2) * houle(n, (2, 3, 7), 0) ** 2 * g) for _ in (0, 1)], 1)
def feuilles(d=28):
    n = d * F; g = houle(n, (1, 3, 4), .12) ** 1.4
    return np.stack([.075 * bruit(n, 1500, 6500, -.5) * g * (1 + .35 * bruit(n, 4, 14)).clip(.2, 2.) + .05 * bruit(n, 120, 500, -.5) * g for _ in (0, 1)], 1)
def eau(d=24):
    n = d * F; a = np.stack([.05 * bruit(n, 350, 2600, -.5) * houle(n, (3, 8, 15), .75) + .012 * bruit(n, 2500, 7000, -.2) for _ in (0, 1)], 1)
    for _ in range(d * 34):                                  # chaque bulle : une note brève qui monte un peu
        t = temps(rd.uniform(.02, .09)); f = np.exp(rd.uniform(np.log(380), np.log(2100))); s = np.sin(2 * np.pi * (f * t + f * rd.uniform(1, 4) * t * t)) * np.exp(-t * rd.uniform(45, 110)) * np.minimum(1, t / .002)
        poser(a, s * rd.uniform(.01, .07), rd.uniform(0, d), rd.uniform(.15, .85))
    return a
def note(f0, f1, d, courbe=0., trille=0., vite=0.):
    t = temps(d); u = t / d; f = f0 + (f1 - f0) * u + courbe * np.sin(np.pi * u) + trille * np.sin(2 * np.pi * vite * t)
    ph = 2 * np.pi * np.cumsum(f) / F; return (np.sin(ph) + .12 * np.sin(2 * ph)) * np.sin(np.pi * u) ** .7
def chants(k):
    """Quatre oiseaux : mésange (deux notes), pinson (descente et roulade), merle (phrase flûtée), petit cri."""
    v = lambda x: x * rd.uniform(.97, 1.03); s = []
    if k == 0:
        for i in range(rd.integers(3, 6)): s += [note(v(5200), v(5100), .11), np.zeros(int(.03 * F)), note(v(4050), v(3950), .15), np.zeros(int(.06 * F))]
    elif k == 1:
        f = v(5600)
        for i in range(11): s += [note(f, f * .82, .055 + .004 * i, 300), np.zeros(int(.022 * F))]; f *= .955
        s.append(note(3300, 4700, .16, 500, 260, 45))
    elif k == 2:
        for i in range(rd.integers(4, 7)): f = rd.choice([1900, 2150, 2400, 2700, 3000]); s += [note(v(f), v(f * rd.uniform(.85, 1.2)), rd.uniform(.12, .3), rd.uniform(-200, 250), 50, 22), np.zeros(int(rd.uniform(.03, .1) * F))]
    else:
        for i in range(rd.integers(2, 5)): s += [note(v(6400), v(5300), .06), np.zeros(int(rd.uniform(.1, .2) * F))]
    return np.concatenate(s)
def oiseaux(d=38):
    a = np.zeros((d * F, 2)); lieux = {0: .2, 1: .72, 2: .45, 3: .88}; t = .6
    while t < d - 2:
        k = int(rd.choice(4, p=(.28, .2, .27, .25))); s = chants(k); poser(a, s * rd.uniform(.03, .1) * (.8 if k == 3 else 1), t, lieux[k] + rd.uniform(-.06, .06)); t += rd.uniform(1.1, 3.6)
    return salle(a, 1.5, .5)
def grillons(d=24):
    a = np.zeros((d * F, 2)); t = np.arange(d * F) / F
    for f, rythme, cote, fort in ((4350, 24 * 1.5 / d * 1.0, .3, .035), (4720, 24 * 2 / d, .75, .022), (3980, 24 * 1.25 / d, .55, .014)):
        rythme = round(rythme * d) / d; u = (t * rythme + cote) % 1; pulse = np.clip(np.sin(2 * np.pi * 5 * u / .42), 0, 1) ** .6 * (u < .42)          # cinq petits coups, puis un silence
        s = np.sin(2 * np.pi * round(f * d) / d * t) * pulse * houle(len(t), (1, 2, 3), .45) * fort; a[:, 0] += s * np.cos(cote * np.pi / 2); a[:, 1] += s * np.sin(cote * np.pi / 2)
    return a + .25 * vent(d)
def faille(d=24):
    """Un son très grave qui bat lentement, et un souffle dessous : ce qui vient de la faille."""
    n = d * F; t = np.arange(n) / F; a = np.zeros((n, 2))
    for k, (f, v) in enumerate(((49, 1), (49.5, .9), (73.6, .5), (98.3, .3), (116.4, .22), (155.6, .1))):
        f = round(f * d) / d; g = houle(n, (1 + k % 3, 3, 5), .35)
        for c in (0, 1): a[:, c] += .09 * v * g * np.sin(2 * np.pi * f * t + k + c * .8)
    for c in (0, 1): a[:, c] += .035 * bruit(n, 160, 520, -.4) * houle(n, (2, 3, 7), .1) ** 2
    return a


# ---------- effets fabriqués ----------
def pas_herbe(k): t = rd.uniform(.9, 1.1); return melange(.5 * grain(.11 * t, 70, 260, .006, 5), .22 * np.concatenate([np.zeros(int(.015 * F)), grain(.13 * t, 1300, 5200, .012, 4)]))
def pas_lourd(): return melange(1. * grain(.3, 35, 130, .008, 5), .22 * grain(.2, 700, 2600, .01, 4))
def choc_terre(): t = temps(1.1); return melange(.9 * np.sin(2 * np.pi * (38 * t + 9 * (1 - np.exp(-9 * t)))) * np.exp(-4.5 * t), .55 * grain(.7, 45, 300, .003, 5), .12 * grain(.9, 800, 3000, .02, 4))
def craquement():
    """La terre se fend : un grondement, puis des cassures de plus en plus serrées."""
    n = int(2.2 * F); a = .45 * bruit(n, 30, 150, -.4) * np.interp(np.arange(n) / n, (0, .1, .5, 1), (0, 1, .7, 0)); a = np.stack([a, a], 1)
    for _ in range(46): poser(a, grain(rd.uniform(.02, .08), 200, rd.uniform(900, 3500), .0008) * rd.uniform(.1, .5), 1.8 * rd.random() ** 1.4, .5)
    return a.mean(1) * 1.3
def branche(): return melange(.9 * grain(.05, 500, 4500, .0005, 7), np.concatenate([np.zeros(int(.035 * F)), .6 * grain(.09, 250, 2600, .0005, 7)]))
def feuillage(): t = temps(.8); return .3 * bruit(len(t), 1200, 6500, -.4) * np.sin(np.pi * t / .8) ** 2 * (1 + .6 * bruit(len(t), 8, 30)).clip(.1, 2.5)
def fleche(): t = temps(.34); corde = np.sin(2 * np.pi * (165 * t - 60 * t * t)) * np.exp(-26 * t) * .8; return melange(corde, .35 * grain(.03, 900, 5000, .0005), .22 * bruit(len(t), 1600, 5200) * np.exp(-((t - .1) / .06) ** 2))
def fleche_touche(): return melange(.9 * grain(.09, 120, 900, .0006, 7), .25 * grain(.04, 1800, 6000, .0005))
def corde(): t = temps(.55); return passe(np.sin(2 * np.pi * 9 * t + 14 * t * t) > .93, 300, 1800) * .7 * np.sin(np.pi * t / .55)
def siffle(): t = temps(.28); return .5 * bruit(len(t), 500, 2600, -.3) * np.exp(-((t - .13) / .055) ** 2)
def gorge(d, f, ouvre, rauque=.5, bat=26):
    """Voix de bête : des coups de gorge irréguliers à travers deux résonances."""
    t = temps(d); u = t / d; haut = f(u) * (1 + .05 * np.interp(t, np.linspace(0, d, 40), rd.standard_normal(40))); ph = np.cumsum(haut) / F
    s = 2 * (ph % 1) - 1; s = s * (1 + rauque * np.sin(2 * np.pi * bat * t + 3 * np.sin(5 * t))) + .5 * bruit(len(t), 150, 2200, -.4) * rauque; v = 0
    for q, l, g in ouvre: v = v + g * sosfilt(butter(1, (q - l, q + l), 'band', fs=F, output='sos'), s)
    v = v * np.interp(u, (0, .12, .7, 1), (0, 1, .8, 0)); return .5 * v / np.abs(v).max()
def grogne(): return gorge(1.7, lambda u: 62 + 10 * np.sin(np.pi * u), ((300, 90, 1), (720, 160, .5)), .8, 23)
def rugit(): return 1.6 * gorge(1.5, lambda u: 82 + 70 * np.sin(np.pi * u ** .7), ((480, 170, 1), (1150, 300, .7), (2300, 500, .2)), .7, 31)
def plainte(): return .8 * gorge(1., lambda u: 330 - 150 * u, ((700, 200, 1), (1500, 350, .4)), .25, 12)
def brame(): return 1.4 * gorge(2.3, lambda u: 105 + 85 * np.sin(np.pi * u ** .8), ((420, 130, 1), (880, 200, .7), (2100, 400, .12)), .45, 19)
def naseaux(): t = temps(.75); return .4 * bruit(len(t), 280, 1900, -.4) * (np.exp(-((t - .12) / .07) ** 2) + .8 * np.exp(-((t - .43) / .12) ** 2)) * (1 + .5 * np.sin(2 * np.pi * 38 * t))
def magie():
    """La force d'Elodie : ça tire vers le bas. Une note grave qui descend, un souffle aspiré."""
    t = temps(2.4); u = t / 2.4; e = np.interp(u, (0, .25, .6, 1), (0, 1, .7, 0)); ph = 2 * np.pi * np.cumsum(150 - 95 * u ** .6) / F
    return .5 * e * (np.sin(ph) + .5 * np.sin(1.5 * ph) + .25 * np.sin(2.01 * ph)) + .16 * e * bruit(len(t), 200, 900, -.3) * (1 + .5 * np.sin(2 * np.pi * 7 * t))
def onde(): t = temps(1.4); return melange(choc_terre(), .5 * np.sin(2 * np.pi * np.cumsum(70 + 330 * np.exp(-5 * t)) / F) * np.exp(-4 * t))
def affute():
    """La pierre sur la lame : un frottement clair, et l'acier qui chante un peu."""
    t = temps(.62); e = np.interp(t / .62, (0, .15, .75, 1), (0, 1, .7, 0)); acier = sum(np.sin(2 * np.pi * f * t) for f in (2830, 4170, 5690)) / 3 * np.exp(-3 * t); return .17 * bruit(len(t), 2600, 7500) * e * (1 + .3 * np.sin(2 * np.pi * 60 * t)) + .07 * acier * e
def acier(): t = temps(.8); return melange(.6 * grain(.04, 900, 7000, .0004), sum(v * np.sin(2 * np.pi * f * t) * np.exp(-q * t) for f, v, q in ((1240, .22, 7), (2310, .2, 9), (3480, .14, 12), (5260, .08, 16))))
def goutte(): return sum_gouttes(9, .9)
def sum_gouttes(n, d):
    a = np.zeros((int((d + .3) * F), 2))
    for _ in range(n): t = temps(.07); f = rd.uniform(700, 1900); poser(a, np.sin(2 * np.pi * (f * t + 3 * f * t * t)) * np.exp(-60 * t) * rd.uniform(.1, .35), rd.uniform(0, d), .5)
    return a.mean(1) * 1.4
def poing(): return melange(.9 * grain(.22, 55, 260, .002, 6), .35 * grain(.09, 400, 1800, .0008, 6))
def corps(): return melange(.8 * grain(.28, 45, 220, .005, 5), .15 * grain(.25, 900, 3500, .02, 4))
def bois_fendu(): return melange(choc_terre() * .7, .9 * grain(.07, 500, 4200, .0004, 6), np.concatenate([np.zeros(int(.05 * F)), .5 * grain(.22, 250, 2600, .001, 6)]))
def explosion():
    """Le coup de hache chargé de magie : un claquement, un souffle grave qui s'écrase, un long grondement, puis les éclats de bois qui retombent."""
    d = 2.8; t = temps(d); n = len(t)
    coup = np.sin(2 * np.pi * np.cumsum(42 + 130 * np.exp(-9 * t)) / F) * np.exp(-3.2 * t)
    souffle = bruit(n, 70, 700, -.5) * np.minimum(1, t / .003) * np.exp(-5.5 * t) * .55 + bruit(n, 400, 5000, -.4) * np.exp(-15 * t) * .5
    s = np.tanh(2.2 * (coup + souffle)) + .16 * bruit(n, 40, 240, -.4) * np.minimum(1, t / .05) * np.exp(-1.7 * t)
    for _ in range(16):
        k = int(rd.uniform(.35, 1.7) * F); g = grain(rd.uniform(.03, .08), rd.uniform(300, 700), rd.uniform(1800, 3600), .0006, 7) * rd.uniform(.04, .16); s[k:k + len(g)] += g
    return s * np.minimum(1, (d - t) / .4)
FABRIQUES = {**{f'pas-herbe-{k}': (lambda k=k: pas_herbe(k)) for k in (1, 2, 3, 4)}, 'pas-lourd': pas_lourd, 'choc-terre': choc_terre, 'craquement': craquement, 'branche': branche, 'feuillage': feuillage, 'fleche': fleche,
             'fleche-touche': fleche_touche, 'corde': corde, 'siffle': siffle, 'grogne': grogne, 'rugit': rugit, 'plainte': plainte, 'brame': brame, 'naseaux': naseaux, 'magie': magie, 'onde': onde, 'affute': affute,
             'acier': acier, 'gouttes': goutte, 'poing': poing, 'corps': corps, 'bois-fendu': bois_fendu, 'explosion': explosion}
# nom chez nous : nom chez Kenney
KENNEY = {'pas-1': 'footstep00', 'pas-2': 'footstep02', 'pas-3': 'footstep05', 'pas-4': 'footstep07', 'hache': 'chop', 'tissu': 'cloth1', 'tissu-2': 'cloth3', 'cuir': 'handleSmallLeather', 'pose': 'bookPlace1', 'pose-2': 'dropLeather',
          'page': 'bookFlip1', 'page-2': 'bookFlip2', 'cahier': 'bookOpen', 'cahier-ferme': 'bookClose', 'sac': 'clothBelt', 'pieces': 'handleCoins', 'couteau': 'drawKnife1', 'lame': 'knifeSlice', 'loquet': 'metalLatch', 'seau': 'metalPot3',
          'grince': 'creak1', 'grince-2': 'creak2', 'pot': 'metalClick'}
AMBIANCES = dict(feu=feu, vent=vent, feuilles=feuilles, eau=eau, oiseaux=oiseaux, grillons=grillons, faille=faille)


GAINS = {'feu': 1.72}                                         # réglé à la main : presque plus de souffle, sinon les crépitements seraient remontés d'autant
def niveau(a, gain=None):
    """Toutes les ambiances à la même force moyenne (graves mis à part, on les entend peu) ; les pointes sont arrondies."""
    return np.tanh(a * (gain or .05 / np.sqrt((passe(a.T, 150).T ** 2).mean()))) * .9
def mp3(s, debit, crete=None):
    """Le son en MP3, écrit en texte (base64)."""
    s = np.asarray(s, float); s = s / np.abs(s).max() * crete if crete else s; voies = 1 if s.ndim == 1 else 2
    if voies == 1: k = min(200, len(s) // 4); s[-k:] *= np.linspace(1, 0, k)
    else: s = np.concatenate([s[-F // 10:], s, s[:F // 10]])       # un dixième de seconde de plus de chaque côté : la boucle se referme sans trou
    q = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', str(F), '-ac', str(voies), '-i', '-', '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', debit, '-f', 'mp3', '-'], input=np.int16(s * 32767).tobytes(), capture_output=True, check=True)
    return base64.b64encode(q.stdout).decode()
def lire_son(chemin): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', chemin, '-f', 's16le', '-ac', '1', '-ar', str(F), '-'], capture_output=True, check=True).stdout, np.int16) / 32768.


if __name__ == '__main__':
    os.makedirs(SORTIE, exist_ok=True); E = {}
    for nom, f in AMBIANCES.items():
        a = f()
        if nom == 'feuilles': continue                        # remplacées par un vrai enregistrement (ambiances.py) ; calculées quand même, pour que les sons suivants gardent le même hasard
        open(os.path.join(SORTIE, nom + '.js'), 'w').write(f"SONS.recu({json.dumps({nom: mp3(niveau(a, GAINS.get(nom)), '80k')})}, {len(a) / F:g});\n")
    for nom, f in FABRIQUES.items(): E[nom] = mp3(f(), '64k', .8)
    for nom, k in KENNEY.items(): E[nom] = mp3(lire_son(os.path.join(sys.argv[1], k + '.ogg')), '64k', .8)
    open(os.path.join(SORTIE, 'effets.js'), 'w').write('SONS.recu(' + json.dumps(E, indent=0) + ');\n')
