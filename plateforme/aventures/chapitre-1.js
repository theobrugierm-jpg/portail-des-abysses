// Chapitre 1 de l'aventure d'Elodie : « La première faille ». Dialogues relus et corrigés par Théo (27/12/2026).
// Même mode d'emploi que prologue.js. En plus :
//   [[si: a-baume]]                         -> Elodie possède cet objet
//   vers: [['a-baume', 'x'], 'y']           -> va à « x » si la condition est vraie, sinon à « y »
//   fenetre: { objet, titre, texte }        -> propose d'utiliser un objet ; les réponses sont dans « choix »
// Dessins : outils/cerf/ (décors, grand cerf, gestes, scènes animées). Scènes 3 à 6 : chapitre-1-suite.js.

const TROUEE_ = { lieu: 'trouee', images: 16, taille: [560, 204], origine: [120, 24], sous: 104, cadre: [50, 50, 1], bas: 174, haut: 0, zone: [14, 312], places: { Elodie: [92, 164], Lisa: [43, 153] } };
const CERF_ = { lieu: 'trouee', fixe: true, origine: [120, 24], sous: 104, cadre: [50, 50, 1], bas: 174, haut: 0, zone: [14, 312], dedans: ['Elodie', 'Lisa'] };

AVENTURE({
  id: 'chapitre-1', nom: 'Chapitre 1', titre: 'La première faille',
  films: {
    'cerf-poids':  { planche: 'plateforme/films/cerf-poids.webp?v=2', largeur: 560, hauteur: 204, sol: true, colonnes: 16, images: 191, ips: 30 },
    'cerf-doux-1': { planche: 'plateforme/films/cerf-doux-1.webp?v=2', largeur: 560, hauteur: 204, sol: true, colonnes: 16, images: 72, ips: 15 },
    'cerf-doux-2': { planche: 'plateforme/films/cerf-doux-2.webp?v=2', largeur: 560, hauteur: 204, sol: true, colonnes: 16, images: 53, ips: 15 },
    'cerf-doux-3': { planche: 'plateforme/films/cerf-doux-3.webp?v=2', largeur: 560, hauteur: 204, sol: true, colonnes: 16, images: 60, ips: 15 },
    'cerf-soin':   { planche: 'plateforme/films/cerf-soin.webp', largeur: 320, hauteur: 180, sol: true, colonnes: 8, images: 90, ips: 15 }
  },
  decors: {
    'bosquet-seuil': { lieu: 'bosquet', image: 'plateforme/img/aventure/bosquet-seuil.png', planche: 'plateforme/img/aventure/bosquet-seuil-animee.webp', taille: [560, 204], origine: [120, 24], sous: 104, cadre: [50, 50, 1], bas: 172, haut: 24, zone: [30, 270], places: { Elodie: [112, 160], Lisa: [166, 154] } },
    // elles courent : personnages et arbres sont dessinés ensemble, 24 images en boucle
    'bosquet-course': { image: 'plateforme/img/aventure/bosquet-course.png', planche: 'plateforme/img/aventure/bosquet-course-animee.webp', images: 24, ips: 12, sous: 104, cadre: [50, 50, 1], bas: 172, zone: [70, 250], dedans: ['Elodie', 'Lisa'] },
    trouee:          { ...TROUEE_, image: 'plateforme/img/aventure/trouee.png', planche: 'plateforme/img/aventure/trouee-animee.webp' },
    'trouee-fendue': { ...TROUEE_, image: 'plateforme/img/aventure/trouee-fendue.png', planche: 'plateforme/img/aventure/trouee-fendue-animee.webp' },
    'poids-cerf-avant': { ...CERF_, film: 'cerf-poids', boucle: [0, 11], image: 'plateforme/img/aventure/trouee.png' },
    'poids-cerf-apres': { ...CERF_, film: 'cerf-poids', boucle: [158, 190], image: 'plateforme/img/aventure/trouee-fendue.png' },
    'doux-1-avant': { ...CERF_, film: 'cerf-doux-1', boucle: [0, 0], image: 'plateforme/img/aventure/trouee.png' },
    'doux-1-apres': { ...CERF_, film: 'cerf-doux-1', boucle: [58, 71], image: 'plateforme/img/aventure/trouee.png' },
    'doux-2-avant': { ...CERF_, film: 'cerf-doux-2', suite: true, boucle: [0, 0], image: 'plateforme/img/aventure/trouee.png' },
    'doux-2-apres': { ...CERF_, film: 'cerf-doux-2', boucle: [36, 52], image: 'plateforme/img/aventure/trouee.png' },
    'doux-3-avant': { ...CERF_, film: 'cerf-doux-3', suite: true, boucle: [0, 0], image: 'plateforme/img/aventure/trouee.png' },
    'doux-3-apres': { ...CERF_, film: 'cerf-doux-3', boucle: [37, 59], image: 'plateforme/img/aventure/trouee.png' },
    // le soin, en gros plan : on ne voit que la main d'Elodie
    'soin-avant': { lieu: 'soin', film: 'cerf-soin', fixe: true, boucle: [0, 0], image: 'plateforme/img/aventure/trouee.png', cadre: [50, 50, 1], bas: 150, sous: 104, zone: [0, 320], dedans: ['Elodie', 'Lisa'] },
    'soin-apres': { lieu: 'soin', film: 'cerf-soin', fixe: true, boucle: [73, 89], image: 'plateforme/img/aventure/trouee.png', cadre: [50, 50, 1], bas: 150, sous: 104, zone: [0, 320], dedans: ['Elodie', 'Lisa'] }
  }
});

const COURSE_ = [0, 1, 2, 3, 4, 5], VISE_ = [3, 4, 5, 6];
const CERF_G = { qui: 'cerf', img: 'cerf', cote: [240, 180], ancre: [108, 166], ombre: 50, vers: -1 };
const MALADE_ = { marche: [0, 1, 2, 3, 4, 5, 6, 7], couche: [16, 17], front: [18, 19] }, GUERI_ = { part: [25, 26, 27, 28, 29, 30, 31, 32] };
GESTES({
  // ---------- 1. Le seuil ----------
  'c1-lisa-entre': { qui: 'Lisa', img: 'lisa-marche', de: ['gauche', 154], a: [166, 154], vitesse: 56, pas: MARCHE_, cadence: 10, boucle: [2], vers: 1 },
  'c1-elodie-entre': { qui: 'Elodie', img: 'elodie-marche', de: ['gauche', 160], retrait: 40, a: [112, 160], vitesse: 56, pas: MARCHE_, cadence: 10 },
  'c1-elodie-la': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'c1-elodie-silence': { qui: 'Elodie', img: 'elodie-arret', suite: [1, 0, 0, 0, 0, 0], boucle: [0], ips: 4, vers: -1 },     // elle se retourne, cherche un bruit
  'c1-lisa-la': { qui: 'Lisa', img: 'lisa-arc', boucle: [0, 1], ips: 3, lent: .5, vers: 1 },
  'c1-lisa-se-tourne': { qui: 'Lisa', img: 'lisa-arc', boucle: [0, 1], ips: 3, lent: .5, vers: -1 },
  'c1-lisa-empreinte': { qui: 'Lisa', img: 'lisa-marche', a: [188, 146], t: 700, pas: MARCHE_, cadence: 11, vers: 1 },
  'c1-lisa-accroupie': { qui: 'Lisa', img: 'lisa-genou', suite: [0, 0], boucle: [1, 1, 2, 2], ips: 5, lent: .4, vers: 1 },
  'c1-lisa-leve-yeux': { qui: 'Lisa', img: 'lisa-genou', boucle: [3], vers: -1 },
  'c1-arc-au-sol': { ...OBJET_, qui: 'arc', img: 'arc-sol', de: [176, 158], cote: [70, 40], ancre: [35, 30], apres: 'Lisa', attente: 200, fond: 200 },
  'c1-arc-repris': { ...OBJET_, qui: 'arc', img: 'arc-sol', cote: [70, 40], ancre: [35, 30], sort: true },
  'c1-souvenir-boue': { ...SOUVENIR_, img: 'clous-boue', de: [250, 6], suite: [0, 0, 0, 1, 2, 3], boucle: [3, 4, 5], ips: 4, attente: 1100 },
  'c1-souvenir-fin': { ...SOUVENIR_, img: 'clous-boue', sort: true },
  'c1-elodie-ligne': { qui: 'Elodie', img: 'elodie-marche', a: [100, 132], t: 1100, pas: MARCHE_, cadence: 10 },
  'c1-elodie-froid': { qui: 'Elodie', img: 'elodie-froid', suite: [0], boucle: [1, 1, 2, 2], ips: 5, lent: .3 },
  'c1-souffle': { ...OBJET_, qui: 'souffle', img: 'souffle', de: [116, 100], cote: [32, 20], ancre: [4, 12], boucle: [0, 1, 2, 3, 4, 5, 5, 5, 5], ips: 6, lent: 1, attente: 1500, z: 60 },
  'c1-souffle-fin': { ...OBJET_, qui: 'souffle', img: 'souffle', cote: [32, 20], sort: true },
  'c1-elodie-revient': { qui: 'Elodie', img: 'elodie-marche', a: [112, 160], t: 1000, pas: MARCHE_, cadence: 10 },
  'c1-lisa-debout': { qui: 'Lisa', img: 'lisa-genou', suite: [3, 0], ips: 5, vers: 1 },
  'c1-lisa-prete': { qui: 'Lisa', img: 'lisa-arc', boucle: [0, 1], ips: 3, lent: .5, vers: -1 },
  // elle écoute, la main sur une racine du grand hêtre
  'c1-elodie-hetre': { qui: 'Elodie', img: 'elodie-marche', par: [[112, 140]], a: [84, 93], t: 2300, pas: MARCHE_, cadence: 10, vers: -1 },
  'c1-elodie-ecoute': { qui: 'Elodie', img: 'elodie-ecoute', suite: [0, 0], boucle: [1, 1, 2, 2], ips: 5, lent: .25, vers: -1 },
  'c1-elodie-la-hetre': { qui: 'Elodie', img: 'elodie-ecoute', de: [84, 93], boucle: [1, 1, 2, 2], ips: 5, lent: .25, vers: -1 },
  'c1-elodie-rouvre': { qui: 'Elodie', img: 'elodie-ecoute', boucle: [3], vers: 1 },
  'c1-elodie-main': { qui: 'Elodie', img: 'elodie-ecoute', suite: [0], boucle: [4, 5], ips: 5, lent: .25, vers: 1 },
  'c1-lisa-attend': { qui: 'Lisa', img: 'lisa-arc', boucle: [0, 1], ips: 3, lent: .5, vers: -1 },

  // ---------- 2. Le cerf ----------
  'cerf-dresse': { ...CERF_G, de: [252, 158], suite: [8, 8, 13, 12], boucle: [12, 12, 13], ips: 6, lent: .1 },
  'cerf-racle': { ...CERF_G, de: [252, 158], suite: [8, 9], boucle: [10, 11], ips: 5, lent: .5 },
  'cerf-menace': { ...CERF_G, boucle: [8, 8, 9, 9, 8, 9, 10, 11, 10, 11], ips: 5, lent: .5 },
  'cerf-tourne': { ...CERF_G, de: [228, 146], par: [[214, 160], [186, 160], [172, 146], [186, 132], [214, 132], [228, 146], [214, 160], [186, 160], [172, 146], [186, 132], [214, 132], [228, 146], [214, 160], [186, 160], [172, 146], [186, 132], [214, 132]], a: [228, 146], t: 42000, pas: MALADE_.marche, cadence: 6, boucle: [8, 9], ips: 4, lent: .5 },
  'cerf-se-retourne': { ...CERF_G, a: [252, 158], t: 420, pas: MALADE_.marche, cadence: 14, suite: [13], boucle: [12, 12, 13], ips: 6, lent: .1 },
  'c1-lisa-court': { qui: 'Lisa', img: 'lisa-arc', de: ['gauche', 153], a: [74, 153], vitesse: 122, pas: [8, 9, 10, 11, 12, 13], cadence: 12, vers: 1 },
  'c1-lisa-freine': { qui: 'Lisa', img: 'lisa-arc', suite: [7, 7, 7], boucle: [0, 1], ips: 6, lent: .3, vers: 1 },
  'c1-elodie-court': { qui: 'Elodie', img: 'elodie-court', de: ['gauche', 164], retrait: 60, a: [40, 164], vitesse: 122, pas: COURSE_, cadence: 12 },
  'c1-elodie-freine': { qui: 'Elodie', img: 'elodie-stop', suite: [0, 0, 1], boucle: [2], ips: 6 },
  // la scène d'avant s'est arrêtée là : on finit la course si elle n'est pas terminée, sans la rejouer
  'c1-lisa-arrivee': { qui: 'Lisa', img: 'lisa-arc', reprend: true, a: [74, 153], vitesse: 122, pas: [8, 9, 10, 11, 12, 13], cadence: 12, boucle: [0, 1], ips: 3, lent: .5, vers: 1 },
  'c1-elodie-arrivee': { qui: 'Elodie', img: 'elodie-court', reprend: true, a: [40, 164], vitesse: 122, pas: COURSE_, cadence: 12 },
  'c1-elodie-arretee': { qui: 'Elodie', img: 'elodie-stop', boucle: [2] },
  'c1-cachee-elodie': { qui: 'Elodie', img: 'elodie-arret', de: [58, 121], boucle: [2] },
  'c1-cachee-lisa': { qui: 'Lisa', img: 'lisa-arc', de: [28, 113], boucle: [0, 1], ips: 3, lent: .5, vers: 1 },
  'c1-sort-lisa': { qui: 'Lisa', img: 'lisa-marche', a: [43, 153], t: 900, pas: MARCHE_, cadence: 11, vers: 1 },
  'c1-face-elodie': { qui: 'Elodie', img: 'elodie-marche', a: [92, 164], t: 1000, pas: MARCHE_, cadence: 10, boucle: [2] },
  'c1-face-elodie-la': { qui: 'Elodie', img: 'elodie-arret', boucle: [1] },
  'c1-face-lisa': { qui: 'Lisa', img: 'lisa-marche', a: [43, 153], t: 700, pas: MARCHE_, cadence: 10, vers: 1, recule: true },
  'c1-lisa-bas': { qui: 'Lisa', img: 'lisa-arc', boucle: [0, 1], ips: 3, lent: .5, vers: 1 },
  'c1-lisa-vise': { qui: 'Lisa', img: 'lisa-arc', suite: [2, 2, 2], boucle: VISE_, ips: 6, lent: .7, vers: 1 },
  'c1-lisa-encoche': { qui: 'Lisa', img: 'lisa-arc', boucle: [2], vers: 1 },
  'fissure-pas': { ...OBJET_, qui: 'fissure', img: 'fissure-pas', de: [0, 146], cote: [48, 32], ancre: [0, 0], suite: [0, 1, 2], boucle: [3], ips: 5, attente: 300 },

  // après la magie : le cerf couché, Elodie la hache basse
  'apres-poids-cerf': { ...CERF_G, de: [206, 158], boucle: MALADE_.couche, ips: 4, lent: .5 },
  'apres-poids-elodie': { qui: 'Elodie', img: 'elodie-apres', boucle: [0, 1], ips: 4, lent: .5 },
  'elodie-serre-hache': { qui: 'Elodie', img: 'elodie-apres', boucle: [2, 3], ips: 4, lent: .5 },
  // après la douceur : le cerf debout contre elle, la hache dans l'herbe, le bras entaillé
  'apres-doux-cerf': { ...CERF_G, de: [213, 158], boucle: MALADE_.front, ips: 4, lent: .5 },
  'apres-doux-elodie': { qui: 'Elodie', img: 'elodie-blessee', de: [114, 164], boucle: [0, 1], ips: 4, lent: .5 },
  'hache-sol': { ...OBJET_, qui: 'hache', img: 'hache-sol', de: [100, 157], cote: [72, 72], ancre: [36, 36], z: -20 },
  'hache-reprise': { ...OBJET_, qui: 'hache', img: 'hache-sol', cote: [72, 72], ancre: [36, 36], z: -20, attente: 2600, sort: true },

  // le baume donné
  'gueri-couche': { ...CERF_G, de: [206, 158], boucle: [20, 21], ips: 4, lent: .5 },
  'gueri-debout': { ...CERF_G, de: [213, 158], suite: [35, 36, 35, 39, 40], boucle: [23, 24], ips: 4, lent: .5 },
  'gueri-se-leve': { ...CERF_G, suite: [20, 22, 22, 23, 23], ips: 5 },
  'gueri-s-eloigne': { ...CERF_G, a: [226, 163], t: 1500, pas: GUERI_.part, cadence: 9, suite: [33, 33, 33, 34, 34, 34, 34, 34, 33, 33], ips: 5, vers: 1 },
  'gueri-disparait': { ...CERF_G, a: ['droite', 163], vitesse: 36, pas: GUERI_.part, cadence: 9, vers: 1, sort: true },
  // le baume gardé, ou pas de baume
  'pot-poids': { qui: 'Elodie', img: 'elodie-pot', suite: [0], boucle: [1, 2], ips: 4, lent: .5 },
  'pot-doux': { qui: 'Elodie', img: 'elodie-pot-blessee', de: [114, 164], suite: [0], boucle: [1, 2], ips: 4, lent: .5 },
  'pot-range-poids': { qui: 'Elodie', img: 'elodie-pot', suite: [2, 2], boucle: [3], ips: 3 },
  'pot-range-doux': { qui: 'Elodie', img: 'elodie-pot-blessee', suite: [2, 2], boucle: [3], ips: 3 },
  'malade-se-leve': { ...CERF_G, suite: [16, 15, 15, 15, 14], ips: 3 },
  // il quitte la main d'Elodie et relève la tête
  'malade-releve': { ...CERF_G, suite: [18, 37, 37, 38, 38, 13], boucle: [13, 14], ips: 6, lent: .3 },
  'malade-debout': { ...CERF_G, boucle: [13, 14], ips: 4, lent: .5 },
  'malade-repart': { ...CERF_G, a: ['droite', 158], vitesse: 26, pas: MALADE_.marche, cadence: 7, vers: 1, sort: true },

  // le départ
  'corde-sol': { ...OBJET_, qui: 'corde', img: 'corde-sol', de: [176, 163], cote: [32, 14], ancre: [16, 9] },
  'corde-prise': { ...OBJET_, qui: 'corde', img: 'corde-sol', cote: [32, 14], ancre: [16, 9], attente: 2600, sort: true },
  'depart-elodie-tend': { qui: 'Elodie', img: 'elodie-blessee', de: [114, 164], boucle: [2, 2, 2, 3], ips: 4, lent: .5, vers: -1 },
  'depart-lisa-approche': { qui: 'Lisa', img: 'lisa-marche', reprend: true, a: [66, 163], vitesse: 50, pas: MARCHE_, cadence: 11, vers: 1 },
  'depart-lisa-bande': { qui: 'Lisa', img: 'lisa-bande', boucle: [0, 1, 0, 2, 0, 1, 3, 3], ips: 4, lent: 1, vers: 1 },
  'depart-lisa-serre': { qui: 'Lisa', img: 'lisa-bande', suite: [2, 2, 0, 1], boucle: [3], ips: 5, vers: 1 },     // elle serre le nœud
  'depart-elodie-bandee': { qui: 'Elodie', img: 'elodie-blessee', de: [114, 164], boucle: [4, 5], ips: 4, lent: .5, vers: 1 },
  'depart-elodie-hache': { qui: 'Elodie', img: 'elodie-blessee', attente: 2200, suite: [6, 6, 6], boucle: [7, 8], ips: 5, lent: .4, vers: 1 },
  'lisa-vers-corde': { qui: 'Lisa', img: 'lisa-marche', par: [[80, 152]], a: [154, 157], t: 2000, pas: MARCHE_, cadence: 11, vers: 1 },
  'lisa-prend-corde': { qui: 'Lisa', img: 'lisa-corde', suite: [0, 1, 1, 0], boucle: [2, 3, 4, 5], ips: 5, lent: .8, vers: 1 }
});

// ---------- Scène 1. Le seuil ----------
ETAPE({
  id: 'seuil', titre: 'Le seuil', decor: 'bosquet-seuil', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: c1-lisa-entre, c1-elodie-entre]]

Le Bosquet commence sans prévenir. Un pas, et la lumière devient verte. Un autre, et le bruit s’arrête.

[[geste: c1-elodie-la, c1-lisa-la]]

**Elodie :** Quand on était petites, il y avait tellement d’oiseaux ici qu’on devait crier pour se parler.

[[geste: c1-lisa-se-tourne]]

**Lisa :** Alors pourquoi est-ce qu’on chuchote ?

[[geste: c1-elodie-silence, c1-elodie-la]]

Elodie est frappée par le silence de la forêt. Quelque chose d’étrange est à l’œuvre dans cette clairière.

[[geste: c1-lisa-empreinte, c1-lisa-accroupie, c1-arc-au-sol, c1-souvenir-boue]]

[[si: depart=dit]]
**Elodie :** Le talon est plus creux que la pointe. Papa dit que ça veut dire qu’ils portaient lourd.

[[geste: c1-lisa-leve-yeux]]

**Lisa :** Ton père t’a appris à lire les bottes ?

**Elodie :** Il m’a surtout appris à les détester. Le reste est venu avec.
[[sinon]]
**Elodie :** Le talon est très creux. C’est normal ?

[[geste: c1-lisa-leve-yeux]]

**Lisa :** Je ne sais pas. Sur un sanglier, je te dirais son âge. Sur un soldat…

Elodie pense à son père, qui aurait su. Elle n’en dit rien.
[[fin]]

[[geste: c1-souvenir-fin]]

[[si: vu-scierie]]
[[geste: c1-elodie-ligne, c1-elodie-froid, c1-souffle]]

Elle n’a pas besoin de toucher. Le froid monte tout seul vers sa paume, le même qu’à la scierie.

[[geste: c1-souffle-fin, c1-elodie-revient, c1-elodie-la]]
[[fin]]

[[geste: c1-arc-repris, c1-lisa-debout, c1-lisa-prete]]

**Lisa :** Elles vont dans le même sens. Les bottes et l’herbe. Si on court, on peut les rattraper avant ce soir.

**Elodie :** Attends. Écoute.

**Lisa :** Il n’y a rien à écouter.

**Elodie :** Justement.
`,
  choix: [
    { texte: 'Suivre vite les traces', retient: { seuil: 'vite' }, vers: 'seuil-vite',
      note: 'Nous avons couru dans le Bosquet. Lisa avait déjà trop attendu.' },
    { texte: 'Écouter la forêt', retient: { seuil: 'ecoute' }, vers: 'seuil-ecoute',
      note: 'Nous avons pris le temps d’écouter le Bosquet. Lisa a compté chaque minute.' }
  ]
});
ETAPE({
  id: 'seuil-vite', titre: 'Le seuil', decor: 'bosquet-course', persos: ['Elodie', 'Lisa'],
  corps: `
**Elodie :** D’accord. On court.

Lisa est déjà partie. Elodie la suit, la hache contre l’épaule. Pendant un moment, il n’y a plus que leurs pas, et c’est presque comme avant.

[[decor: trouee]]

[[geste: cerf-dresse, c1-lisa-court, c1-lisa-freine, c1-elodie-court, c1-elodie-freine]]

Puis Lisa s’arrête si net qu’Elodie manque de lui rentrer dedans.
`,
  vers: 'cerf'
});
ETAPE({
  id: 'seuil-ecoute', titre: 'Le seuil', decor: 'bosquet-seuil', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: c1-lisa-attend, c1-elodie-hetre, c1-elodie-ecoute]]

**Elodie :** Donne-moi une minute.

**Lisa :** Clem n’a peut-être pas une minute.

Mais elle attend. Elodie ferme les yeux. Pas d’oiseaux. Pas de vent. Et puis, loin devant, quelque chose de lourd qui marche, s’arrête, et marche encore.

[[geste: c1-elodie-rouvre]]

**Elodie :** Il y a une bête, devant. Elle tourne en rond.

**Lisa :** Comment tu sais ça ?

**Elodie :** Je sens son poids.

[[geste: c1-elodie-main]]

Elle le dit comme une évidence. Puis elle s’entend le dire. Elle n’avait jamais fait ça.
`,
  vers: 'cerf'
});

// ---------- Scène 2. Le cerf ----------
ETAPE({
  id: 'cerf', titre: 'Le cerf', decor: 'trouee', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: seuil=vite]]
[[geste: c1-lisa-arrivee, c1-elodie-arrivee, c1-elodie-arretee]]

[[geste: cerf-racle]]

Le cerf est à dix pas. Il les a vues avant elles. Il baisse la tête, et ses bois raclent la terre.

**Lisa :** Ne bouge plus. Il est trop près.
[[sinon]]
[[geste: c1-cachee-elodie, c1-cachee-lisa, cerf-tourne]]

Elles l’observent un moment, cachées derrière un hêtre. Le cerf marche en rond, toujours dans la même trace. Il l’a creusée jusqu’à la terre.

**Lisa :** Il fait ça depuis des heures.

[[geste: c1-sort-lisa, c1-lisa-bas, cerf-se-retourne]]

[[son: branche]]

Une branche craque sous sa botte. Le cerf se retourne d’un bloc.
[[fin]]

[[si: vu-lavoir]]
Elodie connaît ce regard sans l’avoir jamais vu. *Elle nous regardait, ma petite, mais elle ne nous voyait pas.*
[[fin]]

[[geste: c1-face-elodie, c1-face-elodie-la, c1-face-lisa, c1-lisa-bas, cerf-menace]]

**Elodie :** Il a une corde au cou. Quelqu’un l’avait attaché.

**Lisa :** Et il a tiré jusqu’à ce qu’elle casse. Regarde dessous, Elo. C’est noir.

[[si: loup=sauve]]
**Lisa :** Je baisse mon arc. Tu as réussi avec le loup. Mais cette fois, reste debout. J’ai eu trop peur, hier.
[[sinon]]
[[geste: c1-lisa-vise]]

**Lisa :** Je peux le faire d’ici. Une seule flèche. Il ne sentira rien.

**Elodie :** On a déjà fait ça hier. Pas cette fois.

[[geste: c1-lisa-encoche]]

Lisa ne tire pas. Elle ne baisse pas son arc non plus.
[[fin]]
`,
  choix: [
    { texte: 'Le clouer au sol', retient: { cerf: 'force' }, vers: 'cerf-force',
      note: 'J’ai cloué le grand cerf au sol avec ma magie. La terre s’est ouverte sous lui. Je n’avais pas demandé ça.' },
    { texte: 'L’approcher doucement', retient: { cerf: 'doux' }, vers: 'cerf-doux',
      note: 'J’ai approché le grand cerf, les mains vides. Il m’a ouvert le bras. Il ne l’a pas fait exprès.' }
  ]
});
ETAPE({
  id: 'cerf-force', titre: 'Le cerf', decor: 'poids-cerf-avant', persos: ['Elodie', 'Lisa'],
  corps: `
**Elodie :** Reste là. S’il te plaît, reste là.

[[film: cerf-poids]]

[[decor: poids-cerf-apres]]

Le cerf s’affaisse comme si le ciel lui était tombé dessus. Puis la terre craque. Une fissure part de ses sabots, passe entre les jambes d’Elodie et continue derrière elle.

**Lisa :** Elo, ça suffit ! Il est couché, arrête !

**Elodie :** J’ai arrêté.

[[geste: fissure-pas]]

La fissure avance encore d’un pas. Puis plus rien.

[[si: matin=pere]]
[[decor: trouee-fendue]]

[[geste: apres-poids-cerf, elodie-serre-hache, c1-lisa-bas]]

Elodie serre le manche de sa hache. *Une lame prête, ça évite souvent de s’en servir.* Elle se demande si c’est vrai aussi pour la magie.
[[fin]]
`,
  vers: [['a-baume', 'cerf-baume'], 'cerf-sans']
});
ETAPE({
  id: 'cerf-doux', titre: 'Le cerf', decor: 'doux-1-avant', persos: ['Elodie', 'Lisa'],
  corps: `
[[film: cerf-doux-1]]

[[decor: doux-1-apres]]

Elodie pose sa hache dans l’herbe. Elle avance d’un pas, puis attend. D’un autre, puis attend.

[[si: matin=pere]]
Elle ne sait pas comment sa mère s’y prend. Elle fait comme elle peut, et elle a peur tout du long.
[[sinon]]
Elle respire. Moins vite que lui.
[[fin]]

[[decor: doux-2-avant]]

[[film: cerf-doux-2]]

[[decor: doux-2-apres]]

Le cerf secoue la tête. Ce n’est presque rien, un mouvement pour chasser une mouche. Le bras d’Elodie s’ouvre du coude au poignet.

**Lisa :** Elo !

**Elodie :** Ne tire pas. Ça va. Ne tire pas.

[[decor: doux-3-avant]]

[[film: cerf-doux-3]]

[[decor: doux-3-apres]]

Et le grand cerf, tout doucement, pose son front contre sa main.
`,
  vers: [['a-baume', 'cerf-baume'], 'cerf-sans']
});

// La fenêtre du baume : seulement si Elodie l'a reçu
ETAPE({
  id: 'cerf-baume', titre: 'Le cerf', decor: 'trouee', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: cerf=force]]
[[decor: trouee-fendue]]

[[geste: apres-poids-cerf, apres-poids-elodie, c1-lisa-bas]]
[[sinon]]
[[geste: apres-doux-cerf, apres-doux-elodie, hache-sol, c1-lisa-bas]]
[[fin]]
`,
  fenetre: { objet: 'baume', titre: 'Le baume de Christine', texte: 'Un petit pot, enveloppé dans un linge propre. Il n’y en a que pour une fois.' },
  choix: [
    { texte: 'Soigner le cerf avec le baume', retient: { baume: 'donne' }, vers: 'cerf-soin',
      note: 'J’ai donné tout le baume de maman au grand cerf. Ses yeux sont revenus. J’espère que je n’en aurai pas besoin plus tard.' },
    { texte: 'Garder le baume', retient: { baume: 'garde' }, vers: 'cerf-garde',
      note: 'J’avais de quoi soigner le grand cerf et je ne l’ai pas fait. J’ai gardé le baume pour Clem au cas où.' }
  ]
});
ETAPE({
  id: 'cerf-soin', titre: 'Le cerf', decor: 'soin-avant', persos: ['Elodie', 'Lisa'],
  corps: `
[[objet: -baume]]

[[film: cerf-soin]]

[[decor: soin-apres]]

Elle vide le pot, jusqu’au fond. Sous ses doigts, le noir devient sec, puis gris, puis plus rien.

Le cerf cligne des yeux. Il regarde Lisa. Il regarde Elodie. Et cette fois, il les voit.

[[si: cerf=force]]
[[decor: trouee-fendue]]

[[geste: gueri-couche, apres-poids-elodie, c1-lisa-bas]]
[[sinon]]
[[decor: trouee]]

[[geste: gueri-debout, apres-doux-elodie, hache-sol, c1-lisa-bas]]
[[fin]]

[[geste: corde-sol]]

**Lisa :** Qu’est-ce qu’elle met là-dedans, ta mère ?

**Elodie :** Des herbes. Elle dit toujours que ce sont juste des herbes.

[[si: cerf=force]]
[[geste: gueri-se-leve]]
[[fin]]

[[geste: gueri-s-eloigne, gueri-disparait]]

Le cerf se relève. Il s’éloigne sans courir, et se retourne une fois avant de disparaître.
`,
  vers: 'cerf-depart'
});
ETAPE({
  id: 'cerf-garde', titre: 'Le cerf', decor: 'trouee', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: cerf=force]]
[[decor: trouee-fendue]]

[[geste: apres-poids-cerf, pot-poids, c1-lisa-bas]]
[[sinon]]
[[geste: apres-doux-cerf, pot-doux, hache-sol, c1-lisa-bas]]
[[fin]]

Elodie a déjà le pot dans la main. Il est tout petit.

**Elodie :** Il n’y en a que pour une fois.

**Lisa :** Et si Clem est blessé…

[[si: cerf=force]]
[[geste: pot-range-poids]]
[[sinon]]
[[geste: pot-range-doux]]
[[fin]]

**Elodie :** Oui.

[[geste: corde-sol]]

[[si: cerf=force]]
[[geste: malade-se-leve]]
[[sinon]]
[[geste: malade-releve]]
[[fin]]

[[geste: malade-repart]]

Elles n’en disent pas plus. Le cerf se relève tout seul, plus tard, et repart entre les arbres. Il recommence à tourner.
`,
  vers: 'cerf-depart'
});
ETAPE({
  id: 'cerf-sans', titre: 'Le cerf', decor: 'trouee', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: cerf=force]]
[[decor: trouee-fendue]]

[[geste: apres-poids-cerf, malade-se-leve, malade-debout, apres-poids-elodie, c1-lisa-bas]]
[[sinon]]
[[geste: apres-doux-cerf, apres-doux-elodie, hache-sol, c1-lisa-bas]]
[[fin]]

**Elodie :** Ma mère aurait su quoi faire.

**Lisa :** Ta mère n’est pas là. Mais il est vivant, c’est le plus important.

[[si: cerf=doux]]
[[geste: malade-releve]]
[[fin]]

**Elodie :** Vivant, oui, mais pas soigné.

[[geste: corde-sol, malade-repart]]

Le cerf repart entre les arbres d’un pas lourd. Au bout d’un moment, elles l’entendent recommencer à tourner.
`,
  vers: 'cerf-depart'
});
ETAPE({
  id: 'cerf-depart', titre: 'Le cerf', decor: 'trouee', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: cerf=force]]
[[decor: trouee-fendue]]

[[geste: corde-sol, apres-poids-elodie, c1-lisa-bas]]
[[sinon]]
[[geste: corde-sol, hache-sol, depart-elodie-tend, depart-lisa-approche, depart-lisa-bande]]

**Lisa :** Ne bouge pas. Si tes doigts s’engourdissent, tu me le dis.

**Elodie :** Oui oui, ne t’inquiète pas.

[[geste: depart-lisa-serre]]

**Lisa :** Je suis sérieuse Elo, la plaie est profonde.

[[geste: depart-elodie-bandee, depart-elodie-hache, hache-reprise]]
[[fin]]

[[geste: lisa-vers-corde, lisa-prend-corde, corde-prise]]

Lisa ramasse le bout de corde resté dans l’herbe. Elle le fait tourner entre ses doigts.

**Lisa :** C’est de la corde neuve. Il ne vient pas de loin.
`,
  vers: 'camp'
});
