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
- `../sprites/integrer_da.py` : convertit les sprites validés en données de jeu (`jeu/js/sprites-da.js`).
