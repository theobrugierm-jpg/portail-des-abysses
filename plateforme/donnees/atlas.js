// Fichier généré par outils/plateforme/generer_atlas.py : ne pas modifier à la main.
// Source : plateforme/sources/atlas-varennes.md et lieux-v5.json
const ATLAS = {
 "royaumes": [
  {
   "id": "erigne",
   "nom": "Erigne",
   "titre": "Royaume d'Erigne",
   "intro": [
    "Capitale : **Sylvemont** · Devise : « Racine et Cime »",
    "**La forme du royaume** : une barrière de montagnes le traverse du nord au sud. Les Cimes-Grises (nord) et les Monts du Levant (sud) sont reliés par **l'Échine**, une chaîne qui coupe Erigne en deux. À l'ouest, **l'Erigne des forêts** (Vervaille, le Val de l'Orbe, la capitale). À l'est, **l'Erigne des hauts** (les Alpages, vers Lumen). La Montagne tient donc le cœur du royaume, ce qui pèse lourd au Conseil."
   ],
   "reliefs": "Reliefs et eaux d'Erigne : Cimes-Grises, l'Échine, Monts du Levant, Forêt de Vervaille, l'Orbe, la Vervonne, le Lac Miroir.",
   "regions": [
    {
     "nom": "Les Cimes-Grises",
     "desc": "Massif enneigé qui sert de rempart contre Morne ; orages presque chaque soir d'été, fer et pierres d'orage.",
     "zone": 1,
     "bbox": [
      20.42,
      10.59,
      85.0,
      41.76
     ],
     "centre": [
      55.1,
      26.88
     ],
     "id": "erigne-cimes-grises",
     "lieux": [
      {
       "id": "garde-des-cimes",
       "nom": "Garde des Cimes",
       "etiquette": "Garde des Cimes",
       "type": "forteresse",
       "x": 53.33,
       "y": 28.82,
       "texte": "Forteresse grise qui surveille la frontière de Morne, renforcée depuis la chute du royaume.",
       "persos": []
      },
      {
       "id": "mines-orage",
       "nom": "Mines d'Orage",
       "etiquette": "Mines d'Orage",
       "type": "mine",
       "x": 41.67,
       "y": 27.65,
       "texte": "Galeries où l'on extrait le fer et les pierres d'orage qui gardent la charge de la foudre.",
       "persos": []
      },
      {
       "id": "col-des-orages",
       "nom": "Col des Orages",
       "etiquette": "Col des Orages",
       "type": "col",
       "x": 47.08,
       "y": 26.47,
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
      48.75,
      30.59,
      65.0,
      68.24
     ],
     "centre": [
      57.18,
      48.96
     ],
     "id": "erigne-echine",
     "lieux": [
      {
       "id": "haute-roche",
       "nom": "Haute-Roche",
       "etiquette": "Haute-Roche",
       "type": "citadelle",
       "x": 57.92,
       "y": 49.41,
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
       "x": 53.33,
       "y": 52.35,
       "texte": "Lac d'altitude au pied de Haute-Roche, si calme qu'il reflète la citadelle.",
       "persos": []
      },
      {
       "id": "col-couronne",
       "nom": "Col de la Couronne",
       "etiquette": "Col de la Couronne",
       "type": "col",
       "x": 58.75,
       "y": 41.76,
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
      52.08,
      35.29,
      82.5,
      60.59
     ],
     "centre": [
      69.82,
      48.03
     ],
     "id": "erigne-alpages",
     "lieux": [
      {
       "id": "val-caille",
       "nom": "Val-Caillé",
       "etiquette": "Val-Caillé",
       "type": "village",
       "x": 66.67,
       "y": 40.0,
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
       "x": 77.5,
       "y": 45.88,
       "texte": "Vieux pont de pierre sur la route de Lumen, passage des étudiants et des marchands de livres.",
       "persos": []
      },
      {
       "id": "pre-foudres",
       "nom": "Pré des Foudres",
       "etiquette": "Pré des Foudres",
       "type": "remarquable",
       "x": 70.0,
       "y": 32.94,
       "texte": "Haut plateau où l'on veille pendant la Nuit des Orages pour regarder la foudre tomber.",
       "persos": []
      },
      {
       "id": "champirault",
       "nom": "Champirault",
       "etiquette": "Champirault",
       "type": "village",
       "x": 62.5,
       "y": 52.94,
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
      26.25,
      31.18,
      54.17,
      51.18
     ],
     "centre": [
      41.39,
      40.77
     ],
     "id": "erigne-val-de-l-orbe",
     "lieux": [
      {
       "id": "sylvemont",
       "nom": "Sylvemont",
       "etiquette": "Sylvemont",
       "type": "capitale",
       "x": 49.58,
       "y": 42.35,
       "texte": "Capitale de pierre et de bois, au pied de l'Échine côté forêt, où siègent le roi Aldrich IV et le Conseil des Deux Couronnes.",
       "persos": []
      },
      {
       "id": "loge-ordre",
       "nom": "Loge de l'Ordre",
       "etiquette": "Loge de l'Ordre",
       "type": "dans-ville",
       "x": 49.58,
       "y": 42.35,
       "texte": "Petite antenne de l'Ordre des Invocateurs à Sylvemont, qui délivre les sceaux d'invocation.",
       "persos": [],
       "dans": "sylvemont"
      },
      {
       "id": "gue-orbe",
       "nom": "Gué-l'Orbe",
       "etiquette": "Gué-l'Orbe",
       "type": "village",
       "x": 35.83,
       "y": 35.29,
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
      22.5,
      35.29,
      49.17,
      88.82
     ],
     "centre": [
      34.81,
      63.21
     ],
     "id": "erigne-foret-de-vervaille",
     "lieux": [
      {
       "id": "combe",
       "nom": "Combe-aux-Hêtres",
       "etiquette": "Combe-aux-Hêtres",
       "type": "village",
       "x": 37.5,
       "y": 56.47,
       "texte": "Village de bûcherons et de fermiers en lisière, en partie détruit pendant la guerre.",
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
       "x": 34.17,
       "y": 52.94,
       "texte": "Le refuge de Christine, la mère d'Elodie, où vivent les bêtes rescapées de la contamination.",
       "persos": [
        "Christine (la mère d'Elodie)"
       ]
      },
      {
       "id": "bosquet",
       "nom": "Le Bosquet",
       "etiquette": "Le Bosquet",
       "type": "faille",
       "x": 43.33,
       "y": 62.35,
       "texte": "Coin de forêt autrefois paisible, aujourd'hui première faille ; on y rencontre Lisa.",
       "persos": [
        "Elodie",
        "Lisa"
       ]
      },
      {
       "id": "chene-premier",
       "nom": "Chêne-Premier",
       "etiquette": "Chêne-Premier",
       "type": "arbre",
       "x": 26.67,
       "y": 48.24,
       "texte": "Le plus vieux des Anciens Arbres, où la reine Aldegonde serait née ; lieu sacré.",
       "persos": []
      },
      {
       "id": "clairiere-couchant",
       "nom": "Clairière du Couchant",
       "etiquette": "Clairière du Couchant",
       "type": "clairiere",
       "x": 36.46,
       "y": 76.47,
       "texte": "Trouée d'herbe au bord de la Vervonne, à quelques pas de la frontière d'Ardance. Le soir, le soleil se couche juste entre les arbres.",
       "persos": [
        "Tobie",
        "Elodie"
       ]
      }
     ]
    },
    {
     "nom": "Les Monts du Levant",
     "desc": "Collines et montagnes au sud-est du Bosquet, pied sud de l'Échine, théâtre de la dernière campagne de la guerre.",
     "zone": 6,
     "bbox": [
      40.0,
      50.59,
      84.17,
      85.88
     ],
     "centre": [
      62.6,
      69.58
     ],
     "id": "erigne-monts-du-levant",
     "lieux": [
      {
       "id": "roc-aux-cerfs",
       "nom": "Roc-aux-Cerfs",
       "etiquette": "Roc-aux-Cerfs",
       "type": "village",
       "x": 50.0,
       "y": 65.88,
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
       "x": 54.17,
       "y": 68.24,
       "texte": "Champ de bataille de la guerre, avec un mémorial de pierres levées pour les morts de la Montagne.",
       "persos": [
        "Ormond"
       ]
      },
      {
       "id": "clairiere-grise",
       "nom": "Clairière Grise",
       "etiquette": "Clairière Grise",
       "type": "clairiere",
       "x": 41.46,
       "y": 73.82,
       "texte": "Trouée d'herbe dans un coin de forêt, juste avant la frontière d'Ardance. Par temps couvert, on ne voit plus que les montagnes de l'Empire au-dessus des arbres.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    20.42,
    10.59,
    85.0,
    88.82
   ],
   "centre": [
    52.97,
    48.54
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
     "zone": 7,
     "bbox": [
      12.08,
      28.24,
      27.92,
      41.76
     ],
     "centre": [
      18.88,
      35.29
     ],
     "id": "salvene-pays-des-brumes",
     "lieux": [
      {
       "id": "salines",
       "nom": "Les Salines",
       "etiquette": "Les Salines",
       "type": "salines",
       "x": 14.17,
       "y": 32.94,
       "texte": "Marais salants à perte de vue, le sel dont Erigne dépend ; richesse et levier politique de Salvène.",
       "persos": []
      },
      {
       "id": "bouche-orbe",
       "nom": "Bouche-d'Orbe",
       "etiquette": "Bouche-d'Orbe",
       "type": "ville",
       "x": 10.83,
       "y": 41.18,
       "texte": "Chantiers navals à l'embouchure de l'Orbe, construits avec le bois d'Erigne ; c'est ici que se joue le Traité du Sel.",
       "persos": []
      },
      {
       "id": "pierres-levees",
       "nom": "Pierres-Levées",
       "etiquette": "Pierres-Levées",
       "type": "menhirs",
       "x": 19.17,
       "y": 27.06,
       "texte": "Lande couverte de menhirs alignés face à la mer, dont personne ne connaît les bâtisseurs.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Côte Dorée",
     "desc": "Criques turquoise, oliviers, vignes, cités blanches aux toits de tuiles.",
     "zone": 8,
     "bbox": [
      13.75,
      41.18,
      28.75,
      77.06
     ],
     "centre": [
      21.27,
      57.32
     ],
     "id": "salvene-cote-doree",
     "lieux": [
      {
       "id": "port-salvene",
       "nom": "Port-Salvène",
       "etiquette": "Port-Salvène",
       "type": "capitale",
       "x": 13.33,
       "y": 58.82,
       "texte": "Grande cité marchande blanche à l'embouchure de la Vervonne, carrefour du commerce de l'ouest.",
       "persos": []
      },
      {
       "id": "anse-mouettes",
       "nom": "Anse-aux-Mouettes",
       "etiquette": "Anse-aux-Mouettes",
       "type": "village",
       "x": 16.67,
       "y": 72.94,
       "texte": "Village de pêcheurs de Théo, au creux d'une crique.",
       "persos": [
        "Théo"
       ]
      },
      {
       "id": "atelier-marees",
       "nom": "Atelier des Marées",
       "etiquette": "Atelier des Marées",
       "type": "atelier",
       "x": 12.5,
       "y": 66.47,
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
     "zone": 9,
     "bbox": [
      1.25,
      18.82,
      10.83,
      84.12
     ],
     "centre": [
      6.34,
      52.98
     ],
     "id": "salvene-archipels",
     "lieux": [
      {
       "id": "phare-brumes",
       "nom": "Phare des Brumes",
       "etiquette": "Phare des Brumes",
       "type": "phare",
       "x": 5.0,
       "y": 30.59,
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
       "x": 6.25,
       "y": 62.35,
       "texte": "Îles de calcaire aux villages de pêcheurs d'éponges et de corail.",
       "persos": []
      },
      {
       "id": "ile-contrebandiers",
       "nom": "Île aux Contrebandiers",
       "etiquette": "Île aux Contrebandiers",
       "type": "repaire",
       "x": 3.33,
       "y": 69.41,
       "texte": "Îlot rocheux où l'on fait passer ce que le Conseil des Armateurs ne doit pas voir.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    1.25,
    18.82,
    28.75,
    84.12
   ],
   "centre": [
    18.72,
    52.15
   ]
  },
  {
   "id": "ardance",
   "nom": "Ardance",
   "titre": "Empire d'Ardance (sud)",
   "intro": [
    "Capitale : **Hautbrasier** · Fermé et méfiant depuis la guerre"
   ],
   "reliefs": "Reliefs : Mont Ardent, Monts Solaires, sources de la Vervonne, les Sables Rouges (désert côtier du sud), Mer Ardente.",
   "regions": [
    {
     "nom": "Le Cœur impérial",
     "desc": "Plaines rouges et routes militaires autour de la capitale.",
     "zone": 10,
     "bbox": [
      46.67,
      74.12,
      60.42,
      91.18
     ],
     "centre": [
      54.65,
      83.1
     ],
     "id": "ardance-cur-imperial",
     "lieux": [
      {
       "id": "hautbrasier",
       "nom": "Hautbrasier",
       "etiquette": "Hautbrasier",
       "type": "capitale",
       "x": 51.67,
       "y": 85.88,
       "texte": "Capitale impériale en pierre ocre, siège de l'Empereur et des grands commandants.",
       "persos": [
        "Le frère de Tobie"
       ]
      },
      {
       "id": "academie",
       "nom": "Académie des Cadets",
       "etiquette": "Académie des Cadets",
       "type": "academie",
       "x": 55.83,
       "y": 88.24,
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
     "zone": 11,
     "bbox": [
      33.33,
      82.94,
      49.58,
      94.12
     ],
     "centre": [
      41.79,
      88.1
     ],
     "id": "ardance-mont-ardent",
     "lieux": [
      {
       "id": "mont-ardent",
       "nom": "Mont Ardent",
       "etiquette": "Mont Ardent",
       "type": "volcan",
       "x": 41.25,
       "y": 89.41,
       "texte": "Volcan actif et sacré, dont les coulées ont façonné les terres noires autour. La Vervonne naît de ses sources chaudes.",
       "persos": []
      },
      {
       "id": "terres-cendrees",
       "nom": "Terres Cendrées",
       "etiquette": "Terres Cendrées",
       "type": "zone",
       "x": 38.33,
       "y": 94.12,
       "texte": "Plaines de cendre fertile cultivées par des villages durs à la tâche.",
       "persos": []
      }
     ]
    },
    {
     "nom": "Les Monts Solaires",
     "desc": "Massif aux étés brûlants où les pierres cuisent au soleil.",
     "zone": 12,
     "bbox": [
      58.75,
      74.12,
      74.17,
      92.35
     ],
     "centre": [
      65.91,
      85.08
     ],
     "id": "ardance-monts-solaires",
     "lieux": [
      {
       "id": "fondebraise",
       "nom": "Fondebraise",
       "etiquette": "Fondebraise",
       "type": "ville",
       "x": 63.33,
       "y": 84.12,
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
       "x": 63.33,
       "y": 84.12,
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
     "desc": "Frontière fortifiée face à Erigne et aux Monts du Levant.",
     "zone": 13,
     "bbox": [
      35.83,
      73.53,
      57.92,
      84.12
     ],
     "centre": [
      46.01,
      78.85
     ],
     "id": "ardance-marches-du-nord",
     "lieux": [
      {
       "id": "rougecol",
       "nom": "Rougecol",
       "etiquette": "Rougecol",
       "type": "forteresse",
       "x": 46.67,
       "y": 77.65,
       "texte": "Grande garnison qui garde la route des cols ; d'ici partent les « parties de chasse » qui remontent la Vervonne.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    33.33,
    73.53,
    74.17,
    94.12
   ],
   "centre": [
    53.46,
    84.12
   ]
  },
  {
   "id": "lumen",
   "nom": "Lumen",
   "titre": "Lumen (est)",
   "intro": [
    "Capitale : **Lumen**, la cité-sanctuaire · Siège de l'**Ordre des Invocateurs**"
   ],
   "reliefs": "Reliefs : plaines de craie, côte haute à l'est, Mer de l'Aube.",
   "regions": [
    {
     "nom": "La Cité de Lumen",
     "desc": "Cité blanche bâtie autour du savoir et de la Lumière.",
     "zone": 14,
     "bbox": [
      77.08,
      27.06,
      95.42,
      58.24
     ],
     "centre": [
      87.12,
      44.99
     ],
     "id": "lumen-cite-de-lumen",
     "lieux": [
      {
       "id": "lumen",
       "nom": "Lumen",
       "etiquette": "Lumen",
       "type": "capitale",
       "x": 89.17,
       "y": 47.06,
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
       "x": 89.17,
       "y": 47.06,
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
       "x": 89.17,
       "y": 47.06,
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
     "zone": 15,
     "bbox": [
      75.42,
      48.82,
      94.17,
      80.59
     ],
     "centre": [
      84.14,
      66.18
     ],
     "id": "lumen-plaines-de-craie",
     "lieux": [
      {
       "id": "clairval",
       "nom": "Clairval",
       "etiquette": "Clairval",
       "type": "village",
       "x": 83.33,
       "y": 61.18,
       "texte": "Bourg de vergers et de moulins, où se retirent les vieux maîtres de l'Ordre.",
       "persos": []
      }
     ]
    },
    {
     "nom": "La Côte de l'Aube",
     "desc": "Rivage est, le premier à voir le soleil se lever.",
     "zone": 16,
     "bbox": [
      90.83,
      47.65,
      96.67,
      70.0
     ],
     "centre": [
      94.13,
      58.35
     ],
     "id": "lumen-cote-de-l-aube",
     "lieux": [
      {
       "id": "observatoire",
       "nom": "Observatoire de l'Aube",
       "etiquette": "Observatoire de l'Aube",
       "type": "tour",
       "x": 97.5,
       "y": 54.12,
       "texte": "Tour sur la falaise où l'on étudie le ciel et les flux ; on y a vu les premiers signes du Portail.",
       "persos": []
      }
     ]
    }
   ],
   "bbox": [
    75.42,
    27.06,
    96.67,
    80.59
   ],
   "centre": [
    86.22,
    56.83
   ]
  },
  {
   "id": "morne",
   "nom": "Morne",
   "titre": "Morne (nord, voilé)",
   "intro": [
    "Capitale : **inconnue sur la carte** · Englouti par le Portail il y a ~5 ans",
    "Sur la carte, Morne reste sombre et brumeux : peu de noms, des lieux marqués « ? ». Le joueur en apprendra plus avec l'histoire."
   ],
   "reliefs": "",
   "regions": [
    {
     "nom": "Les Marches de Morne",
     "desc": "La frange sud encore habitée, au pied des Cimes-Grises, d'où viennent les réfugiés. Les marches : Terres de Léna, qu'elle a fuies pendant la chute.",
     "zone": 17,
     "bbox": [
      37.08,
      15.88,
      65.83,
      26.47
     ],
     "centre": [
      51.64,
      20.04
     ],
     "id": "morne-marches-de-morne",
     "lieux": [
      {
       "id": "camp-exiles",
       "nom": "Camp des Exilés",
       "etiquette": "Camp des Exilés",
       "type": "camp",
       "x": 43.33,
       "y": 18.24,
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
     "zone": 18,
     "bbox": [
      37.08,
      0.59,
      66.67,
      17.06
     ],
     "centre": [
      51.7,
      11.51
     ],
     "id": "morne-voile",
     "lieux": [
      {
       "id": "portail",
       "nom": "Portail des Abysses",
       "etiquette": "Portail des Abysses",
       "type": "portail",
       "x": 49.17,
       "y": 8.82,
       "texte": "La source des failles, au cœur de Morne.",
       "persos": []
      },
      {
       "id": "cite-engloutie",
       "nom": "La cité engloutie",
       "etiquette": "?",
       "type": "inconnu",
       "x": 63.33,
       "y": 11.76,
       "texte": "L'ancienne capitale, dont on tait le nom ; c'est peut-être de là que vient l'étranger.",
       "persos": [
        "L'étranger « X »"
       ]
      }
     ]
    }
   ],
   "bbox": [
    37.08,
    0.59,
    66.67,
    26.47
   ],
   "centre": [
    51.67,
    15.0
   ]
  }
 ],
 "grille": [
  "................................................................................................................................................................................................................................................",
  "...................................................................................................rrr..........................................................................................................................................",
  "..................................................................................................rrrrr.........................................................................................................................................",
  "..................................................................................................rrrrr.........................................................................................................................................",
  ".................................................................................................rrrrrrr........................................................................................................................................",
  ".................................................................................................rrrrrrr........................................................................................................................................",
  ".................................................................................................rrrrrrr........................................................................................................................................",
  "..................................................................................................rrrrrr.....................rrr................................................................................................................",
  "..................................................................................................rrrrr.....................rrrrrr..............................................................................................................",
  "...........................................................................................................................rrrrrrrrrrrrr........................................................................................................",
  "..........................................................................................................................rrrrrrrrrrrrrrrr......................................................................................................",
  "..................................................................................................................rr.....rrrrrrrrrrrrrrrrrrrrr..................................................................................................",
  ".................................................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrr.................................................................................................",
  "...............................................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr...............................................................................................",
  ".............................................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr..............................................................................................",
  "................................................................................................rrr.......rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr.............................................................................................",
  "...............................................................................................rrrrrr..rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr............................................................................................",
  "...............................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr...........................................................................................",
  "..............................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr....rrraaaaaa.............................................................................",
  "..............................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaa..........................................................................",
  "..............................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaa.........................................................................",
  ".............................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaa........................................................................",
  "...........................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaa.......................................................................",
  "..........................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaaa......................................................................",
  ".........................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaaaa.....................................................................",
  ".........................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaaaaaa...................................................................",
  ".........................................................................................rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrraaaaaaaaaaaaaaaaaa...............................................................",
  ".........................................................................................qqqqqqqqqqqqqqqqqrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaa............................................................",
  ".........................................................................................qqqqqqqqqqqqqqqqqqqqqqqqqqqrrrrrrrrrrrrrrrrqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaa..........................................................",
  ".....................................................aaaaa...............................aaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.......................................................",
  ".....................................................aaaaaa............................aaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa......................................................",
  ".....................................................aaaaaaaa............aaaaaaa.....aaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.....................................................",
  "......ii............ii................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.....................................................",
  "...................iiii................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.....................................................",
  "...................iiii.................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa....................................................",
  "...................iiii..................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa....................................................",
  ".........................................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa...................................................",
  ".........................................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa..................................................",
  "........................................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.................................................",
  "........................................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa...............................................",
  ".................ii....................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa..............................................",
  ".................iii...................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa..............................................",
  "..................i....................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.............................................",
  "......................................................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqqqqqqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.............................................",
  "......i.............iii..............................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaqqqqqqqaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa............................................",
  ".....iiii...........iii.............................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa..........................................",
  "....iiiii...........ii.............................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannn....................................",
  ".....iiii...........iii............................aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn..................................",
  "......ii...........iiiii......g..........ggg......aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn..................................",
  ".........ii........iiiii......gg.......gggggg....aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnnn.................................",
  "..........i........iiii.......gggg...ggggggggggggggaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn.................................",
  "..............................ggggggggggggggggggggggggaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn.................................",
  "..............................gggggggggggggggggggggggggaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannn.................................",
  "..............................ggggggggggggggggggggggggggaaaaaaaaaaaaaaadddddddaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannn.................................",
  "..............................gggggggggggggggggggggggggggaaaaaaaaaaaaddddddddddddddaaaaaaaaaaadaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn................................",
  "............iiiii.............ggggggggggggggggggggggggggggaaaaaaaaadddddddddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnn.......nnn......................",
  "..........iiiiiiii...........gggggggggggggggggggggggggggggaaaaaaaadddddddddddddddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnnn......nnnn.....................",
  "..........iiiiiiiii..........ggggggggggggggggggggggggggggggaaaaaadddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnnnnn.....nnnnnnnn.................",
  ".........iiiiiiiiii..........ggggggggggggggggggggggggggggggaaaaaddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnn................",
  ".........iiiiiiiiii..........gggggggggggggggggggggggggggggggaaaddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnn................",
  ".........iiiiiiiiii...i......ggggggggggggggggggggggggggggggggeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbaaaaaaaaaaccccccccccaaaaaaaaaaaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnnn................",
  ".........iiiiiiiiii..ii........ggggggggggggggggggggggggggggggeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbbaaaaaccccccccccccccccccccaaaaaaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnnn................",
  "..........iiiiiiiii...i..........ggggggggggggggggggggggggggggeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbaaaacccccccccccccccccccccccaaaaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnnn.................",
  "..........iiiiiiii................ggggggggggggggggggggggggggeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaaaabbbbbbbbbbbbbbbbbbbbbaaccccccccccccccccccccccccccccaaaaaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnn..................",
  "...........iiiiii.................gggggggggggggggggggggggggeeeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaaaabbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccaaaaaaaaaaaannnnnnnnnnnnnnnnnnnnnnn..................",
  "...................................ggggggggggggggggggggggggeeeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaabbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccaaccccnnnnnnnnnnnnnnnnnnnnnnn...................",
  "...................................ggggggggggggggggggggggggeeeeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaaabbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnn...................",
  "...................................gggggggggggggggggggggggggeeeeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaaaabbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnn...................",
  "...................................gggggggggggggggggggggggggggggeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaabbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnn...................",
  "...................................ggggggggggggggggggggggggggggggggeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddddabbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnn..................",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhgheeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddddabbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnn..................",
  ".....................ii............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnn..................",
  "....................iiii...........hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnn.................",
  "...................iiiii...........hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn................",
  "....................iii............hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn...............",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeddddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn..............",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddddbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn..............",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeedddddddddddddddddddddddddddddddddddddddddddddddcbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn.............",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeedddddddddddddddddddddddddddddddddddddddddddddccbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn............",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeddddddddddddddddddddddddddddddddddddddddccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn............",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeddddddddddddddddddddddddddddddddddddddcccbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn...........",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeddddddddddddddddddddddddddddddddddddccccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpp..........",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeedddddddddddddddddddddddddddddddddddcccbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpp..........",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeddddddddddddddddddddddddddddddddccccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccoonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpppp........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeddddddddddddddddddddccccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccoooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpppp........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddddddddccccbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccoooooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnppppp........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeedddddddddddfcccbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccooooooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpppp.........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccoooooooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpppp.........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffccbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccooooooooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnppppp.........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccoooooooooonnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnpppppp.........",
  ".....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccoooooooooooooonnnnnnnnnnnnnnnnnnnnnnnnnnnppppppp.........",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccooooooooooooooonnnnnnnnnnnnnnnnnnnnnnnnpppppppp.........",
  "....................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccoooooooooooooooonnnnnnnnnnnnnnnnnnnnnppppppppp.........",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccooooooooooooooooonnnnnnnnnnnnnnnnnnpppppppppp.........",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccooooooooooooooooooooonnnnnnnnnnnnppppppppppp.........",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccooooooooooooooooooooooonnnnnnnnnppppppppppp.........",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbbbbbbcccccccccccccccccccccccccccccccccccccccccccoooooooooooooooooooooooonnnnnnnpppppppppppp.........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccccoooooooooooooooooooooooooonnnnnpppppppppppp.........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbbbbbbbccccccccccccccccccccccccccccccccccccccccccccooooooooooooooooooooooooooonnnnpppppppppppp.........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbbbbbbfffccccccccccccccccccccccccccccfcccccccccccccooooooooooooooooooooooooooooooppppppppppppp.........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbbbbbbfffffccccccccccccccccccccccccccffffffcccccccccoooooooooooooooooooooooooooooooppppppppppp..........",
  ".................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffbbbbbbbbbbbbbbbbbbbbbbbffffffccccccccccccccccccccccccffffffffffffffffoooooooooooooooooooooooooooooooopppppppppp..........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffbbbbbbbbbbbbbbbbbbbbbbbffffffffccccffffffccccccffffffffffffffffffffffooooooooooooooooooooooooooooooooopppppppppp..........",
  "..................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffbbbbbbbbbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooppppppppp...........",
  "....i..............................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffbbbbbbbbbbbbbbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooopppppppp...........",
  "...ii................................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffbbbbbbbbbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooopppppppp...........",
  "........iiii.........................hhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffbbbbbbbbbbbbbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooopppppppp...........",
  ".......iiiiii........iii..............hhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffbbbbbbbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooooopppppppp...........",
  "......iiiiiiii.......iii..............hhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffbbbbbbbbbbbbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooppppppp...........",
  "......iiiiiiii.......iii...............hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopppppp...........",
  "......iiiiiiiiii.....iiii..............hhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffbbbbbbbbbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooooooooppppp............",
  "......iiiiiiiiii.....iiiii.............hhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffbbbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooooooooopppp............",
  ".......iiiiiiiii.....iiii.............hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffbbbbbbbbbbbbbbfffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopppp............",
  "........iiii..........................hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffbbbbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopppp............",
  "......................................hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffffbbbbbbbbbffffffffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooooooooppp.............",
  ".......iii...........................hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffbbbbffffffffffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooooooooooopp.............",
  "......iiiii..........iii.........hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopp.............",
  "......iiiii..iii.....iii..........hhhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopp.............",
  "........iii..iiii...i.............hhhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooooooopp.............",
  ".............iiii.iiii............hhhhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooooo...o..............",
  "..............iii.iiiii............hhhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooo...................",
  "...................iiii............hhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooooo...................",
  "...................................hhhhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooo...................",
  "...................................hhhhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooooo...................",
  "....................................hhhhhhhhhhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooooo..................",
  "....................................hhhhhh.hhhhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffmfffffffffffffffffffffffffffmmffffffffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooooo...................",
  "....i...iii.........................hhhhh...hhhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffffmmmmfffffffffffffffmmmmmmmmmmmmmjjlffffffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooooooooo....................",
  "....i..iiii.........................hhhh.....hhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffmmmmmmffffmmmmmmmmmmmmmmmmmmmmmjjjjllfffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooooo.....................",
  ".......iiiiii.......................hhhh.....hhhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffmmmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjlllffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooooo.......................",
  ".........iiii......ii...............h.........hhhhhhhheeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjllllffffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooooooo........................",
  "..........iii......ii...........................hh......eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeefffffffmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjlllllfffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooooo.........................",
  "..........i..............................................eeeeeee...eeeeeeeeeeeeeeeeeeeeeeeeeeeeeffffffffmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjllllllffffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooooooo..........................",
  ".........ii..............................................eeeeee.....eeeeeeeeeeeeeeeeeeeeeeeeeeeemmmmfffmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjlllllllffffffffffffffffffffffffffffffffffffffffffooooooooooooooooooooooo..........................",
  ".........................................................eeeeee......eeeeeeeeeeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjllllllllllfffffffffffffffffffffffffffffffffffffffffoooooooooooooooooooo...........................",
  ".........................................................eeeee........eeeeeeeeeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjllllllllllllffffffffffffffffffffffffffffffffffffffffffffooooooooooooo.............................",
  "..........iii...........................................eeeee..........eeeeeeeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllffffffffffffffffffffffffffffffffffffffffffoooooo..................................",
  "..........ii...........................................eee.............eeeeeeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllffffffffffffffffffffffffffffffffffffffffoo.....................................",
  "...................iii.................................eee..............eeeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllfflllllllllfffffffffffffffffffffffffffff......................................",
  "..................iiiii...............................eeee..............eeeeeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllfffffffffffffffffffffffffff.......................................",
  ".................iiiiii...............................eeee...............eeeeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllllllllllllllllfffffffffffffff....ffffff........................................",
  ".................iiiiii...............................eeee................eeeeeeeeeeeeemmmmmmmmmmmmmmmmmmmmmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllllllllllllllllfffff...ffffff......fffff........................................",
  ".................iiiiii...............................eee..................eeeeeeeeeeemmmmmmkkkkkkkkkkkkkmmmmmmmmjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllllfff......fff.........f..........................................",
  "..................iiii.................................e....................eeeeeeeeeemmkkkkkkkkkkkkkkkkkkkkkkmmjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllllfff.............................................................",
  "..............................................................................eeeeeeekkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllllllllllllllllllff.............................................................",
  "..............................................................................eeeeeekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllllllllllllllllllf..............................................................",
  "..............................................................................eeeeekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjjjjjjjjjjjjjjjjjjjjjjjllllllllllllllllllllllllllllllllllf..............................................................",
  "..............................................................................eeeekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllllll..............................................................",
  "..............................................................................eeekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjjjjjjjjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllll...............................................................",
  "..............................................................................eeekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjjj...jjjjjjjjjjjjjjjjlllllllllllllllllllllllllllllllll...............................................................",
  "..............................................................................eekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjjjj.......jjjjjjjjjjjjjjlllllllllllllllllllllllllllllll................................................................",
  "...............................................................................ekkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjjjj..........jjjjjjjjjjjjlllllllllllllllllllllllllllllll................................................................",
  ".................................................................................kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkjj.............jjjjjjjjjjjllllllllllllllllllllllllllllll.................................................................",
  ".....................................................................................kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk................jjjjjjjjjllllllllllllllllllllllllllllll..................................................................",
  ".......................................................................................kkkkkkkkkkkkkkkkkkkkkkkkkkkkkk...................jjjjjjjjlllllllllllllllllllllllllllll...................................................................",
  ".........................................................................................kkkkkkkkkkkkkkkkkkkkkkkkkkk.....................jjjjjjjlllllllllllllllllllllllllll.....................................................................",
  "...........................................................................................kkkkkkkkkkkkkkkkkkkkkkkk........................................lllllll.llllllll.....................................................................",
  "............................................................................................kkkkkkkkkkkkkkkkkkkkk....................................................llll.......................................................................",
  ".............................................................................................kkkkkkkk..kkkkkkkkk................................................................................................................................",
  "..............................................................................................kkkkk.....kkkkkkk.................................................................................................................................",
  ".........................................................................................................kkkkk..................................................................................................................................",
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
