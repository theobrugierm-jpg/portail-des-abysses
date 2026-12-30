// Chapitre 2 de l'aventure d'Elodie, scènes 4 à 6 : le feu partagé, le fort, l'aube et la crête au soir. Dialogues relus et corrigés par Théo.
// Mode d'emploi et outils (quatre_, jouer_…) : chapitre-2.js.

// La version avec Tobie, s'il est venu
const avecTobie_ = (nom, suite = '') => `[[si: tobie=venu]]\n\n[[decor: ${nom}-tobie${suite}]]\n\n[[sinon]]\n\n[[decor: ${nom}${suite}]]\n\n[[fin]]`;

// ---------- Scène 4. Le feu partagé ----------
ETAPE({
  id: 'feu-partage', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-trie')}

Clem trie ses fleurs. Il a toujours fait ça, quand il ne sait pas par où commencer : il s’occupe les mains.

**Lisa :** La dernière chose que je t’ai dite, c’est d’y aller tout seul, si ça t’amusait. J’y pense depuis que tu es parti.

**Clem :** Et j’y suis allé tout seul. Je t’écoute toujours, c’est mon plus grand défaut.

${quatre_('c-feu-frappe')}

Elle le frappe à l’épaule. Puis elle laisse sa main là, et elle ne la retire plus.

Elle n’a pourtant pas quitté Tobie des yeux. Elle ne surveille pas son épée. Elle regarde son visage.

[[si: hache=posee]]
*Ma hache est restée dans l’herbe, loin de moi. Papa dirait que je suis folle. Je n’ai pourtant pas envie d’aller la reprendre.*
[[sinon]]
*J’ai gardé ma hache, il a gardé son épée. On partage le même feu, et chacun surveille les mains de l’autre.*
[[fin]]

[[si: cerf=doux et hache=posee]]
[[decor: c-feu-soin-blesse-posee]]
[[fin]]

[[si: cerf=doux et non hache=posee]]
[[decor: c-feu-soin-blesse-gardee]]
[[fin]]

[[si: cerf=doux]]
Clem fait signe à Elodie d’approcher. Il défait le bandage, regarde la plaie, et siffle entre ses dents.

**Clem :** C’est un cerf qui t’a fait ça ?

**Elodie :** Il avait mal, et je ne voulais pas le forcer.

**Clem :** Ils ont tous mal en ce moment. Tiens-toi tranquille, je serre.
[[fin]]

${quatre_('c-feu-main', '', 'non baume=donne')}

[[si: non baume=donne]]
Sous le gant de Lisa, il sent le froid. Son visage change.

**Clem :** Depuis quand tu as ça ?

**Lisa :** Depuis midi. C’est froid, mais ça ne fait pas mal. Ne me regarde pas comme ça.

**Clem :** Perrin disait la même chose, le premier jour.

*C’est pour moi qu’elle a mis la main sur cette bête. Elle ne le dit pas à Clem. Je crois qu’elle attend que je ne le dise pas non plus.*
[[fin]]
`,
  vers: 'feu-questions'
});
const QUESTIONS_ = {
  combien: 2, vers: 'feu-depart',
  invite: 'La lune se lève. Tobie dit qu’il faudra partir quand elle sera au-dessus des arbres. Ça laisse le temps de deux questions.',
  encore: 'La lune monte encore. Il reste le temps d’une question.',
  lieux: [
    { nom: 'Demander à Clem pourquoi il est resté', court: 'Clem', zone: [35, 55, 9, 19], vers: 'q-clem' },
    { nom: 'Demander ce qui arrive à Perrin', court: 'Les fleurs de Perrin', zone: [43, 74, 11, 13], vers: 'q-perrin' },
    { nom: 'Demander à Tobie ce qu’il fait là', court: 'Tobie', zone: [88, 47, 14, 32], vers: 'q-tobie' },
    { nom: 'Demander ce qu’ils savent de l’herbe noire', court: 'L’herbe et le feu', zone: [56, 66, 14, 21], vers: 'q-herbe' }
  ]
};
// la lune se lève une seule fois ; ensuite, elle est déjà là
ETAPE({ id: 'feu-questions', titre: 'Le feu partagé', decor: 'c-guet', persos: [], corps: quatre_('c-feu-lune'), carte: QUESTIONS_ });
ETAPE({ id: 'feu-questions-2', titre: 'Le feu partagé', decor: 'c-guet', persos: [], corps: quatre_('c-feu-lune', '-la'), carte: QUESTIONS_ });
ETAPE({
  id: 'q-clem', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-lune', '-la')}

**Elodie :** Personne ne t’avait attaché. Pourquoi tu n’es pas parti ?

**Clem :** Le premier jour, je ne pensais qu’à ça. Le deuxième, Perrin m’a demandé si on en mourait. Je lui ai dit que non, sans rien en savoir. Alors maintenant, il faut que ce soit vrai.

**Elodie :** C’est un soldat d’Ardance, Clem. Tu sais ce que les siens ont fait ici.

**Clem :** Il a dix-sept ans, il n’était pas né. Il a peur du noir et il n’ose le dire à personne. Ne lui dis pas que je te l’ai dit.

*Papa boite à cause d’eux. Je sais bien que ça ne suffit pas pour dire qui ils sont. Je le sais mieux que personne, et je l’avais quand même oublié.*
`,
  vers: 'feu-questions-2'
});
ETAPE({
  id: 'q-perrin', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-lune', '-la')}

[[si: vu-camp-tente]]
**Elodie :** J’ai lu son carnet, au camp. C’est lui qui ne sent plus ses doigts ?

**Clem :** Il l’a écrit au début. Maintenant, c’est tout le bras.
[[sinon]]
**Clem :** Il a touché l’herbe à main nue. Ça a commencé par les doigts, et maintenant, c’est tout le bras.
[[fin]]

**Clem :** Le froid monte quand il dort. Quand on lui parle, il s’arrête. Je ne sais pas pourquoi, mais je n’ai trouvé que ça. Alors je lui parle.

**Elodie :** Toute la nuit ?

**Clem :** Presque. J’ai raconté tout ce que je savais de la forêt, puis tout ce que je savais de Lisa. Hier, j’en étais aux recettes de fromage.

[[si: aveu=peur]]
*Le jour où ma magie débordera, j’ai demandé à Lisa de me parler, même si je ne réponds pas. Je ne savais pas que ça pouvait marcher pour de vrai.*
[[fin]]
`,
  vers: 'feu-questions-2'
});
ETAPE({
  id: 'q-tobie', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-livre')}

**Elodie :** Vous lisiez quoi, quand je suis arrivée ?

Il ne s’attendait pas à cette question. Il regarde son livre, comme s’il le découvrait.

**Tobie :** L’histoire d’un vieil homme et de la mer.

**Elodie :** Ça finit bien ?

**Tobie :** Qui sait, vous n’avez qu’à le lire pour le savoir.

**Tobie :** Mon frère dit qu’un officier n’a pas le temps de lire. Il a raison. Il a souvent raison, et c’est fatigant.

[[si: vu-camp-feu]]
**Elodie :** Votre frère, il est d’accord pour qu’on ne prévienne personne ? J’ai lu la lettre. Nos villages dorment au-dessus de cette chose, et vous aviez l’ordre de vous taire.

Tobie ne répond pas. Il ne savait pas, et ça se voit.

*J’étais sûre qu’il allait mentir. Je crois que j’aurais préféré.*
[[fin]]
`,
  vers: 'feu-questions-2'
});
ETAPE({
  id: 'q-herbe', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-livre')}

**Tobie :** On a essayé le feu. C’est ce qu’on fait, chez nous. Elle a brûlé. Le lendemain, elle était revenue, deux fois plus loin.

**Elodie :** Alors rien ne l’arrête ?

**Tobie :** Notre médecin dit qu’elle fait parfois un détour. Elle a tout noté dans son carnet, et elle ne dort plus beaucoup.

**Elodie :** Un détour autour de quoi ?

**Tobie :** Je lui ai posé la question. Depuis, elle ferme son carnet à clé.

*Un détour. Depuis ce matin, je me demande comment courir plus vite que l’herbe. Je n’avais pas pensé qu’on pouvait lui barrer la route.*
`,
  vers: 'feu-questions-2'
});
ETAPE({
  id: 'feu-depart', titre: 'Le feu partagé', decor: 'c-guet', persos: [],
  corps: `
${quatre_('c-feu-lever')}

Clem rassemble ses fleurs dans son panier et se lève.

**Clem :** Il faut que j’y retourne. J’ai promis à Perrin d’être là avant que la lune soit haute.

**Lisa :** Non. J’ai marché deux jours, Clem. Je ne t’ai pas retrouvé pour te regarder repartir !

**Clem :** Alors ne me regarde pas repartir. Viens avec moi. Venez toutes les deux.

Il regarde Elodie, et cette fois il choisit ses mots.

[[si: cerf=doux]]
**Clem :** Lisa m’a raconté ce que tu as fait à la faille. Ce que Perrin a dans le bras, c’est lourd et c’est froid, comme elle. Moi, je ne sais que lui parler. Toi, tu pourrais peut-être le lui enlever.

*Tout à l’heure, je n’ai même pas su tenir ma hache. Et il me demande de soulever ça.*
[[sinon]]
**Clem :** J’ai vu la terre se soulever, tout à l’heure. Ce que Perrin a dans le bras, c’est lourd et c’est froid. Moi, je ne sais que lui parler. Toi, tu pourrais peut-être le lui enlever.

*Il a vu la terre se soulever, et il a pensé à guérir quelqu’un. Moi, quand je l’ai sentie monter, j’ai cru que je n’arriverais pas à l’arrêter.*
[[fin]]

[[si: hache=posee]]
**Tobie :** Il y a une porte, côté rivière, et la garde change à la mi-nuit. Mais ça, je ne vous l’ai pas dit.
[[sinon]]
**Tobie :** Vous entrez, vous le soignez, et vous ressortez. Je marcherai derrière vous, et la hache reste dans votre dos.
[[fin]]
`,
  vers: 'fort-borne'
});

// ---------- Scène 5. Le fort ----------
ETAPE({
  id: 'fort-borne', titre: 'Le fort', decor: 'f-borne', persos: [],
  corps: `
Lisa s’arrête sur le seuil. Elle passe la main sur la pierre, là où des lettres sont presque effacées.

**Lisa :** Attendez. Ce n’est pas une marche, c’est une borne.

**Tobie :** Une borne ?

**Lisa :** Une borne de frontière. Il y en a une tous les mille pas, d’ici au col, et mon oncle m’a appris à les compter. Celle-là devrait être debout, une demi-journée plus au sud.

[[decor: f-drapeau]]

Elle relève la tête vers le mur, les torches, le drapeau rouge.

**Lisa :** Alors on est encore en Erigne. Mon oncle parle d’un relais de chasse, par ici, mais ça, ce n’est pas un relais. Vous avez construit un fort chez nous.

**Tobie :** Non. On m’a dit… On est arrivés de nuit, et on m’a dit que c’était le poste le plus avancé. Je n’ai pas demandé avancé jusqu’où.

[[decor: f-pied]]

Tobie regarde la pierre sous sa botte. Il retire son pied, comme s’il marchait sur quelqu’un.

*Il ne savait pas. Papa dirait qu’ils disent tous ça. Mais papa n’a pas vu son visage.*
`,
  vers: 'fort-perrin'
});
ETAPE({
  id: 'fort-perrin', titre: 'L’infirmerie', decor: 'f-parle', persos: [],
  corps: `
**Perrin :** Clem ? Tu as été long. J’ai cru que tu étais rentré chez toi.

**Clem :** Sans te dire au revoir ? J’ai trouvé des fleurs, et de la compagnie.

[[si: non baume=donne]]
*Son bras est noir jusqu’à l’épaule. Je me tourne vers le gant de Lisa. Elle fait semblant de ne pas me voir.*
[[fin]]

[[si: vu-q-perrin]]
**Elodie :** Bonsoir, Perrin. Je m’appelle Elodie. J’habite à côté d’une scierie, et mon père ronfle plus fort que la scie.

Perrin rit. Sur son bras, la ligne noire recule d’un doigt.
[[sinon]]
Perrin regarde la hache d’Elodie, puis son visage. Clem s’assoit au bord du lit et se remet à parler, de tout, de rien.
[[fin]]

[[si: vu-q-clem]]
[[decor: f-lampe]]

Elodie rapproche la lampe du lit, sans rien demander. Perrin la remercie des yeux.
[[fin]]

[[si: faille=ensemble]]
[[decor: f-arc]]

Dans le dos de Lisa, l’arc se met à trembler. La veine noire du bois s’allonge vers le lit, comme une racine vers l’eau. Lisa recule d’un pas, et tout s’arrête.
[[fin]]

[[decor: f-carte]]

Elodie s’approche du mur. Chaque ligne porte une date.

[[decor: gros-carte-la]]

La dernière est tracée en pointillé, et un nom est entouré tout au bout.

**Clem :** Au camp, on comptait en pas. Plus bas, elle suit les racines. Là, on compte en collines.

[[si: crete=dit]]
[[decor: f-carte]]

**Lisa :** Quatre nuits. Le scieur y est sûrement déjà. Ils auront le temps, Elo. Ils ont largement le temps, non ?

*Elle attend que je dise oui. Maman ne partira jamais sans ses bêtes, et papa ne partira jamais sans elle.*
[[sinon]]
[[decor: f-dispute]]

**Lisa :** Quatre nuits, et c’est ton village qui est au bout.

Elle ne regarde plus la carte. Elle regarde Elodie.

**Lisa :** Ça n’a pas l’air de te surprendre.

**Elodie :** Lisa, j’allais te le dire.

**Lisa :** Ce n’était pas un nuage. Et cet homme, sur la crête, avec son âne, il rentrait chez toi ! On aurait pu le prévenir. Moi, je lui ai souhaité bonne route !

**Elodie :** Tu avais déjà si peur pour Clem. Je voulais que tu puisses ne penser qu’à lui.

**Lisa :** Tu ne m’as pas protégée. Tu as choisi à ma place.

*Je cherche quoi lui répondre. Toutes mes phrases commencent par « je croyais ».*
[[fin]]
`,
  vers: 'fort-cloison'
});
ETAPE({
  id: 'fort-cloison', titre: 'Derrière la cloison', decor: 'f-appel', persos: [],
  corps: `
[[son: sporien-1]]

**Lisa :** Elo. Dis-moi que tu le vois aussi.

**Elodie :** On dirait un Sporien. Comme dans les histoires qu’on nous racontait.

**Lisa :** Mais ce sont des histoires, Elo. Les Sporiens, ça n’existe pas.

[[son: sporien-2]]

Le petit être penche la tête et répond. Il n’a pas l’air d’accord.

**Tobie :** Il est bien réel. J’ai regardé son flux, le premier jour, et je n’avais jamais rien vu d’aussi clair.

**Elodie :** Vous n’aviez jamais rien vu d’aussi clair, et vous l’avez mis en cage.

**Tobie :** J’ai demandé de la paille fraîche, de l’eau de source, et que personne ne le touche.

**Elodie :** Ça reste une cage.

Tobie met du temps à répondre.

**Tobie :** Là où il se tenait, l’herbe ralentissait. J’ai pensé qu’ici, il protégerait mes hommes.

**Elodie :** Il est enfermé depuis quand ?

**Tobie :** Depuis six nuits.

[[decor: gros-carte]]

Elodie se retourne vers la carte. Jusque-là, la ligne tournait autour du vieux hêtre, sans aller nulle part. Le lendemain, elle se redresse. Quelques pas par nuit, toujours vers le même point. La dernière nuit, elle se met à courir vers Combe-aux-Hêtres.

[[decor: f-carte-tobie]]

Tobie s’approche. Il suit la ligne du doigt, jusqu’au nom entouré.

**Tobie :** C’est moi qui ai donné l’ordre. C’était mon premier poste.

Personne ne lui répond.

*Je voudrais être en colère contre lui. Il a voulu protéger les siens, et il ne s’est pas demandé qui allait payer à leur place.*

[[si: crete=cache]]
*Ce matin, sur la crête, j’ai fait exactement la même chose.*
[[fin]]

[[son: sporien-loin]]

**Tobie :** Les gardes disent que certaines nuits, il appelle. Et le matin, l’herbe a avancé quand même.

Un silence.

**Perrin :** Il a commencé ce soir, juste avant que vous arriviez.
`,
  vers: 'fort-soin'
});
ETAPE({
  id: 'fort-soin', titre: 'L’infirmerie', decor: 'f-carte-tobie', persos: [],
  corps: `
**Clem :** Elodie. Maintenant, s’il te plaît.

[[decor: f-soin]]

C’est lourd comme la faille, mais tout petit. Elle tire. Quelque chose tire dans l’autre sens.

*Je ne sens plus mes doigts, puis plus mes bras. À la faille, c’était moi qui débordais. Ici, c’est moi qu’on vide.*

**Perrin :** Clem. Il faut que tu partes.

**Clem :** Tais-toi et garde tes forces.

**Perrin :** Ils ne te relâcheront pas. Je les ai entendus. Tu as vu le fort. Un commandant vient te chercher, à l’aube.

Clem ne bouge pas. Lentement, il regarde Tobie.

**Tobie :** On m’avait donné une parole. Je l’ai répétée parce que j’y croyais.

**Clem :** Moi aussi, j’y croyais.

[[decor: f-cloche]]

**Lisa :** C’est la garde. Il faut partir, tout de suite !

Perrin n’est qu’à moitié soigné. Le carnet est sur la table. Derrière la cloison, dans les cages, les bêtes grattent. Elodie n’a le temps que pour une seule chose.
`,
  choix: [
    { texte: 'Finir de soigner Perrin', retient: { fort: 'perrin' }, vers: 'fort-gueri',
      note: 'J’ai laissé le carnet et les bêtes. Perrin a bougé ses doigts. Il s’est mis à pleurer, et moi aussi.' },
    { texte: 'Prendre le carnet', retient: { fort: 'carnet' }, vers: 'fort-carnet',
      note: 'J’ai pris le carnet du médecin. Il dit peut-être comment ralentir l’herbe. Perrin m’a regardée partir.' },
    { texte: 'Ouvrir les cages', retient: { fort: 'cages' }, vers: 'fort-cages',
      note: 'J’ai ouvert les cages. Elles sont sorties sans courir, comme si elles n’y croyaient pas. Le petit au chapeau m’a laissé son gland.' }
  ]
});
const LOUP_2 = `[[si: loup=sauve]]
**Lisa :** Le loup aussi, tu l’avais épargné. Sur le moment, je t’avais trouvée folle. Je ne le pense plus.
[[sinon]]
**Lisa :** Le loup, on n’avait pas eu le temps de se demander. Là, tu l’as fait.
[[fin]]`;
ETAPE({
  id: 'fort-gueri', titre: 'L’infirmerie', decor: 'f-gueri-film', persos: [],
  corps: `
[[film: c2-f-gueri]]

[[decor: f-gueri-la]]

**Perrin :** Je les sens. Clem, je sens mes doigts !

*D’habitude, tout ce que je touche devient plus lourd. C’est la première fois que j’enlève un poids à quelqu’un.*

**Elodie :** Alors prends-en soin. Ne touche plus jamais cette herbe.

**Perrin :** Je leur dirai que vous êtes partis vers l’est. Je mens très mal, mais je ferai de mon mieux.

${LOUP_2}
`,
  vers: 'fuite'
});
ETAPE({
  id: 'fort-carnet', titre: 'L’infirmerie', decor: 'f-carnet-droit', persos: [],
  corps: `
[[si: vu-q-herbe]]
[[decor: f-carnet-droit]]

Le carnet sur la table est un faux, rempli de menus. Elodie va droit au tiroir du bas. Le vrai est là.
[[sinon]]
[[decor: f-carnet-cherche]]

Le carnet sur la table est rempli de menus. Elle retourne trois tiroirs avant de trouver le vrai. Trois tiroirs, c’est long.
[[fin]]

[[decor: gros-carnet]]

[[son: page]]

[[objet: +carnet]]

**Le carnet :** « Vingt-deuxième jour. Elle a contourné le sac de sel. »

[[si: vu-q-herbe]]
[[decor: f-carnet-droit-la]]
[[sinon]]
[[decor: f-carnet-cherche-la]]
[[fin]]

**Perrin :** Prenez-le. Il vous servira plus qu’à moi.

Il essaie de sourire.

*J’emporte peut-être de quoi sauver un village. Lui, il me regarde partir, et ce « peut-être » devient très lourd.*

${LOUP_2}
`,
  vers: 'fuite'
});
ETAPE({
  id: 'fort-cages', titre: 'Derrière la cloison', decor: 'f-appel', persos: [],
  corps: `
[[si: vu-camp-cages]]
Les mêmes cages, la même paille propre, les mêmes linges pliés. Quelqu’un, ici, fait de son mieux. Ça ne suffit pas.
[[fin]]

${jouer_('f-libere')}

[[decor: f-libere-la]]

Elodie pose la main à côté de la sienne. Alors elle les sent : des pas. Des légers, des lourds, des très vieux, tous ceux que la terre a portés. Et puis, vers le nord, plus rien. Un grand vide, qui avance.

**Elodie :** Là où l’herbe passe, la terre oublie.

${jouer_('f-gland')}

[[decor: f-gland-la]]

[[objet: +gland]]

**Perrin :** S’il s’en va, l’herbe viendra jusqu’ici.

**Tobie :** Je sais.

Tobie pourrait les arrêter. Il se tourne vers le couloir et surveille la porte.

*Il laisse partir ce qui protégeait ses hommes. Je ne sais pas si, à sa place, j’aurais su tourner le dos.*

${jouer_('f-betes')}

[[decor: f-betes-la]]

**Lisa :** Elles partent toutes vers le nord.

**Elodie :** Elles vont chez ma mère. Les bêtes blessées finissent toujours par trouver le chemin.

${LOUP_2}
`,
  vers: 'fuite'
});

// ---------- Scène 6. L'aube ----------
ETAPE({
  id: 'fuite', titre: 'La fuite', decor: 'f-fuite-film', persos: [],
  corps: `
[[film: c2-f-fuite]]

${jouer_('f-sortie')}

[[decor: f-sortie-la]]

**Lisa :** Qu’est-ce que tu lui as fait ?

**Elodie :** Elle pèse un peu plus lourd qu’avant.

*J’ai posé la main, et c’est parti tout seul. Avant, il fallait que je pousse.*
`,
  vers: 'aube-rive'
});
const AUBE_2 = `
Des cavaliers arrivent par la route du sud. À leur tête, un homme immense, une cape sombre, une épée presque aussi grande que Lisa. Il n’est pas pressé.

[[decor: a-frere]]

[[si: vu-q-tobie]]
Il se tient exactement comme Tobie. En plus grand, en plus sûr. Elodie n’a pas besoin de demander.

**Elodie :** C’est lui, n’est-ce pas ? C’est votre frère.
[[sinon]]
**Elodie :** Vous le connaissez ?

**Tobie :** Depuis toujours. C’est mon frère.
[[fin]]

**Samson, au loin :** Où est le cadet qui gardait la clairière ?

Personne ne répond, là-haut.

**Samson, au loin :** Je n’ai pas demandé où était le prisonnier. J’ai demandé où était mon frère.

[[decor: a-yeux]]

Tobie ferme les yeux.

**Tobie :** Il va croire que vous m’avez tué, et il ne s’arrêtera pas avant de vous avoir retrouvés.

**Lisa :** Alors allez lui dire que vous êtes vivant.
`, REPLIQUE_2 = '**Tobie :** Et je lui dis quoi, ensuite ? Que je suis debout sur la terre d’un autre pays depuis trois semaines, et que je ne l’ai pas vu ?';
ETAPE({ id: 'aube-rive', titre: 'L’aube', decor: 'a-cavaliers', persos: [], corps: AUBE_2, vers: [['hache=posee', 'aube-choix'], 'aube-adieu'] });
ETAPE({
  id: 'aube-choix', titre: 'L’aube', decor: 'a-yeux-la', persos: [],
  corps: `${REPLIQUE_2}

*Hier soir, j’ai laissé ma hache dans l’herbe devant lui, sans savoir pourquoi. Maintenant, il se tait, et j’ai l’impression qu’il attend que je décide à sa place.*
`,
  choix: [
    { texte: 'Lui demander de venir', retient: { tobie: 'venu' }, vers: 'aube-venir',
      note: 'J’ai demandé à un soldat d’Ardance de venir avec nous. Il a regardé le fort longtemps, puis il a rangé son livre.' },
    { texte: 'Lui dire de rester', retient: { tobie: 'reste' }, vers: 'aube-rester',
      note: 'J’ai dit à Tobie de remonter. Il en sait trop pour être tranquille. Moi aussi, maintenant.' }
  ]
});
ETAPE({
  id: 'aube-adieu', titre: 'L’aube', decor: 'a-yeux-la', persos: [],
  corps: `
${REPLIQUE_2}

[[decor: a-adieu]]

Il se tourne vers elles. Il n’a pas lâché la poignée de son épée depuis la clairière. Il la lâche maintenant.

**Tobie :** Je vais remonter, et je vais lui poser la question de la borne. S’il me ment, je le saurai. Vous avez le temps qu’il lui faut pour répondre.

**Elodie :** Merci, Tobie.

**Tobie :** Ne me remerciez pas. La prochaine fois, je ne serai peut-être pas en train de lire.

*J’ai gardé ma hache toute la nuit, et il nous laisse partir quand même. Si je l’avais laissée dans l’herbe, je crois que je lui aurais demandé de venir.*

${jouer_('a-remonte')}
`,
  vers: 'crete-soir'
});
ETAPE({
  id: 'aube-venir', titre: 'L’aube', decor: 'a-yeux-la', persos: [],
  corps: `
[[musique: ensemble]]

**Elodie :** Venez avec nous. Vous avez vu la borne. Si c’est nous qui le racontons, personne ne nous croira. Vous, si.

**Tobie :** Vous me demandez de trahir mon pays.

**Elodie :** Non. Je vous demande de raconter ce que vous avez vu.

[[decor: a-noue]]

[[musique: ensemble]]

Il arrache le fil rouge de son livre et le noue à une branche, bien en vue.

**Tobie :** Il saura que ça vient de moi, et que je suis parti sur mes deux jambes.
`,
  vers: 'crete-soir'
});
ETAPE({
  id: 'aube-rester', titre: 'L’aube', decor: 'a-yeux-la', persos: [],
  corps: `
[[musique: adieu]]

**Elodie :** Remontez. Il vous cherche, et il a l’air de tenir à vous. Et il nous faut quelqu’un, là-haut, qui se pose des questions.

**Tobie :** Vous parlez comme un général.

Cette réflexion fait sourire Elodie.

[[decor: a-livre]]

[[musique: adieu]]

Il lui tend son livre.

[[objet: +livre-tobie]]

**Tobie :** Gardez-le. Vous me direz si ça finit bien.

*Un livre d’Ardance dans mon sac, juste à côté de ma hache. Je me demande lequel des deux papa remarquera en premier.*

[[decor: a-remonte-livre-film]]

[[musique: adieu]]

[[film: c2-a-remonte-livre]]
`,
  vers: 'crete-soir'
});
ETAPE({
  id: 'crete-soir', titre: 'La crête, au soir', decor: 'a-repos', persos: [],
  corps: `
${avecTobie_('a-repos')}

Ils ont marché tout le jour. Clem s’assoit sur la roche pour reprendre son souffle, et il tire sur sa manche. Lisa connaît ce geste. Il faisait pareil, petit, quand il s’était blessé et qu’il ne voulait pas le dire.

**Lisa :** Montre tes mains.

Il ne bouge pas.

**Lisa :** S’il te plaît, Clem. Je préfère savoir.

[[si: tobie=venu]]
${jouer_('a-montre-tobie')}
[[sinon]]
${jouer_('a-montre')}
[[fin]]

[[decor: a-poignet]]

**Clem :** Je tenais l’autre main de Perrin, celle qui n’avait rien. Je croyais que ça suffisait.

[[si: non baume=donne]]
[[decor: a-deux-mains]]

Lisa retire son gant et pose sa main contre la sienne. Les deux lignes ont la même longueur.

**Lisa :** Voilà. Comme ça, on n’est pas tout seuls.
[[sinon]]
Lisa serre son poignet à deux mains, comme si elle pouvait empêcher la ligne de passer.

**Lisa :** Je viens à peine de te retrouver. Tu n’as pas le droit.
[[fin]]

*Je cherche en moi ce que j’ai trouvé pour Perrin. Rien ne répond. Depuis la nuit, mes bras sont lourds comme la pierre.*

**Clem :** Laisse, Elo. Tu as déjà trop donné.

${avecTobie_('a-montre', '-la')}

[[si: a-baume]]
Dans son sac, Elodie sent le petit pot sous ses doigts.

*Il n’y en a que pour une fois, et ils sont deux. Si j’en parle, chacun va se battre pour que ce soit l’autre. Alors je ne dis rien.*
[[fin]]

${avecTobie_('a-vue')}

Elodie se lève. Elle n’a pas encore regardé vers le nord. Elle le fait maintenant.

**Lisa :** Ils avaient dit quatre nuits. Elo, la carte disait quatre nuits !

**Elodie :** Ils se sont trompés.

[[si: crete=dit]]
*Le scieur est arrivé. Il a dû leur parler. Il faut qu’il soit arrivé.*
[[sinon]]
*Le scieur est rentré, il a dîné, il s’est couché. Il ne savait rien. Moi, je savais.*
[[fin]]

${avecTobie_('a-cloche')}

Au loin, la cloche du village se met à sonner.

${jouer_('a-combe')}
`,
  vers: 'fin-chapitre-2'
});
ETAPE({ id: 'fin-chapitre-2', titre: 'Fin du chapitre 2', decor: 'a-combe-la', persos: [], fin: true, texte: 'La cloche sonne à Combe-aux-Hêtres.' });
