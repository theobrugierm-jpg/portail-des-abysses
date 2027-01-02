# Géographie de Varennes v6, « Les Deux Rives » (choisie par Théo le 29/12/2026).
# Repère : jours de marche, origine = Combe-aux-Hêtres (x vers l'est, y vers le sud). 1 jour = 52 px sur la carte.
# Tout ce qui se règle est ici ; carte_v6.py dessine.

OX, OY = 10.2, 11.1      # place de Combe-aux-Hêtres depuis le coin haut gauche

# Terres : ('e', cx, cy, rayon x, rayon y) = ellipse, ('c', ax, ay, bx, by, rayon) = bande arrondie
TERRES = [('e', 0.2, -1.0, 8.9, 5.6), ('c', 6, -3.0, 14.9, -3.2, 1.95), ('c', 13.6, -3.0, 15.1, -1.4, 1.1), ('c', -1.8, 4.6, 5, 4.9, 2.1), ('c', 4, 4.9, 13.7, 4.7, 1.75), ('c', 12.6, 4.4, 14.6, 3.2, 0.95), ('e', 3.0, -8.4, 4.7, 1.75), ('c', 3.0, -7, 3.0, -4.5, 1.6), ('e', 5.5, 1.2, 3.0, 4.4)]
GOLFES = [(-5.2, 4.2, 1.5), (-7.9, -5.9, 1.3), (8.4, -6.0, 1.0), (-0.9, -6.8, 1.25), (6.9, -6.7, 1.15)]      # (x, y, rayon) creusés dans la côte
MERS_INTERIEURES = [(11.0, 0.95, 3.75, 2.15), (14.9, 0.9, 3.0, 0.85)]      # la Mer Close et le détroit
ILES = [(-9.2, -4.3, 0.42), (-9.0, 0.0, 0.62), (-8.7, -0.7, 0.4), (-9.0, 2.2, 0.35), (-9.4, 3.4, 0.3), (-8.0, 4.0, 0.4), (10.6, 0.75, 0.42), (14.7, 0.95, 0.4), (12.3, 1.9, 0.25), (9.4, 1.9, 0.2), (-9.7, -9.9, 1.25), (-8.3, -10.6, 0.9), (13.4, -8.3, 0.5), (12.5, -8.9, 0.3)]      # (x, y, rayon)

# Royaumes, en polygones ; tout ce qui n'est pas couvert est en Erigne. Le bruit rend les frontières irrégulières.
PAYS = {
  'morne': [(-7, -7.3), (0.4, -6.9), (0.9, -5.6), (2, -5.45), (3.4, -5.4), (5.2, -5.6), (5.7, -6.8), (11, -7), (11, -14), (-7, -14)],
  'salvene': [(-14, -8), (-7, -7.3), (0.4, -6.9), (0.9, -5.6), (-1.5, -5.6), (-4.3, -5.35), (-4.6, -3), (-4.4, -0.5), (-4.2, 1.5), (-3.9, 2.3), (-4.4, 3.2), (-4.8, 9), (-14, 9)],
  'cites': [(5.75, 0.05), (6.1, -0.55), (7.0, -1.05), (8.6, -1.5), (10.4, -1.5), (11.6, -0.9), (13.3, 0.1), (13.3, 1.7), (11.6, 2.3), (10, 2.85), (8.4, 2.9), (6.8, 2.55), (6.1, 1.95), (5.65, 1.0)],
  'lumen': [(5.7, -6.8), (5.2, -5.6), (8.2, -5.1), (8.6, -3.4), (8.6, -1.5), (10.4, -1.5), (11.6, -0.9), (13.3, 0.1), (20, 0.6), (20, -14), (11, -14), (11, -7)],
  'ardance': [(-3.9, 2.3), (-2, 2.0), (-0.5, 1.62), (0.6, 1.52), (1.4, 2.0), (2.6, 2.2), (4.5, 2.15), (6.1, 1.95), (6.8, 2.55), (8.4, 2.9), (10, 2.85), (11.6, 2.3), (13.3, 1.7), (20, 1.2), (20, 9), (-4.8, 9), (-4.4, 3.2)],
}

# Régions : graines (x, y) dans chaque royaume, chaque terre va à la graine la plus proche
GRAINES = {
  'erigne': {
    'Les Cimes-Grises': [(-3.5, -5), (-1.5, -5), (0.7, -5), (3, -5.1), (4.6, -5)],
    "L'Échine": [(5.9, -4.3), (5.9, -3.4), (5.75, -2.6), (5.45, -1.7), (4.7, -1.3), (4.6, -0.6), (3.7, 0.05)],
    'Les Alpages': [(7.2, -3.2), (7.4, -4.3), (7, -1.9), (6.5, -0.9), (8, -3)],
    "Le Val de l'Orbe": [(-3, -3.4), (-0.6, -3.3), (1.2, -3.3), (3, -2.7), (3.6, -3.5)],
    'La Forêt de Vervaille': [(-0.6, -0.5), (0, 0.1), (0.45, 0.1), (0.2, 0.9), (1.5, -1.2), (0.85, -0.4), (-0.6, 1.3), (0.6, -1.3)],
    'La Vieille Vervaille': [(-3.2, -1.2), (-3, 1.4), (-2.3, 0.2), (-2.1, -1.4), (-2.2, 1.4)],
    'Les Monts du Levant': [(1.35, 0.5), (1.85, 0.95), (1.15, 1.6), (3, 1.2), (4.4, 1.4), (5.4, 0.9), (2.2, 1.7)],
  },
  'salvene': {
    'Le Pays des Brumes': [(0, 0)],
    'La Côte Dorée': [(0, 0)],
    'Les Archipels': [(0, 0)],
  },
  'ardance': {
    'Le Cœur impérial': [(3.1, 4.8), (4.2, 5.3), (1.4, 4.6), (2, 6.2), (5.5, 6)],
    'Le Mont Ardent': [(-1, 5.3), (-2.4, 4.6), (-3, 5.6)],
    'Les Monts Solaires': [(7.6, 4.6), (10, 5), (7.6, 6.2), (9.4, 6.4)],
    'Les Marches du Nord': [(-2.5, 2.7), (-0.5, 2.6), (1.5, 2.7), (3.2, 3), (4.6, 3.3), (6, 3.1)],
    'La Rive de Fer': [(9.6, 3.5), (12, 3.8), (13.8, 3.4), (13.5, 5.2), (8.6, 3.4)],
  },
  'lumen': {
    'La Cité de Lumen': [(12.4, -3), (12.6, -4.4)],
    'Les Plaines de Craie': [(10.2, -2.4), (10.3, -4.1), (8.7, -3.6), (7, -5.6)],
    "La Côte de l'Aube": [(15.2, -1.6), (15.4, -3.4)],
  },
  'morne': {
    'Les Marches de Morne': [(0, 0)],
    'Le Voile': [(0, 0)],
  },
  'cites': {
    'La Rive Franche': [(0, 0)],
    'Les Îles de la Mer Close': [(0, 0)],
  },
}

COL_COURONNE = (5.78, -2.85)
ECHINE = [(5.9, -4.8), (5.8, -4.0), (5.85, -3.2), (5.7, -2.5), (5.5, -1.7), (5.0, -0.9), (4.2, -0.25), (3.2, 0.25), (2.3, 0.6)]
CROCS = [(1.0, 2.75), (2.1, 2.95), (3.6, 2.85), (5.0, 2.9), (6.0, 3.0)]
ORBE = [(2.5, -4.9), (1.6, -4.3), (0.5, -3.8), (-0.6, -3.35), (-2.0, -3.45), (-3.4, -3.05), (-5.0, -3.25), (-6.6, -2.95), (-8.0, -3.05), (-10, -3.0)]
VERVONNE = [(-0.6, 4.75), (-0.1, 4.3), (0.45, 3.7), (0.62, 3.0), (0.5, 2.4), (0.46, 1.7), (0.4, 1.25), (0.35, 1.0), (0.32, 0.84), (0.35, 0.73), (0.28, 0.65), (0.05, 0.6), (-0.3, 0.66), (-1.4, 1.05), (-2.7, 0.85), (-4.1, 1.2), (-5.6, 0.85), (-7.0, 1.2), (-8.0, 1.05), (-10, 1.0)]
RIVIERES = [[(4.8, -1.2), (5.4, -0.2), (5.9, 0.5), (6.6, 0.75), (7.2, 0.95), (8.2, 1.1)]]
SOLAIRES = [(9.6, 4.5), (10.2, 4.3), (10.8, 4.6), (9.9, 5.0), (10.5, 5.1), (11.1, 5.2), (9.2, 5.1)]
SABLES = (11.3, 15, 3.6)      # x min, x max, y min
ALPAGES = (5.8, 8.7, -4.8, -0.6)      # x min, x max, y min, y max
ROUTES = [
  [(0, 0), (0.8, -0.75), (1.55, -1.3), (2.4, -1.9), (3.05, -2.65), (4.4, -2.9), (5.78, -2.85), (7.0, -3.2), (8.6, -3.1), (10.4, -3.1), (12.4, -2.9)],
  [(3.05, -2.65), (1.2, -3.0), (-0.6, -3.15), (-3, -2.8), (-5.4, -2.8), (-7.7, -2.75)],
  [(0, 0), (-1.6, 0.7), (-3.35, 1.2), (-5.2, 0.55), (-7.75, 0.85)],
  [(3.05, -2.65), (3.4, -3.8), (3.6, -4.95)],
  [(3.6, -4.95), (3.0, -5.6), (3.2, -6.6), (3.1, -7.6)],
  [(0, 0), (0.7, 0.25), (1.25, 0.42), (1.85, 0.95), (1.7, 1.8), (1.55, 2.62), (2.3, 3.6), (3.1, 4.75)],
  [(1.85, 0.95), (3.6, 1.3), (5.4, 1.2), (6.85, 0.55)],
  [(7.0, -3.2), (6.7, -2.4), (6.75, -1.75), (7.3, -1.3), (8.7, -1.55)],
  [(6.85, 0.55), (6.9, -0.4), (7.3, -1.3)],
  [(6.85, 0.55), (6.6, 1.6), (6.9, 2.5), (6.6, 3.6), (7.6, 4.5)],
  [(3.1, 4.75), (4.15, 5.2), (6, 4.9), (7.6, 4.5), (8.6, 4.0), (9.5, 3.55)],
  [(12.4, -2.9), (11.2, -2.4), (10.4, -2.2)],
  [(-7.75, 0.85), (-7.0, 2), (-6.7, 2.9)],
  [(-6.7, 2.9), (-6.5, 2.5), (-6.12, 2.3)],
  [(-7.7, -2.75), (-6.6, -1.7), (-5.6, -0.75)],
]

# Lieux : id, nom, royaume, type, x, y. Les ports et les phares sont ramenés au bord de l'eau par carte_v6.py.
LIEUX = [
  ('combe', 'Combe-aux-Hêtres', 'erigne', 'village', 0, 0),
  ('ranch', 'Le Ranch', 'erigne', 'ranch', -0.22, -0.2),
  ('bosquet', 'Le Bosquet', 'erigne', 'faille', 0.7, 0.25),
  ('clairiere-couchant', 'Clairière du Couchant', 'erigne', 'clairiere', 0.16, 0.9),
  ('roc-aux-cerfs', 'Roc-aux-Cerfs', 'erigne', 'village', 1.25, 0.42),
  ('col-levant', 'Col du Levant', 'erigne', 'memorial', 1.85, 0.95),
  ('clairiere-grise', 'Clairière Grise', 'erigne', 'clairiere', 1.02, 1.68),
  ('hauts', 'Hauts de Vervaille', 'erigne', 'zone', 0.85, -0.35),
  ('garde-des-cimes', 'Garde des Cimes', 'erigne', 'forteresse', 3.6, -4.95),
  ('mines-orage', "Mines d'Orage", 'erigne', 'mine', 0.7, -4.55),
  ('col-des-orages', 'Col des Orages', 'erigne', 'col', 2.9, -5.25),
  ('haute-roche', 'Haute-Roche', 'erigne', 'citadelle', 5.45, -1.55),
  ('lac-miroir', 'Lac Miroir', 'erigne', 'lac', 4.55, -1.45),
  ('col-couronne', 'Col de la Couronne', 'erigne', 'col', 5.78, -2.85),
  ('sylvemont', 'Sylvemont', 'erigne', 'capitale', 3.05, -2.65),
  ('gue-orbe', "Gué-l'Orbe", 'erigne', 'village', -0.6, -3.15),
  ('chene-premier', 'Chêne-Premier', 'erigne', 'arbre', -2.9, -1.1),
  ('croix-rouliers', 'Croix-des-Rouliers', 'erigne', 'village', 1.55, -1.3),
  ('vieille-ecluse', 'Vieille-Écluse', 'erigne', 'village', -3.35, 1.45),
  ('port-salvene', 'Port-Salvène', 'salvene', 'capitale', -7.75, 0.85),
  ('bouche-orbe', "Bouche-d'Orbe", 'salvene', 'ville', -7.7, -2.75),
  ('salines', 'Les Salines', 'salvene', 'salines', -7.0, -3.95),
  ('pierres-levees', 'Pierres-Levées', 'salvene', 'menhirs', -5.9, -4.6),
  ('anse-mouettes', 'Pugette', 'salvene', 'village', -6.7, 2.9),  # ancien nom : Anse-aux-Mouettes ; l'identifiant ne change pas (adresses, film)
  ('roc-argens', 'Roc-Argens', 'salvene', 'village', -6.12, 2.24),
  ('atelier-marees', "L'Atelier des Marées", 'salvene', 'atelier', -7.5, 1.95),
  ('haute-treille', 'Haute-Treille', 'salvene', 'village', -5.6, -0.75),
  ('rougecol', 'Rougecol', 'ardance', 'forteresse', 1.55, 2.62),
  ('hautbrasier', 'Hautbrasier', 'ardance', 'capitale', 3.1, 4.75),
  ('academie', "L'Académie des Cadets", 'ardance', 'academie', 4.15, 5.2),
  ('mont-ardent', 'Mont Ardent', 'ardance', 'volcan', -0.95, 5.35),
  ('terres-cendrees', 'Terres Cendrées', 'ardance', 'zone', -1.9, 5.0),
  ('fosse-fer', 'La Fosse-aux-Fers', 'ardance', 'mine', 4.6, 3.35),
  ('camp-exiles', 'Camp des Exilés', 'morne', 'camp', 2.15, -6.05),
  ('noirval', 'Noirval', 'morne', 'ruine', 3.9, -6.55),
  ('val-caille', 'Val-Caillé', 'erigne', 'village', 7.1, -3.15),
  ('pre-foudres', 'Pré des Foudres', 'erigne', 'remarquable', 7.3, -4.15),
  ('champirault', 'Champirault', 'erigne', 'village', 6.75, -1.85),
  ('pont-aube', "Pont-de-l'Aube", 'erigne', 'pont', 8.55, -3.1),
  ('cercle', 'Le Cercle des Druides', 'erigne', 'menhirs', 4.4, 1.35),
  ('port-franc', 'Port-Franc', 'cites', 'capitale', 6.95, 0.6),
  ('trois-quais', 'Trois-Quais', 'cites', 'port', 8.75, -1.5),
  ('comptoir-rouge', 'Le Comptoir Rouge', 'cites', 'port', 7.35, 2.5),
  ('ile-serment', "L'Île du Serment", 'cites', 'memorial', 10.6, 0.8),
  ('phare-brumes', 'Phare des Brumes', 'salvene', 'phare', -9.2, -4.25),
  ('iles-blanches', 'Îles Blanches', 'salvene', 'zone', -9.05, 2.75),
  ('ile-contrebandiers', 'Île aux Contrebandiers', 'salvene', 'repaire', -9.35, 3.45),
  ('grande-ile', 'Cap-au-Large', 'salvene', 'village', -8.95, 0.1),
  ('fondebraise', 'Fondebraise', 'ardance', 'ville', 7.6, 4.5),
  ('reliquaire', 'Reliquaire des Cinq', 'ardance', 'dans-ville', 7.6, 4.5),
  ('port-braise', 'Port-Braise', 'ardance', 'port', 9.6, 3.45),
  ('verrou', 'Le Verrou', 'ardance', 'forteresse', 13.9, 3.35),
  ('lumen', 'Lumen', 'lumen', 'capitale', 12.4, -2.9),
  ('clairval', 'Clairval', 'lumen', 'village', 10.4, -2.3),
  ('observatoire', "L'Observatoire de l'Aube", 'lumen', 'tour', 15.0, -1.75),
  ('copistes', 'Abbaye des Copistes', 'lumen', 'abbaye', 10.6, -4.2),
  ('portail', 'Portail des Abysses', 'morne', 'portail', 3.4, -8.5),
  ('cite-engloutie', '?', 'morne', 'inconnu', 5.9, -8.2),
  ('tours', 'Les Tours éteintes', 'morne', 'ruine', 0.3, -8.1),
  ('loge-ordre', "Loge de l'Ordre", 'erigne', 'dans-ville', 3.05, -2.65),
  ('tour-sceaux', 'Tour des Sceaux', 'lumen', 'dans-ville', 12.4, -2.9),
  ('bibliotheque', 'Grande Bibliothèque', 'lumen', 'dans-ville', 12.4, -2.9),
]
