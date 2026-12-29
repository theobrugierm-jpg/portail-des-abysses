// Chapitre 2 de l'aventure d'Elodie : « Sur les traces de Clem », scènes 1 à 3 (la crête, le gué, le duel). Dialogues relus et corrigés par Théo.
// Même mode d'emploi que prologue.js et chapitre-1.js. En plus :
//   [[si: cerf=doux et hache=posee]]   -> les deux à la fois ;  [[si: non baume=donne]] -> le contraire ;  [[si: calme]] -> « animations réduites »
//   décor « tourne » : la scène dessinée se joue une fois pendant qu'on lit, puis tourne en boucle sur sa fin
// Scènes dessinées : chapitre-2-films.js (liste), outils/aventure/films_chapitre_2.py (fabrication). Suite : chapitre-2-suite.js.

const FILMS_2 = {}, DECORS_2 = {};
// Où se passe chaque scène, et les colonnes à ne jamais couper. La première ligne qui correspond au nom l'emporte.
const LIEUX_2 = [
  [/^gros-main/, 'gue', 'main', [0, 320]], [/^gros-carte/, 'infirmerie', 'carte', [0, 320]], [/^gros-carnet/, 'infirmerie', 'carnet', [0, 320]],
  [/^duel/, 'clairiere', 'clairiere', [40, 420]], [/^c-feu/, 'nuit', 'nuit', [70, 365]], [/^(c|arrivee)-.*blesse|^c-repit/, 'clairiere', 'clairiere', [-44, 372]], [/^(c|arrivee)-/, 'clairiere', 'clairiere', [5, 395]],
  [/^g-/, 'gue', 'gue', [100, 410]],
  [/^f-sortie/, 'porte', 'porte', [130, 310]], [/^f-(borne|drapeau|pied)/, 'porte', 'porte', [85, 275]], [/^f-fuite/, 'couloir', 'couloir', [0, 320]],
  [/^f-betes/, 'cages', 'cages', [-56, 415]], [/^f-(appel|libere|gland)/, 'cages', 'cages', [-90, 345]], [/^f-carnet-cherche/, 'infirmerie', 'infirmerie', [20, 350]], [/^f-/, 'infirmerie', 'infirmerie', [50, 350]],
  [/^a-(poignet|deux-mains)/, 'soir', 'poignet', [-60, 360]], [/^a-combe/, 'combe', 'combe', [-60, 400]], [/^a-vue/, 'soir', 'crete-soir', [20, 330]],
  [/^a-(repos|montre|cloche)/, 'soir', 'crete-soir', [90, 350]], [/^a-noue/, 'rive', 'rive', [-64, 400]], [/^a-/, 'rive', 'rive', [-48, 400]]
];
const INTACTES_2 = /^(gros-|a-(poignet|deux-mains|combe))/;      // sans Lisa en pied : les autres planches ont été refaites le 29/12/2026 (Lisa de cendre), adresse neuve pour que le navigateur ne ressorte pas l'ancienne
// Trois décors par scène : « nom » la joue pendant qu'on lit ; « nom-la » reprend directement sa boucle ; « nom-film » attend que [[film: c2-nom]] la joue sans texte.
for (const [nom, [images, a, b, ips, tranche]] of Object.entries(SCENES_2)) {
  const [, lieu, image, zone] = LIEUX_2.find(([motif]) => motif.test(nom)), film = 'c2-' + nom;
  FILMS_2[film] = { planche: `plateforme/films/${film}${tranche ? '-#' : ''}.webp${!INTACTES_2.test(nom) ? '?v=4' : nom === 'a-combe' ? '?v=2' : ''}`, largeur: 560, hauteur: 204, sous: 104, sol: true, colonnes: 16, images, ips, tranche };
  const base = { ...LIEU_, sol: true, lieu: 'c2-' + lieu, fixe: true, film, image: `plateforme/img/aventure/c2-${image}.png?v=2`, zone, places: {}, ralenti: nom.startsWith('gros') ? 8 : 0 };
  DECORS_2[nom] = { ...base, tourne: true, boucle: [a, b] };
  DECORS_2[nom + '-la'] = { ...base, tourne: true, debut: a, boucle: [a, b] };
  DECORS_2[nom + '-film'] = { ...base, boucle: [0, 0], jusque: a };
}

for (const n of ['a-combe', 'a-combe-la', 'a-combe-film']) DECORS_2[n].etroit = [-60, 260];      // fenêtre presque carrée : la place et la halle suffisent
// Le bon dessin selon le bras (valide, blessé) et la hache (posée, gardée). « condition » s'ajoute aux autres : un [[si]] ne peut pas en contenir un autre.
const selon_ = (faire, condition) => [['blesse', 'cerf=doux'], ['valide', 'non cerf=doux']].flatMap(([bras, si1]) => [['posee', 'hache=posee'], ['gardee', 'non hache=posee']].map(([hache, si2]) =>
  `[[si: ${[si1, si2, condition].filter(Boolean).join(' et ')}]]\n\n${faire(bras + '-' + hache)}\n\n[[fin]]`)).join('\n\n');
const quatre_ = (nom, suite = '', condition) => selon_(v => `[[decor: ${nom}-${v}${suite}]]`, condition);
const quatreFilms_ = nom => selon_(v => `[[decor: ${nom}-${v}-film]]\n\n[[film: c2-${nom}-${v}]]`);
const jouer_ = nom => `[[decor: ${nom}-film]]\n\n[[film: c2-${nom}]]`;

AVENTURE({
  id: 'chapitre-2', nom: 'Chapitre 2', titre: 'Sur les traces de Clem',
  films: FILMS_2,
  decors: {
    ...DECORS_2,
    'c2-crete': lieu_('c2-crete', { Elodie: [108, 178], Lisa: [168, 178] }, { zone: [30, 330], bas: 186, dedans: ['Le scieur'] }),
    'c2-gue': lieu_('c2-gue', { Elodie: [8, 160], Lisa: [40, 163] }, { zone: [-60, 370] }),
    'c2-gue-apres': lieu_('c2-gue-apres', { Elodie: [328, 168], Lisa: [288, 171] }, { lieu: 'c2-gue', zone: [100, 410] })
  },
  objets: {
    carnet: { nom: 'Le carnet du médecin', img: 'plateforme/img/aventure/objets/carnet.png',
      texte: 'Vingt-deux jours de notes serrées. Des lignes noires, et un cercle blanc qu’elles contournent.', origine: 'Pris au fort, dans le tiroir du bas.' },
    gland: { nom: 'Le gland du Sporien', img: 'plateforme/img/aventure/objets/gland.png',
      texte: 'Il est tiède. Quand on le serre, on croit sentir des pas, très loin sous la terre.', origine: 'Donné par le petit être au chapeau.' },
    'livre-tobie': { nom: 'Le livre de Tobie', img: 'plateforme/img/aventure/objets/livre-tobie.png',
      texte: 'L’histoire d’un vieil homme et de la mer. Un fil rouge marque la page. « Vous me direz si ça finit bien. »', origine: 'Prêté par Tobie, à l’aube.' }
  },
  persos: {}
});

const SCIEUR_ = { qui: 'Le scieur', img: 'scieur-hache', pas: [0, 1, 2, 3], cadence: 7, vitesse: 52, boucle: [4, 5], ips: 3, lent: .4, vers: -1 };
const ANE_ = { qui: 'ane', img: 'ane', pas: [0, 1, 2, 3, 4, 5, 6, 7], cadence: 11, vitesse: 52, boucle: [8, 9, 8, 9, 10, 9, 8, 11], ips: 3, lent: .6, vers: -1, ombre: 24 };
// de pierre en pierre : un petit bond à chaque fois
const PIERRES_ = [[8, 160], [40, 163], [71, 160], [103, 164], [135, 161], [168, 165], [199, 161], [230, 164]];
const bond_ = (qui, n, plus) => ({ ...pose_(qui, 'debout'), pas: [3, 4], cadence: 5, a: PIERRES_[n], t: 420, saut: 9, ...plus });
GESTES({
  // ---------- 1. La crête ----------
  'cr-lisa-entre': va_('Lisa', [168, 178], 'debout', 1, { de: ['gauche', 178] }),
  'cr-elodie-entre': va_('Elodie', [108, 178], 'debout', 1, { de: ['gauche', 178], retrait: 74, vitesse: 50 }),
  'cr-lisa-la': reprend_('Lisa', [168, 178]),
  'cr-elodie-la': reprend_('Elodie', [108, 178]),
  'cr-bottes': souvenir_('bottes-creuses', [5, 6], { de: [246, 6], suite: [0, 0, 1, 2, 3, 4], ips: 3, attente: 500 }),
  'cr-bottes-fin': souvenir_('bottes-creuses', [6], { sort: true }),
  'cr-scieur-entre': { ...SCIEUR_, de: ['droite', 176], a: [236, 176] },
  'cr-ane-entre': { ...ANE_, de: ['droite', 174], retrait: 56, a: [294, 174] },
  'cr-scieur-parle': { ...SCIEUR_, suite: [6, 7, 6], ips: 4 },
  'cr-scieur-nord': { ...SCIEUR_, suite: [4, 4, 4], ips: 3 },
  'cr-scieur-lache': { ...SCIEUR_, suite: [6, 7], boucle: [8, 9], ips: 5 },
  'cr-hache-tombe': { ...OBJET_, qui: 'hache', img: 'hache-sol', de: [214, 178], cote: [72, 72], ancre: [36, 36], z: -20, attente: 380, fond: 120 },
  'cr-scieur-part': { ...SCIEUR_, par: [[206, 194], [120, 196]], a: ['gauche', 190], vitesse: 74, cadence: 10, pas: [10, 11, 12, 13], attente: 900, sort: true },
  'cr-ane-part': { ...ANE_, par: [[262, 194], [150, 197]], a: ['gauche', 190], vitesse: 70, cadence: 14, attente: 1000, sort: true },
  'cr-scieur-passe': { ...SCIEUR_, de: ['droite', 194], a: [214, 194] },
  'cr-ane-passe': { ...ANE_, de: ['droite', 193], retrait: 56, a: [272, 193] },
  'cr-scieur-salue': { ...SCIEUR_, suite: [14, 15, 15, 15, 15, 14], ips: 4 },
  'cr-scieur-s-eloigne': { ...SCIEUR_, par: [[90, 196]], a: ['gauche', 188], vitesse: 34, sort: true },
  'cr-ane-s-eloigne': { ...ANE_, par: [[150, 196]], a: ['gauche', 188], vitesse: 34, attente: 300, sort: true },

  // ---------- 2. Le gué ----------
  'gue-lisa-entre': va_('Lisa', [2, 164], 'debout', 1, { de: ['gauche', 164], retrait: -30 }),
  'gue-elodie-entre': va_('Elodie', [-32, 166], 'debout', 1, { de: ['gauche', 166], retrait: 20 }),
  'gue-lisa-la': reprend_('Lisa', [2, 164]),
  'gue-elodie-la': reprend_('Elodie', [-32, 166]),
  'gue-lisa-regarde': { ...pose_('Lisa', 'debout'), boucle: [0, 1] },
  ...Object.fromEntries(PIERRES_.map((_, n) => [`gue-lisa-${n}`, bond_('Lisa', n, { attente: n ? 90 : 0 })])),
  ...Object.fromEntries(PIERRES_.map((_, n) => [`gue-elodie-${n}`, bond_('Elodie', n, { attente: n ? 190 : 700 })])),
  'gue-elodie-milieu': { ...pose_('Elodie', 'inquiete'), de: PIERRES_[4] },
  'gue-lisa-loin': { ...pose_('Lisa', 'debout'), de: PIERRES_[7] },
  'gue-lisa-col': { ...pose_('Lisa', 'nue-parle'), de: [292, 171] },
  'gue-elodie-col': { ...pose_('Elodie', 'baisse', -1), de: [328, 168] },
  'gue-arc': { ...OBJET_, qui: 'arc', img: 'arc-sol', de: [364, 168], cote: [70, 40], ancre: [35, 30], z: -20 },
  'gue-arc-repris': { ...OBJET_, qui: 'arc', img: 'arc-sol', cote: [70, 40], ancre: [35, 30], attente: 700, sort: true },
  'gue-lisa-arc': va_('Lisa', [364, 175], 'arc', -1),
  'gue-pot': { ...pose_('Elodie', 'pot', -1) }
});

// ---------- Scène 1. La crête ----------
ETAPE({
  id: 'crete', titre: 'La crête', decor: 'c2-crete', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: cr-lisa-entre, cr-elodie-entre]]

[[si: faille=ensemble]]
Lisa marche devant et se retourne tous les vingt pas. Elle ne vérifie pas le chemin. Elle vérifie Elodie.

*À la faille, elle a tenu les bords avec moi. Depuis, elle me regarde comme un pont dont elle aurait entendu craquer une planche.*
[[sinon]]
Lisa marche devant depuis le carrefour. Elle n’a rien dit. Elle a juste ralenti, deux fois, quand Elodie ne suivait plus.

*À la faille, je l’ai repoussée pour finir sans elle. Je croyais la protéger. Elle ne m’en reparle pas, et c’est pire que si elle criait.*
[[fin]]

[[geste: cr-lisa-la, cr-elodie-la]]

**Lisa :** Regarde comme c’est profond. Ils portent quelqu’un.

[[geste: l-genou, cr-bottes]]

**Lisa :** Deux devant, deux derrière, et ils posent souvent leur charge. À ce rythme, on peut les rattraper avant la nuit.

**Elodie :** Ce n’est pas Clem. On a vu sa semelle au camp, il marchait tout seul.

[[geste: cr-bottes-fin]]

**Lisa :** Je sais. Je me le répète depuis ce matin, et puis je regarde ces empreintes, et je recommence à avoir peur.

[[geste: l-debout-g]]

Elle se relève, et son regard passe par-dessus l’épaule d’Elodie.

[[geste: l-montre-g]]

**Lisa :** Elo. Retourne-toi.

[[geste: e-grand-g]]

D’ici, on ne voit pas des brins d’herbe. On voit une ombre, sans rien au-dessus pour la faire.

[[geste: l-debout-g]]

**Lisa :** C’est là qu’on était ce matin. C’était encore vert, Elo. Dis-moi que c’était encore vert.

[[geste: e-baisse]]

Elle parle doucement, comme quelqu’un qui voudrait se tromper.

*Je l’ai vue avancer, moi. Je l’ai vue, et je suis partie vers le sud sans rien dire. Si je parle maintenant, Lisa voudra me renvoyer chez mes parents. Si je me tais, c’est moi qui décide pour eux.*
`,
  choix: [
    { texte: 'Avouer à quelle vitesse l’herbe avance', retient: { crete: 'dit' }, vers: 'crete-dit',
      note: 'J’ai dit à Lisa ce que j’avais vu au pied du hêtre. Elle n’a pas crié. Elle a cherché quoi faire.' },
    { texte: 'La protéger de la vérité', retient: { crete: 'cache' }, vers: 'crete-cache',
      note: 'J’ai dit à Lisa que ce n’était que l’ombre d’un nuage. Il n’y avait pas un nuage.' }
  ]
});
ETAPE({
  id: 'crete-dit', titre: 'La crête', decor: 'c2-crete', persos: ['Elodie', 'Lisa', 'Le scieur'],
  corps: `
[[geste: e-debout, l-debout-g]]

[[si: vu-camp-lisiere]]
**Elodie :** Trois pas par nuit, au début. La dernière nuit, vingt. Et ce matin, elle avançait encore, en plein jour.
[[sinon]]
**Elodie :** L’herbe était verte quand on est arrivées. Quand je me suis retournée, elle ne l’était plus. Ça a pris le temps de se décider.
[[fin]]

**Lisa :** Tu le savais au carrefour. Tu le savais, et tu m’as suivie sans me le dire.

[[geste: e-baisse]]

**Elodie :** Tu m’aurais renvoyée à la maison, et tu serais partie chercher Clem toute seule.

[[geste: l-colere-g]]

**Lisa :** Évidemment que je t’aurais renvoyée ! Tes parents dorment là-bas, Elo !

[[geste: l-bras-g]]

Sa voix résonne sur la roche. Elle ferme les yeux et recompte tout, depuis le début.

[[geste: l-debout-g, e-debout, cr-scieur-entre, cr-ane-entre]]

**Lisa :** On ne peut pas être aux deux endroits. Mais un message peut rentrer sans nous.

[[geste: l-debout]]

[[si: vu-scierie]]
**Le scieur :** La petite à la main froide. Je cherche des troncs sains. Je n’en trouve plus un seul.
[[sinon]]
**Le scieur :** Elodie ? Ta mère sait que tu es si loin ?
[[fin]]

[[geste: e-montre]]

**Elodie :** Rentrez au village. Ne marchez pas sur l’herbe noire, ne la touchez pas. Dites à mon père que ça vient, et que ça vient vite.

[[geste: cr-scieur-parle, e-debout]]

**Le scieur :** Il va me demander combien de temps.

[[geste: e-grand-g]]

Elodie regarde la tache. Elle n’a pas de chiffre à lui donner.

[[geste: e-crie]]

**Elodie :** Dites-lui que c’est imminent, il faut évacuer le ranch !

[[geste: e-inquiete, cr-scieur-lache, cr-hache-tombe, cr-scieur-part, cr-ane-part]]

Le scieur regarde à son tour vers le nord. Puis il laisse tomber sa hache dans l’herbe, pour aller plus vite.
`,
  vers: 'gue'
});
ETAPE({
  id: 'crete-cache', titre: 'La crête', decor: 'c2-crete', persos: ['Elodie', 'Lisa', 'Le scieur'],
  corps: `
[[geste: e-montre-g, l-debout-g]]

**Elodie :** C’est un nuage. Regarde, il bouge.

[[geste: e-yeux]]

Lisa lève la tête. Le ciel est bleu d’un bord à l’autre.

**Lisa :** Je ne vois pas de nuage, Elo.

[[geste: e-baisse]]

**Elodie :** Il est passé. Viens, on va perdre la piste.

*C’est sorti tout seul, et c’est ça qui me fait peur. Elle a déjà Clem à porter. Je me dis que je lui rends service.*

[[si: aveu=peur]]
[[geste: l-bras-g]]

**Lisa :** Hier soir, tu m’as dit la vérité, et je sais ce que ça t’a coûté. Alors je te le demande encore une fois : est-ce qu’il y a quelque chose que je dois savoir ?

[[geste: e-debout]]

**Elodie :** Il faut qu’on avance, Lisa.

[[geste: l-debout]]

Lisa hoche la tête. Elle sait.
[[sinon]]
[[geste: l-debout]]

**Lisa :** D’accord. Si tu le dis.

C’est exactement ce qu’elle a répondu la veille. Elodie aurait préféré qu’elle se fâche.
[[fin]]

[[geste: l-debout, e-debout, cr-scieur-passe, cr-ane-passe]]

**Lisa :** Bonne route !

[[geste: cr-scieur-salue, cr-scieur-s-eloigne, cr-ane-s-eloigne, e-baisse-g]]

Le scieur lève son chapeau. Elodie le regarde s’éloigner vers le nord, et elle se tait.

*Il suffirait que je l’appelle. Il rentre chez nous, il verra mon père avant moi. J’attends qu’il soit trop loin pour m’entendre, et je peux enfin me dire que c’est trop tard.*
`,
  vers: 'gue'
});

// ---------- Scène 2. Le gué ----------
ETAPE({
  id: 'gue', titre: 'Le gué', decor: 'c2-gue', persos: ['Elodie', 'Lisa'],
  corps: `
[[geste: gue-lisa-entre, gue-elodie-entre]]

**Elodie :** Tu te souviens de la rivière, chez toi ? Tu passais toujours la première.

[[geste: gue-lisa-la, gue-elodie-la, l-debout-g]]

**Lisa :** Tu avais peur. Tu restais plantée au bord, à regarder l’eau, et je me disais que si je passais, tu finirais par me suivre.

**Elodie :** Je n’avais pas peur. Je vérifiais juste la solidité des prises.

[[geste: gue-lisa-regarde]]

Lisa sourit presque. Puis elle regarde l’autre rive, et le sourire s’en va.

[[geste: gue-lisa-0, gue-lisa-1, gue-lisa-2]]

**Lisa :** Reste derrière moi. Pose tes pieds où je pose les miens, et ne regarde pas le courant.

[[geste: gue-lisa-3, gue-lisa-4, gue-lisa-5, gue-lisa-6, gue-lisa-7, gue-elodie-0, gue-elodie-1, gue-elodie-2, gue-elodie-3, gue-elodie-4, gue-elodie-milieu]]

Elodie s’arrête. Sous ses semelles, il n’y a que de l’eau, et des cailloux qui roulent.

*D’habitude, la terre est là, même quand je ne lui demande rien. C’est comme un bruit qu’on n’entend plus. Et là, il vient de s’arrêter.*

[[persos: ]]

${jouer_('g-sort')}

[[decor: g-sort-la]]

**Lisa :** Elo !

**Elodie :** Je n’ai pas d’appui, Lisa. Je n’ai rien sous les pieds !
`,
  vers: [['baume=donne', 'gue-cerf'], 'gue-lisa']
});
ETAPE({
  id: 'gue-cerf', titre: 'Le gué', decor: 'g-cerf-film', persos: [],
  corps: `
[[film: c2-g-cerf]]

[[decor: g-cerf-la]]

Le cerf reste au milieu de la rivière, l’eau jusqu’au poitrail. À son cou, là où était la plaie, le poil a repoussé tout blanc.

**Lisa :** Regarde son cou. Elo, c’est le cerf du Bosquet !

[[decor: g-approche]]

Il baisse la tête vers Elodie, assez près pour qu’elle sente son souffle.

*La dernière fois, son souffle était froid. Je lui ai donné le baume de maman sans savoir si ça servirait à quelque chose. Il est chaud, maintenant.*

**Elodie :** Merci, mon grand.

**Lisa :** Ta mère dirait qu’il a payé sa dette.

**Elodie :** Non. Elle dirait qu’il n’y en a jamais eu.
`,
  vers: 'duel-guet'
});
ETAPE({
  id: 'gue-lisa', titre: 'Le gué', decor: 'g-lisa-film', persos: [],
  corps: `
[[film: c2-g-lisa]]

[[decor: g-lisa-la]]

Lisa sort Elodie de l’eau par le col. Elle la secoue, elle la serre, elle ne sait plus laquelle des deux choses elle est en train de faire.

[[decor: c2-gue-apres]]

[[persos: Elodie, Lisa]]

[[geste: gue-lisa-col, gue-elodie-col, gue-arc]]

**Lisa :** Respire. Regarde-moi, et respire.

**Elodie :** Ça va, Lisa. Je n’ai rien.

[[geste: l-nue-poings]]

**Lisa :** Tu ne bougeais plus. Je t’ai attrapée par le col, et tu ne bougeais plus. Alors ne me dis pas que ça va.

[[geste: l-nue, e-inquiete-g]]

Elle cache sa main derrière son dos. Pas assez vite.

**Elodie :** Qu’est-ce que tu as à la main ? Montre-moi.

[[persos: ]]

[[decor: gros-main]]

**Lisa :** Je l’ai touché en le repoussant. C’est froid, mais ça ne fait pas mal.

[[decor: c2-gue-apres]]

[[persos: Elodie, Lisa]]

[[geste: l-nue, e-debout-g, gue-arc]]

**Elodie :** Tu m’avais dit de poser mes pieds où tu posais les tiens.

[[geste: l-nue-parle]]

**Lisa :** Elo…

[[geste: e-baisse-g]]

**Elodie :** J’ai glissé, et c’est toi qui l’as touché. C’est ma main qui devrait être noire.

[[geste: l-nue-poings]]

**Lisa :** Arrête.

[[geste: l-nue]]

[[si: a-baume]]
[[geste: gue-pot]]

Elodie sort le petit pot. Lisa referme les doigts dessus, de sa main valide.

[[geste: l-nue-parle]]

**Lisa :** Non. On ne sait pas dans quel état est Clem, et il n’y en a que pour une fois. Garde-le.

*Dans le Bosquet, j’ai laissé un cerf souffrir pour garder ce pot. Je pensais que quelqu’un en aurait plus besoin que lui. Je ne pensais pas à Lisa.*
[[fin]]

[[geste: gue-lisa-arc, gue-arc-repris, e-inquiete]]

Elle remet son gant et ramasse son arc. Elle ne dit pas qu’elle a du mal à le tenir.
`,
  vers: 'duel-guet'
});

// ---------- Scène 3. Le duel ----------
ETAPE({
  id: 'duel-guet', titre: 'La clairière', decor: 'c-guet', persos: [],
  corps: `
Les deux amies se couchent dans les fougères. Il n’y a qu’un soldat. Il tourne une page.

**Elodie :** Il est tout seul, et il lit.

**Lisa :** Il monte la garde. S’il se permet de lire, c’est qu’il est sûr de lui, et ça ne me rassure pas du tout.

**Lisa :** Je fais le tour par la rivière. Si Clem est derrière, je le trouve. Toi, tu lui parles, tu gagnes du temps, et tu ne te bats pas. Promets-le-moi.

**Elodie :** Je te promets.

[[decor: c-depart]]

[[si: matin=pere]]
*Un soldat d’Ardance, ça ne se rate pas deux fois.* Son père le disait en regardant sa canne.

*Papa n’a jamais parlé d’un soldat qui lit. Celui-là ne ressemble pas au monstre de ses histoires, et ça me gêne plus que s’il lui ressemblait.*
[[sinon]]
*Une bête qui garde a toujours quelque chose à garder.* Sa mère le disait des chiens.

*Celui-là garde un chemin, avec un livre sur les genoux. Je me demande ce qu’on lui a confié, et s’il sait pourquoi.*
[[fin]]
`,
  choix: [
    { texte: 'S’avancer les mains vides', retient: { mains: 'vides' }, vers: 'duel-vides',
      note: 'Je me suis avancée vers un soldat d’Ardance sans ma hache. Papa ne me le pardonnerait pas.' },
    { texte: 'S’avancer la hache levée', retient: { mains: 'hache' }, vers: 'duel-levee',
      note: 'J’ai marché vers lui la hache levée. Il s’est levé aussi. Je crois que ça l’a rendu triste.' }
  ]
});
ETAPE({
  id: 'duel-vides', titre: 'La clairière', decor: 'c-approche-vides-film', persos: [],
  corps: `
${jouer_('c-approche-vides')}

[[decor: c-vides]]

**Elodie :** Je ne viens pas me battre. Je voudrais vous parler.

**Tobie :** Tant mieux. J’étais au milieu d’un chapitre, ça me peinerait de ne pas pouvoir le finir.

[[decor: c-ferme]]

Il glisse un fil rouge entre deux pages et ferme le livre.

**Elodie :** Vous avez emmené un chasseur. Il s’appelle Clem. Je viens le chercher.

**Tobie :** Alors je suis désolé, et je le pense vraiment. J’ai donné ma parole que personne ne passerait.

**Elodie :** Et moi, j’ai donné la mienne qu’on le ramènerait.

${jouer_('c-ramasse')}

[[decor: c-ramasse-la]]

Elle ramasse sa hache. Il attend qu’elle l’ait bien en main.

*Il attend que je sois prête. Dans les histoires de papa, les soldats d’Ardance n’attendent jamais.*
`,
  vers: [['cerf=doux', 'duel-blesse'], 'duel-valide']
});
ETAPE({
  id: 'duel-levee', titre: 'La clairière', decor: 'c-approche-levee-film', persos: [],
  corps: `
${jouer_('c-approche-levee')}

[[decor: c-levee]]

**Tobie :** Vous pourriez au moins dire bonsoir, avant de lever ça sur quelqu’un.

**Elodie :** Où est-il ?

**Tobie :** De qui parlez-vous ?

**Elodie :** De Clem ! Vous le savez très bien. Dites-moi où il est !

*J’avais promis à Lisa de lui parler. Mais c’est la colère de mon père qui est sortie, et je ne sais pas comment la faire rentrer.*

${jouer_('c-tire')}

[[decor: c-tire-la]]

Il glisse un fil rouge entre deux pages, pose le livre à l’abri, et tire son épée. Dans cet ordre.

**Tobie :** J’ai donné ma parole que personne ne passerait.
`,
  vers: [['cerf=doux', 'duel-blesse'], 'duel-valide']
});
// « Arrêtez ça ! » est crié dans la scène animée ; il ne s'écrit que si les animations sont réduites.
const CRI_ = `[[si: calme]]
**La voix :** Arrêtez ça !
[[fin]]`, PANIER_ = `Le panier tombe. Des fleurs blanches roulent dans l’herbe brûlée.

Elodie et Tobie se regardent encore. Chacun attend que l’autre bouge le premier.

*Il a peur, lui aussi. Je ne l’avais pas vu, tant qu’on se battait.*`;
const HACHE_ = (poser, garder) => [
  { texte: poser, retient: { hache: 'posee' }, vers: 'retrouvailles', note: 'J’ai posé ma hache dans l’herbe, devant un soldat. Il a rangé son épée aussitôt. Il n’attendait que ça.' },
  { texte: garder, retient: { hache: 'gardee' }, vers: 'retrouvailles', note: 'J’ai gardé ma hache. Il a gardé son épée. On s’est assis au même feu comme ça.' }
];
ETAPE({
  id: 'duel-valide', titre: 'Le duel', decor: 'duel-valide-film', persos: [],
  corps: `
[[film: c2-duel-valide]]

${CRI_}

${jouer_('arrivee-valide')}

[[decor: c-fin-valide]]

${PANIER_}
`,
  choix: HACHE_('Poser la hache la première', 'La garder en main')
});
ETAPE({
  id: 'duel-blesse', titre: 'Le duel', decor: 'duel-blesse-film', persos: [],
  corps: `
[[film: c2-duel-blesse]]

${CRI_}

[[decor: c-repit]]

**Tobie :** Vous êtes blessée. Vous vous battez depuis le début avec un bras ouvert, et vous ne l’avez pas dit ?

**Elodie :** Vous auriez arrêté ?

**Tobie :** …

${jouer_('arrivee-blesse')}

[[decor: c-fin-blesse]]

${PANIER_}
`,
  choix: HACHE_('Laisser la hache dans l’herbe', 'La reprendre')
});
ETAPE({
  id: 'retrouvailles', titre: 'Les retrouvailles', decor: 'c-guet', persos: [],
  corps: `
${quatreFilms_('c-choix')}

${quatre_('c-course')}

Lisa court. Elle s’arrête à un pas de lui, comme s’il pouvait encore disparaître.

**Lisa :** Montre tes mains.

**Clem :** Je vais bien, Lisa. Regarde, je tiens debout.

**Lisa :** Je ne t’ai pas demandé comment tu allais.

${quatre_('c-mains')}

Il les ouvre. Elle les retourne l’une après l’autre et cherche la trace d’une corde. Il n’y en a pas.

*Cette corde, elle l’imagine depuis deux jours. Et maintenant qu’il n’y en a pas, elle a l’air encore plus perdue.*

**Lisa :** Tu pouvais partir. Depuis le début, tu pouvais partir.

**Clem :** Il y a un garçon, plus loin, que l’herbe est en train de prendre. Chaque fois que je me lève, il me demande si je reviens.

**Lisa :** Et moi, je me demandais si tu étais mort. Tu aurais pu laisser une encoche de plus, Clem. Une seule, pour me dire que tu restais.

${quatre_('c-baisse')}

Clem baisse les yeux.

*Je connais Lisa en colère. Là, ce n’est pas de la colère. Elle a eu peur pendant deux jours, et elle ne sait plus quoi en faire.*

[[si: hache=posee]]
Derrière eux, Tobie ramasse son épée et la range sans bruit.

**Tobie :** Il aurait pu partir tout à l’heure, pendant que je lisais. Je n’aurais pas couru très vite.
[[sinon]]
Derrière eux, Tobie n’a pas rangé son épée.

**Tobie :** Il a donné sa parole de rester, et je l’ai cru. Vous, je ne vous connais pas, et vous avez encore une hache à la main.
[[fin]]
`,
  vers: 'feu-partage'
});
