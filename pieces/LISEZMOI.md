# Bibliothèque de pièces

Pièces de pixel art réutilisables pour monter les sprites de combat (64×64) : visages, mèches, mains, bottes, plaques.
Les pièces du catalogue sont dessinées par nous et regardent vers la droite.
Le dossier `externes/` ajoute des pièces libres de droits trouvées en ligne (voir plus bas).

- `catalogue.json` : la source de vérité. Pour chaque pièce : nom, famille, matière par défaut, usage, rareté, taille et grille.
  Grille en tons : `K` contour, `1` ombre, `2` base, `3` clair, `4` reflet, `E` pupille, `W` reflet blanc, `I` iris, `.` vide.
  Les `rampes` donnent les 5 tons de chaque matière (peau, cheveux, cuir, bois, fer, or…).
- `png/` : une image par pièce (taille réelle et ×8), régénérée par `python3 outils/pieces/generer.py`.
- `index.html` : la page pour parcourir la bibliothèque (changer de matière, zoomer, retourner).
  En ligne : https://theobrugierm-jpg.github.io/portail-des-abysses/pieces/

Ajouter une pièce : l'ajouter dans `catalogue.json`, relancer `generer.py`, ouvrir une PR.
Règle : une pièce garde la même taille à toutes les raretés ; un personnage plus rare gagne des pièces, pas des pièces plus grosses.

## Pièces de nos sprites (`nos-sprites/`)

Pièces découpées dans nos propres sprites, rangées par personnage (couleurs d'origine, tournées vers la droite) :
- `nos-sprites/tobie/` : Tobie généré par Théo sur sprite-ai.art (`outils/sprites-ia/tobie-ia.svg`), retourné pour regarder à droite,
  puis les pièces de sa lignée validée (`tobie-f1..f4` : tête cuivrée, tunique, cuirasse, épées, carnet, cape, Cendrelame, aura).
  Compte gratuit du générateur : un usage commercial demanderait l'offre payante.
- `nos-sprites/elodie/` : forme 1 découpée pièce par pièce (cheveux, visage, robe, arme, mains, bottes) ;
  formes 2 à 4 : seulement ce que chaque forme ajoute (épaulière, haches, armure, dorures, aura).
- `nos-sprites/lisa/` : forme 1 découpée pièce par pièce, les 4 sprites entiers, les pièces de tenue des formes 2 à 4
  (lignée du 21/12/2026, dessinée par `outils/lisa/`) et les 4 arcs « Branche vivante » en objet 64×64.
- `nos-sprites/samson/` : Samson (deux formes entières 96×96, tête, armure, cape, feu ; `samson_acier_*` = première version bleu nuit), son épée Aubefendue (`lame_fendue_*`) en gros plan 128×128, et trois épées 64×64 dessinées pour Samson, frère de Tobie (entières, endormies et éveillées), et leurs pièces :
  lame, garde, poignée, flammes (dessin : `outils/samson/epee_samson.py`).
- `nos-sprites/machefer/` : Mâchefer, l'ours d'Ormond (assis, dressé, en marche, endormi, et gardien des Cimes, sa forme évoluée), ses têtes, ses pattes et la rune de la Montagne
  (dessin : `outils/machefer/`).
- `nos-sprites/mere_elodie/` : Christine, la mère d'Elodie : sa natte, son bras, son seau, le levraut pansé, la poche de soin ; et sa tenue de guerre (plastron, épaulière, jambière, bras, mains) avec sa masse (dessin : `outils/mere-elodie/`).
- `nos-sprites/eris/` : Eris, gardienne du Phare des Brumes : son ancre, sa lanterne, sa tête au bonnet, ses mèches, son ciré, ses mains (dessin : `outils/eris/`).
- `nos-sprites/gerard/` : Gérard, le vieux marin du Phare des Brumes : sa cloche, son maillet, sa mouette, sa tête au suroît, son ciré, ses mains (dessin : `outils/gerard/`).
- `nos-sprites/theo/` : Théo, le pêcheur de Salvène (quatre formes), sa canne, son filet, ses lances, ses pièces d'armure (dessin : `outils/theo/`).
- `nos-sprites/bastien/` : Bastien, l'artisan (deux formes), sa lance à croc de monstre, son bouclier, son pieu, son marteau, son tabard (dessin : `outils/bastien/`).
- `nos-sprites/naia/` : Naïa, mage d'eau de Port-Salvène : tête, bras runé, runes seules, manches, tunique, rubans d'eau (dessin : `outils/naia/`).
- `nos-sprites/lena/` : Léna, peintre venue de Morne : ses dagues-pinceaux, sa tête, son chignon, son pinceau, son haut noir, son coup de pinceau d'ombre (dessin : `outils/lena/`).
- `nos-sprites/elise/` : Elise, mage de Lumen : sa tête, ses boucles, sa robe grenat brodée, sa courte cape, ses trois bras, ses fils d'or (dessin : `outils/elise/`).

Elles sont listées dans `catalogue.json` (clé `nos_sprites`) et visibles sur la page. Planche de contrôle : `nos-sprites/planche.png`.
Refaire la découpe (ou ajouter un personnage) : modifier puis relancer `python3 outils/pieces/decouper_sprites.py`.

## Carte de Varennes (`nos-sprites/carte/`)

La carte du continent (v5, atlas validé par Théo le 20/12/2026), entière avec et sans les noms (1440×1020),
puis découpée en 42 éléments de décor à fond transparent : capitales des 4 royaumes, citadelle, forteresse, villes,
villages, phare, tour, académie, pont, lac, menhirs, salines, mine, faille, portail, volcan, montagnes de chaque massif,
arbres et sapins. Tout est dessiné par `outils/carte/carte_v5.py` (voir `outils/carte/LISEZMOI.md`).

## Village de Champirault (`nos-sprites/village/`)

Le village de l'histoire d'Abel et Robin (Erigne, Les Alpages, au pied de l'Échine), redessiné dans 4 styles pour comparer :
hiver (fin de journée enneigée), RPG verdoyant, diorama (chaque lieu sur son socle) et bourg serré (vue aérienne lointaine).
Pour chaque style : la scène entière (avec et sans noms) puis ses bâtiments et décors à fond transparent (taverne, atelier de mage,
école, entrée et puits de mine, forge, scierie, moulin, grange, maisons, arbres, accessoires).
Les modèles envoyés par Théo n'ont servi que d'inspiration : aucune de leurs images n'est découpée ni copiée.
S'y ajoute la planche de 11 bâtiments générée par Théo sur sprite-ai.art (vue isométrique, `ia_*`), découpée avec notre contour
d'encre, chaque bâtiment aussi en version enneigée (`ia_*_neige`). Compte gratuit du générateur : un usage commercial demanderait l'offre payante.
Tout est dessiné par `outils/village/` ; relancer `python3 outils/village/exporter_bibliotheque.py` pour tout regénérer.

## Pièces externes (`externes/`)

4 470 pièces sous licence libre, rangées par source puis par famille :
- `externes/lpc/` (78) : Liberated Pixel Cup, personnages vus de profil vers la droite, à la même échelle que nos sprites
  (tête ≈ 18-20 px) : cheveux, barbes, coiffes, armes. Licences CC0, CC-BY ou OGA-BY.
- `externes/dcss/` (191) : armes et boucliers de Dungeon Crawl Stone Soup, en CC0, plus petits (poupée 32×32 de face).
- `externes/lpc_decors/` (1 337) : LPC Revised, vue de dessus 3/4, grille de 32 px, OGA-BY : meubles, cuisine, forge et métiers,
  nourriture, minerais, arbres et terrains aux 4 saisons, murs, toits, ponts, portes. **La source la plus proche de nos villages et intérieurs.**
- `externes/icones/` (624) : objets d'inventaire en CC0 (32 et 64 px), 9 animaux animés, statues et fontaines.
- `externes/pixelboy/` (201) : fonds de paysages et de combat (jour et nuit), objets, blasons, symboles d'éléments, effets, en CC0.
- `externes/dcss_monde/` (178) : créatures, bêtes corrompues, autels, portails, sols et murs de donjon, en CC0.
- `externes/effets/` (52) : sorts, flammes, explosions et potions animés, en CC0.
- `externes/cadres/` (44) : cadres et filets d'interface à recolorer, en CC0.
- `externes/oga_lieux/` (174) : 4 voiliers montés et leurs pièces, architecture grecque et romaine, maisons de terre, palais,
  temples du désert, ruines grises, machines de siège. Pour Salvène, Lumen, Ardance et Morne. OGA-BY.
- `externes/oga_animaux/` (151) : chevaux (5 robes), chats, chiens, oiseaux, ours, cerfs, renards, loups, sangliers. CC0, CC-BY, OGA-BY.
- `externes/oga_tuiles/` (226) : moulins, rails de mine, enseignes, étals, arbres, statues, dolmen, puits. CC-BY.
- `externes/luizmelo/`, `externes/pvfx/`, `externes/grotte_et_glyphes/`, `externes/kenney/` (905) : héros et bêtes de profil animés, 101 effets,
  grotte et rails, glyphes, cadres et symboles de carte. CC0.
- `externes/pixelboy_couches/` (83) : 31 paysages découpés en plans, du plus lointain (`_1`) au plus proche. CC0.
- `externes/pixelboy_combat/` (73) : 17 combattants animés avec leurs impact frames, et 6 portraits. Héros tournés vers la gauche. CC0.
- `externes/pixelfrog/` (138) : pirates, roi et cochons aux gestes très exagérés, portes, bougies, poussières, bulles. CC0.
- `externes/tiopalada/` (15) : 3 portraits de 64 px et leurs marches dans quatre directions. CC0.

Une « planche » est l'image d'origine avec toutes ses couleurs ; les objets numérotés (`decor_tonneaux_01`…) en sont découpés.
Tout est listé dans `catalogue.json` (clé `externes`, avec licence et auteurs) et dans `CREDITS.md`.
Sur la page, choisir une famille ou chercher un mot (« tonneau », « dragon »).
Elles ne sont pas encore à notre style : contour noir et lumière du haut. Pour s'en servir, les recolorer avec nos
rampes (la page le montre en choisissant une matière) puis passer `style64.py appliquer` pour le contour sélectif.
**Toute pièce CC-BY ou OGA-BY utilisée sur la plateforme ou dans le jeu oblige à citer ses auteurs dans un écran « Crédits ».**

Réimporter ou modifier la sélection (chaque script ne touche qu'à ses propres sources) :
- personnages et armes : `python3 outils/pieces/importer_externes.py <clone LPC> <clone crawl/tiles>` ;
- décors, objets, créatures, effets : `python3 outils/pieces/importer_decors.py` (les 4 dépôts à cloner sont en tête du script) ;
- bateaux, antique, désert, animaux : `python3 outils/pieces/importer_opengameart.py <dossier>` (télécharge lui-même depuis opengameart.org ; ce site refuse
  désormais les robots comme Claude : télécharger à la main) ;
- animations de profil et effets : `python3 outils/pieces/importer_animes.py <packs> <pvfx> <tiddy>` ;
- décors en couches, combats, pirates, portraits : `python3 outils/pieces/importer_couches.py <packs> <tiny>`.

Refusé : tout pack qui interdit la redistribution (la plupart des packs itch.io « gratuits »), tout ce qui vient d'un jeu commercial.

## Références privées (hors du dépôt)

Les sprites que Théo apprécie mais dont l'auteur ou la licence sont inconnus ne vont pas ici : ce dépôt est public.
Ils sont gardés, entiers et découpés en pièces, dans les fichiers du projet (`jeu-gacha/pieces-externes/references-theo/`).
Ils servent à étudier, pas à copier : aucun de leurs pixels ne va dans un sprite publié. Leurs leçons sont dans
`outils/sprites-ia/GUIDE-STYLE.md`, sections 11 et 12. Pour en ajouter un : `python3 outils/pieces/capture_vers_sprite.py capture.png sprite.png`.

## Elodie en grand format (essai)

`nos-sprites/elodie_grand/` : essai du 23/12/2026, non poursuivi, gardé comme source d'inspiration (ce n'est pas l'apparence officielle d'Elodie).
Les pièces sont dessinées seules, sans parties cachées manquantes. Pour les refaire : `python3 outils/grand-format/exporter_bibliotheque.py`.
