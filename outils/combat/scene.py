"""Moteur des scènes de combat (règles : GUIDE-COMBAT.md). Une scène = des pistes de poses tenues, des coups, et une caméra.
Le temps de l'action (celui des poses) s'arrête pendant les arrêts sur impact ; le temps réel (étincelles, caméra, décor) continue.
Tout est posé sur la grille de pixels : pas de rotation ni de zoom de l'image finie, pas de flou, lumières en paliers."""
import math, random
import numpy as np
from PIL import Image

FEU = [(74, 16, 24), (150, 34, 26), (214, 72, 24), (250, 134, 34), (255, 196, 74), (255, 238, 160), (255, 255, 240)]
ACIER = [(40, 48, 78), (84, 100, 140), (140, 160, 200), (196, 214, 240), (232, 242, 255), (255, 255, 255), (255, 255, 255)]
TERRE = [(48, 40, 60), (78, 66, 84), (112, 98, 112), (146, 130, 138)]
IMAGE = 1000 / 30                                              # durée d'une image rendue (ms)


class Piste:
    """Poses d'un personnage. Chaque clé : (durée ms, pose, x) ou (durée, pose, (x0, x1)) : glissade amortie. Aucune image intermédiaire : la pose est tenue."""
    def __init__(s, *cles):
        s.cles = []; t = 0
        for d, p, x in cles: s.cles.append((t, d, p, x if isinstance(x, tuple) else (x, x))); t += d
        s.fin = t

    def a(s, t):
        for t0, d, p, (x0, x1) in s.cles:
            if t < t0 + d: break
        u = min(1, max(0, (t - t0) / d)); return p, round(x0 + (x1 - x0) * (1 - (1 - u) ** 2.4)), t - t0


class Temps:
    """Passage du temps réel au temps de l'action. arrets = [(instant de l'action, durée de l'arrêt)], ralentis = [(début, fin, vitesse)]."""
    def __init__(s, arrets=(), ralentis=()): s.arrets, s.ralentis = sorted(arrets), ralentis

    def table(s, fin):
        """[(temps de l'action, arrêt en cours : 0 → 1, ou None)] pour chaque image."""
        r = []; t = 0.; reste = list(s.arrets)
        while t < fin:
            if reste and t >= reste[0][0]:
                t0, d = reste.pop(0); n = max(1, round(d / IMAGE)); t = t0; r += [(t0, k / n) for k in range(n)]; t = t0 + .01
            r.append((t, None)); pas = IMAGE * next((v for a, b, v in s.ralentis if a <= t < b), 1)
            t = min(t + pas, reste[0][0]) if reste else t + pas
        return r


def secousse(t, coups):
    """Décalage de caméra : à-coup dans le sens du coup, puis tremblement qui s'éteint (force au carré). coups = [(instant réel, force 0-1, (dx, dy))]."""
    x = y = 0.
    for t0, f, (dx, dy) in coups:
        a = t - t0
        if 0 <= a < 420:
            k = f * f * (1 - a / 420) ** 2; b = math.cos(a / 26); x += 11 * k * dx * b; y += 9 * k * (dy * b + .5 * math.sin(a / 17 + 1))
    return round(x), round(y)


# --- Effets : chacun reçoit l'image (tableau H x L x 3), une position et son âge en ms.
def _pt(a, x, y, c):
    x, y = int(round(x)), int(round(y))
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]: a[y, x] = c


def etincelles(a, x, y, age, angle, n=16, ouv=1.1, v=.26, vie=380, teintes=FEU, graine=1, sol=None):
    """Traits vifs : longs quand ils sont rapides, puis points qui retombent. angle : direction de l'axe en radians."""
    r = random.Random(graine)
    for i in range(n):
        d = angle + ouv * (r.random() + r.random() - 1); w = v * (.35 + r.random()); m = vie * (.4 + .6 * r.random()); u = age / m
        if u >= 1: continue
        f = lambda q: (x + math.cos(d) * w * 170 * (1 - math.exp(-q / 170)), y + math.sin(d) * w * 170 * (1 - math.exp(-q / 170)) + .00016 * q * q)
        c = teintes[max(1, 6 - int(6 * u))]; n2 = max(1, int(7 * w / v * (1 - u) ** 2))
        for k in range(n2):
            px, py = f(max(0, age - 7 * k))
            _pt(a, px, min(py, sol) if sol else py, c if k < 2 else teintes[max(1, 5 - int(6 * u))])


def etoile(a, x, y, age, r, teintes=FEU, axe=0, duree=120):
    """Éclat de contact : branches inégales, la plus longue dans l'axe du coup ; se creuse au centre puis disparaît."""
    u = age / duree
    if not 0 <= u < 1: return
    R = r * min(1, .7 + u); trou = R * max(0, (u - .3) / .7) ** .7
    for j in range(-r - 2, r + 3):
        for i in range(-int(1.8 * r), int(1.8 * r) + 1):
            d = math.hypot(i, j); t = math.atan2(j, i) - axe
            b = R * (.26 + 1.35 * abs(math.cos(t)) ** 26 + .7 * abs(math.sin(t)) ** 22 + .45 * abs(math.cos(2 * t + 1.57)) ** 14) * (1 - .45 * u)
            if trou <= d <= b: e = (d - trou) / max(1, b - trou); _pt(a, x + i, y + j, teintes[6 if e < .45 else 5 if e < .7 else 4 if e < .88 else 3])


def anneau(a, x, y, age, r, duree=260, teintes=FEU, ecrase=1., serre=1., graine=0):
    """Onde de choc : s'ouvre très vite, s'amincit et se casse en morceaux. serre < 1 : aplatie dans le sens du coup (vue de profil)."""
    u = age / duree
    if not 0 <= u < 1: return
    R = r * (1 - (1 - u) ** 3); e = max(.7, 4 * (1 - u) ** 1.5)
    for j in range(-int(r * ecrase) - 2, int(r * ecrase) + 3):
        for i in range(-r, r + 1):
            d = math.hypot(i / serre, j / ecrase); t = math.atan2(j, i)
            if abs(d - R) < e / 2 and math.sin(7 * t + graine) + math.sin(3 * t + 2 * graine) > 3.6 * u - 2: _pt(a, x + i, y + j, teintes[5 if u < .3 else 4 if u < .6 else 3])


def poussiere(a, x, y, age, sens, force=1., duree=520, graine=0):
    """Bouffées au ras du sol : partent vite, freinent, montent un peu, puis se vident par le centre."""
    u = age / duree
    if not 0 <= u < 1: return
    r = random.Random(graine)
    for i in range(int(5 + 3 * force)):
        d = (4 + 22 * r.random()) * force; cx = x + sens * d * (1 - (1 - u) ** 3); cy = y - (1 + 7 * r.random() * force) * u; R = (1.5 + 3 * r.random() * force) * math.sin(math.pi * min(1, .25 + .75 * u))
        trou = R * max(0, 2 * u - .9)
        for q in range(-6, 7):
            for p in range(-6, 7):
                h = math.hypot(p, q)
                if h <= R and math.hypot(p + sens, q + 1) >= trou and cy + q <= y: _pt(a, cx + p, cy + q, TERRE[3 if q < -R * .3 else 2 if q < R * .4 else 1])


def croissant(a, x, y, r, a0, a1, large, teintes=ACIER, u=0.):
    """Traînée de taille : part fine à l'angle a0 et s'élargit jusqu'à la lame, à a1 (radians). u : effacement 0 → 1, la queue part la première."""
    sens = 1 if a1 > a0 else -1
    for j in range(-r - 2, r + 3):
        for i in range(-r - 2, r + 3):
            k = (sens * (math.atan2(j, i) - a0)) % (2 * math.pi) / abs(a1 - a0)
            if u < k <= 1:
                w = large * ((k - u) / (1 - u)) ** 1.3 * (1 - .6 * u); e = (r - math.hypot(i, j)) / max(w, .4)
                if 0 <= e <= 1: _pt(a, x + i, y + j, teintes[5 if e < .3 else 4 if e < .55 else 3 if e < .8 else 2])


def filets(a, x, y, lon, age, graine=0, n=7, haut=22, teintes=FEU, duree=110):
    """Lignes de vitesse d'un estoc, couchées dans l'axe du coup, derrière la pointe."""
    if not 0 <= age < duree: return
    r = random.Random(graine)
    for _ in range(n):
        l = int(lon * (.3 + .7 * r.random()) * (1 - age / duree)); dy = round((r.random() - .5) * haut); x0 = round(x - r.random() * lon * .6)
        for i in range(l): _pt(a, x0 - i, y + dy, teintes[4 if i < l * .3 else 3 if i < l * .7 else 2])


def lumiere(a, x, y, r, teinte, force=1., paliers=4, masque=None, bloc=1):
    """Halo en paliers francs, ajouté à l'image. masque : ne touche que ces pixels (un personnage, le sol…).
    bloc : sur un mur ou un dallage, le bord du halo suit les pierres au lieu de tracer un cercle parfait."""
    if force <= 0 or r < 2: return
    h, l = a.shape[:2]; yy, xx = np.ogrid[:h, :l]
    if bloc > 1: yy, xx = yy // 4 * 4 + 2, (xx + (yy // 4 % 2) * bloc // 2) // bloc * bloc + bloc // 2
    k = np.floor(np.clip(1 - np.hypot(xx - x, (yy - y) * 1.15) / r, 0, 1) * paliers + .35) / paliers * force
    if masque is not None: k = k * masque
    a[:] = np.minimum(255, a + k[..., None] * np.array(teinte))


def assombrir(a, k): a[:] = a * (1 - k * np.array([.62, .6, .42]))


def poser(a, im, x, y):
    """Pose un sprite (tableau RGBA) ; rend le masque des pixels couverts."""
    h, l = a.shape[:2]; hh, ll = im.shape[:2]; m = np.zeros((h, l), bool)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(l, x + ll), min(h, y + hh)
    if x0 < x1 and y0 < y1:
        s = im[y0 - y:y1 - y, x0 - x:x1 - x]; v = s[..., 3] > 0; a[y0:y1, x0:x1][v] = s[..., :3][v]; m[y0:y1, x0:x1] = v
    return m


def ombre(a, x, y, l):
    for j in range(-2, 3):
        w = int(l * math.sqrt(1 - (j / 2.6) ** 2)); x0, x1 = max(0, x - w), max(0, x + w)
        if 0 <= y + j < a.shape[0]: a[y + j, x0:x1] *= np.array([.55, .52, .66])


def enregistrer(images, chemin, echelle=1):
    im = [Image.fromarray(np.uint8(i)) for i in images]
    if echelle > 1: im = [i.resize((i.width * echelle, i.height * echelle), 0) for i in im]
    im[0].save(chemin, save_all=True, append_images=im[1:], duration=[34, 33, 33] * (len(im) // 3) + [33] * (len(im) % 3), loop=0, lossless=True, method=3)
