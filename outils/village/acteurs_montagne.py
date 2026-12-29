# Gros plans de Roc-aux-Cerfs (place, bergerie, belvédère) : grands chalets vus de face, bêtes, objets de montagne, Lisa.
# Même échelle que etals_ardance.py (habitants de 42 px). S'utilise avec la classe GrosPlan de gros_plan.py.
from mobilier_montagne import *
from gros_plan import *
OMBRE = (44, 32, 78); AUTOMNE = dict(ambiance=(264, 246, 226), soleil=46, ombre=46, halo=88)


def lisa_p(vue='f', **k):
    """Lisa à l'échelle des habitants : longs cheveux châtains lâchés, mantelet vert, arc dans le dos."""
    t = personne('41664c', '7a4a34', 4, vue, chale='2f5a3c', **{'dec': .37, **k}); C = deg('7a4a34'); d = -1 if vue == 'q' else 1
    if vue == 'd': t.peindre(t.boite(-6, -34, 6, -15) & (np.abs(t.X) < 6.5 - (t.Y + 34) * .08), tons(C, np.clip(.56 + np.sin(t.X * 1.2) * .16, 0, .99)))
    else: [t.rect(x, -29, x + 2, -16, C[3]) for x in ((-7, 5) if vue == 'f' else (-6 * d - 1,))]
    if vue == 'd': [t.rect(2 + (y > -24), y, 3 + (y > -24), y, hexa('c4bfb9')) for y in range(-32, -15)]                       # sa mèche grise
    else: x = -7 if vue == 'f' else -6 * d - 1; t.rect(x, -29, x + (vue != 'f'), -17, hexa('c4bfb9'))
    for y in range(-34, -5): x = round(9 * (1 - ((y + 20) / 15) ** 2) * .6) + 7; t.rect(-x * d, y, -x * d + 1, y, R['neuf'][4])
    return t.contour()


def grand_chalet(w=220, bas=62, etage=48, pente=62, prof=26, toit='lauze', g=0, porte_=0, enseigne_=None, fleurs_=True, buches_=60, cerf=False, base='pierre', garnir=None, ecart=0):
    """Façade de chalet à l'échelle des habitants : pierre en bas, balcon, étage de madriers, grand avant-toit."""
    H_ = bas + etage; t = Toile(w + 110, H_ + pente + prof + 60, None, H_ + pente + prof + 40); a, b = -w // 2, w // 2; deb = 24
    if base == 'pierre': mur_pierre_int(t, t.boite(a, -bas, b, 0), g)
    else: t.peindre(t.boite(a, -bas, b, 0), tons('crepi', .76 + (alea(t.X // 6, t.Y // 4, g) - .5) * .08)); mur_pierre_int(t, t.boite(a, -18, b, 0), g)
    def madriers(m, g): l = np.floor_divide(t.Y, 8); v = np.mod(t.Y, 8); c = np.floor_divide(t.X + (alea(l, 4, g) * 70).astype(int), 74); t.peindre(m, tons('madrier', np.clip(.60 + (alea(l, c, g) - .5) * .16 + (v < 2) * .10 - (v == 7) * .34 - (alea(t.X // 9, t.Y, g + 1) > .84) * .09, 0, .99)))
    madriers(t.boite(a - 3, -H_, b + 3, -bas), g); demi = w / 2 + deb; yf = -H_ - pente * (1 - np.abs(t.X) / demi)
    m = (t.Y <= yf + 1) & (t.Y >= yf - prof) & (np.abs(t.X) <= demi); u = yf - t.Y + 400
    for q, lu in ((t.X <= 0, .13), (t.X > 0, -.13)): couvrir(t, m & q, toit, u, np.abs(t.X) * 1.1, lu, g, .08)
    bois_tex(t, (t.Y <= -H_) & (t.Y > yf) & (np.abs(t.X) <= w / 2), 'madrier', g + 3, 9, True, .54); t.ombrer((t.Y > yf) & (t.Y < yf + 17) & (np.abs(t.X) <= w / 2 + 3), .42, OMBRE)
    r = (t.Y <= yf + 5) & (t.Y > yf - 3) & (np.abs(t.X) <= demi); t.peindre(r & (t.X <= 0), R['madrier'][4]); t.peindre(r & (t.X > 0), R['madrier'][3]); t.peindre(r & (t.Y > yf + 3), R['madrier'][1]); t.peindre(r & (t.Y < yf - 1), R['madrier'][5])
    bois_tex(t, t.boite(a - 3, -H_ - 1, b + 3, -H_ + 5), 'bois', g, 7, False, .6); t.rect(a - 3, -H_ + 6, b + 3, -H_ + 6, R['madrier'][0])
    for d in (-1, 1): t.ligne(d * (w // 2), -H_ + 24, d * (w // 2 + deb - 9), -H_ + 1, R['madrier'][4 if d < 0 else 2], 5)
    def vitre(x, y, l=18, h=20, volet='vert', lum=True):
        t.rect(x - 2, y - 2, x + l + 1, y + h + 1, R['poutre'][1]); t.rect(x - 3, y - 4, x + l + 2, y - 3, R['bois'][4]); m = t.boite(x, y, x + l - 1, y + h - 1); t.peindre(m, tons(np.array(LUEUR, np.uint8), np.clip(.98 - np.hypot((t.X - x - l / 2) / l, (t.Y - y - h * .6) / h) * 1.0, 0, .99)) if lum else tons(rampe('2c4058 3f5f7c 6a93a8 e8c8a4'), np.clip(.9 - np.mod(t.X - x + t.Y - y, 17) / 17 * .8, 0, .99)))
        for q in (0, l - 5): t.peindre(m & (t.X >= x + q) & (t.X < x + q + 5) & (t.Y < y + h * .7), R['rougeet'][3] if volet != 'bleu' else R['drapbleu'][3])
        t.rect(x + l // 2 - 1, y, x + l // 2, y + h - 1, R['poutre'][2]); t.rect(x, y + h // 2, x + l - 1, y + h // 2, R['poutre'][2]); lum and t.lueurs.append((x + l / 2, y + h / 2, 1.0))
        for s_ in (x - 14, x + l + 3): V = VOLETS[volet]; t.rect(s_, y - 1, s_ + 10, y + h, V[1]); t.rect(s_, y - 1, s_, y + h, V[2]); t.rect(s_ + 10, y, s_ + 10, y + h, V[0]); [t.rect(s_ + 1, yy, s_ + 9, yy, V[0]) for yy in (y + 5, y + h - 6)]; [t.peindre(np.abs(t.X - s_ - 5 - d * 2) + np.abs(t.Y - y - h // 2) < 2.6, V[0]) for d in (-1, 1)]
    n = max(2, w // 62); V = ('vert', 'rouge', 'bleu', 'jaune')[g % 4]
    for i in range(n): vitre(round(a + (i + .5) * w / n) - 9, -H_ + 12, 18, 18, V, alea(i, g) > .35)
    vitre(-8, -H_ - pente // 2 - 4, 15, 15, V, True)
    if cerf: bois_cerf_mur(t, 0, -H_ - pente * .5 - 8, 1.1)
    # balcon
    y = -bas; x0, x1 = a - 14, b + 14; t.rect(x0, y - 1, x1, y + 3, R['bois'][4]); t.rect(x0, y - 1, x1, y - 1, R['bois'][5]); t.rect(x0, y + 4, x1, y + 5, R['madrier'][0]); t.ombrer(t.boite(a, y + 6, b, y + 15), .42, OMBRE)
    if buches_:
        s_ = a + 2 if g % 2 else b - buches_; q = t.boite(s_, y - 34, s_ + buches_ - 3, y - 3); uu, vv = np.mod(t.X - s_, 7), np.mod(t.Y - y, 7); rr = np.hypot(uu - 3, vv - 3); t.peindre(q, R['madrier'][0]); t.peindre(q & (rr < 3.6), tons('neuf', np.clip(.68 - rr * .07 + (alea((t.X - s_) // 7, (t.Y - y) // 7, g) - .5) * .3, 0, .99))); t.peindre(q & (rr < 1), R['neuf'][1])
    q = t.boite(x0, y - 19, x1, y - 2); c = np.mod(t.X - x0, 9); t.peindre(q & (c < 8), tons('madrier', np.clip(.66 - (c == 7) * .3 + (c == 0) * .15, 0, .99))); t.peindre(q & (np.abs(c - 3.5) + np.abs(t.Y - y + 11) < 3), R['madrier'][0]); t.rect(x0 - 1, y - 22, x1 + 1, y - 20, R['bois'][4]); t.rect(x0 - 1, y - 22, x1 + 1, y - 22, R['bois'][5]); t.rect(x0 - 1, y - 19, x1 + 1, y - 19, R['madrier'][0])
    if fleurs_:
        for x in range(x0 + 4, x1 - 3):
            if (x - x0) % 46 < 36:
                h_ = int(3 + alea(x, g) * 7); t.rect(x, y - 21 - h_, x, y - 21, R['epicea'][2 + int(alea(x, 4) * 3)])
                if x % 3 == 0: k = (FLEURS[0], FLEURS[1], FLEURS[3])[int(alea(x // 46, g) * 3)]; t.rect(x - 1, y - 22 - h_, x + 1, y - 21 - h_, k)
                if alea(x, 6, g) > .7: t.rect(x, y - 20, x, y - 20 + int(alea(x, 7) * 8), R['epicea'][3])
    # rez-de-chaussée
    p = porte_; t.rect(p - 17, -50, p + 16, 0, R['granit'][4]); t.rect(p - 17, -50, p + 16, -49, R['granit'][5]); bois_tex(t, t.boite(p - 13, -46, p + 12, 0), 'bois', g + 5, 6, True, .5); [t.rect(p - 13, yy, p + 8, yy + 1, R['fer'][2]) for yy in (-38, -10)]; t.rect(p + 7, -24, p + 9, -21, R['laiton'][4]); t.rect(p - 13, -46, p + 12, -45, R['madrier'][0]); t.rect(p - 20, 0, p + 19, 3, R['granit'][5]); t.rect(p - 20, 4, p + 19, 5, R['granit'][1])
    x = a + 22
    while x < b - 30:
        if x + 32 < p - max(ecart, 18) or x - 16 > p + max(ecart, 62 if enseigne_ else 18): vitre(x, -43, 18, 20, V, True); x += 58
        else: x += 4
    if enseigne_: e = Toile(60, 60, None, 30); enseigne_m(e, 0, 0, enseigne_); z = Image.fromarray(e.a).resize((120, 120), 0); e2 = Toile(120, 120, 60, 60); e2.a = np.array(z); t.coller(e2, p + 40, -50)
    if garnir: garnir(t, a, b)
    return t.contour(hexa('241620'))


def mouton_g(broute=0, c='f0e6d4', vers=1, agneau=False):
    t = Toile(56, 46, 27, 38); k = .62 if agneau else 1; T = rampe('8c7a80 b4a4a0 d6c8b8 ece0cc faf2e2')
    for x in (-10, -6, 5, 9): t.rect(round(x * k), round(-9 * k), round(x * k) + 2, 0, hexa('4a3638'))
    m = ell(t, 0, -16 * k, 16 * k, 10 * k); m |= ell(t, -7 * k, -20 * k, 9 * k, 6 * k) | ell(t, 6 * k, -21 * k, 9 * k, 6 * k); t.peindre(m, tons(T, np.clip(.62 - (t.Y + 16 * k) * .035 / k - t.X * .008 + (alea(t.X // 3, t.Y // 3, 3) - .5) * .30, 0, .99)))
    b = broute * k; hx, hy = 17 * k, -20 * k + b; t.peindre(ell(t, hx, hy, 6 * k, 5 * k), hexa('5a4444')); t.peindre(ell(t, hx + 3 * k, hy + 2 * k, 4 * k, 3 * k), hexa('6e5654')); t.peindre(ell(t, hx - 3 * k, hy - 4 * k, 5 * k, 3 * k), T[4]); t.ligne(hx - 5 * k, hy, hx - 8 * k, hy + 3 * k, hexa('5a4444'), 2); t.pt(round(hx + 2 * k), round(hy - 1), hexa('faf2e2'))
    if not agneau: t.rect(round(hx - 5), round(hy + 6), round(hx - 2), round(hy + 9), R['laiton'][4])
    t.contour(); return miroir(t) if vers < 0 else t


def chevre_g(c='e8dcc8', broute=0, vers=1, bouquetin=False):
    t = Toile(64, 66, 30, 56); q = deg(c)
    for x in (-11, -7, 6, 10): t.rect(x, -14, x + 2, -1, q[2 if x in (-7, 6) else 3]); t.rect(x, -1, x + 2, 0, ENCRE)
    m = ell(t, 0, -19, 15, 7.5); t.peindre(m, tons(q, np.clip(.62 - (t.Y + 19) * .05 + (alea(t.X // 2, t.Y // 3, 3) - .5) * .12, 0, .99))); y = -32 + broute; t.peindre(t.poly([(7, -24), (14, -18), (20, y + 4), (13, y)]), q[3]); t.peindre(ell(t, 19, y, 6, 4.4), q[4]); t.peindre(ell(t, 23, y + 2, 4, 2.6), q[3]); t.pt(20, y - 1, ENCRE); t.rect(20, y + 5, 21, y + 9, q[2]); t.ligne(13, y, 9, y + 2, q[2], 2); t.ligne(-14, -23, -18, -27, q[3], 2)
    if bouquetin:
        for d in (0, 3):
            P = [(15 + d, y - 4), (12 + d, y - 12), (5 + d, y - 17), (-3 + d, y - 16)]; [t.ligne(*u, *v, R['brune'][3 + (d > 0)], 3) for u, v in zip(P, P[1:])]; [t.ligne(u[0], u[1] - 1, u[0] + 1, u[1] + 1, R['brune'][1]) for u in P[1:]]
    else: t.ligne(16, y - 3, 11, y - 10, R['granit'][2], 2); t.ligne(18, y - 3, 14, y - 11, R['granit'][4], 1)
    t.contour(); return miroir(t) if vers < 0 else t


def patou():
    """Le grand chien blanc qui dort avec le troupeau."""
    t = Toile(70, 50, 32, 42); C = rampe('a08c84 c4b2a4 e2d4c2 f2e8d8 fffaf0')
    for x in (-15, -10, 8, 13): t.rect(x, -11, x + 4, 0, C[2 if x in (-10, 8) else 3])
    t.peindre(ell(t, 0, -18, 19, 9), tons(C, np.clip(.72 - (t.Y + 18) * .04 + (alea(t.X // 2, t.Y // 3, 3) - .5) * .18, 0, .99))); t.peindre(ell(t, 18, -27, 8, 7), C[4]); t.peindre(ell(t, 25, -25, 5, 3.6), C[3]); t.rect(28, -27, 30, -25, ENCRE); t.rect(20, -29, 21, -28, ENCRE); t.peindre(ell(t, 13, -26, 3, 6), C[2]); t.ligne(-17, -21, -24 + round(3 * vite(1)), -30 + round(abs(2 * vite(1))), C[3], 5); t.rect(11, -20, 18, -18, R['bois'][2]); t.rect(16, -18, 18, -15, R['laiton'][4]); return t.contour()


def grand_bassin(w=130):
    """Le bachal : deux auges de granit, une fontaine de bois sculptée d'un cerf, l'eau de la cascade."""
    t = Toile(w + 40, 120, None, 98); a, b = -w // 2, w // 2
    mur_pierre_int(t, t.boite(a, -20, b, 0), 6, .06); t.rect(a - 2, -36, b + 2, -20, R['granit'][4]); t.rect(a - 2, -36, b + 2, -35, R['granit'][5]); t.rect(a - 2, -20, b + 2, -19, R['granit'][1]); m = t.boite(a + 4, -33, b - 4, -23) & ~t.boite(-4, -33, 3, -23); v = alea(glisse(t.X + t.Y * 2, 6, 6), t.Y // 2, 3); t.peindre(m, tons('eau', np.clip(.42 + v * .4, 0, .99))); t.rect(a + 4, -33, b - 4, -32, R['eau'][0])
    bois_tex(t, t.boite(-8, -74, 7, -30), 'bois', 3, 5, True, .55); t.rect(-11, -78, 10, -73, R['bois'][4]); t.rect(-11, -78, 10, -78, R['bois'][5]); bois_cerf_mur(t, 0, -78, .85)
    for d in (-1, 1): t.rect(min(d * 8, d * 24), -56, max(d * 8, d * 24), -52, R['bois'][3]); t.rect(min(d * 8, d * 24), -56, max(d * 8, d * 24), -56, R['bois'][5]); q = t.boite(min(d * 23, d * 26), -53, max(d * 23, d * 26), -27); ecume(t, q, t.X, t.Y, 3, .6); t.peindre(ell(t, d * 25, -27, 8, 2.6), R['cascade'][5])
    return t.contour()


def panneau_m(l=0):
    """Panneau du village : un petit toit de lauzes, des avis de chasse et de foire."""
    t = Toile(90, 86, None, 72); [bois_tex(t, t.boite(x, -48, x + 4, 0), 'bois', x, 4, True, .5) for x in (-26, 22)]; bois_tex(t, t.boite(-28, -46, 28, -16), 'madrier', 3, 6, False, .56); toit_long(t, -28, 28, -46, 13, 'lauze', 5, None, 0, 2, 0, 5)
    for x, y, w, h, c in ((-24, -42, 13, 17, 'f6ecd0'), (-7, -42, 11, 12, 'f0dcae'), (9, -42, 14, 20, 'f8f0dc'), (-7, -27, 10, 9, 'f6ecd0')): t.rect(x, y, x + w, y + h, hexa(c)); [t.rect(x + 2, yy, x + w - 2 - (yy % 4), yy, R['bois'][3]) for yy in range(y + 4, y + h - 1, 2)]; t.pt(x + w // 2, y + 1, R['rougeet'][3])
    return t.contour()


def brasero_chataignes():
    t = Toile(60, 60, None, 48); [t.ligne(x, 0, x * .6, -16, R['fer'][3], 2) for x in (-14, 14)]; t.peindre((np.abs(t.X) <= 14 - (t.Y + 16) * .4) & (t.Y >= -24) & (t.Y <= -12), tons('fer', np.clip(.5 - t.X * .02, 0, .99))); t.peindre(ell(t, 0, -24, 15, 5), R['feu'][2]); t.peindre(ell(t, 0, -26, 14, 4.4), R['fer'][1])
    for i in range(16): x, y = -10 + (i * 7) % 21, -28 + (i * 3) % 5; t.peindre(ell(t, x, y, 2.2, 1.8), R['madrier'][3 + i % 2]); t.pt(x, y - 1, R['madrier'][5])
    t.ligne(13, -26, 25, -31, R['fer'][4], 2); t.lueurs.append((0, -20, 1.8 + .12 * round(1.4 * vite(1)))); t.fumees.append((0, -32, 3)); [t.pt(-9 + i * 6, -24 + (i + IMAGE // 2) % 3, R['feu'][4 + (i + IMAGE // 3) % 2]) for i in range(4)]; return t.contour()


def charrette_foin(w=84):
    t = Toile(w + 50, 90, None, 76); a, b = -w // 2, w // 2; m = ell(t, 0, -40, w / 2 + 4, 27) & (t.Y < -24); t.peindre(m, tons('or', np.clip(.56 - t.X / w * .3 + (alea(t.X // 2, t.Y // 4, 2) - .5) * .4 - (t.Y + 40) * .006, 0, .99))); bois_tex(t, t.boite(a, -28, b, -14), 'bois', 3, 5, False, .5); t.rect(a, -29, b, -28, R['bois'][5]); t.ligne(b, -20, b + 20, -8, R['bois'][3], 4)
    for cx in (a + 18, b - 18): d = np.hypot(t.X - cx, t.Y + 11); an = np.arctan2(t.Y + 11, t.X - cx); t.peindre((d < 12) & (d > 8.6), R['bois'][2]); t.peindre((d <= 8.6) & (np.abs(np.mod(an, np.pi / 3) - np.pi / 6) * d < 1.6), R['bois'][4]); t.peindre(d < 3, R['fer'][4])
    t.ligne(8, -58, 26, -84, R['neuf'][3], 2); return t.contour()


def cloture_g(n, dx=26, dy=0):
    """n travées de barrière de bois, vers la droite (dx) ou en biais (dy)."""
    L = n * dx; t = Toile(abs(L) + 20, abs(n * dy) + 50, 8, 40 + (abs(n * dy) if dy < 0 else 0))
    for h in (-22, -12): t.ligne(0, h, L, h + n * dy, R['madrier'][4], 4); t.ligne(0, h - 1, L, h - 1 + n * dy, R['madrier'][5])
    for i in range(n + 1): x, y = i * dx, i * dy; t.rect(x - 2, y - 29, x + 2, y, R['madrier'][3]); t.rect(x - 2, y - 29, x - 2, y, R['madrier'][5]); t.rect(x - 2, y - 30, x + 2, y - 30, R['madrier'][4])
    return t.contour()


def tablee_m(g=0, cl=(('6a7a4a', '5a392e', 0), ('d8a050', '2e1c26', 2))):
    """Table de terrasse et deux voyageurs."""
    t = Toile(90, 70, None, 58); [t.coller(personne(r, c, p, 'pq'[i], bras='avant', dec=g / 5 + i / 2, jupe=i == g % 2), (-20, 20)[i], -1) for i, (r, c, p) in enumerate(cl)]
    t.rect(-1, -14, 1, 0, R['bois'][2]); t.rect(-6, -1, 6, 0, R['bois'][2]); m = ell(t, 0, -16, 15, 5); t.peindre(m, tons('neuf', np.clip(.64 - t.X / 40, 0, .99))); t.peindre(m & (t.Y > -14), R['neuf'][1]); cruche(t, 1, -16, 'terracotta', 10); [(t.rect(x, -19, x + 3, -15, R['cuivre'][3]), t.rect(x, -19, x + 3, -19, R['cuivre'][5])) for x in (-10, 7)]; return t.contour()


def lointain(S, t, y=0):
    """Pose une toile de paysage (origine en haut à gauche) dans le sol d'un gros plan."""
    h = min(t.h, H - y); m = t.a[:h, :W, 3] > 0; v = S.sol[y:y + h]; v[m] = t.a[:h, :W, :3][m]


def ciel(S, haut, bas='86aac4', horizon='fbdcae', nuages=5):
    """Ciel de fin d'après-midi, tramé, avec quelques nuages plats et dorés."""
    q = np.floor(np.clip(PY / haut, 0, 1) * 12 + BAYER) / 12; S.sol[:] = (np.array(hexa(bas)) * (1 - q[..., None]) + np.array(hexa(horizon)) * q[..., None]).astype(np.uint8)
    for i in range(nuages):
        cx, cy, l = alea(i, 1, 9) * W, 8 + alea(i, 2, 9) * haut * .55, 50 + alea(i, 3, 9) * 70; m = np.zeros((H, W), bool)
        for k in range(6): m |= np.hypot((PX - cx - (alea(i, k, 4) - .5) * l * 1.5) / (l * .3), (PY - cy + alea(i, k, 5) * 7) / 6) < 1
        m &= PY < cy + 3; S.peindre(m, hexa('fff0d4')); S.peindre(m & (PY > cy - 1), hexa('ecc4a4'))


def aigle(dec=0.0):
    """Il plane, et donne deux coups d'aile par boucle."""
    t = Toile(60, 44, None, 26); C = R['madrier']; k = (L + dec) % 1; b = round(6 * math.sin(k * 25.13)) if k < .5 else 0
    for d in (-1, 1): t.peindre(t.poly([(0, -2), (d * 11, -9 + b // 2), (d * 25, -7 + b), (d * 21, -3 + b), (d * 11, -1 + b // 2), (0, 4)]), C[3 if d < 0 else 2]); [t.ligne(d * (20 + i * 2), -5 + b, d * (22 + i * 2), -1 + b, C[1]) for i in range(3)]
    t.peindre(ell(t, 0, 0, 4, 6), C[3]); t.rect(-2, -7, 1, -4, R['lin'][5]); t.rect(-1, -9, 0, -8, R['laiton'][4]); t.rect(-3, 6, 2, 8, C[4]); return t.contour()


def table_orientation():
    """Une dalle ronde gravée des directions, posée sur un fût de granit."""
    t = Toile(70, 60, None, 48); mur_pierre_int(t, (t.Y <= 0) & (t.Y >= -20) & (np.abs(t.X) < 13), 3); m = ell(t, 0, -22, 27, 11); t.peindre(m, R['granit'][2]); m = ell(t, 0, -25, 27, 11); t.peindre(m, tons('granit', np.clip(.82 - t.X * .006 + (alea(t.X // 3, t.Y // 2, 4) - .5) * .08, 0, .99))); d = np.hypot(t.X / 27, (t.Y + 25) / 11); t.peindre(m & (np.abs(d - .82) < .05), R['granit'][2])
    for a in range(8): x, y = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4); t.ligne(x * 5, -25 + y * 2, x * 19, -25 + y * 7.8, R['granit'][1] if a % 2 else R['rougeet'][3])
    t.peindre(ell(t, 0, -25, 3, 1.6), R['laiton'][4]); return t.contour()


def cloche_guet():
    """Cloche d'alarme sous son auvent, et la corne de guet pendue au poteau."""
    t = Toile(70, 100, None, 88); [bois_tex(t, t.boite(x, -62, x + 4, 0), 'madrier', x, 5, True, .55) for x in (-20, 16)]; t.rect(-22, -60, 22, -56, R['bois'][4]); t.rect(-22, -56, 22, -55, R['madrier'][0])
    for d, lu in ((-1, .14), (1, -.14)): couvrir(t, t.poly([(0, -80), (d * 29, -58), (d * 24, -58), (0, -72)]), 'lauze', t.X + 60, t.Y + 90, lu, 3)
    y = t.Y + 54; m = (t.Y >= -54) & (t.Y <= -32) & (np.abs(t.X) <= 5 + y * .12 + np.clip(y - 15, 0, 9) * .7); t.peindre(m, tons('laiton', np.clip(.68 - t.X * .045, 0, .99))); t.peindre(m & ((t.Y == -36) | (t.Y == -48)), R['laiton'][1]); t.rect(-2, -31, 1, -28, R['fer'][2]); t.ligne(0, -28, 4, -8, R['neuf'][3])
    P = [(20, -40), (28, -38), (31, -31), (28, -25)]; [t.ligne(*u, *v, R['lin'][4], 5 - i) for i, (u, v) in enumerate(zip(P, P[1:]))]; t.rect(18, -43, 21, -37, R['laiton'][4]); return t.contour()


def feu_alarme():
    """Bûcher d'alerte, prêt mais éteint : un panier de fer rempli de fagots."""
    t = Toile(60, 80, None, 68); [t.ligne(x, 0, x * .4, -26, R['fer'][3], 3) for x in (-15, 0, 15)]; [t.ligne(-12 + i * 3, -36, -16 + i * 4, -56 + (i * 5) % 9, R['neuf' if i % 2 else 'madrier'][3], 3) for i in range(9)]; m = (t.Y >= -44) & (t.Y <= -26) & (np.abs(t.X) <= 10 - (t.Y + 26) * .4); t.peindre(m & ((np.mod(t.X, 6) < 2) | (t.Y < -41) | (t.Y > -29)), R['fer'][4]); t.peindre(m & (t.Y == -44), R['fer'][5]); return t.contour()


def grande_tour():
    """Pied et chambre de la tour de guet, à l'échelle des habitants."""
    t = Toile(150, 260, None, 236); mur_pierre_int(t, (t.Y <= 0) & (t.Y >= -128) & (np.abs(t.X) <= 40 - t.Y * -.05), 5); t.ombrer((t.a[..., 3] > 0) & (t.X > 16), .26, OMBRE); t.ombrer(t.boite(-36, -128, 36, -118), .4, OMBRE)
    t.rect(-17, -50, 16, 0, R['granit'][5]); bois_tex(t, t.boite(-13, -46, 12, 0), 'bois', 5, 6, True, .5); [t.rect(-13, y, 8, y + 1, R['fer'][2]) for y in (-38, -10)]; t.rect(7, -24, 9, -21, R['laiton'][4])
    for x, y in ((-24, -74), (20, -96)): t.rect(x - 3, y, x + 3, y + 20, R['granit'][5]); t.rect(x - 1, y + 2, x + 1, y + 18, ENCRE)
    bois_tex(t, t.boite(-50, -176, 50, -128), 'madrier', 3, 7, False, .56); t.rect(-52, -130, 52, -126, R['bois'][4]); m = t.boite(-42, -170, 42, -152); t.peindre(m, tons(np.array(LUEUR, np.uint8), np.clip(.8 - np.hypot(t.X / 42, (t.Y + 158) / 16) * .7, 0, .99))); t.lueurs.append((0, -160, 1.8 + .10 * round(1.4 * vite(1)))); [t.rect(x, -171, x + 3, -130, R['madrier'][4]) for x in (-50, -22, 19, 47)]; t.rect(-44, -152, 44, -149, R['bois'][5])
    for d in (-1, 1): t.ligne(d * 37, -106, d * 48, -128, R['madrier'][3], 5)
    for d, lu in ((-1, .16), (1, -.14)): couvrir(t, t.poly([(0, -226), (d * 62, -174), (0, -168)]), 'lauze', t.X * 1. + 80, t.Y + 240, lu, 3)
    banniere_mur(t, -14, -118, 28, 56); return flotter(t.contour(hexa('241620')), -17, -115, 17, -58, 2.4)


def presentoir_cloches():
    """Les cloches du troupeau, rangées par taille avec leurs colliers de cuir brodé."""
    t = Toile(96, 60, None, 50); [t.rect(x, -40, x + 3, 0, R['madrier'][3]) for x in (-40, 37)]; t.rect(-43, -42, 43, -38, R['bois'][4]); t.rect(-43, -42, 43, -42, R['bois'][5])
    for i, x in enumerate((-29, -11, 9, 28)):
        r = 9 - i; t.peindre(ell(t, x, -30, r, 8) & ~ell(t, x, -29, r - 3, 5), (R['rougeet'][3], R['drapbleu'][3], R['drapvert'][3], R['rougeet'][3])[i]); y = t.Y + 24; m = (y >= 0) & (y <= r + 4) & (np.abs(t.X - x) <= r * .5 + y * .28); t.peindre(m, tons('laiton', np.clip(.72 - (t.X - x) * .06, 0, .99))); t.rect(x - 1, -24 + r + 5, x, -24 + r + 6, R['fer'][2])
    return t.contour()


def pierre_levee(h=16):
    t = Toile(14, h + 6, None, h + 2); m = (t.Y <= 0) & (t.Y >= -h) & (np.abs(t.X) <= 4 + t.Y * .1); t.peindre(m, tons('granit', np.clip(.6 - t.X * .09, 0, .99))); return t.contour()


def voler(x, y, rx=16, ry=5, dec=0.0): return round(x + rx * math.cos(2 * math.pi * (L + dec))), round(y + ry * math.sin(2 * math.pi * (L + dec)))
def bond(dec=0.0, h=4): return round(h * abs(vite(1, dec)))      # petits sauts des enfants qui jouent
