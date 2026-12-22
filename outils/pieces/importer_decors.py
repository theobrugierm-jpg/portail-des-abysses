"""Importe des décors, objets, créatures et effets libres (CC0 / CC-BY / OGA-BY) dans pieces/externes/.

Sources (à cloner à part, hors du dépôt) :
  lpc_decors : https://github.com/ElizaWy/LPC                       (OGA-BY 3.0, auteurs dans les Credits.txt)
  icones     : https://github.com/AntumDeluge/game-resources        (icônes CC0, quelques animaux et statues)
  pixelboy   : https://github.com/sparklinlabs/superpowers-asset-packs            (CC0)
  dcss_monde, effets, cadres : https://github.com/papyszoo/cc0-public-domain-sprites   (CC0)

Usage (depuis la racine du dépôt) :
  python3 outils/pieces/importer_decors.py <clone LPC ElizaWy> <clone game-resources> <clone superpowers> <clone cc0-sprites>

Ce que fait le script :
  - garde chaque planche entière (toutes les couleurs, toutes les images d'animation) ;
  - découpe en plus les planches d'objets (dernière colonne de la table LPC) en objets séparés à fond transparent.
    Une même forme en dix couleurs ne donne qu'un seul objet : les autres couleurs restent visibles sur la planche ;
  - écarte ce qui n'existe pas à Varennes (frigo, télévision, armes à feu...) ;
  - vérifie les licences et complète catalogue.json et CREDITS.md (voir catalogue_externes.py).
"""
import glob, os, re, subprocess, sys
from PIL import Image
from catalogue_externes import enregistrer

SOURCES = {
    'lpc_decors': {'nom': 'LPC Revised (Eliza Wyatt et la communauté LPC)', 'url': 'https://github.com/ElizaWy/LPC',
                   'note': 'Grille de 32 px, vue de dessus 3/4, contours colorés : la source la plus proche de nos villages et intérieurs.'},
    'icones': {'nom': 'Icônes, animaux et statues libres', 'url': 'https://github.com/AntumDeluge/game-resources',
               'note': 'Objets d\'inventaire en 32 et 64 px, animaux qui marchent dans 4 directions, statues et fontaines.'},
    'pixelboy': {'nom': 'Pixel-boy, packs Superpowers', 'url': 'https://github.com/sparklinlabs/superpowers-asset-packs',
                 'note': 'Fonds de paysages et de combat, objets, blasons et effets par élément. Aplats plus francs que notre style.'},
    'dcss_monde': {'nom': 'Dungeon Crawl Stone Soup, créatures et donjons', 'url': 'https://github.com/papyszoo/cc0-public-domain-sprites',
                   'note': 'Tuiles de 32 px à l\'ancienne : bonnes idées de silhouettes, à redessiner plutôt qu\'à reprendre telles quelles.'},
    'effets': {'nom': 'Effets et potions animés', 'url': 'https://github.com/papyszoo/cc0-public-domain-sprites',
               'note': 'Planches d\'animation : les images se lisent de gauche à droite, puis de haut en bas.'},
    'cadres': {'nom': 'Cadres d\'interface Kenney', 'url': 'https://github.com/papyszoo/cc0-public-domain-sprites',
               'note': 'Cadres blancs à recolorer, pour les fiches et le livre.'},
}

# --- LPC Revised : dossier -> (planche, famille, nom français, titre dans Credits.txt, découpe) ----------------------
# découpe : 0 = planche seule ; 1 = un objet par groupe de pixels qui se touchent ; 32 = une case de 32 px par objet
LPC = {
    'Objects/Furniture': [
        ('Barrel', 'meubles', 'tonneaux', 'Barrel', 1), ('Cabinet', 'meubles', 'armoires', 'Cabinet', 1),
        ('Cauldron', 'cuisine', 'chaudrons', 'Cauldron', 1), ('Chest', 'meubles', 'coffres', 'Chest', 1),
        ('Christmas Tree', 'fetes', 'sapin_de_fete', 'Christmas Tree', 1),
        ('Clock, Grandfather', 'meubles', 'horloge', 'Clock, Grandfather', 1),
        ('Countertop', 'cuisine', 'plans_de_travail', 'Countertop', 1), ('Crate', 'meubles', 'caisses', 'Crate', 1),
        ('Desk, Vanity', 'meubles', 'coiffeuse', 'Desk, Vanity', 1), ('Dresser', 'meubles', 'commodes', 'Dresser', 1),
        ('End Table', 'meubles', 'gueridons', 'End Table', 1), ('Fireplace, Cast Iron', 'cuisine', 'poele_en_fonte', 'Fireplace, Cast Iron', 1),
        ('Fireplace', 'cuisine', 'cheminees', 'Fireplace', 1), ('Ladder', 'meubles', 'echelles', 'Ladder', 1),
        ('Lighting, Floor', 'lumieres', 'lampadaires_interieur', 'Lighting, Floor', 1),
        ('Lighting, Outdoors', 'lumieres', 'lampadaire_de_rue', 'Lighting, Outdoors', 1),
        ('Mirror, Standing', 'meubles', 'miroir_sur_pied', 'Mirror, Standing', 1), ('Planter', 'nature', 'jardinieres', 'Planter', 1),
        ('Sawhorse', 'metiers', 'treteaux', 'Sawhorse', 1), ('Shavehorse', 'metiers', 'banc_a_planer', 'Shavehorse', 1),
        ('Shelf', 'meubles', 'etageres', 'Shelf', 1), ('Standing Screen', 'meubles', 'paravents', 'Standing Screen', 1),
        ('Stone Slab', 'statues', 'dalles_de_pierre', 'Stone Slabs', 1), ('Table, Card', 'meubles', 'table_de_jeu', 'Tables, Card', 1),
        ('Table, Ornate Wood', 'meubles', 'tables_ornees', 'Tables, Ornate Wood', 1),
        ('Table, Rough Wood', 'meubles', 'tables_rustiques', 'Tables, Rough Wood', 1),
        ('Table, Workshop', 'metiers', 'tables_d_atelier', 'Tables, Workshop', 1), ('Trough', 'metiers', 'abreuvoirs', 'Trough', 1),
        ('Vase-Studies', 'objets', 'vases', 'Vase Studies', 1), ('Wolf Stone', 'statues', 'pierre_au_loup', 'Wolf Stone', 1),
        ('Workbench, Carpentry', 'metiers', 'etabli_de_menuisier', 'Workbench, Carpentry', 1),
        ('Workbench, Wire Drawing', 'metiers', 'banc_de_trefileur', 'Workbench, Wire Drawing', 1)],
    'Objects/Furniture/Beds': [
        ('Beds, Child', 'meubles', 'lits_enfant', "Children's Beds", 1), ('Beds, Double', 'meubles', 'lits_doubles_a', 'Double Beds', 1),
        ('Beds, Double B', 'meubles', 'lits_doubles_b', 'Double Beds', 1), ('Beds, Double C', 'meubles', 'lits_doubles_c', 'Double Beds', 0),
        ('Beds, Single  A', 'meubles', 'lits_simples_a', 'Single Beds A', 1), ('Beds, Single B', 'meubles', 'lits_simples_b', 'Single Beds B', 1)],
    'Objects/Furniture/Seating': [
        ('Bar Stools', 'meubles', 'tabourets_de_bar', 'Bar Stools', 1)] + [
        (f'Chair, Dining {x}', 'meubles', f'chaises_{x.lower()}', 'Chair, Dining (all)', 32) for x in 'ABCDEF'] + [
        ('Chair, Sofa A', 'meubles', 'fauteuils_a', 'Chair, Sofa (all)', 32), ('Chair, Sofa B', 'meubles', 'fauteuils_b', 'Chair, Sofa (all)', 32),
        ('Loveseat, Small - Formal A', 'meubles', 'banquettes', 'Loveseat, Formal (all)', 0),
        ('Ottoman, Long A', 'meubles', 'bancs_rembourres', 'Ottoman (all)', 1), ('Ottoman, Small A', 'meubles', 'poufs', 'Ottoman (all)', 1),
        ('Thrones', 'meubles', 'trones', 'Thrones', 0)],
    'Objects/Furniture/Smithing': [
        ('Anvils', 'metiers', 'enclumes', 'Anvil', 1), ('Bellows', 'metiers', 'soufflets_de_forge', 'Bellows', 1),
        ('Coal Piles', 'metiers', 'tas_de_charbon', 'Coal Pile', 1), ('Forge A', 'metiers', 'forge', 'Forge', 1),
        ('Furnace A', 'metiers', 'fourneau', 'Furnace', 1), ('Grindstone', 'metiers', 'meule_a_aiguiser', 'Grindstone', 1),
        ('Smelter', 'metiers', 'fonderie', 'Smelter', 1), ('Workbench, Smith', 'metiers', 'etabli_de_forgeron', 'Workbench, Smith', 1)],
    'Objects/Furniture/Sewing & Weaving': [
        ('Dress Form', 'metiers', 'mannequins_de_couture', 'Dress Forms', 1), ('Loom', 'metiers', 'metiers_a_tisser', 'Loom', 1),
        ('Spinning Wheel', 'metiers', 'rouets', 'Spinning Wheel', 1), ('Workbench, Sewing', 'metiers', 'etabli_de_couture', 'Workbench, Sewing', 1)],
    'Objects/Furniture/Rugs': [
        ('Diamond Rug, tiling', 'textiles', 'tapis_losanges', 'Diamond Rug', 0), ('Swirling Vine Rug', 'textiles', 'tapis_lianes', 'Swirling Vine', 0)],
    'Objects/Small Items': [
        ('Baskets A', 'objets', 'paniers', 'Baskets', 1), ('Boxes', 'objets', 'boites', 'Boxes', 1), ('Buckets', 'objets', 'seaux', 'Buckets', 1),
        ('Dishes A', 'cuisine', 'vaisselle', 'Dishes', 1), ('Dungeon Elements', 'donjon', 'details_de_donjon', 'Dungeon Elements', 1),
        ('Fire, Camp', 'lumieres', 'feu_de_camp', 'Fire, Camp', 1), ('Fire, Fireplace', 'lumieres', 'feu_de_cheminee', 'Fire, Fireplace', 1),
        ('Fireplace, Accessories A', 'cuisine', 'accessoires_de_cheminee', 'Fireplace Accessories', 1),
        ('Flowers', 'nature', 'bouquets', 'Flowers', 1), ('Games', 'objets', 'jeux_de_table', 'Games', 1),
        ('Hay & Straw', 'metiers', 'foin_et_paille', 'Hay & Straw', 1), ('Kitchen Clutter A', 'cuisine', 'ustensiles_de_cuisine', 'Kitchen Clutter', 1),
        ('Lighting, Table', 'lumieres', 'bougies_et_lampes', 'Lighting, Tabletop', 1), ('Loose Paper', 'livres', 'feuilles_volantes', 'Loose Paper', 1),
        ('Lumber', 'metiers', 'bois_de_charpente', 'Lumber', 1), ('Pillows', 'textiles', 'oreillers', 'Pillows', 1),
        ('Presents', 'fetes', 'cadeaux', 'Presents', 1), ('Skeletons A', 'donjon', 'squelettes', 'Skeletons', 1),
        ('Tabletop Portraits', 'decor_mural', 'petits_cadres', 'Tabletop Pictures', 1),
        ('Tools, Carpentry', 'metiers', 'outils_de_menuisier', 'Tools, Carpentry', 1),
        ('Tools, Sewing', 'metiers', 'outils_de_couture', 'Tools, Sewing', 1), ('Tools, Smithing', 'metiers', 'outils_de_forgeron', 'Tools, Smithing', 1)],
    'Objects/Small Items/Fabric': [
        ('Fabric Baskets', 'textiles', 'paniers_de_tissu', 'Fabric Baskets', 1),
        ('Fabric Rolls, Groups', 'textiles', 'rouleaux_de_tissu_groupes', 'Fabric Rolls, Groups', 1),
        ('Fabric Rolls', 'textiles', 'rouleaux_de_tissu', 'Fabric Rolls', 1)],
    'Objects/Small Items/Food': [
        ('Bread A', 'nourriture', 'pains_a', 'Bread A', 1), ('Bread B', 'nourriture', 'pains_b', 'Bread B', 1),
        ('Bread C', 'nourriture', 'pains_c', 'Bread C', 1), ('Butter', 'nourriture', 'beurre', 'Butter', 1),
        ('Cheese A', 'nourriture', 'fromages_a', 'Cheese A', 1), ('Cheese B', 'nourriture', 'fromages_b', 'Cheese B', 1),
        ('Dessert', 'nourriture', 'desserts', 'Dessert', 1), ('Eggs', 'nourriture', 'oeufs', 'Eggs', 1),
        ('Fruit A', 'nourriture', 'fruits_a', 'Fruit A', 1), ('Fruit B', 'nourriture', 'fruits_b', 'Fruit B', 0),
        ('Grains, Grasses', 'nourriture', 'cereales', 'Grains, Grasses', 0), ('Herbs & Spices', 'nourriture', 'herbes_et_epices', 'Herbs & Spices', 0),
        ('Meals', 'nourriture', 'plats', 'Meals', 1), ('Meats A', 'nourriture', 'viandes_a', 'Meats A', 1),
        ('Meats B', 'nourriture', 'viandes_b', 'Meats B', 1), ('Mushrooms', 'nourriture', 'champignons_cueillis', 'Mushrooms', 0),
        ('Nuts', 'nourriture', 'noix', 'Nuts', 0), ('Seafood A', 'nourriture', 'poissons_et_fruits_de_mer', 'Seafood A', 1),
        ('Tea, Coffee, Medicinal Herbs', 'nourriture', 'plantes_medicinales', 'Tea, Coffee, Medicinal Herbs', 0),
        ('Vegetables A', 'nourriture', 'legumes_a', 'Vegetables A', 0), ('Vegetables B', 'nourriture', 'legumes_b', 'Vegetables B', 1),
        ('Vegetables C', 'nourriture', 'legumes_c', 'Vegetables C', 0)],
    'Objects/Small Items/Ores & Ingots': [
        ('Alloys', 'minerais', 'lingots_alliages', 'Alloys & Ores', 1), ('Ore, Coal', 'minerais', 'charbon', 'Alloys & Ores', 1),
        ('Ore, Copper', 'minerais', 'cuivre', 'Alloys & Ores', 1), ('Ore, Gold', 'minerais', 'or', 'Alloys & Ores', 1),
        ('Ore, Iron', 'minerais', 'fer', 'Alloys & Ores', 1), ('Ore, Silver', 'minerais', 'argent', 'Alloys & Ores', 1),
        ('Ore, Stone', 'minerais', 'pierre', 'Alloys & Ores', 1), ('Ore, Tin', 'minerais', 'etain', 'Alloys & Ores', 1)],
    'Objects/Wall Items': [
        ('Christmas Wall Decor', 'fetes', 'guirlandes_murales', 'Christmas Wall Decor', 1), ('Curtains', 'textiles', 'rideaux', 'Curtains', 1),
        ('Lighting, Wall', 'lumieres', 'torches_et_appliques', 'Lighting, Wall', 1), ('Mirrors', 'decor_mural', 'miroirs', 'Mirrors', 1),
        ('Paintings, Landscape', 'decor_mural', 'tableaux_paysages', 'Paintings, Landscape', 1),
        ('Paintings, Portraits', 'decor_mural', 'tableaux_portraits', 'Paintings, Portraits', 1),
        ('Paintings, Still Life', 'decor_mural', 'tableaux_natures_mortes', 'Paintings, Still Life', 1)],
    'Structure/Bridges': [
        ('Drawbridge A', 'architecture', 'pont_levis', 'Drawbridge A', 0),
        ('Rope Bridge A - Rails', 'architecture', 'pont_de_corde', 'Rope Bridge A (rails, no rails)', 0),
        ('Wood Bridge A - Rails', 'architecture', 'pont_de_bois_a_rambardes', 'Wood Bridge A (rails, no rails)', 0),
        ('Wood Bridge A - No Rails', 'architecture', 'pont_de_bois', 'Wood Bridge A (rails, no rails)', 0)],
    'Structure/Doors/32x48px Doors': [
        ('12 Panel Door A', 'architecture', 'portes_a', '12-Panel Door, 15-Panel Door', 0),
        ('12 Panel Door B', 'architecture', 'portes_b', '12-Panel Door, 15-Panel Door', 0),
        ('Barred Prison Door A', 'architecture', 'porte_de_prison', 'Prison Door', 0), ('Doorframe A', 'architecture', 'encadrements_a', 'Doorframe A', 0),
        ('Doorframe B', 'architecture', 'encadrements_b', 'Doorframe B', 0)],
    'Structure/Doors/64x64px Arched Doors': [
        ('Arched Doorway A', 'architecture', 'arches_de_porte', 'Arched Doorway A', 0),
        ('Arched Double Doors A', 'architecture', 'portes_doubles_cintrees', 'Arched Double Doors', 0)],
    'Structure/Fences': [
        ('Ornamental Fence A', 'architecture', 'barriere_ornee_a', 'Ornamental Fence A', 0),
        ('Ornamental Fence B', 'architecture', 'barriere_ornee_b', 'Ornamental Fence B', 0), ('Plain Fence A', 'architecture', 'barriere_simple', 'Plain Fence A', 0)],
    'Structure/Floor': [
        ('Diamond Tile A', 'sols_et_murs', 'sol_losanges_a', 'Diamond Tile A', 0), ('Diamond Tile B', 'sols_et_murs', 'sol_losanges_b', 'Diamond Tile B', 0),
        ('Diamond Tile C', 'sols_et_murs', 'sol_losanges_c', 'Diamond Tile C', 0), ('Tile A', 'sols_et_murs', 'carrelage_a', 'Tile A', 0),
        ('Tile B', 'sols_et_murs', 'carrelage_b', 'Tile B', 0), ('Tile C', 'sols_et_murs', 'carrelage_c', 'Tile C', 0),
        ('Floral Carpet A', 'sols_et_murs', 'moquette_florale', 'Floral Carpet A', 0), ('Gritty Dirt', 'sols_et_murs', 'terre_battue', 'Gritty Dirt', 0),
        ('Herringbone A', 'sols_et_murs', 'parquet_chevrons', 'Herringbone', 0), ('Wood Floor A', 'sols_et_murs', 'parquet_a', 'Wood Floor A', 0),
        ('Wood Floor B', 'sols_et_murs', 'parquet_b', 'Wood Floor B', 0)],
    'Structure/Misc': [
        ('Fountain A', 'statues', 'fontaine', 'Fountain A', 0), ('Pool A', 'architecture', 'bassin', 'Pool A', 0),
        ('Prison A', 'architecture', 'grilles_de_prison', 'Prison A', 0), ('Trellis A', 'architecture', 'treillis', 'Trellis A', 0)],
    'Structure/Pillars': [
        ('Floral Pillar A', 'architecture', 'piliers_fleuris', 'Floral Pillar A', 0), ('Stone Pillar A', 'architecture', 'piliers_de_pierre', 'Stone Pillar A', 0)],
    'Structure/Platforms': [
        ('Cement Platform A', 'architecture', 'estrade_de_pierre', 'Cement Platform A', 0), ('Dias with Steps A', 'architecture', 'estrade_de_trone', 'Dias with Steps A', 0)],
    'Structure/Roofing': [
        ('Adobe Brick Roof', 'architecture', 'toit_terrasse_brique', 'Adobe Brick Roof', 0), ('Adobe Stucco Roof', 'architecture', 'toit_terrasse_enduit', 'Adobe Stucco Roof', 0),
        ('Brick Chimney A', 'architecture', 'cheminees_de_toit', 'Brick Chimney A', 0), ('Flat Shingle Roof A', 'architecture', 'toit_plat_bardeaux', 'Flat Shingle Roof A', 0),
        ('Gable Shingle Roof A', 'architecture', 'toit_a_pignon', 'Gable Shingle Roof A', 0), ('Hipped Shingle Roof A', 'architecture', 'toit_en_croupe', 'Hipped Shingle Roof A', 0),
        ('Roof Trim', 'architecture', 'bordures_de_toit', 'Roof Trim A', 0)],
    'Structure/Signs': [
        ('Sign Backgrounds A', 'architecture', 'enseignes', 'Sign Backgrounds A', 0), ('Sign Icons A', 'architecture', 'icones_d_enseignes', 'Sign Icons A', 0)],
    'Structure/Stairs': [
        ('Cement Stairs A', 'architecture', 'escalier_de_pierre', 'Cement Stairs A', 0), ('Formal Interior Stairs A', 'architecture', 'escalier_noble', 'Formal Interior Stairs A', 0),
        ('Short Steps A', 'architecture', 'marches', 'Short Steps A', 0), ('Wood Interior Stairs A', 'architecture', 'escalier_de_bois_a', 'Wood Interior Stairs A', 0),
        ('Wood Interior Stairs B', 'architecture', 'escalier_de_bois_b', 'Wood Interior Stairs B', 0)],
    'Structure/Structures': [
        ('Brick House A', 'architecture', 'maison_de_brique_a', 'Brick House A', 0), ('Brick House B', 'architecture', 'maison_de_brique_b', 'Brick House B', 0),
        ('Paneled House A', 'architecture', 'maison_a_bardage', 'Paneled House A', 0)],
    'Structure/Walls': [
        ('Adobe Brick Wall', 'sols_et_murs', 'mur_de_briques_crues', 'Adobe Brick Wall', 0), ('Adobe Stucco Wall', 'sols_et_murs', 'mur_enduit', 'Adobe Stucco Wall', 0),
        ('Brick Wall A', 'sols_et_murs', 'mur_de_briques_a', 'Brick Wall A', 0), ('Brick Wall B', 'sols_et_murs', 'mur_de_briques_b', 'Brick Wall B', 0),
        ('Floral Wallpaper A', 'sols_et_murs', 'papier_peint_floral', 'Floral Wallpaper A', 0), ('Grainy Plain Wall', 'sols_et_murs', 'mur_grene', 'Grainy Plain Wall', 0),
        ('Half-Wall Paneling A', 'sols_et_murs', 'demi_lambris', 'Half-Wall Paneling A', 0), ('Jagged Stone Walls', 'sols_et_murs', 'mur_de_pierres_brutes', 'Jagged Stone Walls', 0),
        ('Panels A', 'sols_et_murs', 'lambris', 'Panels A', 0), ('Siding, Plain', 'sols_et_murs', 'bardage', 'Siding, Plain', 0)],
    'Structure/Windows': [
        ('Ornamental Windows A', 'architecture', 'fenetres_ornees_a', 'Ornamental Windows A', 0), ('Ornamental Windows B', 'architecture', 'fenetres_ornees_b', 'Ornamental Windows B', 0),
        ('Stone Windows A', 'architecture', 'fenetres_de_pierre', 'Stone Windows A', 0), ('Window Awnings A', 'architecture', 'auvents', 'Window Awnings A', 0)],
    'Terrain': [
        ('Rocks, Cliffs', 'nature', 'rochers_de_falaise', 'Rocks', 1), ('Rocks, Grasslands', 'nature', 'rochers', 'Rocks', 1),
        ('Waterfall', 'terrains', 'cascade', 'Waterfall', 0), ('ice-shallows', 'terrains', 'glace', 'Ice-Shallows', 0),
        ('tilled_soil', 'terrains', 'terre_labouree', 'Tilled Soil', 0), ('flowers', 'nature', 'fleurs', 'Flowers', 1),
        ('mushrooms', 'nature', 'champignons', 'Mushrooms', 1), ('cliff_winter_ice', 'terrains', 'falaises_hiver_glace', 'Cliff (all seasons)', 0),
        ('terrain_winter_ice', 'terrains', 'terrain_hiver_glace', 'Terrain (all seasons)', 0)] + [
        (f'{en}_{s_en}', fam, f'{fr}_{s_fr}', titre, coupe)
        for s_en, s_fr in (('spring', 'printemps'), ('summer', 'ete'), ('autumn', 'automne'), ('winter', 'hiver'))
        for en, fam, fr, titre, coupe in (('trees', 'nature', 'arbres', 'Trees (all seasons)', 1), ('plants', 'nature', 'plantes', 'Plants (all seasons)', 1),
                                          ('wildflowers', 'nature', 'fleurs_sauvages', 'Wildflowers', 0), ('cliff', 'terrains', 'falaises', 'Cliff (all seasons)', 0),
                                          ('terrain', 'terrains', 'terrain', 'Terrain (all seasons)', 0))],
    'FX': [('Splash', 'effets', 'eclaboussure', 'Splash', 0), ('Water Reflections', 'effets', 'reflets_sur_l_eau', 'Water Reflections', 0),
           ('WaterRipple', 'effets', 'ronds_dans_l_eau', 'Water Ripple', 0)],
}
PIXELS_MIN = 40   # en dessous, un morceau isolé est une miette de la planche, pas un objet


def lire(chemin):
    return Image.open(chemin).convert('RGBA')


def rogner(im):
    boite = im.getchannel('A').getbbox()
    return im.crop(boite) if boite else None


def credits_lpc(dossier):
    """Lit le Credits.txt du dossier (ou du parent le plus proche) : titre -> (auteurs, liens, licence)."""
    while not os.path.exists(os.path.join(dossier, 'Credits.txt')):
        dossier = os.path.dirname(dossier)
    with open(os.path.join(dossier, 'Credits.txt'), encoding='utf-8') as f:
        lignes = f.read().splitlines()
    blocs, titre = {}, None
    for i, l in enumerate(lignes):
        if i + 1 < len(lignes) and re.fullmatch(r'-{5,}\s*', lignes[i + 1]):
            titre = l.strip()
            blocs[titre] = {'auteurs': '', 'liens': [], 'licence': ''}
        elif titre and ':' in l:
            cle, valeur = (x.strip() for x in l.split(':', 1))
            if cle == 'ARTIST(S)':
                blocs[titre]['auteurs'] = valeur
            elif cle == 'SOURCE':
                blocs[titre]['liens'].append(valeur)
            elif cle == 'LICENSE':
                blocs[titre]['licence'] = 'OGA-BY 3.0' if valeur.upper().startswith('OGA-BY 3.0') else valeur
    return blocs


def objets(im):
    """Morceaux séparés d'une planche (pixels qui se touchent), sans les doublons de forme (recolorations)."""
    w, h = im.size
    alpha, px = im.getchannel('A').tobytes(), im.load()
    vu, formes = bytearray(w * h), set()
    for depart in range(w * h):
        if not alpha[depart] or vu[depart]:
            continue
        vu[depart], pile, points = 1, [depart], []
        while pile:
            p = pile.pop()
            points.append(p)
            x, y = p % w, p // w
            for yy in range(max(0, y - 1), min(h, y + 2)):
                for xx in range(max(0, x - 1), min(w, x + 2)):
                    q = yy * w + xx
                    if alpha[q] and not vu[q]:
                        vu[q] = 1
                        pile.append(q)
        if len(points) < PIXELS_MIN:
            continue
        xs, ys = [p % w for p in points], [p // w for p in points]
        x0, y0 = min(xs), min(ys)
        forme = frozenset(zip((x - x0 for x in xs), (y - y0 for y in ys)))
        if forme in formes:
            continue
        formes.add(forme)
        sortie = Image.new('RGBA', (max(xs) - x0 + 1, max(ys) - y0 + 1))
        for x, y in zip(xs, ys):
            sortie.putpixel((x - x0, y - y0), px[x, y])
        yield sortie


def cases(im, cote):
    """Objets d'une planche rangée en cases carrées, quand les objets voisins se touchent."""
    formes = set()
    for y in range(0, im.height, cote):
        for x in range(0, im.width, cote):
            m = rogner(im.crop((x, y, x + cote, y + cote)))
            if not m:
                continue
            forme = (m.size, m.getchannel('A').tobytes())
            if forme not in formes and sum(a > 0 for a in forme[1]) >= PIXELS_MIN:
                formes.add(forme)
                yield m


def lpc_decors(base):
    for sous, planches in LPC.items():
        credits = credits_lpc(os.path.join(base, sous))
        for fichier, famille, nom, titre, couper in planches:
            c = credits[titre]
            commun = {'famille': famille, 'source': 'lpc_decors', 'licence': c['licence'], 'auteurs': c['auteurs'],
                      'liens': c['liens'] or [SOURCES['lpc_decors']['url']]}
            im = lire(os.path.join(base, sous, fichier + '.png'))
            nom = 'decor_' + nom
            morceaux = [] if not couper else list(objets(im) if couper == 1 else cases(im, couper))
            if len(morceaux) == 1 and morceaux[0].width * morceaux[0].height > 0.7 * im.width * im.height:
                morceaux = []   # la planche est déjà l'objet
            yield {**commun, 'nom': nom, 'image': im, 'type': 'planche'}
            for i, m in enumerate(morceaux, 1):
                yield {**commun, 'nom': f'{nom}_{i:02d}', 'image': m, 'planche': nom}


# --- Icônes, animaux, statues ------------------------------------------------------------------------------------------
# famille du dépôt d'origine -> notre famille
ICONES = {'award': 'bijoux', 'axe': 'armes', 'book': 'livres', 'club': 'armes', 'currency': 'tresors', 'document': 'livres', 'flail': 'armes',
          'food': 'nourriture', 'footgear': 'pieds', 'gem': 'minerais', 'hammer': 'armes', 'hand': 'gants', 'headgear': 'coiffes', 'ingot': 'minerais',
          'jewelry': 'bijoux', 'key': 'tresors', 'light': 'lumieres', 'mineral': 'minerais', 'polearm': 'armes', 'potion': 'potions', 'ranged': 'armes',
          'shield': 'boucliers', 'stave': 'armes', 'storage': 'tresors', 'sword': 'armes', 'tableware': 'cuisine', 'tool': 'outils', 'torso': 'armures',
          'whip': 'armes'}
ICONES_AUTEURS = {'7Soul1': ('32x32', '7Soul1', 'https://opengameart.org/content/496-pixel-art-icons-for-medievalfantasy-rpg'),
                  'LordNeo': ('64x64', 'LordNeo', 'https://opengameart.org/node/11602'),
                  'Jetrel': ('32x32', 'Jetrel (Richard Kettering)', 'https://opengameart.org/node/4531'),
                  'henrysoftware': ('32x32', 'Henry Software', 'https://henrysoftware.itch.io/pixel-food')}
ICONES_EXCLUES = r'kunai|shurikin|katana|candycane|gift|sushi|sake|calendar|mijolnir|hot_dog|burger|avocado|dragonfruit|kiwi'
GR = 'https://opengameart.org/'
# (chemin, famille, nom, licence, auteurs, lien) ; les versions du dépôt en CC-BY-SA (cheval, chat, castor...) sont exclues
DIVERS = [
    ('sprite/animal/bat/PNG/32x32/bat-orig.png', 'animaux', 'chauve_souris', 'OGA-BY 3.0', 'bagzie', 'node/26447'),
    ('sprite/animal/deer/PNG/32x32/deer-f-orig.png', 'animaux', 'biche', 'CC-BY 3.0', 'Calciumtrice', 'node/51561'),
    ('sprite/animal/deer/PNG/32x32/deer-m-orig.png', 'animaux', 'cerf', 'CC-BY 3.0', 'Calciumtrice', 'node/51561'),
    ('sprite/animal/chicken/PNG/32x32/chicken.png', 'animaux', 'poule', 'CC-BY 3.0', 'Daniel Eddeland (daneeklu), adapté par Jordan Irwin (AntumDeluge)', 'node/11629'),
    ('sprite/animal/chick/PNG/chick_24x24.png', 'animaux', 'poussin', 'CC0', 'Shepardskin, adapté par Jordan Irwin (AntumDeluge)', 'node/21393'),
    ('sprite/animal/rabbit/PNG/bunnysheet5.png', 'animaux', 'lapin', 'OGA-BY 3.0', 'Stephen Challener (Redshrike)', 'node/14851'),
    ('sprite/animal/wolf/PNG/original-wolfsheet2.png', 'animaux', 'loup', 'CC0', 'patvanmackelberg', 'node/48199'),
    ('sprite/animal/rodent/PNG/32x32/mouse.png', 'animaux', 'souris', 'CC-BY 3.0', 'Tuomo Untinen (Reemax), adapté par Jordan Irwin (AntumDeluge)', 'node/39573'),
    ('sprite/animal/rodent/PNG/32x32/rat.png', 'animaux', 'rat', 'CC-BY 3.0', 'Tuomo Untinen (Reemax), adapté par Jordan Irwin (AntumDeluge)', 'node/39573'),
] + [(f'collection/statues-fountains/{f}.png', 'statues', nom, 'CC0', aut, lien) for f, nom, aut, lien in (
    ('static/PNG/32x32/bust', 'buste', 'Hyptosis', 'node/11192'), ('static/PNG/32x32/column', 'colonne', 'Hyptosis', 'node/11192'),
    ('static/PNG/32x32/column-2', 'colonne_antique', 'mold', 'node/82265'), ('static/PNG/32x32/fountain', 'petite_fontaine', 'Hyptosis', 'node/11192'),
    ('static/PNG/32x32/fountain-large', 'grande_fontaine', 'Hyptosis', 'node/11192'),
    ('animated/PNG/32x32/fountain-large-1', 'grande_fontaine_animee', 'Hyptosis et Zabin', 'node/11192'),
    ('static/PNG/32x32/child-pray', 'enfant_en_priere', 'Hyptosis et mold', 'node/81798'), ('static/PNG/32x32/wolf', 'statue_de_loup', 'Hyptosis et mold', 'node/81798'))]


def icones(base):
    for famille, notre in ICONES.items():
        for auteur, (taille, credit, lien) in ICONES_AUTEURS.items():
            racine = os.path.join(base, 'icon', 'CC0', famille, 'individual', auteur, taille)
            deja = set()
            for f in sorted(glob.glob(racine + '/**/*.png', recursive=True)):
                nom = os.path.splitext(os.path.basename(f))[0]
                if re.search(ICONES_EXCLUES, nom):
                    continue
                if nom in deja:   # même nom dans deux sous-dossiers
                    nom += '_b'
                deja.add(nom)
                im = rogner(lire(f))
                if im:
                    prefixe = {'7Soul1': 'ico', 'LordNeo': 'neo', 'Jetrel': 'jet', 'henrysoftware': 'miam'}[auteur]
                    yield {'nom': f'{prefixe}_{nom}', 'famille': notre, 'source': 'icones', 'image': im, 'licence': 'CC0', 'auteurs': credit, 'liens': [lien]}
    for chemin, famille, nom, licence, auteurs, lien in DIVERS:
        planche = famille == 'animaux'
        yield {'nom': nom, 'famille': famille, 'source': 'icones', 'image': lire(os.path.join(base, chemin)), 'licence': licence,
               'auteurs': auteurs, 'liens': [GR + lien], **({'type': 'animation'} if planche or 'animee' in nom else {})}


# --- Pixel-boy ---------------------------------------------------------------------------------------------------------
PB_FONDS = {1: 'foret', 2: 'chateau_fort', 3: 'dunes', 4: 'roches_rouges', 7: 'ciel', 8: 'prairie', 9: 'pyramides',
            10: 'plaine_doree', 11: 'mer', 12: 'grotte', 13: 'entrailles', 15: 'iles_volantes', 16: 'colonnes_antiques', 18: 'canyon', 19: 'lande_rouge',
            20: 'foret_dense', 22: 'fond_marin', 23: 'palissade', 24: 'sous_bois', 25: 'grotte_moussue', 26: 'neige_et_sapins', 27: 'volcan',
            28: 'collines_fleuries', 29: 'salle_de_chateau', 30: 'champs_de_ble', 32: 'arene', 33: 'chateau_sous_l_orage', 35: 'archipel',
            36: 'nuit_de_lune', 39: 'galerie_de_mine'}
PB_COMBAT = {1: 'terre_seche', 2: 'terre_seche_nuit', 3: 'desert', 4: 'desert_nuit', 5: 'plage', 6: 'plage_nuit', 7: 'neige', 8: 'neige_nuit',
             9: 'remparts', 10: 'remparts_nuit', 11: 'clairiere', 12: 'clairiere_nuit', 13: 'pre_sous_la_pluie', 14: 'pre_sous_la_pluie_nuit',
             15: 'ruines_au_couchant', 16: 'ruines_nuit', 17: 'pitons_rocheux', 18: 'pitons_rocheux_nuit', 19: 'plaine', 20: 'plaine_nuit',
             21: 'lisiere', 22: 'lisiere_nuit', 23: 'cour_de_citadelle', 24: 'cour_de_citadelle_nuit'}
PB_OBJETS = {1: 'coiffes/heaume_acier', 2: 'armures/plastron_acier', 3: 'pieds/bottes_acier', 4: 'coiffes/heaume_or', 5: 'armures/plastron_or', 6: 'pieds/bottes_or',
             10: 'potions/fiole_rouge', 11: 'potions/fiole_verte', 12: 'potions/fiole_bleue', 13: 'potions/fiole_jaune', 14: 'nourriture/pain', 15: 'nourriture/pain_noir',
             16: 'armes/lance', 17: 'lumieres/lanterne', 18: 'gants/gant_cuir', 19: 'tresors/piece_or', 20: 'tresors/piece_argent', 21: 'tresors/bourse',
             22: 'livres/parchemin', 23: 'livres/rouleau_a', 24: 'livres/rouleau_b', 25: 'livres/rouleau_c', 26: 'tresors/coupe_or', 27: 'coiffes/capuche',
             28: 'boucliers/rondache_bois', 29: 'boucliers/rondache_acier', 30: 'boucliers/rondache_or', 31: 'armes/dague_bois', 32: 'armes/dague_acier', 33: 'armes/dague_or',
             34: 'armes/arc', 35: 'armes/fleche', 36: 'bijoux/anneau_cristal', 37: 'bijoux/anneau_rubis', 38: 'bijoux/anneau_or', 39: 'bijoux/collier',
             40: 'livres/livre_rouge', 41: 'livres/livre_bleu', 42: 'livres/grimoire', 43: 'armures/manteau_rouge', 44: 'coiffes/chapeau_de_mage', 45: 'coiffes/casque_a_pointe',
             46: 'armes/lance_ornee', 47: 'potions/petite_fiole', 48: 'coiffes/casque_simple', 49: 'armes/croissant', 50: 'armures/cape_rouge', 52: 'gants/gant_blanc',
             53: 'armes/rapiere', 54: 'pieds/bottes_blanches', 55: 'outils/ancre', 57: 'minerais/diamant', 59: 'gants/gant_orange', 60: 'coiffes/bonnet_fourre',
             61: 'nourriture/jambon', 62: 'livres/livre_ouvert', 63: 'objets/amphore', 64: 'nature/liane', 65: 'nature/herbes', 66: 'boucliers/ecu_orne', 67: 'armes/coutelas',
             68: 'bijoux/bague_ornee', 69: 'armures/armure_lourde', 70: 'armures/selle', 71: 'coiffes/heaume_a_plumet', 72: 'coiffes/casque_a_corne', 74: 'boucliers/bouclier_or',
             76: 'armures/cape_or', 77: 'armes/sceptre', 78: 'armes/epee', 79: 'armures/ceinture', 80: 'armes/crosse', 81: 'armures/cape_violette'}
PB_EFFETS = {1: 'explosion', 2: 'eclair', 3: 'lames_de_feu', 4: 'croissant', 5: 'coup_de_taille', 6: 'coup_croise', 7: 'soin', 8: 'chute_de_rochers', 9: 'boule_de_feu',
             10: 'griffes', 11: 'flambee', 12: 'lumiere_sacree', 13: 'nuage_de_terre', 14: 'vent'}
PB_BLASONS = {1: 'or', 2: 'rose_croix', 3: 'rouge', 4: 'bleu', 5: 'vert_croix', 6: 'vert'}
PB_ELEMENTS = {1: 'feu', 2: 'eau', 3: 'foudre', 4: 'terre', 5: 'nature', 6: 'glace', 7: 'lumiere', 8: 'tenebres'}
PB_BATIMENTS = {1: 'forteresse', 2: 'tour', 3: 'maison_a', 4: 'echoppe', 5: 'maison_b', 6: 'arbre', 7: 'maison_c', 8: 'porte', 9: 'auberge', 10: 'hutte', 11: 'bassin',
                12: 'fontaine', 13: 'temple', 14: 'statue', 15: 'chapelle', 16: 'moulin', 17: 'chateau', 18: 'grand_arbre', 19: 'arbre_mort', 20: 'buisson', 21: 'arene'}


def pixelboy(base):
    commun = {'source': 'pixelboy', 'licence': 'CC0', 'auteurs': 'Pixel-boy', 'liens': [SOURCES['pixelboy']['url']]}

    def piece(chemin, famille, nom, rogne=True, **plus):
        im = lire(os.path.join(base, chemin))
        return {**commun, 'nom': 'pb_' + nom, 'famille': famille, 'image': rogner(im) if rogne else im, **plus}
    for n, nom in PB_FONDS.items():
        yield piece(f'backgrounds/backgrounds/{n}.png', 'fonds', 'paysage_' + nom, False)
    for n, nom in PB_COMBAT.items():
        yield piece(f'rpg-battle-system/backgrounds/{n}.png', 'fonds', 'combat_' + nom, False)
    for n, chemin in PB_OBJETS.items():
        famille, nom = chemin.split('/')
        yield piece(f'rpg-battle-system/item/{n}.png', famille, nom)
    for n, nom in PB_EFFETS.items():
        yield piece(f'rpg-battle-system/fx/{n}.png', 'effets', 'effet_' + nom, False, type='animation')
    for n in range(1, 21):
        yield piece(f'ninja-adventure/fx/{n}.png', 'effets', f'impact_{n:02d}', False, type='animation')
    for n, nom in PB_BLASONS.items():
        yield piece(f'medieval-fantasy/items/emblem/{n}.png', 'blasons', 'blason_' + nom)
    for n, nom in PB_ELEMENTS.items():
        yield piece(f'medieval-fantasy/items/element/{n}.png', 'blasons', 'element_' + nom)
    for n, nom in PB_BATIMENTS.items():
        yield piece(f'medieval-fantasy/background-elements/{n}.png', 'icones_de_carte', 'carte_' + nom)
    yield piece('medieval-fantasy/background-elements/0-tileset.png', 'terrains', 'village_medieval_16px', False, type='planche')
    yield piece('ninja-adventure/background-elements/tileset.png', 'terrains', 'village_et_saisons_16px', False, type='planche')
    for f, nom in (('dialogue-bubble', 'bulle_de_dialogue'), ('faceset-box', 'cadre_de_portrait'), ('heart', 'coeurs')):
        yield piece(f'ninja-adventure/hud/{f}.png', 'interface', nom, False)


# --- Dungeon Crawl : créatures et décors -------------------------------------------------------------------------------
MONSTRES = {
    'animaux': 'animals/bear:ours animals/black_bear:ours_noir animals/polar_bear:ours_blanc animals/wolf:loup animals/warg:warg animals/hound:chien_de_chasse '
               'animals/war_dog:chien_de_guerre animals/hog:cochon animals/sheep:mouton animals/black_sheep:mouton_noir animals/yak:yack animals/rat:rat animals/giant_bat:chauve_souris_geante '
               'animals/giant_frog:grenouille animals/giant_toad:crapaud animals/snake:serpent animals/viper:vipere animals/sea_snake:serpent_de_mer animals/salamander:salamandre '
               'animals/giant_snail:escargot animals/bumblebee:bourdon animals/queen_bee:reine_des_abeilles animals/giant_firefly:luciole animals/giant_beetle:scarabee '
               'animals/scorpion:scorpion animals/redback:araignee animals/wolf_spider:araignee_loup animals/butterfly:papillon animals/ghost_moth:papillon_fantome animals/big_fish:gros_poisson '
               'animals/shark:requin animals/jellyfish:meduse animals/electric_eel:anguille_electrique animals/crocodile:crocodile animals/snapping_turtle:tortue animals/elephant:elephant',
    'creatures': 'griffon:griffon hippogriff:hippogriffe wyvern:vouivre dragon:dragon golden_dragon:dragon_dor ice_dragon:dragon_de_glace storm_dragon:dragon_d_orage swamp_dragon:dragon_des_marais '
                 'shadow_dragon:dragon_d_ombre fire_drake:draco_de_feu lindwurm:lindwurm hydra5:hydre manticore:manticore sphinx:sphinx harpy:harpie centaur:centaure minotaur:minotaure '
                 'mermaid:sirene merfolk_plain:triton siren:naiade goblin:gobelin hobgoblin:hobgobelin kobold:kobold ogre:ogre troll:troll rock_troll:troll_de_pierre cyclops:cyclope ettin:ettin '
                 'stone_giant:geant_de_pierre frost_giant:geant_du_givre fire_giant:geant_du_feu dwarf:nain elf:elfe boggart:boggart spriggan/spriggan:spriggan spriggan/spriggan_druid:spriggan_druide '
                 'fungi_plants/wandering_mushroom:champignon_marcheur fungi_plants/oklob_plant:plante_carnivore animals/kraken_head:tete_de_kraken animals/hell_hound:chien_infernal '
                 'nonliving/fire_elemental:elementaire_de_feu nonliving/water_elemental:elementaire_d_eau nonliving/air_elemental:elementaire_d_air nonliving/earth_elemental:elementaire_de_terre '
                 'nonliving/ball_lightning:boule_de_foudre nonliving/wood_golem:golem_de_bois nonliving/stone_golem:golem_de_pierre nonliving/iron_golem:golem_de_fer nonliving/crystal_golem:golem_de_cristal '
                 'nonliving/gargoyle:gargouille holy/shedu:shedu holy/eastern_dragon:dragon_serpent',
    'corrompus': 'demons/shadow_demon:demon_d_ombre demons/shadow_imp:diablotin_d_ombre demons/smoke_demon:demon_de_fumee demons/soul_eater:mangeur_d_ames demons/reaper:faucheur demons/tentacled_monstrosity:monstre_a_tentacules '
                 'demons/unseen_horror:horreur_cachee demons/ice_fiend:demon_de_glace demons/balrug:demon_de_braise demons/chaos_spawn:rejeton_du_chaos demons/abomination_small:abomination demons/imp:diablotin '
                 'undead/ghost:fantome undead/wraith:spectre undead/shadow:ombre undead/shadow_wraith:spectre_d_ombre undead/phantom:revenant undead/skeletal_warrior:squelette_guerrier undead/flying_skull:crane_volant '
                 'undead/bone_dragon:dragon_d_os undead/lich:liche undead/vampire:vampire undead/ghoul:goule undead/mummy:momie undead/rotting_hulk:carcasse undead/skeletons/skeleton_humanoid_large:squelette '
                 'undead/skeletons/skeleton_quadruped_large:squelette_de_bete eye_of_devastation:oeil_maudit great_orb_of_eyes:orbe_aux_yeux',
}
LIEUX = {
    'statues': 'dngn_granite_statue:statue_de_granit elephant_statue:statue_d_elephant crumbled_column:colonne_brisee granite_stump:souche_de_granit zot_pillar:pilier_magique dngn_orcish_idol:idole '
               'dngn_blue_fountain:fontaine_bleue dngn_dry_fountain:fontaine_a_sec dngn_blood_fountain:fontaine_de_sang altars/dngn_altar_zin:autel_blanc altars/dngn_altar_shining_one:autel_dore '
               'altars/dngn_altar_elyvilon:autel_au_calice altars/dngn_altar_sif_muna:autel_bleu altars/dngn_altar_yredelemnul:autel_funebre altars/dngn_altar_makhleb_flame1:autel_au_feu',
    'donjon': 'gateways/dngn_portal:portail_bleu gateways/dngn_transit_pandemonium:portail_violet gateways/dngn_enter_abyss:porte_des_abysses gateways/dngn_enter_cocytus:porte_de_glace gateways/dngn_enter_gehenna:porte_de_feu '
              'gateways/dngn_enter_tartarus:porte_des_morts gateways/dngn_stone_arch:arche_de_pierre gateways/stone_stairs_down:escalier_descendant gateways/stone_stairs_up:escalier_montant '
              'dngn_closed_door:porte_fermee dngn_open_door:porte_ouverte dngn_trap_arrow:piege_a_fleches dngn_trap_spear:piege_a_lances dngn_trap_net:piege_a_filet dngn_trap_teleport:piege_de_teleportation '
              'wall/banners/banner1:banniere wall/tree1_yellow:arbre_jaune wall/tree1_red:arbre_roux',
}
# séries de tuiles assemblées en une seule bande : motif -> nom
SOLS = {'floor/bog_green?': 'sol_marecage', 'floor/crystal_floor?': 'sol_cristal', 'floor/dirt?': 'sol_terre', 'floor/floor_sand_stone?': 'sol_sable', 'floor/floor_vines?': 'sol_lierre',
        'floor/grass/grass_flowers_*': 'sol_herbe_fleurie', 'floor/grey_dirt?': 'sol_terre_grise', 'floor/ice?': 'sol_glace', 'floor/lava?': 'sol_lave', 'floor/marble_floor?': 'sol_marbre_bleu',
        'floor/pebble_brown?': 'sol_galets', 'floor/sandstone_floor?': 'sol_gres', 'floor/swamp?': 'sol_tourbe', 'floor/tomb?': 'sol_tombeau', 'floor/volcanic_floor?': 'sol_volcanique',
        'wall/brick_brown?': 'mur_brique', 'wall/brick_brown-vines?': 'mur_brique_lierre', 'wall/crystal_wall??': 'mur_cristal', 'wall/marble_wall*': 'mur_marbre', 'wall/relief?': 'mur_relief',
        'wall/sandstone_wall?': 'mur_gres', 'wall/stone_black_marked?': 'mur_pierre_runes', 'wall/stone_brick*': 'mur_pierre', 'wall/undead?': 'mur_ossements', 'wall/volcanic_wall?': 'mur_volcanique',
        'wall/torches/torch?': 'torche_murale', 'water/dngn_open_sea*': 'eau_haute_mer', 'water/dngn_shoals_shallow_water?': 'eau_lagon'}


def bande(images):
    w, h = max(i.width for i in images), max(i.height for i in images)
    sortie = Image.new('RGBA', (w * len(images), h))
    for i, im in enumerate(images):
        sortie.paste(im, (i * w, 0))
    return sortie


def dcss_monde(base):
    commun = {'source': 'dcss_monde', 'licence': 'CC0', 'auteurs': 'Artistes de Dungeon Crawl Stone Soup',
              'liens': ['https://opengameart.org/content/dungeon-crawl-32x32-tiles']}
    for pack, table in (('dcss-monsters-and-creatures', MONSTRES), ('dcss-dungeon-environments', LIEUX)):
        for famille, liste in table.items():
            for couple in liste.split():
                fichier, nom = couple.split(':')
                im = rogner(lire(os.path.join(base, 'packs', pack, 'sprites', fichier + '.png')))
                yield {**commun, 'nom': 'crawl_' + nom, 'famille': famille, 'image': im}
    for motif, nom in SOLS.items():
        fichiers = glob.glob(os.path.join(base, 'packs', 'dcss-dungeon-environments', 'sprites', motif + '.png'))
        fichiers.sort(key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', f)])
        yield {**commun, 'nom': 'crawl_' + nom, 'famille': 'sols_et_murs', 'image': bande([lire(f) for f in fichiers]), 'type': 'planche'}


# --- Effets et cadres --------------------------------------------------------------------------------------------------
OGA = 'https://opengameart.org/content/'
SORTS = {'arcane-bolt': 'trait_arcanique', 'bolt-of-purity': 'trait_de_purete', 'darkness-bolt': 'trait_de_tenebres', 'darkness-orb': 'orbe_de_tenebres', 'fireball': 'boule_de_feu', 'firebomb': 'bombe_de_feu',
         'ice-lance': 'lance_de_glace', 'light-bolt': 'trait_de_lumiere', 'magic-orb': 'orbe_magique', 'magic-ray': 'rayon_magique', 'magic-sparks': 'etincelles_magiques', 'pixelart-shield': 'bouclier_magique',
         'plant-missle': 'projectile_vegetal', 'rock-sling': 'jet_de_pierre', 'splash': 'eclaboussure', 'water-blast': 'jet_d_eau', 'water-bolt': 'trait_d_eau', 'water-orb': 'orbe_d_eau', 'wind-bolt': 'trait_de_vent'}
FEUX = {'explosion_burst': 'explosion_courte', 'fire_animation_1': 'flamme_rouge_a', 'fire_animation_2': 'flamme_bleue_a', 'fire_animation_3': 'flamme_pale_a', 'fire_animation_4': 'flamme_pale_b',
        'fire_animation_5': 'flamme_rouge_b', 'fire_animation_6': 'flamme_bleue_b', 'fire_animation_7': 'flamme_bleue_c', 'fire_animation_8': 'flamme_pale_c', 'pixel_explosion': 'explosion_et_fumee', 'ring_explosion': 'explosion_en_anneau'}
COULEURS = {'blue': 'bleue', 'green': 'verte', 'purple': 'violette', 'red': 'rouge'}
FORMES = {'flask_round': 'fiole_ronde', 'potion_oval': 'potion_ovale', 'potion_square': 'potion_carree', 'potion_tall': 'potion_haute', 'potion_vial': 'potion_tube'}


def effets(base):
    def pack(slug):
        for f in sorted(glob.glob(os.path.join(base, 'packs', slug, 'sprites', '*.png'))):
            yield re.sub(r' \(\d+x\d+\)', '', os.path.splitext(os.path.basename(f))[0]), lire(f)

    def piece(nom, famille, im, auteurs, lien):
        return {'nom': 'anim_' + nom, 'famille': famille, 'source': 'effets', 'image': im, 'licence': 'CC0', 'auteurs': auteurs, 'liens': [OGA + lien], 'type': 'animation'}
    for f, im in pack('devwizard-pixel-art-spells'):
        if f in SORTS:
            yield piece('sort_' + SORTS[f], 'effets', im, 'DevWizard', 'pixel-art-spells')
    for f, im in pack('cc0-explosions-and-fire'):
        yield piece(FEUX[f], 'effets', im, 'BenHickling et Cuzco', 'explosion-7')
    for f, im in pack('ztn-fire-and-spell-animations'):
        if f in ('fireball', 'firespell2'):
            yield piece({'fireball': 'grande_boule_de_feu', 'firespell2': 'sort_de_feu_qui_s_eteint'}[f], 'effets', im, 'ztn et Spiney', 'fire-and-spell-animations')
    for f, im in pack('buch-animated-potions'):
        couleur, forme = f.split('_', 1)
        yield piece(f'{FORMES[forme]}_{COULEURS[couleur]}', 'potions', im, 'Buch', 'colorful-potions-animated')


def cadres(base):
    racine = os.path.join(base, 'packs', 'kenney-fantasy-ui-borders', 'sprites')
    for dossier, nom in (('Border', 'cadre'), ('Divider', 'filet'), ('Divider Fade', 'filet_fondu')):
        for i, f in enumerate(sorted(glob.glob(os.path.join(racine, dossier, '*.png'))), 1):
            yield {'nom': f'kenney_{nom}_{i:02d}', 'famille': 'interface', 'source': 'cadres', 'image': lire(f), 'licence': 'CC0', 'auteurs': 'Kenney',
                   'liens': ['https://kenney.nl/assets/fantasy-ui-borders']}


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    lpc, gr, superpowers, cc0 = sys.argv[1:]
    imports = [('lpc_decors', lpc_decors, lpc), ('icones', icones, gr), ('pixelboy', pixelboy, superpowers),
               ('dcss_monde', dcss_monde, cc0), ('effets', effets, cc0), ('cadres', cadres, cc0)]
    pieces = []
    for cle, fonction, dossier in imports:
        SOURCES[cle]['version'] = subprocess.run(['git', '-C', dossier, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
        lot = list(fonction(dossier))
        print(cle, len(lot))
        pieces += lot
    print(len(enregistrer(pieces, SOURCES)), 'pièces ajoutées')
