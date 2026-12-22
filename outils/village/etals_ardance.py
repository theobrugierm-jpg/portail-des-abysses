# Marché d'Ardance vu de près : habitants (~42 px de haut), étals garnis, bêtes et petit mobilier de rue.
# Même échelle que mobilier.py. Chaque fonction renvoie une Toile dont l'origine est le pied de l'objet (milieu, face avant).
# L'animation vient de batiments_ardance.py : P (phase 0..1), onde() et graine() sont périodiques, la boucle n'a pas de coupure.
from functools import lru_cache
from mobilier import *
from batiments_ardance import *

SOMBRE, CLAIR = np.array(hexa('3a1830')), np.array(hexa('fff2cc'))


@lru_cache(None)
def deg(c):
    """Rampe de 6 tons (ombre violette -> lumière crème) à partir d'une couleur."""
    b = np.array(hexa(c)); return np.array([b * (1 - k) + SOMBRE * k for k in (.62, .40, .18)] + [b] + [b * (1 - k) + CLAIR * k for k in (.28, .62)]).astype(np.uint8)


def boule(t, x, y, r, c, eclat=True):
    """Petit volume rond (fruit, pain, olive…), (x, y) = centre."""
    q = deg(c) if isinstance(c, str) else c
    for j in range(-int(r) - 1, int(r) + 2):
        for i in range(-int(r) - 1, int(r) + 2):
            d = math.hypot(i, j) / (r + .35)
            if d <= 1: t.pt(x + i, y + j, q[int(np.clip(3.6 - i / r * 1.1 - j / r * 1.2 - (d > .82) * 1.3, 0, 4))])
    if eclat and r >= 2: t.pt(x - r // 2, y - r // 2, q[5])


def drap(t, m, c, u, amp=.16, base=.6, k=.55):
    """Étoffe à plis doux ; u = coordonnée le long des plis."""
    t.peindre(m, tons(deg(c) if isinstance(c, str) else c, np.clip(base + np.sin(u * k) * amp + np.sin(u * k * 2.3 + 1) * amp * .4, 0, .99)))


# ---------------- habitants ----------------
PEAUX = ('e8b48c', 'd99c74', 'c4845c', '9c6244', 'f0c8a0')


def personne(robe='a8442c', cheveux='432a26', peau=1, vue='f', jupe=False, tablier=None, coiffe=None, tissu='f0e0c0', bras='bas', objet=None, dec=0.0, enfant=False, barbe=False, chale=None, pas=0, nattes=False):
    """vue : f (face), d (dos), p (profil droit), q (profil gauche). bras : bas, leve (salue), avant (tient), hanche, rien (dessiné à part)."""
    if vue == 'q':                                         # profil gauche = miroir du profil droit
        t = personne(robe, cheveux, peau, 'p', jupe, tablier, coiffe, tissu, bras, objet, dec, enfant, barbe, chale, pas, nattes); t.a = t.a[:, ::-1].copy(); return t
    t = Toile(57, 70, 28, 60); C, Q, K = deg(robe), deg(cheveux), deg(PEAUX[peau % 5]); B = R['bois']
    j, h = (5, 9) if enfant else (9, 13); s = 1 if float(onde(1, dec)) > 0 else 0          # jambes, buste, souffle
    prof = vue == 'p'; l = 4 if prof else 6; l -= enfant; ep = -j - h - s; m = lambda a, b, c, d: t.boite(a, b, c, d)
    # jambes ou jupe
    if jupe:
        k = np.clip((t.Y + j + 3) / (j + 2), 0, 1); q = (np.abs(t.X) <= l - .5 + k * 3.4) & (t.Y >= -j - 3) & (t.Y <= -2); drap(t, q, robe, t.X, .14, .50, 1.1); t.peindre(q & (t.Y == -3), C[4] if tablier else C[1])
        for x in (-3, 2): t.rect(x, -1, x + 2, 0, B[1])
    else:
        o = pas if prof else 0
        for x, dx in ((-l + 1, -o), (1, o)): t.rect(x + dx, -j, x + dx + 3 - enfant, -2, B[2] if x < 0 else B[1]); t.rect(x + dx - (not prof), -2, x + dx + 3 + prof - enfant, 0, B[0])
    # buste
    q = m(-l, ep, l, -j) & ~((np.abs(t.X) == l) & (t.Y == ep)); t.peindre(q, tons(C, np.clip(.60 - t.X / l * .2 - (t.Y - ep) / h * .12, 0, .99))); t.rect(-l, -j - 1, l, -j - 1, B[1]); t.pt(0, -j - 1, R['or'][4])
    if vue == 'f': t.rect(-1, ep, 1, ep + 1, K[2]); t.pt(0, ep + 2, K[2])
    if tablier and vue != 'd': q = m(-l + 2, ep + 3, l - 2 + prof, -3); t.peindre(q, tons(deg(tablier), .66 - t.X / l * .14)); t.rect(-l + 2, -j, l - 2, -j, deg(tablier)[2])
    if tablier and vue == 'd': t.rect(-l, -j, l, -j, deg(tablier)[4]); t.rect(-1, -j, 0, -j + 3, deg(tablier)[3])
    # bras
    def bras_(x, sg, pose):
        w = 2 - enfant
        if pose == 'leve':
            o = int(round(2 * float(onde(2, dec)))); t.ligne(x, ep + 2, x + sg * 4, ep - 3, C[3], 3); t.ligne(x + sg * 4, ep - 3, x + sg * 5 + o, ep - 9, C[4], 3); t.rect(x + sg * 5 + o - 1, ep - 12, x + sg * 5 + o + 1, ep - 10, K[4])
        elif pose == 'avant': t.rect(min(x, x + sg * w), ep + 1, max(x, x + sg * w), ep + 7, C[3 if sg < 0 else 1]); t.rect(min(x, 0), ep + 7, max(x, 0), ep + 9, C[3 if sg < 0 else 2]); t.rect(-1 if sg < 0 else 1, ep + 7, 0 if sg < 0 else 2, ep + 9, K[4])
        elif pose == 'hanche': t.ligne(x, ep + 2, x + sg * 4, ep + 6, C[3 if sg < 0 else 1], 3); t.ligne(x + sg * 4, ep + 6, x, ep + 9, C[2], 3)
        else: t.rect(min(x, x + sg * w), ep + 1, max(x, x + sg * w), ep + h - 4, C[4 if sg < 0 else 1]); t.rect(min(x, x + sg * w), ep + h - 3, max(x, x + sg * w), ep + h - 1, K[3 if sg < 0 else 2])
    if prof:
        if bras == 'avant': t.rect(-1, ep + 2, 2, ep + 7, C[2]); t.rect(1, ep + 6, 8, ep + 8, C[3]); t.rect(8, ep + 6, 10, ep + 8, K[4])
        elif bras == 'leve': bras_(2, 1, 'leve')
        elif bras != 'rien': t.rect(-2, ep + 2, 1, ep + h - 4, C[2]); t.rect(-2, ep + 2, -2, ep + h - 4, C[1]); t.rect(-2, ep + h - 3, 1, ep + h - 1, K[3])
    else:
        bras_(-l - 1, -1, bras if bras in ('avant', 'hanche') else 'bas'); bras_(l + 1, 1, bras)
    if chale: q = (np.abs(t.X) <= l + 2 - np.clip(t.Y - ep - 4, 0, 9)) & (t.Y >= ep - 1) & (t.Y <= ep + 8); drap(t, q, chale, t.X + t.Y, .12, .64, .9)
    # tête
    y = ep - 7; r = 7 if not enfant else 6.4; tete = ((np.abs(t.X) / r) ** 3 + (np.abs(t.Y - y) / 7.2) ** 3) < 1
    t.peindre(tete, tons(K, np.clip(.70 - t.X / 7 * .16, 0, .99)))
    if vue == 'd': t.peindre(tete, tons(Q, np.clip(.58 - t.X / 7 * .24 - (t.Y - y) * .02 + (np.mod(t.X, 3) == 0) * .1, 0, .99)))
    else:
        ch = tete & ((t.Y < y - 2.5) | (t.X < (-1.5 if prof else -5)) | (~np.bool_(prof) & (t.X > 5))); t.peindre(ch, tons(Q, np.clip(.60 - t.X / 7 * .24 + (np.mod(t.X + t.Y, 4) == 0) * .12, 0, .99))); t.rect(-3, y - 3, 1, y - 2, Q[3])
        for x in ((4,) if prof else (-3, 2)): t.rect(x, y + 1, x, y + 2, ENCRE); t.pt(x + (1 if x < 0 else -1), y + 1, K[5])
        if prof: t.pt(7, y + 3, K[3])
        for x in ((2,) if prof else (-4, 4)): t.pt(x, y + 4, deg('e07a5a')[3])
        if barbe: q = tete & (t.Y > y + 3) & (t.X > (0 if prof else -9)); t.peindre(q, tons(Q, .6 - t.X / 14)); t.rect(-1 + 3 * prof, y + 4, 1 + 3 * prof, y + 4, K[2])
    if nattes:
        for x in ((-5,) if prof else (-7, 7) if vue == 'f' else (0,)):
            for i in range(9): t.rect(x - 1, y + 4 + i, x + 1, y + 4 + i, Q[3 if i % 3 else 1])
            t.rect(x - 1, y + 12, x + 1, y + 12, deg(robe)[4])
    if coiffe == 'paille':
        S = R['chaume']; q = ell(t, 0, y - 3, 12, 3.6); t.peindre(q, tons(S, .72 - t.X / 40 - (t.Y - y + 3) * .06)); q = (np.abs(t.X) <= 6) & (t.Y >= y - 10) & (t.Y <= y - 4) & ~((np.abs(t.X) == 6) & (t.Y == y - 10)); t.peindre(q, tons(S, .82 - t.X / 24)); t.rect(-6, y - 5, 6, y - 4, deg(tissu)[2])
    elif coiffe == 'foulard':
        q = tete & ((t.Y < y - 1) | (vue == 'd') | (np.abs(t.X) > 5)) | (((t.X) / 7.6) ** 2 + ((t.Y - y + 2) / 7) ** 2 < 1) & (t.Y < y - 1); drap(t, q, tissu, t.X + t.Y, .12, .62, .8); t.rect(-7, y - 2, 7 if vue != 'p' else 5, y - 2, deg(tissu)[1])
    elif coiffe == 'turban':
        q = (t.X / 8) ** 2 + ((t.Y - y + 5) / 5) ** 2 < 1; drap(t, q, tissu, t.X + t.Y * 2, .2, .60, .7); t.rect(-1, y - 7, 1, y - 5, R['or'][4])
    elif coiffe == 'calot': t.rect(-6, y - 9, 6, y - 5, deg(tissu)[3]); t.rect(-6, y - 5, 6, y - 5, deg(tissu)[1]); t.rect(-6, y - 9, -3, y - 6, deg(tissu)[4])
    elif coiffe == 'casque':
        q = (t.X / 7.8) ** 2 + ((t.Y - y + 2) / 8) ** 2 < 1; q &= t.Y < y - 1; t.peindre(q, tons('or', .74 - t.X / 20)); t.rect(-8, y - 2, 8, y - 1, R['or'][2]); t.rect(-1, y - 14, 1, y - 9, R['rouge'][3]); t.rect(-3, y - 15, 3, y - 13, R['rouge'][4])
    # objet porté
    X = 8 if prof else l + 2; Y = ep + 9
    if objet == 'panier' or objet == 'pain':
        x = X + (1 if prof else 1); q = (np.abs(t.X - x) <= 7 - (t.Y > Y + 6)) & (t.Y >= Y + 2) & (t.Y <= Y + 8); t.peindre(q, tons('laiton', .5 + ((t.X // 2 + t.Y // 2) % 2) * .18)); t.rect(x - 7, Y + 1, x + 7, Y + 2, R['laiton'][4])
        if objet == 'pain':
            for i in (-4, 0, 4): t.ligne(x + i, Y + 1, x + i + 2, Y - 8, deg('d99a4a')[3], 3); t.pt(x + i + 1, Y - 5, deg('d99a4a')[5])
        else: [boule(t, x - 5 + i * 3, Y - (i % 2), 2, ('d8452c', 'e8a02c', '6a9a3a', '7a3a5a')[(i + int(dec * 9)) % 4]) for i in range(4)]
    elif objet == 'jarre': cruche(t, 0, y - 6, 'terracotta', 13)
    elif objet == 'sac': q = ell(t, -6, ep + 4, 7, 8); t.peindre(q, tons('lin', .5 - (t.X + 6) * .04)); t.ligne(-6, ep - 3, 3, ep + 4, B[2])
    elif objet == 'epee':                                  # épée de bois des enfants, pointe peinte en braise
        o = int(round(float(onde(2, dec)) * 2)); x = X + 1; t.ligne(x, Y - 6, x + 5 + o, Y - 18, deg('c89858')[3], 2); t.ligne(x + 3 + o // 2, Y - 13, x + 5 + o, Y - 18, deg('e8702c')[4], 2); t.ligne(x - 2, Y - 8, x + 3, Y - 6, deg('c89858')[2], 2)
    elif objet == 'moulinet':
        x = X + 3; t.rect(x, Y - 14, x, Y, B[4]); a = 6.2832 * P * 2
        for i in range(4): u = a / 1 + i * 1.5708; t.ligne(x, Y - 14, x + round(5 * math.cos(u)), Y - 14 + round(5 * math.sin(u)), hexa(('d8452c', 'f8e8c8')[i % 2]), 2)
    elif objet == 'livre': t.rect(-6 if not prof else 7, ep + 4, 5 if not prof else 13, ep + 9, R['lin'][5]); t.rect(-6 if not prof else 7, ep + 10, 5 if not prof else 13, ep + 10, R['rouge'][3]); t.rect(0 if not prof else 10, ep + 4, 0 if not prof else 10, ep + 9, R['lin'][2])
    elif objet == 'lance': x = l + 4; t.rect(x, -56, x + 1, 0, B[3]); t.rect(x, -56, x, 0, B[4]); [t.rect(x - i, -58 - 5 + i * 2, x + 1 + i, -57 - 5 + i * 2, R['ardoise'][5]) for i in range(3)]; t.rect(x - 1, -56, x + 2, -55, R['or'][4])
    return t.contour()


# ---------------- marchandises ----------------
def cageot(t, x, y, w, h, contenu, g=0, r=3, c='bois'):
    """Cageot incliné vers le client, rempli à ras bord ; (x, y) = coin bas gauche. contenu = liste de couleurs."""
    bois_tex(t, t.boite(x, y - h, x + w, y), c, g, 4, False, .34); n = max(1, int((w - 2) // (r * 2 - .4))); pas = (w - 2) / n; lig = max(2, int(h / (r * 1.45)))
    for j in range(lig):
        for i in range(n + (j % 2)):
            u = x + 1 + pas * (i + .5) - (j % 2) * pas / 2
            if x + r - 1 <= u <= x + w - r + 1: boule(t, int(u), int(y - h + r - 2 + j * (h - r - 1) / lig), r, contenu[int(alea(i, j, g) * len(contenu))])
    t.rect(x, y - 3, x + w, y, R[c][3]); t.rect(x, y - 3, x + w, y - 3, R[c][5]); t.rect(x, y, x + w, y, R[c][0]); t.rect(x - 1, y - h, x - 1, y, R[c][2]); t.rect(x + w + 1, y - h, x + w + 1, y, R[c][1])


def cone(t, x, y, c, r=7, h=11):
    """Cône d'épice dans sa coupe de cuivre."""
    q = deg(c); m = (t.Y <= y - 4) & (t.Y >= y - 4 - h) & (np.abs(t.X - x) <= (r - 1) * np.clip(1 - (y - 4 - t.Y) / (h + 1), 0, 1) ** .85)
    t.peindre(ell(t, x, y - 4, r, 3), R['cuivre'][1]); t.peindre(m, tons(q, np.clip(.66 - (t.X - x) / r * .34 + (alea(t.X, t.Y, 3) - .5) * .16, 0, .99)))
    m = ell(t, x, y - 4, r + .3, 4.4) & (t.Y >= y - 4); t.peindre(m, tons('cuivre', .62 - (t.X - x) / r * .3)); t.rect(x - r + 1, y - 4, x + r - 1, y - 4, R['cuivre'][5]); t.pt(x - r + 3, y - 2, R['cuivre'][5])


def tresse(t, x, y, h, c, g=0):
    """Ail, piments ou oignons en tresse, suspendus par le haut."""
    o = float(onde(1, g / 7)); t.rect(x, y, x, y + 3, R['bois'][4])
    for i in range(3, h, 3):
        dx = int(round(o * i / h * 1.2))
        for s in (-2, 2): boule(t, x + s + dx, y + i + (s > 0), 1.6 if c != 'piment' else 1.3, ('c8301c', 'e0502c')[(i // 3) % 2] if c == 'piment' else c, False)


def casserole(t, x, y, r=6, c='cuivre', g=0):
    """Poêle ou bassine pendue par le manche, (x, y) = crochet."""
    o = int(round(float(onde(1, g / 6)))); t.rect(x, y, x, y + 7, R[c][2]); X = x + o; Y = y + 7 + r; m = ell(t, X, Y, r + .4, r + .4); t.peindre(m, tons(c, np.clip(.66 - (t.X - X) / r * .22 - (t.Y - Y) / r * .22, 0, .99)))
    t.peindre(ell(t, X, Y, r - 2, r - 2), tons(c, np.clip(.42 + (t.X - X) / r * .18 + (t.Y - Y) / r * .2, 0, .99))); t.pt(X - r + 2, Y - 1, R[c][5]); t.pt(X - r + 3, Y - 3, R[c][5])
    if (IMAGE + g * 5) % 16 < 3: t.pt(X - 2, Y - r + 1, CLAIR); t.pt(X - 1, Y - r + 1, CLAIR); t.pt(X - 2, Y - r, CLAIR)            # éclat du métal


def rouleau(t, x, y, w, c, g=0, r=4):
    """Rouleau d'étoffe couché, (x, y) = bas gauche ; le bout montre la spirale."""
    q = deg(c); m = t.boite(x, y - 2 * r, x + w, y); t.peindre(m, tons(q, np.clip(.84 - (t.Y - y + 2 * r) / (2 * r) * .6 + (np.mod(t.X + g * 3, 9) == 0) * (.12 if g % 3 else 0), 0, .99)))
    if g % 3 == 1: t.peindre(m & (np.mod(t.X, 7) < 2), q[5])
    if g % 3 == 2: t.peindre(m & (np.mod(t.X + t.Y, 6) == 0), R['or'][4])
    e = ell(t, x + w, y - r, r * .8 + .4, r + .4); t.peindre(e, q[4]); t.peindre(ell(t, x + w, y - r, r * .5, r * .6), q[1]); t.pt(x + w, y - r, q[5])


def fromage(t, x, y, r, c='f0c860', part=False):
    """Meule de fromage ; part=True : entamée."""
    q = deg(c); h = max(4, int(r * .8)); m = (ell(t, x, y - h, r, r * .5) | ell(t, x, y - 2, r, r * .5) | t.boite(x - r + 1, y - h, x + r - 1, y - 2)); t.peindre(m, tons(deg('d8923a' if c != 'f8f0dc' else c), .5 - (t.X - x) / r * .25)); s = ell(t, x, y - h, r, r * .5); t.peindre(s, tons(q, .72 - (t.X - x) / r * .1))
    if part: k = s & (t.X > x) & (t.Y > y - h - 1); t.peindre(k | (t.boite(x, y - h, x + r - 1, y - 1) & m), q[5]); t.rect(x, y - h, x, y - 1, q[2]); [t.pt(x + 3 + i * 3 % max(3, r - 4), y - h + 2 + i * 2 % 4, q[2]) for i in range(3)]


def lanterne_a(t, x, y, g=0, c='or'):
    """Petite lanterne pendue ; (x, y) = crochet."""
    o = int(round(float(onde(1, g / 5)) * .8)); X = x + o; t.rect(x, y, x, y + 1, ENCRE); t.rect(X - 2, y + 2, X + 2, y + 3, R[c][3]); t.rect(X - 3, y + 4, X + 3, y + 9, LUEUR[1]); t.rect(X - 1, y + 5, X + 1, y + 8, LUEUR[3]); t.rect(X - 3, y + 4, X - 3, y + 9, R[c][2]); t.rect(X + 3, y + 4, X + 3, y + 9, R[c][1]); t.rect(X - 3, y + 10, X + 3, y + 10, R[c][3]); t.pt(X, y + 11, R[c][4]); t.lueurs.append((X, y + 7, .8 + .1 * float(onde(2, g / 3))))


def cendrelame_jouet(t, x, y, h=24):
    """Cendrelame en bois peint : lame braise, garde en ailes dorées. (x, y) = pointe du pommeau."""
    t.rect(x, y - 5, x, y, R['bois'][3]); t.rect(x - 3, y - 7, x + 3, y - 6, R['or'][4]); t.pt(x - 4, y - 8, R['or'][5]); t.pt(x + 4, y - 8, R['or'][3])
    for i in range(8, h): t.rect(x - 1, y - i, x + (i < h - 2), y - i, tons(BRAISE, .28 + (i - 8) / (h - 8) * .5)[None][0])
    t.pt(x, y - h, BRAISE[4])


def fleurs(t, x, y, c, g=0, r=8, h=12, seau='ardoise'):
    """Seau de fleurs ; les têtes bougent un peu au vent."""
    m = (np.abs(t.X - x) <= 6 - (t.Y > y - 3)) & (t.Y >= y - 9) & (t.Y <= y); t.peindre(m, tons(seau, .62 - (t.X - x) / 12)); t.rect(x - 6, y - 9, x + 6, y - 9, R[seau][5]); t.rect(x - 5, y - 5, x + 5, y - 5, R[seau][1])
    for i in range(16):
        a, b = alea(i, g, 1), alea(i, g, 2); u = x + (a - .5) * 2 * r + round(float(onde(1, x / 60 + i / 40)) * .7); v = y - 10 - b * h; t.ligne(x + (a - .5) * 6, y - 9, u, v, R['lierre'][2 + i % 3])
    for i in range(16):
        a, b = alea(i, g, 1), alea(i, g, 2); u = int(x + (a - .5) * 2 * r + round(float(onde(1, x / 60 + i / 40)) * .7)); v = int(y - 10 - b * h); q = deg(c[i % len(c)]); t.rect(u - 1, v, u + 1, v, q[3]); t.rect(u, v - 1, u, v + 1, q[4]); t.pt(u, v, R['or'][5] if i % 2 else q[5]); t.pt(u + 1, v + 1, q[1])


def amphore(t, x, y, h=24, r=8, c='terracotta', motif=True, anses=True):
    k = np.clip((y - t.Y) / h, 0, 1); prof = np.where(k < .74, r * np.sin(np.clip(k / .74, 0, 1) * np.pi * .78 + .42) ** .8, r * .42 + (k > .93) * 2); m = (t.Y <= y) & (t.Y >= y - h) & (np.abs(t.X - x) <= prof); q = R[c] if isinstance(c, str) and c in R else deg(c)
    t.peindre(m, tons(q, np.clip(.62 - (t.X - x) / r * .34 + (alea(t.X, t.Y // 2, 5) - .5) * .08, 0, .99)))
    if motif:
        for a, col in ((.62, q[1]), (.56, R['sable'][5]), (.34, q[1])): t.peindre(m & (np.abs(t.Y - y + h * a) < .6), col)
        t.peindre(m & (np.abs(t.Y - y + h * .46) < 1.6) & (np.mod(t.X + (t.Y.astype(int) % 3), 5) < 2), R['sable'][5])
    if anses:
        for s in (-1, 1): X = int(x + s * r * .55); t.ligne(X, y - h * .9, X + s * 4, y - h * .84, q[3 if s < 0 else 1], 2); t.ligne(X + s * 4, y - h * .84, X + s * 3, y - h * .66, q[3 if s < 0 else 1], 2)
    t.rect(x - r * .42 - 1, y - h, x + r * .42 + 1, y - h, q[5]); t.rect(x - r * .3, y - h + 1, x + r * .3, y - h + 1, q[0]); 


def sac(t, x, y, w=16, h=18, plein=None, c='lin', g=0):
    """Sac de toile ouvert, bord roulé."""
    m = (np.abs(t.X - x) <= w / 2 + np.sin(np.clip((y - t.Y) / h, 0, 1) * 3.1) * 1.6 - (t.Y == y)) & (t.Y <= y) & (t.Y >= y - h); drap(t, m, R[c], t.X + g * 4 + np.sin(t.Y / 4) * 2, .13, .56, .6); t.ombrer(m & (t.X > x + w / 4), .2)
    t.peindre(ell(t, x, y - h, w / 2 + 1.5, 4), R[c][5]); t.peindre(ell(t, x, y - h, w / 2 - .5, 2.6), R[c][1])
    if plein: [boule(t, int(x - w / 2 + 3 + alea(i, g, 1) * (w - 5)), int(y - h - alea(i, g, 2) * 3), 2, plein[i % len(plein)]) for i in range(11)]


def charbons(t, x, y, w, g=0, n=16):
    for i in range(n):
        a = int(x - w / 2 + alea(i, g, 1) * w); b = int(y - alea(i, g, 2) * 5 * (1 - abs(a - x) / w)); q = R['basalte']; t.rect(a - 2, b - 2, a + 1, b + 1, q[0]); t.rect(a - 2, b - 2, a, b - 1, q[2]); t.pt(a - 2, b - 2, q[4])


# ---------------- étals ----------------
def velum(t, w, c=0, h=100, prof=30, g=0, genre='raies'):
    """Toile tendue vue de dessus, frange au vent. h = hauteur du bord avant."""
    a, b = TOILES[c % len(TOILES)]; A, B = deg(a), deg(b); k = np.clip((t.Y + h + prof) / prof, 0, 1); demi = w / 2 - 5 + k * 10; creux = 2.5 * (1 - (t.X / (w / 2 + 6)) ** 2)
    m = (np.abs(t.X) <= demi) & (t.Y >= -h - prof + creux) & (t.Y <= -h + creux * .6); u = t.X / demi; n = max(3, round(w / 22)); bande = np.floor((u + 1) * n).astype(int); fr = np.mod((u + 1) * n, 1)
    lum = .74 - k * .22 - u * .06 + np.sin(k * 5 + bande) * .03 - ((fr < .06) | (fr > .94)) * .12 + (alea(t.X // 5, t.Y, g) - .5) * .035
    imp = (bande % 2 == 0) if genre == 'raies' else (k < .78) if genre == 'uni' else ((bande + np.floor(k * 3).astype(int)) % 2 == 0)
    t.peindre(m & imp, tons(A, np.clip(lum, 0, .99))); t.peindre(m & ~imp, tons(B, np.clip(lum, 0, .99)))
    # frange festonnée
    y0 = -h + creux * .6; fl = np.round(onde(1, t.X / 46 + g / 5) * 1.3); fe = 9 - 3.2 * np.abs(np.mod((u + 1) * n, 1) - .5) * 2 + fl; m = (np.abs(t.X) <= demi) & (t.Y > y0) & (t.Y <= y0 + fe); om = .42 + .10 * onde(1, t.X / 46 + g / 5 + .2)
    imp = (bande % 2 == 0) if genre == 'raies' else np.zeros_like(m) if genre == 'uni' else (bande % 2 == 1)
    t.peindre(m & imp, tons(A, om)); t.peindre(m & ~imp, tons(B if genre != 'uni' else A, om)); t.peindre(m & (t.Y > y0 + fe - 1), R['or'][3]); t.peindre(m & (t.Y <= y0 + 1), ENCRE)


def etal(w=124, c=0, g=0, garnir=None, vendeur=None, face='drap', genre='raies', fond='6a2c34', pendus=None, vx=0):
    """Étal complet : fond de toile, vendeur, comptoir garni, poteaux et vélum. garnir(t, a, b, y1, y2) pose la marchandise :
    a, b = bords du comptoir, y1 = rang du fond, y2 = rang de devant ; pendus(t, a, b, y) accroche sous la toile."""
    t = Toile(w + 60, 178, None, 150); a, b = -w // 2, w // 2; H, Q = 21, 26
    q = t.boite(a + 4, -98, b - 4, -40); drap(t, q, fond, t.X + np.sin(t.Y / 9) * 1.5, .10, .40, .45); t.ombrer(t.boite(a, -98, b, -84), .45); t.ombrer(q & (t.X < a + 14), .2)
    for x in (a + 2, b - 4): t.rect(x, -100, x + 2, -40, R['bois'][2])
    if vendeur: t.coller(vendeur, vx, -40 + (8 if vendeur.enfant_ else 0) if hasattr(vendeur, 'enfant_') else -41)
    # comptoir
    bois_tex(t, t.boite(a, -H - Q, b, -H), 'neuf', g, 7, False, .44); t.rect(a, -H - Q, b, -H - Q, R['neuf'][4]); t.ombrer(t.boite(a, -H - Q, b, -H - Q + 9), .30)
    if face == 'drap':
        A = TOILES[c % len(TOILES)][0]; m = t.boite(a, -H, b, -2); fl = np.round(onde(1, t.X / 60 + g / 3) * .6); drap(t, m, A, t.X, .15, .50, .42); t.peindre(m & (t.Y >= -6 + fl) & (t.Y <= -5 + fl), R['or'][4]); t.peindre(m & (t.Y == -2) & (t.X % 3 == 0), R['or'][3]); t.ombrer(m & (t.Y < -H + 3), .3)
    elif face == 'planches':
        bois_tex(t, t.boite(a, -H, b, 0), 'bois', g + 3, 8, True, .46); t.rect(a, -H + 1, b, -H + 2, R['bois'][1]); t.rect(a, -5, b, -4, R['bois'][4])
    else:                                                  # tréteaux, caisses dessous
        t.peindre(t.boite(a, -H, b, 0), tons(rampe('241620 33202a 46303a'), .4 + (t.Y + H) / 60)); [t.rect(x, -H, x + 3, 0, R['bois'][3]) for x in (a + 2, -2, b - 6)]
        for i, x in enumerate(range(a + 9, b - 22, 26)): bois_tex(t, t.boite(x, -14, x + 19, -1), 'bois', i, 4, False, .48); t.rect(x, -14, x + 19, -14, R['bois'][5])
    t.rect(a, -H, b, -H, R['neuf'][5]); t.rect(a, -H + 1, b, -H + 1, R['neuf'][1])
    if garnir: garnir(t, a, b, -H - 13, -H - 1)
    for x in (a - 1, b - 2): bois_tex(t, t.boite(x, -100, x + 3, 0), 'bois', x, 4, True, .58); t.rect(x + 3, -100, x + 3, 0, R['bois'][1]); t.rect(x - 1, -2, x + 4, 0, R['basalte'][3])
    if pendus: pendus(t, a + 6, b - 6, -92)
    velum(t, w, c, 100, 30, g, genre)
    return t.contour()


def g_pain(t, a, b, y1, y2):
    for i, x in enumerate(range(a + 13, b - 8, 19)): miche(t, x, y1 - (i % 2), 8, 5)
    for i, x in enumerate(range(a + 12, b - 34, 13)): boule(t, x, y2 - 5, 5, ('d99a4a', 'c8843a', 'e4b060')[i % 3]); t.ligne(x - 2, y2 - 7, x + 2, y2 - 4, deg('d99a4a')[5]); t.ligne(x + 2, y2 - 7, x - 2, y2 - 4, deg('d99a4a')[5])
    x = b - 18; t.peindre(t.boite(x - 9, y2 - 13, x + 9, y2 - 1), tons('laiton', .5 + ((t.X // 2 + t.Y // 2) % 2) * .16)); [(t.ligne(x - 7 + i * 3, y2 - 13, x - 8 + i * 3 + i % 2, y2 - 27 - i % 3 * 2, deg('d99a4a')[2 + i % 2], 3), t.pt(x - 8 + i * 3, y2 - 22, deg('d99a4a')[5])) for i in range(6)]; t.rect(x - 10, y2 - 14, x + 10, y2 - 12, R['laiton'][5])


def g_epices(t, a, b, y1, y2):
    C = ('d8401c', 'e8a81c', '8a4a24', 'c8641c', '7a8a34', 'e0c050', 'a8304c', '5a3a2c')
    for i, x in enumerate(range(a + 11, b - 6, 17)): cone(t, x, y1 + 1, C[i % 8], 7, 10)
    for i, x in enumerate(range(a + 19, b - 26, 17)): cone(t, x, y2, C[(i * 3 + 4) % 8], 7, 12)
    x = b - 14; t.rect(x, y2 - 20, x, y2 - 2, R['or'][3]); t.rect(x - 4, y2 - 2, x + 4, y2 - 1, R['or'][2]); o = int(round(float(onde(1)) * 1.4))                         # balance
    t.ligne(x - 9, y2 - 19 + o, x + 9, y2 - 19 - o, R['or'][5]); [(t.rect(x + s * 9, y2 - 18 - s * o, x + s * 9, y2 - 12 - s * o, R['or'][2]), t.rect(x + s * 9 - 4, y2 - 12 - s * o, x + s * 9 + 4, y2 - 11 - s * o, R['or'][4])) for s in (-1, 1)]


def p_tresses(t, a, b, y):
    for i, x in enumerate(range(a + 6, b, 12)):
        if abs(x) > 14: tresse(t, x, y + 2, 20 + i % 3 * 4, ('piment', 'f0e4d0', 'piment', 'b86a3a')[i % 4], i)


def g_etoffes(t, a, b, y1, y2):
    C = ('b8323a', '2f7f88', 'e0a030', '7a3a6a', 'f0e0c0', '3a5a8a', 'c85a34', '5a7a3a')
    for i in range(4): rouleau(t, a + 5 + i * 29, y1 + 2, 22, C[i], i); 
    for i in range(3): rouleau(t, a + 18 + i * 29, y1 - 6, 22, C[i + 4], i + 1)
    for i in range(5):                                     # étoffes pliées, en piles
        x = a + 4 + i * 23
        for k in range(3): q = deg(C[(i * 3 + k) % 8]); t.rect(x, y2 - 3 - k * 4, x + 18, y2 - k * 4, q[3]); t.rect(x, y2 - 3 - k * 4, x + 18, y2 - 3 - k * 4, q[5]); t.rect(x, y2 - k * 4, x + 18, y2 - k * 4, q[1]); t.rect(x + 18, y2 - 3 - k * 4, x + 18, y2 - k * 4, q[1])


def p_etoffes(t, a, b, y):
    for i, (x, c) in enumerate(((a, 'e0a030'), (a + 17, '2f7f88'), (b - 33, 'b8323a'), (b - 16, '7a3a6a'))):
        dy = t.Y - y; de = onde(1, i / 5 - dy / 60) * np.clip(dy / 34, 0, 1) * 1.8; m = (t.X >= x + de) & (t.X <= x + 14 + de) & (dy >= 0) & (dy <= 36); drap(t, m, c, t.X - de + onde(1, i / 4) * .8, .17, .60, .7); t.peindre(m & (dy >= 31) & (dy <= 32), R['or'][5]); t.peindre(m & ((dy == 12) | (dy == 22)) & (np.mod(np.round(t.X - de), 4) < 2), R['lin'][5])


def g_cuivres(t, a, b, y1, y2):
    for i, x in enumerate(range(a + 13, b - 8, 24)):       # chaudrons et aiguières
        if i % 2: cruche(t, x, y1 + 2, 'cuivre', 17)
        else: m = ell(t, x, y1 - 5, 10, 7) & (t.Y > y1 - 10); t.peindre(m, tons('cuivre', np.clip(.6 - (t.X - x) * .035 - (t.Y - y1 + 5) * .03, 0, .99))); t.rect(x - 10, y1 - 11, x + 10, y1 - 10, R['cuivre'][5]); t.rect(x - 9, y1 - 12, x + 9, y1 - 12, R['cuivre'][1]); t.rect(x - 7, y1 - 7, x - 6, y1 - 4, R['cuivre'][5])
    for i, x in enumerate(range(a + 9, b - 4, 15)):
        if i % 3 == 0: bol(t, x, y2, 'cuivre')
        elif i % 3 == 1: m = t.boite(x - 5, y2 - 7, x + 5, y2 - 1); t.peindre(m, tons('cuivre', .72 - (t.X - x) * .05)); t.rect(x - 6, y2 - 8, x + 6, y2 - 8, R['cuivre'][5]); t.rect(x + 6, y2 - 6, x + 11, y2 - 6, R['bois'][2])
        else: t.peindre(ell(t, x, y2 - 4, 6, 4), R['cuivre'][2]); t.peindre(ell(t, x, y2 - 4, 5, 3), tons('cuivre', .8 - (t.X - x) * .06))


def p_cuivres(t, a, b, y):
    for i, x in enumerate(range(a + 6, b, 15)):
        if abs(x) > 12: casserole(t, x, y + 2, (7, 5, 6)[i % 3], 'cuivre' if i % 4 != 3 else 'fer', i)


def g_livres(t, a, b, y1, y2):
    t.rect(a + 3, y1 - 13, b - 3, y1 - 13, R['bois'][1]); bois_tex(t, t.boite(a + 3, y1 - 14, b - 3, y1 + 1), 'bois', 3, 5, False, .25); livres_debout(t, a + 5, b - 5, y1, 4, 13); t.rect(a + 3, y1 + 1, b - 3, y1 + 2, R['bois'][4])
    for i, x in enumerate((a + 6, a + 30, b - 26)):
        for k in range(3 + i % 2): livre(t, x + k % 2, y2 - k * 4, 15, ('rougeet', 'drapbleu', 'drapvert', 'laiton', 'brune')[(i * 2 + k) % 5], 2)
    x = a + 56; m = t.boite(x, y2 - 9, x + 21, y2 - 1); t.peindre(m, tons('lin', .9 - np.abs(t.X - x - 10) * .02)); t.rect(x + 10, y2 - 9, x + 11, y2 - 1, R['lin'][2]); t.rect(x - 1, y2, x + 22, y2, R['rouge'][2]); [t.rect(x + 2 + k * 11, yy, x + 8 + k * 11 - (yy % 3), yy, R['lin'][1]) for k in (0, 1) for yy in range(y2 - 7, y2 - 1, 2)]


def p_cartes(t, a, b, y):
    for i, x in enumerate((a + 2, b - 28)):                # cartes et parchemins pendus
        t.rect(x - 1, y + 2, x + 25, y + 3, R['bois'][4]); m = t.boite(x, y + 4, x + 24, y + 27); t.peindre(m, tons('lin', .72 + (alea(t.X // 3, t.Y // 3, i) - .5) * .12)); t.rect(x - 1, y + 28, x + 25, y + 29, R['bois'][3])
        n = np.hypot((t.X - x - 11) / 9, (t.Y - y - 15) / 8) + (alea(t.X // 3, t.Y // 3, i + 4) - .5) * .5; t.peindre(m & (n < .9), deg(('a8b060', 'd8a060')[i])[4]); t.peindre(m & (n < .9) & (n > .72), R['bois'][3]); t.ligne(x + 6, y + 10, x + 16, y + 20, deg('4a88a8')[3]); t.rect(x + 12, y + 12, x + 13, y + 13, R['rouge'][3])


def g_fruits(t, a, b, y1, y2):
    for i, c in enumerate((('f08a24', 'e87818'), ('6a2c5a', '7a3a6a'), ('d8c83a', 'e8d850'), ('c8283a', 'a82034'), ('8aac3a', '9abc4a'))): cageot(t, a + 3 + i * 27, y1 + 3, 23, 15, c, i, (3, 2, 3, 3, 3)[i])
    for i, c in enumerate((('d83a2c', 'e85a34'), ('5a2c4a', '6a3a5a'), ('e8a040', 'f0b860'), ('4a7a3a', '5a8a44'))): cageot(t, a + 6 + i * 33, y2 + 1, 28, 13, c, i + 9, (3, 3, 3, 4)[i])


def p_regimes(t, a, b, y):
    for i, x in enumerate(range(a + 8, b, 21)):
        if abs(x) > 14:
            t.rect(x, y + 1, x, y + 5, R['bois'][3])
            for k in range(14): u = k // 4; boule(t, x - 4 + u + (k % 4) * (3 - u * .4), y + 7 + u * 4, 2, ('6a3a7a', '8a9a3a')[i % 2], k % 3 == 0)


def g_fromages(t, a, b, y1, y2):
    for i, (x, r) in enumerate(((a + 14, 11), (a + 40, 9), (a + 64, 12), (b - 26, 9), (b - 8, 6))): fromage(t, x, y1 + 2, r, ('f0c860', 'f8f0dc', 'e8a850')[i % 3], i % 2 == 0); 
    fromage(t, a + 40, y1 - 5, 7, 'f8f0dc'); fromage(t, a + 14, y1 - 6, 8, 'e8a850')
    for i, x in enumerate(range(a + 11, b - 6, 17)):       # jattes d'olives et petits chèvres
        if i % 3 == 2: [fromage(t, x + k * 6 - 4, y2 - (k % 2) * 3, 4, 'f8f0dc') for k in range(3)]
        else: bol(t, x, y2, 'terracotta'); [boule(t, x - 3 + k * 2, y2 - 3 - k % 2, 1.5, ('5a6a2c', '3a2438')[i % 2], False) for k in range(4)]


def p_jambons(t, a, b, y):
    for i, x in enumerate(range(a + 7, b, 15)):
        if abs(x) < 14: continue
        if i % 2: m = ell(t, x, y + 14, 4.5, 8) | t.boite(x - 1, y + 2, x, y + 8); t.peindre(m, tons(deg('b8583c'), .6 - (t.X - x) * .07)); t.rect(x - 3, y + 11, x + 3, y + 11, R['lin'][3])
        else: [boule(t, x, y + 6 + k * 5, 2.4, 'a04434') for k in range(4)]; t.rect(x, y + 1, x, y + 4, R['lin'][3])


def g_souvenirs(t, a, b, y1, y2):
    for i in range(6): cendrelame_jouet(t, a + 9 + i * 9, y1 + 3, 22 + i % 2 * 3)                                    # épées de bois sur leur râtelier
    t.rect(a + 4, y1 - 4, a + 59, y1 - 3, R['bois'][4]); t.rect(a + 4, y1 + 3, a + 59, y1 + 4, R['bois'][2])
    for i in range(4): x = b - 46 + i * 12; t.rect(x - 4, y1 - 8, x + 4, y1 + 2, R['basalte'][2 + i % 2]); t.rect(x - 1, y1 - 16, x + 1, y1 - 8, R['basalte'][3]); t.rect(x - 4, y1 - 8, x + 4, y1 - 8, R['or'][4]); t.pt(x, y1 - 18, BRAISE[4]); t.pt(x, y1 - 17, BRAISE[3])            # petits Reliquaires de pierre
    m = t.boite(a + 4, y2 - 10, a + 58, y2 - 1); t.peindre(m, R['rouge'][1]); [(boule(t, a + 9 + i * 7, y2 - 7 + (i % 2) * 3, 2, 'f0c040')) for i in range(7)]                                      # médailles sur velours
    for i in range(5): x = b - 50 + i * 11; c = BRAISE[2 + i % 3]; t.rect(x - 2, y2 - 9 - i % 2 * 3, x + 2, y2 - 1, R['lin'][5 - i % 2]); t.pt(x, y2 - 11 - i % 2 * 3, c); t.rect(x - 2, y2 - 4, x + 2, y2 - 4, R['rouge'][3])          # cierges


def p_lanternes(t, a, b, y):
    for i, x in enumerate(range(a + 6, b, 14)):
        if abs(x) > 12: lanterne_a(t, x, y + 1 + i % 2 * 4, i, ('or', 'cuivre')[i % 2])


def g_grill(t, a, b, y1, y2):
    m = t.boite(a + 5, y1 - 6, b - 40, y2); t.peindre(m, R['basalte'][1]); q = t.boite(a + 8, y1 - 3, b - 43, y2 - 3); t.peindre(q, tons(BRAISE, np.clip(.30 + (alea(t.X // 3, t.Y // 2, graine(7, 8)) - .5) * .5, .05, .75))); t.rect(a + 5, y1 - 6, b - 40, y1 - 6, R['basalte'][4]); t.rect(a + 5, y2, b - 40, y2 + 1, R['basalte'][3])
    for i, x in enumerate(range(a + 13, b - 44, 10)):
        t.rect(x, y1 - 7, x, y2 + 2, R['bois'][4])
        for k, yy in enumerate(range(y1 - 3, y2 - 2, 4)): c = ('a85a34', 'd8502c', '8a4428', 'e8b04a')[(k + i) % 4]; t.rect(x - 3, yy, x + 3, yy + 2, deg(c)[2]); t.rect(x - 2, yy, x + 2, yy, deg(c)[4]); t.rect(x - 2, yy + 1, x, yy + 1, deg(c)[3])
    t.lueurs += [((a + b - 35) / 2 + k, -26, 1.9 + .3 * float(onde(2, k / 9))) for k in (-24, 0, 24)]; t.fumees += [(a + 22, y1 - 8, 3), (a + 58, y1 - 8, 3)]
    for i in range(3): bol(t, b - 30 + i * 12, y1 + 2, 'terracotta', deg(('e0c050', 'c8401c', '7a9a3a')[i])[3]); 
    for i in range(3): x = b - 34 + i * 12; t.peindre(ell(t, x + 2, y2 - 4, 6, 3.4), deg('e4b870')[2]); t.peindre(ell(t, x + 2, y2 - 5, 5.6, 3), deg('e4b870')[4]); t.pt(x, y2 - 6, deg('c8843a')[2]); t.pt(x + 4, y2 - 5, deg('c8843a')[2])


def g_fleurs(t, a, b, y1, y2):
    C = (('d8455a', 'f28a9a'), ('f6d050', 'e8982c'), ('b86ac0', '8a5ac0'), ('f4ece0', 'f8d8c8'), ('e8623a', 'f6b050'))
    for i, x in enumerate(range(a + 11, b - 6, 19)): fleurs(t, x, y1 + 1, C[i % 5], i, 9, 13, ('ardoise', 'cuivre')[i % 2])
    for i, x in enumerate(range(a + 20, b - 12, 19)): fleurs(t, x, y2, C[(i + 2) % 5], i + 9, 8, 10, ('terracotta', 'ardoise')[i % 2])


def p_couronnes(t, a, b, y):
    for i, x in enumerate(range(a + 8, b, 18)):
        if abs(x) > 13:
            for k in range(14): u = k / 14 * 6.2832; X, Y = int(x + math.cos(u) * 6), int(y + 11 + math.sin(u) * 6); t.rect(X - 1, Y - 1, X + 1, Y + 1, R['lierre'][2 + k % 3]); (k % 3 == 0) and t.rect(X, Y - 1, X + 1, Y, FLEURS[(k // 3 + i) % 5])


# ---------------- étals au sol, bêtes, fontaine ----------------
def poteries():
    t = Toile(170, 84, None, 70); m = t.poly([(-66, -30), (62, -30), (72, 4), (-74, 4)]); drap(t, m, 'c89058', t.X + t.Y, .05, .5, .3); t.peindre(m & (np.abs(t.Y - 1) < 1), R['lin'][4]); t.peindre(m & (np.mod(t.X + t.Y * 2, 9) == 0), deg('c89058')[2])
    for i, (x, y, h, r, c) in enumerate(((-52, -20, 40, 12, 'terracotta'), (-26, -22, 34, 10, 'basalte'), (-2, -21, 42, 12, 'terracotta'), (24, -22, 32, 10, 'sable'), (48, -20, 38, 11, 'terracotta'), (-60, -3, 22, 8, 'bain'), (-40, -2, 26, 9, 'terracotta'), (-17, -1, 18, 8, 'sable'), (30, -1, 25, 9, 'terracotta'), (54, -1, 20, 8, 'bain'))): amphore(t, x, y, h, r, c, i % 3 != 1)
    for i in range(4): bol(t, 2 + i % 2 * 11, 0 - i // 2 * 5, ('terracotta', 'bain')[i % 2])
    return t.contour()


def motif_tapis(t, m, x0, y0, x1, y1, c, d):
    """Tapis : bordure dorée, losanges."""
    A, B = deg(c), deg(d); t.peindre(m, tons(A, .56 + (alea(t.X, t.Y, 3) - .5) * .08)); e = np.minimum.reduce([t.X - x0, x1 - t.X, t.Y - y0, y1 - t.Y]); t.peindre(m & (e < 2), A[1]); t.peindre(m & (e == 2), R['or'][4]); t.peindre(m & (e == 4) & ((t.X + t.Y) % 3 == 0), B[4])
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for i in range(-3, 4):
        k = np.abs(t.X - cx - i * 17) / 7 + np.abs(t.Y - cy) / max(4, (y1 - y0) / 4.4); q = m & (e > 5); t.peindre(q & (k < 1), B[3]); t.peindre(q & (k < .62), A[1]); t.peindre(q & (k < .32), R['or'][5])


def tapis():
    """Portique de tapis au vent et tapis déroulé où dort un chat."""
    t = Toile(180, 116, None, 92)
    for x in (-66, 62): bois_tex(t, t.boite(x, -78, x + 3, -22), 'bois', x, 4, True, .55)
    t.rect(-70, -80, 70, -78, R['bois'][4]); t.rect(-70, -77, 70, -77, R['bois'][1])
    for i, (x, w, h, c, d) in enumerate(((-60, 36, 44, 'a82c38', 'e8c890'), (-20, 38, 50, '2c5a74', 'e8a850'), (22, 36, 42, 'c87a2c', '5a2a44'))):
        s = Toile(w + 1, h + 1, 0, 0); motif_tapis(s, s.boite(0, 0, w, h), 0, 0, w, h, c, d)
        for y in range(h + 1): dx = int(round(float(onde(1, i / 3 - y / 70)) * y / h * 1.8)); L = s.a[y:y + 1]; y_, x_ = t.oy - 77 + y, t.ox + x + dx; t.a[y_:y_ + 1, x_:x_ + w + 1] = L
        for k in range(0, w, 3): t.rect(x + k + int(round(float(onde(1, i / 3 - .7)) * 1.8)), -76 + h, x + k + int(round(float(onde(1, i / 3 - .7)) * 1.8)), -74 + h, R['lin'][4])
        t.ombrer(t.boite(x + w - 6, -77, x + w + 2, -77 + h), .22)
    m = t.poly([(-58, -20), (50, -20), (58, 8), (-68, 8)]); motif_tapis(t, m, -66, -20, 56, 8, '8a2434', 'f0c078')
    for k in range(-64, 56, 3): t.rect(k, 9, k, 11, R['lin'][4])
    for i, c in enumerate(('2c5a74', 'a8442c', '7a6a2c')): rouleau(t, 48, 4 - i * 8 + (i == 2) * 1, 26, c, i, 5)
    # chat roux endormi, qui respire
    s = 1 if float(onde(1)) > 0 else 0; m = ell(t, -20, -7, 12, 7 + s * .6); t.peindre(m, tons(deg('d8823a'), np.clip(.62 - (t.X + 20) * .02 - (t.Y + 7) * .04 + (np.mod(t.X, 5) == 0) * -.16, 0, .99))); boule(t, -29, -6, 5, 'd8823a', False); [t.rect(x, -13, x + 1, -11, deg('d8823a')[2]) for x in (-33, -28)]; t.rect(-32, -6, -31, -6, ENCRE); t.rect(-28, -6, -27, -6, ENCRE)
    o = 1 if float(onde(1, .4)) > .5 else 0; t.ligne(-9, -4, -14, 0, deg('d8823a')[2], 3); t.ligne(-14, 0, -24, 1 - o, deg('d8823a')[4], 2)
    return t.contour()


def charrette_melons():
    t = Toile(170, 100, None, 82); bois_tex(t, t.boite(-50, -34, 44, -16), 'bois', 2, 6, False, .52); t.rect(-50, -35, 44, -34, R['bois'][5]); t.rect(-50, -16, 44, -15, R['bois'][0]); t.ligne(44, -24, 74, -12, R['bois'][3], 3); t.ligne(74, -12, 76, 0, R['bois'][2], 3)
    for j, (n, y, x0) in enumerate(((6, -38, -42), (5, -48, -34), (3, -57, -18))):
        for i in range(n):
            x = x0 + i * 16; q = deg('3a7a3a'); m = ell(t, x, y, 9, 8); t.peindre(m, tons(q, np.clip(.62 - (t.X - x) * .035 - (t.Y - y) * .04 - (np.mod(t.X - x + np.round(np.sin(t.Y / 2)), 5) < 2) * .2, 0, .99))); t.pt(x - 4, y - 4, q[5])
    for x, y in ((40, -38), (28, -50)):                    # tranches
        m = ell(t, x, y, 9, 8) & (t.Y >= y - 2); t.peindre(m, deg('3a7a3a')[3]); m = ell(t, x, y, 7.6, 6.6) & (t.Y >= y - 2); t.peindre(m, deg('f0e8c0')[4]); m = ell(t, x, y, 6.8, 5.6) & (t.Y >= y - 2); t.peindre(m, deg('e0403c')[3]); [t.pt(x - 4 + k * 3, y + k % 2 * 2, ENCRE) for k in range(4)]
    for x in (-32, 24): m = ell(t, x, -11, 13, 13); i = ell(t, x, -11, 9.6, 9.6); t.peindre(m & ~i, tons('bois', .55 - (t.X - x) * .02)); [t.ligne(x, -11, x + round(10 * math.cos(k * .785)), -11 + round(10 * math.sin(k * .785)), R['bois'][2], 2) for k in range(8)]; t.rect(x - 2, -13, x + 2, -9, R['ardoise'][3])
    return t.contour()


def ane(charge=True):
    """Âne gris chargé de sacs de charbon, tourné vers la gauche ; oreilles et queue bougent."""
    t = Toile(96, 86, None, 72); q = deg('9a8a84'); f = lambda v: tons(q, np.clip(v, 0, .99))
    for x in (-15, -9, 12, 18): t.rect(x, -16, x + 3, -3, q[2 if x in (-9, 12) else 3]); t.rect(x, -2, x + 3, 0, ENCRE)
    m = ell(t, 2, -24, 22, 11); t.peindre(m, f(.6 - (t.Y + 24) * .03 - (t.X) * .006)); m = t.poly([(-20, -34), (-10, -20), (-22, -20), (-34, -42), (-26, -48)]); t.peindre(m, f(.64)); m = ell(t, -34, -42, 10, 6); t.peindre(m, f(.66 - (t.Y + 42) * .04)); t.peindre(ell(t, -42, -40, 5, 4.6), deg('d8c8b8')[4]); t.pt(-44, -41, ENCRE); t.rect(-34, -45, -33, -44, ENCRE)
    o = 2 if (IMAGE % 16) in (2, 3, 9) else 0; t.ligne(-28, -47, -30 - o, -59, q[3], 4); t.ligne(-24, -47, -20 + o // 2, -59, q[2], 4); t.ligne(-26, -48, -12, -34, ENCRE, 2); s = int(round(float(onde(1)) * 3)); t.ligne(23, -28, 27 + s, -14, q[2], 2); t.rect(25 + s, -14, 29 + s, -9, q[0]); t.ligne(-37, -47, -37, -38, R['rouge'][3]); t.ligne(-37, -40, -26, -36, R['rouge'][3])
    if charge: t.rect(-10, -37, 14, -33, R['rouge'][2]); t.rect(-10, -33, 14, -32, R['or'][3]); [(t.peindre(ell(t, x, -29, 9, 11), tons('lin', .46 - (t.X - x) * .03 - (t.Y + 29) * .015)), charbons(t, x, -38, 13, x, 9)) for x in (-5, 11)]
    return t.contour()


def charbonnier_sol():
    """Sacs, panier et tas de charbon de bois."""
    t = Toile(120, 60, None, 48); charbons(t, 26, 0, 44, 5, 46); charbons(t, 26, -5, 28, 6, 26)
    for i, (x, y) in enumerate(((-38, -10), (-18, -11), (-44, 0), (-24, 1), (-4, 0))): sac(t, x, y, 17, 20, None, 'brune' if i % 2 else 'lin', i); charbons(t, x, y - 20, 13, i, 10)
    t.rect(6, -26, 20, -14, R['lin'][5]); t.rect(6, -26, 20, -26, R['bois'][3]); t.rect(9, -22, 17, -22, R['bois'][2]); t.rect(9, -19, 14, -19, R['bois'][2]); t.rect(13, -14, 13, -2, R['bois'][3]); return t.contour()


def grande_fontaine():
    """Fontaine du marché : bassin de basalte, vasque et flamme de cuivre."""
    t = Toile(160, 140, None, 112); e = lambda a, b, y: (t.X / a) ** 2 + ((t.Y - y) / b) ** 2 < 1
    m = e(66, 25, -2) | e(66, 25, -14) | t.boite(-65, -14, 65, -2); an = np.arcsin(np.clip(t.X / 67, -1, 1)) * 10; lig = (t.Y - np.round(np.sqrt(np.clip(1 - (t.X / 67) ** 2, 0, 1)) * 24).astype(int)); t.peindre(m, tons('basalte', np.clip(.56 - t.X / 66 * .22 + (alea(np.floor(an).astype(int), lig // 6, 3) - .5) * .22 - ((np.mod(an, 1) < .07) | (lig % 6 == 0)) * .16, 0, .99)))
    t.peindre(e(66, 25, -15), tons('dalle', .80 - t.X / 66 * .14 - (np.mod(np.arctan2(t.Y + 15, t.X / 2.6) * 4.5, 1) < .06) * .2)); t.peindre(e(58, 20, -15), R['bain'][0]); b = e(58, 20, -13) & e(58, 20, -15); d = np.hypot(t.X, (t.Y + 15) * 2.7)
    t.peindre(b, tons('bain', np.clip(.52 + np.sin(d * .42 - 4 * np.pi * P) * .14 + (alea(t.X // 5, t.Y // 2, 3) - .5) * .22 - (t.X > 20) * .08, 0, .99))); br = b & (alea((t.X + 3 * int(P * 8)) // 4, t.Y, graine(4, 4)) > .955); t.peindre(br, R['bain'][5])
    mur_ardance(t, t.boite(-7, -56, 7, -14), 'basalte', 2); t.ombrer(t.boite(3, -56, 7, -14), .3); t.rect(-9, -20, 9, -15, R['basalte'][3])
    m = e(30, 10, -56) & (t.Y > -57) | (e(30, 9, -58)); t.peindre(m, tons('cuivre', np.clip(.55 - t.X / 60 - (t.Y + 58) * .03, 0, .99))); t.peindre(e(30, 9, -60), R['cuivre'][5]); t.peindre(e(27, 7, -60), tons('bain', .66 + .14 * np.sin(np.abs(t.X) * .5 - 4 * np.pi * P)))
    F = np.abs(t.X) - 9 * np.sin(np.clip((-60 - t.Y) / 34, 0, 1) * np.pi * .86 + .4); m = (F < 0) & (t.Y <= -60) & (t.Y >= -94); t.peindre(m, tons('or', np.clip(.66 - t.X / 22 + (np.abs(t.X - np.sin(t.Y / 5) * 2) < 1.2) * .2, 0, .99)))      # flamme dorée
    for x0 in (-29, -20, 20, 29, -8, 8):                   # filets d'eau
        y0, y1 = (-57, -14 + (abs(x0) < 25) * 6) if abs(x0) > 10 else (-51, -4); L = y1 - y0
        for y in range(y0, y1): c = (y - y0 - IMAGE * 2 + x0) % 8; t.pt(x0 + (x0 > 0) - (x0 < 0) if y > y0 + 6 else x0, y, R['bain'][5 if c < 3 else 4 if c < 6 else 3]); (c < 4) and t.pt(x0 + (x0 < 0), y, R['bain'][4])
        q = (IMAGE + x0) % 8; [t.pt(x0 + s * (1 + q // 2), y1 - 1 - (q % 4 < 2), R['bain'][5]) for s in (-1, 1)]
    return t.contour()


def pigeon(g=0, vue=1):
    t = Toile(17, 15, 8, 12); q = deg(('8a90a4', 'a8a0a4', 'c8b8a8')[g % 3]); b = (IMAGE + g * 3) % 16 < 5; m = ell(t, 0, -4, 5, 3.2); t.peindre(m, tons(q, .62 - (t.Y + 4) * .08)); t.rect(-7, -4, -5, -3, q[1]); y = -7 + 5 * b
    t.rect(3, min(y, -5), 4, -4, deg('4a8a7a')[3]); t.rect(3, y - 1, 5, y + 1, q[3]); t.pt(6, y, R['or'][3]); t.pt(5, y, ENCRE); t.pt(-1, 0, deg('e07a5a')[3]); t.pt(1, 0, deg('e07a5a')[3]); t.contour()
    if vue < 0: t.a = t.a[:, ::-1].copy()
    return t


def grand_chien(c='b8804a'):
    t = Toile(48, 40, 24, 34); q = deg(c); s = int(round(float(onde(2)) * 2))
    for x in (-10, -7, 6, 9): t.rect(x, -9, x + 2, 0, q[2 if x in (-7, 6) else 3])
    m = ell(t, 0, -13, 13, 6); t.peindre(m, tons(q, .62 - (t.Y + 13) * .05)); boule(t, 13, -20, 5, c, False); t.rect(16, -20, 20, -17, q[4]); t.pt(20, -20, ENCRE); t.rect(14, -22, 14, -21, ENCRE); t.rect(8, -24, 10, -18, q[1]); t.ligne(-12, -16, -17, -23 + s, q[3], 3); t.rect(8, -16, 12, -15, R['rouge'][3]); return t.contour()


def assis(robe, cheveux, peau=0, dec=0.0, nattes=False):
    """Enfant assis en tailleur, vu de dos."""
    t = personne(robe, cheveux, peau, 'd', enfant=True, dec=dec, nattes=nattes); u = Toile(57, 70, 28, 60); k = t.a[:-5]; u.a[5:] = k; u.a[u.Y > -2] = 0; u.peindre(ell(u, 0, -2, 10, 3.6), deg(robe)[1]); u.peindre(ell(u, 0, -3, 9, 2.6), R['bois'][2]); return u.contour()


def conteur():
    """Vieux conteur assis sur une caisse, luth sur les genoux."""
    t = personne('5a4a7a', 'd8d0c8', 0, 'f', True, None, 'turban', 'c87a2c', 'avant', None, .3, barbe=True); u = Toile(70, 74, None, 62); bois_tex(u, u.boite(-13, -13, 13, 0), 'bois', 3, 5, False, .5); u.rect(-13, -14, 13, -13, R['bois'][5]); u.coller(t, 0, -5)
    y = -20 + int(float(onde(1, .3)) < 0); m = ell(u, -5, y, 8, 6); u.peindre(m, tons(deg('c8843a'), .66 - (u.X + 5) * .03)); u.peindre(ell(u, -5, y, 2.4, 2.2), ENCRE); u.ligne(2, y - 2, 19, y - 9, R['bois'][2], 3); u.ligne(-9, y, 18, y - 9, R['lin'][4]); s = int(round(float(onde(4)))); u.rect(-6, y + s - 1, -4, y + s + 1, deg(PEAUX[0])[4]); u.rect(13, y - 8, 15, y - 6, deg(PEAUX[0])[4]); return u.contour()


# ---------------- la garnison ----------------
def soldat_a(vue='f', grade='lance', dec=0.0, cheveux='432a26', peau=1, pas=0, bras='bas', femme=False, objet=None):
    """Soldat de l'Empire : casque doré, tunique rouge, plastron d'acier à flamme d'or.
    grade : lance, enseigne (porte la bannière), officier (cape, panache blanc, pas de lance), repos (mains libres). vue : f, d, p, q comme personne()."""
    if vue == 'q': t = soldat_a('p', grade, dec, cheveux, peau, pas, bras, femme, objet); t.a = t.a[:, ::-1].copy(); return t
    F = R['ardoise']; O = R['or']; prof = vue == 'p'; l = 4 if prof else 6; u = personne('9c3430', cheveux, peau, vue, bras=bras, objet='lance' if grade == 'lance' else objet, coiffe='casque', dec=dec, pas=pas, nattes=femme and vue != 'f')
    t = Toile(90, 104, None, 92); t.coller(u, 0, 0); C = deg('8a2430')
    if grade == 'lance': x = l + 4; t.rect(x - 2, -61, x + 3, -57, F[2]); [t.rect(x - i, -68 + j, x + 1 + i, -68 + j, F[5]) for j, i in enumerate((0, 0, 1, 1, 2, 2, 2, 1, 1))]; t.rect(x + 1, -66, x + 1, -60, F[3]); t.rect(x - 2, -61, x - 2, -57, F[5]); t.rect(x - 1, -59, x + 2, -57, O[4])      # fer de lance
    if vue == 'd':                                         # de dos : cape ou dossière
        if grade == 'officier': k = np.clip((t.Y + 26) / 22, 0, 1); q = (np.abs(t.X) <= 6 + k * 3) & (t.Y >= -25) & (t.Y <= -4); drap(t, q, '8a2430', t.X + .0, .16, .56, .9); t.peindre(q & (t.Y == -4), O[4])
        else: t.rect(-4, -22, 4, -13, F[3]); t.rect(-4, -22, -3, -13, F[4]); t.rect(-4, -18, 4, -17, R['bois'][2])
    else:
        a, b = (-2, 4) if prof else (-4, 4); t.rect(a, -21, b, -14, F[4]); t.rect(a, -21, a + 1, -14, F[5]); t.rect(b, -21, b, -14, F[2]); c = 2 if prof else 0; t.rect(c - 1, -18, c + 1, -16, O[4]); t.rect(c, -20, c, -19, O[5]); t.rect(a, -13, b, -13, O[3])
        if prof and bras == 'bas': t.rect(-2, -21, 0, -13, deg('9c3430')[2]); t.rect(-3, -23, 1, -20, F[5]); t.rect(-2, -12, 0, -10, deg(PEAUX[peau])[3])
        elif not prof: [t.rect(x, -23, x + 3, -20, F[5 if x < 0 else 3]) for x in (-9, 6)]
        if grade == 'officier' and prof: t.peindre(t.poly([(-4, -23), (-1, -23), (-3, -4), (-10, -4)]), C[3]); t.ligne(-10, -4, -4, -4, O[4], 1)
        elif grade == 'officier': t.rect(-9, -20, -8, -5, C[3]); t.rect(8, -20, 9, -5, C[2]); t.rect(-9, -4, -8, -4, O[4]); t.rect(8, -4, 9, -4, O[4])
    if grade == 'officier': t.rect(-3, -47, 3, -43, R['lin'][5]); t.rect(-1, -43, 1, -40, R['lin'][3])
    if grade == 'enseigne':                                # bannière au bout d'une hampe
        x = l + 4; t.rect(x, -84, x + 1, 0, R['bois'][3]); t.rect(x, -84, x, 0, R['bois'][4]); t.rect(x - 1, -88, x + 2, -84, O[4]); dx = x - 3 - t.X; de = np.round(onde(1, -dx / 26 + dec) * np.clip(dx / 20, 0, 1) * 2).astype(int); y = t.Y - de
        q = (dx >= 0) & (dx <= 24) & (y >= -82) & (y <= -62) & (np.abs(y + 72) >= (dx - 17) * 1.3 - 0); t.peindre(q, tons('rouge', np.clip(.56 + onde(1, -dx / 26 + dec) * .14 - (y + 72) * .006, 0, .99))); t.peindre(q & ((y == -82) | (y == -62)), O[4]); t.rect(x - 3, -83, x, -83, O[3]); t.peindre(q & (np.hypot((dx - 9) * 1.3, y + 70) < 4.5), O[4]); t.peindre(q & (np.abs(dx - 9) < 1.5) & (y <= -72) & (y >= -78), O[5])
    return t.contour()


def cavalier(vers=-1):
    """Officière à cheval, tournée vers la gauche (vers = -1) ou la droite (1)."""
    from forges_ardance import cheval
    t = Toile(130, 130, None, 116); t.coller(cheval('5a3a34', '2e1c26'), 0, 0); u = soldat_a('p', 'officier', .3, '7a4a34', 0, bras='avant', femme=True); u.a = u.a[:, ::-1].copy(); u.a[u.Y > -9] = 0; t.coller(u, 2, -37); t.rect(-3, -48, 2, -31, deg('432a26')[2]); t.rect(-3, -48, -2, -31, deg('432a26')[3]); t.rect(-6, -32, 2, -29, ENCRE)
    if vers > 0: t.a = t.a[:, ::-1].copy()
    return t.contour()
