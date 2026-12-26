# Outils communs aux gros plans de quartier (960 x 540 ou plus, agrandis x2) : sol, objets triés, ombres, fumées, lumière tramée, enregistrement.
# Une scène = un sol, des appels à poser() / gens(), puis finir(). Exemple : rue_des_forges.py
import sys, json
from forges_ardance import *

TAILLES = {'grande_place': (1120, 630)}                     # scènes plus vastes que 960 x 540 (toujours en 16/9)
W, H = TAILLES.get(os.path.basename(sys.argv[0])[:-3], (960, 540)); PY, PX = np.mgrid[0:H, 0:W]
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[PY % 4, PX % 4] / 16
ROBES = ('a8442c', 'd8a050', '7a3a4a', 'e8d0a0', '4a7a80', '6a7a4a', 'c8703a', '5a4a6a', 'f0e0c0', '9c3430'); CHEVEUX = ('2e1c26', '5a392e', '432a26', 'b5502a', '7a4a34', 'a09590')


def bruit(c, g):
    r = np.random.default_rng(g).random((H // c + 2, W // c + 2)); a, b = PX // c, PY // c; u, v = PX / c - a, PY / c - b; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (r[b, a] * (1 - u) + r[b, a + 1] * u) * (1 - v) + (r[b + 1, a] * (1 - u) + r[b + 1, a + 1] * u) * v


def courbe(pts, n=16):
    p = [pts[0], *pts, pts[-1]]
    return [tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)) for i in range(1, len(p) - 2) for t in np.arange(n) / n] + [pts[-1]]


def distance(ligne):
    """Distance à la ligne et position le long de celle-ci."""
    best = np.full((H, W), 1e9); pos = np.zeros((H, W)); s = 0
    for (ax, ay), (bx, by) in zip(ligne, ligne[1:]):
        dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy)
        if L: k = np.clip(((PX - ax) * dx + (PY - ay) * dy) / L / L, 0, 1); d = np.hypot(PX - ax - k * dx, PY - ay - k * dy); m = d < best; best[m] = d[m]; pos[m] = s + k[m] * L; s += L
    return best, pos


class GrosPlan:
    def __init__(s, nom): s.nom = nom; s.sol = np.zeros((H, W, 3), np.uint8); s.obj, s.ombres, s.zones, s.fumees, s.lueurs, s.eclats, s.pris = [], [], {}, [], [], [], []

    def peindre(s, m, c): s.sol[m] = c[m] if getattr(c, 'ndim', 1) == 3 else c

    def assombrir(s, m, k, c=(60, 28, 80)): s.sol[m] = (s.sol[m].astype(int) * int(256 * (1 - k)) + np.array(c) * int(256 * k)) >> 8

    def poser(s, t, x, y, nom=None, ombre=None, base=None):
        ys, xs = np.nonzero(t.a[..., 3]); b = (x + int(xs.min()) - t.ox, y + int(ys.min()) - t.oy, x + int(xs.max()) - t.ox, y + int(ys.max()) - t.oy); s.obj.append((y if base is None else base, x, y, t))
        if ombre: s.ombres.append((b[0] + 3, b[2] - 3, y, *ombre))
        s.fumees.extend((x + f[0], y + f[1], f[2] if len(f) > 2 else 0) for f in t.fumees); s.lueurs.extend((x + a, y + c, f) for a, c, f in t.lueurs); s.eclats.extend((x + a, y + c, k) for a, c, k in getattr(t, 'eclats', []))
        if nom: s.zones[nom] = b if nom not in s.zones else tuple(f(p, q) for f, p, q in zip((min, min, max, max), s.zones[nom], b))

    def gens(s, x, y, *a, **k): s.poser(personne(*a, dec=float(alea(x, y, 2)), **k), x, y, ombre=(3, 20)); s.pris.append((x, y))

    def foule(s, n, allees, graine_, libre=lambda x, y: True, ecart=21):
        """Remplit les allées [(x0, x1, y0, y1)…] de passants variés, sans qu'ils se gênent."""
        rng = random.Random(graine_); k = 0
        for _ in range(9000):
            if k >= n: break
            a = allees[rng.randrange(len(allees))]; x, y = rng.randrange(a[0], a[1]), rng.randrange(a[2], a[3])
            if any(abs(x - p) < ecart and abs(y - q) < 19 for p, q in s.pris) or not libre(x, y): continue
            vue = 'pqfdpq'[k % 6]; s.gens(x, y, ROBES[k % 10], CHEVEUX[(k * 5 + 1) % 6], (k * 3) % 5, vue, k % 2 == 0, 'f0e0c0' if k % 7 == 3 else None, (None, 'paille', None, 'foulard', None, 'turban', None)[k % 7], ('b8323a', '2f7f88', 'f0d8a0')[k % 3], 'bas', ('panier', None, None, 'sac', None, None, 'jarre', None)[k % 8] if vue != 'd' else None, enfant=k % 9 == 8, barbe=k % 6 == 3, chale=(None, 'e0a030', None, None)[k % 4], pas=2 + k % 2, nattes=k % 6 == 2); k += 1

    def finir(s, sortie, ambiance=(260, 247, 230), soleil=54, ombre=58, halo=92, dessus=None, rayon=(12, 12)):
        """Ombres vers la droite, objets du fond vers l'avant, fumées, lumière par paliers tramés, puis étincelles."""
        om = Image.new('L', (W, H)); D = ImageDraw.Draw(om)
        for a, c, y, p, h in s.ombres: L = h * .9; D.polygon([(a, y - p), (c, y - p), (c + L, y - p + L * .16), (c + L, y + L * .10), (c + 2, y + 2), (a, y + 2)], fill=1)
        s.assombrir(np.array(om) > 0, .375); s.obj.sort(key=lambda o: o[0]); img = Image.fromarray(s.sol)
        for _, x, y, t in s.obj: i = t.img(); img.paste(i, (x - t.ox, y - t.oy), i)
        d = ImageDraw.Draw(img, 'RGBA')
        if dessus: dessus(d)
        for k, (x, y, c) in enumerate(s.fumees):           # 1 = cheminée de forge (sombre), 2 = petite cheminée de village, 3 = gril, 4 = vapeur
            n, v, col, op, pas = {1: (20, 5, (84, 64, 82), 175, 5.5), 4: (13, 13, (255, 250, 240), 210, 4.6), 2: (9, 3, (248, 238, 232), 150, 3.6)}.get(c, (20, 5, (246, 226, 208), 118, 6.2)); N = n + (-n) % v
            for i, j in sorted(((j + v * P) % N, j) for j in range(N)):
                if i >= n: continue
                g = .5 + .5 * math.cos(6.2832 * j / v); q = i / n; r = (2.4 + i * .8) * (.6 + .5 * g); cx = x + math.sin(i * .55 + k * 2) * 3 + i * i * (.13 if c != 4 else .03); cy = y - i * pas; d.ellipse([cx - r, cy - r * .85, cx + r, cy + r * .85], fill=(*col, int(op * (.3 + .7 * g) * (1 - q) ** 1.2)))
        a = np.array(img).astype(np.int32)
        def voile(k, c, f, z=np.s_[:, :]): n = np.floor(np.clip(k, 0, 1) * 5 + BAYER[z] * .98) / 5; a[z] += ((np.array(c) - a[z]) * (n * f).astype(int)[..., None]) >> 8
        a = (a * np.array(ambiance)) >> 8; u = PX * .72 + PY * .69
        voile(np.clip(np.sin(u / 60) * .6 + np.sin(u / 23 + 1.3) * .4, 0, 1) * np.clip(1.05 - (PX + PY * .8) / 900, 0, 1), (255, 222, 140), soleil); voile(np.clip((PX + PY * .5 - 700) / 760, 0, 1), (96, 40, 92), ombre)
        for x, y, f in s.lueurs:
            r = int(rayon[0] + f * rayon[1]); x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r + 1), max(0, int(y) - r), min(H, int(y) + r + 1)
            if x1 > x0 and y1 > y0: z = np.s_[y0:y1, x0:x1]; voile(np.clip(1 - np.hypot(PX[z] - x, (PY[z] - y) * 1.15) / r, 0, 1) ** 1.4 * min(1, .4 + f * .22), (255, 150, 56), halo, z)
        a = np.clip(a, 0, 255).astype(np.uint8)
        for x, y, k in s.eclats:
            x, y = int(x), int(y)
            if 0 <= x < W and 0 <= y < H: a[y, x] = BRAISE[k]
        img = Image.fromarray(a); os.makedirs(sortie, exist_ok=True); img.save(f'{sortie}/{s.nom}-x1.png'); img.resize((W * 2, H * 2), Image.NEAREST).save(f'{sortie}/{s.nom}.png')
        def pct(a, b, c, e): a, b, c, e = max(0, a), max(0, b), min(W, c), min(H, e); return [round(a / W * 100, 1), round(b / H * 100, 1), round((c - a) / W * 100, 1), round((e - b) / H * 100, 1)]
        json.dump({k: pct(*z) for k, z in s.zones.items()}, open(f'{sortie}/zones-{s.nom}.json', 'w'), indent=1); print(len(s.obj), 'objets')
