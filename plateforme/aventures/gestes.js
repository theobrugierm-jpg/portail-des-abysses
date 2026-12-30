// Gestes du prologue : ce que les personnages et les objets font pendant qu'on lit. Dans le texte : [[geste: nom]], ou [[geste: nom, autre-nom]].
// Deux gestes du même personnage s'enchaînent ; chacun part de là où le précédent s'est arrêté. Un geste reste jusqu'au suivant ou jusqu'au changement de décor.
//   qui     personnage (ou nom d'objet)           img     planche dans img/aventure/gestes/ (outils/aventure/gestes.py et objets.py)
//   de, a   trajet [x, sol], par = étapes          t       durée du trajet en millièmes de seconde, pas = images de marche, cadence = images par seconde
//   suite   images jouées une fois, à ips par s    boucle  images montrées ensuite, lent = vitesse de la boucle (part de ips)
//   apres   'Lisa' = attend d'abord que Lisa soit arrivée (son arc ne se pose pas avant elle)
//   attente temps avant de commencer               vers    1 = tourné vers la droite, -1 = vers la gauche ; sort: true = disparaît à la fin ; efface = s'efface en tant de ms
//   cote, ancre  taille d'une case et point posé au sol, quand ce n'est pas un personnage ; z = plus haut, dessiné par-dessus ; ombre: 0 = sans ombre ; encadre = placé tout en haut de ce qu'on voit
const MARCHE_ = [0, 8, 1, 9, 2, 10, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15];     // 16 images ; 0 à 7 gardent leur place d'avant, 8 à 15 tombent entre deux
const MARCHE_C_ = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16];   // Christine : 0 = debout
// Pixels parcourus par un cycle de pas DESSINÉ (deux pas). Pour ces planches, le jeu choisit l'image d'après la distance parcourue, pas d'après le temps :
// le pied posé reste en place (à deux pixels près), on part et on s'arrête en douceur, et la marche finit sur la pose qui suit. « cadence » n'y sert plus.
RECIT.foulees = { 'elodie-marche': 34, 'elodie-marche-nue': 34, 'elodie-bottes': 34, 'lisa-marche': 34, 'christine-marche': 28, 'christine-marche-levraut': 28, 'elodie-court': 72, 'lisa-arc': 72,
  'lisa-suite': { 8: 34, 6: 72 }, 'elodie-suite': { 8: 34, 6: 72 } };     // planches qui contiennent la marche (8 images) et la course (6);
const SOUVENIR_ = { qui: 'souvenir', cote: [108, 76], ancre: [54, 0], ombre: 0, z: 500, vers: 1, fond: 450, encadre: true };     // petit tableau encadré : ce dont on parle
const OBJET_ = { ombre: 0, vers: 1 };

GESTES({
  // ---------- le matin ----------
  'levraut-tremble': { qui: 'Christine', img: 'christine-levraut', boucle: [0, 1], ips: 8, lent: 1 },
  'elodie-vers-pere': { qui: 'Elodie', img: 'elodie-marche-nue', par: [[84, 126], [208, 126]], a: [210, 158], t: 2900, pas: MARCHE_, cadence: 11 },
  'elodie-tient-manche': { qui: 'Elodie', img: 'elodie-manche', suite: [0, 1], boucle: [1, 2], lent: .25 },
  'pere-affute': { qui: 'Son père', img: 'pere-manche', attente: 3000, boucle: [0, 1, 2, 3, 4, 5], ips: 7, lent: 1 },
  'pere-ecoute': { qui: 'Son père', img: 'pere-manche', boucle: [0, 0, 1, 2, 3, 3, 4, 5], ips: 4, lent: 1 },
  'pere-rend': { qui: 'Son père', img: 'pere-manche', suite: [6, 7, 8, 9, 6, 7, 8, 8, 9, 10, 11, 12, 12, 12], boucle: [13], ips: 5 },
  'elodie-reprend': { qui: 'Elodie', img: 'elodie-manche', suite: [3, 3], attente: 2200, ips: 4, tenir: 100 },
  'elodie-epaule': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'christine-approche': { qui: 'Christine', img: 'christine-marche-levraut', par: [[286, 126]], a: [178, 127], t: 2500, pas: MARCHE_C_, cadence: 11 },
  'elodie-approche': { qui: 'Elodie', img: 'elodie-marche-nue', par: [[84, 126]], a: [141, 127], t: 1900, pas: MARCHE_, cadence: 11 },
  'elodie-mains': { qui: 'Elodie', img: 'elodie-levraut', suite: [0, 1, 2], boucle: [2, 3], ips: 5, lent: .25 },
  'levraut-calme': { qui: 'Christine', img: 'christine-levraut', suite: [0, 1, 0, 2, 2, 3, 4, 5, 4, 6, 4, 5, 6, 6, 3], boucle: [7], ips: 4 },

  // ---------- la bûche ----------
  'christine-accourt': { qui: 'Christine', img: 'christine-marche', de: [306, 143], a: [198, 143], t: 1900, pas: MARCHE_C_, cadence: 12 },
  'christine-la': { qui: 'Christine', img: 'christine-marche', de: [198, 143], boucle: [0] },
  'elodie-souche': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'christine-paume': { qui: 'Christine', img: 'christine-genou', suite: [0, 1, 2], boucle: [2, 3], ips: 4, lent: .2 },
  'christine-releve': { qui: 'Christine', img: 'christine-genou', suite: [1, 0], boucle: [4], ips: 4 },
  'christine-hesite': { qui: 'Christine', img: 'christine-hesite', suite: [0, 0, 0, 1, 2, 2, 2, 2, 3, 0], boucle: [4], ips: 4 },
  'christine-repart': { qui: 'Christine', img: 'christine-marche', a: [312, 143], t: 2100, pas: MARCHE_C_, cadence: 11, sort: true },
  'elodie-botte': { qui: 'Elodie', img: 'elodie-botte', attente: 1500, suite: [0, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4], boucle: [5, 6], ips: 6, lent: .25 },
  'terre-fissure': { ...OBJET_, qui: 'terre', img: 'terre', de: [134, 134], cote: [48, 20], ancre: [24, 16], attente: 1900, suite: [0, 1, 1, 1, 2, 2, 2, 2], boucle: [3], ips: 6, z: -8 },

  // ---------- le village ----------
  'pile-de-bois': { ...OBJET_, qui: 'pile', img: 'pile', de: [168, 154], cote: [64, 40], ancre: [32, 38] },
  'aubergiste-compte': { qui: 'L’aubergiste', img: 'aubergiste', suite: [0, 1, 2, 0, 1, 2, 0, 1, 6, 6], boucle: [3], ips: 3 },
  'aubergiste-repos': { qui: 'L’aubergiste', img: 'aubergiste', boucle: [6] },
  'aubergiste-montre': { qui: 'L’aubergiste', img: 'aubergiste', suite: [6, 4, 5], boucle: [4, 5], ips: 4 },
  'souvenir-clous': { ...SOUVENIR_, img: 'clous', de: [156, 10], suite: [0, 0, 1, 2, 3, 3, 4, 5], boucle: [6], ips: 3 },
  'scieur-montre': { qui: 'Le scieur', img: 'scieur', suite: [0, 1, 2], boucle: [1, 2], ips: 4 },
  'scieur-tete': { qui: 'Le scieur', img: 'scieur', suite: [3, 0, 3, 0], boucle: [1, 2], ips: 4 },
  'elodie-touche': { qui: 'Elodie', img: 'elodie-touche', a: [97, 161], t: 500, pas: [0], suite: [0], boucle: [1], ips: 4 },
  'elodie-froid': { qui: 'Elodie', img: 'elodie-touche', suite: [1, 1, 1, 1, 2, 2, 2, 2], boucle: [3, 4], ips: 4, lent: .25 },
  'souffle-froid': { ...OBJET_, qui: 'froid', img: 'froid', de: [131, 152], cote: [40, 40], ancre: [20, 38], boucle: [0, 1, 2, 3, 4, 5], ips: 7, lent: 1, z: 20, fond: 800 },
  'marchand-range': { qui: 'Le marchand', img: 'marchand', suite: [0, 0, 1, 2, 3, 0, 0, 1, 2, 3, 0, 0, 1, 2, 3], boucle: [4], ips: 5 },
  'marchand-hausse': { qui: 'Le marchand', img: 'marchand', suite: [5, 5, 5, 4, 5, 5, 5, 4, 4], ips: 5, boucle: [4] },
  'marchand-guette': { qui: 'Le marchand', img: 'marchand', boucle: [4], vers: 1 },
  'lavandiere-essore': { qui: 'La lavandière', img: 'lavandiere', boucle: [0, 1, 2, 3], ips: 6, lent: 1 },
  'lavandiere-dernier': { qui: 'La lavandière', img: 'lavandiere', suite: [0, 1, 2, 3, 0, 1, 2, 3], boucle: [5], ips: 6 },
  'biche-boit': { ...SOUVENIR_, img: 'biche', de: [160, 6], boucle: [0, 1, 2, 3], ips: 5, lent: 1 },
  'biche-regarde': { ...SOUVENIR_, img: 'biche', de: [160, 6], fond: 0, suite: [4, 4, 5, 5, 5], boucle: [6, 6, 6, 7], ips: 3, lent: .7 },
  'souvenir-fin': { ...SOUVENIR_, img: 'clous', sort: true },

  // ---------- le loup ----------
  'oeil-du-loup': { ...SOUVENIR_, img: 'oeil', de: [160, 6], suite: [0, 0, 0, 1, 2, 3, 4, 5, 6, 7], boucle: [8], ips: 4 },

  // ---------- le soir ----------
  'charrette': { ...OBJET_, qui: 'charrette', img: 'charrette', de: [208, 156], cote: [216, 60], ancre: [108, 56] },
  'loup-dort': { ...OBJET_, qui: 'loup', img: 'loup', de: [196, 165], cote: [230, 120], ancre: [118, 110], boucle: [0, 1], ips: 4, lent: .3, tenir: 3200 },
  'loup-reveil': { ...OBJET_, qui: 'loup', img: 'loup', cote: [230, 120], ancre: [118, 110], suite: [2, 2, 2, 2, 3, 3, 3, 3, 4, 4], boucle: [4], ips: 4 },
  'loup-monte': { ...OBJET_, qui: 'loup', img: 'loup', a: [198, 132], cote: [230, 120], ancre: [118, 110], t: 650, saut: 6, pas: [3], suite: [3, 3], boucle: [2], ips: 4, z: 60 },
  'christine-parle-loup': { qui: 'Christine', img: 'christine-genou', de: [66, 166], vers: 1, boucle: [1, 3], ips: 4, lent: .3, tenir: 7400 },
  'christine-regarde-elodie': { qui: 'Christine', img: 'christine-genou', suite: [0], boucle: [4], vers: -1, ips: 4 },
  'elodie-attend': { qui: 'Elodie', img: 'elodie-arret', de: [26, 162], boucle: [1] },
  'lisa-s-assoit': { qui: 'Lisa', img: 'lisa-marche', a: [226, 118], t: 900, pas: MARCHE_, cadence: 11, attente: 900 },
  'lisa-assise': { qui: 'Lisa', img: 'lisa-assise', suite: [0, 0], boucle: [1, 2], ips: 5, lent: .25 },
  'lisa-tete-basse': { qui: 'Lisa', img: 'lisa-assise', boucle: [5] },
  'lisa-raconte': { qui: 'Lisa', img: 'lisa-assise', suite: [3, 3, 4, 4, 3, 3, 4, 3], boucle: [1, 2], ips: 3, lent: .4 },
  'souvenir-traces': { ...SOUVENIR_, img: 'traces', de: [58, 4], suite: [0, 1, 2, 3, 4, 5, 5, 5, 6, 7], boucle: [8], ips: 3 },
  'souvenir-herbe': { ...SOUVENIR_, img: 'herbe-noire', de: [58, 4], boucle: [0, 1, 2, 3, 4, 5], ips: 5, lent: 1 },
  'souvenir-biche': { ...SOUVENIR_, img: 'biche', de: [58, 4], boucle: [6, 6, 6, 7], ips: 3, lent: .7 },
  'souvenir-bottes': { ...SOUVENIR_, img: 'bottes', de: [58, 4], suite: [0, 0, 0, 1, 2, 3, 4], boucle: [5], ips: 3 },

  // ---------- la nuit ----------
  'elodie-descend': { qui: 'Elodie', img: 'elodie-bottes', de: [30, 30], a: [47, 44], t: 1300, pas: MARCHE_, cadence: 6, boucle: [2], tenir: 1100 },
  'elodie-continue': { qui: 'Elodie', img: 'elodie-bottes', par: [[70, 66], [80, 82]], a: [128, 104], t: 3600, pas: MARCHE_, cadence: 6, boucle: [2] },
  'marche-grince': { ...OBJET_, qui: 'grince', img: 'grince', de: [48, 46], cote: [32, 24], ancre: [16, 2], attente: 1300, suite: [0, 1, 0, 1, 0, 1, 0, 1], ips: 9, z: 200, sort: true },
  'filet-allume': { ...OBJET_, qui: 'filet', img: 'filet', de: [203, 64], cote: [48, 20], ancre: [24, 4], boucle: [0, 0, 0, 1], ips: 6 },
  'filet-eteint': { ...OBJET_, qui: 'filet', img: 'filet', cote: [48, 20], ancre: [24, 4], suite: [0, 1, 0, 1, 0, 0, 1, 1, 2, 3], boucle: [4], ips: 5 },

  // ---------- le départ ----------
  'pere-veille': { qui: 'Son père', img: 'pere-debout', de: [198, 112], suite: [0, 0, 0], boucle: [1], ips: 2 },
  'elodie-part': { qui: 'Elodie', img: 'elodie-marche', a: [44, 145], t: 3000, pas: MARCHE_, cadence: 10, boucle: [2], attente: 500 },
  'elodie-attend-lisa': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'lisa-part': { qui: 'Lisa', img: 'lisa-marche', a: [86, 142], t: 3000, pas: MARCHE_, cadence: 10, boucle: [2], attente: 500 },
  'elodie-foret': { qui: 'Elodie', img: 'elodie-marche', de: [-16, 153], a: [142, 153], t: 3600, pas: MARCHE_, cadence: 10 },
  'elodie-debout': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'lisa-foret': { qui: 'Lisa', img: 'lisa-marche', de: [-62, 146], a: [96, 146], t: 3600, pas: MARCHE_, cadence: 10, boucle: [2], vers: 1 },
  'souvenir-hurle': { ...SOUVENIR_, img: 'hurle', de: [250, 6], suite: [0, 0, 0, 1, 2, 3, 3, 2, 3, 3, 2, 1, 4], boucle: [4], ips: 4 },
  'souvenir-ranch': { ...SOUVENIR_, img: 'ranch', de: [250, 6] },
  'elodie-s-arrete': { qui: 'Elodie', img: 'elodie-marche', a: [160, 155], t: 500, pas: MARCHE_, cadence: 10 },
  'elodie-baisse-yeux': { qui: 'Elodie', img: 'elodie-arret', suite: [0, 0, 0], boucle: [1], ips: 4 },
  'elodie-genou': { qui: 'Elodie', img: 'elodie-arret', suite: [2, 3], boucle: [3, 4], ips: 4, lent: .25 },
  'brin-noir': { ...OBJET_, qui: 'brins', img: 'brins', de: [188, 160], cote: [140, 40], ancre: [12, 35], boucle: [0, 1, 2], ips: 6, lent: .5, fond: 600, attente: 500 },
  'dix-brins': { ...OBJET_, qui: 'brins', img: 'brins', de: [188, 160], cote: [140, 40], ancre: [12, 35], boucle: [3, 4, 5], ips: 6, lent: .5, fond: 1200 }
});
