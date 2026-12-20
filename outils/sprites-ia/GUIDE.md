# Guide de style des sprites (nouvelle direction artistique)

Tous les personnages et créatures sont générés sur sprite-ai.art, puis retouchés et convertis pour le jeu.
Référence : `lisa-f1.png` à `lisa-f4.png` et `elodie-f1.png` à `elodie-f4.png` (validées par Théo). Règles chiffrées : `GUIDE-STYLE.md`.

## Réglages du site

- Taille **64×64**, fond **transparent**.
- Personnages et alliés : **tournés vers la droite**. Ennemis : **tournés vers la gauche** (on peut retourner l'image après coup).
- Si le site accepte une image de référence ou des « variations », partir de `lisa-f1.png` pour garder le même style.

## Prompt type (en anglais)

Remplacer seulement le bloc entre crochets, garder le reste mot pour mot :

```
Pixel art game sprite, full body, 3/4 view, standing idle pose. [DESCRIPTION DU PERSONNAGE : âge, silhouette, cheveux, yeux, tenue, arme tenue en main et bien visible]. Realistic proportions. Clean pixel art, limited palette, 3 to 4 shades per color, cool shadows, dark selective outlines, crisp pixel clusters, no dithering, transparent background.
```

Pour une créature : remplacer « standing idle pose » par « standing idle pose, side view » et décrire l'animal.

## Conseils

- Décrire les couleurs clés de façon précise : sinon le générateur les grise.
- Toujours écrire « holding … clearly visible » pour l'arme, et « hood down » si les cheveux doivent se voir.
- Un seul changement à la fois entre deux générations.
- Les versions « corrompues » des bêtes ne se génèrent pas : Claude les recolore à partir de la version sauvage.

## Intégration

1. Retoucher les couleurs si besoin, enregistrer le PNG ici (`outils/sprites-ia/<nom>.png`).
2. `python3 outils/sprites/png_vers_grille.py outils/sprites-ia/<nom>.png <clé>` écrit le sprite dans `jeu/js/sprites-betes.js`.
3. Afficher les sprites 64×64 à 128 px (×2) pour qu'ils restent nets.
