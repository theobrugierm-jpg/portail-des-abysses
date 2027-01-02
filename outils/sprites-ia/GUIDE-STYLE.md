# Guide de style des sprites de combat (v2, 15/12/2026)

Règles chiffrées tirées de mesures sur un grand nombre de sprites du genre (proportions, nombre de couleurs,
contours, durées d'animation). Seuls des ratios en sont tirés : aucun pixel ni aucune palette n'est repris.
Vérificateur : `verif_style.py`. Outils : `style64.py`. Exemples validés : `lisa-f1..f4.png`, `elodie-f1..f4.png`, `ormond-f1/f2.png`.

## 1. Cadre et proportions
- Toile 64×64. Commun : **49 px de haut** (45 à 54), 50 px de large en moyenne (armes et capes comprises).
- **2,5 têtes** de haut (2,1 à 3,0). Tête ≈ 20 px, zone de peau du visage ≈ 9 px de haut.
- Visage minuscule : yeux de 1-2 px, ombre du nez 1 px, **pas de bouche**.
- Pieds à 1-3 px du bas, ombre au sol dessinée **à part** (ellipse sombre semi-transparente, fixe pendant l'attente).
- Héros et alliés tournés vers la droite, ennemis vers la gauche.

## 2. Ordre de construction
1. Silhouette pleine : masse compacte + pointes qui dépassent (mèches, cape, coiffe, arme).
2. Aplats par matière (ton moyen de chaque rampe).
3. Ombres : lumière **en haut et côté regard** ; ombre en bas et à l'arrière.
4. Reflets : 1 ton plus clair sur les bords éclairés, puis 1-3 px presque blancs sur le métal, l'or, les yeux
   (pas sur la peau : son ton le plus clair reste rosé, ex. #f8d2ae).
5. Contour sélectif coloré (section 4).

## 3. Couleurs (mesuré)
- **30 à 48 couleurs** par sprite commun (médiane 37), et non ~25 : on gagne en richesse avec plus de tons
  par matière, pas avec plus de teintes.
- **2 à 4 familles de teintes** (médiane 3) : une dominante liée à l'élément + accents.
- **~12 % de pixels neutres** (acier, lin, gris, blanc cassé) : ils font ressortir la dominante. À ne pas oublier.
- Rampes de 4-5 tons par matière, la matière dominante en cumule 8 à 11 (plusieurs matières de même teinte).
- **Décalage de teinte mesuré** de l'ombre vers le reflet :
  rouges, oranges, peaux, or : **+8 à +14° vers le jaune** ; cyans et bleus : **-9 à -20° vers le cyan** ;
  violets : **+13° vers le rose**. Les ombres sont plus saturées que les reflets (≈ -0,2 de saturation).
  `style64.py rampe '#3c8a3a' 5` génère une rampe qui suit ces règles.
- **Or** : ~2 % des pixels chez les communs (une boucle, un bouton), 5 % en Très rare, 7-8 % au-delà.
- Dominante par élément observée : Feu rouge ; Eau bleu-cyan ; Terre brun-rouge, ocre, olive ;
  Foudre orange-jaune (le plus d'or : 12 %) ; Lumière or-orange ; Ténèbres bleu-violet (le moins d'or : 3 %).
- Pas de tramage, pas de dégradé lisse.

## 4. Contours (mesuré, le point qui change le plus)
- **Pas de noir unique** : seuls 18 % des pixels de contour sont quasi noirs (cheveux noirs, cuir sombre).
- Le contour garde **la teinte de la matière voisine** (écart médian 5°) et reste **saturé** (≈ 0,7).
- Il est ≈ 35 points de luminosité sous l'intérieur (sur 255) : foncé, mais pas noir.
- **Contour du haut 40 % plus clair que celui du bas**, et légèrement plus clair côté regard.
- En rareté élevée, le contour s'éclaircit encore (même luminosité que l'intérieur côté lumière).
- Outil : `style64.py appliquer entrée.png sortie.png droite` remplace un contour noir par ce contour sélectif.

## 5. Détails et pose
- Chaque pièce importante a son liseré et son reflet ; l'or arrive surtout avec les évolutions.
- Coiffe marquante pour reconnaître le personnage de loin.
- Jambes écartées et fléchies, buste penché vers l'avant, arme en diagonale, cheveux et cape au vent.

## 6. Animations (mesuré)
- **Attente** : 4 poses × 12/60 s (0,2 s chacune, boucle de 0,8 s) à toutes les raretés. Tout le corps est
  redessiné (~70 % des pixels bougent), le haut descend de **0 / 1 / 2 / 1 px** (respiration), pieds fixes.
  `style64.attente(img, hanche)` produit une base en décalant le haut du corps ; à retoucher à la main
  (mèches et cape en retard d'une image).
- **Déplacement** : 1 seule pose, le sprite glisse.
- **Attaque d'un commun** : ~12 poses, 1,4 s au total. Anticipation courte (3-5/60 s), pose armée tenue 18/60 s
  avec l'arme ~13 px au-dessus de la tête et les genoux fléchis de ~5 px, coup très rapide (2-4/60 s)
  avec l'arme ~20 px devant la silhouette, impact tenu 18/60 s, retour en 3-4 poses. Gabarit : `style64.ATTAQUE`.
- **Effets** (traînées, éclairs, flammes) : jamais peints sur le personnage, toujours en couche séparée en
  mélange additif. Absents chez les communs, fréquents dès le Très rare, nombreux au-delà.
- Les communs sont dessinés en une pièce par pose (+ l'ombre) ; le découpage en membres n'arrive qu'en haute rareté.

## 7. Évolution entre formes (mesuré sur 1 140 paires base → évoluée)
- Taille : **+9 à +19 % par palier**, un peu plus en largeur qu'en hauteur (cape, arme, pose plus ouverte).
  Sur notre toile 64 : Commun 48 px, Rare 52, Très rare 56, Épique 60 (au-delà, passer à une toile plus grande).
- Couleurs : +46 % au 1er palier, puis +3 à +12 % seulement : la richesse vient d'abord, ensuite les détails.
- La dominante est conservée dans ~60 % des cas ; chez nous on la garde toujours (identité de l'élément).
- Or : +1 point par palier environ ; effets et aura réservés aux derniers paliers.

## 8. Repères chiffrés pour le vérificateur
`python3 verif_style.py sprite.png` mesure hauteur, têtes, couleurs, familles, neutres, or, reflets
et les 4 indicateurs de contour, et dit OK / BAS / HAUT par rapport aux fourchettes des communs.
Les écarts ne sont pas des fautes : ils signalent ce qui s'éloigne du genre (ex. Lisa forme 1 est un peu plus
élancée, 3,06 têtes).

## 9. Rampes de Lisa (exemple v1)
- Tissu vert : #041a18 #08362a #105c3c #26884a #66bc58
- Or : #3a1c00 #8c4a00 #d88000 #ffc818 #fff4b4
- Cheveux : #1e0e0c #46241a #74442a #a46c3c #d8a464
- Cuir : #180c10 #38201e #643828 #945a34 #c48a4c
- Peau : #7a3428 #c86a52 #f4a07c #f8d2ae (le #fde4cc de la v1 est trop blanc)

## 10. Outils
- `style64.py` : rampes, contour sélectif, attente, ombre, gabarit d'attaque, export GIF.
- `verif_style.py` : contrôle chiffré d'un sprite.
- `planche_controle.py` : taille réelle, silhouette et ressemblance entre personnages (section 12).
- `../pieces/capture_vers_sprite.py` : retrouve le vrai sprite (grille d'origine, fond enlevé) dans une capture d'écran agrandie.

## 11. Leçons des sprites que Théo apprécie (23/12/2026)
Quatre sprites choisis par Théo, étudiés un par un : une mage de feu au manteau rouge, un sabreur aux cheveux blancs,
une elfe archère en blanc, un chevalier en armure verte. **On en reprend les principes, jamais les pixels, les palettes ni les tenues.**
Auteurs inconnus : les sprites et leurs pièces ne sont pas dans ce dépôt.

### Ce qu'ils ont de différent de nos sprites de combat
| | Mage | Sabreur | Elfe | Chevalier | Nos formes 1 |
|---|---|---|---|---|---|
| Hauteur du corps (sans flamme, queue de cheval ni plumet) | 79 px | 88 px | 105 px | 165 px | 48 à 54 px |
| Têtes de haut (compté à la main) | 4,7 | 5,2 | 5,7 | 5,1 | 2,8 à 3,9 |
| Pixels sombres / très clairs | 43 % / 9 % | 35 % / 28 % | 37 % / 34 % | 31 % / 4 % | environ 50 % / 12 % |
| Pixels peu saturés | 12 % | 54 % | 56 % | 60 % | 0 à 8 % |

Ils sont plus grands et plus élancés que nos sprites 64×64. Leur finesse vient en partie de cette taille :
elle ne se retrouve pas entièrement en 64 px. Les règles 1 à 10 restent valables pour les sprites de combat.

### À reprendre à toutes les tailles
1. **Une idée par personnage, lisible en silhouette noire** : manteau évasé et main levée ; queue de cheval et fourreau en diagonale ;
   oreilles pointues et arc ; plumet et épaulières. Une seule grande forme qui dépasse, le reste du corps est compact.
2. **Une grande zone calme à côté d'une zone riche.** Les détails se concentrent sur la tête, le col, la ceinture et les avant-bras.
   Le bas du manteau, le pantalon ou les jambes restent en aplats de 3 à 5 tons. Ne pas détailler partout.
3. **Des gris et des blancs cassés pour faire vivre la couleur.** Trois références sur quatre ont plus de la moitié de pixels peu saturés,
   et une ou deux couleurs vives seulement. Nos sprites en ont presque zéro : viser au moins 15 à 25 % (acier, lin, fourrure, cuir passé).
4. **Les ombres changent de teinte, elles ne font pas que foncer.** Rouge vif (6°) vers bordeaux (359°), puis prune (330°), puis bleu nuit (250°).
   Blanc : lavande dans l'ombre moyenne (245°), prune dans l'ombre profonde. Or : jaune (43°), ocre (31°), brun rouge (357°).
   Peau : pêche (25°), rose (10°), prune (335°).
5. **Le clair contre le sombre au bon endroit** : doublure presque noire derrière une robe claire, pan blanc devant un pantalon noir,
   col clair sous le visage. C'est ce contraste qui sépare les pièces, pas une ligne de contour de plus.
6. **Un liseré clair sur les bords de plaque** (1 px beige ou or) suivi d'une ligne sombre : l'armure se lit pièce par pièce
   sans ajouter de couleur. Un accent de couleur opposée (plastron et plumet roux sur armure verte) suffit à réveiller l'ensemble.
7. **Un col** (fourrure, écharpe, cape roulée) entre la tête et le torse. Il encadre le visage et évite l'effet « tête posée ».
8. **Cheveux en 2 ou 3 grosses masses**, une bande de reflet, puis quelques mèches de 1 px qui sortent du contour aux pointes.
   Jamais de rayures régulières. Deux longues mèches fines devant les épaules donnent tout de suite de la finesse.
9. **Visage très simple** : 7 à 9 px de large, œil de 2 px sombres et 1 px d'iris coloré, une ombre sous la frange.
   Expression par la paupière et l'angle de la tête. Une bouche de 1 px rosé n'apparaît que sur les visages de plus de 100 px de haut.
10. **Contour coloré, fermé, de 1 px** : prune pour le rouge, violet-gris pour le blanc, presque noir seulement pour l'armure et le cuir.
11. **Pose calme mais asymétrique** : poids sur une jambe, un bras occupé (arme, sort, hanche), l'autre détendu, pieds décalés de 3 à 8 px
    en hauteur. Les personnages gagnent du caractère sans pose de combat.
12. **La lumière d'un sort touche le personnage** : cœur blanc, puis jaune, orange, rouge en éclats carrés détachés,
    et quelques pixels jaunes sur l'épaule la plus proche.

### Ce qu'on ne reprend pas
- Les centaines de couleurs presque identiques de deux des quatre images (bruit d'image générée ou compressée) : garder nos 30 à 48 couleurs.
- Le tramage et les pixels isolés dans les cheveux : du bruit une fois réduit à 64 px.
- Les armes noires et fines de 1 px (l'arc de l'elfe) : elles disparaissent sur un décor sombre.

### Contrôle avant de montrer un nouveau personnage
Silhouette en noir reconnaissable ? Une zone calme et une zone riche ? Au moins 15 % de gris ou de blancs cassés ?
Ombres décalées en teinte ? Col ou écharpe sous le visage ? Un bras occupé ? Puis `verif_style.py`.

### Grand format : essai du 23/12/2026, non poursuivi
**Théo a arrêté cet essai : ne pas passer les personnages en grand format sans qu'il le demande.** Elodie est gardée comme
source d'inspiration dans la bibliothèque (`pieces/nos-sprites/elodie_grand/`, 3 sprites entiers et 14 pièces). Ses retours restent utiles :

Premier essai d'Elodie (107 px) refusé : « brut et grossier », il manquait de finesse et de style. Outils : `../grand-format/`.
- **Environ 175 px de haut, 5 à 5,5 têtes.** En dessous, mains, visage et plis deviennent des blocs.
- **Membres fins, articulations marquées** : cou 7 px, taille 19 px, avant-bras 6 à 7 px, cheville 7 px. Épaules tombantes, pas carrées.
- **Port droit** : tête à l'aplomb du bassin (décalage de 1 à 2 px au plus), cou visible, ligne d'épaules dégagée.
  Des cheveux qui cachent les épaules et une tête posée bas donnent l'impression d'un dos penché.
- **Une ligne de corps souple** : tissu et cheveux qui partent du même côté (le vent).
- **Lignes douces** : pas de trait noir dans la peau ni dans le lin ; plis d'un pixel continu, jamais en pointillé.
- **Yeux de 6 px de large** : cils épais, iris à deux tons, blanc de chaque côté. Bouche de 3 à 4 px, joues rosées.
- **Jupe en grands aplats** de 3 tons, 2 ou 3 plis qui partent de la taille, pas de rayures régulières.
- **Mains dessinées au pixel, doigt par doigt** (`Sprite.dessin`) : 12 à 16 px de long, pouce détaché, doigts de 2 px et de longueurs différentes,
  séparés par une ligne rosée qui s'éclaircit vers les jointures. Jamais une forme ronde avec deux traits.
- **Bras au repos** : ils tombent près du corps, coude à peine plié, la main devant la cuisse. Des bras écartés des deux côtés donnent un air tendu.
  L'objet tenu se rapproche du corps ; un peu de peau entre la manche et le poignet de cuir aide à lire l'avant-bras.

## 12. Coiffures et tutoriels partagés par Théo (23/12/2026)
Une planche de 11 coiffures posées sur la même tête, un tutoriel de cristal (signé Rappenem), un guide des angles isométriques
et un tutoriel « sprite 16 bits ». Mesures faites sur les images remises à leur vraie grille. Même règle qu'en section 11 :
on reprend la méthode, jamais les pixels ni les palettes ; les images restent hors du dépôt.

### Ordre de travail d'un nouveau personnage
1. **Choisir ce qui le distingue** : corpulence, pose, coiffure, objet. Il ne doit pas repartir du même corps que le précédent.
2. **Silhouette en un seul ton**, par blocs : tête, masse des cheveux, vêtement, jambes. Pas de détail tant qu'on ne reconnaît pas le personnage.
3. **Aplats**, une matière à la fois, 3 à 5 tons par matière.
4. **Ombres et lumières par paquets de pixels**, jamais en dégradé.
5. **Contour coloré**, puis éclats et contre-jour en dernier.
6. **Regarder à taille réelle** (`planche_controle.py`). Si le personnage devient une tache, refaire la silhouette, ne pas ajouter de détails.

### Cheveux
Sur une tête de 15 px, la même tête change complètement de caractère avec la seule coiffure. Pour diversifier, commencer par là.
- **Partir du crâne** : tracer le cercle du crâne, puis poser les cheveux autour. Ils dépassent de 1 à 2 px au-dessus
  et de 2 à 4 px devant ; à l'arrière, de 0 px (cheveux courts et plats) à 4 px (boucles). Des cheveux collés au crâne donnent un casque.
- **4 tons suffisent**, dans ces proportions : ombre 36 à 56 %, base 28 à 38 %, clair 13 à 27 %, reflet 3 à 5 %. L'ombre sert de contour et de fond.
  Nos cheveux actuels en comptent plus : 5 pour Tobie, 7 pour Robin, 11 pour Lisa, 16 pour Elodie. Viser 4 ou 5 pour les prochains.
- **Écart franc entre les tons** : chaque ton est environ 1,5 fois plus lumineux que le précédent pour des cheveux foncés, un peu moins pour des blonds.
- **La teinte tourne** : brun de 10° (ombre) à 26° (reflet), roux de 353° à 33°, violet de 253° à 281°.
  Le contour des cheveux blonds est vieux rose (8°), pas brun ni noir.
- **Le reflet est une bande brisée**, 5 à 6 px sous le sommet, coupée par les mèches. Pas un trait continu, pas de points éparpillés.
- **Les pointes font le style** :

| Effet voulu | Comment |
|---|---|
| Sage, net (carré à frange) | bas coupé droit, frange en ligne, mèches de 2 px séparées par des fentes d'ombre |
| Vif, garçon manqué (court ébouriffé) | pointes de 1 à 2 px qui sortent à l'arrière, à des hauteurs différentes |
| Doux (carré souple, ondulé) | bas qui rebique vers l'extérieur, contour en vagues |
| Froid, élégant (long et raide) | deux longs pans verticaux, bas en escalier, presque tout en ombre |
| Sauvage (long bouclé) | contour irrégulier des deux côtés, reflets aussi dans les longueurs |
| Précieux (anglaises) | bandes obliques alternant clair et ombre, chaque boucle plus étroite que celle du dessus |

- **La raie et la frange changent l'expression** : front dégagé en triangle = ouvert ; frange qui touche les cils = réservé ;
  grande mèche devant un œil = secret. L'oreille visible (2 à 4 px) allège un côté.
- Dessiner les cheveux **en pièce séparée du visage** : la même tête sert à essayer plusieurs coiffures.

### Cristaux, gemmes, lames et métal poli
Neuf étapes, utiles pour la magie, les pierres runées et les armes : croquis au trait ; contour propre et couleur unie ; **facettes** tracées ;
ombre et lumière, **un ton par facette** selon la position de la lumière ; lumières et ombres secondaires en bandes obliques dans les facettes ;
**éclats blancs** et contour coloré ; **contre-jour** d'une autre couleur du côté opposé à la lumière ; variation de teinte ; halo et finitions.
- Les arêtes sont plus claires que les facettes : ce sont elles qui donnent le volume.
- Le blanc pur est réservé à une ou deux facettes, en forme de facette et non en point.
- Le contre-jour (violet ou bleu sur un cristal rouge) reste sur le bord opposé à la lumière. Sur un personnage : 1 px sur le bord arrière,
  pour les formes évoluées ou une scène de magie seulement.
- Le halo est une couche à part, comme nos effets (section 6).

### Angle de vue
Nos sprites de combat sont vus de côté : ceci ne sert que pour **un personnage posé dans un lieu vu de haut** (villages, places).

| Hauteur de la caméra | Hauteur théorique du corps | Usage |
|---|---|---|
| 30° (sol en losange 2:1) | 87 % | visages et tenues lisibles : **à choisir par défaut** |
| 35,3° (isométrique exact) | 82 % | intermédiaire |
| 45° | 71 % | grille du sol très lisible, visage écrasé |

- Le pourcentage est le cosinus de l'angle. Sur les mannequins du guide, l'écart dessiné est plus faible : 51, 50 et 47 px de face.
- Plus la caméra monte, plus la tête prend de place et plus le torse et les jambes se tassent.
- Garder un seul angle dans une même image, bâtiments compris. L'ombre se pose sur le sol, à plat.

### Ce qu'on ne reprend pas
Le tutoriel « 16 bits » a un texte en partie illisible et des chiffres incohérents. On n'en garde que ce qui recoupe nos mesures
(silhouette d'abord, 3 à 5 tons par matière, ombres par paquets, contrôle à taille réelle). On écarte :
- le **contour noir pur** : le nôtre garde la teinte de la matière (section 4) ;
- la **bouche d'un pixel** en 64×64 : nos sprites de combat n'en ont pas (section 1).

### Contrôle : `planche_controle.py`
`python3 planche_controle.py planche.png nouveau.png lisa-f1.png elodie-f1.png tobie-f1.png robin-f1.png ormond-f1.png samson-f1.png`
montre chaque sprite à taille réelle, en gris et en silhouette, compte les pixels isolés et compare les silhouettes deux à deux.
- Repères du 23/12 : nos personnages vont de 0,48 à 0,70 de ressemblance. Le maximum est Lisa / Elodie, puis Ormond / Samson (0,67).
  **Un nouveau personnage doit viser moins de 0,60 avec chacun des autres.** C'est un signal, pas une note : la pose et l'arme comptent aussi.
- Pixels isolés : 4 à 12 % chez nous, 3 à 7 % sur les quatre références de la section 11. Au-dessus de 8 %, regarder si ce sont des détails voulus ou du bruit.

## 13. Du croquis au sprite : traits, ombres et matières (23/12/2026)
Tiré de l'article de Livresquare partagé par Théo, « Créer de l'art de personnage pixel : du croquis au sprite »
(https://tips.clip-studio.com/fr-fr/articles/11408). Il porte sur des sprites de 256 px de haut pour dialogues et romans visuels :
on n'en garde que ce qui vaut aussi pour nos sprites de combat, et ce qui complète les sections 1 à 12.

### Passer d'une idée à la petite taille
- **Le sprite adapte le croquis, il ne le réduit pas.** Ce qui se perd parmi les petits détails est agrandi (bout de manche, main, boucle)
  ou supprimé. Une expression trop fine est remplacée par une plus simple.
- Réduire ou agrandir une image toujours **au plus proche voisin** (`Image.NEAREST`), jamais avec lissage.

### Des lignes propres
- **Une seule épaisseur de trait** dans tout le sprite : 1 px. Pas de coin doublé par accident.
- **Des marches régulières** : une diagonale avance par paquets égaux (2, 2, 2), une courbe par paquets qui changent peu à peu (4, 3, 2, 1, 1, 2, 3, 4).
  Un pixel seul au milieu d'une suite de 2 fait une bosse.
- **Une cassure voulue est permise** là où elle décrit la forme : pointe de mèche, coude, coin d'armure. Partout ailleurs, la corriger.

### Ombres
- **Jamais d'ombre « en oreiller »** : assombrir tout le tour d'une pièce en gardant le centre clair l'aplatit.
  L'ombre suit la lumière (en haut, côté regard) et le volume : chaque pièce a un côté clair et un côté sombre.
- **1 à 3 tons d'ombre par matière.** Au-delà, l'ombre devient boueuse à cette taille.
- **Liseré de passage** (facultatif) : 1 px d'une teinte plus vive entre la lumière et l'ombre, surtout sur la peau (rosé) et les tissus clairs.
- **Une ombre n'est pas uniforme** : l'éclaircir légèrement à un endroit suffit à donner du détail sans ajouter d'objet.

### La matière se lit au reflet
| Matière | Reflet |
|---|---|
| Métal poli, or, gemme | petit, presque blanc, bord net, à côté d'une ombre profonde |
| Cheveux, cuir ciré, soie | clair, en bande brisée |
| Laine, lin, cuir passé | un seul ton au-dessus de la base, large, sans blanc |
| Pierre, bois | presque pas de reflet, le relief vient des ombres |

Dans un même personnage, la matière la plus brillante est celle qu'on veut faire remarquer. Si tout brille, rien ne ressort.

### Lumière réfléchie
- Le bord d'une ombre reçoit un peu de la couleur voisine : 1 px, plus clair que l'ombre, **toujours plus sombre que la zone éclairée**.
- Sa couleur vient de ce qui éclaire (feu, magie, neige, coucher de soleil). La même touche sur plusieurs matières **lie la palette**.
- Même réserve que le contre-jour de la section 12 : formes évoluées et scènes, pas les formes de base.

### Montrer le résultat
Exporter en PNG, agrandi d'un **nombre entier** (×4, ×5…) au plus proche voisin. Un petit sprite envoyé tel quel est étiré et flouté par les sites.

### Ce qu'on ne reprend pas
- **Tramage** (damiers, lignes) : écarté par les sections 3 et 11, il fait du bruit en 64 px.
- **Dégradés, flou sur les joues, modes de fusion, postérisation** : ils multiplient les couleurs presque identiques, puis les réduisent au hasard.
  Nos rampes de 3 à 5 tons donnent un résultat plus net.
- **Adoucir le contour extérieur** par des tons intermédiaires : le sprite change de décor, un halo apparaîtrait. À l'intérieur, un ton intermédiaire
  reste possible sur une courbe, au cas par cas.
- La toile de 128×256 : le grand format est un essai arrêté (section 11).

### À vérifier en plus avant de montrer un personnage
Diagonales régulières ? Aucune pièce ombrée tout autour ? Une seule matière qui brille vraiment ? Rien d'important perdu à taille réelle ?

## 14. Compléments de la veille du 23/12/2026 : clarté, corps, visage, créatures
Règles communes à tous nos dessins, décisions et limites de la veille : `../GUIDE-CREATION.md`. Armes : `../armes/GUIDE-ARMES.md`.
Ici, seulement ce qui manquait aux sections 1 à 13.

**Bras à la bonne longueur (retour de Théo, 27/12/2026, scène du dîner).** Ne jamais étirer un bras pour atteindre un objet : on rapproche le personnage. Sur un sprite 64×64, compter 7 à 8 px de l'épaule au coude, puis 7 à 9 px du coude à la main ; à table, le coude est plié et la main repose près du corps.
Retour du 28/12/2026 sur Lisa, « ballants et trop longs pour son corps » : bras de 12 px en tout sur un corps de 50 px, main au plus à hauteur de hanche. **Le coude pointe toujours vers le bas ou l'arrière**, jamais vers le haut ni vers l'avant. Au repos, le bras longe le corps ; quand elle parle, seul l'avant-bras se lève. Pour toucher quelqu'un, passer l'arc dans l'autre main et s'approcher.

### Clarté : guider l'œil vers le visage
- **Du clair en haut vers le sombre en bas.** Tête et buste portent le contraste et la couleur vive ; jambes et pieds s'effacent. [P1]
- Mesure sur nos formes 1 (clarté moyenne du tiers haut, du milieu, du bas, de 0 à 1) :

| | Haut | Milieu | Bas |
|---|---|---|---|
| Tobie | 0,55 | 0,45 | 0,32 |
| Robin | 0,62 | 0,55 | 0,52 |
| Ormond | 0,48 | 0,40 | 0,34 |
| Lisa | 0,43 | 0,38 | 0,45 |
| Elodie | 0,40 | 0,41 | 0,44 |

  Tobie est le mieux guidé. Lisa et Elodie, aux cheveux sombres, ne le sont pas : elles sont validées, on n'y touche pas.
  Pour un nouveau personnage aux cheveux sombres, compenser : visage très éclairé, col clair, bottes et bas foncés.
- **Le menton fait de l'ombre sur le cou** : le visage ressort, et la tête ne paraît plus posée. Les reflets les plus clairs de la peau vont au visage. [P2]
- Écart d'au moins 0,15 de clarté entre deux pièces qui se touchent (manche et gant, cheveux et cape). Sinon, changer l'une des deux plutôt qu'ajouter un trait.

### Rampes
`style64.py rampe` donne maintenant des pas **égaux pour l'œil**. Avant, les deux tons les plus clairs du jaune et de la peau se confondaient.
Le ton du milieu n'est plus toujours exactement la couleur donnée. Les sprites déjà validés gardent leurs couleurs.

### Corps et pose
- Repères à vérifier sur le mannequin : **coude au niveau du nombril, poignet au niveau de l'aine**, cou large de la moitié aux deux tiers de la tête. [P3, P4]
- Ordre : fil de fer (l'énergie de la pose), blocs de couleur par membre, forme finale. L'habit vient **après** la pose. [P3, P4]
- **Personne ne se tient comme un poteau** : bassin incliné, une jambe porteuse. **Un pied de profil, l'autre tourné vers nous.** [P2]
- Le bras libre dit qui est le personnage : main sur le pommeau, pouce dans la ceinture, livre serré. [P2]
- Tissu : une zone claire et une zone sombre, deux ou trois plis partant d'un point de tension (épaule, ceinture, coude). [P2]
- Corpulence : fin = vif, large = solide. Chercher **l'asymétrie** : une épaulière, une mèche, une sacoche. [P1, P5]

### Contour entre deux pièces
Prendre la couleur de la pièce **la plus proche de nous**. Dans une même matière, un ton plus foncé suffit, ou pas de trait du tout.
Finir un trait intérieur en l'éclaircissant, ne pas l'arrêter net. [P6]

### Cheveux
Tracer les lignes de flux depuis l'**épi, à l'arrière du crâne**, avant de poser les masses (complète la section 12). [P7]

### Créatures et bestiaire
1. **Partir d'un vrai squelette** : l'animal réel de la section « Faune » de `CLAUDE.md`, puis agrandir, réduire ou ajouter **une** partie. [P8]
2. **La fonction décide** : lourd = gros os et pattes en colonnes ; grimpeur = griffes ; nocturne = grands yeux. Où vit-il, que mange-t-il ? [P8]
3. **Laisser la place de la chair** : une silhouette collée au squelette paraît raide. [P8]
4. **Familier et étrange ensemble** : une bête reconnaissable avec un seul trait surprenant. [P9]
5. **Rond = doux, pointu = dangereux.** La version corrompue garde la silhouette et y ajoute des pointes et une teinte froide.
6. **Tête travaillée, dos calme.** La fourrure se montre au contour, au cou et à la queue, pas sur tout le corps.
7. Commencer par une tache de couleur par partie du corps, sans contour ; une référence principale et plusieurs secondaires. [P10]
8. Montrer les pattes et l'appui : c'est ce qui rend la bête crédible. [P9]

**Premier essai de ces règles : Mâchefer, l'ours d'Ormond (validé par Théo le 23/12/2026).** Script réutilisable : `../machefer/`.
- Corps en 5 ou 6 masses courbes posées du fond vers l'avant, ombre par paquets de poils ; tête, griffes et runes dessinées au pixel. [M]
- Pattes un ton plus sombres que le buste, museau et collerette argentés : l'œil va à la tête. [M]
- La même tête sert à plusieurs poses : on ne change que la gueule et les paupières, et l'ours reste reconnaissable. [M]
- Une bête dressée ou à quatre pattes demande une toile 96×96, à la même échelle que le reste (sol à y = 94). [M]

Pour faire marcher une bête : `../combat/GUIDE-COMBAT.md`, partie 11.

**Eris, gardienne du Phare des Brumes (validée par Théo le 23/12/2026) : ses retours, valables pour tous.** Script : `../eris/eris.py`.
- Des aplats trop larges paraissent « simplistes » : dessiner plis, mèches et doigts au pixel, viser des aplats d'environ 2,5 px de large en moyenne.
- Une main n'est jamais une boule : poing aux doigts marqués sur le bord, main ouverte ou main au repos (`POING`, `OFFRE`, `REPOS` dans `outils/villageois/villageois.py`). [retour de Théo, 27/12]
- **Main ouverte** (trois planches de mains partagées par Théo le 01/01/2027, auteurs inconnus : méthode seulement, jamais les pixels). Exemples : `MAIN_HAUT` et `MAIN_BAS` dans `../naia/naia.py`.
  - Quatre doigts et un pouce, toujours comptés avant de montrer. Doigt = 1 px clair. [M]
  - **Jamais un peigne** : doigts en éventail, hauteurs différentes, majeur le plus long, deux doigts serrés et les autres écartés ; on voit le décor entre eux. [M]
  - Le creux entre deux doigts est sombre en haut et s'éclaircit vers la paume. [M]
  - Paume = une grande zone claire, une seule ombre du côté du petit doigt ou du talon ; le pouce part de côté, plus bas que les doigts. [M]
  - **Taille d'abord** : 8 à 9 px de large et 7 à 8 px de haut, doigts compris, soit bien moins que le visage. À 12 px et plus, Théo les juge « bien trop grandes ». À cette taille, doigts de 2 à 3 px séparés par un ton moyen, sans contour autour de chacun. [retour de Théo, 01/01/2027]
  - Les deux mains d'un personnage ne sont pas le miroir l'une de l'autre. [M]
  - Le coude se voit : un angle net, une pointe sombre dessous. [retour de Théo, 01/01/2027]
- **Petite mais adulte** (retours de Théo sur Léna, 02/01/2027). Exemple : `../lena/lena.py`.
  - Ce n'est pas la hauteur qui fait l'âge, c'est la tête : à 48 px, une tête de 21 px « fait trop enfant », une tête de 16 px convient. Visage étroit, menton en pointe, taille marquée.
  - **Cou** : plus étroit que la mâchoire, 2 px visibles. À 5 px il est « trop long » ; aussi large que le visage, il est « bizarre ». Intérieur clair, une seule rangée d'ombre sous le menton.
  - Les épaules commencent sous le menton, pas à sa hauteur, surtout avec une encolure ouverte.
  - Tenue simple : une couleur, une ceinture, un détail. Le visage et l'arme ressortent mieux.
- Un personnage corpulent garde des épaules, une taille et des jambes : le ventre avance, le corps ne devient pas un rond. [27/12]
- Un objet porté à l'épaule passe à côté de la tête : il ne croise ni le cou ni le visage. [27/12]
- Une arme ne sépare jamais la main de son avant-bras : poignet et manchette restent visibles, dans l'axe du bras.
- Bras courts : la main tient l'arme près du corps.
- Un couvre-chef suit l'arrondi et l'inclinaison du crâne : bord en biais, haut sur le front et bas sur la nuque, mailles courbes, mèches qui en sortent.

### À vérifier en plus
En gris, l'œil va-t-il au visage ? Cou dans l'ombre ? Coudes et poignets au bon niveau ? Un pied de face ? Une asymétrie ?

### Sources
- P1. https://medium.com/@xavierck/character-readability-in-team-fortress-2-and-overwatch-68c41d454465
- P2. https://www.moddb.com/games/innkeep/tutorials/eight-ways-to-improve-your-pixel-art-characters
- P3. Slynyrd 17, anatomie : https://www.slynyrd.com/blog/2019/5/21/pixelblog-17-human-anatomy
- P4. Slynyrd 49, anatomie réaliste : https://www.slynyrd.com/blog/2024/3/25/pixelblog-49-realistic-human-anatomy
- P5. Ikenfell : https://gamedeveloper.com/design/the-art-visual-language-of-ikenfell
- P6. Contours, Lospec : https://lospec.com/articles/pixel-art-outlines-part-2-using-color
- P7. Slynyrd 29, visages et cheveux : https://www.slynyrd.com/blog/2020/7/28/pixelblog-29-anime-faces-and-hair
- P8. Créature crédible, Clip Studio : https://tips.clip-studio.com/en-us/articles/2081
- P9. Dessiner de meilleures créatures : https://creativebloq.com/how-to/16-ways-to-draw-better-creatures
- P10. Slynyrd 57 : https://www.slynyrd.com/blog/2025/7/28/pixelblog-57-knights-monsters-amp-castles

## 15. Différencier les personnages et leur donner une vie (veille du 28/12/2026)
Pour répondre à la demande de Théo : des personnages variés dans un style cohérent.

### Une forme par personnage, une logique par peuple
- **Choisir une forme dominante avant tout détail** : rond = accueillant, carré = solide, triangle = vif ou dangereux. Deux formes qui se battent brouillent le personnage. [Q1]
- **Un peuple partage une logique, un personnage s'en écarte sur un point voulu.** Soldats d'Ardance : angles et symétrie ; gens d'Erigne : tissus souples, asymétrie, objets de métier. [Q1, M]
- La couleur confirme la forme, elle ne la remplace pas : en gris et en silhouette, on doit déjà distinguer deux personnages côte à côte. [Q1]
- Pour deux personnages qui voyagent ensemble, **trois écarts au moins** : hauteur, largeur, ligne dominante (Lisa haute et verticale, Elodie plus basse et plus large). [M]

### La pose de repos raconte le caractère
- Bras qui pend tout droit = personnage sans caractère. La main tient, touche ou protège quelque chose. [Q2 et retour de Théo]
- Écrire en une phrase ce que ses mains font quand on ne le regarde pas, puis dessiner cela. Lisa vérifie sa corde ; le père cherche le manche de sa hache. [M]
- Visage plus éclairé que le reste, cou dans l'ombre. [Q2]

### Garder les proportions en mouvement
- **Longueur et épaisseur des membres identiques sur toutes les images** : à cette taille, un pixel de plus se voit. [Q3]
- Compter les pixels épaule-coude et coude-main sur chaque pose, et refuser toute pose qui dépasse la pose de repos. [M, retour de Théo]
- Références de poses de profil à notre échelle : `pieces/externes/luizmelo` (attente, marche, course, coup, chute). S'en servir pour l'équilibre du corps,
  **ne pas copier le personnage** : notre visage, nos contours et nos rampes restent.

### Sources
- Q1. Langage des formes, RocketBrush : https://rocketbrush.com/blog/shape-language-in-game-character-design-how-to-make-characters-readable-and-consistent
- Q2. Huit conseils pour les personnages, Innkeep : https://www.moddb.com/games/innkeep/tutorials/eight-ways-to-improve-your-pixel-art-characters
- Q3. Slynyrd 55 : https://www.slynyrd.com/blog/2025/3/24/pixelblog-55-top-down-character-animation

## 16. Proportions, garde-robe et petits gestes (veille du 29/12/2026)
Nouvelles règles, pas encore essayées sur un personnage.

### Où se placent nos personnages
Mesures d'un auteur sur 13 jeux, part de la tête dans la hauteur [R1] :
| Famille | Tête | Yeux | Exemples |
|---|---|---|---|
| Très enfantin | 60 à 67 % | 1×2, sans bouche | Pokémon |
| Aventure | 38 à 54 % | 1×2, puis 2×2 avec un reflet dès 27 px de haut | Chrono Trigger, Stardew Valley |
| Héroïque | moins de 35 % | presque rien : c'est la silhouette qui parle | Hyper Light Drifter |

- Nous sommes **entre aventure et héroïque** (2,5 à 3 têtes, soit 33 à 40 %). Conséquence : le visage aide peu, **la cape, la coiffure et l'arme portent l'identité**. [M]
- Plus la tête est petite, plus le corps peut agir ; plus elle est grande, plus on lit l'émotion. Choix fait par Octopath Traveler II en réduisant la tête. [R1]
- Donc, dans l'aventure : **corps pour l'action, gros plan ou portrait pour l'émotion**. Ne pas grossir la tête d'un sprite pour montrer un sentiment. [M]
- Ne garder que les traits les plus distinctifs : c'est la règle de Kazuko Shibuya sur les premiers Final Fantasy. **Trois traits par personnage**, écrits avant de dessiner. [R1, M]
- La bouche n'apparaît que dans une image d'expression, jamais au repos : cela confirme notre règle. [R1]

### Une expression sans bouche
Changer dans cet ordre, une chose à la fois : [R1, R2, M]
1. hauteur de la tête et des épaules (1 ou 2 px) ;
2. sourcils : relevés au centre = triste, en V = en colère ;
3. paupières : fermées = joie ou fatigue, œil plus haut d'un pixel = surprise ;
4. une main qui bouge.
Un tic de Chrono Trigger (Lucca remonte ses lunettes) tient en **2 images de 200 ms et 35 pixels**. [R1]
À préparer pour chaque personnage qui parle : un clignement, un regard de côté, **un geste à lui**.

### Ranger un personnage en couches
Pour changer de tenue ou d'expression sans tout redessiner. De l'arrière vers l'avant : [R1]
cheveux arrière, sac ou cape, corps, chaussures, bas, haut, col, sangles, yeux, visage (lunettes), mèches de devant, chapeau, objet tenu.
- **Les longueurs passent derrière, les mèches passent devant** : comme les cheveux de Celeste. [R1]
- **Le corps décide de la place de tout.** Dessiner l'habit à partir du corps (« torse et trois premières rangées du bras »), puis n'ajouter que ce qui change la silhouette : capuche, col, ourlet. [R1]
- Chaque chapeau dit ce qu'il fait des cheveux : les laisser, les couper sous le bord, ou les cacher. [R1]
- Laisser de la marge au-dessus et sur les côtés de la toile pour les bras et les capes. [R1]

### Matières
- Une teinture = quatre tons : contour, ombre, base, lumière. La teinte tourne, elle ne fait pas que foncer (sections 5 et 14). [R1]
- Le contour prend le ton le plus foncé **de sa matière**. Le contour noir uniforme reste une école valable, pas la nôtre. [R1]

### Nouvelles références dans la bibliothèque
- `pixelboy_combat` : 17 combattants de profil. À regarder : la **masse** (un gros corps, une petite tête) et la cape qui prolonge le geste. Contours noirs épais : ne pas reprendre.
- `pixelfrog` : gestes exagérés (surprise, fuite, élan, réception). `portraits` : neuf visages cadrés serré, utiles si l'on passe un jour aux portraits.

### Sources
- R1. Personnages en pixel art, histoire et mesures (B. Crosley) : https://blakecrosley.com/blog/pixel-art-characters-on-iphone
- R2. Proportions, visages et poses par taille : https://pixnote.net/en/learn/character/
