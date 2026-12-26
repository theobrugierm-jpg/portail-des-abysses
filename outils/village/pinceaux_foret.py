# Pinceaux du style « forêt » (Combe-aux-Hêtres) : palettes, textures (bardeaux, chaume, pierre, colombages),
# fenêtres, portes, toits et arbres. Pixels fins : un bâtiment fait 50 à 120 px de large, un personnage 12 px de haut.
# Lumière : matin de printemps, soleil venant de la gauche. Chaque sprite a son origine (0, 0) au pied de la façade, au centre.
import numpy as np, random, math
from PIL import Image, ImageDraw


def hexa(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def rampe(txt): return np.array([hexa(c) for c in txt.split()], np.uint8)     # du plus sombre au plus clair


ENCRE = hexa('2e1c26')
R = {
    'tuile':   rampe('4a1f24 6e2c2a 93402f b35838 cd7446 e39a5e'),
    'brune':   rampe('38222a 543330 714638 8d5d43 a97a55 c69b6e'),
    'chaume':  rampe('4f3626 755030 9a6f3c b98d4b d3ab61 e9cb86'),
    'ardoise': rampe('272b3e 383f56 4c566e 647086 8290a0 a6b2b8'),
    'mousse':  rampe('2f4529 45612f 618039 7f9c45 a0b656 c2ce74'),
    'crepi':   rampe('8a6654 ac8567 cba681 e2c49a f0dab3 faecca'),
    'ocre':    rampe('7a4a34 9d6540 bd834e d49f64 e5b97e f1d19d'),
    'rose':    rampe('7d4c49 a06a5c c08a74 d7a88c e7c2a5 f3d9bf'),
    'pierre':  rampe('4b434c 675d62 84797a a09590 bab0a5 d3cabb'),
    'bois':    rampe('35211f 50322a 6e4734 8b5f42 a87b54 c59b6f'),
    'poutre':  rampe('2f1d1e 432a26 5a392e 704a38 875d45 9d7355'),
    'neuf':    rampe('6b4527 916336 b58446 d2a55c e7c37e f6dda3'),
    'herbe':   rampe('2f5a3c 3f7443 559049 70a850 91c05c b9d878'),
    'chemin':  rampe('6b4a38 876046 a37a58 bb946c cfac82 e0c49c'),
    'pave':    rampe('5b4b4b 77645d 937e70 ab9784 c1ae98 d6c6af'),
    'eau':     rampe('24587a 2f7494 4293ab 62b1bd 92cfcd d2efe6'),
    'labour':  rampe('3e2823 553529 6d4632 86593e 9f704d b78a62'),
    'or':      rampe('6e3f1c 9a5c1f c58227 e2a637 f2c653 fce28b'),
    'hetre':   rampe('214a30 316a39 4a8a41 6dab4b 99c95e cbe58a'),
    'tendre':  rampe('2f5a30 477d38 67a044 8dbf52 b6d96c dff0a0'),
    'fonce':   rampe('183c30 235438 346f40 4c8a48 6fa653 9cc36c'),
    'pourpre': rampe('3a1c30 58293c 7a3a48 9c5352 bd755f dba07c'),
    'blanc':   rampe('80688c b08fae d6b6c8 eed6dc fae9e8 fffaf4'),
    'rosee':   rampe('843c64 b05880 d57c9e ec9fb8 f8c3d0 fee4e6'),
    'sapin':   rampe('16342f 20483c 2e5f49 407856 5a9264 82ae78'),
    'lierre':  rampe('21432a 316033 467c3c 619a46 86b656 b0d070'),
}
LUEUR = [hexa(c) for c in ('b8602a', 'e8973a', 'ffc65a', 'ffe79c')]
VOLETS = {'vert': rampe('2f4a3a 41664c 5a8560'), 'bleu': rampe('2e4460 44648a 6488ac'),
          'rouge': rampe('5e2428 85353a a94f48'), 'jaune': rampe('8a5a22 b98232 d9a84a'), 'bois': rampe('50322a 6e4734 8b5f42')}
FLEURS = [hexa(c) for c in ('d8455a', 'f28a9a', 'f6d050', 'f4ece0', 'b86ac0')]


def alea(a, b, g=0):
    """Hasard stable par case (a, b), entre 0 et 1 (tableaux ou nombres)."""
    a = np.asarray(a).astype(np.int64); b = np.asarray(b).astype(np.int64)
    n = (a * 374761393 + b * 668265263 + g * 1442695) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535.0


def tons(r, v):
    """Valeur 0..1 -> couleur de la rampe."""
    r = R[r] if isinstance(r, str) else r
    return r[np.clip((np.asarray(v) * len(r)).astype(int), 0, len(r) - 1)]


class Toile:
    def __init__(s, w, h, ox=None, oy=None):
        s.w, s.h = w, h; s.ox = w // 2 if ox is None else ox; s.oy = h - 12 if oy is None else oy
        s.a = np.zeros((h, w, 4), np.uint8)
        s.Y, s.X = np.mgrid[0:h, 0:w]; s.X = s.X - s.ox; s.Y = s.Y - s.oy
        s.fumees, s.lueurs = [], []            # points (x, y) et (x, y, force)

    def peindre(s, m, c):
        c = np.asarray(c, np.uint8)
        s.a[m, :3] = c[m] if c.ndim == 3 else c
        s.a[m, 3] = 255

    def poly(s, pts):
        im = Image.new('1', (s.w, s.h)); ImageDraw.Draw(im).polygon([(round(x + s.ox), round(y + s.oy)) for x, y in pts], fill=1)
        return np.array(im)

    def boite(s, x0, y0, x1, y1): return (s.X >= x0) & (s.X <= x1) & (s.Y >= y0) & (s.Y <= y1)
    def rect(s, x0, y0, x1, y1, c): s.peindre(s.boite(x0, y0, x1, y1), c)
    def pt(s, x, y, c):
        X, Y = int(x + s.ox), int(y + s.oy)
        if 0 <= X < s.w and 0 <= Y < s.h: s.a[Y, X] = (*[int(v) for v in c[:3]], 255)

    def ligne(s, x0, y0, x1, y1, c, ep=1):
        im = Image.new('1', (s.w, s.h)); ImageDraw.Draw(im).line([(x0 + s.ox, y0 + s.oy), (x1 + s.ox, y1 + s.oy)], fill=1, width=ep)
        s.peindre(np.array(im), c)

    def ombrer(s, m, k, vers=(38, 38, 84)):
        """Assombrit vers le bleu-violet (ombres du matin)."""
        m = m & (s.a[..., 3] > 0); c = s.a[m, :3].astype(int)
        s.a[m, :3] = (c * (256 - int(k * 256)) + np.array(vers) * int(k * 256)) >> 8

    def contour(s, c=ENCRE):
        al = s.a[..., 3] > 0; n = np.zeros_like(al)
        n[1:] |= al[:-1]; n[:-1] |= al[1:]; n[:, 1:] |= al[:, :-1]; n[:, :-1] |= al[:, 1:]
        n &= ~al; s.a[n] = (*c, 255); return s

    def coller(s, t, dx, dy):
        """Colle une autre toile, son origine placée en (dx, dy)."""
        x, y = s.ox + dx - t.ox, s.oy + dy - t.oy
        im = Image.fromarray(s.a); im.paste(Image.fromarray(t.a), (x, y), Image.fromarray(t.a[..., 3])); s.a = np.array(im)
        s.fumees += [(a + dx, b + dy, *r) for a, b, *r in t.fumees]; s.lueurs += [(a + dx, b + dy, f) for a, b, f in t.lueurs]

    def img(s): return Image.fromarray(s.a)


# ---------------- murs ----------------
def mur_pierre(t, m, g=0, clair=0.0, r='pierre'):
    lig = np.floor_divide(t.Y, 4); dec = (alea(lig, 0, g) * 7).astype(int)
    col = np.floor_divide(t.X + dec, 7); u = np.mod(t.X + dec, 7); v = np.mod(t.Y, 4)
    val = 0.52 + clair + (alea(lig, col, g) - .5) * .36 + np.where(v == 0, .12, 0) - np.where((v == 3) | (u == 6), .3, 0)
    t.peindre(m, tons(r, val))


def mur_crepi(t, m, teinte='crepi', g=0):
    val = 0.70 + (alea(t.X // 3, t.Y // 2, g) - .5) * .14 + (alea(t.X, t.Y, g) > .94) * -.14
    t.peindre(m, tons(teinte, val))


def mur_planches(t, m, g=0, r='bois', horiz=True):
    A, B = (t.Y, t.X) if horiz else (t.X, t.Y)
    lig = np.floor_divide(A, 4); v = np.mod(A, 4)
    val = .5 + (alea(lig, B // 17, g) - .5) * .25 + np.where(v == 0, .14, 0) - np.where(v == 3, .28, 0) - (alea(B // 3, lig * 4 + v, g) > .9) * .12
    t.peindre(m, tons(r, val))


def poutre(t, x0, y0, x1, y1):
    if x0 == x1 or y0 == y1:
        t.rect(min(x0, x1), min(y0, y1), max(x0, x1) + (x0 == x1), max(y0, y1) + (y0 == y1), R['poutre'][2])
        if x0 == x1: t.rect(x0, min(y0, y1), x0, max(y0, y1), R['poutre'][3])
        else: t.rect(min(x0, x1), y0, max(x0, x1), y0, R['poutre'][3])
    else: t.ligne(x0, y0, x1, y1, R['poutre'][2], 2)


def colombage(t, x0, x1, y0, y1, g=0, pas=11, croix='x'):
    """Ossature bois : poteaux, sablières et écharpes entre y0 (haut) et y1 (bas)."""
    n = max(2, round((x1 - x0) / pas)); xs = [round(x0 + (x1 - 1 - x0) * i / n) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(xs, xs[1:])):
        if croix == 'x' and (i == 0 or i == n - 1):
            if i == 0: poutre(t, a + 2, y1, b, y0 + 1)
            else: poutre(t, a + 1, y0 + 1, b, y1)
    for x in xs: poutre(t, x, y0, x, y1)
    poutre(t, x0, y0, x1, y0); poutre(t, x0, y1, x1, y1)


def mur(t, x0, x1, y0, y1, genre='crepi', g=0, pas=11, croix='x'):
    m = t.boite(x0, y0, x1, y1)
    if genre == 'pierre': mur_pierre(t, m, g)
    elif genre == 'planches': mur_planches(t, m, g)
    elif genre == 'rondins': mur_planches(t, m, g, 'brune')
    else:
        mur_crepi(t, m, genre, g); colombage(t, x0, x1, y0, y1 - 1, g, pas, croix)
    w = x1 - x0                                            # le mur s'assombrit vers la droite
    t.ombrer(t.boite(x1 - w // 7, y0, x1, y1), .16)


def soubassement(t, x0, x1, h=5, g=0): mur_pierre(t, t.boite(x0 - 1, -h, x1 + 1, 0), g)


def fenetre(t, x, y, w=6, h=7, volet=None, fleurs=False, eteinte=True, ronde=False):
    """(x, y) = coin haut gauche du vitrage."""
    P = R['poutre']
    t.rect(x - 1, y - 1, x + w, y + h, P[1]); t.rect(x - 2, y - 2, x + w + 1, y - 2, P[3])
    m = t.boite(x, y, x + w - 1, y + h - 1)
    if eteinte: t.peindre(m, tons(rampe('2c4058 3f5f7c 6a93a8 b4d8dc'), np.clip(.95 - np.mod((t.X - x) + (t.Y - y), 8) / 8 * .9, 0, .99)))
    else:
        d = np.abs(t.X - x - w / 2 + .5) / w + np.abs(t.Y - y - h * .55) / h
        t.peindre(m, tons(np.array(LUEUR, np.uint8), .98 - d * .75)); t.lueurs.append((x + w / 2, y + h / 2, 1.0))
    if w >= 5: t.rect(x + w // 2 - (w % 2 == 0), y, x + w // 2 - (w % 2 == 0), y + h - 1, P[2])
    t.rect(x, y + h // 2, x + w - 1, y + h // 2, P[2])
    if ronde:
        for a, b in ((x, y), (x + w - 1, y)): t.pt(a, b, P[1])
    t.rect(x - 2, y + h, x + w + 1, y + h, P[4])
    if volet:
        V = VOLETS[volet]
        for a in (x - 5, x + w + 1):
            t.rect(a, y - 1, a + 3, y + h - 1, V[1]); t.rect(a, y - 1, a, y + h - 1, V[2]); t.rect(a, y + h // 2, a + 3, y + h // 2, V[0])
            t.rect(a + 3, y - 1, a + 3, y + h - 1, V[0])
    if fleurs:
        t.rect(x - 2, y + h + 1, x + w + 1, y + h + 2, R['bois'][2])
        for i, xx in enumerate(range(x - 2, x + w + 2)):
            t.pt(xx, y + h, R['lierre'][2 + (i % 3)])
            if alea(xx, y, 5) > .42: t.pt(xx, y + h - (alea(xx, y, 6) > .5), FLEURS[int(alea(x, y, 3) * 4)])


def porte(t, x, w=8, h=14, r='bois', arc=True, y=0, lanterne=True):
    P = R['poutre']; m = t.boite(x, y - h, x + w - 1, y - 1)
    c = t.boite(x - 2, y - h - 2, x + w + 1, y - 1)
    if arc:
        k = (np.abs(t.X - x - w / 2 + .5) / (w / 2)) ** 2 * 3
        m &= t.Y >= y - h + k - .5; c &= t.Y >= y - h - 2 + k * .9 - .5
    t.peindre(c, tons('pierre', .55 + (alea(t.X // 2, t.Y // 3, 2) - .5) * .4))
    v = .52 + np.where(np.mod(t.X - x, 3) == 0, .14, 0) - np.where(np.mod(t.X - x, 3) == 2, .22, 0)
    t.peindre(m, tons(r, v))
    for yy in (y - h + 4, y - 4): t.rect(x, yy, x + w - 2, yy, P[0])
    t.pt(x + w - 2, y - h // 2, LUEUR[2])
    t.rect(x - 2, y, x + w + 1, y + 1, R['pierre'][4]); t.rect(x - 3, y + 2, x + w + 2, y + 2, R['pierre'][3])
    if lanterne:
        lx = x + w + 4; t.rect(lx, y - h, lx, y - h, P[0]); t.rect(lx - 1, y - h + 1, lx + 1, y - h + 3, LUEUR[2]); t.pt(lx, y - h + 2, LUEUR[3])
        t.rect(lx - 1, y - h + 4, lx + 1, y - h + 4, P[0]); t.lueurs.append((lx, y - h + 2, .8))


# ---------------- toits ----------------
def tex_toit(genre, u, v, g=0):
    """Valeur de texture (0..1). u = le long des rangs, v = distance depuis le faîte."""
    u = np.floor(u).astype(int); v = np.floor(v).astype(int)
    if genre == 'chaume':
        val = .55 + (alea(u, v // 7, g) - .5) * .34 + (alea(u // 2, v // 3, g + 1) - .5) * .2
        return val - np.where(v % 9 == 8, .2, 0) * (alea(u // 3, v // 9, g) > .25)
    if genre == 'lauze':                                  # dalles de pierre : rangs et largeurs irréguliers
        rang = v // 5; larg = 6 + (alea(rang, 3, g) * 4).astype(int); dec = u + (alea(rang, 5, g) * 9).astype(int); tu = dec // larg
        return .54 + (alea(rang, tu, g) - .5) * .42 + np.where(v % 5 == 0, .14, 0) - np.where(v % 5 == 4, .28, 0) - np.where(dec % larg == larg - 1, .16, 0)
    p, l = (4, 5) if genre != 'ardoise' else (3, 4)
    rang = v // p; dec = u + (rang % 2) * (l // 2) + g; tu = dec // l
    val = .56 + (alea(rang, tu, g) - .5) * .30
    return val + np.where(v % p == 0, .10, 0) - np.where(v % p == p - 1, .26, 0) - np.where(dec % l == l - 1, .13, 0)


def couvrir(t, m, genre, u, v, lum=0.0, g=0, mousse=.0):
    val = tex_toit(genre, u, v, g) + lum
    t.peindre(m, tons(genre, val))
    if mousse:                                            # plaques de mousse et pétales tombés
        n = alea(t.X // 5, t.Y // 4, g + 9) * .6 + alea(t.X // 2, t.Y // 2, g + 8) * .4
        mm = m & (n > 1 - mousse); t.peindre(mm, tons('mousse', val + .06))
        fe = m & (alea(t.X, t.Y, g + 4) > .992); t.peindre(fe, tons('blanc', .55 + alea(t.X, t.Y, 7) * .4))


def toit_long(t, x0, x1, ye, haut, genre='tuile', croupe=0, prof=None, sag=1.5, g=0, mousse=.12, deb=4):
    """Faîte parallèle à la façade. croupe > 0 = pans coupés sur les côtés."""
    a, b = x0 - deb, x1 + deb; prof = prof or haut * .72
    q = np.clip((t.X - a) / (b - a), 0, 1); creux = sag * (1 - (2 * q - 1) ** 2)
    yh = ye - haut + creux; yb = ye + creux * .5
    gch = a + croupe * (yb - t.Y) / haut; drt = b - croupe * (yb - t.Y) / haut
    m = (t.Y >= yh) & (t.Y <= yb) & (t.X >= gch) & (t.X <= drt)
    v = (t.Y - yh); couvrir(t, m, genre, t.X + 400, v, .06 - v / haut * .10, g, mousse)
    if croupe:                                            # petits triangles latéraux : soleil à gauche, ombre à droite
        mg = t.poly([(a, ye), (a, ye - prof), (a + croupe, ye - haut + 1)]) & ~m
        md = t.poly([(b, ye), (b, ye - prof), (b - croupe, ye - haut + 1)]) & ~m
        couvrir(t, mg, genre, t.Y + 400, t.X - a, .2, g + 1); couvrir(t, md, genre, t.Y + 400, b - t.X, -.2, g + 2)
    else:
        t.peindre(m & (t.X <= a + 1), R['poutre'][4]); t.peindre(m & (t.X >= b - 1), R['poutre'][2])
    faite = m & (t.Y < yh + 2); hx = np.mod(t.X, 6)
    t.peindre(faite, tons(genre, .84 - np.where(hx == 5, .4, 0) - np.where(t.Y >= yh + 1, .16, 0)))
    if genre == 'chaume':                                 # faîtage cousu
        t.peindre(m & (t.Y < yh + 5), tons(genre, .8 - np.where(np.mod(t.X + np.floor(t.Y - yh).astype(int), 4) == 0, .4, 0)))
    bord = m & (t.Y > yb - 1.01); t.peindre(bord, tons(genre, np.where(np.mod(t.X, 5) == 4, .02, .22)))
    s = (t.Y > yb) & (t.Y <= yb + 4) & (t.X >= x0) & (t.X <= x1); t.ombrer(s, .42)
    t.ombrer(s & (t.Y <= yb + 2), .25)
    return ye - haut


def toit_pignon(t, x0, x1, ye, pente, prof, genre='tuile', g=0, mousse=.12, deb=4):
    """Faîte vers le fond : deux versants, le gauche au soleil. La façade triangulaire est peinte par pignon()."""
    a, b, c = x0 - deb, x1 + deb, (x0 + x1) / 2; demi = (b - a) / 2
    d = np.abs(t.X - c); yf = ye - pente * (1 - d / demi)           # bord avant du toit
    m = (t.Y <= yf + 1) & (t.Y >= yf - prof) & (d <= demi)
    u = yf - t.Y + 400; val = d * 1.15
    couvrir(t, m & (t.X <= c), genre, u, val, .15, g, mousse); couvrir(t, m & (t.X > c), genre, u, val, -.13, g + 3, mousse)
    t.peindre(m & (d < 1.6), tons(genre, .88 - np.where(np.mod(t.Y, 6) == 5, .45, 0)))
    rive = (t.Y <= yf + 2) & (t.Y > yf - 2) & (d <= demi)
    t.peindre(rive & (t.X <= c), R['poutre'][4]); t.peindre(rive & (t.X > c), R['poutre'][3])
    t.peindre(rive & (t.Y > yf + 1), R['poutre'][1])
    om = (t.Y > yf + 2) & (t.Y <= yf + 5) & (t.X >= x0) & (t.X <= x1); t.ombrer(om, .4)
    return ye - pente


def pignon(t, x0, x1, ye, pente, genre='crepi', g=0, deb=4):
    c = (x0 + x1) / 2; demi = (x1 - x0) / 2 + deb
    m = (t.Y <= ye) & (t.Y >= ye - pente * (1 - np.abs(t.X - c) / demi)) & (t.X >= x0) & (t.X <= x1)
    if genre == 'pierre': mur_pierre(t, m, g)
    elif genre in ('planches', 'rondins'): mur_planches(t, m, g, 'bois' if genre == 'planches' else 'brune', False)
    else:
        mur_crepi(t, m, genre, g); a = t.a.copy(); c = int(c)
        poutre(t, c, int(ye - pente) + 3, c, ye); poutre(t, x0, ye - 1, x1, ye - 1)
        h = int(pente * .5); poutre(t, x0, ye - h, x1, ye - h)
        poutre(t, c - 9, ye - 1, c - 1, ye - h); poutre(t, c + 10, ye - 1, c + 2, ye - h)
        t.a[~m] = a[~m]


def lucarne(t, x, y, genre, w=10, g=0, volet=None):
    """Petite fenêtre de toit, (x, y) = milieu du bas."""
    mur_crepi(t, t.boite(x - w // 2, y - 9, x + w // 2, y), 'crepi', g)
    fenetre(t, x - 2, y - 8, 5, 6)
    toit_pignon(t, x - w // 2, x + w // 2, y - 9, 7, 6, genre, g, 0, 2)
    t.ombrer((np.abs(t.X - x - 3) <= w // 2 + 2) & (t.Y > y) & (t.Y <= y + 2), .3)


def cheminee(t, x, y, h=12, w=7, fume=True):
    m = t.boite(x, y - h, x + w - 1, y); mur_pierre(t, m, x + 60); t.ombrer(t.boite(x + w - 2, y - h, x + w - 1, y), .35)
    t.rect(x - 1, y - h - 2, x + w, y - h - 1, R['pierre'][4]); t.rect(x + w - 1, y - h - 2, x + w, y - h - 1, R['pierre'][2])
    t.rect(x + 1, y - h - 4, x + w - 2, y - h - 3, R['tuile'][2]); t.rect(x + 1, y - h - 4, x + 2, y - h - 3, R['tuile'][4])
    if fume: t.fumees.append((x + w // 2, y - h - 5))


def lierre(t, x0, y0, x1, y1, g=0, dens=.6, fleuri=False):
    """Plante grimpante, plus dense en bas, posée seulement sur ce qui est déjà peint."""
    n = alea(t.X // 4, t.Y // 4, g) * .55 + alea(t.X // 2, t.Y // 2, g + 1) * .45
    k = np.clip((t.Y - y0) / max(1, y1 - y0), 0, 1)
    m = t.boite(x0, y0, x1, y1) & (t.a[..., 3] > 0) & (n < dens * (.45 + .55 * k))
    t.peindre(m, tons('lierre', .25 + alea(t.X, t.Y, g + 2) * .6))
    if fleuri:
        f = m & (alea(t.X, t.Y, g + 3) > .84); t.peindre(f, FLEURS[g % 5])


# ---------------- petits objets ----------------
def tonneau(t, x, y):
    t.rect(x, y - 8, x + 6, y, R['bois'][3]); t.rect(x, y - 8, x + 1, y, R['bois'][4]); t.rect(x + 5, y - 8, x + 6, y, R['bois'][1])
    for yy in (y - 6, y - 2): t.rect(x, yy, x + 6, yy, R['ardoise'][2])
    t.rect(x + 1, y - 9, x + 5, y - 9, R['bois'][5])


def buches(t, x, y, n=7, rangs=3):
    """Tas de bois : bouts ronds et clairs."""
    for j in range(rangs):
        for i in range(n - j):
            a, b = x + i * 5 + j * 2 + (j % 2), y - 4 - j * 4
            t.rect(a, b, a + 4, b + 3, R['bois'][2]); t.rect(a + 1, b, a + 3, b + 3, R['neuf'][3 + (i * 7 + j) % 2]); t.rect(a, b + 1, a + 4, b + 2, R['neuf'][3])
            t.pt(a + 2, b + 1, R['neuf'][1]); t.pt(a + 2, b + 2, R['neuf'][1]); t.pt(a, b + 3, R['bois'][0]); t.pt(a + 4, b + 3, R['bois'][0])


def banc(t, x, y, w=14):
    t.rect(x, y - 5, x + w, y - 4, R['bois'][4]); t.rect(x, y - 3, x + w, y - 3, R['bois'][2])
    for a in (x + 1, x + w - 2): t.rect(a, y - 2, a + 1, y, R['bois'][1])


def caisse(t, x, y, plein=None):
    t.rect(x, y - 6, x + 9, y, R['bois'][3]); t.rect(x, y - 3, x + 9, y - 3, R['bois'][1]); t.rect(x, y - 6, x, y, R['bois'][1]); t.rect(x + 9, y - 6, x + 9, y, R['bois'][1])
    if plein is not None:
        for i in range(1, 9): t.rect(x + i, y - 8 + (i % 2), x + i, y - 7, plein[i % len(plein)])


# ---------------- arbres ----------------
def touffe(t, cx, cy, r, ramp, g, lum=0.0):
    """Boule de feuillage éclairée par la gauche, bord découpé en feuilles."""
    dx, dy = (t.X - cx) / r, (t.Y - cy) / (r * .86); d = np.sqrt(dx * dx + dy * dy)
    m = d < 1 - (alea(t.X // 2, t.Y // 2, g) > .55) * .17
    z = np.sqrt(np.clip(1 - d * d, 0, 1)); l = -.55 * dx - .62 * dy + .45 * z
    val = .40 + lum + l * .42 + (alea(t.X // 2, t.Y // 2, g + 5) - .5) * .20 + (alea(t.X, t.Y, g + 6) - .5) * .13
    t.peindre(m, tons(ramp, np.clip(val, 0, .999)))


def arbre(r=16, ramp='orange', g=0, tronc=10, large=1.0):
    """Hêtre : tronc gris lisse, couronne faite de touffes peintes de l'arrière vers l'avant."""
    rr = random.Random(g); H = int(r * 2.2 + tronc + 14); W = int(r * 2.9 * large + 12)
    t = Toile(W, H, W // 2, H - 5); cy = -tronc - r * .85
    ep = max(1, r // 7)
    m = (np.abs(t.X - np.sin(t.Y / 9 + g) * .8) <= ep + np.clip(t.Y + 3, 0, 4) * .7) & (t.Y <= 0) & (t.Y > cy)
    t.peindre(m, tons('pierre', .62 - (t.X + ep) / (2 * ep + 1) * .42 + (alea(t.X, t.Y // 3, g) - .5) * .15))
    n = int(9 + r * .7); T = []
    for i in range(n):
        an = i * 2.4 + rr.random() * .5; q = math.sqrt((i + .5) / n) * .70
        T.append((math.cos(an) * q * r * large, cy + math.sin(an) * q * r * .92, r * rr.uniform(.34, .5)))
    T.append((0, cy, r * .62)); T.sort(key=lambda p: p[1])
    # masse sombre du dessous puis touffes
    for x, y, q in T: touffe(t, x + 1, y + 2, q * 1.08, ramp, g, -.34)
    for i, (x, y, q) in enumerate(T):
        touffe(t, x, y, q, ramp, g + i, -.10 + .20 * (cy + r - y) / (2 * r) - .10 * x / r)
    ombre = R[ramp][0] if isinstance(ramp, str) else ramp[0]
    return t.contour(tuple(int(v * .62) for v in ombre))


def sapin(h=40, g=0):
    t = Toile(h, h + 14, h // 2, h + 8); t.rect(-1, -6, 1, 0, R['bois'][1])
    y = -4; et = max(4, h // 8); w = h * .30
    for i in range(et):
        ht = h / et * 1.5; bas = y - i * h / et * .93; l = w * (1 - i / (et + .6)) + 2
        k = (bas - t.Y) / ht; m = (k >= 0) & (k <= 1) & (np.abs(t.X) <= l * (1 - k) + .5 - (alea(t.X // 2, i, g) > .5) * 1.5 * (k < .2))
        t.peindre(m, tons('sapin', .5 - t.X / l * .28 + k * .15 - (k < .18) * .3 + (alea(t.X, t.Y // 2, g) - .5) * .25))
    return t.contour(hexa('10201f'))


def buisson(r=7, ramp='lierre', g=0, baies=None):
    t = Toile(r * 3 + 6, r * 2 + 8, None, r * 2 + 3); rr = random.Random(g)
    for i in range(5): touffe(t, rr.uniform(-.7, .7) * r, -r * .7 + rr.uniform(-.3, .3) * r, r * rr.uniform(.5, .75), ramp, g + i, 0)
    if baies is not None:
        t.peindre((t.a[..., 3] > 0) & (alea(t.X, t.Y, g + 11) > .9), baies)
    return t.contour(tuple(int(v * .62) for v in R[ramp][0]))


# ---------------- habitants ----------------
def habitant(robe='85353a', cheveux='5a392e', peau='eec39a', jupe=False, tablier=None, chapeau=None, dos=False):
    t = Toile(18, 24, 8, 19); c = hexa(robe); s = tuple(int(v * .72) for v in c); q = hexa(cheveux); p = hexa(peau)
    if jupe:
        for i in range(4): t.rect(-2 - (i > 1), -4 + i, 2 + (i > 1), -4 + i, c)
        t.rect(2, -4, 2, -1, s)
    else:
        t.rect(-2, -4, 1, -1, R['bois'][1]); t.rect(0, -3, 0, -1, ENCRE)
    t.rect(-2, -8, 2, -5, c); t.rect(2, -8, 2, -5, s); t.rect(-3, -7, -3, -5, c); t.rect(3, -7, 3, -5, s)
    t.pt(-3, -4, p); t.pt(3, -4, p)
    if tablier: t.rect(-1, -6, 1, -2, hexa(tablier))
    t.rect(-2, -13, 2, -9, q)
    if not dos: t.rect(-1, -11, 2, -9, p); t.pt(0, -10, ENCRE); t.pt(2, -10, ENCRE)
    if chapeau: t.rect(-3, -13, 3, -12, hexa(chapeau)); t.rect(-1, -15, 1, -13, hexa(chapeau))
    return t


def poule(c='f4ece0', picore=False):
    t = Toile(12, 10, 5, 8); t.rect(-3, -4, 1, -2, hexa(c)); t.rect(-4, -5, -3, -3, hexa(c)); h = 3 if picore else 0; t.rect(1, -6 + h, 2, -3 + h // 2, hexa(c))
    t.pt(2, -7 + h, hexa('d8455a')); t.pt(3, -5 + h, LUEUR[1]); t.pt(-1, -1, LUEUR[1]); return t.contour()


def mouton(broute=0):
    """broute = de combien la tête descend vers l'herbe (0 à 4)."""
    t = Toile(20, 16, 9, 13)
    for x in (-5, -2, 2, 5): t.rect(x, -3, x, 0, ENCRE)
    m = ((t.X / 7.2) ** 2 + ((t.Y + 6) / 4.3) ** 2) < 1; t.peindre(m, tons(rampe('9a8a86 c4b6a6 e4d8c4 f7efde'), .62 - (t.Y + 6) * .09 + (alea(t.X // 2, t.Y // 2, 3) - .5) * .35))
    b = broute; t.rect(6, -9 + b, 9, -5 + b, R['bois'][1]); t.pt(8, -8 + b, hexa('f4ece0')); return t.contour()


def chien(c='a87b54', queue=0):
    t = Toile(18, 14, 8, 11); k = hexa(c)
    for x in (-4, -3, 2, 3): t.rect(x, -2, x, 0, tuple(int(v * .7) for v in k))
    t.rect(-5, -6, 3, -3, k); t.rect(3, -9, 6, -5, k); t.rect(3, -9, 3, -7, R['bois'][1]); t.pt(7, -6, ENCRE); t.pt(5, -8, ENCRE); t.rect(-6, -7, -6, -6, k); t.rect(-6 - queue, -9, -6 - queue, -8, k)
    return t.contour()


# ---------------- mouvement (scènes animées) ----------------
# P = phase de la boucle, de 0 à 1. Tout est périodique : la dernière image s'enchaîne avec la première.
def copie(t, a):
    n = Toile.__new__(Toile); n.__dict__.update(t.__dict__); n.a = a; return n


def onde(P, k=1, dec=0.0): return math.sin(2 * math.pi * (k * P + dec))


def pencher(t, force, bas=0):
    """Vent dans un arbre : le pied reste fixe, la cime se décale de `force` pixels, ligne par ligne."""
    y = np.arange(t.h) - t.oy; haut = max(1, -y[np.nonzero(t.a[..., 3].any(1))[0][0]] - bas)
    dec = np.rint(force * np.clip((-y - bas) / haut, 0, 1) ** 1.3).astype(int)
    x = np.arange(t.w)[None, :] - dec[:, None]; a = t.a[np.arange(t.h)[:, None], np.clip(x, 0, t.w - 1)]
    a[(x < 0) | (x >= t.w)] = 0; return copie(t, a)


def respirer(t, bas=-5):
    """Un pixel de tassement au-dessus de la taille : un personnage qui respire ou qui travaille."""
    a = t.a.copy(); k = t.oy + bas; a[1:k + 1] = t.a[:k]; a[0] = 0; return copie(t, a)
