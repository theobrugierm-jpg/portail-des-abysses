# Boîte à outils commune aux scènes de village (styles « RPG verdoyant », « diorama », « bourg serré »).
# Chaque bâtiment est une fonction qui renvoie un sprite RGBA (classe Spr) dont l'origine est le pied de la façade.
import numpy as np, random, math, os
from PIL import Image, ImageDraw, ImageFont

def mix(c1, c2, t): return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1[:3], c2[:3]))
def sombre(c, t=0.25): return mix(c, (20, 16, 30), t)
def clair(c, t=0.25): return mix(c, (255, 250, 230), t)

def vnoise(cell, seed, w, h):
    r = np.random.default_rng(seed)
    gw, gh = int(w // cell) + 2, int(h // cell) + 2
    g = r.random((gh, gw)); ys, xs = np.mgrid[0:h, 0:w]
    fx, fy = xs / cell, ys / cell; x0, y0 = fx.astype(int), fy.astype(int); tx, ty = fx - x0, fy - y0
    tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty)
    a = g[y0, x0]; b = g[y0, x0 + 1]; c = g[y0 + 1, x0]; d = g[y0 + 1, x0 + 1]
    return a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c * (1 - tx) * ty + d * tx * ty

def dist_poly(PX, PY, poly):
    best = np.full(PX.shape, 1e9)
    for (a, b) in zip(poly, poly[1:]):
        ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay
        t = np.clip(((PX - ax) * dx + (PY - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        best = np.minimum(best, np.hypot(PX - ax - t * dx, PY - ay - t * dy))
    return best

class Spr:
    """Petit canevas RGBA ; (ox, oy) = position du pied du sprite dans le canevas."""
    def __init__(s, w, h, ox, oy):
        s.a = np.zeros((h, w, 4), np.uint8); s.w, s.h, s.ox, s.oy = w, h, ox, oy
        s.smoke, s.glow = [], []
    def put(s, x, y, c):
        X, Y = int(x) + s.ox, int(y) + s.oy
        if 0 <= X < s.w and 0 <= Y < s.h: s.a[Y, X] = (*c[:3], 255)
    def rect(s, x0, y0, x1, y1, c):
        for y in range(int(y0), int(y1) + 1):
            for x in range(int(x0), int(x1) + 1): s.put(x, y, c)
    def masque_poly(s, pts):
        im = Image.new('L', (s.w, s.h), 0)
        ImageDraw.Draw(im).polygon([(x + s.ox, y + s.oy) for x, y in pts], fill=255)
        return np.array(im) > 0
    def poly(s, pts, c):
        m = s.masque_poly(pts); s.a[m] = (*c[:3], 255); return m
    def ellipse(s, cx, cy, rx, ry, c):
        im = Image.new('L', (s.w, s.h), 0)
        ImageDraw.Draw(im).ellipse([cx - rx + s.ox, cy - ry + s.oy, cx + rx + s.ox, cy + ry + s.oy], fill=255)
        m = np.array(im) > 0; s.a[m] = (*c[:3], 255); return m
    def get(s, x, y):
        X, Y = int(x) + s.ox, int(y) + s.oy
        return tuple(s.a[Y, X]) if (0 <= X < s.w and 0 <= Y < s.h) else None
    def coords(s):
        ys, xs = np.mgrid[0:s.h, 0:s.w]; return xs - s.ox, ys - s.oy
    def contour(s, ink):
        al = s.a[..., 3] > 0
        n = np.zeros_like(al)
        n[1:] |= al[:-1]; n[:-1] |= al[1:]; n[:, 1:] |= al[:, :-1]; n[:, :-1] |= al[:, 1:]
        s.a[n & ~al] = (*ink, 255)
        return s
    def img(s): return Image.fromarray(s.a, 'RGBA')
    def rogne(s):
        im = s.img(); return im.crop(im.getbbox())

def composer(sol, objets, ombre=None, decal=(0.5, 0.35)):
    """sol : image RGB (numpy uint8) ; objets : liste (y, sprite, x). Ombres portées puis tri par y."""
    H, W = sol.shape[:2]
    base = sol.astype(np.float32)
    if ombre is not None:
        m = np.zeros((H, W), bool)
        for (y, sp, x) in objets:
            al = sp.a[..., 3] > 0
            dy_, dx_ = np.nonzero(al)
            hgt = sp.oy - dy_
            ok = hgt >= 0
            X0 = (x - sp.ox + dx_ + (hgt * decal[0]).astype(int) + 1)[ok]; Y0 = (y - sp.oy + dy_ + (hgt * decal[1]).astype(int) + 1)[ok]
            ok2 = (X0 >= 0) & (X0 < W) & (Y0 >= 0) & (Y0 < H)
            m[Y0[ok2], X0[ok2]] = True
        base[m] = base[m] * (1 - ombre[1]) + np.array(ombre[0]) * ombre[1]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
    for (y, sp, x) in sorted(objets, key=lambda o: (o[0], o[2])):
        im.alpha_composite(sp.img(), (int(x - sp.ox), int(y - sp.oy)))
    return im

def fumee(im, points, c1, c2, n=7):
    sm = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sm)
    for (sx, sy) in points:
        for i in range(n):
            r = 1 + i * 0.45
            px = sx + i * 1.5 + math.sin(i * 1.3 + sx) * 1.2; py = sy - i * 3.0
            a = int(230 * (1 - i / (n + 1)))
            sd.ellipse([px - r, py - r, px + r, py + r], fill=(*c1, a))
            sd.ellipse([px - r, py - r, px + r - 0.8, py + r - 0.8], fill=(*c2, a))
    im.alpha_composite(sm)
    return im

def police(dossier, taille, gras=True):
    return ImageFont.truetype(os.path.join(dossier, 'p700.woff' if gras else 'p400.woff'), taille)

def bandeau(dd, cx, cy, t, f, ink=(70, 36, 24), fond=(238, 220, 172)):
    l, tp, r, b = dd.textbbox((cx, cy), t, font=f, anchor='mm')
    l -= 10; r += 10; tp -= 6; b += 6
    dd.rectangle([l - 3, tp - 3, r + 3, b + 3], fill=(36, 22, 18))
    dd.rectangle([l, tp, r, b], fill=fond)
    dd.rectangle([l, b - 3, r, b], fill=mix(fond, (120, 80, 40), 0.3))
    dd.text((cx, cy), t, font=f, fill=ink, anchor='mm')
