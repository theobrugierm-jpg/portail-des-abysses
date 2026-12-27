"""Le père d'Elodie, ancien soldat boiteux : portrait provisoire pour le prologue (en attente de l'avis de Théo).
Part de sprites validés : crâne de Tobie forme 1, corps de Robin forme 1 (sans son bâton), recolorés ; barbe, canne et attelle dessinées ici.
Usage : python3 outils/pere-elodie/pere_elodie.py -> outils/sprites-ia/pere-elodie.png et plateforme/img/persos/pere-elodie.png (x3)"""
import os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.join(ICI, '..', '..'); SPR = os.path.join(ICI, '..', 'sprites-ia')
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
de = lambda p: '%02x%02x%02x' % p[:3]
# cheveux roux de Tobie -> brun qui grisonne
CHEVEUX = {'7c2410': '2e2226', 'b23e16': '4a3a38', 'e2601e': '66544e', 'f27a2a': '85746a', 'ffa040': 'b4a698', 'e88a10': '6e4a26'}
# habits de Robin -> laine et cuir de forestier
ECHARPE = {'e0b828': '9a4a38', 'b08a10': '6a2c2a', 'fff070': 'd8a45c'}
GILET = {'342456': '26331f', '4c3878': '3a4c2a', '6a54a0': '55693a'}
MANTEAU = {'f2ead8': '9a7450', 'ded2bf': '7e5a3c', 'b8ac90': '5e4030', '8a7e66': '4a3028'}
LIN = {'ded2bf': 'cfc4b0', '9a8469': '8f8074', 'f2ead8': 'e8dfcc', 'b8ac90': 'a89a88'}
BARBE = {'1': '2e2226', '2': '66544e', '3': '948478', '4': 'c4b8a8'}
BARBE_LIGNES = (18, {30: '1', 31: '2'}), (19, {30: '2', 31: '2', 32: '3', 34: '1', 35: '2', 36: '2'}), \
    (20, {29: '2', 30: '2', 31: '3', 32: '3', 33: '4', 34: '3', 35: '3', 36: '2'}), \
    (21, {29: '1', 30: '2', 31: '3', 32: '4', 33: '4', 34: '3', 35: '2', 36: '1'}), \
    (22, {30: '1', 31: '2', 32: '3', 33: '4', 34: '3', 35: '2', 36: '1'}), (23, {31: '1', 32: '2', 33: '3', 34: '2', 35: '1'}), (24, {32: '1', 33: '2', 34: '1'})


def pere():
    robin, tobie = (Image.open(f'{SPR}/{n}-f1.png').convert('RGBA') for n in ('robin', 'tobie'))
    im = Image.new('RGBA', (64, 64))
    for y in range(22, 64):
        for x in range(64):
            p = robin.getpixel((x, y))
            if not p[3]: continue
            main = 41 <= x <= 47 and 38 <= y <= 41
            if x >= 41 and y < 42 and not main: continue            # le bâton devient une canne : rien au-dessus de la main
            if y >= 37 and x < 25: continue                        # pan de l'écharpe
            c = de(p)
            if y >= 37 and x < 38: c = MANTEAU.get(c, c)
            elif 37 <= y and x < 41 and c in ('b8ac90', '8a7e66') : c = MANTEAU[c]
            else: c = LIN.get(c, c)
            c = GILET.get(c, ECHARPE.get(c, c)); im.putpixel((x, y), hx(c))
    # canne : pommeau au-dessus de la main
    for y, x0, s in ((35, 41, '.aaaa.'), (36, 40, 'aojjoa'), (37, 41, 'aaaaaa')):
        for i, q in enumerate(s):
            if q != '.': im.putpixel((x0 + i, y), hx({'a': '1e0e0c', 'o': '945a34', 'j': 'b87a48'}[q]))
    # main gauche, au bout de la manche
    for y, s in ((37, 'aqsa'), (38, 'aqsa'), (39, '.aa.')):
        for i, q in enumerate(s):
            if q != '.': im.putpixel((21 + i, y), hx({'a': '38201e', 'q': 'c86a52', 's': 'f8d2ae'}[q]))
    # attelle de la jambe raide
    for y in (54, 57):
        for x in range(25, 30): im.putpixel((x, y), hx('8c9098' if x < 28 else '4c4c58'))
    # tête
    for y in range(8, 22):
        for x in range(24, 42):
            p = tobie.getpixel((x, y))
            if p[3]: im.putpixel((x, y), hx(CHEVEUX.get(de(p), de(p))))
    for y, l in BARBE_LIGNES:
        for x, q in l.items(): im.putpixel((x, y), hx(BARBE[q]))
    im.putpixel((34, 21), hx('4a3a38'))
    return im


if __name__ == '__main__':
    s = pere(); s.save(f'{SPR}/pere-elodie.png'); s.resize((192, 192), Image.NEAREST).save(f'{RACINE}/plateforme/img/persos/pere-elodie.png')
