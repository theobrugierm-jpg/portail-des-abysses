// Données écrites à la main : personnages, scènes de lieux (images avec bâtiments cliquables), textes d'accueil.
// Les royaumes, régions et lieux viennent de atlas.js (généré). Les textes des livres sont dans plateforme/textes/.

const CONTINENT = {
  nom: 'Varennes',
  intro: [
    'Le continent de Varennes compte cinq royaumes : Erigne au centre, Salvène sur la côte ouest, l’Empire d’Ardance au sud, Lumen à l’est et Morne au nord, englouti par le Portail des Abysses.',
    'Trois mers le bordent : la **Mer des Brumes** à l’ouest, la **Mer de l’Aube** à l’est, la **Mer Ardente** au sud. Au nord, au-delà de Morne, personne ne sait.',
    'Deux grands fleuves le traversent : **l’Orbe**, des Cimes-Grises jusqu’à Bouche-d’Orbe, et **la Vervonne**, du Mont Ardent jusqu’à Port-Salvène, seule route naturelle entre Ardance et Erigne.'
  ]
};

// Élément et personnages principaux de chaque royaume (tableau « Vue d'ensemble » de l'atlas)
const ROYAUME_PLUS = {
  erigne:  { element: 'Terre, Foudre', couleur: '#7fbf4f' },
  salvene: { element: 'Eau', couleur: '#4fa8d8' },
  ardance: { element: 'Feu', couleur: '#e0703a' },
  lumen:   { element: 'Lumière', couleur: '#f3d877' },
  morne:   { element: 'Ténèbres', couleur: '#a77ed8' }
};

// Portraits (dernières versions validées : formes 1, Ormond v5, Crouti = golem de fromage 32 px). Clé = nom tel qu'il apparaît dans l'atlas.
const PERSOS = {
  'Elodie':   { img: 'plateforme/img/persos/elodie.png' },
  'Lisa':     { img: 'plateforme/img/persos/lisa.png' },
  'Ormond':   { img: 'plateforme/img/persos/ormond.png' },
  'Mâchefer': { img: 'plateforme/img/persos/machefer.png' },
  'Tobie':    { img: 'plateforme/img/persos/tobie.png' },
  'Robin':    { img: 'plateforme/img/persos/robin.png' },
  'Crouti':   { img: 'plateforme/img/persos/crouti.png' }
};

// Lieux qui ont leur propre image : on y entre en cliquant sur leur icône.
// zone = [gauche, haut, largeur, hauteur] en % de l'image.
// Facultatif : nomEnHaut (étiquette au-dessus du bâtiment), vers (adresse d'un autre lieu de la carte à ouvrir au clic).
const SCENES = {
  champirault: {
    image: 'plateforme/img/lieux/champirault.png', largeur: 1056, hauteur: 1344,
    ambiance: 'Un soir d’hiver, au pied est de l’Échine',
    batiments: [
      { id: 'taverne', nom: 'La taverne', zone: [41.2, 40.2, 16.6, 8.2],
        texte: 'Le cœur du village. Les soirs d’hiver, les habitants s’y rassemblent pour se réchauffer après une journée bien remplie.' },
      { id: 'atelier', nom: 'L’atelier d’Abel', zone: [80.8, 51.6, 12.2, 8.6],
        texte: 'Abel, mage envoyé par l’Ordre il y a quatre ans, y soigne les gens et les bêtes et y entretient les objets runés. C’est ici qu’il grave les runes de la pioche de Marco.', persos: ['Abel'] },
      { id: 'ecole', nom: 'L’école', zone: [19, 54, 12.4, 6.5],
        texte: 'Abel y enseigne certaines matières aux enfants du village.', persos: ['Abel'] },
      { id: 'place', nom: 'La place de la fête', zone: [39, 50, 23, 9.6],
        texte: 'Mât, puits, étals et guirlandes : tout le village prépare la prochaine fête.' },
      { id: 'mine', nom: 'La mine', zone: [70.5, 10.4, 6.6, 6],
        texte: 'Creusée dans la falaise de l’Échine. Marco, jeune mineur, y descend chaque jour.', persos: ['Marco'] },
      { id: 'forge', nom: 'La forge', zone: [72.4, 35, 12.8, 7.8],
        texte: 'La forge du village, au bord du chemin de la mine.' },
      { id: 'moulin', nom: 'Le moulin', zone: [10.4, 41.7, 10.9, 6.4],
        texte: 'Un moulin à eau sur le ruisseau gelé.' },
      { id: 'grange', nom: 'La grange', zone: [82.8, 78.5, 12.8, 6.8],
        texte: 'Grange et champs enneigés à la sortie du village.' }
    ]
  },
  combe: {
    image: 'plateforme/img/lieux/combe-aux-hetres.png', largeur: 1920, hauteur: 1080,
    ambiance: 'Un matin de printemps, à la lisière de Vervaille',
    batiments: [
      { id: 'maison-elodie', nom: 'La maison d’Elodie', zone: [79.8, 16.5, 11, 17.2], nomEnHaut: true,
        texte: 'Un peu à l’écart, contre la forêt. Elodie y vit avec ses parents, entre le potager, le tas de bois et la hache plantée dans sa souche.', persos: ['Elodie', 'ses parents'] },
      { id: 'place', nom: 'La place du Grand Hêtre', zone: [39.2, 47, 23.4, 19.6],
        texte: 'Un hêtre géant, un banc tout autour, des étals et des fanions : c’est ici que le village se retrouve.' },
      { id: 'auberge', nom: 'L’auberge', zone: [39.2, 30.6, 13.4, 16.1], nomEnHaut: true,
        texte: 'La plus grande bâtisse du village, avec ses tables dehors dès les premiers beaux jours.' },
      { id: 'halle', nom: 'La halle du marché', zone: [62.7, 40, 10.6, 14.6],
        texte: 'Un grand toit de bois posé sur des poteaux, où fermiers et artisans viennent vendre leurs produits.' },
      { id: 'four', nom: 'Le four à pain', zone: [33.4, 45.2, 5.6, 8.7],
        texte: 'Le four partagé par tout le village, allumé dès l’aube.' },
      { id: 'scierie', nom: 'La scierie', zone: [19.9, 17.8, 11.8, 13],
        texte: 'Sa roue à eau entraîne la scie qui débite les troncs rapportés par les bûcherons.' },
      { id: 'lavoir', nom: 'Le lavoir', zone: [24.6, 67.2, 7.2, 8.6],
        texte: 'Au bord du ruisseau, on y lave le linge et on y échange les nouvelles.' },
      { id: 'cidrerie', nom: 'Le verger et la cidrerie', zone: [80.4, 67.6, 17.2, 29.4], nomEnHaut: true,
        texte: 'Les arbres fruitiers sont en fleurs. À l’automne, leurs fruits rempliront les tonneaux de la cidrerie.' },
      { id: 'grange', nom: 'La grange', zone: [3, 70.8, 8, 15.4],
        texte: 'La réserve de foin du village, juste à côté du pré aux moutons.' },
      { id: 'chemin-ranch', nom: 'Vers le Ranch →', zone: [89.2, 33, 8.4, 7], vers: 'erigne/erigne-foret-de-vervaille/ranch',
        texte: 'Le chemin qui mène au ranch de la mère d’Elodie.' }
    ]
  }
};
