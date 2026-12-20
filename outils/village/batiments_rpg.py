# Bâtiments, arbres et accessoires en style « RPG verdoyant » (grands toits de bardeaux, socle de pierre,
# contour sombre). Les palettes sont passées en paramètre : le style « diorama » réutilise ces mêmes fonctions.
import random
from lib_village import Spr, mix, sombre, clair

PAL_RPG = dict(
    ink=(34, 26, 30),
    bardeau=((150, 84, 56), (118, 62, 44), (88, 46, 38)),       # clair, moyen, sombre
    ardoise=((96, 110, 140), (72, 82, 112), (52, 58, 84)),
    chaume=((196, 156, 86), (160, 122, 64), (120, 88, 50)),
    tuile=((196, 96, 66), (160, 72, 52), (120, 52, 42)),
    bois=((164, 112, 70), (132, 88, 56), (98, 64, 44)),
    torchis=((232, 216, 184), (204, 186, 156), (170, 152, 128)),
    pierre=((168, 162, 158), (136, 130, 130), (100, 96, 100)),
    vitre=((70, 96, 120), (140, 184, 200)), volet=((70, 110, 90), (50, 84, 70)),
    fleurs=[(220, 80, 80), (240, 200, 80), (200, 120, 200)],
    vert=((60, 120, 52), (40, 90, 44)),
)

PAL_DIORAMA = dict(PAL_RPG)
PAL_DIORAMA.update(
    ink=(26, 22, 28),
    bardeau=((112, 70, 52), (84, 52, 42), (60, 38, 34)),
    ardoise=((78, 82, 100), (56, 58, 74), (40, 40, 54)),
    chaume=((150, 120, 74), (118, 92, 58), (88, 66, 46)),
    tuile=((172, 76, 54), (132, 54, 42), (96, 40, 36)),
    bois=((120, 84, 58), (92, 62, 46), (66, 44, 36)),
    torchis=((196, 184, 160), (160, 148, 128), (126, 116, 104)),
    pierre=((122, 118, 120), (96, 92, 98), (70, 66, 74)),
    vitre=((50, 60, 80), (110, 130, 150)), volet=((70, 60, 50), (52, 44, 40)),
    fleurs=[(190, 70, 60), (210, 170, 70), (160, 100, 160)], vert=((60, 90, 50), (40, 66, 40)),
)

def _bardeaux(sp, m, pal3, sens='v'):
    xs, ys = sp.coords()
    c0, c1, c2 = pal3
    if sens == 'v':                                    # planches du faîte vers le bord
        base = (xs % 3 == 0)
        course = ((ys + (xs // 3) % 2 * 2) % 4 == 0)
    else:
        base = (ys % 3 == 0)
        course = ((xs + (ys // 3) % 2 * 2) % 5 == 0)
    col = np.where((base | course)[..., None], np.array(c1), np.array(c0))
    sp.a[m, :3] = col[m]; sp.a[m, 3] = 255

import numpy as np

def mur(sp, x0, x1, yt, pal, matiere='bois', socle=4):
    c0, c1, c2 = pal[matiere]
    sp.rect(x0, yt, x1, -1, c0)
    xs, ys = sp.coords()
    zone = (xs >= x0) & (xs <= x1) & (ys >= yt) & (ys <= -1)
    if matiere == 'bois': sp.a[zone & (ys % 3 == 0), :3] = c1
    if matiere == 'torchis':
        for x in range(x0, x1 + 1, 7): sp.rect(x, yt, x, -1, pal['bois'][2])
        sp.rect(x1, yt, x1, -1, pal['bois'][2]); sp.rect(x0, yt, x1, yt, pal['bois'][2])
    if matiere == 'pierre':
        sp.a[zone & (((xs + (ys // 2) % 2 * 2) % 4 == 0) | (ys % 2 == 0)), :3] = c1
    sp.a[zone & (xs >= x1 - 1), :3] = sombre(c0, 0.3)          # arête ombrée
    if socle:
        p0, p1, p2 = pal['pierre']
        sp.rect(x0, -socle, x1, -1, p0)
        z2 = (xs >= x0) & (xs <= x1) & (ys >= -socle) & (ys <= -1)
        sp.a[z2 & (((xs + (ys % 2) * 2) % 4 == 0) | (ys == -socle)), :3] = p1
        sp.a[z2 & (ys == -1), :3] = p2

def fenetre(sp, x, y, pal, w=3, h=3, volets=True, fleurs=True, allumee=False):
    sp.rect(x - 1, y - 1, x + w, y + h, pal['bois'][2])
    if allumee: sp.rect(x, y, x + w - 1, y + h - 1, (255, 210, 110)); sp.put(x, y, (255, 240, 190))
    else: sp.rect(x, y, x + w - 1, y + h - 1, pal['vitre'][0]); sp.put(x, y, pal['vitre'][1])
    if volets:
        sp.rect(x - 2, y - 1, x - 2, y + h, pal['volet'][0]); sp.rect(x + w + 1, y - 1, x + w + 1, y + h, pal['volet'][1])
    if fleurs:
        sp.rect(x - 1, y + h + 1, x + w, y + h + 1, pal['bois'][1])
        for i in range(w + 2): sp.put(x - 1 + i, y + h, pal['fleurs'][i % 3] if i % 2 else pal['vert'][0])

def porte(sp, x, pal, w=4, h=6, couleur=None):
    c = couleur or pal['bois'][1]
    sp.rect(x - 1, -h - 1, x + w, -1, pal['bois'][2])
    sp.rect(x, -h, x + w - 1, -1, c)
    for xx in range(x, x + w, 2): sp.rect(xx, -h, xx, -1, sombre(c, 0.2))
    sp.put(x + w - 1, -h // 2 - 1, (220, 190, 90))
    sp.rect(x - 1, 0, x + w, 0, pal['pierre'][1])                    # marche

def cheminee(sp, x, y, pal, h=6):
    p0, p1, p2 = pal['pierre']
    sp.rect(x, y - h, x + 3, y, p0); sp.rect(x + 2, y - h, x + 3, y, p1)
    sp.rect(x - 1, y - h - 1, x + 4, y - h - 1, p2)
    sp.smoke.append((x + 1.5, y - h - 2))

def maison_pignon(pal, w=22, h=12, d=14, toit='bardeau', matiere='bois', etage=False, chem=True, seed=0, allumee=False):
    rr = random.Random(seed)
    sp = Spr(w + 24, h + d + w + 20, (w + 24) // 2, h + d + w + 12)
    x0, x1 = -w // 2, w // 2
    mur(sp, x0, x1, -h, pal, matiere)
    cx = 0; gh = round(w * 0.42)
    L, A, R = (x0 - 2, -h + 1), (cx, -h - gh - 1), (x1 + 2, -h + 1)
    # mur du pignon
    for i in range(gh):
        half = (w / 2) * (1 - (i + 1) / (gh + 1))
        sp.rect(round(-half), -h - 1 - i, round(half), -h - 1 - i, pal[matiere][0] if matiere != 'torchis' else pal['torchis'][0])
    fenetre(sp, -1, -h - gh // 2 - 1, pal, 2, 2, volets=False, fleurs=False, allumee=allumee)
    mL = sp.masque_poly([L, A, (A[0], A[1] - d), (L[0], L[1] - d)])
    mR = sp.masque_poly([A, R, (R[0], R[1] - d), (A[0], A[1] - d)])
    t0, t1, t2 = pal[toit]
    _bardeaux(sp, mL, (t0, t1, t2)); _bardeaux(sp, mR, (t1, t2, t2))
    xs, ys = sp.coords()
    sp.a[(mL | mR) & (np.abs(xs - cx) <= 0), :3] = clair(t0, 0.25)             # faîtage
    for i in range(int(R[0] - L[0]) + 1):                                         # rives en bois
        x = L[0] + i
        t = (x - L[0]) / (cx - L[0]) if x <= cx else (R[0] - x) / (R[0] - cx)
        y = round(L[1] - t * (gh + 2))
        sp.put(x, y, pal['bois'][1]); sp.put(x, y + 1, pal['bois'][2])
    if chem: cheminee(sp, x1 - 5 - rr.randint(0, 2), -h - gh - d + 6, pal)
    px = rr.choice([x0 + 3, -2, x1 - 7])
    porte(sp, px, pal)
    for x in range(x0 + 3, x1 - 3, 7):
        if abs(x - px) > 5: fenetre(sp, x, -h + 3, pal, allumee=allumee)
    return sp.contour(pal['ink'])

def maison_longue(pal, w=30, h=11, d=13, toit='bardeau', matiere='torchis', chem=2, seed=0, allumee=False, porte_x=None):
    rr = random.Random(seed)
    sp = Spr(w + 30, h + d + 30, (w + 30) // 2, h + d + 22)
    x0, x1 = -w // 2, w // 2
    mur(sp, x0, x1, -h, pal, matiere)
    t0, t1, t2 = pal[toit]
    rf = round(d * 0.65); rb = d - rf
    yt = -h
    front = sp.masque_poly([(x0 - 3, yt + 1), (x1 + 3, yt + 1), (x1 + 1, yt - rf), (x0 - 1, yt - rf)])
    back = sp.masque_poly([(x0 - 1, yt - rf), (x1 + 1, yt - rf), (x1 - 1, yt - rf - rb), (x0 + 1, yt - rf - rb)])
    _bardeaux(sp, front, (t1, t2, t2), 'h'); _bardeaux(sp, back, (t0, t1, t2), 'h')
    sp.rect(x0 - 1, yt - rf, x1 + 1, yt - rf, clair(t0, 0.25))
    sp.rect(x0 - 3, yt + 1, x1 + 3, yt + 1, pal['bois'][2])
    for i in range(chem):
        cheminee(sp, x0 + 4 + i * (w - 10) + rr.randint(-1, 1), yt - rf - 1, pal)
    px = porte_x if porte_x is not None else rr.choice([x0 + 4, -2, x1 - 8])
    porte(sp, px, pal)
    for x in range(x0 + 3, x1 - 3, 7):
        if abs(x - px) > 5: fenetre(sp, x, yt + 3, pal, allumee=allumee)
    return sp.contour(pal['ink'])

def taverne(pal, allumee=False):
    w, h, d = 46, 18, 16
    sp = Spr(w + 40, h + d + 34, (w + 40) // 2, h + d + 26)
    x0, x1 = -w // 2, w // 2
    mur(sp, x0, x1, -h, pal, 'torchis', socle=9)
    sp.rect(x0, -10, x1, -10, pal['bois'][2])
    t0, t1, t2 = pal['chaume']
    rf = 11; rb = 5; yt = -h
    front = sp.masque_poly([(x0 - 3, yt + 1), (x1 + 3, yt + 1), (x1 + 1, yt - rf), (x0 - 1, yt - rf)])
    back = sp.masque_poly([(x0 - 1, yt - rf), (x1 + 1, yt - rf), (x1 - 1, yt - rf - rb), (x0 + 1, yt - rf - rb)])
    _bardeaux(sp, front, (t1, t2, t2), 'h'); _bardeaux(sp, back, (t0, t1, t2), 'h')
    sp.rect(x0 - 1, yt - rf, x1 + 1, yt - rf, clair(t0, 0.3)); sp.rect(x0 - 3, yt + 1, x1 + 3, yt + 1, pal['bois'][2])
    # deux lucarnes
    for lx in (-12, 9):
        sp.rect(lx - 3, yt - 8, lx + 3, yt - 2, pal['torchis'][0]); sp.rect(lx + 2, yt - 8, lx + 3, yt - 2, pal['torchis'][1])
        fenetre(sp, lx - 1, yt - 6, pal, 2, 3, volets=False, fleurs=False, allumee=allumee)
        for i in range(4): sp.rect(lx - 4 + i, yt - 9 - i, lx + 4 - i, yt - 9 - i, t1 if i else t2)
    cheminee(sp, x0 + 3, yt - rf - 2, pal, 7); cheminee(sp, x1 - 6, yt - rf - 2, pal, 6)
    for x in (x0 + 3, x0 + 10, x1 - 13, x1 - 6): fenetre(sp, x, yt + 3, pal, allumee=allumee)
    for x in (x0 + 4, x0 + 11, x1 - 14, x1 - 7): fenetre(sp, x, -7, pal, 3, 3, volets=False, fleurs=False, allumee=allumee)
    porte(sp, -3, pal, w=6, h=8)
    # enseigne
    sp.rect(x1 + 1, -14, x1 + 6, -14, pal['bois'][2]); sp.rect(x1 + 6, -13, x1 + 6, -12, pal['bois'][2])
    sp.rect(x1 + 3, -12, x1 + 9, -7, pal['bois'][0]); sp.rect(x1 + 5, -11, x1 + 6, -8, (230, 180, 70)); sp.put(x1 + 7, -10, (230, 180, 70))
    # terrasse : tonneaux, table et bancs
    for bx in (x0 - 6, x0 - 3):
        sp.rect(bx, -5, bx + 2, -1, pal['bois'][1]); sp.rect(bx, -3, bx + 2, -3, pal['bois'][2]); sp.rect(bx, -5, bx + 2, -5, pal['bois'][0])
    return sp.contour(pal['ink'])

def tour_ronde(sp, tx, pal, r=5, th=24, toit='ardoise', lueur=(120, 200, 255)):
    p0, p1, p2 = pal['pierre']
    for x in range(tx - r, tx + r + 1):
        t = (x - (tx - r)) / (2 * r)
        col = mix(clair(p0, 0.1), p2, min(1, t * 1.3))
        for y in range(-th, 0):
            sp.put(x, y, col if (y + (x % 3)) % 4 else sombre(col, 0.15))
    ch = 13; t0, t1, t2 = pal[toit]
    for i in range(ch):
        half = round((r + 2) * (i + 1) / ch)
        for dx in range(-half, half + 1):
            sp.put(tx + dx, -th - ch + i, t0 if dx < -half // 3 else (t1 if dx < half // 2 else t2))
            if i % 3 == 2 and dx % 2 == 0: sp.put(tx + dx, -th - ch + i, sombre(t1, 0.2))
    sp.rect(tx, -th - ch - 3, tx, -th - ch - 1, pal['ink']); sp.put(tx, -th - ch - 4, lueur)
    sp.rect(tx - 2, -th + 5, tx + 1, -th + 11, pal['bois'][2])
    sp.rect(tx - 1, -th + 6, tx, -th + 10, lueur); sp.put(tx - 1, -th + 6, clair(lueur, 0.6))
    sp.glow.append((tx, -th + 8))

def atelier_mage(pal):
    sp = Spr(64, 76, 26, 66)
    w, h, d = 24, 12, 13
    x0, x1 = -w // 2, w // 2
    tmp = maison_pignon(pal, w=w, h=h, d=d, toit='ardoise', matiere='pierre', chem=True, seed=4)
    # on recopie la maison dans ce canevas plus large puis on ajoute la tour
    oy, ox = tmp.oy, tmp.ox
    for y in range(tmp.h):
        for x in range(tmp.w):
            if tmp.a[y, x, 3]: sp.put(x - ox, y - oy, tuple(tmp.a[y, x, :3]))
    tour_ronde(sp, x1 + 7, pal)
    sp.rect(x0 + 2, -h + 2, x0 + 4, -h + 8, (64, 86, 170)); sp.put(x0 + 3, -h + 4, (230, 200, 110))
    for (cx, cy) in [(x1 + 3, -2), (x1 + 12, -1)]:                         # cristaux runiques
        sp.rect(cx, cy - 3, cx + 1, cy, (110, 190, 250)); sp.put(cx, cy - 4, (200, 240, 255)); sp.put(cx + 1, cy - 1, (70, 130, 220))
    return sp.contour(pal['ink'])

def ecole(pal):
    sp = maison_longue(pal, w=36, h=11, d=12, toit='bardeau', matiere='bois', chem=1, seed=3, porte_x=-2)
    # clocheton posé sur le faîte
    t0, t1, t2 = pal['bardeau']
    by = -11 - 8 - 1
    sp.rect(-3, by - 7, 3, by, pal['torchis'][0]); sp.rect(1, by - 7, 3, by, pal['torchis'][1])
    sp.rect(-1, by - 5, 1, by - 2, (40, 34, 50)); sp.rect(-1, by - 4, 0, by - 3, (226, 186, 80))
    for i in range(5): sp.rect(-4 + i, by - 8 - i, 4 - i, by - 8 - i, t1 if i % 2 else t0)
    sp.put(0, by - 13, pal['ink'])
    return sp.contour(pal['ink'])

def entree_mine(pal):
    sp = Spr(30, 26, 15, 22)
    for y in range(-13, 0):
        half = 6 if y > -11 else (5 if y > -13 else 4)
        sp.rect(-half, y, half, y, (24, 18, 26))
    b0, b1, b2 = pal['bois']
    sp.rect(-7, -12, -7, 0, b0); sp.rect(-6, -12, -6, 0, b2); sp.rect(6, -12, 6, 0, b0); sp.rect(7, -12, 7, 0, b2)
    sp.rect(-8, -13, 8, -13, b0); sp.rect(-8, -14, 8, -14, b1)
    sp.rect(-2, -14, 2, -16, b1); sp.rect(-1, -15, 1, -15, (230, 200, 120))     # écriteau
    sp.rect(-10, -9, -9, -7, (255, 210, 110)); sp.put(-9, -10, b2)
    return sp.contour(pal['ink'])

def wagonnet(pal, minerai=(120, 190, 240)):
    sp = Spr(14, 10, 7, 8)
    sp.rect(-4, -5, 4, -2, (96, 92, 104)); sp.rect(-4, -5, 4, -5, (70, 64, 72)); sp.rect(3, -4, 4, -2, (70, 66, 80))
    for i, x in enumerate(range(-3, 4, 2)): sp.put(x, -6, minerai if i % 2 else (150, 140, 150))
    sp.put(-3, -1, pal['ink']); sp.put(3, -1, pal['ink'])
    return sp.contour(pal['ink'])

def arbre_rond(r=8, pal4=((36, 66, 40), (56, 104, 48), (90, 146, 58), (150, 192, 84)), seed=0, ink=(30, 30, 30), tronc=4):
    rr = random.Random(seed)
    W_ = 2 * r + 8; H_ = 2 * r + tronc + 8
    sp = Spr(W_, H_, W_ // 2, H_ - 3)
    b0, b1 = (96, 66, 46), (70, 46, 36)
    sp.rect(-1, -tronc - 2, 1, 0, b0); sp.rect(1, -tronc - 2, 1, 0, b1); sp.put(-2, 0, b0); sp.put(2, 0, b1)
    cy = -tronc - r
    touffes = [(0, 0, r)]
    for k in range(6):
        a = rr.uniform(0, 2 * math.pi); dd = r * rr.uniform(0.35, 0.6)
        touffes.append((math.cos(a) * dd, math.sin(a) * dd * 0.85, r * rr.uniform(0.45, 0.6)))
    touffes.sort(key=lambda t: t[1] + t[0] * 0.3)
    xs, ys = sp.coords()
    o, s_, m_, l_ = pal4
    for (tx, ty, tr) in touffes:
        dx = xs - tx; dy = ys - (cy + ty)
        inside = dx * dx + dy * dy <= tr * tr
        loc = (dx + dy) / max(tr, 1)
        glob = ((xs) + (ys - cy)) / r
        v = loc * 0.6 + glob * 0.5
        col = np.where(v < -0.75, 3, np.where(v < 0.05, 2, np.where(v < 0.7, 1, 0)))
        pal = np.array([o, s_, m_, l_])
        sp.a[inside, :3] = pal[col[inside]]; sp.a[inside, 3] = 255
        # liseré sombre en bas de chaque touffe pour détacher les masses
        edge = inside & ((dx * dx + (dy + 1.2) ** 2) > tr * tr) & (dy > 0)
        sp.a[edge, :3] = o
    return sp.contour(ink)

import math

def sapin(h=14, pal3=((26, 60, 50), (40, 88, 64), (70, 124, 80)), ink=(24, 24, 30)):
    sp = Spr(h + 6, h + 8, (h + 6) // 2, h + 6)
    sp.rect(0, -2, 0, 0, (90, 60, 44))
    for i in range(h):
        y = -3 - i; half = (h - i) // 2 + (1 if i % 3 == 0 else 0)
        for dx in range(-half, half + 1):
            sp.put(dx, y, pal3[2] if dx < -half // 2 else (pal3[1] if dx < half // 2 else pal3[0]))
    return sp.contour(ink)

def cloture(longueur, pal, vertical=False):
    if not vertical:
        sp = Spr(longueur + 4, 8, 1, 6)
        sp.rect(0, -3, longueur, -3, pal['bois'][0]); sp.rect(0, -1, longueur, -1, pal['bois'][1])
        for x in range(0, longueur + 1, 4): sp.rect(x, -4, x, 0, pal['bois'][2]); sp.put(x, -5, pal['bois'][0])
    else:
        sp = Spr(5, longueur + 8, 2, longueur + 6)
        sp.rect(0, -longueur, 0, 0, pal['bois'][1])
        for y in range(-longueur, 1, 4): sp.rect(-1, y - 2, 1, y, pal['bois'][2])
    return sp.contour(pal['ink'])

def puits(pal):
    sp = Spr(16, 18, 8, 13)
    p0, p1, p2 = pal['pierre']
    sp.rect(-5, -5, 5, 0, p0); sp.rect(2, -5, 5, 0, p1); sp.rect(-4, -5, 4, -5, (50, 70, 100))
    sp.rect(-5, -12, -5, -5, pal['bois'][1]); sp.rect(5, -12, 5, -5, pal['bois'][2])
    t0, t1, t2 = pal['bardeau']
    sp.rect(-6, -14, 6, -13, t1); sp.rect(-6, -14, 0, -14, t0)
    return sp.contour(pal['ink'])

def caisses(pal):
    sp = Spr(14, 10, 6, 8)
    for (x, y) in [(-4, 0), (1, 0), (-2, -4)]:
        sp.rect(x, y - 4, x + 4, y, pal['bois'][0]); sp.rect(x, y - 4, x + 4, y - 4, clair(pal['bois'][0], 0.2))
        sp.put(x + 2, y - 2, pal['bois'][2]); sp.rect(x + 4, y - 3, x + 4, y, pal['bois'][1])
    return sp.contour(pal['ink'])

def tonneau(pal):
    sp = Spr(8, 9, 3, 7)
    sp.rect(-2, -5, 2, 0, pal['bois'][0]); sp.rect(1, -5, 2, 0, pal['bois'][1]); sp.rect(-2, -4, 2, -4, pal['bois'][2]); sp.rect(-2, -1, 2, -1, pal['bois'][2])
    sp.rect(-1, -6, 1, -6, pal['bois'][1])
    return sp.contour(pal['ink'])

def potager(w, h, pal):
    sp = Spr(w + 4, h + 4, 2, h + 2)
    sp.rect(0, -h, w - 1, -1, (120, 82, 56))
    for y in range(-h + 1, 0, 3):
        sp.rect(0, y, w - 1, y, (96, 64, 44))
        for x in range(1, w - 1, 3): sp.put(x, y - 1, (90, 160, 70)); sp.put(x + 1, y - 1, (60, 120, 52))
    return sp.contour(pal['ink'])

def mat_fete(pal):
    sp = Spr(24, 36, 12, 32)
    sp.rect(0, -26, 0, 0, pal['bois'][0]); sp.rect(1, -26, 1, 0, pal['bois'][2])
    for dx in range(-4, 5): sp.put(dx, -27 - (4 - abs(dx)) // 2, (50, 110, 60))
    sp.rect(-2, -30, 2, -28, (50, 110, 60)); sp.put(0, -31, (220, 60, 60))
    for i, (dx, y) in enumerate([(-5, -22), (5, -22), (-7, -16), (7, -16)]):          # rubans
        for k in range(6):
            sp.put(int(dx * k / 6), -26 + int((y + 26) * k / 6), [(220, 70, 70), (240, 200, 80), (90, 140, 220), (200, 110, 200)][i])
    return sp.contour(pal['ink'])

# ---------- ateliers et bâtiments d'artisans (ajoutés pour le style diorama, réutilisables partout) ----------
def forge(pal, feu=(255, 140, 50)):
    sp = Spr(52, 50, 22, 42)
    base = maison_pignon(pal, w=18, h=11, d=12, toit='ardoise', matiere='pierre', seed=12)
    _copie(sp, base, 0, 0)
    # appentis ouvert à droite : toit sur poteaux, foyer rougeoyant et enclume
    t0, t1, t2 = pal['ardoise']
    x0 = 11
    m = sp.masque_poly([(x0, -11), (x0 + 16, -8), (x0 + 16, -16), (x0, -20)])
    _bardeaux(sp, m, (t1, t2, t2), 'h')
    sp.rect(x0 + 15, -8, x0 + 15, 0, pal['bois'][1]); sp.rect(x0 + 1, -9, x0 + 1, 0, pal['bois'][2])
    sp.rect(x0 + 3, -5, x0 + 8, -1, pal['pierre'][1]); sp.rect(x0 + 4, -4, x0 + 7, -3, feu); sp.put(x0 + 5, -4, (255, 230, 140))
    sp.rect(x0 + 10, -3, x0 + 13, -3, (60, 60, 70)); sp.rect(x0 + 11, -2, x0 + 12, -1, (60, 60, 70))
    sp.glow.append((x0 + 6, -3)); sp.smoke.append((x0 + 6, -18))
    return sp.contour(pal['ink'])

def _copie(sp, src, dx, dy):
    for y in range(src.h):
        for x in range(src.w):
            if src.a[y, x, 3]: sp.put(x - src.ox + dx, y - src.oy + dy, tuple(src.a[y, x, :3]))
    sp.smoke += [(a + dx, b + dy) for a, b in src.smoke]; sp.glow += [(a + dx, b + dy) for a, b in src.glow]

def chevalement(pal):
    """Tour en bois au-dessus d'un puits de mine, avec sa poulie."""
    sp = Spr(30, 46, 15, 40)
    b0, b1, b2 = pal['bois']
    for (xa, xb) in [(-8, -3), (8, 3)]:
        for i in range(30):
            x = round(xa + (xb - xa) * i / 30); sp.put(x, -i, b1 if xa < 0 else b2); sp.put(x + (1 if xa < 0 else -1), -i, b2)
    for y in (-8, -16, -24): sp.rect(-7 + abs(y) // 6, y, 7 - abs(y) // 6, y, b0)
    for i in range(7): sp.put(-6 + i * 2, -1 - i, b2); sp.put(6 - i * 2, -1 - i, b2)
    sp.ellipse(0, -31, 3, 3, (80, 76, 86)); sp.put(0, -31, (160, 150, 160))
    sp.rect(-4, -3, 4, -1, (24, 18, 26))
    return sp.contour(pal['ink'])

def tas_minerai(couleur, pal):
    sp = Spr(16, 10, 8, 8)
    pts = [(-6, 0), (-4, -3), (-1, -5), (2, -4), (5, -2), (6, 0)]
    sp.poly(pts, mix(couleur, (40, 40, 50), 0.35))
    for (x, y) in [(-3, -2), (0, -4), (2, -2), (-1, -1), (4, -1)]:
        sp.put(x, y, couleur); sp.put(x, y - 1, clair(couleur, 0.5))
    return sp.contour(pal['ink'])

def scierie(pal):
    sp = Spr(56, 46, 22, 40)
    base = maison_longue(pal, w=22, h=9, d=10, toit='bardeau', matiere='bois', chem=0, seed=13)
    _copie(sp, base, 0, 0)
    b0, b1, b2 = pal['bois']
    for (y, n) in [(-1, 4), (-4, 3), (-7, 2)]:                                   # pile de rondins
        for i in range(n):
            x = 16 + i * 4 + (4 - n) * 2
            sp.ellipse(x, y - 1, 2, 2, b1); sp.put(x, y - 1, (220, 180, 120)); sp.put(x - 1, y - 2, (200, 160, 100))
    sp.rect(30, -22, 30, 0, b2); sp.rect(24, -22, 31, -22, b2); sp.rect(24, -21, 24, -16, (80, 80, 90))   # potence
    return sp.contour(pal['ink'])

def moulin(pal):
    sp = Spr(44, 60, 22, 54)
    p0, p1, p2 = pal['torchis']
    for y in range(-26, 0):
        half = 6 + (y + 26) // 9
        for x in range(-half, half + 1): sp.put(x, y, p0 if x < half // 2 else p1)
    t0, t1, t2 = pal['chaume']
    for i in range(10):
        half = round(8 * (i + 1) / 10)
        sp.rect(-half, -36 + i, half, -36 + i, t0); sp.rect(half // 2, -36 + i, half, -36 + i, t1)
    porte(sp, -2, pal, w=4, h=6); fenetre(sp, -1, -18, pal, 2, 3, volets=False, fleurs=False)
    b0, b1, b2 = pal['bois']
    for (dx, dy) in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:                          # ailes en X
        for i in range(3, 16):
            sp.put(dx * i, -30 + dy * i, b2)
            if i > 5 and i % 2: sp.put(dx * i + dx, -30 + dy * i, (230, 220, 200)); sp.put(dx * i, -30 + dy * i + dy, (230, 220, 200))
    sp.rect(-1, -31, 1, -29, b2)
    return sp.contour(pal['ink'])

def grange(pal):
    sp = Spr(56, 50, 26, 44)
    base = maison_longue(pal, w=34, h=12, d=14, toit='chaume', matiere='bois', chem=0, seed=14, porte_x=-4)
    _copie(sp, base, 0, 0)
    sp.rect(-5, -10, 3, -1, pal['bois'][2]); sp.rect(-4, -9, 2, -1, pal['bois'][1])
    for i in range(-4, 3): sp.put(i, -9 - (i + 4) % 2, pal['bois'][0])
    t0, t1, t2 = pal['chaume']
    for (x, y) in [(20, 0), (25, 0), (22, -4)]:                                   # bottes de foin
        sp.rect(x - 2, y - 3, x + 2, y, t0); sp.rect(x - 2, y - 1, x + 2, y - 1, t2); sp.rect(x + 1, y - 3, x + 2, y, t1)
    return sp.contour(pal['ink'])
