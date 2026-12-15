# Bibliothèque de pièces

Pièces de pixel art réutilisables pour monter les sprites de combat (64×64) : visages, mèches, mains, bottes, plaques.
Toutes sont dessinées par nous et regardent vers la droite.

- `catalogue.json` : la source de vérité. Pour chaque pièce : nom, famille, matière par défaut, usage, rareté, taille et grille.
  Grille en tons : `K` contour, `1` ombre, `2` base, `3` clair, `4` reflet, `E` pupille, `W` reflet blanc, `I` iris, `.` vide.
  Les `rampes` donnent les 5 tons de chaque matière (peau, cheveux, cuir, bois, fer, or…).
- `png/` : une image par pièce (taille réelle et ×8), régénérée par `python3 outils/pieces/generer.py`.
- `index.html` : la page pour parcourir la bibliothèque (changer de matière, zoomer, retourner).
  En ligne : https://theobrugierm-jpg.github.io/portail-des-abysses/pieces/

Ajouter une pièce : l'ajouter dans `catalogue.json`, relancer `generer.py`, ouvrir une PR.
Règle : une pièce garde la même taille à toutes les raretés ; un personnage plus rare gagne des pièces, pas des pièces plus grosses.
