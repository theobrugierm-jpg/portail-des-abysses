"""Découpe nos propres sprites (nouvelle DA) en pièces réutilisables pour la bibliothèque.

Sources (nos assets) :
  - Tobie : généré par Théo sur sprite-ai.art (SVG 64×64), déposé en PNG dans outils/sprites-ia/tobie-ia.png
  - Lisa et Elodie : sprites validés outils/sprites-ia/{lisa,elodie}-f1..f4.png (générés puis retouchés par nous)

Méthode :
  - forme de base (F1, ou Tobie) : découpe à la main, pièce par pièce (rectangles + couleurs gardées) ;
  - formes 2 à 4 : on ne garde que ce qui CHANGE par rapport à la forme précédente
    (cape, dorures, diadème, épaulière, haches, armure, aura), car une forme plus rare ajoute des pièces.
Toutes les pièces sont enregistrées tournées vers la droite (Tobie regarde à gauche : il est retourné).

Écrit pieces/nos-sprites/<perso>/<nom>.png, la liste « nos_sprites » de pieces/catalogue.json
et la planche de contrôle pieces/nos-sprites/planche.png.
Usage (depuis la racine du dépôt) : python3 outils/pieces/decouper_sprites.py
"""
import json, os
from PIL import Image, ImageDraw

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPR = os.path.join(RACINE, 'outils', 'sprites-ia')
SORTIE = os.path.join(RACINE, 'pieces', 'nos-sprites')

# Couleurs de contour / encre : gardées seulement si elles touchent un pixel gardé de la pièce.
ENCRES = {'0b0907', '0f0d0c', '0b0705', '070504', '1c1a1d', '26232a', '3d030c', '290f25', '44212c', '1e0e0c', '180c10', '140909', '041a18', '060608', '16141c', '101a08',
          '1c0e08', '0e141c', '141c26', '120a08', '1e1610', '2a2634', '2d1208', '38201e', '2a1a08', '5a3a10'}

# --- Matières de chaque sprite (couleurs hexadécimales) -----------------------------
T = {  # Tobie
    'cheveux': ['c22949', '991f37', '7a1b30'],
    'peau': ['f8c39c', 'aa6d4b'],
    'echarpe': ['c33e06', 'e57d14', 'f5ad2d'],
    'lin': ['ded2bf', '9a8469'],
    'bois': ['6b482d', '8c613d', '523425'],
    'pantalon': ['623f4a'],
}
L = {  # Lisa (F1 à F4)
    'cheveux': ['46241a', '74442a', '643828', '945a34', 'a46c3c', 'd8a464', 'c48a4c'],
    'peau': ['fde4cc', 'f4a07c', 'c86a52', '7a3428'],
    'yeux': ['2a1610', '5e3818', 'c08a3c'],  # noisette (20/12/2026)
    'vert': ['26884a', '105c3c', '08362a', '3c9a4a', '0e6a3a', '66bc58'],
}
E = {  # Elodie (F1 à F4)
    'cheveux': ['16141c', '2a2634', '3f3953', '6e6686', '463e54', '221e2d', '1f192d', '211c30'],
    'peau': ['f8d2ae', 'fde4cc', 'f4a07c', 'c86a52', '7a3428'],
    'vert': ['263c12', '6c9634', '44661e', 'acd060', '172d03', '1a2d08', '101a08'],
    'cuir': ['643828', '945a34', '3e1d11', '7a4a24', '5a3018', 'c88a48', 'c48a4c', '2d1208'],
}


def charger_svg(svg, png=None):
    """SVG de sprite-ai.art (rectangles 1 px) -> image 64x64 (et PNG à côté si `png`)."""
    import re
    im = Image.new('RGBA', (64, 64)); p = im.load()
    for x, y, w, h, f in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="#([0-9A-Fa-f]{6})"',
                                    open(svg, encoding='utf-8').read()):
        for i in range(int(w)):
            for j in range(int(h)):
                p[int(x) + i, int(y) + j] = tuple(int(f[k:k + 2], 16) for k in (0, 2, 4)) + (255,)
    if png: im.save(png)
    return im


def charger_tobie():
    """Tobie : PNG tiré du SVG de Théo (rectangles 1 px)."""
    import re
    svg = os.path.join(SPR, 'tobie-ia.svg')
    im = Image.new('RGBA', (64, 64)); p = im.load()
    for x, y, w, h, f in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="#([0-9A-Fa-f]{6})"',
                                    open(svg, encoding='utf-8').read()):
        for i in range(int(w)):
            for j in range(int(h)):
                p[int(x) + i, int(y) + j] = tuple(int(f[k:k + 2], 16) for k in (0, 2, 4)) + (255,)
    im.save(os.path.join(SPR, 'tobie-ia.png'))
    return im


def hexa(px):
    return '%02x%02x%02x' % px[:3]


def couper(im, rects, garder=None, exclure=None, encre=True):
    """Pièce = pixels dans les rectangles (x0, y0, x1, y1 inclus), filtrés par couleur.
    garder : couleurs autorisées (None = toutes) ; exclure : couleurs refusées ;
    encre : ajoute les pixels de contour qui touchent la pièce (dans les rectangles)."""
    W, H = im.size; p = im.load(); pris = set()
    dans = lambda x, y: any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in rects)
    for (x0, y0, x1, y1) in rects:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if not (0 <= x < W and 0 <= y < H) or p[x, y][3] == 0: continue
                c = hexa(p[x, y])
                if exclure and c in exclure: continue
                if garder is None or c in garder: pris.add((x, y))
    if encre and garder is not None:
        for (x0, y0, x1, y1) in rects:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if (x, y) in pris or not (0 <= x < W and 0 <= y < H) or p[x, y][3] == 0: continue
                    if hexa(p[x, y]) in ENCRES and any((x + dx, y + dy) in pris for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                        pris.add((x, y))
    return pris


def difference(im, avant, rect=(0, 0, 63, 63)):
    """Pixels qui changent entre la forme précédente et celle-ci (= ce que la forme ajoute)."""
    a, b = avant.load(), im.load(); pris = set()
    for y in range(rect[1], rect[3] + 1):
        for x in range(rect[0], rect[2] + 1):
            if b[x, y][3] and b[x, y] != a[x, y]: pris.add((x, y))
    return pris


def image_de(im, pris, flip=False):
    xs = [x for x, _ in pris]; ys = [y for _, y in pris]
    x0, y0 = min(xs), min(ys); w, h = max(xs) - x0 + 1, max(ys) - y0 + 1
    out = Image.new('RGBA', (w, h)); p = im.load(); o = out.load()
    for x, y in pris: o[x - x0, y - y0] = p[x, y]
    return out.transpose(Image.FLIP_LEFT_RIGHT) if flip else out, (x0, y0)


def u(*grp):
    s = set()
    for g in grp: s |= set(g)
    return s


def definitions():
    tob = charger_tobie()
    ouvre = lambda n: Image.open(os.path.join(SPR, n + '.png')).convert('RGBA')
    lisa = [ouvre('lisa-f%d' % i) for i in (1, 2, 3, 4)]
    elo = [ouvre('elodie-f%d' % i) for i in (1, 2, 3, 4)]
    P = []  # (perso, nom, famille, usage, forme, image source, pixels, retourner)

    def ajoute(perso, nom, famille, usage, forme, im, pris, flip=False):
        if pris: P.append((perso, nom, famille, usage, forme, im, pris, flip))

    # ---------------- Tobie (regarde à gauche : retourné) ----------------
    ajoute('tobie', 'tobie_cheveux_pointes', 'cheveux', 'Cheveux rouges en pointes, mèches vers l\'arrière', 'base', tob,
           couper(tob, [(23, 2, 43, 14)], T['cheveux']), True)
    ajoute('tobie', 'tobie_visage', 'visage', 'Visage de trois quarts, yeux sous la frange, sans bouche', 'base', tob,
           couper(tob, [(27, 10, 37, 19)], exclure=set(T['cheveux']) | set(T['echarpe'])), True)
    ajoute('tobie', 'tobie_echarpe_col', 'tissus', 'Écharpe orange nouée au cou', 'base', tob,
           couper(tob, [(27, 17, 42, 25)], T['echarpe']), True)
    ajoute('tobie', 'tobie_echarpe_pan', 'tissus', 'Pan d\'écharpe flottant derrière la hanche', 'base', tob,
           couper(tob, [(40, 32, 49, 48)], T['echarpe']), True)
    ajoute('tobie', 'tobie_plastron_planches', 'armure', 'Plastron de planches et de lin, clous et cordes', 'base', tob,
           couper(tob, [(26, 20, 43, 36)], u(T['lin'], T['bois'])), True)
    ajoute('tobie', 'tobie_epee_bois_braise', 'armes', 'Épée d\'entraînement en bois, braises au bout', 'base', tob,
           couper(tob, [(14, 34, 28, 47)], exclure={'623f4a'}), True)
    ajoute('tobie', 'tobie_main', 'mains', 'Main nue serrée (poing)', 'base', tob,
           couper(tob, [(35, 35, 40, 40)], T['peau']), True)
    ajoute('tobie', 'tobie_ceinture_marteau', 'accessoires', 'Ceinture et maillet accroché à la hanche', 'base', tob,
           couper(tob, [(26, 33, 42, 39)], u(T['lin'], T['bois'], ['f5ad2d'])), True)
    ajoute('tobie', 'tobie_jambes', 'jambes', 'Pantalon sombre, jambes écartées en garde', 'base', tob,
           couper(tob, [(28, 38, 42, 53)], T['pantalon']), True)
    ajoute('tobie', 'tobie_bottes', 'pieds', 'Paire de bottes de cuir (avant et arrière)', 'base', tob,
           couper(tob, [(25, 52, 42, 63)], u(T['bois'], T['lin'], T['pantalon'])), True)

    # ---------------- Lisa F1 (regarde à droite) ----------------
    l1 = lisa[0]
    ajoute('lisa', 'lisa_cheveux_longs', 'cheveux', 'Longs cheveux châtains lâchés, mèches qui retombent vers l\'arrière', 'F1', l1,
           couper(l1, [(12, 10, 46, 22), (12, 23, 33, 42)], L['cheveux']))
    ajoute('lisa', 'lisa_visage', 'visage', 'Visage de trois quarts, yeux noisette, sans bouche', 'F1', l1,
           couper(l1, [(34, 17, 45, 26)], u(L['peau'], L['yeux'])))
    ajoute('lisa', 'lisa_tunique', 'tissus', 'Tunique verte ceinturée de chasseuse', 'F1', l1,
           couper(l1, [(30, 27, 46, 52)], L['vert']))
    ajoute('lisa', 'lisa_arc', 'armes', 'Arc court en bois tenu bras tendu', 'F1', l1,
           couper(l1, [(44, 25, 54, 52)], exclure=set(L['vert'])))
    ajoute('lisa', 'lisa_bottes', 'pieds', 'Paire de bottes de cuir hautes', 'F1', l1,
           couper(l1, [(26, 50, 47, 61)], exclure=set(L['vert']) | {'fde4cc', 'f4a07c'}))
    # Lignée de cendre du 29/12/2026 (outils/lisa/) : sprites entiers, pièces de tenue des formes 2 à 4, arcs en objet
    plein = lambda c: {(x, y) for y in range(c.height) for x in range(c.width) if c.getpixel((x, y))[3]}
    for i, titre in enumerate(('chasseuse', 'pisteuse', 'archère de cendre', "Flèche d'Erigne")):
        ajoute('lisa', 'lisa_f%d_complet' % (i + 1), 'personnages', 'Lisa, %s (forme %d), sprite entier' % (titre, i + 1), 'F%d' % (i + 1), lisa[i], plein(lisa[i]))
    for nom, fam, usage in (
            ('f2-foulard', 'tissus', 'Foulard vert de pisteuse'),
            ('f2-epauliere', 'armure', 'Épaulière de cuir'),
            ('f2-tunique', 'tissus', 'Pans de tunique verte rallongés'),
            ('f2-revers', 'pieds', 'Revers verts des bottes'),
            ('f2-cape', 'tissus', 'Longue cape de forêt au vent, pointes en cendre'),
            ('f3-fermoir', 'or', 'Fermoir doré à gemme verte'),
            ('f3-ceinture', 'or', 'Ceinture dorée à gemme verte'),
            ('f3-jupe', 'tissus', 'Jupe de feuilles'),
            ('f3-epaulieres', 'armure', "Épaulières en bois d'if cerclées d'or"),
            ('f3-revers', 'pieds', "Revers d'or et de feuilles des bottes"),
            ('f3-lierre', 'accessoires', 'Lierre des bottes'),
            ('f3-diademe', 'coiffes', 'Diadème fin à gemme verte'),
            ('f3-cape', 'tissus', "Longue cape gagnée par la cendre, ourlée de braise"),
            ('f4-plastron', 'armure', 'Plastron de bois sombre à grande gemme'),
            ('f4-ceinture', 'or', 'Large ceinture dorée à gemme'),
            ('f4-jupe', 'tissus', "Jupe de feuilles de cendre à pointes d'or"),
            ('f4-epaulieres', 'armure', 'Épaulières de bois brûlé et de feuilles de cendre'),
            ('f4-brassard', 'armure', 'Brassard doré'),
            ('f4-jambieres', 'armure', 'Jambières de bois brûlé à rune de braise'),
            ('f4-couronne', 'coiffes', 'Couronne de laurier de cendre sur bandeau doré'),
            ('f4-cape', 'tissus', 'Grande cape de cendre brodée de runes de braise')):
        c = ouvre('lisa-pieces/' + nom)
        ajoute('lisa', 'lisa_' + nom.replace('-', '_'), fam, usage, nom[:2].upper(), c, plein(c))
    for i, usage in enumerate(('arc de chasse en frêne', "bois d'if, bouts brûlés, feuilles fanées", "veines de braise, bagues d'or",
                               'bois brûlé qui se fend en éclats de braise, corde de feu')):
        c = ouvre('arc-lisa-f%d' % (i + 1))
        ajoute('lisa', 'arc_lisa_f%d' % (i + 1), 'armes', 'Arc de Lisa, palier %d : %s (objet 64×64)' % (i + 1, usage), 'objet 64', c, plein(c))

    # ---------------- Elodie F1 (regarde à droite) ----------------
    e1 = elo[0]
    ajoute('elodie', 'elodie_cheveux_carre', 'cheveux', 'Cheveux noirs aux épaules, frange, couette nouée', 'F1', e1,
           couper(e1, [(22, 14, 46, 36)], E['cheveux'] + ['060608', '8c4a00', 'ffc818', 'fff4b4', 'd88000']))
    ajoute('elodie', 'elodie_visage', 'visage', 'Visage rond de trois quarts, yeux bruns, sans bouche', 'F1', e1,
           couper(e1, [(32, 18, 44, 28)], E['peau'] + ['2d1208', '3e1d11', '643828', '945a34', 'c48a4c']))
    ajoute('elodie', 'elodie_robe', 'tissus', 'Robe verte ceinturée aux genoux', 'F1', e1,
           couper(e1, [(26, 29, 47, 54)], E['vert']))
    ajoute('elodie', 'elodie_ceinture_bandouliere', 'accessoires', 'Bandoulière et ceinture de cuir à boucle dorée', 'F1', e1,
           couper(e1, [(33, 30, 48, 45)], E['cuir'] + ['ffc818', 'fff4b4', '8c4a00', 'd88000']))
    ajoute('elodie', 'elodie_hachette', 'armes', 'Hachette de fermière tenue main basse', 'F1', e1,
           couper(e1, [(47, 30, 58, 52)], exclure=set(E['vert'])))
    ajoute('elodie', 'elodie_bras_mains', 'mains', 'Bras nus et mains (avant et arrière)', 'F1', e1,
           couper(e1, [(28, 37, 50, 52)], E['peau']))
    ajoute('elodie', 'elodie_bottes', 'pieds', 'Paire de bottes de cuir trapues', 'F1', e1,
           couper(e1, [(26, 52, 46, 61)], E['cuir'] + ['38201e', '180c10']))
    # Ajouts des formes suivantes
    ajoute('elodie', 'elodie_epauliere_cuir', 'armure', 'Épaulière de cuir à rivets (forme 2)', 'F2', elo[1],
           difference(elo[1], elo[0], (38, 26, 48, 34)))
    ajoute('elodie', 'elodie_hache_fendage', 'armes', 'Hache de fendage, fer large (forme 2)', 'F2', elo[1],
           difference(elo[1], elo[0], (46, 22, 63, 52)))
    ajoute('elodie', 'elodie_armure_acier', 'armure', 'Plastron d\'acier à arête, épaulière, tassettes, genouillères, dorures (forme 3)', 'F3', elo[2],
           difference(elo[2], elo[1], (26, 26, 48, 63)))
    ajoute('elodie', 'elodie_hache_lame_montagne', 'armes', 'Grande hache « lame-montagne » à manche cerclé d\'or (formes 3-4)', 'F3', elo[2],
           difference(elo[2], elo[1], (46, 0, 63, 63)))
    aura_e = {'fff0b0', 'ffbe50', 'ff9a30', 'ffb040', 'ffc848', 'e88a10'}
    d4 = difference(elo[3], elo[2]); p4 = elo[3].load()
    hors_aura = lambda r: {q for q in d4 if hexa(p4[q]) not in aura_e and r[0] <= q[0] <= r[2] and r[1] <= q[1] <= r[3]}
    ajoute('elodie', 'elodie_aura_terre', 'effets', 'Aura de Terre dorée (forme 4)', 'F4', elo[3],
           {q for q in d4 if hexa(p4[q]) in aura_e})
    ajoute('elodie', 'elodie_hache_pierre', 'armes', 'Grande hache de pierre aux runes d\'ambre (forme 4)', 'F4', elo[3],
           hors_aura((46, 0, 63, 29)) | hors_aura((46, 30, 53, 63)))
    ajoute('elodie', 'elodie_armure_bronze', 'armure', 'Plastron de bronze sombre, gemme d\'ambre et filigrane (forme 4)', 'F4', elo[3], hors_aura((26, 26, 45, 63)))
    ajoute('elodie', 'elodie_pierres_flottantes', 'effets', 'Pierres flottantes autour du personnage (forme 4)', 'F4', elo[3],
           {q for q in hors_aura((0, 0, 63, 63)) if q[0] < 26 or (q[0] > 53 and q[1] > 29)})
    # ---------------- 3 exemples générés par Théo (regardent à gauche : retournés) ----------------
    EX = os.path.join(SPR, 'exemples')
    co = charger_svg(os.path.join(EX, 'jeune-homme-combat.svg'), os.path.join(EX, 'jeune-homme-combat.png'))
    a1 = charger_svg(os.path.join(EX, 'jeune-homme-armure.svg'), os.path.join(EX, 'jeune-homme-armure.png'))
    a2 = charger_svg(os.path.join(EX, 'jeune-homme-armure-feu.svg'), os.path.join(EX, 'jeune-homme-armure-feu.png'))
    C = {'cheveux': ['5b2d04', 'a7561a', '864203'], 'peau': ['f6d7be', 'c47e5a', 'da9775'],
         'rouge': ['4d0311', '7e061b'], 'or': ['c78507'], 'acier': ['8a878f', '474343', 'f2f2fa', '786059', '2e252a']}
    A = {'cheveux': ['ad6211', 'da8734', '5f311d', '8e4d07', '70412a', '995e42'], 'peau': ['f3ddca', 'd0b9b0'],
         'rouge': ['3f061b', '961039'], 'or': ['da8734', 'ad6211', '8e4d07'],
         'acier': ['272a35', '676b71', '4a4c51', '3a3e46', '868686', 'd0b9b0']}
    F = {'cheveux': ['8a4e10', 'f5ba19', 'e5620b'], 'peau': ['e2c0b7', 'b78b78', '483b39'],
         'rouge': ['650c1d', 'b64450', '8f1f31', '3d030c'], 'acier': ['504f59', '2e292e', '26232a', '1c1a1d', '6a696f'],
         'feu': ['e5620b', 'f5ba19']}
    ex = lambda nom, fam, usage, im, pris: ajoute('exemples', nom, fam, usage, 'exemple', im, pris, True)
    # combat
    ex('ex_combat_cheveux', 'cheveux', 'Cheveux roux en mèches, frange sur les yeux', co, couper(co, [(22, 1, 42, 16)], C['cheveux']))
    ex('ex_combat_visage', 'visage', 'Visage de trois quarts sous la frange', co, couper(co, [(25, 8, 38, 17)], C['peau'] + ['0b0907', 'f2f2fa']))
    ex('ex_combat_plastron', 'armure', 'Plastron d\'acier sur veste sombre, col rouge', co, couper(co, [(29, 16, 42, 32)], C['acier'] + C['rouge']))
    ex('ex_combat_epauliere', 'armure', 'Épaulière d\'acier arrondie', co, couper(co, [(24, 18, 30, 24)], C['acier']))
    ex('ex_combat_bras_poing', 'mains', 'Bras gainé d\'acier et poing nu', co, couper(co, [(19, 24, 30, 44)], C['acier'] + C['peau']))
    ex('ex_combat_tunique', 'tissus', 'Pan de tunique rouge bordé d\'or', co, couper(co, [(27, 32, 40, 52)], C['rouge'] + C['or']))
    ex('ex_combat_cape', 'tissus', 'Pan de cape rouge étroit, derrière', co, couper(co, [(41, 26, 47, 52)], C['rouge']))
    ex('ex_combat_bottes', 'pieds', 'Paire de bottes sombres, appui large', co, couper(co, [(19, 52, 42, 63)], ['2e252a', '474343', '786059']))
    # armure
    ex('ex_armure_cheveux', 'cheveux', 'Cheveux roux courts, mèches claires', a1, couper(a1, [(28, 1, 41, 12)], A['cheveux']))
    ex('ex_armure_visage', 'visage', 'Visage de trois quarts, menton fin', a1, couper(a1, [(30, 6, 39, 14)], A['peau'] + ['0b0705', '5f311d']))
    ex('ex_armure_plastron', 'armure', 'Plastron d\'acier et col rouge', a1, couper(a1, [(28, 13, 40, 28)], A['acier'] + A['rouge']))
    ex('ex_armure_epauliere_or', 'armure', 'Épaulière d\'acier à liseré cuivré', a1, couper(a1, [(39, 14, 48, 30)], A['acier'] + A['or']))
    ex('ex_armure_tassettes', 'armure', 'Tunique rouge, ceinture et tassettes cuivrées', a1, couper(a1, [(28, 28, 44, 42)], A['rouge'] + A['or'] + ['70412a', '5f311d']))
    ex('ex_armure_genouilleres', 'armure', 'Jambières d\'acier et genouillères cuivrées', a1, couper(a1, [(26, 40, 45, 60)], A['acier'] + A['or']))
    ex('ex_armure_epee_longue', 'armes', 'Épée longue tenue basse, pointe au sol', a1, couper(a1, [(11, 36, 25, 58)], A['acier'] + ['d0b9b0', 'da8734', 'ad6211']))
    ex('ex_armure_cape', 'tissus', 'Cape rouge sombre tombante, derrière', a1, couper(a1, [(42, 26, 49, 60)], A['rouge']))
    ex('ex_armure_bottes', 'pieds', 'Paire de bottes d\'acier', a1, couper(a1, [(23, 56, 44, 63)], A['acier'] + ['d0b9b0', 'f3ddca']))
    # armure de feu
    ex('ex_feu_cheveux_bandeau', 'cheveux', 'Cheveux roux et bandeau doré', a2, couper(a2, [(27, 4, 38, 14)], F['cheveux']))
    ex('ex_feu_visage', 'visage', 'Visage de trois quarts, peau rosée', a2, couper(a2, [(29, 10, 37, 17)], F['peau'] + ['070504']))
    ex('ex_feu_main_flammes', 'effets', 'Main levée entourée de flammes', a2, couper(a2, [(6, 26, 21, 46)], exclure=set(F['rouge'])))
    ex('ex_feu_armure_buste', 'armure', 'Buste d\'acier sombre sur tunique rouge', a2, couper(a2, [(23, 15, 47, 33)], F['acier'] + F['rouge'] + F['peau']))
    ex('ex_feu_jupe_armure', 'tissus', 'Longue jupe d\'armure rouge fendue', a2, couper(a2, [(20, 32, 51, 56)], F['rouge']))
    ex('ex_feu_jambes_bottes', 'pieds', 'Jambes et bottes d\'acier sombre', a2, couper(a2, [(23, 42, 46, 61)], F['acier'] + ['b78b78']))
    # ---------------- Lignée validée de Tobie (outils/sprites-ia/tobie-f1..f4.png, regardent à droite) ----------------
    tf = [ouvre('tobie-f%d' % i) for i in (1, 2, 3, 4)]
    ROUGE = ['4a0c18', '7a1420', 'a81c2a', 'd03238', 'ec6a5a']; OR = ['6a3a08', 'a8680e', 'e0a020', 'f8d050', 'fff4b4']
    ACIER = ['262c38', '3e4858', '5e6c7e', '8c9cae', 'd4dee8']; BOTTE = ['120e14', '1e1a24', '2e2a36', '46404e', '6a6274']
    CUIR = ['2d1208', '46241a', '643828', '945a34', 'c48a4c']
    TETE = ['5a1a0c', '7c2410', 'b23e16', 'e2601e', 'f27a2a', 'ffa040', 'f8d2ae', 'c86a52', 'fff6e8', 'e88a10', '1e0e0c', '38201e']
    lt = lambda nom, fam, usage, forme, im, pris: ajoute('tobie', nom, fam, usage, forme, im, pris)
    lt('tobie_tete_cuivre', 'cheveux', 'Tête de Tobie : cheveux orange cuivré en mèches, œil ambre (toutes les formes)', 'F1', tf[0],
       couper(tf[0], [(18, 6, 44, 21)], TETE[:-2]))
    lt('tobie_cadet_tunique', 'tissus', 'Tunique rouge d\'académie : col montant, manche, basque bordée d\'or', 'F1', tf[0],
       couper(tf[0], [(10, 19, 40, 40)], ROUGE + OR[2:4]))
    lt('tobie_cadet_cuirasse', 'armure', 'Cuirasse légère réglementaire', 'F1', tf[0], couper(tf[0], [(29, 22, 40, 34)], ACIER))
    lt('tobie_epee_escrime', 'armes', 'Épée d\'escrime fine à garde en coquille dorée', 'F1', tf[0],
       couper(tf[0], [(28, 38, 60, 50)], [ACIER[2], ACIER[4]] + OR[1:4]))
    lt('tobie_carnet', 'accessoires', 'Carnet de cuir à la ceinture (fil rouge de Tobie, à toutes les formes)', 'F1', tf[0],
       couper(tf[0], [(36, 35, 39, 40)], CUIR + ['f0e6c8', OR[2]]))
    lt('tobie_cadet_bottes', 'pieds', 'Bottes noires montantes', 'F1', tf[0], couper(tf[0], [(18, 52, 44, 63)], BOTTE))
    lt('tobie_epee_ordonnance', 'armes', 'Épée d\'ordonnance tenue poing fermé, lame vers le bas (forme 2)', 'F2', tf[1],
       couper(tf[1], [(37, 36, 53, 63)], ACIER[1:] + [CUIR[2]]))
    lt('tobie_cape_longue_or', 'tissus', 'Longue cape rouge bordée d\'or (forme 3)', 'F3', tf[2],
       couper(tf[2], [(0, 14, 23, 63)], ROUGE + OR))
    p4 = tf[3].load()
    lt('tobie_cendrelame', 'armes', 'Cendrelame version C tenue en main : lame noircie qui rougeoie vers la pointe, garde dorée, flammes (forme 4)', 'F4', tf[3],
       {(x, y) for y in range(24, 50) for x in range(44, 64) if p4[x, y][3] == 255})
    lt('tobie_aura_feu', 'effets', 'Aura de feu en 2 couches transparentes (forme 4)', 'F4', tf[3],
       {(x, y) for y in range(64) for x in range(64) if 0 < p4[x, y][3] < 255})
    # ---------------- Cendrelame en objet 48x48 (dessinée d'après la forme 4, outils/sprites-ia/cendrelame-*.png) ----------------
    for etat, usage in (('endormie', 'Cendrelame 1re version (non retenue) endormie : runes qui couvent comme des braises (objet 48×48)'),
                        ('embrasee', 'Cendrelame 1re version (non retenue) embrasée : flammes et halo de chaleur (objet 48×48)')):
        c = ouvre('cendrelame-' + etat); pc = c.load()
        lt('cendrelame_' + etat, 'armes', usage, 'objet', c, {(x, y) for y in range(c.height) for x in range(c.width) if pc[x, y][3]})
    for etat, usage in (('endormie', 'Cendrelame 64×64 1re version (non retenue) endormie : 4 glyphes runiques, garde à embouts recourbés, fil d\'or'),
                        ('embrasee', 'Cendrelame 64×64 1re version (non retenue) embrasée : flammes hautes et halo de chaleur')):
        c = ouvre('cendrelame-64-' + etat); pc = c.load()
        lt('cendrelame64_' + etat, 'armes', usage, 'objet 64', c, {(x, y) for y in range(c.height) for x in range(c.width) if pc[x, y][3]})
    # Cendrelame : 6 versions fines en 64x64 (outils/sprites-ia/cendrelame-variantes/), C = version RETENUE par Théo
    VAR = {'C': 'RETENUE : lame fine noircie à la garde qui rougeoie vers la pointe, garde en ailes dorées',
           'A': 'variante A « lame d\'escrimeur » : acier poli étroit, gouttière noircie, quillons recourbés et anneau',
           'B': 'variante B « acier ondé » : acier forgé en couches, tranchants miroir, ligne de runes continue',
           'C1': 'variante C1 « fil de braise » : lame droite très fine, fil incandescent au cœur',
           'C2': 'variante C2 « braise veinée » : veines de lave ramifiées, croissant doré à la garde',
           'C3': 'variante C3 « flamme figée » : tranchant ondulé, grandes ailes et bague dorée'}
    for ver, txt in VAR.items():
        for etat in ('endormie', 'embrasee'):
            c = ouvre('cendrelame-variantes/%s-%s' % (ver, etat)); pc = c.load()
            lt('cendrelame_%s_%s' % (ver.lower(), etat), 'armes', 'Cendrelame 64×64 %s (%s)' % (txt, 'endormie' if etat == 'endormie' else 'embrasée'),
               'objet 64', c, {(x, y) for y in range(c.height) for x in range(c.width) if pc[x, y][3]})
    # ---------------- Lance inrunée de Théo le pêcheur (Salvène), objet 48x48 (outils/sprites-ia/lance-theo-*.png) ----------------
    for fich, nom, usage in (
            ('lance-theo-trident-endormie', 'lance_trident_endormie', 'Lance-trident de Salvène endormie : pointe en feuille, 2 dents à barbillon, hampe de bois flotté (objet 48×48)'),
            ('lance-theo-trident-eveillee', 'lance_trident_eveillee', 'Lance-trident éveillée : runes cyan, ruban d\'eau et gouttes (objet 48×48)'),
            ('lance-theo-endormie', 'lance_theo_endormie', 'Lance de Théo (retenue) endormie : longue pointe en feuille, 2 ailerons à barbillon, hampe sculptée, poignée de cuir bleu, gland et coquillage (objet 48×48)'),
            ('lance-theo-eveillee', 'lance_theo_eveillee', 'Lance de Théo (retenue) éveillée : rainure de la hampe en runes cyan, ruban d\'eau, gouttes (objet 48×48)'),
            ('lance-theo-64-endormie', 'lance_theo64_endormie', 'Lance de Théo 64×64 (sprite original) endormie : arête, glyphes gravés, 3 bagues de nacre, perle, 2 coquillages'),
            ('lance-theo-64-eveillee', 'lance_theo64_eveillee', 'Lance de Théo 64×64 (sprite original) éveillée : hampe et runes cyan, eau en spirale')):
        c = ouvre(fich); pc = c.load()
        ajoute('theo', nom, 'armes', usage, 'objet', c, {(x, y) for y in range(c.height) for x in range(c.width) if pc[x, y][3]})
    # ---------------- Sprites entiers (toutes les formes) de Lisa, Elodie et Tobie ----------------
    tout = lambda c, q: {(x, y) for y in range(c.height) for x in range(c.width) if q[x, y][3]}
    for perso, imgs, noms in (('lisa', lisa, ('chasseuse', 'pisteuse', 'archère de cendre', 'Flèche d\'Erigne')),
                              ('elodie', elo, ('fermière', 'bûcheronne', 'gardienne du Bosquet', 'Cœur-de-Roc'))):
        for i, (c, n) in enumerate(zip(imgs, noms), 1):
            ajoute(perso, '%s_f%d_complet' % (perso, i), 'personnages', '%s, %s (sprite entier, forme %d)' % (perso.capitalize(), n, i), 'F%d' % i, c, tout(c, c.load()))
    for i, n in enumerate(('cadet d\'Ardance', 'soldat de ligne', 'officier', 'porteur de Cendrelame'), 1):
        c = ouvre('tobie-f%d' % i)
        ajoute('tobie', 'tobie_f%d_complet' % i, 'personnages', 'Tobie, %s (sprite entier, forme %d)' % (n, i), 'F%d' % i, c, tout(c, c.load()))
    # ---------------- Ormond de Haute-Roche v5 (16/12, refait sur la base de Tobie F3), regarde à droite ----------------
    o1, o2 = ouvre('ormond-f1'), ouvre('ormond-f2')
    O_BLEU = ['1a2234', '28344c', '3a4a68', '566a8c', '8296b4']
    O_FOUR = ['3a3028', '5e5040', '847260', 'a8967e', 'cabca4']
    O_PIERRE = ['2e2c2a', '4a4640', '6a645a', '8e8676', 'b4ac98']
    O_BARBE = ['3a3a42', '5e5e68', '8a8a94', 'b4b4bc', 'dcdce2']
    O_PEAU = ['fde6cc', 'f8d2ae', 'e0a880', 'c86a52', 'f3ddca', 'b8604a', '6a7e98', '38201e']
    O_CUIR = ['2d1208', '46241a', '643828', '945a34', 'c48a4c']
    O_OR = ['6a3a08', 'a8680e', 'e0a020', 'f8d050', 'fff4b4']
    O_PANT = ['1e1a20', '2e2830', '423a44', '5a5060']
    ajoute('ormond', 'ormond_f1_complet', 'personnages', 'Ormond de Haute-Roche (forme de base), sprite entier', 'F1', o1, tout(o1, o1.load()))
    ajoute('ormond', 'ormond_f2_complet', 'personnages', 'Ormond, Seigneur des Cimes (forme évoluée), sprite entier', 'F2', o2, tout(o2, o2.load()))
    ajoute('ormond', 'ormond_tete_chauve_barbe', 'visage', 'Tête chauve, couronne grise, barbe courte, moustache tombante, cicatrice', 'F1', o1,
           couper(o1, [(18, 0, 34, 14)], O_PEAU + O_BARBE))
    ajoute('ormond', 'ormond_col_fourrure', 'tissus', 'Large col de fourrure de seigneur', 'F1', o1, couper(o1, [(19, 12, 33, 16)], O_FOUR))
    ajoute('ormond', 'ormond_manteau_bleu', 'tissus', 'Manteau bleu ardoise à galons d\'or, long pan derrière', 'F1', o1,
           couper(o1, [(10, 14, 42, 60)], O_BLEU + ['e0a020', 'a8680e', 'fff4b4', 'f8d050']))
    ajoute('ormond', 'ormond_epauliere_pierre', 'armure', 'Épaulière de pierre fissurée, liseré d\'or', 'F1', o1,
           couper(o1, [(31, 12, 41, 20)], O_PIERRE + ['e0a020']))
    ajoute('ormond', 'ormond_epauliere_arriere', 'armure', 'Épaulière arrière en pierre ronde', 'F1', o1, couper(o1, [(15, 13, 24, 23)], O_PIERRE))
    ajoute('ormond', 'ormond_marteau_dos', 'armes', 'Marteau de pierre cerclé de fer porté dans le dos', 'F1', o1,
           couper(o1, [(10, 2, 21, 12), (16, 9, 24, 14)], O_PIERRE + O_CUIR + ['4a4c51', '868686', 'e0a020']))
    ajoute('ormond', 'ormond_chaine_pendentif', 'accessoires', 'Chaîne de charge en V et pendentif vert de la Montagne', 'F1', o1,
           couper(o1, [(24, 15, 34, 23)], ['e0a020', 'f8d050', 'a8680e', '4a7a5a', '6aa078', '2e5a40']))
    ajoute('ormond', 'ormond_pourpoint_cuir', 'armure', 'Pourpoint de cuir sous le manteau', 'F1', o1, couper(o1, [(24, 16, 34, 27)], O_CUIR))
    ajoute('ormond', 'ormond_avant_bras_poing', 'mains', 'Avant-bras nu et puissant, manche retroussée, poing serré', 'F1', o1,
           couper(o1, [(35, 28, 41, 42)], O_PEAU + ['8296b4', '566a8c']))
    ajoute('ormond', 'ormond_jambes_bottes', 'pieds', 'Pantalon sombre et hautes bottes de cuir', 'F1', o1, couper(o1, [(17, 40, 41, 63)], O_PANT + O_CUIR))
    d2 = difference(o2, o1); q2 = o2.load()
    AMB = {'8a4a08', 'e08a18', 'ffc040', 'fff0a0'}
    ajoute('ormond', 'ormond_runes_ambre', 'effets', 'Runes d\'ambre : épaulière, marteau, pendentif (forme évoluée)', 'F2', o2,
           {q for q in d2 if q2[q][3] == 255 and hexa(q2[q]) in AMB and q[1] < 25})
    ajoute('ormond', 'ormond_aura_terre', 'effets', 'Aura de terre et cailloux flottants à liseré d\'ambre (forme évoluée)', 'F2', o2,
           {q for q in d2 if q2[q][3] < 255 or (hexa(q2[q]) in set(O_PIERRE) | AMB | {'1e0e0c'} and (q[0] < 10 or q[0] > 46))})
    ajoute('ormond', 'ormond_galons_or', 'or', 'Galons d\'or sur le devant du manteau (forme évoluée)', 'F2', o2,
           {q for q in d2 if q2[q][3] == 255 and hexa(q2[q]) in ('e0a020', 'f8d050') and q[1] >= 28})
    # ---------------- Robin, le fromager : forme de base 64x64 et bâtons-fromage (outils/sprites-ia/robin-*.png) ----------------
    rb = ouvre('robin-f1'); pr = rb.load()
    tout = lambda c, q: {(x, y) for y in range(c.height) for x in range(c.width) if q[x, y][3]}
    ajoute('robin', 'robin_f1_complet', 'personnages', 'Robin, le fromager (forme de base) : gilet violet, foulard jaune, tablier, bâton-fromage', 'F1', rb, tout(rb, pr))
    # Robin F1 découpé pièce par pièce (regarde à droite)
    MEULE = {'8a6410', 'c8961c', 'f0c840', 'ffe070', 'fff6c0', 'e0a830', 'fff6a0', 'b8e0ff', 'ffffff'}
    R_CHEV = ['3a2416', '5a3a22', '7e5232', '9a6a40', 'b8864e']
    R_PEAU = ['f8d2ae', 'c86a52', 'a8503c']
    R_LIN = ['8a7e66', 'b8ac90', 'ded2bf', 'f2ead8']
    R_VIOLET = ['22163a', '342456', '4c3878', '6a54a0', '9080c8']
    ajoute('robin', 'robin_cheveux_volume', 'cheveux', 'Cheveux bruns courts avec du volume sur le dessus', 'F1', rb,
           couper(rb, [(24, 7, 37, 18)], R_CHEV, exclure=MEULE))
    ajoute('robin', 'robin_visage_moustache', 'visage', 'Visage de trois quarts, fine moustache brune, sans bouche', 'F1', rb,
           couper(rb, [(29, 13, 37, 22)], exclure=MEULE))
    ajoute('robin', 'robin_foulard_jaune', 'tissus', 'Foulard jaune (Foudre) noué au cou, pan qui tombe derrière', 'F1', rb,
           couper(rb, [(16, 18, 40, 28), (10, 28, 26, 50)], ['b08a10', 'e0b828', 'fff070']))
    ajoute('robin', 'robin_gilet_violet', 'tissus', 'Gilet violet sur chemise de lin, ceinture dorée', 'F1', rb,
           couper(rb, [(28, 24, 41, 37)], R_VIOLET + ['e0a020', 'f8d050']))
    ajoute('robin', 'robin_chemise_bras', 'tissus', 'Chemise de lin : manches, bras avant plié en avant', 'F1', rb,
           couper(rb, [(12, 20, 42, 36)], R_LIN))
    ajoute('robin', 'robin_main_poing', 'mains', 'Poing serré autour d\'un bâton', 'F1', rb,
           couper(rb, [(41, 37, 46, 42)], R_PEAU))
    ajoute('robin', 'robin_tablier', 'tissus', 'Tablier de fromager en lin, ourlet violet, cordon', 'F1', rb,
           couper(rb, [(21, 37, 39, 51)], R_LIN + R_VIOLET + ['e0a020']))
    ajoute('robin', 'robin_jambes_bottes', 'pieds', 'Pantalon brun et bottes de cuir', 'F1', rb,
           couper(rb, [(20, 51, 41, 63)], exclure={'3a2416', '5a3a20', '7a5230', '9a6a3c'}))
    # Formes 2 à 4 (lignée validée le 16/12) : sprite entier + ce que chaque forme ajoute
    rbs = [rb] + [ouvre('robin-f%d' % i) for i in (2, 3, 4)]
    for i, (nom, usage) in enumerate((('robin_f2_complet', 'Robin « Maître Croûtard » (Rare) : pèlerine violette, besace, boutons d\'or'),
                                      ('robin_f3_complet', 'Robin « affineur d\'orages » (Très rare) : diadème, longue cape, bâton-orbe gravé d\'or'),
                                      ('robin_f4_complet', 'Robin « le Grand Fromager » (Épique) : aura d\'orage, orbe chargé, golem de fromage')), 2):
        ajoute('robin', nom, 'personnages', usage, 'F%d' % i, rbs[i - 1], tout(rbs[i - 1], rbs[i - 1].load()))
    d2 = difference(rbs[1], rbs[0]); p2 = rbs[1].load()
    ajoute('robin', 'robin_pelerine', 'tissus', 'Pèlerine violette arrondie sur l\'épaule, galon d\'or (forme 2)', 'F2', rbs[1],
           {q for q in d2 if q[1] <= 32 and q[0] <= 27})
    ajoute('robin', 'robin_besace_fromage', 'accessoires', 'Besace de cuir à la hanche, part de fromage qui dépasse (forme 2)', 'F2', rbs[1],
           {q for q in d2 if q[1] > 32 and q[0] <= 28})
    d3 = difference(rbs[2], rbs[1]); p3 = rbs[2].load()
    ajoute('robin', 'robin_diademe_orage', 'coiffes', 'Diadème d\'or fin à pierre d\'orage bleu-blanche (forme 3)', 'F3', rbs[2],
           {q for q in d3 if 9 <= q[1] <= 14 and 24 <= q[0] <= 37})
    ajoute('robin', 'robin_cape_longue_or', 'tissus', 'Longue cape violette bordée d\'or (forme 3)', 'F3', rbs[2],
           {q for q in d3 if q[1] >= 22 and q[0] <= 27})
    ajoute('robin', 'robin_baton_orbe', 'armes', 'Bâton-orbe : meule entière dressée, griffes d\'or, manche gravé d\'or, halo (forme 3)', 'F3', rbs[2],
           {(x, y) for y in range(0, 62) for x in range(34, 60) if p3[x, y][3] and not (y > 12 and x < 42)})
    d4 = difference(rbs[3], rbs[2]); p4 = rbs[3].load()
    ajoute('robin', 'robin_golem_fromage', 'creatures', 'Petit golem de fromage, familier de Robin (forme 4)', 'F4', rbs[3],
           couper(rbs[3], [(0, 42, 16, 63)], ['8a6410', 'c8961c', 'f0c840', 'ffe070', 'fff6c0', 'fff6a0', 'b8e0ff']))
    ajoute('robin', 'robin_aura_orage', 'effets', 'Aura d\'orage jaune et bleue en halo, éclairs (forme 4)', 'F4', rbs[3],
           {q for q in d4 if p4[q][3] < 255})
    ajoute('robin', 'robin_diademe_pointes', 'coiffes', 'Diadème d\'or à pointes et pierre lumineuse (forme 4)', 'F4', rbs[3],
           couper(rbs[3], [(24, 8, 37, 14)], ['6a3a08', 'a8680e', 'e0a020', 'f8d050', 'fff4b4', 'b8e0ff', '4a7cc8', 'ffffff']))
    # Golems de fromage de Robin (16/12) : sprites entiers + pièces (tournés vers la droite)
    G_PATE = ['8a6410', 'c8961c', 'f0c840', 'ffe070', 'fff6c0']
    G_CROUTE = ['6a4410', 'a87018', 'd89a28', 'f0b840', 'f8d070']
    G_TOMME = ['5a4a30', '8a7650', 'b8a070', 'd8c498', 'f0e4c0']
    G_ECL = ['fff6a0', 'b8e0ff', 'ffffff']
    gl = [ouvre('robin-golem-%d' % i) for i in (1, 2, 3)]
    for i, (nom, usage) in enumerate((('crouti_complet', 'Crouti, le petit golem de fromage compagnon de Robin, qui a sa propre volonté (32×32)'),
                                      ('golem_moyen_complet', 'Golem moyen : tomme qui marche, part de fromage sur la tête (48×48)'),
                                      ('golem_gros_complet', 'Gros golem : meules empilées, bras de bleu, cœur d\'éclair (64×64)'))):
        ajoute('robin', nom, 'creatures', usage, 'golem', gl[i], tout(gl[i], gl[i].load()))
    g2, g3 = gl[1], gl[2]
    ajoute('robin', 'golem_moyen_corps_tomme', 'creatures', 'Corps de golem : tomme à croûte grise, pâte en ventre, yeux d\'orage', 'golem', g2,
           couper(g2, [(13, 14, 37, 40)], G_TOMME + G_PATE + G_ECL + ['2a1a08', '5a3a10']))
    ajoute('robin', 'golem_moyen_part_tete', 'creatures', 'Part de fromage posée sur la tête', 'golem', g2, couper(g2, [(16, 9, 33, 19)], G_PATE))
    ajoute('robin', 'golem_moyen_bras', 'creatures', 'Bras en rondelles de tomme (avant et arrière)', 'golem', g2, couper(g2, [(6, 21, 13, 33), (32, 26, 42, 36)], G_TOMME))
    ajoute('robin', 'golem_moyen_jambes', 'creatures', 'Jambes en petites meules orangées', 'golem', g2, couper(g2, [(13, 35, 34, 47)], G_CROUTE))
    ajoute('robin', 'golem_gros_torse_meule', 'creatures', 'Torse : grande meule entamée, cœur d\'éclair dans l\'entaille', 'golem', g3,
           couper(g3, [(10, 15, 50, 51)], G_CROUTE + G_PATE + G_ECL + ['3a2a10', '5a4010', '8a6418', 'a87a20', 'c89430']))
    ajoute('robin', 'golem_gros_tete_part', 'creatures', 'Tête : grosse part de fromage aux yeux d\'orage', 'golem', g3,
           couper(g3, [(18, 2, 45, 20)], G_PATE + G_ECL + ['5a3a10']))
    ajoute('robin', 'golem_gros_bras_bleu', 'creatures', 'Bras de bleu d\'Erigne veiné, poing en petite meule', 'golem', g3,
           couper(g3, [(45, 25, 61, 57)], ['2e3e60', 'c8c4b0', 'e4e0d0', 'f4f2e8', 'ffffff', '4a6a98'] + G_CROUTE))
    ajoute('robin', 'golem_gros_bras_tomme', 'creatures', 'Bras en bloc de tomme, poing en petite meule', 'golem', g3,
           couper(g3, [(3, 21, 16, 53)], G_TOMME + G_CROUTE))
    ajoute('robin', 'golem_gros_jambes', 'creatures', 'Jambes en blocs de tomme', 'golem', g3, couper(g3, [(15, 47, 46, 63)], G_TOMME))
    ajoute('robin', 'robin_baton_meule', 'armes', 'Bâton de Robin tenu en main : meule en volume entamée, virole de fer, étincelles', 'F1', rb,
           {(x, y) for y in range(0, 62) for x in range(40, 56) if pr[x, y][3]})
    for v, usage in (('V1b', 'Bâton-fromage RETENU : meule en volume dans l\'axe du bâton, virole de fer, poignée de cuir'),
                     ('V1', 'Bâton-fromage V1 : meule entamée en haut d\'un bâton noueux'),
                     ('V2', 'Bâton-fromage V2 « couteau de cave » : lame de couteau à fromage trouée qui embroche une part'),
                     ('V3', 'Bâton-fromage V3 « sceptre de la laiterie » : bâton violet à bagues de laiton, cage autour d\'une tomme qui crépite')):
        c = ouvre('robin-baton-' + v); pc = c.load()
        ajoute('robin', 'baton_fromage_' + v.lower(), 'armes', usage + ' (objet 64×64)', 'objet 64', c, tout(c, pc))
    # ---------------- Samson, frère de Tobie : 3 premières épées 64x64 (dessin : outils/samson/epee_samson.py) ----------------
    for v, nom, txt in (('A', 'aube', 'Épée « lame de l\'aube » : acier clair, runes d\'or sur émail rouge, garde en soleil levant'),
                        ('B', 'flamberge', 'Flamberge : lame rouge ondulée, runes d\'or, garde en flammes enroulées'),
                        ('C', 'fendue', 'Épée à lame fendue : acier bleu nuit ouvert au centre, garde en ailes d\'or et de fer')):
        for etat in ('endormie', 'eveillee'):
            c = ouvre('samson-epees/%s-%s' % (v, etat))
            ajoute('samson', 'epee_%s_%s' % (nom, etat), 'armes', '%s, %s (objet 64×64)' % (txt, etat.replace('eveillee', 'éveillée')), 'objet 64', c, tout(c, c.load()))
        for k, fam, usage in (('lame', 'armes', 'Lame seule'), ('garde', 'armes', 'Garde seule'), ('poignee', 'armes', 'Poignée et pommeau seuls'), ('flammes', 'effets', 'Flammes du tranchant')):
            c = ouvre('samson-epees/%s-piece-%s' % (v, k))
            ajoute('samson', 'epee_%s_%s' % (nom, k), fam, '%s (%s)' % (usage, txt.split(' : ')[0]), 'pièce', c, tout(c, c.load()))
    # Samson, version retenue : plates rouges, cape sombre, épée plantée (dessin : outils/samson/variantes.py)
    r1, r2 = ouvre('samson-f1'), ouvre('samson-f2'); a1, a2 = r1.load(), r2.load()
    S_OR = ['7a4408', 'b87414', 'e0a028', 'fcd45c', 'fff2b8']; S_RUNES = ['8a3410', 'd8641c', 'ff9a34', 'e5620b', 'f06818']
    R_PLATES = ['220a10', '42101a', '5e1620', '74202a', '86202a', 'a82c32', 'ac2c32', 'd04c44', 'ee8468', 'ffc8a4']; R_CAPE = ['2a2740', '423d5c', '625c82']
    ajoute('samson', 'samson_f1_complet', 'personnages', 'Samson, commandant d\'Ardance : plates rouges, épée plantée (sprite entier 96×96, forme de base)', 'F1', r1, tout(r1, a1))
    ajoute('samson', 'samson_f2_complet', 'personnages', 'Samson éveillé, armure et épée en flammes (sprite entier 96×96)', 'F2', r2, tout(r2, a2))
    ajoute('samson', 'samson_tete', 'visage', 'Tête rousse à mèches franches, épi dressé, yeux d\'ambre', 'F1', r1, couper(r1, [(22, 5, 47, 25)]))
    ajoute('samson', 'samson_foulard', 'tissus', 'Foulard sombre noué au col', 'F1', r1, couper(r1, [(28, 26, 42, 31)], R_CAPE, encre=False))
    ajoute('samson', 'samson_epauliere', 'armure', 'Épaulière de plates rouges à liseré d\'or et runes', 'F1', r1, couper(r1, [(23, 27, 32, 36)], R_PLATES + S_OR + S_RUNES, encre=False))
    ajoute('samson', 'samson_mains_epee_plantee', 'mains', 'Deux gantelets d\'acier refermés sur la fusée, avant-bras et coudières d\'or', 'F1', r1,
           couper(r1, [(23, 37, 32, 46), (33, 34, 41, 45), (42, 36, 49, 44)], ['12142a', '1f2233', '2f3650', '49526e', '6f7d9c', 'a4b2cc'] + S_OR + S_RUNES, encre=False))
    ajoute('samson', 'samson_jambieres', 'armure', 'Genouillères et grèves rouges cerclées d\'or, runes', 'F1', r1,
           couper(r1, [(26, 55, 33, 75), (24, 68, 33, 75), (40, 55, 46, 73), (40, 67, 50, 73)], R_PLATES + S_OR[1:] + S_RUNES, encre=False))
    ajoute('samson', 'samson_cape', 'tissus', 'Cape sombre ouverte, ourlet d\'or', 'F1', r1,
           couper(r1, [(18, 45, 54, 70)], R_CAPE, encre=False) | couper(r1, [(18, 63, 25, 70), (47, 58, 54, 68)], S_OR, encre=False))
    ajoute('samson', 'samson_epee_plantee', 'armes', 'Aubefendue plantée, pointe en bas, à l\'échelle du personnage', 'F1', r1,
           couper(r1, [(35, 49, 39, 77), (33, 47, 41, 48)], ['dce6f0', '8494b4', '49557a', '15131f', 'ec5040'] + S_OR + S_RUNES, encre=False))
    ajoute('samson', 'samson_feu_aura', 'effets', 'Feu et aura derrière le corps (forme éveillée)', 'F2', r2, {q for q in tout(r2, a2) if a1[q][3] == 0})
    # première version de Samson, en acier bleu nuit (dessin : outils/samson/samson.py)
    s1, s2 = ouvre('samson-acier-f1'), ouvre('samson-acier-f2'); p1, p2 = s1.load(), s2.load()
    S_ACIER = ['181926', '1f2233', '272b3e', '363c54', '49526e', '6f7d9c', '8f9dbb', 'ccd8e6']
    S_ROUGE = ['7a1420', 'a81c2a', 'd03238']
    ajoute('samson', 'samson_acier_f1_complet', 'personnages', 'Samson en acier bleu nuit, première version (sprite entier 96×96, forme de base)', 'F1', s1, tout(s1, p1))
    ajoute('samson', 'samson_acier_f2_complet', 'personnages', 'Samson en acier bleu nuit, première version éveillée (sprite entier 96×96)', 'F2', s2, tout(s2, p2))
    ajoute('samson', 'samson_acier_foulard', 'tissus', 'Foulard cramoisi noué au col', 'F1', s1, couper(s1, [(28, 26, 42, 31)], S_ROUGE, encre=False))
    ajoute('samson', 'samson_acier_epauliere_gantelet', 'armure', 'Bras baissé complet : épaulière, manche et gantelet à runes', 'F1', s1,
           couper(s1, [(24, 28, 33, 35), (24, 36, 30, 50)], S_ACIER + S_OR + S_RUNES, encre=False))
    ajoute('samson', 'samson_acier_plastron_ceinture', 'armure', 'Plastron bleu nuit à runes, filet et ceinture d\'or', 'F1', s1,
           couper(s1, [(32, 28, 43, 45)], S_ACIER + S_OR + S_RUNES))
    ajoute('samson', 'samson_acier_jambieres', 'armure', 'Genouillères et grèves bleu nuit cerclées d\'or, runes', 'F1', s1,
           couper(s1, [(26, 54, 33, 82), (39, 54, 46, 73), (39, 74, 50, 82)], S_ACIER + S_OR[1:] + S_RUNES, encre=False))
    ajoute('samson', 'samson_acier_cape', 'tissus', 'Cape cramoisie ouverte, ourlet d\'or', 'F1', s1,
           couper(s1, [(18, 46, 54, 74)], S_ROUGE, encre=False) | couper(s1, [(18, 68, 54, 74)], S_OR, encre=False))
    ajoute('samson', 'samson_acier_epee_en_main', 'armes', 'Lame fendue à l\'échelle du personnage, avec le poing', 'F1', s1, couper(s1, [(52, 8, 95, 54)]))
    ajoute('samson', 'samson_acier_feu_aura', 'effets', 'Feu et aura derrière le corps (forme éveillée)', 'F2', s2, {q for q in tout(s2, p2) if p1[q][3] == 0})
    # son épée en gros plan 128x128 (dessin : outils/samson/epee_samson_fine.py)
    for etat, txt in (('endormie', 'endormie'), ('eveillee', 'éveillée')):
        c = ouvre('samson-lame-fendue-' + etat)
        ajoute('samson', 'lame_fendue_' + etat, 'armes', 'Aubefendue, l\'épée de Samson, %s (gros plan 128×128)' % txt, 'objet 128', c, tout(c, c.load()))
    c = ouvre('samson-lame-fendue-endormie'); q = tout(c, c.load())
    garde = {(x, y) for x, y in q if x - y <= -62 or (x - y < -46 and abs(x + y - 127) > 13) or (x - y < -54 and abs(x + y - 127) > 8)}      # diagonale x - y ; les ailes débordent sur la lame
    ajoute('samson', 'lame_fendue_lame', 'armes', 'Lame d\'Aubefendue seule', 'pièce', c, q - garde)
    ajoute('samson', 'lame_fendue_garde_poignee', 'armes', 'Garde, poignée et pommeau d\'Aubefendue', 'pièce', c, garde)
    # ---------------- L'étranger (X), validé le 22/12/2026 (dessin : outils/etranger/etranger.py) ----------------
    for pose, txt in (('geste', 'main gantée levée'), ('clos', 'manteau refermé, mains cachées'), ('depart', 'il s\'en va, manteau au vent')):
        for fin, tete in (('', 'capuche mise'), ('-sans-capuche', 'tête nue')):
            c = ouvre('etranger-' + pose + fin)
            ajoute('etranger', 'etranger_%s%s_complet' % (pose, fin.replace('-', '_')), 'personnages', 'L\'étranger, %s, %s (sprite entier)' % (txt, tete + (', portrait du site' if pose == 'geste' and fin else '')), pose, c, tout(c, c.load()))
    for nom, fam, usage, forme in (
            ('tete_capuche', 'visage', 'Tête sous la capuche : cheveux noirs, yeux bleus', 'geste'),
            ('tete_nue', 'visage', 'Tête nue : cheveux noirs mi-longs, front dégagé, yeux bleus', 'tête nue'),
            ('capuche_rabattue', 'tissus', 'Capuche rabattue derrière la nuque, col montant', 'tête nue'),
            ('fermoir', 'accessoires', 'Fermoir d\'argent', 'geste'),
            ('pelerine', 'tissus', 'Pèlerine sombre à liseré violet', 'geste'),
            ('main_gantee', 'mains', 'Main gantée ouverte, levée', 'geste'),
            ('manche_large', 'tissus', 'Bras levé dans une large manche doublée de violet', 'geste'),
            ('manches_jointes', 'mains', 'Mains cachées dans les manches jointes', 'clos'),
            ('bras_baisse', 'mains', 'Bras le long du corps, large manche et main gantée', 'depart'),
            ('ceinture', 'accessoires', 'Ceinture violette nouée, boucle d\'argent', 'geste'),
            ('robe', 'tissus', 'Longue robe noire fendue, ourlet violet', 'geste'),
            ('manteau', 'tissus', 'Grand manteau noir et violet tombant aux chevilles', 'geste'),
            ('manteau_ferme', 'tissus', 'Manteau refermé, deux pans', 'clos'),
            ('manteau_vent', 'tissus', 'Manteau soulevé par le vent, doublure violette', 'depart'),
            ('bottes', 'pieds', 'Bottes de cuir noir', 'geste')):
        c = ouvre('etranger-pieces/' + nom); ajoute('etranger', 'etranger_' + nom, fam, usage, forme, c, tout(c, c.load()))
    # ---------------- Mâchefer, validé le 23/12/2026 (dessin : outils/machefer/) ----------------
    for pose, txt in (('assis', 'assis, calme, pose de base (64×64)'), ('dresse', 'dressé, il rugit (96×96)'), ('marche', 'en marche (96×96)'), ('endormi', 'endormi, runes en veilleuse (96×96)'),
                      ('gardien', 'gardien des Cimes, forme évoluée : crête de roche, plaque de pierre, runes ardentes, aura (96×96)')):
        c = ouvre('machefer-' + pose)
        ajoute('machefer', 'machefer_%s_complet' % pose, 'personnages', 'Mâchefer, l\'ours d\'Ormond, %s : sprite entier' % txt, pose, c, tout(c, c.load()))
    for nom, fam, usage, forme in (
            ('tete_calme', 'visage', 'Tête d\'ours de trois quarts, collerette argentée, yeux d\'ambre', 'assis'),
            ('tete_rugissante', 'visage', 'Tête d\'ours gueule ouverte, crocs', 'dresse'),
            ('tete_endormie', 'visage', 'Tête d\'ours, yeux clos', 'endormi'),
            ('patte_appui', 'mains', 'Patte avant en colonne, griffes au sol', 'assis'),
            ('patte_au_pas', 'mains', 'Épaule et patte avant posées loin devant', 'marche'),
            ('patte_levee', 'mains', 'Patte avant levée, griffes sorties', 'dresse'),
            ('patte_tendue', 'mains', 'Patte avant tendue devant le torse, griffes sorties', 'dresse'),
            ('pattes_croisees', 'mains', 'Pattes avant allongées au sol', 'endormi'),
            ('gardien_crete', 'armure', 'Crête de blocs de roche fissurés d\'ambre', 'gardien'),
            ('gardien_plaque', 'armure', 'Plaque de pierre bordée d\'or, rune ardente', 'gardien'),
            ('gardien_cailloux', 'effets', 'Cailloux en lévitation, fissurés d\'ambre', 'gardien'),
            ('rune_montagne', 'effets', 'Rune de la Montagne (un pic et un point), allumée', 'pièce'),
            ('rune_montagne_braise', 'effets', 'Rune de la Montagne en veilleuse', 'pièce')):
        c = ouvre('machefer-pieces/' + nom); ajoute('machefer', 'machefer_' + nom, fam, usage, forme, c, tout(c, c.load()))
    # ---------------- Christine, la mère d'Elodie, validée le 23/12/2026 (dessin : outils/mere-elodie/) ----------------
    c = ouvre('mere-elodie')
    ajoute('mere_elodie', 'mere_elodie_complet', 'personnages', 'Christine, la mère d\'Elodie, fermière et soigneuse de bêtes : sprite entier', 'F1', c, tout(c, c.load()))
    for nom, fam, usage in (
            ('tete', 'visage', 'Tête aux traits marqués, cheveux noirs tirés en arrière, mèche grise à la tempe'),
            ('natte', 'cheveux', 'Natte noire et grise, anneau d\'or'),
            ('bras', 'mains', 'Bras baissé, manche de lin retroussée, poing fermé'),
            ('seau', 'accessoires', 'Seau de bois cerclé de fer, plein de lait'),
            ('levraut', 'accessoires', 'Levraut pansé, à porter au creux du bras'),
            ('poche', 'accessoires', 'Poche de tablier : rouleau de bandage et herbes de soin'),
            ('bottes', 'pieds', 'Bottes de cuir hautes, pieds écartés')):
        c = ouvre('mere-elodie-pieces/' + nom); ajoute('mere_elodie', 'mere_elodie_' + nom, fam, usage, 'F1', c, tout(c, c.load()))
    # Christine en tenue de guerre, validée le 23/12/2026 (dessin : outils/mere-elodie/guerre.py)
    c = ouvre('mere-elodie-guerre')
    ajoute('mere_elodie', 'mere_elodie_guerre_complet', 'personnages', 'Christine en tenue de guerre, masse à deux mains : sprite entier', 'F2', c, tout(c, c.load()))
    c = ouvre('mere-elodie-masse')
    ajoute('mere_elodie', 'mere_elodie_masse', 'armes', 'Masse à deux mains, fer rouillé et bronze terni, pierre verte au centre', 'F2', c, tout(c, c.load()))
    for nom, fam, usage in (
            ('plastron', 'armure', 'Gambison matelassé et plastron de fer rouillé, pièce de toile recousue'),
            ('epauliere', 'armure', 'Épaulière de fer simple, rouillée'),
            ('jambiere', 'armure', 'Jambière de fer bouclée par deux sangles'),
            ('bras', 'mains', 'Bras baissé : manche matelassée, brassard de cuir, main nue'),
            ('main-dos', 'mains', 'Main nue vue de dos, doigts refermés sur un manche'),
            ('main-doigts', 'mains', 'Main nue vue côté doigts, enroulée sur un manche')):
        c = ouvre('mere-elodie-guerre-pieces/' + nom)
        ajoute('mere_elodie', 'mere_elodie_guerre_' + nom.replace('-', '_'), fam, usage, 'F2', c, tout(c, c.load()))
    # ---------------- Eris, gardienne du Phare des Brumes, validée le 23/12/2026 (dessin : outils/eris/eris.py) ----------------
    c = ouvre('eris')
    ajoute('eris', 'eris_complet', 'personnages', 'Eris, gardienne du Phare des Brumes, ancre à deux mains : sprite entier', 'F1', c, tout(c, c.load()))
    c = ouvre('eris-ancre')
    ajoute('eris', 'eris_ancre', 'armes', 'Ancre de navire portée comme une arme, jas de bois lié à la corde', 'F1', c, tout(c, c.load()))
    for nom, fam, usage in (
            ('tete', 'visage', 'Tête cuivrée, yeux vert d\'eau, bonnet de laine qui suit l\'arrondi du crâne'),
            ('meches', 'cheveux', 'Longues mèches cuivrées au vent'),
            ('col', 'tissus', 'Gros col roulé de laine écrue'),
            ('manteau', 'tissus', 'Long ciré bleu ouvert, pans au vent, sacoche de cuir'),
            ('bras_pres', 'mains', 'Bras plié : épaulière de fer, manche de ciré, main fermée'),
            ('mains', 'mains', 'Main du fond serrée sur une hampe, doigts enroulés'),
            ('lanterne', 'accessoires', 'Lanterne de phare allumée, à porter dans le dos'),
            ('jambes', 'pieds', 'Bottes de cuir hautes, jambes écartées')):
        c = ouvre('eris-pieces/' + nom); ajoute('eris', 'eris_' + nom, fam, usage, 'F1', c, tout(c, c.load()))
    # ---------------- Gérard, vieux marin du Phare des Brumes, validé le 23/12/2026 (dessin : outils/gerard/gerard.py) ----------------
    c = ouvre('gerard')
    ajoute('gerard', 'gerard_complet', 'personnages', 'Gérard, vieux marin et sonneur de brume : sprite entier', 'F1', c, tout(c, c.load()))
    c = ouvre('gerard-maillet')
    ajoute('gerard', 'gerard_maillet', 'armes', 'Maillet de sonneur, tête de bois cerclée de fer', 'F1', c, tout(c, c.load()))
    c = ouvre('gerard-cloche')
    ajoute('gerard', 'gerard_cloche', 'accessoires', 'Cloche de brume en bronze vert-de-gris, phare gravé', 'F1', c, tout(c, c.load()))
    for nom, fam, usage in (
            ('tete', 'visage', 'Tête de vieux marin : suroît, barbe blanche, pipe'),
            ('mouette', 'creatures', 'Petite mouette posée, tournée vers la droite'),
            ('manteau', 'tissus', 'Ciré ocre à ceinture de corde, pan au vent'),
            ('bras_pres', 'mains', 'Bras plié, manche de ciré, poing fermé sur un manche'),
            ('main_loin', 'mains', 'Main posée à plat, doigts vers le bas'),
            ('jambes', 'pieds', 'Bottes de mer noires')):
        c = ouvre('gerard-pieces/' + nom); ajoute('gerard', 'gerard_' + nom, fam, usage, 'F1', c, tout(c, c.load()))
    # ---------------- Théo, jeune pêcheur de Salvène, lignée validée le 30/12/2026 (dessin : outils/theo/) ----------------
    for i, n in enumerate(('canne à pêche et filet', 'gilet de cuir et lance simple', 'armure d\'écailles et lance de Salvène', 'grande nageoire, courants et lance aboutie'), 1):
        c = ouvre('theo-f%d' % i); ajoute('theo', 'theo_f%d_complet' % i, 'personnages', 'Théo, le pêcheur : %s (sprite entier, forme %d)' % (n, i), 'F%d' % i, c, tout(c, c.load()))
    for i, n in ((2, 'Lance simple de Théo : bois, poignée bleue, pointe d\'acier gris'), (4, 'Lance de Théo aboutie : bagues et pointes dorées, runes allumées, deux paires d\'ailerons')):
        c = ouvre('lance-theo-f%d' % i); ajoute('theo', 'lance_theo_f%d' % i, 'armes', n + ' (objet 64×64)', 'objet', c, tout(c, c.load()))
    for nom, fam, usage, forme in (
            ('tete', 'visage', 'Tête de Théo : cheveux châtains rasés, yeux bleus', 'F1'),
            ('canne', 'armes', 'Canne à pêche de bambou, fil, bouchon et hameçon', 'F1'),
            ('filet', 'accessoires', 'Filet à poisson porté dans le dos, flotteurs de liège', 'F1'),
            ('foulard', 'tissus', 'Foulard rouge noué', 'F1'),
            ('buste', 'tissus', 'Chemise de lin ouverte et ceinture turquoise', 'F1'),
            ('jambes', 'pieds', 'Pantalon de toile retroussé, pieds nus en sandales', 'F1'),
            ('f3-buste', 'armure', 'Cuirasse d\'écailles, dos bleu nuit et ventre argenté', 'F3'),
            ('f3-epaule', 'armure', 'Épaulière d\'argent à nageoire', 'F3'),
            ('f3-cape', 'tissus', 'Demi-cape en nageoire', 'F3'),
            ('f3-jambes', 'pieds', 'Bottes d\'argent, genouillères fines, petites nageoires', 'F3'),
            ('f4-voile', 'armure', 'Grande nageoire dorsale', 'F4'),
            ('f4-cape', 'tissus', 'Longue cape qui devient de l\'eau', 'F4'),
            ('f4-epaule', 'armure', 'Épaulière d\'argent à deux fils d\'or', 'F4')):
        c = ouvre('theo-pieces/' + nom); ajoute('theo', 'theo_' + nom.replace('-', '_'), fam, usage, forme, c, tout(c, c.load()))
    # ---------------- Bastien, l'artisan, meilleur ami de Théo, validé le 01/01/2027 (dessin : outils/bastien/) ----------------
    for i, n in enumerate(('poseur de clôtures, pieu et marteau', 'tenue de combat, lance à croc de monstre et bouclier'), 1):
        c = ouvre('bastien-f%d' % i); ajoute('bastien', 'bastien_f%d_complet' % i, 'personnages', 'Bastien, l\'artisan : %s (sprite entier, forme %d)' % (n, i), 'F%d' % i, c, tout(c, c.load()))
    c = ouvre('lance-bastien'); ajoute('bastien', 'lance_bastien', 'armes', 'Lance de Bastien : croc de monstre courbe, virole de bronze, poignée bleu marine (objet 64×64)', 'objet', c, tout(c, c.load()))
    for nom, fam, usage, forme in (
            ('tete', 'visage', 'Tête de Bastien : cheveux rasés, golfes creusés, pattes marquées, barbe noire taillée', 'F1'),
            ('pieu', 'armes', 'Pieu de clôture taillé en pointe, anneau de corde', 'F1'),
            ('marteau', 'armes', 'Marteau tenu le long du corps, poing fermé', 'F1'),
            ('gilet', 'tissus', 'Gilet olive ouvert, corde en bandoulière', 'F1'),
            ('jambes', 'pieds', 'Pantalon bleu ardoise et bottes de cuir', 'F1'),
            ('f2-bouclier', 'armure', 'Bouclier taillé dans un fond de tonneau, quartiers bleu marine et écrus', 'F2'),
            ('f2-tabard', 'armure', 'Gambison écru et tabard bleu marine à l\'épi doré', 'F2'),
            ('f2-epauliere', 'armure', 'Épaulière de fer à trois lames', 'F2'),
            ('f2-foulard', 'tissus', 'Foulard ocre noué, pan sur la poitrine', 'F2'),
            ('f2-jambes', 'pieds', 'Jambes longues, bottes à bandes molletières', 'F2')):
        c = ouvre('bastien-pieces/' + nom); ajoute('bastien', 'bastien_' + nom.replace('-', '_'), fam, usage, forme, c, tout(c, c.load()))
    # ---------------- Naïa, mage d'eau de Port-Salvène, validée le 01/01/2027 (dessin : outils/naia/) ----------------
    c = ouvre('naia'); ajoute('naia', 'naia_complet', 'personnages', 'Naïa, mage d\'eau : bras runé, ruban d\'eau (sprite entier)', 'F1', c, tout(c, c.load()))
    for nom, fam, usage in (
            ('tete', 'visage', 'Tête de Naïa : carré noir à raie, peau hâlée, yeux bleus, longue oreille'),
            ('oreille_loin', 'visage', 'Longue oreille, côté éloigné'),
            ('bras_pres', 'mains', 'Bras plié, coude marqué, petite main ouverte paume vers le haut'),
            ('bras_loin', 'mains', 'Avant-bras levé, petite main ouverte'),
            ('runes', 'effets', 'Runes bleues à poser sur un bras, de l\'épaule à la paume'),
            ('buste', 'tissus', 'Tunique croisée bleu nuit, ceinture et boucle d\'or'),
            ('jupe', 'tissus', 'Longue jupe bleu nuit à galon bleu'),
            ('manche_loin', 'tissus', 'Grande manche blanche, côté éloigné'),
            ('manche_pres', 'tissus', 'Manche blanche fendue sur l\'épaule'),
            ('traine', 'tissus', 'Pan arrière du manteau blanc'),
            ('pieds', 'pieds', 'Chaussures bleu nuit'),
            ('eau_haut', 'effets', 'Ruban d\'eau enroulé autour d\'une main'),
            ('eau_pres', 'effets', 'Ruban d\'eau qui passe devant le corps'),
            ('gouttes', 'effets', 'Gouttes d\'eau en suspension')):
        c = ouvre('naia-pieces/' + nom); ajoute('naia', 'naia_' + nom, fam, usage, 'F1', c, tout(c, c.load()))
    # ---------------- Léna, peintre venue de Morne, tenue choisie le 02/01/2027 (dessin : outils/lena/) ----------------
    for f, nom, fam, usage in (
            ('lena', 'lena_complet', 'personnages', 'Léna : chignon au pinceau, haut noir, deux dagues (sprite entier)'),
            ('lena-ombre', 'lena_ombre', 'personnages', 'Léna et sa magie : un coup de pinceau d\'ombre (sprite entier)'),
            ('dague-lena-endormie', 'dague_lena', 'armes', 'Dague-pinceau de Léna, 64x64 : lame en feuille, touffe de poils au pommeau'),
            ('dague-lena-eveillee', 'dague_lena_eveillee', 'armes', 'Dague-pinceau éveillée, 64x64 : l\'encre d\'ombre coule de la lame'),
            ('lena-pieces/tete', 'lena_tete', 'visage', 'Tête de Léna : visage étroit, frange balayée, oreille et boucle, yeux bleus'),
            ('lena-pieces/chignon', 'lena_chignon', 'cheveux', 'Petit chignon noir un peu défait'),
            ('lena-pieces/pinceau', 'lena_pinceau', 'accessoires', 'Pinceau à poils turquoise, à piquer dans un chignon'),
            ('lena-pieces/buste', 'lena_buste', 'tissus', 'Haut noir ajusté à encolure carrée, cou et clavicules'),
            ('lena-pieces/bras_loin', 'lena_bras_loin', 'mains', 'Bras nu, manche courte bouffante, poing fermé, côté éloigné'),
            ('lena-pieces/bras_pres', 'lena_bras_pres', 'mains', 'Bras nu, manche courte bouffante, poing fermé, côté proche'),
            ('lena-pieces/dague_loin', 'lena_dague_loin', 'armes', 'Dague en main, pointe vers l\'avant'),
            ('lena-pieces/dague_pres', 'lena_dague_pres', 'armes', 'Dague en main, pointe vers l\'arrière'),
            ('lena-pieces/ceinture', 'lena_ceinture', 'tissus', 'Ceinture de cuir à boucle dorée'),
            ('lena-pieces/jambes', 'lena_jambes', 'pieds', 'Pantalon gris et bottes de cuir à revers doré'),
            ('lena-pieces/ombre_loin', 'lena_coup_de_pinceau', 'effets', 'Grand coup de pinceau d\'ombre violette'),
            ('lena-pieces/flaque', 'lena_flaque', 'effets', 'Flaque d\'ombre au sol')):
        c = ouvre(f); ajoute('lena', nom, fam, usage, 'F1', c, tout(c, c.load()))

    # ---------------- Elise, mage de la Lumière, robe choisie le 02/01/2027 (dessin : outils/elise/) ----------------
    for f, nom, fam, usage in (
            ('elise', 'elise_complet', 'personnages', 'Elise : boucles brunes, robe grenat brodée, main au médaillon (sprite entier)'),
            ('elise-fil', 'elise_fil', 'personnages', 'Elise tisse la lumière : main levée, fils d\'or (sprite entier)'),
            ('elise-pieces/tete', 'elise_tete', 'visage', 'Tête d\'Elise : frange rideau, boucles aux tempes, yeux bleu-gris'),
            ('elise-pieces/boucles', 'elise_boucles', 'cheveux', 'Boucles brunes en spirale, des deux côtés du cou'),
            ('elise-pieces/cape', 'elise_cape', 'tissus', 'Courte cape ivoire à liseré et broderies d\'or'),
            ('elise-pieces/buste', 'elise_buste', 'tissus', 'Corsage grenat cintré, cou compris'),
            ('elise-pieces/jupe', 'elise_jupe', 'tissus', 'Jupe longue grenat, ceinture et rinceaux d\'or'),
            ('elise-pieces/bras_hanche', 'elise_bras_hanche', 'mains', 'Bras en manche longue, main sur la hanche'),
            ('elise-pieces/bras_medaillon', 'elise_bras_medaillon', 'mains', 'Bras replié, main serrée sur un médaillon d\'or'),
            ('elise-pieces/bras_leve', 'elise_bras_leve', 'mains', 'Bras levé, main ouverte, et médaillon sur sa chaîne'),
            ('elise-pieces/bottes', 'elise_bottes', 'pieds', 'Bottines de cuir à petit talon'),
            ('elise-pieces/fil', 'elise_fils', 'effets', 'Fils de lumière dorés terminés en aiguille')):
        c = ouvre(f); ajoute('elise', nom, fam, usage, 'F1', c, tout(c, c.load()))
    return P


def main():
    P = definitions()
    os.makedirs(SORTIE, exist_ok=True)
    cat_path = os.path.join(RACINE, 'pieces', 'catalogue.json')
    cat = json.load(open(cat_path, encoding='utf-8'))
    liste, vignettes = [], []
    for perso, nom, fam, usage, forme, im, pris, flip in P:
        img, _ = image_de(im, pris, flip)
        d = os.path.join(SORTIE, perso); os.makedirs(d, exist_ok=True)
        img.save(os.path.join(d, nom + '.png'))
        liste.append({'nom': nom, 'famille': fam, 'source': perso, 'forme': forme,
                      'fichier': 'nos-sprites/%s/%s.png' % (perso, nom),
                      'largeur': img.width, 'hauteur': img.height, 'usage': usage})
        vignettes.append((nom, img))
    # Les autres sources (carte, village) sont écrites par leurs propres scripts : on les garde.
    ici = {q['source'] for q in liste}
    liste += [q for q in cat.get('nos_sprites', []) if q['source'] not in ici]
    sources = {k: v for k, v in cat.get('sources_nos_sprites', {}).items() if k not in ici}
    cat['nos_sprites'] = liste
    cat['sources_nos_sprites'] = {
        'tobie': {'nom': 'Tobie, jeune apprenti (généré par Théo)',
                  'note': 'Généré par Théo sur sprite-ai.art puis découpé. Retourné pour regarder à droite. '
                          'Compte gratuit : un usage commercial demanderait l\'offre payante du générateur.'},
        'lisa': {'nom': 'Lisa, formes 1 à 4 (sprites validés)',
                 'note': 'Forme 1 découpée pièce par pièce ; formes 2 à 4 : sprite entier et pièces de tenue ; arc de Lisa en objet 64×64 (dessin : outils/lisa/).'},
        'exemples': {'nom': 'Exemples de Théo : 3 jeunes guerriers (sprite-ai.art)',
                     'note': 'Générés par Théo sur sprite-ai.art (outils/sprites-ia/exemples/), retournés pour regarder à droite. '
                             'Compte gratuit : un usage commercial demanderait l\'offre payante du générateur.'},
        'theo': {'nom': 'Théo, le pêcheur de Salvène : quatre formes et ses lances',
                 'note': 'Dessiné par Claude (outils/theo/), visage compris. Lignée validée par Théo le 30/12/2026.'},
        'bastien': {'nom': 'Bastien, l\'artisan : forme de base, tenue de combat et sa lance',
                    'note': 'Dessiné par Claude (outils/bastien/), sur la carrure de Théo. Validé par Théo le 01/01/2027.'},
        'naia': {'nom': 'Naïa, mage d\'eau de Port-Salvène',
                 'note': 'Dessinée par Claude (outils/naia/). Validée par Théo le 01/01/2027.'},
        'lena': {'nom': 'Léna, peintre venue de Morne, et ses dagues-pinceaux',
                 'note': 'Dessinée par Claude (outils/lena/). Tenue choisie par Théo le 02/01/2027.'},
        'elise': {'nom': 'Elise, mage de la Lumière à Lumen',
                 'note': 'Dessinée par Claude (outils/elise/). Robe choisie par Théo le 02/01/2027.'},
        'robin': {'nom': 'Robin, le fromager : formes 1 à 4, bâtons et golems de fromage',
                  'note': 'Dessiné par Claude à partir du corps de Tobie harmonisé (script de dessin hors dépôt). Meule rendue en volume.'},
        'samson': {'nom': 'Samson, frère de Tobie : forme de base, forme éveillée et épées',
                   'note': 'Dessiné par Claude à partir du corps de Tobie forme 4 (outils/samson/). Version retenue : plates rouges, épée plantée ; « acier » = première version, bleu nuit. Son épée est la lame fendue 128×128 ; les trois épées 64×64 sont des essais réutilisables.'},
        'etranger': {'nom': 'L\'étranger (X) : trois poses, avec et sans capuche',
                     'note': 'Dessiné par Claude (outils/etranger/), visage et bottes à partir de Tobie forme 1. Sprite de base depuis le 30/12 (Théo) : main levée, tête nue.'},
        'machefer': {'nom': 'Mâchefer, l\'ours d\'Ormond : quatre poses et sa forme évoluée',
                     'note': 'Dessiné par Claude (outils/machefer/), validé par Théo le 23/12 : assis (pose de base), dressé, en marche, endormi, et la forme évoluée « gardien des Cimes ».'},
        'mere_elodie': {'nom': 'Christine, la mère d\'Elodie : fermière, et en tenue de guerre',
                        'note': 'Dessiné par Claude (outils/mere-elodie/), visage et bottes à partir d\'Elodie forme 1. Deux versions validées par Théo le 23/12.'},
        'eris': {'nom': 'Eris, gardienne du Phare des Brumes',
                 'note': 'Dessinée par Claude (outils/eris/), visage compris. Validée par Théo le 23/12.'},
        'gerard': {'nom': 'Gérard, vieux marin et sonneur de brume',
                   'note': 'Dessiné par Claude (outils/gerard/), visage compris. Validé par Théo le 23/12.'},
        'ormond': {'nom': 'Ormond de Haute-Roche v5 : base et évolué',
                   'note': 'Refait par Claude sur le corps de Tobie officier (même base que Robin), validé par Théo le 16/12.'},
        'elodie': {'nom': 'Elodie, formes 1 à 4 (sprites validés)',
                   'note': 'Forme 1 découpée pièce par pièce ; formes 2 à 4 : seulement ce que chaque forme ajoute.'},
    }
    cat['sources_nos_sprites'].update(sources)
    json.dump(cat, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # Planche de contrôle : chaque pièce ×6, rangées par personnage
    z, marge, larg = 6, 14, 1400
    pos, x, y, haut = [], marge, 18, 0
    for nom, img in vignettes:
        w, h = img.width * z, img.height * z
        if x + w > larg: x, y, haut = marge, y + haut + 34, 0
        pos.append((x, y)); x += max(w, 7 * len(nom)) + marge; haut = max(haut, h)
    pl = Image.new('RGB', (larg, y + haut + 30), (40, 36, 48)); d = ImageDraw.Draw(pl)
    for (nom, img), (x, y) in zip(vignettes, pos):
        b = img.resize((img.width * z, img.height * z), Image.NEAREST)
        d.text((x, y - 13), nom, fill=(255, 220, 160)); pl.paste(b, (x, y), b)
    pl.save(os.path.join(SORTIE, 'planche.png'))
    print(len(P), 'pièces écrites dans pieces/nos-sprites/')


if __name__ == '__main__':
    main()
