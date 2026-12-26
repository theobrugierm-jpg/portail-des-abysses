# Scènes de village

Champirault (Erigne, Les Alpages, au pied de l'Échine) dessiné par script dans 4 styles, sans dépendance autre que Pillow et NumPy.

Règles de dessin et contrôle avant livraison : [GUIDE-LIEUX.md](GUIDE-LIEUX.md).

| Fichier | Rôle |
|---|---|
| `lib_village.py` | Outils communs : sprite RGBA (`Spr`), bruit, distance aux chemins, ombres portées, fumée, étiquettes |
| `champirault_hiver.py` | Style hiver (1re version) : neige, fin de journée, fenêtres allumées ; ses propres bâtiments enneigés |
| `champirault_hiver_v2.py` | Style hiver, version 2 à l'essai : village plus grand et plus détaillé (forge, moulin à eau, grange, fête) |
| `batiments_rpg.py` | Bâtiments, arbres et accessoires des styles RPG et diorama (`PAL_RPG`, `PAL_DIORAMA`) |
| `champirault_rpg.py` | Style RPG verdoyant |
| `champirault_diorama.py` | Style diorama : un lieu par socle |
| `batiments_bourg.py` / `champirault_bourg.py` | Style bourg serré : petites maisons vues de loin le long de rues courbes |
| `combe_aux_hetres.py` | Combe-aux-Hêtres, matin de printemps, 1920 × 1080 : plan, sol, forêt, habitants, `zones.json` (lieux cliquables en %). `ANIMEE=1` : ajoute la boucle animée (32 images, 30 s de calcul) |
| `batiments_foret.py` / `pinceaux_foret.py` | Style forêt, plus fin : bâtiments à colombages, maison d'Elodie, arbres, habitants / palettes et textures |
| `fondebraise.py` | Fondebraise (Ardance), fin d'après-midi d'été, 1920 × 1080 : plan, rempart, îlots remplis automatiquement, habitants, `zones.json` |
| `marche_fondebraise.py` / `etals_ardance.py` | Le marché de Fondebraise en gros plan, 1920 × 1080, `zones-marche.json` / habitants de 42 px, étals garnis, fontaine, âne, tapis, soldats (`soldat_a`, `cavalier`), réutilisables pour d'autres marchés |
| `rue_des_forges.py` / `forges_ardance.py` | La Rue des Forges en gros plan, 1920 × 1080, `zones-rue-des-forges.json` / forges ouvertes, forgerons qui frappent, martinet, trempe, cheval, cloches, réutilisables |
| `grande_place.py` / `place_ardance.py` | La Grande Place en gros plan, 2240 × 1260, `zones-grande-place.json` / grand Reliquaire à cinq feux, maisons d'arrière-plan (`facade_fond`), toits de premier plan, patrouilles, statue du maître, fontaines, auberge, chariot, musiciens, Tobie et l'étranger |
| `roc_aux_cerfs.py` / `batiments_montagne.py` | Roc-aux-Cerfs, fin d'après-midi d'automne, 1920 × 1080, `zones-roc-aux-cerfs.json` / style montagne : chalets (`chalet`), falaise, cascade, sommets, mélèzes et épicéas, tour de guet, bassin, chèvres |
| `place_roc.py`, `bergerie_roc.py`, `belvedere_roc.py` / `acteurs_montagne.py` | Les trois gros plans du village, 1920 × 1080, `zones-<nom>.json` / grande façade de chalet (`grand_chalet`), Lisa à l'échelle des habitants (`lisa_p`), moutons, chèvres, patou, bouquetin, aigle, fontaine, cloches, table d'orientation |
| `interieurs_roc.py` / `mobilier_montagne.py` | Les six intérieurs (maison de Lisa et sa chambre, auberge, maison des chasseurs, facteur d'arcs, cave à fromages), `zones-interieurs-roc.json` / classe `Chalet` et une trentaine de meubles de montagne |
| `gros_plan.py` | Outils communs aux prochains gros plans (classe `GrosPlan`) : objets triés, foule, ombres, fumées, lumière, enregistrement |
| `animer.py` / `vie.py` | Version animée d'une scène → WebP en boucle. Ardance (`fondebraise`, `marche_fondebraise`, `rue_des_forges`, `grande_place`) : 16 images. Roc-aux-Cerfs (`roc_aux_cerfs`, `place_roc`, `bergerie_roc`, `belvedere_roc`, `interieurs_roc:auberge-roc`…) : 32 images / `vie.py` donne les mouvements en boucle : respiration, vent, eau, feuilles, étoffes, à deux vitesses |
| `batiments_ardance.py` | Style Ardance : Reliquaire des Cinq, forges, thermes, auberge, maisons de grès, remparts, Monts Solaires, meules (s'appuie sur `pinceaux_foret.py`) |
| `interieur_elodie.py` / `mobilier.py` | Intérieur de la maison d'Elodie, toit retiré (rez-de-chaussée + chambre), zones en % / une trentaine de meubles et objets réutilisables, à l'échelle des sprites 64×64 |
| `decouper_planche_ia.py` | Découpe `ia/planche-batiments.svg` (générée par Théo sur sprite-ai.art) : un PNG par bâtiment + version enneigée |
| `exporter_bibliotheque.py` | Lance les 4 scènes et range scènes + pièces dans `pieces/nos-sprites/village/` (et `catalogue.json`) |

Chaque fonction de bâtiment renvoie un sprite dont l'origine est le pied de la façade : pour un autre village,
on réutilise les fonctions et on change la palette, les chemins et les positions.
Police des noms : Pixelify Sans (paquet npm `@fontsource/pixelify-sans`), fichiers `p400.woff` et `p700.woff` à passer en dossier.
