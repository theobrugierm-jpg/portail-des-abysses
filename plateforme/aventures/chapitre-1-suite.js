// Chapitre 1, scènes 3 à 6 : le camp vide, le feu du soir, la faille, le carrefour. Dialogues relus et corrigés par Théo (27/12/2026).
// Même mode d'emploi que prologue.js et chapitre-1.js. En plus, dans un décor :
//   teinte: '#949edb'   -> assombrit les personnages (nuit, aube) ; un geste avec « clair: true » garde ses couleurs (le feu)
// Dessins : outils/faille/ (décors, gestes, scènes animées).

const LIEU_ = { taille: [560, 204], origine: [120, 24], sous: 104, cadre: [50, 50, 1], bas: 174, haut: 0, zone: [14, 312], images: 16 };
const NUIT_ = '#949edb', AUBE_ = '#c8cce2', VEILLEE_ = '#d8bca8';
const lieu_ = (nom, places, plus) => ({ ...LIEU_, lieu: nom, image: `plateforme/img/aventure/${nom}.png`, planche: `plateforme/img/aventure/${nom}-animee.webp`, places, ...plus });
const fixe_ = (nom, plus) => ({ ...LIEU_, sol: true, lieu: nom, image: `plateforme/img/aventure/${nom}.png`, ...plus });
const film_ = (id, boucle, plus) => ({ ...LIEU_, lieu: 'creux', fixe: true, film: id, boucle, image: 'plateforme/img/aventure/creux-ouvert.png', dedans: ['Elodie', 'Lisa'], ...plus });
// en plein jour, le vent passe par rafales : une boucle deux fois plus longue (outils/faille/souffle.py)
const vent_ = (nom, places, plus) => lieu_(nom, places, { planche: `plateforme/img/aventure/${nom}-animee.webp?v=2`, images: 32, ...plus });
const scene_ = (id, images) => ({ planche: `plateforme/films/${id}.webp?v=2`, largeur: 560, hauteur: 204, sol: true, colonnes: 16, images, ips: 15 });
const CREUX_ = { lieu: 'creux', zone: [14, 380] };

AVENTURE({
  id: 'chapitre-1', nom: 'Chapitre 1', titre: 'La première faille',
  films: {
    'faille-ouvre': scene_('faille-ouvre', 78), 'faille-derriere': scene_('faille-derriere', 62),
    'faille-seule-1': scene_('faille-seule-1', 34), 'faille-seule-2': scene_('faille-seule-2', 60), 'faille-seule-3': scene_('faille-seule-3', 50),
    'faille-deux-1': scene_('faille-deux-1', 45), 'faille-deux-2': scene_('faille-deux-2', 56), 'faille-deux-3': scene_('faille-deux-3', 52)
  },
  decors: {
    // le camp
    camp: vent_('camp', { Elodie: [56, 164], Lisa: [98, 152] }, { zone: [-14, 400] }),
    'camp-tente': fixe_('camp-tente', { places: { Elodie: [186, 130], Lisa: [116, 136] }, zone: [0, 320], bas: 172 }),
    'camp-tente-manteaux': fixe_('camp-tente-manteaux', { lieu: 'camp-tente', places: { Elodie: [186, 130], Lisa: [116, 136] }, zone: [0, 320], bas: 172 }),
    'carnet-1': fixe_('carnet-1', { lieu: 'camp-tente', zone: [20, 300], dedans: ['Elodie', 'Lisa', 'Le carnet'], bas: 158 }),
    'carnet-2': fixe_('carnet-2', { lieu: 'camp-tente', zone: [20, 300], dedans: ['Elodie', 'Lisa', 'Le carnet'], bas: 158 }),
    'carnet-3': fixe_('carnet-3', { lieu: 'camp-tente', zone: [20, 300], dedans: ['Elodie', 'Lisa', 'Le carnet'], bas: 158 }),
    'camp-feu': vent_('camp-feu', { Elodie: [112, 162], Lisa: [160, 154] }, { zone: [30, 330], dedans: ['La lettre'] }),
    'camp-cages': vent_('camp-cages', { Elodie: [76, 162], Lisa: [200, 164] }, { zone: [10, 372] }),
    'camp-lisiere': vent_('camp-lisiere', { Elodie: [312, 128], Lisa: [150, 174] }, { zone: [30, 350] }),
    'camp-arbre': vent_('camp-arbre', { Elodie: [130, 162], Lisa: [194, 148] }, { zone: [30, 336] }),
    // le creux sous le rocher
    creux: lieu_('creux', { Elodie: [126, 160], Lisa: [78, 158] }, { lieu: 'veillee', teinte: VEILLEE_ }),
    'creux-nuit': lieu_('creux-nuit', { Elodie: [126, 160], Lisa: [62, 160] }, { ...CREUX_, zone: [14, 312], teinte: NUIT_ }),
    'creux-froid': lieu_('creux-froid', { Elodie: [126, 160], Lisa: [62, 160] }, { ...CREUX_, teinte: NUIT_ }),
    'ouvre-avant': film_('faille-ouvre', [8, 8], { zone: [14, 380] }),
    // la faille vient de s'ouvrir, l'herbe est encore verte ; puis elle noircit brin après brin
    'creux-fendu': lieu_('creux-ouvert', { Elodie: [134, 160], Lisa: [62, 160] }, { ...CREUX_, teinte: NUIT_, planche: 'plateforme/img/aventure/creux-noircit.webp', images: 1 }),
    'creux-ouvert': lieu_('creux-ouvert', { Elodie: [140, 161], Lisa: [100, 152] }, { ...CREUX_, teinte: NUIT_, entree: { planche: 'plateforme/img/aventure/creux-noircit.webp', images: 24, ips: 6 } }),
    'creux-noir': lieu_('creux-ouvert', { Elodie: [140, 161], Lisa: [100, 152] }, { ...CREUX_, teinte: NUIT_ }),
    'seule-1-avant': film_('faille-seule-1', [0, 0], { suite: true, zone: [14, 380] }), 'seule-1-apres': film_('faille-seule-1', [32, 33], { zone: [14, 380] }),
    'seule-2-avant': film_('faille-seule-2', [0, 0], { suite: true, zone: [14, 380] }), 'seule-2-apres': film_('faille-seule-2', [50, 59], { zone: [14, 380] }),
    'seule-3-avant': film_('faille-seule-3', [0, 0], { zone: [14, 380] }), 'seule-3-apres': film_('faille-seule-3', [48, 49], { zone: [14, 380] }),
    'deux-1-avant': film_('faille-deux-1', [0, 0], { suite: true, zone: [14, 380] }), 'deux-1-apres': film_('faille-deux-1', [38, 44], { zone: [14, 380] }),
    'deux-2-avant': film_('faille-deux-2', [0, 0], { suite: true, zone: [14, 380] }), 'deux-2-apres': film_('faille-deux-2', [48, 55], { zone: [14, 380] }),
    'deux-3-avant': film_('faille-deux-3', [0, 0], { zone: [14, 380] }), 'deux-3-apres': film_('faille-deux-3', [50, 51], { zone: [14, 380] }),
    derriere: lieu_('derriere', undefined, { lieu: 'creux', zone: [60, 260], bas: 150, dedans: ['Elodie', 'Lisa'] }),
    'derriere-ferme': film_('faille-derriere', [0, 0], { suite: true, zone: [60, 260], bas: 150, image: 'plateforme/img/aventure/derriere.png' }),
    'creux-aube': lieu_('creux-aube', { Elodie: [146, 161], Lisa: [112, 157] }, { teinte: AUBE_, zone: [14, 380] }),
    // le carrefour
    carrefour: vent_('carrefour', { Elodie: [122, 166], Lisa: [206, 162] }, { zone: [20, 345] }),
    montee: vent_('montee', { Elodie: [180, 146] }, { zone: [-20, 300] })
  }
});

// ---------- les gestes ----------
// Une attitude par nom : « e-montre » (Elodie tend le bras vers la droite), « e-montre-g » (vers la gauche), « l-… » pour Lisa.
const POSES_E = {
  debout: [0, 1], inquiete: [10, 11], baisse: [12, 13], grand: [14], montre: [[15], 16, 17], chut: [18, 19], genou: [[20, 20], 21, 22], papier: [[23], 24, 25], recule: [26], crie: [27], yeux: [28, 29],
  assise: [30, 31], 'assise-mains': [32, 33], 'assise-rit': [34, 35], 'assise-branche': [36, 37], 'assise-dort': [38, 39], couchee: [40], sursaut: [[41, 41], 42], nue: [43, 44], 'nue-tend': [45, 46], 'nue-tremble': [47, 48],
  releve: [42], pot: [[50], 51, 52], main: [53, 54]
};
const POSES_L = {
  debout: [0, 1], crie: [16, 17], montre: [18, 19], nue: [20, 21], 'nue-parle': [22, 23], 'nue-poings': [24, 25], genou: [26, 27], cendres: [[26, 26], 28, 29], arrache: [[30, 30, 30], 31], couteau: [32, 33],
  assise: [34, 35], 'assise-couteau': [36, 37, 38, 39], 'assise-serre': [40, 41], 'assise-rit': [42, 43], 'assise-parle': [44, 45], couchee: [47, 48], sursaut: [[49, 49, 49], 50], 'tient-tete': [51, 52], colere: [53, 54],
  'prend-mains': [55, 56], bras: [57, 58], arc: [59, 60], compte: [61, 62], larmes: [63, 64], col: [65, 66], 'ferme-doigts': [67, 68], main: [69, 70], fleche: [[71, 71, 71], 72],
  // la main plonge dans les cendres, ressort grise, puis elle l’essuie sur sa cape
  essuie: [[26, 26, 28, 28, 28, 29, 29, 29, 29, 29, 73, 74, 73, 74, 73, 74, 73, 74], 26, 27]
};
const pose_ = (qui, nom, vers = 1) => {
  const l = (qui === 'Lisa' ? POSES_L : POSES_E)[nom], suite = Array.isArray(l[0]) ? l[0] : undefined, reste = suite ? l.slice(1) : l;
  return { qui, img: qui === 'Lisa' ? 'lisa-suite' : 'elodie-suite', suite, boucle: reste, ips: 4, lent: .5, vers };
};
// elle marche jusqu'à [x, y], puis prend une attitude
const PAS_ = { pas: [2, 3, 4, 5, 6, 7, 8, 9], cadence: 10, vitesse: 52 };
const va_ = (qui, a, nom, vers, plus) => ({ ...pose_(qui, nom || 'debout', vers), ...PAS_, a, ...plus });
// premier geste d'une étape : elle part de là où l'étape d'avant l'a laissée
const reprend_ = (qui, a, nom, vers, plus) => va_(qui, a, nom, vers, { reprend: true, ...plus });
const souvenir_ = (img, images, plus) => ({ ...SOUVENIR_, img, boucle: images, ips: 5, lent: 1, ...plus });

for (const [lettre, qui, poses] of [['e', 'Elodie', POSES_E], ['l', 'Lisa', POSES_L]])
  for (const nom of Object.keys(poses)) GESTES({ [`${lettre}-${nom}`]: pose_(qui, nom), [`${lettre}-${nom}-g`]: pose_(qui, nom, -1) });

const FEU_ = { ...OBJET_, cote: [48, 56], ancre: [24, 50], boucle: [0, 1, 2, 3, 4, 5, 6, 7], ips: 8, lent: 1, clair: true, z: -4 };
const CERF_NUIT = { ...CERF_G, de: [300, 156] };
GESTES({
  // ---------- 3. Le camp ----------
  'camp-lisa-entre': { qui: 'Lisa', img: 'lisa-suite', de: ['gauche', 152], a: [98, 152], vitesse: 110, pas: [10, 11, 12, 13, 14, 15], cadence: 12, boucle: [0, 1], ips: 3, lent: .5, vers: 1 },
  'camp-elodie-entre': va_('Elodie', [56, 164], 'debout', 1, { de: ['gauche', 164], retrait: 60, vitesse: 62 }),
  'camp-elodie-la': reprend_('Elodie', [56, 164], 'debout', 1, { vitesse: 62 }),
  'camp-lisa-la': reprend_('Lisa', [98, 152]),
  'camp-lisa-surveille': { ...pose_('Lisa', 'debout'), boucle: [0, 1, 0, 1, 18, 19, 19], lent: .35 },

  'tente-elodie-entre': va_('Elodie', [186, 130], 'baisse', 1, { de: [22, 126] }),
  'tente-lisa-entre': va_('Lisa', [116, 136], 'debout', 1, { de: [18, 130], attente: 900 }),
  'tente-elodie-la': { ...pose_('Elodie', 'baisse'), de: [186, 130] },
  'tente-lisa-la': { ...pose_('Lisa', 'debout'), de: [116, 136] },
  'tente-elodie-manteaux': va_('Elodie', [92, 126], 'montre', -1),
  'tente-lisa-ecart': va_('Lisa', [150, 138], 'debout', -1),

  'feu-elodie-entre': va_('Elodie', [112, 162], 'debout', 1, { de: ['gauche', 162] }),
  'feu-lisa-entre': va_('Lisa', [160, 154], 'debout', 1, { de: ['gauche', 154], retrait: -40 }),
  'feu-fumee': { ...OBJET_, qui: 'fumee', img: 'fumee', de: [222, 124], cote: [48, 90], ancre: [24, 86], boucle: [0, 1, 2, 3, 4, 5, 6, 7], ips: 7, lent: 1, fond: 500, z: 40 },
  'feu-lisa-approche': va_('Lisa', [172, 152], 'genou'),
  'feu-lisa-cendres': va_('Lisa', [172, 152], 'essuie'),
  'feu-arc': { ...OBJET_, qui: 'arc', img: 'arc-sol', de: [140, 160], cote: [70, 40], ancre: [35, 30], apres: 'Lisa', attente: 500, fond: 200, z: -10 },
  'feu-arc-repris': { ...OBJET_, qui: 'arc', img: 'arc-sol', cote: [70, 40], ancre: [35, 30], sort: true },
  'feu-elodie-tourne': va_('Elodie', [274, 160], 'genou', -1, { par: [[150, 172], [240, 172]], vitesse: 62 }),
  'feu-elodie-papier': { ...pose_('Elodie', 'papier', -1), attente: 1500 },
  'feu-lettre': souvenir_('lettre', [0, 1, 2, 3], { de: [160, 6], attente: 500 }),
  'feu-lettre-fin': souvenir_('lettre', [0], { sort: true }),

  'cages-elodie-entre': va_('Elodie', [76, 162], 'debout', 1, { de: ['gauche', 162] }),
  'cages-lisa-entre': va_('Lisa', [200, 164], 'debout', 1, { de: ['gauche', 164], retrait: -70, vitesse: 70 }),
  'cages-elodie-seau': va_('Elodie', [102, 152], 'genou'),

  'lisiere-elodie-la': { ...pose_('Elodie', 'baisse', -1), de: [312, 128] },
  'lisiere-lisa-la': { ...pose_('Lisa', 'debout'), de: [150, 174] },
  // elle compte ses pas d'un drapeau au suivant, en s'arrêtant à chacun
  'lisiere-pas-1': va_('Elodie', [289, 131], 'baisse', -1, { vitesse: 30, tenir: 420 }),
  'lisiere-pas-2': va_('Elodie', [266, 135], 'baisse', -1, { vitesse: 30, tenir: 420 }),
  'lisiere-pas-3': va_('Elodie', [236, 140], 'baisse', -1, { vitesse: 30, tenir: 420 }),
  'lisiere-pas-4': va_('Elodie', [213, 144], 'baisse', -1, { vitesse: 30 }),
  'lisiere-regarde': pose_('Elodie', 'grand', -1),
  'lisiere-vingt': va_('Elodie', [92, 162], 'baisse', -1, { vitesse: 44 }),

  'arbre-lisa-la': { ...pose_('Lisa', 'montre'), de: [186, 150] },
  'arbre-elodie-entre': va_('Elodie', [130, 162], 'debout', 1, { de: ['gauche', 162] }),
  'arbre-elodie-la': { ...pose_('Elodie', 'debout'), de: [130, 162] },
  'arbre-couteau': { ...OBJET_, qui: 'couteau', img: 'couteau-plante', de: [221, 116], cote: [32, 16], ancre: [2, 8], vers: -1, z: 60 },
  'arbre-couteau-pris': { ...OBJET_, qui: 'couteau', img: 'couteau-plante', cote: [32, 16], ancre: [2, 8], vers: -1, z: 60, attente: 700, sort: true },
  'arbre-elodie-ballot': va_('Elodie', [312, 160], 'genou', -1, { par: [[190, 170], [280, 170]], vitesse: 66 }),
  'arbre-lisa-ballot': va_('Lisa', [238, 158], 'genou'),
  'arbre-lisa-revient': va_('Lisa', [186, 150], 'debout'),
  'arbre-arc': { ...OBJET_, qui: 'arc', img: 'arc-sol', de: [160, 156], cote: [70, 40], ancre: [35, 30], fond: 200, z: -10 },
  'arbre-lisa-arrache': pose_('Lisa', 'arrache'),
  'arbre-ecorce': souvenir_('ecorce', [0, 1, 2, 3, 4, 5, 6, 7], { de: [90, 6], ips: 4 }),
  'arbre-ecorce-fin': souvenir_('ecorce', [0], { sort: true }),
  'arbre-elodie-traces': va_('Elodie', [112, 154], 'montre', -1, { vitesse: 70 }),
  'arbre-semelles': souvenir_('semelles', [6, 7], { de: [230, 6], suite: [0, 0, 1, 2, 3, 4, 5, 5], attente: 700, ips: 4, lent: .5 }),
  'arbre-semelles-fin': souvenir_('semelles', [7], { sort: true }),
  'arbre-lisa-serre': { ...pose_('Lisa', 'assise-serre'), suite: [32, 34, 40, 40, 40, 40] },
  'arbre-lisa-pleure': { ...pose_('Lisa', 'assise-rit'), boucle: [42, 43, 42, 43, 42, 43, 41, 41], ips: 5, lent: .8 },

  // ---------- 4. Le feu du soir ----------
  feu: { ...FEU_, qui: 'feu', img: 'feu', de: [172, 156] },
  'feu-bas': { ...FEU_, qui: 'feu', img: 'feu-bas', de: [172, 156], lent: .7 },
  'soir-elodie': { ...pose_('Elodie', 'assise'), de: [126, 160] },
  'soir-lisa': { ...pose_('Lisa', 'assise'), de: [78, 158] },
  'soir-lisa-couteau': { ...pose_('Lisa', 'assise-couteau'), de: [78, 158] },
  'soir-epaule': { qui: 'Lisa', img: 'lisa-suite', a: [92, 158], t: 260, pas: [46], suite: [46, 46, 46], boucle: [46], ips: 5, vers: 1 },
  'soir-epaule-fin': { ...pose_('Lisa', 'assise-parle'), a: [78, 158], t: 420, pas: [34] },
  // un caillou qui s'enfonce tout seul : entre elle et le feu si elle avoue, dans son dos si elle se tait
  'caillou-devant': { ...OBJET_, qui: 'caillou', img: 'caillou', de: [176, 170], cote: [40, 24], ancre: [20, 17], suite: [0, 0, 0, 1, 1, 2, 2, 3, 4], boucle: [5], ips: 3, z: 20 },
  'caillou-dos': { ...OBJET_, qui: 'caillou', img: 'caillou', de: [100, 170], cote: [40, 24], ancre: [20, 17], suite: [0, 0, 0, 1, 1, 2, 2, 3, 4], boucle: [5], ips: 3, z: 20 },
  'soir-branche': { ...pose_('Elodie', 'assise-branche'), suite: [36, 36, 37, 37, 36], boucle: [30, 34, 35], lent: .4 },
  'soir-lisa-tourne': { qui: 'Lisa', img: 'lisa-suite', a: [62, 160], t: 900, pas: [34, 34, 35], boucle: [47, 48], ips: 3, lent: .4, vers: 1 },
  'nuit-lisa': { ...pose_('Lisa', 'couchee'), de: [62, 160], lent: .3, ombre: 34 },
  'nuit-elodie': { ...pose_('Elodie', 'assise'), de: [126, 160], suite: [30, 30, 31, 31, 30, 30, 38, 30, 30, 38, 38, 38], boucle: [38, 39], ips: 3, lent: .4 },

  // ---------- 5. La faille ----------
  'nuit-elodie-dort': { ...pose_('Elodie', 'assise-dort'), de: [126, 160], suite: [38, 38, 38, 39, 39], boucle: [41], ips: 3 },
  'nuit-cerf-frappe': { ...CERF_NUIT, suite: [43, 43, 41, 42, 42, 23, 23, 43, 43, 41, 42, 42, 23, 23, 24], boucle: [23, 24], ips: 5, lent: .3 },
  'nuit-cerf-part': { ...CERF_NUIT, de: undefined, a: ['droite', 156], vitesse: 74, pas: GUERI_.part, cadence: 13, vers: 1, sort: true },
  'faille-elodie': { ...pose_('Elodie', 'nue'), de: [134, 160] },
  'faille-lisa-dort': { ...pose_('Lisa', 'couchee'), de: [62, 160], ombre: 34 },
  'faille-lisa-reveil': { ...pose_('Lisa', 'sursaut'), de: [62, 160], attente: 500 },
  'faille-lisa-debout': va_('Lisa', [100, 152], 'nue', 1, { pas: [20, 21], cadence: 8, vitesse: 110 }),
  'faille-elodie-la': { ...pose_('Elodie', 'nue-tremble'), de: [134, 160] },
  'faille-lisa-la': { ...pose_('Lisa', 'nue'), de: [100, 152] },
  'faille-elodie-avance': va_('Elodie', [142, 161], 'nue-tend', 1, { pas: [43, 45], cadence: 4, vitesse: 14 }),
  'faille-lisa-seule': { ...pose_('Lisa', 'nue-parle'), reprend: true, a: [106, 152], vitesse: 20, pas: [20, 21], cadence: 5 },
  'faille-lisa-deux': { ...pose_('Lisa', 'arc'), reprend: true, a: [92, 152], vitesse: 20, pas: [59, 60], cadence: 5 },
  'faille-elodie-prete': { ...pose_('Elodie', 'nue-tend'), reprend: true, a: [144, 161], vitesse: 14, pas: [43, 45], cadence: 4 },
  'aube-elodie-couchee': { ...pose_('Elodie', 'couchee'), de: [146, 161], ombre: 34 },
  'aube-lisa-tete': { ...pose_('Lisa', 'tient-tete'), de: [112, 157] },
  'aube-elodie-assise': { ...pose_('Elodie', 'assise'), suite: [40, 42, 42], ips: 4 },
  'aube-lisa-colere': { ...pose_('Lisa', 'colere'), a: [94, 155], t: 500, pas: [50, 53] },
  'aube-dos-elodie': { ...pose_('Elodie', 'assise'), de: [146, 161] },
  'aube-dos-lisa': { ...pose_('Lisa', 'assise', -1), de: [122, 160] },
  'aube-lisa-mains': { ...pose_('Lisa', 'prend-mains'), attente: 2600, a: [115, 160], t: 300, pas: [50] },
  'aube-elodie-mains': { ...pose_('Elodie', 'releve', -1), attente: 2600 },
  'aube-lisa-arc': { ...pose_('Lisa', 'arc'), a: [98, 157], t: 500, pas: [50] },
  'aube-saigne': { qui: 'Elodie', img: 'elodie-saigne', boucle: [0, 1], ips: 4, lent: .5, vers: 1 },     // le linge et les doigts rouges
  'aube-veine': souvenir_('veine', [5, 6], { de: [220, 6], suite: [0, 0, 1, 2, 3, 4, 5], ips: 4, lent: .4 }),
  'aube-veine-fin': souvenir_('veine', [6], { sort: true }),

  // ---------- 6. Le carrefour ----------
  'carr-elodie-entre': va_('Elodie', [122, 166], 'debout', 1, { de: ['gauche', 166] }),
  'carr-lisa-entre': va_('Lisa', [206, 162], 'montre', 1, { de: ['gauche', 162], retrait: -60, vitesse: 62 }),
  'carr-elodie': reprend_('Elodie', [122, 166], 'yeux', -1),
  'carr-elodie-ici': reprend_('Elodie', [122, 166], 'debout', 1),
  'carr-lisa': reprend_('Lisa', [206, 162], 'debout', -1),
  'carr-maison': souvenir_('maison', [10, 11], { de: [80, 6], suite: [0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9], ips: 3, lent: .5 }),
  'carr-maison-fin': souvenir_('maison', [11], { sort: true }),
  'carr-lisa-avance': va_('Lisa', [176, 164], 'crie', -1, { vitesse: 70 }),
  'carr-elodie-recule': { ...pose_('Elodie', 'inquiete'), a: [106, 167], t: 420, pas: [26], suite: [26, 26, 26, 26], recule: true },
  'carr-elodie-pot': va_('Elodie', [138, 166], 'pot', 1),
  'carr-lisa-pot': { ...va_('Lisa', [170, 164], 'ferme-doigts', -1), attente: 300 },
  // trois pas vers le sud, puis elle revient remettre le col d'Elodie
  'carr-elodie-attend': va_('Elodie', [130, 166], 'inquiete', 1),
  'carr-lisa-trois-pas': va_('Lisa', [236, 160], 'larmes', 1, { vitesse: 46, tenir: 900 }),
  'carr-lisa-col': va_('Lisa', [160, 167], 'col', -1, { vitesse: 60 }),
  'carr-elodie-la': reprend_('Elodie', [130, 166], 'inquiete', 1),
  'carr-lisa-part': va_('Lisa', [292, 158], 'debout', 1, { par: [[214, 158]], vitesse: 34 }),
  'carr-lisa-fleche': va_('Lisa', [296, 150], 'fleche', 1, { vitesse: 30 }),
  'carr-fleche': { ...OBJET_, qui: 'fleche', img: 'fleche-plantee', de: [314, 112], cote: [40, 16], ancre: [36, 8], attente: 2200, fond: 60, z: 60 },
  'carr-lisa-tourne': { ...va_('Lisa', ['droite', 190], 'debout', 1), par: [[350, 168]], vitesse: 40, sort: true },
  'carr-elodie-cherche': va_('Elodie', [196, 162], 'yeux', 1, { vitesse: 36 }),
  'montee-entre': va_('Elodie', [196, 146], 'yeux', -1, { de: ['droite', 170], vitesse: 34, cadence: 8 }),
  'montee-part': va_('Elodie', [30, 122], 'debout', -1, { vitesse: 20, cadence: 8 }),

  'bottes-elodie': { ...reprend_('Elodie', [150, 166], 'debout', 1) },
  'bottes-lisa': reprend_('Lisa', [206, 162], 'debout', -1),
  'bottes-elodie-main': va_('Elodie', [166, 165], 'main', 1),
  'bottes-lisa-main': va_('Lisa', [196, 165], 'main', -1),
  'bottes-elodie-part': va_('Elodie', [256, 160], 'yeux', -1, { vitesse: 40 }),
  'bottes-lisa-part': va_('Lisa', [322, 170], 'debout', -1, { par: [[262, 160]], vitesse: 46 }),
  'bottes-brins': { ...OBJET_, qui: 'brins', img: 'brins-pied', de: [170, 142], cote: [120, 32], ancre: [60, 28], suite: [0, 0, 1, 2, 3, 4, 5, 6], boucle: [7], ips: 2, z: -20 },
  'bottes-lisa-sort': { ...va_('Lisa', ['droite', 196], 'debout', 1), vitesse: 44, sort: true },
  'bottes-elodie-sort': { ...va_('Elodie', ['droite', 196], 'debout', 1), vitesse: 50, attente: 700, sort: true }
});

// ---------- Scène 3. Le camp vide ----------
ETAPE({
  id: 'camp', titre: 'Le camp vide', decor: 'camp', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: camp-lisa-entre, camp-elodie-entre]]

Le camp est rangé comme une chambre de caserne. Les piquets au cordeau, le bois empilé par taille. Il ne manque que les gens.

[[geste: l-crie, e-inquiete]]

**Lisa :** Clem !

[[geste: e-chut, l-debout-g]]

**Elodie :** Lisa, chut.

[[geste: l-montre, e-debout]]

**Lisa :** Il n’y a personne, Elo. Regarde. Ils ont laissé leur soupe.
`,
  vers: 'camp-carte'
});
ETAPE({
  id: 'camp-carte', titre: 'Le camp vide', decor: 'camp', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: camp-elodie-la, camp-lisa-la]]

[[si: vu-camp-tente]]
[[geste: camp-lisa-surveille]]
[[fin]]
[[si: vu-camp-feu]]
[[geste: camp-lisa-surveille]]
[[fin]]
[[si: vu-camp-cages]]
[[geste: camp-lisa-surveille]]
[[fin]]
[[si: vu-camp-lisiere]]
[[geste: camp-lisa-surveille]]
[[fin]]
`,
  carte: {
    combien: 2, vers: 'camp-arbre',
    invite: 'Le soleil baisse déjà. Elles ont le temps de fouiller deux endroits avant la nuit.',
    encore: 'Lisa surveille les arbres. Encore un endroit, pas plus.',
    lieux: [
      { nom: 'La tente', zone: [-6, 21, 48, 40], vers: 'camp-tente' },
      { nom: 'Le feu', zone: [40, 59, 26, 20], vers: 'camp-feu' },
      { nom: 'Les cages', zone: [48, 26, 48, 32], vers: 'camp-cages' },
      { nom: 'La lisière', zone: [97, 50, 26, 24], vers: 'camp-lisiere' }
    ]
  }
});
ETAPE({
  id: 'camp-tente', titre: 'La tente', decor: 'camp-tente', persos: ['Elodie', 'Lisa'],
  note: 'Dans la tente, un carnet. Les soldats étudient l’herbe noire. Celui qui écrivait avait peur.',
  corps: `
[[si: vu-auberge]]
[[decor: camp-tente-manteaux]]
[[fin]]

[[geste: tente-elodie-entre, tente-lisa-entre]]

Le carnet est ouvert à la dernière page. L’écriture est belle au début, puis de moins en moins.

[[decor: carnet-1]]

**Le carnet :** « Troisième jour. Ne jamais la toucher à mains nues. Perrin ne sent plus ses doigts. »

[[decor: carnet-2]]

**Le carnet :** « Sixième jour. Les bêtes prises ne dorment plus. Elles regardent toutes du même côté. »

[[decor: carnet-3]]

**Le carnet :** « Neuvième jour. J’ai demandé qu’on rentre. »

[[decor: camp-tente]]

[[si: vu-auberge]]
[[decor: camp-tente-manteaux]]
[[fin]]

[[geste: tente-elodie-la, tente-lisa-la]]

**Lisa :** C’est tout ?

[[geste: e-debout-g]]

**Elodie :** Après, il n’a plus rien écrit.

[[si: vu-auberge]]
[[geste: tente-lisa-ecart, tente-elodie-manteaux]]

Deux manteaux de chasseur sont pendus à l’entrée. Ils sont trop neufs pour avoir vu une seule chasse.

[[geste: e-debout]]

**Elodie :** Les deux de l’auberge. Ils venaient acheter à manger. C’est tout.
[[fin]]
`,
  vers: 'camp-carte'
});
ETAPE({
  id: 'camp-feu', titre: 'Le feu', decor: 'camp-feu', persos: ['Elodie', 'Lisa'],
  note: 'Près du feu, une lettre à moitié brûlée. Ils avaient ordre de ne prévenir personne.',
  corps: `
[[si: seuil=vite]]
[[geste: feu-fumee]]
[[fin]]

[[geste: feu-elodie-entre, feu-lisa-entre]]

Huit bols. Huit cuillères. Personne n’a eu le temps de s’asseoir.

[[si: seuil=vite]]
[[geste: feu-lisa-approche, feu-arc]]

**Lisa :** Les braises sont chaudes. Ils sont partis il y a une heure, deux peut-être. On les a ratés de rien !
[[sinon]]
[[geste: feu-lisa-cendres, feu-arc]]

Lisa plonge la main dans les cendres et la retire, grise et froide. Elle s’essuie les doigts sur sa cape, très vite. Elle fait toujours ça.

**Lisa :** Ils sont partis ce matin. Pendant qu’on écoutait les arbres.

[[geste: l-genou-g, e-baisse]]

Elle s’en veut aussitôt.
[[fin]]

[[geste: feu-elodie-tourne, feu-elodie-papier, l-genou]]

Elodie sort le papier des cendres. Il n’en reste que trois lignes.

[[geste: feu-lettre]]

**La lettre :** « …en Erigne ne doit être prévenu, sous aucun prétexte. Si leurs villages apprenaient ce qui pousse sous leurs pieds… »

[[geste: feu-lettre-fin, feu-arc-repris, l-debout]]

**Lisa :** Qu’est-ce que ça peut bien vouloir dire ?
`,
  vers: 'camp-carte'
});
ETAPE({
  id: 'camp-cages', titre: 'Les cages', decor: 'camp-cages', persos: ['Elodie', 'Lisa'],
  note: 'Les cages étaient propres. Il y avait de l’eau et de la paille fraîche. Je ne sais plus quoi penser d’eux.',
  corps: `
[[geste: cages-elodie-entre, cages-lisa-entre]]

La plus grande est éventrée. Des poils de cerf sont restés pris dans le bois.

[[geste: l-montre]]

**Lisa :** C’est de là qu’il venait.

[[geste: l-debout, cages-elodie-seau]]

Elodie s’attendait à trouver du sang. Elle trouve de la paille changée, un seau d’eau claire et un linge plié. Quelqu’un avait essayé de laver la plaie.

**Elodie :** Ils ne lui faisaient pas de mal.

[[geste: l-crie-g]]

**Lisa :** Ils l’avaient mis en cage, Elo.

[[geste: e-debout, l-debout-g]]

**Elodie :** On a bien vu que ce cerf n’était pas dans un état normal, ils cherchaient peut-être à l’aider ?
`,
  vers: 'camp-carte'
});
ETAPE({
  id: 'camp-lisiere', titre: 'La lisière', decor: 'camp-lisiere', persos: ['Elodie', 'Lisa'],
  note: 'Des drapeaux marquent l’avancée de l’herbe noire. Trois pas par nuit. La dernière nuit, vingt.',
  corps: `
[[geste: lisiere-elodie-la, lisiere-lisa-la]]

Chaque drapeau porte un trait à l’encre. Un par nuit. Elodie marche de l’un à l’autre en comptant ses pas.

[[geste: lisiere-pas-1, lisiere-pas-2, lisiere-pas-3, lisiere-pas-4]]

**Elodie :** Trois. Trois. Quatre. Trois.

[[geste: lisiere-regarde]]

Le dernier est loin des autres.

[[geste: lisiere-vingt, l-debout-g]]

**Elodie :** Vingt.

[[geste: l-crie-g, e-debout]]

**Lisa :** En une seule nuit ?

[[geste: e-montre, l-montre]]

Elodie se retourne. Au nord, sous les arbres, la ligne noire remonte la pente à perte de vue.

[[geste: l-debout]]

**Elodie :** Ce n’est pas ici que ça commence. Ça descend de là-haut.
`,
  vers: 'camp-carte'
});
ETAPE({
  id: 'camp-arbre', titre: 'Avant la nuit', decor: 'camp-arbre', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: arbre-couteau, arbre-lisa-la, arbre-elodie-entre]]

**Lisa :** Elo. Viens voir.

[[si: vu-halle]]
[[geste: arbre-elodie-ballot, l-debout]]

Au pied de l’arbre, un ballot de peaux. Elodie les compte, et elle connaît déjà le nombre.

[[geste: e-debout-g]]

**Elodie :** Dix. Le marchand les attend depuis trois jours.
[[sinon]]
[[geste: arbre-lisa-ballot]]

Au pied de l’arbre, un ballot de peaux, bien roulées, attachées avec un nœud de montagne.

**Lisa :** C’est son nœud. Il n’a jamais voulu en apprendre un autre.

[[geste: arbre-lisa-revient]]
[[fin]]

[[geste: arbre-arc, arbre-lisa-arrache, arbre-couteau-pris, l-couteau]]

Lisa arrache le couteau de l’écorce. Elle passe le pouce sur le manche, à l’endroit où il est usé.

[[geste: l-couteau-g]]

**Lisa :** Je le lui ai offert pour ses vingt ans. Il le cache dans sa botte, ils n’ont pas dû le trouver. Il l’a laissé exprès, Elo. Il savait que je viendrais.

[[geste: arbre-ecorce, l-couteau]]

[[si: vu-halle]]
[[geste: e-montre-g]]
[[sinon]]
[[geste: e-montre]]
[[fin]]

**Elodie :** Il a compté les jours. Regarde la dernière encoche, la sève coule encore. Elle est de ce matin.

**Lisa :** De ce matin…

[[geste: arbre-ecorce-fin, arbre-elodie-traces, arbre-semelles, l-couteau-g]]

**Elodie :** Et là, au milieu de leurs bottes. Une semelle sans clous. Il marche, Lisa. Personne ne le porte.

[[geste: arbre-semelles-fin, e-debout, arbre-lisa-serre, arbre-lisa-pleure]]

Lisa ne dit rien. Elle s’assoit par terre, le couteau serré contre elle, et elle rit. Puis elle pleure un peu, sans cesser de rire.

**Lisa :** Il est vivant, cet idiot. Il est vivant.
`,
  vers: 'feu-du-soir'
});

// ---------- Scène 4. Le feu du soir ----------
ETAPE({
  id: 'feu-du-soir', titre: 'Le feu du soir', decor: 'creux', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: feu, soir-elodie, soir-lisa]]

Il fait trop noir pour suivre des traces. Elles ont marché jusqu’à ne plus voir le camp, puis elles ont allumé un feu, tout petit.

[[geste: soir-lisa-couteau]]

Lisa fait tourner le couteau de Clem entre ses doigts.

**Lisa :** Il faut que je te dise quelque chose.

**Lisa :** La veille de son départ, on s’est disputés. Il m’a dit qu’il avait vu des soldats, près de la frontière. Il voulait y retourner pour en être sûr.

**Elodie :** Et toi ?

**Lisa :** Je lui ai dit qu’il voyait des soldats partout, comme les vieux. Je lui ai dit d’y aller tout seul, si ça l’amusait.

[[geste: l-assise-serre]]

Le feu craque. Elle ne lève pas les yeux.

**Lisa :** C’est la dernière chose que je lui ai dite, Elo.

**Elodie :** Ce n’est pas la dernière. C’est juste la plus récente.

[[geste: soir-epaule]]

Lisa renifle, puis lui donne un coup d’épaule.

[[geste: soir-epaule-fin]]

**Lisa :** C’est bête, comme phrase.

[[geste: e-assise-rit]]

**Elodie :** Je n’ai rien trouvé d’autre, dit-elle en rigolant.

[[geste: l-assise-parle, e-assise]]

**Lisa :** À toi, maintenant. Qu’est-ce qui t’arrive ?

[[si: cerf=force]]
**Lisa :** La terre s’est ouverte jusqu’à mes pieds, tout à l’heure. Tu avais dit que tu avais arrêté.
[[sinon]]
**Lisa :** Tu as laissé un cerf t’ouvrir le bras plutôt que de te servir de ta magie. Ça ne te ressemble pas.
[[fin]]
`,
  choix: [
    { texte: 'Avouer sa peur', retient: { aveu: 'peur' }, vers: 'soir-peur',
      note: 'J’ai dit à Lisa que j’avais peur de ma propre magie. Elle n’a pas reculé.' },
    { texte: 'Dire que tout va bien', retient: { aveu: 'bien' }, vers: 'soir-bien',
      note: 'J’ai dit à Lisa que tout allait bien. Elle a fait semblant de me croire.' }
  ]
});
ETAPE({
  id: 'soir-peur', titre: 'Le feu du soir', decor: 'creux', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: feu, soir-lisa, soir-elodie, e-assise-mains, caillou-devant]]

**Elodie :** J’ai peur.

Elle l’a dit très vite, comme on retire une écharde.

**Elodie :** Avant, je poussais, et ça bougeait. Maintenant, je pousse à peine, et quelque chose pousse avec moi. J’ai peur de ne pas savoir m’arrêter. J’ai peur que tu sois à côté, ce jour-là.

Lisa ne plaisante pas. Elle réfléchit, longtemps, comme toujours quand elle a peur pour quelqu’un.

[[geste: l-assise-parle]]

**Lisa :** Tu n’es pas la seule à avoir peur de tes mains, Elo. Je serai à côté. Alors on décide maintenant. Si ça déborde, qu’est-ce que je fais ?

[[geste: e-assise]]

**Elodie :** Tu me parles. Même si je ne réponds pas.

**Lisa :** Je te parlerai. Et si tu n’entends pas, je parlerai plus fort.
`,
  vers: 'nuit'
});
ETAPE({
  id: 'soir-bien', titre: 'Le feu du soir', decor: 'creux', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: feu, soir-lisa, soir-elodie, soir-branche, caillou-dos]]

**Elodie :** Je suis fatiguée, c’est tout. Ça va passer.

[[geste: l-assise-parle]]

**Lisa :** Elo.

**Elodie :** Je t’assure. Tout va bien.

[[geste: l-assise, e-assise]]

Lisa la regarde un long moment. Elle vient tout juste de lui confier la pire chose qu’elle ait faite de l’année et Elodie n’est pas capable de se confier en retour.

**Lisa :** D’accord. Si tu le dis.

[[geste: soir-lisa-tourne]]

Elle s’enroule dans sa cape et se tourne de l’autre côté.
`,
  vers: 'nuit'
});
ETAPE({
  id: 'nuit', titre: 'La nuit tombe', decor: 'creux-nuit', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: feu-bas, nuit-lisa, nuit-elodie]]

Elodie prend la première garde. Elle s’endort sans s’en rendre compte.
`,
  vers: 'faille'
});

// ---------- Scène 5. La faille ----------
ETAPE({
  id: 'faille', titre: 'La faille', decor: 'creux-froid', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: nuit-lisa, nuit-elodie-dort]]

[[si: baume=donne]]
[[geste: nuit-cerf-frappe, nuit-cerf-part]]

Un coup sourd la réveille. Puis un autre. Au bord du creux, le grand cerf frappe la terre du sabot. Quand elle ouvre les yeux, il s’enfuit.
[[sinon]]
C’est le froid qui la réveille. Le feu est mort d’un coup, comme si on l’avait soufflé.
[[fin]]

[[decor: ouvre-avant]]

[[film: faille-ouvre]]

[[decor: creux-fendu]]

[[geste: faille-elodie, faille-lisa-dort, faille-lisa-reveil]]

**Elodie :** Lisa. Lisa, debout !

[[geste: faille-lisa-debout]]

La terre s’ouvre à dix pas d’elles, sans un bruit. Ce n’est pas un trou. Un trou a un fond.

**Lisa :** Qu’est-ce que c’est que ça…

[[decor: creux-ouvert]]

[[geste: faille-elodie-la, faille-lisa-la]]

L’herbe noircit tout autour, brin après brin. Le bord avance. Et Elodie sent quelque chose qu’elle n’avait jamais senti. Quelque chose de très lourd, très loin, qui vient de remarquer qu’elle était là.

[[si: magie=dite]]
*Plante tes pieds et laisse le poids descendre. Ne le garde pas dans tes bras.* La voix de sa mère est si nette qu’elle pourrait se retourner.
[[sinon]]
Personne ne lui a dit quoi faire. Personne ne pouvait savoir qu’il fallait le lui dire.
[[fin]]

[[geste: l-nue-parle]]

[[si: aveu=peur]]
**Lisa :** Je suis à côté, Elo. Je te parle. Tu m’entends ?
[[sinon]]
**Lisa :** Elo, tes mains. Pourquoi tes mains tremblent ? Tu m’as dit que tout allait bien !
[[fin]]

[[geste: faille-elodie-avance, l-nue]]

**Elodie :** Je peux la refermer. Je crois que je peux la refermer.

[[geste: l-arc]]

**Lisa :** Alors laisse-moi t’aider. Ma cendre peut tenir les bords.
`,
  choix: [
    { texte: 'La refermer seule', retient: { faille: 'seule' }, vers: 'faille-seule',
      note: 'J’ai refermé la faille toute seule. J’ai écarté Lisa pour la protéger. Elle ne me l’avait pas demandé.' },
    { texte: 'La refermer avec Lisa', retient: { faille: 'ensemble' }, vers: 'faille-ensemble',
      note: 'Lisa et moi avons refermé la faille ensemble. Quelque chose de noir est resté dans le bois de son arc.' }
  ]
});
ETAPE({
  id: 'faille-seule', titre: 'La faille', decor: 'creux-noir', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: faille-elodie-prete, faille-lisa-seule]]

**Elodie :** Recule.

**Lisa :** Non, je…

[[geste: e-nue-tend-g]]

**Elodie :** Recule !

[[decor: seule-1-avant]]

[[film: faille-seule-1]]

[[decor: seule-1-apres]]

Elle ne voulait pas la pousser. Le poids l’a fait à sa place.

[[decor: seule-2-avant]]

[[film: faille-seule-2]]

[[decor: seule-2-apres]]

Puis il n’y a plus que la faille. Elodie rend les bords lourds, si lourds qu’ils n’ont plus qu’à tomber l’un vers l’autre.
`,
  vers: 'derriere-la-faille'
});
ETAPE({
  id: 'faille-ensemble', titre: 'La faille', decor: 'creux-noir', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: faille-elodie-prete, faille-lisa-deux]]

**Elodie :** Tiens-les. Je m’occupe du poids.

[[decor: deux-1-avant]]

[[film: faille-deux-1]]

[[decor: deux-1-apres]]

**Lisa :** Je les tiens. Ne force pas trop. Elo, pas trop !

[[decor: deux-2-avant]]

[[film: faille-deux-2]]

[[decor: deux-2-apres]]

La cendre tire. Elodie appuie. Pendant quelques secondes, elles n’ont pas besoin de se parler. C’est comme fendre du bois à deux, quand elles avaient dix ans.
`,
  vers: 'derriere-la-faille'
});
ETAPE({
  id: 'derriere-la-faille', titre: 'La faille', decor: 'derriere', persos: ['Elodie', 'Lisa'],
  corps: `
Juste avant que les bords se touchent, Elodie voit quelqu’un.

Il est de l’autre côté, debout, là où il n’y a pas de sol. Il ne l’appelle pas. Il ne fait pas un geste. Il la regarde, comme on regarde quelqu’un qu’on attendait plus tard.

[[decor: derriere-ferme]]

[[film: faille-derriere]]

[[si: faille=seule]]
[[decor: seule-3-avant]]

[[film: faille-seule-3]]

[[decor: seule-3-apres]]
[[sinon]]
[[decor: deux-3-avant]]

[[film: faille-deux-3]]

[[decor: deux-3-apres]]
[[fin]]

Puis la terre se referme.
`,
  vers: 'aube'
});
ETAPE({
  id: 'aube', titre: 'La faille', decor: 'creux-aube', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: faille=seule]]
[[geste: aube-elodie-couchee, aube-lisa-tete]]

Quand elle rouvre les yeux, le ciel est gris et Lisa lui tient la tête. Lisa a pleuré. Maintenant, elle est en colère.

**Lisa :** Ne refais jamais ça.

[[geste: aube-elodie-assise]]

**Elodie :** Elle est fermée ?

[[geste: aube-lisa-colere]]

**Lisa :** Je m’en fiche, de la faille ! Tu m’as jetée par terre, Elo. J’ai cru que je te regardais mourir, et je ne pouvais même pas approcher.

[[geste: e-assise-mains-g]]

**Elodie :** Je voulais te protéger.

[[geste: l-bras-g]]

**Lisa :** Je ne t’ai rien demandé.
[[sinon]]
[[geste: aube-dos-elodie, aube-dos-lisa, aube-lisa-mains, aube-elodie-mains]]

Elles restent assises dos à dos, trop fatiguées pour parler. Puis Lisa se retourne et lui prend les mains, le visage, les épaules, comme si elle comptait les morceaux.

**Lisa :** Tu n’as rien ? Tu es sûre ? Redis-le-moi.

**Elodie :** Je n’ai rien. Mais toi… Lisa, ton arc.

[[geste: aube-lisa-arc, aube-veine]]

Une veine noire court dans le bois, fine comme un cheveu. Lisa la frotte du pouce. Elle ne part pas.

[[geste: aube-veine-fin]]

**Lisa :** Il tire encore. Je m’en inquiéterai quand on aura retrouvé Clem.
[[fin]]

[[si: cerf=doux]]
[[geste: aube-saigne]]

Le bandage d’Elodie s’est rouvert. Elle ne s’en rend compte qu’en voyant ses doigts rouges.
[[fin]]

[[geste: e-releve-g]]

**Elodie :** Tu l’as vu, toi aussi ?

[[si: faille=seule]]
[[geste: l-colere]]
[[fin]]

**Lisa :** Vu qui ?
`,
  vers: 'carrefour'
});

// ---------- Scène 6. Le carrefour ----------
ETAPE({
  id: 'carrefour', titre: 'Le carrefour', decor: 'carrefour', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: carr-elodie-entre, carr-lisa-entre]]

Au matin, les traces se séparent. Les bottes descendent vers le sud. L’herbe noire descend d’en haut, passe derrière elles et file droit vers Combe-aux-Hêtres.

[[geste: l-debout-g]]

**Lisa :** Ils ont une nuit d’avance, et ils sont à pied. On peut le rattraper avant la frontière.

[[geste: e-yeux-g]]

Elodie regarde de l’autre côté. Sous ses pieds, elle sent encore ce poids, très loin. Il est plus haut. Et il pousse.

[[geste: l-montre]]

**Lisa :** Elo ? C’est par là.

[[geste: e-montre-g, l-debout-g]]

**Elodie :** Et l’herbe, elle va par là. Chez moi. Chez papa et maman.
`,
  choix: [
    { texte: 'Remonter l’herbe noire, pour protéger ses parents', retient: { route: 'ombre' }, vers: 'route-ombre',
      note: 'J’ai choisi l’herbe noire, pour ma mère, pour mon père, pour le village. Lisa est partie chercher Clem sans moi. On ne s’était jamais quittées comme ça.' },
    { texte: 'Suivre les bottes, pour sauver Clem', retient: { route: 'bottes' }, vers: 'route-bottes',
      note: 'J’ai choisi Clem. Dans notre dos, l’herbe noire continue d’avancer. Je n’ai pas dit à Lisa à quelle vitesse.' }
  ]
});
ETAPE({
  id: 'route-ombre', titre: 'Le carrefour', decor: 'carrefour', persos: ['Elodie', 'Lisa'],
  corps: `
[[musique: adieu]]

[[geste: carr-elodie, carr-lisa]]

Elodie ne bouge pas.

**Elodie :** Le premier brin noir, on l’a trouvé où ?

[[geste: l-larmes-g]]

Lisa ne répond pas tout de suite. Elle a déjà compris.

**Lisa :** Après le gros hêtre.

[[geste: e-baisse-g]]

**Elodie :** Presque chez moi. Elle ne vient pas de chez nous, Lisa. Elle y va.

[[geste: carr-maison]]

Elle voit la maison. Son père près du feu, sa mère avec ses bêtes. Et la terre qui s’ouvre sous la table, sans un bruit, pendant qu’ils dorment.

[[geste: carr-maison-fin, e-inquiete, l-debout-g]]

**Elodie :** Papa marche avec une canne, Lisa. Si ça s’ouvre là-bas, il ne courra pas. Et ma mère ne partira jamais sans ses bêtes.

[[si: depart=dit]]
**Elodie :** Il est resté debout devant la porte jusqu’à ce qu’on disparaisse. Je ne veux pas que ce soit la dernière image que j’ai de lui.
[[sinon]]
**Elodie :** Je leur ai laissé un mot. « Je reviens vite. Ne vous inquiétez pas. » S’il leur arrive quelque chose, c’est tout ce que je leur aurai dit.
[[fin]]

[[si: vu-camp-tente]]
**Elodie :** Des soldats ont vécu neuf jours à côté de cette herbe, et ils se sont enfuis. Mes parents, eux, ne savent même pas qu’il faut fuir.
[[fin]]

[[si: vu-camp-feu]]
**Elodie :** « Si leurs villages apprenaient ce qui pousse sous leurs pieds. » C’est de chez moi qu’ils parlaient.
[[fin]]

[[si: vu-camp-cages]]
**Elodie :** Ils avaient trois cages, et ils ont été dépassés. Maman a tout un ranch. Qu’est-ce qu’elle fera, toute seule, quand ça touchera ses bêtes ?
[[fin]]

[[si: vu-camp-lisiere]]
**Elodie :** Trois pas par nuit, et puis vingt. Combien de nuits avant qu’elle arrive à notre porte ?
[[fin]]

[[geste: l-montre-g]]

**Lisa :** Alors on les prévient. On rentre, on les fait partir, et après on va chercher Clem.

[[geste: e-debout]]

**Elodie :** Partir où ? Et tous les autres ? Ça ne s’arrêtera pas parce qu’on a vidé une maison. Il faut que je trouve d’où ça vient. Je suis la seule à pouvoir refermer ces choses.

[[geste: l-compte]]

Lisa regarde le chemin du sud. Elle a passé la nuit à compter les heures, les pas, les cols.

[[geste: l-debout-g]]

**Lisa :** S’ils passent la frontière, je ne le retrouverai pas. J’y ai réfléchi toute la nuit, Elo. J’ai tout retourné dans ma tête. C’est aujourd’hui, ou c’est fini.

**Elodie :** Pour eux aussi, c’est peut-être aujourd’hui.

Elles se regardent. Chacune attend que l’autre se trompe. Aucune ne se trompe.

[[si: baume=donne]]
**Lisa :** Hier, tu as vidé le pot pour un cerf. Je n’ai rien dit. Mais je n’ai pensé qu’à Clem, et à ce qu’on ferait s’il était blessé.
[[fin]]

[[si: faille=seule]]
**Lisa :** Cette nuit, je t’ai tenu la tête en attendant que tu respires. Et tu me demandes de te laisser recommencer, sans personne ?
[[sinon]]
**Lisa :** Cette nuit, il a fallu qu’on soit deux. S’il y en a une autre là-haut, qui tiendra les bords ?
[[fin]]

[[si: aveu=peur]]
**Lisa :** Tu m’as dit que tu avais peur de ne pas savoir t’arrêter. Je t’ai promis de te parler.

**Elodie :** Alors viens avec moi.

[[geste: l-larmes-g]]

**Lisa :** Et à Clem, qui lui parle ?
[[sinon]]
**Lisa :** Tu m’as dit que tout allait bien. J’ai fait semblant de te croire, et depuis, je ne pense qu’à ça. Dis-moi au moins comment je te laisse.

[[geste: e-baisse]]

C’est le moment de le lui dire. Elodie le sait. Elle regarde ses bottes.
[[fin]]

[[geste: carr-lisa-avance, carr-elodie-recule]]

**Lisa :** Et s’il meurt pendant que tu suis de l’herbe ?

[[geste: e-crie, l-debout-g]]

**Elodie :** Et si mes parents meurent pendant que je cherche ton cousin ?

[[musique]]

[[geste: e-grand]]

Le silence du Bosquet revient d’un coup.

**Lisa :** Mon cousin.

[[geste: l-larmes-g]]

Elle le dit tout bas.

**Lisa :** Il s’appelle Clem. Tu le connais depuis toujours.

[[geste: e-inquiete]]

**Elodie :** Ce n’est pas ce que je voulais dire.

[[geste: l-debout-g]]

**Lisa :** Tes parents aussi, je les connais depuis toujours. Tu crois que je n’ai pas peur pour eux ? J’ai peur pour tout le monde, Elo. Tout le temps. Mais je n’ai que deux jambes.

[[geste: e-baisse]]

Elodie voudrait dire oui. Elle voit la canne de son père, posée contre la table.

**Lisa :** Je l’ai déjà laissé partir seul une fois. Si je le laisse encore, je ne pourrai plus jamais me regarder.

[[geste: e-debout]]

**Elodie :** Moi non plus. Si je ne remonte pas.

[[musique: adieu]]

Voilà. Il n’y a plus rien à ajouter, et c’est bien le pire.

[[si: a-baume]]
[[geste: carr-elodie-pot]]

**Elodie :** Prends au moins le baume. Pour lui.

[[geste: carr-lisa-pot]]

**Lisa :** Garde-le. Moi, je ne serai pas là pour te soigner.
[[fin]]

[[geste: carr-elodie-attend, carr-lisa-trois-pas, carr-lisa-col]]

Lisa s’éloigne. Trois pas. Puis elle revient, les yeux pleins de larmes, et elle remet le col d’Elodie bien droit. Même en colère, elle ne sait pas faire autrement.

**Lisa :** Tu mangeras quelque chose. Et tu ne dormiras pas à même le sol.

**Elodie :** Lisa…

[[geste: l-larmes-g]]

**Lisa :** Ne dis rien. Si tu dis quelque chose, je reste.

[[geste: carr-lisa-part]]

Elle marche vite, le dos très droit. Elodie ouvre la bouche. Un mot, et Lisa fera demi-tour. Et Clem sera seul.

[[geste: e-baisse]]

Alors elle ne l’appelle pas.

[[si: aveu=peur]]
[[geste: carr-lisa-fleche, carr-fleche, e-yeux]]

Juste avant le tournant, Lisa s’arrête. Elle plante une flèche dans un tronc, bien visible. Quand elles étaient petites, ça voulait dire : *je suis passée par là, rejoins-moi.*
[[sinon]]
[[geste: carr-lisa-tourne, carr-elodie-cherche]]

Lisa passe le tournant. Quand elles étaient petites, elle laissait toujours une flèche dans un tronc, pour qu’Elodie la retrouve. Elodie cherche longtemps. Il n’y a pas de flèche.
[[fin]]
`,
  vers: 'montee'
});
ETAPE({
  id: 'montee', titre: 'Vers les hauts', decor: 'montee', persos: ['Elodie'],
  corps: `
[[geste: montee-entre]]

À cette heure-ci, à la maison, le pain est encore chaud. Elodie se tourne vers les hauts. Pour la première fois depuis longtemps, personne ne marche à côté d’elle.

[[geste: montee-part]]

Elle marche quand même.
`,
  vers: 'fin-ombre'
});
ETAPE({ id: 'fin-ombre', titre: 'Fin du chapitre 1', decor: 'montee', persos: [], fin: true, texte: 'Elodie suit l’ombre. Cette route s’écrira plus tard. En attendant, « Changer le dernier choix » ramène au carrefour, et l’autre route continue au chapitre 2.' });
ETAPE({
  id: 'route-bottes', titre: 'Le carrefour', decor: 'carrefour', persos: ['Elodie', 'Lisa'],
  corps: `
[[musique: ensemble]]

[[geste: bottes-elodie, bottes-lisa]]

**Elodie :** On va chercher Clem.

[[geste: l-larmes-g]]

Lisa avait déjà préparé ses arguments. On les voit tous lui rester dans la gorge.

[[geste: l-debout-g]]

**Lisa :** Tu es sûre ? Et l’herbe ? Elle va droit chez tes parents.

**Elodie :** Papa a tenu trois hivers face à une armée. Il tiendra bien face à de l’herbe.

[[geste: e-yeux]]

Elle essaie de sourire, et Lisa voit bien qu’elle essaie.

[[si: faille=seule]]
**Lisa :** Je suis toujours en colère contre toi.

[[geste: e-baisse]]

**Elodie :** Je sais.

**Lisa :** Mais merci.
[[sinon]]
[[geste: bottes-elodie-main, bottes-lisa-main]]

Lisa ne dit pas merci. Elle lui prend la main et la serre très fort, comme avant de sauter dans la rivière.
[[fin]]

[[geste: bottes-lisa-part, bottes-elodie-part]]

Elles descendent vers le sud. Elodie se retourne une seule fois.

[[musique]]

[[geste: bottes-brins, e-baisse-g]]

Au pied du vieux hêtre, l’herbe était verte quand elles sont arrivées. Elle ne l’est plus.

[[geste: l-crie-g]]

**Lisa :** Tu viens ?

[[geste: bottes-lisa-sort, bottes-elodie-sort]]

**Elodie :** J’arrive.
`,
  vers: 'fin-bottes'
});
ETAPE({ id: 'fin-bottes', titre: 'Fin du chapitre 1', decor: 'carrefour', persos: [], fin: true, vers: 'crete', texte: 'Elodie suit les soldats.' });
