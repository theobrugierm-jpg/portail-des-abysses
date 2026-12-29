"""« L'entraînement » : Samson fait travailler son petit frère Tobie, un soir, dans une cour d'armes d'Ardance (hors histoire). Refonte du duel d'essai de ../combat/essai_duel.py.
Usage : python3 entrainement.py SORTIE            -> film muet film.mp4 (×4), affiche.png, chapitres.json
        python3 entrainement.py SORTIE 11330+2 …  -> planche de contrôle controle.png : ces instants de l'action (+ n images)
Le son vient de bruits.py, qui lit les mêmes instants dans partition.py."""
import json, math, os, random, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import partition as Q, acteurs_cour as A, cour_armes as D
sys.path.insert(0, os.path.join(D.ICI, '..', 'combat'))
import essai_impact as EI, regards as RG, duel_crepuscule as DU
C, S, T = Q.C, Q.S, Q.T; SOL = D.SOL; LV, HV = 400, 225; TABLE = Q.TABLE; entre, lisse = Q.entre, Q.lisse
SUITE = True                                                   # la suite de trois dessins (sombre, clair, couleur) sur le grand coup


# ------------------------------------------------------------------ caméra : elle suit le milieu du duel avec un peu de retard
def _camera():
    r, c = [], 176.
    for t, _ in TABLE:
        xs, xt = S.x(t)[0], T.x(t)[0]; v = (xs + xt) / 2 - 200
        if t < Q.MARCHE + 300: v = 196
        if Q.CHOC < t < Q.VA: v = (xs + xt) / 2 - 178
        if t > Q.VA: v = 236
        c += (min(max(v, 0), D.LARGE - LV) - c) * (.11 if t > 60 else 1) * (.55 if t > Q.VA or t < Q.SALUT else 1); r.append(c)
    return r
CAM = _camera()


# Deux tailles de plan, toujours en pixels entiers : large (400 x 225, agrandi 4 fois) et rapproché (320 x 180, agrandi 5 fois). On passe de l'un à l'autre par une coupe franche, jamais par un zoom.
PRES = [(Q.MOT1 - 100, Q.PAGE + 500, 0), (Q.SALUT + 60, Q.CONCENTRE - 100, None), (Q.ELAN3 - 60, Q.EVEIL - 60, None), (Q.SAISIT - 500, Q.RIT + 300, None)]
def cadre(t, xs=0):
    for a, b, c in PRES:
        if a <= t < b: return True
    return False


# ------------------------------------------------------------------ lettres 5x7 et bulles
G = {}
def _l(s, *t):
    for c, g in zip(s, t): G[c] = g.split('/')
_l('acdefghijlmnopqrstuv', '//.XX/...X/.XXX/X..X/.XXX', '//.XX/X/X/X/.XX', '...X/...X/.XXX/X..X/X..X/X..X/.XXX', '//.XX/X..X/XXXX/X/.XXX', '.XX/X/XXX/.X/.X/.X/.X', '//.XXX/X..X/X..X/.XXX/...X/.XX', 'X/X/XXX/X..X/X..X/X..X/X..X', 'X//X/X/X/X/X', '..X//..X/..X/..X/X.X/.X', 'X/X/X/X/X/X/X', '//XXXX/X.X.X/X.X.X/X.X.X/X.X.X', '//XXX/X..X/X..X/X..X/X..X', '//.XX/X..X/X..X/X..X/.XX', '//XXX/X..X/X..X/XXX/X/X', '//.XXX/X..X/X..X/.XXX/...X/...X', '//X.X/XX/X/X/X', '//.XX/X/.X/..X/XX', '.X/.X/XXX/.X/.X/.X/..X', '//X..X/X..X/X..X/X..X/.XXX', '//X.X/X.X/X.X/X.X/.X')
_l('OJTSMEA', '.XXX/X...X/X...X/X...X/X...X/X...X/.XXX', '...X/...X/...X/...X/...X/X..X/.XX', 'XXXXX/..X/..X/..X/..X/..X/..X', '.XXX/X/X/.XX/...X/...X/XXX', 'X...X/XX.XX/X.X.X/X.X.X/X...X/X...X/X...X', 'XXXX/X/X/XXX/X/X/XXXX', '.XX/X..X/X..X/XXXX/X..X/X..X/X..X')
_l('?.-', '.XX/X..X/...X/..X/.X//.X', '//////X', '////XXX')
ACC = {'ê': ('e', '^'), 'é': ('e', '/'), 'è': ('e', '`')}; MARQUE = {'^': ((1, 0), (2, 0), (0, 1), (3, 1)), '/': ((2, 0), (1, 1)), '`': ((1, 0), (2, 1))}
def largeur(l): return sum(3 if c == ' ' else max(len(q) for q in G[ACC.get(c, (c,))[0]]) + 1 for c in l) - 1
def bulle(v, lignes, cx, cy, vers, age, duree, x0=0, x1=LV, y0=0):
    """Bulle claire au-dessus de celui qui parle, jamais sur un visage. Elle s'ouvre en trois images et se referme en deux."""
    if not 0 <= age < duree: return
    w = max(map(largeur, lignes)); k = .6 if age < 34 else 1.1 if age < 90 else 1 if duree - age > 50 else .7; hw, hh = (w / 2 + 8) * k, (len(lignes) * 11 / 2 + 5) * k; cx = min(x1 - 8 - hw, max(x0 + 8 + hw, cx)); cy = max(cy, y0 + hh + 4); im = Image.new('1', (LV, HV)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 5, fill=1); bx = min(cx + hw - 9, max(cx - hw + 9, vers[0])); d.polygon([(bx - 4, cy + hh - 2), (bx + 4, cy + hh - 2), (bx + (vers[0] - bx) * .5, min(vers[1], cy + hh + 8))], fill=1)
    m = np.array(im); g = nd.binary_dilation(m); v[g] = (34, 20, 34); v[m] = (255, 244, 222)
    if age < 34 or duree - age <= 50: return
    for i, l in enumerate(lignes):
        x, y = round(cx - largeur(l) / 2), round(cy - len(lignes) * 11 / 2 + 2 + 11 * i)
        for ch in l:
            if ch == ' ': x += 3; continue
            b, a = ACC.get(ch, (ch, None)); g = G[b]
            for i_, j_ in [(i_, j_) for j_, q in enumerate(g) for i_, c in enumerate(q) if c == 'X'] + ([(i_, j_ - 1) for i_, j_ in MARQUE[a]] if a else []): C._pt(v, x + i_, y + j_, (52, 26, 40))
            x += max(map(len, g)) + 1


# ------------------------------------------------------------------ les regards : les deux frères, la tête à sa vraie largeur
SAMSON_R = dict(peau=('f6cba6', 'dc9068', 'b86044', '80382e'), iris=('6a2408', 'c05a0c', 'ffa028', 'fff09a'), poil=('5a140a', '96280c', 'd8521a', 'ff9a3a'), cil='1a080a', soleil=1); VIFS = {'s': '1c0612 3c0c14 74201c c04a22 ffb648', 't': '0e0818 1c1030 34183e 5e2650 c85a4c'}; _RG = {}
def _tete(c, g, cote):
    """Une bande de regard découpée : épis courts sur les bords, transparente autour."""
    b = RG.bande(c, False, g); b = b[:, ::-1] if cote else b; h, l = b.shape[:2]; N = 640; m = l // 2; yy, x = np.mgrid[0:h, 0:N]; w = x - N // 2; q = np.abs(w).astype(float); poil = np.array([RG.hexa(v)[:3] for v in c['poil']], float) * (.97, .9, .95)
    r = np.zeros((h, N, 4), np.uint8); k = q < m; r[k] = b[yy[k], (w + m)[k]]; p1, p2 = (17., 15.) if not cote else (22., 19.); dent = lambda y, p: (y / p) % 1
    bord = np.where(w < 0, 117 + yy * .13 + 15 * dent(yy + 5, p1) ** 1.6, 116 + yy * .13 + 15 * dent(yy + 12, p2) ** 1.6); t = q < bord; z = t & (q > 104 + yy * .30); d = np.where(w < 0, dent(yy + 5, p1), dent(yy + 12, p2)); r[z, :3] = poil[np.digitize(d + (q - 118) / 60, (.22, .58, .98))][z]
    r[..., 3] = t * 255; e = t & ~nd.binary_erosion(np.pad(t, 2, mode='edge'), iterations=2)[2:-2, 2:-2]; r[e, :3] = (30, 10, 14); return r
def _vif(n, age, h=66, N=640):
    y, x = np.mgrid[0:h, 0:N]; s = 1 if n == 's' else -1; v = np.zeros((h, N))
    for ep, lg, vi, f in ((6, 420, .5, .82), (3, 300, 1., .86), (1, 240, 1.7, 1.)):
        j = y // ep; rd = np.random.RandomState((7 if s > 0 else 19) + ep); k = h // ep + 1; dec, per = rd.rand(k)[j], (lg * (.7 + .9 * rd.rand(k)))[j]; u = ((x + s * age * vi) / per + dec) % 1; u = u if s > 0 else 1 - u; v = np.maximum(v, f * (rd.rand(k)[j] < .5) * np.where(u < .55, 1 - u / .55, 0))
    d = np.clip((np.abs(x - N // 2) - 120) / 210, 0, 1); return np.array([RG.hexa(c)[:3] for c in VIFS[n].split()], float)[np.digitize(v * .92 + .12 * (1 - d) ** 2 + ((x + y) % 2) * .02, (.14, .38, .64, .90))]
def regards(a, age):
    if not _RG:
        _RG.update(s=_tete(SAMSON_R, 6, True), t=_tete(RG.TOBIE, 4, False)); s = _RG['s']                    # la coupure toute fraîche, sur la joue de Samson
        for i in range(17): x, y = 320 + 58 + i, 57 - i // 3; s[y, x, :3] = (190, 26, 34); s[y + 1, x, :3] = (118, 14, 26)
        for j in range(5): s[58 + j, 320 + 66, :3] = (190, 26, 34)
    du = Q.DYEUX; e = min(1, age / 170); s = max(0, min(1, (age - du + 130) / 130)); g = ((1 - e) ** 2 + s ** 2) * 640; k = min(1, age / 120) * (1 - s); a *= 1 - k * np.array((.66, .7, .54)); yy, xx = np.mgrid[0:HV, 0:LV]
    for n, y0, sens in (('s', 34, -1), ('t', 122, 1)):
        im = _vif(n, age); m = _RG[n][..., 3] > 0; im[m] = _RG[n][m][:, :3]
        if (n == 's' and 760 < age < 880) or (n == 't' and 1060 < age < 1180): _paupieres(im, SAMSON_R if n == 's' else RG.TOBIE)
        der = round(sens * (g - age * .007)); v = np.floor(yy - y0 + .035 * (xx - LV / 2)).astype(int); u = xx - der + 120; m = (v >= 0) & (v < 66) & (u >= 0) & (u < 640); a[m] = im[v[m], u[m]]; b = ((v == -1) | (v == 66) | (v == -2) | (v == 67)) & (u >= 0) & (u < 640); a[b] = (255, 214, 140) if n == 's' else (238, 122, 84)
def _paupieres(im, c):
    """Clignement : l'œil entier se ferme, il ne reste que le trait des cils."""
    yy, xx = np.mgrid[0:66, 0:640]
    for s in (1, -1):
        x = (xx - 320 + s * 52) * s; m = (np.hypot((x + 2) / 30., (yy - 37) / 13.) < 1); im[m] = RG.hexa(c['peau'][0])[:3]; b = m & (np.abs(yy - 43 + ((x + 2) / 11.) ** 2) < 1.6); im[b] = RG.hexa(c['cil'])[:3]


# ------------------------------------------------------------------ feu sur les lames, ondes, traînées
def feu_lame(a, x, y, rep, r, f, long=None, k0=4):
    """Des flammes qui naissent tout le long de la lame et montent. f : force ; long : jusqu'où la lame a pris feu."""
    if f <= 0: return
    n = int((long or rep['long']) - k0)
    for i in range(0, n):
        px, py = x + rep['garde'][0] + (k0 + i) * rep['dir'][0], y + rep['garde'][1] + (k0 + i) * rep['dir'][1]; u = i / max(1, n); b = float(D.bruit(np.array(i / 3.2), np.array(r * .013 + i * .1), 5)); h = (2 + 10 * f * (.35 + .65 * u)) * (.35 + 1.1 * b); w = 1 + (f > .8 and .2 < u < .8)
        for j in range(int(h) + 1):
            v = j / max(1, h)
            for z in range(-w, w + 1) if v < .45 else range(-w + 1, w) if v < .75 else (0,): C._pt(a, px + z + 1.4 * math.sin(r / 60 + i * .5 + j * .5) * v, py - j + 1, C.FEU[5 if v < .18 else 4 if v < .36 else 3 if v < .6 else 2 if v < .82 else 1])


def trainee(a, t, cam, role, fin, duree=130, teintes=C.ACIER, sens=0, n=12, k0=13):
    """Traînée du fil de la lame, de l'armé jusqu'au point d'impact : sombre et tramée au départ, claire et pleine au bout. sens : 1 pour passer par le bas."""
    if not fin - 34 <= t < fin + duree: return
    act = A.tobie if role is T else A.samson; k = next(i for i in range(len(role.k) - 1, -1, -1) if fin >= role.k[i][0]); r1, r0 = act(role.k[k][1][0])[1], act(role.k[k - 1][1][-1])[1]; x0, x1 = role.x(fin - 90)[0], role.x(fin)[0]
    a0, a1 = math.atan2(r0['dir'][1], r0['dir'][0]), math.atan2(r1['dir'][1], r1['dir'][0]); d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi; d = d + 2 * math.pi if sens and d < 0 else d; e = entre(t, fin, fin + duree); p = []
    for i in range(n + 1): f = i / n; an = a0 + d * f; g = [r0['garde'][c] * (1 - f) + r1['garde'][c] * f for c in (0, 1)]; x = x0 + (x1 - x0) * f - cam + g[0]; y = SOL + g[1]; L = r1['long'] - 1; c, s = math.cos(an), math.sin(an); p.append((x + (k0 + 6 * (1 - f)) * c, y + (k0 + 6 * (1 - f)) * s, x + L * c, y + L * s))
    b = D.BAYER[np.arange(HV)[:, None] % 4, np.arange(LV)[None] % 4]
    for i in range(n):
        v = (i + 1) / n
        if v <= e * 1.05 + .15: continue
        im = Image.new('1', (LV, HV)); ImageDraw.Draw(im).polygon([p[i][:2], p[i][2:], p[i + 1][2:], p[i + 1][:2]], fill=1); a[np.array(im) & (b < (v - e * .6) * 1.15)] = teintes[min(len(teintes) - 1, 1 + int(3.6 * v))]


R_ = Q.reel; XC_, YC_ = Q.CHOCS[-1][2]; YC_ += SOL
FRONT = lambda q: 20 + 330 * (1 - math.exp(-max(0, q) / 330.))       # jusqu'où la vague de feu est allée, q ms après le choc
def vent(t, r):
    """Le souffle à l'endroit x : brise, puis coup de vent quand la vague passe."""
    base = .28 + .10 * math.sin(r / 1300.) + .30 * entre(t, Q.EVEIL, Q.EVEIL + 900) * (1 - entre(t, Q.APPEL, Q.SILENCE)) - .24 * entre(t, Q.SILENCE, Q.SILENCE + 150) * (t < Q.CHOC); q = r - R_(Q.CHOC) - 234
    def f(x):
        if t < Q.CHOC or q < 0: return base
        p = q - 330 * -math.log(max(.02, 1 - (max(0, abs(x - XC_)) - 20) / 330.)) if abs(x - XC_) > 20 else q
        return base + (1.9 * math.exp(-p / 620.) * (1 if x > XC_ else -.8) if p > 0 else 0)
    return f


def epee_volante(a, t, cam):
    """L'épée arrachée : elle tourne haut, retombe derrière le banc et se plante en vibrant. Rend sa place."""
    x0, y0 = XC_ + 14, YC_; x1, y1 = 543, SOL + 8; u = (t - Q.CHOC - 60) / (Q.PLANTE - Q.CHOC - 60)
    if u < 0: return
    if u < 1: x, y, an = x0 + (x1 - x0) * u, y0 + (y1 - 22 - y0) * u - 4 * 104 * u * (1 - u), -90 + (360 * 2 + 172) * u
    else: q = t - Q.PLANTE; x, y, an = x1, y1 - 22, 82 + 9 * math.exp(-q / 260.) * math.sin(q / 24.)
    n = 3 if u < 1 else 1
    for k in range(n - 1, -1, -1):                             # deux images fantômes derrière elle
        if k: v = max(0, u - .03 * k); xx, yy, aa = x0 + (x1 - x0) * v, y0 + (y1 - 22 - y0) * v - 416 * v * (1 - v), -90 + 892 * v
        else: xx, yy, aa = x, y, an
        for i, j, c in A.T.lame(round(aa) % 360):
            Y = yy + j
            if u >= 1 and Y > y1 - 1: continue
            if k: (i + j) % 2 or C._pt(a, xx + i - cam, Y, C.ACIER[2])
            else: C._pt(a, xx + i - cam, Y, np.minimum(255, np.array(c[:3]) * ((1.35, 1.2, 1.2) if u >= 1 else (1, .92, 1))))
    if u >= 1:
        q = t - Q.PLANTE; C.poussiere(a, x1 - cam, y1, q, 1, .7, 420, 3); C.poussiere(a, x1 - cam, y1, q, -1, .7, 420, 5); C.etincelles(a, x1 - cam, y1 - 1, q, -1.57, 12, 1.4, .16, 380, C.FEU, 4)


def eau(a, x, y, q, g, f=1.):
    """Gerbe d'eau : gouttes claires qui retombent dans la flaque."""
    if not 0 <= q < 620: return
    r = random.Random(g)
    for i in range(int(34 * f)):
        an = -math.pi * (.12 + .76 * r.random()); v = (.05 + .13 * r.random()) * f; px, py = x + math.cos(an) * v * q * 1.2, y + math.sin(an) * v * q + .00034 * q * q
        if py < y + 3: C._pt(a, px, py, (236, 214, 232) if i % 3 else (150, 128, 176)); q > 60 and C._pt(a, px, py + 1, (120, 98, 150))


def ombres(a, corps, cam, f=.6):
    """Ombre couchée vers l'avant : les feux sont derrière."""
    h = np.zeros((HV, LV), bool)
    for j in range(1, 24):
        y = SOL - int(j * 3.6)
        if y > 0 and SOL + j < HV: h[SOL + j] = np.roll(corps[y], round(j * .55))
    h[SOL:SOL + 2] |= nd.binary_dilation(corps[SOL - 2:SOL + 1].any(0), iterations=3); a[h] *= f


def eclairer(im, cote, nuit):
    """Un personnage dans la lumière du soir : teintes refroidies, liseré chaud du côté du feu le plus proche."""
    a = im.astype(float); v = im[..., 3] > 0; vide = ~np.pad(v, 1); a[..., :3] = a[..., :3] * (np.array((.97, .86, .95)) * (1 - .16 * nuit)) + (6, 2, 12); lat = (vide[1:-1, 2:] if cote > 0 else vide[1:-1, :-2]) & v; haut = vide[:-2, 1:-1] & v
    for m, k in ((lat, .55), (haut & ~lat, .30)): a[m, :3] = a[m, :3] * (1 - k) + np.array((255, 162, 84)) * k
    a[..., :3] = a[..., :3].clip(0, 255); return a


def vague(a, r, cam):
    """La vague : un arc de feu qui balaie la cour vers la droite, puis des flammes basses qui meurent sur les dalles."""
    q = r - R_(Q.CHOC) - 200
    if q < 0: return
    F = FRONT(q)
    if q < 620:
        for j in range(-86, 8):                                # le front, courbé, plus haut au centre
            w = math.sqrt(max(0, 1 - (j / 88.) ** 2)); x = XC_ + F * (.62 + .38 * w); e = 15 * (1 - q / 620.) * w
            for i in range(int(-e * 2.6), 2):
                n = float(D.bruit(np.array((x + i) / 7.), np.array((j - q * .05) / 5.), 3)); v = 1 + i / max(1., e * 2.6)
                if v * 1.3 + n - .9 > .3 + q / 1100.: C._pt(a, x + i - cam, SOL + 2 + j, C.FEU[min(6, int(1.5 + 4.6 * v * (1 - q / 1500.)))])
    g = random.Random(12)
    for i in range(46):                                        # des foyers épars sur les dalles, chacun sa taille et sa durée
        d = 8 + 170 * g.random() ** 1.15; an = (g.random() - .5) * .95; x, y = XC_ + d * math.cos(an), SOL + 3 + d * math.sin(an) / 2.6; vie = (900 + 1900 * g.random()) * (1.15 - d / 260.); k = min(1, (F - d) / 14.) * max(0, 1 - q / vie) ** .6
        if k > .05 and y < SOL + 26: D.flamme(a, round(x - cam), round(y), r, i, k, 2 + i % 3, 7 + 9 * g.random() * (1 - d / 300.), .5 * math.exp(-q / 500.))


def cendres(a, t, r, cam):
    q = r - R_(Q.CHOC) - 260
    if not 0 < q < 9000: return
    g = random.Random(6)
    for i in range(70):
        x = XC_ + 230 * g.random() - 10; v = .012 + .03 * g.random(); d = 500 * g.random(); m = 2500 + 5500 * g.random(); u = (q - d) / m; x += 40 * g.random() * u + 7 * math.sin(q / 500. + i); y = SOL + 6 - v * max(0, q - d) - 30 * (1 - math.exp(-max(0, q - d) / 200.)) * g.random()
        if 0 < u < 1 and (int(q / 110) + i) % 7: C._pt(a, x - cam, y, C.FEU[max(1, 5 - int(5 * u))])


def chat_ou(t):
    if t < Q.CHOC + 120: return ('dort' if t < Q.T1 or Q.REPOUSSE + 900 < t < Q.ALLUME else 'leve'), 562, 157, -1
    if t < Q.CHOC + 700: u = (t - Q.CHOC - 120) / 580; return 'gros', 562 + 40 * u, 157 - 4 * 22 * u * (1 - u) + 0 * u, -1
    if t < Q.DEBOUT + 300: return 'assis', 598, 151, -1
    u = entre(t, Q.DEBOUT + 300, Q.DEBOUT + 800); return ('leve' if u < 1 else 'assis'), 598 - 80 * u, 151 + 20 * u - 4 * 16 * u * (1 - u), -1


# ------------------------------------------------------------------ une image
def image(n, contraste=True):
    t, arret = TABLE[n]; r = n * C.IMAGE; rc = R_(Q.CHOC); nuit = lisse((t - 6000) / (Q.VA - 6000)); ys, yb = Q.yeux(t)
    coups = [(R_(c[0]), .5 + .5 * c[1] if c[1] < 1 else 1.25, ((-1, .3) if c[3] else (1, .3))) for c in Q.CHOCS] + [(R_(Q.PLANTE), .45, (0, 1))]; sx, sy = C.secousse(r, coups); cam = int(round(min(max(CAM[n] + sx, 0), D.LARGE - LV)))
    feux = {}; q = r - rc - 234
    if t >= Q.CHOC and q > 160: b = entre(t, Q.MOT7 - 200, Q.MOT7 + 1700); feux['brasD'] = max(.0, 1 - (q - 160) / 90) if q < 400 else .04 + .9 * lisse(b); feux['torche2'] = .35 + .65 * entre(q, 900, 2200)
    (xs, zs), (xt, zt) = S.x(t), T.x(t); ps, pt = S.pose(t), T.pose(t)
    # --- lames en feu
    fT = entre(t, Q.ALLUME, Q.ALLUME + 500) * (1 - entre(t, Q.MOT6 + 300, Q.MOT6 + 900)); fT = max(fT, .85 * entre(t, Q.EVEIL + 600, Q.EVEIL + 1000) if Q.EVEIL + 600 < t < Q.CHOC + 40 else 0); fS = entre(t, Q.EVEIL, Q.EVEIL + 500) * (1 - entre(t, Q.CHOC + 1700, Q.ETEINT)); fS *= .55 if Q.SILENCE < t < Q.RUE else 1
    lum = []; vif = lambda k: 1 + .10 * math.sin(r / 47. + k) + .06 * math.sin(r / 23. + 2 * k); s_, t_ = A.samson(ps)[1], A.tobie(pt)[1]
    if fT > 0 and t_['arme']: g = A.pointe(t_, 15); lum.append((xt + g[0], SOL + g[1], 92, (230, 118, 46), .62 * fT * vif(1)))
    if fS > 0: g = A.pointe(s_, 20); lum.append((xs + g[0], SOL + g[1], 150, (246, 140, 50), .95 * fS * vif(2)))
    if t >= Q.CHOC: lum.append((XC_ + min(FRONT(q), 190) * .6, SOL - 10, 260, (255, 150, 56), 1.25 * math.exp(-max(0, q) / 900.)))
    k = entre(t, Q.CHOC + 900, Q.CHOC + 2600)
    if k: lum.append((xt + 6, SOL - 24, 120, (236, 150, 92), .55 * k * vif(3)))        # les braises des dalles éclairent encore Tobie
    for c in Q.CHOCS[:-1]:
        e = r - R_(c[0])
        if 0 <= e < 190: lum.append((c[2][0], SOL + c[2][1], 60 + 50 * c[1], (255, 206, 150), .7 * (1 - e / 190) * (.5 + c[1])))
    ondes = [(x, y, r - R_(d), f) for x, y, d, f in ((322, 210, Q.PLONGE + 150, 1.), (408, 208, Q.PLONGE + 60, .8), (322, 210, Q.T1, .5), (322, 210, Q.CD, .6), (408, 208, Q.CHOC, 1.2), (322, 210, Q.CHOC, 1.), (228, 212, Q.CHOC, .8), (478, 199, Q.CHOC + 200, 1.), (560, 212, Q.PLANTE, 1.2), (408, 208, Q.REPOUSSE + 330, .6), (408, 208, Q.ROMPT + 300, .6))]
    marque = (XC_ + 6, min(1, FRONT(q) / 170.), max(0, 1 - q / 7000.) if q > 0 else 0) if t >= Q.CHOC and q > -60 else None; V = vent(t, r); garde = Q.ALLUME + 300 < t < Q.ALLUME + 2400 or Q.EVEIL + 200 < t < Q.VA + 600
    a, ctx = D.fond(r, cam, V, nuit, feux, 0, marque, ondes, lum, garde)
    # --- le chat, le livre, l'épée posée contre le banc
    cp, cx, cy, cv = chat_ou(t); D.chat(a, round(cx) - cam, round(cy), cp, r, cv); pix = lambda x, y, c: C._pt(a, x, y, np.array(c[:3]) * (.86, .74, .84))
    if t < Q.LEVE + 60:
        for i, j, c in A.T.lame(76): C._pt(a, 532 + i - cam, 160 + j, np.array(c[:3]) * (.86, .76, .86))
    if t >= Q.DEPOSE + 260: A.livre(pix, 528 - cam, 169, 0, True)
    # --- les deux frères
    corps = np.zeros((HV, LV), bool); masque = {}; tr = r - R_(Q.TOUCHE - 830); page = entre(t, Q.PAGE + 60, Q.PAGE + 420); vS = 0 if fS <= 0 else 1 + int(r / 70) % 8
    ims = eclairer(A.samson(ps, vS, ys, t > Q.FAUCHE + 30)[0], 1 if xs < 330 else -1, nuit); imt = eclairer(A.tobie(pt, yb, page)[0], 1 if xt < 430 else -1, nuit); (ax, ay), (bx, by) = A.COIN_S, A.COIN_T
    vib = (1 if n % 2 else -1) if arret is not None and t < Q.CHOC else 0
    xs_, xt_ = round(xs) - cam + (vib if any(t == c[0] and not c[3] for c in Q.CHOCS) else 0), round(xt) - cam + (0 if any(t == c[0] and not c[3] for c in Q.CHOCS) else vib)
    v0 = np.zeros((HV, LV, 3)); ms = C.poser(v0, np.uint8(ims), xs_ - ax, SOL - round(zs) - ay); mt = C.poser(v0, np.uint8(imt), xt_ - bx, SOL - round(zt) - by); corps = np.asarray(ms, bool) | np.asarray(mt, bool); ombres(a, corps, cam)
    if t >= Q.CHOC + 60 and t < Q.PLANTE and t - Q.CHOC < 500: epee_volante(a, t, cam)
    # traînées des coups, derrière les corps
    for d, role in ((Q.T1, T), (Q.CA, T), (Q.CB, T), (Q.CC, T), (Q.CD, S), (Q.CE, T), (Q.FAUCHE, T)): trainee(a, t, cam, role, d, 170 if d == Q.FAUCHE else 110, C.FEU if d == Q.FAUCHE else C.ACIER, d in (Q.FAUCHE, Q.CB))
    if Q.RUE <= t < Q.CHOC + 120: C.filets(a, xs_ + 20, SOL - 34, 150, max(0, t - Q.RUE) * .5, 5, 16, 40, C.FEU, 110)
    if Q.EVEIL < t < Q.CHOC: k = entre(t, Q.EVEIL + 100, Q.EVEIL + 700) * (.45 if Q.SILENCE < t < Q.RUE else 1); DU.flammes(a, ms, r, 26 * k, C.FEU, 2, 3)
    if Q.EVEIL + 700 < t < Q.CHOC: DU.flammes(a, mt, r, 9 * (.4 if t > Q.SILENCE else 1), C.FEU, 7, 2)
    avant = lambda: Q.CD - 60 < t < Q.CD + 200 or t > Q.APPEL
    for k in ((mt, imt, xt_ - bx, SOL - round(zt) - by), (ms, ims, xs_ - ax, SOL - round(zs) - ay))[::1 if avant() else -1]: C.poser(a, np.uint8(k[1]), k[2], k[3])
    # lumière du feu sur les corps
    m = corps.astype(float)
    for x, y, d, c, f in lum: C.lumiere(a, x - cam, y, d * .75, np.array(c) * .42, min(1.2, f), 4, m)
    if fS > 0:                                                 # l'aura d'Aubefendue : braises aspirées, puis lame en feu
        feu_lame(a, xs_, SOL - zs, s_, r, fS * 1.05, 6 + 27 * entre(t, Q.EVEIL, Q.EVEIL + 500)); g = random.Random(3)
        if t < Q.SILENCE:
            for i in range(26): u = (r / 900. + g.random()) % 1; an = 6.28 * g.random(); d = 62 * (1 - u) ** 1.3; p = A.pointe(s_, 24); C._pt(a, xs_ + p[0] + d * math.cos(an), SOL + p[1] + d * math.sin(an) * .8, C.FEU[2 + int(3.9 * u)])
    if fT > 0 and t_['arme']: feu_lame(a, xt_, SOL - zt, t_, r, fT * .8, 5 + 20 * entre(t, Q.ALLUME, Q.ALLUME + 450) if t < Q.EVEIL else None)
    e = r - R_(Q.ALLUME)
    if 0 <= e < 300: p = A.pointe(t_, 8); C.etincelles(a, xt_ + p[0], SOL + p[1], e, -1.57, 26, 2.2, .2, 460, C.FEU, 11)
    e = r - R_(Q.FAUCHE) + 34                                  # l'arc de feu de la feinte, du sol jusqu'au-dessus de la tête, devant les corps
    if 0 <= e < 520: g = t_['garde']; C.croissant(a, Q.XF3 - cam - 9, SOL - 40, 40, .5, .5 + 4.1 * min(1, .45 + e / 150.), 13, C.FEU, max(0, (e - 130) / 390.)); C.etincelles(a, Q.XF3 - cam - 38, SOL - 66, e - 34, -1.9, 22, 1.2, .26, 520, C.FEU, 9) if e >= 34 else None
    # --- pas dans le sable et l'eau
    for d, x, s, f in ((Q.COURSE1, Q.XG, 1, .7), (Q.COURSE1 + 270, 384, 1, .5), (Q.REPOUSSE + 230, Q.XT1 + 58, 1, 1.), (Q.ELAN2 + 250, Q.XG, 1, .7), (Q.CD, Q.XSD - 20, -1, .6), (Q.ROMPT + 200, Q.XR - 14, 1, 1.1), (Q.COURSE3, Q.XR, 1, .8), (Q.PLONGE + 40, Q.XF3 + 40, 1, 1.), (Q.RECUL3 + 280, Q.XTF, 1, 1.), (Q.FAUCHE + 560, Q.XSF0, -1, .8), (Q.CHOC + 520, Q.XVOL - 10, 1, 1.5), (Q.CHOC + 760, Q.XVOL, 1, 1.2), (Q.RUE, Q.XSF0 - 10, -1, 1.5)):
        C.poussiere(a, x - cam, SOL + 1, t - d, s, f, 520, int(d) % 97)
    for d, x, f in ((Q.PLONGE + 90, 372, .7), (Q.PLONGE + 210, 340, 1.)): eau(a, x - cam, SOL + 6, r - R_(d), int(d), f)
    # --- les coups
    for k, (d, f, (x, y), de) in enumerate(Q.CHOCS):
        e = r - R_(d); y += SOL
        if not 0 <= e < 700: continue
        if f < 1: C.etincelles(a, x - cam, y, e, (math.pi if de else 0) - .5 + .35 * k, int(10 + 26 * f), 1.5, .20 + .16 * f, 420, C.FEU, 20 + k, SOL + 3); C.etoile(a, x - cam, y, e, int(9 + 13 * f), C.FEU, -.6 + .5 * k, 110); f > .5 and C.anneau(a, x - cam, y, e, int(26 * f + 12), 220, C.ACIER, 1, .6, k)
        elif e >= 180: C.etincelles(a, x - cam, y, e - 180, 0, 70, 1.7, .5, 640, C.FEU, 31, SOL + 4); C.etoile(a, x - cam, y, e - 180, 40, C.FEU, 0, 190); [C.anneau(a, x - cam, y, e - 180, 110, 240, C.FEU, 1, .5, 0) for i in range(1)]
    if Q.CE < t < Q.ROMPT and (int(t) // 190) % 2 == 0: C.etincelles(a, Q.CHOCS[5][2][0] - cam, SOL + Q.CHOCS[5][2][1], t % 190, 1.2, 7, 1.6, .10, 200, C.FEU, int(t) // 190)
    # la mèche coupée et la goutte
    e = r - R_(Q.FAUCHE)
    if 0 <= e < 1500:
        g = random.Random(2); hx, hy = Q.XSE + s_['tete'][0] * 0 + 4, SOL - 62
        for i in range(9): u = min(e, 1100 + 40 * i); x = hx + 6 * g.random() + (.02 + .012 * i) * u * math.exp(-u / 900.) + 3 * math.sin(u / 170. + i); y = hy - 10 * math.sin(min(1, u / 300.) * 1.57) + .045 * u * (1 + .1 * i); y < SOL + 2 and (C._pt(a, x - cam, y, (232, 98, 32)), C._pt(a, x - cam + 1, y, (150, 48, 20)))
    vague(a, r, cam); cendres(a, t, r, cam)
    if t >= Q.CHOC + 60 and not (t < Q.PLANTE and t - Q.CHOC < 500): epee_volante(a, t, cam)
    D.reflets(a, ctx); D.devant(a, r, cam, V)
    pres = cadre(t); X0, Y0 = 40, 34
    if pres: X0 = int(min(80, max(0, 40 + (60 if t < Q.SALUT else 0) * 0 + round((xs + xt) / 2 - cam - 200) * (t < Q.VA)))) if t > Q.SALUT else 40
    # --- le calme avant le coup : la lumière baisse
    k = entre(t, Q.SILENCE, Q.SILENCE + 200) * (t < Q.CHOC)
    if k: a *= 1 - k * .42 * np.array((.8, .9, .6)) * (1 - .75 * corps[..., None])
    if Q.YEUX <= t < Q.YEUX + Q.DYEUX: regards(a, t - Q.YEUX)
    for d, du, qui, li in Q.DITS:
        if d <= t < d + du: x, rep, im = (xs_, s_, ms) if qui == 'S' else (xt_, t_, mt); haut = np.nonzero(np.asarray(im, bool)[:, max(0, x - 16):x + 16].any(1))[0][0]; bulle(a, li, x + (-10 if qui == 'S' else 10), max(16, haut - 21), (x + rep['tete'][0], haut - 3), t - d, du, *((X0, X0 + 320, Y0) if pres else ()))
    if t == Q.CHOC and arret is not None:
        i = n - next(j for j, (u, b) in enumerate(TABLE) if u == Q.CHOC)
        if contraste and SUITE and i < 6: a = EI.dessin(i // 2, corps, int(XC_ - cam), int(YC_))
    f = min(1, r / 700.) * (1 - entre(t, Q.NOIR, Q.NOIR + 800)); a = a * lisse(f)
    a = np.uint8(a.clip(0, 255)); return a[Y0:Y0 + 180, X0:X0 + 320] if pres else a


def grand(i): k = 1600 // i.shape[1]; return i.repeat(k, 0).repeat(k, 1)


def ecrire_film(im, out):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1600x900', '-r', '30', '-i', '-', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-tune', 'animation', '-g', '30', '-movflags', '+faststart', out + '/film.mp4'], stdin=subprocess.PIPE)
    for i in im: p.stdin.write(grand(i).tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(grand(im[int(np.searchsorted(Q._T, Q.EVEIL + 900))])).save(out + '/affiche.png'); json.dump(dict(images=len(im), ips=30, chapitres=[dict(s=round(R_(t) / 1000, 2), titre=a, texte=b) for t, a, b in Q.PHASES], choc=round(R_(Q.CHOC) / 1000, 3)), open(out + '/chapitres.json', 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); arg = sys.argv[2:]; D.pieces()
    if arg:
        def lire(v): x, _, b = v.partition('+'); return min(len(TABLE) - 1, int(np.searchsorted(Q._T, float(x))) + int(b or 0))
        nc = 3
        with Pool(4) as p: res = p.map(image, [lire(v) for v in arg], chunksize=1)
        c = Image.new('RGB', (LV * nc, (HV + 10) * -(-len(res) // nc))); d = ImageDraw.Draw(c)
        for k, i in enumerate(res): c.paste(Image.fromarray(i), (k % nc * LV, k // nc * (HV + 10) + 10)); d.text((k % nc * LV + 2, k // nc * (HV + 10) - 1), arg[k], fill=(255, 255, 255))
        c.save(out + '/controle.png'); sys.exit()
    with Pool(4) as p: im = p.map(image, range(len(TABLE)), chunksize=10)
    ecrire_film(im, out); print(len(im), 'images ; éclairs dans une seconde :', max(EI.eclairs([np.array(Image.fromarray(i).resize((320, 180), 0), float) for i in im[k:k + 30]]) for k in range(int(R_(Q.CHOC) / C.IMAGE) - 20, int(R_(Q.CHOC) / C.IMAGE) + 21, 10)))
