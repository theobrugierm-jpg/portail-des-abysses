"""Moteur d'ambiances, deuxième génération (veille du 29/12/2026) : ruisseau, pluie, feuillage au vent, et petits événements (oiseaux, gouttes, tonnerre…).
Complète sons.py, qui reste la source de tout ce qui est en ligne. Rien n'est branché dans l'aventure : ce sont des essais, à juger à l'oreille par Théo.

Deux idées, tirées de la recherche sur les textures sonores (GUIDE-SONS.md, « Ce qui rend une ambiance naturelle ») :
1. chaque son a sa façon de varier. Le vent respire d'un bloc : grave, médium et aigu montent ensemble. L'eau vive est stable, ce sont ses glouglous qui vivent.
   `nappe` règle ce lien entre les bandes, et le lien entre la gauche et la droite (deux bruits sans rapport sonnent faux au casque) ;
2. une ambiance = un lit presque muet + des événements isolés, tirés au hasard par le site (`SONS.evenements`), jamais figés dans une boucle.

Usage : python3 outils/sons/ambiances.py DOSSIER       → un .js par lit (même format que plateforme/sons) et evenements.js
        python3 outils/sons/ambiances.py --mesurer FICHIER…    chiffres d'une ambiance (.js, .mp3, .ogg, .wav), à comparer aux repères du guide. Demande numpy, scipy et ffmpeg."""
import base64, json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, fftconvolve, hilbert, sosfiltfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sons as S
from sons import F, bruit, chants, grain, melange, niveau, mp3, note, passe, poser, temps

S.rd = rd = np.random.default_rng(2912)
OCTAVES = np.geomspace(90, 11000, 15)                          # 14 bandes, comme l'oreille : serrées dans le grave, larges dans l'aigu


# ---------- le lit ----------
def lent(n, vite=.35):
    """Hasard très lent, d'écart type 1, qui se referme en bout de boucle. vite = fréquence la plus haute, en Hz."""
    k = max(2, int(vite * n / F)); f = np.arange(1, k + 1); c = (rd.normal(size=k) + 1j * rd.normal(size=k)) / f ** .5; q = np.zeros(n // 512 // 2 + 1, complex); q[1:k + 1] = c[:len(q) - 1]
    s = np.fft.irfft(q, n // 512); s /= s.std(); return np.interp(np.arange(n) / n, np.arange(len(s) + 1) / len(s), np.append(s, s[0]))


def nappe(d, profil, ensemble=.8, vie=.35, vite=.35, large=.6, respire=None):
    """Bruit naturel. profil : force de chaque bande, en dB. ensemble : part de respiration commune aux bandes (eau vive 0,1 à 0,4 ; vent 0,8).
    vie : profondeur des variations. large : écart entre la gauche et la droite (0 = au centre, 1 = deux bruits sans rapport). respire : enveloppe imposée (une rafale)."""
    n = int(d * F); commun = lent(n, vite) if respire is None else respire; a = np.zeros((n, 2)); profil = np.interp(np.linspace(0, 1, 14), np.linspace(0, 1, len(profil)), profil)
    for k, (b, h, g) in enumerate(zip(OCTAVES, OCTAVES[1:], profil)):
        e = np.exp(vie * (ensemble ** .5 * commun + (1 - ensemble) ** .5 * lent(n, vite * 3))); m = bruit(n, b, h)
        for c in (0, 1): a[:, c] += 10 ** (g / 20) * e * ((1 - large) ** .5 * m + large ** .5 * bruit(n, b, h))
    return a / a.std()


def bulle(r, monte=.1):
    """Une bulle de rayon r (mm) : sa note vaut 3 / r (kHz), elle s'éteint d'autant plus vite qu'elle est petite, et monte un peu en remontant vers la surface."""
    f = 3000 / r; perte = np.pi * f * (.014 + .00026 * f ** .5) * 1.6; t = temps(min(.25, 6 / perte)); return np.sin(2 * np.pi * f * t * (1 + monte * perte * t / 2)) * np.exp(-perte * t) * np.minimum(1, t / .0008)


def tirer_rayon(petit, grand, pente=2.9):
    """Beaucoup de petites gouttes, peu de grosses (loi de puissance mesurée pour la pluie : pente 2,9)."""
    u = rd.random(); q = 1 - pente; return (petit ** q + u * (grand ** q - petit ** q)) ** (1 / q)


def ruisseau(d=32):
    """Un lit d'eau sans souffle marqué, et des glouglous qui viennent par petites grappes : c'est elles qu'on entend, pas le bruit."""
    c = lent(int(d * F), .3); a = .42 * nappe(d, (-26, -20, -13, -7, -3, 0, -1, -3, -7, -12, -18), .4, .22, .4, .62, c); b = np.zeros_like(a); force = np.exp(.25 * c)
    for lieu, cadence in ((.25, 5.), (.62, 7.), (.85, 4.)):     # trois petites chutes, chacune à sa place
        t = 0.
        while t < d:
            t += rd.exponential(1 / cadence); g = force[int(t * F) % len(force)]; m = int(1 + rd.poisson(3.5)); q = rd.uniform(2.2, 5.5)
            for i in range(m): r = np.clip(q * rd.uniform(.6, 1.3), 1.2, 8); poser(b, bulle(r, rd.uniform(.05, .22)) * rd.uniform(.02, .11) * g * r ** .5, t + rd.exponential(.045) * i, np.clip(lieu + rd.normal(0, .05), 0, 1))
    for _ in range(int(d * 60)): t = rd.uniform(0, d); poser(b, bulle(tirer_rayon(.6, 3.)) * rd.uniform(.004, .03) * force[int(t * F)], t, rd.uniform(.1, .9))
    return a * .055 + b * .9


def pluie(d=34):
    """Pluie de sous-bois : chaque goutte est un petit choc sur une feuille ; quelques grosses gouttes tombent des branches. Très peu de bruit de fond."""
    n = int(d * F); c = lent(n, .2); a = .034 * nappe(d, (-30, -26, -20, -13, -8, -5, -2, 0, 0, -2, -6), .7, .28, .25, .7, c); b = np.zeros_like(a); force = np.exp(.28 * c)
    for _ in range(int(d * 420)):
        t = rd.uniform(0, d); loin = rd.random() ** .5; h = np.exp(rd.uniform(np.log(1400), np.log(7500))) * (1.15 - .5 * loin); q = rd.uniform(.0015, .006); s = grain(q * 2.2, h * .6, h * 1.5, .0002, 7)
        poser(b, s * .10 * (1.02 - loin) ** 1.6 * force[int(t * F)] * rd.lognormal(0, .5), t, rd.uniform(.03, .97))
    for _ in range(int(d * 5)):                                # les branches s'égouttent : une feuille large, ou une flaque
        t, c = rd.uniform(0, d), rd.uniform(.1, .9); poser(b, (grain(.022, 280, 1500, .0004, 7) * .11 if rd.random() < .7 else bulle(rd.uniform(1.6, 3.4), .15) * .10) * rd.uniform(.4, 1.1), t, c)
    return a + b


def feuillage_vent(d=36):
    """Le vent dans les feuilles, par rafales séparées de vrais silences : quand il forcit, il devient plus fort ET plus clair ; le tronc grave suit en retard."""
    n = int(d * F); t = np.arange(n) / F; r = np.zeros(n)
    for c, p, l in ((4.5, .8, 1.7), (13, 1., 2.3), (21.5, .55, 1.5), (28.5, .9, 2.1)): q = np.mod(t - c + d / 2, d) - d / 2; r += p * np.where(q < 0, np.exp(-(q / l) ** 2), np.exp(-(q / (l * 1.7)) ** 2))
    retard = np.roll(r, int(.5 * F)); a = np.zeros((n, 2)); B = np.geomspace(150, 9000, 11)
    for k, (b, h) in enumerate(zip(B, B[1:])):
        x = k / 9; g = (.7 * np.exp(-((x - .12) / .16) ** 2) * retard ** 1.3 + np.exp(-((x - .68) / .23) ** 2) * r ** (1.2 + 1.5 * x)) * np.exp(.16 * lent(n, 3.)); m = bruit(n, b, h)
        for c in (0, 1): a[:, c] += g * (.6 * m + .8 * np.roll(bruit(n, b, h), int(.02 * F) * c))
    for _ in range(int(d * 90)):                               # froissements : une feuille en touche une autre, seulement pendant la rafale
        t0 = rd.uniform(0, d); p = r[int(t0 * F) % n]
        if rd.random() < p ** 2: poser(a, grain(rd.uniform(.004, .02), 2200, 8500, .0005, 6) * rd.uniform(.3, 1.6) * p, t0, rd.uniform(.05, .95))
    return a * .05


# ---------- les événements ----------
def lointain(s, loin=.5, duree=1.4):
    """Éloigne un son : moins d'aigu, moins fort, plus d'écho de sous-bois (et pas seulement moins fort)."""
    s = np.concatenate([s, np.zeros(int(duree * F))]); t = np.arange(int(duree * F)) / F; e = rd.normal(size=len(t)) * np.exp(-t / duree * 6.9); e[:int(.025 * F)] = 0; e = passe(e, 300, 5200 - 2600 * loin); e /= np.sqrt((e ** 2).sum())
    direct = passe(s, None, 11000 - 7500 * loin); return direct * (1 - .55 * loin) + fftconvolve(direct, e)[:len(s)] * (.25 + .5 * loin)


def pic():
    """Le pic épeiche tambourine : une salve qui accélère et s'éteint."""
    s = np.zeros(int(1.1 * F)); t = .02
    for i in range(14): k = int(t * F); g = grain(.028, 500, 2600, .0004, 7) * np.interp(i, (0, 3, 13), (.6, 1, .25)); s[k:k + len(g)] += g; t += .056 - .0016 * i
    return lointain(s, .6)


def chouette():
    """La hulotte : une note tenue, un silence, puis une note tremblée."""
    def h(d, f, tr=0): t = temps(d); u = t / d; ph = 2 * np.pi * np.cumsum(f * (1 + .05 * np.sin(np.pi * u) - .04 * u) * (1 + .012 * tr * np.sin(2 * np.pi * 13 * t))) / F; return (np.sin(ph) + .16 * np.sin(2 * ph) + .05 * np.sin(3 * ph)) * np.sin(np.pi * np.clip(u, 0, 1)) ** .5 * (1 - .35 * tr * (.5 + .5 * np.sin(2 * np.pi * 13 * t)))
    return lointain(np.concatenate([h(.62, 760), np.zeros(int(1.7 * F)), h(.14, 720), np.zeros(int(.22 * F)), h(1.05, 780, 1)]), .7, 2.)


def tonnerre(loin=.6):
    """L'éclair est une longue ligne brisée : chaque tronçon claque et arrive à son heure, plus sourd s'il est plus loin. Au loin, il ne reste que le roulement."""
    d = 7.5; s = np.zeros(int(d * F)); dist = .15 + 1.1 * loin; marche = np.cumsum(rd.normal(0, .10, 90)); instants = np.sort(np.abs(marche - marche.min())) * (1.2 + 1.6 * loin) + rd.exponential(.10, 90)
    for i, t0 in enumerate(instants):
        if t0 > d - 1.5: continue
        l = rd.uniform(.006, .016) * (1 + 1.4 * loin); t = temps(l); onde = (1 - 2 * t / l) * rd.lognormal(0, .5) * np.exp(-t0 * .55); k = int(t0 * F); s[k:k + len(onde)] += onde
    e = rd.normal(size=int(2.6 * F)) * np.exp(-temps(2.6) * 2.4); s = fftconvolve(s, e / np.sqrt((e ** 2).sum()))[:len(s)]; clair = passe(s, 35, 2600 * np.exp(-1.9 * dist)); s = clair * np.exp(-temps(d) * .25) + .7 * passe(s, 30, 130)
    return s / np.abs(s).max() * np.minimum(1, temps(d) / (.004 + .35 * loin)) * np.clip((d - temps(d)) / 1.6, 0, 1)


def oiseau(k, loin): return lambda: lointain(chants(k), loin)
def goutte_seule(): return lointain(melange(bulle(rd.uniform(1.7, 3.2), .16), .25 * grain(.006, 2000, 7000, .0003)), .25, .7)
def clapot():
    s = np.zeros(int(.5 * F))
    for i in range(rd.integers(4, 9)): b = bulle(rd.uniform(2.2, 6), rd.uniform(.08, .25)) * rd.uniform(.3, 1); k = int(rd.uniform(0, .22) * F); s[k:k + len(b)] += b[:len(s) - k]
    return s


LITS = dict(ruisseau=ruisseau, pluie=pluie, **{'feuillage-vent': feuillage_vent})
EVENEMENTS = {'mesange': (4, lambda i: oiseau(0, .2 + .15 * i)), 'pinson': (3, lambda i: oiseau(1, .3 + .2 * i)), 'merle': (4, lambda i: oiseau(2, .25 + .15 * i)), 'pic': (2, lambda i: pic), 'chouette': (2, lambda i: chouette),
              'goutte': (4, lambda i: goutte_seule), 'clapot': (4, lambda i: clapot), 'tonnerre': (3, lambda i: lambda: tonnerre(.45 + .25 * i)), 'branchette': (3, lambda i: lambda: lointain(S.branche() * .8, .5))}


# ---------- mesurer, faute de pouvoir écouter ----------
def mesurer(s):
    """s : tableau stéréo. ensemble = à quel point le grave et l'aigu varient ensemble ; lent = part des variations de plus d'une seconde ; relief = irrégularité ;
    gd = ressemblance gauche/droite ; raccord = saut de force au bouclage, comparé aux plus grands sauts habituels du son (au-dessous de 1 : inaudible) ; fort = force moyenne, en dB (graves mis à part)."""
    q = s[::2].mean(1); q = q / (q.std() + 1e-9); E = []; f = F // 2
    for a, b in zip(*(lambda g: (g, g[1:]))(np.geomspace(80, 9000, 13))): e = np.abs(hilbert(sosfiltfilt(butter(2, (a, b), 'band', fs=f, output='sos'), q))); E.append(e[:len(e) // 50 * 50].reshape(-1, 50).mean(1))
    E = np.array(E) + 1e-9; C = E ** .3; r = np.corrcoef(C); p = np.abs(np.fft.rfft(C - C.mean(1, keepdims=True), axis=1)) ** 2; w = np.fft.rfftfreq(C.shape[1], 50 / f); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    k = np.log10(np.sqrt((s[:len(s) // 2205 * 2205].reshape(-1, 4410) ** 2).mean(1)) + 1e-6); saut = np.abs(np.roll(k, -1) - k)
    return dict(ensemble=float(r[np.triu_indices(12, 3)].mean()), lent=float(p[:, w < 1].sum() / p.sum()), relief=float((E.std(1) / E.mean(1)).mean()), gd=float(np.corrcoef(s.T)[0, 1]), raccord=float(saut[-1] / np.percentile(saut[:-1], 95)), fort=float(db(passe(s.T, 150).T)))


def lire(chemin):
    def pcm(entree, octets=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', entree, '-f', 's16le', '-ac', '2', '-ar', str(F), '-'], input=octets, capture_output=True, check=True).stdout, np.int16).reshape(-1, 2) / 32768.
    if not chemin.endswith('.js'): return {os.path.basename(chemin): pcm(chemin)}
    t = open(chemin).read(); d = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]; return {n: pcm('-', base64.b64decode(v)) for n, v in d.items()}


def afficher(nom, s): print(f'{nom[:30]:30} {len(s) / F:5.1f} s   ' + '   '.join(f'{k} {v:+.2f}' if k in ('raccord', 'fort') else f'{k} {v:.2f}' for k, v in mesurer(s).items()))


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] == '--mesurer': [afficher(n, s) for f in sys.argv[2:] for n, s in lire(f).items()]; sys.exit()
    D = sys.argv[1]; os.makedirs(D, exist_ok=True)
    for nom, f in LITS.items():
        S.rd = rd = np.random.default_rng(len(nom)); a = niveau(f()); afficher(nom, a); open(os.path.join(D, nom + '.js'), 'w').write(f'SONS.recu({json.dumps({nom: mp3(a, "96k")})}, {len(a) / F:g});\n')
    S.rd = rd = np.random.default_rng(29)
    E = {f'{nom}-{i + 1}': mp3(g(i)(), '64k', .8) for nom, (n, g) in EVENEMENTS.items() for i in range(n)}
    open(os.path.join(D, 'evenements.js'), 'w').write('SONS.recu(' + json.dumps(E, indent=0) + ');\n'); print(len(E), 'événements,', os.path.getsize(os.path.join(D, 'evenements.js')) // 1024, 'Ko')
