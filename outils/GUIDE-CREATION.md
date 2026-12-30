# Guide de création : par où commencer

Point d'entrée de tous nos guides de pixel art (veille du 23/12/2026). Lire cette page, puis le guide du sujet.

| Je crée… | Guide | Contrôle |
|---|---|---|
| un personnage ou une créature | [GUIDE-STYLE.md](sprites-ia/GUIDE-STYLE.md) (créatures : section 14 ; différencier les personnages : section 15 ; proportions, expressions et tenues en couches : section 16) | `sprites-ia/verif_style.py`, `sprites-ia/planche_controle.py` |
| une arme ou un objet | [GUIDE-ARMES.md](armes/GUIDE-ARMES.md) | `controle_lisibilite.py arme` |
| une ville, un quartier, un intérieur, un paysage | [GUIDE-LIEUX.md](village/GUIDE-LIEUX.md) (décor vu de côté, en couches : section 11 ; **beau paysage : section 12**) | `controle_lisibilite.py lieu` |
| **un décor naturel animé, à plusieurs heures** | [GUIDE-MOTEUR.md](moteur/GUIDE-MOTEUR.md) (moteur commun, essai du 29/12/2026) | `moteur/controle.py` |
| une animation ou une scène | [GUIDE-COMBAT.md](combat/GUIDE-COMBAT.md) (marche, bêtes, eau, feu : partie 11 ; dialogue : partie 12 ; rythmes mesurés : partie 13 ; **impact frames : partie 14** ; souplesse et gestes seconds : partie 15 ; **marche et fluidité : partie 17**) | partie 10 du guide, `combat/essai_impact.py` pour compter les éclairs |
| un son, une ambiance, une musique | [GUIDE-SONS.md](sons/GUIDE-SONS.md) | liste en fin de guide, puis l'oreille de Théo |

Dans tous les guides : **[S…]** = règle venue d'une source, **[M]** = mesuré sur nos images ou choix à nous.
En cas de conflit : l'avis de Théo passe avant nos mesures, et nos mesures avant les sources.

**Avant de dessiner, chercher dans la bibliothèque** : `pieces/index.html` (plus de 4 400 pièces libres). Depuis le 28/12/2026 elle joue les animations :
héros et bêtes de profil, 101 effets, grotte et rails de mine, glyphes, cadres de menu, symboles de carte.
Ajouts du 29/12/2026 : 31 paysages découpés en couches, 17 combattants avec leurs impact frames, pirates et cochons aux gestes exagérés, portraits.

## Dix règles communes à tout

1. **La forme avant le détail.** Silhouette, puis grandes masses, puis détails. Si la silhouette est faible, aucun détail ne la sauve. [S1, S2]
2. **La clarté avant la couleur.** Passer l'image en gris : ce qui compte doit encore se voir. [S1, S3]
3. **Une seule lumière**, décidée au départ : en haut, côté regard pour les personnages. Ombres, reflets et ombres portées la suivent tous. [S4, S5]
4. **Une vedette par image**, avec le plus fort contraste et la couleur la plus vive. Le reste se tait. [S3, S6]
5. **Des zones de repos.** Le détail se regroupe là où l'œil doit aller ; ailleurs, des aplats. [S6]
6. **Des paquets de pixels, pas des points.** Un pixel seul n'est permis que pour un éclat ou un détail indispensable. [S1]
7. **Des tons à pas égaux pour l'œil.** Deux tons voisins trop proches ne servent à rien. `style64.py rampe` calcule ces pas. [S7, M]
8. **L'ombre change de teinte**, elle ne fait pas que foncer : vers le violet ou le bleu ; la lumière, vers le jaune. [S8, S9]
9. **Contour plus foncé que la matière, jamais noir par défaut**, et toujours plus contrasté que ce qu'il sépare. Sinon, l'enlever. [S10]
10. **Juger à taille réelle, sur le vrai décor.** Un agrandissement flatte toujours. [S1, S11]

### Quatre défauts à traquer partout
- **Bandes parallèles** : des rangées de même longueur empilées le long d'un bord. Elles montrent la grille et aplatissent la forme. Décaler les longueurs. [S1, S12]
- **Ombre en oreiller** : bord sombre tout autour, centre clair. [S1]
- **Escaliers irréguliers** : longueurs de marches sans logique dans une courbe. [S1]
- **Lissage de trop** : à l'intérieur seulement, jamais sur le bord extérieur, et presque jamais en 64 px. Plus le segment est long, plus le lissage peut l'être. [S12]

## Adopté, adapté, écarté

| Conseil trouvé | Décision | Pourquoi |
|---|---|---|
| Rampes régulières en clarté perçue (OKLab) | **adopté** | notre ancien calcul écrasait les deux tons les plus clairs du jaune et de la peau : 0,07 et 0,05 d'écart au lieu de 0,17 |
| Tourner la teinte de 20° à chaque ton [S8] | **adapté** | trop fort pour un sprite de 64 px, bon pour ciels et grands décors ; pour les personnages, garder 8 à 20° sur toute la rampe et davantage dans l'ombre profonde |
| Personnages à contour noir uniforme [S9] | **écarté** | contredit la section 4 du guide de style et le goût de Théo |
| Tramage pour les dégradés | **écarté** | bruit à taille réelle (déjà tranché) |
| Personnages de 2,5 têtes, tuiles de 16 ou 32 px [S9] | **écarté** | nous dessinons des images entières, pas des cartes à tuiles |
| Peindre en mode « incrustation » ou « produit », flous, halos doux | **écarté** | crée des centaines de tons presque identiques |
| Packs « pixel art » lissés ou produits par IA | **écarté** | contours flous ou origine incertaine ; quelques packs douteux repérés le 28/12/2026 dans des collections annoncées CC0 |
| Attente en 8 images avec extrêmes tenus | **adopté pour les dialogues**, à essayer | mesuré sur 17 héros libres (GUIDE-COMBAT, partie 13) |
| Suite de trois impact frames (sombre, clair, couleur) | **adopté** (Théo, 29/12/2026) | pour le plus grand coup d'une scène, une seule fois (GUIDE-COMBAT, partie 14) |
| Clignotement noir et blanc de 12 images | **écarté** | dépasse trois éclairs par seconde, dangereux en plein écran |
| Arrêt de 150 ms sur les coups légers, comme dans les jeux de combat | **écarté** | dans une scène regardée, il casse le rythme ; nous restons à 50 ms au plus |
| « Le fond est toujours plus clair » | **adapté** | vrai le jour seulement ; la règle sûre est le contraste qui monte vers l'avant (GUIDE-LIEUX, section 11) |
| Grossir la tête pour lire l'émotion | **écarté** | gros plan ou geste à la place ; nos proportions sont validées |
| Image de marche choisie d'après la distance parcourue | **adopté**, à juger par Théo | les pieds ne glissent plus, quelle que soit la vitesse (GUIDE-COMBAT, partie 17) |
| Lumière calculée en direct dans le jeu | **écarté** | site sans dépendance ; la lumière se dessine dans l'image |

## Méthode de cette veille et limites
- 75 pages lues, surtout Slynyrd (Raymond Schlitter), Pixel Joint, la Liberated Pixel Cup, le wiki de Wesnoth,
  Pixel Parmesan, Lospec, Game Developer et 80 Level.
- Veille du 29/12/2026 : une trentaine de pages de plus (impact frames, personnages, décors en couches, son), et 48 planches de combat ou paysages mesurés.
- Seconde veille du 29/12/2026 : paysages, sons libres, fluidité. Une vingtaine de pages, plus un paysage et des marches d'essai.
- Lecture du **texte**, par extraction automatique. Les GIF, vidéos et schémas n'ont pas été vus : les règles visuelles sont donc à confirmer sur essai.
- Non lus : le guide des personnages de Dota 2 (page vide sans connexion), les tutoriels en images de Pedro Medeiros (Saint11), les livres payants.
- Règles reformulées ; aucune image, palette ni sprite n'a été repris.

## Sources de cette page
- S1. « Pixel art tutorial » (cure), Pixel Joint : https://pixeljoint.com/forum/forum_posts.asp?TID=11299 (lu dans la copie de gwern.net)
- S2. Slynyrd 57, chevaliers, monstres, châteaux : https://www.slynyrd.com/blog/2025/7/28/pixelblog-57-knights-monsters-amp-castles
- S3. Lisibilité des personnages, Team Fortress 2 et Overwatch : https://medium.com/@xavierck/character-readability-in-team-fortress-2-and-overwatch-68c41d454465
- S4. Slynyrd 6, lumière et ombre : https://www.slynyrd.com/blog/2018/6/15/pixelblog-6-light-and-shadow
- S5. Ombre et lumière, OpenGameArt : https://opengameart.org/content/chapter-4-shadow-and-light
- S6. Langage des formes et lisibilité : https://80.lv/articles/character-design-shape-language-and-readability/
- S7. Rampes perceptives (OKLCH) : https://github.com/meodai/skill.color-expert ; rampes triées par clarté : https://lpc.opengameart.org/node/20643
- S8. Slynyrd 1, palettes : https://www.slynyrd.com/blog/2018/1/10/pixelblog-1-color-palettes
- S9. Liberated Pixel Cup, guide de style : https://lpc.opengameart.org/static/LPC-Style-Guide/build/styleguide.html
- S10. Contours colorés, Lospec : https://lospec.com/articles/pixel-art-outlines-part-2-using-color
- S11. Huit façons d'améliorer un personnage (Innkeep) : https://www.moddb.com/games/innkeep/tutorials/eight-ways-to-improve-your-pixel-art-characters
- S12. Lissage, Pixel Parmesan : https://pixelparmesan.com/anti-aliasing-fundamentals-for-pixel-artists
- Aussi lus : A. Lindqvist (androidarts) https://www.androidarts.com/pixtut/pixelart.htm ; Pixel Grimoire 4 https://medium.com/pixel-grimoire/how-to-start-making-pixel-art-4-f57f51dcfa02 ;
  Slynyrd 7, trouver son style https://www.slynyrd.com/blog/2018/7/14/pixelblog-7-developing-style ; catalogue Slynyrd (65 leçons) https://slynyrd.com/pixelblog-catalogue
