# Carte de Varennes

## Carte en ligne : v6, « Les Deux Rives » (29/12/2026)

    python3 outils/carte/carte_v6.py              # demande numpy, pillow et scipy, environ 25 s
    python3 outils/plateforme/generer_atlas.py    # met à jour plateforme/donnees/atlas.js

- `varennes_v6.py` : toute la géographie (côtes, royaumes, régions, fleuves, routes, lieux), en jours de marche depuis Combe-aux-Hêtres.
- `carte_v6.py` : le dessin. Écrit `plateforme/img/carte-varennes-v6.png`, `plateforme/sources/lieux-v6.json` et `zones-v6.json`.
- Un lieu ajouté ici doit avoir sa ligne dans `plateforme/sources/atlas-varennes.md`, sinon le générateur s'arrête.

## Ancienne carte : v5

`carte_v5.py` dessine la carte du continent en pixel art : même forme que la v3, lieux de l'atlas validé (20/12/2026).
Fort-Veneur est dans les données mais caché sur la carte (`visible: false`), il sera révélé par l'histoire.

    python3 outils/carte/carte_v5.py DOSSIER_SORTIE DOSSIER_POLICES [DOSSIER_PIECES]

- `DOSSIER_POLICES` : `p400.woff` et `p700.woff` de Pixelify Sans (licence OFL), pris dans le paquet npm
  `@fontsource/pixelify-sans` (`npm pack @fontsource/pixelify-sans`, fichiers `pixelify-sans-latin-400/700-normal.woff`).
- Sorties : `carte-varennes-v5.png` (avec les noms), `carte-varennes-v5-sans-noms.png`, `lieux-v5.json`.
- Avec `DOSSIER_PIECES` : les éléments de décor un par un (fond transparent) + `pieces.json`, copiés dans `pieces/nos-sprites/carte/`.

`lieux-v5.json` donne pour chaque lieu son royaume, sa région, son type et sa position (repère 240×170 de la v3 et en %),
de quoi poser des zones cliquables sur la version sans noms.
