# Portail des Abysses : règles du projet

Jeu gacha original en pixel art, web mobile en portrait. Échanges en français, tutoiement.
Théo débute en code : avancer par petites étapes et expliquer simplement ce qui change.

## Où modifier quoi (lire seulement le fichier utile)

| Fichier | Contenu |
|---|---|
| `index.html` | Squelette de la page (en-tête, menu, conteneurs) et ordre de chargement des scripts |
| `css/style.css` | Tout le style visuel |
| `js/donnees.js` | Raretés et taux, éléments, bêtes invocables, les 6 apprentis |
| `js/pixel-art.js` | Dessin des sprites, icônes, `paintC` (contour teinté du style C) |
| `js/sauvegarde.js` | Partie de départ, sauvegarde `localStorage` (clé `portailAbysses.v2`) |
| `js/invocation.js` | Stats des unités et tirage gacha |
| `js/interface.js` | Écrans Accueil, Unités, Invocations, Donjon, fiches, animation d'invocation |
| `js/evenements.js` | Le seul écouteur de clics du jeu |
| `js/donjon-bosquet.js` | Donjon 1 : ennemis, étages, récompenses, dialogues de Lisa et Elodie |
| `js/combat.js` | Moteur de combat au tour par tour et son affichage |
| `js/demarrage.js` | Lancement du jeu |
| `js/sprites-betes.js`, `js/sprites-heros.js` | Données de sprites générées : ne pas lire ni modifier à la main |
| `outils/sprites/` | Scripts Python des anciens sprites (style C) et `png_vers_grille.py` (PNG → données de sprite) |
| `outils/sprites-ia/` | Sprites générés et retouchés (nouvelle DA) + `GUIDE.md` |
| `planches/` | Planches de design (HTML) montrées à Théo pour valider un style |

Les scripts sont chargés dans l'ordre de `index.html` et partagent les mêmes variables globales
(`S` = sauvegarde, `B` = combat en cours, `SPECIES`, `MON`, `XD`…). Un nouveau fichier JS doit y être ajouté au bon endroit.
Pas d'outil de build : on ouvre `index.html` et ça marche. Garder le jeu sans dépendance.

## Règles du jeu

- **Éléments** : Feu > Terre > Foudre > Eau > Feu ; Lumière <> Ténèbres. Avantage ×1,5, désavantage ×0,67.
- **Raretés** : Commun, Rare, Très rare, Épique, Légendaire, Mystique.
- **Clés basiques** : bêtes d'Erigne des raretés 1 à 3, taux 60 / 30 / 10 %.
- **Clé spéciale** : personnages importants (affichée « Bientôt » pour l'instant). Certaines créatures rares au cas par cas.
- **Apprentis** : 6 apprentis communs (Tobie Feu, Théo Eau, Elo Terre, Robin Foudre, Léna Ténèbres, Elise Lumière).
  Le joueur en choisit un seul, une seule fois, après la 1re victoire au Bosquet ; il devient Chef d'équipe.
  Leurs formes suivantes s'obtiennent uniquement par évolution (objets + pièces), avec un nouveau design à chaque palier.
- **Donjons** : les bêtes y sont « corrompues » (version `_c` des sprites) et redeviennent sauvages une fois vaincues.
- **Faune d'Erigne** : inspirée du Moyen Âge européen/nordique, ~2/3 animaux réels, 1/3 folklore, un animal = un élément.

## Style graphique

**Nouvelle direction artistique (décidée par Théo le 14/12/2026)** : sprites en pied 64×64, proportions réalistes,
palette courte (3-4 tons par matière), ombres froides, contours sombres sélectifs. Générés sur sprite-ai.art puis
retouchés : voir `outils/sprites-ia/GUIDE.md` (prompt type et étapes). Référence : `outils/sprites-ia/lisa.png`.

- Héros et alliés tournés vers la droite, ennemis vers la gauche.
- Les sprites 64×64 s'affichent à 128 px (×2) pour rester nets.
- Ne jamais copier le visuel d'un jeu existant : s'inspirer du genre seulement.
- Transition en cours : les autres sprites sont encore dans l'ancien style C (chibi 32×32, dessinés par les scripts
  de `outils/sprites/`) et seront remplacés un par un.

## Lore

Le lore (continent Varennes, royaume d'Erigne, fiches personnages) vit dans le Google Drive de Théo, dossier « Jeu »,
pas dans ce dépôt. Ton : conte lumineux qui s'assombrit.

## Façon de travailler

- Une branche et une pull request par changement ; Théo valide avant fusion dans `main`.
- `main` est publié automatiquement sur GitHub Pages.
- Si une sauvegarde change de format, changer la clé `KEY` dans `js/sauvegarde.js` (les anciennes parties repartent à zéro).
