# Petits bâtiments vus de loin (style « bourg serré »), réutilisables pour toute ville ou bourg.
import random
import numpy as np
from lib_village import mix, sombre, clair, Spr

INK = (78, 46, 40)
TOITS = [((214, 116, 78), (180, 88, 62)), ((200, 98, 70), (164, 72, 54)), ((222, 140, 92), (190, 110, 72)),
         ((176, 92, 70), (140, 66, 54)), ((150, 120, 110), (120, 94, 90))]
MUR, MUR2 = (240, 226, 196), (210, 192, 160)

# ---------- petits bâtiments (réutilisables pour toute ville vue de loin) ----------
def petite_maison(w=10, d=7, h=3, forme='long', toit=0, seed=0):
    rr = random.Random(seed)
    t0, t1 = TOITS[toit] if isinstance(toit, int) else toit
    sp = Spr(w + 6, d + h + 6, (w + 6) // 2, d + h + 3)
    x0, x1 = -w // 2, w - w // 2 - 1
    sp.rect(x0, -h, x1, -1, MUR); sp.rect(x1 - 1, -h, x1, -1, MUR2)
    for x in range(x0 + 1, x1 - 1, 3): sp.put(x, -h + 1, (90, 70, 70))
    px = rr.randint(x0 + 1, max(x0 + 1, x1 - 2)); sp.rect(px, -2, px, -1, (110, 70, 50))
    if forme == 'long':
        mid = -h - d // 2 - 1
        sp.rect(x0, -h - d, x1, mid, clair(t0, 0.12)); sp.rect(x0, mid + 1, x1, -h - 1, t0)
        sp.rect(x0, -h - 1, x1, -h - 1, t1)
    else:
        cx = (x0 + x1) // 2
        sp.rect(x0, -h - d, cx, -h - 1, clair(t0, 0.1)); sp.rect(cx + 1, -h - d, x1, -h - 1, t1)
        sp.put(cx, -h, MUR); sp.put(cx + 1, -h, MUR2)
    for k in range(rr.randint(0, 3)):                      # tuiles plus sombres ici et là
        sp.put(rr.randint(x0, x1), rr.randint(-h - d, -h - 1), t1)
    return sp.contour(INK)

def bloc(n, seed):
    """Rangée de maisons accolées (bout de rue)."""
    rr = random.Random(seed)
    parts = [petite_maison(rr.randint(7, 10), rr.randint(6, 8), 3, rr.choice(['long', 'pignon']), rr.randrange(len(TOITS)), seed * 10 + i) for i in range(n)]
    wtot = sum(p.w - 6 for p in parts)
    sp = Spr(wtot + 8, 20, 4, 16)
    x = 0
    for p in parts:
        for yy in range(p.h):
            for xx in range(p.w):
                if p.a[yy, xx, 3]: sp.put(x + xx - 3, yy - p.oy, tuple(p.a[yy, xx, :3]))
        x += p.w - 7
    return sp

def taverne_b():
    sp = Spr(40, 26, 18, 22)
    for (dx, w, d, f) in [(-6, 22, 10, 'long'), (9, 10, 14, 'pignon')]:
        p = petite_maison(w, d, 4, f, ((206, 160, 96), (170, 126, 74)), 77 + dx)
        for yy in range(p.h):
            for xx in range(p.w):
                if p.a[yy, xx, 3]: sp.put(dx + xx - p.ox, yy - p.oy, tuple(p.a[yy, xx, :3]))
    for x in (-14, -9, -4, 1): sp.put(x, -3, (255, 210, 110))
    sp.rect(-18, -2, -17, -1, (120, 80, 50)); sp.rect(16, -6, 18, -4, (230, 180, 70))
    return sp.contour(INK)

def atelier_b():
    sp = Spr(30, 34, 12, 30)
    p = petite_maison(12, 8, 4, 'pignon', ((120, 124, 150), (92, 94, 122)), 5)
    for yy in range(p.h):
        for xx in range(p.w):
            if p.a[yy, xx, 3]: sp.put(xx - p.ox, yy - p.oy, tuple(p.a[yy, xx, :3]))
    tx = 9
    sp.rect(tx - 3, -14, tx + 3, -1, (204, 196, 180)); sp.rect(tx + 1, -14, tx + 3, -1, (170, 160, 150))
    for i in range(8):
        half = round(4 * (i + 1) / 8); sp.rect(tx - half, -22 + i, tx + half, -22 + i, (96, 104, 150)); sp.rect(tx + 1, -22 + i, tx + half, -22 + i, (70, 76, 116))
    sp.rect(tx - 1, -11, tx, -8, (130, 210, 255)); sp.put(tx, -23, (150, 220, 255))
    return sp.contour(INK)

def ecole_b():
    sp = petite_maison(20, 8, 4, 'long', ((168, 110, 84), (132, 82, 64)), 9)
    sp.rect(-2, -18, 1, -12, (230, 216, 190)); sp.put(-1, -15, (220, 180, 70))
    for i in range(4): sp.rect(-3 + i, -19 - i, 2 - i, -19 - i, (168, 110, 84))
    return sp.contour(INK)

def arbre_b(r, pal, seed=0):
    sp = Spr(2 * r + 6, 2 * r + 6, r + 3, 2 * r + 3)
    xs, ys = sp.coords()
    d = xs ** 2 + (ys + r) ** 2
    m = d <= r * r + 0.5
    v = (xs + ys + r) / max(r, 1)
    sp.a[m, :3] = np.where((v < -0.5)[..., None], np.array(pal[2]), np.where((v < 0.4)[..., None], np.array(pal[1]), np.array(pal[0])))[m]
    sp.a[m, 3] = 255
    return sp.contour(sombre(pal[0], 0.35))

ARBRES = [((60, 110, 56), (88, 146, 66), (130, 180, 90)), ((70, 120, 70), (110, 160, 80), (160, 196, 110)),
          ((184, 100, 130), (226, 150, 172), (246, 196, 206)), ((110, 80, 130), (150, 112, 170), (186, 150, 200)),
          ((150, 150, 60), (190, 196, 90), (220, 224, 140))]

