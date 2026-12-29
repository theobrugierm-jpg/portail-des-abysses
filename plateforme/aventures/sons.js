// Ce qu'on entend dans l'aventure d'Elodie. Forces de 0 à 1. Liste des sons : outils/sons/sons.py.
//   ambiances   décor : { boucle: force }. Un décor absent est silencieux.
//   sols        décor : bruit de pas (sinon, l'herbe)
//   battements  décor : [tous les … ms, son, force]
//   gestes      nom du geste : [[instant en ms, son, force, répété tous les … ms, nombre de fois], …]
//   films       scène animée : [[instant en ms, son, force], …]
// Dans un chapitre : [[son: branche]] joue un son avec l'écran suivant.
(() => {
  const pour = (noms, valeur) => Object.fromEntries(noms.split(' ').map(n => [n, valeur]));
  // feuilles à 5 % et oiseaux à 20 % au plus, partout (Théo, 28/12/2026)
  const FORET = { oiseaux: .2, feuilles: .05 }, FEU = { feu: .5 };

  // réglage général d'un son, partout à la fois (1 = tel quel). Pas et vent baissés à la demande de Théo (28/12/2026)
  Object.assign(SONS.volumes, { 'pas': .4, 'pas-herbe': .4, 'pas-lourd': .6, 'vent': .7 });
  // le Bosquet est silencieux, les pas y ressortent bien plus : encore baissés dans ce chapitre (Théo, 28/12/2026)
  SONS.chapitres['chapitre-1'] = pour('pas pas-herbe pas-lourd', .4);
  for (const nom of ['cendre-court', 'cendre-tend', 'cendre-retombe']) SONS.fichiers[nom] = 'cendre';      // la cendre de Lisa : outils/sons/cendre.py
  Object.assign(SONS.pleins, { 'explosion': true });               // joués à pleine force, sans être adoucis avec le reste
  Object.assign(SONS.variantes, { 'pas': 4, 'pas-herbe': 4, mesange: 4, pinson: 3, merle: 4, pic: 2, chouette: 2, goutte: 4, clapot: 4, branchette: 3 });
  Object.assign(SONS.ambiances, {
    ...pour('maison diner diner-calme diner-leve diner-trace diner-poing diner-hache diner-baume avant-poing avant-coffre auberge', FEU),
    ...pour('salle-nuit aube-pierre aube-baume', { feu: .28 }),
    ...pour('buche-avant buche-apres buche-seule loup-avant', FORET),
    ...pour('loup-face combat-avant combat-apres poids-avant poids-apres', { feuilles: .05 }),          // les oiseaux se sont tus
    // en ville, la musique est l'ambiance principale : oiseaux et vent à 2 % (Théo, 28/12/2026 ; .029 × .7 du réglage général = 2 %). L'eau, aussi forte que la musique avant, passe à 20 %
    ...pour('village halle', { oiseaux: .02, vent: .029 }),
    lavoir: { ruisseau: .2, oiseaux: .02 }, scierie: { eau: .2, vent: .029 },
    ...pour('clairiere-soir charrette', { grillons: .22, feuilles: .05 }),
    'clairiere-aube': { vent: .25, grillons: .1 }, 'foret-aube': { vent: .3 },
    // le Bosquet : « le bruit s'arrête ». Pas d'oiseaux, pas de vent : aucune ambiance, on n'entend que les pas et les bêtes.
    ...pour('camp camp-tente camp-tente-manteaux carnet-1 carnet-2 carnet-3 camp-cages camp-arbre', { vent: .3 }),
    'camp-feu': { vent: .28 }, 'camp-lisiere': { vent: .16, faille: .06 },
    creux: { feu: .5, vent: .12 }, 'creux-nuit': { feu: .22, vent: .12 }, 'creux-froid': { vent: .1 },
    // la faille s'ouvre « sans un bruit » : seul un son très grave monte, sans choc
    ...pour('ouvre-avant creux-fendu', { faille: .2 }),
    ...pour('creux-ouvert creux-noir seule-1-avant seule-1-apres deux-1-avant deux-1-apres', { faille: .4 }),
    ...pour('seule-2-avant seule-2-apres deux-2-avant deux-2-apres', { faille: .5 }), ...pour('derriere derriere-ferme', { faille: .6 }),
    ...pour('seule-3-avant deux-3-avant', { faille: .25 }), ...pour('seule-3-apres deux-3-apres', { vent: .1 }),
    'creux-aube': { vent: .2, oiseaux: .08 }, carrefour: { vent: .3, oiseaux: .1 }, montee: { vent: .42 }
  });
  // petits sons au hasard, un seul à la fois : { toutes: [secondes au moins, au plus], sons: [[nom, force, chances]] }. Gardés par Théo le 29/12/2026.
  // Jamais là où le silence raconte quelque chose : le Bosquet, le camp vide, la nuit de la faille, ni après « il n'y a plus un seul oiseau »
  Object.assign(SONS.evenements, {
    ...pour('buche-avant buche-apres buche-seule loup-avant', { toutes: [9, 22], sons: [['pic', .16, 2], ['merle', .18, 2], ['mesange', .18, 1], ['pinson', .18, 1]] }),
    ...pour('clairiere-soir charrette', { toutes: [12, 28], sons: [['chouette', .18, 3], ['branchette', .1, 1]] }),
    lavoir: { toutes: [4, 10], sons: [['goutte', .18, 2], ['clapot', .16, 2]] }, scierie: { toutes: [6, 14], sons: [['clapot', .16, 1]] },
    'clairiere-aube': { toutes: [9, 20], sons: [['merle', .14, 2], ['mesange', .12, 1]] }, carrefour: { toutes: [12, 26], sons: [['pinson', .1, 1], ['mesange', .1, 1]] }
  });
  // étape : [à partir de quel écran, décor dont on prend l'ambiance]. « Il n'y a plus un seul oiseau » : ils se taisent sur cette phrase
  Object.assign(SONS.ecrans, { foret: [2, 'loup-face'] });
  // la musique : rare, pour qu'elle compte. Le Bosquet et l'ouverture de la faille restent sans musique, comme le texte.
  // Dans le chapitre 1, le texte peut aussi la demander : [[musique: adieu]], et [[musique]] pour le silence (la séparation, dans chapitre-1-suite.js).
  Object.assign(SONS.airs, { village: .3, combat: .4, 'feu-de-camp': .35, adieu: .55, seule: .55, ensemble: .4 });      // force de chaque morceau
  Object.assign(SONS.musiques, {
    ...pour('village halle scierie lavoir auberge', 'village'), ...pour('loup-face combat-avant poids-avant', 'combat'),
    creux: 'feu-de-camp', montee: 'seule'
  });
  Object.assign(SONS.sols, pour('maison salle-nuit auberge scierie halle lavoir village', 'pas'));
  Object.assign(SONS.battements, { 'bosquet-course': [330, 'pas-herbe', .3], scierie: [5200, 'grince-2', .14] });

  Object.assign(SONS.gestes, {
    // ---------- prologue ----------
    'pere-affute': [[300, 'affute', .3, 860, 7]], 'pere-rend': [[1400, 'cuir', .4]], 'elodie-reprend': [[200, 'cuir', .4]],
    'elodie-mains': [[200, 'tissu', .35]], 'christine-paume': [[300, 'tissu', .3]],
    'elodie-botte': [[1900, 'pas-herbe', .3, 670, 3]], 'terre-fissure': [[200, 'craquement', .3]],
    'pile-de-bois': [[100, 'pose-2', .5]], 'aubergiste-compte': [[400, 'hache', .14, 1000, 3]],
    'marchand-range': [[400, 'tissu', .4, 1000, 3]], 'marchand-hausse': [[200, 'tissu-2', .3]],
    'lavandiere-essore': [[100, 'gouttes', .35, 1333, 5]], 'lavandiere-dernier': [[100, 'gouttes', .35, 670, 2]],
    'loup-dort': [[600, 'naseaux', .22, 3400, 3]], 'loup-reveil': [[900, 'grogne', .35]], 'loup-monte': [[50, 'pas-lourd', .5], [600, 'pose-2', .5]],
    'lisa-s-assoit': [[900, 'tissu', .3]], 'marche-grince': [[0, 'grince', .4]], 'elodie-genou': [[250, 'tissu', .3]],
    // ---------- chapitre 1 : le Bosquet ----------
    'c1-arc-au-sol': [[100, 'pose', .3]], 'c1-lisa-accroupie': [[100, 'tissu', .3]], 'c1-lisa-debout': [[150, 'tissu', .3]],
    'c1-lisa-vise': [[100, 'corde', .4]], 'c1-lisa-encoche': [[0, 'corde', .3]],
    'cerf-dresse': [[200, 'naseaux', .6]], 'cerf-racle': [[100, 'naseaux', .45], [700, 'pas-lourd', .5, 900, 3]], 'cerf-menace': [[300, 'naseaux', .4], [900, 'pas-lourd', .45, 1700, 3]],
    'cerf-se-retourne': [[300, 'naseaux', .6]], 'fissure-pas': [[0, 'craquement', .35]],
    'hache-reprise': [[0, 'cuir', .4]], 'corde-prise': [[0, 'cuir', .35]], 'lisa-prend-corde': [[200, 'tissu', .3]],
    'gueri-se-leve': [[200, 'naseaux', .4], [700, 'pas-lourd', .4]], 'gueri-s-eloigne': [[1700, 'naseaux', .35]], 'malade-se-leve': [[300, 'naseaux', .5], [1100, 'pas-lourd', .5]], 'malade-releve': [[200, 'naseaux', .5], [700, 'pas-lourd', .5]],
    'pot-range-poids': [[200, 'pot', .4]], 'pot-range-doux': [[200, 'pot', .4]], 'depart-lisa-bande': [[200, 'tissu', .4, 1300, 2]], 'depart-lisa-serre': [[400, 'tissu-2', .4]],
    // ---------- le camp ----------
    'feu-lisa-cendres': [[900, 'tissu', .25], [3600, 'tissu', .25], [4600, 'tissu', .2]], 'feu-arc': [[100, 'pose', .3]], 'feu-elodie-papier': [[100, 'page-2', .5]], 'feu-lettre': [[0, 'page', .4]],
    'tente-elodie-manteaux': [[900, 'tissu', .4]], 'cages-elodie-seau': [[1100, 'seau', .4]],
    'arbre-elodie-ballot': [[900, 'tissu', .35]], 'arbre-lisa-ballot': [[1200, 'tissu', .35]], 'arbre-lisa-arrache': [[300, 'couteau', .5]], 'arbre-ecorce': [[0, 'hache', .15]],
    // ---------- la nuit, l'aube, le carrefour ----------
    'soir-lisa-couteau': [[200, 'lame', .2, 1500, 2]], 'soir-epaule': [[250, 'tissu', .35]], 'soir-branche': [[700, 'pose-2', .4]],
    'caillou-devant': [[900, 'hache', .12]], 'caillou-dos': [[900, 'hache', .12]],
    'nuit-cerf-frappe': [[300, 'pas-lourd', .7, 1000, 3], [500, 'naseaux', .5]],
    'faille-lisa-reveil': [[100, 'tissu', .4]], 'aube-elodie-assise': [[200, 'tissu', .35]], 'aube-veine': [[200, 'grince', .3]],
    'carr-elodie-pot': [[500, 'pot', .4]], 'carr-lisa-pot': [[500, 'cuir', .35]], 'carr-lisa-col': [[600, 'tissu', .35]], 'carr-fleche': [[0, 'fleche-touche', .55]],
    'aube-saigne': [[100, 'tissu-2', .3]]
  });

  // instants relevés dans les partitions des scènes (outils/combat, loup, cerf, faille, aventure/diner.py)
  const pas = (de, a, tous, nom = 'pas-herbe', force = .35) => Array.from({ length: Math.floor((a - de) / tous) + 1 }, (_, i) => [de + i * tous, nom, force]);
  Object.assign(SONS.films, {
    'elodie-bois': [[1330, 'siffle', .4], [1467, 'hache', .7], [2760, 'siffle', .45], [2900, 'hache', .85], [5500, 'magie', .55], [7900, 'siffle', .5], [8033, 'explosion', .9], [8033, 'bois-fendu', .6], [9300, 'pose-2', .35]],
    'attaque-loup': [...pas(200, 2600, 600), [2967, 'branche', .8], [3900, 'feuillage', .6], [3950, 'grogne', .7], [3900, 'musique', 'combat'], [4267, 'pas-lourd', .7], [4733, 'acier', .8], [4760, 'rugit', .7], [5633, 'corps', .7], ...pas(6830, 7330, 170, 'pas-lourd', .4),
      [7500, 'fleche', .7], [7570, 'fleche-touche', .6], [7700, 'fleche', .7], [7770, 'fleche-touche', .6], [7867, 'fleche', .7], [7940, 'fleche-touche', .6], [7980, 'plainte', .6], ...pas(8470, 9400, 190), [11433, 'cuir', .4], [11600, 'grogne', .5], [12700, 'rugit', .9]],
    'loup-combat': [[533, 'fleche', .7], [833, 'grogne', .7], ...pas(900, 1500, 170, 'pas-lourd', .45), [1667, 'siffle', .5], [1850, 'corps', .35], [2130, 'siffle', .5], [2233, 'poing', .8], [2270, 'plainte', .5], [3000, 'grogne', .5], ...pas(3800, 4250, 170, 'pas-lourd', .4),
      [4133, 'fleche', .7], [4320, 'rugit', .7], [4760, 'siffle', .6], [4900, 'poing', .9], [4920, 'acier', .6], [5050, 'plainte', .6], [5800, 'corps', .9], [7000, 'grogne', .3], [7950, 'naseaux', .3]],
    'loup-poids': [[850, 'pose-2', .5], [1200, 'pas-herbe', .35], [1667, 'rugit', .7], ...pas(2433, 2770, 170, 'pas-lourd', .4), [2820, 'grogne', .6], [3150, 'magie', .8], [3733, 'choc-terre', .9], [4900, 'grogne', .45], [5000, 'magie', .5], ...pas(7100, 8100, 190), [7480, 'corps', .7], [11000, 'tissu', .35], [12000, 'tissu-2', .35]],
    'diner-poing': [[500, 'poing', .7], [520, 'pot', .3], [1250, 'poing', 1], [1270, 'pot', .5], [1330, 'pieces', .15]],
    'diner-coffre': [...pas(350, 1750, 330, 'pas', .35), [1900, 'grince', .35], [2250, 'loquet', .4], ...pas(2650, 3950, 330, 'pas', .35), [4350, 'cuir', .4]],
    'cerf-poids': [[430, 'pas-lourd', .5], [900, 'brame', .8], ...pas(950, 1450, 160, 'pas-lourd', .5), [1500, 'magie', .8], [2767, 'choc-terre', 1], [2950, 'craquement', .7], [4700, 'corps', .6], [5200, 'naseaux', .45]],
    'cerf-doux-1': [[300, 'pose-2', .45], [1533, 'pas-herbe', .35], [3000, 'pas-herbe', .35], [3600, 'naseaux', .45]],
    'cerf-doux-2': [[500, 'naseaux', .5], [700, 'siffle', .5], [767, 'lame', .5], [1500, 'naseaux', .35]],
    'cerf-doux-3': [[350, 'naseaux', .35], [1850, 'naseaux', .25]],
    'cerf-soin': [[200, 'pot', .35], [1200, 'tissu', .25], [3600, 'naseaux', .25]],
    'faille-ouvre': [[850, 'tissu', .35]],
    'faille-seule-1': [[450, 'onde', .7], [960, 'corps', .7]],
    'faille-seule-2': [[200, 'magie', .7], [900, 'craquement', .4], [2500, 'magie', .6]],
    'faille-seule-3': [[700, 'choc-terre', 1], [760, 'craquement', .7], [1650, 'corps', .55], ...pas(2200, 3050, 170)],
    'faille-deux-1': [[700, 'poing', .6], [820, 'cendre-court', .5], [2000, 'magie', .5]],
    'faille-deux-2': [[200, 'magie', .6], [300, 'cendre-tend', .5], [2100, 'cendre-tend', .4]],
    'faille-deux-3': [[700, 'choc-terre', 1], [760, 'craquement', .7], [1150, 'cendre-retombe', .45]],
    'faille-derriere': [[2400, 'magie', .35], [3500, 'choc-terre', .45]]
  });
})();
