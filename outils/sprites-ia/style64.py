"""Boîte à outils du style 64x64 (guide : ../GUIDE-STYLE.md, v2).
Fonctions :
  rampe(base, n=5)                  -> n tons d'une matière avec le décalage de teinte mesuré
  contour_selectif(img, regard)     -> contour extérieur coloré par matière, plus clair en haut et côté regard
  attente(img, hanche)              -> 4 images d'attente (respiration 0/1/2/1 px, pieds fixes)
  ombre(img)                        -> ombre au sol séparée (ellipse), à poser sous le perso
  ATTAQUE                           -> gabarit de 12 poses (durées en 1/60 s) pour dessiner une attaque
  sauver_gif(images, durees, chemin, echelle)
En ligne de commande :
  python3 style64.py appliquer entree.png sortie.png [droite|gauche] [ligne_hanche]
  python3 style64.py rampe '#3c8a3a' 5
"""
import sys, colorsys
from PIL import Image

def _hex(c): return '#%02x%02x%02x' % tuple(int(round(v)) for v in c[:3])
def _rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# Décalage de teinte mesuré (degrés gagnés en allant de l'ombre la plus sombre au reflet)
def _decalage(teinte):
    if teinte < 50 or teinte >= 330: return +12    # rouges, oranges, peaux, or : vers le jaune
    if teinte < 160: return -10                     # jaunes-verts : vers le jaune
    if teinte < 230: return -14                     # cyans, bleus : vers le cyan
    return +14                                      # violets : vers le rose

def _clarte(c):
    """Clarté perçue (OKLab, 0 à 1) d'une couleur RVB entre 0 et 1."""
    r, g, b = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    l = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3)
    m = (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3)
    s = (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3)
    return .2104542553 * l + .793617785 * m - .0040720468 * s

def _au_ton(h, s, clarte):
    """Couleur de teinte h qui atteint la clarté voulue ; si elle est déjà au plus vif, on la désature."""
    vif = _clarte(colorsys.hsv_to_rgb(h, s, 1)) >= clarte
    a, b = 0., 1. if vif else s
    for _ in range(24):
        m = (a + b) / 2; c = _clarte(colorsys.hsv_to_rgb(h, s, m) if vif else colorsys.hsv_to_rgb(h, m, 1))
        if (c < clarte) == vif: a = m
        else: b = m
    return colorsys.hsv_to_rgb(h, s, a) if vif else colorsys.hsv_to_rgb(h, a, 1)

def rampe(base, n=5):
    """n tons du plus sombre (contour) au reflet, à pas de clarté perçue égaux. La couleur donnée est près du milieu."""
    r, g, b = [v / 255 for v in _rgb(base)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    d = _decalage(h * 360) / 360
    milieu = _clarte((r, g, b)); bas, haut = min(.34, max(.18, milieu - .28)), min(.95, milieu + .27)
    if 10 <= h * 360 <= 35 and .15 < s < .55 and v > .6: haut = min(haut, .89)      # peau : le reflet reste rosé (GUIDE-STYLE.md, section 2)
    out = []
    for i in range(n):
        t = i / (n - 1)                  # 0 = ombre profonde, 1 = reflet
        hh = (h + d * (t - 0.5)) % 1
        ss = min(1, max(0, s + 0.25 * (0.5 - t)))    # ombres plus saturées, reflets moins (mesuré : -0,2)
        out.append(_hex([c * 255 for c in _au_ton(hh, ss, bas + (haut - bas) * t)]))
    return out

def _luma(c): return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]

def contour_selectif(img, regard='droite', seuil_noir=40):
    """Remplace le contour extérieur sombre par une version foncée de la matière voisine.
    Côté lumière (haut et côté du regard) : un ton plus clair. Jamais de noir pur."""
    im = img.convert('RGBA'); W, H = im.size; px = im.load()
    op = lambda x, y: 0 <= x < W and 0 <= y < H and px[x, y][3] > 0
    avant = 1 if regard == 'droite' else -1
    bord = [(x, y) for y in range(H) for x in range(W) if op(x, y) and
            any(not op(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    bset = set(bord); cache = {}; ref = {}; out = im.copy(); o = out.load()
    taches = []
    for x, y in bord:
        c = px[x, y]
        if _luma(c) > seuil_noir: continue              # déjà un contour coloré : on garde
        voisin = None
        for r in (1, 2, 3):
            cand = [px[x + dx, y + dy][:3] for dx in range(-r, r + 1) for dy in range(-r, r + 1)
                    if op(x + dx, y + dy) and (x + dx, y + dy) not in bset and _luma(px[x + dx, y + dy]) > seuil_noir]
            if cand: voisin = max(set(cand), key=cand.count); break
        if voisin is None: continue
        h, s, v = colorsys.rgb_to_hsv(*[q / 255 for q in voisin])
        mat = 'neutre' if s < 0.2 else round(h * 12) % 12          # matière = famille de teinte
        lumiere = (not op(x, y - 1)) or (not op(x + avant, y))
        taches.append((x, y, mat, lumiere, voisin))
    # référence de chaque matière = sa couleur la plus fréquente le long du bord
    ref = {}
    for m in {t[2] for t in taches}:
        cs = [t[4] for t in taches if t[2] == m]
        ref[m] = colorsys.rgb_to_hsv(*[q / 255 for q in max(set(cs), key=cs.count)])
    for x, y, mat, lumiere, _ in taches:
        cle = (mat, lumiere)
        if cle not in cache:
            h0, s0, v0 = ref[mat]
            vv = max(0.18, v0 * (0.62 if lumiere else 0.36))
            ss = min(1, s0 * 1.1 + (0.05 if lumiere else 0.15))
            cache[cle] = tuple(int(q * 255) for q in colorsys.hsv_to_rgb(h0, ss, vv)) + (255,)
        o[x, y] = cache[cle]
    return out

def attente(img, hanche):
    """4 poses d'attente mesurées : le haut du corps descend de 0, 1, 2, 1 px, les pieds restent fixes.
    Les pointes (cheveux, cape) suivent avec une image de retard grâce au décalage par ligne."""
    im = img.convert('RGBA'); W, H = im.size
    poses = []
    for k in (0, 1, 2, 1):
        f = Image.new('RGBA', (W, H))
        f.paste(im.crop((0, hanche, W, H)), (0, hanche))
        haut = im.crop((0, 0, W, hanche))
        f.alpha_composite(haut, (0, k))
        poses.append(f)
    return poses

def ombre(img, opacite=90):
    im = img.convert('RGBA'); W, H = im.size
    xs = [x for y in range(H - 8, H) for x in range(W) if im.getpixel((x, y))[3]]
    ys = [y for y in range(H) for x in range(W) if im.getpixel((x, y))[3]]
    if not xs: return Image.new('RGBA', (W, H))
    from PIL import ImageDraw
    sh = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(sh)
    cx = (min(xs) + max(xs)) // 2; w = max(10, (max(xs) - min(xs)) // 2 + 4); y = max(ys)
    d.ellipse((cx - w, y - 2, cx + w, y + 2), fill=(20, 10, 30, opacite))
    return sh

# Gabarit d'attaque d'un commun (médianes mesurées : 12 poses, ~83/60 s = 1,4 s)
ATTAQUE = [
    (6,  'garde : pose d\'attente 1'),
    (4,  'anticipation : recul du buste, arme ramenée en arrière'),
    (4,  'armé : arme levée ~13 px au-dessus de la tête, genoux fléchis ~5 px'),
    (18, 'TENU : pose armée maximale (lisibilité)'),
    (3,  'départ du coup : buste projeté vers l\'avant'),
    (2,  'coup : arme au plus loin, ~20 px devant la silhouette de repos'),
    (18, 'TENU : impact (ici les dégâts tombent ; un effet lumineux en couche séparée)'),
    (6,  'rebond : arme qui continue sa course vers le bas'),
    (4,  'suivi : recul d\'un pixel'),
    (4,  'retour : arme qui remonte'),
    (8,  'retour : pose intermédiaire vers la garde'),
    (12, 'garde (fin tenue, enchaîne sur l\'attente)'),
]

def sauver_gif(images, durees_ticks, chemin, echelle=4, fond=(40, 38, 52)):
    fr = []
    for im in images:
        b = Image.new('RGBA', im.size, fond + (255,)); b.alpha_composite(im)
        fr.append(b.convert('RGB').resize((im.width * echelle, im.height * echelle), Image.NEAREST))
    fr[0].save(chemin, save_all=True, append_images=fr[1:], duration=[int(d * 1000 / 60) for d in durees_ticks], loop=0)

if __name__ == '__main__':
    if sys.argv[1] == 'rampe':
        print(' '.join(rampe(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5)))
    elif sys.argv[1] == 'appliquer':
        im = Image.open(sys.argv[2]); regard = sys.argv[4] if len(sys.argv) > 4 else 'droite'
        contour_selectif(im, regard).save(sys.argv[3])
