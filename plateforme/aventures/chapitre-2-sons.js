// Ce qu'on entend dans le chapitre 2. Même mode d'emploi que sons.js. Les nouveaux sons : outils/sons/chapitre_2.py (plateforme/sons/effets-2.js et riviere.js).
// Instants relevés dans les partitions des scènes : outils/duel, sanglier, fort, rive, crete.
(() => {
  for (const nom of 'duel-d1 duel-d3 duel-d4 duel-d5 duel-d6 duel-d8 duel-charge duel-terre duel-auras duel-lame sanglier degaine cloche-fort cloche-loin porte-fort porte-lourde cage-ouvre cage-gratte sporien-1 sporien-2 sporien-loin sabots fil eclats'.split(' ')) SONS.fichiers[nom] = 'effets-2';
  for (const nom of 'duel-d1 duel-d3 duel-d4 duel-d5 duel-d6 duel-d8 duel-charge duel-terre duel-auras duel-lame'.split(' ')) SONS.pleins[nom] = true;      // réglés par Théo : joués tels quels

  // ---------- ambiances et musiques, par lieu ----------
  const SOIR = { grillons: .16, feuilles: .05 }, RIVIERE = .05;      // la rivière à 5 % (Théo, 28/12/2026)
  const PAR_LIEU = {
    'c2-gue': [{ riviere: RIVIERE, oiseaux: .12 }], 'c2-clairiere': [SOIR], 'c2-nuit': [{ feu: .3, grillons: .12 }, 'feu-de-camp'],
    'c2-porte': [{ riviere: RIVIERE, grillons: .08 }], 'c2-infirmerie': [{}], 'c2-cages': [{}], 'c2-couloir': [{ feu: .12 }],
    'c2-rive': [{ riviere: RIVIERE, oiseaux: .05 }], 'c2-soir': [{ vent: .2, grillons: .08 }], 'c2-combe': [{ vent: .1 }, 'seule'], 'c2-crete': [{ vent: .22, oiseaux: .14 }]
  };
  for (const [nom, d] of Object.entries(RECIT.decors)) if (PAR_LIEU[d.lieu]) {
    const [ambiance, musique] = PAR_LIEU[d.lieu]; SONS.ambiances[nom] = ambiance; if (musique) SONS.musiques[nom] = musique;
    if (d.lieu === 'c2-infirmerie' || d.lieu === 'c2-cages' || d.lieu === 'c2-couloir' || d.lieu === 'c2-porte') SONS.sols[nom] = 'pas';
  }
  for (const n of ['duel-valide-film', 'duel-blesse-film']) { SONS.musiques[n] = 'combat'; SONS.ambiances[n] = { feuilles: .05 }; }
  for (const n of ['g-sort-film', 'g-sort-la', 'g-cerf-film', 'g-lisa-film']) SONS.musiques[n] = 'combat';

  // ---------- gestes ----------
  Object.assign(SONS.gestes, {
    'cr-hache-tombe': [[60, 'pose-2', .5]], 'cr-scieur-salue': [[100, 'tissu', .25]],
    ...Object.fromEntries(Array.from({ length: 8 }, (_, n) => [`gue-lisa-${n}`, [[400, 'pas', .5]]])), ...Object.fromEntries(Array.from({ length: 5 }, (_, n) => [`gue-elodie-${n}`, [[400, 'pas', .5]]])),
    'gue-lisa-col': [[200, 'tissu', .35]], 'gue-arc': [[100, 'pose', .25]], 'gue-arc-repris': [[0, 'cuir', .35]], 'gue-pot': [[300, 'pot', .35]]
  });

  // ---------- scènes ----------
  // pas(début, fin, écart) : de la première à la dernière foulée dessinée. Lisa court : un pied tous les 246 ms ; Clem marche vite : 208 ms. Rien après l'arrêt
  const pas = (de, a, tous, nom = 'pas-herbe', force = .3) => Array.from({ length: Math.max(0, Math.floor((a - de) / tous) + 1) }, (_, i) => [de + i * tous, nom, force]);
  // les bruits du duel ont été calés sur leur choc : chacun commence un peu avant l'image
  const AVANCE = { d1: 34, d3: 35, d4: 33, d5: 422, d6: 26, d8: 77, terre: 20, charge: 40, auras: 20, lame: 20 };
  const duel = l => l.map(([t, n, f]) => [Math.max(0, t - AVANCE[n]), 'duel-' + n, f]);
  const quatre = (nom, faire) => Object.fromEntries(['valide', 'blesse'].flatMap(b => ['posee', 'gardee'].map(h => [`c2-${nom}-${b}-${h}`, faire(b === 'blesse', h === 'posee')])));
  const deux = (nom, l) => ({ ['c2-' + nom]: l, [`c2-${nom}-tobie`]: l });
  Object.assign(SONS.films, {
    // le gué
    'c2-g-sort': [[300, 'feuillage', .5], [1850, 'sanglier', .35], [1900, 'gouttes', .5]],
    'c2-g-cerf': [[200, 'sanglier', .35], [900, 'gouttes', .6], [1500, 'corps', .7], [1520, 'gouttes', .7], [2100, 'sanglier', .35], [3000, 'gouttes', .5], [5000, 'naseaux', .4]],
    'c2-g-approche': [[1200, 'naseaux', .35]],
    'c2-g-lisa': [[200, 'sanglier', .35], [700, 'gouttes', .7], [1700, 'poing', .5], [2000, 'fleche', .6], [2070, 'fleche-touche', .5], [2100, 'sanglier', .35], [2600, 'gouttes', .5], [4500, 'gouttes', .5]],
    // la clairière, avant le duel
    'c2-c-guet': [[4000, 'page', .2]], 'c2-c-depart': [...pas(1360, 2600, 246), [600, 'page', .15]],
    // elle se redresse dans les fougères, puis avance : un pied tous les 380 ms
    'c2-c-approche-vides': [[350, 'feuillage', .25], ...pas(1250, 2400, 380), [3420, 'pose', .3]], 'c2-c-approche-levee': [[350, 'feuillage', .25], ...pas(1250, 2400, 380)],
    'c2-c-ferme': [[350, 'page', .25], [1000, 'cahier-ferme', .35]],
    'c2-c-ramasse': [[350, 'pose', .3], [700, 'degaine', .5], ...pas(900, 2300, 280), [2750, 'cuir', .4]],
    'c2-c-tire': [[350, 'page', .25], [1000, 'cahier-ferme', .35], [1720, 'pose', .3], [2050, 'degaine', .55], ...pas(2250, 3650, 280)],
    'c2-duel-valide': duel([[3733, 'd3', .55], [4233, 'd4', .5], [4667, 'd3', .55], [5167, 'd1', .5], [5600, 'd5', .8], [6667, 'charge', .95], [8533, 'd6', .6], [8540, 'terre', .45], [9333, 'd8', .45], [13866, 'auras', .7]]),
    'c2-duel-blesse': duel([[3333, 'd4', .5], [3933, 'd3', .55], [5833, 'd1', .5], [6400, 'd4', .55], [6400, 'lame', .35], [6700, 'd5', .8], [7533, 'd6', .6], [8200, 'd8', .4]]),
    // après
    'c2-arrivee-valide': [...pas(300, 2060, 208, 'pas-herbe', .22), ...pas(1430, 2660, 246), [2739, 'pose-2', .4]], 'c2-arrivee-blesse': [...pas(300, 3180, 208, 'pas-herbe', .22), ...pas(2350, 3340, 246), [3864, 'pose-2', .4]],
    ...quatre('c-choix', (b, posee) => posee ? [[b ? 900 : 1150, 'pose-2', .4]] : b ? [[600, 'cuir', .4]] : [[500, 'cuir', .3]]),
    ...quatre('c-course', b => [...pas(80, b ? 1240 : 840, 246), ...(b ? [] : pas(1060, 1820, 440, 'pas-herbe', .2))]), ...quatre('c-mains', () => [[800, 'tissu', .3], [1500, 'tissu-2', .25]]),
    ...quatre('c-baisse', (b, posee) => posee ? b ? [[900, 'lame', .4]] : [...pas(500, 1300, 280), [1650, 'lame', .4]] : b ? [] : pas(500, 1300, 280)),
    // la nuit
    ...quatre('c-feu-frappe', () => [[800, 'corps', .35], [830, 'tissu', .3]]), ...quatre('c-feu-lever', () => [[400, 'pose', .2], [1000, 'tissu', .3]]),
    'c2-c-feu-soin-blesse-posee': [[600, 'tissu', .3], [2400, 'tissu-2', .3]], 'c2-c-feu-soin-blesse-gardee': [[600, 'tissu', .3], [2400, 'tissu-2', .3]],
    ...quatre('c-feu-main', () => [[300, 'cuir', .25]]), ...quatre('c-feu-livre', () => [[900, 'page', .2]]),
    // le fort
    'c2-f-pied': [[900, 'pas', .5]], 'c2-f-lampe': [[1400, 'pose', .35]], 'c2-f-arc': [[500, 'corde', .35], [1500, 'grince', .3], [2600, 'pas', .4]],
    'c2-f-appel': [[300, 'cage-gratte', .12]],
    'c2-f-soin': [[700, 'magie', .5]], 'c2-f-cloche': [[60, 'cloche-fort', .45], [600, 'tissu', .3]],
    'c2-f-gueri': [[200, 'magie', .7], [1400, 'magie', .5], [1650, 'eclats', .6]],
    'c2-f-carnet-droit': [[400, 'loquet', .4], [480, 'grince-2', .25], [1300, 'page', .35]],
    'c2-f-carnet-cherche': [[400, 'loquet', .35], [800, 'page-2', .3], [1200, 'loquet', .35], [1600, 'tissu', .3], [2000, 'loquet', .35], [2400, 'page-2', .3], [2800, 'loquet', .4], [2880, 'grince-2', .25], [3700, 'page', .35]],
    'c2-gros-carnet': [[200, 'page', .3]], 'c2-gros-carte': [[600, 'fil', .2]],
    'c2-f-libere': [[650, 'loquet', .5], [720, 'cage-ouvre', .3], [2000, 'pas', .25], [2600, 'sporien-1', .3], [3700, 'onde', .25]],
    'c2-f-gland': [[500, 'sporien-2', .3], [2200, 'tissu', .25]],
    'c2-f-betes': [...pas(130, 1400, 246, 'pas', .3), [300, 'loquet', .45], [360, 'cage-ouvre', .3], [800, 'loquet', .45], [860, 'cage-ouvre', .3], [1100, 'feuillage', .3], [1300, 'loquet', .45], [1360, 'cage-ouvre', .3], ...pas(1800, 3700, 210, 'sabots', .3), ...pas(1540, 2240, 210, 'pas', .35), [2700, 'acier', .2]],
    'c2-f-fuite': [[0, 'cloche-fort', .4], ...pas(80, 3800, 165, 'pas', .35), ...pas(1500, 5400, 210, 'pas-lourd', .3)],
    'c2-f-sortie': [[0, 'porte-fort', .4], ...pas(250, 2900, 190, 'pas-herbe', .3), [3050, 'porte-fort', .6], [4000, 'magie', .5], [4350, 'porte-lourde', .55], [4400, 'grince', .3], [5100, 'craquement', .4]],
    // l'aube
    'c2-a-cavaliers': pas(300, 6400, 420, 'sabots', .22), 'c2-a-frere': [[200, 'naseaux', .15]], 'c2-a-adieu': [[900, 'cuir', .3]],
    'c2-a-remonte': [...pas(500, 3300, 300), ...pas(4800, 8400, 300, 'pas-herbe', .15)], 'c2-a-remonte-livre': [...pas(500, 3300, 300), ...pas(4800, 8400, 300, 'pas-herbe', .15)], 'c2-a-livre': [[900, 'cahier-ferme', .25], [2300, 'tissu', .3]],
    'c2-a-noue': [...pas(100, 1200, 300), [1900, 'fil', .5], [2700, 'tissu', .25], [3500, 'tissu-2', .25]],
    // la crête, au soir ; la cloche du village
    ...deux('a-repos', [[900, 'tissu', .25]]), ...deux('a-montre', [[700, 'tissu', .3], [1500, 'tissu-2', .25]]), 'c2-a-deux-mains': [[300, 'cuir', .3]],
    ...deux('a-vue', pas(900, 2600, 280)), ...deux('a-cloche', [[500, 'cloche-loin', .3]]), 'c2-a-combe': [[300, 'cloche-loin', .35], [4600, 'cloche-loin', .3], [5200, 'craquement', .12]]
  });
})();
