"""Décor : la cour d'armes d'une forteresse d'Ardance, au crépuscule (scène « L'entraînement » de Tobie et Samson). Lieu sans nom, hors histoire.
La pierre est peinte en plein jour, puis éclairée à chaque image : une lumière du soir partout, et chaque feu ajoute la sienne (`eclairer`).
Le lieu réagit : flaques qui reflètent et ondulent, bannières, brasier qu'on peut souffler, soldats du chemin de ronde, chat, dalles fendues.
Usage : python3 cour_armes.py decor.png [camera] [instant en ms]"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(ICI, '..', d) for d in ('combat', 'village')]
import scene as C, pinceaux_foret as P, crepuscule as N
LARGE, HAUT, SOL = 640, 225, 184                               # le monde ; la caméra en montre 400 de large. SOL : ligne des pieds
MUR = 157                                                      # pied du rempart
hexa, bruit, alea = P.hexa, N.bruit, P.alea
CIEL = P.rampe('10112e 191a44 282358 3e2c68 5d3672 853f6e b14f62 d96c50 f29a52 fcc870')
GRES = P.rampe('4a3238 6a4744 8a6152 a87d62 c49a78 dcb892 efd4ae')
BASALTE = P.rampe('2a2430 3c3440 524854 6c606a 887a80 a6989a')
DALLE = P.rampe('4c4048 64555a 7c6b6c 94827e ab9890 c2b0a4')
SABLE = P.rampe('6a4a3c 8a6450 a67e60 be9872 d2b088 e4c8a0')
TUILE = P.rampe('4a1c22 6e2a28 943c2e b45238 ce6e46')
BOIS = P.rampe('2c1a1a 45291f 62402b 835a3a a57a50 c49c6c')
FER = P.rampe('1c1c28 2e303e 484c5c 6c7284 98a0b0 ccd4de')
ROUGE = P.rampe('3e0c18 641422 8c1e2a b43034 d44a40')
SOIR = np.array((.52, .42, .64))                               # teinte de la lumière du soir
FEUX = {'torche1': (274, 104, 62), 'torche2': (346, 104, 62), 'brasG': (196, 140, 100), 'brasD': (438, 140, 100), 'galerie': (420, 128, 34), 'galerie2': (520, 128, 34)}
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.
YY, XX = np.mgrid[0:HAUT, 0:LARGE]
FLAQUES = ((322, 210, 46, 5), (408, 208, 44, 5.5), (228, 212, 40, 5), (478, 199, 24, 3.2), (150, 201, 30, 4), (560, 212, 38, 5))


class Peintre:
    def __init__(s): s.im = Image.new('RGBA', (LARGE, HAUT)); s.d = ImageDraw.Draw(s.im)
    def boite(s, x0, y0, x1, y1, c): s.d.rectangle((x0, y0, x1, y1), fill=tuple(int(v) for v in c) + (255,))
    def pt(s, x, y, c):
        if 0 <= x < LARGE and 0 <= y < HAUT: s.im.putpixel((int(x), int(y)), tuple(int(v) for v in c) + (255,))
    def poly(s, p, c): s.d.polygon(p, fill=tuple(int(v) for v in c) + (255,))
    def ligne(s, p, c, l=1): s.d.line(p, fill=tuple(int(v) for v in c) + (255,), width=l)


def pierres(p, x0, y0, x1, y1, r, g, lg=15, ht=7, clair=0., forme=None):
    """Appareil de pierres : chaque bloc a son ton, une arête claire en haut, une ombre en bas, quelques éclats."""
    q = random.Random(g); a = np.array(p.im)
    for j, y in enumerate(range(y0, y1 + 1, ht)):
        x = x0 - q.randrange(lg)
        while x <= x1:
            w = lg + q.randrange(-4, 6); k = 2.4 + clair + q.uniform(-.75, .75); X0, X1, Y1 = max(x, x0), min(x + w - 1, x1), min(y + ht - 1, y1)
            if X0 <= X1:
                a[y:Y1 + 1, X0:X1 + 1] = (*r[int(np.clip(k, 0, len(r) - 1))], 255); a[y, X0:X1 + 1, :3] = r[int(np.clip(k + 1, 0, len(r) - 1))]; a[Y1, X0:X1 + 1, :3] = r[int(np.clip(k - 1.3, 0, len(r) - 1))]
                if x >= x0: a[y:Y1 + 1, X0, :3] = r[int(np.clip(k - 1, 0, len(r) - 1))]
                for _ in range(q.randrange(3)):
                    u, v = q.randint(X0, X1), q.randint(y, Y1); a[v, u:u + 1 + q.randrange(3), :3] = r[int(np.clip(k + q.choice((-1, 1)), 0, len(r) - 1))]
            x += w
    if forme is not None: b = np.array(p.im); a = np.where(forme[..., None], a, b)
    p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im)


def arche(cx, y0, l, h): return (np.abs(XX - cx) <= l / 2) & (YY <= y0) & ((YY >= y0 - h + l / 2) | (np.hypot(XX - cx, YY - (y0 - h + l / 2)) <= l / 2))


def monter():
    F = {}; r = random.Random(7); p = Peintre(); fen = []       # fen : fenêtres allumées (x, y, l, h)
    # --- Rempart et bâtiments.
    pierres(p, 96, 88, 252, MUR, GRES, 1); pierres(p, 368, 88, 566, MUR, GRES, 2)
    for a, b in ((96, 250), (370, 566)):                       # merlons, corniche
        for x in range(a, b, 21): pierres(p, x, 77, min(x + 12, b), 87, GRES, x, 13, 6, .5)
        p.boite(a, 88, b, 90, GRES[5]); p.boite(a, 91, b, 91, GRES[1])
        for x in range(a + 5, b, 14): p.boite(x, 92, x + 4, 94, GRES[3]); p.boite(x, 95, x + 4, 95, GRES[1])
    for x in (118, 236, 392, 552): pierres(p, x - 6, 92, x + 6, MUR, GRES, x + 9, 13, 7, .6); p.boite(x + 7, 96, x + 8, MUR, GRES[1])    # contreforts
    pierres(p, 250, 64, 370, MUR, GRES, 3, 17, 8, .25)          # le châtelet et sa porte
    for x in range(248, 368, 18): pierres(p, x, 52, x + 11, 63, GRES, x, 12, 6, .8)
    p.boite(247, 63, 373, 65, GRES[5]); p.boite(248, 66, 372, 66, GRES[1])
    m = arche(310, MUR, 58, 66); pierres(p, 0, 60, LARGE - 1, MUR, BASALTE, 5, 9, 8, .8, m); m2 = arche(310, MUR, 46, 59); a = np.array(p.im)
    PAS = P.rampe('1a1220 2e1a22 48282a 6e3e30 a0623a d89448'); a[m2, :3] = PAS[0]
    for i, (l_, h_) in enumerate(((44, 57), (36, 48), (29, 40), (23, 33))): mm = arche(310, MUR - i * 2, l_, h_ - i); a[mm, :3] = np.array(PAS[i])[None] * np.where((YY[mm] % 6 == 0) | ((XX[mm] + YY[mm] // 6 * 4) % 9 == 0), .82, 1.)[:, None]; a[arche(310, MUR - i * 2, l_, h_ - i) & (YY > MUR - 5 - i * 2), :3] = PAS[min(5, i + 1)]
    mm = arche(310, MUR - 8, 16, 25); a[mm, :3] = PAS[5]; a[mm & (np.abs(XX - 310) < 4), :3] = (250, 200, 112); a[mm & (YY > MUR - 12), :3] = PAS[4]; p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im); F['passage'] = m2
    for x in range(289, 333, 7):                               # herse à moitié levée
        p.ligne((x, 99, x, 121), FER[1]); p.poly([(x - 1, 121), (x + 1, 121), (x, 125)], FER[2]); p.ligne((x + 1, 99, x + 1, 120), FER[3])
    for y in (105, 113): p.ligne((287, y, 333, y), FER[1]); p.ligne((287, y + 1, 333, y + 1), FER[3])
    a = np.array(p.im); q = np.zeros_like(m2); q[98:126] = m2[98:126]; b = np.array(p.im); a[~q & (YY > 90) & (YY < 126) & m & ~m2] = b[~q & (YY > 90) & (YY < 126) & m & ~m2]
    for cx in (420, 470, 520):                                 # galerie d'arcades
        m = arche(cx, MUR, 38, 46); m2 = arche(cx, MUR, 30, 41); pp = Peintre(); pp.im = Image.fromarray(a); pierres(pp, 398, 100, 542, MUR, BASALTE, cx, 8, 7, .9, m); a = np.array(pp.im)
        a[m2, :3] = P.tons(P.rampe('16121e 221a28 32242e 463238'), np.clip(.2 + (MUR - YY) / 90. + .3 * (alea(XX // 6, YY // 5, 3) - .5), 0, .99))[m2]
        a[m2 & (YY > MUR - 4), :3] = DALLE[1]
    p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im)
    for x in (445, 495): p.boite(x - 4, 116, x + 4, 119, GRES[6]); p.boite(x - 3, 120, x + 3, MUR - 4, GRES[4]); p.boite(x + 2, 120, x + 3, MUR - 4, GRES[2]); p.boite(x - 3, 120, x - 3, MUR - 4, GRES[6]); p.boite(x - 5, MUR - 3, x + 5, MUR, GRES[3])
    # tour ronde à gauche : la pierre tourne, donc s'assombrit sur les bords
    pierres(p, 0, 22, 96, MUR, GRES, 11, 13, 7, .3); a = np.array(p.im); m = (XX <= 96) & (YY >= 22) & (YY <= MUR); k = np.clip(1.12 - ((XX - 40) / 62.) ** 2 * .85, .3, 1.1); a[m, :3] = (a[m, :3] * k[m][:, None]).clip(0, 255); p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im)
    for x in range(-6, 104, 17): pierres(p, max(0, x), 6, min(x + 10, 101), 17, GRES, x + 60, 11, 6, .4)
    p.boite(0, 18, 101, 21, GRES[4]); p.boite(0, 22, 101, 23, GRES[1])
    for x in range(4, 100, 12): p.boite(x, 24, x + 4, 28, GRES[3]); p.boite(x, 29, x + 4, 29, GRES[1])
    for x, y in ((34, 50), (68, 82), (34, 96)):
        m = arche(x, y + 16, 9, 20); a = np.array(p.im); a[nd.binary_dilation(m, iterations=2), :3] = GRES[5]; a[m, :3] = (250, 176, 84); p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im); p.ligne((x, y - 2, x, y + 16), BASALTE[1]); p.ligne((x - 4, y + 7, x + 4, y + 7), BASALTE[1]); fen.append((x, y + 7, 9, 20))
    m = arche(74, MUR, 22, 34); pierres(p, 0, 110, 96, MUR, BASALTE, 6, 8, 7, .8, nd.binary_dilation(m, iterations=4)); a = np.array(p.im); a[m, :3] = BOIS[2]; a[m & (XX % 5 == 0), :3] = BOIS[1]; a[m & (XX % 5 == 1), :3] = BOIS[3]
    for y in (132, 146): a[m & (YY >= y) & (YY <= y + 1), :3] = FER[2]
    p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im); p.boite(81, 141, 82, 143, FER[5])
    # le corps de garde à droite : toit de tuiles, fenêtres allumées
    pierres(p, 566, 96, LARGE - 1, MUR, GRES, 13, 15, 7, .4); 
    for j, y in enumerate(range(58, 98, 4)):
        for x in range(556 + (j % 2) * 3 - j * 0, LARGE + 6, 6):
            if x > 590 - j * 3.6: c = TUILE[int(np.clip(2 + 1.4 * (alea(x, y, 4) - .5) * 2 + (j < 2), 0, 4))]; p.boite(x, y, x + 4, y + 3, c); p.boite(x, y + 3, x + 4, y + 3, TUILE[0]); p.pt(x + 5, y + 2, TUILE[0])
    p.boite(552, 97, LARGE, 99, BOIS[1]); p.boite(552, 97, LARGE, 97, BOIS[3])
    for x in (588, 622): p.boite(x - 8, 108, x + 8, 128, BOIS[1]); p.boite(x - 6, 110, x + 6, 126, (250, 176, 84)); p.boite(x - 1, 110, x, 126, BOIS[1]); p.boite(x - 6, 117, x + 6, 118, BOIS[1]); p.boite(x - 9, 129, x + 9, 131, GRES[5]); fen.append((x, 118, 13, 17))
    # blasons et râtelier mural
    for x in (277, 343):                                       # appliques des torches
        p.boite(x - 4, 112, x - 2, 122, FER[1]); p.boite(x - 5, 110, x - 1, 112, FER[3])
    # --- Sol : dalles en perspective, piste de sable ovale bordée de pierre claire.
    a = np.array(p.im); y, h, j = MUR + 1, 3, 0; g = random.Random(5)
    while y < HAUT:
        w0 = 12 + 5.4 * h; x = -g.uniform(0, w0)
        while x < LARGE:
            w = w0 * g.uniform(.75, 1.25); k = 2.5 + g.uniform(-.9, .9); X0, X1, Y1 = int(max(0, x)), int(min(LARGE, x + w)), min(HAUT, y + h)
            a[y:Y1, X0:X1] = (*DALLE[int(np.clip(k, 0, 5))], 255); a[y, X0:X1, :3] = DALLE[int(np.clip(k + 1, 0, 5))]; a[Y1 - 1, X0:X1, :3] = DALLE[max(0, int(k - 1.6))]
            if X1 > 0: a[y:Y1, X1 - 1, :3] = DALLE[max(0, int(k - 1.6))]
            for _ in range(int(w / 9)):                        # usure
                u, v = g.randrange(X0, max(X0 + 1, X1)), g.randrange(y, Y1); a[v, u:min(X1, u + g.randrange(1, 5)), :3] = DALLE[int(np.clip(k + g.choice((-1, 1)), 0, 5))]
            x += w
        y += h; j += 1; h += 1 if j % 2 or h > 6 else 0
    e = np.hypot((XX - 330) / 176., (YY - 183) / 21.); e2 = e + .02 * (bruit(XX / 9., YY / 3., 4) - .5); pis = e2 < .93; v = .52 + .3 * (bruit(XX / 17., YY / 4., 9) - .5) + .16 * (alea(XX // 2, YY, 3) - .5) + .1 * np.sin(XX / 26. + YY / 3.); a[pis, :3] = P.tons(SABLE, np.clip(v, .05, .95))[pis]
    b = (e2 >= .93) & (e2 < 1.02); a[b, :3] = DALLE[5]; a[b & ((np.arctan2((YY - 183) / 21., (XX - 330) / 176.) * 24).astype(int) % 2 == 0), :3] = DALLE[4]; a[(e2 >= 1.02) & (e2 < 1.06), :3] = DALLE[0]; F['piste'] = pis
    a[MUR + 1:MUR + 4] = (a[MUR + 1:MUR + 4] * np.array((.55, .55, .6, 1))).astype(np.uint8)            # ombre au pied du mur
    F['sol'] = YY > MUR; F['fen'] = fen; p.im = Image.fromarray(a); p.d = ImageDraw.Draw(p.im)
    # --- Mobilier d'entraînement (pied à y).
    def mannequin(x, y, s=1, coups=3):
        p.poly([(x - 7, y), (x + 7, y), (x + 4, y - 3), (x - 4, y - 3)], BOIS[1]); p.boite(x - 1, y - 40, x + 1, y - 3, BOIS[2]); p.boite(x - 1, y - 40, x - 1, y - 3, BOIS[4]); p.boite(x - 15, y - 31, x + 15, y - 29, BOIS[3]); p.boite(x - 15, y - 29, x + 15, y - 29, BOIS[1])
        for i in range(-7, 8):
            for q in range(-36, -13):
                if abs(i) <= 7 - max(0, q + 20) * .4: c = SABLE[int(np.clip(3 - i * .22 + 1.5 * (alea(i + x, q, 2) - .5), 1, 5))]; p.pt(x + i, y + q, c)
        for q in (-33, -24, -16): p.ligne((x - 7, y + q, x + 6, y + q), ROUGE[1]); p.ligne((x - 7, y + q - 1, x + 6, y + q - 1), ROUGE[3])
        for i in range(-5, 6):
            for q in range(-48, -37):
                if math.hypot(i, (q + 42.5) * .95) < 5.3: p.pt(x + i, y + q, SABLE[int(np.clip(3.4 - i * .3, 1, 5))])
        r_ = random.Random(x)
        for _ in range(coups): i, q = r_.randint(-5, 2), r_.randint(-31, -18); p.ligne((x + i, y + q, x + i + 4, y + q + 3), SABLE[0])
        for i in range(-8, 9):                                 # bouclier pendu au bras
            for q in range(-9, 10):
                if math.hypot(i, q) < 7.5: p.pt(x + s * 14 + i, y - 25 + q, ROUGE[3 if i + q < -4 else 2 if i + q < 5 else 1] if math.hypot(i, q) < 5.8 else FER[4 if i + q < 0 else 2])
        p.boite(x + s * 14 - 1, y - 26, x + s * 14 + 1, y - 24, P.R['or'][4])
    mannequin(126, 165, 1); mannequin(160, 162, -1, 5)
    x, y = 198, 162                                            # râtelier : lances, épées, masses
    for i, (k, h) in enumerate((('l', 58), ('e', 34), ('e', 36), ('l', 62), ('e', 33), ('l', 55))):
        u = x - 20 + i * 8
        if k == 'l': p.boite(u, y - h, u, y - 4, BOIS[4]); p.boite(u + 1, y - h, u + 1, y - 4, BOIS[2]); p.poly([(u - 2, y - h), (u + 3, y - h), (u, y - h - 9)], FER[5]); p.ligne((u + 1, y - h, u, y - h - 8), FER[3])
        else: p.boite(u, y - h, u + 1, y - 8, FER[4]); p.boite(u + 1, y - h, u + 1, y - 8, FER[2]); p.boite(u - 3, y - h, u + 4, y - h, P.R['or'][3]); p.boite(u, y - h - 6, u + 1, y - h - 1, BOIS[1])
    for q in (-26, -8): p.boite(x - 26, y + q, x + 26, y + q + 2, BOIS[3]); p.boite(x - 26, y + q + 2, x + 26, y + q + 2, BOIS[1])
    for u in (-26, 24): p.boite(x + u, y - 34, x + u + 2, y, BOIS[2]); p.boite(x + u, y - 34, x + u, y, BOIS[4])
    p.d = ImageDraw.Draw(p.im); x, y = 566, 176                  # caisse et tonneau
    p.boite(x - 14, y - 19, x + 12, y, BOIS[3]); [p.boite(x - 14, y - q, x + 12, y - q, BOIS[1]) for q in (0, 6, 12, 19)]; p.boite(x - 14, y - 18, x + 12, y - 18, BOIS[5]); p.boite(x - 14, y - 19, x - 12, y, BOIS[2]); p.boite(x + 10, y - 19, x + 12, y, BOIS[2]); p.ligne((x - 11, y - 1, x + 9, y - 17), BOIS[1], 2)
    x = 596
    for q in range(25): w = 9 + 2.2 * math.sin(q / 24 * math.pi); [p.pt(x + i, y - 1 - q, FER[3 if i < 0 else 2] if q in (4, 5, 19, 20) else BOIS[int(np.clip(3.4 - i * .22 - (i % 4 == 0), 0, 5))]) for i in range(-int(w), int(w) + 1)]
    # banc de pierre et de bois, au bord de la piste
    x, y = 512, 186; p.boite(x - 24, y - 15, x + 24, y - 12, BOIS[4]); p.boite(x - 24, y - 15, x + 24, y - 15, BOIS[5]); p.boite(x - 24, y - 11, x + 24, y - 10, BOIS[1])
    for u in (-19, 14): p.boite(x + u, y - 9, x + u + 5, y, GRES[4]); p.boite(x + u + 4, y - 9, x + u + 5, y, GRES[2]); p.boite(x + u, y - 9, x + u + 5, y - 9, GRES[1])
    for n in ('brasG', 'brasD'):                               # deux brasiers sur trépied
        x = FEUX[n][0]; y = 168; [p.ligne((x + a_, y - 24, x + b_, y), FER[c], 2) for a_, b_, c in ((-5, -9, 2), (5, 9, 1), (0, 1, 1))]; p.ligne((x - 6, y - 10, x + 6, y - 10), FER[3]); p.poly([(x - 11, y - 31), (x + 11, y - 31), (x + 6, y - 22), (x - 6, y - 22)], FER[2]); p.boite(x - 12, y - 32, x + 12, y - 31, FER[4]); p.ligne((x - 9, y - 28, x - 5, y - 23), FER[4])
    a = np.array(p.im); F['base'] = a[..., :3].astype(float); F['plein'] = a[..., 3] > 0
    # --- Flaques.
    m = np.zeros((HAUT, LARGE), bool)
    for x, y, rx, ry in FLAQUES: m |= np.hypot((XX - x) / rx, (YY - y) / ry) + .5 * (bruit(XX / 8., YY / 2.4, x) - .5) < .95
    F['flaque'] = m & (YY > SOL + 4); F['rive'] = nd.binary_dilation(F['flaque']) & ~F['flaque'] & (YY > SOL + 3)
    # --- Cartes de lumière des feux fixes : le bord suit les pierres.
    F['lum'] = {}
    for n, (x, y, r_) in FEUX.items():
        d = np.where(YY <= MUR, np.hypot(XX - x, (YY - y) * 1.1), np.hypot((XX - x), (YY - 170) * 2.3 + (8 if 'bras' in n else 34))); d = d + 5 * (alea(XX // 7, YY // 4, 6) - .5); F['lum'][n] = np.clip(1 - d / (r_ * 1.45), 0, 1) ** 1.5
        if 'galerie' in n: F['lum'][n] *= (YY <= MUR + 14)
    f = np.zeros((HAUT, LARGE)); f += .9 * np.exp(-(np.hypot((XX - 310) / 40., (YY - MUR - 6) / 14.)) ** 2) * (YY > MUR); F['porte'] = f; F['auto'] = np.zeros((HAUT, LARGE), bool); F['auto'] |= F['passage'] & (YY > 104)
    for x, y, l, h in fen: F['auto'] |= (np.abs(XX - x) <= l / 2) & (np.abs(YY - y) <= h / 2) & (F['base'][..., 0] > 240)
    # --- Lointain : la forteresse, ses tours et ses toits, sur le ciel (parallaxe).
    l2 = LARGE + 60; im = Image.new('L', (l2, HAUT)); d = ImageDraw.Draw(im); q = random.Random(12); f2 = []
    for k, (n, base, ton) in enumerate(((17, 96, 90), (15, 108, 160))):
        for i in range(n):
            x = i * l2 / n + q.uniform(-10, 10); w = q.uniform(16, 38); h = q.uniform(20, 46) - 10 * k; g = q.randrange(4)
            d.rectangle((x - w / 2, base - h, x + w / 2, HAUT), fill=ton)
            if g < 2: d.polygon([(x - w / 2 - 3, base - h), (x + w / 2 + 3, base - h), (x + w * .22, base - h - w * .42), (x - w * .22, base - h - w * .42)], fill=ton + 12)
            elif g == 2: [d.rectangle((x - w / 2 + u, base - h - 4, x - w / 2 + u + 3, base - h), fill=ton) for u in range(0, int(w) - 2, 7)]
            else: d.polygon([(x - w / 2 - 2, base - h), (x + w / 2 + 2, base - h), (x, base - h - w * .9)], fill=ton + 12)
            for _ in range(q.randrange(1, 5)): f2.append((int(x + q.uniform(-w / 2 + 3, w / 2 - 4)), int(base - h + q.uniform(5, 26)), k, q.random()))
    for x, h, w in ((168, 74, 30), (300, 92, 22), (330, 58, 58), (505, 80, 34)):      # le donjon et ses grandes tours
        d.rectangle((x - w / 2, 108 - h, x + w / 2, HAUT), fill=125); d.rectangle((x - w / 2 - 3, 108 - h, x + w / 2 + 3, 113 - h), fill=140); [d.rectangle((x - w / 2 - 3 + u, 104 - h, x - w / 2 + u, 108 - h), fill=140) for u in range(0, int(w) + 5, 6)]
        [f2.append((int(x + q.uniform(-w / 2 + 3, w / 2 - 4)), int(108 - h + 12 + 9 * i), 1, q.random())) for i in range(3)]
    g = np.array(im); F['loin'] = g; F['fen2'] = [(x, y, r_) for x, y, k, r_ in f2 if 0 < x < l2 - 2 and 0 < y < HAUT - 3]; gauche = np.pad(g, ((0, 0), (1, 0)))[:, :-1]; droite = np.pad(g, ((0, 0), (0, 1)))[:, 1:]; dessus = np.pad(g, ((1, 0), (0, 0)))[:-1]
    F['bord'] = (g > 0) & ((dessus < g - 5) | (np.where(np.arange(l2)[None] < 380, droite, gauche) < g - 5)); F['etoiles'] = [(q.randrange(LARGE), int(4 + 60 * q.random() ** 1.4), q.random()) for _ in range(70)]
    # --- Premier plan : deux colonnes sombres et une chaîne, qui glissent plus vite.
    return F


_F = None
def pieces():
    global _F
    if _F is None: _F = monter()
    return _F


def paliers(I, cx=0, n=7):
    """Lumière en marches franches, tramée sur la grille : jamais de dégradé lisse."""
    h, l = I.shape; b = BAYER[np.arange(h)[:, None] % 4, (np.arange(l)[None] + cx) % 4]; return np.floor(I * n + b * .8) / n


def flamme(a, x, y, t, g, f=1., large=7, haut=17, penche=0.):
    """Flamme de brasier : langues découpées dans un bruit qui monte ; f = 0 : des braises seulement."""
    if f < .05: return
    H, L = a.shape[:2]
    for i in range(-large - 6, large + 7):
        for j in range(0, int(haut * 1.9)):
            u = j / (haut * f); xi = i - penche * j * .5; w = large * (1 - .55 * min(1, u)) * (1 if u < 1.3 else .6)
            n = float(bruit(np.array((xi + 40) / 3.4), np.array((j - t * .055 + g * 31) / 6.2), g)); v = 1.25 - abs(xi) / max(w, .6) * .62 - u * .82 + (n - .5) * 1.15
            if v > .25: C._pt(a, x + i, y - j, C.FEU[2 if v < .42 else 3 if v < .62 else 4 if v < .86 else 5 if v < 1.2 else 6])


def banniere(a, x, y, t, vent, h=44, l=9):
    """Bannière rouge à flamme d'or : l'onde naît en haut et grandit vers le bas."""
    for j in range(-1, h):
        dx = (.5 + 2.6 * vent) * (max(0, j) / h) ** 1.3 * math.sin(j / 7. - t / 250.) + vent * 5 * max(0, vent - .6) * (j / h) ** 2
        for i in range(-l, l + 1):
            if j > h - 8 and abs(i) < (j - h + 8): continue
            o = math.sin(j / 7. - t / 250. + i / 5.); c = ROUGE[int(np.clip(2.2 + 1.3 * o, 0, 4))]; u, v = i, j - 19
            if abs(i) >= l - 1 or j < 2: c = P.R['or'][3 if o > 0 else 2]
            elif -10 < v < 9 and abs(u + (.8 * math.sin(v / 2.5) if v < 0 else 0)) < (4.6 * math.sqrt(max(0, 1 - (v / 9) ** 2)) if v > -1 else 4.4 * (1 + v / 10.) ** .8): c = P.R['or'][5 if abs(u) < 1.6 and v > -2 else 4]
            X, Y = round(x + i + dx), y + j
            if 0 <= X < a.shape[1] and 0 <= Y < a.shape[0]: a[Y, X] = c
    X0 = round(x); a[max(0, y - 2):y, max(0, X0 - l - 2):max(0, X0 + l + 3)] = FER[3]


GARDE = ['..kk..', '.kssk.', '.kook.', '.krrk.', 'krrrrk', 'krRRrk', 'krRRrk', 'krrrrk', '.kbbk.', '.kbbk.']
def soldat(a, x, y, pas, vers=1, regarde=False):
    """Soldat du chemin de ronde, casque et lance : on ne voit que le haut du corps derrière les merlons."""
    c = {'k': (22, 14, 26), 's': FER[4], 'o': (226, 160, 120), 'r': ROUGE[2], 'R': ROUGE[3], 'b': BOIS[1]}; dy = pas % 2
    for j, l in enumerate(GARDE):
        for i, ch in enumerate(l if vers > 0 else l[::-1]):
            if ch != '.': C._pt(a, x + i - 3, y + j - 10 - dy, c[ch])
    for j in range(24): C._pt(a, x + vers * 5, y - 20 + j - dy, BOIS[4])
    for i, j in ((0, -23), (0, -22), (-1, -21), (0, -21), (1, -21)): C._pt(a, x + vers * 5 + i, y + j - dy, FER[5])
    if regarde: C._pt(a, x + (1 if vers > 0 else -2), y - 7 - dy, (255, 220, 160))


CHAT = {'dort': ['..........', '..........', '...kkkkk..', '.kkkkkkkk.', 'kkokkkkkkk', '.kkkkkkkk.'],
        'leve': ['.k.k......', '.kkk......', '.oko.kkk..', '.kkkkkkkk.', '..kkkkkkkk', '.kkkkkkkk.'],
        'gros': ['k..k..kk..', 'kkkk.kkkkk', 'okok.kkkkk', 'kkkkkkkk.k', '.kkkkkk...', '.k.kk.k...'],
        'assis': ['k..k......', 'kkkk......', 'okok......', 'kkkk......', '.kkkk.....', '.kkkkk....', '.kkkkkk..k', '.kk.kkkkk.']}
def chat(a, x, y, pose, t, vers=1):
    g = CHAT[pose]
    for j, l in enumerate(g):
        for i, ch in enumerate(l if vers > 0 else l[::-1]):
            if ch == '.': continue
            c = (34, 26, 40) if ch == 'k' else (255, 190, 70)
            if ch == 'o' and (pose == 'dort' or t % 3700 < 130): c = (34, 26, 40)
            C._pt(a, x + i, y - len(g) + j, c)
            if ch == 'k' and j and g[j - 1][i if vers > 0 else len(l) - 1 - i] == '.': C._pt(a, x + i, y - len(g) + j, (96, 66, 78))
    if pose in ('leve', 'assis'):                              # la queue bat
        q = round(1.6 * math.sin(t / 420)); C._pt(a, x + (9 if vers > 0 else 0), y - 3 - abs(q), (34, 26, 40)); C._pt(a, x + (10 if vers > 0 else -1), y - 4 - abs(q), (34, 26, 40))


def ciel(t, cam, nuit):
    """Bandes tramées du couchant ; `nuit` de 0 à 1 fait descendre l'obscurité et sortir les étoiles."""
    H, L = 160, 400; y, x = np.mgrid[0:H, 0:L]; X = x + cam * .06; h = y / 118.; lueur = np.exp(-((X - 235) / 150.) ** 2)
    v = .10 + h ** 1.25 * (.86 - .24 * nuit) + .25 * lueur * h ** 1.6 * (1 - .55 * nuit) - .20 * nuit; b = BAYER[y % 4, x % 4] - .5
    s = t * .0035; n = .62 * bruit((X + s) / 62., y / 9., 1) + .38 * bruit((X + s * 1.5) / 23., y / 4.5, 2); c = np.clip((n - .53) * 4.5, 0, 1) * np.clip(y / 26., .25, 1); dessous = np.clip((n - np.roll(n, -3, 0)) * 9, -1, 1)
    v = v + c * (.10 + .17 * dessous * (.4 + lueur)) * (1 - .4 * nuit); a = P.tons(CIEL, np.clip(v + b * .05, 0, .99)).astype(float)
    for i, (ex, ey, e) in enumerate(pieces()['etoiles']):
        X_ = round(ex * .8 - cam * .06); f = (nuit * 1.5 + .35 - e) * (.7 + .3 * math.sin(t / 300. + i * 2))
        if 0 <= X_ < L and f > .15 and c[ey, X_] < .35: a[ey, X_] = np.minimum(255, a[ey, X_] + np.array((190, 196, 225)) * min(1, f))
    return a


def fond(t, cam, vent=.3, nuit=0., feux=None, sombre=0., marque=None, ondes=(), lumieres=(), garde=0., ch='dort'):
    """Le décor sans les personnages, 400 x 225. feux : force des feux (nom -> 0 à 1). vent : nombre, ou fonction de x (monde).
    marque : (x, f, braise) dalles fendues par l'estoc. lumieres : lumières de passage [(x monde, y, rayon, couleur, force)]. Rend (image, contexte) : le contexte sert aux reflets."""
    F = pieces(); feux = feux or {}; L = 400; cam = int(min(max(cam, 0), LARGE - L)); V = vent if callable(vent) else (lambda x: vent); a = np.zeros((HAUT, L, 3)); a[:160] = ciel(t, cam, nuit)
    # lointain
    o = int(20 + cam * .3); g = F['loin'][:, o:o + L]; m = g > 0; h = np.clip((YY[:, :L] - 20) / 90., 0, 1)[..., None]; proche = (g.astype(float) / 172.)[..., None]; t0 = np.array((104, 66, 110)) * (1 - proche) + np.array((62, 42, 84)) * proche; t0 = t0 + np.array((60, 26, 6)) * h * (1 - proche * .6); t0 = t0 * (1 - .32 * nuit); a[m] = t0[m]
    b = F['bord'][:, o:o + L]; a[b] = a[b] * .55 + np.array((236, 132, 88)) * .45 * (1 - .5 * nuit)
    for x, y, r in F['fen2']:
        if 0 <= x - o < L - 1 and F['loin'][y, x] and (t / 9000. + r * 5) % 5 > .5: a[y:y + 2, x - o:x - o + 1 + (r > .6)] = (255, 190, 96) if r > .3 else (214, 122, 70)
    for i, x in enumerate((86, 246, 372, 560)):                # fumées des cheminées
        for k in range(9): u = ((t / 5200. + k / 9.) % 1); X = x - o + 26 * u * (.5 + V(300)) + 2 * math.sin(u * 9 + i); y = 74 - 44 * u + i * 3; R = 1.5 + 4 * u; yy, xx = np.ogrid[:HAUT, :L]; q = (np.hypot(xx - X, (yy - y) * 1.3) < R) & (BAYER[yy % 4, xx % 4] > u * 1.05); a[q] = a[q] * .55 + np.array((128, 84, 116)) * .45
    # chemin de ronde
    for i, (x0, v, a0, b0) in enumerate(((140, 11, 104, 242), (505, 9, 380, 560))):
        lg = b0 - a0; s = (x0 - a0 + t * v / 1000. * (1 - .0)) % (2 * lg); x = a0 + (s if s < lg else 2 * lg - s); vers = 1 if s < lg else -1
        if garde: x = (214, 400)[i]; vers = (1, -1)[i]         # ils s'arrêtent pour regarder
        soldat(a, round(x) - cam, 86, 0 if garde else int(t / 330), vers, bool(garde))
    # pierre : lumière du soir + feux
    B = F['base'][:, cam:cam + L]; pl = F['plein'][:, cam:cam + L]; ferme = 1 - .22 * nuit; I = np.zeros((HAUT, L)); 
    for n, lum in F['lum'].items():
        f = feux.get(n, 1.); k = zlib_(n); I += lum[:, cam:cam + L] * f * (1 + .07 * math.sin(t / 97. + k) + .05 * math.sin(t / 41. + 2 * k))
    I += F['porte'][:, cam:cam + L]; I = paliers(np.minimum(I * .95, 1.25), cam)[..., None]; haut = np.clip(1.16 - (YY[:, :L] - 40) / 420., .8, 1.2)[..., None]
    mur = np.where(YY[:, :L] <= MUR, .66, .92)[..., None]; lit = SOIR * ferme * haut + I * np.array((.92, .60, .34)) * mur
    for x, y, r, c, f in lumieres:
        if f > .02:
            yy, xx = YY[:, :L], XX[:, :L]; d = np.where(yy <= MUR, np.hypot(xx + cam - x, (yy - y) * 1.1) + 14, np.hypot(xx + cam - x, (yy - SOL - 3) * 2.6 + 4)) + 6 * (alea((xx + cam) // 7, yy // 4, 6) - .5); lit = lit + paliers(np.clip(1 - d / r, 0, 1) ** 1.3 * f, cam)[..., None] * np.array(c) / 255.
    s = B * lit
    au = F['auto'][:, cam:cam + L]; s[au] = B[au] * (.93 + .05 * math.sin(t / 210.))
    if marque and marque[1] > 0:                               # les dalles fendues et noircies par le feu, en éventail derrière Tobie
        x0, f, br = marque; xx, yy = XX[:, :L] + cam - x0, YY[:, :L] - SOL - 2; d = np.hypot(xx, yy * 2.6); ang = np.arctan2(yy * 2.6, xx); n = bruit((xx + 300) / 11., (yy + 40) / 3., 8); eventail = (np.abs(ang) < .42 + .12 * n) & (xx > -4) & (d < 150 * f * (.7 + .5 * n)) & (yy > -24)
        k = np.clip(1.1 - d / (165 * f), 0, 1); tr = eventail & (BAYER[YY[:, :L] % 4, (XX[:, :L] + cam) % 4] < k * 1.15); s[tr] *= .60
        for i in range(7):
            an = -.34 + .115 * i; q = np.abs(ang - an - .10 * np.sin(d / 9. + i * 2)) * d < .8 + .5 * (d < 40); q &= (d < (150 - 26 * abs(i - 3)) * f) & (xx > 0) & (yy > -24); s[q] = (24, 12, 20)
            if br > 0: q2 = q & (bruit((xx + 50) / 7., yy + 60. + t / 300., i) > 1 - br * .8); s[q2] = np.array(C.FEU[3 if br < .5 else 4])
    a[pl] = s[pl]
    # vie du mur : flammes, bannières, chat
    for n in ('torche1', 'torche2'): x, y, _ = FEUX[n]; flamme(a, x - cam, y + 6, t, 3 + (n == 'torche2'), feux.get(n, 1.), 3, 9, V(x) * .5)
    for x in (118, 236, 392, 552): v = V(x); s0 = a.copy(); banniere(a, x - cam, 98, t + x * 9, abs(v), 42); d = np.any(a != s0, -1); a[d] = a[d] * (SOIR * ferme * 1.15 + I[d] * np.array((1.0, .62, .34)))
    for n in ('brasG', 'brasD'):
        x, y, _ = FEUX[n]; f = feux.get(n, 1.); flamme(a, x - cam, y - 3, t, 1 + (n == 'brasD'), f, 9, 19, V(x) * .55)
        for i in range(-9, 10):
            if alea(i, int(t / 140), 5) > .45: C._pt(a, x - cam + i, y - 4 - (i % 3 == 0), C.FEU[3 if alea(i, int(t / 220), 9) > .5 else 2])
    return a, dict(cam=cam, t=t, ondes=ondes, I=I)


def zlib_(n): return sum(map(ord, n)) % 13


def reflets(a, ctx):
    """À appeler une fois les personnages posés : l'eau des flaques renvoie l'image, un peu plus sombre, brouillée par les ondes."""
    F = pieces(); cam, t = ctx['cam'], ctx['t']; m = F['flaque'][:, cam:cam + 400]; ys, xs = np.nonzero(m)
    dx = np.round(.9 * np.sin(ys * 1.9 + t / 260.)).astype(int); dy = np.zeros(len(ys)); clair = np.zeros(len(ys), bool)
    for x0, y0, age, f in ctx['ondes']:                        # cercles couchés qui s'ouvrent dans l'eau
        if 0 <= age < 1500: d = np.hypot(xs + cam - x0, (ys - y0) * 3.2); w = np.exp(-((d - age * .16) / 9.) ** 2) * f * (1 - age / 1500.); dx += np.round(3 * w * np.sin(d / 3.)).astype(int); clair |= w > .55
    src = np.clip(2 * SOL + 2 - ys - (ys - SOL) * .15, 0, HAUT - 1).astype(int); X = np.clip(xs + dx, 0, 399); c = a[src, X] * np.array((.50, .46, .66)) + np.array((12, 11, 30)); clair &= (xs + ys) % 2 == 0; c[clair] = c[clair] * .6 + np.array((170, 130, 170)) * .4
    b = (ys * 7 + xs + cam + int(t / 180)) % 53 == 0; c[b] = c[b] + 40; a[ys, xs] = np.minimum(255, c); r = F['rive'][:, cam:cam + 400]; a[r] *= .72


def devant(a, t, cam, vent=.3):
    """Premier plan sombre : deux piliers, une chaîne et un bout d'étoffe, plus rapides que la caméra."""
    for x0, sens in ((66, 1), (742, -1)):
        x = round(x0 - cam * 1.35)
        if x < -60 or x > 460: continue
        x1, x2 = max(0, x - 15), min(400, x + 15)
        if x1 < x2: a[:, x1:x2] = np.array((22, 16, 32)); 
        for u, c in ((14, (70, 40, 52)), (13, (44, 28, 44))) if sens > 0 else ((-15, (70, 40, 52)), (-14, (44, 28, 44))):
            if 0 <= x + u < 400: a[:, x + u] = c
        for y in range(8, HAUT, 26): a[y:y + 1, x1:x2] = (12, 9, 20)
        for y0, w in ((0, 24), (HAUT - 14, 22)): a[y0:y0 + 14, max(0, x - w):max(0, min(400, x + w))] = (18, 13, 28); a[y0 if y0 else 13, max(0, x - w):max(0, min(400, x + w))] = (58, 36, 50)
    r = random.Random(9)
    for i in range(18):                                        # braises portées par le vent
        v = vent if not callable(vent) else vent(320); x = (r.random() * 460 + t * (.010 + .02 * r.random()) * (1 + 2 * v)) % 460 - 30; y = 96 + 100 * r.random() + 6 * math.sin(t / 420 + i) - (t * .012 + 40 * r.random()) % 60
        if (t // 90 + i) % 5: C._pt(a, x, y, C.FEU[3 if i % 3 else 4])


if __name__ == '__main__':
    cam = int(sys.argv[2]) if len(sys.argv) > 2 else 120; t = float(sys.argv[3]) if len(sys.argv) > 3 else 1000
    a, c = fond(t, cam, .3); chat(a, 560 - cam, 157, 'dort', t); reflets(a, c); devant(a, t, cam); Image.fromarray(np.uint8(a.clip(0, 255))).resize((1600, 900), 0).save(sys.argv[1])
