# Guide des lieux : villes, quartiers, intérieurs, paysages

Pour toute image de lieu. Veille du 23/12/2026, confrontée à nos images validées. Outils et scripts : [LISEZMOI.md](LISEZMOI.md).
Lire d'abord [GUIDE-CREATION.md](../GUIDE-CREATION.md). **[S…]** = source, **[M]** = mesuré ou décidé chez nous, **[Théo]** = sa consigne.

## Consignes de Théo, toujours valables
- Villes **aussi détaillées et interactives que possible** ; un quartier peut ouvrir sa propre image, aussi grande que celle de la ville.
- Au cœur d'une ville, **pas de montagnes en fond** : des maisons tout autour. Le monument principal est massif.
- Ardance est un État militaire : des soldats visibles partout. Pas d'arme sur la façade du Reliquaire.
- Rien d'inventé sur l'histoire sans le signaler.

## 1. Avant de dessiner : six questions
1. **Pourquoi ce lieu existe-t-il ici ?** Eau, mine, route, frontière. Sa fonction principale se voit dès le premier regard. [S1]
2. **De quoi est-il fait ?** Les matériaux sont ceux du coin : bois en forêt, grès à Fondebraise. [S1]
3. **Qui y vit, et que font ces gens à cette heure-ci ?** Une ville, ce sont ses habitants. [S1]
4. **Quel âge a-t-il ?** Mélanger ancien, réparé et neuf : un mur repris, une ruine, un échafaudage. [S1, S2]
5. **Quel est son repère unique ?** Celui qu'on citerait pour décrire le lieu de mémoire. [S1]
6. **Quelle saison, quelle heure, quel temps ?** Cela décide de toute la palette.

## 2. Plan
- **Cinq éléments à placer** : chemins, limites (rempart, rivière, lisière), quartiers, carrefours, repères. [S2]
- **Hiérarchie de routes** : grande rue, rues, ruelles. La grande rue mène au repère et ne finit jamais en impasse. [S1, S3]
- **Pas de quadrillage** dans une ville ancienne : rues courbes, îlots inégaux, carrefours en T plutôt qu'en croix. [S1]
- Un quartier tortueux est plus beau à côté d'un espace dégagé et ordonné : la place. [S2]
- **Relief** : terrasses et escaliers donnent de la densité et évitent que l'avant cache l'arrière. [S4]
- Tout ne peut pas être détaillé : **abstraire les maisons ordinaires, soigner les repères**. [S1]
- Vérifier le plan en blocs de couleur **avant** de dessiner un seul toit. [S3]

## 3. Faire lire l'image : la clarté d'abord

Contrôle de nos images en gris (`controle_lisibilite.py lieu`, écart de clarté entre une zone cliquable et ce qui l'entoure, de 0 à 1) : [M]

| Image | Constat |
|---|---|
| Champirault | la plus lisible : maisons sombres sur neige claire, fenêtres chaudes sur fond froid |
| Marché de Fondebraise | très lisible : les 10 étals sont à plus de 0,15, sur un sol clair et calme |
| Combe-aux-Hêtres | la couleur fait tout : maison d'Elodie, scierie et cidrerie à 0,10 ou moins de l'herbe |
| Fondebraise | le Reliquaire a la même clarté que les toits voisins (0,00) : on le trouve par sa taille et sa lumière |

Ces images sont validées et on n'y touche pas. Pour les prochaines :
- **Le lieu important a au moins 0,15 d'écart avec son entourage.** Le moyen le plus simple : un sol plus clair et plus calme autour de lui.
- **Trois niveaux** : sol calme et peu contrasté ; bâtiments ; repère, avec le plus fort contraste et la teinte la plus vive.
- **Le sol est la zone de repos.** Une couleur, une variante proche, quelques touffes groupées. Le détail se met sur les **bords**. [S5, S6]
- Ce qui est cliquable contraste avec le fond par la couleur, la clarté **et** la saturation. [S5]
- Autre recette : sols texturés, murs et meubles en aplats. On distingue tout de suite ce qui bloque. [S7]
- Une palette par lieu : **1 ou 2 couleurs de base, 1 ou 2 couleurs vives**. [S7]
- Réduire l'image à 240 px de large : le repère doit encore se voir.

## 4. Bâtiments
- **Un seul angle de vue** pour toute l'image, sans perspective : les objets lointains ne rapetissent pas. Entre 45 et 60° de haut. [S5, S8]
- **Ordre** : toit, façade, portes et fenêtres, ombre sous le toit, contour, puis terrain et ombre au sol. [S9]
- Vu de dessus, **le toit fait la moitié du dessin ou plus**. Il dépasse du mur d'environ 2 px de chaque côté. [S8]
- **Bande sombre d'environ 3 px sous le toit** : c'est elle qui donne le volume. [S8]
- **Dessus nettement plus clair que les côtés** : toits, haut de rempart, marches. [S5, S10]
- Contour un ton plus foncé que la matière, jamais noir. L'ombre portée appartient au sol, pas au mur. [S8, S9]
- Toits réels : bruns et gris ternes. Les nôtres peuvent être plus vifs, mais **pas tous** : garder la couleur vive pour les bâtiments utiles. [S9, M]
- Varier d'abord par la couleur et les accessoires (cheminée sur le faîte, enseigne près de la porte, auvent), ensuite par la forme. [S8]
- **Briques et pierres** : en dessiner quelques groupes et laisser des vides, joint discret. Tout dessiner fait du bruit. [S11]
- Porte à hauteur d'habitant : une porte trop petite transforme la maison en jouet.
- Château : commencer par une tour coiffée, qui fixe couleurs et lumière, puis assembler. [S12]

## 5. Nature

**Arbres feuillus** [S13]
- Dessiner **une seule boule de feuilles**, réussie, en tons moyens ; en faire une version plus sombre et une plus claire ; les empiler selon la lumière.
- Ombrer chaque boule comme une sphère : croissant sombre en bas à l'opposé de la lumière, tache claire du côté éclairé. 4 ou 5 couleurs.
- Une boule à la forme bizarre se repère dès qu'elle se répète : rester simple. L'arbre s'assombrit vers le bas. [S7]
- Si l'assemblage ne marche jamais, c'est la boule qu'il faut refaire.

**Sapins** : du haut vers le bas, les branches hautes couvrent les basses et leur font de l'ombre. [S13]

**Herbe** : traits courts, groupés, avec de grands vides. Pas un brin partout. **Rochers** : blocs de couleur, puis taille des faces ; reprendre une teinte du sol,
sinon ils semblent posés là par erreur. [S11, S14]

**Eau** : taches ondulées reliées entre elles, quelques lignes cassées, reflets clairs et une ombre 2 px dessous. Structure différente de l'herbe. [S6, S15]

## 6. Profondeur et paysages
- Plus c'est loin : **moins saturé, moins contrasté, moins de couleurs**, et la teinte glisse vers celle du ciel. De jour, plus clair aussi. [S16, S17]
- Une **bande de brume** au pied des montagnes les sépare de la plaine. [S17]
- Herbe : brins visibles devant, touffes de 1 ou 2 px ensuite, aplat au fond. [S17]
- Ordre : ligne d'horizon, bandes de sol et de ciel, montagnes de la plus lointaine à la plus proche, texture, nuages en dernier. [S17]
- Réutiliser les couleurs d'un plan à l'autre : le ciel colore l'ombre des montagnes. [S17]

## 7. Lumière, heure et saison
- **Une ambiance = une nouvelle palette, pas un filtre gris.** Nuit : bleus et violets, sans noir ; ombres jamais noires non plus. [S7, S18]
- Fenêtres et lanternes gardent leurs couleurs chaudes **hors** de l'ambiance, sinon elles s'éteignent. [S8]
- Chaque source chaude laisse une tache sur le sol et le mur voisins, en 2 ou 3 paliers nets, sans halo flou.
- Air limpide : ombres nettes et foncées. Brume, neige, ciel couvert : ombres douces et courtes. [S4b]
- **Toutes les ombres portées ont la même direction et la même logique de longueur.** Courtes de préférence : une ombre longue recouvre le voisin. [S6]

| Ambiance | Lumière | Ombre | Exemple chez nous |
|---|---|---|---|
| Matin de printemps | jaune pâle | vert bleuté | Combe-aux-Hêtres |
| Fin d'après-midi d'été | or orangé | brun violet | Fondebraise |
| Soir d'hiver | fenêtres orange, sol lavande | indigo | Champirault |
| Couchant | orange et rose | violet sombre | Clairière du Couchant |

## 8. Intérieurs
- La pièce est **plus grande que la maison vue de dehors** : c'est normal, on la dessine pour être lue. [S8]
- Enlever le mur du bas et les murs de côté qui gênent. [S7]
- **Les objets racontent qui vit là** : bottes boueuses, outil posé, lettre ouverte. Deux ou trois indices suffisent. [S7]
- Un peu plus froid et moins contrasté que dehors, sauf autour du feu et des fenêtres. [S5]
- Tapis et taches de lumière mènent l'œil vers l'objet important. [M]

## 9. Faire vivre le lieu
- Entrées et activités : enseignes, linge, étals, animaux, traces de pas, bois coupé.
- Habitants en **petits groupes occupés**, tournés les uns vers les autres ou vers leur tâche, jamais alignés. [M]
- Lieu déchu : gravats, herbes folles, murs tachés, bardage cassé. [S7]
- Animation en boucle (`animer.py`) : bouger **peu de choses, à des vitesses différentes** et décalées. Fumée lente, drapeau moyen, flamme vive.
  Pour le vent, le sommet bouge plus que le pied, et deux arbres voisins ne bougent pas ensemble. [S18]
- Cascade : bord brillant, bandes qui s'assombrissent en descendant, éclaboussure calée sur la même boucle. Scintillement de l'eau : 6 images. [S15]

**Décor neuf en pleine nature** : partir du moteur commun, [GUIDE-MOTEUR.md](../moteur/GUIDE-MOTEUR.md). Un seul dessin y donne quatre ambiances, et le vent touche tout ensemble. Essai du 29/12/2026, pas encore jugé par Théo.

## 10. Contrôle avant de montrer à Théo
- [ ] Boucle animée passée dans `python3 outils/moteur/controle.py planche.webp LARGEUR HAUTEUR` : ni figée, ni clignotante.
- [ ] Les six questions ont une réponse, et la fonction du lieu se devine sans texte.
- [ ] En gris et en vignette, le repère se voit : `python3 outils/controle_lisibilite.py lieu planche.png image.png zones.json`.
- [ ] Un sol calme, des toits qui ne crient pas tous.
- [ ] Un seul angle, une seule lumière, des ombres dans le même sens.
- [ ] Portes à la taille des habitants, aucun objet qui flotte (ombre de contact partout).
- [ ] Au moins trois détails racontent la vie du lieu.
- [ ] Consignes de Théo relues, choses inventées signalées.

## 11. Décors vus de côté, en couches (veille du 29/12/2026)
Pour les décors de l'aventure et les scènes animées. Mesures sur 31 paysages de Pixel-boy découpés en plans (`pieces/externes/pixelboy_couches`).
Nouvelles règles, pas encore essayées sur un de nos décors.

### Trois ou quatre plans, pas plus
| Plan | Surface | Clarté (0 à 100) | Contraste interne | Couleurs | Rôle |
|---|---|---|---|---|---|
| 1. Ciel, brume, mur du fond | 100 % | 86 | 3 | 4 | la lumière et l'heure |
| 2. Lointain | 43 % | 73 | 5 | 5 | où l'on est |
| 3. Sol et avant-plan | 18 % | 71 | 5 | 4 ou 5 | où l'on marche |

Valeurs médianes des 22 paysages d'au moins trois plans. [M]
- **Le contraste interne monte quand on s'approche** : vrai pour 17 paysages sur 22. C'est la règle la plus sûre, plus que « le fond est plus clair » (14 sur 22). [M]
- **De nuit, sous l'orage ou dans une grotte, c'est l'inverse** : le fond garde la lumière (lune, éclair, fissure) et l'avant-plan devient une silhouette presque noire. [M]
- Un plan tient en **3 à 7 couleurs**. Plusieurs plans simples valent mieux qu'un seul plan détaillé. [M, S20]
- Hollow Knight sépare aussi en trois : le plan de jeu a les contours les plus nets et le plus fort contraste, le blanc est gardé pour les personnages, le noir pour l'avant-plan. [S19]

### Faire ressortir le personnage
1. **Trois gris suffisent.** Peindre le décor en trois gris (fond, sol, obstacles) : si l'on ne voit pas où marcher, ne pas ajouter de détail. [S21]
2. **Liseré clair sur le bord du sol**, et le fond le plus sombre juste derrière ce bord. [S21]
3. **Chaud devant, froid derrière** : un liseré brun-rouge discret avance, un bleu recule. L'inverse se tente, avec prudence. [S21]
4. Le dessus du sol est légèrement incliné vers le fond, l'herbe **recouvre un peu les pieds** : le personnage est posé dedans, pas dessus. [S20]
5. Montrer ce qui porte le sol : racines, étais, pierres. [S20]
6. Une lumière désigne l'endroit important : lanterne, fenêtre, luciole. Le joueur apprend à la suivre. [S19]

### Donner de la profondeur
- **Un élément trop grand pour l'image** : tronc géant, arche, branche qui sort du cadre au premier plan. [S22]
- Un voile de brume entre deux plans coûte peu et sépare bien. [S19]
- Un détail du fond annonce la suite : une forme aperçue au loin avant qu'on la rencontre. [S19]

### Faire glisser les plans (parallaxe)
- Vitesses en **pixels entiers**, du plus lent (fond) au plus rapide (devant) : par exemple 1, 2 et 4 px. En dessous d'un pixel par image, le décor tremble. [S23]
- La largeur de l'image se divise exactement par la vitesse, sinon la boucle saute. [S23]
- Dans un plan qui se répète, **aucun objet remarquable** : l'œil le voit revenir. Le mettre dans un plan qui ne se répète pas. [S23]
- Chez nous le personnage reste souvent sur place : un glissement de 2 à 4 px pendant un mouvement de caméra suffit. [M]
- Ne rien laisser vide sous la scène : le sol du bas de l'écran est dessiné et vit aussi (retour de Théo, 28/12/2026).

### Ordre de travail
Une phrase (lieu, heure, humeur), trois gris, un aplat par plan, lumière, repère, détails du plan de jeu seulement, animation (section 9), puis poser Elodie et contrôler en gris.

## 12. Un beau paysage (seconde veille du 29/12/2026)
Essai complet : `outils/moteur/essai_vallee.py` (hors histoire, à juger par Théo). Un seul dessin, quatre heures.

### Les valeurs d'abord : quatre plans, quatre clartés [S24]
La lumière vient du ciel : plus une surface lui fait face, plus elle est claire.

| Plan | Règle | Notre vallée, plein jour (0 à 100) [M] |
|---|---|---|
| Ciel | le plus clair | 73 |
| Sol à plat (champs, eau) | ensuite | 61 |
| Pentes, collines | plus sombres | 44 |
| Arbres, falaises (debout) | les plus sombres | 28 |

- Exceptions : la neige passe devant le ciel ; au lever et au coucher, les pentes face au soleil s'éclairent ; la nuit, peu d'écarts et de grandes masses ; la brume éclaircit tout ce qui est debout. [S24]
- Vérifier en gris, ou en plissant les yeux. Erreur courante : un sol trop sombre. [S24]

### Le ciel fait la moitié de l'image
- **Deux dégradés, pas un** : du haut vers l'horizon, et du côté opposé vers le soleil. Les quatre coins du ciel ont quatre couleurs différentes. [S25]
- Chez nous : 12 couleurs en bandes franches, bords étirés en longueur, aucun tramage. [M]
- Soleil bas : bleu profond en haut, jaunes et rouges éteints à l'horizon, ombres bleutées au sol. [S26]
- **Nuages en perspective** : grands et détaillés en haut, petits, plats et serrés vers l'horizon. Base plate, dessus en boules de trois tailles, un seul côté éclairé. [S16, S17, M]
- Les nuages ont leur propre couche et défilent sans fin, hors de la boucle du décor : ils ne reviennent jamais en arrière. [M]
- **L'eau prend la couleur du ciel**, pas un bleu à elle. Un gris-bleu sous un ciel orange se voit tout de suite (erreur de notre premier jet). [M]

### Composer
1. Vignettes en noir et blanc d'abord, puis une seule vedette (ici le village), posée au tiers. [S27]
2. Un chemin pour l'œil : la rivière en S part du premier plan et passe près du village.
3. **Un premier plan sombre qui déborde du cadre** (le chêne) : il donne l'échelle et fait paraître le reste lumineux.
4. Alterner clair et sombre d'un plan à l'autre ; tailles et écarts inégaux.
5. Extraire l'essentiel et l'accentuer, ne pas tout rendre. Une vingtaine de couleurs de base suffit à Kazuo Oga, décorateur de Ghibli ; peu de détails, mais soignés. [S28]
6. Tout au loin, plus aucune parcelle ni haie : de longues bandes calmes. Les petites formes y deviennent du bruit (erreur de notre premier jet). [M]

### Changer d'heure
Trois teintes de lointain, pas une : la brume, les montagnes et l'eau ont chacune la leur (`HEURES` dans l'essai). Avec une seule, les montagnes disparaissent dans le ciel. [M]

## Sources
- S1. CityCraft, dix conseils pour des villes de jeu : https://filmstories.co.uk/features/citycraft-ten-tips-for-building-better-game-cities/
- S2. Planifier une ville de jeu : https://80.lv/articles/planning-of-video-game-cities/
- S3. Villes ouvertes crédibles : https://80.lv/articles/hidden-design-decisions-behind-believable-open-world-cities
- S4. Eastward, décors en pixel art : https://www.gamedeveloper.com/art/eastward-s-creators-share-insights-on-making-pixel-art-adventures
- S4b. Slynyrd 6, lumière et ombre : https://www.slynyrd.com/blog/2018/6/15/pixelblog-6-light-and-shadow
- S5. Liberated Pixel Cup, guide de style : https://lpc.opengameart.org/static/LPC-Style-Guide/build/styleguide.html
- S6. Slynyrd 43, sols et murs vus de haut : https://slynyrd.com/blog/2023/3/26/pixelblog-43-top-down-tiles-part-2 ; A. Lindqvist : https://www.androidarts.com/pixtut/pixelart.htm
- S7. Ikenfell, langage visuel : https://gamedeveloper.com/design/the-art-visual-language-of-ikenfell
- S8. Maisons et intérieurs, analyse de jeux 16 bits (B. Crosley) : https://blakecrosley.com/blog/pixel-art-structures-on-iphone
- S9. Slynyrd 51, bâtiments : https://www.slynyrd.com/blog/2024/7/25/pixelblog-51-city-builder
- S10. Slynyrd 45, briques et murs : https://www.slynyrd.com/blog/2023/7/21/pixelblog-45-bricks-walls-doors-and-more
- S11. Slynyrd 2, textures : https://www.slynyrd.com/blog/2018/2/15/pixelblog-2-texture
- S12. Slynyrd 57, châteaux : https://www.slynyrd.com/blog/2025/7/28/pixelblog-57-knights-monsters-amp-castles
- S13. Slynyrd 44, arbres : https://www.slynyrd.com/blog/2023/5/22/pixelblog-44-top-down-trees
- S14. Slynyrd 13, rochers : https://www.slynyrd.com/blog/2019/1/22/pixelblog-13-rocks ; Slynyrd 21, objets : https://www.slynyrd.com/blog/2019/9/18/pixelblog-21-top-down-objects
- S15. Slynyrd 10, eau : https://www.slynyrd.com/blog/2018/10/12/pixelblog-10-water-in-motion
- S16. Slynyrd 11, paysages : https://www.slynyrd.com/blog/2018/11/16/pixelblog-11-landscape-pixeling
- S17. Slynyrd 62, fonds de paysage : https://www.slynyrd.com/blog/2026/5/27/pixelblog-62-landscape-backgrounds
- S18. Graveyard Keeper, lumière et vent : https://www.gamedeveloper.com/programming/graveyard-keeper-how-the-graphics-effects-are-made ; monde en 16 bits (B. Crosley) : https://blakecrosley.com/blog/pixel-art-world-on-iphone
- S19. L'art de Hollow Knight (S. Mitchell) : https://medium.com/3d-environmental-art/the-art-of-hollow-knight-f4c05dda3882
- S20. Slynyrd 28, décors vus de côté : https://www.slynyrd.com/blog/2020/5/21/pixelblog-28-side-view-tiles
- S21. Séparer le sol et le fond (A. Saltsman, sur Metroid Fusion) : https://www.gamedeveloper.com/art/sexy-tiles-sidescrollers
- S22. Profondeur dans un monde en pixel art, Return : https://jesseeisenbart.itch.io/return-alpha/devlog/384936/return-devlog-02-creating-visual-depth-in-a-2d-pixel-world
- S23. Slynyrd 23, parallaxe : https://www.slynyrd.com/blog/2019/11/12/pixelblog-23-parallax-scrolling
- Mesures de la section 11 : Pixel-boy https://github.com/sparklinlabs/superpowers-asset-packs
- S24. Théorie des angles de Carlson : https://theartistsroad.net/articles/thecarlsontheoryofangles
- S25. J. Gurney, les deux dégradés du ciel : https://gurneyjourney.blogspot.com/2011/02/
- S26. J. Gurney, l'heure dorée : https://gurneyjourney.blogspot.com/2008/01/
- S27. Slynyrd, « Sky Pit », « Amnesic Valley » et « Golden Romance », récits de trois paysages : https://www.slynyrd.com
- S28. Ce que Kazuo Oga a en tête quand il peint : https://animationobsessive.substack.com/p/what-kazuo-oga-thinks-about-when
