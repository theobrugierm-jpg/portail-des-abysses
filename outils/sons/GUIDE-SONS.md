# Guide du son

À lire avant d'ajouter un son, une ambiance ou une musique (veille du 29/12/2026). Moteur : `plateforme/js/sons.js`. Réglages : `plateforme/aventures/sons.js`.

**[Théo]** = décision de Théo, elle passe avant tout. **[S]** = règle tirée d'une source (liste à la fin). **[M]** = notre choix.
**Claude ne peut pas écouter** : il prépare, mesure et explique, Théo juge à l'oreille. Tout ce qui n'est pas [Théo] reste donc à confirmer à l'écoute.

## Ce que Théo a décidé
- Ambiances **très discrètes** : feuilles à 5 %, oiseaux à 20 % au plus, eau à 20 %, oiseaux et vent de ville à 2 %.
- Pas discrets (0,4). Aucun souffle continu, **aucun grincement** dans une scène d'action.
- En ville, la musique est l'ambiance principale. Ailleurs elle est rare, gardée pour les grands moments.
- Le Bosquet n'a aucune ambiance : le silence y raconte quelque chose.
- Un coup chargé de magie est une vraie « explosion », forte (`SONS.pleins`).

## Dix règles
1. **Le calme fait le bruit.** Juste avant un grand choc, retirer du son. Il paraîtra plus fort sans monter le volume. [S1, S2]
2. **Un seul son important à la fois.** Au-delà de deux sujets, l'oreille mélange : les autres baissent ou se taisent. [S3]
3. **Ce qu'on remarque dans une ambiance est de trop.** L'enlever avant d'ajouter autre chose. [S4]
4. **Un choc = plusieurs couches lancées au même instant**, chacune dans sa zone : aigu, médium, grave. [S5]
5. **Attaque franche** : le début du son arrive en moins de 10 ms. [S6]
6. **Le son suit l'image** : sur l'image du contact, ou une image après. Jamais avant. [S6]
7. **Ne jamais rejouer le même son deux fois de suite.** Au moins trois ou quatre versions pour ce qui se répète (pas, coups). [S7]
8. **Juger dans la scène complète**, jamais le son tout seul. [S5]
9. **Écouter sur un petit haut-parleur** : un grave seul y disparaît, il faut un corps dans le médium. [S5]
10. **Un son doit dire quelque chose** : poids, matière, distance, humeur. Sinon, le silence. [S2, M]

## Construire un choc
| Couche | Zone | Durée | Rôle | Exemple |
|---|---|---|---|---|
| Claquement | au-dessus de 1 000 Hz | 10 à 50 ms | l'instant exact | bois sec, métal |
| Corps | 150 à 1 000 Hz | 80 à 150 ms (léger), 200 à 400 ms (fort) | la matière : bois, chair, pierre | bûche, terre |
| Grave | 60 Hz qui descend vers 30 | 200 à 400 ms | le poids | grosse frappe seulement |
| Queue | large, faible | 0,3 à 1,5 s | le lieu et les débris | gravats, écho |

Zones et durées d'après [S5, S6], à ajuster. Couper tout ce qui est sous 25 Hz : on ne l'entend pas et cela gêne le reste. [S5]
- **Léger** : claquement et corps. **Fort** : plus le grave. **Décisif** : les quatre, avec un court silence de 100 à 200 ms avant. [M]
- **Raté, paré et touché doivent se reconnaître les yeux fermés** : souffle seul ; métal sans grave ; corps et grave. [S8]
- Pendant l'arrêt sur impact, le son continue et remplit le vide. [S8]
- Un son inversé qui monte juste avant le choc l'annonce bien ; à garder pour un moment par chapitre. [S5, M]

## Construire une magie
- **Deux temps séparés : on la prépare, puis elle frappe.** Deux sons, pas un. [S9]
- 3 à 8 couches, une seule brillante ; couper les aigus qui piquent. [S9]
- Toutes les magies ne tintent pas : garder des sorts sourds et graves. [S9]
- Signature par élément, à garder d'une scène à l'autre [M] :

| Élément | Préparer | Frapper |
|---|---|---|
| Terre, gravité (Elodie) | grondement qui monte, cailloux qui tremblent, puis **le vide** | choc sourd, grave, gravats qui retombent |
| Feu | souffle qui aspire, crépitement | éclat large, flammes courtes |
| Foudre | grésillement irrégulier | claquement très sec, queue lointaine |
| Eau | écoulement qui accélère | éclaboussure, gouttes |
| Lumière | note tenue, douce | accord clair, sans grave |
| Ténèbres | sons inversés, souffle bas | étouffé : le reste de la scène baisse |

## Construire une ambiance
- **Un lit très bas, puis de petits événements au hasard** : un oiseau, une branche, une goutte, espacés de 5 à 10 secondes ou plus. [S7]
- Attendre la fin d'un événement avant d'en lancer un autre. [S7]
- Boucle de 1 min 30 à 3 min ; plus courte, l'oreille la reconnaît. [S4]
- Garder peu de grave : la place reste libre pour les chocs. Adoucir la zone 350 à 2 000 Hz, celle des voix et de la fatigue. [S4]
- **Loin** = moins fort, moins d'aigus, un peu d'écho. Pas seulement moins fort. [S4]
- Passer d'un lieu bruyant à un lieu muet se remarque beaucoup : c'est un effet, à réserver. Silent Hill 2 le fait en entrant dans un bâtiment. [S10]

### Ce qui rend une ambiance naturelle (veille du 29/12/2026, à confirmer à l'oreille)
Outil : `ambiances.py`. **Avis de Théo (29/12/2026)** : tout est gardé, sauf les feuilles fabriquées (`feuilles` et l'essai `feuillage-vent`) : « je ne retrouve pas le bruit des feuilles ».
Elles étaient pourtant les mieux notées par nos mesures : **les chiffres ne disent pas si un son se reconnaît**. Pour le feuillage, prendre un vrai enregistrement (`sources/LISEZMOI.md`), grondement grave coupé.
Pluie et tonnerre attendent une scène.
- **Le vent respire d'un bloc** : grave, médium et aigu montent ensemble. C'est ce lien, plus que le timbre, qui fait reconnaître du vent. [S12]
- **L'eau vive est stable** ; ce sont ses bulles qui vivent. Une bulle a une note, d'autant plus grave qu'elle est grosse, et cette note monte un peu. [S13]
- **La pluie** : beaucoup de petites gouttes, peu de grosses, sur un fond doux. [S14]
- **Gauche et droite se ressemblent un peu** : 0,33 sur la seule vraie rivière mesurée. Nos `eau`, `vent` et `feuilles` sont à 0, deux bruits sans rapport ; les nouveaux sons, entre 0,36 et 0,67. [M]
- Les oiseaux sortent de la boucle : ils viennent au hasard, sinon l'oreille retient leur ordre. [S7, S15]
- **Dans un dessin animé, chocs, gouttes, vagues et liquides de synthèse convainquent moins** que des enregistrements : prendre un vrai son quand on en a un. [S16]
- Contrôle : `python3 outils/sons/ambiances.py --mesurer fichier`. Le raccord doit rester au-dessous de 1.

### Régler les événements et le calme
Dans `plateforme/aventures/sons.js`. Les événements servent dans le prologue et au carrefour ; aucun au Bosquet, au camp ni la nuit de la faille. La table du calme est encore **vide**.
```js
// décor : toutes les 4 à 11 secondes, un son tiré au hasard [nom, force, poids]. Fichier plateforme/sons/evenements.js, produit par ambiances.py
SONS.evenements['nom-du-decor'] = { toutes: [4, 11], sons: [['merle', .2, 3], ['clapot', .14, 1]] };
// son d'une scène animée : [avance en ms, force qui reste]. Ambiance et musique se retirent avant lui, puis reviennent
SONS.creux.explosion = [500, .08];
```
Déclarer aussi le nombre de versions (`SONS.variantes.merle = 4`). Le calme ne marche que dans une scène animée : elle seule sait d'avance quand vient le coup.

## Placer la musique
- Relire le chapitre et **noter les points** où la musique compte : là où un personnage change, ou là où le monde se révèle. Ailleurs, l'ambiance suffit. [S11]
- **Un motif par personnage ou par lien**, repris autrement quand la relation change. « Farewell Waltz » pour la séparation d'Elodie et Lisa pourrait devenir ce motif. [S11, M]
- Le silence au moment d'un choix difficile ou d'une révélation est souvent plus fort. [S11]
- **Tracer la courbe du chapitre** : intensité de 0 à 5, scène par scène. Deux scènes à 5 de suite s'annulent ; placer un 1 ou un 2 juste avant le 5. [S1]

## Ce que fait notre moteur, et ce qui lui manque
| Aujourd'hui | Idée, si Théo le souhaite |
|---|---|
| Une ambiance par décor, fondu de 1,4 s, départ au hasard dans la boucle | événements au hasard par-dessus le lit : **fait**, `SONS.evenements` |
| `variantes` : jamais deux fois la même version, mais seulement pour les pas | 3 ou 4 versions des coups et des portes, hauteur changée de quelques % |
| Tous les volumes fixes | musique et ambiance qui baissent avant un grand coup, puis remontent : **prêt**, `SONS.creux`, à brancher |
| 14 sons à la fois au plus | suffisant |
| Un son en retard de plus de 0,3 s est abandonné | à garder : un son en retard est pire que pas de son |

**Premier essai conseillé : la baisse avant un grand coup.** Un seul réglage, et c'est la règle n° 1.

## Bande complète d'une scène : la méthode de « L'entraînement » (29/12/2026, avis de Théo attendu)

- `outils/entrainement/bruits.py` lit les instants de la partition de l'image : si un coup bouge, son bruit bouge avec lui.
- Une seule vraie prise de choc suffit pour toute une scène : hauteur, longueur, corps sourd ou éclat changent à chaque coup (`fer`).
- Le souffle de lame reste trois à quatre fois plus faible que le choc qu'il annonce, sinon on entend deux coups.
- Silence complet pendant la demi-seconde qui précède le grand coup : musique, feu, ambiance et écho compris.
- Écho d'une cour de pierre : quatre rebonds entre 30 et 120 ms, puis une traîne très courte.
- Contrôler par la mesure (niveaux, attaque du bruit à moins de 5 ms de l'image), puis laisser Théo juger à l'oreille : page avec une liste numérotée.

## Où trouver des sons
- Licence : CC0 de préférence, CC BY avec une ligne dans l'écran Crédits. Jamais NC, ND ni « tous droits réservés ».
- Sons Pixabay de Théo : retravaillés dans le jeu, oui ; fichiers d'origine dans ce dépôt public, non.
- **Le dessin des vagues ne suffit pas** : écouter le fichier entier (voix, bruit de fond, coupure à la fin).
- **87 vrais enregistrements CC0 déjà rangés, L1 à L87** : recette dans `bibliotheque_libre.py`, noms, auteurs et pages dans `sources/libres.json`. Vent, eau, pluie, mer, oiseaux, nuit, bêtes, village, portes, pas, feu, grotte, arc.
  Licence relue sur la page de chaque son de Freesound ; pour les packs d'OpenGameArt, d'après leurs copies GitHub (une seule page relue). À écouter dans la bibliothèque privée de Théo ; un son n'entre dans le site qu'une fois choisi par lui.
- **Lire le titre d'origine en entier** : une « pluie sur un toit » contenait des voitures et une sirène d'ambulance.
- Ne pas parcourir opengameart.org (son robots.txt l'interdit) : copies GitHub `zuujis-cc0/opengameart-sound-effect`.
- Il manque : marché, taverne, loup, cloches, poules, vaches, galop, roue à eau, scie, pluie sur un toit.

## Contrôle avant de montrer à Théo
- [ ] Liste numérotée des sons de la scène, avec leur volume, sous les yeux de Théo.
- [ ] Le grand coup est précédé d'un creux.
- [ ] Aucun son ne part avant l'image.
- [ ] Rien ne se répète à l'identique.
- [ ] La scène marche encore son coupé : aucune information seulement sonore.
- [ ] Crédits à jour.

## Limites de cette veille
Lecture de textes seulement : aucun son écouté, aucune vidéo vue. Deux longs articles (S3 et S4) lus aux deux tiers environ. Les fréquences et durées viennent de studios qui travaillent sur de grosses productions : point de départ, pas vérité.

## Sources
- S1. Rob Bridgett, contrastes et courbe d'intensité : https://www.gamedeveloper.com/audio/dynamics-of-narrative
- S2. Le silence dans les jeux, PC Gamer : https://www.pcgamer.com/the-sound-of-silence/
- S3. Mélanger le son d'un jeu, Splice : https://splice.com/blog/dynamic-game-audio-mix/
- S4. Ambiances de L.A. Noire et The Banner Saga : https://gamedeveloper.com/audio/creating-ambient-audio-for-la-noire-the-banner-saga
- S5. Fabriquer un impact, Violet Recording : https://violetrecording.com/how-to-make-impact-sounds/ ; armes : https://violetrecording.com/how-to-design-weapon-sounds/
- S6. Synchroniser effets et son en pixel art (blog) : https://gamineai.com/blog/pixel-art-combat-fx-hitstop-smear-frames-impact-timing-2026
- S7. Système d'ambiance d'Eon Altar : https://www.gamedeveloper.com/audio/video-game-audio-under-the-hood-eon-altar-ambience-system
- S8. Ce qui donne du poids aux coups : https://exputer.com/features/what-makes-combat-hits-feel-heavy-action-games/
- S9. Fabriquer des sons de magie : https://www.gamedeveloper.com/audio/making-of-rpg-magic-2-sound-pack
- S10. Silent Hill 2, exemple cité dans S2.
- S11. Musique d'un roman visuel (D. Reconose) : https://8bitdigi.com/5-advice-composing-visual-novel-soundtrack/
- S12. Ce qui distingue une texture sonore, McDermott et Simoncelli : https://pmc.ncbi.nlm.nih.gov/articles/PMC4143345 ; vent, A. Farnell : https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/practical18.html
- S13. Bulles et liquides : https://gamma.cs.unc.edu/SoundingLiquids/soundingliquids.pdf ; https://research.cs.cornell.edu/Sound/bubbles/bubbles.pdf
- S14. Pluie de synthèse, Audiokinetic : https://www.audiokinetic.com/en/blog/generating-rain-with-pure-synthesis/
- S15. Systèmes d'ambiance, Audiokinetic : https://blog.audiokinetic.com/en/designing-ambience-systems-in-wwise/ ; Splice : https://splice.com/blog/audio-soundscape-for-video-games
- S16. Sons de synthèse ou enregistrés dans l'animation : https://arxiv.org/html/2605.31082
