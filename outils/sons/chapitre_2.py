"""Sons du chapitre 2 (« Sur les traces de Clem ») -> plateforme/sons/effets-2.js et riviere.js.
Théo a fourni les originaux (Pixabay : usage et modification libres, mais pas de redistribution des fichiers bruts) : ils ne sont PAS dans le dépôt, seulement les versions coupées et retravaillées ici.
Usage : python3 outils/sons/chapitre_2.py DOSSIER_ORIGINAUX DOSSIER_DUEL SANGLIER.mp3     (demande numpy, scipy et ffmpeg)
DOSSIER_DUEL : les bruits du duel validés par Théo (d1.mp3… auras.mp3), repris tels quels."""
import glob, os, sys
from sons import *
ORIG, DUEL, PORC = sys.argv[1:4]
def son(motif, a=0, b=None):
    s = lire_son(glob.glob(f'{ORIG}/*{motif}*.mp3')[0]).copy(); s = s[int(a * F):int(b * F) if b else None]; k = int(.004 * F); s[:k] *= np.linspace(0, 1, k); return s
def fin(s, d): k = int(d * F); s = s.copy(); s[-k:] *= np.linspace(1, 0, k) ** 2; return s
def loin(s, haut, part=.5):
    """Entendu à travers un mur ou de très loin : moins d'aigus, un peu d'écho."""
    s = passe(np.concatenate([s, np.zeros(int(.8 * F))]), None, haut); return salle(np.stack([s, s], 1), 1., part).mean(1)
def pas_cheval(): return melange(.8 * grain(.09, 180, 900, .001, 7), .5 * grain(.2, 40, 160, .004, 5))
def fil(): t = temps(.22); return .6 * bruit(len(t), 900, 4200) * np.exp(-((t - .1) / .05) ** 2)
def eclats(): 
    """Le noir se détache du bras de Perrin et se casse comme du verre."""
    s = np.zeros(int(1.5 * F))
    for _ in range(26):
        k = int(abs(rd.normal(0, .28)) * F); t = temps(.25); f = rd.uniform(1500, 4200); g = np.sin(2 * np.pi * f * t) * np.exp(-26 * t) * rd.uniform(.1, .4); m = min(len(g), len(s) - k); s[k:k + m] += g[:m] if m > 0 else 0
    return melange(s, .5 * grain(.06, 700, 5000, .0005, 6))
E = {f'duel-{n}': base64.b64encode(open(f'{DUEL}/{n}.mp3', 'rb').read()).decode() for n in 'd1 d3 d4 d5 d6 d8 charge terre auras lame'.split()}
E['sanglier'] = base64.b64encode(open(PORC, 'rb').read()).decode()
E.update({n: mp3(s, '64k', .8) for n, s in {
    'degaine': fin(son('draw-sword', 0, 1.1), .3), 'cloche-fort': fin(son('scary-bells', 0, 5.4), 1.4), 'cloche-loin': loin(fin(son('scary-bells', 0, 4.8), 1.6), 1500),
    'porte-fort': passe(fin(son('door-001', 0, 1.1), .5), None, 2600), 'porte-lourde': passe(fin(son('door-003', .4, 2.7), .7), None, 1500),
    'cage-ouvre': fin(son('cage_rattling', 3.2, 3.85), .25), 'cage-gratte': loin(fin(son('cage_rattling', 0, 1.6), .5), 2200, .3),
    'sporien-1': passe(son('look-out'), None, 8000), 'sporien-2': passe(fin(son('super_cute', 0, 1.), .2), None, 8000), 'sporien-loin': loin(son('look-out'), 1100),
    'sabots': pas_cheval(), 'fil': fil(), 'eclats': eclats()}.items()})
open(os.path.join(SORTIE, 'effets-2.js'), 'w').write('SONS.recu(' + json.dumps(E, indent=0) + ');\n')
# la rivière : seize secondes, dont la fin se fond dans le début pour tourner sans raccord
s = son('big-river', 6, 24); n, x = int(16 * F), int(2 * F); u = np.linspace(0, 1, x); a = s[:n].copy(); a[:x] = a[:x] * np.sqrt(u) + s[n:n + x] * np.sqrt(1 - u); a = passe(a, 60, 9000)
a = np.stack([a, np.roll(a, F * 3)], 1); open(os.path.join(SORTIE, 'riviere.js'), 'w').write(f"SONS.recu({json.dumps({'riviere': mp3(niveau(a), '80k')})}, {len(a) / F:g});\n")
for k, v in E.items(): b = base64.b64decode(v); print(k, len(b) // 1024, 'Ko')
