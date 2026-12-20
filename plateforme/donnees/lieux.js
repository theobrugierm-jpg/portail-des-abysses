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
  }
};
