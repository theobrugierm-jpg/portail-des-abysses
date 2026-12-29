"""La barque du fort, amarrée à la rive : coque à clins, membrures, bancs, avirons, filet, lanterne. Vue de trois quarts, un peu d'en haut.
barque(x, y, n) rend une toile à poser sur un décor ; (x, y) = milieu du bord le plus proche, n = image de la boucle (elle se balance)."""
import math
import numpy as np
import camp as K
from camp import Toile, rampe, hx, X0, Y0, L, H, SX, SY, P, rect, ligne, point, BOIS, FER, LIN, D
COQUE = rampe('20140f 40261a 663e26 8c5a34 b07a48 d4a468 f0cc90')
CORDE = rampe('5a4024 8c6a3c c09c60 e4c88c')
LONG = 56
def piece(t, f): m = K.piece(t, f); t.op |= m; return m


def barque(x, y, n=0):
    t = Toile(L, H); t.op[:] = False; w = 2 * math.pi * n / 16; y += round(.8 * math.sin(w)); u = np.clip((SX - x) / LONG, -1.2, 1.2); au = np.abs(u)
    pres = y + 2 - 13 * au ** 2.6 - 3 * (u < 0) * au ** 5; loin = pres - 12 * np.clip(1 - u ** 2, 0, 1) ** .62; fond = y + 2 + 17 * np.clip(1 - au ** 2.3, 0, 1) ** .5; dans = au < 1
    C = np.array(COQUE, np.uint8)
    def creux(c):                                             # l'intérieur : bordé du fond dans l'ombre, membrures, plancher
        m = dans & (SY >= loin) & (SY <= pres); v = (SY - loin) / np.maximum(1, pres - loin); c.px[m] = C[1]; c.op |= m; c.px[m & (v < .45)] = C[2]; c.px[m & (v > .62)] = C[3]; c.px[m & (v > .62) & ((SX - x).astype(int) % 7 == 0)] = C[1]
        for a in np.arange(-.78, .8, .2): k = m & (np.abs(SX - x - a * LONG - 3 * v * -np.sign(a) * abs(a)) < 1) & (v < .66); c.px[k] = C[4]
        c.px[m & (np.abs(SY - loin - 2) < .6)] = C[1]
    piece(t, creux)
    piece(t, lambda c: (lambda m: (c.px.__setitem__(m, C[5]), c.op.__ior__(m), c.px.__setitem__(m & (SY > loin + .2), C[3])))(dans & (np.abs(SY - loin) < 1.4)))
    for a, lar in ((-.42, 6), (.06, 6), (.52, 5)):            # les bancs, d'un bord à l'autre
        X = x + a * LONG; i, j = round(X) + X0, 0; h = float(loin[0, i]) + 3; b = float(pres[0, i]) - 1
        def banc(c): c.aplat(P((X - lar / 2 + 1, h), (X + lar / 2 + 1, h), (X + lar / 2 - 1, b), (X - lar / 2 - 1, b)), COQUE[4]); ligne(c, X - lar / 2 + 1, h, X - lar / 2 - 1, b, COQUE[6]); ligne(c, X + lar / 2, h, X + lar / 2 - 2, b, COQUE[2])
        piece(t, banc)
    def filet(c):                                             # un filet en tas, ses flotteurs, et un cordage lové
        m = np.hypot((SX - x - 17) / 9, (SY - y + 7) / 4.4) < 1 + .08 * np.sin(SX * 1.7); c.px[m] = hx('4c6c68'); c.op |= m; c.px[m & ((SX + SY).astype(int) % 3 == 0)] = hx('88aca0'); c.px[m & ((SX - SY).astype(int) % 4 == 0)] = hx('2c4448'); [point(c, x + a, y + b, hx('d07040'), 2) for a, b in ((11, -8), (17, -11), (23, -7))]
    piece(t, filet)
    def lové(c):
        m = np.hypot((SX - x + 11) / 1.6, SY - y + 6) < 5.2; c.px[m] = CORDE[0]; c.op |= m
        for r in (4.4, 2.6, .8): m = np.abs(np.hypot((SX - x + 11) / 1.6, SY - y + 6) - r) < .5; c.px[m] = CORDE[2]; c.px[m & (SY < y - 6)] = CORDE[3]; c.op |= m
    piece(t, lové)
    def coque(c):                                             # quatre virures à clins : arête claire, ombre dessous, joints et clous
        m = dans & (SY > pres) & (SY <= fond); q = (SY - pres) / np.maximum(1, fond - pres) * 4; r = np.floor(q).astype(int); f = q - r; c.op |= m; v = 4.2 - .62 * r + .5 * (u < -.1) - .7 * (u > .55) + .25 * D.bruit(77, 7, .8); c.px[m] = C[np.clip(np.round(v), 1, 5).astype(int)][m]
        c.px[m & (f < .24)] = C[np.clip(np.round(v + 1.1), 2, 6).astype(int)][m & (f < .24)]; c.px[m & (f > .80)] = C[np.clip(np.round(v - 1.6), 0, 3).astype(int)][m & (f > .80)]
        for k, l in enumerate(((-20, 24), (-34, 6, 38), (-10, 26), (4,))):
            for a in l: z = m & (r == k) & (np.abs(SX - x - a) < .6); c.px[z] = C[1]; z = m & (r == k) & (np.abs(np.abs(SX - x - a) - 2) < .6) & (np.abs(f - .5) < .2); c.px[z] = FER[4]
        z = m & (D.bruit(78, 5, 1.2) > .9) & (r > 1); c.px[z] = hx('3c6040'); c.px[m & (SY > fond - 1.6)] = C[0]                                             # algues près de la flottaison
    piece(t, coque)
    def lisse(c): m = dans & (np.abs(SY - pres) < 1.8); c.px[m] = C[5]; c.op |= m; c.px[m & (SY < pres - .4)] = C[6]; c.px[m & (SY > pres + .8)] = C[3]
    piece(t, lisse)
    for s in (-1, 1):                                         # l'étrave et l'étambot, coiffés de fer
        X = x + s * (LONG - 1); h = float(pres[0, round(x + s * LONG * .97) + X0]); piece(t, lambda c: (c.aplat(P((X - 2, h - 6), (X + 2, h - 6), (X + 2 - s, h + 5), (X - 2 - 3 * s, h + 11)), COQUE[4]), ligne(c, X - 2, h - 6, X - 2, h + 5, COQUE[6]), rect(c, X - 2, h - 7, X + 2, h - 5, FER[3]), ligne(c, X - 2, h - 7, X + 2, h - 7, FER[5])))
    for a, dy in ((-6, 0), (10, 2)):                          # deux avirons posés en travers, dames de nage en fer
        def aviron(c): c.trait(P((x - 30 + a, y - 14 + dy), (x + 34 + a, y - 5 + dy)), COQUE[5], 2); c.trait(P((x - 30 + a, y - 14 + dy), (x + 34 + a, y - 5 + dy)), COQUE[6]); c.aplat(P((x + 32 + a, y - 7 + dy), (x + 47 + a, y - 6 + dy), (x + 49 + a, y - 3 + dy), (x + 46 + a, y - 1 + dy), (x + 32 + a, y - 4 + dy)), COQUE[4]); ligne(c, x + 34 + a, y - 6 + dy, x + 46 + a, y - 5 + dy, COQUE[6]); rect(c, x - 33 + a, y - 16 + dy, x - 28 + a, y - 14 + dy, LIN[2])
        piece(t, aviron)
    for a in (-.2, .3): X = x + a * LONG; h = float(pres[0, round(X) + X0]); piece(t, lambda c: (ligne(c, X, h - 5, X, h, FER[4]), ligne(c, X + 3, h - 5, X + 3, h, FER[3]), ligne(c, X, h, X + 3, h, FER[5])))
    X, h = x - 42, y - 12                                     # une petite lanterne éteinte à la proue, et l'anneau d'amarrage
    piece(t, lambda c: (ligne(c, X, h - 14, X, h, COQUE[4], 2), ligne(c, X, h - 14, X + 7, h - 14, COQUE[5]), rect(c, X + 5, h - 12, X + 10, h - 5, hx('5c7884')), ligne(c, X + 6, h - 11, X + 6, h - 6, hx('b4d0cc')), rect(c, X + 4, h - 13, X + 11, h - 12, FER[3]), rect(c, X + 4, h - 5, X + 11, h - 4, FER[3])))
    return t


def amarre(t, x, y, px, py, n):
    """Le piquet sur la rive et la corde qui pend jusqu'à la proue."""
    w = 2 * math.pi * n / 16; y += round(.8 * math.sin(w)); a, b = x - LONG + 1, y - 10; piece(t, lambda c: (rect(c, px - 2, py - 15, px + 2, py, COQUE[3]), ligne(c, px - 2, py - 15, px - 2, py, COQUE[5]), rect(c, px - 3, py - 16, px + 3, py - 14, COQUE[5]), [ligne(c, px - 3, py - v, px + 3, py - v - 1, CORDE[3 - v % 2]) for v in (9, 8, 7)]))
    for i in range(41): k = i / 40; X = px + (a - px) * k; Y = py - 8 + (b - py + 8) * k + (9 + 1.2 * math.sin(w)) * 4 * k * (1 - k); point(t, X, Y, CORDE[3 if i % 3 else 1]); point(t, X, Y + 1, CORDE[0]); [t.op.__setitem__((round(Y) + j + Y0, round(X) + X0), True) for j in (0, 1)]
