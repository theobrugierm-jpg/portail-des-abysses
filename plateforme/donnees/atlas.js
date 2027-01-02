// Fichier généré par outils/plateforme/generer_atlas.py : ne pas modifier à la main.
// Source : plateforme/sources/atlas-varennes.md et lieux-v6.json et zones-v6.json
const ATLAS = {
 "royaumes": [
  {
   "id": "erigne",
   "nom": "Erigne",
   "titre": "Royaume d'Erigne",
   "intro": [
    "Capitale : **Sylvemont** · Devise : « Racine et Cime »",
    "**La forme du royaume** : une barrière de montagnes le traverse du nord au sud. Les Cimes-Grises (nord) et les Monts du Levant (sud) sont reliés par **l'Échine**, une chaîne qui coupe Erigne en deux. À l'ouest, **l'Erigne des forêts** (Vervaille, le Val de l'Orbe, la capitale). À l'est, **l'Erigne des hauts** (les Alpages, vers Lumen et les Cités Franches). Le royaume n'a aucun accès à la mer. La Montagne tient donc le cœur du royaume, ce qui pèse lourd au Conseil."
   ],
   "reliefs": "Reliefs et eaux d'Erigne : Cimes-Grises, l'Échine, Monts du Levant, Forêt de Vervaille, l'Orbe, la Vervonne, le Lac Miroir.",
   "regions": [
    {
     "nom": "Les Cimes-Grises",
     "desc": "Massif enneigé qui sert de rempart contre Morne ; orages presque chaque soir d'été, fer et pierres d'orage.",
     "zone": 1,
     "bbox": [
      19.58,
      28.24,
      56.25,
      38.24
     ],
     "centre": [
      38.92,
      32.85
     ],
     "id": "erigne-cimes-grises",
     "lieux": [
      {
       "id": "garde-des-cimes",
       "nom": "Garde des Cimes",
       "etiquette": "Garde des Cimes",
       "type": "forteresse",
       "x": 49.86,
       "y": 31.37,
       "texte": "Forteresse grise qui surveille la frontière de Morne, renforcée depuis la chute du royaume.",
       "persos": []
      },
      {
       "id": "mines-orage",
       "nom": "Mines d'Orage",
       "etiquette": "Mines d'Orage",
       "type": "mine",
       "x": 39.38,
       "y": 33.43,
       "texte": "Galeries où l'on extrait le fer et les pierres d'orage qui gardent la charge de la foudre.",
       "persos": []
      },
      {
       "id": "col-des-orages",
       "nom": "Col des Orages",
       "etiquette": "Col des Orages",
       "type": "col",
       "x": 46.88,
       "y": 31.27,
       "texte": "Seul passage vers Morne, fermé par la Garde ; c'est par là que les réfugiés sont passés.",
       "persos": [
        "Léna"
       ]
      }
     ]
    },
    {
     "nom": "L'Échine",
     "desc": "La chaîne qui relie les Cimes-Grises aux Monts du Levant : crêtes de granit, forêts de sapins, lacs d'altitude. Le pays de la Montagne.",
     "zone": 2,
     "bbox": [
      43.33,
      31.18,
      60.42,
      62.35
     ],
     "centre": [
      53.56,
      48.8
     ],
     "id": "erigne-echine",
     "lieux": [
      {
       "id": "haute-roche",
       "nom": "Haute-Roche",
       "etiquette": "Haute-Roche",
       "type": "citadelle",
       "x": 56.53,
       "y": 48.73,
       "texte": "Citadelle taillée dans la falaise au milieu de l'Échine, fief d'Ormond et siège de la voix de la Montagne.",
       "persos": [
        "Ormond",
        "Mâchefer"
       ]
      },
      {
       "id": "lac-miroir",
       "nom": "Lac Miroir",
       "etiquette": "Lac Miroir",
       "type": "lac",
       "x": 53.26,
       "y": 49.22,
       "texte": "Lac d'altitude au pied de Haute-Roche, si calme qu'il reflète la citadelle.",
       "persos": []
      },
      {
       "id": "col-couronne",
       "nom": "Col de la Couronne",
       "etiquette": "Col de la Couronne",
       "type": "col",
       "x": 57.71,
       "y": 42.06,
       "texte": "Le grand passage entre l'ouest et l'est d'Erigne, tenu par Haute-Roche ; qui le ferme coupe le royaume en deux.",
       "persos": []
      }
     ]
    },
    {
     "nom": "Les Alpages",
     "desc": "Hauts pâturages entre l'Échine et la frontière de Lumen, pays des bergers, des fromagers et des transhumances.",
     "zone": 3,
     "bbox": [
      56.67,
      32.35,
      66.25,
      58.24
     ],
     "centre": [
      62.1,
      45.65
     ],
     "id": "erigne-alpages",
     "lieux": [
      {
       "id": "val-caille",
       "nom": "Val-Caillé",
       "etiquette": "Val-Caillé",
       "type": "village",
       "x": 62.5,
       "y": 40.49,
       "texte": "Village de fromagers d'où Robin dit venir, célèbre pour la tomme des Cimes.",
       "persos": [
        "Robin",
        "Crouti"
       ]
      },
      {
       "id": "pont-aube",
       "nom": "Pont-de-l'Aube",
       "etiquette": "Pont-de-l'Aube",
       "type": "pont",
       "x": 65.35,
       "y": 40.78,
       "texte": "Vieux pont de pierre sur la route de Lumen, passage des étudiants et des marchands de livres.",
       "persos": []
      },
      {
       "id": "pre-foudres",
       "nom": "Pré des Foudres",
       "etiquette": "Pré des Foudres",
       "type": "remarquable",
       "x": 62.01,
       "y": 36.08,
       "texte": "Haut plateau où l'on veille pendant la Nuit des Orages pour regarder la foudre tomber.",
       "persos": []
      },
      {
       "id": "champirault",
       "nom": "Champirault",
       "etiquette": "Champirault",
       "type": "village",
       "x": 61.18,
       "y": 47.16,
       "texte": "Village au pied est de l'Échine, avec une mine creusée dans la falaise. On s'y retrouve à la taverne ; Abel, mage envoyé par l'Ordre, y tient son atelier depuis quatre ans.",
       "persos": [
        "Abel",
        "Marco (Robin y passera)"
       ]
      }
     ]
    },
    {
     "nom": "Le Val de l'Orbe",
     "desc": "Cœur politique du royaume, le long de l'Orbe, entre la montagne et la forêt.",
     "zone": 4,
     "bbox": [
      18.75,
      33.53,
      55.0,
      51.18
     ],
     "centre": [
      38.42,
      40.75
     ],
     "id": "erigne-val-de-l-orbe",
     "lieux": [
      {
       "id": "sylvemont",
       "nom": "Sylvemont",
       "etiquette": "Sylvemont",
       "type": "capitale",
       "x": 47.85,
       "y": 43.04,
       "texte": "Capitale de pierre et de bois, au pied de l'Échine côté forêt, où siègent le roi Aldrich IV et le Conseil des Deux Couronnes.",
       "persos": []
      },
      {
       "id": "loge-ordre",
       "nom": "Loge de l'Ordre",
       "etiquette": "Loge de l'Ordre",
       "type": "dans-ville",
       "x": 47.85,
       "y": 43.04,
       "texte": "Petite antenne de l'Ordre des Invocateurs à Sylvemont, qui délivre les sceaux d'invocation.",
       "persos": [],
       "dans": "sylvemont"
      },
      {
       "id": "gue-orbe",
       "nom": "Gué-l'Orbe",
       "etiquette": "Gué-l'Orbe",
       "type": "village",
       "x": 34.65,
       "y": 40.49,
       "texte": "Port fluvial où l'on assemble les radeaux de bois qui descendent vers Salvène.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Forêt de Vervaille",
     "desc": "Immense forêt de chênes, de hêtres et de châtaigniers, traversée par la Vervonne ; la première touchée par l'ombre.",
     "zone": 5,
     "bbox": [
      30.42,
      44.12,
      47.5,
      65.88
     ],
     "centre": [
      37.88,
      53.98
     ],
     "id": "erigne-foret-de-vervaille",
     "lieux": [
      {
       "id": "combe",
       "nom": "Combe-aux-Hêtres",
       "etiquette": "Combe-aux-Hêtres",
       "type": "village",
       "x": 36.81,
       "y": 56.57,
       "texte": "Village de bûcherons et de fermiers en lisière, en partie détruit pendant la guerre puis reconstruit.",
       "persos": [
        "Elodie",
        "ses parents"
       ]
      },
      {
       "id": "ranch",
       "nom": "Le Ranch",
       "etiquette": "Le Ranch",
       "type": "ranch",
       "x": 36.04,
       "y": 55.59,
       "texte": "Le refuge de Christine, la mère d'Elodie, où vivent les bêtes blessées que personne n'a su soigner.",
       "persos": [
        "Christine (la mère d'Elodie)"
       ]
      },
      {
       "id": "bosquet",
       "nom": "Le Bosquet",
       "etiquette": "Le Bosquet",
       "type": "faille",
       "x": 39.38,
       "y": 57.84,
       "texte": "Coin de forêt autrefois paisible, aujourd'hui première faille ; on y rencontre Lisa.",
       "persos": [
        "Elodie",
        "Lisa"
       ]
      },
      {
       "id": "hauts",
       "nom": "Hauts de Vervaille",
       "etiquette": "Hauts de Vervaille",
       "type": "zone",
       "x": 39.93,
       "y": 54.8,
       "texte": "Collines boisées au nord du Bosquet, d'où descendent les ruisseaux de la forêt.",
       "persos": []
      },
      {
       "id": "croix-rouliers",
       "nom": "Croix-des-Rouliers",
       "etiquette": "Croix-des-Rouliers",
       "type": "village",
       "x": 42.43,
       "y": 50.0,
       "texte": "Bourg-relais à mi-chemin entre Combe-aux-Hêtres et la capitale, avec ses auberges et ses charretiers.",
       "persos": []
      },
      {
       "id": "clairiere-couchant",
       "nom": "Clairière du Couchant",
       "etiquette": "Clairière du Couchant",
       "type": "clairiere",
       "x": 37.43,
       "y": 61.18,
       "texte": "Trouée d'herbe au bord de la Vervonne, sur la route du sud. Le soir, le soleil se couche juste entre les arbres.",
       "persos": [
        "Tobie",
        "Elodie"
       ]
      }
     ]
    },
    {
     "nom": "La Vieille Vervaille",
     "desc": "Le cœur ancien de la forêt : des arbres que personne ne coupe, puis des étangs jusqu'à la frontière de Salvène.",
     "zone": 6,
     "bbox": [
      18.75,
      42.94,
      33.75,
      71.18
     ],
     "centre": [
      25.55,
      56.24
     ],
     "id": "erigne-vieille-vervaille",
     "lieux": [
      {
       "id": "chene-premier",
       "nom": "Chêne-Premier",
       "etiquette": "Chêne-Premier",
       "type": "arbre",
       "x": 26.39,
       "y": 50.98,
       "texte": "Le plus vieux des Anciens Arbres, où la reine Aldegonde serait née ; lieu sacré.",
       "persos": []
      },
      {
       "id": "vieille-ecluse",
       "nom": "Vieille-Écluse",
       "etiquette": "Vieille-Écluse",
       "type": "village",
       "x": 24.72,
       "y": 64.02,
       "texte": "Village des étangs, au bout de la forêt, là où la Vervonne passe en Salvène.",
       "persos": []
      }
     ]
    },
    {
     "nom": "Les Monts du Levant",
     "desc": "Collines et montagnes au sud-est du Bosquet, pied sud de l'Échine, théâtre de la dernière campagne de la guerre.",
     "zone": 7,
     "bbox": [
      38.33,
      54.71,
      59.58,
      68.24
     ],
     "centre": [
      49.0,
      62.51
     ],
     "id": "erigne-monts-du-levant",
     "lieux": [
      {
       "id": "roc-aux-cerfs",
       "nom": "Roc-aux-Cerfs",
       "etiquette": "Roc-aux-Cerfs",
       "type": "village",
       "x": 41.32,
       "y": 58.73,
       "texte": "Village de chasseurs perché, fier d'avoir tenu les cols jusqu'à l'armistice.",
       "persos": [
        "Lisa",
        "Clem"
       ]
      },
      {
       "id": "col-levant",
       "nom": "Col du Levant",
       "etiquette": "Col du Levant",
       "type": "memorial",
       "x": 43.54,
       "y": 61.47,
       "texte": "Champ de bataille de la guerre, avec un mémorial de pierres levées pour les morts de la Montagne.",
       "persos": [
        "Ormond"
       ]
      },
      {
       "id": "cercle",
       "nom": "Le Cercle des Druides",
       "etiquette": "Le Cercle des Druides",
       "type": "menhirs",
       "x": 52.71,
       "y": 63.43,
       "texte": "Pierres dressées par les anciens druides, sur la route des Cités Franches.",
       "persos": []
      },
      {
       "id": "clairiere-grise",
       "nom": "Clairière Grise",
       "etiquette": "Clairière Grise",
       "type": "clairiere",
       "x": 40.49,
       "y": 65.2,
       "texte": "Trouée d'herbe dans un coin de forêt, juste avant la frontière d'Ardance. Par temps couvert, on ne voit plus que les montagnes de l'Empire au-dessus des arbres.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    18.75,
    28.24,
    66.25,
    71.18
   ],
   "centre": [
    40.95,
    48.43
   ]
  },
  {
   "id": "salvene",
   "nom": "Salvène",
   "titre": "Salvène (ouest)",
   "intro": [
    "Capitale : **Port-Salvène** · Gouvernée par un **Conseil des Armateurs**",
    "**Deux visages** : l'Orbe coupe Salvène en deux. Au nord, un pays de granit, de landes, de crachin et de phares, façon Bretagne. Au sud, un pays de soleil, d'oliviers, de vignes en terrasses et de cités blanches, façon Méditerranée. Au large, une multitude de petits archipels."
   ],
   "reliefs": "Reliefs : côtes de granit et marais au nord, criques et falaises calcaires au sud, deux embouchures (Orbe et Vervonne), archipels, Mer des Brumes.",
   "regions": [
    {
     "nom": "Le Pays des Brumes",
     "desc": "Côtes de granit rose, landes, menhirs, crachin et marais salants.",
     "zone": 8,
     "bbox": [
      5.0,
      22.35,
      40.0,
      44.12
     ],
     "centre": [
      19.9,
      33.65
     ],
     "id": "salvene-pays-des-brumes",
     "lieux": [
      {
       "id": "salines",
       "nom": "Les Salines",
       "etiquette": "Les Salines",
       "type": "salines",
       "x": 11.53,
       "y": 36.47,
       "texte": "Marais salants à perte de vue, le sel dont Erigne dépend ; richesse et levier politique de Salvène.",
       "persos": []
      },
      {
       "id": "bouche-orbe",
       "nom": "Bouche-d'Orbe",
       "etiquette": "Bouche-d'Orbe",
       "type": "ville",
       "x": 9.03,
       "y": 42.55,
       "texte": "Chantiers navals à l'embouchure de l'Orbe, construits avec le bois d'Erigne ; c'est ici que se joue le Traité du Sel.",
       "persos": []
      },
      {
       "id": "pierres-levees",
       "nom": "Pierres-Levées",
       "etiquette": "Pierres-Levées",
       "type": "menhirs",
       "x": 15.56,
       "y": 33.14,
       "texte": "Lande couverte de menhirs alignés face à la mer, dont personne ne connaît les bâtisseurs.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Côte Dorée",
     "desc": "Criques turquoise, oliviers, vignes, cités blanches aux toits de tuiles.",
     "zone": 9,
     "bbox": [
      2.08,
      42.35,
      22.08,
      72.35
     ],
     "centre": [
      12.14,
      56.66
     ],
     "id": "salvene-cote-doree",
     "lieux": [
      {
       "id": "port-salvene",
       "nom": "Port-Salvène",
       "etiquette": "Port-Salvène",
       "type": "capitale",
       "x": 8.82,
       "y": 60.88,
       "texte": "Grande cité marchande blanche à l'embouchure de la Vervonne, carrefour du commerce de l'ouest.",
       "persos": []
      },
      {
       "id": "anse-mouettes",
       "nom": "Anse-aux-Mouettes",
       "etiquette": "Anse-aux-Mouettes",
       "type": "village",
       "x": 12.36,
       "y": 71.18,
       "texte": "Village de pêcheurs de Théo, au creux d'une crique.",
       "persos": [
        "Théo"
       ]
      },
      {
       "id": "roc-argens",
       "nom": "Roc-Argens",
       "etiquette": "Roc-Argens",
       "type": "village",
       "x": 14.72,
       "y": 68.04,
       "texte": "Village blanc au pied d'un imposant rocher rouge, qui lui a donné son nom et se voit de toute la côte. Bastien, l'artisan, y vit ; il répare les clôtures et remonte les murs de qui en a besoin. Son meilleur ami, Théo, habite le village voisin.",
       "persos": [
        "Bastien"
       ]
      },
      {
       "id": "haute-treille",
       "nom": "Haute-Treille",
       "etiquette": "Haute-Treille",
       "type": "village",
       "x": 16.6,
       "y": 52.75,
       "texte": "Marché aux vins et aux huiles, à l'intérieur des terres.",
       "persos": []
      },
      {
       "id": "grande-ile",
       "nom": "Cap-au-Large",
       "etiquette": "Cap-au-Large",
       "type": "village",
       "x": 5.21,
       "y": 57.55,
       "texte": "Bourg de marins au bout du cap, d'où partent les capitaines au long cours.",
       "persos": []
      },
      {
       "id": "atelier-marees",
       "nom": "L'Atelier des Marées",
       "etiquette": "L'Atelier des Marées",
       "type": "atelier",
       "x": 9.72,
       "y": 67.65,
       "texte": "Atelier d'un artisan de la côte qui grave des runes marines ; c'est là qu'a été inrunée la lance de Théo.",
       "persos": [
        "Théo"
       ]
      }
     ]
    },
    {
     "nom": "Les Archipels",
     "desc": "Des dizaines de petites îles semées le long de la côte, brumeuses au nord, ensoleillées au sud.",
     "zone": 10,
     "bbox": [
      0.42,
      25.29,
      9.17,
      83.53
     ],
     "centre": [
      6,
      75
     ],
     "id": "salvene-archipels",
     "lieux": [
      {
       "id": "phare-brumes",
       "nom": "Phare des Brumes",
       "etiquette": "Phare des Brumes",
       "type": "phare",
       "x": 3.54,
       "y": 35.0,
       "texte": "Îlots de granit battus par les vents ; le Phare des Brumes y veille, dernier repère avant le large. Eris en est la gardienne ; Gérard y sonne la cloche les jours de brume.",
       "persos": [
        "Eris",
        "Gérard"
       ]
      },
      {
       "id": "iles-blanches",
       "nom": "Îles Blanches",
       "etiquette": "Îles Blanches",
       "type": "zone",
       "x": 5.9,
       "y": 71.27,
       "texte": "Îles de calcaire aux villages de pêcheurs d'éponges et de corail.",
       "persos": []
      },
      {
       "id": "ile-contrebandiers",
       "nom": "Île aux Contrebandiers",
       "etiquette": "Île aux Contrebandiers",
       "type": "repaire",
       "x": 3.06,
       "y": 74.22,
       "texte": "Îlot rocheux où l'on fait passer ce que le Conseil des Armateurs ne doit pas voir.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    0.42,
    22.35,
    40.0,
    83.53
   ],
   "centre": [
    14.2,
    48.6
   ]
  },
  {
   "id": "ardance",
   "nom": "Ardance",
   "titre": "Empire d'Ardance (sud)",
   "intro": [
    "Capitale : **Hautbrasier** · Fermé et méfiant depuis la guerre"
   ],
   "reliefs": "Reliefs : Mont Ardent, Monts Solaires, sources de la Vervonne, les Crocs, les Sables Rouges (désert côtier de l'est), Mer Ardente, Mer Close.",
   "regions": [
    {
     "nom": "Le Cœur impérial",
     "desc": "Plaines rouges et routes militaires autour de la capitale.",
     "zone": 11,
     "bbox": [
      36.67,
      75.29,
      60.42,
      94.12
     ],
     "centre": [
      48.36,
      84.46
     ],
     "id": "ardance-cur-imperial",
     "lieux": [
      {
       "id": "hautbrasier",
       "nom": "Hautbrasier",
       "etiquette": "Hautbrasier",
       "type": "capitale",
       "x": 48.06,
       "y": 80.78,
       "texte": "Capitale impériale en pierre ocre, siège de l'Empereur et des grands commandants.",
       "persos": [
        "Le frère de Tobie"
       ]
      },
      {
       "id": "academie",
       "nom": "L'Académie des Cadets",
       "etiquette": "L'Académie des Cadets",
       "type": "academie",
       "x": 51.81,
       "y": 83.14,
       "texte": "Académie militaire où presque tous les jeunes hommes passent ; Tobie y est cadet.",
       "persos": [
        "Tobie"
       ]
      }
     ]
    },
    {
     "nom": "Le Mont Ardent",
     "desc": "Le grand volcan de l'ouest de l'Empire.",
     "zone": 12,
     "bbox": [
      20.42,
      74.12,
      39.17,
      92.35
     ],
     "centre": [
      30.02,
      83.13
     ],
     "id": "ardance-mont-ardent",
     "lieux": [
      {
       "id": "mont-ardent",
       "nom": "Mont Ardent",
       "etiquette": "Mont Ardent",
       "type": "volcan",
       "x": 33.4,
       "y": 83.82,
       "texte": "Volcan actif et sacré, dont les coulées ont façonné les terres noires autour. La Vervonne naît de ses sources chaudes.",
       "persos": []
      },
      {
       "id": "terres-cendrees",
       "nom": "Terres Cendrées",
       "etiquette": "Terres Cendrées",
       "type": "zone",
       "x": 30.0,
       "y": 82.06,
       "texte": "Plaines de cendre fertile cultivées par des villages durs à la tâche.",
       "persos": []
      }
     ]
    },
    {
     "nom": "Les Monts Solaires",
     "desc": "Massif aux étés brûlants où les pierres cuisent au soleil.",
     "zone": 13,
     "bbox": [
      58.75,
      72.94,
      79.58,
      93.53
     ],
     "centre": [
      68.0,
      83.95
     ],
     "id": "ardance-monts-solaires",
     "lieux": [
      {
       "id": "fondebraise",
       "nom": "Fondebraise",
       "etiquette": "Fondebraise",
       "type": "ville",
       "x": 64.31,
       "y": 79.51,
       "texte": "Ancien hameau de charbonniers devenu ville autour de la forge du maître.",
       "persos": [
        "Tobie",
        "l'étranger"
       ]
      },
      {
       "id": "reliquaire",
       "nom": "Reliquaire des Cinq",
       "etiquette": "Reliquaire des Cinq",
       "type": "dans-ville",
       "x": 64.31,
       "y": 79.51,
       "texte": "Musée installé dans l'ancienne forge, où Cendrelame dormait sous verre.",
       "persos": [
        "Tobie",
        "Cendrelame",
        "L'étranger"
       ],
       "dans": "fondebraise"
      }
     ]
    },
    {
     "nom": "Les Marches du Nord",
     "desc": "Frontière fortifiée face à Erigne et aux Monts du Levant, au pied des **Crocs**, une longue chaîne de pics rouges.",
     "zone": 14,
     "bbox": [
      20.83,
      64.12,
      63.75,
      80.0
     ],
     "centre": [
      43.64,
      71.65
     ],
     "id": "ardance-marches-du-nord",
     "lieux": [
      {
       "id": "rougecol",
       "nom": "Rougecol",
       "etiquette": "Rougecol",
       "type": "forteresse",
       "x": 42.43,
       "y": 69.9,
       "texte": "Grande garnison qui garde la route des cols ; d'ici partent les « parties de chasse » qui descendent la Vervonne.",
       "persos": []
      },
      {
       "id": "fosse-fer",
       "nom": "La Fosse-aux-Fers",
       "etiquette": "La Fosse-aux-Fers",
       "type": "mine",
       "x": 53.47,
       "y": 73.63,
       "texte": "Mines de fer creusées sous les Crocs, gardées jour et nuit.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Rive de Fer",
     "desc": "Côte ardancienne de la Mer Close : falaises rouges, chantiers et casernes, puis les Sables Rouges jusqu'au détroit.",
     "zone": 15,
     "bbox": [
      62.92,
      68.24,
      92.5,
      91.18
     ],
     "centre": [
      81.24,
      79.02
     ],
     "id": "ardance-rive-de-fer",
     "lieux": [
      {
       "id": "port-braise",
       "nom": "Port-Braise",
       "etiquette": "Port-Braise",
       "type": "port",
       "x": 71.53,
       "y": 74.22,
       "texte": "Port de guerre de l'Empire sur la Mer Close.",
       "persos": []
      },
      {
       "id": "verrou",
       "nom": "Le Verrou",
       "etiquette": "Le Verrou",
       "type": "forteresse",
       "x": 87.01,
       "y": 71.76,
       "texte": "Forteresse qui surveille le détroit et les navires qui entrent dans la Mer Close.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    20.42,
    64.12,
    92.5,
    94.12
   ],
   "centre": [
    54.6,
    79.76
   ]
  },
  {
   "id": "lumen",
   "nom": "Lumen",
   "titre": "Lumen (est)",
   "intro": [
    "Capitale : **Lumen**, la cité-sanctuaire · Siège de l'**Ordre des Invocateurs**"
   ],
   "reliefs": "Reliefs : plaines de craie, côte haute à l'est, Mer de l'Aube, Mer Close au sud.",
   "regions": [
    {
     "nom": "La Cité de Lumen",
     "desc": "Cité blanche bâtie autour du savoir et de la Lumière.",
     "zone": 16,
     "bbox": [
      76.67,
      27.65,
      89.17,
      51.18
     ],
     "centre": [
      82.99,
      38.71
     ],
     "id": "lumen-cite-de-lumen",
     "lieux": [
      {
       "id": "lumen",
       "nom": "Lumen",
       "etiquette": "Lumen",
       "type": "capitale",
       "x": 81.6,
       "y": 41.76,
       "texte": "Cité-sanctuaire, ville d'étudiants, de prêtres et de copistes.",
       "persos": [
        "Elise"
       ]
      },
      {
       "id": "tour-sceaux",
       "nom": "Tour des Sceaux",
       "etiquette": "Tour des Sceaux",
       "type": "dans-ville",
       "x": 81.6,
       "y": 41.76,
       "texte": "Siège de l'Ordre des Invocateurs, qui forme les invocateurs et contrôle les sceaux.",
       "persos": [
        "Elise",
        "Robin"
       ],
       "dans": "lumen"
      },
      {
       "id": "bibliotheque",
       "nom": "Grande Bibliothèque",
       "etiquette": "Grande Bibliothèque",
       "type": "dans-ville",
       "x": 81.6,
       "y": 41.76,
       "texte": "La plus grande collection de livres de Varennes ; Elise et Robin s'y sont rencontrés.",
       "persos": [
        "Elise",
        "Robin"
       ],
       "dans": "lumen"
      }
     ]
    },
    {
     "nom": "Les Plaines de Craie",
     "desc": "Plaines claires, vergers et monastères, qui nourrissent la cité.",
     "zone": 17,
     "bbox": [
      56.67,
      27.65,
      80.0,
      52.94
     ],
     "centre": [
      70.91,
      40.68
     ],
     "id": "lumen-plaines-de-craie",
     "lieux": [
      {
       "id": "copistes",
       "nom": "Abbaye des Copistes",
       "etiquette": "Abbaye des Copistes",
       "type": "abbaye",
       "x": 75.14,
       "y": 35.2,
       "texte": "Monastère isolé où l'on recopie les livres les plus rares de la Grande Bibliothèque.",
       "persos": []
      },
      {
       "id": "clairval",
       "nom": "Clairval",
       "etiquette": "Clairval",
       "type": "village",
       "x": 74.38,
       "y": 44.9,
       "texte": "Bourg de vergers et de moulins, où se retirent les vieux maîtres de l'Ordre.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Côte de l'Aube",
     "desc": "Rivage est, le premier à voir le soleil se lever.",
     "zone": 18,
     "bbox": [
      85.83,
      27.65,
      98.33,
      55.88
     ],
     "centre": [
      91.96,
      43.49
     ],
     "id": "lumen-cote-de-l-aube",
     "lieux": [
      {
       "id": "observatoire",
       "nom": "L'Observatoire de l'Aube",
       "etiquette": "L'Observatoire de l'Aube",
       "type": "tour",
       "x": 95.0,
       "y": 48.24,
       "texte": "Tour sur la falaise où l'on étudie le ciel et les flux ; on y a vu les premiers signes du Portail.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    56.67,
    27.65,
    98.33,
    55.88
   ],
   "centre": [
    81.37,
    40.99
   ]
  },
  {
   "id": "morne",
   "nom": "Morne",
   "titre": "Morne (nord, voilé)",
   "intro": [
    "Capitale : **inconnue sur la carte** · Englouti par le Portail il y a ~5 ans",
    "Morne est une presqu'île : un isthme la relie au continent, et le Col des Orages en est la seule porte.",
    "Sur la carte, Morne reste sombre et brumeux : peu de noms, des lieux marqués « ? ». Le joueur en apprendra plus avec l'histoire."
   ],
   "reliefs": "",
   "regions": [
    {
     "nom": "Les Marches de Morne",
     "desc": "La frange sud encore habitée, au pied des Cimes-Grises, d'où viennent les réfugiés. Les marches : Terres de Léna, qu'elle a fuies pendant la chute.",
     "zone": 19,
     "bbox": [
      37.08,
      20.59,
      57.92,
      32.35
     ],
     "centre": [
      47.58,
      25.65
     ],
     "id": "morne-marches-de-morne",
     "lieux": [
      {
       "id": "noirval",
       "nom": "Noirval",
       "etiquette": "Noirval",
       "type": "ruine",
       "x": 50.9,
       "y": 23.24,
       "texte": "Bourg abandonné des Marches, sur la route du Portail.",
       "persos": []
      },
      {
       "id": "camp-exiles",
       "nom": "Camp des Exilés",
       "etiquette": "Camp des Exilés",
       "type": "camp",
       "x": 44.58,
       "y": 25.78,
       "texte": "Campement de réfugiés au débouché du Col des Orages, côté Morne.",
       "persos": [
        "Léna"
       ]
      }
     ]
    },
    {
     "nom": "Le Voile",
     "desc": "Tout le reste du royaume, noyé dans une ombre que personne ne traverse.",
     "zone": 20,
     "bbox": [
      27.92,
      1.76,
      67.92,
      21.76
     ],
     "centre": [
      48.38,
      12.54
     ],
     "id": "morne-voile",
     "lieux": [
      {
       "id": "tours",
       "nom": "Les Tours éteintes",
       "etiquette": "Les Tours éteintes",
       "type": "ruine",
       "x": 37.92,
       "y": 15.29,
       "texte": "Trois tours de guet où plus personne n'allume de feu.",
       "persos": []
      },
      {
       "id": "portail",
       "nom": "Portail des Abysses",
       "etiquette": "Portail des Abysses",
       "type": "portail",
       "x": 49.1,
       "y": 13.24,
       "texte": "La source des failles, au cœur de Morne.",
       "persos": []
      },
      {
       "id": "cite-engloutie",
       "nom": "La cité engloutie",
       "etiquette": "?",
       "type": "inconnu",
       "x": 58.13,
       "y": 14.8,
       "texte": "L'ancienne capitale, dont on tait le nom.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    27.92,
    1.76,
    67.92,
    32.35
   ],
   "centre": [
    48.17,
    16.0
   ]
  },
  {
   "id": "cites",
   "nom": "Cités Franches",
   "titre": "Cités Franches (rive ouest de la Mer Close)",
   "intro": [
    "Plus grande cité : **Port-Franc** · Pas de roi, pas d'armée",
    "Une bande de côte entre Erigne, Lumen et Ardance. Tous les royaumes y commercent, aucun n'y commande. On y croise des marchands, des réfugiés et des gens qui préfèrent ne pas donner leur nom."
   ],
   "reliefs": "Reliefs : côte basse, collines vertes, Mer Close.",
   "regions": [
    {
     "nom": "La Rive Franche",
     "desc": "Ports, entrepôts et vergers au bord de la Mer Close, reliés à Erigne par la route des Monts du Levant.",
     "zone": 21,
     "bbox": [
      58.33,
      48.24,
      79.58,
      73.53
     ],
     "centre": [
      65.02,
      60.71
     ],
     "id": "cites-rive-franche",
     "lieux": [
      {
       "id": "port-franc",
       "nom": "Port-Franc",
       "etiquette": "Port-Franc",
       "type": "capitale",
       "x": 61.94,
       "y": 60.98,
       "texte": "La plus grande des Cités Franches, où toutes les monnaies se changent et toutes les langues se parlent.",
       "persos": []
      },
      {
       "id": "trois-quais",
       "nom": "Trois-Quais",
       "etiquette": "Trois-Quais",
       "type": "port",
       "x": 68.96,
       "y": 52.06,
       "texte": "La cité du nord, tournée vers Lumen.",
       "persos": []
      },
      {
       "id": "comptoir-rouge",
       "nom": "Le Comptoir Rouge",
       "etiquette": "Le Comptoir Rouge",
       "type": "port",
       "x": 63.68,
       "y": 65.78,
       "texte": "La cité du sud, aux portes d'Ardance, qui surveille son grand voisin du coin de l'œil.",
       "persos": []
      }
     ]
    },
    {
     "nom": "Les Îles de la Mer Close",
     "desc": "Îlots calmes au milieu de la Mer Close, où personne n'a le droit de porter les armes.",
     "zone": 22,
     "bbox": [
      64.17,
      58.24,
      82.08,
      67.06
     ],
     "centre": [
      75.38,
      62.24
     ],
     "id": "cites-iles-de-la-mer-close",
     "lieux": [
      {
       "id": "ile-serment",
       "nom": "L'Île du Serment",
       "etiquette": "L'Île du Serment",
       "type": "memorial",
       "x": 75.42,
       "y": 60.98,
       "texte": "Îlot neutre au milieu de la mer, où les royaumes viennent signer leurs traités.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    58.33,
    48.24,
    82.08,
    73.53
   ],
   "centre": [
    66.31,
    60.9
   ]
  }
 ],
 "grille": [
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "..........................................................................................................tt....................................................................................................................................",
  "........................................................................................................tttttt..................................................................................................................................",
  "...........................................................................................ttt..tt...tttttttttt.................................................................................................................................",
  "...........................................................................................ttttttttttttttttttttt.tt..tttt.......................................................................................................................",
  "..........................................................................................tttttttttttttttttttttttttttttttt.t....................................................................................................................",
  ".........................................................................................tttttttttttttttttttttttttttttttttttt...................................................................................................................",
  ".......................................................................................tttttttttttttttttttttttttttttttttttttt...................................................................................................................",
  ".....................................................................................ttttttttttttttttttttttttttttttttttttttttttt...t............................................................................................................",
  ".....................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttt...........tt............................................................................................",
  ".....................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttt..........tttt.....t.....................................................................................",
  ".................................................................................tt.tttttttttttttttttttttttttttttttttttttttttttttttttttt........tttttt...tt.....................................................................................",
  "................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttttt....tttttttt..ttt.....................................................................................",
  ".........................................................................ttt...tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt..ttttttttttttt......................................................................................",
  "...................................................................t.....ttt...ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt......................................................................................",
  ".........................................................................tt....tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt..tt.................................................................................",
  ".........................................................................tt....ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt................................................................................",
  "..........................................................................ttt......tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt.............................................................................",
  "..........................................................................ttt......tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt.............................................................................",
  "...........................................................................t.......ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt.t................................................................................",
  "...................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt..ttt..................................................................................",
  "..................................................................................ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt...tt..................................................................................",
  "...............................................................................ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt...t..................................................................................",
  "...............................................................................tt.ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt.....................................................................................",
  "......................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt....................................................................................",
  "......................................................................................ttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt...t....ttt....................................................................................",
  "........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttttt..............................................................................................",
  ".........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttttt.............................................................................................",
  "..........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttttt..............................................................................................",
  "..........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttt................................................................................................",
  "..........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttttt................................................................................................",
  "...........................................................................................tttttttttttttttttttttttttttttttttttttttttttttttttttt.................................................................................................",
  "...........................................................................................ttttttttttttttttttttttttttttttttttttttttttttttttttt..................................................................................................",
  "..........................................................................................ttttttttttssssstttttttttttttsttttttttttssssssstttttt..................................................................................................",
  "..........................................................................................sssssssssssssssssttttttttssssssssssssssssssssssstt....................................................................................................",
  ".........................................................................................ssssssssssssssssssssssssssssssssssssssssssssssssss.....................................................................................................",
  ".........................................................................................hsssssssssssssssssssssssssssssssssssssssssssssss.......................................................................................................",
  ".........................................................................................hhsssssssssssssssssssssssssssssssssssssssssssss........................................................................................................",
  "...................................................h....................................hhhssssssssssssssssssssssssssssssssssssssss..s..........................................................................................................",
  "..................................................hh...................................hhhhhhsssssssssssssssssssssssssssssssssssssss............................................................................................................",
  "................................................hhhh...................................hhhhhhhsssssssssssssssssssssssssssssssssssssss...........................................................................................................",
  ".....jj.........................................hhhhh.....hh..........................hhhhhhhhsssssssssssssssssssssssssssssssssssssssss.........................................................................................................",
  ".....jj........................................hhhhhh....hhh..hhhhhhhh.............hhhhhhhhhhhssssssssssssssssssssssssssssssssssssssssss........................................................................................................",
  ".............................................hhhhhhhhhhh..hhhhhhhhhhhhh.........hhhhhhhhhhhhhhhssssssssssssssssssssssssssssssssssssssssss.......................................................................................................",
  ".......................................hh.hhhhhhhhhhhhhh...hhhhhhhhhhhh......hhhhhhhhhhhhhhhhhhssssssssssssssssssssssssssssssssssssssssss.......................................................................................................",
  ".jj.j...........jj....................hhhhhhhhhhhhhhhhhhh.hhhhhhhhhhhhh......hhhhhhhhhhhhhhhhhhhssssssssssssssssssssssssssssssssssssssssqq....................................................................pppp.........r....................",
  ".jj....................................hhhhhhhhhhhhhhhhhhhhhhhhhhahhhhhh....hhhhhhhhhhhhhhhhhhhhssssssssssssssssssssssssssssssssssssssssqq..................................................................ppppppp.......rrr...................",
  "..............jj.......................hhhhhhhhhhhhhhhhhhhhhhhaaaaahhhhhhhhhhhhhhhhhaaaaaaaaaaahsssssssssssssssssssssssaaassssssssaaasssqq..............................................ppp....ppppp....pppppppppppp......rrrr..................",
  "...jjj........jj......................hhhhhhhhhhhhhhhhhhhhhhhhaaaaahhhhhhhhhhhhhhhaaaaaaaaaaaaaaasssssssssssssssssssssaaaaaaaaaaaaaaassssqqqqqqqq.......................................ppp....pppppppppppppppppppppppr....rrr..................",
  "....jjjj..............................hhhhhhhhhhhhhhhhhhhhhhhaaaaaaahhhhhhhhhhhhhaaaaaaaaaaaaaaaaassssssssssssssssssaaaaaaaaaaaaaaaaaasssqqqqqqqqqq........................qq...........ppp....pppppppppppppppppppppprrr...rrr..................",
  "......jjj.............................hhhhhhhhhhhhhhaahhhhhaaaaaaaaaahhhhhhhhhhhaaaaaaaaaaaaaaaaaassssssssssssaaaaaaaaaaaaaaaaaaaaaaaassssqqqqqqqqqqq......................qqq...qqqqqqqppppppppppppppppppppppppppppprrrrrrrrrr.................",
  "......jjjjj..........................hhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaahhhhhhaaaaaaaaaaaaaaaaaaaaaassssssssaaaaaaaaaaaaaaaaaaaaaaaaaabssqqqqqqqqqqqqq.....................qqqqqqqqqqqqqpppppppppppppppppppppppppppprrrrrrrrrrr................",
  ".....jjjjj..........................hhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaaaahhaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbsbbbbqqqqqqqqqq...................qqqqqqqqqqqqqppppppppppppppppppppppppppprrrrrrrrrrrrr...............",
  "......jjjjj.........................hhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbcqqqqqqqqq.................qqqqqqqqqqqqqqpppppppppppppppppppppppppprrrrrrrrrrrrrr...............",
  ".....jjjjjjj....................h..hhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbqqqqqqqqqq............qqqqqqqqqqqqqqqqqqppppppppppppppppppppppppppprrrrrrrrrrrrr...............",
  ".....jjjjjjj.....jjj............hhhhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaaaaaaaaaaddaaaaaaaaaaaaaaaddaaaaddaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbccqqqqqqqqq.........qqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppppprrrrrrrrrrrrrr..............",
  "..jj.jjjjjjjj....jjj...........hhhhhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaaaaaaaaaaaaaddddddddddddaaaaadddddddddddaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppppprrrrrrrrrrrrrrr.............",
  "..jj.jjjjjjjjj....j..........hhhhhhhhhhhhhhhhhhhhhaaaaaaaaaaaaaaaaadaaaaaaaaadddddddddddddddaddddddddddddddaaaaaaaaaaaaaaddaaaaaaaaaaabbbbbbbbbbbccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrr............",
  ".....jjjjjjj............hhhhhhhhhhhhhhhhhhhhhhhhhhaaaaaaaadddaaadddddaaaaaadddddddddddddddddddddddddddddddddaaaaaaadddddddddddaaaaaaaabbbbbbbbbbbcccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrr...........",
  ".......jjjj.h...........hhhhhhhhhhhhhhhhhhhhhhhhhaaaaaaaaddddddddddddaaaadddddddddddddddddddddddddddddddddddaaaaaaddddddddddddaaaaaaabbbbbbbbbbbcccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrr..........",
  "..jjjj..jjj.hh..h.......hhhhhhhhhhhhhhhhhhhhhhhhaaaaaaaadddddddddddddddaddddddddddddddddddddddddddddddddddddddaaaddddddddddddddaaaaaabbbbbbbbbbbcccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrr.........",
  "..jjj....jj.hhhhh.......hhhhhhhhhhhhhhhhhhhhhhhhaaadddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaabbbbbbbbbbbbcccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrr.........",
  "............hhhhhh...hhhhhhhhhhhhhhhhhhhhhhhhhhaadddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr......",
  "............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr......",
  ".............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrr....",
  ".............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrr....",
  ".............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrrr....",
  ".............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdhddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrrr....",
  ".............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrrr....",
  "..............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrrrr....",
  "...............hhhhhhhhhhhhhhhhhhiiihhhhhhhhhdddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrr......",
  ".................iiihhhiiiiiiiiiiiiiiiiiiiihhhddfffddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddbbdbbbbbbbbbbbbbbbbccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr......",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiihffffffffffdddddddddddddddddffddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrr.......",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffdddddddfffffffffffddddddddddddeeeddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrr.......",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffddfffffffffffffffdddddddddddeeeeeedeeededddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr......",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffdddddddeeeeeeeeeeeeeeeeedeeddddddddddddddddddddbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrr......",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffdddddeeeeeeeeeeeeeeeeeeeeeedddddddddddddddddddbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrr......",
  ".........iiii....iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeedddddddddddddddddddbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrr......",
  "........iiiii....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddddddddddbbbbbbbbbbbbbbbbbbbbcccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqpppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrrr......",
  ".........iiii.....iiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddddddddbbbbbbbbbbbbbbbbbbbbbcccccccccccccccqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqppppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr........",
  "...........ii.....iiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeddddddddddddbbbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqqqquuuuqqqqqqqqqqppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr..........",
  "...........ii....iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddddbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqqquuuuuuuuuqqqqqqqppppppppppppppprrrrrrrrrrrrrrrrrrrrrrr..........",
  "..........iiii..iiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeddddddddddbbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccqqqqqqqqqqqqqqqqquuuuuuuuuuuuqqqqqpppppppppppppprrrrrrrrrrrrrrrrrrrrrrrrr.........",
  ".........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddbbbbbbbbbbbbbbbbbbbbbbbcccccccccccccccccqqqqqqqqqqqqqqquuuuu....uuuuuuuuqppppppppp....prrrrrrrrrrrrrrrrrrrrrrrrrr........",
  ".........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeddddddbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccccqqqqqqqqqqqqqquuuuuu......uuuuu.u...pppp........rrrrrrrrrrrrrrrrrrrrrrrrrr........",
  "...........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccqqqqqqqqqqqqqquuuuuuuu........u...................rrrrrrrrrrrrrrrrrrrrrrrr.........",
  "..........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccqqqqqqqqquuuuuu..uuuuuu............................rrrrrrrrrrrrrrrrrrrrrrr..........",
  "..........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbccccccccccccccuuucuuuqq...quuuuuu...uuuuu.............................rrrrrrrrrrrrrrrrrrrrrrr..........",
  "..........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbbccccccccccccuuuuuuuuuuu.....uuuuu.....uuu.................................rrrrrrrrrrrrrrrrrrrr..........",
  "........iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbbbccccccccccuuuuuuuuuuuu........uu.........................................rrrrrrrrrrrrrrrrrrr...........",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbbbcccccccccuuuuuuuuuuuuu...................................................rrrrrrrrrrrrrrrrrr............",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeggeeeebbbbbbbbbbbbbbbbbbbbbbbbbbbccccccccuuuuuuuuuuuuu.....................................................rrrrrrrrrrrrrrrr.............",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeeeeggggggggbbbbbbbbbbbbbbbbbbbbbbbbbbbcccccccuuuuuuuuuu..................................................................rr..................",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeeeeeeggggggggggbbbbbbbbbbbbbbbbbbbbbbbbbbbccccccuuuuuuuuuu.......................................................................................",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeeegggggggggggbbbbbbbbbbbbbbbbbbbbbbbbbbbgggcccuuuuuu............................................................................................",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbbbbbbbbbbbbbbbggggggccuuuuuuu............................................................................................",
  ".....iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeeeggggggggbbbbbbbbbbbbbbbbbbbbbbbbgggggggggggcuuuuuu.............................................................................................",
  "......iiiiiiii..iiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbbbbbbbbbbgggggggggggggguuuuuu.......v........................vv...........................................................",
  ".......iiiiiii...iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbbbbbggbbgggggggggggggggguuuuuu..............................vvvvvv.........................................................",
  ".........iiii....iiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbbbbgggggggggggggggggggguuuuuuu.............................vvvvvvvv........................................................",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbbbggggggggggggggggggggguuuuuuuuuuu.........................vvvvvvvv........................................................",
  "..................iiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbbbbgggggggggggggggggggggguuuuuuuuuuuu........................vvvvvvvv........................................................",
  "....................iiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeegggggggggbbbbbbbbbbggggggggggggggggggggggggguuuuuuuuuuuuu.......................vvvvvvvv........................................................",
  "....................iiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeggggggggggggbbbbggggggggggggggggggggggggggggguuuuuuuuuuuuuu.......................vvvvvv.........................................................",
  "....................iiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeeggggggggggggggggggggggggggggggggggggggggggggguuuuuuuuuuuuu..........................v............................................................",
  "...................iiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeeeggggggggggggggggggggggggggggggggggggggggggggggguuuuuuuuuuuu.......................................................................................",
  "...................iiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffffeeeeeeeeeeeeeeeegggggggggggggggggggggggggggggggggggggggggggggggguuuuuuuuuuuu.......................................................................................",
  "...................iiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeeeeeeeeeeeenegngggggggggggggggggggggggggggggggggggggggggggggggguuuuuuuuuuuuuuu...................................................................................",
  "..................iiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffffeeennnnnnnnnnnnnnnnggggggggggggggggggggggggggggggggggggggggggggggguuuuuuuuuuuuuuu..................................................................................",
  ".................iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffennnnnnnnnnnnnnnnnnnggggggggggggggggggggggggggggggggggnggggggggggguuuuuuuuuuuuuuuuu.........vv......................vvvv...........................................",
  "...............iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiffffffffffffffffffffffffffffffnnnnnnnnnnnnnnnnnnnnnngggggggggggggggggggggggggggggnnnnnnnnnnnggggguuuuuuuuuuuuuuuuu........vvvv.....................vvvv...........................................",
  "....jj...iiii.iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffffnnnnnnnnnnnnnnnnnnnnnnnngggggggggggggggggggggggggnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuu........vvv......................vvvv...........................................",
  "....jj.iiiiii.iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiifffffffffffffffffffffffffffnnnnnnnnnnnnnnnnnnnnnnnnnnnggggggggggggggggggggggnnnnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuu...............................................................................",
  ".......iiiiiiiiii.iiiiiiiiiiiiiiiiiiiii..iiiiiiiiiffffffffffffffffffffffnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnngggggnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuuu..............................................................................",
  ".......iiiiiiii...iiiiiiiiiiiiiiiiiiiii....iiiiiiiiiiffffffffffffnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuuuu................................................oo..........................",
  "........iii..........iii.iiiiiiiiiiiiii......iiiiiiinnnffffffffnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuuu...............................................oooo.........................",
  "........iiii............iiiiiiiiiiiiii.........iiiiinnnfffffffnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuuu.............................................oooooo........................",
  "......j..ii.............iiiiiii...iiii..........iiinnnnnffffnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnunuuuuuuuuuuuuuuuu.....................................oo..ooooooo.......................",
  "..............jj.........i.iiii....iii...........innnnnnnfnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnouoooouuuoouuuoo.................oo..............ooooooooooooooo.......................",
  ".............jjj............ii.....iii............nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnooooooooooooooooo................ooooooooo......ooooooooooooooooo......................",
  ".............jjj....................i...............nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnooooooooooooooooooo...............ooooooooo.....oooooooooooooooooooo....................",
  "......jj.....jjj....................................nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnoooooooooooooooooooo...............ooooooooo..ooooooooooooooooooooooo....................",
  ".....jjjjj....jj....................................nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnmooooooooooooooooooooo.....uuu...oooooooooooooooooooooooooooooooooooo....................",
  "....jjjjjj..........................................nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnmmoooooooooooooooooooooo..oooooooooooooooooooooooooooooooooooooooooooo....................",
  ".....jjjjj...........................................nnnnnnnnnnnnnlllnnnnnnllnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnmmmoooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo........................",
  ".......jj..jjjjjj...................................nnnnnnnnnllnnlllllllllllllnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnmmmmmmooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo.........................",
  ".......jjj.jjjjjjjjjj...............................nnnnnnnnnnnnnllllllllllllllnnnnnnnnnnnnnnkkkkkkkkknnnnnnnnnnnnnnnnkkkknnnnnnnnnnnnnnnnnnnnnnnnnmmmmmmmmooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo..........................",
  "........j.....jjjjjjjj..............................llllllllllnllllllllllllllllllnnnnnnnnnnnnkkkkkkkkkknnnnnnnnnnnnkkkkkkkknnnnnnnnnnnnnnnnnnnnnnnnmmmmmmmmmmooooooooooooooooooooooooooooooooooooooooooooooooooooooooo..........................",
  "................jjjjjj.............................lllllllllllllllllllllllllllllllnnnnnnkkknnkkkkkkkkkkkkkknnnnnnnkkkkkkkkkkkkknnnnnnnnnnnnnnnnnnnmmmmmmmmmmmmooooooooooooooooooooooooooooooooooooooooooooooooooooooo...........................",
  "............j...jjjjjj..............................llllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkknnnnnnnnnnnnnnnnmmmmmmmmmmmmmmooooooooooooooooooommmooooooooooooooooooooooooooooooooooooo......................",
  ".........jjjj..jjjjjj...............................lllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkknnnnnnnnnnnnnnmmmmmmmmmmmmmmmmooooooooooooooommmmmmoooooooooooooooooooooooooooooooooooooo.....................",
  ".........jj....jj.jj...............................lllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkknnnnnnnnnmmmmmmmmmmmmmmmmmmmmmooooooooooommmmmmmmoooooooooooooooooooooooooooooooooooooo....................",
  "...................................................lllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkknnnnnkkmmmmmmmmmmmmmmmmmmmmmmmooooooooommmmmmmmoooooooooooooooooooooooooooooooooooooooo...................",
  "..jj..............................................lllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkknkkkkmmmmmmmmmmmmmmmmmmmmmmmmmooooommmmmmmmmmommoooooooooooooooooooooooooooooooooooo....................",
  "..jj.............................................llllllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmommmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooooooo....................",
  "....jj...........................................lllllllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooooooo...................",
  "....jj.....jjj...................................llllllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooooooo...................",
  "...........jjj....................................lllllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooooooo...................",
  "............jj.....................................llllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooooooo...................",
  "............jj.....................................llllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooooooo..................",
  "...................................................llllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooooooo..................",
  "...................................................llllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooooo..................",
  "...................................................lllllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooooo..................",
  "....................................................llllllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooooo..................",
  "....................................................llllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooo..................",
  ".....................................................llllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmoooooooooooooooooooooooooooooooo..................",
  ".....................................................lllllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooo..................",
  "......................................................llllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmooooooooooooooooooooooooooooooo..................",
  ".......................................................lllllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm..mmmmmmmm....mmmoooooooooooooooooooooooooooooo...................",
  "........................................................lllllllllllllllllllllllllllllllllllkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmm....mm..mm......m...ooooooooooooo.oooooooooooooo...................",
  ".........................................................llllll...lllllllllllllllllllllllllkkkkkkkkkkkkkkkkk...kkkk...kkkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm....................oooooooooooo.....ooooooooo.....................",
  "...................................................................lll.lllllllll.llllllllllkkkkkkkkkkkkkkkk............kkkkkkkkkkkkkkkkkkkkkkkkmmmmmmmmmmmmmmmmm...mmmmmm..........................oooooo.......................................",
  "...................................................................ll....llll.....lllllllllkkkkkkkkkkkkkkkk.............kkkkkkkkkkkkkkkkkkkk...mmmmmmmmmmmmmm.......mmm.............................oo..........................................",
  "...........................................................................l......llllllllkkkkkkkkkkkkkkkkk..............kkkk..kkkkkkkkk...............mmmmm.........m..........................................................................",
  "..................................................................................lllll..lkkkkkkkkkkkkkk..................kkk..kkkkkkkkk................mmm..........m..........................................................................",
  "..........................................................................................kkkkkkkkkkkkk.........................kkkkkkkkk............................m..........................................................................",
  "...........................................................................................kkkkkkk..kkk...........................kkkkkkk...........................m...........................................................................",
  "............................................................................................kkkkkk...k.............................kkkk.........................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................",
  "................................................................................................................................................................................................................................................"
 ],
 "largeur": 240,
 "hauteur": 170
};
