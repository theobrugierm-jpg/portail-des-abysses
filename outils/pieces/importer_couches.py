"""Importe des packs libres (CC0) dans pieces/externes/ : décors en couches, combats à impact frames, pirates et cochons
aux gestes exagérés, portraits.

Sources (à récupérer à part, hors du dépôt) :
  PACKS : dossier « packs » de https://github.com/Papyszoo/CC0-Public-Domain-Sprites (Pixel-boy, Pixel Frog ;
          la licence de chaque pack est notée dans son « pack.json »)
  TINY  : dossier décompressé de « tiny-rpg-cc0-characters-and-portraits » (tiopalada), copie de
          https://github.com/sigco3111/assets-2d-pixel

Usage (depuis la racine du dépôt) :
  python3 outils/pieces/importer_couches.py <PACKS> <TINY>

Couches : « couche_foret_1 » est le plan le plus lointain, « couche_foret_2 » passe devant, et ainsi de suite.
Planches de combat : l'auteur met tout à la suite, le découpage en gestes (COMBATS) a été fait à l'œil.
"""
import glob, os, re, sys
from PIL import Image
from catalogue_externes import enregistrer
from importer_animes import bande, couper, lire, union

SUPERPOWERS = 'https://github.com/sparklinlabs/superpowers-asset-packs'
# lieu : numéros des couches de Pixel-boy, de la plus lointaine à la plus proche (ville moderne, espace et temple japonais écartés)
COUCHES = {'foret': (1, 2, 3), 'chateau': (4, 5, 6, 7), 'dunes': (8, 9, 10), 'roches_rouges': (11, 12, 13), 'plaine_et_village': (14, 16, 17),
           'nuages': (18, 19, 20), 'prairie': (21, 22, 23), 'pyramide': (24, 25, 26), 'plaine_doree': (27, 28, 29), 'bord_de_mer': (30, 31, 32),
           'grotte': (33, 34), 'iles_volantes': (39,), 'colonnes_antiques': (40, 41, 42, 43), 'canyon': (47, 48, 49), 'lande_rouge': (50, 51, 52),
           'foret_dense': (53, 54), 'fond_marin': (58, 59, 60), 'palissade': (61, 62, 63), 'sous_bois': (64, 65), 'grotte_moussue': (66, 67),
           'neige_et_sapins': (68, 69, 70), 'volcan': (71, 72, 73), 'collines_fleuries': (74, 75, 76), 'salle_de_chateau': (77,),
           'champs_de_ble': (78, 79), 'arene': (81, 82), 'chateau_sous_l_orage': (83, 84, 85), 'archipel': (88,), 'nuit_de_lune': (89, 90, 91),
           'mine': (98, 99, 100), 'ruines': (101, 102, 103)}
# planche : (nom français, famille, colonnes, lignes, {geste: (première image, dernière image)})
H, C = 'heros_animes', 'creatures_animees'
COMBATS = {
    'char_Wizard_sprite-sheet-161x106': ('magicien_rouge', H, 6, 6, {'attente': (1, 6), 'attaque': (7, 13), 'sort_de_feu': (14, 31), 'touche': (32, 36)}),
    'char_bowman_sprite-sheet-158x173': ('archer_au_turban', H, 8, 6, {'attente': (1, 8), 'tir': (9, 18), 'tir_charge': (19, 42), 'touche': (43, 46)}),
    'char_mage_sprite-sheet-151x100': ('combattant_blond', H, 5, 4, {'attente': (1, 5), 'coup_de_paume': (6, 7), 'coup_de_pied': (8, 14), 'touche': (15, 16)}),
    'char_paladin_sprite-sheet-249x100': ('paladin_a_la_cape', H, 6, 7, {'attente': (1, 6), 'attaque': (7, 17), 'rayon_de_lumiere': (18, 40)}),
    'char_warrior2_sprite-sheet-183-123': ('chevalier_au_heaume', H, 6, 5, {'attente': (1, 6), 'attaque': (7, 12), 'parade': (13, 22), 'touche': (23, 25)}),
    'char_warrior_sprite-sheet-240x104': ('lancier_cornu', H, 5, 4, {'attente': (1, 5), 'attaque': (6, 11), 'garde': (12, 16), 'touche': (17, 18)}),
    'monster_bat_sprite-sheet-121x89': ('oeuf_aile', C, 5, 4, {'attente': (1, 5), 'attaque': (6, 10), 'tourbillon': (11, 17), 'touche': (18, 19)}),
    'monster_boar_sprite-sheet-239x178': ('sanglier_moussu', C, 6, 6, {'attente': (1, 12), 'charge': (13, 20), 'rugit': (21, 24), 'ecrasement': (25, 35)}),
    'monster_dino_sprite-sheet-154x118': ('salamandre', C, 5, 4, {'attente': (1, 5), 'roulade': (6, 15), 'rugit': (16, 18), 'touche': (19, 20)}),
    'monster_dragon_sprite-sheet-258x209---Copie': ('dragon_jaune', C, 5, 5, {'attente': (1, 5), 'attaque': (6, 12), 'souffle': (13, 20), 'touche': (21, 22)}),
    'monster_ghost_sprite-sheet-112x93': ('fantome_rond', C, 6, 5, {'attente': (1, 6), 'attaque': (7, 12), 'sort': (13, 26), 'touche': (27, 30)}),
    'monster_giant_sprite-sheet-385x318': ('geant_au_fleau', C, 8, 4, {'attente': (1, 7), 'attaque': (8, 16), 'coup_de_foudre': (17, 28), 'touche': (29, 32)}),
    'monster_mimic_sprite-sheet-231x172': ('coffre_mordeur', C, 6, 5, {'attente': (1, 6), 'morsure': (7, 11), 'colonne_de_feu': (12, 23), 'touche': (24, 25)}),
    'monster_mushroom_sprite-sheet-192x163': ('champignon_rouge', C, 5, 7, {'attente': (1, 9), 'coup_de_chapeau': (10, 20), 'ecrasement': (21, 29), 'touche': (30, 33)}),
    'monster_reptile_sprite-sheet--248x151': ('reptile_a_la_hache', C, 5, 3, {'attente': (1, 5), 'attaque': (6, 11), 'garde': (12, 13), 'touche': (14, 15)}),
    'monster_slime_sprite-sheet-141x107': ('gelee_bleue', C, 5, 5, {'attente': (1, 5), 'pic': (6, 10), 'bond': (11, 22), 'touche': (23, 24)}),
    'monster_snake_sprite-sheet-147x94': ('serpent_rouge', C, 5, 4, {'attente': (1, 5), 'morsure': (6, 11), 'crache': (12, 16), 'touche': (17, 19)})}
# Pixel Frog : dossier -> (nom, famille)
ACTEURS = {'01-King Human': ('petit_roi_au_marteau', H), '02-King Pig': ('roi_cochon', C), '03-Pig': ('cochon', C),
           '04-Pig Throwing a Box': ('cochon_a_la_caisse', C), '05-Pig Thowing a Bomb': ('cochon_a_la_bombe', C),
           '06-Pig Hide in the Box': ('cochon_dans_la_caisse', C), '07-Pig With a Match': ('cochon_a_l_allumette', C),
           '1-Player-Bomb Guy': ('jeune_artificier', H), '2-Enemy-Bald Pirate': ('pirate_chauve', H), '3-Enemy-Cucumber': ('pirate_concombre', C),
           '4-Enemy-Big Guy': ('gros_pirate', H), '5-Enemy-Captain': ('capitaine_pirate', H), '6-Enemy-Whale': ('baleine', C)}
GESTES = {'Idle': 'attente', 'Attack': 'attaque', 'Dead': 'mort', 'Dead Hit': 'coup_fatal', 'Dead Ground': 'au_sol', 'Door In': 'entre', 'Door Out': 'sort',
          'Fall': 'chute', 'Ground': 'reception', 'Hit': 'touche', 'Jump': 'saut', 'Jump Anticipation': 'elan_du_saut', 'Run': 'course',
          'Picking Box': 'ramasse', 'Throwing Box': 'lance', 'Picking Bomb': 'ramasse', 'Throwing Boom': 'lance', 'Looking Out': 'guette',
          'Lighting the Cannon': 'allume_le_canon', 'Lighting the Match': 'craque_l_allumette', 'Match On': 'allumette_allumee',
          'Blow the wick': 'souffle_la_meche', 'Idle (Bomb)': 'attente_chargee', 'Pick (Bomb)': 'ramasse', 'Run (Bomb)': 'course_chargee',
          'Throw (Bomb)': 'lance', 'Scare Run': 'fuite', 'Swalow (Bomb)': 'avale'}
OBJETS = {   # fichier -> (nom, famille)
    'Candle': ('bougie', 'lumieres'), 'Candle Light': ('halo_de_bougie', 'lumieres'), 'Window Light': ('lumiere_de_fenetre', 'lumieres'),
    'Door - Opening': ('porte_de_bois_ouverture', 'architecture'), 'Door - Closing': ('porte_de_bois_fermeture', 'architecture'),
    'Opening': ('porte_de_pierre_ouverture', 'architecture'), 'Closiong': ('porte_de_pierre_fermeture', 'architecture'),
    'Run Particles': ('poussiere_de_course', 'effets'), 'Jump Particles': ('poussiere_de_saut', 'effets'), 'Fall Particles': ('poussiere_de_reception', 'effets'),
    'BOMB - Explotion': ('explosion_de_bombe', 'effets'), 'BOMB - Bomb On': ('bombe_allumee', 'objets'), 'Boooooom': ('explosion_ronde', 'effets'),
    'Exclamation Dialog - Opening': ('bulle_surprise', 'interface'), 'Interrogation Dialog - Opening': ('bulle_question', 'interface'),
    'Heart - Idle': ('coeur_flottant', 'interface'), 'Big Chain': ('longue_chaine', 'decor_mural'), 'Small Chain': ('petite_chaine', 'decor_mural'),
    'Enemy-Cannon - Attack': ('canon_tire', 'machines_de_guerre'), 'Shoot': ('petit_canon_tire', 'machines_de_guerre'),
    'Other Objects - Barrel': ('tonneau', 'objets'), 'Other Objects - Blue Bottle': ('bouteille_bleue', 'objets'), 'Other Objects - Green Bottle': ('bouteille_verte', 'objets'),
    'Other Objects - Red Bottle': ('bouteille_rouge', 'objets'), 'Other Objects - Skull': ('crane', 'objets'), 'Other Objects - Chair': ('chaise', 'meubles'),
    'Other Objects - Table': ('table', 'meubles'), 'Other Objects - Windows': ('hublot', 'architecture')}
PORTRAITS = {'char_Wizard': 'magicien_rouge', 'char_bowman': 'archer_au_turban', 'char_mage': 'combattant_blond', 'char_paladin': 'paladin_a_la_cape',
             'char_warrior2': 'chevalier_au_heaume', 'char_warrior': 'lancier_cornu'}


def animation(images):
    return {'type': 'animation', 'images': len(images), 'case': list(images[0].size)} if len(images) > 1 else {}


def pixelboy(packs):
    def fiche(nom, famille, source, im, **plus):
        return {'nom': nom, 'famille': famille, 'source': source, 'image': im, 'licence': 'CC0', 'auteurs': 'Pixel-boy', 'liens': [SUPERPOWERS], **plus}
    dossier = os.path.join(packs, 'pixelboy-parallax-backgrounds', 'sprites')
    for lieu, numeros in COUCHES.items():
        for i, n in enumerate(numeros, 1):   # pas de recadrage : les couches d'un lieu se superposent telles quelles
            yield fiche(f'couche_{lieu}_{i}', 'fonds_en_couches', 'pixelboy_couches', lire(os.path.join(dossier, f'layers_{n}.png')))
    dossier = os.path.join(packs, 'pixelboy-rpg-battle-system', 'sprites')
    for planche, (nom, famille, cols, lignes, gestes) in COMBATS.items():
        im = lire(os.path.join(dossier, planche + '.png'))
        l, h = im.width // cols, im.height // lignes
        cases = [im.crop((x * l, y * h, x * l + l, y * h + h)) for y in range(lignes) for x in range(cols)]
        while not cases[-1].getbbox():
            cases.pop()
        assert max(fin for _, fin in gestes.values()) == len(cases), (nom, len(cases))
        cadre = union([c.getbbox() for c in cases])
        for geste, (debut, fin) in gestes.items():
            images = [c.crop(cadre) for c in cases[debut - 1:fin]]
            yield fiche(f'{nom}_{geste}', famille, 'pixelboy_combat', bande(images), **animation(images))
    for f, nom in PORTRAITS.items():
        yield fiche('portrait_' + nom, 'portraits', 'pixelboy_combat', lire(os.path.join(dossier, f + '_faceset.png')))


def pixelfrog(packs):
    for pack in ('kings-and-pigs', 'pirate-bomb'):
        def fiche(nom, famille, images):
            return {'nom': nom, 'famille': famille, 'source': 'pixelfrog', 'image': bande(images), 'licence': 'CC0', 'auteurs': 'Pixel Frog',
                    'liens': ['https://pixelfrog-assets.itch.io/' + pack], **animation(images)}
        personnages = {}
        for f in sorted(glob.glob(os.path.join(packs, 'pixelfrog-' + pack, 'sprites', '*', '*.png'))):
            dossier, base = os.path.basename(os.path.dirname(f)), os.path.basename(f)[:-4]
            m = re.match(r'(.+) \((\d+)x\d+\)$', base)
            nom, im = (m.group(1) if m else base), lire(f)
            images = couper(im, int(m.group(2)) if m else im.width)
            if dossier in ACTEURS:
                personnages.setdefault(ACTEURS[dossier], {})[GESTES[nom]] = images
            elif nom in OBJETS:
                cadre = union([i.getbbox() for i in images])
                yield fiche('pf_' + OBJETS[nom][0], OBJETS[nom][1], [i.crop(cadre) for i in images])
        for (nom, famille), gestes in personnages.items():   # un seul cadre par personnage : l'ancre ne bouge pas
            cadre = union([i.getbbox() for images in gestes.values() for i in images])
            for geste, images in gestes.items():
                yield fiche(f'{nom}_{geste}', famille, [i.crop(cadre) for i in images])


def tiopalada(dossier):
    for i, nom in enumerate(('vieux_mage_au_chapeau', 'loup_au_manteau', 'chat_au_casque')):
        def fiche(nom, famille, im, **plus):
            return {'nom': nom, 'famille': famille, 'source': 'tiopalada', 'image': im, 'licence': 'CC0', 'auteurs': 'Gabriel « tiopalada » Lima',
                    'liens': ['https://opengameart.org/content/tiny-rpg-cc0-characters-and-portraits'], **plus}
        yield fiche('portrait_' + nom, 'portraits', lire(glob.glob(os.path.join(dossier, '**', f'*demoFace0{i}.png'), recursive=True)[0]))
        im = lire(glob.glob(os.path.join(dossier, '**', f'*demoChar0{i}.png'), recursive=True)[0])
        for y, sens in enumerate(('face', 'cote', 'dos', 'autre_cote')):
            images = couper(im.crop((0, y * 48, im.width, y * 48 + 48)), 48)
            yield fiche(f'{nom}_marche_{sens}', H, bande(images), **animation(images))


SOURCES = {
    'pixelboy_couches': {'nom': 'Pixel-boy, décors en couches', 'url': SUPERPOWERS, 'version': 'copie de github.com/Papyszoo/CC0-Public-Domain-Sprites, e271317',
                         'note': 'Un paysage découpé en 1 à 4 plans : la couche 1 est la plus lointaine. À empiler, puis à faire glisser à des vitesses différentes. '
                                 'Référence pour séparer ciel, lointain, milieu et avant-plan dans les décors de l\'aventure.'},
    'pixelboy_combat': {'nom': 'Pixel-boy, combats avec impact frames', 'url': SUPERPOWERS, 'version': 'copie de github.com/Papyszoo/CC0-Public-Domain-Sprites, e271317',
                        'note': 'Héros tournés vers la gauche, monstres vers la droite. Très utile pour voir les images d\'impact dessinées dans le sprite : '
                                'silhouettes blanches, noires ou d\'une seule couleur juste avant et pendant le coup.'},
    'pixelfrog': {'nom': 'Pixel Frog, pirates, roi et cochons', 'url': 'https://pixelfrog-assets.itch.io', 'version': 'copie de github.com/Papyszoo/CC0-Public-Domain-Sprites, e271317',
                  'note': 'Gestes très exagérés et souples : élan avant le saut, écrasement à la réception, longues attentes, surprise, fuite. '
                          'Référence pour les gestes, pas pour le dessin.'},
    'tiopalada': {'nom': 'Tiny RPG, portraits et marches', 'url': 'https://opengameart.org/content/tiny-rpg-cc0-characters-and-portraits', 'version': 'copie de github.com/sigco3111/assets-2d-pixel',
                  'note': 'Trois portraits de 64 px et la marche du même personnage dans quatre directions.'},
}

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    faites = enregistrer([*pixelboy(sys.argv[1]), *pixelfrog(sys.argv[1]), *tiopalada(sys.argv[2])], SOURCES)
    for cle in SOURCES:
        print(cle, sum(p['source'] == cle for p in faites))
