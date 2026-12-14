# Portail des Abysses

Petit jeu gacha en pixel art, jouable dans le navigateur (pensé pour mobile en portrait).
On invoque des bêtes du royaume d'Erigne, on compose une équipe de 3 et on explore le donjon du Bosquet.

**Jouer** : https://theobrugierm-jpg.github.io/portail-des-abysses/

## Organisation

- `index.html` : la page du jeu, qui charge les fichiers ci-dessous.
- `css/style.css` : l'apparence.
- `js/` : le code, découpé par thème (données, invocation, interface, combat, donjon du Bosquet…).
- `planches/` : planches de design des sprites (personnages, bêtes, donjon).
- `outils/sprites/` : scripts Python qui dessinent les sprites pixel par pixel (style « chibi vivant » 32x32).
- `CLAUDE.md` : règles du jeu et carte des fichiers, lues par Claude à chaque session.
