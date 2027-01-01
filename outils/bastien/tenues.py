"""Bastien, l'artisan, meilleur ami de Théo le pêcheur : lignée validée par Théo le 01/01/2027.
Forme 1 : le poseur de clôtures (proposition B de bastien.py). Forme 2 : tenue de combat 3, gambison écru et tabard bleu marine à l'épi doré,
lance à croc de monstre, bouclier taillé dans un fond de tonneau. Les tenues 1 (cuir) et 2 (écailles) n'ont pas été retenues.
Usage : python3 outils/bastien/tenues.py -> outils/sprites-ia/bastien-f1, -f2, -attente, bastien-pieces/ et lance-bastien.png
        python3 outils/bastien/tenues.py dossier -> les trois tenues proposées. Puis relancer outils/pieces/decouper_sprites.py"""
import os, sys
import bastien as B
from bastien import Image, N, R, L, T, g, forme, membre, point, decale, CUIR, BRONZE, OLIVE, LIN, ARDOISE, BRUN, SOMBRE, ACIER, TERRE, IVOIRE
FORET = R('12241c 24483a 3c6e48 68985a a8c480')     # écailles
MARINE = R('0a1026 17244a 243864 42598a')           # tenue 3, retenue par Théo le 01/01/2027 en bleu marine
OCRE = R('4c2c10 94601c d09838 f0cc70')
ECRU = R('5c4c44 a8987c d8ccac f4ecd4')
CAPUCHE = """
...aa.........aa...
..abba.......abcba.
.abbccbaaaaabbccdba
.abcbccccbbccccddca
..abccbbccccddccba.
...aabccbbccccbaa..
.....aabbccbaa.....
.......aaaaa.......
"""
ECHARPE = """
..abbccccccba.
.abccddddcccba
.abbccccddccba
..aabbbbccbaa.
....aabcba....
.....abcdba...
.....abccba...
......abcba...
......a.a.a...
"""
EPI = """
...b...
..bab..
b..a..b
bb.a.bb
.bbabb.
b..a..b
bb.a.bb
.bbabb.
...a...
...a...
"""
EPAULIERE = """
...aaaaaa..
.aabccddcaa
abbccddddca
abaaaaaaaba
.abccddcca.
.abaaaaaba.
..abccdca..
...aaaaa...
"""
ceinture = lambda im: (g(im, 20, 36, 'qQjjJJjjjjJQq\nqQQjjjjjjjQQq\nqqqqqqqqqqqqq', dict(zip('qQjJ', CUIR))), B.boucle(im))
def lames(x, y, k): return CUIR[max(1, k - 1)] if y % 4 == 3 else CUIR[min(3, k + 1)] if y % 4 == 0 and x > 24 else None
def matelas(x, y, k): return ECRU[max(1, k - 1)] if x % 4 == 1 else ECRU[1] if y % 5 == 2 and x % 4 == 3 else None


def fond_bouclier(im, r):
    """Peint le bois du bouclier, veines gardées."""
    p = im.load()
    for x in range(N):
        for y in range(N):
            if p[x, y] in B.BOIS[1:]: p[x, y] = r(x, y)[B.BOIS.index(p[x, y])]


def piece(quoi, t):
    im = Image.new('RGBA', (N, N))
    if quoi == 'dos':
        if t == 1: forme(im, [(18, 25), (28, 25), (20, 37), (13, 34)], OLIVE, sombre=.5)
        if t == 2: forme(im, [(17, 26), (33, 26), (25, 48), (22, 59), (14, 61), (7, 58), (10, 38)], R('0e1c1c 1e3632 2c5046 447260'), plis=(((18, 34), (12, 59)), ((22, 34), (18, 59))), sombre=.3, clair=.6)
        if t == 2:
            p = im.load()
            for x in range(N):
                ys = [y for y in range(N) if p[x, y][3]]
                if ys and ys[-1] > 50: p[x, ys[-1] - 1] = BRONZE[2 if x > 12 else 1]
    elif quoi == 'jambes':
        B.jambes_elancees(im, {1: ARDOISE, 2: BRUN, 3: TERRE}[t], {1: CUIR, 2: SOMBRE, 3: SOMBRE}[t])
        if t == 1:
            for x in (18, 32): g(im, x, 50, '.aaa.\nabcca\nabdca\nabcca\n.aba.\n.aca.\n..a..', dict(zip('abcd', SOMBRE)))
        if t == 2:
            for x in (17, 31): g(im, x, 49, '..aa.\n.adca\nacebca\n.adca\n..aa.', dict(a=FORET[0], b=BRONZE[1], c=BRONZE[2], d=FORET[3], e=BRONZE[3]))
        if t == 3:                                             # bandes molletières
            for x, y in [(x, y) for x in range(14, 40) for y in (52, 54, 56)]:
                if im.getpixel((x, y))[3] and im.getpixel((x, y)) != SOMBRE[0]: point(im, ECRU[1 if x % 14 < 5 else 2], (x, y))
    elif quoi == 'buste':
        if t == 1:
            forme(im, [(20, 37), (34, 37), (37, 48), (31, 46), (28, 49), (23, 46), (17, 48)], OLIVE, plis=(((23, 40), (21, 46)), ((28, 40), (28, 48)), ((32, 40), (33, 46))))
            forme(im, B.TORSE_2, CUIR, motif=lames)
            for i in range(15): point(im, SOMBRE[2], (20 + i, 25 + i * 11 // 14)); point(im, SOMBRE[0], (20 + i, 26 + i * 11 // 14))      # baudrier
        if t == 2:
            for pts, cy in (([(20, 37), (34, 37), (37, 49), (31, 48), (27, 51), (23, 48), (17, 49)], 39), (B.TORSE_2, 24)):
                c = Image.new('RGBA', (N, N)); forme(c, pts, FORET[:4]); L.fines(c, lambda x, y: FORET, 28, 9, cy)
                if cy == 39: L.lisere(c)
                im.alpha_composite(c)
            for x in range(21, 34):
                y = 34 - abs(x - 27) // 2; point(im, BRONZE[1 if x < 23 else 3 if 25 < x < 30 else 2], (x, y))
        if t == 3:
            forme(im, [(20, 37), (34, 37), (37, 47), (17, 47)], ECRU, motif=matelas); forme(im, B.TORSE_2, ECRU, motif=matelas)
            forme(im, [(22, 24), (32, 24), (32, 38), (34, 51), (28, 53), (21, 51), (22, 38)], MARINE, plis=(((24, 40), (23, 50)), ((30, 40), (31, 51))), sombre=.25, clair=.7)
            for x in range(22, 34): point(im, OCRE[2 if x > 24 else 1], (x, 51 + (25 < x < 30) - (x < 23 or x > 32)))
            g(im, 24, 41, EPI, dict(a=OCRE[2], b=OCRE[3]))
        ceinture(im)
    elif quoi == 'bras_loin':
        manche = {1: LIN, 2: FORET[:4], 3: ECRU}[t]
        h = Image.new('RGBA', (N, N)); membre(h, [(33, 28, 3.2), (38, 34.4, 2.9)], manche)
        if t == 2: L.fines(h, lambda x, y: FORET, 36, 6)
        if t == 3:
            for x, y in [(x, y) for x in range(30, 42) for y in range(24, 38)]:
                if h.getpixel((x, y)) in ECRU[2:] and (x + y) % 4 == 0: point(h, ECRU[1], (x, y))
        membre(im, [(39.5, 35, 2.4), (45, 35.5, 2.1)], CUIR if t != 3 else ACIER[:4]); im.alpha_composite(h); point(im, BRONZE[2] if t != 3 else CUIR[1], (42, 34), (42, 35), (42, 36))
    elif quoi == 'bras_pres':
        membre(im, [(19, 28, 3.3), (14.5, 34.5, 2.9)], {1: LIN, 2: FORET[:4], 3: ECRU}[t])
        if t == 2: L.fines(im, lambda x, y: FORET, 17, 6)
    elif quoi == 'dessus':
        if t == 1: g(im, 12, 24, EPAULIERE, dict(zip('abcd', CUIR)))
        if t == 2: g(im, 12, 24, B.EPAULE, dict(zip('abcdefg', FORET[:4] + BRONZE[1:])))
        if t == 3: g(im, 12, 24, EPAULIERE, dict(zip('abcd', ACIER[:4])))
        c = Image.new('RGBA', (N, N)); B.bouclier(c, 12, 41, 10.6)
        if t == 2: fond_bouclier(c, lambda x, y: FORET)
        if t == 3: fond_bouclier(c, lambda x, y: MARINE if (x < 12) == (y < 41) else ECRU)
        im.alpha_composite(c)
    elif quoi == 'col':
        if t == 1: g(im, 18, 22, CAPUCHE, dict(zip('abcd', OLIVE)))
        if t == 2: g(im, 21, 23, '.abccddccba.\nabcddddccdba\n.aabbccbbaa.\n...aaaaaa...', dict(zip('abcd', BRONZE)))
        if t == 3: g(im, 20, 23, ECHARPE, dict(zip('abcd', OCRE)))
    elif quoi == 'arme' and t == 3: B.lance(im, 'A', prise=MARINE)
    else: im = B.couche(quoi, 'B', 2)
    return im


def dessine(t, souffle=0):
    im = Image.new('RGBA', (N, N))
    for c in B.ORDRE:
        dy = (-B.MONTE['B'] if c not in ('arme', 'jambes') else 0) + (souffle if c in ('tete', 'col') else 0) + (c == 'tete')
        im.alpha_composite(decale(piece(c, t), dy))
    return im


def attente(f):
    """Respiration, 4 images de 0,2 s : la tête et le col descendent d'un pixel."""
    p = Image.new('RGBA', (4 * N, N))
    for i, s in enumerate((0, 1, 1, 0)): p.paste(B.dessine('B', 1, s) if f == 1 else dessine(3, s), (i * N, 0))
    return p


def retenu(d):
    os.makedirs(os.path.join(d, 'bastien-pieces'), exist_ok=True); ici = lambda *n: os.path.join(d, *n)
    for f, im in ((1, B.dessine('B', 1)), (2, dessine(3))): im.save(ici('bastien-f%d.png' % f)); attente(f).save(ici('bastien-f%d-attente.png' % f))
    lance = Image.new('RGBA', (N, N)); B.lance(lance, 'A', (3, 60), (60, 3), 1.55, MARINE); lance.save(ici('lance-bastien.png'))
    for n, c in (('tete', 'tete'), ('pieu', 'arme'), ('gilet', 'buste'), ('jambes', 'jambes')): B.couche(c, 'B', 1).save(ici('bastien-pieces', n + '.png'))
    b = B.couche('bras_pres', 'B', 1); b.paste((0, 0, 0, 0), (0, 0, N, 38)); b.save(ici('bastien-pieces', 'marteau.png'))
    for n, c in (('tabard', 'buste'), ('foulard', 'col'), ('jambes', 'jambes')): piece(c, 3).save(ici('bastien-pieces', 'f2-%s.png' % n))
    h = Image.new('RGBA', (N, N)); B.bouclier(h, 12, 41, 10.6); fond_bouclier(h, lambda x, y: MARINE if (x < 12) == (y < 41) else ECRU); h.save(ici('bastien-pieces', 'f2-bouclier.png'))
    e = Image.new('RGBA', (N, N)); g(e, 12, 24, EPAULIERE, dict(zip('abcd', ACIER[:4]))); e.save(ici('bastien-pieces', 'f2-epauliere.png'))


if __name__ == '__main__':
    if len(sys.argv) < 2: retenu(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sprites-ia'))
    else:
        for t in (1, 2, 3): dessine(t).save(os.path.join(sys.argv[1], 'bastien-tenue%d.png' % t))
