# Carte de Varennes

`carte_v5.py` dessine la carte du continent en pixel art : même forme que la v3, lieux de l'atlas validé (20/12/2026).
Fort-Veneur est dans les données mais caché sur la carte (`visible: false`), il sera révélé par l'histoire.

    python3 outils/carte/carte_v5.py DOSSIER_SORTIE DOSSIER_POLICES [DOSSIER_PIECES]

- `DOSSIER_POLICES` : `p400.woff` et `p700.woff` de Pixelify Sans (licence OFL), pris dans le paquet npm
  `@fontsource/pixelify-sans` (`npm pack @fontsource/pixelify-sans`, fichiers `pixelify-sans-latin-400/700-normal.woff`).
- Sorties : `carte-varennes-v5.png` (avec les noms), `carte-varennes-v5-sans-noms.png`, `lieux-v5.json`.
- Avec `DOSSIER_PIECES` : les éléments de décor un par un (fond transparent) + `pieces.json`, copiés dans `pieces/nos-sprites/carte/`.

`lieux-v5.json` donne pour chaque lieu son royaume, sa région, son type et sa position (repère 240×170 de la v3 et en %),
de quoi poser des zones cliquables sur la version sans noms.
