# Guide des scènes de combat animées

À lire avant de créer une scène animée. Première version : 22/12/2026, étude Web puis essai sur un duel
(`essai_duel.py`, hors histoire). Complète `outils/sprites-ia/GUIDE-STYLE.md`, qui fixe le dessin des personnages.

Repères : **[S]** = règle tirée d'une source (liste à la fin), **[M]** = notre choix, vérifié sur l'essai et à ajuster
au fil des scènes. Les valeurs en pixels valent pour une vue de 320×180 et des personnages de 60 à 75 px.

## L'essentiel en dix règles

1. **Une scène raconte un changement.** Après chaque échange, quelqu'un a gagné ou perdu quelque chose. [S1, S2]
2. **Préparer longtemps, frapper vite, se remettre longtemps.** Le geste du coup tient en 1 ou 2 images. [S3, S4]
3. **Des poses fortes, tenues.** Pas d'image intermédiaire molle : elle retire de l'énergie. [S5, S6]
4. **Le contact est exact.** Lame, corps et effet partagent le même point, calculé avant de dessiner. [M]
5. **Tout s'arrête à l'impact**, puis tout repart d'un coup. [S7]
6. **Celui qui reçoit joue plus que celui qui frappe.** Peu d'images pour le trajet, beaucoup pour la réaction. [S8]
7. **Un seul grand moment par scène.** Les autres coups restent en dessous. [M]
8. **Le calme fait la force du coup.** On retire du mouvement et de la lumière juste avant. [M]
9. **Le lieu réagit** : poussière, tissu, lumière, objets. Il ne vole jamais la vedette. [S9]
10. **On doit tout comprendre sans les effets.** Vérifier la version sans effets avant d'en ajouter. [M]

## 1. Avant de dessiner

Répondre à ces questions. Si l'histoire ne donne pas la réponse, demander à Théo : ne pas inventer un fait du récit.

- Qui veut quoi, et pourquoi ne peuvent-ils pas l'éviter ?
- Qui domine au début ? Qui domine à la fin ? Qu'est-ce qui est perdu (terrain, arme, sang-froid, blessure) ?
- Comment chacun se bat-il selon son caractère ? Le geste est du jeu d'acteur. [S10]
- Quel est **le** moment à retenir ? Construire la scène à rebours depuis cette image. [S11]
- Quel élément du lieu sert dans le combat ? [S12]
- Où sont-ils ? Faire un plan vu de dessus et garder le même côté pour chacun (règle des 180°). [S1]

Écrire ensuite une **partition** : une ligne par temps, avec durée, pose de A, pose de B, caméra, effet, ce que l'on comprend.

| Temps | Rôle | Durée dans l'essai |
|---|---|---|
| Installer | lieu, distance, caractères | 1,2 s |
| Échange 1 | révèle le rapport de force | 1,4 s |
| Silence | suspend, annonce | 0,45 s |
| Coup décisif | le moment à retenir | 0,14 s + arrêt |
| Conséquence | ce qui a changé | 1 s |
| Retomber | respiration, émotion | 2 à 3 s |

Un vrai combat alterne tentatives et silences : une ou deux feintes, puis un échange franc. Une attaque parée est abandonnée,
on ne pousse pas sans fin. On vise l'adversaire, pas son épée. La fatigue et les blessures restent jusqu'au bout. [S2, S13]

## 2. Décomposer un coup

| Étape | Images | Ce que fait le corps |
|---|---|---|
| Garde | tenue | silhouette claire, poids réparti |
| Préparation | 1 à 3, tenue | part **à l'opposé** du coup, genoux fléchis, arme en arrière |
| Départ | 1 | les hanches partent, l'arme est encore en retard |
| Trajet | 0 ou 1 | traînée ou forme étirée, jamais une pose détaillée |
| Impact | 1, tenue | extension maximale, bras et lame allongés de 1 ou 2 px |
| Dépassement | 1 | 1 px plus loin, tissus et cheveux continuent |
| Retour | 2 à 4 | lent, puis petit dépassement inverse de 1 px |

- **Ordre du mouvement** : pied, hanche, épaule, main, pointe. Cape et cheveux arrivent une image plus tard. [S4, S14]
- **Coup lourd** : le corps accélère puis se bloque presque, et la lame part ensuite. **Coup vif** : le corps part dans l'autre sens. [S15]
- **Tête** : descend de 1 ou 2 px ; **buste** : s'incline de 2 ou 3 px ; **talon arrière** : se lève. [S14]
- La traînée se dessine **sur l'image de l'impact**, pas avant : sinon l'effet précède la lame. [S16, essai]
- Un coup plus lourd allonge la préparation et le retour, **jamais** le trajet. [S4]

### Durées de départ (ms) [S3]

| Arme | Préparation | Trajet (3 images) | Suite | Retour | Total |
|---|---|---|---|---|---|
| Épée | 100 | 50 / 50 / 50 | 100 | 50 | 400 |
| Lance | 200 | 50 / 50 / 50 | 150 | 50 | 550 |
| Marteau, hache | 250 | 50 / 50 / 50 | 300 | 100 | 800 |

Ces durées conviennent à un coup de jeu. Pour un coup **décisif** dans une scène, tenir la préparation 300 à 500 ms
et l'extension 300 ms environ (essai : 450 et 330). [M]

Autres cycles : attente 8 images, montée 100 ms et descente 50 ms, tête en retard d'une image [S17] ; course 6 images [S5] ;
dans une scène, 3 poses de course suffisent pour un élan court [M]. K.-O. : environ 14 images sur la planche de référence de Théo.

## 3. Réussir l'impact

Ordre exact, image par image à 30 images/s : contact et éclat, 1 ou 2 images contrastées si c'est **le** grand coup, arrêt,
étincelles, onde, recul, poussière.

| Force | Arrêt | Vibration de la victime | Caméra (force dans `secousse`) | Réservé à |
|---|---|---|---|---|
| Léger | 0 à 50 ms | 1 px | aucune | touches, feintes |
| Fort | 60 à 100 ms | 2 ou 3 px | 0,5 | parade, choc de lames |
| Décisif | 150 à 200 ms, puis court ralenti | 3 px | 0,95 | une fois par scène |

- Les sources donnent 20 à 120 ms pour un jeu [S18] ; nos 200 ms sont un choix de mise en scène. [M]
- Pendant l'arrêt, les deux personnages se figent, la victime vibre fort et l'attaquant à peine. La vibration diminue. [S7]
- Vibration horizontale au sol, dans tous les sens en l'air. [S7]
- **Étincelles, lumière et décor continuent** pendant l'arrêt, sinon on croit à un blocage de la lecture. [M]
- Le recul commence **après** l'arrêt, vite, puis freine. [S18]
- La caméra part dans le sens du coup, tremble et s'éteint en 0,4 s environ : force au carré, décalage en pixels entiers. [S19]
- Coup critique : arrêt d'une image, puis quelques dixièmes de ralenti. [S20]
- Parade : étincelles d'acier, froides puis chaudes. Coup qui porte : lumière de l'élément de l'attaquant. On doit distinguer les deux sans texte. [M]

## 4. Recettes d'effets (`scene.py`)

| Effet | Fonction | Réglage qui marche | Piège |
|---|---|---|---|
| Éclat | `etoile` | 120 à 190 ms, grande branche dans l'axe du coup | placé entre les deux corps au lieu du contact |
| Étincelles | `etincelles` | 16 à 34 traits, vifs puis points qui retombent | toutes de la même longueur |
| Traînée de taille | `croissant` | un croissant net, queue fine, 1 ou 2 images [S21] | commencée avant la pose de frappe |
| Estoc | `filets` | lignes couchées dans l'axe, 110 ms | arc de cercle sur un coup droit |
| Onde | `anneau` | après l'image d'impact, aplatie (`serre` 0,6), se casse vite | cercle parfait qui cache les corps |
| Poussière | `poussiere` | à chaque appui, départ et freinage ; se vide par le centre [S22] | même bouffée partout |
| Lumière | `lumiere` | en paliers, avec `masque` et `bloc` | disque qui déborde sur le ciel |
| Nuit | `assombrir` | monte en 220 ms avant le coup, part en 700 ms | reste trop longtemps |

- Une couleur de lumière par combattant : on sait toujours qui agit. [S23]
- Un reflet sur l'arme annonce le coup, les étincelles le confirment. [S23]
- Effet = apparaître, changer de forme, se trouer, s'étaler, disparaître. L'éclat central est très bref. [S22]
- Tout reste sur la grille : pas de flou, pas de transparence douce, **pas de zoom ni de rotation de l'image finie**.
  Un gros plan demande un nouveau dessin. [M]

### Le gros plan d'impact (`elodie_bois.py`, `gros_plan`) [M]

Pour **le** coup d'une scène : 1 image de contact sombre (arc + éclat), puis 5 images de gros plan (0,17 s), puis retour au plan large, encore figé 4 images. Premier essai à 7 images (0,23 s) : Théo l'a voulu légèrement plus rapide.

- C'est un nouveau dessin : la pose est agrandie ×3 en lissant les bords, puis tout est réduit à **quatre tons** d'une seule teinte (l'élément du personnage).
- Fond clair, coins d'ombre qui pointent vers le contact, sol soulevé, éclats en losange. Le dessin change 3 fois et l'ensemble tremble de 4 px.
- L'arme passe devant tout, cernée de 2 px sombres : sinon elle se perd dans la lumière.
- Assombrir la scène avant : le gros plan paraît plus fort et ne compte que pour une seule impulsion lumineuse.

### Magie de Terre [M]

Deux filets verts s'enroulent autour du trajet épaule, coude, main, manche, fer (`energie`). L'herbe se couche vers le personnage pendant la charge,
puis l'onde la couche dans l'autre sens. Sur un décor vert, il faut assombrir le fond (`nuit`), sinon la lumière verte ne se voit pas.

### Magie de Feu, auras et boule (`duel_crepuscule.py`) [M]

- **Aura de feu** (`flammes`) : chaque pixel mesure à quelle hauteur il se trouve au-dessus du corps, un bruit qui défile vers le haut découpe les langues. Elle part de 5 px et finit près de 50 : c'est la hauteur qui dit la montée en puissance, pas la clarté.
- **Aura de terre** (`aura_terre`, `pierres`) : l'inverse du feu. Contour régulier, rais lents, pierres suspendues : elle tient, elle ne danse pas.
- **Boule** (`boule`) : dans la paume devant lui tant qu'elle grossit, derrière la tête quand il arme. Le visage reste toujours dégagé.
- Un trait sombre de 1 px entre le corps et les flammes : sans lui, le personnage fond dans la lumière.
- **Lumière au sol** (`lueur`) : ovale couché, bord grignoté brin par brin. Un disque net se voit tout de suite.

### Regards (`regards.py`) [M]

Deux bandes inclinées glissent en sens inverse, 1,5 s, avant le premier geste. C'est un dessin à part (yeux, sourcils, mèches), jamais un sprite agrandi.

### Voix hors champ [M]

Bulle déchirée qui sort du bord de l'écran, du côté où se trouve celui qui parle. Tout se fige 60 ms, puis chacun regarde de ce côté et la magie retombe.

## 5. Faire vivre la scène

- **Trois plans** au moins : ciel et lointain, lieu, sol. Les lointains bougent moins que la caméra. [S24]
- **Trois vitesses** : lente (nuages, braises), moyenne (bannières, 0,2 s par image), vive (flammes). [M]
- Le **vent** est une seule valeur partagée par bannières, cape, cheveux et braises. Il monte avant le grand coup. [M]
- Une onde naît petite près de l'attache et grandit vers le bout libre, avec un espacement constant. [S9]
- Pour un mouvement plus petit qu'un pixel, changer la **couleur**, pas la position. [S25]
- Le fond est moins contrasté que les personnages, et les teintes vives leur sont réservées. [S26]
- Laisser des traces : arme plantée, poussière, dalle fendue. Le lieu n'est plus le même à la fin. [M]
- Respirer : même immobile, un personnage en attente bouge. Sauf dans le silence, où l'immobilité est voulue. [M]

## 6. Cadrer

- Les deux combattants sont visibles au moment du coup : l'action et la réaction dans la même image. [S12]
- Vue large pour situer, serrée pour l'émotion, large de nouveau pour la conséquence. [S10]
- La caméra suit avec un léger retard (11 % de l'écart par image dans l'essai) et ne bouge pas pendant la préparation. [M]
- Contrôle en silhouette : remplir les personnages d'une seule couleur. Si le geste ne se lit plus, changer la pose. [S6]
- Regard et arme pointent dans le sens de l'action, avec de l'espace libre devant. [M]

## 7. Confort et sécurité

- Jamais plus de **3 éclairs par seconde**, ni de rouge vif clignotant en grand. [S27]
- Une seule image contrastée par grand coup, pendant 2 images au plus. [M] Exception choisie par Théo : la suite de trois dessins, une fois par scène (partie 14).
- Sur la plateforme, respecter `prefers-reduced-motion` : démarrer en pause, avec un bouton de lecture. [M]
- Contrôle fait sur l'essai : une seule impulsion lumineuse, 11 % de l'image au plus.

## 8. Fabriquer une scène avec nos outils

1. Écrire la partition (partie 1).
2. Prendre les personnages articulés : `tobie_combat.py` (Tobie forme 2), `../samson/estoc.py` (Samson), `elodie_combat.py` (Elodie forme 2, hache à deux mains).
   Pour une chute ou un corps au sol : `roule` dans `tobie_combat.pose` bascule le corps entier.
   Pour un nouveau : tête et buste = pixels du sprite validé ; jambes, bras, cape et arme redessinés à chaque pose.
   **Poings + arme = une seule pièce qui tourne**, les bras viennent la rejoindre.
3. Dessiner la planche des poses et la regarder **avant** toute animation : `python3 outils/combat/tobie_combat.py planche.png`.
4. Monter les pistes avec `Piste((durée, pose, x), …)`. Une glissade s'écrit `(x0, x1)`.
5. Régler les arrêts et ralentis avec `Temps(arrets, ralentis)`. Les poses suivent le temps de l'action,
   les effets et le décor suivent le temps réel.
6. Rendre **sans effets**, corriger poses et durées, puis ajouter les effets un par un.
7. Regarder les images autour de chaque coup : `python3 outils/combat/essai_duel.py DOSSIER 3200 3233 3266`.
8. Produire : `python3 outils/combat/essai_duel.py DOSSIER` (environ 16 s pour 220 images). `cour.py` montre comment faire un décor à plusieurs plans ; `clairiere.py` est un décor de forêt de jour, avec herbe et feuillages au vent ; `crepuscule.py`, une clairière à contre-jour (`au_couchant` accorde les personnages à la lumière).

Format : 320×180 agrandi ×2, 30 images/s pour les effets et la caméra, poses tenues plus longtemps, WebP sans perte.
L'essai pèse 0,8 Mo pour 7 secondes. Pour une scène longue, passer toutes les images par une palette commune de 256 couleurs (`palette`) : 2,4 Mo au lieu de 13,7 pour 20 secondes.

Contact entre deux armes : `duel_crepuscule.py` calcule la place du second personnage à partir du point de contact (`COUPS`), au lieu de l'ajuster à l'œil.

## 9. Erreurs déjà faites

| Erreur | Correction |
|---|---|
| La lame de Tobie touchait le bras de Samson à la parade | calculer le point de contact, y placer les deux lames et l'effet |
| Halo en disque parfait sur le ciel | masquer au mur, au sol et aux corps ; bord qui suit les pierres |
| Arc dessiné avant la pose de frappe | le dessiner sur l'image de frappe |
| Onde trop grande qui cachait les corps | aplatie, plus petite, après l'image d'impact |
| Secousse verticale qui faisait revenir le bas de l'image en haut | recopier la ligne du bord |
| Jambes fixes pendant l'estoc (retour de Théo) | vrai jeu de jambes : recul, genou levé, fente, retour en deux pas |
| Mains qui glissent sur l'épée (retour de Théo) | poings et arme en une seule pièce |
| Animation trop lente (retour de Théo) | préférer la version rapide |
| Moitiés de bûche aux bords déchiquetés, lues comme des débris | une coupe nette se dessine droite, avec un bois clair bien visible |
| Morceau projeté qui passait devant le visage d'Elodie | choisir la trajectoire pour garder le visage dégagé |
| Éclat blanc posé sur les armes dans le gros plan : on ne voyait plus ni hache ni épée | éclat derrière, armes cernées de sombre devant |
| Étincelles pâles devant un soleil couchant | assombrir la scène 0,4 s à chaque choc, traits plus longs (`gerbe`) |
| Bras de Tobie qui finissaient en bout de métal, sans mains (retour de Théo) | mains nues au bout du gantelet, comme sur le sprite : poing sur l'épée, main ouverte, paume, appui (`FORMES`, paramètre `mains` de `tobie_combat.pose`). Premier essai trop grand pour le corps : `TAILLE` = 0,74 |
| L'épée est tenue « trop raide » (Théo) | Mains trop loin du corps : bras tendus au maximum (15,5 px), lame droite et immobile. Poignée devant la hanche avant ou près de l'épaule, 10 à 14 px de l'épaule, coudes pliés, lame inclinée à 60-65° en parade ; elle bouge de quelques degrés en garde, traîne derrière à la course, cède vers le corps après un choc. Bras presque tendus seulement à l'éjection. Baisser le bassin plutôt que la main pour garder le contact |
| Demi-tour impossible : la tête passe d'un profil à l'autre alors que le corps ne bouge pas (Théo, deux fois) | ne jamais retourner la tête seule. Passer par la face, un quart de tour à la fois : tête de face (`regard=TETE_FACE`), buste de face (`de_face=True`), tête de profil, puis buste de profil, 0,1 à 0,2 s par étape (`fige0`, `tour1`, `tour2`, `fige1`). Il finit redressé, jambes presque droites, bras relâchés |
| Corps « tordu » au repos : plastron tourné à gauche, tête à droite, jambes en S (Théo) | debout, prendre `buste=BUSTE_34` (plastron au milieu du torse, ni vers le dos ni collé au bras avant), pieds sous les hanches (26 et 35), jambes droites, bras le long du corps. `BUSTE`, celui du sprite, est réservé aux poses de combat |
| Visages figés pendant le combat (Théo) | quatre expressions des yeux dans `YEUX` (`tobie_combat.py`, `elodie_combat.py`) : `plisse` pendant l'effort, `ferme` (> <) au choc, `grand` pour la surprise, `clos` pour un clignement ou un évanoui. Calage dans `regards_de` : l'attaquant crispé 0,13 s, celui qui reçoit 0,23 s ; clignement de 0,1 s dans les moments calmes. Le regard change toujours avec un événement, jamais au hasard |
| La magie ne laisse aucune marque sur le décor (Théo) | un grand pouvoir marque le sol et la marque reste jusqu'à la fin : `crepuscule.roussir` et `touffes` (herbe paille puis brune, brins raccourcis et recroquevillés, braises là où le feu avance), réglés par `brule` dans `duel_crepuscule.py`. Tache ovale au bord irrégulier, pixel par pixel ; trace légère : un tiers du vert reste visible, quelques brins survivent |
| Personnage dessiné de zéro (retour de Théo) | partir d'un sprite validé |

## 10. Contrôle avant de montrer à Théo

- [ ] On comprend qui gagne, et ce qui a changé, sans texte.
- [ ] Chaque coup a une préparation à l'opposé, un contact exact et une réaction.
- [ ] Le grand coup est le seul à cumuler image contrastée, arrêt long et ralenti.
- [ ] Pieds sur la même ligne, aucun glissement involontaire, mains sur l'arme.
- [ ] Cape, cheveux et tissus arrivent en retard et finissent après le corps.
- [ ] Les silhouettes se lisent, le fond ne gêne pas.
- [ ] Moins de 3 éclairs par seconde.
- [ ] La scène est regardée **à vitesse réelle**, pas seulement image par image.
- [ ] Aucun fait d'histoire inventé sans le signaler.
- [ ] Aucun pixel copié d'un jeu ou d'une planche de licence inconnue.

Après chaque scène, reporter ici le retour de Théo : une ligne dans la partie 9, ou une valeur corrigée.

## 11. Mouvements hors combat (veille du 23/12/2026)

Règles trouvées sur le web, **pas encore essayées chez nous**. À corriger après le premier essai.

### Marche humaine, 8 images (6 possibles, 4 fait pauvre) [S28]

| Image | Pose | Hauteur du corps |
|---|---|---|
| 1 | contact : talon avant posé, bras et jambes au plus écarté | **au plus bas** |
| 2 | appui : pied à plat, l'autre se lève | remonte |
| 3 | passage : jambes croisées sous le corps | **au plus haut** |
| 4 | élan : jambe libre la plus avancée, encore en l'air | redescend |
| 5 à 8 | les mêmes, côtés inversés | |

- Bras opposés aux jambes. La tête suit une ligne en **dents de scie**, pas une courbe molle. [S28]
- 100 à 150 ms par image pour une marche en 4 à 6 images, 80 à 100 ms pour une course. [S29]
- **Le caractère est dans la marche** : bras serrés et raides pour un officier, gestes amples pour une personne détendue. [S28]
- Ne pas retourner simplement l'image si la tenue est asymétrique (épée, sacoche, mèche). [S28]

### Course, 6 ou 8 images
- En 6 images : le corps descend de 1 px, encore 1 px, puis remonte de 2 px, pour chaque foulée. La montée est plus rapide que la descente. [S30]
- Buste un peu penché ; le mouvement passe de la poitrine à l'épaule, au bras, à la main, puis à l'arme. [S31]

### Bêtes à quatre pattes
- **Ordre des appuis au pas** : arrière gauche, avant gauche, arrière droite, avant droite. Jamais les quatre pattes en l'air. [S32]
- Penser à deux marcheurs l'un derrière l'autre, décalés. Animer une paire de pattes, puis l'autre, puis corps, tête et queue. [S32, S33]
- **Épaules et bassin montent et descendent en sens opposé**, de la même hauteur. Même longueur de pas devant et derrière, sinon le corps fait l'accordéon. [S33]
- Au galop, la vitesse se lit dans le dos : il se ramasse puis s'étire. Un félin plie beaucoup, un cheval peu, un ours entre les deux. [S32, M]
- Queue et oreilles en dernier, en retard d'une image. [S32]

### Oiseaux
Ailes d'abord : positions extrêmes, puis intermédiaires, 8 images au plus. Marquer les articulations, sinon l'aile paraît en caoutchouc. Le corps monte quand l'aile descend. [S33, M]

### Tir à l'arc
- Prendre la flèche, bander (tenu, c'est la pose forte), lâcher en 1 image, corde qui vibre 2 images, bras arrière qui part vers l'arrière. [M]
- Les deux bras s'écartent **ensemble** pendant qu'il bande ; l'arc bascule un peu. [S34]
- La corde est retracée à chaque pose, d'une pointe de l'arc à la main puis à l'autre pointe. [M]

### Feu, eau, vent en boucle
- **Feu** : une texture de flammes qui monte de 1 ou 2 px par image derrière un masque fixe qui s'efface vers le haut. Retoucher ensuite les pointes, courbées et jamais droites. [S35, S36]
- **Cascade** : bord brillant, bandes qui s'assombrissent en tombant, éclaboussure calée sur la même boucle. [S37]
- **Trop vite, l'eau devient du bruit ; trop lentement, elle saccade.** Deux images bien rythmées peuvent suffire. [S38]
- **Vent** : le sommet bouge plus que le pied, et chaque plante a son propre décalage. [S39] Décalage dû à **une rafale qui traverse l'image**, pas tiré au hasard : `Vent` et `ressort_boucle` dans `outils/moteur/mouvement.py`.

### Méthode
- Finir l'image de base avant d'animer. Peu d'images d'abord ; en ajouter seulement si le mouvement saccade. [S29]
- Régler **un défaut à la fois**, et tester à vitesse réelle après chaque image. [S29, S36]
- Prévoir dès le dessin des détails qui se répètent facilement d'une image à l'autre. [S40]
- Traînée d'arme : pleine, dans les deux tons les plus clairs de l'arme, puis un reste qui rétrécit à l'image suivante. [S41]

### Essai du loup (« L'attaque du loup », 23/12/2026, validée par Théo : « c'est super »)
Constaté en montant `outils/loup/attaque_loup.py` :
- Une grosse bête en squelette (épaule, bassin, quatre pattes, tête, queue) se dessine en une vingtaine de poses ; la cible d'une patte doit être à la portée du membre, sinon la patte se replie sous la gueule.
- Pour un bond hors d'un buisson : garder un calque « devant » et dessiner la bête derrière pendant les premières images, avec un départ bas.
- Une flèche brune disparaît sur un pelage brun : hampe claire et empennage vif.
- Passer d'un profil à une vue de trois quarts : le faire pendant l'action d'un autre personnage (ici, Elodie qui se relève).
- Une bulle ne couvre jamais un visage ni la gueule : la placer sur du sol vide.

### Essai du sacrifice (« Et si… Lisa contre Samson », 26/12/2026, en attente de l'avis de Théo)
Constaté en montant `outils/sacrifice/` (76 s, puis 2 min 11 dans la version longue) :
- **Points de contact calculés.** `croiser` cherche où l'arme de l'un passe sur la lame de l'autre et en déduit la place des acteurs. Viser moins de 5 px d'écart en hauteur ; au-delà, corriger la pose, pas la position.
- **Reculer entre deux coups.** L'attaquant arme son coup 20 px plus loin et ne revient qu'à la dernière image, sinon les armes traversent les corps pendant l'attente.
- **Gros plan d'impact à deux lames.** Retracer les armes en grand, en X, et poser l'étoile blanche derrière elles et au croisement seulement.
- **Coup fatal lisible sans violence.** La lame disparaît dans la silhouette et ressort nette dans le dos ; pas de sang, des feuilles de lumière.
- **Yeux lisibles en taille réelle** (retour de Théo, 26/12 : « on dirait que Lisa n'a plus d'yeux »). Un trait d'un pixel disparaît à l'écran : pupille d'au moins 2 px de large sur 3 de haut, sourcil marqué. Contrôler chaque regard à ×1, pas seulement en gros plan.
- **Personne ne reste figé** (retour de Théo, 26/12, sur Samson « moins fixe, stoïque »). Respiration sur 4 temps, un geste ou un regard nouveau au moins toutes les 1,5 s, une réaction visible à chaque réplique de l'autre. La bulle, elle, reste immobile.
- **Yeux fermés.** Repeindre toute la hauteur de l'œil (5 px), sinon l'iris reste visible.
- **Corps allongé.** Aplatir cape et cheveux avant de faire tourner le sprite, puis poser le dos au sol.
- **Voile de poussière opaque** avant de changer de décor, sinon les couleurs du dessous transparaissent.
- **Regard naturel** (retour de Théo, 26/12 : des yeux trop appuyés font « un effet très peu naturel »). Visage de 4 px d'œil : sourcil brun plutôt que noir, cil noir, iris en deux tons proches de la couleur du personnage, un seul pixel de blanc cassé. Montrer trois essais grossis avant de choisir.
- **Images intermédiaires.** Poses écrites en nombres, donc mélangeables : une ou deux images à 50 % et 85 % entre deux poses donnent la souplesse. Jamais avant un coup porté (`NET_`) : l'impact doit claquer.
- **Épée à deux mains.** Si une main est à plus de 16 px de l'épaule, le bras paraît étiré : avancer l'épaule, puis ramener la garde (`tenue`). Garde à la hanche pour attendre, garde haute avant un grand coup.
- **Une personnalité se lit dans les coups.** Samson, noble : il salue avant, attend qu'on se retourne, recule quand l'autre tombe. Pas de moulinet ni de geste moqueur.
- **Long duel en trois temps.** Changer de distance à chaque temps (loin, au contact, dans les airs), et placer un souffle de 1 à 2 s entre deux salves. Un choc toutes les 200 à 300 ms, trois à six par salve, le dernier plus fort et tenu plus longtemps.
- **Un peu de sang, à sa place** (demande de Théo, 26/12, qui a aimé la joue entaillée de Samson). Une entaille de 3 px, un filet au coin des lèvres, la pointe de la lame rougie par endroits, l'acier visible entre les taches ; trois teintes sombres, jamais de flaque.
- **Émotion : rester sobre** (Théo, 26/12 : gros plan sur le visage en pleurs refusé). Un ou deux pixels bleus au bord des paupières, dans le même plan, suffisent pour des yeux larmoyants.
- **Ne pas casser l'élan** (Théo, 26/12 : pause de Lisa avant l'arc tranché retirée). Une seule marque de respect par temps du duel ; le dernier échange mène droit au coup décisif.
- **Ne pas empiler les accessoires.** Une hache plantée juste sous les pieds brouille la pose : décaler l'action de 30 px.
- **Scène longue.** Au-delà de 500 images, une planche WebP est trop grande (16 383 px par côté) : rendre un film MP4 agrandi ×4, sans flou.

### Les deux suites du loup (`outils/loup/choix_loup.py`, 27/12/2026, en attente de l'avis de Théo)
- **Scène qui en prolonge une autre** : partir exactement de sa dernière image (mêmes places, mêmes traces au sol), sinon l'enchaînement saute.
- **Magie de gravité** : le contraire d'une explosion. La bête s'arrête en l'air, les pierres décollent, silence d'une demi-seconde, puis tout tombe droit : traits verticaux, cercles qui se resserrent, sol enfoncé qui reste marqué.
- **Contact en l'air** : placer la bête à partir du fer de la hache ; si le coup passe sous le ventre, faire sauter Elodie plutôt que descendre la bête.
- **Évanouissement** : deux paupières sombres se ferment sur la scène ; le changement de lumière au réveil dit que du temps a passé.
- **Bête couchée** : elle occupe 180 px de long, garder 30 px libres entre son museau et le personnage.

## 12. Faire jouer un dialogue (veille du 28/12/2026)

Pour l'aventure d'Elodie : deux personnages se parlent, le joueur lit. Pas encore essayé, sauf mention contraire.

### Montrer qui parle
- **Le lecteur regarde le texte** : un changement de bouche passe inaperçu, un bras qui change de place se voit. [S42]
- **Un hochement de tête sec désigne celui qui parle.** Une version « réaliste » ne se distinguait plus de l'attente. [S43]
- Pas d'épaules qui montent et descendent à chaque mot : le personnage paraît essoufflé ou semble hausser les épaules. [S44]
- **Deux ou trois petits gestes de parole enchaînés dans un ordre variable**, plutôt qu'une boucle unique. [S43]
- **Celui qui écoute joue aussi** : il détourne les yeux, serre son arc, change d'appui. [S43]
- Quand une réplique commence, le geste part **avant** le texte, puis la pose est tenue pendant la lecture. [M]

### Doser l'émotion
| Force | Ce qui bouge | Exemple |
|---|---|---|
| Légère | tête de 1 px, regard | un doute |
| Moyenne | un bras, l'appui du corps | main sur la sacoche, poids sur la jambe arrière |
| Forte | tout le corps, silhouette différente | Lisa se recroqueville, le père tape sur la table |

- Tristesse : main molle posée sur soi, poids qui s'enfonce dans le sol. Colère : prise serrée. Peur : corps ramassé, appuis rentrés.
  Joie : paumes ouvertes, bras vers le haut, talon levé. Calme : l'objet est tenu sans serrer. [S45]
- **Le geste vient de l'intention, pas du mot** : ne pas mimer chaque phrase. [S46]
- Le poignet part, la main suit. Les deux mains ne font jamais la même chose au même moment. Trajet en courbe. [S46]
- Lisa, sérieuse et anxieuse : gestes courts et près du corps, regard vers la forêt, corde de l'arc vérifiée. Jamais les bras ballants. [Théo, M]
- **Construire par couches** (corps, bras, tête) : quelques bras et quelques têtes donnent beaucoup de poses. [S42]

### Deux personnages qui se touchent
**Une seule planche pour les deux**, avec une image intermédiaire où ils s'approchent ; pas deux sprites posés l'un sur l'autre. [S47]

### Cadrer une conversation
- Plan large : échange froid, ou malaise. Plan serré sur les deux : confidence. Gros plan sur une seule : aveu, décision. [S48]
- Coupe franche : tension ou silence lourd. Passage lent : calme. [S48] Rester fidèle aux fondus choisis par Théo.
- Un seul effet de caméra par conversation, au moment qui compte. [M]

## 13. Mesures sur 303 animations libres et 101 effets (28/12/2026)

Mesuré image par image sur les packs CC0 de LuizMelo (17 héros, 9 créatures, 6 chats, 6 chiens, 14 à 86 px de haut) et sur PVFX Foundry.
Tout est dans `pieces/externes/luizmelo` et `pieces/externes/pvfx` : la page `pieces/index.html` les joue en mouvement.
« Change » = part de la silhouette qui bouge entre deux images.

| Animation | Images | Ce qui se passe |
|---|---|---|
| Attente, personnage | 6 à 11 (4 pour les créatures simples) | la tête descend de **2 ou 3 px** pour un corps de 40 à 55 px, puis remonte ; la pose haute et la pose basse sont **tenues 2 ou 3 images** |
| Attente, chien ou chat | 10 | **1 px seulement**, en deux petits mouvements séparés par 3 à 5 images immobiles |
| Marche | 8 | la tête baisse de **1 px, aux images 2 et 6** |
| Course | 8 (6 pour un soldat) | deux rebonds de 1 ou 2 px, 3 ou 4 px pour l'archère |
| Attaque d'un héros | 4 à 8 | préparation : 20 à 60 % de change ; **puis une image qui change de 200 à 500 %** (la traînée), puis retour |
| Touché | 3 ou 4 | recul immédiat ; sur 7 personnages sur 26, une image toute blanche en 2e position. Chez nous, à garder pour un grand coup (partie 7) |
| Mort | 6 à 11 | grosse chute au milieu, puis **2 ou 3 images presque immobiles** |
| Aboiement | 3 | 10 % de change : la tête suffit |
| Étirement du chien | 10 | l'avant du corps descend de 7 px sur 29, tenu 2 images |

**À retenir.** Nos attentes de 4 images (0,2 s) sont plus sèches que ces références : pour un personnage qu'on regarde longtemps dans un dialogue,
passer à 8 images avec les extrêmes tenus. Une bête au repos bouge à peine : 1 px et de longs arrêts. [M]

**Le tir à l'arc, vu sur l'archère** (6 images) : main derrière la tête vers le carquois ; flèche sortie ; flèche posée, bras tendu ;
corde ramenée à la joue, coude en arrière ; lâcher, main qui part derrière l'oreille ; corde droite. L'arc reste vertical et ne quitte jamais la main avant.

### Rythme des effets (PVFX, 60 à 80 ms par image)
| Effet | Images | Pleine taille atteinte après | Durée totale |
|---|---|---|---|
| Étincelle d'impact | 8 | 80 ms | 0,6 s |
| Sang, roche brisée | 16 à 18 | 120 à 140 ms | 1,1 s |
| Coup critique, onde de choc, coup au sol | 11 à 19 | 210 ms | 0,8 à 1,3 s |
| Impact de flèche | 17 | 180 ms | 1 s |
| Poussière | 13 ou 14 | 280 à 300 ms | 0,8 à 1 s |
| Éclaboussure | 22 | 280 ms | 1,5 s |
| Ombre qui jaillit, soin, portail | 16 à 22 | 350 à 800 ms | 1,3 à 1,8 s |

- **Un choc est à son maximum presque tout de suite, puis meurt lentement** : 10 à 25 % du temps pour grandir, le reste pour disparaître.
- **Une magie douce ou inquiétante monte lentement** : 25 à 45 % du temps pour grandir. C'est la différence entre un coup et un sort.
- **5 à 8 couleurs par effet**, pas plus, sans transparence partielle.
- Une boucle de feu de camp tient en 12 images et 0,9 s.

## 14. Impact frames, le guide complet (veille du 29/12/2026)

Une impact frame est **un dessin à part, très contrasté, glissé au moment exact d'un choc**. Elle ne montre pas le coup : elle montre sa force.
Trois qualités à chercher : le contraste, la direction, l'expression. [S50]
**Décidé par Théo le 29/12/2026 : la suite de trois dessins (niveau C) pour les plus grands coups de l'histoire, une seule fois par scène.** Choix fait sur `essai_impact.py` (versions A, B, C). Les scènes déjà en ligne ne changent pas ; les autres règles de cette partie restent à éprouver sur une vraie scène.

### Choisir le bon niveau
| Niveau | Ce qu'on voit | Durée à 30 images/s | Pour |
|---|---|---|---|
| 0. Rien | éclat et arrêt (partie 3) | | coup léger, parade, ambiance de jeu |
| B. Dans le sprite | le décor reste ; **le personnage touché perd son contour foncé** et devient un aplat clair, puis un aplat de la couleur de l'élément | 2 images + 2 images | coup fort, coup répété |
| A. Une image contrastée | fond sombre, silhouettes claires (nos scènes actuelles) | 1 ou 2 images | grand coup |
| C. Suite de trois dessins | sombre, puis clair, puis couleur | 2 + 2 + 2 images, soit 200 ms : la durée de l'arrêt « décisif » | **le** coup de la scène, une seule fois **[Théo]** |

### Composer une suite (niveau C)
1. **Contenu.** Fond presque noir, peu de blanc, tout l'éclat au point de contact. [S51]
2. **Éclaté.** Le clair prend tout l'écran, les corps deviennent noirs. [S51]
3. **Retour.** Couleur de l'élément (feu : rouge et orange), moins de traits, pour rendre la main au décor. [S51, S52]
- Changer seulement la durée du noir et du blanc ne fait pas une bonne suite : **c'est le dessin qui grandit** d'une image à l'autre. [S51]
- Traits du fond : des **triangles pointés vers le contact**, inégaux, redessinés à chaque image. Le vide au centre est étiré dans le sens du coup. [S52, S53, M]
- **Les deux silhouettes restent lisibles** : grands aplats, liseré sur le bord tourné vers le contact, rien par-dessus les corps sauf l'éclat. [S52, M]
- Dessin simplifié : deux ou trois tons, pas de détail de visage ni d'ombre. [S53]
- Pas de noir ni de blanc purs : nuit `#1c0a18`, ivoire `#fff4d6`. [M]

### Placer la suite dans le coup
- **Jamais avant le contact.** Première image = image du contact. [S52]
- Peu de poses pour préparer, aucune image entre l'élan et le contact, puis beaucoup d'images pour la réaction. [S8, S53]
- La suite **remplace** le début de l'arrêt, elle ne s'y ajoute pas. Étincelles, onde et recul démarrent à la sortie. [M]
- Le reste de la scène bouge normalement et le fond se calme juste avant : une impact frame au milieu du bruit ne se voit pas. [S52, S53]
- **Une par grand moment.** Si chaque coup en a une, aucune ne compte ; compter dix secondes d'action au moins entre deux. [S52]
- Dans un jeu, elle marche surtout comme **récompense** d'un geste réussi (la contre-attaque de Prince of Persia: The Lost Crown). [S54]
- Le son du choc part sur la **première** image, ou une image après, jamais avant : voir `../sons/GUIDE-SONS.md`. [S52]

### Ce que montrent 17 combattants dessinés image par image
Mesuré sur les planches de Pixel-boy (`pieces/externes/pixelboy_combat`) : 35 actions, hors attente et recul.
- **15 actions sur 35 effacent le contour noir** au moment fort : il passe de 30 à 50 % du dessin à 0. C'est le signe le plus constant, plus que le blanc. [M]
- **Un coup simple : 1 image** (dragon, fantôme, coffre, gelée). **Un sort ou un écrasement : 2 à 6 images** de suite. [M]
- Avant le coup, la même pose de préparation est tenue 2 ou 3 images ; juste après, la pose finale est tenue 2 ou 3 images. [M]
- Un sort change de couleur à chaque image (blanc, puis jaune, puis rouge) ; le fantôme passe même par une silhouette noire entre deux claires. [M]
- Le lancier, l'archer et le serpent n'en ont pas : **une arme fine se contente d'une pointe vive ou d'une traînée**. [M]

### Durées d'arrêt : ce que font les jeux
À 60 images/s ; diviser par deux pour nos scènes.
| Source | Léger | Moyen | Fort |
|---|---|---|---|
| Exemple donné par Capcom [S55] | 8 (133 ms) | 12 (200 ms) | 16 (267 ms) |
| Moyenne observée des jeux de combat [S56] | 9 (150 ms) | 11 (183 ms) | 13 (217 ms) |
- Plusieurs coups à la suite : arrêt plus court à chacun. Projectile : la cible se fige, le lanceur non. [S55]
- Smash Bros. : l'arrêt grandit avec les dégâts, la foudre dure moitié plus longtemps, et **les particules continuent**. [S57]
- Nos valeurs (partie 3) sont plus courtes pour les coups légers. À garder : dans une scène regardée, chaque arrêt retarde l'histoire. [M]

### Sécurité, compte précis
- Un éclair = un aller **et** retour de clarté d'au moins 10 %, quand le plus sombre des deux est sous 80 %. Au plus **trois par seconde**. [S27]
- La tolérance pour les petites surfaces (environ 340 × 256 px à l'écran) **ne nous protège pas** : l'aventure est en plein écran. [S27, M]
- Noir, clair, décor = 1 à 2 éclairs. Donc **une seule suite par seconde**, jamais de clignotement noir et blanc répété. [M]
- `essai_impact.py` compte les éclairs : A = 1, B = 1, C = 1,5, sur 2,4 s. Reprendre sa fonction `eclairs()` pour toute nouvelle scène. [M]
- Attention au rouge très saturé en grand : garder un peu de vert et de bleu dedans (rouge sous 80 % du total). [S27]

## 15. Compléments : souplesse, gestes seconds, espace (veille du 29/12/2026)
- **Trois mouvements à ne pas confondre.** Le tissu qui traîne pendant l'action, le tissu qui finit après l'arrêt, et le **geste second** : un geste choisi, qui dit le caractère (faire tourner son couteau en marchant). Le dernier ne vient pas de la physique, il faut l'écrire. [S58]
- **Écraser et étirer gardent la même surface.** Mesuré sur six personnages de Pixel Frog : au décollage, 102 à 107 % de haut et 92 à 98 % de large ; à la réception, 90 à 96 % de haut et 103 à 107 % de large, tenus 2 images. Même en dessin très souple, l'écart reste **sous 10 %**. [M, S59]
- Pour nos personnages (50 px de haut), cela fait 2 à 5 px. Écraser les genoux et le manteau, **jamais la tête ni les bras** (retour de Théo sur les longueurs). [M]
- **Attentes longues** : 26 à 44 images chez Pixel Frog, contre 6 à 11 chez LuizMelo. Une boucle longue laisse la place à de petits gestes et se répète moins. Chez nous : garder la respiration de 4 à 8 images et ajouter un geste second de temps en temps. [M]
- **Un éclat de rire ou de colère passe par la hauteur** du corps entier ; le visage est trop petit pour le dire seul. [M]
- Pour qu'on comprenne la vitesse, garder un objet proche et immobile dans le cadre : sans repère, un grand bond paraît petit. [S60]
- **Deux rythmes dans une même image** : combattants irréguliers et nerveux, témoins réguliers et calmes. Chacun rend l'autre plus fort. [S60]
- Un raccord fonctionne quand le mouvement continue dans la même direction d'un plan à l'autre (poussière qui monte, puis caméra qui monte). [S60]

## 16. Leçons de « L'entraînement » (29/12/2026, avis de Théo attendu)

Scène complète : `outils/entrainement/` (hors histoire). Ce qu'elle essaie de nouveau, à garder ou à écarter selon son avis :

- **Deux tailles de plan, une coupe franche.** Plan large 400×225 (agrandi 4 fois) et plan rapproché 320×180 (agrandi 5 fois) : même image finale, pixels toujours entiers, donc jamais de zoom. Large pour présenter le lieu et pour le grand coup, rapproché pour les échanges et les dialogues (`PRES`, `cadre`).
- **Une salve se lit par ses hauteurs.** Cinq chocs en 1,2 s : haut, bas, croisé, riposte, blocage. Chaque choc change de hauteur, de côté et de son. L'arrêt sur impact y reste court (34 à 67 ms).
- **Le même geste deux fois.** La première attaque est refaite à l'identique au troisième assaut, puis devient une feinte : le spectateur croit savoir, l'adversaire aussi.
- **Le décor répond au grand coup** : bannières, brasier soufflé qui repart plus tard, flaques, soldats qui s'arrêtent, chat, dalles fendues qui restent.
- **Lumière** : le décor est peint en plein jour, puis éclairé à chaque image, une teinte du soir partout et un halo par feu, en marches tramées (`cour_armes.py`, `paliers`).
- **Un arc de lame ne cache pas un visage** : le faire passer juste devant, pas dessus.
- **Contacts** : `acteurs_cour.croiser` cherche l'écart entre les corps pour que les deux lames se touchent vraiment, à la distance voulue de la garde.

## 17. Marcher sans glisser, bouger sans saccade (seconde veille du 29/12/2026, à juger par Théo)

### Le pied posé ne bouge pas
- **Un cycle de pas dessiné couvre une distance fixe, la foulée.** Elodie et Lisa : 34 px. Christine : 28. Course : 72. [M]
- Avancer plus vite que cette distance, ou moins vite, fait patiner les pieds. L'image de marche se choisit donc d'après la **distance parcourue**, jamais d'après le temps. [S61, S62]
- Chez nous : `RECIT.foulees` (`plateforme/aventures/gestes.js`) et `situer` (`tableau.js`). Vitesse libre, durée des gestes inchangée. Sans foulée connue, l'ancien calcul reste.
- Mesure : pour les cinq marches au point de départ écrit, le pied glissait de 5 px par pas en moyenne et de 13 px au pire ; maintenant 0,1 px. Contrôle : `node outils/aventure/controle_pas.js`. [M]
- Sur le dessin, le pied posé recule **du même nombre de pixels à chaque image**. S'il recule de 3, 5, 5 puis 4, il tremble même à la bonne vitesse. [S61, M]

### Assez d'images
- 16 images par cycle au lieu de 8 : le pied ne se décale plus que de 2 px entre deux dessins, contre 4. [M]
- Garder les anciennes images à leur place dans la planche et ajouter les nouvelles à la fin : rien d'autre à corriger.
- Un personnage dessiné 12 fois par seconde peut glisser et être filmé à pleine cadence : c'est le **déplacement** et la caméra qui doivent être lisses. Les gestes vifs se dessinent image par image. [S63]

### Partir, s'arrêter, se retourner
- Départ et arrêt sur 260 ms, pas de vitesse d'un coup. Qui sort de l'image ne ralentit pas avant le bord. [M]
- La marche se compte **à rebours depuis l'arrivée** : elle finit exactement sur la pose qui suit, et aucun bruit de pas ne tombe après l'arrêt. [M]
- Le bruit de pas suit le pied dessiné, pas une horloge.
- Entre deux attitudes, une ou deux images de passage ; un demi-tour se dessine. [S64]

### Tremblements : trouver la cause
1. Arrêter le déplacement : si ça tremble encore, c'est le dessin.
2. Superposer toutes les images : même taille de case, même point d'appui, le pied. [S65]
3. **Contour qui bout** : garder la même silhouette et ne redessiner que l'intérieur. [S66]
4. Respiration, balancement très lent : bouger d'un tiers de pixel en changeant la couleur du bord, avec les tons déjà présents. Jamais pour un grand geste. [S67]

### Pas encore fait
Les grandes scènes animées dessinées d'avance, le cerf, le scieur et les marches de `elodie-suite` et `lisa-suite` (8 images, mais déjà calées sur la distance).

## 18. Une scène sans combat ni parole (« Théo face à la mer », 30/12/2026, Théo : « La scène est super »)

Scène : `outils/plage/`. Ce qu'elle apporte :
- **La montée tient dans la taille des choses** : un filet, deux rubans, un banc de poissons, une baleine. Puis tout s'arrête, et le moment fort est une seule goutte.
- **Mains ouvertes** : les premières ressemblaient à des « patates » (Théo). Petite paume, doigts d'un pixel, et le décor visible entre eux, sans contour sombre (`theo_plage._main`).
- **Une larme part de l'œil** et descend droit sous lui. Au milieu du visage, on ne la lit pas (Théo).
- **L'eau suit un lit** (`courant.py`) : un chemin fixe dans l'espace, dont l'eau n'occupe qu'un morceau qui avance. C'est ce qui la fait couler au lieu de flotter.
- **Le cercle est penché** : bas devant lui, haut derrière. L'eau ne passe jamais devant son visage.
- **Rien ne disparaît d'un coup** : les gouttes naissent sur les pixels mêmes de la baleine et des rubans.
- **Trois cadrages à pixels entiers** : 480×270, 320×180 et 160×90, pour une même image de 960×540.
- **Le décor joue** : la mer se tait quand il s'arrête, le soleil descend entre deux plans, le témoin est visible au loin dès la première image.

## Limites de cette étude

- Lecture d'articles, de transcriptions et de schémas décrits. Les vidéos et les GIF animés n'ont **pas** été visionnés
  (sauf partie 13 : planches mesurées et regardées image par image).
- Les sources n'ont pas toutes le même poids : créateurs reconnus (Sakurai, Motomura, Slynyrd) et blogs plus modestes.
- L'essai a été contrôlé sur images fixes et par mesures. Le rythme à vitesse réelle reste à juger par Théo.
- Un seul type de scène testé : duel à l'épée, vu de côté. Magie, foule, bêtes et vue de dessus restent à éprouver.
- Le son a son propre guide : `../sons/GUIDE-SONS.md`.
- Impact frames (partie 14) : exemples décrits par écrit et planches fixes, aucun extrait animé regardé.

## Sources

- S1. Lisibilité d'un combat filmé : https://macmyths.com/how-to-make-a-fight-scene-read-clearly-on-camera/ et https://www.studiobinder.com/blog/how-to-storyboard-a-fight-scene/
- S2. Actions et réactions en combat de scène : https://theatrefolk.com/blog/stage-combat-101-actions-reactions
- S3. Slynyrd 56, durées par arme : https://www.slynyrd.com/blog/2025/5/23/pixelblog-56-top-down-character-attack-animation
- S4. Slynyrd 9, attaques de mêlée : https://slynyrd.com/blog/2018/9/8/pixelblog-9-melee-attacks
- S5. Slynyrd 8, bases de l'animation : https://slynyrd.com/blog/2018/8/19/pixelblog-8-intro-to-animation
- S6. Skullgirls (M. Cartwright) : https://80.lv/articles/tips-on-making-fluid-and-powerful-animations ; Guilty Gear Xrd (J. Motomura) : https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf
- S7. Sakurai, arrêt sur impact : https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ et https://nintendowire.com/news/2022/12/12/this-week-in-sakurai-12-5-12-11-fine-tuning-hit-stop-and-cheating-the-system/
- S8. Anticipation et impacts (cours ART 379) : https://sites.google.com/view/art379/lessons/anticipation-impacts
- S9. Slynyrd 33, vent : https://www.slynyrd.com/blog/2021/7/16/pixelblog-33-wind-effects
- S10. Satoru Utsunomiya, le combat comme jeu d'acteur : https://fullfrontal.moe/sakuga-espresso-dirty-pair-satoru-utsunomiya/
- S11. Final Fantasy Resonance, mise en scène en pixel art : https://80.lv/articles/interview-how-final-fantasy-resonance-turns-hd-2d-pixel-art-into-a-cinematic-experience/
- S12. Jackie Chan, neuf principes : https://nofilmschool.com/2014/12/jackie-chans-9-principles-action-comedy
- S13. Escrime historique et spectacle : https://www.academieduello.com/blog/swords-fighting-not-sword-fight ; combats à l'épée animés : https://www.animationmentor.com/blog/tutorial-animate-sword-fights-battle-sequences/
- S14. Slynyrd 53, poings et pieds : https://www.slynyrd.com/blog/2024/11/25/pixelblog-53-punches-and-kicks
- S15. Séparation et compensation : https://80.lv/articles/separation-compensation-principle-in-strikes-animation
- S16. Principes de Lasseter et traînées : https://wikidocs.net/461486 ; attaque en 3, 5 ou 8 images : https://loopixel.com/blog/pixel-art-attack-animation
- S17. Slynyrd 52, garde de combat : https://slynyrd.com/blog/2024/9/26/pixelblog-52-idle-fighting-stance
- S18. Arrêts et sensations de jeu : https://sharik.fr/game-feel/blog/en/hit-stop-game-feel/ ; attaque dynamique : https://www.gdquest.com/library/juicy_attack/
- S19. Secousse de caméra : https://kidscancode.org/godot_recipes/3.x/2d/screen_shake/ et https://gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games
- S20. Dead Cells, 50 armes : https://www.gamedeveloper.com/design/designing-each-of-the-50-weapons-in-i-dead-cells-i-to-feel-distinctive
- S21. Formes de traînée : https://jasontomlee.itch.io/slashfx/devlog/629732/tutorial-2-slash-shape-fundamentals
- S22. Explosions : https://design.tutsplus.com/tutorials/how-to-animate-explosion-effects--cms-30960
- S23. Grammaire visuelle de Demon Slayer : https://jbsiraudin.github.io/blog/demon-slayer-visual-grammar
- S24. Slynyrd 23, plans et parallaxe : https://www.slynyrd.com (Pixelblog 23)
- S25. Animation plus fine que le pixel : https://someanimatorwannabe.substack.com/p/animator-techniques-sub-pixel-animation
- S26. Lisibilité dans les jeux de combat : https://moldy-skull-games.itch.io/zeitgeist/devlog/577786/3-fighting-game-readability-and-you
- S27. WCAG 2.3.1, trois éclairs : https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html
- S28. Slynyrd 50, marche : https://www.slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle
- S29. Durées par action, sprite-ai : https://www.sprite-ai.art/guides/how-to-animate-pixel-art
- S30. Slynyrd 55 et 58, course : https://www.slynyrd.com/blog/2025/3/24/pixelblog-55-top-down-character-animation
- S31. Cycle de course (T. Palef) : https://medium.com/@thomaspalef/how-to-make-a-run-cycle-in-pixel-art-e72fb9c0b812
- S32. Animer les quadrupèdes : https://gamedeveloper.com/art/animating-four-legged-beasts
- S33. Slynyrd 25, chien et oiseau : https://www.slynyrd.com/blog/2020/1/23/pixelblog-25-motion-cycles
- S34. Tir à l'arc, Wesnoth : https://wiki.wesnoth.org/Making_Bow_Animations
- S35. Feu, Wesnoth : https://wiki.wesnoth.org/Fire_Animation
- S36. Animer un personnage de flamme : https://jakefriend.itch.io/scrabdackle/devlog/181585/how-i-animate-characters-part-1
- S37. Slynyrd 10, eau : https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion
- S38. Slynyrd 43, eau animée : https://slynyrd.com/blog/2023/3/26/pixelblog-43-top-down-tiles-part-2
- S39. Graveyard Keeper, vent : https://www.gamedeveloper.com/programming/graveyard-keeper-how-the-graphics-effects-are-made
- S40. A. Lindqvist : https://www.androidarts.com/pixtut/pixelart.htm
- S41. Traînées d'armes, Wesnoth : https://wiki.wesnoth.org/How_to_create_motion_blurs
- S42. Montrer l'émotion d'un sprite, Lemma Soft : https://lemmasoft.renai.us/forums/viewtopic.php?p=324944
- S43. Animer des sprites qui parlent (E. Duke-Cox) : https://www.indiedb.com/tutorials/talking-sprite-animations
- S44. Split Decision, sprites qui parlent : https://quarcgames.itch.io/splitdecision/devlog/1385333/animating-talking-sprites
- S45. Émotions par les mains et les pieds, Clip Studio : https://tips.clip-studio.com/en-us/articles/11092
- S46. Gestes des mains, Animation Mentor : https://www.animationmentor.com/blog/tutorial-how-to-animate-hand-gestures/
- S47. Couples de sprites, RPG Maker : https://rpgmakerweb.com/blog/couples-behaviors-how-to-sprite-them
- S48. Mise en scène d'un roman visuel, Of Sense and Soul : https://forsythiaproductions.itch.io/of-sense-and-soul/devlog/480454/sprites-camera-action-vn-cinematography-in-of-sense-and-soul
- S49. Animations mesurées : LuizMelo https://luizmelo.itch.io/ ; PVFX Foundry https://github.com/wsk-builds/pvfx-foundry
- S50. Accents et impact frames (P. Picaut) : https://80.lv/articles/learn-how-to-add-accents-to-your-animations-with-impact-frames
- S51. Construire une suite d'impact frames, discussion d'animateurs (avis, pas une règle officielle) : https://www.sakugabooru.com/forum/show/1448
- S52. Impact frames et traînées (page modeste) : https://slop.cc/wiki/impact-frames-and-smears ; recette de code : https://github.com/Cray5TP/sakuga-fx (son clignotement de 12 images est écarté : partie 7)
- S53. Mise en scène de l'action dans Dan Da Dan : https://www.japanpowered.com/anime-articles/dan-da-dan-sakuga
- S54. Impact frames dans Prince of Persia: The Lost Crown : https://buttondown.com/reframe/archive/the-impact-of-a-frame/
- S55. Capcom, séminaire Street Fighter : https://game.capcom.com/cfn/sfv/column/131545?lang=en
- S56. Arrêts sur impact comparés : https://sonichurricane.com/?p=1043
- S57. Smash Bros., « hitlag » : https://ssbwiki.com/Hitlag
- S58. Geste second (B. Heagney, enseignant) : https://brianheagney.itch.io/montys-birthday-bash/devlog/1065474/secondary-action
- S59. Les douze principes appliqués à un petit sprite : https://cxong.github.io/2023/03/12-principles-of-animation ; planches mesurées : Pixel-boy https://github.com/sparklinlabs/superpowers-asset-packs et Pixel Frog https://pixelfrog-assets.itch.io
- S60. Une scène de Yutaka Nakamura plan par plan : https://artistunknown.info/?p=612 ; sa fluidité : https://fullfrontal.moe/sakuga-expresso-5-my-hero-academia/
- S61. Cycle de marche en pixel art, vitesse et foulée : https://spritefy.com/blog/pixel-art-walk-cycle ; mesurer la foulée sur le dessin : https://tharosthedragon.blogspot.com/2015/02/animation-tips-from-programmer-how-to.html
- S62. Animation pilotée par la distance, Unreal Engine : https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-matching-in-unreal-engine
- S63. Animer « par deux » : https://animperia.com/learn/animating-on-twos
- S64. Images de passage, Shardpunk : https://bryqu.itch.io/shardpunk/devlog/330276/devlog-110-lets-make-it-smoother
- S65. Diagnostic d'un sprite qui tremble : https://www.framesprite.com/guides/fix-sprite-animation-jitter
- S66. Contours qui bougent : https://pixelartworkshop.com/guides/fix-jitter-boiling-how-to-animate-pixel-art
- S67. Mouvements de moins d'un pixel : https://pixor.art/learn/sub-pixel-animation/
