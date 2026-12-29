"""Combe-aux-Hêtres au soir (chapitre 2, dernière image) : la cloche de la halle sonne, l'herbe noire entre par les champs et le verger.
Part de l'image animée du village (plateforme/img/lieux/combe-aux-hetres-animee.webp), cadrée sur la halle. combe(t) rend l'image à l'instant t (ms).
Usage : python3 combe.py DOSSIER   -> images de contrôle"""
import os, sys, math, random
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'sanglier')]
import numpy as np
from PIL import Image
from scipy import ndimage as nd
H, L = 308, 560; yy, xx = np.mgrid[:H, :L].astype(float); CX, CY = 400, 170; CLOCHE = 252, 60
rgb = lambda s: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], float)
MORT = rgb('0a0812 151020 231a34 372a50 54427a'); g_ = np.random.default_rng(6)
def bruit(g, sx, sy): b = nd.gaussian_filter(np.random.default_rng(g).normal(size=(H, L)), (sy, sx)); return b / b.std()
_c = {}
def image(n):
    if n not in _c:
        i = Image.open(os.path.join(ICI, '..', '..', 'plateforme', 'img', 'lieux', 'combe-aux-hetres-animee.webp')); i.seek(n % 32); _c[n] = np.array(i.convert('RGB').crop((CX, CY, CX + L, CY + H))).astype(float)
    return _c[n]
def prepare():
    a = image(0); r, g, b = a[..., 0], a[..., 1], a[..., 2]; vert = (g > r * 1.04) & (g > b * 1.18); rose = (r > 170) & (b > g + 4) & (r > g); vie = nd.binary_closing(vert | rose, np.ones((3, 3)))
    vie |= vert | rose; vie[:, -2:] = vie[:, -3:-2]; vie[-2:] = vie[-3:-2]; _c['vie'] = vie
    # la distance au bord d'où vient l'herbe : l'est, plus vite par le bas ; les maisons la freinent
    _c['d'] = (L - xx) * 1.0 + (H - yy) * .42 + 15 * bruit(3, 24, 16) + 6 * bruit(4, 6, 4) + 3 * bruit(5, 1.6, 1.2) + 60 * np.exp(-((yy - 60) / 40.) ** 2)
def cloche(a, t):
    s = math.sin(t / 2133 * 2 * math.pi * 2); x, y = CLOCHE; a[y - 4:y + 5, x - 3:x + 3] = rgb('1a0e18')[0]; k = round(1.6 * s)
    for j, l in enumerate(('..o..', '.oyo.', '.oyo.', 'ooyyo', '.....')):
        for i, c in enumerate(l):
            X = x - 2 + i + (round(k * j / 3) if j else 0)
            if c != '.' and x - 3 <= X < x + 3: a[y - 3 + j, X] = rgb('b87428 fce08c')[int(c == 'y')]
    a[y + 1, min(x + 2, max(x - 3, x - round(1.4 * s)))] = (110, 60, 30)
def ondes(a, t, f):
    for i in range(4):
        u = (t / 2133 + i / 4) % 1; r = 9 + 150 * u; d = np.hypot(xx - CLOCHE[0], (yy - CLOCHE[1]) * 1.5); m = (np.abs(d - r) < .9) & (((xx + yy) % 4) < 3); k = (1 - u) ** 1.3 * .8 * f; a[m] = a[m] * (1 - k) + np.array((255, 238, 190)) * k
GENS = ((430, 137, -1, '9c3c3c', 'd8a878', 0), (398, 131, -1, '4c6c8c', 'e8c49c', .9), (372, 200, -1, '7c5c34', 'e0b088', .4), (418, 262, -1, '5c4c7c', 'e8c49c', 1.6), (442, 264, -1, '3c6c4c', 'd8a878', 2.2))
def coureur(a, x, y, c, p, k):
    """Un villageois qui court vers la place, une lanterne à la main."""
    d = np.hypot(xx - x, (yy - y + 4) * 1.2); m = d < 13; a[m] += (np.round((1 - d[m] / 13) * 4) / 4)[:, None] * np.array((74, 46, 12)); c, p, n, h = rgb(c)[0], rgb(p)[0], rgb('1c1018')[0], rgb('4c2c1c')[0]
    for j, l in enumerate(('.hhh.', '.hpp.', '.pnp.', 'ncccn', 'ncccp', '.ccc.', '.n.n.' if k % 2 else '..nn.', 'n...n' if k % 2 else '..n..')):
        for i, q in enumerate(l):
            X, Y = round(x) - 2 + i, round(y) - 7 + j - (k % 2)
            if q != '.' and 0 <= X < L and 0 <= Y < H: a[Y, X] = {'h': h, 'p': p, 'n': n, 'c': c}[q]
    X, Y = round(x) - 4, round(y) - 3 - (k % 2)
    if 0 <= X < L - 1 and Y > 0: a[Y:Y + 2, X:X + 2] = (255, 226, 130)
CHEMIN = {0: ((420, 141), (380, 135), (330, 131), (300, 132), (262, 148), (236, 152), (196, 158)), 1: ((452, 266), (400, 262), (350, 252), (312, 243), (280, 219), (258, 199), (246, 168), (240, 153), (196, 160))}
def sur(ch, s):
    for (a, b), (c, d) in zip(ch, ch[1:]):
        l = math.hypot(c - a, d - b)
        if s <= l: return a + (c - a) * s / l, b + (d - b) * s / l
        s -= l
    return None
def combe(t):
    if 'd' not in _c: prepare()
    n = int(t / 133.34); a = image(n % 32).copy(); vie, d = _c['vie'], _c['d']; u = min(1, t / 5200); front = 70 + 74 * (1 - (1 - u) ** 2) + 1.6 * math.sin(t / 4267 * 2 * math.pi) * u
    cloche(a, t); lum = a @ np.array([.3, .59, .11])
    s = a * np.array([.80, .62, .70]) + np.array([20, 6, 26]); s += (np.clip(1 - xx / 420, 0, 1) * 26)[..., None] * np.array([1., .62, .2])               # le soir : la lumière rase vient de l'ouest
    lampe = (a[..., 0] > 225) & (a[..., 1] > 165) & (a[..., 2] < 130); s[lampe] = (255, 214, 110)
    v = np.clip(np.round(lum / 48 + .5 * bruit_()), 0, 4).astype(int); mort = vie & (d < front); s[mort] = MORT[v][mort] * .9 + s[mort] * .10; bord = vie & (np.abs(d - front) < 5); w = np.sin(t / 2133 * 2 * math.pi + _c['ph']); e = bord & (w > .3); s[e] = rgb('9c64e4')[0]; e = bord & (w > .88); s[e] = rgb('e0c0ff')[0]
    pre = vie & (d >= front + 3) & (d < front + 20); g = s @ np.array([.3, .59, .11]); s[pre] = s[pre] * .55 + g[pre][:, None] * np.array([.52, .48, .58]) * .75                 # l'herbe se ternit juste avant
    if 'br' not in _c: r = random.Random(3); _c['br'] = [(r.randrange(4, L - 4), r.randrange(20, H - 2), r.randrange(4, 9), r.uniform(-3, 3), r.random()) for _ in range(2600)]
    for x, y, h, p, ph in _c['br']:                          # brins noirs qui se dressent derrière le front
        q = front - d[y, x]
        if q > 0 and vie[y, x] and vie[max(0, y - 3), x]:
            k = min(1, q / 12); hh = max(1, round(h * k)); o = 1.2 * math.sin(t / 2133 * 2 * math.pi + x / 30 + ph)
            for j in range(hh): z = j / hh; X = round(x + (p + o) * z * z); s[y - j, min(L - 1, max(0, X))] = MORT[1 if z < .5 else 3 if z < .85 else 4] if q > 7 or z < .8 else rgb('9c64e4')[0]
    for i, (ch, dec) in enumerate(((0, 0), (0, 26), (1, 6), (1, 40), (1, 58))):
        q = sur(CHEMIN[ch], .05 * t - dec + 10)
        if q and .05 * t - dec + 10 > 0: _, _, _, c, p, _2 = GENS[i]; coureur(s, *q, c, p, int(t / 120) + i)
    ondes(s, t, 1.); return np.uint8(np.clip(s, 0, 255))
def bruit_():
    if 'b' not in _c: _c['b'] = bruit(8, 2.2, 1.4); _c['ph'] = 3.1 * bruit(9, 5, 4)
    return _c['b']
if __name__ == '__main__':
    c = Image.new('RGB', (L * 2, H * 2)); [c.paste(Image.fromarray(combe(t)), (i % 2 * L, i // 2 * H)) for i, t in enumerate((200, 2000, 5000, 11000))]; c.save(f'{sys.argv[1]}/combe.png'); Image.fromarray(combe(3500)).resize((L * 2, H * 2), 0).save(f'{sys.argv[1]}/combe1.png')
