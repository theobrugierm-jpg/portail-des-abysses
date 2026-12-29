"""Le scieur et son âne sur la crête (chapitre 2, scène 1). L'âne : même squelette que ../cerf/cerf.py, réduit ; le scieur : sprite de ../villageois/, la hache à la place de la planche.
Planches de gestes, cases de 96 x 80, pieds en y = 76, milieu en x = 48 : ane.png (8 pas, 2 au repos, 2 oreille et queue), scieur-hache.png (4 pas, 2 au repos, main tendue x2, sans hache x2, 4 pas sans hache, bonnet levé x2).
L'âne regarde à droite dans la planche, comme tous les gestes du jeu.
Usage : python3 voyageurs.py [dossier]"""
import math, os, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI, os.path.join(ICI, '..', 'cerf'), os.path.join(ICI, '..', 'villageois')]
import cerf as K, villageois as VI
from cerf import Toile, L, H, CX, SOL, NOIR, os_, hx, rampe, xx, yy
sys.path.insert(0, os.path.join(ICI, '..', 'gerard'))
from gerard import forme, membre, R as RA, N

GRIS, SOMBRE = rampe('262028 4a4450 706a74 948e94 b6b0b0 d8d2cc'), rampe('1c161e 38323c 57505a 756e76 928c90 b0aaaa')
LOIN = [tuple(int(v * k) for v, k in zip(c, (.7, .68, .8))) for c in SOMBRE]
BLANC = rampe('6a625e 9c948c c4bcb0 e4ddd0 f4f0e6 fffcf4'); BAT = rampe('2c1812 54301e 7e4c2c a8703e d0a066 e8c890'); LAINE = rampe('3c1420 6c2030 a03840 c8584c e08868 f0b890')


def ane(epaule=(-25, 60), bassin=(25, 61), tete=(-27, 25), av=((-30, 0, 90), (-20, 0, 90)), ar=((24, 0, 88), (36, 0, 88)), oreille=0., queue=0., clos=False):
    t = Toile(L, H); W = lambda q: (CX + q[0], SOL - q[1]); P = lambda q: (CX + q[0], SOL - q[1], q[2]); e, b = W(epaule), W(bassin); hd = (e[0] + tete[0], e[1] - tete[1])
    q = [(b[0] + 13, b[1] - 8), (b[0] + 19, b[1] + 4), (b[0] + 20 + 5 * queue, b[1] + 20), (b[0] + 19 + 9 * queue, b[1] + 32)]
    t.masse(os_([(*q[0], 2.6), (*q[1], 2.2), (*q[2], 2)]), GRIS, 3, 90, 2, 0); t.masse(os_([(*q[2], 2.2), (*q[3], 4)]), SOMBRE, 4, 95, 3, .06)
    K.avant(t, (e[0] + 5, e[1] + 5), P(av[1]), LOIN, 1); K.arriere(t, (b[0] + 4, b[1] + 3), P(ar[1]), LOIN, 1)
    mil = ((e[0] + b[0]) / 2, (e[1] + b[1]) / 2)
    m = os_([(e[0], e[1] + 1, 17), (mil[0], mil[1] + 5, 18.5), (b[0], b[1], 16)]); t.masse(m, GRIS, 16, 12, 7, .05, 0)
    bas = np.array([np.nonzero(m[:, x])[0].max() if m[:, x].any() else 0 for x in range(L)])[None]; g = (xx - e[0]) / (b[0] - e[0]); v = m & (yy > bas - 7 * np.sin(np.pi * np.clip((g + .05) / 1.05, 0, 1))); t.px[v] = BLANC[2]; t.px[v & (yy >= bas - 1)] = BLANC[1]
    K.arriere(t, b, P(ar[0]), SOMBRE[:2] + GRIS[2:], 0); K.avant(t, (e[0], e[1] + 4), P(av[0]), SOMBRE[:2] + GRIS[2:], 0)
    n = (hd[0] + 7, hd[1] + 3); cou = os_([(e[0] - 2, e[1] - 4, 14), ((e[0] + n[0]) / 2, (e[1] + n[1]) / 2, 10.5), (*n, 8)]); t.masse(cou, GRIS, 11, 60, 11, .05, .03)
    for k in range(9):                                         # crinière courte et droite, raie sombre
        u = k / 8; x, y = n[0] + 5 + (e[0] + 10 - n[0] - 5) * u, n[1] - 8 + (e[1] - 19 - n[1] + 8) * u; t.aplat([(x - 3, y + 3), (x + 1.5 - u, y - 5 + 2 * u), (x + 4, y + 3)], SOMBRE[1 + k % 2])
    # le bât vide : tapis de laine, arceaux de bois, cordes qui pendent
    X, Y = mil[0] + 1, mil[1] - 13; tapis = m & (np.abs(xx - X) < 15) & (yy < Y + 20); t.px[tapis] = LAINE[2]; t.px[tapis & ((yy - round(Y)) % 7 < 2)] = LAINE[4]; t.px[tapis & (np.abs(np.abs(xx - X) - 14) < 1.5)] = LAINE[1]; t.px[tapis & (yy > Y + 17)] = LAINE[1]
    for s in (-9, 9): t.aplat([(X + s - 2.5, Y - 3), (X + s - 4, Y - 14), (X + s, Y - 15), (X + s + 2.5, Y - 3)], BAT[3]); t.trait([(X + s - 3, Y - 13), (X + s - 1, Y - 3)], BAT[5]); t.trait([(X + s + 2, Y - 4), (X + s + 2, Y + 9)], BAT[1], 2)
    t.aplat([(X - 13, Y - 6), (X + 13, Y - 6), (X + 13, Y - 2), (X - 13, Y - 2)], BAT[2]); t.trait([(X - 12, Y - 6), (X + 12, Y - 6)], BAT[4])
    for i in range(10): c = K.CORDE[3 if i % 3 else 1]; t.pt(round(X - 3 + 3 * math.sin(i / 3)), round(Y + i * 1.6), c, 2); t.pt(round(X + 4 + 2 * math.sin(i / 3 + 1)), round(Y + i * 1.3), c, 2)
    # tête : longue, museau blanc, cercle clair autour de l'œil, grandes oreilles
    a = -math.radians(38); R = lambda x, y: (hd[0] + x * math.cos(a) - y * math.sin(a), hd[1] + x * math.sin(a) + y * math.cos(a)); A = lambda p, c: t.aplat([R(*v) for v in p], c)
    def oreille_(dx, r, k):
        o = lambda x, y: (dx + 5 + x * math.cos(k) - y * math.sin(k), -7 + x * math.sin(k) + y * math.cos(k)); A([o(*v) for v in ((-5, 2), (-6, -12), (0, -27), (6, -13), (5, 2))], NOIR); A([o(*v) for v in ((-3, 2), (-4, -12), (0, -23), (4, -12), (3, 2))], r[3]); A([o(*v) for v in ((0, 1), (-1, -11), (1, -20), (3, -11), (3, 1))], r[1]); A([o(*v) for v in ((-2, -18), (0, -25), (2, -18))], NOIR)
    oreille_(4, LOIN, .75 + oreille * .5)
    A([(11, -8), (0, -10), (-14, -5), (-26, 0), (-29, 5), (-27, 11), (-18, 12), (-4, 13), (10, 11)], NOIR); A([(10, -7), (0, -8), (-14, -3), (-25, 2), (-27, 5), (-25, 9), (-17, 10), (-3, 11), (9, 9)], GRIS[3]); A([(4, -7), (0, -8), (-14, -3), (-20, 0), (-12, 1), (4, -2)], GRIS[4])
    A([(-17, -1), (-25, 2), (-27, 5), (-25, 9), (-17, 10), (-15, 5)], BLANC[4]); A([(-16, 7), (-25, 8), (-18, 10), (-14, 10)], BLANC[2]); A([(-25, 3), (-22, 2), (-22, 5), (-25, 5)], hx('4a3e46'))
    A([(-6, -6), (3, -6), (3, 1), (-5, 1)], BLANC[3]); A([(-4, -4), (2, -5), (2, 0), (-3, 0)], NOIR if not clos else GRIS[2])
    if clos: A([(-4, -2), (2, -2), (2, 0), (-3, 0)], NOIR)
    else: q = R(-2, -3); t.pt(round(q[0]), round(q[1]), hx('fff4d0'), 2)
    t.trait([R(-10, -6), R(-11, 11)], BAT[1], 2); t.trait([R(-11, 6), R(8, 7)], BAT[1], 2)                               # licol
    oreille_(-1, GRIS, .35 + oreille); t.contour(NOIR); im = np.dstack([t.px, t.op * np.uint8(255)]); im[SOL + 2:, :, 3] = 0; return im
def reduire(im, f=.56):
    from scipy import ndimage as nd
    h, w = 80, 96; y, x = np.mgrid[0:h, 0:w]; o = np.linspace(-.4, .4, 5); S = np.stack([im[np.clip(np.round(SOL + (y - 76 + j) / f), 0, H - 1).astype(int), np.clip(np.round(CX + (x - 48 + i) / f), 0, L - 1).astype(int)] for j in o for i in o]).astype(int)
    op = S[..., 3] > 0; plein = op.sum(0) >= 11; code = np.where(op, (S[..., 0] << 16) + (S[..., 1] << 8) + S[..., 2], -1); votes = np.stack([((code == c) & op).sum(0) for c in code]); lum = S[..., :3].sum(3); votes = votes + np.where(lum < 90, 1.5, 0) - np.where(op, 0, 99)
    out = np.take_along_axis(S, votes.argmax(0)[None, ..., None], 0)[0]; out[..., 3] = plein * 255; out[~plein] = 0; e = plein & ~nd.binary_erosion(plein, border_value=0); out[e, :3] = NOIR; return Image.fromarray(np.uint8(out))
def pas(k):
    a = k * math.pi / 4; p = lambda f, c: (lambda u: (c + 9 * math.cos(u), max(0, 6 * math.sin(u)), 90 - 24 * max(0, math.sin(u)) - 10 * math.cos(u)))(-a + f); s = math.sin(2 * a)
    return dict(epaule=(-25, 60 + .8 * s), bassin=(25, 61 - .8 * s), tete=(-28, 20 + 2 * s), av=(p(0, -27), p(math.pi, -25)), ar=(p(math.pi * .5, 29), p(math.pi * 1.5, 31)), queue=.5 * math.sin(a), oreille=.1 * s)
ANE = [pas(k) for k in range(8)] + [dict(), dict(epaule=(-25, 59), tete=(-27, 24), queue=.4), dict(oreille=.55, queue=-.5), dict(tete=(-28, 23), queue=.9, clos=True)]


# ---------- le scieur, la hache sur l'épaule ----------
FER = RA('20242e 4a5460 7c8a98 b4c2cc eef6fa')
def scieur(jambes=((21, 56), (35, 55)), dy=0, geste=None, arme=True, chapeau=0):
    """jambes : pied gauche et pied droit. Tout le haut du corps vient du sprite d'origine ; la planche est effacée."""
    plein = VI.scieur(geste); im = Image.new('RGBA', (N, N)); planche = VI.PLANCHE
    try: VI.PLANCHE = [(255, 0, 255, 255)] * 5; vu = VI.scieur(geste)
    finally: VI.PLANCHE = planche
    a, b = jambes; membre(im, [(27, 46, 4), (a[0] + 4, a[1] - 1, 3.4)], VI.SOMBRE); membre(im, [(37, 46, 4), (b[0] + 4, b[1] - 1, 3.4)], VI.SOMBRE); VI.bottes(im, a, b, VI.SOMBRE)
    v = np.array(vu); o = np.array(plein); mag = (v[..., 0] == 255) & (v[..., 1] == 0) & (v[..., 2] == 255); haut = Image.fromarray(np.where((~mag & (v[..., 3] > 0))[..., None], o, 0).astype(np.uint8)); h = np.array(haut); h[56:] = 0
    h[50:56][(np.isin(np.arange(N), range(0, 24)) | (np.arange(N) > 44))[None].repeat(6, 0)] = 0
    if not arme: h[35:49, 20:36] = 0                           # la main qui tenait la planche s'en va
    if chapeau: bonnet = h[7:16, 23:42].copy(); h[7:16] = 0; h[24:53, 41:] = 0
    # trous laissés par la planche : chemise et tablier
    corps = Image.new('RGBA', (N, N)); forme(corps, [(23, 27), (39, 27), (45, 31), (43, 40), (42, 48), (23, 48), (22, 40), (19, 32)], VI.ARDOISE, 2, [(1, (22, 30), (22, 47)), (3, (30, 28), (30, 47))]); forme(corps, [(27, 34), (39, 34), (43, 41), (44, 55), (24, 55), (24, 41)], VI.CUIR, 2, [(3, (35, 36), (39, 36), (41, 42), (41, 52), (37, 52)), (1, (26, 42), (29, 41), (28, 54), (25, 54))])
    im.alpha_composite(corps, (0, dy)); im.alpha_composite(Image.fromarray(h), (0, dy))
    if chapeau:                                                # il soulève son bonnet : cheveux gris écrasés dessous
        c = Image.new('RGBA', (N, N)); forme(c, [(26, 16), (27, 11), (31, 9), (36, 9), (39, 12), (40, 16)], RA('2a2224 54464a 85766f b8aca0 d4cabc'), 3, [(2, (27, 13), (29, 12), (29, 16)), (4, (32, 10), (36, 10), (35, 12))]); im.alpha_composite(c, (0, dy))
        m = Image.new('RGBA', (N, N)); membre(m, [(42, 32, 4), (50, 27, 3.4), (46, 15 - chapeau, 2.8)], VI.ARDOISE); VI.grille(m, 42, 9 - chapeau, VI.POING); im.alpha_composite(m, (0, dy)); im.alpha_composite(Image.fromarray(bonnet), (30, 2 - chapeau + dy))
    if arme:                                                   # manche posé sur l'épaule, fer derrière lui
        d = Image.new('RGBA', (N, N)); forme(d, [(7, 14), (10, 12), (33, 43), (30, 45)], VI.PLANCHE, 2, [(3, (9, 14), (31, 43), (32, 42), (10, 13))]); forme(d, [(4, 6), (13, 8), (14, 14), (9, 18), (3, 20), (0, 15), (1, 9)], FER, 2, [(3, (3, 8), (6, 8), (5, 18), (2, 16)), (4, (1, 10), (2, 9), (2, 16), (1, 15))]); im.alpha_composite(d, (0, dy))
        membre(im, [(21, 33 + dy, 4.2), (20, 42 + dy, 3.6), (27, 42 + dy, 2.8)], VI.ARDOISE); VI.grille(im, 28, 39 + dy, VI.POING)
    else: membre(im, [(21, 33 + dy, 4.2), (19, 41 + dy, 3.6), (19, 45 + dy, 2.8)], VI.ARDOISE); VI.grille(im, 15, 45 + dy, VI.REPOS)
    return im
def case(im): c = Image.new('RGBA', (96, 80)); c.alpha_composite(im, (16, 13)); return c
MARCHE = [dict(jambes=((17, 56), (39, 54)), dy=1), dict(jambes=((23, 54), (32, 55))), dict(jambes=((29, 54), (27, 55)), dy=0), dict(jambes=((22, 56), (34, 53)))]
SCIEUR = MARCHE + [dict(), dict(dy=1, jambes=((21, 56), (35, 55))), dict(geste=((47, 39), (52, 43))), dict(geste=((47, 39), (53, 45))), dict(arme=False), dict(arme=False, dy=1)] + [dict(q, arme=False) for q in MARCHE] + [dict(chapeau=1), dict(chapeau=2)]
def planche(l, chemin): c = Image.new('RGBA', (96 * len(l), 80)); [c.paste(i, (96 * k, 0)) for k, i in enumerate(l)]; c.save(chemin); return c


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', '..', 'plateforme', 'img', 'aventure', 'gestes'); a = planche([reduire(ane(**q)).transpose(0) for q in ANE], f'{d}/ane.png'); s = planche([case(scieur(**q)) for q in SCIEUR], f'{d}/scieur-hache.png')
    v = Image.new('RGB', (96 * 8, 320), (96, 140, 90))
    for y, i in ((0, a), (160, s)): v.paste(i.crop((0, 0, 768, 80)), (0, y), i.crop((0, 0, 768, 80))); j = i.crop((768, 0, 1536, 80)); v.paste(j, (0, y + 80), j)
    if len(sys.argv) > 2: v.resize((v.width * 2, v.height * 2), 0).save(sys.argv[2])
