// Prologue de l'aventure d'Elodie : « La lisière ». DIALOGUES PROVISOIRES (Claude, 27/12/2026), à réécrire par Théo.
//
// Comment modifier le texte : chaque ETAPE a un « corps ». Une ligne vide sépare deux écrans.
//   **Lisa :** bonjour            -> Lisa parle
//   une phrase sans nom           -> le récit
//   [[decor: maison]]             -> change l'image de fond (liste DECORS ci-dessous)
//   [[persos: Elodie, Lisa]]      -> qui est à l'écran ; [[persos: ]] pour personne
//   [[film: attaque-loup]]        -> lance une scène animée (liste FILMS de donnees/lieux.js)
//   [[si: loup=sauve]] … [[sinon]] … [[fin]]  -> ce passage n'apparaît que si le joueur a fait ce choix
// À la fin d'une étape : « choix » (le joueur décide), « carte » (il se promène) ou « vers » (on enchaîne).
// Un choix peut retenir quelque chose (retient) et écrire une ligne dans le cahier d'Elodie (note).

AVENTURE({
  id: 'prologue', titre: 'La lisière', sousTitre: 'L’aventure d’Elodie · prologue', statut: 'Dialogues provisoires', debut: 'matin',
  persos: {
    'Elodie':    { img: 'plateforme/img/persos/elodie-f2.png' },
    'Lisa':      { img: 'plateforme/img/persos/lisa-f2.png' },
    'Christine': { img: 'plateforme/img/persos/mere-elodie.png' },
    'Son père':  { img: 'plateforme/img/persos/pere-elodie.png' },
    'L’aubergiste':  { img: 'plateforme/img/persos/aubergiste.png' },
    'Le scieur':     { img: 'plateforme/img/persos/scieur.png' },
    'Le marchand':   { img: 'plateforme/img/persos/marchand.png' },
    'La lavandière': { img: 'plateforme/img/persos/lavandiere.png' }
  },
  // cadre = [point visé en largeur %, en hauteur %, grossissement]
  // Décor tiré d'une scène animée : film = la scène, boucle = [première, dernière image] montrée en attendant,
  // bas = rangée à garder au-dessus du dialogue, dedans = personnages déjà dessinés, places = où poser les autres [x, sol].
  // [[film: …]] se joue alors directement dans ce décor.
  decors: {
    'buche-avant': { film: 'elodie-bois', boucle: [0, 27], bas: 136, dedans: ['Elodie'], image: 'plateforme/img/aventure/clairiere.png', cadre: [50, 60, 1] },
    'buche-apres': { film: 'elodie-bois', boucle: [385, 405], bas: 158, dedans: ['Elodie'], places: { Christine: [252, 142] }, image: 'plateforme/img/aventure/clairiere.png', cadre: [50, 60, 1] },
    'loup-avant':  { film: 'attaque-loup', boucle: [0, 0], bas: 170, dedans: ['Elodie'], image: 'plateforme/img/aventure/foret.png', cadre: [50, 50, 1] },
    'loup-face':   { film: 'attaque-loup', boucle: [420, 428], bas: 176, dedans: ['Elodie', 'Lisa'], image: 'plateforme/img/aventure/foret.png', cadre: [50, 50, 1] },
    maison:       { image: 'plateforme/img/interieurs/maison-elodie-rdc.png', cadre: [90, 0, 2.1] },
    'maison-soir':{ image: 'plateforme/img/interieurs/maison-elodie-rdc.png', cadre: [90, 0, 2.1], lumiere: 'nuit' },
    clairiere:    { image: 'plateforme/img/aventure/clairiere.png', cadre: [50, 60, 1] },
    'clairiere-soir': { image: 'plateforme/img/aventure/clairiere.png', cadre: [50, 60, 1], lumiere: 'soir' },
    'clairiere-aube': { image: 'plateforme/img/aventure/clairiere.png', cadre: [50, 60, 1], lumiere: 'aube' },
    village:      { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [50, 50, 1] },
    auberge:      { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [45, 36, 3] },
    scierie:      { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [23, 18, 3] },
    halle:        { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [70, 45, 3] },
    lavoir:       { image: 'plateforme/img/lieux/combe-aux-hetres.png', animee: 'plateforme/img/lieux/combe-aux-hetres-animee.webp', cadre: [26, 78, 3] },
    foret:        { image: 'plateforme/img/aventure/foret.png', cadre: [50, 50, 1] },
    'foret-aube': { image: 'plateforme/img/aventure/foret.png', cadre: [50, 50, 1], lumiere: 'aube' },
    'loup-soigne':{ image: 'plateforme/img/aventure/loup-soigne.png', cadre: [50, 50, 1] },
    'loup-abattu':{ image: 'plateforme/img/aventure/loup-abattu.png', cadre: [50, 50, 1] }
  }
});

// ---------- 1. Le matin ----------
ETAPE({
  id: 'matin', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Christine', 'Son père'],
  corps: `
Combe-aux-Hêtres, un matin de printemps. Le feu a tenu toute la nuit, et la maison sent le pain chaud.

Devant la cheminée, le père d’Elodie fait glisser une pierre sur le fil d’une hache. Sa canne est posée contre le fauteuil, assez près pour qu’il n’ait pas à la demander.

**Son père :** Dix-huit ans de paix, qu’ils disent. Moi, j’affûte quand même.

**Christine :** Dix-huit ans que tu me réveilles avec cette pierre.

Christine est à genoux près du panier. Le levraut qu’elle a ramené du ranch tremble sous son bandage.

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
  id: 'matin-pere', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Son père'],
  corps: `
Elodie s’assoit sur le tabouret et tient le manche bien droit. La pierre passe, repasse. Son père ne regarde pas la lame, il l’écoute.

**Son père :** Tu entends ? Quand elle chante, elle est prête.

**Elodie :** Prête pour quoi ? C’est pour du bois.

**Son père :** C’est toujours pour du bois. Jusqu’au jour où quelqu’un arrive par la lisière.

Il teste le fil du pouce, puis lui rend la hache.

**Son père :** Une lame prête, ça évite souvent de s’en servir. Retiens au moins ça de ton vieux père.
`,
  vers: 'buche'
});
ETAPE({
  id: 'matin-mere', titre: 'Le matin', decor: 'maison', persos: ['Elodie', 'Christine'],
  corps: `
Elodie s’agenouille et glisse ses mains sous le levraut. Elle sent son cœur battre, si vite qu’on ne peut pas compter.

**Christine :** Ne serre pas. Respire. Moins vite que lui.

**Elodie :** Et ça suffit ?

**Christine :** Une bête blessée ne sait pas que tu veux l’aider. Il faut que ton corps le lui dise avant tes mains.

Peu à peu, le petit animal cesse de trembler. Christine termine son nœud sans un mot, puis pose un instant sa main sur celle de sa fille.

**Christine :** Voilà. Tu vois, tu n’as pas eu besoin de force.
`,
  vers: 'buche'
});

// ---------- 2. La bûche ----------
ETAPE({
  id: 'buche', titre: 'La bûche', decor: 'buche-avant', persos: ['Elodie'],
  corps: `
Derrière la maison, il ne reste qu’une bûche. La plus grosse, la plus noueuse. Celle que tout le monde a laissée pour plus tard.

**Elodie :** À nous deux.

[[film: elodie-bois]]

[[decor: buche-apres]]

Le silence revient d’un coup. Les deux moitiés de la bûche sont couchées dans l’herbe, et la terre est fendue tout autour de la souche.

Elodie regarde ses mains. Il y a eu cette lumière verte, et puis autre chose : pendant un instant, la hache a pesé aussi lourd qu’un arbre. Et pourtant, elle l’a levée.

[[persos: Elodie, Christine]]

**Christine :** Elo ? Les assiettes ont tremblé. Tout va bien ?
`,
  choix: [
    { texte: 'Lui raconter ce qui s’est passé', retient: { magie: 'dite' }, vers: 'buche-dite',
      note: 'La terre m’a répondu. J’en ai parlé à maman, et elle m’a montré comment poser mes pieds.' },
    { texte: '« Ce n’est rien, elle était coriace »', retient: { magie: 'cachee' }, vers: 'buche-cachee',
      note: 'La terre m’a répondu. Je n’en ai parlé à personne. Je ne saurais même pas quoi dire.' }
  ]
});
ETAPE({
  id: 'buche-dite', titre: 'La bûche', decor: 'buche-apres', persos: ['Elodie', 'Christine'],
  corps: `
**Elodie :** La hache est devenue lourde. Vraiment lourde. Et il y avait de la lumière dans le fer.

Christine s’accroupit et pose sa paume sur la terre fendue. Elle reste ainsi un moment.

**Christine :** Beaucoup de gens ont un peu de Terre dans les mains. Toi, tu en as plus qu’un peu.

**Elodie :** C’est grave ?

**Christine :** C’est fatigant, surtout. Si ça revient, plante tes pieds et laisse le poids descendre. Ne le garde pas dans tes bras. D’accord ?

**Elodie :** D’accord. Tu le diras à papa ?

**Christine :** Tu le lui diras toi-même. Quand tu voudras.
`,
  vers: 'village'
});
ETAPE({
  id: 'buche-cachee', titre: 'La bûche', decor: 'buche-apres', persos: ['Elodie', 'Christine'],
  corps: `
**Elodie :** Ce n’est rien. Elle était coriace, c’est tout.

Christine regarde la terre fendue, puis les mains de sa fille. Elle ouvre la bouche et la referme.

**Christine :** Si tu le dis. Pense à boire un peu d’eau.

[[persos: Elodie]]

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
L’aubergiste compte les bûches en silence, puis baisse la voix.

**L’aubergiste :** J’ai eu deux chasseurs, avant-hier. Pas d’ici. Ils ont payé d’avance et ils n’ont rien raconté.

**Elodie :** Des chasseurs qui ne se vantent pas ?

**L’aubergiste :** Et qui repartent sans une seule peau sur le dos. Regarde ce qu’ils ont fait à mon plancher.

Près de la porte, le bois est marqué. Trois petits trous en triangle, à chaque pas.
`,
  vers: 'village'
});
ETAPE({
  id: 'scierie', titre: 'La scierie', decor: 'scierie', persos: ['Elodie', 'Le scieur'],
  note: 'À la scierie, un tronc avait le cœur noir et froid. Le scieur ne veut plus y toucher.',
  corps: `
La grande roue tourne, mais la scie est arrêtée. Le scieur montre un tronc ouvert en deux, un peu à l’écart des autres.

**Le scieur :** Trente ans de métier, et je n’ai jamais vu ça. Touche.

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
Sous la halle, un marchand de peaux range déjà son étal, à moitié vide.

**Le marchand :** Tu connais bien les gens de Roc-aux-Cerfs, toi. Tu as vu Clem ?

**Elodie :** Le cousin de Lisa ? Non. Il devait venir ?

**Le marchand :** Il y a deux jours, avec dix peaux déjà payées. En six ans, il n’a jamais eu une heure de retard.

Il hausse les épaules, mais il jette encore un coup d’œil vers le chemin des montagnes.
`,
  vers: 'village'
});
ETAPE({
  id: 'lavoir', titre: 'Le lavoir', decor: 'lavoir', persos: ['Elodie', 'La lavandière'],
  note: 'Au lavoir, une biche est venue boire au milieu des gens, sans peur. La vieille femme dit qu’elle ne les voyait pas.',
  corps: `
Au lavoir, une vieille femme essore un drap. Elle est seule, à une heure où elles sont d’ordinaire une dizaine.

**La lavandière :** Les autres ne veulent plus venir. À cause de la biche.

**Elodie :** Quelle biche ?

**La lavandière :** Elle est venue boire hier, là, entre nous. J’aurais pu la toucher. On se disait que c’était joli.

Elle tord son drap une dernière fois.

**La lavandière :** Et puis elle a levé la tête. Elle nous regardait, ma petite, mais elle ne nous voyait pas.
`,
  vers: 'village'
});

// ---------- 4. Le loup ----------
ETAPE({
  id: 'foret', titre: 'Le loup', decor: 'loup-avant', persos: ['Elodie'],
  corps: `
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
      note: 'J’ai baissé ma hache devant le grand loup, et il s’est couché. Il est au ranch de maman, maintenant.' }
  ]
});
ETAPE({
  id: 'loup-abattu', titre: 'Le loup', decor: 'loup-face', persos: ['Elodie', 'Lisa'],
  corps: `
**Elodie :** Tiens-le en joue. Je m’en occupe.

[[si: matin=pere]]
Le loup bondit. Elodie pivote, et la lame affûtée du matin passe sans effort. Un seul coup. Il n’a pas eu le temps de souffrir.
[[sinon]]
Le loup bondit. Elodie frappe, trop bas, puis frappe encore. Il faut trois coups. Lisa détourne les yeux au dernier.
[[fin]]

[[decor: loup-abattu]]

[[persos: ]]

La forêt est toujours aussi silencieuse.

**Lisa :** Tu as vu ses yeux ? Juste à la fin.

**Elodie :** Non.

Elle a vu. La colère était partie d’un seul coup, comme une bougie qu’on souffle. À la fin, ce n’était plus qu’un loup.

**Elodie :** On ne pouvait pas le laisser descendre au village.

**Lisa :** Je sais. Je n’ai rien dit.
`,
  vers: 'soir'
});
ETAPE({
  id: 'loup-sauve', titre: 'Le loup', decor: 'loup-face', persos: ['Elodie', 'Lisa'],
  corps: `
**Lisa :** Elo. Ramasse ta hache. Elo !

[[si: matin=mere]]
Elodie respire. Moins vite que lui. Elle fait un pas, les mains ouvertes, comme ce matin au-dessus du panier.
[[sinon]]
Elodie avance d’un pas, les mains vides. Elle ne sait pas du tout ce qu’elle fait. Le loup gronde plus fort.
[[fin]]

Il s’élance. Alors le poids revient. Il monte de la terre, il traverse Elodie, et le loup s’arrête net, comme si l’air s’était changé en eau.

[[si: magie=dite]]
Plante tes pieds. Laisse le poids descendre. Elodie entend la voix de sa mère, et elle laisse faire. Le loup plie les pattes, doucement, et se couche.
[[sinon]]
Elodie serre les dents et garde tout dans ses bras. Le loup se couche. Elle tombe à genoux juste après lui, le nez en sang.
[[fin]]

[[decor: loup-soigne]]

[[persos: ]]

[[si: magie=cachee]]
**Lisa :** Tu saignes ! C’était quoi, ça ? Depuis quand tu sais faire ça ?

**Elodie :** Depuis ce matin. Ne le dis à personne.
[[sinon]]
**Lisa :** C’était quoi, ça ? Depuis quand tu sais faire ça ?

**Elodie :** Depuis ce matin. Aide-moi, il faut retirer les flèches.
[[fin]]

Il leur faut un long moment, deux chemises et beaucoup de patience. Le loup les regarde faire. Il n’a plus du tout l’air en colère. Il a l’air de se demander où il est.

**Lisa :** Ta mère va nous tuer.

**Elodie :** Ma mère va lui trouver un nom.
`,
  vers: 'soir'
});

// ---------- 5. La nouvelle ----------
ETAPE({
  id: 'soir', titre: 'La nouvelle', decor: 'clairiere-soir', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: loup=sauve]]
Christine est venue avec la charrette. Elle n’a pas posé de question. Elle a parlé au loup tout bas, et il est monté.
[[fin]]

Le soir tombe derrière la maison. Lisa s’assoit sur le tronc couché. Pour la première fois de la journée, elle ne sourit pas.

**Elodie :** Tu n’as pas couru depuis Roc-aux-Cerfs pour me sauver d’un loup.

**Lisa :** Non. C’est Clem.

**Lisa :** Il est parti chasser il y a cinq jours, du côté de la frontière. Il devait rentrer le lendemain.

[[si: vu-halle]]
**Elodie :** Le marchand de peaux l’attendait. Il disait que ça ne lui ressemblait pas.

**Lisa :** Tu vois. Même lui l’a remarqué.
[[fin]]

**Lisa :** J’ai suivi ses traces. Elles s’arrêtent au milieu d’une clairière. Plus rien. Et autour, l’herbe est noire.

[[si: vu-scierie]]
**Elodie :** Noire, et froide ? Comme une pierre de cave ?

**Lisa :** Comment tu sais ça ?

**Elodie :** Il y a un arbre à la scierie. Il vient du Bosquet.
[[sinon]]
**Elodie :** Brûlée ?

**Lisa :** Non. Froide. Je n’ai pas réussi à garder la main dessus.
[[fin]]

[[si: vu-lavoir]]
Elodie repense à la biche du lavoir, celle qui regardait sans voir. Elle n’en dit rien. Pas tout de suite.
[[fin]]

**Lisa :** Et il y avait des empreintes. Des bottes. Pas les nôtres.

[[si: vu-auberge]]
**Elodie :** Trois clous en triangle ?

Lisa la fixe sans répondre. C’est une réponse.

**Elodie :** Deux hommes ont dormi à l’auberge. Ils se disaient chasseurs.
[[fin]]

**Lisa :** Je crois que ce sont des bottes d’Ardance, Elo.

Le mot reste entre elles un moment. On ne le prononce pas souvent, si près de la maison.

**Lisa :** J’ai fait prévenir mon oncle, à Haute-Roche. Le temps qu’il arrive, les traces auront disparu. L’herbe noire descend vers le Bosquet. J’y vais demain à l’aube.

**Elodie :** On y va demain à l’aube.

[[decor: maison-soir]]

[[persos: Elodie, Son père, Christine]]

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
  id: 'verite', titre: 'La nouvelle', decor: 'maison-soir', persos: ['Elodie', 'Son père', 'Christine'],
  corps: `
Elodie raconte tout. L’herbe noire. Clem. Les bottes. Au dernier mot, son père se lève, sans sa canne.

**Son père :** Montre-moi. Dessine-les.

Lisa trempe un doigt dans son verre et trace la semelle sur la table. Trois points, en triangle.

**Son père :** Infanterie d’Ardance. J’ai suivi ces clous pendant trois hivers. Je les reconnaîtrais dans le noir.

**Christine :** Assieds-toi. Ta jambe.

**Son père :** Ils ont signé. Ils ont signé, et ils sont chez nous.

Personne ne parle pendant un long moment. Le feu craque.

**Christine :** Tu vas y aller, de toute façon.

**Elodie :** Oui.

[[si: matin=pere]]
Son père ouvre le coffre du fond et en sort un couteau à manche de corne, usé par une autre main que la sienne.

**Son père :** Une lame prête. Tu te souviens ? Alors ramène-la-moi sans t’en être servie.
[[sinon]]
Christine pose devant elle un petit pot de baume, enveloppé dans un linge propre.

**Christine :** Pour ceux que tu trouveras. Bêtes ou gens. Et respire, Elo. Moins vite qu’eux.
[[fin]]
`,
  vers: 'depart'
});
ETAPE({
  id: 'silence', titre: 'La nouvelle', decor: 'maison-soir', persos: ['Elodie', 'Son père', 'Christine'],
  corps: `
**Elodie :** On est fatiguées, c’est tout. La journée a été longue.

Son père la regarde un peu trop longtemps, puis il reprend sa cuillère.

**Son père :** Elle l’a été pour tout le monde.

[[persos: Elodie]]

Bien avant l’aube, Elodie descend l’escalier, ses bottes à la main. La quatrième marche grince. Elle grince toujours.

Sur la table, elle laisse un mot. « Je reviens vite. Ne vous inquiétez pas. » Elle le relit, et le trouve idiot. Elle le laisse quand même.

[[si: matin=pere]]
Près de l’âtre, la pierre à affûter est posée bien en vue, sur un chiffon propre. Hier soir, elle n’y était pas.
[[sinon]]
Près de la porte, il y a un petit pot de baume, enveloppé dans un linge. Hier soir, il n’y était pas.
[[fin]]

Sous la porte de la chambre de ses parents, un filet de lumière s’éteint.
`,
  vers: 'depart'
});

// ---------- 6. Le départ ----------
ETAPE({
  id: 'depart', titre: 'Le départ', decor: 'clairiere-aube', persos: ['Elodie', 'Lisa'],
  corps: `
[[si: depart=dit]]
À l’aube, son père est debout devant la porte. Il ne fait pas de signe. Il reste là, bien droit, jusqu’à ce qu’elles aient passé le tas de bois.
[[sinon]]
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

Elles dépassent le gros hêtre. Aucune des deux ne le fait remarquer.

[[si: loup=sauve]]
Loin derrière, du côté du ranch, un loup hurle une fois. Pas de colère, cette fois. On dirait presque un au revoir.
[[sinon]]
Loin derrière, du côté du ranch, rien ne bouge. D’habitude, à cette heure, on entend les bêtes.
[[fin]]

Puis Elodie s’arrête. À ses pieds, entre deux racines, un brin d’herbe est noir.

Un peu plus loin, il y en a dix. Et derrière, le chemin qui descend vers le Bosquet.
`,
  vers: 'fin'
});
ETAPE({ id: 'fin', titre: 'Fin du prologue', decor: 'foret-aube', persos: [], fin: true });
