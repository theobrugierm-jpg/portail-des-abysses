"""Importe des animations libres (CC0) dans pieces/externes/ : héros, bêtes et créatures de profil, effets, décors de grotte.

Sources (à récupérer à part, hors du dépôt) :
  PACKS : un dossier par pack, archives de https://github.com/sigco3111/assets-2d-pixel décompressées
          (LuizMelo, Chasersgaming, Emcee Flesher, tbbk, cs5475 ; licence notée dans « LICENSE-SOURCE.txt » ou « CREDITS.txt »)
  PVFX  : https://github.com/wsk-builds/pvfx-foundry (101 effets, avec la durée de chaque image)
  TIDDY : https://github.com/tiddybub/2d-assets (Kenney : cadres d'interface et symboles de carte)

Usage (depuis la racine du dépôt) :
  python3 outils/pieces/importer_animes.py <PACKS> <PVFX> <TIDDY>

Chaque animation du catalogue donne « images » (leur nombre), « case » ([largeur, hauteur] d'une image) et, si l'auteur
les a fixées, « durees » (millisecondes par image), « ancre » (point posé au sol) et « boucle ».
Les images se lisent de gauche à droite puis de haut en bas. Toutes les animations d'un même personnage
sont recadrées avec le même cadre : l'ancre ne bouge pas d'une animation à l'autre.
"""
import glob, json, os, re, sys, unicodedata
from PIL import Image
from catalogue_externes import enregistrer

ROUES = (42, 95, 96)   # glyphes en roue à quatre branches coudées, trop proches d'une croix gammée : écartés
SITE = 'https://luizmelo.itch.io/'
GESTES = {'idle': 'attente', 'run': 'course', 'run2': 'course_2', 'walk': 'marche', 'move': 'deplacement', 'flight': 'vol', 'fly': 'vol',
          'attack': 'attaque', 'jump': 'saut', 'going up': 'saut', 'fall': 'chute', 'going down': 'chute', 'dash': 'elan',
          'death': 'mort', 'rat-death': 'mort', 'take hit': 'touche', 'get hit': 'touche', 'hit': 'touche', 'hurt': 'touche',
          'crouch': 'accroupi', 'roll': 'roulade', 'slide': 'glissade', 'shield': 'parade', 'attack_bite': 'morsure',
          'fly-to-fall': 'vol_vers_chute', 'idle_closed': 'ferme', 'idle_open': 'ouvert', 'idle_transformed': 'attente',
          'opening': 'ouverture', 'transform': 'transformation', 'licking': 'toilette', 'laying': 'se_couche', 'lying-down': 'se_couche',
          'meow': 'miaule', 'bark': 'aboie', 'sitting': 'assis', 'sleeping': 'dort', 'stretching': 's_etire', 'itching': 'se_gratte'}
# pack : (nom français, famille, largeur d'une image)
HEROS = {'evil-wizard': ('mage_de_feu', 150), 'evil-wizard-2': ('mage_d_ombre', 250), 'evil-wizard-3': ('sorciere_au_crane', 140),
         'fantasy-warrior': ('guerrier_aux_cheveux_blancs', 162), 'hero-knight': ('chevalier_gris', 180),
         'hero-knight-2': ('chevalier_violet', 140), 'huntress': ('chasseuse_a_la_lance', 150), 'huntress-2': ('archere', 100),
         'martial-hero': ('bretteur_au_chapeau', 200), 'martial-hero-2': ('bretteur_masque', 200), 'martial-hero-3': ('lutteur_au_grand_sabre', 126),
         'medieval-king-pack': ('roi', 155), 'medieval-king-pack-2': ('roi_a_la_cape', 160), 'medieval-warrior-pack': ('guerrier_barbu', 184),
         'medieval-warrior-pack-2': ('guerrier_rouge', 150), 'medieval-warrior-pack-3': ('soldat_en_armure', 135), 'wizard-pack': ('mage_violet', 231)}
BETES = {('monsters-creatures-fantasy', 'Flying eye'): ('oeil_volant', 150), ('monsters-creatures-fantasy', 'Goblin'): ('gobelin', 150),
         ('monsters-creatures-fantasy', 'Mushroom'): ('champignon', 150), ('monsters-creatures-fantasy', 'Skeleton'): ('squelette', 150),
         ('monsters-creatures-fantasy-2', 'Bat'): ('chauve_souris', 87), ('monsters-creatures-fantasy-2', 'Mimic'): ('coffre_vorace', 146),
         ('monsters-creatures-fantasy-2', 'Rat'): ('rat', 70), ('monsters-creatures-fantasy-2', 'Slime'): ('gelee', 156),
         ('fire-worm', 'Worm'): ('ver_de_feu', 90)}
CHIENS = {'Golden-Retriever': 'golden_retriever', 'Akita': 'akita', 'Great-Dane': 'dogue_allemand', 'Schnauzer': 'schnauzer',
          'Saint-Bernard': 'saint_bernard', 'Siberian-Husky': 'husky'}
EFFETS = {   # nom français de chaque effet PVFX, famille « effets » sauf indication
    'arcane-beam': 'rayon_arcanique', 'arcane-orb-projectile': 'orbe_arcanique', 'blink-dash': 'bond_magique', 'blink-out': 'disparition',
    'magic-circle': 'cercle_magique', 'portal-summon': 'portail', 'rune-trap': 'piege_runique', 'shield-shatter': 'bouclier_brise',
    'teleport-in': 'apparition', 'arcane-burst': 'eclat_arcanique', 'big-explosion': 'grande_explosion', 'fire-nova': 'anneau_de_feu',
    'firework-burst': 'feu_d_artifice', 'implosion': 'implosion', 'small-explosion': 'petite_explosion', 'campfire': 'feu_de_camp',
    'fire-pillar': 'colonne_de_feu', 'fire-tornado': 'tornade_de_feu', 'fireball-impact': 'impact_boule_de_feu', 'flamethrower': 'jet_de_flammes',
    'ground-flames': 'flammes_au_sol', 'lava-burst': 'jet_de_lave', 'meteor-strike': 'chute_de_meteore', 'angel-feathers': 'plumes_de_lumiere',
    'barrier-block': 'barriere', 'divine-beam': 'rayon_de_lumiere', 'holy-heal': 'soin_de_lumiere', 'holy-smite': 'chatiment_de_lumiere',
    'regen-aura': 'aura_de_soin', 'resurrect': 'colonne_de_lumiere', 'shield-bubble': 'bulle_protectrice', 'blizzard': 'blizzard',
    'freeze-encase': 'bloc_de_glace', 'frost-breath': 'souffle_de_givre', 'frost-nova': 'anneau_de_glace', 'ice-spike': 'pic_de_glace',
    'ice-wall': 'mur_de_glace', 'snowball-impact': 'impact_boule_de_neige', 'blood-splat': 'gerbe_de_sang', 'crit-hit': 'coup_critique',
    'ground-slam': 'coup_au_sol', 'hit-spark': 'etincelle_d_impact', 'parry': 'parade', 'punch-hit': 'coup_de_poing', 'rock-shatter': 'roche_brisee',
    'shockwave-ring': 'onde_de_choc', 'ball-lightning': 'boule_de_foudre', 'chain-lightning': 'eclair_en_chaine', 'lightning-strike': 'foudre',
    'static-burst': 'decharge', 'thunder-cloud': 'nuage_d_orage', 'axe-smear': 'trainee_de_hache', 'hammer-smash': 'coup_de_marteau',
    'shadow-claw': 'griffes_d_ombre', 'spear-thrust': 'coup_de_lance', 'sword-combo': 'trainee_d_epee', 'acid-spit': 'crachat_acide',
    'acid-splash': 'flaque_acide', 'bloom-heal': 'fleur_de_soin', 'boulder-toss': 'jet_de_rocher', 'earth-spike': 'pics_de_terre',
    'fissure': 'fissure', 'leaf-storm': 'tourbillon_de_feuilles', 'poison-cloud': 'nuage_de_poison', 'spore-burst': 'nuage_de_spores',
    'vine-snare': 'lianes', 'arrow-impact': 'impact_de_fleche', 'ice-shard': 'eclat_de_glace', 'magic-missile': 'trait_magique',
    'poison-dart': 'dard_empoisonne', 'curse': 'malediction', 'shadow-bolt': 'trait_d_ombre', 'shadow-tendrils': 'tentacules_d_ombre',
    'soul-drain': 'vol_d_ame', 'void-implosion': 'implosion_du_vide', 'dash-dust': 'poussiere_d_elan', 'dust-puff': 'nuage_de_poussiere',
    'smoke-bomb': 'fumigene', 'steam-vent': 'jet_de_vapeur', 'bleeding': 'saignement', 'burning-aura': 'aura_de_feu', 'charm-hearts': 'coeurs',
    'electrified': 'electrise', 'frozen-chill': 'transi', 'poisoned': 'empoisonne', 'power-up-aura': 'aura_de_puissance', 'sleep': 'sommeil',
    'stun-stars': 'etourdi', 'coin-pickup': 'piece_ramassee', 'heart-pickup': 'coeur_ramasse', 'level-up': 'niveau_gagne',
    'star-burst-pickup': 'eclat_d_etoile', 'treasure-glint': 'reflet_de_tresor', 'bubble-burst': 'bulle_eclatee', 'tidal-wave': 'raz_de_maree',
    'water-geyser': 'geyser', 'water-splash': 'eclaboussure', 'whirlpool': 'tourbillon_d_eau', 'whirlwind': 'tornade',
    'wind-blade': 'lame_de_vent', 'wind-gust': 'rafale'}
CARTE = dict(zip(  # mots anglais des fichiers de Kenney -> français
    'arrow banner bridge rope bush cactus campfire castle tall wide low chest church large compass dock element circle cross diamond shield square '
    'fence flag gate graveyard house chimney small viking houses lake round lighthouse mill mine palm path corner crossing end split straight pyramid '
    'rocks mountain runis ship skull stable tent texture bricks stone water tipi tower watch tree pine pines vulcano wall watchtower wheel well head'.split(),
    'fleche banniere pont corde buisson cactus feu_de_camp chateau haut etendu bas coffre eglise grand rose_des_vents quai forme cercle croix losange ecu carre '
    'cloture drapeau porte cimetiere maison cheminee petit nordique maisons lac rond phare moulin mine palmier chemin angle croisement bout fourche droit pyramide '
    'rochers montagne ruines navire crane ecurie tente texture briques pierre eau tipi tour de_guet arbre sapin sapins volcan muraille mirador roue puits pointe'.split()))


def lire(chemin):
    return Image.open(chemin).convert('RGBA')


def slug(texte):
    t = unicodedata.normalize('NFD', texte).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '_', t).strip('_')


def geste(nom):
    n = nom.lower().strip()
    if n in GESTES:
        return GESTES[n]
    m = re.match(r'(.+?)[ _]?(\d)$', n)
    return f'{GESTES[m.group(1)]}_{m.group(2)}' if m and m.group(1) in GESTES else None


def couper(im, larg):
    return [im.crop((x, 0, x + larg, im.height)) for x in range(0, im.width - larg + 1, larg)]


def union(cadres):
    cadres = [c for c in cadres if c]
    return (min(c[0] for c in cadres), min(c[1] for c in cadres), max(c[2] for c in cadres), max(c[3] for c in cadres))


def bande(images):
    l, h = images[0].size
    r = Image.new('RGBA', (l * len(images), h))
    for i, im in enumerate(images):
        r.paste(im, (i * l, 0))
    return r


def personnage(nom, famille, fichiers, larg, lien):
    """Toutes les animations d'un personnage, recadrées avec un seul et même cadre."""
    anims = {}
    for f in sorted(fichiers):
        base = re.sub(r'^(Cat-\d|' + '|'.join(CHIENS) + r')-', '', os.path.basename(f)[:-4])
        g, im = geste(base), lire(f)
        if g and im.width % larg == 0:
            anims[g] = couper(im, larg)
    cadre = union([i.getbbox() for l in anims.values() for i in l])
    for g, l in anims.items():
        l = [i.crop(cadre) for i in l]
        fiche = {'nom': f'{nom}_{g}', 'famille': famille, 'source': 'luizmelo', 'image': bande(l), 'licence': 'CC0', 'auteurs': 'LuizMelo',
                 'liens': [SITE + lien]}
        if len(l) > 1:
            fiche.update(type='animation', images=len(l), case=list(l[0].size))
        yield fiche


def luizmelo(packs):
    def png(*morceaux):
        return glob.glob(os.path.join(glob.escape(packs), *morceaux), recursive=True)
    for pack, (nom, larg) in HEROS.items():
        yield from personnage(nom, 'heros_animes', png(pack, '**', '*.png'), larg, pack)
    for (pack, dossier), (nom, larg) in BETES.items():
        yield from personnage(nom, 'creatures_animees', png(pack, '**', dossier, '*.png'), larg, pack)
    for i in range(1, 7):
        yield from personnage(f'chat_{i}', 'animaux_animes', png('pet-cat-pack', '**', f'Cat-{i}', '*.png'), 50, 'pet-cat-pack')
    for race, nom in CHIENS.items():
        yield from personnage(f'chien_{nom}', 'animaux_animes', png('pet-dogs-pack', '**', f'*{race}', '*.png'), 100, 'pet-dogs-pack')


def pvfx(dossier):
    for man in sorted(glob.glob(os.path.join(dossier, 'effects', '*', '*', 'strict', 'grid', 'manifest.json'))):
        with open(man, encoding='utf-8') as f:
            m = json.load(f)
        effet = m['program'].split('/')[1]
        durees = [round(i['duration']['numerator_ms'] / i['duration']['denominator']) for i in m['frames']]
        yield {'nom': 'pvfx_' + EFFETS[effet], 'famille': 'effets', 'source': 'pvfx', 'image': lire(os.path.join(os.path.dirname(man), 'sprite-sheet.png')),
               'licence': 'CC0', 'auteurs': 'Pixel VFX Studio (PVFX Foundry)', 'liens': ['https://github.com/wsk-builds/pvfx-foundry'],
               'type': 'animation', 'images': len(durees), 'case': m['source_size'], 'durees': durees[0] if len(set(durees)) == 1 else durees,
               'ancre': m['pivot'], 'boucle': m['loop_mode'] != 'none'}


def decouper_objets(im, ecart=2):
    """Objets d'une planche : zones de pixels voisines (à « ecart » pixels près), de haut en bas."""
    a = im.getchannel('A').load(); vus = set(); boites = []
    for y in range(im.height):
        for x in range(im.width):
            if a[x, y] == 0 or (x, y) in vus:
                continue
            pile = [(x, y)]; vus.add((x, y)); b = [x, y, x, y]
            while pile:
                u, v = pile.pop(); b = [min(b[0], u), min(b[1], v), max(b[2], u), max(b[3], v)]
                for p in ((u + i, v + j) for i in range(-ecart, ecart + 1) for j in range(-ecart, ecart + 1)):
                    if 0 <= p[0] < im.width and 0 <= p[1] < im.height and p not in vus and a[p]:
                        vus.add(p); pile.append(p)
            boites.append((b[0], b[1], b[2] + 1, b[3] + 1))
    return [im.crop(b) for b in sorted(boites, key=lambda b: (b[1] // 32, b[0])) if (b[2] - b[0]) * (b[3] - b[1]) >= 60]


def divers(packs):
    oga = 'https://opengameart.org/content/'
    def fiche(nom, famille, im, auteurs, lien, **plus):
        return {'nom': nom, 'famille': famille, 'source': 'grotte_et_glyphes', 'image': im, 'licence': 'CC0', 'auteurs': auteurs, 'liens': [lien], **plus}
    grotte = os.path.join(packs, 'opp2017-cave-and-mine-cart', 'opp3_cave_tiles', 'environment')
    chaser = ('Chasersgaming', oga + 'opp2017-cave-and-mine-cart')
    for f, nom in (('tile_cave_bg_crystal', 'cristaux'), ('tile_cave_bg_fluo', 'champignons_lumineux'), ('tile_cave_bg_lava', 'roche_en_fusion'),
                   ('tile_cave_bg_objects', 'rocher_de_grotte'), ('tile_cave_rail', 'rail_de_mine')):
        im = lire(os.path.join(grotte, 'tiles', 'cave', f + '.png'))
        yield fiche('planche_' + nom, 'grotte', im, *chaser, type='planche')
        for i, o in enumerate(decouper_objets(im), 1):
            yield fiche(f'{nom}_{i:02d}', 'grotte', o, *chaser, planche='planche_' + nom)
    yield fiche('planche_paroi_de_grotte', 'grotte', lire(os.path.join(grotte, 'tiles', 'cave', 'tile_cave_bg_rock.png')), *chaser, type='planche')
    yield fiche('fond_de_grotte', 'grotte', lire(os.path.join(grotte, 'background', 'bg_cave.png')), *chaser)
    glyphes = lire(os.path.join(packs, 'tiny-magic-glyphs', 'glyphs-outlined-noglow-alpha.png'))
    flesher = ('Emcee Flesher', oga + 'tiny-magic-glyphs')
    n = 0
    for y in range(0, glyphes.height, 8):
        for x in range(0, glyphes.width, 8):
            g = glyphes.crop((x, y, x + 8, y + 8))
            if g.getbbox() and any(p[3] and sum(p[:3]) > 380 for _, p in g.getcolors()):
                n += 1
                if n in ROUES:
                    glyphes.paste((0, 0, 0, 0), (x, y, x + 8, y + 8))
                    continue
                yield fiche(f'glyphe_{n:03d}', 'glyphes', g, *flesher, planche='planche_glyphes_magiques')
    yield fiche('planche_glyphes_magiques', 'glyphes', glyphes, *flesher, type='planche')
    yield fiche('anim_trainee_d_epee', 'effets', lire(os.path.join(packs, 'pixel-art-sword-slash-effect', 'pixel_art_sword_slash_sprites.png')),
                'tbbk', oga + 'pixel-art-sword-slash-effect', type='animation', images=9, case=[64, 47])
    mots = {'hit-spark': 'etincelle', 'explosion': 'explosion', 'magic': 'magie', 'fire': 'feu', 'frost': 'givre', 'ice': 'glace', 'toxic': 'poison',
            'poison': 'poison', 'gold': 'or', 'arcane': 'arcane', 'holy': 'lumiere', 'white': 'blanche'}
    for f in sorted(glob.glob(os.path.join(packs, 'free-pixel-effects', '**', '*.png'), recursive=True)):
        im, nom = lire(f), os.path.basename(f)[:-4]
        for a, b in mots.items():
            nom = nom.replace(a, b)
        yield fiche('fx_' + slug(nom), 'effets', im, 'cs5475', 'https://store.godotengine.org/asset/cs5475/free-pixel-effects/',
                    type='animation', images=im.width // im.height, case=[im.height, im.height])


def kenney(tiddy):
    def fiche(nom, famille, f, page):
        return {'nom': nom, 'famille': famille, 'source': 'kenney', 'image': lire(f), 'licence': 'CC0', 'auteurs': 'Kenney',
                'liens': ['https://kenney.nl/assets/' + page]}
    base = os.path.join(tiddy, 'ui', 'fantasy-ui-borders', 'PNG', 'Default')
    noms = {'Border': 'bordure', 'Divider': 'separateur', 'Divider Fade': 'separateur_fondu', 'Panel': 'panneau',
            'Transparent border': 'bordure_ajouree', 'Transparent center': 'cadre_evide'}
    for d in sorted(os.listdir(base)):
        for f in sorted(glob.glob(os.path.join(base, d, '*.png'))):
            yield fiche(f"ui_{noms.get(d, slug(d))}_{re.findall(r'(\d+)\.png$', f)[0]}", 'interface', f, 'fantasy-ui-borders')
    for f in sorted(glob.glob(os.path.join(tiddy, 'ui', 'cartography-pack', 'PNG', 'Default', '*.png'))):
        brut = re.sub(r'([a-z])([A-Z0-9])', r'\1_\2', os.path.basename(f)[:-4]).lower()
        yield fiche('carte_' + slug('_'.join(CARTE.get(m, m) for m in brut.split('_'))), 'symboles_de_carte', f, 'cartography-pack')


SOURCES = {
    'luizmelo': {'nom': 'LuizMelo, héros, créatures et animaux animés', 'url': SITE, 'version': 'packs relevés le 24/11/2026',
                 'note': 'Vue de profil, tournés vers la droite, 35 à 80 px de haut comme nos sprites : la meilleure référence pour le rythme et les poses. '
                         'À étudier et à redessiner, pas à montrer tels quels à côté de nos personnages (contours et visages différents).'},
    'pvfx': {'nom': 'PVFX Foundry, 101 effets animés', 'url': 'https://github.com/wsk-builds/pvfx-foundry', 'version': '1.0.0',
             'note': 'Feu, glace, foudre, terre, ombre, lumière, eau, vent, impacts, traînées, poussière. Durée de chaque image et point d\'ancrage fournis. '
                     'Effets dessinés par un programme de l\'auteur.'},
    'grotte_et_glyphes': {'nom': 'Grotte, rails de mine, glyphes et étincelles', 'url': 'https://github.com/sigco3111/assets-2d-pixel', 'version': 'cc6fdb0',
                          'note': 'Cristaux, champignons lumineux et rails pour les mines des Alpages ; petits glyphes de 8 px pour les objets runés.'},
    'kenney': {'nom': 'Kenney, cadres d\'interface et symboles de carte', 'url': 'https://kenney.nl', 'version': 'copie de github.com/tiddybub/2d-assets',
               'note': 'Bordures et séparateurs pour les menus et le cahier ; symboles à l\'encre pour une carte sur parchemin.'},
}

if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    packs, dossier_pvfx, tiddy = sys.argv[1:]
    pieces = [*luizmelo(packs), *pvfx(dossier_pvfx), *divers(packs), *kenney(tiddy)]
    faites = enregistrer(pieces, SOURCES)
    for cle in SOURCES:
        print(cle, sum(p['source'] == cle for p in faites))
