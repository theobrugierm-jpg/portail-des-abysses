"""Elodie et Lisa pour la scène du loup : poses ajoutées à celles de ../combat/elodie_combat.py, et Lisa articulée (forme 2).
Même règle que partout : tête, cheveux, buste, tenue et cape sont les pixels des sprites validés ; bras, jambes et armes sont redessinés.
Chaque fonction rend (tableau RGBA, repères). Usage : python3 acteurs.py planche.png"""
import math, os, sys
import numpy as np
from PIL import Image
import heroines as K
from heroines import EC, V, en_toile, cerner, BOIS, VERT, CORDE, CORDE2, PEAU, CUIR, ENCRE
from pinceau import Toile, hx
E = EC.E
PEAUF, FOND = EC.PEAUF, EC.FOND


def fini(im): t = cerner(en_toile(im)); return np.dstack([t.px, t.op * np.uint8(255)])


# --- Elodie : toile 160x112, pieds en y = EC.SOL, milieu du corps en EC.CENTRE.
_hache = EC.hache
def _cycle(k):
    """Marche en 8 temps : (pied avant du fond, pied proche, bassin). Le bassin est au plus haut quand les jambes se croisent."""
    p = [(43, 0, -12), (40, 0, 0), (35, 0, 0), (30, 0, 14), (26, 1, 38), (28, 5, 40), (35, 5, 10), (41, 3, -8)]; return p[k % 8], p[(k + 4) % 8], (0, (1, 1, 0, 0)[k % 4])


MARCHE = {}
for _k in range(8):
    a_, b_, c_ = _cycle(_k); MARCHE[f'marche{_k}'] = dict(bassin=c_, pieds=(a_, b_), bout=(44, 36), angle=-150, glisse=6, libre=(40 + round(4 * math.sin(_k * math.pi / 4)), 43), cheveux=(112 + 8 * math.sin(_k * math.pi / 4), 22, _k * .8), devant=False)
POSES_E = {**MARCHE,
    'arret': dict(bassin=(0, 1), pieds=((44, 0, 0), (29, 0, 0)), bout=(44, 36), angle=-150, glisse=6, libre=(40, 43), cheveux=(100, 20, 0), devant=False),
    'sursaut': dict(bassin=(-1, 2), penche=-2, pieds=((45, 0, 0), (27, 0, 0)), bout=(41, 38), angle=-70, glisse=10, cheveux=(90, 25, 1)),
    'leve': dict(bassin=(-1, 4), penche=-2, tete=(-1, 0), pieds=((46, 0, 0), (25, 0, 0)), bout=(41, 32), angle=-84, glisse=12, cheveux=(100, 25, 1)),
    'bloque': dict(bassin=(-1, 5), penche=-3, tete=(-1, 1), pieds=((46, 0, 0), (23, 0, 0)), bout=(43, 33), angle=-66, glisse=13, cheveux=(70, 30, 2), jupe=1),
    'cede': dict(bassin=(-3, 6), penche=-6, tete=(-1, 1), pieds=((46, 2, -20), (22, 0, 0)), bout=(41, 33), angle=-92, glisse=13, cheveux=(40, 30, 3), jupe=2),
    'vol': dict(bassin=(0, -2), penche=-3, tete=(0, 1), pieds=((50, 12, -20), (44, 6, -10)), bout=(46, 24), libre=(50, 28), cheveux=(20, -20, 3), jupe=3, nue=True, roule=-38),
    'vol2': dict(bassin=(0, 0), penche=-3, tete=(0, 1), pieds=((49, 14, -20), (43, 8, -10)), bout=(45, 22), libre=(49, 25), cheveux=(10, -30, 2), jupe=3, nue=True, roule=-68),
    'couche': dict(bassin=(0, 0), penche=0, pieds=((42, 2, 0), (34, 0, 0)), bout=(26, 40), libre=(45, 42), cheveux=(150, 30, 1), nue=True, roule=-88),
    'assis': dict(bassin=(-3, 14), penche=-3, tete=(0, 2), pieds=((55, 1, -30), (48, 0, -20)), bout=(24, 46), libre=(44, 38), cheveux=(112, 20, 1), nue=True),
    'secoue': dict(bassin=(-3, 14), penche=0, tete=(1, 3), pieds=((55, 1, -30), (48, 0, -20)), bout=(24, 46), libre=(42, 24), cheveux=(130, 10, 2), nue=True),
    'rampe0': dict(bassin=(-2, 13), penche=8, tete=(1, 2), pieds=((46, 0, 0), (18, 0, 50)), bout=(47, 46), libre=(54, 40), cheveux=(150, 20, 1), nue=True),
    'rampe1': dict(bassin=(1, 12), penche=9, tete=(1, 1), pieds=((48, 0, 0), (20, 0, 55)), bout=(48, 44), libre=(57, 34), cheveux=(140, 20, 2), nue=True),
    'tient': dict(bassin=(2, 11), penche=5, tete=(1, 0), pieds=((49, 0, 0), (21, 0, 55)), bout=(42, 45), libre=(58, 28), cheveux=(118, 22, 0), nue=True),
    'tient1': dict(bassin=(2, 12), penche=5, tete=(1, 0), pieds=((49, 0, 0), (21, 0, 55)), bout=(42, 45), libre=(58, 28), cheveux=(114, 22, .7), nue=True),
    'arrache': dict(bassin=(1, 7), penche=-1, pieds=((48, 0, 0), (24, 0, 15)), bout=(43, 34), angle=62, glisse=8, cheveux=(150, -20, 2), jupe=-1),
    'debout': dict(bassin=(0, 0), penche=-2, pieds=((46, 0, 0), (26, 0, 0)), bout=(42, 34), angle=-78, glisse=10, cheveux=(80, 30, 3), jupe=1),
    'pose': dict(bassin=(0, 4), penche=1, pieds=((46, 0, 0), (26, 0, 0)), bout=(41, 41), angle=-44, glisse=10, cheveux=(140, 10, 1)),
    'combat0': EC.POSES['combat0'], 'combat1': EC.POSES['combat1'],
}


def tourner(im, a, px, py):
    """Bascule le corps entier autour de (px, py), en gardant les bords nets."""
    g = im
    for _ in range(2): g = E.double(g)
    g = np.array(g); h, l = im.height, im.width; y, x = np.mgrid[0:h, 0:l]; r = math.radians(-a); u, v = x - px, y - py
    i = np.round((px + u * math.cos(r) - v * math.sin(r) + .5) * 4 - .5).astype(int); j = np.round((py + u * math.sin(r) + v * math.cos(r) + .5) * 4 - .5).astype(int); ok = (i >= 0) & (j >= 0) & (i < l * 4) & (j < h * 4)
    s = np.zeros((h, l, 4), np.uint8); s[ok] = g[j[ok], i[ok]]; return Image.fromarray(s, 'RGBA')


_E = {}
def elodie(nom, expr=None):
    if (nom, expr) not in _E:
        q = dict(POSES_E[nom]); nue, roule = q.pop('nue', False), q.pop('roule', 0)
        EC.hache = (lambda a, v=0: []) if nue else _hache
        im, rep = EC.pose(**q, expr=expr); EC.hache = _hache
        if roule: im = tourner(im, roule, EC.CENTRE, EC.SOL - 22)
        a = fini(im)
        if nom == 'couche': ys = np.nonzero(a[..., 3])[0].max(); a = np.roll(a, EC.SOL - ys, 0)
        _E[nom, expr] = a, rep
    return _E[nom, expr]


def hache_seule(angle):
    """La hache lâchée, bout du manche au centre (32, 32) d'une toile 64x64... la rotation se fait autour du milieu du manche."""
    im = Image.new('RGBA', (72, 72)); a = math.radians(angle)
    for i, j, c in _hache(angle): 
        x, y = 36 + i - round(14 * math.cos(a)), 36 + j - round(14 * math.sin(a))
        if 0 <= x < 72 and 0 <= y < 72: im.putpixel((x, y), c)
    return fini(im)


# --- Lisa : toile 120x100, sprite 64x64 posé en (OX, OY), pieds en y = SOL.
OX, OY, LL, HL = 26, 26, 120, 100; SOL_L, CENTRE_L = OY + 59, OX + 35
_f2 = Image.open(f'{K.MODELE}/lisa-f2.png').convert('RGBA').load()       # l'ancien sprite dit ce qu'est chaque pixel, le nouveau donne sa couleur
_neuf = Image.open(f'{K.SPR}/lisa-f2.png').convert('RGBA').load()
_v = {'%02x%02x%02x' % c for c in VERT}
def _trier():
    T, B, J, C = {}, {}, {}, {}
    for y in range(64):
        for x in range(64):
            c = _f2[x, y]
            if not c[3]: continue
            k = '%02x%02x%02x' % c[:3]
            if y <= 24 or (x < 32 and y <= 38 and k not in _v) and not (28 <= x and y >= 32): T[x, y] = _neuf[x, y]
            elif x >= 45 or x >= 40 and 32 <= y <= 40 or x >= 43 or k in ('e4dcc0', 'c0b090'): continue
            elif x <= 28 and k in _v or x <= 31 and y >= 34 and k in _v: C[x, y] = _neuf[x, y]
            elif y <= 40 and x >= 32 or 25 <= y < 32: B[x, y] = _neuf[x, y]
            elif 41 <= y <= 50 and 32 <= x and k in _v: J[x, y] = _neuf[x, y]
    return T, B, J, C
TETE_L, BUSTE_L, JUPE_L, CAPE_L = _trier(); TETE_L.pop((51, 24), None)          # un pixel de son arc, resté devant le visage


def arc(im, cx, cy, incl, corde, fleche):
    """Arc de forme 2 tenu en (cx, cy), incliné de `incl` degrés (0 = droit, tourné vers la droite). corde : point de la main qui tire, ou None."""
    p = im.load(); a = math.radians(incl); W = lambda x, y: (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)); f = 1 if corde else .72
    pts = [(-11, -23), (-9, -22), (-5, -19), (-2, -14), (0, -8), (.6, -2), (.6, 4), (0, 10), (-2, 16), (-5, 21), (-9, 24), (-11, 25)]; b = Toile(im.width, im.height)
    pts = [W(x * f + (0 if corde else -1), y * (1 if corde else 1.05)) for x, y in pts]; b.trait(pts, BOIS[2], 2); m = b.op.copy(); b.px[m & ~np.roll(m, 1, 0) | m & ~np.roll(m, -1, 1)] = BOIS[3]; b.px[m & ~np.roll(m, 1, 1)] = BOIS[1]
    b.trait([W(-1, -5), W(0, 5)], VERT[3], 2); b.contour(BOIS[0]); K.bruler(b, -13, 15, lambda x, y: -(x - cx) * math.sin(a) + (y - cy) * math.cos(a))
    for x, y in ((0, -15), (1, 11)):
        u, v = W(x, y)
        for i, j, c in ((0, 0, 2), (1, -1, 3), (2, -1, 3), (2, -2, 4), (3, -2, 2), (1, 0, 1), (3, -1, 1)): b.pt(round(u) + i, round(v) + j, K.SAUGE[c])
    h, b1 = pts[0], pts[-1]
    for y, x in zip(*np.nonzero(b.op)): p[int(x), int(y)] = tuple(int(v) for v in b.px[y, x]) + (255,)
    def ligne(q0, q1, c, c2=None):
        n = max(1, round(max(abs(q1[0] - q0[0]), abs(q1[1] - q0[1]))))
        for i in range(n + 1):
            x, y = round(q0[0] + (q1[0] - q0[0]) * i / n), round(q0[1] + (q1[1] - q0[1]) * i / n)
            if 0 <= x < im.width and 0 <= y < im.height: p[x, y] = tuple(c2 if c2 and i % 5 == 4 else c) + (255,)
    if corde: ligne(h, corde, CORDE, CORDE2); ligne(b1, corde, CORDE, CORDE2)
    else: ligne(h, b1, CORDE, CORDE2)
    if fleche and corde:
        x, y = corde; n = 22 + 4; ligne((x, y), (x + n, y - 1), BOIS[0]); ligne((x, y - 1), (x + n, y - 2), hx('dcb074')); ligne((x + 1, y - 2), (x + 4, y - 2), VERT[3])
        for j, l in enumerate(('0......', '0b00...', '0bba000', '0bbbbb0', '0bba000', '0b00...', '0......')):
            for i, c in enumerate(l):
                if c != '.' and 0 <= round(x) + n + i < im.width: p[round(x) + n + i, round(y) - 5 + j] = {'0': ENCRE, 'a': hx('a6b6c6'), 'b': hx('eef4f8')}[c]


POSES_L = {}
for _k in range(6):                                              # course : contact, appui, élan, puis l'autre jambe
    _p = [(52, 3, -15), (42, 0, 0), (28, 2, 45), (19, 12, 70), (27, 15, 40), (44, 11, 5)]; _s = math.sin(_k * math.pi / 3)
    POSES_L[f'court{_k}'] = dict(bassin=(0, (1, 2, -1)[_k % 3]), penche=5, pieds=(_p[_k], _p[(_k + 3) % 6]), arc=(52 + 2 * _s, 40), incl=38, tire=(27 - 5 * _s, 38 + 2 * _s), vent=1.6, phase=_k * 1.05)
POSES_L.update({
    'freine': dict(bassin=(-2, 4), penche=-3, pieds=((49, 0, -18), (27, 0, 0)), arc=(53, 34), incl=15, tire=(36, 32), vent=-1.4, phase=1),
    'encoche': dict(bassin=(0, 1), pieds=((42, 0, 0), (28, 0, 0)), arc=(54, 31), incl=6, tire=(46, 30), corde=True, fleche=True, vent=.4, phase=2),
})


_L = {}
def a_portee(ep, m, portee):
    """La main visée, ramenée vers l'épaule si le bras est trop court : on ne l'étire jamais."""
    d = math.hypot(m[0] - ep[0], m[1] - ep[1]); k = min(1, portee / max(d, .1)); return ep[0] + (m[0] - ep[0]) * k, ep[1] + (m[1] - ep[1]) * k


def lisa(nom, expr=None):
    if (nom, expr) in _L: return _L[nom, expr]
    if nom.startswith('vise'):                                    # la pose finale exacte, que seul le vent anime
        t = K.lisa(); a = np.zeros((HL, LL, 4), np.uint8); h, l = t.op.shape; a[OY - 6:OY - 6 + h, OX - 6:OX - 6 + l] = np.dstack([t.px, t.op * np.uint8(255)]); k = int(nom[4:])
        if k:                                                     # pointes des cheveux et de la cape : un pixel plus haut ou plus bas, en vague
            s = a.copy()
            for x in range(OX - 4, OX + 27):
                d = round(1.3 * math.sin(x / 4.2 + k * 1.57) * min(1, (OX + 28 - x) / 12)); s[:, x] = np.roll(a[:, x], d, 0)
            a = s
        r = a, dict(main=(OX + 57, OY + 28))
        _L[nom, expr] = r; return r
    q = dict(bassin=(0, 0), penche=0, corde=False, fleche=False, vent=0, phase=0, nue=False); q.update(POSES_L[nom]); im = Image.new('RGBA', (LL, LL)); p = im.load(); bx, by = OX + q['bassin'][0], OY + q['bassin'][1]
    pen = q['penche']; b = lambda x, y: (x + bx + round(pen * (43 - y) / 15), y + by + round(abs(pen) * max(0, 43 - y) / 60)); w, ph = q['vent'], q['phase']
    tx, ty = b(0, 26)[0], b(0, 26)[1] - 26
    flotte = lambda x, x0: round((-w * .30 * max(0, x0 - x)) + 1.4 * math.sin(x / 4 + ph) * min(1, max(0, x0 - x) / 10))       # cheveux et cape : les pointes montent avec la vitesse
    for (x, y), c in sorted(CAPE_L.items()): p[x + bx + round(pen * (43 - y) / 15 if y < 43 else 0), min(LL - 1, y + by + round(flotte(x, 28) * min(1, (y - 30) / 14)))] = c
    main = lambda m, r: E.points(im, round(m[0]), round(m[1]), [(i, j, r[4 if j < 0 and i < 1 else 3 if j < 1 else 1]) for i in (-1, 0, 1) for j in (-1, 0, 1)])
    ma, mt = (q['arc'][0] + bx, q['arc'][1] + by), (q['tire'][0] + bx, q['tire'][1] + by)
    ep, e, nat = b(41, 32), b(33, 31), q.get('naturel', 0 if q['corde'] or nom == 'lache' else 11.8); l1, l2 = (6., 6.4) if nat else (8, 8.6)
    if nat: ma, mt = a_portee(ep, ma, nat), a_portee(e, mt, nat)          # bras courts, main ramenée à portée, coude en bas et vers l'arrière
    c = E.pli(ep, ma, l1, l2, 1 if nat else -1); V.membre(im, [(*ep, 2.2), (*c, 1.9)], PEAUF); V.membre(im, [(*c, 2.2), (*ma, 1.7)], CUIR)
    pied = lambda f: (OX + f[0], SOL_L - f[1] - 1, f[2])
    EC.jambe(im, (39 + bx, 46 + by), pied(q['pieds'][0]), True); EC.jambe(im, (34 + bx, 46 + by), pied(q['pieds'][1]), False)
    for (x, y), k in JUPE_L.items(): p[x + bx, y + by] = k
    for (x, y), k in BUSTE_L.items(): p[b(x, y)] = k
    if not q['nue'] and not q.get('autre'): arc(im, *ma, q['incl'], mt if q['corde'] else None, q['fleche'])
    main(ma, PEAUF); p[round(ma[0]) + 1, round(ma[1]) + 1] = K.DOIGTS + (255,)          # un peu de cendre au bout des doigts
    for (x, y), k in sorted(TETE_L.items()): p[x + tx, y + ty + (flotte(x, 29) if x < 29 else 0)] = k
    c = E.pli(e, mt, l1, l2, 1); V.membre(im, [(*e, 2.4), (*c, 2.1)], PEAU); V.membre(im, [(*c, 2.3), (*mt, 1.7)], CUIR)
    if q.get('autre'): arc(im, *mt, q['incl'], None, False)          # l'arc passé dans l'autre main : le bras avant est libre
    main(mt, PEAU)
    for i, j, k in ((-2, -1, 2), (-1, -2, 3), (0, -2, 4), (1, -2, 3), (-2, 0, 1), (-1, -1, 3), (0, -1, 3), (1, -1, 3), (2, -1, 2), (-1, 0, 2), (0, 0, 3), (1, 0, 2), (-1, 1, 1), (0, 1, 1), (1, 1, 1)): p[round(e[0]) + i, round(e[1]) + j] = tuple(VERT[k]) + (255,)
    if q.get('sol'): im.paste((0, 0, 0, 0), (0, SOL_L + 1, LL, LL))        # à genoux : la cape s'arrête au sol
    _L[nom, expr] = fini(im.crop((0, 0, LL, HL))), dict(main=ma, tire=mt); return _L[nom, expr]


if __name__ == '__main__':
    l = [elodie(n)[0] for n in POSES_E] + [lisa(n)[0] for n in [*POSES_L, 'vise0', 'vise1', 'vise2']] + [hache_seule(a) for a in (-60, 20, 75)]
    n = 7; c = Image.new('RGB', (130 * n, 104 * math.ceil(len(l) / n)), (74, 143, 66))
    for k, a in enumerate(l): im = Image.fromarray(a).crop((20 if a.shape[1] == 160 else 0, 0, 150 if a.shape[1] == 160 else a.shape[1], 104)); c.paste(im, (k % n * 130, k // n * 104), im)
    c.resize((c.width * 2, c.height * 2), 0).save(sys.argv[1])
