# Moteur des décors vivants

Veille du 29/12/2026, à la demande de Théo : améliorer les outils qui fabriquent décors, animations et ambiances sonores.
Règles nées d'un seul essai, « le ruisseau sous les hêtres » (hors histoire, affiché nulle part), **pas encore jugé par Théo**.
Les décors en ligne gardent leurs propres scripts : rien n'est converti sans sa demande. Première demande, le 29/12/2026 : rendre le vent aux sept décors figés du chapitre 1 (voir plus bas).

**[S…]** = règle tirée d'une source (liste à la fin). **[M]** = mesuré ou choisi par nous.

## Les outils

| Fichier | Sert à |
|---|---|
| `couleurs.py` | matières à six tons, quatre heures (matin, couchant, nuit, pluie), lointain, lumière par crans, nettoyage |
| `mouvement.py` | vent en rafale, ressort, flamme, plier une plante, tourner un objet sans l'abîmer ; tout se referme en boucle |
| `nature.py` | arbres, fougères, touffes, fleurs, buissons, pierres, semis, sentier, eau qui suit son lit |
| `controle.py` | mesurer une boucle : part vivante, raccord, clignotement, pixels isolés, couleurs |
| `essai_ruisseau.py` | l'exemple complet, à copier pour commencer un décor |
| `../sons/ambiances.py` | ruisseau, pluie, feuilles enregistrées, 29 petits sons (GUIDE-SONS.md) |

```
pip install numpy scipy pillow
python3 outils/moteur/essai_ruisseau.py DOSSIER                 les quatre ambiances
python3 outils/moteur/essai_ruisseau.py DOSSIER --image nuit 12  une seule image, pour régler
python3 outils/moteur/controle.py planche.webp 560 308 4
```

`essai_vallee.py` : grand paysage en trois couches (ciel, nuages qui défilent sans fin, terre animée), quatre heures. Règles : GUIDE-LIEUX.md, section 12.

## L'idée : dessiner des matières, pas des couleurs
Chaque pixel retient « herbe, ton 3 », jamais un vert précis. La couleur n'est choisie qu'à la fin, selon l'heure. [S1, M]
- **Un seul dessin donne toutes les heures.** On ne recolore plus une image finie.
- **Éclairer = monter d'un ton dans la même matière.** Une lanterne n'ajoute ni flou ni couleur nouvelle : 86 couleurs le matin, 120 la nuit, contre 1 380 environ dans nos images du dîner. [M]
- **S'éloigner = glisser vers la couleur du ciel**, et perdre du contraste. [S2]
- Le vent agit sur les plantes elles-mêmes, pas sur « tout ce qui est de tel vert ».

Ce dernier point explique un défaut réel : le vent de `outils/cerf/bosquet.py` retrouve l'herbe **à sa couleur exacte**. Au seuil du Bosquet il reconnaît 67,8 % des pixels ;
au camp et au carrefour, recolorés avant, 0,0 %. Ces décors étaient donc presque figés. [M]

## Règles de mouvement
1. **Une seule rafale traverse l'image**, et tout lui répond : arbres, fougères, lanterne, feuilles qui tombent. Pas un hasard par plante. [S3, S4]
2. **La plante réagit en retard et dépasse un peu**, comme un ressort : petite et raide = vite, grande et souple = lentement. [S5, S6]
3. Le pied ne bouge jamais ; le sommet bouge le plus. Entre deux rafales, un balancement à peine visible. [S3]
4. **Boucle parfaite** : on tourne en cercle dans le hasard au lieu d'avancer tout droit ; la dernière image rejoint la première. [S7]
5. **Une flamme change d'un cran à la fois**, sans rythme régulier. [S8]
6. **L'eau suit son lit** : filets couchés dans le sens du courant, rapides au milieu, lents au bord, écartés par les pierres. [M]
7. Tourner un objet : agrandir huit fois, tourner, réduire. Le contour reste net. [M]
8. **La plupart de l'image reste calme.** Un décor est un fond : on doit pouvoir lire le dialogue devant. [S9]

## Règles de composition
- **Semer en gardant ses distances** : grandes plantes d'abord, petites dans les vides, jamais deux qui se marchent dessus. Ni grille, ni tas. [S10]
- Du plus loin au plus près, trois traitements : silhouettes pâles, troncs simples, puis troncs détaillés. [S2, S11]
- Un feuillage est un tas de boules éclairées en haut, pas un bruit de points. [S11]
- Nettoyer les miettes de moins de trois pixels, sauf éclats voulus (`propre`). [M]

## Repères de contrôle [M]
Mesurés sur nos 34 boucles en ligne et sur l'essai. Des signaux, pas des notes : l'œil de Théo décide.

| Mesure | Presque figé | Décor calme en ligne (seuil du Bosquet) | Essai, le matin | Essai, la pluie |
|---|---|---|---|---|
| Image qui bouge au cours de la boucle | 0,1 % (camp) | 1,8 % | 10,1 % | 36,5 % |
| Change d'une image à la suivante | 0,0 % | 0,3 % | 0,8 % | 2,8 % |
| Clignotement | 0,01 % | 0,01 % | 0,03 % | 0,88 % |
| Pixels isolés | 0,4 % | 0,5 % | 0,9 % | 1,0 % |
| Couleurs | 133 | 97 | 86 | 192 |

Le raccord compare le passage dernière → première image aux autres : au-dessous de ×1,6, il ne se remarque pas.
**Un décor où l'on entend du vent doit bouger.** Sept n'y arrivaient pas : camp, camp-feu, camp-cages, camp-lisiere, camp-arbre, carrefour, montee.
La halle et la grande salle bougent aussi très peu (moins de 1 %).
Exception voulue : le Bosquet, « pas de vent ».

## Faire un nouveau décor
1. Répondre aux six questions de `GUIDE-LIEUX.md`.
2. Copier `essai_ruisseau.py`, garder `Scene`, changer matières, sentier et liste des plantes.
3. Régler sur une image, en matin et en nuit : si la nuit se lit, le reste suit.
4. Ajouter le vent, puis **un** autre mouvement (eau, flamme, fumée). S'arrêter là, et regarder.
5. `controle.py`, puis la boucle à vitesse réelle, avec un personnage et un dialogue devant.
6. Choisir les sons : un lit, puis deux ou trois petits événements.

## Rendre le vent à un décor déjà dessiné
Méthode de `outils/faille/souffle.py`, pour les sept décors de jour du chapitre 1. Ils passent de 0,1 % à 3 ou 5 % d'image vivante. [M]
1. **Redessiner le décor à chaque image** en remplaçant les pinceaux des plantes par les mêmes, penchés par le vent, avant la lumière. Rien à découper, et ce qui est devant reste devant.
2. **Vérifier d'abord qu'avec un vent nul, l'image est identique au pixel près** à celle que Théo a validée.
3. Accorder la force au son du décor : lisière 0,6 ; camp 0,85 ; montée 1,15.
4. Fougères, touffes, buissons, feuillages du haut et drapeaux bougent. Troncs, tente et cages restent fixes. **L'herbe noire aussi** : que le vent ne la touche pas la rend inquiétante (choix de Claude, à confirmer par Théo).
5. 32 images à 7 par seconde, planche deux fois plus lourde (50 Ko au lieu de 25). Taille changée : `?v=2` dans l'adresse.

## Limites
- Un seul décor d'essai, en forêt. Ville, intérieur, neige et sable restent à écrire.
- La pluie pèse 480 Ko, contre 160 à 170 Ko pour les autres ambiances. Elle bouge aussi beaucoup : à juger derrière un texte.
- 48 images au lieu de 16 : boucle de 6 secondes au lieu de 2, donc planche trois fois plus grande en mémoire.
- Quelques reflets de l'eau, tout en bas, restent un peu hachés.
- Pas d'essai avec Elodie ou Lisa dans le décor.
- Lecture de textes seulement : aucune vidéo vue, aucun son écouté.

## Écarté
| Idée | Pourquoi |
|---|---|
| Lumière et vent calculés dans la page | le site reste sans dépendance ; tout est dessiné d'avance |
| Halos flous, dégradés doux | des centaines de couleurs, et la netteté du pixel disparaît |
| Tramage | bruit à taille réelle, déjà refusé |
| Images produites par IA | style incohérent, origine incertaine |

## Sources
- S1. Éclairer par table de couleurs : https://github.com/unitycoder/LutLight2D
- S2. Slynyrd 62, paysages : https://www.slynyrd.com/blog/2026/5/27/pixelblog-62-landscape-backgrounds
- S3. Vent sur les arbres, GPU Gems 3, ch. 6 : https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-6-gpu-generated-procedural-wind-animations-trees
- S4. Végétation de Crysis, GPU Gems 3, ch. 16 : https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html
- S5. Ressort du second ordre : https://gist.github.com/Andicraft/ab605dda924a0321e755abf8f573ebd7
- S6. Mouvements qui suivent, Willett 2017 : https://pixl.cs.princeton.edu/pubs/Willett_2017_SMF/paper.pdf
- S7. Hasard en boucle : https://nedbatchelder.com/blog/202510/natural_cubics_circular_simplex et https://www.cs.otago.ac.nz/graphics/Geoff/NoisePages/Loops.html
- S8. Lumière qui vacille : https://hackernoon.com/lighting-by-hand-3-breath-of-life-7a775617697e
- S9. Animations d'ambiance : https://smashingmagazine.com/2025/09/ambient-animations-web-design-principles-implementation/
- S10. Semer une forêt : https://pvigier.github.io/2019/06/09/vagabond-forest-generation.html
- S11. Slynyrd 15, plantes : https://slynyrd.com/blog/2019/3/7/pixelblog-15-plant-life
- Aussi lus : Animal Well https://gamedeveloper.com/art/creature-feature-the-surreal-pixel-art-and-animation-of-animal-well ; pixels qui rampent https://propixelizer.github.io/docs/tips_and_tricks/artefacts ;
  bandes dans les dégradés https://repository.tudelft.nl/file/File_65d43acd-9779-4eab-999b-9bcd4f0a96a9
