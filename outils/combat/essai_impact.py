"""Trois façons de marquer le même coup, pour choisir (règles : GUIDE-COMBAT.md, partie 14).
Reprend l'estoc du duel d'essai (essai_duel.py, hors histoire) :
  A  une image contrastée, comme dans nos scènes en ligne
  B  impact dans le sprite : le décor reste, le combattant touché perd son contour et devient un aplat
  C  suite de trois dessins : petit et sombre, puis clair et éclaté, puis couleur du feu
Usage : python3 outils/combat/essai_impact.py DOSSIER
Produit essai-impact.mp4 (A, B, C à vitesse normale puis quatre fois plus lent), essai-impact.png (les dessins côte à côte)
et affiche le nombre d'éclairs de chaque version."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import scene as C, essai_duel as D

NUIT, IVOIRE, NOIR = (28, 10, 24), (255, 244, 214), (20, 8, 18)


def bord(m, x):
    """Pixels du bord d'une silhouette, du côté du coup (abscisse x)."""
    haut = np.roll(m, 1, 0); g, d = np.roll(m, 1, 1), np.roll(m, -1, 1)
    cote = np.arange(m.shape[1])[None, :] < x                  # à gauche du contact, on éclaire le bord droit
    return m & ((cote & ~d) | (~cote & ~g) | ~haut)


def rayons(a, x, y, teinte, n, vide, graine, large=.09, masque=None):
    """Triangles pointés vers le contact, venus des bords. Le vide au centre est étiré dans le sens du coup (horizontal)."""
    r = random.Random(graine); h, l = a.shape[:2]; yy, xx = np.mgrid[:h, :l]
    dx, dy = xx - x, yy - y; d = np.hypot(dx * .62, dy); t = np.arctan2(dy, dx); dedans = np.zeros((h, l), bool)
    for k in range(n):
        c = 2 * math.pi * (k + .75 * r.random()) / n; w = large * (.35 + r.random()); r0 = vide * (.8 + .7 * r.random())
        e = np.abs((t - c + math.pi) % (2 * math.pi) - math.pi)
        dedans |= (d > r0) & (e < w * (d - r0) / 110)
    a[dedans if masque is None else dedans & ~masque] = teinte


def dessin(k, corps, x, y):
    """Les trois dessins de la suite C. Les corps restent de grands aplats : on doit reconnaître les deux silhouettes."""
    a = np.zeros(corps.shape + (3,))
    if k == 0:                                                 # contenu : peu de blanc, tout au point de contact
        a[:] = NUIT; rayons(a, x, y, (92, 40, 52), 18, 62, 3, .05); a[corps] = (74, 28, 46); a[bord(corps, x)] = IVOIRE
        C.etoile(a, x, y, 20, 13, C.FEU, duree=200)
    elif k == 1:                                               # éclaté : le clair prend l'écran, les corps deviennent noirs
        a[:] = IVOIRE; rayons(a, x, y, NOIR, 22, 58, 8, .10); a[corps] = NOIR; a[bord(corps, x)] = (214, 72, 24)
        C.etoile(a, x, y, 10, 30, [(150, 34, 26)] * 3 + [(214, 72, 24), (250, 134, 34), (255, 255, 240), (255, 255, 240)], duree=200)
    else:                                                      # retour : la couleur de l'élément, moins de traits
        a[:] = (150, 34, 26); rayons(a, x, y, (214, 72, 24), 14, 66, 21, .12); a[corps] = (52, 14, 30); a[bord(corps, x)] = (255, 196, 74)
        C.etoile(a, x, y, 70, 34, C.FEU, duree=200)
    return a


def scenes():
    """Rend le duel, en notant à chaque image les masques des deux combattants et le point de contact."""
    masques, contact, poser, etoile = [], {}, C.poser, C.etoile
    acteurs = {id(i) for i in (*D.TB.values(), *D.S.values())}; D.FIN = D.T2 + 1600   # la suite du duel ne sert pas ici
    def note(a, im, x, y):
        m = poser(a, im, x, y)
        if id(im) in acteurs: masques.append(m)                # le décor passe aussi par « poser » : on l'ignore
        return m
    def vise(a, x, y, age, r, *p, **q):
        if r == 27 and not contact: contact.update(x=x, y=y)
        return etoile(a, x, y, age, r, *p, **q)
    A, _ = D.rendre(); C.poser, C.etoile = note, vise
    try: nu, _ = D.rendre(contraste=False)
    finally: C.poser, C.etoile = poser, etoile
    table = C.Temps([(D.T1, 100), (D.T2, 200)], [(D.T2 + 34, D.T2 + 150, .55)]).table(D.FIN)
    n0 = next(i for i, (t, arret) in enumerate(table) if t == D.T2 and arret is not None)
    x, y = contact['x'], contact['y']; B, S = [i.copy() for i in nu], [i.copy() for i in nu]
    for k in range(6):
        mt, ms = masques[2 * (n0 + k)], masques[2 * (n0 + k) + 1]; corps = mt | ms
        S[n0 + k] = np.uint8(dessin(k // 2, corps, x, y))
        if k < 4:                                              # B : aplat clair cerné de rouge, puis aplat orange
            im = B[n0 + k]; m = mt & ~ms; b = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
            im[m] = IVOIRE if k < 2 else (250, 134, 34); im[b] = (214, 72, 24) if k < 2 else (150, 34, 26)
    return n0, {'A': A, 'B': B, 'C': S}


def clarte(im):
    c = im / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]


def eclairs(images):
    """Éclairs au sens des WCAG 2.3.1 : aller-retour de luminance d'au moins 0,1 sur plus d'un quart de l'image. On suit chaque pixel."""
    L = [clarte(i) for i in images]; ref = L[0].copy(); sens = np.zeros(ref.shape, int); n = np.zeros(ref.shape, int); haut, bas = ref.copy(), ref.copy()
    for l in L[1:]:
        haut, bas = np.maximum(haut, l), np.minimum(bas, l)
        monte = (l - bas >= .1) & (bas < .8) & (sens <= 0); desc = (haut - l >= .1) & (l < .8) & (sens >= 0)
        n += monte | desc; sens = np.where(monte, 1, np.where(desc, -1, sens)); haut = np.where(monte | desc, l, haut); bas = np.where(monte | desc, l, bas)
    p = np.sort(n.ravel())[::-1]; return p[len(p) // 4] / 2     # le quart le plus agité de l'image


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); n0, V = scenes()
    NOMS = {'A': 'A. Une image contrastée (nos scènes actuelles)', 'B': 'B. Impact dans le personnage touché', 'C': 'C. Suite de trois dessins'}
    try: police = ImageFont.truetype('DejaVuSans.ttf', 20)
    except OSError: police = ImageFont.load_default()
    def cadre(im, texte):
        r = Image.new('RGB', (960, 580), (24, 22, 32)); r.paste(Image.fromarray(im).resize((960, 540), 0), (0, 40)); ImageDraw.Draw(r).text((14, 8), texte, fill=(236, 228, 208), font=police); return r
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x580', '-r', '30', '-i', '-', '-pix_fmt', 'yuv420p',
                           '-crf', '16', '-movflags', '+faststart', os.path.join(out, 'essai-impact.mp4')], stdin=subprocess.PIPE)
    for k, nom in NOMS.items():
        clip = V[k][n0 - 36:n0 + 36]; print(k, 'éclairs :', eclairs(clip), 'sur', round(len(clip) / 30, 1), 's')
        for im in clip: ff.stdin.write(cadre(im, nom).tobytes())
        for im in V[k][n0 - 8:n0 + 14]:
            for _ in range(4): ff.stdin.write(cadre(im, nom + ', ralenti').tobytes())
    ff.stdin.close(); ff.wait()
    p = Image.new('RGB', (4 * 480 + 10, 3 * 300), (24, 22, 32)); d = ImageDraw.Draw(p)
    for j, k in enumerate('ABC'):
        d.text((8, j * 300 + 4), NOMS[k], fill=(236, 228, 208), font=police)
        for i, q in enumerate((-1, 0, 2, 4)): p.paste(Image.fromarray(V[k][n0 + q]).crop((0, 20, 320, 180)).resize((476, 238), 0), (4 + i * 480, j * 300 + 34))
    p.save(os.path.join(out, 'essai-impact.png'))
