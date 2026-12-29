// Prologue de l'aventure d'Elodie : « La lisière ». Dialogues de Claude relus et corrigés par Théo (27/12/2026).
//
// Comment modifier le texte : chaque ETAPE a un « corps ». Une ligne vide sépare deux écrans.
//   **Lisa :** bonjour            -> Lisa parle
//   une phrase sans nom           -> le récit
//   [[decor: maison]]             -> change l'image de fond (liste DECORS ci-dessous)
//   [[persos: Elodie, Lisa]]      -> qui est à l'écran ; [[persos: ]] pour personne
//   [[film: attaque-loup]]        -> lance une scène animée (liste FILMS de donnees/lieux.js)
//   [[geste: christine-paume]]    -> un geste joué pendant l'écran suivant (liste dans gestes.js)
//   [[objet: +baume]]             -> Elodie reçoit un objet ; -bois : elle ne l'a plus ; hache=promise : sa description change
//   [[son: branche]]              -> un petit son avec l’écran suivant (liste dans outils/sons/sons.py)
//   [[si: loup=sauve]] … [[sinon]] … [[fin]]  -> ce passage n'apparaît que si le joueur a fait ce choix
// À la fin d'une étape : « choix » (le joueur décide), « carte » (il se promène) ou « vers » (on enchaîne).
// Un choix peut retenir quelque chose (retient) et écrire une ligne dans le cahier d'Elodie (note).

AVENTURE({
  id: 'prologue', nom: 'Prologue', titre: 'La lisière', debut: 'matin',
  // Inventaire : ce qu'Elodie possède ou reçoit. depart = ce qu'elle a déjà ; etats = une autre description, selon l'histoire.
  depart: ['cahier'],
  objets: {
    cahier: { nom: 'Le cahier d’Elodie', img: 'plateforme/img/aventure/objets/cahier.png',
      texte: 'Elle y note ses choix, le soir, en quelques lignes. Une feuille de hêtre séchée garde la page.', origine: 'À Elodie depuis toujours.' },
    hache: { nom: 'La hache d’Elodie', img: 'plateforme/img/aventure/objets/hache.png',
      texte: 'Une hache de bûcheronne au manche de hêtre. Elodie sait l’alourdir juste avant l’impact. Elle sert à fendre du bois.',
      etats: { affutee: 'Une hache de bûcheronne au manche de hêtre, affûtée ce matin avec son père. « Quand elle chante, elle est prête. »',
        promise: 'Affûtée une dernière fois par son père, avant le dîner. « Ramène-la-moi sans t’en être servie. »' }, origine: 'À Elodie. C’est son père qui l’affûte.' },
    bois: { nom: 'Du bois à livrer', img: 'plateforme/img/aventure/objets/bois.png',
      texte: 'Des bûches bien sèches, liées par une corde. On les attend au village.', origine: 'Fendu derrière la maison.' },
    baume: { nom: 'Le pot de baume', img: 'plateforme/img/aventure/objets/baume.png',
      texte: 'Un petit pot enveloppé dans un linge propre. Pour ceux qu’elle trouvera, bêtes ou gens.', origine: 'Donné par Christine.' },
    pierre: { nom: 'La pierre à affûter', img: 'plateforme/img/aventure/objets/pierre.png',
      texte: 'Creusée par des années d’usage. Elle garde une lame prête, et ça évite souvent de s’en servir.', origine: 'Laissée par son père, sans un mot.' }
  },
  persos: {
    'Elodie':    { img: 'plateforme/img/persos/elodie-f2.png', pied: 61 },
    'Lisa':      { img: 'plateforme/img/persos/lisa-f2.png?v=2', pied: 60 },
    'Christine': { img: 'plateforme/img/persos/mere-elodie.png', pied: 62 },
    'Son père':  { img: 'plateforme/img/persos/pere-elodie.png', pied: 62 },
    'L’aubergiste':  { img: 'plateforme/img/persos/aubergiste.png' },
    'Le scieur':     { img: 'plateforme/img/persos/scieur.png' },
    'Le marchand':   { img: 'plateforme/img/persos/marchand.png' },
    'La lavandière': { img: 'plateforme/img/persos/lavandiere.png' }
  },
  // cadre = [point visé en largeur %, en hauteur %, grossissement]
  // Décor tiré d'une scène animée : film = la scène, boucle = [première, dernière image] montrée en attendant,
  // bas = rangée à garder au-dessus du dialogue, dedans = personnages déjà dessinés, ensuite = scènes à charger d'avance, places = où poser les autres [x, sol].
  // Lieu où l'on pose les personnages : places, et planche = version animée (outils/aventure/decors_dialogue.py).
  // [[film: …]] se joue alors directement dans ce décor.
  // Courtes scènes propres à l'aventure (outils/aventure/diner.py) : ips = images par seconde, sol = planche avec son sol dessiné.
  films: {
    'diner-poing':  { planche: 'plateforme/films/diner-poing.webp?v=2', largeur: 224, hauteur: 110, sol: true, colonnes: 8, images: 26, ips: 12 },
    'diner-coffre': { planche: 'plateforme/films/diner-coffre.webp?v=2', largeur: 224, hauteur: 110, sol: true, colonnes: 8, images: 64, ips: 12 }
  },
  decors: {
    'buche-avant': { film: 'elodie-bois', boucle: [0, 27], bas: 136, dedans: ['Elodie'], image: 'plateforme/img/aventure/clairiere.png?v=2', cadre: [50, 60, 1] },
    'buche-apres': { film: 'elodie-bois', boucle: [385, 405], bas: 158, dedans: ['Elodie'], places: { Christine: [252, 142] }, image: 'plateforme/img/aventure/clairiere.png?v=2', cadre: [50, 60, 1] },
    'buche-seule': { image: 'plateforme/img/aventure/buche-seule.png?v=2', sol: true, sous: 89, taille: [288, 162], zone: [40, 260], bas: 158, places: { Elodie: [110, 131], Christine: [198, 143] }, cadre: [50, 60, 1] },
    'loup-avant':  { film: 'attaque-loup', boucle: [0, 0], bas: 170, dedans: ['Elodie'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] },
    'loup-face':   { film: 'attaque-loup', ensuite: ['loup-combat', 'loup-poids'], boucle: [420, 428], bas: 176, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] },
    // poses = un personnage dans une autre attitude (images = nombre d'images côte à côte) ; lieu = même endroit : on passe de l'un à l'autre en fondu léger, sans noir
    maison:       { lieu: 'maison', image: 'plateforme/img/aventure/salle.png', planche: 'plateforme/img/aventure/salle-animee.webp', cadre: [50, 50, 1], bas: 172,
                    zone: [58, 320], places: { Elodie: [76, 158], 'Son père': [260, 159], Christine: [299, 162] },
                    poses: { Elodie: { img: 'plateforme/img/aventure/elodie-sans-hache.png' }, 'Son père': { img: 'plateforme/img/aventure/pere-affute.png', images: 8 } } },
    // la même salle avant l'aube, et les parents couchés
    'salle-nuit': { lieu: 'maison', image: 'plateforme/img/aventure/salle-nuit.png', planche: 'plateforme/img/aventure/salle-nuit-animee.webp', cadre: [50, 50, 1], bas: 130, lumiere: 'nuit', zone: [0, 220], places: {} },
    // le dîner en gros plan (outils/aventure/diner.py) : tout le monde est déjà dessiné autour de la table ; sous = rangées de sol dessinées sous l'image, zone = colonnes à ne jamais couper, fond = image assombrie derrière, sur téléphone
    diner:          { lieu: 'diner', image: 'plateforme/img/aventure/diner.png?v=2', planche: 'plateforme/img/aventure/diner-animee.webp?v=2', taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    // entree = un geste joué une fois à l'arrivée, avant la boucle : il pose sa cuillère, il se lève, Lisa trace la semelle, Christine donne le pot
    'diner-calme': { lieu: 'diner', image: 'plateforme/img/aventure/diner-calme.png?v=2', planche: 'plateforme/img/aventure/diner-calme-animee.webp?v=2', entree: { planche: 'plateforme/films/diner-pose.webp?v=2', colonnes: 8, images: 32, ips: 8 }, taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'diner-leve': { lieu: 'diner', image: 'plateforme/img/aventure/diner-leve.png?v=2', planche: 'plateforme/img/aventure/diner-leve-animee.webp?v=2', entree: { planche: 'plateforme/films/diner-leve.webp?v=2', colonnes: 8, images: 32, ips: 8 }, taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'diner-trace':  { lieu: 'diner', image: 'plateforme/img/aventure/diner-trace.png?v=2', planche: 'plateforme/img/aventure/diner-trace-animee.webp?v=2', entree: { planche: 'plateforme/films/diner-trace.webp?v=2', colonnes: 8, images: 25, ips: 7 }, taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'diner-poing':{ lieu: 'diner', image: 'plateforme/img/aventure/diner-poing.png?v=2', planche: 'plateforme/img/aventure/diner-poing-animee.webp?v=2', taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'diner-hache':{ lieu: 'diner', image: 'plateforme/img/aventure/diner-hache.png?v=2', planche: 'plateforme/img/aventure/diner-hache-animee.webp?v=2', taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    // fixe = courte scène jouée sur place, sans bouger le cadre ; décrite dans « films » ci-dessous
    'avant-poing':  { lieu: 'diner', film: 'diner-poing', fixe: true, boucle: [0, 0], image: 'plateforme/img/aventure/diner-trace.png?v=2', zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'avant-coffre':  { lieu: 'diner', film: 'diner-coffre', fixe: true, boucle: [0, 0], image: 'plateforme/img/aventure/diner-poing.png?v=2', zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'diner-baume':  { lieu: 'diner', image: 'plateforme/img/aventure/diner-baume.png?v=2', planche: 'plateforme/img/aventure/diner-baume-animee.webp?v=2', entree: { planche: 'plateforme/films/diner-baume.webp?v=2', colonnes: 8, images: 17, ips: 8 }, taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie', 'Lisa', 'Christine', 'Son père'] },
    'aube-pierre':  { image: 'plateforme/img/aventure/aube-pierre.png', planche: 'plateforme/img/aventure/aube-pierre-animee.webp', taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie'] },
    'aube-baume':   { image: 'plateforme/img/aventure/aube-baume.png', planche: 'plateforme/img/aventure/aube-baume-animee.webp', taille: [224, 110], zone: [14, 210], sous: 74, fond: 'plateforme/img/aventure/salle.png', cadre: [50, 50, 1], bas: 114, dedans: ['Elodie'] },
    'clairiere-soir': { zone: [2, 264], image: 'plateforme/img/aventure/clairiere.png?v=2', sol: true, sous: 89, taille: [288, 162], cadre: [50, 60, 1], bas: 148, lumiere: 'soir', places: { Elodie: [130, 143], Lisa: [206, 138] } },
    charrette:    { image: 'plateforme/img/aventure/foret.png?v=2', sol: true, sous: 99, cadre: [50, 50, 1], bas: 170, lumiere: 'soir', zone: [6, 314], places: { Elodie: [26, 162], Christine: [66, 166] } },
    'clairiere-aube': { zone: [4, 270], image: 'plateforme/img/aventure/clairiere.png?v=2', sol: true, sous: 89, taille: [288, 162], cadre: [50, 60, 1], bas: 148, lumiere: 'aube', places: { Elodie: [172, 145], Lisa: [214, 142] } },
    village:      { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [50, 50, 1] },
    auberge:      { image: 'plateforme/img/aventure/auberge.png', planche: 'plateforme/img/aventure/auberge-animee.webp', cadre: [50, 50, 1], bas: 164, places: { Elodie: [98, 152], 'L’aubergiste': [214, 152] } },
    scierie:      { image: 'plateforme/img/aventure/scierie.png', planche: 'plateforme/img/aventure/scierie-animee.webp', cadre: [50, 50, 1], bas: 172, places: { Elodie: [84, 156], 'Le scieur': [240, 156] } },
    halle:        { image: 'plateforme/img/aventure/halle.png', planche: 'plateforme/img/aventure/halle-animee.webp', cadre: [50, 50, 1], bas: 166, places: { Elodie: [100, 158], 'Le marchand': [218, 156] } },
    lavoir:       { image: 'plateforme/img/aventure/lavoir.png', planche: 'plateforme/img/aventure/lavoir-animee.webp', cadre: [50, 50, 1], bas: 168, places: { Elodie: [96, 158], 'La lavandière': [228, 158] } },
    'foret-aube': { image: 'plateforme/img/aventure/foret.png?v=2', sol: true, sous: 99, cadre: [50, 50, 1], bas: 166, lumiere: 'aube', zone: [40, 320], places: { Elodie: [142, 153], Lisa: [96, 146] } },
    // les deux suites : suite = part de la dernière image de la scène d'avant, sans fondu
    'combat-avant': { film: 'loup-combat', suite: true, boucle: [0, 0], bas: 176, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] },
    'combat-apres': { film: 'loup-combat', boucle: [262, 290], bas: 172, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] },
    'poids-avant':  { film: 'loup-poids', suite: true, boucle: [0, 0], bas: 176, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] },
    'poids-apres':  { film: 'loup-poids', boucle: [388, 434], bas: 178, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png?v=2', cadre: [50, 50, 1] }
  }
});

// ---------- 1. Le matin ----------
ETAPE({
  id: 'matin', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Christine', 'Son père'],
  corps: `
[[geste: levraut-tremble]]

Combe-aux-Hêtres, un matin de printemps. Le feu a tenu toute la nuit, et la maison sent le pain et le café chauds.

Assis sur son tabouret, le père d’Elodie passe la pierre sur le fil d’une hache. Il n’a pas arrêté depuis l’aube.

**Son père :** Dix-huit ans de paix, qu’ils disent. Moi, j’affûte quand même.

**Christine :** Dix-huit ans que tu me réveilles avec cette pierre.

Christine serre contre elle un levraut ramené du ranch. Il tremble sous son bandage.

**Christine :** Elo, tu tombes bien. J’aurais besoin de deux mains de plus, il ne se laisse pas faire.

**Son père :** Moi aussi, j’en aurais besoin. C’est ta hache, après tout.
`,
  choix: [
    { texte: 'Tenir la hache pour son père', retient: { matin: 'pere' }, vers: 'matin-pere',
      note: 'Ce matin, j’ai aidé papa à affûter ma hache. Il dit qu’une lame prête évite souvent de s’en servir.' },
    { texte: 'Tenir le levraut pour sa mère', retient: { matin: 'mere' }, vers: 'matin-mere',
      note: 'Ce matin, j’ai aidé maman à soigner le levraut. Elle dit qu’il faut d’abord respirer moins vite que la bête.' }
  ]
});
ETAPE({
  id: 'matin-pere', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Christine', 'Son père'],
  corps: `
[[geste: levraut-tremble, elodie-vers-pere, elodie-tient-manche, pere-affute]]

Elodie s’approche et tient le manche bien droit. La pierre passe, repasse. Son père ne regarde pas la lame, il l’écoute.

**Son père :** Tu entends ? Quand elle chante, elle est prête.

**Elodie :** Prête pour quoi ? C’est pour du bois.

**Son père :** C’est toujours pour du bois. Jusqu’au jour où quelqu’un arrive par la lisière.

[[geste: pere-rend, elodie-reprend, elodie-epaule]]

[[objet: +hache, hache=affutee]]

Il teste le fil du pouce, puis lui rend la hache.

**Son père :** Une lame prête, ça évite souvent de s’en servir. Retiens au moins ça de ton vieux père.
`,
  vers: 'buche'
});
ETAPE({
  id: 'matin-mere', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Christine', 'Son père'],
  corps: `
[[geste: levraut-tremble, christine-approche, levraut-tremble, elodie-approche, elodie-mains]]

Elodie glisse ses mains sous le levraut. Elle sent son cœur battre, si vite qu’on ne peut pas compter.

**Christine :** Ne serre pas, ma puce. Respire. Moins vite que lui.

**Elodie :** Et ça suffit ?

**Christine :** Une bête blessée ne sait pas que tu veux l’aider. Il faut que ton corps le lui dise avant tes mains.

[[geste: levraut-calme]]

Peu à peu, le petit animal cesse de trembler. Christine termine son nœud sans un mot, puis pose un instant sa main sur celle de sa fille.

**Christine :** Voilà. Tu vois, tu n’as pas eu besoin de force.
`,
  vers: 'buche'
});

// ---------- 2. La bûche ----------
ETAPE({
  id: 'buche', titre: 'La bûche', decor: 'buche-avant', persos: ['Elodie'],
  corps: `
[[objet: +hache]]

Derrière la maison, il ne reste qu’une bûche. La plus grosse, la plus noueuse. Celle que tout le monde a laissée pour plus tard.

**Elodie :** À nous deux.

[[film: elodie-bois]]

[[decor: buche-apres]]

Le silence revient d’un coup. Les deux moitiés de la bûche sont couchées dans l’herbe, et la terre est fendue tout autour de la souche.

Alourdir une lame juste avant l’impact, Elodie le fait depuis ses douze ans. Un petit coup de pouce, rien de plus. Tout le village connaît sa façon de fendre le bois.

Mais elle n’avait presque rien demandé, cette fois. Et la hache est tombée comme un arbre entier.

[[persos: Elodie, Christine]]

[[geste: christine-accourt]]

**Christine :** Elo ? Les assiettes ont tremblé jusque dans la cuisine. C’était toi ?
`,
  choix: [
    { texte: 'Lui raconter ce qui s’est passé', retient: { magie: 'dite' }, vers: 'buche-dite',
      note: 'Ma magie a débordé ce matin. J’en ai parlé à maman, et elle m’a montré comment laisser descendre le poids.' },
    { texte: '« Ce n’est rien, elle était coriace »', retient: { magie: 'cachee' }, vers: 'buche-cachee',
      note: 'Ma magie a débordé ce matin. Je n’en ai parlé à personne. Je la connais depuis toujours, et je ne l’ai pas reconnue.' }
  ]
});
ETAPE({
  id: 'buche-dite', titre: 'La bûche', decor: 'buche-seule', persos: ['Elodie', 'Christine'],
  corps: `
[[geste: elodie-souche, christine-la]]

**Elodie :** J’ai alourdi la hache, comme d’habitude. Mais c’est venu tout seul. Dix fois trop fort. Comme si quelqu’un poussait avec moi.

[[geste: christine-paume]]

Christine s’accroupit et pose sa paume sur la terre fendue. Elle reste ainsi un moment.

**Christine :** Le sol est nerveux, depuis quelques jours. Les bêtes le sentent aussi. Elles dorment debout.

**Elodie :** Alors ça ne vient pas de moi ?

[[geste: christine-releve]]

**Christine :** La force est à toi. Je crois que tu en as toujours eu plus que tu ne le disais. Mais quelque chose l’a réveillée.

**Christine :** Si ça revient, plante tes pieds et laisse le poids descendre. Ne le garde pas dans tes bras. D’accord ?

**Elodie :** D’accord. Tu penses que je devrais en parler à Papa ?

[[objet: +bois]]

**Christine :** Tu le lui diras toi-même. Quand tu voudras.
`,
  vers: 'village'
});
ETAPE({
  id: 'buche-cachee', titre: 'La bûche', decor: 'buche-seule', persos: ['Elodie', 'Christine'],
  corps: `
[[geste: elodie-souche, christine-la]]

**Elodie :** Ce n’est rien. Elle était coriace, j’ai appuyé un peu fort.

[[geste: christine-hesite]]

Christine regarde la terre fendue, puis les mains de sa fille. Elle ouvre la bouche et la referme.

**Christine :** Un peu fort, hein… Bon. Pense à boire un peu d’eau.

[[geste: christine-repart, elodie-botte, terre-fissure]]

[[objet: +bois]]

Quand elle est partie, Elodie recouvre la fissure du bout de sa botte. Ses bras lui font mal jusqu’aux épaules.
`,
  vers: 'village'
});

// ---------- 3. Le village ----------
ETAPE({
  id: 'village', titre: 'Le village', decor: 'village', persos: [],
  carte: {
    combien: 2, vers: 'foret',
    invite: 'Elodie a du bois à livrer. Elle aura le temps de s’arrêter à deux endroits avant la fin de l’après-midi.',
    encore: 'Le soleil a tourné. Il reste le temps d’un dernier arrêt.',
    lieux: [
      { nom: 'L’auberge', zone: [39.2, 30.6, 13.4, 16.1], vers: 'auberge' },
      { nom: 'La scierie', zone: [19.9, 17.8, 11.8, 13], vers: 'scierie' },
      { nom: 'La halle du marché', zone: [62.7, 40, 10.6, 14.6], vers: 'halle' },
      { nom: 'Le lavoir', zone: [24.6, 67.2, 7.2, 8.6], vers: 'lavoir' }
    ]
  }
});
ETAPE({
  id: 'auberge', titre: 'L’auberge', decor: 'auberge', persos: ['Elodie', 'L’aubergiste'],
  note: 'À l’auberge, on parle de deux chasseurs venus d’ailleurs. Leurs semelles laissent trois clous en triangle.',
  corps: `
[[geste: pile-de-bois, aubergiste-compte]]

L’aubergiste compte les bûches en silence, puis baisse la voix.

**L’aubergiste :** J’ai eu deux chasseurs, avant-hier. Pas d’ici. Ils ont payé d’avance et ils n’ont rien raconté.

**Elodie :** Des chasseurs qui ne se vantent pas ?

[[geste: aubergiste-montre]]

**L’aubergiste :** Et qui repartent sans une seule peau sur le dos. Regarde ce qu’ils ont fait à mon plancher.

[[geste: souvenir-clous]]

Près de la porte, le bois est marqué. Trois petits trous en triangle, à chaque pas.
`,
  vers: 'village'
});
ETAPE({
  id: 'scierie', titre: 'La scierie', decor: 'scierie', persos: ['Elodie', 'Le scieur'],
  note: 'À la scierie, un tronc avait le cœur noir et froid. Le scieur ne veut plus y toucher.',
  corps: `
[[geste: scieur-montre]]

La grande roue tourne, mais la scie est arrêtée. Le scieur montre un tronc ouvert en deux, un peu à l’écart des autres.

[[geste: scieur-tete, elodie-touche]]

**Le scieur :** Trente ans de métier, et je n’ai jamais vu ça. Touche.

[[geste: elodie-froid, souffle-froid]]

Le cœur du bois est noir. Pas brûlé, pas pourri. Noir, et froid comme une pierre de cave.

**Elodie :** Il vient d’où ?

**Le scieur :** Du côté du Bosquet. L’arbre avait encore toutes ses feuilles.
`,
  vers: 'village'
});
ETAPE({
  id: 'halle', titre: 'La halle du marché', decor: 'halle', persos: ['Elodie', 'Le marchand'],
  note: 'À la halle, un marchand attend Clem, le cousin de Lisa. Il n’est pas venu, et ça ne lui ressemble pas.',
  corps: `
[[geste: marchand-range]]

Sous la halle, un marchand de peaux range déjà son étal, à moitié vide.

**Le marchand :** Tu connais bien les gens de Roc-aux-Cerfs, toi. Tu as vu Clem ?

**Elodie :** Le cousin de Lisa ? Non. Il devait venir ?

**Le marchand :** Il y a deux jours, avec dix peaux déjà payées. En six ans, il n’a jamais eu une heure de retard.

[[geste: marchand-hausse, marchand-guette]]

Il hausse les épaules, mais il jette encore un coup d’œil vers le chemin des montagnes.
`,
  vers: 'village'
});
ETAPE({
  id: 'lavoir', titre: 'Le lavoir', decor: 'lavoir', persos: ['Elodie', 'La lavandière'],
  note: 'Au lavoir, une biche est venue boire au milieu des gens, sans peur. La vieille femme dit qu’elle ne les voyait pas.',
  corps: `
[[geste: lavandiere-essore]]

Au lavoir, une vieille femme essore un drap. Elle est seule, à une heure où elles sont d’ordinaire une dizaine.

**La lavandière :** Les autres ne veulent plus venir. À cause de la biche.

**Elodie :** Quelle biche ?

[[geste: biche-boit]]

**La lavandière :** Elle est venue boire hier, là, entre nous. J’aurais pu la toucher. On se disait que c’était joli.

[[geste: lavandiere-dernier]]

Elle tord son drap une dernière fois.

[[geste: biche-regarde]]

**La lavandière :** Et puis elle a levé la tête. Elle nous regardait, ma petite, mais elle ne nous voyait pas.
`,
  vers: 'village'
});

// ---------- 4. Le loup ----------
ETAPE({
  id: 'foret', titre: 'Le loup', decor: 'loup-avant', persos: ['Elodie'],
  corps: `
[[objet: -bois]]

Pour rentrer, Elodie coupe par la forêt. C’est le chemin le plus court. Elle le connaît par cœur.

Au bout d’un moment, elle remarque ce qui la dérange. Il n’y a plus un seul oiseau.

[[film: attaque-loup]]

[[decor: loup-face]]

[[persos: Elodie, Lisa]]

Le loup rugit, mais il ne saute pas. Trois flèches lui barrent le flanc. Ses pattes tremblent.

**Lisa :** Il est blessé. Il va charger ou tomber, je ne sais pas lequel des deux. Elo, qu’est-ce qu’on fait ?
`,
  choix: [
    { texte: 'L’abattre, avant qu’il ne blesse quelqu’un', retient: { loup: 'abattu' }, vers: 'loup-abattu',
      note: 'J’ai tué le grand loup. Le village dormira mieux. Moi, je ne sais pas.' },
    { texte: 'Baisser sa hache et tenter de le sauver', retient: { loup: 'sauve' }, vers: 'loup-sauve',
      note: 'J’ai voulu arrêter le grand loup sans le tuer. Ma magie l’a écrasé au sol, et je suis tombée aussi. Lisa l’a soigné. Il est au ranch de maman, maintenant.' }
  ]
});
ETAPE({
  id: 'loup-abattu', titre: 'Le loup', decor: 'loup-face', persos: ['Elodie', 'Lisa'],
  corps: `
**Elodie :** Tiens-le en joue. Je m’en occupe.

[[decor: combat-avant]]

[[film: loup-combat]]

[[decor: combat-apres]]

[[si: matin=pere]]
La lame affûtée du matin est passée sans effort. Il n’a pas eu le temps de souffrir.
[[sinon]]
La lame a accroché, au dernier coup. Elodie pense à la pierre que son père passait dessus, ce matin.
[[fin]]

La forêt est toujours aussi silencieuse.

**Lisa :** Tu as vu ses yeux ? Juste à la fin.

**Elodie :** Non.

[[geste: oeil-du-loup]]

Elle a vu. La colère était partie d’un seul coup, comme une bougie qu’on souffle. À la fin, ce n’était plus qu’un loup.

[[geste: souvenir-fin]]

**Elodie :** On ne pouvait pas le laisser descendre au village.

**Lisa :** Je sais. Je n’ai rien dit.
`,
  vers: 'soir'
});
ETAPE({
  id: 'loup-sauve', titre: 'Le loup', decor: 'loup-face', persos: ['Elodie', 'Lisa'],
  corps: `
**Lisa :** Elo ? Qu’est-ce que tu fais ?

[[si: matin=mere]]
Elodie respire. Moins vite que lui, comme ce matin au-dessus du panier.
[[sinon]]
Elodie ne sait pas du tout ce qu’elle va faire. Elle sait seulement ce qu’elle ne veut pas faire.
[[fin]]

[[decor: poids-avant]]

[[film: loup-poids]]

[[decor: poids-apres]]

Quand Elodie rouvre les yeux, la lumière a changé. Les flèches sont posées dans l’herbe. Lisa finit de nouer une bande de tissu autour du loup.

**Lisa :** Ne te lève pas trop vite.

**Elodie :** Il respire ?

**Lisa :** Il dort. Comme toi, il y a une minute. Il me fallait quelque chose à faire de mes mains, alors je l’ai soigné.

**Lisa :** Je t’ai vue alourdir des haches et des seaux, Elo. Jamais un loup.

[[si: magie=dite]]
**Elodie :** Moi non plus. Depuis ce matin, ça déborde. J’ai planté mes pieds, comme ma mère me l’a montré. Ça n’a pas suffi.
[[sinon]]
**Elodie :** Moi non plus. Depuis ce matin, ça déborde. Ne le dis à personne.

**Lisa :** Elo, tu es tombée d’un coup. J’ai cru que tu ne te relèverais pas.
[[fin]]

Le loup soupire dans son sommeil. Il n’a plus du tout l’air en colère.

**Lisa :** Qu’est-ce qu’on va bien pouvoir dire à ta mère ?

**Elodie :** On l’a trouvé comme ça et on s’est dit qu’on ne pouvait pas le laisser comme ça.
`,
  vers: 'soir'
});

// ---------- 5. La nouvelle ----------
ETAPE({
  id: 'soir', titre: 'La nouvelle', decor: 'clairiere-soir', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: loup=sauve]]
[[decor: charrette]]

[[persos: Elodie, Christine]]

[[geste: charrette, elodie-attend, christine-parle-loup, christine-regarde-elodie, loup-dort, loup-reveil, loup-monte]]

Christine est venue avec la charrette. Elle n’a pas posé de question. Elle a parlé au loup tout bas jusqu’à ce qu’il se réveille, et il est monté. Puis elle a regardé Elodie, plus longtemps que lui.

[[decor: clairiere-soir]]

[[persos: Elodie, Lisa]]
[[fin]]

[[geste: lisa-s-assoit, lisa-assise]]

Le soir tombe derrière la maison. Lisa s’assoit sur le tronc couché. Pour la première fois de la journée, elle ne sourit pas.

**Elodie :** Tu n’as pas couru depuis Roc-aux-Cerfs pour me sauver d’un loup.

[[geste: lisa-tete-basse]]

**Lisa :** Non. C’est Clem, mon cousin.

[[geste: lisa-raconte]]

**Lisa :** Il est parti chasser il y a cinq jours, du côté de la frontière. Il devait rentrer le lendemain.

[[si: vu-halle]]
**Elodie :** Le marchand de peaux l’attendait. Il disait que ça ne lui ressemblait pas.

**Lisa :** Tu vois. Même lui l’a remarqué.
[[fin]]

[[geste: lisa-raconte, souvenir-traces]]

**Lisa :** J’ai suivi ses traces. Elles s’arrêtent au milieu d’une clairière. Plus rien. Et autour, l’herbe est noire.

[[si: vu-scierie]]
[[geste: souvenir-herbe]]

**Elodie :** Noire, et froide ? Comme une pierre de cave ?

**Lisa :** Comment tu sais ça ?

**Elodie :** Il y a un arbre à la scierie. Il vient du Bosquet.
[[sinon]]
[[geste: souvenir-herbe]]

**Elodie :** Brûlée ?

**Lisa :** Non. Froide. Je n’ai pas réussi à garder la main dessus.
[[fin]]

[[si: vu-lavoir]]
[[geste: souvenir-biche]]

Elodie repense à la biche du lavoir, celle qui regardait sans voir. Elle n’en dit rien. Pas tout de suite.
[[fin]]

[[geste: lisa-raconte, souvenir-bottes]]

**Lisa :** Et il y avait des empreintes. Des bottes. Pas les nôtres.

[[si: vu-auberge]]
**Elodie :** Trois clous en triangle ?

Lisa la fixe sans répondre. C’est une réponse.

**Elodie :** Deux hommes ont dormi à l’auberge. Ils se disaient chasseurs.
[[fin]]

[[geste: souvenir-fin, lisa-tete-basse]]

**Lisa :** Je crois que ce sont des bottes d’Ardance, Elo.

Le mot reste entre elles un moment. On ne le prononce pas souvent, si près de la maison.

[[geste: lisa-raconte]]

**Lisa :** J’ai fait prévenir mon oncle, à Haute-Roche. Le temps qu’il arrive, les traces auront disparu. L’herbe noire descend vers le Bosquet. J’y vais demain à l’aube.

**Elodie :** On y va demain à l’aube.

[[decor: diner-calme]]

[[persos: Elodie, Lisa, Christine, Son père]]

Au dîner, Lisa mange pour deux et parle pour quatre. De tout, sauf de Clem. Le père d’Elodie finit par poser sa cuillère.

[[si: loup=sauve]]
**Son père :** Un loup à la maison. Et maintenant, vous deux qui vous taisez. Qu’est-ce qui se passe ?
[[sinon]]
**Christine :** On m’a dit, pour le loup.

**Elodie :** Il allait descendre au village.

**Christine :** Je ne te reproche rien. J’aurais juste voulu le voir avant.

**Son père :** Laisse-la. Elle a fait ce qu’il fallait. Mais il y a autre chose, pas vrai ?
[[fin]]
`,
  choix: [
    { texte: 'Dire toute la vérité', retient: { depart: 'dit' }, vers: 'verite',
      note: 'J’ai tout dit à mes parents : Clem, l’herbe noire, les bottes. Papa a reconnu les clous.' },
    { texte: 'Ne rien dire et partir avant l’aube', retient: { depart: 'tu' }, vers: 'silence',
      note: 'Je suis partie sans rien dire. J’ai laissé un mot sur la table. Il est trop court.' }
  ]
});
ETAPE({
  id: 'verite', titre: 'La nouvelle', decor: 'diner-leve', persos: ['Elodie', 'Lisa', 'Christine', 'Son père'],
  corps: `
Elodie raconte tout. L’herbe noire. Clem. Les bottes. Au dernier mot, son père se lève, sans sa canne.

**Son père :** Montre-moi. Dessine-les.

[[decor: diner-trace]]

Lisa trempe un doigt dans son verre et trace la semelle sur la table. Trois points, en triangle.

**Son père :** Infanterie d’Ardance. J’ai suivi ces clous pendant trois hivers. Je les reconnaîtrais dans le noir.

**Christine :** Assieds-toi. Ta jambe.

[[decor: avant-poing]]

[[film: diner-poing]]

[[decor: diner-poing]]

**Son père :** Ils ont signé. Ils ont signé, et ils sont chez nous !!!

*Lisa a glissé sa main sous la table. Je n’ai pas besoin de regarder pour le savoir.*

Personne ne parle pendant un long moment. Le feu craque.

**Christine :** Tu vas y aller, de toute façon.

**Elodie :** Oui.

[[si: matin=pere]]
Son père ne répond pas. Il prend sa canne et s’en va ouvrir le coffre du fond.

[[decor: avant-coffre]]

[[film: diner-coffre]]

[[decor: diner-hache]]

[[objet: +hache, hache=promise]]

C’est la hache d’Elodie. Il l’a affûtée une dernière fois, avant le dîner.

**Son père :** Une lame prête. Tu te souviens ? Alors ramène-la-moi sans t’en être servie.
[[sinon]]
[[decor: diner-baume]]

[[objet: +baume]]

Christine pose devant elle un petit pot de baume, enveloppé dans un linge propre.

**Christine :** Pour ceux que tu trouveras. Bêtes ou gens. Et respire, Elo. Moins vite qu’eux.
[[fin]]
`,
  vers: 'depart'
});
ETAPE({
  id: 'silence', titre: 'La nouvelle', decor: 'diner-calme', persos: ['Elodie', 'Lisa', 'Christine', 'Son père'],
  corps: `
**Elodie :** On est fatiguées, c’est tout. La journée a été longue.

[[decor: diner]]

Son père la regarde un peu trop longtemps, puis il reprend sa cuillère.

**Son père :** Elle l’a été pour tout le monde.

[[decor: salle-nuit]]

[[persos: Elodie]]

[[geste: elodie-descend, elodie-continue, marche-grince]]

Bien avant l’aube, Elodie descend l’escalier, ses bottes à la main. La quatrième marche grince. Elle grince toujours.

[[si: matin=pere]]
[[decor: aube-pierre]]
[[sinon]]
[[decor: aube-baume]]
[[fin]]

[[geste: filet-allume]]

Sur la table, elle laisse un mot. « Je reviens vite. Ne vous inquiétez pas. » Elle le relit, et le trouve idiot. Elle le laisse quand même.

[[si: matin=pere]]
[[objet: +pierre]]

Près de l’âtre, la pierre à affûter est posée bien en vue, sur un chiffon propre. Hier soir, elle n’y était pas.
[[sinon]]
[[objet: +baume]]

Près de la porte, il y a un petit pot de baume, enveloppé dans un linge. Hier soir, il n’y était pas.
[[fin]]

[[geste: filet-eteint]]

Sous la porte de la chambre de ses parents, un filet de lumière s’éteint.
`,
  vers: 'depart'
});

// ---------- 6. Le départ ----------
ETAPE({
  id: 'depart', titre: 'Le départ', decor: 'clairiere-aube', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: depart=dit]]
[[persos: Elodie, Lisa, Son père]]

[[geste: pere-veille, elodie-part, elodie-attend-lisa, lisa-part]]

À l’aube, son père est debout devant la porte. Il ne fait pas de signe. Il reste là, bien droit, jusqu’à ce qu’elles aient passé le tas de bois.
[[sinon]]
[[geste: elodie-part, elodie-attend-lisa, lisa-part]]

À l’aube, la maison dort. Ou elle fait très bien semblant.
[[fin]]

**Lisa :** Tu te souviens, quand on jouait à partir pour toujours ?

**Elodie :** On allait jusqu’au gros hêtre et on rentrait goûter.

**Lisa :** Tu avais toujours peur que ta mère s’inquiète.

[[si: depart=dit]]
**Elodie :** Elle s’inquiète. Mais elle sait où je suis.
[[sinon]]
**Elodie :** Tais-toi et marche.
[[fin]]

[[decor: foret-aube]]

[[persos: Elodie, Lisa]]

[[geste: elodie-foret, elodie-debout, lisa-foret]]

Elles dépassent le gros hêtre. Aucune des deux ne le fait remarquer.

[[si: loup=sauve]]
[[geste: souvenir-hurle]]

Loin derrière, du côté du ranch, un loup hurle une fois. Pas de colère, cette fois. On dirait presque un au revoir.
[[sinon]]
[[geste: souvenir-ranch]]

Loin derrière, du côté du ranch, rien ne bouge. D’habitude, à cette heure, on entend les bêtes.
[[fin]]

[[geste: souvenir-fin, elodie-s-arrete, elodie-baisse-yeux, brin-noir]]

Puis Elodie s’arrête. À ses pieds, entre deux racines, un brin d’herbe est noir.

[[geste: elodie-genou, dix-brins]]

Un peu plus loin, il y en a dix. Et derrière, le chemin qui descend vers le Bosquet.
`,
  vers: 'fin'
});
ETAPE({ id: 'fin', titre: 'Fin du prologue', decor: 'foret-aube', persos: [], fin: true, vers: 'seuil' });
