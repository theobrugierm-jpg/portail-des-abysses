# Guide des armes et objets

Pour dessiner une arme en sprite d'objet 64×64 (règle de Théo), puis la mettre dans une main. Veille du 23/12/2026.
Lire d'abord [GUIDE-CREATION.md](../GUIDE-CREATION.md). Cristaux et lames magiques : aussi la section 12 de `GUIDE-STYLE.md`.
**[S…]** = source, **[M]** = mesuré ou décidé chez nous.

## 1. Avant de dessiner
- **Qui la porte, et comment se bat cette personne ?** L'arme prolonge le caractère. [S1]
- **Une seule idée forte** : lame fendue, flamme, meule de fromage, branche vivante. Peu de pièces, très expressives. [S2]
- **Partir d'une vraie arme**, garder sa construction, puis exagérer une partie. Chaque pièce a une fonction ; une forme qui contredit l'usage paraît fausse. [S2]
- **Montrer où on la tient.** La prise se lit au premier regard. [S1, S2]
- Dessiner **6 à 10 silhouettes noires** et n'en garder qu'une. Petits changements d'angle, grand changement de caractère. [S3]
- La forme parle : long et fin = portée, perçant ; trapu et carré = lourd, court ; rond = doux ou étrange. [S1]

## 2. Proportions

Repère réel, une réplique d'épée longue anglaise : lame 85 cm sur 111 au total, garde 19 cm, poignée 14 cm, lame large de 4,5 cm. [S4]

| Pièce | Vraie épée longue | Dans un sprite 64×64 [M] |
|---|---|---|
| Lame | 3/4 de la longueur | 3/4 à 4/5 |
| Garde | environ 1/6 de la longueur | 1/5 à 1/3 : on l'agrandit, elle porte le caractère |
| Poignée | 1/8, jusqu'à 1/4 à deux mains | jamais plus courte que les mains qui la tiennent |
| Largeur de lame | 1/19 de sa longueur | 1/6 à 1/8 : à l'échelle réelle elle ferait 2 ou 3 px |

- **Une seule partie exagérée à la fois.** Lame énorme : garde sobre. Garde spectaculaire : lame simple. [M]
- Poignée **longue et fine**, pommeau **petit** : l'erreur classique est l'inverse. [S5]
- Claymore : bras de garde qui montent un peu vers la lame. Grande épée à deux mains : crochets au cinquième de la lame. [S6]
- Hache et marteau : la masse est au bout. Manche fin, tête compacte et sombre dessous, tranchant clair. [M]
- Arc : poignée épaisse, branches qui s'affinent vers les pointes, corde d'un pixel **continu**. [M]
- Lance : hampe droite d'épaisseur constante, fer qui se détache par sa couleur, une bague entre les deux. [M]

## 3. Ordre de travail
1. Silhouette pleine, en diagonale à 45° : marches parfaitement régulières et longueur maximale dans le cadre.
2. Une couleur par pièce : lame, garde, poignée, pommeau.
3. **Deux faces de lame** : une claire, une sombre, séparées par l'arête. Pas de ligne moyenne au milieu : la lame paraît creuse. [S5, S6]
4. Ombre de la garde sur la poignée et sur la base de la lame : elle sépare les pièces et donne de l'épaisseur. [S5, S6]
5. Poignée ombrée comme un cylindre, puis lanière ou gravures en biais. [S6]
6. Éclats, en dernier : 1 à 3 paquets, jamais tout le long.
7. Contour coloré, puis runes et couche magique séparée.

## 4. Rendre la matière

| Matière | Recette |
|---|---|
| Acier poli | gris **bleuté**, contraste plus fort que ce qui semble naturel ; une bande claire, un bord net et un bord qui fond, une bande sombre juste à côté [S5, S7] |
| Vieux fer | contraste plus faible, quelques entailles sur le tranchant, rouille en paquets irréguliers dans les creux [S7] |
| Or, laiton | ombre brun rouge, clair jaune, un éclat presque blanc par pièce [M, S8] |
| Bois | peu de reflets ; 2 ou 3 veines longues et des nœuds, plutôt que du grain partout |
| Cuir | reflet large et doux ; tours de lanière réguliers en biais |
| Gemme | éclat blanc de 2×2 px et **peu** de tons intermédiaires [S5] |

- Le métal **reflète son entourage** : bleuté sous le ciel, orangé près d'un feu, rouge près d'une cape. Une touche suffit. [S8]
- Neuf ou usé ? À décider avant : cela change tout le rendu. [S5]

## 5. Se voir sur tous les décors

Mesure du 23/12 avec `controle_lisibilite.py` : part du bord de l'arme qui se détache du fond. [M]

| Arme | Nuit | Herbe | Neige |
|---|---|---|---|
| Cendrelame endormie | 33 % | 71 % | 91 % |
| Cendrelame embrasée | 60 % | 69 % | 67 % |
| Lance de Théo endormie | 33 % | 88 % | 82 % |
| Bâton de Robin (V1) | 37 % | 83 % | 82 % |
| Arc de Lisa, formes 1 à 4 | 34 à 44 % | 77 à 80 % | 78 à 89 % |
| Lame fendue de Samson, endormie | 47 % | 80 % | 73 % |

- **La nuit est notre point faible.** Une lame sombre à contour sombre disparaît. Pour les prochaines : une arête claire continue du côté de la lumière,
  même fine ; c'est elle qui sauve la lame de Samson. Repère proposé : 45 % ou plus sur la nuit.
- **La corde claire de l'arc disparaît sur la neige.** Pour une scène enneigée, la dessiner en ton moyen.
- Dans la main, l'arme se détache aussi **du personnage** : lame claire devant une tenue sombre, ou l'inverse. Jamais le même ton que le gant ou le plastron. [S9]
- Une arme de face ou pointée vers nous ne se lit pas : la montrer de profil, hors du corps.

## 6. Évolution d'une arme
- La **silhouette de base reste reconnaissable** : on garde l'idée forte et on ajoute une couche par palier (matière, garde, runes, puis magie). [M]
- Une nouveauté visible **en silhouette noire** à chaque palier, sinon l'évolution passe inaperçue. [M]
- Endormie : runes éteintes, 20 à 30 couleurs. Éveillée : même dessin, runes claires et une couche de magie à part. [M]
- La magie part d'un endroit précis (runes, gemme, tranchant) et teinte la pièce voisine, pas toute l'arme. [M]

## 7. Dans la main et en mouvement
- **Mains et arme forment une seule pièce** qui tourne (retour de Théo, `GUIDE-COMBAT.md`).
- Faire tourner un sprite produit des trous et des bavures dans les contours fins, même avec un bon algorithme. S'en servir comme **ébauche**,
  puis reprendre au pixel. Essayer l'angle voisin de quelques degrés : le résultat change beaucoup. [S10]
- Pour les traits d'un pixel (corde, chaîne), redessiner la ligne à chaque pose au lieu de la tourner. [M]
- Coup de taille : la lame saute d'un bout à l'autre de l'arc en une image. L'arc est une **ellipse**, plein, avec les deux tons les plus clairs de l'arme,
  puis un reste qui rétrécit à l'image suivante. [S11]

## 8. Petits objets
- Taille accordée au décor où ils sont posés ; **6 couleurs environ** pour un petit objet. [S12]
- Un seul mouvement d'attente : éclat pour l'or, flottement pour le magique, rebond pour ce qui est au sol. [S12]
- Plus l'objet est rare, plus sa mise en scène est riche. [S12]

## 9. Contrôle avant de montrer à Théo
- [ ] En noir, on reconnaît le type d'arme **et** à qui elle est.
- [ ] Une seule partie exagérée, prise visible, poignée assez longue.
- [ ] Deux faces de lame, une ombre sous la garde, 1 à 3 éclats.
- [ ] `python3 outils/controle_lisibilite.py arme planche.png arme.png` : lisible sur les trois décors.
- [ ] Vue dans la main du personnage, à taille réelle.
- [ ] Endormie et éveillée ont exactement le même contour, hors magie.

## Sources
- S1. Room 8, dessin d'armes : https://room8studio.com/news/the-secrets-of-weapon-design-for-video-games
- S2. 80 Level, notes sur l'arme : https://80.lv/articles/notes-on-weapon-concept-art
- S3. Clip Studio, armes de fantasy : https://tips.clip-studio.com/en-us/articles/2199
- S4. Mesures d'une réplique d'épée longue anglaise : https://myarmoury.com/review_aa_els.php ; fourchettes : https://en.wikipedia.org/wiki/Longsword
- S5. Critiques d'épées sur Pixel Joint : https://pixeljoint.com/Forum/printer_friendly_posts.asp?TID=8931 et https://pixeljoint.com/forum/printer_friendly_posts.asp?TID=13162
- S6. Tutoriel d'épées en 16, 32 et 48 px : https://itch.io/t/2755899/pixel-tutorial-sword
- S7. Dessiner le métal : https://design.tutsplus.com/tutorials/how-to-draw-metal--cms-28354
- S8. Armures, wiki de Wesnoth : https://wiki.wesnoth.org/Armour_Tutorial
- S9. Lisibilité de l'arme : https://medium.com/@xavierck/character-readability-in-team-fortress-2-and-overwatch-68c41d454465
- S10. Rotation cleanEdge et RotSprite : https://community.aseprite.org/t/cleanedge-rotation-algorithm-implementation/20371
- S11. Traînées d'armes, Wesnoth : https://wiki.wesnoth.org/How_to_create_motion_blurs
- S12. Slynyrd 24, objets : https://www.slynyrd.com/blog/2019/12/21/pixelblog-24-items
