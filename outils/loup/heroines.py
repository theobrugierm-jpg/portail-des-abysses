"""Lisa à l'arc et Elodie à la hache, petites et vues de trois quarts dos, en garde vers la droite. Toile 72x64, sol à y = 60.
Couleurs reprises de leurs sprites de forme 1. Usage : python3 heroines.py lisa.png elodie.png"""
import sys
from pinceau import Toile, rampe, hx

NOIR = hx('1c1018')
PEAU = rampe('5a2420 a04c3c d07e5c f2aa80 fbd0a8 ffe4c4')
CUIR = rampe('24121a 3e221c 5e3624 84502e ac7440 d09a5a')
OR = rampe('4a2408 9a5a10 d89020 f8c838 fff0a0 ffffe0')
ACIER = rampe('22242e 4a5264 76849a a6b6c6 d6e2ea ffffff')
BOIS = rampe('2c1614 54301c 7e4c26 a86e36 cc9650 e8be78')
LIN = rampe('4a3c44 8a7a7c b8aaa2 dcd2c2 f2ecdc ffffff')


def botte(t, x, y, d=1, haut=9):
    """Jambe nue puis botte ; (x, y) = milieu de la semelle, d = sens du pied."""
    t.masse(t.masque([(x - 3, y - haut - 1), (x + 3, y - haut - 1), (x + 3, y - 4), (x + 3 + 2 * d, y - 2), (x + 3 + 2 * d, y + 1), (x - 3, y + 1), (x - 3, y - 4)], doux=False), CUIR, 4, poil=0, biais=.04)
    t.trait([(x - 3, y - haut - 1), (x + 2, y - haut - 1)], CUIR[4]); t.trait([(x - 3, y), (x + 2 + 2 * d, y)], CUIR[0]); t.trait([(x - 2, y - 5), (x + 2, y - 5)], CUIR[1])


def lisa():
    t = Toile(72, 64); M = t.masque
    TISSU = rampe('06221e 0c3c30 156048 268a5a 52b468 96d880'); CHEV = rampe('1e0e0c 3a1c16 562f1e 774829 9c6636 c8965a')
    # bras gauche tendu vers l'arc (derrière le corps)
    t.masse(M([(34, 27), (43, 24), (53, 22), (54, 25), (46, 28), (36, 32)], doux=False), PEAU, 3, poil=0, biais=.1)
    t.masse(M([(44, 24), (51, 22), (52, 26), (45, 28)], doux=False), CUIR, 3, poil=0, biais=.05)
    # jambes en fente
    t.masse(M([(18, 40), (26, 40), (23, 51), (15, 51)], doux=False), PEAU, 4, poil=0)
    t.masse(M([(27, 40), (35, 40), (40, 50), (33, 51)], doux=False), PEAU, 4, poil=0)
    botte(t, 18, 59, 1); botte(t, 38, 57, 1)
    # jupe, corset, cape courte
    t.masse(M([(20, 34), (34, 34), (38, 43), (34, 45), (31, 43), (28, 46), (24, 43), (20, 46), (15, 43)], doux=False), TISSU, 6, 95, 3, .16)
    t.trait([(24, 38), (22, 43)], TISSU[1]); t.trait([(30, 37), (32, 42)], TISSU[1])
    t.masse(M([(21, 25), (35, 25), (34, 36), (21, 36)], doux=False), CUIR, 6, poil=0); t.trait([(21, 34), (33, 34)], CUIR[1]); t.trait([(21, 35), (33, 35)], OR[2]); t.pt(27, 35, OR[4])
    t.masse(M([(18, 23), (27, 20), (37, 23), (39, 29), (34, 32), (28, 31), (24, 36), (15, 35), (14, 29)]), TISSU, 7, 95, 6, .12, .02)
    # tête : oreille et joue tournées vers la cible
    t.masse(M([(27, 9), (37, 8), (40, 14), (39, 20), (34, 23), (28, 21)]), PEAU, 3, poil=0, biais=.22)
    t.trait([(33, 13), (33, 19)], PEAU[2]); t.trait([(34, 21), (37, 21)], PEAU[2])
    t.trait([(37, 14), (37, 16)], NOIR); t.trait([(38, 14), (38, 16)], hx('b8863e')); t.pt(38, 14, LIN[4]); t.trait([(37, 12), (39, 12)], CHEV[1])
    # cheveux longs, au vent vers l'arrière
    t.masse(M([(38, 5), (30, 1), (22, 3), (18, 9), (18, 17), (14, 23), (8, 27), (15, 29), (19, 33), (26, 32), (30, 26), (32, 18), (35, 12), (40, 10)],
              [[(17, 15), (6, 18), (17, 22)], [(17, 20), (2, 25), (14, 27)], [(14, 25), (4, 32), (18, 31)], [(16, 28), (13, 38), (22, 32)], [(22, 30), (22, 39), (28, 30)]]), CHEV, 9, 118, 5, .17, -.02)
    t.trait([(23, 7), (26, 5), (30, 5)], CHEV[5]); t.trait([(21, 10), (22, 8)], CHEV[5])
    for q in ([(28, 9), (26, 18), (21, 27)], [(33, 9), (30, 17), (27, 27)], [(22, 13), (20, 20), (13, 25)]): t.trait(q, CHEV[1])
    for q in ([(18, 21), (11, 23), (5, 25)], [(17, 26), (11, 29), (7, 31)], [(24, 28), (24, 33), (23, 37)], [(16, 16), (10, 17)]): t.trait(q, CHEV[4]); t.trait([(x, y + 1) for x, y in q], CHEV[3])
    # carquois en travers du dos, plumes des flèches
    t.masse(M([(16, 25), (21, 23), (29, 39), (24, 41)], doux=False), CUIR, 4, poil=0, biais=.08); t.trait([(17, 27), (22, 25)], OR[3]); t.trait([(23, 39), (28, 37)], OR[2])
    for x, y, c in ((10, 18, TISSU[4]), (14, 15, LIN[4]), (18, 16, TISSU[4])):
        t.aplat([(x - 1, y), (x + 3, y - 1), (x + 7, y + 6), (x + 4, y + 7)], NOIR); t.aplat([(x, y), (x + 3, y), (x + 6, y + 6), (x + 4, y + 7)], c)
        t.trait([(x + 1, y), (x + 4, y + 6)], LIN[2] if c == LIN[4] else TISSU[2]); t.trait([(x + 5, y + 7), (x + 6, y + 8)], BOIS[4])
    t.contour(NOIR)
    # arc bandé, corde et flèche encochée
    arc = [(47, 2), (51, 4), (54, 9), (56, 15), (56, 24), (55, 31), (52, 37), (48, 41), (45, 42)]
    b = Toile(72, 64); b.trait(arc, BOIS[3], 2); b.contour(NOIR); b.trait(arc, BOIS[4]); b.trait([(56, 18), (56, 25)], LIN[3], 2); b.trait([(47, 2), (49, 3)], TISSU[4]); b.trait([(46, 42), (48, 41)], TISSU[4])
    m = b.op; t.px[m] = b.px[m]; t.op |= m
    t.trait([(47, 3), (39, 22)], LIN[4]); t.trait([(46, 41), (39, 22)], LIN[4])
    t.trait([(38, 23), (62, 20)], NOIR); t.trait([(38, 22), (62, 19)], BOIS[5]); t.trait([(38, 21), (62, 18)], NOIR)
    t.aplat([(62, 15), (70, 18), (62, 22)], NOIR); t.aplat([(63, 17), (68, 18), (63, 21)], ACIER[4]); t.trait([(63, 18), (66, 18)], ACIER[5])
    # main gauche sur l'arc ; bras droit replié, coude haut
    t.aplat([(53, 20), (58, 20), (58, 25), (53, 25)], NOIR); t.aplat([(54, 21), (57, 21), (57, 24), (54, 24)], PEAU[4]); t.trait([(55, 23), (57, 23)], PEAU[2])
    c = Toile(72, 64); c.masse(c.masque([(22, 26), (27, 23), (39, 20), (42, 21), (41, 25), (33, 28), (26, 31)], doux=False), PEAU, 3, poil=0, biais=.1)
    c.masse(c.masque([(29, 24), (36, 21), (38, 25), (31, 29)], doux=False), CUIR, 3, poil=0, biais=.1); c.trait([(39, 23), (41, 23)], PEAU[2]); c.masse(c.masque([(21, 26), (25, 23), (29, 25), (29, 30), (23, 32)], doux=False), TISSU, 4, poil=0, biais=.12); c.contour(NOIR); m = c.op; t.px[m] = c.px[m]; t.op |= m
    return t


def elodie():
    t = Toile(72, 64); M = t.masque
    TISSU = rampe('16280e 2c4a16 477420 6ca02c 98c844 cce878'); CHEV = rampe('0e0c18 1a1828 2a2a42 414462 666c90 a0a8c8')
    # grande hache levée
    h = Toile(72, 64); m = [(39, 39), (54, 9)]; h.trait(m, BOIS[2], 2); h.trait([(39, 39), (54, 9)], BOIS[4])
    h.masse(h.masque([(50, 8), (55, 3), (63, 3), (69, 9), (69, 18), (64, 21), (62, 15), (57, 15), (52, 13)], doux=False), ACIER, 6, poil=0, biais=-.02, trait=None)
    h.trait([(63, 3), (68, 9), (68, 17), (64, 19)], ACIER[5]); h.trait([(61, 5), (65, 9), (65, 16)], ACIER[2]); h.aplat([(48, 6), (52, 4), (54, 9), (51, 12)], ACIER[2]); h.trait([(49, 6), (51, 5)], ACIER[4])
    h.trait([(52, 14), (55, 15)], OR[3]); h.trait([(51, 15), (54, 16)], OR[2]); h.contour(NOIR)
    # jambes écartées
    t.masse(M([(18, 42), (26, 42), (23, 52), (15, 52)], doux=False), PEAU, 4, poil=0)
    t.masse(M([(29, 42), (37, 42), (42, 51), (35, 52)], doux=False), PEAU, 4, poil=0)
    botte(t, 17, 60, 1, 8); botte(t, 40, 58, 1, 8)
    # bras du fond
    t.masse(M([(33, 27), (39, 29), (45, 25), (48, 27), (46, 31), (39, 35), (33, 33)], doux=False), PEAU, 3, poil=0)
    # jupe, corset, capuche rabattue
    t.masse(M([(19, 36), (36, 36), (41, 45), (37, 48), (33, 45), (29, 49), (25, 45), (20, 48), (14, 45)], doux=False), TISSU, 7, 95, 3, .16, .03)
    t.trait([(24, 40), (22, 45)], TISSU[1]); t.trait([(32, 40), (34, 44)], TISSU[1])
    t.masse(M([(20, 27), (37, 27), (36, 38), (20, 38)], doux=False), CUIR, 7, poil=0)
    for y in (31, 34): t.trait([(27, y), (30, y + 1)], LIN[3]); t.trait([(27, y + 1), (27, y + 1)], LIN[2])
    t.trait([(20, 37), (35, 37)], CUIR[1]); t.trait([(20, 38), (35, 38)], CUIR[4]); t.aplat([(31, 37), (34, 37), (34, 40), (31, 40)], OR[3])
    t.masse(M([(16, 26), (22, 21), (35, 21), (41, 25), (40, 30), (34, 31), (29, 33), (23, 32), (17, 32)]), TISSU, 6, 95, 6, .10, .06)
    # visage tourné vers le loup
    t.masse(M([(29, 9), (38, 8), (41, 14), (40, 21), (35, 24), (29, 22)]), PEAU, 3, poil=0, biais=.22)
    t.trait([(35, 13), (35, 20)], PEAU[2]); t.trait([(35, 22), (38, 22)], PEAU[2]); t.pt(37, 18, PEAU[2])
    t.trait([(38, 14), (38, 16)], NOIR); t.trait([(39, 14), (39, 16)], hx('9a6a2c')); t.pt(39, 14, LIN[4]); t.trait([(37, 12), (40, 13)], CHEV[1])
    # cheveux noirs ondulés aux épaules, anneau d'or
    t.masse(M([(39, 5), (31, 2), (22, 4), (18, 11), (18, 19), (15, 24), (17, 30), (24, 31), (31, 30), (34, 25), (34, 17), (36, 12), (41, 11)],
              [[(18, 15), (13, 17), (12, 21), (17, 23)], [(16, 23), (9, 25), (9, 30), (13, 29), (17, 28)], [(16, 27), (12, 33), (16, 35), (22, 31)], [(21, 29), (22, 36), (26, 35), (27, 30)], [(28, 29), (32, 34), (35, 32), (34, 26)]]), CHEV, 7, 100, 8, .20, -.12)
    for q in ([(19, 17), (17, 20), (19, 23), (16, 27)], [(23, 20), (21, 24), (23, 28)], [(28, 21), (27, 25), (29, 29)]): t.trait(q, CHEV[4]); t.trait([(x + 1, y + 1) for x, y in q], CHEV[1])
    t.trait([(22, 10), (24, 7), (28, 6), (32, 6)], CHEV[4]); t.trait([(24, 8), (27, 7)], CHEV[5]); t.trait([(20, 21), (18, 26)], CHEV[4])
    for q in ([(28, 9), (27, 18), (24, 27)], [(34, 9), (31, 18), (30, 27)]): t.trait(q, CHEV[1])
    t.trait([(15, 23), (18, 25)], OR[3], 2); t.pt(16, 23, OR[4])
    t.contour(NOIR)
    m = h.op; t.px[m] = h.px[m]; t.op |= m
    # mains sur le manche et bras proche
    for x, y in ((45, 24), (41, 32)):
        t.aplat([(x - 2, y - 2), (x + 5, y - 2), (x + 5, y + 4), (x - 2, y + 4)], NOIR); t.aplat([(x - 1, y - 1), (x + 4, y - 1), (x + 4, y + 3), (x - 1, y + 3)], PEAU[4]); t.trait([(x, y + 1), (x + 3, y + 1)], PEAU[2]); t.trait([(x - 1, y + 2), (x + 2, y + 2)], PEAU[3])
    c = Toile(72, 64); c.masse(c.masque([(19, 27), (25, 26), (31, 33), (41, 32), (42, 36), (31, 39), (24, 36)], doux=False), PEAU, 3, poil=0, biais=.08)
    c.masse(c.masque([(32, 32), (39, 31), (40, 37), (32, 39)], doux=False), CUIR, 3, poil=0, biais=.1); c.masse(c.masque([(18, 26), (25, 25), (28, 30), (21, 33)], doux=False), TISSU, 4, poil=0, biais=.1); c.contour(NOIR)
    m = c.op; t.px[m] = c.px[m]; t.op |= m
    return t


if __name__ == '__main__':
    lisa().image().save(sys.argv[1]); elodie().image().save(sys.argv[2])
