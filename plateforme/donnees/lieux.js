// Données écrites à la main : personnages, scènes de lieux (images avec bâtiments cliquables), textes d'accueil.
// Les royaumes, régions et lieux viennent de atlas.js (généré). Les textes des livres sont dans plateforme/textes/.

const CONTINENT = {
  nom: 'Varennes',
  intro: [
    'Le continent de Varennes compte cinq royaumes : Erigne au centre, Salvène sur la côte ouest, l’Empire d’Ardance au sud, Lumen à l’est et Morne au nord, englouti par le Portail des Abysses. Entre eux, les **Cités Franches** n’obéissent à personne.',
    'Trois mers le bordent : la **Mer des Brumes** à l’ouest, la **Mer de l’Aube** à l’est, la **Mer Ardente** au sud. Une quatrième, la **Mer Close**, s’ouvre en son cœur, entre Lumen et Ardance. Au nord-ouest, des marins jurent avoir vu une autre terre : l’Outre-Brume.',
    'Deux grands fleuves le traversent : **l’Orbe**, des Cimes-Grises jusqu’à Bouche-d’Orbe, et **la Vervonne**, du Mont Ardent jusqu’à Port-Salvène, seule route naturelle entre Ardance et Erigne.'
  ]
};

// Élément et personnages principaux de chaque royaume (tableau « Vue d'ensemble » de l'atlas)
const ROYAUME_PLUS = {
  erigne:  { element: 'Terre, Foudre', couleur: '#7fbf4f' },
  salvene: { element: 'Eau, Terre', couleur: '#4fa8d8' },
  ardance: { element: 'Feu, Foudre', couleur: '#e0703a' },
  lumen:   { element: 'Terre, Lumière', couleur: '#f3d877' },
  morne:   { element: 'Terre, Ténèbres', couleur: '#a77ed8' },
  cites:   { element: 'Tous les éléments', couleur: '#4fb3a6', genre: 'Pays neutre' }
};

// Portraits (dernières versions validées : formes 1, Ormond v5, Crouti = golem de fromage 32 px). Clé = nom tel qu'il apparaît dans l'atlas.
const PERSOS = {
  'Elodie':   { img: 'plateforme/img/persos/elodie.png' },
  'Christine': { img: 'plateforme/img/persos/mere-elodie.png' },
  'Gaetan':   { img: 'plateforme/img/persos/pere-elodie.png' },
  'Lisa':     { img: 'plateforme/img/persos/lisa.png?v=3' },
  'Ormond':   { img: 'plateforme/img/persos/ormond.png' },
  'Mâchefer': { img: 'plateforme/img/persos/machefer.png' },
  'Tobie':    { img: 'plateforme/img/persos/tobie.png' },
  'Robin':    { img: 'plateforme/img/persos/robin.png' },
  'Crouti':   { img: 'plateforme/img/persos/crouti.png' },
  'Eris':     { img: 'plateforme/img/persos/eris.png' },
  'Gérard':   { img: 'plateforme/img/persos/gerard.png' },
  'Théo':     { img: 'plateforme/img/persos/theo.png' },
  'Bastien':  { img: 'plateforme/img/persos/bastien.png' },
  'L’étranger': { img: 'plateforme/img/persos/etranger.png?v=2' }
};

// Lieux qui ont leur propre image : on y entre en cliquant sur leur icône.
// zone = [gauche, haut, largeur, hauteur] en % de l'image.
// Facultatif : nomEnHaut (étiquette au-dessus du bâtiment), vers (adresse d'un autre lieu de la carte à ouvrir au clic),
// animee (sur le lieu : version animée de l'image, remplacée par l'image fixe si le visiteur a désactivé les animations),
// interieur (clé de INTERIEURS : on entre dans le bâtiment), remonte (true : on ressort vers l'image d'avant).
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
    image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Un matin de printemps, à la lisière de Vervaille',
    batiments: [
      { id: 'maison-elodie', nom: 'La maison d’Elodie', zone: [79.8, 16.5, 11, 17.2], nomEnHaut: true, interieur: 'maison-elodie',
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
      { id: 'foret', nom: 'La forêt', zone: [55, 1, 24, 11.5],
        texte: 'Les premiers hêtres de Vervaille commencent à deux pas de la maison d’Elodie.', persos: ['Elodie', 'Lisa'] },
      { id: 'chemin-ranch', nom: 'Vers le Ranch →', zone: [89.2, 33, 8.4, 7], vers: 'erigne/erigne-foret-de-vervaille/ranch',
        texte: 'Le chemin qui mène au ranch de Christine, la mère d’Elodie.' }
    ]
  },
  fondebraise: {
    image: 'plateforme/img/lieux/fondebraise.png', animee: 'plateforme/img/lieux/fondebraise-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Une fin d’après-midi d’été, au pied des Monts Solaires',
    batiments: [
      { id: 'reliquaire', nom: 'Le Reliquaire des Cinq', zone: [43.5, 13.7, 19.6, 37.2], nomEnHaut: true,
        texte: 'L’ancienne forge du maître, devenue musée. Au sommet de la grande cheminée, le feu brûle encore. On vient de tout l’Empire y voir Cendrelame, endormie sous verre.', persos: ['Tobie', 'l’étranger'] },
      { id: 'place', nom: 'La Grande Place', zone: [42.5, 51, 21.7, 13], interieur: 'grande-place' },
      { id: 'forges', nom: 'La Rue des Forges', zone: [65.6, 14.1, 19.2, 36.3], nomEnHaut: true, interieur: 'rue-des-forges' },
      { id: 'marche', nom: 'Le marché', zone: [59.6, 62.6, 15.2, 17.4], interieur: 'marche-fondebraise' },
      { id: 'auberge', nom: 'L’auberge des pèlerins', zone: [33.3, 52, 11.8, 14.6],
        texte: 'Elle loge les visiteurs venus voir les œuvres du maître. Depuis la guerre, les voyageurs étrangers s’y font rares.' },
      { id: 'thermes', nom: 'Les thermes', zone: [22.9, 20.6, 10, 18.1],
        texte: 'Un grand bassin et trois coupoles turquoise, où l’on vient se laver de la suie et de la poussière.' },
      { id: 'carriere', nom: 'La carrière', zone: [85.8, 15.5, 4, 12.5],
        texte: 'Une galerie creusée dans la falaise. Les wagonnets descendent droit vers la Rue des Forges.' },
      { id: 'porte', nom: 'La porte de la ville', zone: [48, 75.6, 10.6, 18.3],
        texte: 'Deux tours aux couleurs de l’Empire. Depuis la guerre, les gardes regardent de près tous ceux qui viennent d’ailleurs.' },
      { id: 'remparts', nom: 'Le guet des remparts', zone: [28.5, 77.5, 12, 11.5],
        texte: 'Des sentinelles se relaient sur le chemin de ronde, de jour comme de nuit. La guerre est finie, mais personne n’a donné l’ordre de descendre.' },
      { id: 'charbonniers', nom: 'Les charbonniers', zone: [0.8, 42, 14.8, 41.3],
        texte: 'Avant la ville, il n’y avait ici qu’un hameau de charbonniers. Leurs meules fument toujours, hors des murs.' }
    ]
  },
  'roc-aux-cerfs': {
    image: 'plateforme/img/lieux/roc-aux-cerfs.png', animee: 'plateforme/img/lieux/roc-aux-cerfs-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Une fin d’après-midi d’automne, dans les Monts du Levant',
    batiments: [
      { id: 'lisa', nom: 'La maison de Lisa', zone: [64.9, 28, 9.6, 14.8], nomEnHaut: true, interieur: 'maison-lisa', persos: ['Lisa', 'Clem'],
        texte: 'Sur la terrasse du haut, à deux pas de la cascade. Lisa y vit avec Clem, son cousin. Tous deux sont les neveux d’Ormond.' },
      { id: 'chasseurs', nom: 'La maison des chasseurs', zone: [21.8, 26.7, 11.7, 17.6], nomEnHaut: true, interieur: 'maison-chasseurs',
        texte: 'La plus haute bâtisse du village, avec ses grands bois de cerf au pignon. Les battues s’y préparent et s’y racontent.' },
      { id: 'auberge', nom: 'L’auberge', zone: [21.4, 51.1, 11.9, 15.2], nomEnHaut: true, interieur: 'auberge-roc',
        texte: 'Le bouclier accroché au mur a connu la guerre. La fondue, elle, est de ce soir.' },
      { id: 'place', nom: 'La place du bassin', zone: [33.5, 58.5, 15.8, 13], interieur: 'place-roc',
        texte: 'Des étals, des guirlandes et l’eau de la cascade qui chante dans la pierre.' },
      { id: 'facteur', nom: 'L’atelier du facteur d’arcs', zone: [63.2, 51.9, 11, 14.8], nomEnHaut: true, interieur: 'facteur-arcs',
        texte: 'Il fabrique les arcs de tout le village, et la cible d’à côté sert à les essayer.' },
      { id: 'cave', nom: 'La cave à fromages', zone: [17.7, 75.6, 9.2, 10.2], interieur: 'cave-fromages',
        texte: 'Creusée dans la terrasse, fraîche été comme hiver.' },
      { id: 'bergerie', nom: 'La bergerie', zone: [74.3, 81.1, 12.3, 9.4], interieur: 'bergerie-roc',
        texte: 'Le troupeau est redescendu de l’alpage avec les premiers froids.' },
      { id: 'belvedere', nom: 'Le belvédère', zone: [85.6, 20.7, 14.2, 20], nomEnHaut: true, interieur: 'belvedere-roc',
        texte: 'Une avancée de planches au-dessus du vide et une tour de guet, face aux cols.' },
      { id: 'cascade', nom: 'La cascade', zone: [49.8, 10, 6, 25.6],
        texte: 'Elle tombe de la falaise, saute d’une terrasse à l’autre et traverse tout le village. On l’entend de partout, même la nuit.' }
    ]
  }
};

// Intérieurs : même principe que SCENES, ouverts depuis un bâtiment (ou une pièce) qui porte « interieur: 'clé' ».
// dehors: true = gros plan sur un endroit en plein air (marché, place…) plutôt qu'une pièce.
// Images et zones en % : outils/village/interieur_elodie.py (zones-interieur.json), marche_fondebraise.py (zones-marche.json), rue_des_forges.py et grande_place.py (zones-<nom>.json) ; Roc-aux-Cerfs : interieurs_roc.py, place_roc.py, bergerie_roc.py, belvedere_roc.py.
const INTERIEURS = {
  'grande-place': {
    nom: 'La Grande Place', dehors: true, image: 'plateforme/img/lieux/grande-place.png', animee: 'plateforme/img/lieux/grande-place-animee.webp', largeur: 2240, hauteur: 1260,
    ambiance: 'Une fin d’après-midi d’été, devant le Reliquaire',
    texte: 'Le cœur de Fondebraise. Autour de la statue du maître se croisent les pèlerins, les marchands et les curieux, sous la flamme qui ne s’éteint jamais. Les soldats de l’Empire ne sont jamais loin.',
    batiments: [
      { id: 'forges', nom: 'Vers la Rue des Forges →', zone: [79, 20, 7, 34], nomEnHaut: true, vers: 'ardance/ardance-monts-solaires/fondebraise/forges' },
      { id: 'marche', nom: 'Vers le marché →', zone: [84.6, 72.1, 15.4, 20.8], nomEnHaut: true, vers: 'ardance/ardance-monts-solaires/fondebraise/marche' },
      { id: 'ville', nom: '↓ Vers le reste de la ville', zone: [43.8, 89.8, 9.5, 10.2], nomEnHaut: true, remonte: true },
      { id: 'reliquaire', nom: 'Le Reliquaire des Cinq', zone: [20.6, 0.6, 58.8, 54.6],
        texte: 'L’ancienne forge du maître, devenue musée. Cinq feux brûlent sur ses toits, et celui de la grande cheminée ne s’est jamais éteint. Par la porte ouverte, on devine une vitrine sur son socle de basalte, tout au fond de la grande salle.', persos: ['Tobie', 'l’étranger'] },
      { id: 'statue', nom: 'La statue du maître', zone: [46.2, 52.5, 7.1, 27.5],
        texte: 'Le maître à l’enclume, le marteau levé. Le cuivre brille là où les visiteurs posent la main. Chaque soir, on trouve de nouvelles fleurs et des bougies à ses pieds.' },
      { id: 'rayons', nom: 'Les cinq rayons', zone: [45, 82, 9, 7.5],
        texte: 'Cinq rayons de cuivre partent du Reliquaire et traversent les pavés. En fin de journée, le soleil semble courir dessus.' },
      { id: 'tobie', nom: 'Le cadet au carnet', zone: [41.2, 53.5, 3.7, 8.6],
        texte: 'Tobie profite d’une permission. Il a déjà fait trois fois le tour de la place, et il note encore quelque chose.', persos: ['Tobie'] },
      { id: 'etranger', nom: 'L’homme encapuchonné', zone: [55.3, 53.5, 4.7, 9.1],
        texte: 'Couvert de la tête aux pieds, en plein été. Il traverse la place sans regarder personne, et presque personne ne le regarde.', persos: ['l’étranger'] },
      { id: 'gardes', nom: 'Les gardes du Reliquaire', zone: [38.4, 44.4, 3.2, 11.8],
        texte: 'Deux gardes de l’Empire, casque doré et lance au pied. Ils saluent les habitués et observent longtemps les autres.' },
      { id: 'releve', nom: 'La relève de la garde', zone: [25.9, 51.6, 13.9, 14.4],
        texte: 'Six soldats au pas, bannière en tête. À chaque relève, les conversations baissent d’un ton, puis reprennent.' },
      { id: 'officiere', nom: 'L’officière à cheval', zone: [17.6, 48.6, 8.0, 14.0],
        texte: 'Panache blanc et cape rouge. Elle surveille la relève sans dire un mot, et les rangs se redressent tout seuls.' },
      { id: 'ronde', nom: 'La ronde', zone: [77.9, 50.0, 6.7, 14.4],
        texte: 'Trois soldats font le tour des quartiers, du matin au soir. En Ardance, l’armée fait partie du décor.' },
      { id: 'auberge', nom: 'L’auberge des pèlerins', zone: [0.0, 9.5, 19.6, 43.0],
        texte: 'Elle loge les visiteurs venus voir les œuvres du maître. Les meilleures tables sont celles de la terrasse, avec vue sur le Reliquaire. Depuis la guerre, les voyageurs étrangers s’y font rares.' },
      { id: 'permission', nom: 'Les soldats en permission', zone: [5.0, 48.6, 6.2, 8.6],
        texte: 'Une heure de repos avant de reprendre la garde. Ils ont gardé leur casque, au cas où l’officière regarderait par ici.' },
      { id: 'thermes', nom: 'Les thermes', zone: [15.6, 19.8, 7.7, 20.3],
        texte: 'Au bout de la ruelle, la coupole turquoise des thermes. On vient s’y laver de la suie et de la poussière.' },
      { id: 'fontaines', nom: 'La fontaine de l’ouest', zone: [19.5, 64.3, 9.6, 14.3],
        texte: 'L’eau descend des Monts Solaires et arrive ici encore fraîche. On y remplit les jarres avant les grosses chaleurs.' },
      { id: 'fontaine-est', nom: 'La fontaine de l’est', zone: [70.9, 64.3, 9.6, 14.3],
        texte: 'Tout le monde jure que son eau est meilleure que celle d’en face. C’est pourtant la même.' },
      { id: 'annonces', nom: 'Le panneau des annonces', zone: [87.5, 47.6, 8.0, 12.9],
        texte: 'Avis de l’Empire, objets perdus, offres d’apprentissage. On vient surtout y lire les nouvelles, et les commenter à voix haute.' },
      { id: 'pelerins', nom: 'Le guide et ses pèlerins', zone: [36.2, 73.0, 9.1, 13.3],
        texte: 'Il raconte la vie du maître dix fois par jour. L’histoire s’allonge un peu à chaque visite.' },
      { id: 'peintre', nom: 'Le peintre', zone: [57.9, 77.5, 7.2, 9.7],
        texte: 'Il peint le Reliquaire chaque été, toujours à la même heure. Il n’est jamais content de la flamme.' },
      { id: 'musiciens', nom: 'Les musiciens', zone: [52.5, 87.3, 8.3, 9.5], nomEnHaut: true,
        texte: 'Un violon, un tambour et une écuelle. Ils jouent plus vite quand les enfants se mettent à danser.' },
      { id: 'pigeons', nom: 'Le banc aux pigeons', zone: [66.7, 83.8, 9.6, 9.7], nomEnHaut: true,
        texte: 'Un sac de graines, deux habitués et tous les pigeons du quartier. Chacun a déjà son nom.' },
      { id: 'chariot', nom: 'Le chariot des pèlerins', zone: [1.3, 78.3, 23.4, 14.4], nomEnHaut: true,
        texte: 'Trois jours de route depuis la plaine. On descend, on s’étire, et on lève tout de suite la tête vers la grande cheminée.' }
    ]
  },
  'rue-des-forges': {
    nom: 'La Rue des Forges', dehors: true, image: 'plateforme/img/lieux/rue-des-forges.png', animee: 'plateforme/img/lieux/rue-des-forges-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Une fin d’après-midi d’été, à l’ombre de la falaise',
    texte: 'Trois forges ouvertes sur la rue, un canal qui fait tourner les machines, et le bruit des marteaux qui ne s’arrête qu’à la nuit.',
    batiments: [
      { id: 'grande-place', nom: '← Vers la Grande Place', zone: [0, 43.5, 15.4, 12.5], vers: 'ardance/ardance-monts-solaires/fondebraise/place' },
      { id: 'grande-forge', nom: 'La grande forge', zone: [0.3, 7.4, 24.8, 34.4],
        texte: 'Le foyer y ronfle du matin au soir. L’été, il fait si chaud que les forgerons travaillent torse nu. L’apprenti au soufflet, lui, n’a pas le droit de ralentir.' },
      { id: 'lames', nom: 'Les forgeurs de lames', zone: [25.2, 7, 24.2, 34.4],
        texte: 'Deux marteaux sur la même enclume, chacun son tour, sans jamais se gêner. Les lames finies attendent leur garde sur le râtelier.' },
      { id: 'fonderie', nom: 'La fonderie', zone: [49.6, 7.4, 24.5, 34.3],
        texte: 'Le métal en fusion coule du creuset dans les moules. Le vieux fondeur juge la chaleur à la couleur, et il se trompe rarement.' },
      { id: 'carriere', nom: 'La descente de la carrière', zone: [76.6, 13, 18.5, 35.6],
        texte: 'Les wagonnets sortent de la falaise chargés de pierre et de minerai. Là-haut, sur l’échafaudage, deux carriers taillent encore la roche.' },
      { id: 'martinet', nom: 'Le martinet', zone: [1.1, 59.3, 21.9, 25.2],
        texte: 'L’eau du canal fait tourner la roue, et la roue soulève un marteau que trois hommes ne porteraient pas. On règle sa journée sur ses coups.' },
      { id: 'trempe', nom: 'Le bassin de trempe', zone: [24.4, 71, 8.8, 11],
        texte: 'La lame passe du rouge au gris dans un nuage de vapeur. Trop tôt, elle plie. Trop tard, elle casse.' },
      { id: 'remouleur', nom: 'Le rémouleur', zone: [37.3, 72, 8, 10],
        texte: 'Couteaux, haches et ciseaux passent sur sa meule. Les étincelles amusent les enfants, moins les chapeaux de paille.' },
      { id: 'porteur-eau', nom: 'Le porteur d’eau', zone: [39.8, 59.4, 6.6, 10],
        texte: 'Il monte et descend la rue avec ses deux seaux. C’est l’homme le plus attendu de l’été.' },
      { id: 'armurier', nom: 'L’armurier', zone: [56.6, 57, 15.6, 24.3],
        texte: 'Épées, casques et boucliers peints. Il laisse les curieux soupeser, mais surveille surtout les enfants.' },
      { id: 'marechal', nom: 'Le maréchal-ferrant', zone: [76.6, 66.5, 14.7, 15.5],
        texte: 'Le cheval tend la patte de lui-même. Il connaît la maison, et la pomme qui l’attend à la fin.' },
      { id: 'lingots', nom: 'Les lingots', zone: [0.2, 87.5, 11.4, 10.2], nomEnHaut: true,
        texte: 'Cuivre à gauche, fer à droite, prêts à partir vers les foyers.' },
      { id: 'pause', nom: 'La pause', zone: [16.8, 87, 9.4, 11], nomEnHaut: true,
        texte: 'Du pain, du fromage et une grande cruche d’eau. Dix minutes à l’ombre, puis chacun retourne à son enclume.' },
      { id: 'apprentis', nom: 'Le banc des apprentis', zone: [34.5, 87.8, 8.2, 9.6], nomEnHaut: true,
        texte: 'On commence par des clous. Le forgeron en jette neuf sur dix, et garde le dixième sans rien dire.' },
      { id: 'charbon', nom: 'La livraison de charbon', zone: [57.8, 85.6, 18.4, 12.2], nomEnHaut: true,
        texte: 'Les charbonniers descendent chaque jour avec leur âne. Sans eux, toute la rue s’éteindrait.' },
      { id: 'soldats', nom: 'La troupe', zone: [49, 41.3, 13.4, 16.9],
        texte: 'Ils viennent chercher les armes commandées par l’Empire. Un officier compte les lames une par une, sans se presser.' },
      { id: 'cloches', nom: 'Les cloches', zone: [81.8, 82.4, 13.5, 15.6], nomEnHaut: true,
        texte: 'Trois cloches de bronze sorties de la fonderie. Avant de les livrer, on les fait sonner une fois, et toute la rue s’arrête pour écouter.' }
    ]
  },
  'marche-fondebraise': {
    nom: 'Le marché de Fondebraise', dehors: true, image: 'plateforme/img/lieux/marche-fondebraise.png', animee: 'plateforme/img/lieux/marche-fondebraise-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Une fin d’après-midi d’été, derrière la Grande Place',
    texte: 'Des étals serrés sous leurs toiles rayées, l’odeur du pain, des épices et de la braise. Par l’arche, on aperçoit la statue du maître.',
    batiments: [
      { id: 'grande-place', nom: 'Vers la Grande Place ↑', zone: [45.4, 0, 12.9, 24.8], vers: 'ardance/ardance-monts-solaires/fondebraise/place' },
      { id: 'boulanger', nom: 'Le boulanger', zone: [0.1, 16.3, 13.5, 24.3],
        texte: 'Miches rondes, pains fendus et baguettes encore tièdes. En fin d’après-midi, il ne reste que les plus belles.' },
      { id: 'epices', nom: 'Les épices', zone: [14.4, 17, 14.6, 24.3],
        texte: 'Des cônes rouges, ocre et verts dans leurs coupes de cuivre, et des tresses de piments et d’ail au-dessus du comptoir. Tout se pèse à la petite balance.' },
      { id: 'etoffes', nom: 'Les étoffes', zone: [29.6, 16.3, 14.6, 24.3],
        texte: 'Rouleaux, coupons pliés et voiles qui flottent au vent. La marchande devine la couleur que tu cherches avant toi.' },
      { id: 'cuivres', nom: 'Le chaudronnier', zone: [59.1, 16.7, 14, 24.3],
        texte: 'Poêles, bassines et aiguières battues à deux pas d’ici, dans la Rue des Forges. Elles tintent dès que le vent se lève.' },
      { id: 'livres', nom: 'Le bouquiniste', zone: [73.9, 16.3, 14.4, 24.3],
        texte: 'Des livres d’occasion, des cartes et un vieux marchand qui lit plus qu’il ne vend.' },
      { id: 'fleurs', nom: 'La fleuriste', zone: [88.4, 17, 11.6, 24.3],
        texte: 'Seaux de fleurs fraîches et couronnes tressées. Une tache de fraîcheur dans une ville de pierre et de feu.' },
      { id: 'fruits', nom: 'Les fruits', zone: [1.4, 48.5, 16.5, 24.3],
        texte: 'Oranges, figues, citrons, grenades et grappes de raisin, montés en pyramides dès le matin.' },
      { id: 'fromages', nom: 'Fromages et olives', zone: [20.2, 49.3, 14.2, 24.3],
        texte: 'Grosses meules, petits chèvres et jattes d’olives. On goûte d’abord, on discute le prix ensuite.' },
      { id: 'fontaine', nom: 'La fontaine du marché', zone: [43.1, 59.1, 13.8, 21.9],
        texte: 'Une flamme dorée posée sur l’eau. On y remplit les jarres, on s’y donne rendez-vous, et les pigeons surveillent les miettes.' },
      { id: 'souvenirs', nom: 'Les souvenirs du Reliquaire', zone: [65.6, 49.3, 14.2, 24.3],
        texte: 'Cierges, médailles, petits Reliquaires de pierre et Cendrelame en bois peint. Les enfants les essaient aussitôt, juste devant l’étal.' },
      { id: 'grillades', nom: 'Les grillades', zone: [82.2, 48.5, 15.6, 24.3],
        texte: 'Des brochettes sur la braise, servies dans une galette chaude. On les sent depuis la Grande Place.' },
      { id: 'tapis', nom: 'Les tapis', zone: [19.3, 80.6, 15.6, 17.2], nomEnHaut: true,
        texte: 'Losanges, franges et laine épaisse. Le chat roux dort sur le plus beau, et personne n’ose le déplacer.' },
      { id: 'poteries', nom: 'Le potier', zone: [0.9, 84.4, 15.4, 12.8], nomEnHaut: true,
        texte: 'Amphores, cruches et bols de terre cuite, posés à même le sol sur une grande toile.' },
      { id: 'conteur', nom: 'Le conteur', zone: [40.2, 78.6, 8.5, 17.7], nomEnHaut: true,
        texte: 'Un luth, une caisse pour s’asseoir et toujours quelques enfants autour de lui.' },
      { id: 'melons', nom: 'La charrette de pastèques', zone: [61.4, 83.9, 13.4, 12.4], nomEnHaut: true,
        texte: 'Arrivée pleine ce matin. Le marchand en ouvre une de temps en temps, pour convaincre les passants.' },
      { id: 'ronde', nom: 'La ronde du marché', zone: [60, 32, 10.6, 16.9],
        texte: 'Quatre soldats remontent l’allée, bannière en tête. Les marchands les connaissent par leur prénom et leur gardent les fruits trop mûrs.' },
      { id: 'charbon', nom: 'Le charbon de bois', zone: [78.2, 80.8, 19.3, 16.3], nomEnHaut: true,
        texte: 'Les charbonniers des meules descendent encore vendre leurs sacs, à dos d’âne, comme au temps du hameau.' }
    ]
  },
  'maison-elodie': {
    nom: 'La maison d’Elodie', image: 'plateforme/img/interieurs/maison-elodie-rdc.png', largeur: 1920, hauteur: 1080,
    ambiance: 'Le rez-de-chaussée, au petit matin', persos: ['Elodie', 'Christine (la mère d’Elodie)', 'Gaetan (le père d’Elodie)'],
    texte: 'Une grande salle autour du feu, l’atelier où Elodie range ses haches, et la chambre de ses parents.',
    batiments: [
      { id: 'table', nom: 'La grande table', zone: [50, 42.8, 18.1, 24.4],
        texte: 'Le repas du matin est servi : pain, pommes et fleurs du jardin.' },
      { id: 'cheminee', nom: 'La cheminée', zone: [55.9, 5, 12.8, 21.1],
        texte: 'Le feu ne s’éteint presque jamais. La marmite y mijote, le chien y dort.' },
      { id: 'fauteuil', nom: 'Le fauteuil de Gaetan', zone: [49.7, 21.7, 6.6, 12.8], persos: ['Gaetan (le père d’Elodie)'],
        texte: 'Tout près du feu, sa canne posée contre l’accoudoir.' },
      { id: 'convalescent', nom: 'Le petit convalescent', zone: [66.9, 24.4, 5.6, 8.3], persos: ['Christine (la mère d’Elodie)'],
        texte: 'Un levraut pansé, installé au chaud. Christine, la mère d’Elodie, recueille au ranch les bêtes blessées ; les plus fragiles passent d’abord par la maison.' },
      { id: 'cuisine', nom: 'La cuisine', zone: [74.4, 5, 12, 44.4],
        texte: 'Un vaisselier, un bassin de pierre et des herbes qui sèchent près de la fenêtre.' },
      { id: 'atelier', nom: 'L’atelier', zone: [14.1, 46.1, 20.9, 42.2], persos: ['Elodie'],
        texte: 'Haches, scie, établi et meule : c’est d’ici qu’Elodie part couper le bois du village. Les paniers sont pleins de sa dernière cueillette.' },
      { id: 'chambre-parents', nom: 'La chambre des parents', zone: [14.1, 5.6, 20.9, 37.8],
        texte: 'Au rez-de-chaussée, pour éviter l’escalier à Gaetan, le père d’Elodie.' },
      { id: 'etage', nom: 'Monter chez Elodie ↑', zone: [37.2, 3.9, 10.9, 21.1], interieur: 'chambre-elodie' },
      { id: 'sortir', nom: 'Sortir ↓', zone: [67.5, 76.1, 6.2, 8.9], remonte: true }
    ]
  },
  'chambre-elodie': {
    nom: 'La chambre d’Elodie', image: 'plateforme/img/interieurs/maison-elodie-etage.png', largeur: 1920, hauteur: 1080,
    ambiance: 'À l’étage, sous le toit de chaume', persos: ['Elodie'],
    texte: 'Une petite chambre sous les combles, avec son balcon fleuri au-dessus de la porte.',
    batiments: [
      { id: 'lit', nom: 'Le lit d’Elodie', zone: [33.8, 22.2, 7.5, 27.2],
        texte: 'Une courtepointe verte cousue de petites feuilles. Le chat a déjà choisi sa place.' },
      { id: 'ecritoire', nom: 'La table d’écriture', zone: [54.7, 17.2, 10.6, 23.3],
        texte: 'Un cahier ouvert, une plume, une feuille séchée entre deux pages.' },
      { id: 'souvenirs', nom: 'Le petit cadre', zone: [40.3, 17.8, 3.9, 5.3], persos: ['Elodie', 'Lisa'],
        texte: 'Elodie et Lisa, amies depuis l’enfance.' },
      { id: 'balcon', nom: 'Le balcon fleuri', zone: [40, 77.8, 20, 14.4],
        texte: 'Il donne sur le potager et le chemin du village.' },
      { id: 'descendre', nom: 'Descendre ↓', zone: [60.3, 56.7, 6.6, 14.4], nomEnHaut: true, remonte: true }
    ]
  },
  'place-roc': {
    nom: 'La place de Roc-aux-Cerfs', dehors: true, image: 'plateforme/img/lieux/place-roc.png?v=2', animee: 'plateforme/img/lieux/place-roc-animee.webp?v=2', largeur: 1920, hauteur: 1080,
    ambiance: 'Fin d’après-midi, jour de marché',
    texte: 'Tout le village passe par ici : pour l’eau, pour le fromage, ou juste pour les nouvelles.',
    batiments: [
      { id: 'auberge', nom: 'L’auberge', zone: [2.1, 2.4, 32.5, 38.3], interieur: 'auberge-roc',
        texte: 'Deux tables dehors tant que le soleil tient, et le feu qui attend dedans.' },
      { id: 'facteur', nom: 'L’atelier du facteur d’arcs', zone: [69.9, 3.9, 28.1, 36.9], interieur: 'facteur-arcs',
        texte: 'Les baguettes de bois sèchent contre le mur.' },
      { id: 'cascade', nom: 'La chute d’eau', zone: [55.4, 18.1, 7.3, 24.8],
        texte: 'La cascade saute ici le mur de la terrasse. Les jours de grand vent, elle arrose les passants.' },
      { id: 'escalier', nom: 'L’escalier vers le haut du village ↑', zone: [41.2, 18.5, 9, 22.6], remonte: true },
      { id: 'bassin', nom: 'Le bassin', zone: [36.7, 44.6, 14.2, 18.1],
        texte: 'L’eau descend tout droit de la cascade et sort des deux becs de bois, sous les bois de cerf. Elle est si froide qu’on parie à qui y laissera la main le plus longtemps.' },
      { id: 'sorbier', nom: 'Le sorbier', zone: [28.6, 41.1, 7.1, 15.7],
        texte: 'Il rougit d’un coup, en une semaine. Au village, c’est lui qui annonce l’automne.' },
      { id: 'panneau', nom: 'Le panneau du village', zone: [32.5, 34.4, 7.1, 11.3],
        texte: 'Départs de chasse, chèvre égarée, tours de garde : tout s’affiche ici.' },
      { id: 'terrasse', nom: 'Les tables de l’auberge', zone: [5.8, 45.2, 17.9, 8.7], nomEnHaut: true,
        texte: 'On y commande du pain, du fromage et une cruche, dans cet ordre.' },
      { id: 'fromages', nom: 'L’étal de fromages', zone: [2.9, 53, 14.2, 24.3],
        texte: 'Des meules sorties de la cave et des saucissons pendus à la barre. Le marchand fait goûter, et il est généreux.' },
      { id: 'miel', nom: 'Le miel et les fruits', zone: [20.2, 63.7, 14.2, 24.3],
        texte: 'Trois miels, du plus clair au plus sombre, et les dernières pommes de la saison.' },
      { id: 'chataignes', nom: 'Les châtaignes', zone: [37.7, 75.6, 8.3, 13.7],
        texte: 'On les entend éclater de loin. Les enfants arrivent toujours les premiers.' },
      { id: 'lisa', nom: 'Lisa et son chien', zone: [50.9, 65.6, 6.4, 8.3], persos: ['Lisa'],
        texte: 'De retour de la montagne, l’arc encore dans le dos.' },
      { id: 'enfants', nom: 'Les petits chasseurs', zone: [50.4, 83, 9.8, 13.3],
        texte: 'Deux chasseurs, un cerf. On change de cerf à chaque partie, mais il y a toujours des disputes.' },
      { id: 'pont', nom: 'Le pont', zone: [63, 63.3, 13.1, 13.3],
        texte: 'En plein élan, le torrent n’attend personne : on le traverse ici ou l’on se mouille.' },
      { id: 'essai', nom: 'L’essai d’un arc', zone: [79, 52.6, 19, 11.5],
        texte: 'Le facteur d’arcs regarde la flèche partir et ne regarde pas la cible. Le bruit de la corde lui suffit.' },
      { id: 'anciens', nom: 'Le banc des anciens', zone: [85.4, 37, 8.1, 8.9], nomEnHaut: true,
        texte: 'Au dernier soleil de la journée. Ils ont un avis sur tous ceux qui passent.' },
      { id: 'mulet', nom: 'Le mulet', zone: [79.4, 75.9, 11.9, 11.3],
        texte: 'Il monte le bois de terrasse en terrasse. Il connaît le chemin, et il choisit son heure.' }
    ]
  },
  'bergerie-roc': {
    nom: 'La bergerie', dehors: true, image: 'plateforme/img/lieux/bergerie-roc.png?v=2', animee: 'plateforme/img/lieux/bergerie-roc-animee.webp?v=2', largeur: 1920, hauteur: 1080,
    ambiance: 'Aux dernières maisons, face aux sommets',
    texte: 'Une grange basse, un grand enclos et des cloches dans tous les sens.',
    batiments: [
      { id: 'cimes', nom: 'Les cimes', zone: [41.7, 2.6, 56.2, 25.2],
        texte: 'La première neige est tombée là-haut. C’est elle qui fait redescendre les bêtes.' },
      { id: 'grange', nom: 'La grange', zone: [0.9, 18, 37.7, 36.5],
        texte: 'La pierre en bas pour les bêtes, le bois en haut pour le foin. L’hiver, le troupeau chauffe toute la maison.' },
      { id: 'troupeau', nom: 'Le troupeau', zone: [57.9, 41.9, 36.5, 30.7],
        texte: 'Des moutons, des agneaux de l’année et quelques chèvres qui se croient chez elles.' },
      { id: 'foin', nom: 'La charrette de foin', zone: [45.2, 40, 11.5, 14.3],
        texte: 'La dernière récolte de l’été. Il en faudra jusqu’au printemps.' },
      { id: 'cloches', nom: 'Les cloches', zone: [4, 53.1, 9.2, 8.1],
        texte: 'Chaque cloche a son collier et sa note. Le berger reconnaît ses bêtes les yeux fermés.' },
      { id: 'tonte', nom: 'La tonte', zone: [3.3, 67.6, 11.5, 9.1],
        texte: 'Le mouton boude, le tondeur aussi. La laine sera filée pendant les veillées.' },
      { id: 'traite', nom: 'La traite', zone: [25.9, 63, 11.2, 10.2],
        texte: 'La chèvre blanche ne donne son lait qu’à elle. Les bidons partent ensuite à la cave à fromages.' },
      { id: 'berger', nom: 'Le berger', zone: [52.9, 66.3, 3.5, 9.8],
        texte: 'Il a passé l’été là-haut avec ses bêtes et trouve le village très bruyant.' },
      { id: 'patou', nom: 'Le grand chien blanc', zone: [70.7, 77.4, 8.1, 7.2],
        texte: 'Il dort avec le troupeau et le garde la nuit. L’agneau, lui, l’a adopté.' },
      { id: 'abreuvoir', nom: 'L’abreuvoir', zone: [81.9, 74.3, 13.2, 9.6],
        texte: 'Un tronc creusé, rempli par le ruisseau.' },
      { id: 'aigle', nom: 'L’aigle', zone: [55.5, 9.3, 5.6, 3.5],
        texte: 'Il tourne au-dessus des agneaux. Le chien l’a vu, lui aussi.' },
      { id: 'lisa', nom: 'Lisa', zone: [43.9, 80, 6.2, 9.1], nomEnHaut: true, persos: ['Lisa'],
        texte: 'Elle passe demander si l’on a vu des traces autour de l’enclos.' },
      { id: 'sentier', nom: 'Retour au village ↓', zone: [43.8, 91.5, 14.6, 8.5], nomEnHaut: true, remonte: true }
    ]
  },
  'belvedere-roc': {
    nom: 'Le belvédère', dehors: true, image: 'plateforme/img/lieux/belvedere-roc.png?v=2', animee: 'plateforme/img/lieux/belvedere-roc-animee.webp?v=2', largeur: 1920, hauteur: 1080,
    ambiance: 'Au soleil couchant, face au sud',
    texte: 'D’ici, on voit les cols, la forêt et l’Empire. C’est la plus belle vue du village, et la mieux gardée.',
    batiments: [
      { id: 'empire', nom: 'Les montagnes de l’Empire', zone: [43.8, 17.8, 22.9, 10], nomEnHaut: true, vers: 'ardance',
        texte: 'Une ligne ocre tout au bout du ciel. Ardance commence là-bas.' },
      { id: 'col', nom: 'Le Col du Levant →', zone: [46.7, 30.4, 14, 9.3], vers: 'erigne/erigne-monts-du-levant/col-levant',
        texte: 'Des pierres levées pour les morts de la Montagne.' },
      { id: 'vervaille', nom: 'La forêt de Vervaille →', zone: [82.3, 31.9, 16.9, 16.7], nomEnHaut: true, vers: 'erigne/erigne-foret-de-vervaille',
        texte: 'Elle s’étend vers l’ouest à perte de vue.' },
      { id: 'vallee', nom: 'La mer de brume', zone: [19.8, 46.3, 16, 14.8],
        texte: 'Certains soirs, la vallée disparaît et le village flotte tout seul au-dessus.' },
      { id: 'tour', nom: 'La tour de guet', zone: [5.8, 35.2, 12.9, 19.6],
        texte: 'Bâtie pour surveiller les cols. La guerre est finie depuis longtemps, mais la lampe est toujours allumée.' },
      { id: 'banniere', nom: 'La vieille bannière', zone: [10.6, 55.6, 3.3, 11.5],
        texte: 'Un sommet blanc sous une étoile, le bas brûlé. Personne n’a jamais voulu la remplacer.' },
      { id: 'cloche', nom: 'La cloche et la corne', zone: [27.1, 63.5, 6.7, 15.2],
        texte: 'La corne pour appeler les chasseurs, la cloche pour tout le village. Les enfants n’ont pas le droit d’y toucher.' },
      { id: 'table', nom: 'La table d’orientation', zone: [46.1, 73, 5.6, 6.9],
        texte: 'Une dalle ronde gravée de tous les chemins. Le rouge indique les cols.' },
      { id: 'guetteur', nom: 'Le guetteur', zone: [39, 53.7, 4.5, 9.3], nomEnHaut: true,
        texte: 'Il a posé son arc contre la barrière, à portée de main. Une vieille habitude.' },
      { id: 'lisa', nom: 'Lisa', zone: [52.2, 55.9, 6, 8.3], nomEnHaut: true, persos: ['Lisa'],
        texte: 'Elle vient souvent ici le soir, avec son chien, regarder la lumière descendre sur les cols.' },
      { id: 'feu', nom: 'Le feu d’alerte', zone: [70, 69.1, 11.1, 10.7],
        texte: 'Du bois sec, toujours prêt. S’il s’allume un jour, on le verra de l’autre côté des montagnes.' },
      { id: 'banc', nom: 'Le banc', zone: [82.8, 69.3, 8.5, 8.7],
        texte: 'Le vieux raconte la guerre, le jeune l’a déjà entendue. Il écoute quand même.' },
      { id: 'bouquetin', nom: 'Le bouquetin', zone: [87.8, 46.9, 10.2, 18.5],
        texte: 'Il vient chaque soir sur le même rocher. Aucun chasseur du village n’a jamais levé son arc sur lui.' },
      { id: 'aigle', nom: 'Les aigles', zone: [35.3, 13.7, 5.6, 3.5],
        texte: 'Le couple niche dans la falaise, derrière la cascade.' },
      { id: 'retour', nom: 'Retour au village ↓', zone: [42.7, 91.5, 15.6, 8.5], nomEnHaut: true, remonte: true }
    ]
  },
  'maison-lisa': {
    nom: 'La maison de Lisa', image: 'plateforme/img/interieurs/maison-lisa-rdc.png?v=3', animee: 'plateforme/img/interieurs/maison-lisa-rdc-animee.webp?v=3', largeur: 1920, hauteur: 1080,
    ambiance: 'Le rez-de-chaussée, à la tombée du jour', persos: ['Lisa', 'Clem'],
    texte: 'Une grande pièce de bois et de pierre, où tout est prêt pour repartir en montagne.',
    batiments: [
      { id: 'lisa', nom: 'Lisa', zone: [58.1, 35.6, 6.2, 13.6], persos: ['Lisa'],
        texte: 'Tout juste rentrée. L’arc n’est pas encore au clou.' },
      { id: 'cheminee', nom: 'La cheminée', zone: [19.8, 4.7, 14.1, 22.2],
        texte: 'Une marmite sur le feu et une hotte de bois noircie par les hivers.' },
      { id: 'chien', nom: 'Le chien', zone: [30.2, 37.2, 6.2, 7.5],
        texte: 'Sa place est sur la peau, devant le feu. Il ne la prête pas.' },
      { id: 'cuisine', nom: 'Le garde-manger', zone: [34.1, 6.1, 7.2, 19.4],
        texte: 'Des jambons fumés pendus au sec, à la bonne hauteur : trop haut pour le chien.' },
      { id: 'arc', nom: 'L’arc et le carquois', zone: [50.3, 6.7, 7.8, 15.6],
        texte: 'Accrochés près de la fenêtre, pour les attraper en passant.' },
      { id: 'capes', nom: 'Les capes', zone: [59.1, 6.7, 10, 19.4], persos: ['Lisa', 'Clem'],
        texte: 'Deux capes, deux paires de bottes. La verte est à Lisa.' },
      { id: 'cousin', nom: 'Le lit de Clem', zone: [70, 4.7, 11.2, 20], persos: ['Clem'],
        texte: 'Un lit clos avec son rideau bleu, bien au chaud dans la grande salle. Clem approche de la trentaine et a laissé la chambre du haut à sa cousine.' },
      { id: 'table', nom: 'La table', zone: [40.2, 50.6, 13.4, 13.1],
        texte: 'Du pain, du fromage de la cave et deux chaises qui se font face.' },
      { id: 'fleches', nom: 'L’établi à flèches', zone: [61.4, 66.7, 15, 12.5], persos: ['Lisa'],
        texte: 'Des plumes, un couteau, une bougie. Lisa y prépare ses flèches elle-même.' },
      { id: 'escalier', nom: 'Monter chez Lisa ↑', zone: [70.9, 39.2, 10.2, 18.3], interieur: 'chambre-lisa' },
      { id: 'porche', nom: 'Sortir ↓', zone: [43.8, 77.8, 6.6, 11.7], remonte: true }
    ]
  },
  'chambre-lisa': {
    nom: 'La chambre de Lisa', image: 'plateforme/img/interieurs/maison-lisa-etage.png', animee: 'plateforme/img/interieurs/maison-lisa-etage-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'À l’étage, sous les lauzes', persos: ['Lisa'],
    texte: 'Une chambre sous le toit, avec la cascade pour voisine.',
    batiments: [
      { id: 'fenetre', nom: 'La fenêtre sur la cascade', zone: [45, 11.1, 10, 15],
        texte: 'On l’entend toute la nuit. Lisa dit qu’elle dort mal partout ailleurs.' },
      { id: 'plumes', nom: 'La guirlande de plumes', zone: [44.7, 26.4, 10.6, 4.7],
        texte: 'Une plume ramassée à chaque longue marche.' },
      { id: 'portrait', nom: 'Le petit cadre', zone: [40.3, 20.6, 4.4, 6.7], nomEnHaut: true, persos: ['Lisa', 'Elodie'],
        texte: 'Lisa et Elodie, amies depuis l’enfance.' },
      { id: 'carte', nom: 'La carte', zone: [56.6, 17.8, 7.2, 10.6],
        texte: 'La forêt, le fleuve, les cols. Les chemins sont tracés à la main.' },
      { id: 'lit', nom: 'Le lit', zone: [33.6, 28.9, 7.2, 25],
        texte: 'Une couverture épaisse, cousue de carrés verts.' },
      { id: 'coffre', nom: 'Le coffre', zone: [33.8, 55, 6.2, 7.5],
        texte: 'Ses affaires d’hiver, et les bottes juste à côté.' },
      { id: 'arcs', nom: 'Les arcs de Lisa', zone: [46.1, 63.1, 9.7, 16.1], persos: ['Lisa'],
        texte: 'Un arc par taille. Le plus petit date de ses premières leçons.' },
      { id: 'descendre', nom: 'Descendre ↓', zone: [60.6, 58.3, 7.5, 16.1], nomEnHaut: true, remonte: true }
    ]
  },
  'auberge-roc': {
    nom: 'L’auberge de Roc-aux-Cerfs', image: 'plateforme/img/interieurs/auberge-roc.png', animee: 'plateforme/img/interieurs/auberge-roc-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Le soir, quand les chasseurs rentrent',
    texte: 'Un grand feu, de longues tables et une odeur de fromage fondu jusque dans la rue.',
    batiments: [
      { id: 'cheminee', nom: 'La grande cheminée', zone: [13, 6.9, 18.4, 23.3],
        texte: 'On y rentre presque debout. Les soirs de neige, tout le monde se dispute les places d’à côté.' },
      { id: 'chien', nom: 'Le chien de la maison', zone: [20.9, 34.7, 7.3, 5],
        texte: 'Il ne bouge que pour deux choses : la serveuse et la croûte du fromage.' },
      { id: 'banniere', nom: 'La vieille bannière', zone: [43.4, 6.7, 6.9, 15],
        texte: 'Elle a vu la guerre. On ne la recoud pas, on la montre.' },
      { id: 'bouclier', nom: 'Le bouclier', zone: [51.9, 9.4, 5.3, 9.4],
        texte: 'Fendu d’un coup de lame. Chaque client raconte une histoire différente à son sujet.' },
      { id: 'comptoir', nom: 'Le comptoir', zone: [60.6, 10.8, 27, 33.3],
        texte: 'Trois grands fûts, des bocaux et un aubergiste qui se souvient de toutes les ardoises.' },
      { id: 'serveuse', nom: 'La serveuse', zone: [44.5, 44.2, 3.8, 10.6],
        texte: 'Elle traverse la salle les bras chargés, sans jamais rien renverser.' },
      { id: 'fondue', nom: 'La tablée', zone: [21.4, 46.1, 16.6, 20.3], nomEnHaut: true,
        texte: 'Un seul caquelon pour cinq. Celui qui perd son pain paie la prochaine tournée.' },
      { id: 'chasseurs', nom: 'Les chasseurs', zone: [55.3, 53.9, 12.5, 20.8],
        texte: 'Ils parlent bas : personne ne veut révéler son meilleur coin.' },
      { id: 'vielle', nom: 'Le joueur de vielle', zone: [79.2, 61.1, 4.8, 12.2],
        texte: 'Il connaît trois airs. L’enfant les réclame tous les trois, dans l’ordre.' },
      { id: 'chambres', nom: 'Les chambres', zone: [79.1, 41.4, 10.2, 18.3],
        texte: 'À l’étage, quatre lits et des couvertures épaisses pour les voyageurs surpris par la nuit.' },
      { id: 'sortie', nom: 'Sortir ↓', zone: [46.6, 80, 6.9, 10.6], remonte: true }
    ]
  },
  'maison-chasseurs': {
    nom: 'La maison des chasseurs', image: 'plateforme/img/interieurs/maison-chasseurs.png', animee: 'plateforme/img/interieurs/maison-chasseurs-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Avant la battue',
    texte: 'C’est ici que l’on décide où l’on chasse, et surtout où l’on ne chasse pas.',
    batiments: [
      { id: 'carte', nom: 'La table aux cartes', zone: [40.2, 40.3, 18.4, 22.8],
        texte: 'La forêt d’un côté, les cimes de l’autre, et un fil rouge pour la route de demain.' },
      { id: 'banniere', nom: 'La bannière de la Montagne', zone: [46.6, 6.1, 7.2, 17.8],
        texte: 'Le même sommet blanc qu’à la tour de guet, à la place d’honneur.' },
      { id: 'bois', nom: 'Les grands bois', zone: [26.6, 8.3, 8.4, 13.9],
        texte: 'Des bois de cerf tombés d’eux-mêmes au printemps, ramassés en forêt.' },
      { id: 'peaux', nom: 'Les peaux', zone: [56.9, 8.9, 6.6, 14.4],
        texte: 'Rien ne se perd : la viande, la peau, la corne.' },
      { id: 'ratelier', nom: 'Le râtelier d’arcs', zone: [14.2, 11.9, 11.6, 17.8],
        texte: 'Chacun a son arc et son crochet. Un crochet vide, et l’on sait qui est dehors.' },
      { id: 'registre', nom: 'Le registre', zone: [71.1, 21.9, 9.7, 13.9],
        texte: 'Chaque bête y est notée. Quand un vallon a trop donné, on le laisse tranquille une saison.' },
      { id: 'chiens', nom: 'Les chiens', zone: [13.9, 42.2, 17.2, 15.3],
        texte: 'Deux sont prêts à partir. Le troisième a déjà fait sa journée.' },
      { id: 'repos', nom: 'La pause', zone: [69.1, 45, 13.1, 18.1],
        texte: 'Une partie de dés, un bout de pain. On joue la corvée de bois.' },
      { id: 'atelier', nom: 'Le coin des flèches', zone: [13.3, 67.5, 21.6, 12.8], nomEnHaut: true,
        texte: 'Un établi, une meule et des pointes à refaire.' },
      { id: 'cible', nom: 'La cible', zone: [37.7, 69.7, 5.8, 10.6], nomEnHaut: true,
        texte: 'Officiellement, on ne tire pas à l’intérieur.' },
      { id: 'sortie', nom: 'Sortir ↓', zone: [46.6, 80, 6.9, 10.6], remonte: true }
    ]
  },
  'facteur-arcs': {
    nom: 'L’atelier du facteur d’arcs', image: 'plateforme/img/interieurs/facteur-arcs.png', animee: 'plateforme/img/interieurs/facteur-arcs-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Des copeaux partout, et l’odeur du bois frais',
    texte: 'Un bon arc prend des mois. Le facteur d’arcs n’aime pas qu’on lui demande quand ce sera prêt.',
    batiments: [
      { id: 'courbe', nom: 'L’arc en forme', zone: [29.2, 33.1, 15.3, 18.9],
        texte: 'Le bois est ployé sur le banc, un peu plus chaque jour. Trop vite, il casse.' },
      { id: 'bois', nom: 'Le bois qui sèche', zone: [12.2, 8.3, 13.1, 15],
        texte: 'Des baguettes choisies une par une. Certaines attendent depuis des années.' },
      { id: 'arcs', nom: 'Les arcs finis', zone: [35.9, 7.2, 13.1, 16.7],
        texte: 'Celui aux petites feuilles n’est pas à vendre.' },
      { id: 'cordes', nom: 'Les cordes', zone: [50, 7.8, 6.6, 11.7],
        texte: 'Du lin tressé et ciré. On les change avant l’hiver.' },
      { id: 'colle', nom: 'Le pot de colle', zone: [57.3, 11.7, 6.6, 19.7],
        texte: 'Il chauffe toute la journée. On s’habitue à l’odeur, paraît-il.' },
      { id: 'etabli', nom: 'L’établi', zone: [12.5, 37.5, 11.2, 10.6],
        texte: 'Râpes, couteaux et copeaux.' },
      { id: 'plumes', nom: 'Les plumes', zone: [49.8, 36.9, 14.7, 18.9],
        texte: 'Trois plumes par flèche, toutes de la même aile, sinon elle tourne.' },
      { id: 'petit-arc', nom: 'Le petit arc', zone: [58.3, 70, 3.8, 9.7], nomEnHaut: true,
        texte: 'Le premier arc d’un enfant du village. Il est toujours offert.' },
      { id: 'chat', nom: 'Le chat', zone: [50, 75.8, 3.3, 3.6], nomEnHaut: true,
        texte: 'Il dort dans les copeaux et n’a jamais attrapé une souris.' },
      { id: 'tir', nom: 'Le pas de tir', zone: [68.8, 36.1, 30, 44.4],
        texte: 'Dehors, deux cibles et un client difficile.' },
      { id: 'sortie', nom: 'Sortir ↓', zone: [34.1, 80, 6.9, 10.6], remonte: true }
    ]
  },
  'cave-fromages': {
    nom: 'La cave à fromages', image: 'plateforme/img/interieurs/cave-fromages.png', animee: 'plateforme/img/interieurs/cave-fromages-animee.webp', largeur: 1920, hauteur: 1080,
    ambiance: 'Dans la roche, toujours fraîche',
    texte: 'Le lait de la bergerie entre par la porte. Il en ressort des mois plus tard, en meules.',
    batiments: [
      { id: 'affinage', nom: 'Les meules', zone: [45.3, 5.8, 42.5, 52.8],
        texte: 'On les retourne et on les frotte une par une. Les trous sur les étagères sont ceux du marché.' },
      { id: 'chaudron', nom: 'Le grand chaudron', zone: [17.2, 24.2, 16.1, 23.9],
        texte: 'Le lait y chauffe doucement. Il faut remuer sans s’arrêter, et surtout sans rêver.' },
      { id: 'presse', nom: 'La presse', zone: [34.8, 35.3, 7.2, 17.8],
        texte: 'Une grosse vis de bois, un tour de plus toutes les heures.' },
      { id: 'sel', nom: 'La table au sel', zone: [52.7, 59.4, 17.2, 17.5],
        texte: 'Du sel à la main sur chaque meule. Il vient de Salvène, et il coûte cher.' },
      { id: 'lait', nom: 'Les bidons de lait', zone: [13.3, 56.1, 7.8, 12.5],
        texte: 'La traite du soir, venue de la bergerie.' },
      { id: 'chat', nom: 'Le chat', zone: [45.3, 75.8, 3.3, 3.6], nomEnHaut: true,
        texte: 'Le seul employé qui refuse d’être payé en fromage. Il se sert.' },
      { id: 'brouette', nom: 'La brouette', zone: [73.1, 68.1, 11.7, 10.3],
        texte: 'Prête à partir pour l’étal de la place.' },
      { id: 'sortie', nom: 'Sortir ↓', zone: [28.7, 78.9, 6.9, 10.6], remonte: true }
    ]
  }
};

// Scènes animées : lieu = clé du bâtiment (comme pour les livres). La planche range toutes les images côte à côte, à 30 images par seconde.
// Une scène longue ne tient pas sur une planche : on donne alors « video » (fichier MP4) à la place de « planche » et « colonnes », et « son: true » si elle a une bande sonore.
const FILMS = {
  'elise-lena': {
    titre: 'Elise face à Léna', sousTitre: 'Une nuit, dans un atelier de Sylvemont', lieu: 'sylvemont',
    video: 'plateforme/films/elise-lena.mp4', affiche: 'plateforme/films/elise-lena-affiche.png', son: true,
    largeur: 1600, hauteur: 900, images: 1983,
    description: 'Dans un atelier, la nuit, Léna peint une porte d’ombre pour faire fuir ses amis. Elise surgit et l’attaque ; un mur d’ombre arrête ses fils d’or. Elodie, Lisa et Tobie passent, puis Elise lance une boule de lumière qui crève le mur et détruit la porte, juste après que Robin y a poussé Léna. Elise le reconnaît et lui demande de rentrer avec elle. Un éclair, et il a disparu.'
  },
  'theo-plage': {
    titre: 'Théo face à la mer', sousTitre: 'Un soir, sur la plage, le courant pour seule compagnie', lieu: 'anse-mouettes',
    video: 'plateforme/films/theo-plage.mp4', affiche: 'plateforme/films/theo-plage-affiche.png', son: true,
    largeur: 960, hauteur: 540, images: 2220,
    description: 'Au coucher du soleil, Théo est seul au bord de la mer. Il tire l’eau des vagues et la fait danser autour de lui : des rubans, des poissons, une baleine. Une goutte glisse sur sa joue comme une larme. De loin, sur la dune, Elodie le regarde.'
  },
  'elodie-bois': {
    titre: 'Elodie fend la bûche', sousTitre: 'Une clairière, une hache et une bûche têtue', lieu: 'combe/maison-elodie',
    planche: 'plateforme/films/elodie-bois.webp?v=2', affiche: 'plateforme/films/elodie-bois-affiche.png',
    largeur: 288, hauteur: 162, sol: true, sous: 89, colonnes: 16, images: 406,
    description: 'Elodie frappe trois fois une grosse bûche ; au troisième coup, une énergie verte gagne sa hache et la bûche se fend net.'
  },
  'duel-crepuscule': {
    titre: 'Le duel au crépuscule', sousTitre: 'Tobie contre Elodie, au coucher du soleil', lieu: 'clairiere-couchant',
    planche: 'plateforme/films/duel-crepuscule.webp', affiche: 'plateforme/films/duel-crepuscule-affiche.png',
    largeur: 320, hauteur: 180, colonnes: 16, images: 612,
    description: 'Tobie et Elodie échangent quatre coups ; au cinquième, Elodie désarme Tobie et le projette au sol. Il se relève et prépare une boule de feu, quand une voix crie « Arrêtez ça ! ».'
  },
  'attaque-loup': {
    titre: 'L’attaque du loup', sousTitre: 'Elodie, Lisa et un grand loup brun', lieu: 'combe/foret',
    planche: 'plateforme/films/attaque-loup.webp?v=3', affiche: 'plateforme/films/attaque-loup-affiche.png?v=2',
    largeur: 320, hauteur: 180, sol: true, sous: 99, colonnes: 16, images: 429,
    description: 'Un grand loup brun jaillit des buissons et frappe Elodie, qui bloque avec sa hache et vole en arrière. Trois flèches l’arrêtent ; Lisa accourt en criant « Elooo !!! ». Elodie répond « Je vais bien », se relève, et toutes deux font face au loup.'
  },
  // Les deux suites de « L'attaque du loup », jouées seulement dans l'aventure d'Elodie (pas de « lieu » : elles n'apparaissent pas sur la carte).
  'loup-combat': {
    titre: 'Le combat', sousTitre: 'Elodie et Lisa contre le loup',
    planche: 'plateforme/films/loup-combat.webp?v=3', affiche: 'plateforme/films/loup-combat-affiche.png?v=2',
    largeur: 320, hauteur: 180, sol: true, sous: 99, colonnes: 16, images: 291,
    description: 'Le loup esquive la flèche de Lisa et charge Elodie, qui saute en arrière et le repousse d’un coup de hache. Il se jette alors sur Lisa. Elodie bondit et l’arrête en plein saut. Le loup retombe, tente de se relever, puis ne bouge plus.'
  },
  'loup-poids': {
    titre: 'Le poids', sousTitre: 'La magie d’Elodie déborde',
    planche: 'plateforme/films/loup-poids.webp?v=3', affiche: 'plateforme/films/loup-poids-affiche.png?v=2',
    largeur: 320, hauteur: 180, sol: true, sous: 99, colonnes: 16, images: 435,
    description: 'Elodie lâche sa hache et avance les mains vides. Le loup bondit : sa magie de gravité l’arrête en l’air, puis l’écrase au sol jusqu’à ce qu’il perde connaissance. Elodie s’évanouit à son tour, et Lisa accourt. Quand elle rouvre les yeux, le loup dort, un pansement autour du flanc, et Lisa est à genoux près de lui.'
  },
  'sacrifice-lisa': {
    titre: 'Et si… Lisa contre Samson', sousTitre: 'Une histoire qui n’a pas encore eu lieu · 2 min 10', lieu: 'clairiere-grise',
    video: 'plateforme/films/sacrifice-lisa.mp4?v=2', affiche: 'plateforme/films/sacrifice-lisa-affiche.png?v=2',
    largeur: 640, hauteur: 360, images: 3897,
    description: 'Et si… Samson domine Elodie dans une clairière grise. Lisa détourne son épée d’une flèche, confie Elodie à l’ours Mâchefer et reste seule face à lui. Le duel passe de l’arc au corps à corps, puis à la lame de cendre contre la lame de feu, jusqu’à une explosion. Lisa est vaincue, mais Elodie est sauvée ; Samson salue Lisa et renonce à la poursuite.'
  }
};
