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
  'Christine': { img: 'plateforme/img/persos/mere-elodie.png' },
  'Lisa':     { img: 'plateforme/img/persos/lisa.png' },
  'Ormond':   { img: 'plateforme/img/persos/ormond.png' },
  'Mâchefer': { img: 'plateforme/img/persos/machefer.png' },
  'Tobie':    { img: 'plateforme/img/persos/tobie.png' },
  'Robin':    { img: 'plateforme/img/persos/robin.png' },
  'Crouti':   { img: 'plateforme/img/persos/crouti.png' },
  'Eris':     { img: 'plateforme/img/persos/eris.png' },
  'Gérard':   { img: 'plateforme/img/persos/gerard.png' },
  'L’étranger': { img: 'plateforme/img/persos/etranger.png' }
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
  }
};

// Intérieurs : même principe que SCENES, ouverts depuis un bâtiment (ou une pièce) qui porte « interieur: 'clé' ».
// dehors: true = gros plan sur un endroit en plein air (marché, place…) plutôt qu'une pièce.
// Images et zones en % : outils/village/interieur_elodie.py (zones-interieur.json), marche_fondebraise.py (zones-marche.json), rue_des_forges.py et grande_place.py (zones-<nom>.json).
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
    ambiance: 'Le rez-de-chaussée, au petit matin', persos: ['Elodie', 'Christine (la mère d’Elodie)', 'le père d’Elodie'],
    texte: 'Une grande salle autour du feu, l’atelier où Elodie range ses haches, et la chambre de ses parents.',
    batiments: [
      { id: 'table', nom: 'La grande table', zone: [50, 42.8, 18.1, 24.4],
        texte: 'Le repas du matin est servi : pain, pommes et fleurs du jardin.' },
      { id: 'cheminee', nom: 'La cheminée', zone: [55.9, 5, 12.8, 21.1],
        texte: 'Le feu ne s’éteint presque jamais. La marmite y mijote, le chien y dort.' },
      { id: 'fauteuil', nom: 'Le fauteuil du père', zone: [49.7, 21.7, 6.6, 12.8], persos: ['le père d’Elodie'],
        texte: 'Tout près du feu, sa canne posée contre l’accoudoir.' },
      { id: 'convalescent', nom: 'Le petit convalescent', zone: [66.9, 24.4, 5.6, 8.3], persos: ['Christine (la mère d’Elodie)'],
        texte: 'Un levraut pansé, installé au chaud. Christine, la mère d’Elodie, recueille au ranch les bêtes blessées ; les plus fragiles passent d’abord par la maison.' },
      { id: 'cuisine', nom: 'La cuisine', zone: [74.4, 5, 12, 44.4],
        texte: 'Un vaisselier, un bassin de pierre et des herbes qui sèchent près de la fenêtre.' },
      { id: 'atelier', nom: 'L’atelier', zone: [14.1, 46.1, 20.9, 42.2], persos: ['Elodie'],
        texte: 'Haches, scie, établi et meule : c’est d’ici qu’Elodie part couper le bois du village. Les paniers sont pleins de sa dernière cueillette.' },
      { id: 'chambre-parents', nom: 'La chambre des parents', zone: [14.1, 5.6, 20.9, 37.8],
        texte: 'Au rez-de-chaussée, pour éviter l’escalier au père d’Elodie.' },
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
  }
};

// Scènes animées : lieu = clé du bâtiment (comme pour les livres). La planche range toutes les images côte à côte, à 30 images par seconde.
// Une scène longue ne tient pas sur une planche : on donne alors « video » (fichier MP4) à la place de « planche » et « colonnes ».
const FILMS = {
  'elodie-bois': {
    titre: 'Elodie fend la bûche', sousTitre: 'Une clairière, une hache et une bûche têtue', lieu: 'combe/maison-elodie',
    planche: 'plateforme/films/elodie-bois.webp', affiche: 'plateforme/films/elodie-bois-affiche.png',
    largeur: 288, hauteur: 162, colonnes: 16, images: 406,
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
    planche: 'plateforme/films/attaque-loup.webp', affiche: 'plateforme/films/attaque-loup-affiche.png',
    largeur: 320, hauteur: 180, colonnes: 16, images: 429,
    description: 'Un grand loup brun jaillit des buissons et frappe Elodie, qui bloque avec sa hache et vole en arrière. Trois flèches l’arrêtent ; Lisa accourt en criant « Elooo !!! ». Elodie répond « Je vais bien », se relève, et toutes deux font face au loup.'
  },
  'sacrifice-lisa': {
    titre: 'Et si… Lisa contre Samson', sousTitre: 'Une histoire qui n’a pas eu lieu · 2 min 10', lieu: 'clairiere-grise',
    video: 'plateforme/films/sacrifice-lisa.mp4', affiche: 'plateforme/films/sacrifice-lisa-affiche.png',
    largeur: 640, hauteur: 360, images: 3897,
    description: 'Et si… Samson domine Elodie dans une clairière grise. Lisa détourne son épée d’une flèche, confie Elodie à l’ours Mâchefer et reste seule face à lui. Le duel passe de l’arc au corps à corps, puis à la lame verte contre la lame de feu, jusqu’à une explosion. Lisa est vaincue, mais Elodie est sauvée ; Samson salue Lisa et renonce à la poursuite.'
  }
};
